# Brutal35 — sisir semua platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, anonim tanpa token, tanpa login/beli/pesan/grup
privat/sentuh HP/flash/unduh paket. Cek live 30 Des 2026
±07:48–07:53 WIB. Baseline anti-daur-ulang:
`brutal34-platform.md` (cutoff ±07:37 WIB 30 Des 2026). Jendela
baru hanya ±11–16 menit; material bertanggal ≤07:37 WIB 30 Des =
ledger, bukan temuan baru. Primer dibuka via Moli
(`moli`, TMPDIR `TMPDIR lokal`) kecuali
disebut crawl pencarian. Label: **[PRIMER]** dibuka langsung,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** vendor/blog
tanpa log uji yang bisa dibuka, **[AGREGATOR]** indeks/CVE/forum
pihak ketiga. Klaim tanpa log = gugur eksplisit.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal34** (±07:37 WIB 30 Des). Koroborasi UMT UltimateMTK2
v4.2 yang diminta putaran ini **gagal**: satu-satunya sumber
v4.2 yang terindeks tetap blog TechByDeepak bertanggal 30 Des
2026 (§5) — query persis, query resmi `site:ultimatemultitool.com`,
dan query umum sesi ini nol halaman resmi UMT, nol koroborasi
indeks kedua, nol MT6833/itel-di-isi/P661N/X6711/log sesi.
Indeks sekunder justru berhenti di v4.0 (klaim rilis 7 Nov
2026, crawl 4 hari) dan v4.1 (klaim blog rilis 9 Des 2026,
update 19 Des, crawl <1 jam) — keduanya **[KLAIM sekunder]**,
bukan koroborasi v4.2. Sisanya material lama di ledger
(tanggal material ≤29 Des, mayoritas ≤25 Des), klaim
vendor/blog tanpa log Transsion MT6833 yang bisa dibuka, atau
agregator yang konsisten "no PoC". Nol log BROM 0x0003 MT6833
Transsion, nol commit/issue TXWIN baru, nol dump BootROM
MT6833, nol PoC/patch-diff CVE-2026-68669 bernama repo selain
repo riset sendiri, nol PL-exploit MT6833 Transsion berlog,
nol DA/auth bocor baru. Pembanding Oppo A79 / Samsung A146P
tetap pra-patch-Des 2026. OTA P661N tetap nol full OTA.
Listing X6711 `250219V833` dan LI9 `250805V933DevT` **tidak
berubah** (§8). Crawl HalabTech V660 tetap **87 visits /
1 download** (sama brutal32–34; crawl bertanda 2 jam,
recent-files snapshot sampai 29 Des 18:07) — nol gerakan.
Probabilitas unbrick gratis tidak digeser putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 30 Des ±07:51 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 Commits**. Nol commit/issue/fork pengembangan,
  nol MT6833. Sama persis brutal20–34.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 30 Des ±07:51 WIB]**
  `Zenofex/SoC-BootROMs/tree/main/mediatek`: grep sesi ini
  persis mt6853/mt6855/mt6877/mt6893/mt6895 (masing-masing
  3 hit), **`mt6833` count 0**. Dump BootROM MT6833 tetap
  tidak ada.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 30 Des ±07:51 WIB]** Bulletin MediaTek
  Desember 2026: Published 2026-12-07, **Updated 2026-12-28**;
  "not aware of any active exploitation". Sama brutal20–34.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, Moli 30 Des ±07:51 WIB]** vulnerable.now: Public
  exploit **"None found / No exploit indexed"**, Exploited
  **No reports**, EPSS **0.372%**, patch ALPS11059162/MSV-8112
  tanpa fixed version. Nol perubahan dari brutal34.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, konsisten, crawl 30 Des ±07:48–07:51 WIB]**
  Feedly (updated 29 Des 11:05 UTC, sebelum cutoff): "no
  evidence that a public proof-of-concept exists". PatchCVE
  (modified 7 Des): "No known exploit … no GitHub PoC".
  it-sb.ch (riset 7 Des): PoC-in-GitHub/Metasploit/Exploit-DB
  kosong. Tenable/Aqua/CVE Ledger/CVEfocus (record 7 Des):
  nol exploit. Nol PoC bernama repo baru.
  https://feedly.com/cve/CVE-2026-68669
  https://www.patchcve.com/reference/cve/CVE-2026-68669
  https://www.it-sb.ch/en/cve.php?id=CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `MT6833 preloader exploit Transsion BROM pid_0003
  itel P661N` 30 Des ±07:48 WIB: nol log. Teratas: DeepWiki
  BROM generik (update 417 hari, crawl 41 hari), blog BROM
  Dimensity generik (update 28 hari, crawl <1 jam — crawl
  baru, material lama, tanpa log perangkat), gsm6 V6
  (update 38 hari; tabel menyebut MT6833 pre-V6 generik,
  tanpa log Transsion). **[KLAIM generik — gugur.]** Nol
  `vid_0e8d&pid_0003` + HwCode 0989 dari itel/Infinix/Tecno
  MT6833 di semua platform putaran ini.

## 4. XDA / Reddit / Hovatek / SourceForge / YouTube

- Query XDA/Reddit/Hovatek MT6833 preloader Transsion
  30 Des ±07:48 WIB: nol thread/post baru kasus ini; hasil
  kembali thread lama (Redmi Note 10 5G MT6833 Xiaomi,
  Hovatek LI9 bootloop update 639 hari/crawl 2 hari tanpa
  log BROM berhasil, XDA preloader OnePlus 9 Des). Sama
  brutal20–34.
- YouTube `site:youtube.com MT6833 BROM Transsion P661N
  preloader exploit` 30 Des ±07:48 WIB: nol video berlog
  0x0003/TXWIN terindeks; teratas TSM 2026.12.14 (15 hari,
  Transsion auth MT6768/MT6789, bukan MT6833), Unlock Tool
  22 Des (MT6991/MT6835, bukan MT6833), Pandora 10.4.0
  (18 hari, V6 MT6835). Deskripsi ≠ log.

## 5. Vendor tool — koroborasi UMT v4.2 gagal; sisanya sama

- **[KLAIM blog — gugur, PRIMER Moli 30 Des ±07:51 WIB]**
  TechByDeepak "UMT UltimateMTK2 v4.2 Released:
  Infinix/Tecno 2026 Support", bertanggal **December 30,
  2026** (jam terbit tidak tampil). Grep primer sesi ini:
  **nol `mt6833`, nol `p661n`, nol `x6711`**; kata itel
  hanya muncul sebagai label sidebar blog, bukan di isi
  klaim. Nol log sesi, nol HwCode/patch level perangkat
  uji. Unduhan via UMT Support Access + box/dongle menurut
  artikel — bukan jalur gratis.
  https://www.techbydeepak.com/2026/12/umt-ultimatemtk2-v42-released.html
- **[Koroborasi v4.2: NOL, crawl 30 Des ±07:48–07:51 WIB]**
  Tiga query sesi ini: `"UltimateMTK2 v4.2" UMT Infinix
  Tecno 2026`, `"UMT UltimateMTK2 v4.2" OR "UltimateMTK2
  v4.2 Released"`, dan `site:ultimatemultitool.com
  UltimateMTK2 v4.2` (**no results**). Satu-satunya hit
  v4.2 di semua hasil = blog TechByDeepak di atas. Indeks
  sekunder teratas berhenti sebelum v4.2: klaim blog
  UltimateMTK2 **v4.1** "released 9 December 2026", last
  updated 19 Des (crawl <1 jam); klaim komunitas Samsung
  halaman unduhan resmi UMT mencantumkan **v4.0** rilis
  7 Nov 2026 (crawl 4 hari); sisanya v3.5/v3.2 lama.
  **[KLAIM sekunder — bukan koroborasi.]** Fetch Moli
  homepage resmi `ultimatemultitool.com` sesi ini
  mengembalikan 0 baris (approval timeout) — tidak diulang;
  celah dicatat di §Batas, vonis koroborasi bertumpu pada
  query resmi no-results + nol indeks kedua.
- **[PRIMER, Moli 30 Des ±07:52 WIB]** TFM resmi
  tfmtool.com/downloads: rilis teratas tetap **TFM Tool Pro
  V4.3.0** (December 22, 2026; chip baru MT6858) — nol
  MT6833 baru, nol P661N/X6711, nol log.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** Indeks sesi ini berhenti
  sebelum cutoff 07:37 WIB: TSM V2026.12.22 (22–25 Des),
  Pandora 10.5.16 (22–27 Des, bypass preloader **MT6768**
  Transsion, bukan MT6833), gsm6 news teratas 25 Des.
  Tetap tanpa log Transsion MT6833 patch 2024+.
  **[KLAIM — gugur sebagai bukti.]**
- Pandora/Chimera/AMT/TMT/TSM/TFM/UMT: nol changelog/log
  baru sejak cutoff di hasil pencarian sesi ini, selain
  klaim blog UMT v4.2 di atas yang gugur tanpa koroborasi.

## 6. DA/auth bocor — tetap nol

- Query DA/auth Transsion MT6833 30 Des ±07:48 WIB hanya
  blog generik lama (panduan SWD Tool crawl 1 hari, AMT
  v1.3.6.7 27 Des, gsm6 DA mismatch update 38 hari — semua
  tanpa DA/auth/hash/log Transsion MT6833).
  **[KLAIM generik — gugur.]** Nol DA/auth Transsion MT6833
  bocor baru yang bisa diverifikasi hash/log.
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh; telegramindex tidak diulang sesi
  ini (izin kedaluwarsa brutal19 masih berlaku, celah
  §Batas).

## 7. Pembanding pasca-patch — tetap pra-Des

- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 30 Des
  ±07:52 WIB]** SamFrew latest build tetap
  `A146PXXSMEZK1`, released Dec 15, 2026, patch
  **November 2026** (49/51 region). Nol build sesudah EZK1
  terindeks; hasil pencarian patch Des Samsung generik
  (20 Des) tidak mencantumkan build A146P baru.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks sesi ini. Vonis brutal20–34 berdiri.
- Jalur diff pasca-patch tetap menunggu paket Des 2026+
  vendor MT6833 mana pun yang masih didukung; belum ada
  terindeks.

## 8. OTA P661N + isi V660 + listing X6711/LI9

- **OTA:** **[PRIMER, Moli 30 Des ±07:52 WIB]** OTAChecker
  P661N-GL tetap "10 OTAs · Android 13 · Built Feb 2024 –
  Jul 2025", newest `13 250723V660 (Jul 2025) No update ·
  checked 7 days ago`, semua incremental (250514V641 →
  250723V660, 99.93 MB). Nol full OTA resmi terindeks.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL, bukan primer]** listing HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip` 6.76 GB, listing
  2026-11-29 12:34:39, **87 visits / 1 download** (sama
  persis brutal32–34; crawl bertanda 2 jam, recent-files
  snapshot sampai 29 Des 18:07:58 — nol gerakan terindeks).
  Query nama persis ±07:48 WIB: nol mirror, nol daftar isi,
  nol hash, nol scatter/preloader terpublikasi. Primer Moli
  HalabTech tidak diulang (izin kedaluwarsa brutal19).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- **X6711 `250219V833` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des ±07:52 WIB]** gsmmafia halaman
  Infinix Note 30 5G X6711 bertanggal **December 21, 2026**,
  tautan persis `X6711-H333EHI-U-GL-250219V833` ke Drive
  publik yang sama seperti ledger. Nol mirror/daftar
  isi/hash/scatter baru terindeks sesi ini; paket tidak
  diunduh (di luar cakupan platform). Chip/isi tetap belum
  terkonfirmasi dari listing ini.
  https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/
