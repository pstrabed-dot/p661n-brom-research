# Brutal3 sudut 5 — DEPTH≥4 + BIGNUM/RSA + HEAP DA1/DA2 (offline)

Tanggal: 29 Des 2026. Audit offline saja, HP tidak disentuh.
Binary: preloader `preloader_b_143_8ysh.img` sha256 `44a9722d…717d9` (VA=file+0x1FFF10);
DA `MT6833_2.bin` sha256 `fd05df0a…3d02` (DA1 off 14812 VA=off+0x200000; DA2 off 349172 VA=0x40000000+off).
Metode: disassembly Capstone Thumb-2 + scan encoding BL (scan linear bisa false-positive dari
literal pool; site yang menentukan diverifikasi konteksnya). Alamat DA1/DA2 = VA region.

## Ringkasan vonis

| Item | Status lama | Vonis baru | Keyakinan |
|---|---|---|---|
| A12 depth≥4 closure host | TI | **Mati** (sampling berisiko bersih) | Sedang |
| A14 bignum RSA preloader | TI | **Mati** — ternyata HW crypto, bukan bignum software | Tinggi |
| C7 bignum RSA DA2 0x434D8 | TI | **Mati** sbg overflow host-kendali | Tinggi (batas luar), sedang-tinggi (internal) |
| B9 heap DA1 | BT/TI | **Mati** sbg bypass mandiri; hidup sbg DoS sesi (leak/wrap EMI, sudah dikenal) | Sedang-tinggi |
| C8 heap DA2 | BT | **Mati** mandiri; **bersyarat penguat C3** (header remainder 0x4C B sesudah buffer) | Sedang-tinggi |
| B7 taint init DRAM DA1 | BT | **Mati** sbg store beralamat record; sisa OOB-read/DoS | Sedang-tinggi |

Allocator sendiri cacat laten nyata (free tanpa validasi, double-free merusak list, wrap ukuran,
calloc mul tanpa cek) — tapi tidak terjangkau pra-auth tanpa bug tulis lain. TXWIN (A5) dan
FIFO DA2 (C3) tidak tertutup oleh audit ini.

---

## A14 — RSA preloader: HW engine, operand tetap. MATI, keyakinan tinggi

Koreksi label lama: tidak ada bignum software di jalur verifikasi DA.

- Verifikasi DA `0x249AB8`: stack 0x240; hash sp+0x20 (0x20), signature sp+0x40 (0x100),
  hasil sp+0x140 (0x100). `sig_len` wajib persis 0x100 (`cmp.w r4,#0x100` @0x249B2A),
  memcpy sig 0x100 @0x249B36 sesudah cek. SHA via veneer 0x24B99A→0x24CAC0.
  Byte-reverse 0x24AFD6 panjang tetap 0x100. RSA @0x249B62 `bl 0x24B85C`
  (sig stack, key pointer internal, hasil stack) — tanpa argumen panjang dari host.
  PSS verify 0x24B62A parameter tetap (hash 0x20, emLen/sigLen 0x100, bitlen 0x800).
- Caller RSA kedua @0x24A9B6 pola sama: sig len cmp 0x100 @0x24A98A, buffer stack 0x100,
  key internal `[r4-0x48]`. Scan BL: 0x24B85C hanya 2 caller itu; 0x24CAE8/0x24CAC0
  tidak ada caller BL langsung (veneer b.w).
- `0x24B85C` veneer → `0x24CAE8` RSA publik HW: cek null, descriptor stack 0x14,
  r7=0x40 word, clock 0x24C9A0(1/0), engine MMIO 0x10210000 via 0x24D498/0x24D4EE.
  Semua panjang hardcoded 0x100 byte / 0x40 word; eksponen word 0x00010001 @0x24D504.
  Host hanya mengendalikan isi signature 256 byte, bukan panjang/pointer/jumlah limb.
- Helper engine: load operand 0x24D944 (loop count word tetap 0x40/5/0x40/1, padding nol;
  indeks slot tidak dicek tapi caller slot tetap 0–3; scan BL caller 0x24D944 hanya
  0x24D4BC/51E/52C/53A/548 = internal engine). Readback 0x24D9D2 count tetap 0x40 word
  ke output 0x100 — tidak overflow. Pack command 0x24D8EC, init 0x24D8A4 (bits tetap 0x800),
  refcount clock 0x24C9A0 tanpa input host.
