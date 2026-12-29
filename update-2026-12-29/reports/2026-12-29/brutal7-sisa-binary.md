# Brutal7 Putaran B — sisa binary: depth≥4 closure + fungsi tak terpetakan (29 Des 2026)

Offline murni, HP tidak disentuh, tanpa PoC/uji perangkat.
Pemilik unit brick dianonimkan. Bahan: preloader
`preloader_b_143_8ysh.img` sha256 `44a9722d…717d9`
(VA=file+0x1FFF10, kode 0x201000–0x24F300);
`MT6833_2.bin` sha256 `fd05df0a…3d02`
(DA1 file 0x39DC len 0x51A18 VA 0x200000+off-region;
DA2 file 0x553F4 len 0x6705C VA 0x40000000+off-region).
Acuan dibaca ulang: brutal6-gabungan, brutal5-gabungan,
brutal2-cakupan, brutal3-depth-bignum-heap, plus
brutal3-da2fifo-flag, brutal-preloader-takterpetakan,
fuzz-da1-semua-handler, fuzz-da2-praauth, audit-usb-bawah-da1,
alternatif-da1-emi.
Ledger mati TIDAK didaur ulang tanpa bukti baru:
BOOT_MISC0/USBDL, DA2-FIFO (flag=1), force-BROM, OAEP,
endpoint preloader — semua tetap mati, tidak dibuka lagi di sini.
Target: primitif kedua selain TXWIN dari permukaan host
pra-auth yang belum baris-per-baris, terutama depth≥4.

## Metode run ini (baru)

Recursive-descent Capstone Thumb sendiri dari akar host
pra-auth, bukan sampling libc seperti brutal3:
- Preloader akar: handshake 0x227EE4, usbdl 0x208930,
  parser mode 0x22A854, IRQ 0x2445C8, polling 0x24542C,
  init USB 0x245060, callback 0x245588/0x2455E4/0x245538.
- DA1 akar: 21 handler hidup depth0 (sram_write_test
  0x202E74 DIPANGKAS, mati ganda) + dispatcher/recv-core
  + target vtable dikenal EMI parser 0x233D68 dan
  ram_test impl 0x233FA4 sebagai depth1.
- DA2 akar: 4 handler pra-SLA + sentinel + 2 dispatcher
  + recv inti 0x4000729C + USB recv/send bawah
  0x40042CB4/0x40042C94 + get_random 0x40010974 depth1.
- BL = callee Thumb; BLX-immediate = leaf ARM libc
  (memset/memcpy/div, tidak di-descent sebagai Thumb —
  kesalahan mode ini yang membuat scan awal DA2 sampah);
  blx register diinventaris, tidak diikuti (target dari
  struct/vtable tetap, diresolusi manual per kelompok).
- Batas fungsi aproksimasi descent: fungsi tumpang tindih
  (entry fallthrough) membuat hitungan instruksi per fungsi
  batas atas; angka unik instruksi closure yang dipakai.
- Sapu pola depth≥4: blx-reg, TBB/TBH, sub sp reg,
  store indeks-register, load tabel indeks, udiv/sdiv,
  call memcpy/memset/memmove/strlen/memcmp/strncmp/
  printf/puts/sprintf/strtol pada alamat libc dikenal.
  Setiap pola yang hidup diperiksa manual konteksnya
  (§2–§5); pola tanpa konteks host tidak divonis dari
  hitungan saja.

## 1. Closure depth≥4: angka (baru, menggantikan TI A12)

