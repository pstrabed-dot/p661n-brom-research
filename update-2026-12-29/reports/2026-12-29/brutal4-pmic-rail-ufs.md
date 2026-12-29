# Brutal4 sudut 4: hipotesis rail UFS PMIC — P661N MT6833, 29 Des 2026

Offline + web publik. **Tidak ada uji perangkat, HP tidak disentuh.**
Bahan lokal: `brutal3-pmic-0xc7.md`, `brutal3-gabungan-29des.md`,
`brutal-bootmisc-permanent-disable.md`, `brom-fallback-web.md`,
`alternatif-masuk-brom.md`, `fuzz-preloader-protokol.md` (folder sama).
Binary preloader yang discan ulang sesi ini:
`~/workspace/user/files/preloader_b_143_8ysh.img`, 4.194.304 byte,
SHA-256 `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`,
VA = file offset + `0x1FFF10`.

Label: **[KODE]** binary P661N / dump BootROM publik yang dibedah,
**[PUBLIK]** driver/header/datasheet publik yang dibuka,
**[INFER]** inferensi, **[EKSTRAP]** ekstrapolasi SoC/PMIC lain
(bukan bukti MT6833/P661N).

## Vonis ringkas

**Hipotesis belum mati, tetapi lemah dan bersyarat. Bukan jalur yang
layak dicoba pada unit brick/HP satu-satunya.** Register kandidatnya nyata dan
cmd `0xc7` secara kode bisa menulisnya, tetapi tiga hal belum terbukti:
clear EN benar-benar memutus rail sequence, setting bertahan melewati
reset AP, dan BootROM MT6833 parkir BROM cmd-enabled saat UFS mati
total. Penilaian gabungan kasar **10–25%** untuk urutan lengkap
berakhir di BROM `0x0003` yang cmd-nya bisa dipakai; angka ini
penilaian bukti, bukan statistik pengukuran.

Koreksi penting dari dugaan awal brutal3:

1. **VUFS MT6359 adalah LDO kelas 1,8 V**, bukan VCC UFS 3,0/3,3 V
   [PUBLIK]. Kandidat VCC storage 2,9–3,3 V adalah **VEMC**.
   Pemetaan board P661N yang paling masuk akal: VEMC → UFS VCC,
   VUFS → UFS VCCQ2/host-interface 1,8 V [INFER]. VCCQ 1,2 V belum
   terpetakan register/provider-nya.
2. **Cmd `0x80` bukan reset AP** [KODE]. Handler-nya menunggu kabel/
   charger lepas lalu power-off. Reset AP hipotetis harus lewat
   whitelist WDT SoC, terutama `WDT_SWRST`, bukan `0x80`.
3. **GFH permanent-disable bukan penghalang mutlak untuk hipotesis
   ini** [EKSTRAP dari 4 dump BootROM]. Ia hanya mengunci bila header
   preloader terbaca dan `get_bl_gfh(8)` menemukan record
   `0xc975e033`. Bila rail benar-benar mati sebelum header dibaca,
   GFH NULL dan cabang permanent-disable tidak mengunci. Penghalang
   terpisah yang masih bisa mengunci adalah **efuse BROM cmd-disable**,
   yang statusnya di P661N belum diketahui.

## 1. Register rail MT6359 yang persis

Header register MT6359 dari MediaTek dan driver regulator MT6359
menunjukkan pola yang sama untuk LDO kandidat: enable di CON0 bit0,
status enable aktual `DA_*_B_EN` di MON bit0, VOSEL di ANA_CON0
bit11:8 (mask `0xF`, shift 8) [PUBLIK].

