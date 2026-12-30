# Brutal33 — sisir semua platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, anonim tanpa token, tanpa login/beli/pesan/grup
privat/sentuh HP/flash/unduh paket. Cek live 30 Des 2026
±06:49–06:51 WIB. Baseline anti-daur-ulang:
`brutal32-platform.md` (cutoff ±06:15 WIB 30 Des 2026). Jendela
baru hanya ±34 menit; material bertanggal ≤06:15 WIB 30 Des =
ledger, bukan temuan baru. Primer dibuka via Moli
(browser lokal) kecuali
disebut crawl pencarian. Label: **[PRIMER]** dibuka langsung,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** vendor/blog
tanpa log uji yang bisa dibuka, **[AGREGATOR]** indeks/CVE/forum
pihak ketiga. Klaim tanpa log = gugur eksplisit.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal32** (±06:15 WIB 30 Des, ±34 menit sebelumnya). Semua
permukaan sesi ini: material lama di ledger (tanggal material
≤28 Des, mayoritas ≤25 Des), klaim vendor/blog tanpa log
Transsion MT6833 yang bisa dibuka, atau agregator yang konsisten
"no PoC". Nol log BROM 0x0003 MT6833 Transsion, nol commit/issue
TXWIN baru, nol dump BootROM MT6833, nol PoC/patch-diff
CVE-2026-68669 bernama repo selain repo riset sendiri, nol
PL-exploit MT6833 Transsion berlog, nol DA/auth bocor baru.
Pembanding Oppo A79 / Samsung A146P tetap pra-patch-Des 2026.
OTA P661N tetap nol full OTA. Listing X6711 `250219V833` dan
LI9 `250805V933DevT` **tidak berubah** (§8): X6711 tetap halaman
gsmmafia 21 Des 2026 + tautan Drive publik yang sama, LI9 tetap
halaman lexzytechinc "Last Updated: December 7, 2026" dengan
tautan unduh + Members Link sama-sama placeholder `#`. Crawl
HalabTech V660 tetap **87 visits / 1 download** (sama brutal32;
crawl bertanda 3 hari, recent-files snapshot sampai 29 Des
18:07) — nol gerakan. Klaim agregator menyimpang SOCRadar
"3 PoC repos" (§2) tetap tanpa nama repo yang bisa dibuka.
Sisa hidup ledger tetap: TXWIN primitif + capture Phoenix +
cek LK fastboot/recovery. Probabilitas unbrick gratis tidak
digeser putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 30 Des ±06:50 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 Commits**, Issues 1. Nol commit/issue/fork
  pengembangan, nol MT6833. Sama persis brutal20–32.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 30 Des ±06:51 WIB]**
  `Zenofex/SoC-BootROMs/tree/main/mediatek`: grep mt68xx sesi
  ini persis mt6853/mt6855/mt6877/mt6893/mt6895 (masing-masing
  3 hit), **`mt6833` count 0**. Dump BootROM MT6833 tetap
  tidak ada.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 30 Des ±06:50 WIB]** Bulletin MediaTek
  Desember 2026: Published 2026-12-07, **Updated 2026-12-28**;
  "not aware of any active exploitation". Sama brutal20–32.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, Moli 30 Des ±06:50 WIB]** vulnerable.now: Public
  exploit **"None found / No exploit indexed"**, Exploited
  **No reports**, EPSS **0.372%**, patch ALPS11059162/MSV-8112
  tanpa fixed version, mentions 7 hari terakhir 0. Nol
  perubahan dari brutal32.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, konsisten, crawl 30 Des ±06:51 WIB]** Feedly
  (updated 29 Des 11:05 UTC, sebelum cutoff): "no evidence
  that a public proof-of-concept exists". PatchCVE (modified
  7 Des): "No known exploit … no GitHub PoC". it-sb.ch
  (riset 7 Des): PoC-in-GitHub/Metasploit/Exploit-DB kosong.
  Nol PoC bernama repo baru.
  https://feedly.com/cve/CVE-2026-68669
  https://www.patchcve.com/reference/cve/CVE-2026-68669
  https://www.it-sb.ch/en/cve.php?id=CVE-2026-68669