- **LI9 `250805V933DevT` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des ±07:52 WIB]** lexzytechinc halaman
  Tecno Pova 6 Pro LI9: "*Last Updated: December 7, 2026*",
  tabel persis `LI9-H335AB-U-OP-240314V1002` 6.1 GB dan
  `Tecno Pova 6 Pro LI9 (LI9-H335AB-V-BASE-250805V933DevT).7z`
  6.8 GB, **Download Link dan Members Link keduanya `#`
  placeholder** — sama persis ledger. Nol berkas, nol hash,
  nol isi; penghalang akses, bukan ketiadaan.
  https://lexzytechinc.com/tecno-pova-6-pro-li9-firmware/
- Nilai V660/X6711/LI9 tidak berubah: bahan diff preloader/
  DA pasca-acuan **bila** diperoleh sah dan diverifikasi
  hash/offset/scatter; unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 30 Des 2026 ±07:53 WIB**, jendela baru sejak
brutal34 ±07:37 WIB 30 Des. Pengecualian eksplisit (1% + di
luar cakupan): (a) grup privat Telegram/WhatsApp/Facebook
dan menu vendor di balik login/kredit/akun tidak disentuh;
(b) komentar YouTube tak terindeks teks; (c) OTA/paket belum
terindeks, isi V660/X6711/LI9, log teknisi tak terpublikasi;
(d) build/state slot/misc/efuse unit brick tidak diketahui —
offset TXWIN dan cabang recovery/META hanya sekuat asumsi
itu; (e) primer HalabTech + sisa telegramindex tidak
diulang sejak izin kedaluwarsa brutal19 — isi dari crawl +
primer brutal18–34, masih butuh persetujuan user bila mau
diulang; (f) fork/issue GitHub tak terindeks pencarian bisa
terlewat; (g) klaim SOCRadar "3 PoC repos" (ledger
brutal31–34) tidak bisa dibuka namanya — gugur sebagai
bukti, tapi bukan bukti ketiadaan mutlak; (h) klaim blog UMT
UltimateMTK2 v4.2 bertanggal 30 Des tanpa jam terbit/log/
MT6833 dan tanpa koroborasi resmi/indeks kedua sesi ini —
gugur sebagai bukti, tapi menu/log di balik box/dongle UMT
tidak disentuh, fetch homepage resmi UMT sesi ini 0 baris
(approval timeout, tidak diulang), dan keduanya bukan bukti
ketiadaan mutlak. Ketiadaan publik bukan bukti mustahil;
cukup untuk "tidak terbukti, tidak berubah".

Pantau berikutnya hanya bila berubah: commit/issue TXWIN,
log pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama
repo selain repo sendiri (termasuk nama di balik klaim
SOCRadar), log sesi MDMFixTool/ART/Cheetah/TSM/TFM/AMT/TMT/
Pandora/UMT Transsion MT6833 patch 2024+ (termasuk
koroborasi resmi/log UMT v4.2), paket Oppo A79 patch Des /
Samsung sesudah EZK1, bulletin MediaTek Jan 2027, entri
mt6833 di Zenofex, daftar isi/hash V660 atau full OTA P661N
terindeks, listing X6711 V833/LI9 V933 berubah (tautan
terisi/mirror/hash). Lapangan tetap: capture Phoenix → cek
LK/recovery (catat build layar recovery bila muncul) →
TXWIN donor (variabel FS/HS + polling host).
