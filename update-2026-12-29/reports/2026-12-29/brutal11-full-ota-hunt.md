# Brutal11 — Hunt paket full OTA resmi P661N (29 Des 2026)

Web publik saja. Tidak unduh paket besar, tidak login/beli/pesan,
tidak sentuh HP, tidak jalankan prober. Unit brick anonim.
Acuan: `brutal10-recovery-bedah.md` (gerbang paket: hanya full OTA
resmi bertanda tangan releasekey yang lolos sideload/SD; incremental
ditolak `update_engine_sideload`) + `brutal10-platform.md` §9.
Cek live 29 Des 2026 ±17:26–17:45 WIB. Primer dibuka via Moli
(Moli) kecuali disebut crawl pencarian.
Label: **[PRIMER]** dibuka langsung, **[AGREGATOR]** indeks pihak
ketiga, **[KLAIM]** tanpa log/bukti isi.

## Vonis ringkas

1. **Full OTA resmi P661N: NOL terindeks publik di semua platform
   yang disisir.** Bukan "belum ketemu satu" — rantai OTA publik
   model ini sekarang terpetakan utuh dan isinya **10 paket,
   semuanya incremental** (§1). Ini mengoreksi brutal10-platform
   §9 ("nol paket OTA terindeks"): yang benar nol **full**;
   incremental-nya ada, terindeks, dan justru membuktikan jalur
   distribusi resminya memang incremental-only.
2. **Distribusi resmi P661N = Google OTA API incremental.**
   Server yang sama yang di-query prober (§3) hanya pernah
   menawarkan incremental untuk model ini, Feb 2024–Jul 2025,
   Android 13 terus, tanpa major upgrade — syarat satu-satunya
   prober bisa memberi full (§3) tidak pernah terpenuhi.