| Rail | CON0 / EN bit0 | MON / status bit0 | ANA_CON0 / VOSEL | Tegangan valid driver | Peran dugaan di P661N |
|---|---:|---:|---:|---|---|
| VEMC | `0x1cb8` | `0x1cba` | `0x1fa0` | 2,9 / 3,0 / 3,3 V | Kandidat UFS VCC [INFER] |
| VUFS | `0x1d98` | `0x1d9a` | `0x2024` | 1,7 / 1,8 / 1,9 V | Kandidat UFS VCCQ2 1,8 V [INFER] |
| VIO18 | `0x1ca8` | `0x1caa` | `0x201c` | 1,7 / 1,8 / 1,9 V | I/O SoC 1,8 V, bukan khusus UFS [INFER] |
| VM18 | `0x1d88` | `0x1d8a` | `0x2020` | 1,7 / 1,8 / 1,9 V | Memory/DRAM 1,8 V, bukan khusus UFS [INFER] |
| VBBCK | `0x1d2a` | `0x1d2c` | `0x2094` | 1,1 / 1,15 / 1,2 V | Kandidat 1,2 V generik, belum bukti VCCQ |
| VA12 | `0x1c5a` | `0x1c5c` | `0x2036` | 1,2 / 1,3 V | Kandidat 1,2 V generik, belum bukti VCCQ |
| VUSB | `0x1d08` | `0x1d0a` | `0x1f90` | fixed 3,0 V | USB PHY; jangan disentuh untuk hipotesis ini |
| VEFUSE | `0x1bc8` | `0x1bca` | `0x200c` | 1,7 / 1,8 / 1,9 / 2,0 V | Supply efuse; bukan perintah burn, jangan disentuh |

Detail nama dari header [PUBLIK]: `MT6359_LDO_VEMC_CON0=0x1cb8`,
`MT6359_LDO_VUFS_CON0=0x1d98`, `MT6359_LDO_VIO18_CON0=0x1ca8`,
`MT6359_LDO_VM18_CON0=0x1d88`; `RG_LDO_*_EN_ADDR` menunjuk CON0
masing-masing dengan shift 0; `DA_*_B_EN_ADDR` menunjuk MON;
`RG_*_VOSEL_ADDR` menunjuk ANA_CON0 dengan mask `0xF`, shift 8.
Driver memakai `volt18_voltages` untuk `ldo_vio18`, `ldo_vufs`, dan
`ldo_vm18`; `vemc_voltages` untuk `ldo_vemc`; status regulator dibaca
dari MON bit0 [PUBLIK].

### Pemetaan ke pin UFS: kuat sebagian, bukan skematik

Datasheet UFS publik menunjukkan variasi antarpart: contoh UFS 2.2
memakai VCC 3,3 V (2,7–3,6 V), VCCQ2 1,8 V (1,70–1,95 V), VCCQ NC;
contoh UFS 3.1 memakai VCC 2,5 V (2,25–2,75 V) dan VCCQ 1,2 V
(1,14–1,26 V) [PUBLIK]. Binding UFS umum juga memisahkan VCC, VCCQ,
dan VCCQ2 [PUBLIK]. Karena itu:

- **VEMC → VCC** masuk akal dari kelas tegangan 2,9–3,3 V dan nama
  legacy storage; contoh binding MediaTek lain memakai
  `vcc-supply = <&mt_pmic_vemc_ldo_reg>` [PUBLIK, board lain].
  Ini belum bukti skematik P661N.
- **VUFS → VCCQ2** masuk akal dari nama dan kelas 1,8 V. Ada juga
  binding MediaTek lain yang menyebut `vcc-supply =
  <&mt6359_vufs_ldo_reg>` bersama `vcc-supply-1p8` [PUBLIK, board
  lain], yang menunjukkan penamaan supply host/UFS 1,8 V memang
  dikaitkan ke VUFS. Tetap bukan bukti pin P661N.
- **VCCQ 1,2 V belum terpetakan.** String `VUFS12` dan `VUFS12=%d`
  ada di preloader P661N (VA string `0x2574f4` dan `0x25916d`;
  descriptor data sekitar VA `0x267e7c`) [KODE]. Itu membuktikan
  firmware mengenal rail UFS 1,2 V, tetapi provider chip dan register
  pengendalinya belum terputuskan; descriptor berada dekat konteks
  MT6360/MT6691, jadi tidak boleh diklaim pasti MT6359 atau terjangkau
  `0xc7`. VBBCK/VA12 hanya kandidat kelas tegangan.
