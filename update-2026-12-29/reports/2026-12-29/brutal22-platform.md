# Brutal22 — sisir semua platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, tanpa login/beli/pesan/grup privat/sentuh HP/flash/
unduh paket. Cek live 30 Des 2026 ±01:21–01:30 WIB.
Baseline anti-daur-ulang: `brutal21-platform.md` (cutoff ±23:55 WIB
29 Des 2026). Jendela baru hanya ±1,5 jam; material bertanggal
≤23:55 WIB 29 Des = ledger, bukan temuan baru. Primer dibuka via
Moli (browser lokal) kecuali
disebut crawl pencarian. Label: **[PRIMER]** dibuka langsung,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** vendor/blog tanpa
log uji yang bisa dibuka, **[AGREGATOR]** indeks/CVE/forum pihak
ketiga. Klaim tanpa log = gugur eksplisit.

Catatan persetujuan: batch Moli pertama selesai dan output-nya
terbaca (8 halaman, exit 0), tetapi kartu persetujuan runtime
kedaluwarsa/tidak terjawab — bagian yang belum disetujui tidak
diulang; permukaan lain dilanjutkan via pencarian publik.
Feedly via Moli kena Cloudflare challenge (bukan bukti isi);
isi Feedly diambil dari crawl pencarian sesi ini.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal21** (±23:55 WIB 29 Des, ±1,5 jam sebelumnya). Semua
permukaan sesi ini: material lama di ledger (tanggal material
≤29 Des siang, mayoritas ≤22 Des), klaim vendor/blog tanpa log
Transsion MT6833 yang bisa dibuka, atau agregator yang konsisten
"no PoC". Nol log BROM 0x0003 MT6833 Transsion, nol commit/issue
TXWIN baru, nol dump BootROM MT6833, nol PoC/patch-diff
CVE-2026-68669 bernama repo selain repo riset sendiri, nol
PL-exploit MT6833 Transsion berlog, nol DA/auth bocor baru.
Pembanding Oppo A79 / Samsung A146P tetap pra-patch-Des 2026.
OTA P661N tetap nol full OTA; listing V660 HalabTech tetap
84 visits / 1 download (delta brutal19/20/21 tidak bergerak lagi).
Sisa hidup ledger tetap: TXWIN primitif + capture Phoenix + cek
LK fastboot/recovery. Probabilitas unbrick gratis tidak digeser
putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 30 Des ±01:21 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 Commits**, file sama (README.md, LICENSE,
  DogdBypassDAA-rodin(1).zip). Nol commit/issue/fork
  pengembangan, nol MT6833. Sama persis brutal20/21.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 30 Des]** `Zenofex/SoC-BootROMs/tree/main/mediatek`:
  grep sesi ini memuat mt6853/mt6877/mt6893/mt6895 —
  **nol `6833`** (grep 6833 = 0). Dump BootROM MT6833 tetap
  tidak ada. Indeks pencarian: repo updated 21 hari lalu.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek
