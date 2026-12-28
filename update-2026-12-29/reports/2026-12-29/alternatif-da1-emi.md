# Alternatif gratis: lead parser EMI cmd_init_dram DA1 — gali dalam (29 Des 2026)

Offline/read-only. HP tidak disentuh, tidak ada payload dibuat/dikirim,
tidak ada tool berbayar dibypass. Ini penilaian mekanisme + peluang.

Bahan: `da1_region.bin` 334360 B sha256 `df464021…749c8` (DA1 kontainer
terbukti P661N, muat `0x200000`, VA = off + `0x200000`), disassembly
Capstone sendiri run ini + laporan bedah-28des jalur-1/jalur-4 +
skrip angr lama 29 Nov (`rea-cases/da2-sla-re/work/angr/t1_initdram.py`,
`t2_parser.py`, hasil CONFIRMED-SYMBOLIC tercatat di memori).

## Vonis ringkas

Bug-nya **nyata** (dua cacat), tapi **tidak terlihat jalan ke kontrol
aliran/tulis terkendali**, dan secara struktur **tidak menyentuh SLA
DA2**. Hasil realistisnya crash/hang sesi DA1 (DoS), pulih dengan sesi
baru. Peluang lead ini jadi bypass gratis: **rendah, perkiraan <2%**
(penilaian, bukan pengukuran), jauh di bawah angka full-free gabungan
±10–18% dari laporan 28 Des — lead ini bukan penyumbang utamanya.

Alasan struktural terpenting: host **sudah boleh** mengirim blob EMI
legit berisi record yang sama lewat jalur normal. Parser OOB tidak
memberi kontrol data baru; ia hanya membaca heap di luar blob. Dan
satu-satunya overflow tulis (malloc wrap) diblokir urutan kode:
`memset` raksasa jalan **sebelum** `recv` blob.

## 1. Mekanisme persis

Handler `cmd_init_dram` VA `0x202744` (major `0x1000A`, pra-auth,
sebelum `cmd_boot_to`):

1. `recv` 4B `len` host (`blx [r6]` di `0x202772`), simpan `r5`.
2. `malloc(len)` `0x2097b4` → allocator core `0x20967c`.
   NULL → error print + hang loop `0x202792` (tidak kembali).
3. `memset(buf, 0, len)` (veneer `0x200550`), **len mentah host**.
4. `recv(buf, &len)` kapasitas = len; transport menolak paket >
   kapasitas (clamp jalur-1 §2.2), status return diabaikan handler.
5. Tanpa cek `len >= 0x70`: baca `emi_count = *(u32*)(buf+0x6c)`
   (`ldr r2,[r4,#0x6c]` `0x2027b0`, `ldr r7,[r4,#0x6c]` `0x2027c0`),
   `hash_id` dari `buf+0x12` via `0x209d08` (`0x2027bc`).
6. Panggil vtable tetap `0x238f70` (literal `0x20285c`):
   `vtable[0]=0x233d69` parser EMI
   `(buf+0x70, emi_count, hash_id, len-0x70)` (`blx r4` `0x2027d0`).
   `len-0x70` underflow bila len<0x70 — tetapi argumen ke-4 ini
   **tidak pernah dipakai parser sebagai batas** (lihat §2).
7. Sukses (return 0): set flag struct global `0x271140+0x18=1`,
   panggil `vtable[2]=0x233e65`. Buffer **tidak pernah di-free**
   (leak per panggilan). Return status ke dispatcher; status error
   serius melatch sesi DA1 (jalur-1 §1.1), hanya shutdown/devctrl
   tersisa. Crash/hang = sesi mati, ulangi dari preloader.

### Cacat A — OOB read parser (len kecil / count besar)

Parser `0x233d68`: satu-satunya cek adalah
`emi_count <= *(0x23a178)` = **30** (`cmp r1,r3; bhi` `0x233d74`,
literal `0x233e1c`→`0x23a178`, nilai image 30). Lalu dump-loop
membaca word demi word `ldr r1,[r7,r4]` `0x233db0` sampai
`count*0x54` byte (`muls r5,r1,#0x54` `0x233d7c`) — tanpa
membandingkan ke `len-0x70`. `hash_id` harus 0 atau `0x34`
(`0x233dec`–`0x233e06`), selain itu error `0xc0040050`.
Lolos → tail-call apply `0x233ce0(buf+0x70, count*0x54, flag)`:
simpan pointer/panjang ke global, panggil init DRAM `0x230870`
yang memprogram EMI/DRAMC dari record (string `decode_emi_info`,
`update_emi_setting` di biner).

