# Brutal30 — sisir semua platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, tanpa login/beli/pesan/grup privat/sentuh HP/flash/
unduh paket. Cek live 30 Des 2026 ±05:02–05:04 WIB.
Baseline anti-daur-ulang: `brutal29-platform.md` (cutoff ±04:53 WIB
30 Des 2026). Jendela baru hanya ±10 menit; material bertanggal
≤04:53 WIB 30 Des = ledger, bukan temuan baru. Primer dibuka via
Moli (browser riset lokal) kecuali
disebut crawl pencarian. Label: **[PRIMER]** dibuka langsung,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** vendor/blog tanpa
log uji yang bisa dibuka, **[AGREGATOR]** indeks/CVE/forum pihak
ketiga. Klaim tanpa log = gugur eksplisit.
Tambahan sudut brutal30: CVE-2026-0073 adbd (§9).

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal29** (±04:53 WIB 30 Des, ±10 menit sebelumnya). Semua
permukaan sesi ini: material lama di ledger (tanggal material
≤29 Des, mayoritas ≤22 Des), klaim vendor/blog tanpa log
Transsion MT6833 yang bisa dibuka, atau agregator yang konsisten
"no PoC". Nol log BROM 0x0003 MT6833 Transsion, nol commit/issue
TXWIN baru, nol dump BootROM MT6833, nol PoC/patch-diff
CVE-2026-68669 bernama repo selain repo riset sendiri, nol
PL-exploit MT6833 Transsion berlog, nol DA/auth bocor baru.
Pembanding Oppo A79 / Samsung A146P tetap pra-patch-Des 2026.
OTA P661N tetap nol full OTA. Angka crawl V660 HalabTech diam
persis di **86 visits / 1 download** (sama brutal24–29; crawl
bertanda 3 hari, isi/hash tetap nol). Klaim agregator menyimpang
SOCRadar "3 PoC repos" (§2) tetap tanpa nama repo yang bisa
dibuka; primer Moli sesi ini gagal SSL lagi (bukan bukti baru,
celah dicatat). Sudut baru CVE-2026-0073 (§9): PoC publik ADA,
tapi Android 14/15/16/16-qpr2 + wireless debugging hidup +
sudah pernah pairing + jaringan sama, hasil shell uid 2000 di
Android yang sudah boot — P661N stok Android 13 dan unit brick
di preloader tidak memenuhi syarat apa pun; tidak menggeser
vonis unbrick. Sisa hidup ledger tetap: TXWIN primitif +
capture Phoenix + cek LK fastboot/recovery. Probabilitas
unbrick gratis tidak digeser putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 30 Des ±05:02 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 Commits**, Issues 1. Nol commit/issue/fork
  pengembangan, nol MT6833. Sama persis brutal20–29.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 30 Des ±05:02–05:03 WIB]**
  `Zenofex/SoC-BootROMs/tree/main/mediatek`: grep mt68xx sesi
  ini persis mt6853/mt6855/mt6877/mt6893/mt6895
  `.bootrom.bin`, **`mt6833` count 0**. Dump BootROM MT6833
  tetap tidak ada.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 30 Des ±05:02 WIB]** Bulletin MediaTek
  Desember 2026: Published 2026-12-07, **Updated 2026-12-28**;
  "not aware of any active exploitation". Sama brutal20–29.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, Moli 30 Des ±05:02 WIB]** vulnerable.now: Public
  exploit **"None found / No exploit indexed"**, Exploited
  **No reports**, EPSS **0.372%**, patch ALPS11059162/MSV-8112
  tanpa fixed version. Nol perubahan dari brutal29.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, konsisten, crawl 30 Des ±05:02 WIB]** it-sb.ch
  (riset 7 Des): PoC-in-GitHub/Metasploit/Exploit-DB kosong.
  PatchCVE (modified 7 Des, exploit unproven). FlawDB/CVE
  Ledger (crawl ≤1 jam, record 7 Des): no public exploit.
  Nol PoC bernama repo baru.
  https://www.it-sb.ch/en/cve.php?id=CVE-2026-68669
- **[AGREGATOR menyimpang — gugur]** SOCRadar (crawl <1 jam,
  record updated 7 Des) tetap mengklaim "3 public PoC
  repositories reported; 0 marked weaponized" tanpa nama repo
  di hasil pencarian; primer Moli sesi ini **gagal lagi**
  (SSL UNEXPECTED_EOF, ±05:03 WIB) — bukan nama repo baru,
  bukan bukti ketiadaan. **[PRIMER, Moli 30 Des ±05:03 WIB]**
  cvefeed terbaca (Published Dec 7, 2026, Last Modified Dec 7,
  2026); repo bernama satu-satunya di ledger tetap repo riset
  sendiri. Klaim SOCRadar tanpa nama/log tidak menggeser
  vonis; dicatat supaya tidak didaur ulang sebagai "temuan"
  putaran berikut.
  https://cve.socradar.io/cve/CVE-2026-68669
  https://cvefeed.io/vuln/detail/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" MT6833 Infinix Tecno itel` 30 Des
  ±05:02 WIB: nol log. Teratas sama persis brutal24–29:
  frpb.in (crawl 3 jam; PID 0x0003 hanya untuk Helio lama
  MT6765/MT6768, bukan log MT6833 Transsion), UMT v0.6 2023,
  TFM V4.0.0 GSM-Forum 8 Des (daftar model MT6833, tanpa log),
  gsm24h FRP guide (Jan/Okt 2026). **[KLAIM generik — gugur.]**
  Nol `vid_0e8d&pid_0003` + HwCode 0989 dari itel/Infinix/Tecno
  MT6833 di semua platform putaran ini.
  http://frpb.in/tools/transsion-frp-bypass