- **VIO18/VM18 bukan sasaran bersih.** Keduanya rail sequence SoC/
  memory; mematikan dapat menjatuhkan AP/DRAM/USB atau memicu
  power-good shutdown sebelum reset terkendali [INFER]. Hipotesis
  yang paling spesifik hanya VEMC + VUFS.

Klaim repair publik yang menyebut `VUFS/VEMC (3.0V VCC)` dan
`VIO18/VUFS12 (1.8V/1.2V VCCQ)` tidak dipakai sebagai bukti utama:
ia bertentangan sebagian dengan tabel tegangan driver resmi MT6359
untuk VUFS dan tidak menunjukkan skematik P661N.

## 2. Apakah cmd `0xc7` bisa menulis register itu?

**Ya untuk penulisan register, keyakinan tinggi ±95%.** Dispatcher
preloader VA `0x208930` memetakan `0xc6` ke handler `0x208a8c` →
`0x208f38` dan `0xc7` ke badan inline `0x208a96`; keduanya memanggil
`pmic_read_field 0x2379f8` / `pmic_write_field 0x237a38` dengan
mask `0xffff`, shift 0, tanpa whitelist alamat [KODE, brutal3 §1].
Chip yang terjangkau adalah MT6359 via PMIF/PWRAP; MT6360 I2C dan
MT6315 SPMI tidak terjangkau jalur ini [KODE].

Konsekuensi formatnya penting:

- `0xc7` adalah **tulis absolut 16-bit penuh**, bukan update bit.
  Untuk hanya clear EN bit0, host harus RMW sendiri: baca CON0 via
  `0xc6`, clear bit0, tulis balik via `0xc7`. Tulis `0x0000` penuh
  berisiko mengubah bit CON0 lain yang belum terpetakan publik.
- MON bit0 dapat dibaca via `0xc6` sesudah tulis sebagai cek apakah
  status enable aktual berubah. Itu bukti status PMIC, bukan bukti
  tegangan pin UFS sudah 0 V.
- VOSEL ANA_CON0 juga bisa ditulis, tetapi **tidak direkomendasikan
  sebagai sabotase**: indeks tabel driver yang bernilai 0 berarti
  tidak dipakai driver, bukan terbukti 0 V di hardware. Menggeser
  VOSEL ke indeks tak dikenal dapat menghasilkan tegangan tak terduga.

Scan binary sesi ini tidak menemukan referensi `movw` langsung ke
CON0/MON/ANA VEMC, VUFS, atau VIO18; hanya dua referensi ke
`0x2020` VM18_ANA (VA `0x21fa68`, `0x21faa8`) [KODE]. Tabel
`pmic_init_setting` VA `0x264796` (164 entri `{reg,val,mask,shift}`)
mengonfigurasi monitor/proteksi LDO dan register reset tiap boot,
tetapi tidak membuktikan firmware menyalakan EN VEMC/VUFS/VIO18.
Inferensi yang konsisten: rail sequence dinyalakan HW PSEQ PMIC
sebelum RESETB, lalu preloader mengonfigurasi proteksi/monitornya
[INFER]. Urutan power-on MT6359VP/A dari salinan datasheet tidak
resmi juga menempatkan VUFS, VIO18, VM18, dan VEMC sebelum RESETB;
sumber ini lemah, hanya pendukung arah [PUBLIK lemah].

## 3. Gerbang G1: clear EN benar-benar memutus rail?

**Belum terbukti. Penilaian 55–70% untuk VEMC/VUFS benar-benar mati
secara fisik sesudah clear RG_EN bit0.**

Yang mendukung:

- Driver regulator Linux MT6359 menyediakan enable/disable lewat
  RG_EN bit0 dan status lewat MON bit0 [PUBLIK]. Itu menunjukkan
  bit tersebut memang dimaksudkan sebagai kontrol software LDO,
  bukan sekadar label.
