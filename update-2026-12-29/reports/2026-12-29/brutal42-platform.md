# Brutal42 — sisir semua platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, anonim tanpa token, tanpa login/beli/pesan/grup
privat/sentuh HP/flash/unduh paket. Cek live 30 Des 2026
11:08:02–11:09:47 WIB. Baseline anti-daur-ulang:
`brutal41-platform.md` (cutoff ±10:40 WIB 30 Des 2026). Jendela
baru hanya ±28 menit; material bertanggal ≤10:40 WIB 30 Des =
ledger, bukan temuan baru. Primer dibuka via Moli
(`moli`,
11:08:02–11:09:44 WIB) kecuali disebut crawl pencarian
(`browser.search`, ±11:09 WIB). Label: **[PRIMER]** dibuka
langsung, **[LOG]** log perangkat terpublikasi, **[KLAIM]**
vendor/blog tanpa log uji yang bisa dibuka, **[AGREGATOR]**
indeks/CVE/forum pihak ketiga. Klaim tanpa log = gugur eksplisit.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal41** (±10:40 WIB 30 Des). Nol log BROM 0x0003 MT6833
Transsion, nol commit/issue TXWIN baru (Fork 5/Star 10/7
Commits/Issues 1 primer Moli 11:08:02 WIB), nol dump BootROM
MT6833 terindeks (count primer Moli = 0, §1), nol PoC/patch-diff
CVE-2026-68669 bernama repo selain repo riset sendiri, nol
PL-exploit MT6833 Transsion berlog, nol DA/auth bocor baru.
Klaim UMT UltimateMTK2 v4.2 tetap hanya blog TechByDeepak +
sindikasi Medium penulis sama (updated 2026-12-30T00:59:37Z =
07:59:37 WIB, sebelum cutoff brutal37) + salinan Martview —
query resmi `site:ultimatemultitool.com UltimateMTK2 v4.2`
tetap **No results found** (±11:09 WIB), nol
MT6833/P661N/X6711/itel-di-isi/log sesi. Indeks vendor sesi ini
hanya memunculkan ulang entri ledger bertanggal jauh sebelum
cutoff (news.gsm6 teratas tetap 25 Des; ART v8.0.9.0/v8.0.9.5,
TMT V3.0.1.9 post 29.12.2026, Pandora 10.5.16 27 Des, TSM
V2026.12.22, UMT v4.1) — klaim tanpa log Transsion MT6833 (§5).
Pembanding Oppo A79 / Samsung A146P tetap pra-patch-Des 2026.
OTA P661N tetap nol full OTA. Listing X6711 `250219V833` dan
LI9 `250805V933DevT` **tidak berubah** (§8). Counter HalabTech
V660 tidak terkonfirmasi ulang sesi ini: query nama persis
hanya noise indeks, nol hasil HalabTech (§8) — bukan bukti
gerakan, bukan bukti ketiadaan. Probabilitas unbrick gratis
tidak digeser putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 30 Des 11:08:02 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 Commits, Issues 1**. Nol commit/issue/fork
  pengembangan, nol MT6833. Sama persis brutal20–41.
  Query `"mtk_preloader_txwin_exploit" OR TXWIN MT6833`
  ±11:09 WIB: teratas stack.watch CVE (update 23 hari, crawl
  1 jam), vulnerable.now (update 23 hari, crawl <1 jam),
  droidwin Xiaomi Kamakiri MT6833 gold (update 149 hari,
  crawl 3 jam — crawl baru, material lama, Xiaomi bukan
  Transsion), Vulners (crawl 18 hari, TXWIN MT6989 Rothko +
  CVE-2026-68669, material lama), gsm6 V6 (update 38 hari,
  crawl <1 jam), Jz8Root Xiaomi (crawl 1 hari), TMT V3.0.1.5
  (published 2026-12-10, crawl 2 jam) — nol repo/issue baru.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 30 Des 11:08:17 + hitung ulang
  11:09:30–11:09:44 WIB]** `Zenofex/SoC-BootROMs/tree/main/mediatek`:
  halaman 270 baris, `grep -ci mt6833` = **0** (mt6853 = 1);
  nol `mt6833.bootrom.bin`. Dump BootROM MT6833 tetap tidak
  terindeks.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 30 Des 11:08:32 WIB]** Bulletin MediaTek
  Desember 2026: Published 2026-12-07, **Updated 2026-12-28**;
  "not aware of any active exploitation". Sama brutal20–41.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, Moli 30 Des 11:08:42 WIB]** vulnerable.now:
  Public exploit **"No exploit indexed"**, Exploitation
  **none**, EPSS **0.372%**, patch ALPS11059162/MSV-8112 tanpa
  fixed version. Nol perubahan dari brutal41.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, konsisten, crawl 30 Des ±11:09 WIB]** Feedly
  (updated 2026-12-29T11:05:33Z, crawl 1 hari): "no evidence
  that a public proof-of-concept exists". PatchCVE (modified
  7 Des, crawl 3 jam): "No known exploit … no GitHub PoC".
  it-sb.ch (riset 7 Des, crawl 17 hari): PoC-in-GitHub/
  Metasploit/Exploit-DB kosong. ZeroKEV (scored 25 Des, crawl
  1 hari): "Exploit code None found". cve.now/cve.tools/
  cve.blacktree.nl: nol exploit. Nol PoC bernama repo baru;
  klaim SOCRadar "3 PoC repos" ledger brutal31–41 tidak
  muncul di hasil sesi ini dan tetap tanpa nama.
  https://feedly.com/cve/CVE-2026-68669
  https://www.patchcve.com/reference/cve/CVE-2026-68669
  https://www.it-sb.ch/en/cve.php?id=CVE-2026-68669
  https://zerokev.com/cve/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `MT6833 preloader exploit Transsion BROM pid_0003
  itel P661N` 30 Des ±11:09 WIB: nol log. Teratas: DeepWiki
  BROM generik (update 417 hari, crawl 41 hari), blog BROM
  Dimensity generik ncunlock (update 28 hari, crawl 3 jam —
  crawl baru, material lama, tanpa log perangkat), KunTool
  (update 18 hari, crawl 2 jam), gsm6 V6 (update 38 hari,
  crawl <1 jam; tabel menyebut MT6833 pre-V6 generik, tanpa
  log Transsion), androidmobiles generik (update 215 hari,
  crawl 3 jam). **[KLAIM generik — gugur.]** Nol
  `vid_0e8d&pid_0003` + HwCode 0989 dari itel/Infinix/Tecno
  MT6833 di semua platform putaran ini.

## 4. XDA / Reddit / Hovatek / SourceForge / YouTube

- Query XDA/Reddit/Hovatek MT6833 preloader Transsion
  30 Des ±11:09 WIB: nol thread/post baru kasus ini; hasil
  kembali materi lama (gsm6 V6 update 38 hari, getdroidtips
  update 205 hari, Jz8Root Xiaomi crawl 1 hari, XDA
  reflash-from-preloader Oppo/OnePlus MT6877 published
  2026-12-09, GitHub topic brom crawl 2 hari berisi repo
  generik/Samsung A14 MT6833 lama). SourceForge
  `site:sourceforge.net MT6833 preloader BROM Transsion`
  ±11:09 WIB: nol proyek kasus ini (PitchBlack crawl
  19–328 hari, bootloader-mediatek-file crawl 125–243 hari).
  Sama brutal20–41.
- YouTube `site:youtube.com MT6833 BROM Transsion P661N
  preloader exploit` 30 Des ±11:09 WIB: nol video berlog
  0x0003/TXWIN terindeks; teratas kelas BROM generik (10
  hari), Unlock Tool 22 Des (MT6991/MT6835, bukan MT6833),
  Pandora 10.4.0 (18 hari, V6 MT6835), TSM 2026.12.02/11.22,
  sisanya Qualcomm/Unisoc/Xiaomi lama. Deskripsi ≠ log.

## 5. Vendor tool — sindikasi UMT v4.2 bukan koroborasi; sisanya ledger

- **[KLAIM sindikasi — gugur, crawl 30 Des ±11:09 WIB]**
  Indeks v4.2 sama persis brutal37–41, nol sumber independen
  baru: (a) TechByDeepak (updated 4 jam, crawl 3 jam,
  bertanggal 30 Des di indeks; asal material 27 Des per
  Medium), (b) Medium `@deepakpotalwad12` judul sama persis,
  "Originally published at techbydeepak.com on December 27,
  2026", **Updated 2026-12-30T00:59:37Z (07:59:37 WIB)** —
  penulis sama, sebelum cutoff brutal37, (c) Martview Forum
  thread 200961 judul/teks sama persis (termasuk "Also read:
  UMT UltimateMTK2 v4.2…" menunjuk judulnya sendiri),
  updated 4 jam, crawl 2 jam — salinan, bukan laporan uji.
  Isi terindeks: Infinix/Tecno 2026 security di Preloader
  mode, daftar model Hot/Note/Smart/Camon/Spark/Pova, temp
  root ADB, fix Realme 3; **nol MT6833, nol P661N, nol
  X6711, nol itel di isi, nol log sesi/HwCode/patch level
  perangkat uji**. Unduhan via UMT Support Access +
  box/dongle menurut teks — bukan gratis.
  https://www.techbydeepak.com/2026/12/umt-ultimatemtk2-v42-released.html
  https://medium.com/@deepakpotalwad12/umt-ultimatemtk2-v4-2-released-infinix-tecno-2026-support-29358d8a6476
  https://www.martview-forum.com/threads/umt-ultimatemtk2-v4-2-released-infinix-tecno-2026-support.200961/
  Primer Moli Martview/Medium tidak diulang sesi ini (vonis
  bertumpu crawl + atribusi penulis/tanggal di atas, sama
  brutal36–41 — celah §Batas).
- **[Koroborasi resmi v4.2: tetap NOL]** Query
  `site:ultimatemultitool.com UltimateMTK2 v4.2` 30 Des
  ±11:09 WIB: **No results found** (sama brutal35–41).
  Indeks sekunder lain tetap berhenti sebelum v4.2 / material
  lama: unlockpctools UMT v4.1 (rilis 9 Des, updated 19 Des,
  crawl 17 jam; klaim Oppo/Realme MT6833/MT6877 preloader,
  tanpa log Transsion), mobilforum v4.1 (start 9 Des, crawl
  <1 jam), riserom v3.5 (update 193 hari), tg.me
  Mubira Unlocker daftar model MT6833 termasuk LI9 (update
  6 hari, crawl 1 hari; daftar model tanpa log/sesi).
  **[KLAIM sekunder — bukan koroborasi.]**
- **[PRIMER, Moli 30 Des 11:08:45 WIB]** TFM resmi
  tfmtool.com/downloads: rilis teratas tetap **TFM Tool Pro
  V4.3.0** (December 22, 2026) — nol MT6833 baru, nol
  P661N/X6711, nol log.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** news.gsm6 bootloader-&-FRP teratas
  tetap entri **25 Des 2026** (crawl 1 jam): TSM V2026.12.22,
  Cheetah V2026.12.22.108.0, ART v8.0.8.8 (sumber 20 Des),
  Chimera SM8850/SM8845. ART v8.0.9.0 (updated 3 hari, crawl
  3 jam; Transsion Unisoc Diag + META Mode Infinix/Tecno
  MediaTek generik, tanpa model MT6833/log) dan ART v8.0.9.5
  (Medium published 2026-12-27T01:32:56Z, updated
  2026-12-28T00:00:30Z; model X6856/X6870/X6857/X6873/CM7/
  CM8/LJ8k — nol MT6833/log), TMT V3.0.1.9 (post 29.12.2026,
  crawl 2 jam; Transsion MT6768 dead-fix + Unisoc Diag +
  MT6835 — nol MT6833 di changelog terindeks, tanpa log),
  Pandora 10.5.16 (27 Des; bypass preloader **MT6768**
  Transsion, bukan MT6833), TSM V2026.12.22 (updated 25 Des,
  crawl <1 jam), AMT v1.3.6.7 (published 2026-12-14; klaim
  MT6833 Oppo A79 CPH2553/CPH2557 dkk, kredit/server, tanpa
  log Transsion). Tetap tanpa log Transsion MT6833 patch
  2024+. **[KLAIM — gugur sebagai bukti.]**
  https://news.gsm6.com/categories/bootloader--frp/
  https://www.techbydeepak.com/2026/12/android-root-tool-art-v8090-free.html
  https://medium.com/@deepakpotalwad12/art-v8-0-9-5-download-transsion-mtk-without-auth-84c04962d60b
- Pandora/Chimera/AMT/TMT/TSM/TFM/UMT/Cheetah/ART: nol
  changelog/log baru sejak cutoff di hasil pencarian sesi
  ini, selain sindikasi UMT v4.2 di atas yang gugur tanpa
  koroborasi independen/resmi.

## 6. DA/auth bocor — tetap nol

- Query DA/auth Transsion MT6833 30 Des ±11:09 WIB hanya
  blog generik lama (droid-developers SP Flash errors update
  9 hari crawl <1 jam, korben Transsion telemetry update
  7 hari — bukan DA, flashguidehub SWD generik crawl 1 hari,
  gsm6 DA mismatch update 38 hari crawl <1 jam — semua tanpa
  DA/auth/hash/log Transsion MT6833). **[KLAIM generik —
  gugur.]** Nol DA/auth Transsion MT6833 bocor baru yang bisa
  diverifikasi hash/log.
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh; telegramindex tidak diulang sesi
  ini (izin kedaluwarsa brutal19 masih berlaku, celah
  §Batas).

## 7. Pembanding pasca-patch — tetap pra-Des

- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 30 Des
  11:08:50 WIB]** SamFrew latest build tetap
  `A146PXXSMEZK1`, released Dec 15, 2026, patch
  **November 2026** (49/51 region per crawl ±11:09 WIB).
  Query sesudah-EZK1 ±11:09 WIB: nol build lebih baru;
  indeks sekunder (droid-developers update 28 Des,
  samsungmagazine week 51 crawl 1 jam, sfirmware crawl
  1 hari) semua berhenti di EZK1.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks sesi ini (±11:09 WIB); hasil hanya AMT v1.3.6.7
  ledger (14 Des), artikel patch Des generik, dan satu
  manual OTA Oppo tanpa model terkonfirmasi berisi patch
  **November 2026** (crawl 10 jam) — bukan Des, bukan bukti
  A79. Vonis brutal20–41 berdiri.
- Jalur diff pasca-patch tetap menunggu paket Des 2026+
  vendor MT6833 mana pun yang masih didukung; belum ada
  terindeks.

## 8. OTA P661N + isi V660 + listing X6711/LI9

- **OTA:** **[PRIMER, Moli 30 Des 11:08:54 WIB]** OTAChecker
  P661N-GL tetap "10 OTAs · Android 13 · Built Feb 2024 –
  Jul 2025", newest `13 250723V660 (Jul 2025) No update ·
  checked 7 days ago`, semua incremental (250514V641 →
  250723V660, 99.93 MB). Nol full OTA resmi terindeks.
  Query firmware P661N ±11:09 WIB hanya katalog lama
  (mobifirmware crawl 14 hari, Hovatek V680 lama via MEGA
  crawl <1 jam) — nol full OTA baru.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL sesi ini: NOL hasil relevan]** Query
  `"250723V660" HalabTech P661N visits downloads` ±11:09 WIB
  hanya noise indeks — nol hasil HalabTech, nol mirror, nol
  daftar isi, nol hash, nol scatter/preloader terpublikasi.
  Counter ledger brutal39–41 (**88 visits / 1 download**,
  crawl bertanda 4 hari, snapshot sampai 29 Des 18:07:58)
  **tidak terkonfirmasi ulang** sesi ini; primer Moli
  HalabTech tidak diulang (izin kedaluwarsa brutal19).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- **X6711 `250219V833` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des 11:08:56 WIB]** gsmmafia halaman
  Infinix Note 30 5G X6711 bertanggal **December 21, 2026**,
  tautan persis `X6711-H333EHI-U-GL-250219V833` ke Drive
  publik yang sama seperti ledger. Query nama persis
  ±11:09 WIB: hasil relevan hanya halaman yang sama
  (published 2026-12-21T11:30:45+00:00, crawl 3 hari) —
  nol mirror/daftar isi/hash/scatter baru; paket tidak
  diunduh (di luar cakupan platform). Chip/isi tetap belum
  terkonfirmasi dari listing ini.
  https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/
- **LI9 `250805V933DevT` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des 11:08:59 WIB]** lexzytechinc halaman
  Tecno Pova 6 Pro LI9: "*Last Updated: December 7, 2026*",
  tabel persis `LI9-H335AB-U-OP-240314V1002` 6.1 GB dan
  `Tecno Pova 6 Pro LI9 (LI9-H335AB-V-BASE-250805V933DevT).7z`
  6.8 GB, **Download Link dan Members Link keduanya `#`
  placeholder** — sama persis ledger. Query nama persis
  ±11:09 WIB: **No results found**. Nol berkas, nol hash,
  nol isi; penghalang akses, bukan ketiadaan.
  https://lexzytechinc.com/tecno-pova-6-pro-li9-firmware/
