# Brutal-3 sudut 1: flag DMA DA2-FIFO — TUTUP: flag=1, FIFO MATI

Offline murni, HP tidak disentuh, tanpa PoC/uji perangkat.
Unit/bahan: Itel P55 5G P661N MT6833, `MT6833_2.bin`
sha256 `fd05df0a…3d02` (dihitung ulang sesi ini).
DA1 off 14812 len 334360 VA=off+0x200000; DA2 off 349172 len 421980
VA=0x40000000+off (header file 0xA8: off/len/load 0x40000000/
len−0x100; 256B terakhir signature). Semua offset di bawah = offset
region DA2 kecuali disebut DA1. Metode: disassembly Capstone
Thumb-2/ARM sendiri + scan literal/BL menyeluruh region.

## 0. Vonis

**MATI. Flag DMA `0x4006C7F0` = 1 saat pra-SLA sesi normal USB,
keyakinan 99% untuk binary ini.** Jalur FIFO bulk tanpa clamp
0x42690 tidak terjangkau; recv bulk selalu mode DMA, sama seperti
DA1 (brutal2 B5). **Koreksi brutal2 §3.3/C3**: vonis "hidup
bersyarat" gugur — brutal2 melewatkan satu pemanggil switch-speed
via ops-struct di init kmain (0x11624, §3 di bawah). C3 turun kelas
menjadi TT-mati; sisa kepercayaan count-aktual DMA (§6) kelas TI
yang sama dengan B4, bukan lubang baru.

Rantai penentu satu baris: crt0 nol-kan BSS (flag=0) → kmain
chan-init usb-init(0) → kmain 0x11624 switch(4,0) → setter 0x41428
tulis flag=1 → baru thread bootstrap2 (registry pra-auth + SYNC +
dispatcher) dibuat. Tidak ada penulis pengosong yang terjangkau
pra-SLA sesudahnya (§2–3).

## 1. Entry/crt0 DA2 + BSS

- DA1 `cmd_boot_to` (DA1 off 0x233C, diverifikasi ulang): recv blob
  ke 0x40000000 (0x2370), verifikasi hash 0x237FA4, gagal →
  memset 0x40000000; sukses → susun boot-arg, `blx 0x40000000`
  (0x248E–0x249C). DA1 tidak menulis flag DA2 (literal 0x4006C7F0
  nol di region DA1) dan tidak relevan: crt0 DA2 menimpa sesudahnya.
- Entry DA2 off 0 = vector table ARM; reset `b 0x24`. crt0 0x24:
  simpan boot-arg r0 ke 0x40000020; bila load-base ≠ 0x40000000
  salin image ke 0x40000000..0x40066F5C lalu `bx 0x4000005C`;
  set stack semua mode 0x40068F80; salin .data
  0x40064B80..0x40066F5C (src=dst, no-op); **nol-kan BSS
  0x40066F60..0x400769C0** (loop `str 0,[r0],#4` 0xD4–0xE8,
  literal pool 0x11C/0x120); enable FPU; `blx 0x40000C18` (kmain
  Thumb). Jadi BSS di-nol-kan **DA2 sendiri**, bukan DA1.
- Flag 0x4006C7F0 ∈ BSS ⇒ nilai awal 0 terbukti, bukan inferensi.
  .data 0x40064B80..0x40066F5C; stack awal di dalam rentang BSS.

## 2. Semua penulis flag 0x4006C7F0 (enumerasi menyeluruh)

Scan literal u32 = 0x4006C7F0 di seluruh region DA2: **tepat 3**,
sama temuan brutal2, diverifikasi ulang:

| Literal | Fungsi | Akses |
|---|---|---|
| 0x41194 | getter 0x4118C | baca saja (`ldr r0,[r3]; bx lr`) |
| 0x41480 | setter 0x41428 | `str 1,[flag]` 0x4147C (r5=1); early-return bila sudah 1 (0x4142E–32); sebelumnya setup DMA endpoint 1..4 (0x413EC/0x40FD0/0x41324/0x413A0, struct EP strb/strh 0x2000) |
| 0x42C58 | usb-init 0x42C18 jalur r0≠0 | `str 0,[flag]` 0x42C3E (r4 hasil countdown=0) lalu `bl setter` 0x42C40 ⇒ net 1 |

Jalur alamat lain ditutup:

- BL/BLX langsung ke setter 0x41428 di seluruh region (decode semua
  halfword): hanya 0x42C40 (usb-init) dan 0x42C86 (switch case 4).
  Switch 0x42C5C/usb-init 0x42C18/chan-init 0x6F94: nol BL langsung,
  hanya via pointer ops-struct (§3).
- Base+offset: scan semua `ldr Rt,[pc,#imm]` yang literalnya ∈
  [flag−0xFFF, flag] + store `[Rt,#delta]` sesudahnya: hanya store
  usb-init yang sudah dikenal. Movw/movt imm16 0xC7F0/0x4006
  (Thumb+ARM): nol. Pointer ke flag/near-flag di .data: nol
  (literal terdekat di .data tidak ada; semua literal
  0x4006Bxxx–0x4006C7xx berada di pool kode).