- Preloader tidak terlihat menyalakan rail ini secara eksplisit;
  bila PSEQ menulis/mengunci state enable yang sama, clear software
  sesudah boot dapat mematikannya [INFER].

Yang menentang / belum diketahui:

- Tidak ditemukan datasheet MT6359 publik yang menyatakan final
  enable = RG_EN saja, bukan `RG_EN OR HW-sequence-enable`.
- Rail sequence dapat diawasi power-good/over-current. Preloader
  membaca status PG/OC shutdown (`0x16/0x18`, `0x1a/0x1c`, `0x1e`)
  dan tabel init mengonfigurasi monitor LDO [KODE]. Rail hilang
  dapat memicu shutdown PMIC, bukan sekadar UFS mati bersih.
- MON bit0 adalah status enable, bukan pengukuran tegangan. Rail
  dapat turun lambat, ditahan kapasitor, atau di-back-power lewat
  pin sinyal/rail lain.
- VCCQ 1,2 V yang belum terpetakan dapat tetap hidup. Mematikan
  VEMC+VUFS mungkin cukup membuat UFS tidak menjawab, tetapi itu
  partial power-down, bukan semua supply UFS nol.

Jadi G1 lolos di level alamat/bit, belum lolos di level efek fisik.

## 4. Gerbang G2: setting bertahan melewati reset AP?

**Ini gerbang terlemah. Penilaian persistensi 25–45% pada reset
biasa; mungkin naik ke kisaran 40–60% hanya bila jalur external-reset
ke PMIC benar-benar bisa dinetralkan, tetapi itu sendiri belum
terbukti.**

### Reset yang tersedia dari host

- **PWRHOLD `0xa08` bit0 = 0** adalah power-off/power-cycle PMIC
  [KODE]. Ini hampir pasti menjalankan PSEQ dari awal dan
  menghidupkan lagi rail UFS. Jalur ini **tidak** menciptakan BROM.
- **Cmd `0x80` bukan reset.** Handler VA `0x208d6a` mengirim status,
  delay, lalu loop kick WDT + cek charger; bila charger tidak ada,
  masuk power-off `0x23bb54` [KODE]. Koreksi atas label longgar
  “reset/power” di laporan protokol.
- **Whitelist memori host** mengizinkan read/write WDT SoC
  `0x10007000` len `0x1000` dan satu register `0x1001a080` len 4
  [KODE, fuzz-preloader-protokol §4]. Di binary, fungsi reset
  preloader `0x245890` menulis `WDT_RESTART 0x10007008=0x1971`,
  mengubah `WDT_MODE 0x10007000` dengan key `0x22000000` dan bit2,
  delay, lalu `WDT_SWRST 0x10007014=0x1209` [KODE]. Driver WDT
  MediaTek publik memberi nama yang sama: MODE bit0 EN, bit2
  EXRST_EN, key `0x22000000`; SWRST offset `0x14`, key `0x1209`
  [PUBLIK].

### Kenapa persistensi diragukan

1. Fungsi reset bawaan preloader **menyetel EXRST_EN bit2** sebelum
   SWRST [KODE]. Nama publiknya external reset enable [PUBLIK];
   inferensi kuatnya, reset AP memang dimaksudkan memberi sinyal
   reset eksternal ke PMIC, bukan reset CPU yang terisolasi penuh.
2. `pmic_wdt_set 0x238078` menyetel `TOP_RST_MISC 0x14a` bit5,
   clear bit1, set bit0 via alias SET/CLR `0x14c/0x14e` [KODE].
   Layout keluarga: bit0 `RG_WDTRSTB_EN`, bit1 `RG_WDTRSTB_MODE`,
   bit5 `RG_WDTRSTB_DEB` [PUBLIK]. Jadi PMIC memang dikonfigurasi
   menerima watchdog reset dari AP.
