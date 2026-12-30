# Brutal25 — sisir semua platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, tanpa login/beli/pesan/grup privat/sentuh HP/flash/
unduh paket. Cek live 30 Des 2026 ±02:21–02:23 WIB.
Baseline anti-daur-ulang: `brutal24-platform.md` (cutoff ±01:50 WIB
30 Des 2026). Jendela baru hanya ±33 menit; material bertanggal
≤01:50 WIB 30 Des = ledger, bukan temuan baru. Primer dibuka via
Moli (browser default) kecuali
disebut crawl pencarian. Label: **[PRIMER]** dibuka langsung,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** vendor/blog tanpa
log uji yang bisa dibuka, **[AGREGATOR]** indeks/CVE/forum pihak
ketiga. Klaim tanpa log = gugur eksplisit.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal24** (±01:50 WIB 30 Des, ±33 menit sebelumnya). Semua
permukaan sesi ini: material lama di ledger (tanggal material
≤29 Des, mayoritas ≤22 Des), klaim vendor/blog tanpa log
Transsion MT6833 yang bisa dibuka, atau agregator yang konsisten
"no PoC". Nol log BROM 0x0003 MT6833 Transsion, nol commit/issue
TXWIN baru, nol dump BootROM MT6833, nol PoC/patch-diff
CVE-2026-68669 bernama repo selain repo riset sendiri, nol
PL-exploit MT6833 Transsion berlog, nol DA/auth bocor baru.
Pembanding Oppo A79 / Samsung A146P tetap pra-patch-Des 2026.
OTA P661N tetap nol full OTA. Angka crawl V660 HalabTech diam
persis di **86 visits / 1 download** (sama brutal24; crawl
bertanda 3 hari, isi/hash tetap nol) — bahkan delta visits
brutal23→24 tidak berlanjut di crawl sesi ini. Satu klaim
agregator menyimpang (SOCRadar "3 PoC repos", §2) gugur:
tanpa nama repo yang bisa dibuka, bertabrakan dengan semua
agregator lain + primer vulnerable.now, dan satu-satunya repo
bernama di cvefeed adalah repo riset sendiri. Sisa hidup
ledger tetap: TXWIN primitif + capture Phoenix + cek LK
fastboot/recovery. Probabilitas unbrick gratis tidak digeser
putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 30 Des ±02:21 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 Commits**. Nol commit/issue/fork pengembangan,
  nol MT6833. Sama persis brutal20/21/22/23/24.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 30 Des]** `Zenofex/SoC-BootROMs/tree/main/mediatek`:
  hitungan sesi ini persis mt6853/mt6855/mt6877/mt6893/mt6895
  masing-masing 3 hit, **`6833` = 0 hit**. Dump BootROM MT6833
  tetap tidak ada. Indeks pencarian: repo updated 21 hari lalu.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 30 Des]** Bulletin MediaTek Desember 2026:
  Published 2026-12-07, **Updated 2026-12-28**; "not aware of
  any active exploitation". Sama brutal20/21/22/23/24; query
  bulletin Januari 2027: nol halaman Jan terindeks, hasil
  teratas tetap bulletin Desember + agregator CVE yang sama.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, Moli 30 Des]** vulnerable.now: Public exploit
  **"No exploit indexed"**, Exploited **no reports**, EPSS
  **0.372%**, patch ALPS11059162/MSV-8112 tanpa fixed version.
  Nol perubahan dari brutal24.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, konsisten, crawl 30 Des]** Feedly (updated
  2026-12-29T11:05Z, sebelum cutoff): "no evidence that a
  public proof-of-concept exists". it-sb.ch (riset 7 Des):
  PoC-in-GitHub/Metasploit/Exploit-DB kosong. PatchCVE/
  ZeroKEV/Aqua/Tenable/cve.now: record berhenti 7 Des,
  exploit none/unproven. Nol PoC bernama repo baru.
  https://feedly.com/cve/CVE-2026-68669
  https://www.it-sb.ch/en/cve.php?id=CVE-2026-68669
  https://cve.now/CVE-2026-68669
- **[AGREGATOR menyimpang — gugur]** SOCRadar (crawl ±2 jam,
  record updated 7 Des) mengklaim "3 public PoC repositories
  reported; 0 marked weaponized" tanpa nama repo di hasil
  pencarian; primer Moli ke halamannya tidak mengembalikan
  nama repo apa pun (grep poc/github/exploit/repo kosong).
  **[PRIMER, Moli 30 Des]** cvefeed "1 public PoC/Exploit"
  satu-satunya repo bernama = `pstrabed-dot/p661n-brom-research`
  (repo riset sendiri, born 20 Des 2026) — bukan PoC pihak
  ketiga. Klaim SOCRadar tanpa nama/log tidak menggeser
  vonis; dicatat supaya tidak didaur ulang sebagai "temuan"
  putaran berikut.
  https://cve.socradar.io/cve/CVE-2026-68669
  https://cvefeed.io/vuln/detail/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" MT6833 Infinix Tecno itel` 30 Des: nol log.
  Teratas sama persis brutal24: frpb.in (crawl <1 jam; PID
  0x0003 hanya untuk Helio lama MT6765/MT6768, bukan log
  MT6833 Transsion), droid-developers SPFT error (update
  8 hari), UMT v0.6 2023, gsm24h FRP guide (Jan/Okt 2026).
  **[KLAIM generik — gugur.]** Nol `vid_0e8d&pid_0003` +
  HwCode 0989 dari itel/Infinix/Tecno MT6833 di semua
  platform putaran ini.
  http://frpb.in/tools/transsion-frp-bypass

