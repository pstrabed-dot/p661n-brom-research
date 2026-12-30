# Brutal19 — sisir semua platform publik P661N/MT6833 (29 Des 2026)

Web publik saja, tanpa login/beli/pesan/grup privat/sentuh HP/flash/
unduh paket. Cek live 29 Des 2026 ±22:18–22:25 WIB.
Baseline anti-daur-ulang: `brutal18-platform.md` (cutoff ±21:20 WIB
29 Des 2026). Jendela baru hanya ±1 jam; material bertanggal
≤21:20 WIB = ledger, bukan temuan baru. Primer dibuka via Moli
kecuali disebut
crawl pencarian. Label: **[PRIMER]** dibuka langsung, **[LOG]** log
perangkat terpublikasi, **[KLAIM]** vendor/blog tanpa log uji yang
bisa dibuka, **[AGREGATOR]** indeks/CVE/forum pihak ketiga.
Klaim tanpa log = gugur eksplisit.

Catatan alat/izin: batch Moli HalabTech + telegramindex —
persetujuan fetch **kedaluwarsa/tidak terjawab tepat waktu** untuk
sebagian batch; HalabTech gagal fetch Moli (readiness timeout
25 dtk, stylesheet) dan **tidak diulang**. telegramindex sempat
keluar sebagian sebelum timeout persetujuan (lihat §5). Itu celah
cakupan, bukan bukti isi. Masih butuh persetujuan terpisah bila mau
diulang.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal18** (±21:20 WIB, ±1 jam sebelumnya). Semua permukaan sesi
ini: material lama di ledger (tanggal material ≤28 Des), klaim
vendor/blog tanpa log Transsion MT6833 yang bisa dibuka, atau
agregator karangan yang sudah digugurkan brutal18 dan tetap sama.
Nol log BROM 0x0003 MT6833 Transsion, nol commit/issue TXWIN baru,
nol dump BootROM MT6833, nol PoC/patch-diff CVE-2026-68669 bernama
repo selain repo riset sendiri, nol PL-exploit MT6833 Transsion
berlog, nol DA/auth bocor baru. Pembanding Oppo A79 / Samsung
A146P tetap pra-patch-Des 2026. OTA P661N tetap nol full OTA.
Satu-satunya delta terukur: listing HalabTech V660 visits
78→84 (crawl <1 jam), downloads tetap 1 — kunjungan halaman,
bukan isi/hash/mirror baru. Sisa hidup ledger tetap: TXWIN
primitif + capture Phoenix + cek LK fastboot/recovery.
Probabilitas unbrick gratis tidak digeser putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 29 Des ±22:19 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 commits**, file sama (README, LICENSE,
  DogdBypassDAA-rodin(1).zip). Nol commit/issue/fork
  pengembangan, nol MT6833. Sama persis brutal18.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 29 Des]** `Zenofex/SoC-BootROMs`: katalog
  MediaTek tetap **48 image**; daftar `mediatek/` sesi ini
  (mt6572…mt8735w, termasuk mt6771/mt6789/mt6855/mt6893/mt6895)
  **nol `mt6833`**. Dump BootROM MT6833 tetap tidak ada.
  https://github.com/Zenofex/SoC-BootROMs
- Query GitHub MT6833/BROM 29 Des: kembali ledger lama — topik
  brom 24 repo (Samsung A14 rescue Nov 2026 MT6833 Samsung,
  bukan Transsion; Xiaomi Jz8Root Kamakiri-syarat-BROM),
  kernel Xiaomi camellia r2.1 29 Des 00:08Z (sebelum cutoff,
  bukan preloader/BROM). Nol repo/issue PoC baru sejak brutal18.

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 29 Des]** Bulletin MediaTek Desember 2026:
  Published 2026-12-07, **Updated 2026-12-28**; "not aware of
  any active exploitation". Sama brutal18; bulletin Jan 2027
  belum ada terindeks.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[AGREGATOR, konsisten, crawl 29 Des]** vulnerable.now
  (crawl 1 jam): public exploit none, exploitation none,
  patch ALPS11059162/MSV-8112 tanpa fixed version. everycve/
  cveledger/patchcve: record berhenti 7 Des, EPSS 0,37%
  (28 Des), nol PoC. Nol perubahan sejak brutal18.
  https://vulnerable.now/CVE-2026-68669
  https://everycve.com/CVE-2026-68669