| Binary | Closure | Instruksi unik | Depth≥4 | Pola depth≥4 |
|---|---|---|---|---|
| Preloader | 327 fungsi | 20.859 | 149 fungsi (d4:57 d5:38 d6:19 d7:6 d8:6 d9:11 d10:6 d11:5 d12:1) | printf 320, memcpy 31, memset 24, strlen 19, load-tabel 27, store-reg 14, blx-reg 22, TBB 3, TBH 1, memmove 2, memcmp 3, strncmp 2, sub-sp-reg 0, udiv 0 |
| DA1 | 371 fungsi | 42.827 | 301 fungsi (d4:13 d5:56 d6:106 d7:102 d8:22 d9:2) | store-reg 226, load-tabel 124, blx-reg 22, TBB 16, strlen 7, memcmp 2 — didominasi stack DRAMC via EMI (§4) |
| DA2 | 181 fungsi | 7.551 | 101 fungsi (d4:14 d5:18 d6:30 d7:29 d8:10) | load-tabel 19, store-reg 17, blx-reg 3, TBB 3, sub-sp-reg 0 |

Koreksi angka lama: brutal3 A12 closure 197/depth≥4 62
adalah subset BL-saja dari 9 akar tanpa callback/assert/
log; descent penuh 327/149. DA1/DA2 depth≥4 sebelumnya
belum pernah dienumerasi sebagai closure (hanya heap/
bignum/handler) — sekarang terenumerasi. DA1 closure
besar bukan permukaan baru: 301 fungsi depth≥4 hampir
seluruhnya turunan satu akar cmd_init_dram→EMI→DRAMC
kalibrasi + mesin printf + SHA (§4).

Kelompok depth≥4 per binary (klasifikasi §2–§5):
- Preloader: log/devmsg+printf (0x22BE80, 0x2297E8,
  0x23EAD8), GPT/partisi/UFS (0x224584, 0x223DDC,
  0x235070, 0x206D44, 0x2066F0), PMIC tabel (0x237CC0,
  0x23231C), HW crypto/SHA (0x24CEF4, 0x24D944),
  DRAMC/UFS-PHY dalam (0x22DBFC→0x22FB58→0x22EA7C d10-12).
- DA1: DRAMC kalibrasi (EMI), printf engine
  (0x203CFC/0x203A30), SHA (0x238418), PMIC shutdown,
  malloc/free, ram_test.
- DA2: bignum mpi (d5–8, sudah brutal3), OAEP/MGF1
  (0x400483B0 d4), printf engine (0x40049904 d6),
  USB controller driver (0x40040F24 d5, TBB 0x40041504),
  UART (0x400123E0 d4).

## 2. Kandidat primitif kedua: tulis-sekuensial wrap DA1 (BERSYARAT LEMAH, baru dianalisis)

Dua jalur tulis-sekuensial pra-auth DA1 yang ledger lama
vonis "DoS/crash" tanpa aritmetika wrap + peta alamat.
Dianalisis ulang dengan peta mblock preloader sendiri:
tabel 0x267EB0 {addr,size,name}: `sram` 0x100000+0x20000,
`cache share` 0x200000+0x80000, `dram buf` 0x48F00000,
`LK` 0x48200000+0x400000. Layout DA1 dari crt0 ARM
0x200000: image 0x200000–0x251920, BSS 0x270000–0x2773D0,
stack top 0x271000, heap arena 0x101000–0x110000
(0xF000=60 KiB; koreksi brutal3 "960 KiB" dan
alternatif-emi "heap 0x27xxxx" — 0x27626C itu struct
kontrol heap di BSS, arena-nya 0x101000, literal
0x2097AC/0x204B44–48).

### 2a. cmd_boot_to len wrap (host-data, DMA)
- Fakta kode: header len host tanpa clamp DRAM, recv
  bulk DMA chunk min(sisa,0xFC00) ke buf naik
  (`buf+=aktual; sisa-=aktual` 0x23745C–0x2374CA),
  basis tetap 0x40000000, kapasitas transport = len
  itu sendiri. Pointer buf 32-bit: len ≥0xC0000000
  membuat buf membungkus 0xFFFFFFFF→0x00000000 sesudah
  ±3 GiB stream, lalu naik melewati BootROM (0x0),
  sram (0x100000), gap 0x120000–0x200000, kode DA1
  (0x200000), BSS/stack (0x270000), gap berikutnya.
  Isi yang ditulis = data host persis, urutan naik.
