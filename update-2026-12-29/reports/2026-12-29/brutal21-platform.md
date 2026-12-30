# Brutal21 — sisir semua platform publik P661N/MT6833 (29 Des 2026)

Web publik saja, tanpa login/beli/pesan/grup privat/sentuh HP/flash/
unduh paket. Cek live 29 Des 2026 ±23:47–23:55 WIB.
Baseline anti-daur-ulang: `brutal20-platform.md` (cutoff ±23:15 WIB
29 Des 2026). Jendela baru hanya ±30–40 menit; material bertanggal
≤23:15 WIB = ledger, bukan temuan baru. Primer dibuka via Moli
(browser riset lokal) kecuali disebut
crawl pencarian. Label: **[PRIMER]** dibuka langsung, **[LOG]** log
perangkat terpublikasi, **[KLAIM]** vendor/blog tanpa log uji yang
bisa dibuka, **[AGREGATOR]** indeks/CVE/forum pihak ketiga.
Klaim tanpa log = gugur eksplisit.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal20** (±23:15 WIB, <1 jam sebelumnya). Semua permukaan sesi
ini: material lama di ledger (tanggal material ≤28 Des, mayoritas
≤22 Des), klaim vendor/blog tanpa log Transsion MT6833 yang bisa
dibuka, atau agregator yang konsisten "no PoC". Nol log BROM
0x0003 MT6833 Transsion, nol commit/issue TXWIN baru, nol dump
BootROM MT6833, nol PoC/patch-diff CVE-2026-68669 bernama repo
selain repo riset sendiri, nol PL-exploit MT6833 Transsion berlog,
nol DA/auth bocor baru. Pembanding Oppo A79 / Samsung A146P tetap
pra-patch-Des 2026. OTA P661N tetap nol full OTA; listing V660
HalabTech tetap 84 visits / 1 download (delta brutal19/20 tidak
bergerak lagi). Sisa hidup ledger tetap: TXWIN primitif + capture
Phoenix + cek LK fastboot/recovery. Probabilitas unbrick gratis
tidak digeser putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 29 Des ±23:48 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 Commits**, file sama (README.md, LICENSE,
  DogdBypassDAA-rodin(1).zip). Nol commit/issue/fork
  pengembangan, nol MT6833. Sama persis brutal20.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 29 Des]** `Zenofex/SoC-BootROMs/tree/main/mediatek`:
  grep sesi ini memuat mt6853/mt6855/mt6877/mt6893/mt6895 —
  **nol `6833`** (grep 6833 kosong). Dump BootROM MT6833 tetap
  tidak ada. Indeks pencarian: repo updated 21 hari lalu.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek
- Query GitHub MT6833/BROM 29 Des: kembali ledger lama — topik
  brom 24 repo (Samsung A14 5G/MT6833 Samsung rescue + Xiaomi
  LK-unlock, bukan Transsion), kernel Xiaomi camellia r2.1 terbit
  2026-12-29T00:08:26Z (sebelum cutoff, bukan preloader/BROM).
  Nol repo/issue PoC baru sejak brutal20.

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 29 Des]** Bulletin MediaTek Desember 2026:
  Published 2026-12-07, **Updated 2026-12-28**; "not aware of
  any active exploitation". Sama brutal20; bulletin Jan 2027
  belum ada terindeks.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, Moli 29 Des]** vulnerable.now: Public exploit
  **None found**, Exploited **No reports**, EPSS 0.372%,
  patch ALPS11059162/MSV-8112 tanpa fixed version, record
  berhenti 7 Des 2026, mentions 7 hari = 0. Nol perubahan.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, konsisten, crawl 29 Des]** Feedly (updated
  2026-12-29T11:05Z, sebelum cutoff): "no evidence that a
  public proof-of-concept exists". it-sb.ch (riset 7 Des):
  PoC-in-GitHub/Metasploit/Exploit-DB kosong. patchcve/cve.now/
  everycve/ZeroKEV: record berhenti 7 Des, exploit unproven/
  none found. SOCRadar tetap mengklaim "3 PoC repos" tanpa nama
  repo yang bisa dibuka — klaim agregator brutal19/20 tetap
  tidak terkonfirmasi sumber mana pun sesi ini. **[KLAIM
  agregator — gugur.]**
  https://feedly.com/cve/CVE-2026-68669
  https://www.it-sb.ch/en/cve.php?id=CVE-2026-68669
  https://cve.socradar.io/cve/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" MT6833 Infinix Tecno itel` 29 Des: nol log.
  Teratas blog generik lama: frpb.in (crawl 3 jam; PID 0x0003
  disebut untuk Helio lama MT6765/MT6768, bukan log MT6833
  Transsion), droid-developers SPFT error (update 8 hari),
  UMT v0.6 2023, gsm24h FRP guide (Jan/Okt 2026). **[KLAIM
  generik — gugur.]** Nol `vid_0e8d&pid_0003` + HwCode 0989
  dari itel/Infinix/Tecno MT6833 di semua platform putaran ini.
  http://frpb.in/tools/transsion-frp-bypass

## 4. XDA / Reddit / Hovatek / SourceForge

- Query MT6833 preloader exploit Transsion XDA/Hovatek/Reddit
  29 Des: nol thread/post baru kasus ini; hasil kembali
  agregator CVE (§2). Sama brutal20.