- Query GitHub MT6833/BROM 30 Des: kembali ledger lama — topik
  brom tetap 24 repo (Samsung A14 5G/MT6833 Samsung rescue
  `triath/samsung-mtk-brom-rescue` dibuat 2026-11-08 + Xiaomi
  LK-unlock `Jz8Root/...` dibuat 2026-05-16, bukan Transsion),
  kernel Xiaomi camellia r2.1 terbit 2026-12-29T00:08:26Z
  (sebelum cutoff, bukan preloader/BROM). Nol repo/issue PoC
  baru sejak brutal21.

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 30 Des]** Bulletin MediaTek Desember 2026:
  Published 2026-12-07, **Updated 2026-12-28**; "not aware of
  any active exploitation". Sama brutal20/21; bulletin Jan 2027
  belum ada terindeks.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, Moli 30 Des]** vulnerable.now: Public exploit
  **None found**, Exploited **No reports**, EPSS 0.372%,
  patch ALPS11059162/MSV-8112 tanpa fixed version, record
  berhenti 7 Des 2026. Nol perubahan.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, konsisten, crawl 30 Des]** Feedly (updated
  2026-12-29T11:05Z, sebelum cutoff): "no evidence that a
  public proof-of-concept exists". it-sb.ch (riset 7 Des):
  PoC-in-GitHub/Metasploit/Exploit-DB kosong. ZeroKEV/patchcve/
  cve.now/everycve/cveledger: record berhenti 7 Des, exploit
  none found/unproven. SOCRadar tetap mengklaim "3 PoC repos"
  tanpa nama repo yang bisa dibuka; cvefeed mengklaim "1 public
  PoC" dan satu-satunya repo yang ditampilkan adalah repo
  riset P661N sendiri ("Entering BootROM (BROM) on the itel
  P55 5G (P661N, MT6833)…", updated ±15 jam lalu) — bukan PoC
  pihak ketiga baru. **[KLAIM agregator — gugur.]**
  https://feedly.com/cve/CVE-2026-68669
  https://www.it-sb.ch/en/cve.php?id=CVE-2026-68669
  https://cve.socradar.io/cve/CVE-2026-68669
  https://cvefeed.io/vuln/detail/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" MT6833 Infinix Tecno itel` 30 Des: nol log.
  Teratas blog generik lama: frpb.in (crawl 4 jam; PID 0x0003
  disebut untuk Helio lama MT6765/MT6768, bukan log MT6833
  Transsion), droid-developers SPFT error (update 8 hari),
  UMT v0.6 2023, gsm24h FRP guide (Jan/Okt 2026). **[KLAIM
  generik — gugur.]** Nol `vid_0e8d&pid_0003` + HwCode 0989
  dari itel/Infinix/Tecno MT6833 di semua platform putaran ini.
  http://frpb.in/tools/transsion-frp-bypass

## 4. XDA / Reddit / Hovatek / SourceForge / YouTube

- Query MT6833 preloader exploit Transsion XDA/Hovatek/Reddit
  30 Des: nol thread/post baru kasus ini; hasil kembali
  agregator CVE (§2). Sama brutal20/21.
- YouTube `site:youtube.com MT6833 preloader exploit Transsion
  BROM` 30 Des: nol video berlog 0x0003/TXWIN terindeks;
  teratas kelas BROM generik (9 hari), Pandora 10.4.0 (17 hari,
  MT6835 bukan MT6833), TSM lama. Deskripsi ≠ log.
- SourceForge tidak diulang sesi ini (brutal21: nol proyek
  baru; jendela ±1,5 jam) — celah §Batas.

## 5. Vendor tool — permukaan sama, kelas sama

- **[PRIMER, Moli 30 Des]** TFM resmi tfmtool.com/downloads:
  rilis teratas tetap **TFM Tool Pro V4.3.0** (December 22,
  2026; chip baru MT6858/MT6899/MT6989) — nol MT6833 baru,
  nol P661N/X6711, nol log.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** AMT v1.3.6.7 (blog gsm24h 27 Des /
  kuntool 14 Des, sebelum cutoff; daftar model MT6833 termasuk
  Oppo A79 — OPPO, bukan Transsion, log mentah Transsion tidak
  dibuka), Chimera 48.86.1308 (11 Des), TSM/Cheetah/ART
  (22–25 Des), Pandora Box V10.5.16 (MT6768 Transsion bypass,
  blog agregator, tanpa tanggal/log MT6833). TMT Pro Tool
  V3.0.1.9 (post 29.12.2026, jam tidak tertera, crawl ±18 jam
  lalu = sebelum cutoff): MT6768 Transsion + MT6835 Tecno/
  Infinix — bukan MT6833, tanpa log sesi. Tetap tanpa log
  Transsion MT6833 patch 2024+. **[KLAIM — gugur sebagai bukti.]**
  https://gsm24h.com/blog/amt-tool-v1-3-6-7-download-guide
  https://rafisolution24.com/latest-version-tmt-pro-tool-v3-0-1-9-download/
- Pandora/Chimera/UMT: nol changelog/log baru sejak cutoff.

## 6. DA/auth bocor — tetap nol

- Query DA/auth Transsion MT6833 30 Des hanya blog generik lama
  (droid-developers SPFT error, gsm6 DA-matching/error-4032,
  berita CVE-2026-68600 DA — semua ≤37 hari, tanpa DA/auth/
  hash/log Transsion MT6833). **[KLAIM generik — gugur.]**
  Nol DA/auth Transsion MT6833 bocor baru yang bisa
  diverifikasi hash/log.
  https://gsm6.com/mtk-auth-da-file-download-agent-matching/
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh; telegramindex tidak diulang sesi ini
  (izin kedaluwarsa brutal19 masih berlaku, celah §Batas).

## 7. Pembanding pasca-patch — tetap pra-Des

- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 30 Des]** SamFrew
  latest build tetap `A146PXXSMEZK1`, released Dec 15, 2026,
  patch **November 2026** (49/51 region). Nol build sesudah
  EZK1 terindeks.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks. Query 30 Des hanya AMT v1.3.6.7 (14 Des, daftar
  model MT6833 termasuk A79 — klaim vendor, bukan paket OTA)
  + berita patch generik. Vonis brutal20/21 berdiri.
  https://kuntool.info/blog/amt-v1-3-6-7-update-oppo-realme-oneplus-mt6877-mt6833