Jadi host bisa membuat parser+apply membaca sampai 30×0x54 =
0x9C0 byte dari `buf+0x70` walau blob yang dikirim jauh lebih
pendek; sisanya isi heap sesudah buffer (metadata chunk/sisa
alloc lama), bukan data host. Ini OOB **read** yang mengalir ke
konfigurasi DRAM, bukan OOB write: di parser sendiri tidak ada
store ke memori dari isi record (hanya log + global pointer/count
di apply). Keyakinan tinggi (disassembly + angr t2 lama).

### Cacat B — integer wrap allocator → memset raksasa

Allocator core `0x20967c`: `r0 = len + 0xc` (`adds r0,#0xc`
`0x209686`), bila `r0 <= 0xb` di-clamp `r0=0xc` (`cmp/it ls`
`0x209688`–`0x20968c`), `+3`, align 4 (`bic r4,r0,#3`).
Untuk `len >= 0xFFFFFFF4`, `len+0xc` wrap ke 0..0xb → clamp →
chunk **0xc byte** untuk permintaan ~4 GB. Freelist heap ctrl
`0x27626c`; chunk sekecil itu hampir pasti tersedia → malloc
sukses mengembalikan pointer chunk kecil. (Angr t1 lama:
`blen=0xFFFFFFF4`, chunk 0xc, memset_len=read_cap=blen —
CONFIRMED-SYMBOLIC.)

Tetapi langkah berikutnya handler adalah `memset(buf,0,len)`
dengan len ~4 GB **sebelum** recv blob. Memset menulis nol naik
dari heap SRAM (`0x27xxxx`) melewati ujung SRAM ke wilayah
unmapped/MMIO → fault/hang jauh sebelum selesai, dan kalaupun
sebagian RAM DA1 (heap/BSS) ternolkan, yang ditulis nol, bukan
data host, dan recv tidak pernah tercapai. Tidak ada len yang
membuat alokasi undersized tapi memset-nya kecil: undersize
hanya terjadi di jendela wrap yang memaksa len ≈ 4 GB.
Keyakinan tinggi untuk aritmetika+urutan; sedang untuk perilaku
fault persisnya (peta memori/fault handler DA1 tidak dibedah).

Len besar non-wrap (>heap tersedia): malloc NULL → hang loop.
Len moderat: alokasi sah, recv terclamp transport ke len,
tidak ada overflow. Paket > kapasitas ditolak transport,
payload tertinggal → desync sesi (DoS saja).

## 2. Bisa diarahkan ke kontrol aliran / tulis memori DA1?

Tidak terlihat, tiga penghalang struktural:

1. **Tidak ada tulis dari isi blob.** Parser hanya membaca record;
   apply menyimpan pointer/count; init DRAM memprogram register
   EMI/DRAMC dari field record — itu fungsi sah init_dram, host
   memang berhak mengirim record EMI apa pun lewat blob legit.
   OOB tidak menambah hak: record hasil OOB justru *kurang*
   terkendali dibanding blob legit yang lebih panjang.
2. **Tidak ada pointer dari blob yang didereferensi sebagai kode.**
   Vtable `0x238f70` tetap di rodata; `blx` handler memakai
   literal itu, bukan isi heap. Buffer tidak di-free → tidak ada
   use-after-free/free-list poisoning dari handler ini. Stack
   handler tidak disentuh blob (heap, recv terclamp len).
3. **Overflow tulis satu-satunya (wrap) tidak terkendali** dan
   terpotong memset-sebelum-recv (§1 cacat B). Nilai tulisnya nol,
   arahnya naik dari heap, berhenti di fault pertama.

Sisa tidak-tahu yang jujur: (a) perilaku fault handler DA1 saat
memset menabrak unmapped — crash bersih, hang, atau kembali?;
(b) apakah init DRAM `0x230870` dan turunannya punya store yang
alamatnya diturunkan dari field record (taint belum ditelusuri
tuntas); (c) layout heap persis saat sesi nyata (isi OOB read
tergantung riwayat alloc sesi itu). Ketiganya tidak mengubah
vonis tanpa bukti baru: (a) paling banter DoS, (b) kalaupun ada
adalah permukaan init_dram legit secara umum, bukan khusus lead
OOB ini.

