# Brutal41 — sisir semua platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, anonim tanpa token, tanpa login/beli/pesan/grup
privat/sentuh HP/flash/unduh paket. Cek live 30 Des 2026
±10:39–10:40:42 WIB. Baseline anti-daur-ulang:
`brutal40-platform.md` (cutoff ±10:14 WIB 30 Des 2026). Jendela
baru hanya ±25 menit; material bertanggal ≤10:14 WIB 30 Des =
ledger, bukan temuan baru. Primer dibuka via Moli
(`moli`,
10:39:44–10:40:42 WIB) kecuali disebut crawl pencarian.
Label: **[PRIMER]** dibuka langsung, **[LOG]** log perangkat
terpublikasi, **[KLAIM]** vendor/blog tanpa log uji yang bisa
dibuka, **[AGREGATOR]** indeks/CVE/forum pihak ketiga. Klaim
tanpa log = gugur eksplisit.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal40** (±10:14 WIB 30 Des). Nol gerakan indeks pun di
jendela ini: crawl HalabTech V660 tetap **88 visits /
1 download** (sama brutal39–40; crawl bertanda 4 hari,
recent-files snapshot sampai 29 Des 18:07:58 — nol visit/
download/isi/hash baru, §8). Klaim UMT UltimateMTK2 v4.2 tetap
hanya blog TechByDeepak + sindikasi Medium penulis sama
(updated 2026-12-30T00:59:37Z = 07:59:37 WIB, sebelum cutoff
brutal37) + salinan Martview — query resmi
`site:ultimatemultitool.com UltimateMTK2 v4.2` tetap **no
results** (±10:39 WIB), nol MT6833/P661N/X6711/itel-di-isi/log
sesi. Indeks vendor sesi ini hanya memunculkan ulang entri
ledger bertanggal jauh sebelum cutoff (ART v8.0.9.0, TSM
V2026.12.22, Cheetah V2026.12.10.104.0, Pandora 10.5.16,
UMT v4.1) — klaim tanpa model MT6833 Transsion/log (§5),
bukan temuan jendela ini. Sisanya material lama di ledger,
klaim vendor/blog tanpa log, atau agregator konsisten
"no PoC". Nol log BROM 0x0003 MT6833 Transsion, nol
commit/issue TXWIN baru, nol dump BootROM MT6833 terindeks
(count primer Moli sesi ini = 0, §1), nol PoC/patch-diff
CVE-2026-68669 bernama repo selain repo riset sendiri, nol
PL-exploit MT6833 Transsion berlog, nol DA/auth bocor baru.
Pembanding Oppo A79 / Samsung A146P tetap pra-patch-Des 2026.
OTA P661N tetap nol full OTA. Listing X6711 `250219V833` dan
LI9 `250805V933DevT` **tidak berubah** (§8). Probabilitas
unbrick gratis tidak digeser putaran ini.

## 1. GitHub TXWIN + Zenofex BootROM