- Jalur diff pasca-patch tetap menunggu paket Des 2026+ vendor
  MT6833 mana pun yang masih didukung; belum ada terindeks.

## 8. OTA P661N + isi V660

- **OTA:** **[PRIMER, Moli 30 Des]** OTAChecker P661N-GL tetap
  "10 OTAs · Android 13 · Built Feb 2024 – Jul 2025", newest
  `13 250723V660 (Jul 2025) No update · checked 7 days ago`,
  semua incremental (terakhir V641→V660 99.93 MB). Nol full
  OTA resmi terindeks.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL, bukan primer]** listing HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip` 6.76 GB, listing
  2026-11-29 12:34:39, **84 visits / 1 download** — sama
  persis brutal19/20/21, delta kunjungan berhenti. Query nama
  persis: nol mirror, nol daftar isi, nol hash, nol
  scatter/preloader terpublikasi. Primer Moli HalabTech tidak
  diulang (izin kedaluwarsa brutal19).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Nilai V660 tidak berubah: bahan diff preloader pasca-V641
  **bila** diperoleh sah dan diverifikasi hash/offset;
  unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 30 Des 2026 ±01:30 WIB**, jendela baru sejak
brutal21 ±23:55 WIB 29 Des. Pengecualian eksplisit (1% + di luar
cakupan): (a) grup privat Telegram/WhatsApp/Facebook dan menu
vendor di balik login/kredit/akun tidak disentuh; (b) komentar
YouTube tak terindeks teks; (c) OTA/paket belum terindeks, isi
V660, log teknisi tak terpublikasi; (d) build/state slot/misc/
efuse unit brick tidak diketahui — offset TXWIN dan cabang
recovery/META hanya sekuat asumsi itu; (e) primer HalabTech +
sisa telegramindex tidak diulang sejak izin kedaluwarsa
brutal19 — isi dari crawl + primer brutal18/19/20/21, masih
butuh persetujuan terpisah bila mau diulang; (f) fork/issue GitHub
tak terindeks pencarian bisa terlewat; (g) SourceForge tidak
diulang sesi ini; (h) kartu persetujuan batch Moli pertama
kedaluwarsa — output 8 halaman terbaca exit 0, bagian yang
belum disetujui tidak diulang, Feedly Moli kena Cloudflare
challenge (isi dari crawl). Ketiadaan publik bukan bukti
mustahil; cukup untuk "tidak terbukti, tidak berubah".

Pantau berikutnya hanya bila berubah: commit/issue TXWIN, log
pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama repo
selain repo sendiri, log sesi MDMFixTool/ART/Cheetah/TSM/TFM/AMT/
TMT/Pandora Transsion MT6833 patch 2024+, paket Oppo A79 patch
Des / Samsung sesudah EZK1, bulletin MediaTek Jan 2027, entri
mt6833 di Zenofex, daftar isi/hash V660 atau full OTA P661N
terindeks. Lapangan tetap: capture Phoenix → cek LK/recovery
(catat build layar recovery bila muncul) → TXWIN donor
(variabel FS/HS + polling host).
