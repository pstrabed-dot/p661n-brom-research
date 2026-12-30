# Brutal85 — DTS/kernel MT6833 publik (DEVAPC/EMI) + TRM Cortex-A55/A76 external abort: E8/E11/E18 — 30 Des 2026

Offline/web publik, anonim, HP tidak disentuh, tanpa
PoC/payload/langkah eksekusi/flash/kirim/beli/login.
Menjawab sudut brutal83 §1.2–1.3. Bahan lama dibaca
asli: brutal83 (sudut 2–3), brutal76 (E8/DEVAPC
default tahap DA), brutal81 (E11/SEA), ditambah
grep brutal73/75/80 untuk definisi event. Sumber
publik dibuka run ini: DTS+driver vendor MT6833 di
GitHub publik (pencarian kode + isi berkas utuh),
patch mainline MT6833, driver devapc mainline,
TRM/RAS Arm. Ini audit penyempitan, bukan panel:
tidak ada titik digeser.

## Vonis

**E8 menyempit lagi, tidak tertutup. E11 menyempit
di satu sisi dan mekanismenya terkonfirmasi di sisi
lain, tidak tertutup. E18 terkupas sebagian, tetap
terbuka secara definisi. ΔU eksak 0,00pp; U tetap
0,6176377227799%, B tetap 0,14025, 0,85 tidak
digeser** (massa ketiga event tidak pernah dihargai
terpisah; brutal76/80/81).

Inti temuan: (1) tabel slave DEVAPC MT6833 yang
dipublikasikan vendor menaruh SRAMROM sebagai
**satu** entri vio 394 tanpa indeks kontrol
(`sys=-1, ctrl=-1`), dan fungsi diagnostik driver
mengklasifikasikan alamat `<=0x1FFFFF` sebagai
SRAMROM — wilayah kode `0x200000` berada di luar
klasifikasi itu; penolakan subregion di dalam
cache-share karena itu kini menuntut mekanisme di
luar model slave terpublikasi, bukan sekadar
"firewall warisan tak terpetakan". (2) Nilai
default/reset DEVAPC **tidak ada** di DTS maupun
driver publik mana pun yang ditemukan: izin
per-slave/domain dipegang TrustZone/ATF (kernel
hanya membaca lewat SMC dan membersihkan status),
jadi default tahap DA tetap tak terukur offline.
(3) TRM Cortex-A76 secara eksplisit mencatat
external abort sebagai respons terhadap data cache
maintenance (kelas UE RAS); TRM A55 tidak memuat
klausul itu; sinkron/asinkronnya tetap
IMPLEMENTATION DEFINED menurut spesifikasi RAS
Arm, dan halaman "Responses" spesifik A55/A76
tidak ditemukan — celah brutal81 menyusut tapi
tidak hilang.

## 1. DTS MT6833 publik: apa yang ada, apa yang tidak

### 1.1 Mainline: DTS baru, tanpa DEVAPC/EMI (fakta)

Patch mainline Nov 2026 menambahkan `mt6833.dtsi`
(341 baris: 6×A55+2×A76 satu klaster DynamIQ, GICv3,
timer, watchdog, UART pertama); pin/clock/power,
PMIC wrapper, UFS, USB dinyatakan menyusul, dan
tidak ada node devapc/emi di seri itu:
https://lore.kernel.org/linux-mediatek/20261117-mt6833-base-v2-5-058a0685c40c@udp0.com/
Jadi DTS mainline tidak menjawab default
DEVAPC/EMI; yang menjawab sebagian adalah DTS
vendor di bawah.

### 1.2 DTS vendor: node devapc + emimpu MT6833 (fakta)

DTS vendor `arch/arm64/boot/dts/mediatek/mt6833.dts`
di repo publik MotorolaMobilityLLC/kernel-mtk
(blob `b6218ee40eca…`, ref
`4cbe43fe20dc19b9c5218553468efb3b868567c5`):
https://api.github.com/repositories/72041125/contents/arch/arm64/boot/dts/mediatek/mt6833.dts?ref=4cbe43fe20dc19b9c5218553468efb3b868567c5