- SHA 0x24CAC0 juga HW; update 0x24CA08 chunking eksplisit threshold 0xFFFFF0,
  loop −0x1000000 — panjang DA host masuk tapi aritmetika berbatas, tanpa bukti overflow.

Sisa tidak-tahu: perilaku internal HW engine utk operand ≥ modulus (kelas hardware, di luar
binary); polling status tanpa timeout terlihat — paling banter hang/DoS bila engine tak
merespons, belum terbukti bisa dipicu isi signature.

## C7 — RSA DA2 0x434D8: mpi 16-bit operand tetap. MATI, keyakinan tinggi/sedang-tinggi

- Rantai: scan BL 0x434D8 hanya dari 0x48598; 0x48518 hanya dari 0x486CA.
  `sla_verify 0x10A4C`: modulus dari 0x4004FF38 (0x100), eksponen dari 0x40050038
  (3 byte, terverifikasi `01 00 01`=65537), len EMSG terikat handler ≤2MB.
  Chunk 0x48660: malloc(len), chunk 0x100, output ≤0xBE, free sekali tiap jalur.
  OAEP 0x48518: mode 1/2, EM stack 0x100, *emlen=0x100, *outlen=0xBE,
  inlen hardcoded 0x100 @0x48598. Host hanya isi ciphertext 256 B/chunk.
- Wrapper 0x434D8: cek null semua pointer; 3 mpi stack (struct 0x10: sign+0, max+4, n+8, p+0xC);
  read_binary 0x47D6C input/exp/mod; cmp input vs modulus 0x47BF0 @0x4359A (hasil −1 → error −4);
  expmod 0x4813C; ukuran hasil 0x47310 dicmp **unsigned** vs *outlen @0x435D2–D8
  (lebih besar → error −6 tanpa copy) + cek hasil ≤ ukuran modulus @0x435EA–43622;
  memset+write_binary 0x4735C left-pad; ketiga mpi di-free @0x43626–34.
- mpi: limb 16-bit; kapasitas awal global 0x40065C40 = 64 limb (terverifikasi image).
  Init 0x47148 calloc(max,2); copy 0x471A0; free 0x47298 memset+free+nolkan p/n/max
  (double-free mpi relatif idempotent); grow 0x473E0 kelipatan 64 via div 0x4ABA8
  (tanpa cek overflow n+63, tapi n terikat operand 256 B → maks ~128 limb, wrap tak terjangkau);
  read_binary tolak len≤0, per byte shift_left 8 + add_int; write_binary tanpa kapasitas
  (bergantung cek wrapper, yang ada).
- Expmod 0x4813C: square-and-multiply sederhana (bukan Montgomery window), RR via
  shift+divmod 0x47FA4, reduksi Barrett-ish 0x47C38, mul 0x47810 alloc n1+n2,
  sqr 0x47892 alloc 2n. Indeks mengikuti alokasi. Catatan alloc-failure: return
  shift-left RR @0x481CC tak dicek → hasil bisa salah saat heap habis, tanpa OOB write
  terlihat. Kelas correctness/DoS, bukan primitif host.

Sisa: divmod 0x47FA4 + ekor carry sqr belum baris-per-baris 100%; bug aritmetika internal
pada ciphertext tertentu tidak terbukti dari disassembly yang dibaca.

## B9/C8 — Heap DA1/DA2: implementasi sama, cacat laten, tak terjangkau pra-auth

DA2: malloc 0x40011050, memalign 0x40011056 (r0=align,r1=size), calloc 0x40011060,
free 0x4001107E→0x40010FDC, core 0x40010F18, insert/coalesce 0x40010E94,
control 0x4006B834, arena 0x400769C0–0x68000000.
DA1: malloc 0x2097B4, memalign 0x2097BA, calloc 0x2097C4, free 0x2097E2→0x209740,
core 0x20967C, insert 0x2095F8, control 0x27626C, arena SRAM 0x101000–0x110000 (960 KiB).

- Free-list tunggal address-ordered first-fit. Node in-band chunk+0 prev, +4 next, +8 size.
  Core: align wajib power-of-two; need=align4(size+0xC) (+max(align,0x10) bila align);
  split bila sisa > need+0xC; user ptr=align_up(chunk+0xC,align);
  header in-band ptr−0xC magic `0x68656170` "heap", ptr−8 base, ptr−4 size. Lock counter+IRQ.