- **[KARANGAN agregator — gugur, tetap]** SOCRadar "3 public
  PoC repositories" (crawl 3 jam) tanpa nama repo/log yang bisa
  dibuka, bertabrakan vulnerable.now/everycve "none". cvefeed
  "1 PoC" = repo riset sendiri (brutal18). Jangan kutip
  keduanya sebagai PoC.
  https://cve.socradar.io/cve/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" MT6833 Infinix Tecno itel` 29 Des: nol log.
  Hasil teratas blog generik (frpb.in crawl 1 jam: PID 0x0003
  disebut untuk Helio lama MT6765/MT6768, bukan log MT6833
  Transsion), UMT v0.6 2023, TFM V4.0.0 8 Des. **[KLAIM
  generik — gugur.]** Nol `vid_0e8d&pid_0003` + HwCode 0989
  dari itel/Infinix/Tecno MT6833 di semua platform putaran ini.

## 4. XDA / Reddit / Hovatek

- XDA query P661N/MT6833 preloader 29 Des: nol thread/post baru
  kasus ini. Kembali thread lama Nord CE 2 MT6877 DAA 0x7024 +
  Carbonara DA 2022 (20 hari) — analog kelas DA-signer, bukan
  Transsion MT6833.
  https://xdaforums.com/t/how-to-reflash-from-preloader.4812101/#post-90852781
- Reddit/Hovatek: query MT6833 BROM/preloader Transsion 29 Des
  nol hasil relevan baru terindeks. Sama brutal18 (Hovatek
  POVA 6 Pro LI9 lama menguatkan ledger, bukan jalan baru).

## 5. YouTube / Telegram publik / blog teknisi

- YouTube query MT6833 PL-exploit Transsion Des 2026: nol video
  berlog 0x0003/TXWIN; terindeks TSM 2026.12.14 lama
  (Transsion AUTH MT6768/MT6789, bukan MT6833). Deskripsi ≠ log.
- **[PRIMER sebagian, Moli 29 Des — persetujuan kedaluwarsa]**
  telegramindex MDMFixTool sempat terbuka: post terbaru
  terindeks **2026-12-28 08:09 UTC** "Pixel FRP Coming Soon"
  (2,4K views) — bukan MT6833/P661N, bukan log. Klaim 24 Des
  "World First MT6833 Preloader" tetap daftar tanpa log sesi/
  patch level/mode uji/hasil flash. **[KLAIM — gugur sebagai
  bukti.]** Sisa halaman tidak diambil ulang (izin kedaluwarsa).
  https://telegramindex.org/view/mdmfix_tool
- Blog SEO lama (ROMDEVELOPER 2026.12.15, GSM6 V6-loader 37
  hari, frpb.in/gsm24h generik): fitur disebut tanpa log
  Transsion MT6833. Sudah digugurkan kelasnya, jangan kutip.
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh.

## 6. Forum Cina / Rusia / SourceForge / DA-auth bocor

- Query Cina (`MT6833 preloader 漏洞 BROM 传音 绕过 SLA`):
  nol writeup Cina baru; GSM6 Inggris + CSDN lama
  MTK-AuthBypass V31 chip lama (mensyaratkan BROM sudah masuk).
  Nol 52pojie/Bilibili TXWIN/MT6833.
  https://blog.csdn.net/weixin_32770423/article/details/166076308
- Query Rusia/4PDA + SourceForge MT6833/mtkclient/preloader:
  nol proyek/thread baru terindeks sesi ini; hasil teratas
  GitHub ledger lama (Samsung rescue, Jz8Root).
- DA/auth bocor: query 29 Des hanya blog generik lama
  (advancedsetting "MTK_Auth_Bypass_DA_2026" untuk
  Xiaomi/Samsung MT6833, 342 hari; getdroidtips payload chip
  lama tanpa MT6833). **[KLAIM generik — gugur.]** Nol DA/auth
  Transsion MT6833 bocor baru yang bisa diverifikasi hash/log.

## 7. Vendor tool — permukaan sama, kelas sama

- **[PRIMER, Moli 29 Des]** TFM resmi tfmtool.com/downloads:
  rilis teratas tetap **TFM Tool Pro V4.3.0** (22 Des, chip
  MT6858/MT6899/MT6989 per brutal18) — nol MT6833 baru, nol
  P661N/X6711, nol log.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** MDMFixTool 24 Des (§5), ART
  v8.0.9.5 (crawl androidroottool.com: Latest 28 Des 2026,
  Infinix/Tecno preloader "Without Auth" — model bukan
  MT6833/P661N per brutal18, nol log), Cheetah
  V2026.12.18.107.0 (18 Des, AntiCrack BROM/PRELOADER +
  "FULL SUPPORT MT6833" OPPO/Realme/OnePlus), TSM
  v2026.12.22 (Transsion AUTH MT6765/MT6789). Nol changelog/
  log baru 29 Des menyeberang ke Transsion MT6833.
  https://androidroottool.com/download/
  https://cheetah-tool.com/updates/10/380