- SourceForge `site:sourceforge.net MT6833 mtkclient preloader`:
  nol proyek baru; teratas MTK META Utility V92 (28.02.2023,
  parser MT6781/MT6789) + recovery lama. Ledger.
  https://sourceforge.net/projects/gsi-rom-rmx1941/files/hardbrick%20fix/Tools/MTKMETAUtilityV92/

## 5. YouTube / blog teknisi / DA-auth bocor

- YouTube query MT6833 PL-exploit Transsion Des 2026: nol video
  berlog 0x0003/TXWIN terindeks; hasil kembali agregator CVE
  (§2). Deskripsi ≠ log.
- DA/auth bocor: query 29 Des hanya blog generik lama
  (droid-developers SPFT error, gsm6 DA-matching/error-4032,
  berita CVE-2026-68600 DA — semua ≤21 hari, tanpa DA/auth/
  hash/log Transsion MT6833). **[KLAIM generik — gugur.]**
  Nol DA/auth Transsion MT6833 bocor baru yang bisa
  diverifikasi hash/log.
  https://gsm6.com/mtk-auth-da-file-download-agent-matching/
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh; telegramindex tidak diulang sesi ini
  (izin kedaluwarsa brutal19 masih berlaku, celah §Batas).

## 6. Vendor tool — permukaan sama, kelas sama

- **[PRIMER, Moli 29 Des]** TFM resmi tfmtool.com/downloads:
  rilis teratas tetap **TFM Tool Pro V4.3.0** (December 22,
  2026; chip baru MT6858/MT6899/MT6989, 19 model) — nol
  MT6833 baru, nol P661N/X6711, nol log.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** AMT v1.3.6.7 (blog gsm24h 27 Des,
  sebelum cutoff; kutipan log blog menyebut OPPO MT6833 patch
  2026-06-01 "Exploiting device for BROM access... Ok" —
  OPPO, bukan Transsion, log mentah tidak dibuka) dan
  MDMFixTool/ART/Cheetah/TSM brutal20. Tetap tanpa log sesi
  Transsion MT6833. **[KLAIM — gugur sebagai bukti.]**
  https://gsm24h.com/blog/amt-tool-v1-3-6-7-download-guide
- Pandora/Chimera/UMT: nol changelog/log baru 29 Des.

## 7. Pembanding pasca-patch — tetap pra-Des

- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 29 Des]** SamFrew
  latest build tetap `A146PXXSMEZK1`, released Dec 15, 2026,
  patch **November 2026** (49/51 region). Nol build sesudah
  EZK1 terindeks.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks. Query 29 Des hanya AMT v1.3.6.7 (14 Des, daftar
  model MT6833 termasuk A79 — klaim vendor, bukan paket OTA)
  + berita patch generik. Vonis brutal20 berdiri.
  https://kuntool.info/blog/amt-v1-3-6-7-update-oppo-realme-oneplus-mt6877-mt6833
- Jalur diff pasca-patch tetap menunggu paket Des 2026+ vendor
  MT6833 mana pun yang masih didukung; belum ada terindeks.

## 8. OTA P661N + isi V660

- **OTA:** **[PRIMER, Moli 29 Des]** OTAChecker P661N-GL tetap
  "10 OTAs · Android 13 · Built Feb 2024 – Jul 2025", newest
  `13 250723V660 (Jul 2025) No update · checked 7 days ago`,
  semua incremental (terakhir V641→V660 99.93 MB). Nol full
  OTA resmi terindeks.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL, bukan primer]** listing HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip` 6.76 GB, listing
  2026-11-29 12:34:39, **84 visits / 1 download** — sama
  persis brutal19/20, delta kunjungan berhenti. Query nama
  persis: nol mirror, nol daftar isi, nol hash, nol
  scatter/preloader terpublikasi. Primer Moli HalabTech tidak
  diulang (izin kedaluwarsa brutal19).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Nilai V660 tidak berubah: bahan diff preloader pasca-V641
  **bila** diperoleh sah dan diverifikasi hash/offset;
  unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 29 Des 2026 ±23:55 WIB**, jendela baru sejak
brutal20 ±23:15 WIB. Pengecualian eksplisit (1% + di luar
cakupan): (a) grup privat Telegram/WhatsApp/Facebook dan menu
vendor di balik login/kredit/akun tidak disentuh; (b) komentar
YouTube tak terindeks teks; (c) OTA/paket belum terindeks, isi
V660, log teknisi tak terpublikasi; (d) build/state slot/misc/
efuse unit brick tidak diketahui — offset TXWIN dan cabang
recovery/META hanya sekuat asumsi itu; (e) primer HalabTech +
sisa telegramindex tidak diulang sejak izin kedaluwarsa
brutal19 — isi dari crawl + primer brutal18/19/20, masih butuh
persetujuan terpisah bila mau diulang; (f) fork/issue GitHub tak
terindeks pencarian bisa terlewat. Ketiadaan publik bukan
bukti mustahil; cukup untuk "tidak terbukti, tidak berubah".

Pantau berikutnya hanya bila berubah: commit/issue TXWIN, log
pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama repo
selain repo sendiri, log sesi MDMFixTool/ART/Cheetah/TSM/TFM/AMT
Transsion MT6833 patch 2024+, paket Oppo A79 patch Des /
Samsung sesudah EZK1, bulletin MediaTek Jan 2027, entri
mt6833 di Zenofex, daftar isi/hash V660 atau full OTA P661N
terindeks. Lapangan tetap: capture Phoenix → cek LK/recovery
(catat build layar recovery bila muncul) → TXWIN donor
(variabel FS/HS + polling host).
