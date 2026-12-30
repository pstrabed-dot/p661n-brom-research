# Brutal48 — sisir semua platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, anonim tanpa token, tanpa login/beli/pesan/grup
privat/sentuh HP/flash/unduh paket. Cek live 30 Des 2026
±12:50–12:53 WIB. Baseline anti-daur-ulang:
`brutal47-platform.md` (cutoff ±12:32 WIB 30 Des 2026).
Material bertanggal ≤12:32 WIB 30 Des = ledger, bukan temuan
baru. Primer dibuka via Moli (`<path-lokal>/moli`, TMPDIR
`<path-lokal>`, ±12:50–12:52 WIB, 10 URL + ulangan
grep TXWIN/Zenofex/LI9) kecuali disebut crawl pencarian
(`browser.search`, ±12:52–12:53 WIB). Label: **[PRIMER]**
dibuka langsung, **[LOG]** log perangkat terpublikasi,
**[KLAIM]** vendor/blog tanpa log uji yang bisa dibuka,
**[AGREGATOR]** indeks/CVE/forum pihak ketiga. Klaim tanpa
log = gugur eksplisit.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal47** (±12:32 WIB 30 Des). Nol log BROM 0x0003 MT6833
Transsion, nol commit/issue TXWIN baru (Fork 5/Star 10/7
Commits/Issues 1 primer Moli ±12:52 WIB), nol dump BootROM
MT6833 terindeks (count primer Moli = 0, ±12:52 WIB), nol
bulletin MediaTek Jan 2027 (halaman Not Found primer Moli),
nol PoC/patch-diff CVE-2026-68669 bernama repo selain repo
riset sendiri, nol PL-exploit MT6833 Transsion berlog, nol
DA/auth bocor baru. Bulletin Desember 2026 primer Moli sesi
ini tetap persis "Published 2026-12-07 | Updated
2026-12-28" — sama ledger. Klaim UMT UltimateMTK2 v4.2 tetap
hanya blog TechByDeepak + sindikasi Medium penulis sama
(updated 2026-12-30T00:59:37Z = 07:59:37 WIB, sebelum cutoff
brutal37) + salinan Martview — query resmi
`site:ultimatemultitool.com UltimateMTK2 v4.2` tetap **No
results found**, nol MT6833/P661N/X6711/itel-di-isi/log sesi.
Dua entri yang muncul di indeks sesi ini tapi pra-cutoff dan
tanpa log, bukan temuan baru: daftar model tg.me Mubira
(updated 6 hari, MT6833 incl. LI9 disebut, nol log sesi) dan
"MTK DA & Auth Encyclopedia" advancedsetting (updated 343
hari, klaim `MTK_Auth_Bypass_DA_2026` untuk MT6833
Xiaomi/Samsung, nol Transsion/hash/log) — **[KLAIM — gugur]**.
Indeks vendor sesi ini hanya memunculkan ulang entri ledger
pra-cutoff (news.gsm6 teratas tetap 25 Des; ART v8.0.9.5,
Pandora 10.5.16 updated 2026-12-23, TSM V2026.12.22,
Cheetah V2026.12.10.104.0, AMT v1.3.6.7 published
2026-12-14, TFM V4.3.0 22 Des primer) — klaim tanpa log
Transsion MT6833 (§5). Pembanding Oppo A79 / Samsung A146P
tetap pra-patch-Des 2026. OTA P661N tetap nol full OTA.
Listing X6711 `250219V833` dan LI9 `250805V933DevT`
**tidak berubah** (primer Moli §8). Counter HalabTech V660
tidak terkonfirmasi ulang sesi ini: query nama persis
gabungan hanya noise indeks, nol hasil V660/X6711/LI9
relevan (§8) — bukan bukti gerakan, bukan bukti ketiadaan.
Probabilitas unbrick gratis tidak digeser putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 30 Des ±12:50–12:52 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 Commits, Issues 1**. Nol commit/issue/fork
  pengembangan, nol MT6833. Sama persis brutal20–47.
  Query crawl `kasnria001 mtk_preloader_txwin_exploit
  MT6833` ±12:53 WIB nol hasil repo itu sendiri; teratas
  repo Xiaomi MT6769/MT6833 RPMB lama (crawl 1 hari,
  Kamakiri BROM syarat) + gsm6 V6 generik + Zenofex —
  bukan TXWIN, bukan Transsion.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 30 Des ±12:50–12:52 WIB]**
  `Zenofex/SoC-BootROMs/tree/main/mediatek`:
  `grep -ci mt6833` = **0**; nol `mt6833.bootrom.bin`
  (tetangga terindeks mt6853/mt6855/mt6877/mt6893/mt6895).
  Dump BootROM MT6833 tetap tidak terindeks.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 30 Des ±12:50 WIB]** Bulletin **Januari
  2027** (`.../january-2027`): halaman **"The page you
  requested is not available" / Not Found** — belum terbit
  per ±12:50 WIB 30 Des. Bulletin Desember 2026 primer sesi
  ini: **"Published 2026-12-07 | Updated 2026-12-28"** —
  mengonfirmasi ledger, nol perubahan.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, Moli 30 Des ±12:50 WIB]** vulnerable.now: Public
  exploit **"No exploit indexed by the sources"**,
  Exploitation **none**, patch ALPS11059162/MSV-8112 tanpa
  fixed version. Nol perubahan dari brutal47.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, konsisten, crawl 30 Des ±12:52 WIB]** Feedly
  (updated 2026-12-29T11:05:33Z, crawl 19 jam): "no evidence
  that a public proof-of-concept exists". flawdb (update 23
  hari, crawl 18 jam): "Public exploit / PoC: None known",
  EPSS 0.37% per 2026-12-28. patchcve (update 22 hari):
  "no GitHub PoC or advisory". it-sb.ch (riset 7 Des, crawl
  17 hari): PoC-in-GitHub/Metasploit/Exploit-DB kosong.
  stackflag/stack.watch/tenable: update 3–23 hari, nol PoC.
  Nol PoC bernama repo baru; klaim SOCRadar "3 PoC repos"
  ledger brutal31–47 tidak muncul di hasil sesi ini dan
  tetap tanpa nama.
  https://feedly.com/cve/CVE-2026-68669
  https://flawdb.com/CVE-2026-68669
  https://www.it-sb.ch/en/cve.php?id=CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `MT6833 BROM pid_0003 Transsion itel P661N preloader
  exploit log` 30 Des ±12:52 WIB: nol log. Teratas sama
  brutal47: ncunlock BROM Dimensity generik (update 28
  hari, crawl 1 jam), DeepWiki BROM generik (update 417
  hari, crawl 41 hari), KunTool (update 18 hari, crawl
  <1 jam), stack.watch CVE (update 23 hari, crawl 3 jam),
  androidmobiles generik (update 215 hari, crawl 1 jam).
  **[KLAIM generik — gugur.]** Nol `vid_0e8d&pid_0003` +
  HwCode 0989 dari itel/Infinix/Tecno MT6833 di semua
  platform putaran ini.

## 4. XDA / Reddit / Hovatek / SourceForge / YouTube

- Query XDA/Reddit/Hovatek MT6833 preloader Transsion
  30 Des ±12:52 WIB: nol thread/post baru kasus ini; hasil
  kembali materi lama/generik (XDA OnePlus MT6877 9 Des,
  gsm6 V6 update 38 hari crawl 2 jam, frpb.in generik crawl
  1 jam, ART generik crawl 2 jam). Query
  `site:reddit.com … OR site:hovatek.com MT6833 P661N`
  ±12:53 WIB: nol Reddit relevan; satu-satunya Hovatek
  thread LI9 bootloop lama (update 639 hari, crawl 2 hari,
  LI9-H335AB-U-OP-241218V1527, DA auth error tanpa log
  BROM). SourceForge `site:sourceforge.net MT6833 preloader
  BROM Transsion` ±12:53 WIB: nol proyek kasus ini
  (PitchBlack crawl 19–328 hari, bootloader-mediatek-file
  crawl 125–243 hari). Sama brutal20–47.
- YouTube `site:youtube.com MT6833 BROM Transsion P661N
  preloader exploit` 30 Des ±12:53 WIB: nol video berlog
  0x0003/TXWIN terindeks; teratas kelas BROM generik (10
  hari), Unlock Tool 22 Des (MT6991/MT6835, bukan MT6833),
  Pandora 10.4.0 (18 hari, V6 MT6835), TSM 2026.12.02/
  11.22, sisanya Qualcomm/Unisoc/Xiaomi lama. Deskripsi
  ≠ log.

## 5. Vendor tool — sindikasi UMT v4.2 bukan koroborasi; sisanya ledger

- **[KLAIM sindikasi — gugur, crawl 30 Des ±12:52 WIB]**
  Indeks v4.2 sama persis brutal37–47, nol sumber independen
  baru: (a) TechByDeepak (updated 5 jam, crawl 1 jam,
  bertanggal 30 Des di indeks; asal material 27 Des per
  Medium), (b) Medium `@<handle>` judul sama persis,
  "Originally published at techbydeepak.com on December 27,
  2026", **Updated 2026-12-30T00:59:37Z (07:59:37 WIB)** —
  penulis sama, sebelum cutoff brutal37, (c) Martview Forum
  judul/teks sama persis (termasuk "Also read: UMT
  UltimateMTK2 v4.2…" menunjuk judulnya sendiri), updated
  5 jam, crawl <1 jam — salinan, bukan laporan uji.
  Isi terindeks: Infinix/Tecno 2026 security di Preloader
  mode, daftar model Hot/Note/Smart/Camon/Spark/Pova, temp
  root ADB, fix Realme 3; **nol MT6833, nol P661N, nol
  X6711, nol itel di isi, nol log sesi/HwCode/patch level
  perangkat uji**. Unduhan via UMT Support Access +
  box/dongle menurut teks — bukan gratis.
  https://www.techbydeepak.com/2026/12/umt-ultimatemtk2-v42-released.html
  https://medium.com/@<handle>/umt-ultimatemtk2-v4-2-released-infinix-tecno-2026-support-29358d8a6476
  https://www.martview-forum.com/threads/umt-ultimatemtk2-v4-2-released-infinix-tecno-2026-support.200961/
  Primer Moli Martview/Medium tidak diulang sesi ini (vonis
  bertumpu crawl + atribusi penulis/tanggal di atas, sama
  brutal36–47 — celah §Batas).
- **[KLAIM pra-cutoff — gugur, crawl ±12:52 WIB]** tg.me
  Mubira Unlocker (updated 6 hari, crawl 1 hari): daftar
  model MT6833 Tecno/Infinix termasuk Pova 6 Pro 5G (LI9) —
  daftar dukungan tanpa log sesi/HwCode/patch perangkat
  uji, bertanggal sebelum cutoff. Bukan bukti LI9/P661N
  bisa ditulis gratis.
  https://tg.me/mubiraofficial/1804
- **[Koroborasi resmi v4.2: tetap NOL]** Query
  `site:ultimatemultitool.com UltimateMTK2 v4.2` 30 Des
  ±12:52 WIB: **No results found** (sama brutal35–47).
  **[KLAIM sekunder — bukan koroborasi.]**
- **[PRIMER, Moli 30 Des ±12:50 WIB]** TFM resmi
  tfmtool.com/downloads: rilis teratas tetap **TFM Tool Pro
  V4.3.0** (December 22, 2026, Oppo/Realme/OnePlus MTK
  Preloader Exploit/Heapbait) — nol MT6833 baru, nol
  P661N/X6711, nol log.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** news.gsm6 bootloader-&-FRP teratas
  tetap entri **25 Des 2026** (crawl 3 jam): Borneo
  Schematics 24 Des, TSM V2026.12.22, Cheetah
  V2026.12.22.108.0, ART v8.0.8.8 (sumber 20 Des), Chimera
  SM8850/SM8845 EDL. ART v8.0.9.5 (Medium updated 2 hari,
  crawl 8 jam; Transsion preloader without-auth klaim, nol
  MT6833/log), Pandora 10.5.16 (Medium updated
  2026-12-23T01:50:13Z; MT6768 bypass + Tecno KM4/KM5,
  bukan MT6833), TSM V2026.12.22 (Transsion preloader auth
  auto-detection klaim tanpa log), Cheetah
  V2026.12.10.104.0 (published 2026-12-10; Oppo/Realme/
  OnePlus MT6833 BETA, bukan Transsion), AMT v1.3.6.7
  (published 2026-12-14; Oppo/Realme/OnePlus MT6833).
  Tetap tanpa log Transsion MT6833 patch 2024+. **[KLAIM —
  gugur sebagai bukti.]**
  https://news.gsm6.com/categories/bootloader--frp/
- Pandora/Chimera/AMT/TMT/TSM/TFM/UMT/Cheetah/ART: nol
  changelog/log baru sejak cutoff di hasil pencarian sesi
  ini, selain sindikasi UMT v4.2 di atas yang gugur tanpa
  koroborasi independen/resmi.

## 6. DA/auth bocor — tetap nol

- Query DA/auth Transsion MT6833 30 Des ±12:53 WIB hanya
  blog generik lama (gsm6 DA mismatch update 38 hari crawl
  2 jam, gsm6 error 4032 update 21 hari, news.gsm6
  CVE-2026-68600 DA flaw update 22 hari, getdroidtips
  update 335 hari) + advancedsetting "MTK DA & Auth
  Encyclopedia" (update 343 hari, crawl 2 jam) yang
  mengklaim `MTK_Auth_Bypass_DA_2026` untuk MT6833
  Redmi Note 13 5G/Samsung A14 5G — **nol Transsion, nol
  hash, nol log sesi, klaim unduhan generik**. **[KLAIM
  generik — gugur.]** Nol DA/auth Transsion MT6833 bocor
  baru yang bisa diverifikasi hash/log.
  https://www.advancedsetting.com/2026/01/mtk-da-auth-all-models-download-2026.html
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh; telegramindex tidak diulang sesi
  ini (izin kedaluwarsa brutal19 masih berlaku, celah
  §Batas).

## 7. Pembanding pasca-patch — tetap pra-Des

- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 30 Des
  ±12:50 WIB]** SamFrew latest build tetap `A146PXXSMEZK1`,
  released Dec 15, 2026, patch November 2026 (Nov 5).
  Query sesudah-EZK1 ±12:53 WIB: nol build lebih baru;
  indeks sekunder (droid-developers update 28 Des, patch
  2026-11-05; samsungmagazine week 51 crawl <1 jam)
  berhenti di EZK1.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks sesi ini (±12:53 WIB); hasil query hanya AMT
  v1.3.6.7 ledger (published 2026-12-14, A79 di daftar Oppo
  MT6833), Cheetah V2026.12.10.104.0 (published
  2026-12-10) + artikel patch Des generik — nol paket A79
  patch Des. AMT/Cheetah ledger §5 tetap pra-cutoff, Oppo
  bukan Transsion. Vonis brutal20–47 berdiri.
- Jalur diff pasca-patch tetap menunggu paket Des 2026+
  vendor MT6833 mana pun yang masih didukung; belum ada
  terindeks.

## 8. OTA P661N + isi V660 + listing X6711/LI9

- **OTA:** **[PRIMER, Moli 30 Des ±12:50 WIB]** OTAChecker
  P661N-GL tetap "10 OTAs · Android 13 · Built Feb 2024 –
  Jul 2025", newest `13 250723V660 (Jul 2025) No update ·
  checked 7 days ago`, semua incremental (250514V641 →
  250723V660, 99.93 MB). Query full OTA ±12:53 WIB hanya
  katalog firmware lama/generik + Hovatek V680 lama di
  MEGA — nol full OTA resmi V660 terindeks.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL sesi ini: NOL hasil relevan]** Query
  nama persis gabungan `"250723V660" HalabTech P661N OR
  "250219V833" X6711 OR "250805V933DevT" LI9` ±12:53 WIB
  hanya noise indeks — nol hasil V660, nol mirror, nol
  daftar isi, nol hash, nol scatter/preloader terpublikasi.
  Counter ledger brutal39–47 (**88 visits / 1 download**,
  crawl bertanda 4 hari, snapshot sampai 29 Des 18:07:58)
  **tidak terkonfirmasi ulang** sesi ini; primer Moli
  HalabTech tidak diulang (izin kedaluwarsa brutal19).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- **X6711 `250219V833` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des ±12:50 WIB]** gsmmafia halaman
  Infinix Note 30 5G X6711 bertanggal **December 21, 2026**,
  tautan persis `X6711-H333EHI-U-GL-250219V833` ke Drive
  publik yang sama seperti ledger. Query nama persis
  gabungan ±12:53 WIB hanya noise indeks — nol mirror/
  daftar isi/hash/scatter baru; paket tidak diunduh (di luar
  cakupan platform). Chip/isi tetap belum terkonfirmasi dari
  listing ini.
  https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/
- **LI9 `250805V933DevT` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des ±12:50–12:52 WIB]** lexzytechinc
  halaman Tecno Pova 6 Pro LI9: "*Last Updated: December 7,
  2026*", berkas persis `Tecno Pova 6 Pro LI9
  (LI9-H335AB-V-BASE-250805V933DevT).7z` 6.8 GB, **Download
  Link dan Download Link2 keduanya `#` placeholder**
  (baris 179) — sama persis ledger. Query nama persis
  gabungan ±12:53 WIB hanya noise indeks. Nol berkas, nol
  hash, nol isi; penghalang akses, bukan ketiadaan.
  https://lexzytechinc.com/tecno-pova-6-pro-li9-firmware/