- Gerbang yang belum terputuskan offline (penentu):
  (i) decode DRAM: RAM unit ≥3 GiB membuat
  0x40000000–0xFFFFFFFF seluruhnya DRAM sah, wrap
  bersih; RAM lebih kecil / decode alias / fault di
  atas ukuran fisik membunuh sebelum wrap.
  (ii) DMA tulis ke BootROM/gap 0x120000–0x200000
  (896 KiB) sebelum mencapai kode DA1: bus-error/
  hang DMA = mati; default-slave abaikan = hidup.
  (iii) balapan DMA vs CPU sesudah kode recv-loop
  tertimpa; payload harus menghentikan DMA sendiri.
  (iv) volume ±3 GiB USB HS = orde menit–puluhan menit
  sesi tanpa putus, latch/timeout host-tool.
- Vonis: **hidup bersyarat lemah** sebagai kelas
  primitif (tulis host-data sekuensial membungkus),
  keyakinan rendah (±5–15% sampai kontrol aliran;
  angka penilaian, bukan ukur). Bukan bukti baru bahwa
  ia bekerja — bukti barunya hanya aritmetika+peta yang
  menunjukkan ledger "crash unmapped" belum menutup
  kasus RAM≥3 GiB. Donor-only, jangan unit brick
  (sesi 3 GiB + risiko state), diskriminator termurah
  di donor: len sedikit di atas batas DRAM fisik donor
  dan amati DMA error vs lanjut, tanpa payload.
  Tanpa donor, gerbang (i)/(ii) tidak terputuskan.

### 2b. cmd_init_dram memset wrap (nol, CPU store)
- Fakta: len≥0xFFFFFFF4 → chunk 0xC, memset(buf≈0x101xxx,
  0, len) naik sebelum recv. Peta §2: sram bank berakhir
  0x120000, gap 0x120000–0x200000 sebelum kode DA1.
  CPU store ke gap = data abort (bukan DMA abaikan),
  jadi nol tidak mencapai kode/BSS kecuali fault handler
  DA1 melewati alamat fault (belum dibedah, §6) atau
  gap ternyata alias SRAM (bertentangan tabel mblock).
- Vonis: **mati bersyarat peta** (keyakinan sedang-tinggi),
  lebih lemah dari 2a karena store CPU + nilai nol +
  gap sebelum target. Sisa 1%: perilaku fault handler.

## 3. Preloader depth≥4 per kelompok — MATI (kecuali TXWIN lama)

Pola depth≥4 diverifikasi konteksnya; hitungan mentah
mengandung false-positive literal-pool di descent tumpang
tindih (mis. store-reg 0x22EBF4/0x22EBFC sesudah
`pop {pc}` 0x22EBE4, 0x231310 di literal pool) — situs
seperti itu dibuang, bukan divonis.

- **GPT/partisi (D2/D3 ditutup)**: host memicu via
  cmd 0x95 dramtest→proinfo→0x2347A8→0x224584 lookup→
  GPT parser 0x224374 (d5) + UTF16 0x223DDC (d5).
  UTF16 baris-per-baris: loop i<0x23, baca halfword
  src[i], tulis dst[i] (0x223DEA–0x223DF6), NUL di
  dst[i≤0x23]; cabang high-byte memcpy tetap 0x23 +
  NUL dst[0x23] (0x223DFE–0x223E06). Dst caller
  0x224236 = field nama struct partisi stride 0x50
  (0x22420C–0x22422E), muat 0x24. Input storage,
  batas terbukti. **D3 BT→TT mati.**
  TBH 0x23540E: indeks `cmp #0x20; bhi` keluar
  (0x235408–0x23540E) terikat. blx 0x223D56 = ops
  storage [ctx+0x2C] dari struct internal, argumen
  partisi internal. Store-reg 0x22425A/0x223DF0/
  0x223F96 = field GPT ke struct dengan offset loop
  terikat jumlah entri (parser D2 lama).