- **[AGREGATOR menyimpang — gugur]** SOCRadar (crawl 1 hari,
  record updated 7 Des) tetap mengklaim "3 public PoC
  repositories reported; 0 marked weaponized" tanpa nama repo
  di hasil pencarian sesi ini; primer tidak diulang (Cloudflare
  challenge brutal31). Crawl cvefeed (<1 jam) tetap menyebut
  1 public PoC/Exploit di GitHub dengan deskripsi repo riset
  sendiri (P661N, born 20 Des 2026) — repo bernama
  satu-satunya di ledger tetap repo riset sendiri. Klaim
  SOCRadar tanpa nama/log tidak menggeser vonis; dicatat
  supaya tidak didaur ulang sebagai "temuan" putaran berikut.
  https://cve.socradar.io/cve/CVE-2026-68669
  https://cvefeed.io/vuln/detail/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" MT6833 Infinix Tecno itel BROM` 30 Des
  ±06:51 WIB: nol log. Teratas sama persis brutal24–32:
  frpb.in (crawl <1 jam; PID 0x0003 hanya untuk Helio lama
  MT6765/MT6768, bukan log MT6833 Transsion), UMT v0.6 2023,
  TFM V4.0.0 GSM-Forum 8 Des (daftar model MT6833, tanpa log),
  gsm24h FRP guide (Jan/Okt 2026), topik GitHub brom 24 repo
  (crawl 2 hari). **[KLAIM generik — gugur.]** Nol
  `vid_0e8d&pid_0003` + HwCode 0989 dari itel/Infinix/Tecno
  MT6833 di semua platform putaran ini.
  http://frpb.in/tools/transsion-frp-bypass

## 4. XDA / Reddit / Hovatek / SourceForge / YouTube

- Query MT6833 preloader exploit Transsion + XDA/Hovatek/
  Reddit/SourceForge 30 Des ±06:51 WIB: nol thread/post/proyek
  baru kasus ini; hasil kembali agregator CVE-2026-68669
  (record 7 Des), blog gsm6 V6 (update 37 hari), topik GitHub
  brom 24 repo (crawl 2 hari). Sama brutal20–32.
- YouTube `site:youtube.com MT6833 preloader exploit
  Transsion BROM P661N` 30 Des ±06:51 WIB: nol video berlog
  0x0003/TXWIN terindeks; teratas TSM 2026.12.14 (14 hari,
  Transsion auth MT6768/MT6789, bukan MT6833), kelas BROM
  generik (9 hari), Pandora 10.4.0 (17 hari, MT6835 bukan
  MT6833), TFT MTK generik (3 hari, tanpa MT6833 Transsion
  berlog). Video 1 hari terakhir (Unisoc unlock) bukan
  MT6833 Transsion berlog. Deskripsi ≠ log.

## 5. Vendor tool — permukaan sama, kelas sama

- **[PRIMER, Moli 30 Des ±06:50 WIB]** TFM resmi
  tfmtool.com/downloads: rilis teratas tetap **TFM Tool Pro
  V4.3.0** (December 22, 2026; chip baru MT6858/MT6899/
  MT6989) — nol MT6833 baru, nol P661N/X6711, nol log.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** Indeks blog vendor sesi ini
  berhenti sebelum cutoff 06:15 WIB: gsm6 news teratas 25 Des
  (TSM V2026.12.22, Cheetah V2026.12.22.108.0, ART v8.0.8.8),
  Pandora 10.5.16 (22–23 Des, bypass preloader **MT6768**
  Transsion, bukan MT6833), TMT Pro v3.0.1.9 (22 Des, fix
  MT6768 dead + Unisoc Diag), UMT QcFire v14.6 (19 Des,
  Samsung), Chimera (17 Des, EDL SM8850/SM8845). Tetap tanpa
  log Transsion MT6833 patch 2024+. **[KLAIM — gugur sebagai
  bukti.]**
- Pandora/Chimera/UMT/AMT/TMT/TSM: nol changelog/log baru
  sejak cutoff di hasil pencarian sesi ini.

## 6. DA/auth bocor — tetap nol

- Query DA/auth Transsion MT6833 30 Des ±06:51 WIB hanya blog
  generik lama (panduan SPFT/DA error, SWD Tool, AMT
  v1.3.6.7 27 Des, gsm6 DA error 15 Nov — semua tanpa
  DA/auth/hash/log Transsion MT6833). **[KLAIM generik —
  gugur.]** Nol DA/auth Transsion MT6833 bocor baru yang
  bisa diverifikasi hash/log.
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh; telegramindex tidak diulang sesi
  ini (izin kedaluwarsa brutal19 masih berlaku, celah
  §Batas).

## 7. Pembanding pasca-patch — tetap pra-Des

- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 30 Des
  ±06:50 WIB]** SamFrew latest build tetap `A146PXXSMEZK1`,
  released Dec 15, 2026, patch **November 2026** (49/51
  region). Nol build sesudah EZK1 terindeks.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks. Query 30 Des ±06:51 WIB hanya AMT v1.3.6.7
  (14 Des, daftar model A79 MT6833 tanpa paket OTA/log) +
  artikel patch Des generik — bukan paket A79 Des. Vonis
  brutal20–32 berdiri.
