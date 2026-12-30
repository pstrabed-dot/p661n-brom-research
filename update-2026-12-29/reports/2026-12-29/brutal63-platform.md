# Brutal63 — sisir semua platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, anonim tanpa token, tanpa login/beli/pesan/grup
privat/sentuh HP/flash/unduh paket. Cek live 30 Des 2026
±14:37–14:39 WIB. Baseline anti-daur-ulang:
`brutal62-platform.md` (cutoff ±14:30 WIB 30 Des 2026).
Material bertanggal ≤14:30 WIB 30 Des = ledger, bukan temuan
baru. Primer dibuka via Moli (browser lokal, ±14:37–14:39 WIB, 11 fetch: TXWIN,
Zenofex + ulang count, bulletin Jan 2027 + Des 2026,
vulnerable.now, TFM, SamFrew, OTAChecker, gsmmafia X6711,
lexzytech LI9) kecuali disebut crawl pencarian
(`browser.search`, ±14:37–14:38 WIB, 10 query). Label:
**[PRIMER]** dibuka langsung, **[LOG]** log perangkat
terpublikasi, **[KLAIM]** vendor/blog tanpa log uji yang bisa
dibuka, **[AGREGATOR]** indeks/CVE/forum pihak ketiga. Klaim
tanpa log = gugur eksplisit.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis
sejak brutal62** (±14:30 WIB 30 Des). Nol log BROM 0x0003
MT6833 Transsion, nol commit/issue TXWIN baru (Fork 5/Star
10/7 Commits/Issues 1 primer Moli ±14:38 WIB), nol dump
BootROM MT6833 terindeks (count primer Moli = 0, ±14:38 WIB),
nol bulletin MediaTek Jan 2027 (halaman Not Found primer
Moli), nol PoC/patch-diff CVE-2026-68669 bernama repo selain
repo riset sendiri, nol PL-exploit MT6833 Transsion berlog,
nol DA/auth bocor baru. Bulletin Desember 2026 primer Moli
sesi ini tetap persis "Published 2026-12-07 | Updated
2026-12-28" — sama ledger. SOCRadar muncul lagi sesi ini
(crawl 4 jam, updated 23 hari) tetap "3 PoC repos" tanpa nama
— gugur; cvefeed "1 public PoC" = repo riset sendiri.
Klaim UMT UltimateMTK2 v4.2 tetap hanya blog TechByDeepak +
sindikasi Medium penulis sama (updated 2026-12-30T00:59:37Z =
07:59:37 WIB) + salinan Martview — query resmi
`site:ultimatemultitool.com UltimateMTK2 v4.2` tetap **No
results found**, nol MT6833/P661N/X6711/itel-di-isi/log sesi.
TFM V4.3.0 primer tetap teratas; indeks vendor sesi ini hanya
entri ledger pra-cutoff (Pandora 10.5.16 MT6768 23/27 Des,
TSM V2026.12.22, ART v8.0.9.5, AMT v1.3.6.7 27 Des, Chimera
MT6789/6835/6855/6878, gsm6 ≤25 Des) — klaim tanpa log
Transsion MT6833 (§5). Pembanding Oppo A79 / Samsung A146P
tetap pra-patch-Des 2026. OTA P661N tetap nol full OTA.
Listing X6711 `250219V833` dan LI9 `250805V933DevT` **tidak
berubah** (primer Moli §8). Counter HalabTech V660 tidak
terkonfirmasi ulang sesi ini: query nama persis gabungan
hanya noise indeks, nol hasil V660/X6711/LI9 relevan (§8) —
bukan bukti gerakan, bukan bukti ketiadaan. Probabilitas
unbrick gratis tidak digeser putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 30 Des ±14:38 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 Commits, Issues 1**, nol `mt6833` di hasil
  primer. Nol commit/issue/fork pengembangan, nol MT6833.
  Sama persis brutal20–62.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 30 Des ±14:38 WIB]**
  `Zenofex/SoC-BootROMs/tree/main/mediatek`:
  `grep -ci mt6833` = **0**; nol `mt6833.bootrom.bin`.
  Dump BootROM MT6833 tetap tidak terindeks.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 30 Des ±14:38 WIB]** Bulletin **Januari
  2027** (`.../january-2027`): halaman **"The page you
  requested is not available" / Not Found** — belum terbit
  per ±14:38 WIB 30 Des. Bulletin Desember 2026 primer sesi
  ini: **"Published 2026-12-07 | Updated 2026-12-28"** —
  mengonfirmasi ledger, nol perubahan.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, Moli 30 Des ±14:38 WIB]** vulnerable.now: Public
  exploit **"None found / No exploit indexed by the
  sources"**, EPSS 0.372%, patch ALPS11059162/MSV-8112 tanpa
  fixed version. Nol perubahan dari brutal62.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, konsisten, crawl 30 Des ±14:37 WIB]** Feedly
  (updated 2026-12-29T11:05:33Z): "no evidence that a public
  proof-of-concept exists". flawdb (update 23 hari): "Public
  exploit / PoC: None known", EPSS 0.37% per 2026-12-28.
  patchcve (update 22 hari): "no GitHub PoC or advisory".
  it-sb.ch (riset 7 Des): PoC-in-GitHub/Metasploit/Exploit-DB
  kosong. SOCRadar (update 23 hari, crawl 4 jam): "PoC repos
  3", 0 weaponized, **tanpa nama repo** — klaim ledger,
  gugur. cvefeed (update 23 hari): "1 public PoC/Exploit at
  Github" dengan deskripsi repo riset P661N sendiri — bukan
  PoC pihak lain. Nol PoC bernama repo baru.
  https://flawdb.com/CVE-2026-68669
  https://cve.socradar.io/cve/CVE-2026-68669
  https://cvefeed.io/vuln/detail/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `MT6833 BROM pid_0003 Transsion itel P661N preloader
  exploit log` 30 Des ±14:37 WIB: nol log; hasil hanya blog
  BROM generik (ncunlock updated 28 hari, kuntool 18 hari,
  deepwiki mt65xx lama) + agregator CVE §2. **[KLAIM generik
  — gugur.]** Nol `vid_0e8d&pid_0003` + HwCode 0989 dari
  itel/Infinix/Tecno MT6833 di semua platform putaran ini.

## 4. XDA / Reddit / Hovatek / SourceForge / YouTube

- Query XDA/Reddit/Hovatek MT6833 P661N X6711 preloader
  Transsion DA/auth 30 Des ±14:37 WIB: nol thread/post baru
  kasus ini, nol Reddit/Hovatek relevan di hasil; teratas
  generik lama (flashguidehub crawl 2 jam, XDA OnePlus
  MT6877 9 Des, droid-developers 9 hari, gsm6 generik crawl
  <1 jam). SourceForge/YouTube query gabungan ±14:37 WIB:
  nol proyek/video kasus ini; hasil hanya agregator CVE §2.
  Sama brutal20–62.

## 5. Vendor tool — sindikasi UMT v4.2 bukan koroborasi; sisanya ledger

- **[KLAIM sindikasi — gugur, crawl 30 Des ±14:37 WIB]**
  Indeks v4.2 sama persis brutal37–62, nol sumber independen
  baru: (a) TechByDeepak (updated 7 jam, crawl 3 jam,
  bertanggal 30 Des di indeks; asal material 27 Des per
  Medium), (b) Medium `@deepakpotalwad12` judul sama persis,
  "Originally published at techbydeepak.com on December 27,
  2026", **Updated 2026-12-30T00:59:37Z (07:59:37 WIB)** —
  penulis sama, sebelum cutoff brutal37, (c) Martview Forum
  judul/teks sama persis (termasuk "Also read: UMT
  UltimateMTK2 v4.2…" menunjuk judulnya sendiri) — salinan,
  bukan laporan uji. Isi terindeks: Infinix/Tecno 2026
  security di Preloader mode, daftar model Hot/Note/Smart/
  Camon/Spark/Pova, temp root ADB, fix Realme 3; **nol
  MT6833, nol P661N, nol X6711, nol itel di isi, nol log
  sesi/HwCode/patch level perangkat uji**. Unduhan via UMT
  Support Access + box/dongle menurut teks — bukan gratis.
  https://www.techbydeepak.com/2026/12/umt-ultimatemtk2-v42-released.html
  https://medium.com/@deepakpotalwad12/umt-ultimatemtk2-v4-2-released-infinix-tecno-2026-support-29358d8a6476
  https://www.martview-forum.com/threads/umt-ultimatemtk2-v4-2-released-infinix-tecno-2026-support.200961/
  Primer Moli Martview/Medium tidak diulang sesi ini (vonis
  bertumpu crawl + atribusi penulis/tanggal di atas, sama
  brutal36–62 — celah §Batas).
- **[Koroborasi resmi v4.2: tetap NOL]** Query
  `site:ultimatemultitool.com UltimateMTK2 v4.2` 30 Des
  ±14:37 WIB: **No results found** (sama brutal35–62).
  **[KLAIM sekunder — bukan koroborasi.]**
- **[PRIMER, Moli 30 Des ±14:38 WIB]** TFM resmi
  tfmtool.com/downloads: rilis teratas tetap **TFM Tool Pro
  V4.3.0** (22 Des 2026) — nol MT6833 baru, nol
  P661N/X6711, nol log.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** Indeks vendor sesi ini: Pandora
  Ultra 10.5.16 (23 Des, updated 27 Des; bypass **MT6768**
  Transsion — bukan MT6833, nol log), TSM Pro V2026.12.22
  (klaim Transsion preloader auth auto-detection — nol
  log/model MT6833), ART v8.0.9.5 (Transsion MTK preloader
  without auth, model X6856/X6870/X6857/X6873/CM7 — nol
  MT6833/P661N/log sesi di hasil), AMT v1.3.6.7 gsm24h
  27 Des (klaim 13 auth server/credit — nol log Transsion
  MT6833 di hasil), Chimera (eksploit MTK MT6789/6835/6855/
  6878 — nol MT6833), gsm6/news entri ≤25 Des — semua
  pra-cutoff, nol log Transsion MT6833 patch 2024+.
  **[KLAIM — gugur sebagai bukti.]** Tawaran loader/unduhan
  pihak ketiga di hasil pencarian tidak diikuti/diunduh.
- Pandora/Chimera/AMT/TMT/TSM/TFM/UMT/Cheetah/ART: nol
  changelog/log baru sejak cutoff di hasil pencarian sesi
  ini, selain sindikasi UMT v4.2 di atas yang gugur tanpa
  koroborasi independen/resmi.

## 6. DA/auth bocor — tetap nol

- Query DA/auth Transsion MT6833 30 Des ±14:37 WIB hanya
  blog generik lama (§4) + halaman "DA Auth All-in-One"
  firmwaresfile (updated 14 hari; Tecno/Infinix/Vivo
  generik, **nol MT6833, nol hash, nol log sesi**, berkas
  tidak diunduh) — **nol Transsion DA/auth bocor baru yang
  bisa diverifikasi hash/log**. **[KLAIM generik — gugur.]**
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh; telegramindex tidak diulang sesi
  ini (izin kedaluwarsa brutal19 masih berlaku, celah
  §Batas).

## 7. Pembanding pasca-patch — tetap pra-Des

- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 30 Des
  ±14:38 WIB]** SamFrew latest build tetap `A146PXXSMEZK1`,
  released Dec 15, 2026. Query sesudah-EZK1 ±14:37 WIB: nol
  build lebih baru; indeks sekunder (samsungmagazine week
  51, updated 9 hari) berhenti di EZK1 (patch November 2026
  per ledger; crawl SamFrew sesi ini juga menampilkan EZK1
  patch Nov 5, 2026 built Nov 17, 2026).
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks sesi ini (±14:37 WIB); hasil query hanya
  Samsung/artikel patch Des generik — nol paket A79 patch
  Des. AMT/Cheetah ledger §5 tetap pra-cutoff, Oppo bukan
  Transsion. Vonis brutal20–62 berdiri.
- Jalur diff pasca-patch tetap menunggu paket Des 2026+
  vendor MT6833 mana pun yang masih didukung; belum ada
  terindeks.

## 8. OTA P661N + isi V660 + listing X6711/LI9

- **OTA:** **[PRIMER, Moli 30 Des ±14:38 WIB]** OTAChecker
  P661N-GL tetap "10 OTAs · Android 13 · Built Feb 2024 –
  Jul 2025", newest `13 250723V660 (Jul 2025) No update ·
  checked 7 days ago`, semua incremental (250514V641 →
  250723V660, 99.93 MB). Nol full OTA resmi V660 terindeks
  sesi ini.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL sesi ini: NOL hasil relevan]** Query
  nama persis gabungan `"250723V660" P661N OR "250219V833"
  X6711 OR "250805V933DevT" LI9 HalabTech` ±14:37 WIB hanya
  noise indeks — nol hasil V660, nol mirror, nol daftar isi,
  nol hash, nol scatter/preloader terpublikasi. Counter
  ledger brutal39–62 (**88 visits / 1 download**, crawl
  bertanda 4 hari, snapshot sampai 29 Des 18:07:58) **tidak
  terkonfirmasi ulang** sesi ini; primer Moli HalabTech
  tidak diulang (izin kedaluwarsa brutal19).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- **X6711 `250219V833` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des ±14:38 WIB]** gsmmafia halaman
  Infinix Note 30 5G X6711 bertanggal **December 21, 2026**,
  tautan persis `X6711-H333EHI-U-GL-250219V833` ke Drive
  publik yang sama seperti ledger. Query nama persis
  gabungan ±14:37 WIB hanya noise indeks — nol mirror/
  daftar isi/hash/scatter baru; paket tidak diunduh (di luar
  cakupan platform). Chip/isi tetap belum terkonfirmasi dari
  listing ini.
  https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/
- **LI9 `250805V933DevT` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des ±14:39 WIB]** lexzytechinc halaman
  Tecno Pova 6 Pro LI9: "*Last Updated: December 7, 2026*",
  berkas persis `Tecno Pova 6 Pro LI9
  (LI9-H335AB-V-BASE-250805V933DevT).7z` 6.8 GB, **Download
  Link dan Download Link2 keduanya `#` placeholder** — sama
  persis ledger. Query nama persis gabungan ±14:37 WIB hanya
  noise indeks. Nol berkas, nol hash, nol isi; penghalang
  akses, bukan ketiadaan.
  https://lexzytechinc.com/tecno-pova-6-pro-li9-firmware/