Node `devapc@10207000`,
compatible `mediatek,mt6833-devapc`, delapan reg:
`0x10207000` infra pd, `0x10274000` peri pd,
`0x10275000` peri2 pd, `0x11020000` peri_par pd,
`0x10030000` infra ao, `0x1020e000` infracfg,
`0x10033000` swp, `0x0010c000` sramrom;
interrupt `GIC_SPI 187` level-high. Empat base
pertama persis base DEVAPC literal binary acuan
brutal73/76 — peta base kini terkonfirmasi sumber
SoC-spesifik, bukan inferensi literal lagi. Reg
kedelapan `0x10c000` (di dalam bank sram
`0x100000+0x20000` mblock brutal76) adalah
aperture SRAMROM yang dibaca driver untuk uji
violasi (§2.3). Varian DTS vendor lain
(OnePlusOSS/android_kernel_oneplus_mt6877, berkas
sama) hanya memuat tujuh reg pertama (tanpa
sramrom) plus node terpisah `sramrom@10214000` —
perbedaan antar-vendor dicatat, tidak dirata-rata.

Node EMI di varian yang sama: `emicen@10219000`
(`mediatek,mt6833-emicen`), `emiisu`
(`mediatek,mt6833-emiisu`), dan
`emimpu@10226000` (`mediatek,mt6833-emimpu`/
`common-emimpu`, reg `0x10226000`, IRQ SPI 189,
`region_cnt=<32>`, `domain_cnt=<16>`,
`addr_align=<16>`, `ap_region=<31>`, tabel
`ap_apc`, dan **`slverr=<0>`**). Juga
`device_mpu_low@1021a000` dengan
`prot-base=0x40000000`, `prot-size=4 GiB`,
`page-size=2 MiB` — proteksi wilayah DRAM, bukan
wilayah rendah. Driver `drivers/memory/mediatek/
emimpu.c` di repo yang sama: region/APC
diprogram lewat SMC `MTK_SIP_EMIMPU_CONTROL` ke
ATF, dan SLVERR hanya diaktifkan bila properti
DTS `slverr` nonzero — di DTS MT6833 ini nol,
jadi kernel vendor tidak mengaktifkan SLVERR EMI.
Konsisten dengan brutal75 (region dinolkan
preloader, CTRL ditulis `0xFFFFFFFE`): tidak ada
sumber publik yang menunjukkan EMI MPU menjaga
SRAM/cache-share; EMI adalah proteksi DRAM
32 region × 16 domain. Butir E18 "default EMI
MPU" tetap gugur seperti brutal75, kini dengan
konfirmasi DTS+driver SoC-spesifik.

## 2. Driver DEVAPC MT6833: peta slave/master, tanpa default

Berkas dibaca utuh run ini dari repo yang sama:
`drivers/soc/mediatek/devapc/devapc-mt6833.c`
(blob `1b39293ffc31…`),
`devapc-mt6833.h`, dan driver umum
`devapc-mtk-multi-ao.c/.h`.

### 2.1 Fakta tabel slave/master

- Empat tipe slave: INFRA, PERI, PERI2, PERI_PAR;
  offset PD: VIO_MASK `0x0`, VIO_STA `0x400`,
  VIO_DBG0–3 `0x900–0x90C`, APC_CON `0xF00`,
  SHIFT_CON/STA/SEL `0xF10/0xF20/0xF30`.
- SRAMROM: satu entri di tabel infra,
  `{-1, -1, 394, "SRAMROM", true}` (sys_idx,
  ctrl_idx, vio_idx); `SRAMROM_SLAVE_TYPE=INFRA`,
  `SRAMROM_VIO_INDEX=394`; entri APB terpisah
  `SRAMROM_APB_S` di tabel peri2 (ctrl 87,
  vio 87). Tidak ada entri slave bernama cache/
  cache-share/L2C di seluruh tabel mt6833.