- Model alamat compiler absolut-literal (bukan PIC/GOT): .data
  src=dst di crt0. IRQ/thread lain tidak bisa menyentuh flag tanpa
  salah satu jalur di atas. DMA hardware menulis ke buffer recv
  (heap, §5), bukan ke flag.

Getter dipakai bulk 0x42618 (`cmp #1; bne FIFO 0x426C2→0x42690`)
dan jalur byte putc/getc/send (caller 0x42390/0x423F8/0x42500/
0x425CC). Cacat FIFO sendiri terverifikasi ulang: count register
0x4198C tanpa cap, copy 0x41780 tanpa clamp ke sisa
(0x42690–0x426BA) — cacat laten nyata, tapi gerbangnya flag=1.

## 3. Switch-speed 0x42C5C: semua pemanggil via ops-struct

Ops USB di .data 0x40064CA0: `{+0 usb-init 0x42C19, +4 switch
0x42C5D, +8 recv 0x42CB5, +C send 0x42C95, …}`. Literal basis
0x40064CA0 di seluruh region: tepat 5 situs, semua terpetakan:

| Situs literal | Pemanggil | Panggilan | Kapan |
|---|---|---|---|
| 0x7000 | chan-init 0x6F94 | `[ops+0]` usb-init(0,0,0) 0x6FBA–C2 | kmain init |
| **0x11654** | **0x11624** | **`[ops+4]` switch(4,0)** 0x1162C–34 | **kmain init, pra-SLA** |
| 0x559C | handler 0x540C | switch(3,0) 0x5480–86 | major 0x10007, registry besar pasca-SLA |
| 0x62C8 | handler 0x625C | switch(1,&out) 0x6264–6E | devctrl 0x4000B, pasca-SLA |
| 0x5658 | handler 0x55D0 | usb-init(1,lo,hi) 0x5624–2E | major 0x1000B switch_usb_speed, pasca-SLA |

Switch 0x42C5C: `r0−1` TBB 0..3 → r0=1 query speed (0x419E8,
tulis 1/2 ke [r1]); r0=2 no-op; r0=3 → 0x41548 toggle bit 0x40
MMIO 0x11200001 (bukan flag); **r0=4 → bl setter 0x41428** 0x42C86.
Jadi switch(4,0) di 0x11624 menyetel flag=1. 0x11624 hanya dipanggil
kmain 0xC46 (scan BL: satu caller), tanpa syarat, dan hang-assert
bila switch return ≠0 (switch selalu return 0).

Registry membuktikan tiga handler lain pasca-SLA: registry pra-auth
0x11B68 hanya mendaftarkan major 0x10000→0x4920, 0x10009→0x70B8
(dispatcher devctrl), devctrl 0x40013→0x6890, 0x2000B→0x6950,
0x2000C→0x67F0, 0x40016→0x6F54, 0xE0000→NULL; lalu
`bl 0x4A974` = `movs r0,#1; bx lr` (security wajib, hardcoded build
ini) ⇒ registry besar 0x11888 **tidak** didaftarkan di boot.
Registry besar mendaftarkan major 0x10001..0x1000F (termasuk
0x10007→0x540C, 0x1000B→0x55D0) + devctrl (termasuk
0x4000B→0x625C) dan hanya dipanggil sesudah sla_verify sukses
(0x69D0) atau jalur skip-security yang mati di build ini.
Host pra-SLA tidak bisa memicu switch(1/3) atau usb-init(1);
kalaupun bisa, ketiganya tidak mengosongkan flag (usb-init(1) net
flag=1; switch(3) MMIO saja; switch(1) query saja).

## 4. Urutan init sesi normal lengkap

1. crt0 (§1): BSS=0 termasuk flag; `blx kmain 0xC18`.
2. kmain 0xC18 lurus tanpa cabang host: blx 0x10C5C (arch/boot-arg
   0x58B), bl 0x73E8 (default runtime-params 0x400727D8), bl
   0x11024 (heap init §5), bl 0x11620 (no-op), **blx [0x40064C00]
   chan-init 0x6F94** (0xC32–36): probe [chan+4]=0x42CD5→0x42730
   baca bit6 MMIO 0x11200001; USB ⇒ chan recv/send = ops+8/+C,
   usb-init(0,0,0) ⇒ jalur r0=0: nol-kan speed halfword
   0x40074AF0, bl 0x422E8 init controller/endpoint (satu-satunya
   caller), flag tidak disentuh (masih 0, tapi dispatcher belum
   jalan dan SYNC belum dikirim — host belum bisa memicu recv).
   UART ⇒ chan UART exact-length, flag tak relevan.
3. **bl 0x11624** (0xC46): bl 0x73E8 lagi, **switch(4,0) ⇒
   setter ⇒ flag=1** + setup DMA endpoint. Ini titik flag berubah;
   sesudahnya tidak ada penulis pengosong terjangkau pra-SLA (§2–3).
4. kmain lanjut: timer/monitor, buat thread monitor (stack 0x2000)
   dan bootstrap2 0x1CD1 (stack 0x100000), scheduler 0x10F8.
