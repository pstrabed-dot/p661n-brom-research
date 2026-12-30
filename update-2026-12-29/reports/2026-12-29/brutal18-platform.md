# Brutal18 — sisir semua platform publik P661N/MT6833 (29 Des 2026)

Web publik saja, tanpa login/beli/pesan/grup privat/sentuh HP/flash/
unduh paket. Unit brick anonim. Cek live 29 Des 2026 ±21:05–21:20 WIB.
Acuan anti-ulang: `brutal14-platform.md` (cutoff ±19:04 WIB) +
brutal13/12/11/10/8/7-platform. Primer dibuka via Moli
(Moli, browser default) kecuali disebut crawl pencarian.
Label: **[PRIMER]** dibuka langsung, **[LOG]** log perangkat
terpublikasi, **[KLAIM]** vendor/blog tanpa log uji, **[AGREGATOR]**
indeks/CVE/forum pihak ketiga. Karangan = gugur eksplisit.

Catatan alat/izin: batch Moli kedua (Zenofex, TFM resmi,
telegramindex MDMFixTool, HalabTech V660) hasilnya keluar untuk
Zenofex+TFM, tetapi persetujuan bagian itu tidak terjawab tepat
waktu; telegramindex + HalabTech gagal fetch Moli dan **tidak
diulang** — masih butuh persetujuan terpisah bila mau diulang. Isi dua
itu dari crawl pencarian sesi ini + primer brutal9–14. Itu batas
cakupan, bukan bukti isi.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal14** (±2 jam sebelumnya). Semua permukaan "baru terindeks"
sesi ini adalah material lama di ledger (tanggal material
≤28 Des), klaim vendor tanpa log, atau agregator karangan yang
gugur sesudah dibuka/dibanding primer. Satu koreksi kelengkapan,
bukan vonis: TFM v4.3.0 (22 Des, chip MT6858/MT6899/MT6989)
terlewat di brutal14 yang mencatat TFM V4.0.0 — tetap nol MT6833
baru, nol log. Nol log BROM 0x0003 MT6833 Transsion, nol
TXWIN/EP0-overflow baru, nol PoC/patch-diff CVE-2026-68669
(cvefeed "1 PoC" = repo riset sendiri; SOCRadar "3 PoC repos"
tanpa repo/log yang bisa dibuka), nol PL-exploit MT6833
Transsion berlog, nol DA/auth bocor baru, nol dump BootROM
MT6833. Pembanding Oppo A79 / Samsung A14 tetap pra-patch-Des
2026. OTA P661N tetap nol full OTA, 10 incremental, terakhir
250723V660 "No update"; V660 scatter tetap listing tunggal
78 visits/1 download tanpa isi/hash publik. Sisa hidup ledger
tetap: TXWIN primitif + capture Phoenix + cek LK
fastboot/recovery. Probabilitas unbrick gratis tidak digeser
putaran ini.

## 1. GitHub repo/issue/code

- **[PRIMER, Moli 29 Des ±21:10 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **Fork 5,
  Star 10**, sama brutal10/12/13/14. Nol commit/issue/fork
  pengembangan terindeks, nol MT6833.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 29 Des]** `Zenofex/SoC-BootROMs`: katalog
  MediaTek tetap **48 image**; grep katalog sesi ini nol baris
  `mt6833` (yang ada mt6771/mt6789/mt6855/mt6893/mt6895 dst).
  Dump BootROM MT6833 tetap tidak ada. Ini menutup bagian grep
  yang tak tuntas di brutal14.
  https://github.com/Zenofex/SoC-BootROMs
- Query GitHub MT6833/TXWIN/BROM 29 Des: kembali ledger lama —
  topik brom 24 repo (Samsung A14 rescue Nov 2026 MT6833 Samsung,
  bukan Transsion; mtkclient V6 patched chip lain; Xiaomi
  Jz8Root Kamakiri-syarat-BROM), topik dimensity-700 2 repo.
  Nol repo/issue PoC baru sejak brutal14.
- **[Baru terindeks, bukan kasus — gugur]** 
  `SantiPT007/kernel_xiaomi_mt6833` rilis camellia 6.6 r2.1
  2026-12-29T00:08Z (07:08 WIB, sebelum cutoff brutal14):
  kernel Xiaomi Redmi Note 10 5G/POCO M3 Pro, bukan
  preloader/BROM, bukan Transsion. Nol nilai unbrick P661N.
  https://github.com/SantiPT007/kernel_xiaomi_mt6833/releases/tag/camellia-6.6-r2.1