## 4. XDA / Reddit / Hovatek / SourceForge / YouTube

- Query MT6833 preloader exploit Transsion + XDA/Hovatek 30
  Des: nol thread/post baru kasus ini; hasil kembali repo
  Xiaomi MT6833-tier lama (created 2026-05-16, bukan
  Transsion), blog unbrick generik (gsm6 V6, update 37 hari),
  thread XDA lama 9 Des 2026 soal OnePlus Nord CE 2 MT6877
  (bukan Transsion/MT6833), Hovatek Tecno Pova 6 Pro MT6833
  lama (638 hari; isinya justru "can't go into BROM mode",
  preloader terproteksi DA — konsisten ledger, bukan log
  sukses). Sama brutal20/21/22/23/24.
  https://xdaforums.com/t/how-to-reflash-from-preloader.4812101/#post-90852781
  https://www.hovatek.com/forum/thread-48188.html
- YouTube `site:youtube.com MT6833 preloader exploit Transsion
  BROM` 30 Des: nol video berlog 0x0003/TXWIN terindeks;
  teratas kelas BROM generik (9 hari), Pandora 10.4.0 (17
  hari, MT6835 bukan MT6833), TSM lama. Deskripsi ≠ log.
- SourceForge/Reddit `MT6833 preloader BROM Transsion` 30
  Des: nol proyek/post relevan baru; hasil lama (PitchBlack
  recovery, ROM-builders). Nol perubahan.

## 5. Vendor tool — permukaan sama, kelas sama

- **[PRIMER, Moli 30 Des]** TFM resmi tfmtool.com/downloads:
  rilis teratas tetap **TFM Tool Pro V4.3.0** (December 22,
  2026; chip baru MT6858/MT6899/MT6989) — nol MT6833 baru,
  nol P661N/X6711, nol log.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** AMT v1.3.6.7 (14 Des), Chimera
  48.86.1308 (11 Des), TSM/Cheetah V2026.12.22, Pandora Box
  V10.5.16 (MT6768 Transsion bypass, blog agregator, tanpa
  log MT6833), TMT Pro Tool V3.0.1.9 (29.12.2026, MT6768/
  MT6835, bukan MT6833). ART v8.0.9.5 (terbit 2026-12-27,
  update 2026-12-28, sebelum cutoff): nol MT6833/P661N,
  tanpa log sesi. Tetap tanpa log Transsion MT6833 patch
  2024+. **[KLAIM — gugur sebagai bukti.]**
- Pandora/Chimera/UMT: nol changelog/log baru sejak cutoff.

## 6. DA/auth bocor — tetap nol

- Query DA/auth Transsion MT6833 30 Des hanya blog generik
  lama (berita CVE-2026-68600 DA 8 Des, panduan SPFT/DA
  matching gsm6 37 hari, agregator CVE — semua tanpa
  DA/auth/hash/log Transsion MT6833). **[KLAIM generik —
  gugur.]** Nol DA/auth Transsion MT6833 bocor baru yang
  bisa diverifikasi hash/log.
  https://news.gsm6.com/2026/12/mediatek-download-agent-cve-2026-68600-physical-access/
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
  model A79) + berita patch generik — bukan paket A79 Des.
  Vonis brutal20/21/22/23/24 berdiri.
- Jalur diff pasca-patch tetap menunggu paket Des 2026+
  vendor MT6833 mana pun yang masih didukung; belum ada
  terindeks.

## 8. OTA P661N + isi V660

- **OTA:** **[PRIMER, Moli 30 Des]** OTAChecker P661N-GL tetap
  "10 OTAs · Android 13 · Built Feb 2024 – Jul 2025", newest
  `13 250723V660 (Jul 2025) No update · checked 7 days ago`,
  semua incremental (terakhir V641→V660 99.93 MB). Nol full
  OTA resmi terindeks.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL, bukan primer]** listing HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip` 6.76 GB, listing
  2026-11-29 12:34:39, **86 visits / 1 download** — diam
  persis dari brutal24 (crawl bertanda 3 hari). Query nama
  persis: nol mirror, nol daftar isi, nol hash, nol
  scatter/preloader terpublikasi. Primer Moli HalabTech
  tidak diulang (izin kedaluwarsa brutal19).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Nilai V660 tidak berubah: bahan diff preloader pasca-V641
  **bila** diperoleh sah dan diverifikasi hash/offset;
  unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 30 Des 2026 ±02:23 WIB**, jendela baru sejak
brutal24 ±01:50 WIB 30 Des. Pengecualian eksplisit (1% + di
luar cakupan): (a) grup privat Telegram/WhatsApp/Facebook
dan menu vendor di balik login/kredit/akun tidak disentuh;
(b) komentar YouTube tak terindeks teks; (c) OTA/paket belum
terindeks, isi V660, log teknisi tak terpublikasi; (d)
build/state slot/misc/efuse unit brick tidak diketahui —
offset TXWIN dan cabang recovery/META hanya sekuat asumsi
itu; (e) primer HalabTech + sisa telegramindex tidak
diulang sejak izin kedaluwarsa brutal19 — isi dari crawl +
primer brutal18/19/20/21/22/23/24, masih butuh persetujuan
terpisah bila mau diulang; (f) fork/issue GitHub tak terindeks
pencarian bisa terlewat; (g) klaim SOCRadar "3 PoC repos"
tidak bisa dibuka namanya via Moli sesi ini — gugur sebagai
bukti, tapi bukan bukti ketiadaan mutlak. Ketiadaan publik
bukan bukti mustahil; cukup untuk "tidak terbukti, tidak
berubah".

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