## 4. XDA / Reddit / Hovatek / SourceForge / YouTube

- Query MT6833 preloader exploit Transsion + XDA/Hovatek/
  Reddit/SourceForge 30 Des ±05:02 WIB: nol thread/post/proyek
  baru kasus ini; hasil kembali agregator CVE-2026-68669
  (record 7 Des), blog unbrick generik, topik GitHub brom
  24 repo (crawl 2 hari), gsm6 V6 (update 37 hari). Sama
  brutal20–29.
- YouTube `site:youtube.com MT6833 preloader exploit
  Transsion BROM P661N` 30 Des ±05:03 WIB: nol video berlog
  0x0003/TXWIN terindeks; teratas TSM 2026.12.14 (14 hari,
  Transsion auth MT6768/MT6789, bukan MT6833), kelas BROM
  generik (9 hari), Pandora 10.4.0 (17 hari, MT6835 bukan
  MT6833), TFT MTK generik (3 hari, tanpa MT6833 Transsion
  berlog). Video 1 hari terakhir (Unisoc unlock) bukan
  MT6833 Transsion berlog. Deskripsi ≠ log.

## 5. Vendor tool — permukaan sama, kelas sama

- **[PRIMER, Moli 30 Des ±05:02 WIB]** TFM resmi
  tfmtool.com/downloads: rilis teratas tetap **TFM Tool Pro
  V4.3.0** (December 22, 2026; chip baru MT6858/MT6899/
  MT6989) — nol MT6833 baru, nol P661N/X6711, nol log.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** Indeks blog vendor sesi ini
  (gsm6 news teratas 25 Des: TSM V2026.12.22, Cheetah
  V2026.12.22.108.0, ART v8.0.8.8) berhenti sebelum cutoff
  04:53 WIB. Tetap tanpa log Transsion MT6833 patch 2024+.
  **[KLAIM — gugur sebagai bukti.]**
- Pandora/Chimera/UMT/AMT/TMT: nol changelog/log baru sejak
  cutoff di hasil pencarian sesi ini.

## 6. DA/auth bocor — tetap nol

- Query DA/auth Transsion MT6833 30 Des ±05:03 WIB hanya blog
  generik lama (berita CVE-2026-68600 DA 8 Des, panduan
  SPFT/DA matching gsm6, TSM V2026.12.22 — semua tanpa
  DA/auth/hash/log Transsion MT6833). **[KLAIM generik —
  gugur.]** Nol DA/auth Transsion MT6833 bocor baru yang
  bisa diverifikasi hash/log.
  https://news.gsm6.com/2026/12/mediatek-download-agent-cve-2026-68600-physical-access/
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh; telegramindex tidak diulang sesi
  ini (izin kedaluwarsa brutal19 masih berlaku, celah
  §Batas).

## 7. Pembanding pasca-patch — tetap pra-Des

- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 30 Des
  ±05:02 WIB]** SamFrew latest build tetap `A146PXXSMEZK1`,
  released Dec 15, 2026, patch **November 2026** (49/51
  region). Nol build sesudah EZK1 terindeks.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks. Query 30 Des ±05:03 WIB hanya artikel patch
  Des generik Android 17 + satu halaman OTA manual Oppo
  patch **November 2026** (crawl 4 jam, model tidak terikat
  A79 di hasil) — bukan paket A79 Des. Vonis brutal20–29
  berdiri.
- Jalur diff pasca-patch tetap menunggu paket Des 2026+
  vendor MT6833 mana pun yang masih didukung; belum ada
  terindeks.

## 8. OTA P661N + isi V660

- **OTA:** **[PRIMER, Moli 30 Des ±05:02 WIB]** OTAChecker
  P661N-GL tetap "10 OTAs · Android 13 · Built Feb 2024 –
  Jul 2025", newest `13 250723V660 (Jul 2025) No update ·
  checked 7 days ago`, semua incremental. Nol full OTA
  resmi terindeks.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL, bukan primer]** listing HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip` 6.76 GB, listing
  2026-11-29 12:34:39, **86 visits / 1 download** — diam
  persis dari brutal24–29 (crawl bertanda 3 hari). Query nama
  persis: nol mirror, nol daftar isi, nol hash, nol
  scatter/preloader terpublikasi. Primer Moli HalabTech
  tidak diulang (izin kedaluwarsa brutal19).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Nilai V660 tidak berubah: bahan diff preloader pasca-V641
  **bila** diperoleh sah dan diverifikasi hash/offset;
  unbrick hari ini nol.