- **[KLAIM generik — gugur]** GSM6 "MediaTek V6 BROM Patched"
  (37 hari lalu, crawl <1 jam): tabel menyebut MT6833
  "pre-V6, classic mtkclient BROM flow, verify; some revisions
  patched" — generik, bertabrakan bukti ledger config ini
  (preloader 0x2000, BROM tak masuk, DA auth). Tanpa log
  Transsion MT6833, jangan kutip sebagai jalan masuk.
  https://gsm6.com/mtk-v6-chipset-brom-patched-loader/

## 2. CVE-2026-68669 + bulletin MediaTek/vendor

- **[PRIMER, Moli 29 Des]** Bulletin MediaTek Desember 2026:
  Published 2026-12-07, **Updated 2026-12-28**; "not aware of
  any active exploitation". CVE-2026-68669 tetap di daftar
  Medium. Sama brutal10/12/13/14; bulletin Jan 2027 belum ada
  terindeks.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[AGREGATOR, konsisten]** Feedly (updated 27 Des): "no
  evidence that a public proof-of-concept exists". everycve/
  vulnerable.now/flawdb/cveledger/cve.now: public exploit none,
  EPSS ±0,37% (28 Des), record berhenti 7 Des, patch
  ALPS11059162/MSV-8112 tanpa fixed version/patch-diff.
  Nol perubahan sejak brutal14.
  https://feedly.com/cve/CVE-2026-68669
  https://everycve.com/CVE-2026-68669
- **[KARANGAN agregator — gugur]** cvefeed.io tetap "1 public
  PoC/Exploit available at Github"; crawl sesi ini membuka
  daftarnya: satu-satunya entri = repo riset P661N sendiri
  ("Entering BootROM (BROM) on the itel P55 5G (P661N,
  MT6833)…", born 20 Des, updated ±11 jam sebelum crawl,
  0 star/fork), bukan PoC exploit. Jangan kutip sebagai PoC.
  https://cvefeed.io/vuln/detail/CVE-2026-68669
- **[KARANGAN agregator — gugur]** SOCRadar "3 public PoC
  repositories reported; 0 marked weaponized" tanpa nama
  repo/log yang bisa dibuka, bertabrakan Feedly/everycve/
  vulnerable.now "none".
  https://cve.socradar.io/cve/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" MT6833 Infinix Tecno itel` 29 Des: nol log;
  hasil teratas spesifikasi/FCC/recovery chip lain (X6833B
  MT6789). Nol `vid_0e8d&pid_0003` + HwCode 0989 dari
  itel/Infinix/Tecno MT6833 di semua platform putaran ini.
- Blog BROM generik (flashguidehub SWD, flashtool.org,
  a2zflashfile OumseGsmToolPro ≤7 hari): penjelasan umum
  SLA/DAA/MDM, Direct Preloader disebut untuk MT6855/6886/
  6895/6983 — **bukan MT6833**, nol log sesi. **[KLAIM generik
  — gugur.]**
  https://a2zflashfile.com/oumsegsmtoolpro/
  https://flashguidehub.com/transsion-swd-2/

## 4. XDA / Reddit / Hovatek

- XDA query P661N/X6711 BROM/preloader 29 Des: nol thread/post
  baru kasus ini. Kembali thread lama chip lain (Nord CE 2
  MT6877 DAA 0x7024 + Carbonara DA 2022, 9 Des) — analog kelas
  DA-signer, bukan Transsion MT6833.
  https://xdaforums.com/t/how-to-reflash-from-preloader.4812101/#post-90852781
- Reddit: query MT6833 BROM/preloader Transsion 29 Des nol
  hasil relevan terindeks. Sama brutal10/12/13/14.
- Hovatek: nol thread P661N/X6711 baru. Yang terindeks: Tecno
  POVA 6 Pro LI9 MT6833 bootloop lama (638 hari; tak bisa
  masuk BROM, preloader DA-protected, saran testpoint/paid
  DA — menguatkan ledger, bukan jalan baru) + Infinix Hot 40
  Pro X6837 MT6789 SLA (18 hari, chip lain).
  https://www.hovatek.com/forum/thread-48188.html
  https://www.hovatek.com/forum/thread-50505.html

## 5. YouTube / Telegram publik / blog teknisi

- YouTube query MT6833 PL-exploit Transsion Des 2026: nol
  video berlog 0x0003/TXWIN; terindeks TSM v2026.12.22 +
  2026.12.14 lama (Transsion AUTH MT6768/MT6789, bukan
  MT6833). Deskripsi ≠ log.