3. Arti `RG_WDTRSTB_MODE` bit1 belum ditemukan di sumber primer
   publik. Nilai firmware bit1=0 tidak boleh diterjemahkan sendiri
   menjadi “reset ringan” atau “full PSEQ”.
4. Host secara teori dapat clear `RG_WDTRSTB_EN` via CLR alias
   `0x14e=0x0001` dan clear EXRST_EN di WDT_MODE sebelum SWRST
   [INFER dari alamat/bit]. Tetapi belum terbukti kombinasi itu
   menghasilkan reset AP tanpa PMIC menjalankan ulang sequence,
   tanpa SYSRSTB pulse yang mengembalikan rail, dan tanpa AP
   kehilangan jalur bangun yang aman.
5. BootROM sendiri kemungkinan tidak menginisialisasi rail PMIC;
   PSEQ HW dan preloader `pmic_init` yang melakukannya [INFER].
   Ini sisi yang menguntungkan hipotesis: bila reset benar-benar
   hanya AP dan PMIC tidak sequence ulang, setting rail dapat
   bertahan sampai BootROM mencoba membaca UFS.

Sesi host sesudah rail dimatikan juga belum pasti. Kode dispatcher
berjalan dari SRAM dan USB memakai VUSB terpisah, jadi mematikan
VEMC/VUFS saja mungkin tidak langsung membunuh sesi [INFER].
Tetapi PG/OC shutdown, hang UFS controller, atau reset PMIC dapat
memutus sesi sebelum perintah reset sempat dikirim.

## 5. Gerbang G3: BootROM bila UFS mati + permanent-disable

**Bila UFS benar-benar tidak terbaca, parkir BROM cmd-enabled masuk
akal kuat secara ekstrapolasi, penilaian kondisional 70–85%.
Tetapi ini bukan bukti MT6833 langsung.**

Bukti arah:

- Empat dump BootROM publik MT6761/MT6765/MT6768/MT6853 memakai pola
  `check_brom_cmd_disabled()` yang sama: cek efuse, lalu
  `get_bl_gfh(8)`; permanent-disable hanya mengunci bila GFH ada dan
  field `+0x2c == 0xc975e033`; cabang locked melompati keputusan
  USBDL [KODE dump SoC lain, EKSTRAP ke MT6833].
- Di pola yang sama, header tidak terbaca → `get_bl_gfh(8)` NULL →
  GFH permanent-disable dan GFH_BROM_CFG USB-disable tidak mengunci
  [EKSTRAP]. Inilah mekanisme test point/header hilang membuka BROM:
  GFH-nya hilang, bukan flag USBDL mengalahkan permanent-disable.
- Kasus publik header/boot region primer rusak berakhir di BROM
  port/stuck BROM, bukan boot salinan sebelah; UFS hanya menyajikan
  satu Boot LU aktif dan tidak pindah LU sendiri bila isi rusak
  [PUBLIK, brom-fallback-web]. Bukti lawan MT8163V adalah fallback
  salinan kedua dalam BOOT0 eMMC yang sama, bukan antar-LU UFS dan
  bukan MT6833.
- Tidak ada dump BootROM MT6833 publik di katalog SoC-BootROMs yang
  dibuka 29 Des 2026, dan tidak ada log publik P661N/MT6833 untuk
  rail UFS mati → PID teramati.

Ketidakpastian G3:

- **Efuse BROM cmd-disable terpisah** dicek sebelum GFH dan dapat
  mengunci walaupun GFH NULL [EKSTRAP]. Status efuse ini di P661N
  belum diketahui. Target config/SBC/DAA bukan bukti status efuse
  cmd-disable.
- UFS mati total dapat berbeda dari header rusak: inisialisasi UFS
  BootROM dapat timeout panjang, retry, hang, atau watchdog loop,
  bukan langsung parkir USBDL.
- Parkir `0x0003` belum otomatis berarti semua cmd BROM berguna.
  Sesudah itu tetap ada gerbang DA/auth/ARB/Kamakiri2 yang sudah
  dicatat laporan lain; hipotesis rail hanya menyerang pintu masuk,
  bukan menyelesaikan auth DA.