## 3. Hubungan ke SLA DA2

Nol langsung. SLA ada di DA2 (`sla_verify` `0x40010a4c` region
DA2, jalur-4), yang hanya dimuat sesudah `cmd_boot_to` memeriksa
SHA-256 DA2 terhadap hash tertanam DA1 `0x23b740`. Lead EMI
hidup di DA1 sebelum itu. Secara teori kompromi DA1 penuh
(eksekusi kode host di DA1) memang akan meruntuhkan semuanya —
DA1 adalah stage tepercaya yang memeriksa hash DA2 — tetapi
lead ini tidak memberi eksekusi itu (§2). Crash DA1 tidak
mengubah apa pun persisten: preloader tetap hidup, sesi DA baru
memuat DA1 bertanda tangan yang sama, tidak ada counter/latch
persisten yang teramati. Satu percobaan per sesi bila latch/crash,
tetapi sesi bisa diulang tanpa batas yang diketahui.

## 4. Syarat sesi

Pra-auth penuh: major `0x1000A` terdaftar tanpa syarat di DA1
(jalur-1 §1.2), jalan sebelum boot_to, tanpa SLA/EMSG. Syarat
praktis hanya sesi DA1 hidup (preloader → send DA1 lolos DAA,
sudah terbukti di P661N). Tidak ada syarat satu-kali persisten;
yang ada latch error per sesi dan hang yang memaksa power-cycle/
sesi ulang. Ini membuat lead ini *mudah dicoba* tetapi hasilnya
tetap DoS — kemudahan akses bukan nilai bypass.

## 5. Uji offline termurah berikutnya

Semua offline, urut nilai/biaya:

1. **Taint scan apply+init DRAM** (`0x233ce0` → `0x230870` →
   `decode_emi_info`/`update_emi_setting`): cari store yang
   alamat/nilainya diturunkan dari field record. Menutup
   tidak-tahu (b). Statis, biner sama, ±satu sesi bedah.
2. **Emulasi Unicorn handler utuh** dengan peta SRAM realistis
   (heap ctrl `0x27626c`, BSS, stack): jalankan len wrap dan
   len<0x70, catat alamat fault pertama memset dan apakah ada
   store ke stack/registry sebelum fault. Menutup (a) sejauh
   peta memori diasumsikan benar.
3. **Angr lanjutan dari skrip lama** (`t1/t2`): buktikan tidak
   ada path dari count/record ke `blx`/store alamat host —
   query reachability, bukan sekadar OOB read yang sudah terbukti.

Uji perangkat tidak direkomendasikan dari lead ini: hasil yang
diramalkan kode adalah hang/crash sesi, dan itu tidak membedakan
apa pun yang belum diketahui dari biner.

## Fakta / inferensi / tidak tahu

- **Fakta (tinggi):** urutan handler, tanpa cek len≥0x70, parser
  cek count≤30 saja dan abaikan argumen panjang, wrap allocator
  len≥0xFFFFFFF4→chunk 0xc, memset sebelum recv, vtable tetap,
  buffer tidak di-free, hash DA2 di DA1, SLA di DA2.
- **Inferensi (sedang-tinggi):** memset wrap fault/hang sebelum
  recv tercapai; isi OOB = heap tak terkendali; sesi bisa diulang
  tanpa batas persisten.
- **Tidak tahu:** fault handler DA1, taint store init DRAM,
  layout heap sesi nyata, peluang angka <2% (penilaian).

## Kesimpulan buat alternatif gratis

Lead EMI ini **bukan alternatif gratis yang realistis** untuk
unbrick P661N: bug nyata, primitif tidak ada, SLA tidak tersentuh.
Nilai risetnya menutup satu gerbang tersisa jalur-1 dengan vonis
lebih tajam dari "belum dibedah": sudah dibedah, hasilnya DoS.
Alternatif gratis lain tetap seperti vonis 28 Des: tidak ada yang
terbukti; EMSG replay hanya sesudah auth sah seunit (jalur-4).