- Jalur diff pasca-patch tetap menunggu paket Des 2026+
  vendor MT6833 mana pun yang masih didukung; belum ada
  terindeks.

## 8. OTA P661N + isi V660 + listing X6711/LI9

- **OTA:** **[PRIMER, Moli 30 Des ±06:50 WIB]** OTAChecker
  P661N-GL tetap "10 OTAs · Android 13 · Built Feb 2024 –
  Jul 2025", newest `13 250723V660 (Jul 2025) No update ·
  checked 7 days ago`, semua incremental. Nol full OTA
  resmi terindeks.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL, bukan primer]** listing HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip` 6.76 GB, listing
  2026-11-29 12:34:39, **87 visits / 1 download** (sama
  persis brutal32; crawl bertanda 3 hari, recent-files
  snapshot sampai 29 Des 18:07:58 — nol gerakan terindeks).
  Query nama persis: nol mirror, nol daftar isi, nol hash,
  nol scatter/preloader terpublikasi. Primer Moli HalabTech
  tidak diulang (izin kedaluwarsa brutal19).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- **X6711 `250219V833` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des ±06:51 WIB]** gsmmafia halaman
  Infinix Note 30 5G X6711 bertanggal **December 21, 2026**,
  tautan persis
  `X6711-H333EHI-U-GL-250219V833` ke Drive publik yang sama
  seperti ledger `brutal33-bahan-baru.md`; crawl pencarian
  3 hari, published 2026-12-21. Nol mirror/daftar isi/hash/
  scatter baru terindeks sesi ini; paket tidak diunduh
  (di luar cakupan platform). Chip/isi tetap belum
  terkonfirmasi dari listing ini.
  https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/
- **LI9 `250805V933DevT` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des ±06:51 WIB]** lexzytechinc halaman
  Tecno Pova 6 Pro LI9: "*Last Updated: December 7, 2026*",
  tabel persis `LI9-H335AB-U-OP-240314V1002` 6.1 GB dan
  `Tecno Pova 6 Pro LI9 (LI9-H335AB-V-BASE-250805V933DevT).7z`
  6.8 GB, **Download Link dan Members Link keduanya `#`
  placeholder** — sama persis ledger. Query nama persis
  `LI9-H335AB-V-BASE-250805V933DevT` 30 Des ±06:51 WIB:
  **no results** (nol mirror publik terindeks). Nol berkas,
  nol hash, nol isi; penghalang akses, bukan ketiadaan.
  https://lexzytechinc.com/tecno-pova-6-pro-li9-firmware/
- Nilai V660/X6711/LI9 tidak berubah: bahan diff preloader/
  DA pasca-acuan **bila** diperoleh sah dan diverifikasi
  hash/offset/scatter; unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 30 Des 2026 ±06:51 WIB**, jendela baru sejak
brutal32 ±06:15 WIB 30 Des. Pengecualian eksplisit (1% + di
luar cakupan): (a) grup privat Telegram/WhatsApp/Facebook
dan menu vendor di balik login/kredit/akun tidak disentuh;
(b) komentar YouTube tak terindeks teks; (c) OTA/paket belum
terindeks, isi V660/X6711/LI9, log teknisi tak terpublikasi;
(d) build/state slot/misc/efuse unit brick tidak diketahui —
offset TXWIN dan cabang recovery/META hanya sekuat asumsi
itu; (e) primer HalabTech + sisa telegramindex tidak
diulang sejak izin kedaluwarsa brutal19 — isi dari crawl +
primer brutal18–32, masih butuh persetujuan user bila mau
diulang; (f) fork/issue GitHub tak terindeks pencarian bisa
terlewat; (g) klaim SOCRadar "3 PoC repos" tidak bisa dibuka
namanya — primer kena Cloudflare challenge brutal31, crawl
sesi ini tetap tanpa nama — gugur sebagai bukti, tapi bukan
bukti ketiadaan mutlak. Ketiadaan publik bukan bukti
mustahil; cukup untuk "tidak terbukti, tidak berubah".

Pantau berikutnya hanya bila berubah: commit/issue TXWIN,
log pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama
repo selain repo sendiri (termasuk nama di balik klaim
SOCRadar), log sesi MDMFixTool/ART/Cheetah/TSM/TFM/AMT/TMT/
Pandora Transsion MT6833 patch 2024+, paket Oppo A79 patch
Des / Samsung sesudah EZK1, bulletin MediaTek Jan 2027,
entri mt6833 di Zenofex, daftar isi/hash V660 atau full OTA
P661N terindeks, listing X6711 V833/LI9 V933 berubah
(tautan terisi/mirror/hash). Lapangan tetap: capture
Phoenix → cek LK/recovery (catat build layar recovery bila
muncul) → TXWIN donor (variabel FS/HS + polling host).