- Nilai V660/X6711/LI9 tidak berubah: bahan diff preloader/
  DA pasca-acuan **bila** diperoleh sah dan diverifikasi
  hash/offset/scatter; unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 30 Des 2026 11:09:47 WIB**, jendela baru sejak
brutal41 ±10:40 WIB 30 Des. Pengecualian eksplisit (1% + di
luar cakupan): (a) grup privat Telegram/WhatsApp/Facebook
dan menu vendor di balik login/kredit/akun tidak disentuh;
(b) komentar YouTube tak terindeks teks; (c) OTA/paket belum
terindeks, isi V660/X6711/LI9, log teknisi tak terpublikasi;
(d) build/state slot/misc/efuse unit brick tidak diketahui —
offset TXWIN dan cabang recovery/META hanya sekuat asumsi
itu; (e) primer HalabTech + sisa telegramindex tidak
diulang sejak izin kedaluwarsa brutal19 — isi dari crawl +
primer brutal18–41, masih butuh persetujuan user bila mau
diulang; (f) fork/issue GitHub tak terindeks pencarian bisa
terlewat; count `mt6833` Zenofex sesi ini = 0 primer Moli
11:09 WIB; (g) klaim SOCRadar "3 PoC repos" (ledger
brutal31–41) tidak bisa dibuka namanya dan tidak muncul di
hasil sesi ini — gugur sebagai bukti, tapi bukan bukti
ketiadaan mutlak; (h) klaim UMT UltimateMTK2 v4.2: sumber
asal blog TechByDeepak (27/30 Des, tanpa jam terbit/log/
MT6833), sindikasi Medium penulis sama 07:59:37 WIB dan
salinan Martview tanpa log — gugur sebagai bukti/koroborasi,
tapi menu/log di balik box/dongle UMT tidak disentuh, primer
Moli Martview/Medium tidak diulang sesi ini (bertumpu crawl,
masih butuh persetujuan user bila mau diulang), query resmi
tetap no-results, dan semuanya bukan bukti ketiadaan mutlak;
(i) entri ledger vendor yang terindeks ulang sesi ini
(news.gsm6 25 Des, ART v8.0.9.0/v8.0.9.5, TMT V3.0.1.9,
Pandora 10.5.16, TSM V2026.12.22, UMT v4.1, daftar model
tg.me) bertanggal 1–16 hari lalu — di luar jendela, klaim
tanpa log Transsion MT6833, menu di balik lisensi tidak
disentuh; (j) counter HalabTech sesi ini tidak terkonfirmasi
ulang (query nama persis nol hasil relevan, primer tidak
diulang) — ledger 88/1 brutal39–41 bukan bukti isi/unduhan
baru maupun ketiadaannya secara mutlak.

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