- **Free tanpa validasi** magic/base/size/alignment/status: baca base=[ptr−8], size=[ptr−4],
  tulis size ke [base+8], insert/coalesce percaya prev/next/size in-band.
  Double-free mekanis merusak list (self-loop/coalesce diri). free(NULL) aman.
- Wrap: size ≥0xFFFFFFF4 → need kecil 0xC (jendela wrap EMI DA1 yang dikenal).
  Calloc: mul tanpa cek overflow; caller pra-auth hanya mpi (nlimb×2 terikat) dan
  0x1000×1 konstan (DA2 0x40049012, DA1 0x238106 — terverifikasi sampling ini).
  Memalign align host-kendali tidak ditemukan pra-auth (handler pakai 0x80 tetap).

Keterjangkauan pra-auth:
- DA2: all-in-one 0x67F0 memalign(0x80,8MB) sekali (flag 0x400692E0), tak pernah free pra-SLA,
  panggilan kedua error 0xC0020042+latch. Get-dev-fw-info 0x6890 memalign 2MB, free sekali
  @0x6916. Remote-sec-policy 0x6950 memalign 2MB, free sekali @0x69F8 sukses/gagal.
  Global dangling sesudah free ditimpa sebelum use — UAF tidak ditemukan.
  RSA temp malloc(len≤2MB) free sekali; MGF1 malloc(seedlen+4) konstan; mpi free menolkan p.
  Double-free/UAF/free-pointer-host pra-SLA: tidak ditemukan. Alloc gagal → assert/hang.
- DA1: cmd_init_dram 0x202744 malloc(len_host) tak pernah free → leak berulang →
  heap 960 KiB habis → assert/hang (DoS sesi); wrap len≥0xFFFFFFF4 → memset raksasa (DoS,
  vonis lama). Handler pra-auth lain alloc tetap/registry. Double-free/UAF pra-auth tak ditemukan.

**Kaitan C3 (bersyarat):** layout awal heap utuh, memalign(0x80,2MB): need 0x20008C,
user ptr base+0x40, slack sesudah buffer 0x4C byte, lalu header remainder free chunk
(prev/next/size). Overflow FIFO C3 sesudah slack langsung mengendalikan metadata free-list
yang dipercaya alloc/free berikutnya — penguat rantai C3, bukan temuan heap mandiri.
Layout persis bergantung urutan alloc sesi + flag DMA runtime; jangan klaim pasti.

Vonis: B9 mati sbg bypass (hidup DoS), C8 mati mandiri + bersyarat penguat C3.
Keyakinan sedang-tinggi (tidak semua site malloc/free library diklasifikasi satu-satu;
scan DA1 malloc 15/memalign 5/calloc 1/free 11 site seluruh region).

## B7 — Taint init DRAM DA1: record hanya gerbang match. MATI, keyakinan sedang-tinggi

- Handler 0x202744: recv len, malloc, memset, recv blob; emi_count=[buf+0x6C];
  hash_id=strtol-hex string buf+0x12 (0x209CA4, tanpa batas NUL);
  vtable 0x238F70[0]=parser 0x233D68(buf+0x70, count, hash_id, len−0x70).
- Parser 0x233D68: count ≤ [0x23A178] (awal 30); dump record count×0x54 **tanpa**
  banding len−0x70 (OOB read heap bila blob pendek); hash_id wajib 0/0x34;
  0→flag apply 1, 0x34→flag 0; apply 0x233CE0(buf+0x70, count×0x54, flag).
- Apply: flag≠0 → [0x277218]=0x23A180 (config internal); flag=0 → [0x277210]=buf+0x70,
  [0x23A178]=count (batas parser berikutnya = count sebelumnya, monoton turun, tak bisa >30).
  Lalu init 0x230870: 0x22FED8, decode 0x23035C, 0x22E948/0x22F0B4 argumen
  `[0x23A180]&0xF` (=6) + byte config+0x40, 0x230058, 0x22FD98.