- **[PRIMER, Moli 30 Des 10:39:44 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10, 7 Commits, Issues 1**. Nol commit/issue/fork
  pengembangan, nol MT6833. Sama persis brutal20–40.
  Query `"mtk_preloader_txwin_exploit" OR TXWIN MT6833`
  ±10:39 WIB: teratas stack.watch/vulnerable.now CVE (update
  23 hari, crawl <1–4 jam), droidwin Xiaomi Kamakiri MT6833
  gold (update 149 hari, crawl 2 jam — crawl baru, material
  lama, Xiaomi bukan Transsion), Vulners (crawl 18 hari,
  TXWIN MT6989 Rothko + CVE-2026-68669, material lama),
  gsm6 V6 (update 38 hari, crawl <1 jam), Jz8Root Xiaomi
  (crawl 1 hari), TMT V3.0.1.5 (10 Des, crawl 2 jam) — nol
  repo/issue baru.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 30 Des 10:39:58 WIB]**
  `Zenofex/SoC-BootROMs/tree/main/mediatek`: halaman terbuka
  270 baris, `grep -ci mt6833` = **0** (mt6853 = 1); nol
  `mt6833.bootrom.bin`. Dump BootROM MT6833 tetap tidak
  terindeks.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, Moli 30 Des 10:40:11 WIB]** Bulletin MediaTek
  Desember 2026: Published 2026-12-07, **Updated 2026-12-28**;
  "not aware of any active exploitation". Sama brutal20–40.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, Moli 30 Des 10:40:21 WIB]** vulnerable.now:
  Public exploit **"No exploit indexed"**, Exploitation
  **none**, EPSS **0.372%**, patch ALPS11059162/MSV-8112 tanpa
  fixed version. Nol perubahan dari brutal40.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, konsisten, crawl 30 Des ±10:39 WIB]** Feedly
  (updated 2026-12-29T11:05:33Z, crawl 1 hari): "no evidence
  that a public proof-of-concept exists". PatchCVE (modified
  7 Des, crawl 1 hari): "No known exploit … no GitHub PoC".
  it-sb.ch (riset 7 Des, crawl 17 hari): PoC-in-GitHub/
  Metasploit/Exploit-DB kosong. cve.now/cve.radio/vuln.today:
  nol exploit. SOCRadar tetap klaim "3 PoC repos" tanpa nama
  (crawl 1 hari, ledger brutal31–40). Nol PoC bernama repo
  baru.
  https://feedly.com/cve/CVE-2026-68669
  https://www.patchcve.com/reference/cve/CVE-2026-68669
  https://www.it-sb.ch/en/cve.php?id=CVE-2026-68669
  https://cve.socradar.io/cve/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `MT6833 preloader exploit Transsion BROM pid_0003
  itel P661N` 30 Des ±10:39 WIB: nol log. Teratas: DeepWiki
  BROM generik (update 417 hari, crawl 41 hari), blog BROM
  Dimensity generik ncunlock (update 28 hari, crawl 3 jam —
  crawl baru, material lama, tanpa log perangkat), KunTool
  (update 18 hari, crawl 2 jam), gsm6 V6 (update 38 hari,
  crawl <1 jam; tabel menyebut MT6833 pre-V6 generik, tanpa
  log Transsion), androidmobiles generik (update 215 hari,
  crawl 2 jam). **[KLAIM generik — gugur.]** Nol
  `vid_0e8d&pid_0003` + HwCode 0989 dari itel/Infinix/Tecno
  MT6833 di semua platform putaran ini.

## 4. XDA / Reddit / Hovatek / SourceForge / YouTube

- Query XDA/Reddit/Hovatek MT6833 preloader Transsion
  30 Des ±10:39 WIB: nol thread/post baru kasus ini; hasil
  kembali materi lama (gsm6 V6 update 38 hari, getdroidtips
  update 205 hari, Jz8Root Xiaomi crawl 1 hari, XDA
  reflash-from-preloader Oppo/OnePlus MT6877 9 Des, GitHub
  topic brom crawl 2 hari berisi repo generik/Samsung A14
  MT6833 lama). SourceForge `site:sourceforge.net MT6833
  preloader BROM Transsion` ±10:39 WIB: nol proyek kasus
  ini (PitchBlack, bootloader-mediatek-file crawl 125–243
  hari). Sama brutal20–40.
- YouTube `site:youtube.com MT6833 BROM Transsion P661N
  preloader exploit` 30 Des ±10:39 WIB: nol video berlog
  0x0003/TXWIN terindeks; teratas kelas BROM generik (10
  hari), Unlock Tool 22 Des (MT6991/MT6835, bukan MT6833),
  Pandora 10.4.0 (18 hari, V6 MT6835), TSM 2026.12.02/11.22,
  sisanya Qualcomm/Unisoc/Xiaomi lama. Deskripsi ≠ log.

## 5. Vendor tool — sindikasi UMT v4.2 bukan koroborasi; sisanya ledger

- **[KLAIM sindikasi — gugur, crawl 30 Des ±10:39 WIB]**
  Indeks v4.2 sama persis brutal37–40, nol sumber independen
  baru: (a) TechByDeepak (updated 3 jam, crawl 3 jam,
  bertanggal 30 Des di indeks; asal material 27 Des per
  Medium), (b) Medium `@deepakpotalwad12` judul sama persis,
  "Originally published at techbydeepak.com on December 27,
  2026", **Updated 2026-12-30T00:59:37Z (07:59:37 WIB)** —
  penulis sama, sebelum cutoff brutal37, (c) Martview Forum
  thread 200961 judul/teks sama persis (termasuk "Also read:
  UMT UltimateMTK2 v4.2…" menunjuk judulnya sendiri),
  updated 3 jam, crawl 2 jam — salinan, bukan laporan uji.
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
  brutal36–40 — celah §Batas).
- **[Koroborasi resmi v4.2: tetap NOL]** Query
  `site:ultimatemultitool.com UltimateMTK2 v4.2` 30 Des
  ±10:39 WIB: **no results** (sama brutal35–40). Indeks
  sekunder lain tetap berhenti sebelum v4.2 / material lama:
  unlockpctools UMT v4.1 (rilis 9 Des, updated 19 Des, crawl
  3 jam; klaim Oppo/Realme MT6833/MT6877 preloader, tanpa log
  Transsion), riserom v3.5 (update 193 hari).
  **[KLAIM sekunder — bukan koroborasi.]**
- **[PRIMER, Moli 30 Des 10:40:24 WIB]** TFM resmi
  tfmtool.com/downloads: rilis teratas tetap **TFM Tool Pro
  V4.3.0** (December 22, 2026) — nol MT6833 baru, nol
  P661N/X6711, nol log.
  https://tfmtool.com/downloads
- **[KLAIM lama — ledger]** TSM V2026.12.22 (22–25 Des),
  Pandora 10.5.16 (updated 2026-12-23T01:50:13Z, bypass
  preloader **MT6768** Transsion, bukan MT6833), Cheetah
  V2026.12.10.104.0 (published 2026-12-10T18:13:52Z, MT6833
  BETA Oppo A79 CPH2553/2557, tanpa log Transsion), Cheetah
  V2026.12.18.107.0 (published 20 Des 06:29 UTC; klaim
  AntiCrack BROM/preloader + "FULL SUPPORT MT6833/MT6877"
  Oppo/Realme/OnePlus, tanpa log, bukan Transsion) dan
  V2026.12.22.108.0 (disebut news.gsm6, Samsung/Xiaomi/
  Transsion/Vivo generik, tanpa log MT6833), TMT V3.0.1.9
  (22 Des; Transsion MT6768 dead-fix + Unisoc Diag, chipset
  MT6789/MT6835/MT6989 — nol MT6833 di changelog terindeks,
  tanpa log), TMT V3.0.1.5 (10 Des, MT6833 Oppo/Realme,
  lisensi berbayar, tanpa log Transsion), ART v8.0.8.8 (Des;
  klaim Infinix/Tecno no-auth generik via news.gsm6, tanpa
  model MT6833/log), ART v8.0.9.0 (updated 3 hari lalu,
  crawl 2 jam; klaim Transsion Unisoc Diag + META Mode
  Infinix/Tecno MediaTek generik via TechByDeepak, tanpa
  model MT6833/log) dan ART v8.0.9.5 (ledger brutal40; klaim
  Infinix/Tecno MediaTek Preloader Mode Without Auth via
  Medium + TechByDeepak penulis sama, model terindeks
  X6856/X6870/X6857/X6873/CM7/CM8/LJ8k — nol MT6833/log),
  AMT v1.3.6.7 (ledger 14–27 Des, klaim MT6833
  Oppo/Realme/OnePlus, kredit/server, tanpa log Transsion).
  Tetap tanpa log Transsion MT6833 patch 2024+.
  **[KLAIM — gugur sebagai bukti.]**
  https://www.techbydeepak.com/2026/12/android-root-tool-art-v8090-free.html
  https://medium.com/@deepakpotalwad12/pandora-tool-ultra-10-5-16-new-tecno-models-added-2363d1b9f650
  https://cheetah-tool.com/updates/10/377
- Pandora/Chimera/AMT/TMT/TSM/TFM/UMT/Cheetah/ART: nol
  changelog/log baru sejak cutoff di hasil pencarian sesi
  ini (news.gsm6 bootloader-&-FRP teratas tetap entri
  25 Des, crawl 1 jam), selain sindikasi UMT v4.2 di atas
  yang gugur tanpa koroborasi independen/resmi.

## 6. DA/auth bocor — tetap nol

- Query DA/auth Transsion MT6833 30 Des ±10:39 WIB hanya
  blog generik lama (gsm6 DA mismatch update 38 hari crawl
  <1 jam, advancedsetting DA/auth encyclopedia update 343
  hari crawl 4 jam — Xiaomi/Samsung/Oppo/Vivo generik, gsm6
  error 4032 update 21 hari crawl 2 jam, news.gsm6
  CVE-2026-68600 DA update 22 hari crawl 2 jam, getdroidtips
  update 335 hari — semua tanpa DA/auth/hash/log Transsion
  MT6833). **[KLAIM generik — gugur.]** Nol DA/auth
  Transsion MT6833 bocor baru yang bisa diverifikasi
  hash/log.
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh; telegramindex tidak diulang sesi
  ini (izin kedaluwarsa brutal19 masih berlaku, celah
  §Batas).

## 7. Pembanding pasca-patch — tetap pra-Des

- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 30 Des
  10:40:28 WIB]** SamFrew latest build tetap
  `A146PXXSMEZK1`, released Dec 15, 2026, patch
  **November 2026** (49/51 region). Query sesudah-EZK1
  ±10:39 WIB: nol build lebih baru; indeks sekunder
  (droid-developers update 28 Des, samsungmagazine week 51
  crawl 1 jam, SamMobile 16 Des, SamFrew crawl 1 hari)
  semua berhenti di EZK1.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks sesi ini (±10:39 WIB); hasil hanya artikel
  patch Des generik dan Cheetah V2026.12.10.104.0 ledger.
  Vonis brutal20–40 berdiri.
- Jalur diff pasca-patch tetap menunggu paket Des 2026+
  vendor MT6833 mana pun yang masih didukung; belum ada
  terindeks.

## 8. OTA P661N + isi V660 + listing X6711/LI9

- **OTA:** **[PRIMER, Moli 30 Des 10:40:31 WIB]** OTAChecker
  P661N-GL tetap "10 OTAs · Android 13 · Built Feb 2024 –
  Jul 2025", newest `13 250723V660 (Jul 2025) No update ·
  checked 7 days ago`, semua incremental (250514V641 →
  250723V660, 99.93 MB). Nol full OTA resmi terindeks.
  Query firmware P661N ±10:39 WIB hanya katalog lama
  (mobifirmware crawl 14 hari, Hovatek V680 lama) — nol
  full OTA baru.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** **[CRAWL, bukan primer]** listing HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip` 6.76 GB, listing
  2026-11-29 12:34:39, **88 visits / 1 download** (sama
  brutal39–40 — nol gerakan counter sesi ini; crawl
  bertanda 4 hari, recent-files snapshot sampai 29 Des
  18:07:58). Query nama persis ±10:39 WIB: nol mirror, nol
  daftar isi, nol hash, nol scatter/preloader terpublikasi.
  Primer Moli HalabTech tidak diulang (izin kedaluwarsa
  brutal19).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- **X6711 `250219V833` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des 10:40:32 WIB]** gsmmafia halaman
  Infinix Note 30 5G X6711 bertanggal **December 21, 2026**,
  tautan persis `X6711-H333EHI-U-GL-250219V833` ke Drive
  publik yang sama seperti ledger. Query nama persis
  ±10:39 WIB nol hasil relevan (noise indeks) — nol
  mirror/daftar isi/hash/scatter baru; paket tidak diunduh
  (di luar cakupan platform). Chip/isi tetap belum
  terkonfirmasi dari listing ini.
  https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/
