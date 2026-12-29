# Brutal8 — DA1 boot_to wrap + primitif kedua depth≥4 (29 Des 2026)

Offline read-only, HP tidak disentuh, tanpa PoC/payload siap pakai,
unit brick anonim. Binary: `MT6833_2.bin` sha256
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`
(dihitung ulang, cocok). DA1 file 0x39DC VA 0x200000 len 0x51A18;
DA2 file 0x553F4 VA 0x40000000 len 0x6705C. Semua offset di bawah
disassembly Capstone sendiri run ini. Acuan: brutal7-agent-team
§3.3/§4/§5, brutal7-sisa-binary §2/§4/§5. Sisir 99% sudut ini;
pengecualian eksplisit §7.

**VONIS: gerbang wrap TIDAK tertutup offline, tapi peta gerbangnya
sekarang persis dan dua gerbang lama gugur sebagai penghalang
mutlak. (1) MMU DA1, bila aktif, memetakan SELURUH 0–4GiB RW
(1GiB blok, §2) — tidak ada lubang VA yang memfaultkan cache-clean
CPU di gap; MMU hanya aktif sesudah ram_test pertama, sebelum itu
keadaan warisan preloader. (2) Kontrol aliran tercapai SEBELUM SHA
secara urutan kode: cache-clean 0x2003a8 dipanggil tiap chunk dan
tertimpa pada byte stream 0xC02003A8, jauh sebelum recv selesai/
SHA jalan — balapannya I-cache, bukan SHA. Yang tetap menentukan
dan hanya donor yang memutuskan: decode DRAM ≥3GiB, perilaku DMA
di BootROM/gap 0x0–0x200000, I-cache stale, WDT/sesi ±3GiB.
Keyakinan sampai kontrol aliran tetap rendah (±10–20%, naik sedikit
dari 5–15% karena MMU/gap-VA gugur sebagai penghalang; angka
penilaian, bukan ukur). Primitif kedua depth≥4: TIDAK ADA yang
terbukti (§6).**

## 1. Jalur boot_to terkonfirmasi ulang (fondasi)

- Handler 0x20233C: header 0x10 recv via vtable [r6] 0x202362–6C,
  len=[sp+0x18] (header+8) 0x20236E, `mov.w r0,#0x40000000`
  0x202370, recv(0x40000000,&len) blx [r6] 0x202378–7A, nol clamp.
- Sesudah recv sukses (r0==0, cbz 0x20237E): memset hashbuf
  0x30 (blx 0x200550 @0x2023A8), SHA bl 0x237FA4
  (0x40000000,len,buf,&outlen) 0x2023AC–B6, banding byte-per-byte
  lawan hash tertanam 0x23B740 (literal 0x2024C8) 0x2023DA–E8.
  Mismatch: memset(0x40000000,0,len) blx 0x200550 @0x202416 —
  **memset CPU ini juga membungkus** bila len≥0xC0000000 (nol
  sekuensial melewati 0x0→DA1), tapi hanya tercapai bila recv+SHA
  CPU-read utuh selesai, yang §4 tunjukkan hampir pasti tidak.
  Cocok: susun boot-arg 0x271020/0x271158/0x2713C0, blx
  0x40000000 0x20248E–9C.
- Wrapper recv 0x237AF0: len>0xC → DMA 0x237440; len≤0xC → PIO
  byte 0x2373F8. Jadi len raksasa selalu jalur DMA.
- Recv DMA 0x237440: r4=sisa, r5=buf. Loop: status gate
  bl 0x235FBC cmp #1 0x237454–5A; chunk sb=min(sisa,0xFC00)
  0x237462–70; setup endpoint bl 0x235FE8(ep,buf,sb,0)
  0x237874–88; **cache clean+invalidate blx 0x2003A8(buf,sb)
  0x23748C–92 SEBELUM start** bl 0x235FA8 0x237496–9A; poll
  done-flag [0x277230] 0x23749E–A6, IRQ-status handler
  bl 0x235E60 0x2374A8; aktual=bl 0x235F88 (ldrh [ep+0xC])
  0x2374C0–C2; sisa-=aktual, buf+=aktual 0x2374C6–C8 (32-bit,
  membungkus). Nol clamp buf/sisa, nol cek aktual≤chunk
  (aktual>chunk → sisa underflow, loop lanjut melewati len —
  kelas kepercayaan-HW, bukan host langsung).
