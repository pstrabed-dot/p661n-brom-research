# Brutal28 — sisir semua platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, tanpa login/beli/pesan/grup privat/sentuh HP/flash/
unduh paket. Cek live 30 Des 2026 ±04:20–04:32 WIB.
Baseline anti-daur-ulang: `brutal27-platform.md` (cutoff 03:27 WIB
30 Des 2026). Jendela baru hanya ±1 jam; material bertanggal
≤03:27 WIB 30 Des = ledger, bukan temuan baru. Primer dibuka via
Moli (browser riset lokal) kecuali
disebut crawl pencarian. Label: **[PRIMER]** dibuka langsung,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** vendor/blog tanpa
log uji yang bisa dibuka, **[AGREGATOR]** indeks/CVE/forum pihak
ketiga. Klaim tanpa log = gugur eksplisit.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal27** (03:27 WIB 30 Des, ±1 jam sebelumnya). Semua permukaan
sesi ini: material lama di ledger (tanggal material ≤29 Des,
mayoritas ≤22 Des), klaim vendor/blog tanpa log Transsion MT6833
yang bisa dibuka, atau agregator yang konsisten "no PoC". Nol log
BROM 0x0003 MT6833 Transsion, nol commit/issue TXWIN baru, nol
dump BootROM MT6833, nol PoC/patch-diff CVE-2026-68669 bernama
repo selain repo riset sendiri, nol PL-exploit MT6833 Transsion
berlog, nol DA/auth bocor baru. Pembanding Oppo A79 / Samsung
A146P tetap pra-patch-Des 2026. OTA P661N tetap nol full OTA.
Angka crawl V660 HalabTech diam persis di **86 visits /
1 download** (sama brutal24–27; crawl bertanda 1 hari, isi/hash
tetap nol). Klaim agregator menyimpang SOCRadar "3 PoC repos"
(§2) tetap tanpa nama repo yang bisa dibuka; primer Moli sesi ini
gagal SSL lagi dan cvefeed 502 (bukan bukti baru, celah dicatat),
dan satu-satunya repo bernama di crawl cvefeed tetap repo riset
sendiri. Sisa hidup ledger tetap: TXWIN primitif + capture
Phoenix + cek LK fastboot/recovery. Probabilitas unbrick gratis
tidak digeser putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 30 Des ±04:31 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 Commits**, Issues 1. Nol commit/issue/fork
  pengembangan, nol MT6833. Sama persis brutal20–27.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 30 Des ±04:31 WIB]**
  `Zenofex/SoC-BootROMs/tree/main/mediatek`: entri mt68xx sesi
  ini persis mt6853/mt6855/mt6877/mt6893/mt6895
  `.bootrom.bin`, **`6833` = 0 hit** (grep primer). Dump
  BootROM MT6833 tetap tidak ada. Indeks pencarian: repo
  updated 21 hari lalu, crawl 3 hari.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 30 Des]** Bulletin MediaTek Desember 2026:
  Published 2026-12-07, **Updated 2026-12-28**; "not aware of
  any active exploitation". Sama brutal20–27; query bulletin
  Januari 2027: nol halaman Jan terindeks, hasil teratas tetap
  bulletin Desember + artikel lama soal kemungkinan bulletin
  Jan (13–16 Des).
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, Moli 30 Des]** vulnerable.now: Public exploit
  **"None found / No exploit indexed"**, Exploited **No
  reports**, EPSS **0.372%**, patch ALPS11059162/MSV-8112 tanpa
  fixed version. Nol perubahan dari brutal27.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, konsisten, crawl 30 Des]** Feedly (updated
  2026-12-29T11:05Z, sebelum cutoff): "no evidence that a
  public proof-of-concept exists". PatchCVE (modified 7 Des,
  exploit unproven), it-sb.ch (riset 7 Des):
  PoC-in-GitHub/Metasploit/Exploit-DB kosong. CVE Ledger
  (crawl 5 jam, EPSS 0.37% per 29 Des): "Public exploits none
  known yet". cve.now/cve.tools/cve.radio (record 7 Des):
  no public exploit. Nol PoC bernama repo baru.
  https://feedly.com/cve/CVE-2026-68669
  https://www.it-sb.ch/en/cve.php?id=CVE-2026-68669
  https://cveledger.app/cve/CVE-2026-68669