- **LI9 `250805V933DevT` — listing tidak berubah.**
  **[PRIMER, Moli 30 Des 10:40:36 WIB]** lexzytechinc halaman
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
terindeks per 30 Des 2026 ±10:40 WIB**, jendela baru sejak
brutal40 ±10:14 WIB 30 Des. Pengecualian eksplisit (1% + di
luar cakupan): (a) grup privat Telegram/WhatsApp/Facebook
dan menu vendor di balik login/kredit/akun tidak disentuh;
(b) komentar YouTube tak terindeks teks; (c) OTA/paket belum
terindeks, isi V660/X6711/LI9, log teknisi tak terpublikasi;
(d) build/state slot/misc/efuse unit brick tidak diketahui —
offset TXWIN dan cabang recovery/META hanya sekuat asumsi
itu; (e) primer HalabTech + sisa telegramindex tidak
diulang sejak izin kedaluwarsa brutal19 — isi dari crawl +
primer brutal18–40, masih butuh persetujuan user bila mau
diulang; (f) fork/issue GitHub tak terindeks pencarian bisa
terlewat; count `mt6833` Zenofex sesi ini = 0 primer Moli
10:39 WIB; (g) klaim SOCRadar "3 PoC repos" (ledger
brutal31–40) tidak bisa dibuka namanya — gugur sebagai
bukti, tapi bukan bukti ketiadaan mutlak; (h) klaim UMT
UltimateMTK2 v4.2: sumber asal blog TechByDeepak (27/30 Des,
tanpa jam terbit/log/MT6833), sindikasi Medium penulis sama
07:59:37 WIB dan salinan Martview tanpa log — gugur sebagai
bukti/koroborasi, tapi menu/log di balik box/dongle UMT
tidak disentuh, primer Moli Martview/Medium tidak diulang
sesi ini (bertumpu crawl, masih butuh persetujuan user bila
mau diulang), query resmi tetap no-results, dan semuanya
bukan bukti ketiadaan mutlak; (i) entri ledger vendor yang
terindeks ulang sesi ini (ART v8.0.9.0, TSM V2026.12.22,
Cheetah V2026.12.10.104.0, Pandora 10.5.16, UMT v4.1)
bertanggal 3–20 hari lalu — di luar jendela, klaim tanpa log
Transsion MT6833, menu di balik lisensi tidak disentuh;
(j) counter HalabTech tetap 88/1 sesi ini, crawl bertanda
4 hari — bukan bukti isi/unduhan baru maupun ketiadaannya
secara mutlak.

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