- Decode/select 0x23035C: loop r5<count ([0x23A178]); record host ([0x277210]+r5×0x54)
  hanya **dibandingkan**: type low-nibble==6, field+0x50 vs probe byte, field+0x18/+0x20
  vs ID probe (0x22F0B4), nama length-prefixed +4/+8 vs global 0x2711BC/0x271202
  via memcmp 0x209C1C. Sukses → config 0x23A180 diisi dari data probe stack
  (+0,+0x20,+0x28,+0x40,+0x44), bukan field record. Gagal semua → assert hang 0x230600.
  Field record tidak disalin ke config, tidak jadi alamat/indeks store.
- Store DRAMC via accessor 0x2341D0 (ctx, channel, offset): offset 0x40000–0xD0000
  diterjemahkan ke basis MMIO DRAMC; di luar range identity (pointer=offset).
  Sampling 146 call-site write 0x234368/0x2343A8: r1 = literal pool atau
  (ctx[1]<<16)+literal, ctx=config 0x23A180; nilai r2 literal/timing terhitung.
  Tidak ada offset turunan record. MMIO wrapper lain alamat literal (mis. 0x233978→0x10219000).

Sisa kelas DoS/OOB-read, bukan tulis: (1) parser/decode baca count×0x54 melewati blob;
(2) strtol hash_id tanpa NUL baca melewati blob; (3) memcmp nama 0x209C1C panjang dari
record+4 tanpa cek NUL/batas — baca jauh kedua sisi sampai beda/fault, hasil hanya match/tidak;
(4) hash_id=0 pada panggilan pertama: decode baca [0x277210] basi (awal BSS 0 → deref null),
sesudah panggilan host ptr lama masih valid (buffer leak). Semua crash/hang sesi.

## A12 — Depth≥4 closure host: sampling berisiko bersih. MATI, keyakinan sedang

Metode run ini: call graph BL dari 9 akar lama (handshake 0x227EE4, usbdl 0x208930,
parser 0x22A854, IRQ 0x2445C8, polling 0x24542C, init USB 0x245060, callback
0x245588/5E4/538), owner fungsi aproksimasi target-BL terdekat. Closure 197 fungsi
(depth0–8; depth≥4 = 62) — lebih kecil dari 325/155 laporan lama karena indirect
call/callback tidak ikut; angka lama tidak dibantah, sampling ini subset BL-terlihat.
Path contoh: 0x208930→0x2088F4→0x24B334→0x2349E4→0x2347E8 (depth4).

Sampling semua caller depth≥4 ke libc berisiko (memcpy 0x23DFBC, memset 0x23DFAC,
strlen 0x23DF5C, memcmp 0x23DFD2, printf 0x23A48C): 41 entri caller, 94 site printf,
±29 site memcpy/memset/memcmp/strlen di 8 fungsi
(0x2066F0, 0x206B64, 0x206B94, 0x206D44, 0x207068, 0x232CCC, 0x232E94, 0x2347E8).

- Panjang konstan: 1/2/3/4/0x20/0x40/0x400 (mis. memset 0x400 @0x206B74 frame 0x404;
  memcpy 0x20 @0x206EA6/0x206EFE/0x206F26; memcmp 4 @0x206DE0/0x206E0A).
- strlen string internal + clamp: tabel @0x206BE0 cmp>3; 0x206E2E cmp>3→len 2;
  0x23482A cmp 0x3F sebelum memcpy ke frame 0x44 (+3 suffix = maks 0x42, pas).
- Non-konstan satu-satunya: block-read 0x2066F0 (depth7, partisi/UFS) memcpy
  @0x2067E4/0x2068D6 len chunk ter-clamp blocksize [ctx+4] dan sisa 64-bit;
  dst/offset/len dari caller internal, bukan parameter host mentah.
- Printf: 94/94 site format literal (ldr r0,[pc]+add r0,pc; 2 site awalnya tak terbaca
  heuristik diverifikasi manual 0x228C46/0x237CF2, keduanya literal).

Batas: indirect call (49 site blx laporan lama) dan fungsi depth≥4 tanpa call libc
tidak disampling; input turunan storage/PMIC di luar call libc tidak diaudit.
Vonis mati hanya untuk kelas memcpy/strcpy/sprintf-tanpa-clamp turunan host di subset ini.

## Batas offline

Build preloader/DA unit brick bisa beda dari binary ini. Perilaku HW USB/crypto/PMIC/WDT
tidak diputuskan offline. Tidak ada uji perangkat/payload dalam audit ini.