- **[AGREGATOR menyimpang — gugur]** SOCRadar (crawl 1 hari,
  record updated 7 Des) tetap mengklaim "3 public PoC
  repositories reported; 0 marked weaponized" tanpa nama repo
  di hasil pencarian; primer Moli sesi ini **gagal lagi**
  (SSL UNEXPECTED_EOF, ±04:2x WIB) — bukan nama repo baru,
  bukan bukti ketiadaan. cvefeed primer Moli sesi ini **502
  Bad Gateway**; crawl pencarian (2 hari) tetap "1 public
  PoC/Exploit" dengan satu-satunya repo bernama = deskripsi
  repo riset sendiri (`pstrabed-dot/p661n-brom-research`,
  updated ±20 jam di crawl) — bukan PoC pihak ketiga. Klaim
  SOCRadar tanpa nama/log tidak menggeser vonis; dicatat
  supaya tidak didaur ulang sebagai "temuan" putaran berikut.
  https://cve.socradar.io/cve/CVE-2026-68669
  https://cvefeed.io/vuln/detail/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" MT6833 Infinix Tecno itel` 30 Des: nol log.
  Teratas sama persis brutal24–27: frpb.in (crawl 2 jam;
  PID 0x0003 hanya untuk Helio lama MT6765/MT6768, bukan log
  MT6833 Transsion), UMT v0.6 2023, TFM V4.0.0 GSM-Forum
  (published 2026-12-08, daftar model MT6833 tanpa log sesi),
  gsm24h FRP guide (Jan/Okt 2026). **[KLAIM generik — gugur.]**
  Nol `vid_0e8d&pid_0003` + HwCode 0989 dari itel/Infinix/Tecno
  MT6833 di semua platform putaran ini.
  http://frpb.in/tools/transsion-frp-bypass

## 4. XDA / Reddit / Hovatek / SourceForge / YouTube

- Query MT6833 preloader exploit Transsion + XDA/Hovatek 30
  Des: nol thread/post baru kasus ini; hasil kembali repo
  Xiaomi MT6833-tier lama (created 2026-05-16, bukan
  Transsion), blog unbrick generik (gsm6 V6, update 37 hari),
  thread XDA lama 9 Des 2026 soal OnePlus Nord CE 2 MT6877
  (bukan Transsion/MT6833). Sama brutal20–27.
  https://xdaforums.com/t/how-to-reflash-from-preloader.4812101/#post-90852781
- YouTube `site:youtube.com MT6833 preloader exploit Transsion
  BROM` 30 Des: nol video berlog 0x0003/TXWIN terindeks;
  teratas kelas BROM generik (9 hari), Pandora 10.4.0 (17
  hari, MT6835 bukan MT6833), TSM lama, TFT MTK generik
  (3 hari, tanpa MT6833 Transsion berlog). Video 1 hari
  terakhir (Lava Blaze X Dimensity 6300-class, FLASH64 Redmi
  MTK, Unisoc unlock) bukan MT6833 Transsion berlog.
  Deskripsi ≠ log.
- SourceForge/Reddit `MT6833 preloader BROM Transsion` 30
  Des: nol proyek/post relevan baru; hasil lama (topik
  GitHub brom 24 repo crawl 2 hari, gsm6, Zenofex updated
  21 hari, blog generik). Nol perubahan.

## 5. Vendor tool — permukaan sama, kelas sama

- **[PRIMER, Moli 30 Des]** TFM resmi tfmtool.com/downloads:
  rilis teratas tetap **TFM Tool Pro V4.3.0** (December 22,
  2026; chip baru MT6858/MT6899/MT6989) — nol MT6833 baru,
  nol P661N/X6711, nol log. Satu-satunya hit "6833" di
  halaman = model `Note 30 X6833B`, bukan chipset MT6833.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** AMT v1.3.6.7 (14 Des), Chimera
  48.86.1308 (11 Des), TSM/Cheetah V2026.12.22, Pandora Box
  V10.5.16 (MT6768 Transsion bypass, blog agregator, tanpa
  log MT6833), TMT Pro Tool V3.0.1.9 (post 29.12.2026,
  MT6768/MT6835, bukan MT6833). Indeks blog vendor sesi ini
  (rafisolution24 updated ±21 jam, gsm6 news teratas 25 Des)
  berhenti di post 29 Des (TMT) dan sebelumnya — semua
  sebelum cutoff 03:27 WIB. Tetap tanpa log Transsion
  MT6833 patch 2024+. **[KLAIM — gugur sebagai bukti.]**
