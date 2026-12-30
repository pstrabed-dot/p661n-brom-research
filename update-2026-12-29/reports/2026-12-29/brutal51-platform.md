# Brutal51 — sisir semua platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, anonim tanpa token, tanpa login/beli/pesan/grup
privat/sentuh HP/flash/unduh paket. Cek live 30 Des 2026
±13:19–13:20 WIB. Baseline anti-daur-ulang:
`brutal50-platform.md` (cutoff ±13:17 WIB 30 Des 2026).
Material bertanggal ≤13:17 WIB 30 Des = ledger, bukan temuan
baru. Primer dibuka via Moli (`~/tools/bin/moli`, TMPDIR
`~/workspace/.tmp-moli`, ±13:19–13:20 WIB, 10 URL + ulang
Zenofex/LI9) kecuali disebut crawl pencarian (`browser.search`,
±13:19–13:20 WIB, 8 query). Label: **[PRIMER]** dibuka langsung,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** vendor/blog
tanpa log uji yang bisa dibuka, **[AGREGATOR]** indeks/CVE/
forum pihak ketiga. Klaim tanpa log = gugur eksplisit.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis
sejak brutal50** (±13:17 WIB 30 Des). Nol log BROM 0x0003
MT6833 Transsion, nol commit/issue TXWIN baru (Fork 5/Star
10/7 Commits/Issues 1 primer Moli ±13:19 WIB), nol dump
BootROM MT6833 terindeks (count primer Moli = 0, ±13:20 WIB),
nol bulletin MediaTek Jan 2027 (halaman Not Found primer
Moli), nol PoC/patch-diff CVE-2026-68669 bernama repo selain
repo riset sendiri, nol PL-exploit MT6833 Transsion berlog,
nol DA/auth bocor baru. Bulletin Desember 2026 primer Moli
sesi ini tetap persis "Published 2026-12-07 | Updated
2026-12-28" — sama ledger. Klaim UMT UltimateMTK2 v4.2 tetap
hanya blog TechByDeepak + sindikasi Medium penulis sama
(updated 2026-12-30T00:59:37Z = 07:59:37 WIB, sebelum cutoff
brutal37) + salinan Martview — query resmi
`site:ultimatemultitool.com UltimateMTK2 v4.2` tetap **No
results found**, nol MT6833/P661N/X6711/itel-di-isi/log sesi.
TFM V4.3.0 primer 22 Des tetap teratas; primer Moli
news.gsm6 sesi ini kosong (celah §Batas), indeks vendor sesi
ini hanya entri ledger pra-cutoff — klaim tanpa log
Transsion MT6833 (§5). Pembanding Oppo A79 / Samsung A146P
tetap pra-patch-Des 2026. OTA P661N tetap nol full OTA.
Listing X6711 `250219V833` dan LI9 `250805V933DevT` **tidak
berubah** (primer Moli §8). Counter HalabTech V660 tidak
terkonfirmasi ulang sesi ini: query nama persis gabungan
hanya noise indeks, nol hasil V660/X6711/LI9 relevan (§8) —
bukan bukti gerakan, bukan bukti ketiadaan. Probabilitas
unbrick gratis tidak digeser putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 30 Des ±13:19 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 Commits, Issues 1**, nol `mt6833` di hasil
  primer. Nol commit/issue/fork pengembangan, nol MT6833.
  Sama persis brutal20–50.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 30 Des ±13:20 WIB]**
  `Zenofex/SoC-BootROMs/tree/main/mediatek`:
  `grep -ci mt6833` = **0**; nol `mt6833.bootrom.bin`.
  Dump BootROM MT6833 tetap tidak terindeks.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 30 Des ±13:19 WIB]** Bulletin **Januari
  2027** (`.../january-2027`): halaman **"The page you
  requested is not available" / Not Found** — belum terbit
  per ±13:19 WIB 30 Des. Bulletin Desember 2026 primer sesi
  ini: **"Published 2026-12-07 | Updated 2026-12-28"** —
  mengonfirmasi ledger, nol perubahan.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, Moli 30 Des ±13:19 WIB]** vulnerable.now: Public
  exploit **"None found / No exploit indexed by the
  sources"**, Exploited **No reports**, patch
  ALPS11059162/MSV-8112 tanpa fixed version, EPSS 0.372%.
  Nol perubahan dari brutal50.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, konsisten, crawl 30 Des ±13:19 WIB]** Feedly
  (updated 2026-12-29T11:05:33Z): "no evidence that a public
  proof-of-concept exists". flawdb (update 23 hari, crawl
  1 jam): "Public exploit / PoC: None known", EPSS 0.37%
  per 2026-12-28. patchcve (update 22 hari): "no GitHub PoC
  or advisory". it-sb.ch (riset 7 Des, crawl 17 hari):
  PoC-in-GitHub/Metasploit/Exploit-DB kosong. ZeroKEV
  (skor 25 Des, crawl 1 hari): "Exploit code None found".
  cve.now/cve.tools (update 7 Des): nol public exploit.
  SOCRadar "PoC repos 3" ledger brutal31–50 tidak muncul di
  hasil sesi ini — tetap gugur sebagai bukti. Nol PoC
  bernama repo baru.
  https://flawdb.com/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `MT6833 BROM pid_0003 Transsion itel P661N preloader
  exploit log CVE-2026-68669 PoC` 30 Des ±13:19 WIB: nol log;
  hasil hanya agregator CVE §2. **[KLAIM generik — gugur.]**
  Nol `vid_0e8d&pid_0003` + HwCode 0989 dari
  itel/Infinix/Tecno MT6833 di semua platform putaran ini.

## 4. XDA / Reddit / Hovatek / SourceForge / YouTube

- Query XDA/Reddit/Hovatek MT6833 P661N preloader Transsion
  DA/auth 30 Des ±13:19 WIB: nol thread/post baru kasus ini,
  nol Reddit/Hovatek relevan di hasil; teratas generik lama
  (getdroidtips 205 hari crawl 8 hari, flashguidehub crawl
  1 jam, gsm6 DA mismatch 38 hari crawl 2 jam, XDA OnePlus
  MT6877 9 Des). SourceForge/YouTube query gabungan
  ±13:20 WIB: nol proyek/video kasus ini; hasil GitHub
  topics brom/mediatek generik, ROMDEVELOPER TOOL
  2026.12.15.0 blog 10 hari crawl 2 jam (klaim BROM auth
  bypass/Force BROM generik, nol MT6833 Transsion/log sesi
  di potongan terindeks — **[KLAIM — gugur]**),
  OumseGsmToolPro 8 hari, gsm6 V6 BROM 38 hari. Deskripsi
  ≠ log. Sama brutal20–50.

## 5. Vendor tool — sindikasi UMT v4.2 bukan koroborasi; sisanya ledger

- **[KLAIM sindikasi — gugur, crawl 30 Des ±13:20 WIB]**
  Indeks v4.2 sama persis brutal37–50, nol sumber independen
  baru: (a) TechByDeepak (updated 6 jam, crawl 1 jam,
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
  brutal36–50 — celah §Batas).
- **[Koroborasi resmi v4.2: tetap NOL]** Query
  `site:ultimatemultitool.com UltimateMTK2 v4.2` 30 Des
  ±13:19 WIB: **No results found** (sama brutal35–50).
  **[KLAIM sekunder — bukan koroborasi.]**
- **[PRIMER, Moli 30 Des ±13:19 WIB]** TFM resmi
  tfmtool.com/downloads: rilis teratas tetap **TFM Tool Pro
  V4.3.0**, December 22, 2026 (MT6858/MT6899/MT6989, 19
  model) — nol MT6833 baru, nol P661N/X6711, nol log.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** Primer Moli news.gsm6
  bootloader-&-FRP sesi ini mengembalikan kosong — tidak
  terkonfirmasi ulang, bukan bukti gerakan/ketiadaan
  (celah §Batas); ledger brutal50: teratas entri 25 Des
  2026. Indeks vendor sesi ini: gsm6 perbandingan
  UnlockTool/Pandora/UMT/CM2/Chimera 19 hari crawl 3 jam,
  TFM v4.3.0 blog 2 hari crawl <1 jam — semua pra-cutoff,
  nol log Transsion MT6833 patch 2024+. **[KLAIM — gugur
  sebagai bukti.]**
  https://news.gsm6.com/categories/bootloader--frp/
- Pandora/Chimera/AMT/TMT/TSM/TFM/UMT/Cheetah/ART: nol
  changelog/log baru sejak cutoff di hasil pencarian sesi
  ini, selain sindikasi UMT v4.2 di atas yang gugur tanpa
  koroborasi independen/resmi.

## 6. DA/auth bocor — tetap nol

- Query DA/auth Transsion MT6833 30 Des ±13:19 WIB hanya
  blog generik lama (§4: getdroidtips 205 hari, gsm6 DA
  mismatch 38 hari) — **nol Transsion DA/auth bocor, nol
  hash, nol log sesi**. **[KLAIM generik — gugur.]** Nol
  DA/auth Transsion MT6833 bocor baru yang bisa
  diverifikasi hash/log.
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh; telegramindex tidak diulang sesi
  ini (izin kedaluwarsa brutal19 masih berlaku, celah
  §Batas).

## 7. Pembanding pasca-patch — tetap pra-Des

- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 30 Des
  ±13:19 WIB]** SamFrew latest build tetap `A146PXXSMEZK1`,
  released Dec 15, 2026, patch November 2026 (49/51 region
  November 2026 patch). Query sesudah-EZK1 ±13:20 WIB: nol
  build lebih baru; indeks sekunder (samsungmagazine week
  51, updated 9 hari, crawl 1 jam; sammobile 16 Des)
  berhenti di EZK1.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks sesi ini (±13:20 WIB); hasil query hanya
  artikel patch Des generik + Samsung — nol paket A79 patch
  Des. AMT/Cheetah ledger §5 tetap pra-cutoff, Oppo bukan
  Transsion. Vonis brutal20–50 berdiri.
- Jalur diff pasca-patch tetap menunggu paket Des 2026+
  vendor MT6833 mana pun yang masih didukung; belum ada
  terindeks.

## 8. OTA P661N + isi V660 + listing X6711/LI9

- **OTA:** **[PRIMER, Moli 30 Des ±13:19 WIB]** OTAChecker
  P661N-GL tetap "10 OTAs · Android 13 · Built Feb 2024 –
  Jul 2025", newest `13 250723V660 (Jul 2025) No update ·
  checked 7 days ago`, semua incremental (250514V641 →
  250723V660, 99.93 MB). Nol full OTA resmi V660 terindeks
  sesi ini.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL sesi ini: NOL hasil relevan]** Query
  nama persis gabungan `"250723V660" P661N OR "250219V833"
  X6711 OR "250805V933DevT" LI9 HalabTech` ±13:20 WIB hanya
  noise indeks — nol hasil V660, nol mirror, nol daftar isi,
  nol hash, nol scatter/preloader terpublikasi. Counter
  ledger brutal39–50 (**88 visits / 1 download**, crawl
  bertanda 4 hari, snapshot sampai 29 Des 18:07:58) **tidak
  terkonfirmasi ulang** sesi ini; primer Moli HalabTech
  tidak diulang (izin kedaluwarsa brutal19).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- **X6711 `250219V833` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des ±13:19 WIB]** gsmmafia halaman
  Infinix Note 30 5G X6711 bertanggal **December 21, 2026**,
  tautan persis `X6711-H333EHI-U-GL-250219V833` ke Drive
  publik yang sama seperti ledger. Query nama persis
  gabungan ±13:20 WIB hanya noise indeks — nol mirror/
  daftar isi/hash/scatter baru; paket tidak diunduh (di luar
  cakupan platform). Chip/isi tetap belum terkonfirmasi dari
  listing ini.
  https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/
- **LI9 `250805V933DevT` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des ±13:19–13:20 WIB]** lexzytechinc
  halaman Tecno Pova 6 Pro LI9: "*Last Updated: December 7,
  2026*", berkas persis `Tecno Pova 6 Pro LI9
  (LI9-H335AB-V-BASE-250805V933DevT).7z` 6.8 GB, **Download
  Link dan Download Link2 keduanya `#` placeholder** —
  sama persis ledger. Query nama persis gabungan ±13:20 WIB
  hanya noise indeks. Nol berkas, nol hash, nol isi;
  penghalang akses, bukan ketiadaan.
  https://lexzytechinc.com/tecno-pova-6-pro-li9-firmware/