- **[KLAIM lama — ledger]** Telegram publik MDMFixTool
  24 Des: "World First MT6833 Preloader Mode Added" termasuk
  X6711/P661N. Primer telegramindex gagal fetch Moli sesi ini
  dan tidak diulang (catatan izin); crawl tidak menunjukkan
  post/log baru 25–29 Des. Daftar tanpa log sesi/patch
  level/mode uji/hasil flash.
  https://telegramindex.org/view/mdmfix_tool
- **[KLAIM, crawl 29 Des]** tg.me Mubira Unlocker (±24 Des):
  daftar model MT6833 termasuk "…30 5G (X6711)" di antara
  Tecno/Infinix — daftar dukungan tanpa log sesi, tanpa
  P661N eksplisit di cuplikan, tanpa patch level. Kelas sama
  MDMFixTool: klaim, bukan bukti.
  https://tg.me/mubiraofficial/1804
- **[KLAIM lama — ledger]** ART v8.0.9.5 (27 Des): model baru
  Infinix Note 50/GT 30 + Tecno Camon 40/Pova — **bukan
  MT6833, bukan P661N/X6711**, nol log. ART v8.0.8.8 (24 Des,
  GSM6) sama kelasnya; GSM6 sendiri menulis "vendor support
  claims, not GSM6-tested results".
  https://www.techbydeepak.com/2026/12/art-v8095-download-transsion-mtk.html
  https://news.gsm6.com/2026/12/android-root-tool-art-v8-0-8-8-infinix-tecno-xiaomi-unisoc-unlock/
- Blog SEO/karangan lama (ROMDEVELOPER 2026.12.15 "Force BROM
  Preloader / Exploit Bypass V2", GSM6, CM2MT2 v3.22 generik
  5 hari): fitur disebut tanpa model MT6833 Transsion, tanpa
  log. Sudah digugurkan kelasnya, jangan kutip.
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup
  privat tidak disentuh.

## 6. Forum Cina / Rusia / SourceForge

- Query Cina (`MT6833 preloader 漏洞 BROM 传音 绕过 SLA`):
  nol writeup Cina baru; GSM6 Inggris + CSDN lama
  MTK-AuthBypass V31 chip lama (MT6572–MT6765, mensyaratkan
  BROM sudah masuk). Nol 52pojie/Bilibili TXWIN/MT6833.
  https://blog.csdn.net/weixin_32770423/article/details/166076308
- Query Rusia/4PDA: nol hasil 4PDA relevan; UMT v0.6 2023
  (PL-exploit Infinix MT6833, peringatan force-BROM/testpoint)
  + blog vendor generik. Nol log BROM/PL baru.
  https://halabtech.com/umtv2-umtpro-ultimatemtk2-v0-6/
- SourceForge query MT6833/mtkclient/preloader: nol proyek
  baru terindeks sesi ini; hasil teratas GitHub ledger lama.
  Tetap terakhir brutal7/10/12/13/14.

## 7. Vendor tool — permukaan sama, kelas sama

- **[PRIMER, Moli 29 Des — koreksi kelengkapan brutal14]**
  TFM Tool Pro **V4.3.0** di halaman resmi tfmtool.com/downloads
  (published 2026-12-22 menurut crawl; techbydeepak 23 Des,
  updated 27 Des): 19 model Dimensity baru chip
  **MT6858/MT6899/MT6989** (Tecno Pova 8, Infinix Note Edge/
  GT 50 Pro dst) — **nol MT6833 baru, nol P661N/X6711, nol
  log**. Bukan material baru sejak brutal14, hanya terlewat
  dicatat di sana (brutal14: TFM V4.0.0 8 Des).
  https://tfmtool.com/downloads
  https://www.techbydeepak.com/2026/12/tfm-multitool-pro-v430-released-added.html
- MDMFixTool (24 Des, §5), ART v8.0.9.5 (27 Des, §5),
  TSM v2026.12.27 (27 Des, Samsung Qualcomm FRP saja) /
  v2026.12.22 Transsion AUTH MT6765: klaim preloader/no-auth
  tanpa log Transsion MT6833; ledger, bukan update 29 Des.
- **[KLAIM lama]** Cheetah Tool Pro V2026.12.18.107.0
  (18 Des): "MediaTek AntiCrack bypass BROM/PRELOADER"
  Tecno/Infinix/itel + "FULL SUPPORT MT6833" OPPO/Realme/
  OnePlus — daftar tanpa log, akun/aktivasi. V2026.12.22.108.0
  (25 Des) generik. Nol changelog/log baru 29 Des.
  https://forum.gsmhosting.com/vbb/f1146/cheetah-tool-pro-v2026-12-18-107-0-new-2026-unisoc-exploit-expanded-device-support-3458850/