- Nilai V660/X6711/LI9 tidak berubah: bahan diff preloader/
  DA pasca-acuan **bila** diperoleh sah dan diverifikasi
  hash/offset/scatter; unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 30 Des 2026 ±14:39 WIB**, jendela baru sejak
brutal62 ±14:30 WIB 30 Des. Pengecualian eksplisit (1% + di
luar cakupan): (a) grup privat Telegram/WhatsApp/Facebook
dan menu vendor di balik login/kredit/akun tidak disentuh;
(b) komentar YouTube tak terindeks teks; (c) OTA/paket belum
terindeks, isi V660/X6711/LI9, log teknisi tak terpublikasi;
(d) build/state slot/misc/efuse unit brick tidak diketahui —
offset TXWIN dan cabang recovery/META hanya sekuat asumsi
itu; celah efuse tetap terbuka persis seperti ledger;
(e) primer HalabTech + sisa telegramindex tidak diulang
sejak izin kedaluwarsa brutal19 — isi dari crawl + primer
brutal18–62, masih butuh persetujuan user bila mau diulang;
(f) fork/issue GitHub tak terindeks pencarian bisa terlewat;
count `mt6833` Zenofex sesi ini = 0 primer Moli ±14:38 WIB;
(g) klaim SOCRadar "3 PoC repos" (ledger brutal31–62, muncul
lagi sesi ini tanpa nama) tidak bisa dibuka namanya — gugur
sebagai bukti, tapi bukan bukti ketiadaan mutlak; (h) klaim
UMT UltimateMTK2 v4.2: sumber asal blog TechByDeepak (27/30
Des, tanpa jam terbit/log/MT6833), sindikasi Medium penulis
sama 07:59:37 WIB dan salinan Martview tanpa log — gugur
sebagai bukti/koroborasi, tapi menu/log di balik box/dongle
UMT tidak disentuh, primer Moli Martview/Medium tidak diulang
sesi ini (bertumpu crawl, masih butuh persetujuan user bila
mau diulang), query resmi tetap no-results, dan semuanya
bukan bukti ketiadaan mutlak; (i) entri vendor terindeks
ulang sesi ini (Pandora 10.5.16 MT6768, TSM V2026.12.22, ART
v8.0.9.5, AMT v1.3.6.7 27 Des, Chimera MT6789/6835/6855/6878,
TFM V4.3.0 primer) bertanggal pra-cutoff — di luar jendela,
klaim tanpa log Transsion MT6833, menu di balik lisensi
tidak disentuh; (j) counter HalabTech sesi ini tidak
terkonfirmasi ulang (query nama persis nol hasil relevan,
primer tidak diulang) — ledger 88/1 brutal39–62 bukan bukti
isi/unduhan baru maupun ketiadaannya secara mutlak; (k)
bulletin Jan 2027 dicek via URL pola bulan (`january-2027`)
primer Moli = Not Found — bila MediaTek menerbitkan dengan
slug berbeda, cek ini bisa melewatkannya.

Pantau berikutnya hanya bila berubah: commit/issue TXWIN,
log pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama
repo selain repo sendiri (termasuk nama di balik klaim
SOCRadar), log sesi MDMFixTool/ART/Cheetah/TSM/TFM/AMT/TMT/
Pandora/UMT Transsion MT6833 patch 2024+ (termasuk
koroborasi resmi/log UMT v4.2, bukan sindikasi penulis sama),
paket Oppo A79 patch Des / Samsung sesudah EZK1, bulletin
MediaTek Jan 2027, entri mt6833 di Zenofex, daftar isi/hash
V660 atau full OTA P661N terindeks, listing X6711 V833/LI9
V933 berubah (tautan terisi/mirror/hash). Lapangan tetap:
capture Phoenix → cek LK/recovery (catat build layar
recovery bila muncul) → TXWIN donor (variabel FS/HS +
polling host).