- Flag `BOOT_MISC0=0x444CFFFD` tidak bisa diandalkan sebagai pemicu
  tambahan: retensinya diragukan laporan RST_CON, dan bila header
  ternyata terbaca, permanent-disable membuat flag tidak dibaca.

Jawaban persis soal permanent-disable: **kalaupun parkir `0x0003`
karena header tidak terbaca, GFH permanent-disable tidak lagi
menghalangi cmd BROM, karena record-nya tidak pernah terbaca.
Yang masih dapat menghalangi adalah efuse cmd-disable terpisah,
bukan GFH `0xc975e033`.** Keyakinan mekanisme ini tinggi untuk
empat SoC yang dibedah, sedang–tinggi sebagai ekstrapolasi MT6833.

## 6. Urutan hipotetis donor-only

Urutan berikut adalah model analisis untuk donor pengorbanan dengan
capture dan jalur pulih fisik yang sudah siap. **Bukan instruksi
untuk unit brick/HP satu-satunya, dan bukan langkah yang sudah teruji.**

1. **Syarat sebelum apa pun:** capture Phoenix unit brick sudah aman;
   donor identik/sacrificial; baterai dan charger dalam keadaan
   diketahui; jalur pulih fisik jelas (power-cycle penuh/long-press/
   lepas daya) karena sesi preloader dapat hilang; tidak ada data
   penting yang hanya ada di UFS donor.
2. Baca dan simpan nilai awal CON0/MON/ANA VEMC, VUFS, VIO18, VM18,
   `TOP_RST_MISC 0x14a`, dan WDT_MODE. Ini baseline untuk membedakan
   perubahan host dari state firmware.
3. Siapkan konfigurasi reset sebelum rail disentuh: nilai hipotetis
   yang perlu dibuktikan adalah clear EXRST_EN dan/atau clear
   `RG_WDTRSTB_EN`, tanpa PWRHOLD. Urutan ini belum terbukti aman
   atau efektif; mengubahnya dapat melemahkan jalur reset pemulihan.
4. RMW hanya bit0: clear VEMC EN dulu, baca MON VEMC dan cek sesi
   masih hidup; lalu clear VUFS EN, baca MON VUFS. Jangan tulis CON0
   nol penuh, jangan geser VOSEL, jangan sentuh VIO18/VM18/VEFUSE.
   Alasan urutan VEMC sebelum VUFS adalah shutdown VCC sebelum
   VCCQ2 secara konsep [INFER], bukan urutan datasheet part P661N.
5. Bila MON tidak berubah, sesi mati, atau PMIC shutdown: hipotesis
   berhenti di G1/G2; pulihkan dengan power-cycle penuh. Jangan
   menaikkan sabotase ke VIO18/VM18/buck induk.
6. Bila MON berubah dan sesi hidup: picu reset AP via WDT SWRST,
   bukan PWRHOLD dan bukan cmd `0x80`. Amati enumerasi: tetap
   `0x2000` berarti rail pulih/header terbaca; `0x0003` berarti
   kandidat BROM; hilang/loop berarti hang, shutdown, atau timeout.
7. Bila `0x0003`: uji cmd BROM secara read-only dulu untuk
   membedakan enumerasi saja vs cmd-enabled, termasuk kemungkinan
   efuse lock. Jangan langsung menganggap DA bisa menulis.
8. Jalur pulih yang diharapkan: power-cycle PMIC penuh menjalankan
   PSEQ dan mengembalikan rail. Bila UFS tidak kembali normal
   sesudah itu, dugaan bergeser ke korupsi FTL/metadata atau kerusakan
   elektrik, bukan sekadar setting register volatile.

## 7. Risiko