- **[KLAIM blog — gugur]** AMT v1.3.6.7 blog gsm24h 27 Des
  (sebelum cutoff brutal18): mengklaim log OPPO MT6833 patch
  2026-06-01 "Exploiting device for BROM access... Ok" —
  blog pihak ketiga, bukan log primer yang bisa dibuka,
  brand OPPO bukan Transsion, tanpa model/patch Transsion.
  Bukan jalan P661N.
  https://gsm24h.com/blog/amt-tool-v1-3-6-7-download-guide
- Pandora/Chimera/UMT: nol changelog/log baru 29 Des.

## 8. Pembanding pasca-patch — tetap pra-Des

- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 29 Des]** SamFrew
  latest build tetap `A146PXXSMEZK1`, rilis 15 Des 2026, patch
  **November 2026**. Nol build sesudah EZK1 terindeks.
  SamsungMagazine "December security update" minggu 51 tetap
  label karangan vs primer patch Nov (brutal18).
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks. Query 29 Des hanya daftar dukungan vendor
  (Cheetah 10 Des MT6833 BETA — bukan paket) + flash file lama
  (2024-02 / 2026-09, salah label chip MT6877 di satu listing).
  ColorOS 17 Des tidak mencakup A-series/A79. Vonis brutal18
  berdiri.
  https://cheetah-tool.com/updates/10/377
- Jalur diff pasca-patch tetap menunggu paket Des 2026+ vendor
  MT6833 mana pun yang masih didukung; belum ada terindeks.

## 9. OTA P661N + isi V660

- **OTA:** **[PRIMER, Moli 29 Des]** OTAChecker P661N-GL tetap
  "10 OTAs · Android 13 · Built Feb 2024 – Jul 2025", newest
  `250723V660` (Jul 2025) "No update · checked 7 days ago",
  semua incremental (terakhir V641→V660 99,93 MB). Nol full
  OTA resmi terindeks.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL <1 jam, bukan primer]** listing
  HalabTech `P661N-H334IJKLN-T-GL-250723V660.zip` 6,76 GB,
  listing 2026-11-29, **84 visits / 1 download** (brutal18:
  78/1 — delta kunjungan saja). Primer Moli gagal fetch +
  persetujuan kedaluwarsa, tidak diulang (catatan izin).
  Query nama persis: nol mirror, nol daftar isi, nol hash, nol
  scatter/preloader terpublikasi. RomPalace tetap 832 file/
  423 model tanpa entri P661N terindeks (crawl llms.txt).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Nilai V660 tidak berubah: bahan diff preloader pasca-V641
  **bila** diperoleh sah dan diverifikasi hash/offset;
  unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 29 Des 2026 ±22:25 WIB**, jendela baru sejak
brutal18 ±21:20 WIB. Pengecualian eksplisit (1% + di luar
cakupan): (a) grup privat Telegram/WhatsApp/Facebook dan menu
vendor di balik login/kredit/akun tidak disentuh; (b) komentar
YouTube tak terindeks teks; (c) OTA/paket belum terindeks, isi
V660, log teknisi tak terpublikasi; (d) build/state slot/misc/
efuse unit brick tidak diketahui — offset TXWIN dan cabang
recovery/META hanya sekuat asumsi itu; (e) persetujuan fetch
Moli HalabTech + sisa telegramindex kedaluwarsa sesi ini —
primer HalabTech gagal dan tidak diulang, isi dari crawl +
primer brutal18, masih butuh persetujuan terpisah bila mau diulang;
(f) fork/issue GitHub tak terindeks pencarian bisa terlewat.
Ketiadaan publik bukan bukti mustahil; cukup untuk "tidak
terbukti, tidak berubah".

Pantau berikutnya hanya bila berubah: commit/issue TXWIN, log
pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama repo
selain repo sendiri, log sesi MDMFixTool/ART/Cheetah/TSM/TFM/AMT
Transsion MT6833 patch 2024+, paket Oppo A79 patch Des /
Samsung sesudah EZK1, bulletin MediaTek Jan 2027, entri
mt6833 di Zenofex, daftar isi/hash V660 atau full OTA P661N
terindeks. Lapangan tetap: capture Phoenix → cek LK/recovery
(catat build layar recovery bila muncul) → TXWIN donor
(variabel FS/HS + polling host).