- Pandora Box, Chimera, UMT, AMT v1.3.6.7 (14 Des, OPPO/
  Realme/OnePlus MT6833 daftar tanpa log, termasuk Oppo A79
  CPH2553/2557 sebagai daftar dukungan, bukan paket): chip/
  brand lain atau generik, nol changelog/log baru 29 Des
  menyeberang ke Transsion MT6833.
  https://kuntool.info/blog/amt-v1-3-6-7-update-oppo-realme-oneplus-mt6877-mt6833

## 8. Pembanding pasca-patch — tetap pra-Des

- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks. Query 29 Des hanya daftar dukungan vendor
  (Cheetah 10 Des, AMT 14 Des — bukan paket) + spesifikasi.
  Vonis brutal7/8/10/12/13/14 berdiri.
- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 29 Des]** SamFrew
  latest build tetap `A146PXXSMEZK1`, rilis 15 Des 2026, patch
  **November 2026 (2026-11-05)**, 51 CSC. Nol build sesudah
  EZK1 terindeks. **[KARANGAN label — gugur]** SamsungMagazine/
  ugetfix "December security update" minggu 51 vs primer
  SamFrew patch Nov 5: EZK1 **bukan** paket patch-Des untuk
  diff CVE-2026-68669. SamMobile 25 Des hanya A146M (region
  lain) DZK2, bukan A146P pasca-EZK1.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- Jalur diff pasca-patch tetap menunggu paket Des 2026+
  vendor MT6833 mana pun yang masih didukung; belum ada
  terindeks.

## 9. OTA P661N + isi V660

- **OTA:** **[PRIMER, Moli 29 Des]** OTAChecker P661N-GL tetap
  "10 OTAs · Android 13 · Built Feb 2024 – Jul 2025", newest
  `250723V660` (Jul 2025) "No update · checked 7 days ago",
  semua incremental (terakhir V641→V660 99,93 MB). Nol full
  OTA resmi terindeks.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** listing publik tunggal tetap HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip`, 6,76 GB, listing
  2026-11-29 12:34:39, **78 visits/1 download** (crawl sesi
  ini; primer Moli gagal fetch + tidak diulang, catatan
  izin). Query nama persis: **nol mirror, nol daftar isi, nol
  hash, nol scatter/preloader terpublikasi**. RomPalace tetap
  tanpa entri P661N terindeks (832 file/423 model, crawl
  llms.txt sesi ini). Isi V660 tidak terverifikasi; paket
  scatter DA, bukan OTA, tidak diunduh sesi ini.
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Nilai V660 tidak berubah: bahan diff preloader pasca-V641
  **bila** diperoleh sah dan diverifikasi hash/offset;
  unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 29 Des 2026 ±21:20 WIB**. Pengecualian eksplisit
(1% + di luar cakupan): (a) grup privat Telegram/WhatsApp/
Facebook dan menu vendor di balik login/kredit/akun tidak
disentuh; (b) komentar YouTube tak terindeks teks; (c) OTA/
paket belum terindeks, isi V660, log teknisi tak terpublikasi;
(d) build/state slot/misc/efuse unit brick tidak diketahui —
offset TXWIN dan cabang recovery/META hanya sekuat asumsi itu;
(e) batch Moli kedua persetujuannya tidak terjawab tepat waktu
— primer telegramindex + HalabTech gagal fetch dan tidak
diulang, isi dari crawl + primer brutal9–14, masih butuh
persetujuan terpisah bila mau diulang; (f) fork/issue GitHub tak
terindeks pencarian bisa terlewat. Ketiadaan publik bukan
bukti mustahil; cukup untuk "tidak terbukti, tidak berubah".

Pantau berikutnya hanya bila berubah: commit/issue TXWIN, log
pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama repo
selain repo sendiri, log sesi MDMFixTool/ART/Cheetah/TSM/TFM
Transsion MT6833 patch 2024+, paket Oppo A79 patch Des /
Samsung sesudah EZK1, bulletin MediaTek Jan 2027, entri
mt6833 di Zenofex, daftar isi/hash V660 atau full OTA P661N
terindeks. Lapangan tetap: capture Phoenix → cek LK/recovery
(catat build layar recovery bila muncul) → TXWIN donor
(variabel FS/HS + polling host).