- Master USB bernama: `SSUSB` di tabel master
  infra-AXI (pola bit ID 14-bit
  `{0,0,1,0, 0,1,0,0, 0,0,0,0, 2,2}`), dan slave
  `SSUSB_S/-1/-2` di tabel peri (vio 91/92/93).
  `EMI_APB_S`/`EMI_MPU_APB_S` slave peri2
  vio 94/95. Ini mengisi sebagian butir E18
  "peta master/slave": master QMU/SSUSB dan
  slave SSUSB kini bernama di sumber publik;
  domain QMU tahap DA tetap tidak tertulis.
- Klasifikasi diagnostik `mt6833_bus_id_to_master`:
  untuk slave INFRA, `vio_addr <= 0x1FFFFF`
  (atau shift-bit 6) dicetak "vio_addr might
  from SRAMROM", dengan master `EMI_L2C_M` bila
  bit0 bus_id nol, selain itu diterjemahkan dari
  tabel infra. `SRAM_START_ADDR=0x100000`
  didefinisikan di header (tidak dipakai di
  berkas yang dibaca).

### 2.2 Fakta: izin dipegang TrustZone, kernel tidak memprogram

- `get_permission()` membaca izin slave×domain
  lewat SMC `MTK_SIP_KERNEL_DAPC_PERM_GET`;
  untuk entri `sys=-1/ctrl=-1` (termasuk
  SRAMROM) ia langsung mengembalikan `0xFF`
  ("cannot get sys_index & ctrl_index") — model
  kernel tidak punya indeks kontrol untuk
  SRAMROM sama sekali. Nilai izin yang dikenal:
  `NO_PROTECTION`, `SECURE_RW_ONLY`,
  `SECURE_RW_NS_R_ONLY`, `FORBIDDEN`,
  `NO_PERM_CTRL` (2 bit per slave per domain).
- `start_devapc()` hanya menulis `BIT(31)` ke
  APC_CON tiap PD (clear status), membersihkan
  VIO_SHIFT_STA/status violasi, dan membuka mask
  IRQ per slave. Tidak ada penulisan tabel izin/
  DOM_REMAP di driver kernel.
- Violasi SRAMROM dibersihkan/dibaca lewat SMC
  `MTK_SIP_KERNEL_CLR_SRAMROM_VIO` (hasil:
  SRAM_VIOLATION vs ROM_VIOLATION, vio_id,
  domain mask `0x0F000000`, rw bit31) — statusnya
  pun dipegang secure world.
- Driver mainline sekelas menyatakan hal yang
  sama secara eksplisit (patch mt6779, kelas
  DEVAPC yang sama): bagian yang tidak
  diinisialisasi TrustZone adalah penanganan
  violasi; bagian lain diinisialisasi TrustZone
  dan bertanggung jawab atas kontrol izin:
  https://lwn.net/ml/linux-kernel/1601882449.15742.4.camel@mtkswgap22/
  dan driver mainline `drivers/soc/mediatek/
  mtk-devapc.c` hanya menangani IRQ violasi:
  https://git.ti.com/cgit/ti-linux-kernel/ti-linux-kernel/tree/drivers/soc/mediatek/mtk-devapc.c?id=58ec9059b396a570b208239b4edc45eeb68b14c4

**Inferensi yang sah**: nilai default/reset
APC_CON/DOM_REMAP/izin per domain tahap DA tidak
tertulis di DTS/driver publik karena memang bukan
milik kernel — ia milik BootROM/ATF/secure-world,
yang sumber MT6833-nya tidak ditemukan publik run
ini. Nol temuan itu sendiri fakta cakupan:
sudut brutal83 §1.2 sudah disisir dan mentok di
batas TrustZone, bukan di ketiadaan DTS.