- Nilai V660/X6711/LI9 tidak berubah: bahan diff preloader/
  DA pasca-acuan **bila** diperoleh sah dan diverifikasi
  hash/offset/scatter; unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 30 Des 2026 ±13:20 WIB**, jendela baru sejak
brutal50 ±13:17 WIB 30 Des. Pengecualian eksplisit (1% + di
luar cakupan): (a) grup privat Telegram/WhatsApp/Facebook
dan menu vendor di balik login/kredit/akun tidak disentuh;
(b) komentar YouTube tak terindeks teks; (c) OTA/paket belum
terindeks, isi V660/X6711/LI9, log teknisi tak terpublikasi;
(d) build/state slot/misc/efuse unit brick tidak diketahui —
offset TXWIN dan cabang recovery/META hanya sekuat asumsi
itu; celah efuse tetap terbuka persis seperti ledger;
(e) primer HalabTech + sisa telegramindex tidak diulang
sejak izin kedaluwarsa brutal19 — isi dari crawl + primer
brutal18–50, masih butuh persetujuan user bila mau diulang;
(f) fork/issue GitHub tak terindeks pencarian bisa terlewat;
count `mt6833` Zenofex sesi ini = 0 primer Moli ±13:20 WIB;
(g) klaim SOCRadar "3 PoC repos" (ledger brutal31–50, tidak
muncul sesi ini) tidak bisa dibuka namanya — gugur sebagai
bukti, tapi bukan bukti ketiadaan mutlak; (h) klaim UMT
UltimateMTK2 v4.2: sumber asal blog TechByDeepak (27/30
Des, tanpa jam terbit/log/MT6833), sindikasi Medium penulis
sama 07:59:37 WIB dan salinan Martview tanpa log — gugur
sebagai bukti/koroborasi, tapi menu/log di balik box/dongle
UMT tidak disentuh, primer Moli Martview/Medium tidak
diulang sesi ini (bertumpu crawl, masih butuh persetujuan
user bila mau diulang), query resmi tetap no-results, dan
semuanya bukan bukti ketiadaan mutlak; (i) primer Moli
news.gsm6 sesi ini kosong dan entri vendor terindeks ulang
sesi ini (gsm6 perbandingan 19 hari, TFM v4.3.0 blog 2 hari,
TFM V4.3.0 primer 22 Des, ROMDEVELOPER 2026.12.15.0 blog
10 hari) bertanggal 2–19 hari lalu — di luar jendela, klaim
tanpa log Transsion MT6833, menu di balik lisensi tidak
disentuh; (j) counter HalabTech sesi ini tidak
terkonfirmasi ulang (query nama persis nol hasil relevan,
primer tidak diulang) — ledger 88/1 brutal39–50 bukan bukti
isi/unduhan baru maupun ketiadaannya secara mutlak;
(k) bulletin Jan 2027 dicek via URL pola bulan
(`january-2027`) primer Moli = Not Found — bila MediaTek
menerbitkan dengan slug berbeda, cek ini bisa
melewatkannya.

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