- **UFS descriptor/block (d4–8)**: 0x2066F0 block-read
  blx ops storage (0x2067D4/0x206872/0x2068C6, pointer
  dari struct device), memcpy chunk ter-clamp
  blocksize+sisa 64-bit (brutal3, diverifikasi ulang
  situs 0x2067E4/0x2068D6). 0x206D44/0x206B94
  descriptor: memcpy 0x20 tetap, strlen+clamp ≤3
  (0x206E2E), memcmp 4 (0x206DE0/0x206E0A), load-tabel
  0x206D7C/0x206BDA indeks loop descriptor internal.
  0x207068: struct stack 0x20 di-memset, field
  dibanding konstanta, byte di-mask 0xF sebelum pakai
  (0x2070AE–0x2070B2). Input respons UFS unit sendiri,
  bukan host. **Mati, keyakinan sedang-tinggi.**
- **PMIC/charger (d4–6)**: 0x237CC0 baca reg tetap
  0xA16/0x150/0xC/0xE via 0x2379F8/0x237A98, ubfx bit
  ke global, printf literal; caller USB-init
  0x2458B4 r0=0. Tabel 0x23231C/0x231E9C load-tabel
  indeks reg internal. blx 0x23D39E/0x23D320 =
  callback PMIC ops struct. Host hanya memicu,
  nilai reg dari PMIC. **Mati** (primitif 0xc7 sendiri
  ledger lama, tidak dibuka ulang).
- **HW crypto/SHA (d4–5)**: TBB 0x24D110 indeks
  `cmp #3; bhi` (0x24D10C–0x24D110) terikat; operand
  load 0x24D944/readback 0x24D9D2 count tetap
  (brutal3 A14). **Mati.**
- **Log/mblock (d4–5)**: mblock_alloc 0x22C43C→
  0x22BE80, caller host-terjangkau 0x240BE0 (prep
  download), 0x23C4DC, 0x23A4E6-an dengan nama/ukuran
  tetap. Nama: strlen di-clamp 0x7F sebelum memcpy
  (0x22C266–0x22C27E, `cmp #0x7f; bgt`→0x7F), NUL
  eksplisit 0x22C2B4/0x22C2C0. Memmove kompaksi tabel
  0x22C3A0 len=0x18*(count−idx)−0x18 dari state
  mblock internal; host tidak menulis count/idx,
  hanya bisa memicu alloc berulang ukuran tetap —
  batas jumlah alloc tidak dibuktikan baris-per-baris
  (pengecualian §7), kelas DoS/korupsi tabel DRAM
  sendiri bila count jenuh, bukan primitif pra-auth
  terbukti. Log-store 0x2296B0: header tetap 0x34,
  tulis expdb (brutal4 N2 mati). Printf depth≥4
  320 situs: format literal (brutal3 sampling 94 +
  pola sama; %s host hanya meta-auth OOB-read lama).
  **Mati sebagai primitif kedua.**
- **DRAMC/UFS-PHY dalam (d8–12)**: 0x22DBFC→0x22FB58/
  0x230216→0x22EA7C/0x22FA98→0x22ECE0→0x231268,
  blx 0x230052/0x2306AE callback kalibrasi struct,
  store tabel kalibrasi loop counter internal,
  polling status MMIO dengan timeout counter
  (0x2312D2–0x2312EC). Dipicu parameter tetap
  proinfo/storage; input HW. Tidak baris-per-baris
  seluruhnya (pengecualian), pola berisiko yang
  terverifikasi bersih. **Mati bersyarat sampling.**

## 4. DA1 depth≥4 — MATI kecuali kandidat §2