### 2.3 Aperture sramrom `0x10c000`

Driver umum memetakan reg terakhir DTS sebagai
`sramrom_base` dan perintah uji
`DEVAPC_UT_SRAM_VIO` membaca
`sramrom_base + RANDOM_OFFSET` dengan komentar
"test sramrom decode error violation" — bacaan
CPU ke aperture itu diharapkan memicu violasi
SRAMROM. Fakta ini milik E5/E7/E18 (slave di
dalam jendela traversal `0x100000–0x120000`
brutal76 kini bernama: aperture DEVAPC SRAMROM
di `0x10c000`), bukan E8; dicatat supaya tidak
dihargai dua kali. Reaksi tulis DMA ke aperture
itu tidak tertulis di sumber publik.

## 3. E8 sesudah DTS/driver

Status sebelumnya (brutal76 §5): terbuka-formal,
menyusut; QMU→cache-share terbukti empiris via
writeback deskriptor `0x2736B4`, sisa firewall
subregion warisan reset/BootROM di dalam jendela
`0x200000+0x80000`.

Yang berubah run ini:

- **Model slave terpublikasi tidak punya
  subregion SRAMROM.** Satu vio index (394),
  tanpa ctrl_idx, tanpa entri cache-share
  terpisah. Penolakan yang membedakan subwilayah
  kode `0x200000` dari BSS/deskriptor di jendela
  yang sama karena itu tidak punya representasi
  di tabel DEVAPC MT6833 publik; ia menuntut
  mekanisme di luar model itu (mis. proteksi
  internal SRAMROM/secure-world yang tidak
  diekspos ke kernel), bukan sekadar nilai
  APC_CON yang belum terbaca.
- **Klasifikasi alamat driver berhenti di
  `0x1FFFFF`.** Kode `0x200000` di luar rentang
  yang driver sebut SRAMROM. Ini fungsi
  diagnostik penamaan master, **bukan** bukti
  batas decode silikon — inferensi "cache-share
  bukan slave SRAMROM" dari sini saja tidak sah.
  Tapi ia searah dengan mblock brutal76 (sram
  `0x100000+0x20000` dan cache-share
  `0x200000+0x80000` entri terpisah) dan dengan
  ketiadaan entri cache-share di tabel slave:
  tiga sumber independen tidak menaruh kode di
  slave bernama yang sama dengan ROM/SRAM bank.
- **Yang tetap tidak tertutup**: izin domain
  master SSUSB/QMU terhadap slave apa pun yang
  menaungi cache-share pada keadaan default
  reset/BootROM tahap DA. DTS/driver membuktikan
  izin itu ada sebagai konsep (2 bit × domain,
  dipegang ATF) dan membuktikan kernel tidak
  memprogramnya; nilai default-nya tetap nol
  data publik. Argumen empiris brutal76
  (deskriptor tertulis di bawah default yang
  sama) tetap penopang utama, dan kini ditambah:
  tidak ada mekanisme subregion terpublikasi
  yang bisa membedakan kode dari deskriptor.

**Status E8: terbuka-formal, menyusut lagi.**
Sisa formalnya bergeser kelas: dari "firewall
subregion warisan tak terpetakan" menjadi
"proteksi tak terpublikasi di luar tabel slave
DEVAPC MT6833 + nilai izin default domain QMU
yang dipegang secure world". Penutup tetap donor
(chunk kode done tapi isi tak berubah vs berubah,
brutal80).

## 4. TRM A55/A76 external abort / SEA (E11)

Status sebelumnya (brutal81 §1): semua MMU fault
`DCCIMVAC` tertutup aturan Arm; sisa external
abort IMP-DEF pada maintenance miss/Device atau
walk; halaman external-abort spesifik A55/A76
tidak ditemukan, pola async dipinjam kelas core
modern.

Temuan run ini:

- **Cortex-A76 (fakta TRM, reproduksi tabel RAS
  di manual SoC pihak ketiga; halaman Arm primer
  sekelas di bawah)**: UE RAS dilaporkan juga
  untuk "external aborts that are received in
  response to a store, data cache maintenance,
  TLBI maintenance, or cache copyback of dirty
  data":
  https://docs.altera.com/r/docs/814346/26.1/hard-processor-system-technical-reference-manual-agilex-5-socs/reliability-availability-and-serviceability-error-types?tocId=3iVXLJpzSYI7gyfxnvwa3Q
  Jadi di A76, external abort sebagai respons
  data-cache-maintenance adalah kelas yang
  diimplementasikan dan dicatat, bukan sekadar
  diizinkan arsitektur. Ini menguatkan keberadaan
  mekanisme E11 **bila** core yang menjalankan
  DA adalah A76 — core boot tahap DA tidak
  tertulis di bahan yang dibaca, jadi syarat itu
  dinyatakan, tidak diasumsikan.
- **Cortex-A55 (fakta)**: tabel RAS-nya generik
  (CE/DE/UC/UEO) tanpa klausul maintenance:
  https://docs.altera.com/r/docs/814346/26.1/hard-processor-system-technical-reference-manual-agilex-5-socs/reliability-availability-and-serviceability-error-types?tocId=Domv4uf6p6WJ0TLzHDWLRA
  Halaman Arm primer A55 yang terbuka run ini
  hanya membahas uncorrected error/data
  poisoning RAM cache (poison ditunda sampai
  konsumsi; tag/dirty RAM → interrupt):
  https://support.arm.com/documentation/100442/0200/Functional-description/RAS-Extension-support/Uncorrected-errors-and-data-poisoning
  — kelas ECC, milik E18/E2, bukan maintenance
  ke PA gap.
- **Arm primer A76**: `ERR0STATUS` mencatat
  external abort yang dilaporkan ke requester
  (bit ER) dan SERR `0x12` khusus "error
  response for a cache copyback":
  https://support.arm.com/documentation/100798/0401/Error-System-registers/ERR0STATUS--Error-Record-Primary-Status-Register
  Copyback menuntut line dirty; brutal81 sudah
  menutup adanya line dirty untuk buf chunk
  (blok0 Device + C=0, buf tak pernah dibaca
  CPU), jadi jalur `0x12` tidak berlaku untuk
  E11 — yang tersisa respons error fabric
  terhadap transaksi maintenance itu sendiri,
  persis klausul UE A76 di atas.
- **Spesifikasi RAS Arm (fakta arsitektur)**:
  error yang terdeteksi konsumen tulis/
  data-cache-maintenance boleh ditunda (poison),
  disinyalkan sebagai external abort, atau
  menjadi error-recovery interrupt — ketiganya
  IMPLEMENTATION DEFINED; external abort boleh
  sinkron atau asinkron (SError) untuk akses
  eksplisit/walk, di luar itu wajib asinkron:
  https://documentation-service.arm.com/static/5f8db5dcf86e16515cdba66c
- **Negatif yang dinyatakan**: halaman
  "Responses"/external-abort spesifik A55/A76
  (padanan halaman A520/A720/A725 brutal81)
  tetap tidak ditemukan pencarian run ini
  (site:developer.arm.com/documentation/100442
  dan /100798 + frasa persis). Nol temuan
  pencarian bukan bukti halaman tidak ada;
  celah brutal81 menyusut menjadi: timing
  sinkron/asinkron maintenance-abort A55/A76
  dan perilaku maintenance-miss DSU MT6833
  tetap tak terpublikasi.