| Risiko | Penilaian | Mekanisme |
|---|---|---|
| Kehilangan jalur preloader/Phoenix | **Tinggi sebagai risiko misi** | Bila rail tetap mati tetapi BROM tidak cmd-enabled, unit kehilangan `0x2000` yang sekarang masih berguna sampai power-cycle fisik berhasil |
| Korupsi UFS/FTL | **Sedang, dampak tinggi** | Putus VCC/VCCQ2 saat background write/GC/wear-leveling/cache flush dapat merusak metadata, bukan hanya boot LU |
| Brownout tidak bersih | **Sedang** | Rail turun melewati daerah tak terdefinisi; UFS/controller hang dan hanya pulih sesudah semua supply di bawah ambang cukup lama. Contoh datasheet UFS 3.1 mensyaratkan VCC/VCCQ <0,5 V ≥1 ms sebelum naik lagi [PUBLIK] |
| Back-powering / latch-up | **Rendah–sedang, belum terukur** | VCC mati sementara VCCQ/VCCQ2/sinyal M-PHY/RST/REFCLK hidup dapat memberi arus parasit lewat clamp/ESD; risiko naik karena VCCQ 1,2 V belum terpetakan |
| PG/OC shutdown PMIC | **Sedang** | Rail sequence hilang dapat dianggap power-good fault dan mematikan PMIC/full reset, menghasilkan mati/loop bukan BROM |
| Domain AP/DRAM ikut jatuh | **Tinggi bila VIO18/VM18/buck disentuh** | Rail itu bukan khusus UFS; sesi USB/reset terkendali dapat hilang seketika |
| Bit CON0 tak dikenal | **Sedang bila tulis penuh; rendah–sedang bila RMW bit0** | `0xc7` menulis 16-bit absolut; bit selain EN belum terpetakan publik |
| VOSEL tak valid | **Tidak diketahui** | Indeks 0 di tabel driver bukan bukti 0 V; jangan dipakai |
| eFuse terbakar | **Rendah/tidak terbukti** | VEFUSE adalah LDO supply, bukan perintah burn; tidak ditemukan jalur rail PMIC ke penulisan efuse SoC. Brownout fault injection teoretis tidak sama dengan bukti mekanisme |
| Permanent-disable berubah | **Tidak ada mekanisme** | GFH di header UFS tidak berubah karena rail mati; ia hanya tidak terbaca bila header gagal dimuat |
| Charger/baterai mengubah hasil | **Sedang** | Charger dapat memicu charger boot/PSEQ ulang; tanpa charger unit dapat mati sampai pwrkey. Perilaku board P661N belum terukur |

## 8. Vonis per gerbang

| Gerbang | Vonis | Keyakinan |
|---|---|---|
| Alamat/bit VEMC & VUFS | Terbukti dari header+driver publik | Tinggi |
| `0xc7` bisa menulis alamat itu | Ya, tanpa whitelist | Tinggi ±95% |
| Pemetaan VEMC=VCC, VUFS=VCCQ2 di P661N | Masuk akal, belum skematik | Sedang–tinggi |
| VCCQ 1,2 V terjangkau `0xc7` | Belum terpetakan | Rendah |
| G1 clear EN memutus rail fisik | Belum terbukti | 55–70% penilaian |
| G2 setting bertahan reset AP | Gerbang terlemah | 25–45% reset biasa |
| G3 BROM cmd bila UFS benar-benar tak terbaca | Masuk akal ekstrapolasi | 70–85% kondisional |
| GFH permanent-disable menghalangi bila header tak terbaca | Tidak, GFH NULL | Tinggi mekanisme, ekstrapolasi MT6833 |
| Efuse cmd-disable menghalangi | Mungkin, status P661N tidak tahu | Tidak diketahui |
| Gabungan sampai BROM cmd berguna | **Bersyarat lemah, donor-only** | **10–25% penilaian** |

Kesimpulan praktis: hipotesis ini **tidak layak mengorbankan sesi
Phoenix/preloader unit brick**. Nilai informasinya hanya pada donor
sacrificial sesudah capture aman, dengan pertanyaan pertama yang
paling murah secara risiko: apakah RMW clear EN VEMC/VUFS mengubah
MON dan sesi tetap hidup, lalu apakah power-cycle penuh memulihkan
normal. Tanpa bukti G1 dan G2 itu, lompat langsung ke reset adalah
menumpuk tiga ketidakpastian sekaligus.