- **EMI/DRAMC (273 dari 301 depth≥4)**: closure EMI
  sendiri 280 fungsi. Accessor DRAMC unik 1.573 situs
  bl 0x234368/0x2343A8/0x2341D0 di closure pra-auth;
  offset r1 pada jendela 0x24 byte sebelum situs:
  literal pool 510, r1+konstanta (channel-shift) 786,
  mov dari register konteks 176, lain-lain kecil;
  nol situs r1 dimuat langsung dari buffer record
  host. Accessor sendiri cek range offset
  0x40000–0xD0000 (`sub #0x40000; cmp #0x90000; bhs`
  0x234376–0x23437E dan padanannya) sebelum translasi
  channel [ctx+3]/[ctx+0x70]. Ini memperluas B7
  brutal3 (sampling 146 situs) ke enumerasi situs
  unik penuh; taint nilai timing dari config probe/
  internal tetap kelas konfigurasi-DRAM-sah.
  **B7 mati, keyakinan naik sedang-tinggi→tinggi
  untuk kelas store-beralamat-record.**
- **Printf engine (d4–6)**: 0x203E0C/0x203CFC/
  0x203A30 tumpang tindih, blx ip/r3 = putc callback
  struct (0x204554/0x2040B4/0x2040EC), strlen atas
  string format/argumen internal, memcmp 0x209DB0
  nama internal. Host mengendalikan nilai argumen
  handler (struct shutdown/set-*), bukan format/
  panjang. **Mati.**
- **SHA/boot_to (d4–8)**: 0x237FA4→…→0x238418/
  0x238510, TBB 0x2385D0 indeks terikat pola crypto
  bersama (cmp/bhi sebelum TBB, sama §3/§5).
  Panjang hash = len host (kandidat §2a di recv,
  bukan di SHA). **Mati di SHA.**
- **Shutdown/PMIC, ram_test, malloc/free**: vtable
  tetap, clamp ram_test lama, heap brutal3.
  sram_write_test dipangkas dari closure (mati
  ganda); turunan storage-write-nya (0x2046A8-an)
  TIDAK dihitung permukaan hidup. **Mati.**
- Fault handler DA1: nol string abort/fault,
  nol penulis VBAR di closure; MMU helper 0x2010A4
  (TTBR 0x273BC0, bic SCTLR) — keadaan MMU saat
  handler jalan tidak dibuktikan run ini, masuk
  gerbang §2. **Pengecualian eksplisit.**

## 5. DA2 depth≥4 — MATI

- **Bignum/OAEP/MGF1 (d4–8)**: enumerasi penuh
  sekarang 0x400483B0 decoder d4, mpi 0x40047148–
  0x4004813C d5–8, store/load limb indeks alokasi
  (brutal3 C7). Pola store-reg 17/load-tabel 19
  seluruhnya limb mpi + USB di bawah. **Mati.**
- **USB controller driver (d4–8)**: recv bulk
  0x40042604→0x40042264→0x40041C34→0x40040F24
  (blx r3 0x4004222C ops endpoint struct) →
  0x40041504 TBB indeks `cmp #3; bhi`
  (0x40041504–0x40041508) terikat, endpoint struct
  stride tetap; 0x40041E88 blx callback struct.
  Ini di bawah recv yang flag DMA=1 (ledger mati,
  tidak dibuka): tidak ada clamp-gap baru, count
  aktual DMA tetap kepercayaan HW kelas B4.
  **Mati sebagai primitif baru.**
- **Crypto bersama/printf (d4–7)**: 0x40049814→
  0x40049B30→0x40049904 TBB 0x40049ABC indeks
  `cmp #3; bhi` terikat — kode descriptor crypto
  yang sama dengan preloader 0x24CEF4, bukan format
  host. **Mati.**
- **UART (d4)**: 0x400123E0-an exact-length lama.
  **Mati.** sub-sp-reg 0 di seluruh depth≥4 DA2.

## 6. Fungsi tak terpetakan