**Status E11: terbuka-kecil, menyempit.**
Sisa persis brutal81 (transaksi eksternal pada
maintenance miss/Device dijawab error → SEA bit-A
terbuka, nol handler), kini dengan dua penajaman:
mekanisme respons-maintenance terkonfirmasi
diimplementasikan di A76, dan jalur copyback
`0x12` tertutup oleh ketiadaan line dirty.
Apakah fabric MT6833 mengeluarkan transaksi dan
menjawab error untuk PA gap/ROM tetap fakta
silikon donor; spesifikasi publik tidak bisa
menutupnya karena IMP-DEF-nya eksplisit.

## 5. E18 sesudah sisiran

Butir yang terkupas run ini (dari daftar brutal80
E18): peta master/slave sebagian terisi dari
sumber SoC-spesifik (SSUSB master infra, SSUSB_S
slave peri vio 91–93, SRAMROM vio 394 +
SRAMROM_APB_S, EMI_MPU_APB_S, base+IRQ DEVAPC
terkonfirmasi DTS, aperture sramrom `0x10c000`
bernama, EMI 32×16 `slverr=0`); "nilai default
DEVAPC" berubah status dari "belum disisir" menjadi
"disisir, tidak ada di sumber publik karena izin
dipegang TrustZone/ATF" — itu penutup sudut
offline-nya, bukan penutup event-nya. Sisa E18
tidak berubah nama: aliasing fabric gap, isi
vektor/handler BootROM, konsumen eksternal
wilayah log SRAM, always-on MCU tanpa jejak,
L2/prefetch/core-lain, tulisan basis-terhitung,
semantik bit EMI tak bernama, routing IRQ monitor
DEVAPC, dan residu definisi itu sendiri.

| Event | Status sesudah audit ini | Alasan ringkas |
|---|---|---|
| E8 tulis DMA kode SRAM ditolak | **terbuka-formal, menyusut lagi** | tabel slave MT6833 publik: SRAMROM satu vio 394 tanpa ctrl_idx, nol entri cache-share/subregion; klasifikasi driver SRAMROM `<=0x1FFFFF`, kode `0x200000` di luarnya; QMU→deskriptor `0x2736B4` empiris (brutal76); sisa: proteksi tak terpublikasi + izin default domain QMU milik secure world |
| E11 cache-clean/SEA | **terbuka-kecil, menyempit** | MMU fault tertutup (brutal81); A76 mencatat UE untuk external abort respons data-cache-maintenance; copyback SERR `0x12` tertutup nol line dirty; sync/async + transaksi miss/Device IMP-DEF (RAS Arm), halaman Responses A55/A76 tak ditemukan |
| E18 tak terenumerasi | **terbuka, terkupas sebagian** | peta master/slave + base/IRQ DEVAPC + EMI `slverr=0` dari DTS/driver SoC-spesifik; default DEVAPC terbukti tak ada di publik (TrustZone/ATF via SMC); residu definisi tetap |
| DEVAPC/EMI default tahap DA | **tetap tak diketahui, kini terbukti tak terpublikasi** | kernel hanya clear status/unmask IRQ/baca izin via SMC; DTS tak memuat nilai izin; EMI SLVERR tak diaktifkan kernel vendor (`slverr=<0>`) |

- **0,85**: tidak digeser. Penyempitan searah
  brutal73–81 (menghapus alasan menurunkan),
  tanpa denominator menaikkan. Catatan arah
  berlawanan yang jujur: klausul UE A76 membuat
  mekanisme E11 lebih nyata bila core DA adalah
  A76 — itu alasan tidak menaikkan, bukan alasan
  menurunkan titik yang massanya tak teridentifikasi.
- **p(QMU)/S_b**: tidak berubah; respons DEVAPC/
  fabric tetap kelas error-selesai yang sudah
  dihargai (brutal25/76).
- **ΔU eksak 0,00pp; U = 0,6176377227799%,
  B = 0,14025 (tetap).** Plafon S_b=1 tetap
  5,2048781706700% (brutal71/83); sudut ini
  memang kelas kebersihan ledger sejak awal.

## 6. Pengecualian eksplisit