- Pandora/Chimera/UMT: nol changelog/log baru sejak cutoff.

## 6. DA/auth bocor — tetap nol

- Query DA/auth Transsion MT6833 30 Des hanya blog generik
  lama (panduan SPFT/DA matching, SWD Tool guide, AMT
  v1.3.6.7 guide 27 Des, gsm6 DA error 15 Nov — semua tanpa
  DA/auth/hash/log Transsion MT6833). **[KLAIM generik —
  gugur.]** Nol DA/auth Transsion MT6833 bocor baru yang
  bisa diverifikasi hash/log.
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh; telegramindex tidak diulang sesi
  ini (izin kedaluwarsa brutal19 masih berlaku, celah
  §Batas).

## 7. Pembanding pasca-patch — tetap pra-Des

- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 30 Des]** SamFrew
  latest build tetap `A146PXXSMEZK1`, released Dec 15, 2026,
  patch **November 2026** (49/51 region). Nol build sesudah
  EZK1 terindeks.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks. Query 30 Des hanya AMT v1.3.6.7 (14 Des, daftar
  model A79) + berita patch generik + satu halaman OTA
  manual Oppo patch **November 2026** (crawl 3 jam, model
  tidak terikat A79 di hasil) — bukan paket A79 Des. Vonis
  brutal20–27 berdiri.
- Jalur diff pasca-patch tetap menunggu paket Des 2026+
  vendor MT6833 mana pun yang masih didukung; belum ada
  terindeks.

## 8. OTA P661N + isi V660

- **OTA:** **[PRIMER, Moli 30 Des]** OTAChecker P661N-GL tetap
  "10 OTAs · Android 13 · Built Feb 2024 – Jul 2025", newest
  `13 250723V660 (Jul 2025) No update · checked 7 days ago`,
  semua incremental. Nol full OTA resmi terindeks.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL, bukan primer]** listing HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip` 6.76 GB, listing
  2026-11-29 12:34:39, **86 visits / 1 download** — diam
  persis dari brutal24–27 (crawl bertanda 1 hari). Query nama
  persis: nol mirror, nol daftar isi, nol hash, nol
  scatter/preloader terpublikasi. Primer Moli HalabTech
  tidak diulang (izin kedaluwarsa brutal19).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Nilai V660 tidak berubah: bahan diff preloader pasca-V641
  **bila** diperoleh sah dan diverifikasi hash/offset;
  unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 30 Des 2026 ±04:32 WIB**, jendela baru sejak
brutal27 03:27 WIB 30 Des. Pengecualian eksplisit (1% + di
luar cakupan): (a) grup privat Telegram/WhatsApp/Facebook
dan menu vendor di balik login/kredit/akun tidak disentuh;
(b) komentar YouTube tak terindeks teks; (c) OTA/paket belum
terindeks, isi V660, log teknisi tak terpublikasi; (d)
build/state slot/misc/efuse unit brick tidak diketahui —
offset TXWIN dan cabang recovery/META hanya sekuat asumsi
itu; (e) primer HalabTech + sisa telegramindex tidak
diulang sejak izin kedaluwarsa brutal19 — isi dari crawl +
primer brutal18–27, masih butuh persetujuan pemilik riset bila mau
diulang; (f) fork/issue GitHub tak terindeks pencarian bisa
terlewat; (g) klaim SOCRadar "3 PoC repos" tidak bisa dibuka
namanya — primer Moli sesi ini gagal SSL lagi, cvefeed 502,
crawl tetap tanpa nama — gugur sebagai bukti, tapi bukan
bukti ketiadaan mutlak. Ketiadaan publik bukan bukti
mustahil; cukup untuk "tidak terbukti, tidak berubah".

Pantau berikutnya hanya bila berubah: commit/issue TXWIN,
log pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama
repo selain repo sendiri (termasuk nama di balik klaim
SOCRadar), log sesi MDMFixTool/ART/Cheetah/TSM/TFM/AMT/TMT/
Pandora Transsion MT6833 patch 2024+, paket Oppo A79 patch
Des / Samsung sesudah EZK1, bulletin MediaTek Jan 2027,
entri mt6833 di Zenofex, daftar isi/hash V660 atau full OTA
P661N terindeks. Lapangan tetap: capture Phoenix → cek
LK/recovery (catat build layar recovery bila muncul) →
TXWIN donor (variabel FS/HS + polling host).