5. bootstrap2 0x1CD0: cek magic boot-arg 0xFE4A4D42, salin
   DRAM/runtime params, heap-size params menurut DRAM, bl 0x11664
   platform_init (storage UFS/EMMC ops 0x40064D30/0x40064D50,
   security; bukan USB), **bl registry_pra 0x11B68**, bl 0x73C8
   kirim "SYNC" 0x434E5953, bl 0x7160 dispatcher major loop.
   Registry pra-auth siap hanya sesudah flag=1 sejak langkah 3.
6. Negosiasi speed HS/FS tidak menyentuh flag: probe bit MMIO,
   ctrl-init 0x422E8, query switch(1) pasca-SLA. Satu-satunya
   transisi flag pra-SLA adalah 0→1 di langkah 3.

DA1-phase switch_usb_speed (major 0x1000B DA1) tidak terbawa:
flag DA2 di BSS yang di-nol-kan crt0 sesudah DA1 jump, lalu disetel
ulang langkah 3.

## 5. Layout heap + buffer EMSG/all-in-one (hipotetis bila FIFO hidup)

- Allocator first-fit 0x10F18 (malloc 0x11050 align 0, 0x11056
  align-swap; free 0x10FDC). Heap init 0x11024: basis
  **0x400769C0 = akhir BSS persis**, ukuran 0x68000000−0x400769C0 =
  0x27F89640 (literal 0xBB34/0xBB38), satu free chunk awal;
  struct heap 0x4006B834. Chunk: header 0xC {next,prev,size},
  user ptr = chunk+0xC (align 0) / align-up (align 0x80 untuk
  buffer handler), back-pointer magic 'heap' 0x68656170 di ptr−0xC,
  chunk di ptr−8, size di ptr−4. Ukuran chunk =
  align4(size+0xC)+align. Split bila sisa > chunk+0xC.
- Buffer pra-SLA: EMSG handler 0x6950 alloc align 0x80 size
  0x200000 (0x6972–7C, ptr global 0x4006ED48, len-struct 0x400727B8),
  memset, recv kapasitas 2MB; all-in-one 0x67F0 alloc align 0x80
  size 0x800000 (0x681E–24, ptr 0x4006ED4C, flag sekali-pakai
  0x400692E0), recv 8MB, tidak di-free. Chunk masing-masing
  0x20008C/0x80008C; user ptr = chunk+0x80.
- Alamat buffer tidak tetap: first-fit sesudah semua alloc init
  (node registry 0x10×~6 pra + thread stack monitor/bootstrap2
  1MB + alloc platform_init), jadi buffer > 0x400769C0 dan
  sesudahnya: padding 0xC, header free-chunk sisa
  {next,prev,size}, lalu heap kosong tak terinisialisasi.
- Geometri target: flag 0x4006C7F0, latch 0x400692EC, head registry
  major 0x400692E8, ops/chan struct .data — **semua di bawah basis
  heap**, sedangkan overflow FIFO menulis sekuensial ke atas dari
  buffer heap. Jadi sekalipun FIFO hidup, timpa langsung tidak
  mencapai registry/latch/flag/pointer fungsi statis; target
  pertama adalah header free-chunk sisa (korupsi free-list untuk
  malloc berikutnya, mis. temp RSA sla_verify) dan objek heap yang
  dialokasi sesudah buffer. Ini hipotetis murni: gerbang flag=1
  menutup jalurnya, dan tidak ada PoC yang dibangun.

## 6. Sisa yang tidak tertutup offline

- Mode DMA (flag=1): chunk min(sisa,0xFC00) 0x42626–34, setup
  0x411B8, aktual halfword 0x41158, `sisa−=aktual` tanpa clamp
  (0x42684–8E). Aktual > terprogram butuh hardware USB/DMA
  melaporkan count melebihi program — kelas kepercayaan-HW yang
  sama dengan DA1 B4, tidak terputuskan dari binary, tidak ada
  bukti host bisa memicunya. Bukan FIFO dan bukan temuan baru.
- Build DA unit brick bisa beda dari binary ini; vonis mengikat
  binary yang dibedah. Perilaku fault/restart tidak relevan karena
  jalur mati di kode.
- Yang bisa mengubah vonis: bukti binary lain tanpa panggilan
  switch(4) di init, atau log perangkat menunjukkan flag=0 —
  keduanya tidak ada; uji perangkat untuk ini tidak bernilai
  dibanding capture Phoenix.

## 7. Dampak ke peta

Brutal2 C3 "H/BT hidup bersyarat" → **TT mati**; tabel §1 brutal2
perlu koreksi di C3 dan vonis §5 (satu primitif tulis pre-auth
yang hidup tersisa = A5 TXWIN preloader, bukan dua). Kandidat
mekanisme PL-exploit via FIFO DA2 gugur untuk build ini. Penutup
termurah brutal2 (entry/BSS + heap + pemanggil 0x42C5C) selesai
offline di laporan ini; tidak ada gerbang perangkat yang perlu
dibuka untuk sudut ini.