3. **Build terakhir = `250723V660`, SPL `2025-07-05`, tidak ada
   update sesudahnya** (dicek OTAChecker 17–22 Des 2026: "No
   update"). Fingerprint sistem persisnya di §2.
4. **Kanal servis resmi (Carlcare) menawarkan "Peningkatan
   Perangkat Lunak" sebagai layanan di service center, bukan
   unduhan full OTA publik** (§4). Paket servis yang beredar
   publik kelasnya scatter/SWD (V660 HalabTech, V680 Hovatek),
   bukan OTA zip — tidak memenuhi gerbang brutal10 §2e.
5. Peluang cabang OTA tidak naik: paket yang dibutuhkan recovery
   (full) adalah paket yang tidak pernah didistribusikan publik
   untuk model ini. Sisa harapan full OTA hanya bila kanal servis
   internal punya paket semacam itu dan mau memberikannya —
   tidak ada bukti publiknya, dan itu bukan jalur unduh.

## 1. Rantai OTA publik P661N — 10 paket, semua incremental

**[PRIMER, Moli 29 Des]** OTAChecker halaman device:
`itel P55 5G itel-P661N`, product `P661N-GL`, "10 OTAs · Android 13
· Built Feb 2024 – Jul 2025", newest build `250723V660` (Jul 2025)
"No update · checked 7 days ago", signed by RoyChen · TRANSSION
(cert `8826d206…ccfcd` — sama persis fingerprint sertifikat
otacerts brutal10 §2a).
https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL

| Build (OTA) | Dari → Ke | Tipe | Ukuran |
|---|---|---|---|
| 2024-02-26 | 240104V7 → 240226V37 | Incremental | 126,69 MB |
| 2024-03-22 | 240226V37 → 240322V53 | Incremental | 52,56 MB |
| 2024-05-16 | 240322V53 → 240516V80 | Incremental | 569,27 MB |
| 2024-07-15 | 240516V80 → 240716V87 | Incremental | 423,8 MB |
| 2024-09-11 | 240716V87 → 240911V124 | Incremental | 1,44 GB |
| 2024-11-13 | 240911V124 → 241113V437 | Incremental | 326,8 MB |
| 2025-01-06 | 241113V437 → 250106V612 | Incremental | 582,58 MB |
| 2025-03-12 | 250106V612 → 250312V631 | Incremental | 88,47 MB |
| 2025-05-14 | 250312V631 → 250514V641 | Incremental | 99,56 MB |
| 2025-07-22 | 250514V641 → 250723V660 | Incremental | 99,93 MB |

- Nama paket pola `P661N-H334IJKLN-T-GL-<dari>-<ke>_<timestamp>`
  (varian awal `H334IJKL` tanpa N). Unduhan menunjuk
  `android.googleapis.com` (host Google OTA API), situsnya
  sendiri menyatakan "No firmware is hosted – only links are
  provided" dan hanya mendukung vendor pengguna Android OTA API.
  https://otachecker.com/
- Ukuran besar (1,44 GB V124) **bukan** full: tetap dilabeli
  Incremental dan mensyaratkan build asal persis. Jangan tertipu
  ukuran.
- Pencarian `site:otachecker.com "Full update" itel` 29 Des:
  nol hasil full; semua yang kembali incremental. Kelas
  distribusi itel di indeks ini memang incremental.
- **[AGREGATOR]** `mouseos/ota-archive` (GitHub, ditemukan sesi
  ini) mengarsipkan OTA Google per fingerprint dengan field
  `otaType` full|incremental, sumber sebagian dari OTAChecker;
  query P661N di sana tidak mengembalikan entri model ini.
  https://github.com/mouseos/ota-archive

Konsekuensi brutal10: kesepuluh paket ini **ditolak** di gerbang
§2d (incremental, snapshot tidak bisa dibuat di recovery),
termasuk yang exact-source sekalipun. Keberadaannya tidak
membuka sideload; nilainya hanya peta build/SPL (§2) dan bukti
kelas distribusi.

## 2. Fingerprint + SPL persis

**[PRIMER, Moli 29 Des]** Metadata OTA terakhir (#14201):
https://otachecker.com/ota/14201/itel-P661N-250514V641-to-250723V660

- Postcondition (sistem):
  `Itel/P661N-GL/itel-P661N:13/TP1A.220624.014/250723V660:user/release-keys`,
  sdkLevel 33, **SPL `2025-07-05`**, timestamp `1753218744`,
  type AB, incremental.
- Precondition: fingerprint sama dengan incremental `250514V641`.
- PartitionState postcondition menunjukkan fingerprint per
  partisi berbeda nomor: boot/product/system_ext
  `…/250723V1644`, system `Itel/TSSI/FULL-64-ARMV82:13/…/250723V501`,
  **vendor `Itel/P661N-GL/itel-P661N:12/SP1A.210812.016/250723V610`**.
  Jadi fingerprint Android 12/SP1A adalah fingerprint **partisi
  vendor**, bukan fingerprint sistem — konsisten dengan acuan
  brutal10 (`…:12/SP1A.210812.016/250106V571`, SPL 2025-01-05)
  yang sejaman build sistem V612 (SPL sama 2025-01-05, di bawah).
  Nomor incremental vendor ≠ sistem; jangan campur saat
  membandingkan build unit.
- Partisi di metadata OTA V660: boot, product, system,
  system_ext, tr_carrier, tr_company, tr_mi, tr_preload,
  tr_product, tr_region, tr_theme, vendor. **Tidak ada
  lk/preloader** di daftar partitionState — sejalan peringatan
  brutal10 §2d: OTA resmi pun tidak memperbaiki lk/preloader.

SPL rantai akhir **[PRIMER, Moli 29 Des, metadata per OTA]**:

| Ke build | SPL | Timestamp |
|---|---|---|
| 250106V612 | 2025-01-05 | 1736150022 |
| 250312V631 | 2025-03-05 | 1741764492 |
| 250514V641 | 2025-05-05 | 1747228975 |
| 250723V660 | 2025-07-05 | 1753218744 |

Fingerprint sistem tiap build = pola §2 dengan incremental
diganti; 11 fingerprint terindeks (10 transisi + build awal V7).
Untuk gerbang brutal10 §2e, angka pembanding unit brick tetap
build/SPL unit itu sendiri — belum diketahui. Bila unit ternyata
di V660, full OTA yang lolos harus timestamp ≥ `1753218744` dan
SPL ≥ `2025-07-05`; paket semacam itu tidak ada di rantai publik
karena V660 adalah ujungnya.

## 3. Prober OTA — kenapa tidak akan memberi full untuk model ini

- **[PRIMER, Moli 29 Des]** `ramabondanp/transsion-ota-prober-old`
  (112 commit): P661N terdaftar di README bagian ITEL.
  `configs/config-P661N.yml` persis: oem `Itel`, product
  `P661N-GL`, device `itel-P661N`, android_version `13`,
  build_tag `TP1A.220624.014`, **incremental `250723V660`**,
  model `itel P55 5G`. Riwayat file: commit 22 Sep 2025
  "Update configs up to 8-8-2025" — config sudah di build
  terakhir, tidak ada build sesudah V660 yang dikejar.
  https://github.com/ramabondanp/transsion-ota-prober-old/blob/master/configs/config-P661N.yml
- Batasan tertulis repo itu sendiri (README, dibuka primer):
  hanya device pengguna server OTA Google; hanya paket terbaru
  untuk build di config; **"Unless it is a major Android upgrade
  (11 -> 12), the prober will only get links for incremental OTA
  packages."** P661N Android 13 di seluruh rantai §1 — major
  upgrade tidak pernah terjadi, jadi prober untuk model ini
  secara desain hanya bisa mengembalikan incremental (yang
  ditolak recovery brutal10 §2d) atau kosong di V660.
- Upstream `tangalbert919/google-ota-prober` batasan sama persis
  **[crawl 29 Des]**. https://github.com/tangalbert919/google-ota-prober
- Prober **tidak dijalankan** sesi ini (di luar izin; dan hasilnya
  sudah ditentukan batasan di atas + status "No update" V660 §1).
  Menjalankannya dengan fingerprint lama hanya akan memancing
  incremental berikutnya dalam rantai §1 — sudah terindeks semua.

## 4. Kanal servis resmi

- **[PRIMER, Moli 29 Des]** Carlcare Indonesia
  (http://carlcare.com/id/): layanan yang ditampilkan termasuk
  **"Peningkatan Perangkat Lunak"** (Software Upgrade), Reservasi
  Online, Perbaikan Profesional, Pusat layanan, Periksa Garansi.
  Tidak ada halaman unduh firmware/OTA publik di permukaan itu;
  upgrade software diposisikan sebagai layanan service center.
- **[crawl 29 Des]** Artikel Carlcare "How to Update itel Phone
  System and Software": jalur resmi = System Update app di HP,
  atau datang ke Carlcare (gratis dalam garansi) untuk update
  sistem. Tidak menyebut paket full OTA yang bisa diunduh
  sendiri. (Fetch primer halaman ini via Moli gagal timeout/
  approval tidak terjawab sesi ini — tidak diulang; isi dari
  crawl pencarian, kelasnya lebih lemah dari primer.)
  https://www.carlcare.com/ke/tips-detail/how-to-update-itel-phone-system-and-software/
- **[crawl 29 Des]** `site:itel-mobile.com support download
  firmware software update` = no results. Tidak ada portal
  unduh firmware resmi itel yang terindeks.
- Paket servis yang beredar publik tetap kelas scatter, bukan
  OTA: HalabTech `P661N-H334IJKLN-T-GL-250723V660.zip` 6,76 GB
  (listing 2026-11-29, isi tidak terverifikasi, brutal10 §9)
  dan **[crawl 29 Des]** Hovatek/MEGA
  `[Hovatek] Itel Power 55 (P661N-H334IJK-T-GL-231124V680).7z`
  4,11 GB (build Nov 2023, jauh lebih tua dari rantai §1).
  Keduanya bukan paket sideload; nama/ukuran saja tidak
  membuktikan isi, dan tidak diunduh sesi ini.
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Transsion SWD disebut blog teknisi **[KLAIM]** sebagai tool
  after-sales resmi untuk paket scatter/PAC — itu jalur flash
  servis (auth/SLA), bukan sumber full OTA zip, dan di luar
  cakupan hunt ini selain penanda kelas paket.

Artinya kanal servis tidak mengubah vonis unduhan: yang bisa
diminta ke Carlcare adalah **jasa flash/upgrade di tempat**,
bukan berkas full OTA untuk sideload sendiri. Apakah mereka
punya paket full OTA internal (bukan scatter) tidak terbukti
publik; menanyakannya adalah tindakan ke pihak luar, di luar
sesi ini.

## 5. Platform lain yang disisir — nol full

Query 29 Des 2026, semua nol paket full OTA P661N:

- Pencarian umum: `itel P661N OTA full`, `"P661N-H334" OTA`,
  `"P661N-GL" OTA`, `"P661N" payload.bin/ota.zip/update.zip`,
  `android.googleapis.com/packages/ota-api itel P661N`,
  archive.org P661N — yang kembali hanya scatter V660, prober,
  dan halaman generik. Nol URL paket OTA full.
- XDA (`site:xdaforums.com itel P661N P55 5G OTA firmware`):
  nol thread model ini; hasil generik chip/model lain.
- Hovatek (`site:hovatek.com P661N`): no results (paket Hovatek
  yang ada muncul via MEGA, §4, kelas scatter lama).
- Needrom (`site:needrom.com itel P55 5G P661N`): no results.
- RomPalace: tidak ada entri P661N (brutal10 §9, API
  `not_found`; tidak diulang sesi ini).
- Situs firmware agregator (mobifirmware, androidfirmwarefile,
  androidmtk): listing "P661N Firmware Stock Rom (Flash File)"
  kelas scatter/flash file, tanpa daftar isi OTA, tanpa
  metadata payload — bukan full OTA, tidak dibuka lebih jauh
  karena kelasnya sudah gugur untuk gerbang brutal10.
- AliExpress/devicesfaq/blog "Android 14 update P55 5G":
  **[KLAIM karangan]** — bertentangan rantai primer §1 (Android
  13 sampai V660 Jul 2025, no update Des 2026). Gugur, jangan
  kutip sebagai bukti upgrade.

## 6. Vonis per jalur sesudah hunt ini

| Jalur paket | Vonis |
|---|---|
| Full OTA resmi unduhan publik | **Tidak ada terindeks** (§1, §5). Cabang sideload/SD brutal10 tetap tanpa paket. |
| Incremental resmi (10 paket, §1) | Ada dan resmi, tapi **ditolak recovery** brutal10 §2d. Bukan jalan. |
| Prober OTA (fingerprint apa pun) | Hanya incremental / kosong di V660 (§3). Bukan jalan full. |
| Scatter servis V660/V680 | Bukan OTA, isi tak terverifikasi, butuh jalur flash auth. Di luar gerbang recovery. |
| Carlcare software upgrade | Layanan di tempat (§4), bukan berkas. Satu-satunya kanal resmi yang tersisa untuk software, dengan syarat unit diterima servis. |
| Full OTA internal servis (andaikan ada) | Tidak terbukti publik; tidak bisa diunduh/diminta dalam sesi ini. |

Urutan lapangan tidak berubah dari brutal10 §8. Hunt ini hanya
menutup pertanyaan "full OTA-nya dicari di mana": jawabannya
tidak ada di publik, dan distribusi resminya memang tidak pernah
mengeluarkannya untuk model ini.

## Batas + pengecualian eksplisit (99%)

Vonis berlaku 99% untuk **material publik terindeks per 29 Des
2026 ±17:45 WIB + binary acuan brutal10**. Pengecualian eksplisit
(1% + di luar cakupan): (a) paket full OTA internal Transsion/
Carlcare, grup privat, dan menu vendor di balik login/kredit
tidak disentuh — ketiadaan publik bukan bukti paket internal
tidak ada; (b) OTAChecker adalah agregator pihak ketiga atas
Google OTA API: rantai 10 paketnya konsisten internal (nama,
metadata, cert sama dengan otacerts acuan) tapi kelengkapan
sebelum Feb 2024 / varian region selain `P661N-GL` tidak
dijamin — varian region lain, bila ada, pre-device-nya belum
tentu cocok; (c) isi scatter V660/V680 tidak diverifikasi
(tidak diunduh); (d) build/SPL/slot/loan unit brick belum
diketahui, jadi syarat paket persis unit belum bisa diangka
selain pola §2; (e) satu fetch primer (artikel Carlcare KE)
gagal timeout/approval sesi ini dan tidak diulang — klaim §4
soal artikel itu bersandar crawl, bukan primer. Tidak ada
unduh besar/login/beli/pesan/sentuh HP/jalankan prober dalam
putaran ini.