## 9. Sudut baru brutal30 — CVE-2026-0073 adbd

- **[PRIMER, Moli 30 Des ±05:03 WIB]** Android Security
  Bulletin—May 2026: *Published May 4, 2026 | Updated May 7,
  2026*; patch level **2026-05-01** atau sesudahnya menutup
  semua isu. Tabel System: **CVE-2026-0073, RCE, Critical,
  Updated AOSP versions 14, 15, 16, 16-qpr2**; subkomponen
  Google Play system updates = **adbd**. Android 13 tidak
  terdaftar.
  https://source.android.com/docs/security/bulletin/2026/2026-05-01
- **PoC publik: ADA** (bukan sejak cutoff; material lama).
  **[PRIMER, Moli 30 Des ±05:03 WIB]**
  `tc4dy/CVE-2026-0073-PoC-Exploit`: Fork 12, Star 19,
  40 Commits; README menyatakan Wireless Debugging Android
  14/15/16, Android 13- = No, patch 2026-05-01, mekanisme
  `EVP_PKEY_cmp()` type confusion (sertifikat EC/Ed25519 vs
  kunci RSA tersimpan). Indeks pencarian: published
  2026-12-28, updated 1 hari lalu — sebelum cutoff brutal29.
  Repo PoC lain terindeks sejak Mei 2026 (mis.
  MartinPSDev, created 2026-05-06). PoC tidak dijalankan,
  tidak diunduh sesi ini.
  https://github.com/tc4dy/CVE-2026-0073-PoC-Exploit
- **Syarat eksploitasi** (agregator/writeup konsisten dengan
  bulletin): Android sudah boot, developer options +
  wireless debugging/ADB-over-network hidup dan terjangkau,
  perangkat sudah pernah pairing (kunci RSA ada di
  `/data/misc/adb/adb_keys`), penyerang di jaringan lokal
  sama, patch level sebelum 2026-05-01. Hasil: shell
  sebagai uid 2000 (shell), bukan root, bukan BROM/preloader.
- **Relevansi P661N: nol untuk unbrick.** Stok P661N =
  Android 13 (§8, di luar cakupan bulletin); unit brick
  berhenti di preloader — tidak ada Android boot, tidak ada
  adbd, tidak ada wireless debugging, tidak ada jaringan.
  Bahkan pada unit Android 14+ yang boot normal, shell
  uid 2000 tidak menulis partisi boot-chain terkunci dan
  tidak menggantikan DA/auth/TXWIN. Sudut ini ditutup
  sebagai bukan jalur unbrick; tidak didaur ulang putaran
  berikut kecuali ada bukti cakupan Android 13/preloader
  (bertentangan dengan bulletin primer).

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 30 Des 2026 ±05:04 WIB**, jendela baru sejak
brutal29 ±04:53 WIB 30 Des. Pengecualian eksplisit (1% + di
luar cakupan): (a) grup privat Telegram/WhatsApp/Facebook
dan menu vendor di balik login/kredit/akun tidak disentuh;
(b) komentar YouTube tak terindeks teks; (c) OTA/paket belum
terindeks, isi V660, log teknisi tak terpublikasi; (d)
build/state slot/misc/efuse unit brick tidak diketahui —
offset TXWIN dan cabang recovery/META hanya sekuat asumsi
itu; (e) primer HalabTech + sisa telegramindex tidak
diulang sejak izin kedaluwarsa brutal19 — isi dari crawl +
primer brutal18–29, masih butuh persetujuan pemilik riset bila mau
diulang; (f) fork/issue GitHub tak terindeks pencarian bisa
terlewat; (g) klaim SOCRadar "3 PoC repos" tidak bisa dibuka
namanya — primer Moli sesi ini gagal SSL lagi, crawl tetap
tanpa nama — gugur sebagai bukti, tapi bukan bukti ketiadaan
mutlak. Ketiadaan publik bukan bukti mustahil; cukup untuk
"tidak terbukti, tidak berubah".

Pantau berikutnya hanya bila berubah: commit/issue TXWIN,
log pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama
repo selain repo sendiri (termasuk nama di balik klaim
SOCRadar), log sesi MDMFixTool/ART/Cheetah/TSM/TFM/AMT/TMT/
Pandora Transsion MT6833 patch 2024+, paket Oppo A79 patch
Des / Samsung sesudah EZK1, bulletin MediaTek Jan 2027,
entri mt6833 di Zenofex, daftar isi/hash V660 atau full OTA
P661N terindeks. CVE-2026-0073 tidak dipantau lagi untuk
unbrick (§9). Lapangan tetap: capture Phoenix → cek
LK/recovery (catat build layar recovery bila muncul) →
TXWIN donor (variabel FS/HS + polling host).