- Cache 0x2003A8 (ARM): r2=r0+r1; r0&=~0x3F; loop
  `mcr p15,0,r0,c7,c14,#1` (DCCIMVAC) r0+=0x40 cmp r0,r2 blo
  0x2003A8–BC; DSB 0x2003C4. Chunk yang menyeberang
  0xFFFFFFFF: r2 membungkus kecil, blo langsung gagal sesudah
  ±1 baris — clean parsial, bukan fault dari aritmetika ini.

## 2. Peta memori DA1: MMU/TTBR/fault (gerbang lama DIPUTUSKAN)

- crt0 ARM 0x200000: relokasi bila perlu, SCTLR|=0x1800
  (I-cache+branch-predict, bit M TIDAK disentuh) 0x20006C–74,
  CPACR/FPEXC, sp=0x271000−0x10 (literal 0x2000D0), BSS
  0x270000–0x2773D0 dinolkan (literal 0x2000D4/D8), image
  0x200000–0x251920 (literal 0x2000CC). **Nol tulis VBAR di
  seluruh DA1** (sapu mcr p15: c12 nol situs; SCTLR hanya
  0x200074 + helper 0x200160 + cache-toggle 0x2001B0/0x20020C).
  Fault CPU → vektor warisan preloader/BootROM, isi tidak
  diketahui offline (pengecualian §7).
- MMU init 0x201250, satu-satunya caller ram_test impl
  0x233FA4 @0x233FF6, gerbang flag .data 0x23A174 init=1
  (diverifikasi nilai image), dibersihkan 0x234000 sesudah
  enable — jadi MMU menyala pada ram_test PERTAMA dan tetap
  menyala; boot_to tanpa ram_test sebelumnya = MMU warisan
  preloader (keadaan tidak dibuktikan offline).