- **Preloader**: BL-target berprologue di luar closure
  main+host hanya 2 (0x239D98 poll status bit,
  0x2485E0 selektor efuse/secureboot cmp 0/1/2/3) —
  angka ini batas bawah karena descent tumpang
  tindih mengembang closure (1.317 fungsi). Ukuran
  jujur: pointer-tabel push-prologue di luar closure
  40 fungsi dalam klaster ops varian: PMIC
  0x23148C–0x2322B4 (tabel 0x267934–0x26799C),
  PMIC2 0x232D58–0x232FDC (0x267DE8–0x267DFC),
  charger 0x233AEC–0x233C68 (0x267E88–0x267E9C),
  efuse 0x239D30 (0x2681D4/0x268220/0x26826C),
  0x240AA4/0x240BA0/0x240F54, UFS ops
  0x242E88–0x242FB8 (0x269BAC–0x269BC0),
  secure/efuse 0x2481FC–0x248C04 (0x26901C–0x269044).
  Selektor = ID hardware (SWCID/boot device), bukan
  indeks host; tidak ada caller BL host. Rentang
  mati lama (0x22DED4 SD/MMC, 0x243034/0x2410F0 UFS
  LU, dll) tetap di luar closure. **Mati dari host,
  keyakinan sedang-tinggi; isi tiap ops varian tidak
  baris-per-baris (pengecualian).**
- **DA1**: BL-target push di luar pra-auth 228,
  klaster 0x205000–0x217000 (storage/PMIC/USB driver
  pasca-init + handler tak terdaftar) dan
  0x233000–0x237000 sisa DRAMC/USB. Pointer-tabel
  di luar closure 76. Tidak terjangkau dispatcher
  pra-auth (registry TT lama); yang terjangkau
  hanya lewat vtable yang sudah dimasukkan akar.
  **Mati pra-auth.**
- **DA2**: BL-target push di luar pra-SLA 458,
  pointer-tabel di luar closure 129 — registry
  besar pasca-SLA + storage/filesystem driver.
  Gerbang registry TT (brutal3-da2fifo §3).
  **Mati pra-SLA, isi pasca-SLA tidak diaudit.**

## 7. Tabel cakupan diperbarui + pengecualian

Perubahan dari brutal2/brutal3 (baris lain tidak berubah):
| Baris | Lama | Baru |
|---|---|---|
| A12 depth≥4 preloader | TI sampling | **TT pola + klasifikasi kelompok §3** (149 fungsi terenumerasi; DRAMC/PHY dalam sampling, lihat pengecualian) |
| D3 UTF16 GPT | BT | **TT mati** §3 |
| B7 taint DRAM DA1 | BT→mati sampling | **mati enumerasi 1.573 situs accessor** §4 |
| B8 boot_to | TT DoS | **hidup bersyarat lemah wrap §2a** (gerbang HW) |
| B6 memset wrap | DoS | **mati bersyarat peta §2b** (gap SRAM) |
| DA1/DA2 depth≥4 | belum terenumerasi | **terenumerasi §1, mati §4–§5** |
| Fungsi tak terpetakan | TI 70 fungsi/1,6% | **klaster pointer-ops §6, mati dari host** |

**Vonis primitif kedua: tidak ada yang terbukti.
Satu-satunya kandidat baru yang bertahan sebagai
bersyarat adalah boot_to wrap §2a (lemah, gerbang
decode DRAM + DMA gap + balapan). TXWIN tetap
satu-satunya primitif tulis pre-auth terbukti kode.**

Pengecualian eksplisit (sisa yang tidak diklaim):
- Descent tumpang tindih: closure = batas atas,
  path per fungsi bisa semu; kandidat diverifikasi
  caller nyata, fungsi lain klasifikasi kelompok.
- DRAMC/UFS-PHY preloader d8–12 dan ops varian
  pointer-tabel tidak baris-per-baris; pola berisiko
  terverifikasi bersih, bukan audit instruksi penuh.
- Batas jumlah mblock_alloc berulang, fault handler
  + keadaan MMU DA1, decode DRAM/DMA-gap §2,
  perilaku HW USB/PMIC/WDT — tidak terputuskan offline.
- Build unit brick bisa beda; data unit brick nol;
  log Phoenix/capture/keadaan HP belum diketahui.
- Pasca-SLA DA2 dan LK tidak diaudit run ini
  (gerbang keterjangkauan lama).
- Tidak ada uji perangkat/payload; §2a donor-only
  bila user memutuskan, diskriminator di §2a.