- Nilai V660/X6711/LI9 tidak berubah: bahan diff preloader/
  DA pasca-acuan **bila** diperoleh sah dan diverifikasi
  hash/offset/scatter; unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 30 Des 2026 ±12:53 WIB**, jendela baru sejak
brutal47 ±12:32 WIB 30 Des. Pengecualian eksplisit (1% + di
luar cakupan): (a) grup privat Telegram/WhatsApp/Facebook
dan menu vendor di balik login/kredit/akun tidak disentuh;
(b) komentar YouTube tak terindeks teks; (c) OTA/paket belum
terindeks, isi V660/X6711/LI9, log teknisi tak terpublikasi;
(d) build/state slot/misc/efuse unit brick tidak diketahui —
offset TXWIN dan cabang recovery/META hanya sekuat asumsi
itu; (e) primer HalabTech + sisa telegramindex tidak
diulang sejak izin kedaluwarsa brutal19 — isi dari crawl +
primer brutal18–47, masih butuh persetujuan user bila mau
diulang; (f) fork/issue GitHub tak terindeks pencarian bisa
terlewat; count `mt6833` Zenofex sesi ini = 0 primer Moli
±12:52 WIB; (g) klaim SOCRadar "3 PoC repos" (ledger
brutal31–47) tidak bisa dibuka namanya dan tidak muncul di
hasil sesi ini — gugur sebagai bukti, tapi bukan bukti
ketiadaan mutlak; (h) klaim UMT UltimateMTK2 v4.2: sumber
asal blog TechByDeepak (27/30 Des, tanpa jam terbit/log/
MT6833), sindikasi Medium penulis sama 07:59:37 WIB dan
salinan Martview tanpa log — gugur sebagai
bukti/koroborasi, tapi menu/log di balik box/dongle UMT
tidak disentuh, primer Moli Martview/Medium tidak diulang
sesi ini (bertumpu crawl, masih butuh persetujuan user bila
mau diulang), query resmi tetap no-results, dan semuanya
bukan bukti ketiadaan mutlak; (i) entri ledger vendor yang
terindeks ulang sesi ini (news.gsm6 25 Des, ART v8.0.9.5,
Pandora 10.5.16, TSM V2026.12.22, Cheetah
V2026.12.10.104.0, AMT v1.3.6.7, daftar tg.me Mubira 6
hari, advancedsetting DA 343 hari) bertanggal 2–343 hari
lalu — di luar jendela, klaim tanpa log Transsion MT6833,
menu di balik lisensi tidak disentuh; (j) counter HalabTech
sesi ini tidak terkonfirmasi ulang (query nama persis nol
hasil relevan, primer tidak diulang) — ledger 88/1
brutal39–47 bukan bukti isi/unduhan baru maupun
ketiadaannya secara mutlak; (k) bulletin Jan 2027 dicek via
URL pola bulan (`january-2027`) primer Moli = Not Found —
bila MediaTek menerbitkan dengan slug berbeda, cek ini bisa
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