- Isi peta (builder 1GiB-blok 0x2010E4, TTBR0 tabel 0x273BC0
  literal 0x201248, TTBCR/PRRR/NMRR di 0x2010A4 yang juga
  membersihkan SCTLR.M sebelum enable 0x201290 orr #1):
  map VA 0x0 ukuran 0x40000000 attr 0 (0x20125A–64);
  map VA 0x40000000 ukuran 0xC0000000 attr 0x1C
  (0x201268–78). Deskriptor blok LPAE low=phys|0x401
  (valid+AF, AP[7:6]=0 RW EL1, PXN/UXN=0) 0x2011CE–FA.
  **Seluruh ruang 32-bit terpetakan RW+exec; tidak ada lubang
  VA.** Konsekuensi: cache-clean CPU atas buf gap/BootROM
  tidak memfault karena translasi (bila MMU aktif); DMA USB
  tidak lewat MMU CPU (nol bukti SMMU di DA1) sehingga peta
  ini tidak menolong/menghalangi DMA — decode fisik yang
  menentukan (§3).
- Stack top 0x271000, heap arena SRAM 0x101000–0x110000
  (warisan brutal7-sisa §2, konsisten literal crt0/BSS),
  global kunci: ctx 0x272D70, 0x2735B4, tabel TTBR 0x273BC0,
  flag DMA 0x277230/0x277234/0x277238.

## 3. Urutan timpa wrap (aritmetika persis)

Offset stream = (target−0x40000000) mod 2^32. Chunk 0xFC00.

| Target | Byte stream | Chunk ke- | Isi/efek |
|---|---|---|---|
| 0x00000000 BootROM | 0xC0000000 (3,000 GiB) | 49.932 | RO; DMA tulis diabaikan/bus-error = gerbang |
| 0x100000 SRAM/heap 0x101000 | 0xC0100000 | 49.948 | heap arena tertimpa data host |
| gap 0x120000–0x200000 | 0xC0120000 | 49.950 | 896KiB tanpa slave? gerbang DMA |
| 0x200000 kode DA1 | 0xC0200000 | 49.964 | crt0/libc mulai tertimpa |
| **0x2003A8 cache-clean** | **0xC02003A8** | **49.964** | **dipanggil chunk berikutnya → kontrol aliran** |
| 0x20233C handler boot_to | 0xC020233C | 49.964 | return-path tertimpa |
| 0x237440 recv loop | 0xC0237440 | 49.968 | loop sendiri tertimpa |
| 0x251920 akhir image | 0xC0251920 | 49.969 | |
| 0x270000 BSS/stack 0x271000 | 0xC0270000 | 49.971 | saved regs/return addr |
| 0x273BC0 tabel TTBR | 0xC0273BC0 | 49.972 | peta MMU jadi data host |
| 0x277230 flag DMA | 0xC0277230 | 49.972 | done/status flag |

Urutan menentukan: kode (termasuk cache-clean yang dipanggil
tiap chunk dan recv loop) tertimpa SEBELUM stack/BSS/TTBR.
Storage tidak tercapai di jalur ini sebelum kontrol aliran —
nol handler storage di DA1 (ledger), dan satu-satunya
penulis storage pra-auth tetap mati ganda.

## 4. Balapan: kontrol aliran sebelum SHA? YA secara urutan

- SHA/memset/lompat hanya jalan bila recv mengembalikan 0,
  yaitu sisa habis persis. Dengan len≥0xC02003A8, DMA melewati
  cache-clean 0x2003A8 di tengah recv; chunk berikutnya
  memanggil blx 0x2003A8 (0x237492) → fetch dari memori yang
  baru ditulis DMA. SHA tidak pernah tercapai kecuali balapan
  ini "kalah" total (di bawah). Jadi gerbang SHA/hash tertanam
  0x23B740 TIDAK relevan untuk kelas wrap — ia hanya menjaga
  jalur len normal.
- Penentu balapan = I-cache. crt0 menyalakan I-cache
  (SCTLR 0x1800); cache-clean+recv-loop adalah kode terpanas
  (dipanggil ±50 ribu kali), sangat mungkin resident. DMA
  menulis memori fisik; DCCIMVAC per chunk membersihkan
  D-cache atas buf, BUKAN I-cache atas 0x2003A8. Bila baris
  I-cache lama bertahan, CPU terus menjalankan kode lama
  sementara DMA lanjut menimpa stack/BSS/TTBR/flag — ujungnya
  crash tak terkendali (return addr/flag tertimpa), bukan
  kontrol bersih. Bila baris tereviksi (tekanan I-cache dari
  jalur IRQ/printf antar-chunk), fetch berikutnya mengambil
  byte host dalam mode ARM (blx alamat genap). Offline tidak
  bisa memutuskan residensi; ini gerbang donor/HW murni.
- D-cache: crt0 tidak menyalakan C-bit; ram_test path
  0x2001B0 mematikan D-cache. Flag/stack yang dibaca CPU
  sesudah tertimpa DMA kemungkinan terlihat apa adanya —
  mempercepat crash, tidak menolong kontrol bersih.
- Chunk penyeberang 0xFFFFFFFF: alamat DMA register + count
  0xFC00 menyeberang batas 4GiB; perilaku controller
  (wrap internal vs bus-error) tidak terbukti offline.

## 5. Gerbang status, timeout, sesi

- Status 0x235FBC = baca [0x277234]; diset 1 oleh init USB
  0x236264 (str @0x2362B8), dibersihkan 0 di reset/disconnect
  0x237A78. Normal =1 sesudah init → jalur DMA. Bila ≠1 recv
  jatuh ke PIO byte 0x2374CC (store CPU via 0x2365BC) yang
  juga membungkus pointer tapi store CPU ke gap/BootROM
  memfault/bus-error — jalur PIO bukan penyelamat wrap.
- 0x235E60 = handler status IRQ USB: spin sampai MMIO
  0x11200C00 nonzero (0x235E62–68), bersihkan bit, set
  done [0x277230]=1 (0x235F44–46) bila bit relevan. **Nol
  counter timeout** di 0x235E60 maupun loop recv
  0x23749E–CA; 0x235DD0 di awal recv adalah stub bx lr.
  Host berhenti mengirim = hang selamanya (kelas DoS lama).
- Sesi: 3,002 GiB pada HS realistis 30–40 MB/s ≈ 1,3–1,8
  menit stream tanpa putus (hitungan, bukan ukur). WDT:
  nol pet WDT terlihat di loop recv; apakah WDT aktif dari
  preloader dan periodenya tidak terbukti offline
  (pengecualian §7) — bila WDT <±2 menit tanpa pet, wrap
  mati di tengah DRAM sebelum mencapai 0x0.

## 6. Sisir ulang primitif kedua depth≥4 (taint host)

Metode run ini: recursive descent Thumb sendiri, akar 21
handler DA1 hidup + dispatcher/recv-core + EMI 0x233D68 +
ram_test 0x233FA4; akar DA2 4 handler pra-SLA
0x40006890/0x400067F0/0x40006950/0x40006F54. BL=callee,
BLX-imm=leaf ARM libc. Batas fungsi aproksimasi (fallthrough
menggelembungkan; situs diverifikasi konteks manual).
Libc teridentifikasi pola argumen: DA1 memset 0x200550,
memcpy 0x200440, strlen 0x209C6C; DA2 memset 0x40010D6C
(r1=0 di situs), memcpy 0x40010C5C.

- **DA1 depth≥4 memset/memcpy: semua len konstanta**
  (0x5C/0x78/0x40/0x3000/0x3C00/0x4000; situs 0x203AAE–
  0x20446C klaster printf/EMI) kecuali dua:
  (a) memset 0x20409E len r5=[ctx+8]>>1 dengan alloc
  malloc(r5) 0x204070 persis sama — konsisten, ctx internal
  EMI, bukan host. (b) memcpy 0x20418A len=strlen(r5),
  r5=buffer malloc 0x3000 terisi memcpy 0x3000 dari hasil
  baca storage (vtable [sl] 0x2040B4/0x2040EC, magic cek
  0x204106–18), dest=arg0+8 yang di-memset 0x40 saja
  0x20417A. **Kandidat overflow nyata tapi taint STORAGE,
  bukan host**: string storage tanpa NUL dalam 0x3000 →
  strlen+memcpy melewati dest (dan strlen melewati alloc).
  Host hanya memicu (caller tunggal 0x20447E); isi dari
  partisi unit sendiri. Mati sebagai primitif pra-auth host;
  dicatat agar tidak ditemukan ulang sebagai "baru".
- **DA2 depth≥4 memset/memcpy: mati.** Bignum limb
  (0x400471D4–0x400474FC, len=limb<<1 alloc-matched), OAEP
  konstanta/clamp (0x20/0xDF, min(len,0x20) 0x400483A4;
  memset 0x4004840A len=[r8] out-len caller tetap, gerbang
  r4==0x100 0x400483F8), calloc 0x40011076 len=alloc,
  RSA 0x40043604 len=modulus caller SLA tetap. Nol len/index
  host tanpa clamp.
- Index/TBB depth≥4: pola sama brutal7-sisa §4–5 (cmp/bhi
  sebelum TBB), tidak ditemukan situs baru run ini;
  store-register depth≥4 didominasi DRAMC accessor
  ber-range-check (ledger B7) + limb mpi. Tidak dibuka ulang
  tanpa bukti baru.

**Vonis primitif kedua: tidak ada yang terbukti. Satu-satunya
kandidat bertahan tetap boot_to wrap (§1–5); temuan samping
storage-strlen 0x20418A bukan jalur host.**

## 7. Pengecualian eksplisit (tidak diklaim)

- Decode DRAM fisik: RAM <3GiB / alias / fault di atas ukuran
  fisik membunuh sebelum wrap; ukuran RAM unit brick dan
  decode MT6833 di atas DRAM tidak dibuktikan dari binary ini.
- DMA tulis ke BootROM 0x0 dan gap 0x120000–0x200000:
  diabaikan vs bus-error/hang; chunk menyeberang 0xFFFFFFFF.
- I-cache residensi cache-clean/recv-loop (§4); keadaan MMU/
  VBAR/WDT warisan preloader; fault handler warisan.
- Closure descent aproksimasi; blx-register vtable tidak
  diikuti selain yang diresolusi manual; pasca-SLA DA2/LK
  tidak diaudit. Build unit brick bisa beda dari acuan.
- Nol uji perangkat/payload. Diskriminator donor termurah
  tetap ledger lama (len sedikit di atas DRAM fisik donor,
  amati DMA error vs lanjut, tanpa payload) — keputusan lapangan,
  jangan unit brick/HP satu-satunya.

## 8. Audit vs ledger

- KONFIRMASI: boot_to basis+len host tanpa clamp, chunk
  0xFC00, cache-clean per chunk, SHA sesudah recv, memset
  mismatch, depth≥4 mati (brutal7-sisa §4–5).
- BARU: peta MMU DA1 penuh 0–4GiB RW + syarat ram_test
  pertama (flag 0x23A174=1); nol VBAR DA1; urutan timpa
  persis + kontrol aliran sebelum SHA via cache-clean
  0x2003A8 @stream 0xC02003A8; status gate = flag init USB
  [0x277234] + fallback PIO; 0x235E60 IRQ handler tanpa
  timeout; memset mismatch ikut membungkus; storage-strlen
  0x20418A (taint storage, bukan host).
- GUGUR sebagai penghalang mutlak: "gap VA memfaultkan
  cache-clean" (peta penuh), "SHA menjaga wrap" (kontrol
  aliran mendahului SHA). Tetap hidup sebagai gerbang:
  decode DRAM, DMA gap/BootROM, I-cache, WDT/sesi.
- Keyakinan: kode/urutan tinggi; sampai kontrol aliran
  ±10–20% (penilaian). Probabilitas unbrick gratis
  keseluruhan tidak digeser hanya dari offline ini.