## 9. Sumber primer/publik yang dibuka

Semua URL diakses/dibuka atau diverifikasi dari hasil pencarian pada
**29 Des 2026**, kecuali disebut lemah.

1. Header register MT6359, patch MediaTek:
   https://lore.kernel.org/all/1571218786-15073-3-git-send-email-Wen.Su@mediatek.com/
2. Header register MT6359, seri patch terkait:
   https://lore.kernel.org/linux-mediatek/1580958411-2478-3-git-send-email-Wen.Su@mediatek.com/
3. Driver regulator MT6359:
   https://android.googlesource.com/kernel/common/+/75d840c0f5d79b4d71ecb8743ad3e7f82dd206a7/drivers/regulator/mt6359-regulator.c
4. Layout `TOP_RST_MISC`, `RG_WDTRSTB_EN/MODE/DEB`, alias SET MT6359P:
   https://lore.kernel.org/linux-input/20261126000706.15649-1-iasnezhkov@gmail.com/
5. Driver WDT MediaTek, `WDT_MODE_EXRST_EN`, `WDT_SWRST_KEY=0x1209`:
   https://android.googlesource.com/kernel/common/+/refs/tags/android14-6.1-2025-04_r2/drivers/watchdog/mtk_wdt.c
6. Datasheet UFS 2.2 Intelligent Memory, VCC/VCCQ2/VCCQ NC:
   https://strapi.intelligentmemory.com/uploads/DS_IM_UFS_2_2_GC_Silver_IMF_2_B1zz_H2_C0_A1_E3zz_A0000_V0_85_dabdac7fe0.pdf
7. Datasheet UFS 3.1 Intelligent Memory, VCC/VCCQ dan power-cycle:
   https://strapi.intelligentmemory.com/uploads/DS_IM_UFS_3_1_GC_Silver_IMF_3_B1zz_H2_A3_A1x3zz_A0000_automotive_v0_86_2477409744.pdf
8. Binding UFS platform, pemisahan VCC/VCCQ/VCCQ2:
   https://www.kernel.org/doc/Documentation/devicetree/bindings/ufs/ufshcd-pltfrm.txt
9. Contoh binding MediaTek `vcc-supply` dari VEMC, board lain:
   https://lkml.indiana.edu/2611.3/12054.html
10. Contoh binding MediaTek `vcc-supply` dari MT6359 VUFS 1,8 V,
    board lain:
    https://patchwork.kernel.org/project/linux-mediatek/patch/20251023-mt8196-ufs-v3-2-0f04b4a795ff@collabora.com/
11. Arsip dump BootROM publik, katalog tanpa MT6833:
    https://github.com/Zenofex/SoC-BootROMs
12. Dekompilasi `check_brom_cmd_disabled()` MT6761:
    https://itssho.my/blog/article/unlocking-kyocera-ky42c
13. MT8163V: dua salinan preloader BOOT0, keduanya rusak → Download
    Mode; bukti lawan terbatas eMMC/SoC lain:
    https://www.fox-it.com/nl-en/there-s-a-hole-in-your-soc-glitching-the-mediatek-bootrom/

Sumber lemah, tidak dijadikan bukti utama:

- Urutan power-on MT6359VP/A, salinan datasheet tidak resmi:
  https://www.scribd.com/document/758332750/Mt6359-Mt6359vp-A-Group-a-Power-on-Sequence-1
- Klaim repair Dimensity 700 soal rail UFS, bertentangan sebagian
  dengan driver resmi:
  https://www.facebook.com/mtinfotechkolkata/posts/pfbid0HTjMjyoFfLPqwi61bFSUsfofADjR6dFaBRvPj8kwjfof2RCPgFCWEjwfVHX84Jx4l