- DTS/driver vendor adalah build vendor lain
  (Motorola/OnePlus, kernel 4.19–5.10-era) untuk
  SoC yang sama; tabel slave/master adalah fakta
  SoC MT6833, tapi nilai izin yang diprogram
  ATF/BootROM build acuan/unit bisa beda (0,90),
  dan dua varian DTS sudah berbeda soal reg
  sramrom.
- Klasifikasi `vio_addr<=0x1FFFFF` adalah
  heuristik penamaan master di driver, bukan
  spesifikasi decode; dipakai sebagai bukti
  searah, bukan penutup.
- Tabel RAS A55/A76 dikutip dari reproduksi
  manual SoC pihak ketiga (Altera Agilex 5),
  dilabeli apa adanya; halaman Arm primer yang
  terbuka run ini adalah ERR0STATUS A76 dan
  RAS-poisoning A55. Halaman Responses spesifik
  A55/A76 tidak ditemukan ≠ tidak ada.
- Core yang menjalankan DA (A55 vs A76) tidak
  tertulis di bahan yang dibaca; klausul A76
  berlaku bersyarat.
- Pencarian publik run ini: GitHub code search
  (`mt6833 devapc`, `10207000`, `emimpu mt6833`,
  `sramrom devapc mt6833`, ATF devapc) + web
  search TRM; sumber privat/login/berbayar di
  luar cakupan. Nol uji perangkat; diskriminator
  donor adalah interpretasi keadaan, bukan
  prosedur, jangan unit brick/HP satu-satunya,
  tanpa PoC.

**Vonis akhir brutal85: sudut DTS/TRM brutal83
§1.2–1.3 selesai disisir dan mentok di batas yang
jelas. DTS vendor MT6833 publik mengkonfirmasi
base DEVAPC `0x10207000/0x10274000/0x10275000/
0x11020000` (+infra-ao `0x10030000`, infracfg
`0x1020e000`, swp `0x10033000`, sramrom
`0x10c000`, IRQ SPI 187) dan EMI MPU
`0x10226000` 32 region × 16 domain dengan
`slverr=<0>` (kernel vendor tidak mengaktifkan
SLVERR; region/APC lewat SMC ATF), sedangkan DTS
mainline MT6833 (Nov 2026) belum memuat
devapc/emi sama sekali. Driver DEVAPC MT6833
menaruh SRAMROM sebagai satu slave vio 394 tanpa
indeks kontrol, master SSUSB dan slave SSUSB_S
bernama, klasifikasi SRAMROM hanya sampai
`0x1FFFFF`, dan izin per-slave/domain sepenuhnya
dipegang TrustZone/ATF (kernel hanya clear
status, unmask IRQ, baca izin via SMC) — nilai
default/reset DEVAPC tahap DA karena itu terbukti
tidak terpublikasi, bukan sekadar belum dicari.
E8 terbuka-formal menyusut lagi: penolakan
subregion kode `0x200000` kini menuntut proteksi
di luar model slave terpublikasi, di atas argumen
empiris deskriptor `0x2736B4` brutal76. TRM A76
mencatat UE untuk external abort respons data
cache maintenance, A55 tidak memuat klausul itu,
copyback SERR `0x12` tertutup nol line dirty, dan
sync/async tetap IMP-DEF menurut RAS Arm dengan
halaman Responses A55/A76 tetap tak ditemukan —
E11 terbuka-kecil menyempit, mekanismenya nyata
di A76 bila core DA A76. E18 terkupas sebagian
(peta master/slave, aperture sramrom bernama),
tetap terbuka secara definisi. ΔU eksak 0,00pp, U
tetap 0,6176377227799%, B tetap 0,14025, 0,85
tidak digeser. Keyakinan tinggi pada isi
DTS/driver yang dibaca utuh dan sitasi Arm;
sedang pada reproduksi tabel RAS pihak ketiga dan
inferensi klasifikasi alamat.**
