# Brutal14 — sisir semua platform publik P661N/MT6833 (29 Des 2026)

Web publik saja, tanpa login/beli/pesan/grup privat/sentuh HP/flash/
unduh paket. Unit brick anonim. Cek live 29 Des 2026 mulai ±19:04 WIB.
Acuan anti-ulang: `brutal13-platform.md` (cutoff ±18:32 WIB) +
brutal12/11/10/8/7-platform. Primer dibuka via Moli
(Moli, default) kecuali disebut crawl pencarian.
Label: **[PRIMER]** dibuka langsung, **[LOG]** log perangkat
terpublikasi, **[KLAIM]** vendor/blog tanpa log uji, **[AGREGATOR]**
indeks/CVE/forum pihak ketiga. Karangan = gugur eksplisit.

Catatan alat/izin: batch fetch Moli sesi ini (TXWIN, Zenofex,
bulletin MediaTek, cvefeed, SamFrew, OTAChecker) keluar hasilnya,
tetapi persetujuan untuk bagian itu tidak terjawab tepat waktu
sehingga bagian yang tidak tuntas (grep penuh katalog Zenofex +
tab Public Exploits cvefeed + primer HalabTech/OPPO/tg.me) tidak
dilakukan penuh dan tidak diulang. Isi bagian itu dari crawl
pencarian sesi ini + primer brutal9–13. Itu batas cakupan, bukan
bukti isi, dan masih butuh persetujuan user bila mau diulang.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal13** (±32 menit sebelumnya). Semua permukaan "baru
terindeks" sesi ini adalah material lama di ledger (tanggal
material ≤28 Des), klaim vendor tanpa log, atau agregator karangan
yang gugur sesudah dibuka/dibanding primer. Nol log BROM 0x0003
MT6833 Transsion, nol TXWIN/EP0-overflow baru, nol PoC/patch-diff
CVE-2026-68669 (cvefeed "1 PoC" = repo riset sendiri; SOCRadar
"3 PoC repos" tanpa repo/log yang bisa dibuka; Vulners TXWIN =
MT6989 chip lain), nol PL-exploit MT6833 Transsion berlog, nol
DA/auth bocor baru, nol dump BootROM MT6833. Pembanding Oppo A79 /
Samsung A14 tetap pra-patch-Des 2026. OTA P661N tetap nol full OTA,
10 incremental, terakhir 250723V660 "No update"; V660 scatter tetap
listing tunggal tanpa isi/hash publik. Sisa hidup ledger tetap:
TXWIN primitif + capture Phoenix + cek LK fastboot/recovery.
Probabilitas unbrick gratis tidak digeser putaran ini.

## 1. GitHub repo/issue/code

- **[PRIMER, Moli 29 Des ±19:04 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap **7 commit,
  5 fork, 10 star**, root hanya `DogdBypassDAA-rodin(1).zip` +
  README + LICENSE; README overflow pre-handshake
  `service_interrupts()` / buffer 0x400 sama persis brutal10/12/13.
  Nol commit/issue/fork pengembangan, nol MT6833.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER sebagian, Moli 29 Des + crawl]** `Zenofex/SoC-BootROMs`:
  katalog MediaTek tetap **48 image** (crawl sesi ini); grep penuh
  `mt6833` tidak tuntas sesi ini (catatan izin di atas), primer
  brutal13 = 0 hasil. Dump BootROM MT6833 tetap tidak ada.
  https://github.com/Zenofex/SoC-BootROMs
- Query GitHub MT6833/TXWIN/BROM 29 Des: kembali ledger lama —
  Samsung A14 rescue `triath/samsung-mtk-brom-rescue` (dibuat
  8 Nov 2026, SM-A146U MT6833 Samsung, bukan Transsion),
  `bkerler/mtkclient` (V6 patched, chip lain), topik mediatek
  generik. Nol repo/issue PoC baru sejak brutal13.
- **[AGREGATOR karangan — gugur]** Vulners "TXWIN Preloader Exploit
  for MediaTek MT6989 Rothko, Working exploit (PoC) 98.2%" dikaitkan
  CVE-2026-68669 — chip lain (MT6989), skor agregator tanpa repo/log
  MT6833 yang bisa dibuka. Sama brutal12/13.
  https://vulners.com/search/tags/Preloader
- Sploitus "MediaTek DA Exploit" 17 Des = MT6789 DA1 heap, chip
  lain, sudah kelas ledger Carbonara/HeapBait gugur untuk config
  ini. Bukan material MT6833 Transsion.

## 2. CVE-2026-68669 + bulletin MediaTek/vendor

- **[PRIMER, Moli 29 Des]** Bulletin MediaTek Desember 2026:
  Published 2026-12-07, **Updated 2026-12-28**; "not aware of any
  active exploitation". Sama brutal10/12/13. Query bulletin
  Januari 2027 hanya mengembalikan bulletin Des + agregatornya;
  bulletin Jan 2027 belum ada.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[AGREGATOR, konsisten]** Feedly (updated 27 Des): "no evidence
  that a public proof-of-concept exists". everycve/vulnerable.now/
  stack.watch/cveledger/cve.now: public exploit none, EPSS ±0,37%
  (28 Des), record berhenti 7 Des, patch ALPS11059162/MSV-8112
  tanpa fixed version/patch-diff. Nol perubahan sejak brutal13.
  https://feedly.com/cve/CVE-2026-68669
  https://everycve.com/CVE-2026-68669
- **[KARANGAN agregator — gugur]** cvefeed.io tetap mengklaim
  "1 public PoC/Exploit available at Github"; crawl sesi ini
  menunjukkan tab-nya menunjuk repo riset P661N sendiri
  (deskripsi "Entering BootROM (BROM) on the itel P55 5G (P661N,
  MT6833)…", updated ±11 jam sebelum crawl), bukan PoC exploit.
  Primer Moli sesi ini membuka halaman CVE-nya (record 7 Des);
  tab Public Exploits tidak tuntas (catatan izin). Sama brutal13.
  Jangan kutip sebagai PoC.
  https://cvefeed.io/vuln/detail/CVE-2026-68669
- **[KARANGAN agregator — gugur]** SOCRadar "3 public PoC
  repositories reported; 0 marked weaponized" tanpa nama repo/log
  yang bisa dibuka, bertabrakan Feedly/everycve/zerokev "none".
  https://cve.socradar.io/cve/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" OR "0e8d:0003" MT6833 Infinix Tecno itel`
  29 Des: blog SEO generik frpb.in (0x0003 ditaruh di MT6765/68
  lama, nol log perangkat) + TFM Tool Pro V4.0.0 8 Des (342 model,
  **[KLAIM]** daftar tanpa log sesi, ledger brutal7/12/13).
  **[KLAIM generik — gugur.]**
  http://frpb.in/tools/transsion-frp-bypass
  https://forum.gsmhosting.com/vbb/f475/tfm-tool-pro-massive-update-mtk-v5-v6-xiaomi-oppo-realme-tecno-infinix-more-3458124/
- Nol log `vid_0e8d&pid_0003` + HwCode 0989 dari itel/Infinix/Tecno
  MT6833 di semua platform putaran ini. Blog BROM generik baru
  terindeks (pcnmobile/ncunlock/turnit, ≤25 Des) = penjelasan
  umum VID/PID, nol log Transsion MT6833, bukan material kasus.

## 4. XDA / Reddit / Hovatek

- XDA query P661N/X6711 BROM/preloader 29 Des: nol thread/post baru
  kasus ini. Kembali thread lama chip lain (Nord CE 2 MT6877 DAA
  0x7024 + Carbonara DA 2022, 9 Des) — analog kelas DA-signer,
  bukan Transsion MT6833.
  https://xdaforums.com/t/how-to-reflash-from-preloader.4812101/#post-90852781
- Reddit: `site:reddit.com MT6833 BROM preloader Infinix Tecno
  itel brick` 29 Des = **no results**. Sama brutal10/12/13.
- Hovatek: query P661N/X6711 29 Des nol thread baru terindeks;
  hasil teratas blog generik BROM. Analog brutal7/8 tetap acuan.

## 5. YouTube / Telegram publik / blog teknisi

- YouTube query MT6833 PL-exploit Transsion Des 2026: nol video
  berlog 0x0003/TXWIN; terindeks agregator CVE + video TSM
  v2026.12.22 lama. Deskripsi ≠ log.
- **[KLAIM lama, crawl 29 Des — ledger brutal5/7/10/12/13]**
  Telegram publik MDMFixTool 24 Des 06:33 UTC: "World First
  MT6833 Preloader Mode Added", daftar model termasuk X6711/P661N.
  Indeks telegramindex sesi ini: post terakhir terindeks tetap
  24 Des — nol post/log baru 25–29 Des. Daftar tanpa log
  sesi/patch level/mode uji/hasil flash.
  https://telegramindex.org/view/mdmfix_tool
- **[KLAIM lama, crawl 29 Des — ledger brutal2/3/10/12/13]**
  ART v8.0.9.5 (rilis 27–28 Des, halaman resmi androidroottool.com
  terindeks sesi ini): "Transsion MTK Without Auth", model baru
  Infinix Note 50/GT 30 + Tecno Camon 40/Pova — **bukan MT6833,
  bukan P661N/X6711**, nol log.
  https://androidroottool.com/download/
  https://www.techbydeepak.com/2026/12/art-v8095-download-transsion-mtk.html
- Blog SEO/karangan lama (GSM6 V6/DA generik, ROMDEVELOPER,
  CM2MT2 generik) muncul lagi; sudah digugurkan, jangan kutip.
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup privat
  tidak disentuh.

## 6. Forum Cina / Rusia / SourceForge

- Query Cina (`MT6833 preloader 漏洞 BROM 传音 绕过 SLA`): nol
  writeup Cina baru; GSM6 Inggris + CSDN lama MTK-AuthBypass V31
  chip lama (MT6572–MT6765, mensyaratkan BROM sudah masuk).
  Nol 52pojie/Bilibili TXWIN/MT6833.
  https://blog.csdn.net/weixin_32770423/article/details/166076308
- Query Rusia/4PDA: nol hasil 4PDA relevan; UMT v0.6 2023
  (PL-exploit Infinix MT6833, peringatan force-BROM/testpoint) +
  blog vendor generik. Nol log BROM/PL baru.
  https://halabtech.com/umtv2-umtpro-ultimatemtk2-v0-6/
- SourceForge query MT6833/mtkclient/preloader: nol proyek baru
  terindeks; hasil teratas GitHub ledger lama (Samsung rescue
  Nov, mtkclient). Tetap terakhir brutal7/10/12/13.

## 7. Vendor tool — permukaan sama, kelas sama

- MDMFixTool (24 Des, §5), ART v8.0.9.5 (27–28 Des, §5),
  TFM V4.0.0 (8 Des, §3): klaim preloader/no-auth tanpa log
  Transsion MT6833; ledger, bukan update 29 Des yang relevan.
- **[KLAIM, crawl 29 Des]** TSM Tool Pro **v2026.12.27** (27 Des,
  terindeks sesi ini, belum disebut brutal13 yang mencatat
  12.22): changelog Samsung Qualcomm FRP Download Mode saja,
  "latest patches not included" — nol MT6833/Transsion baru, nol
  log. Entri Transsion Preloader AUTH-nya tetap 14/17/22 Des
  (MT6835/MT6765, patch >5 Sep 2026 tak terkonfirmasi).
  https://tsmtool.ru/en/download/tsm-tool/
- **[KLAIM lama]** Cheetah Tool Pro V2026.12.18.107.0 (18 Des):
  "MediaTek AntiCrack bypass BROM/PRELOADER" Tecno/Infinix/itel +
  "FULL SUPPORT MT6833" OPPO/Realme/OnePlus — daftar tanpa log,
  akun/aktivasi. V2026.12.22.108.0 (25 Des) Samsung/Xiaomi/
  Transsion/Vivo generik. Listing V2026.12.26.10.0 (26 Des,
  cheetahtoolpro.com) tanpa changelog MT6833/log terindeks.
  Bukan material baru.
  https://cheetah-tool.com/updates/10/380
- **[KLAIM, 29 Des 01:35 — sebelum cutoff brutal13]** ArcusX
  Loader v3.9.2.5: integrasi UnlockTool 2026.12.27.0 + tab TSM
  (server offline), Samsung MT6789/MT6878 — chip/brand lain, nol
  Transsion MT6833, nol log. Tidak menggerakkan vonis.
  https://www.techbydeepak.com/2026/12/arcusx-loader-v3925-download-online.html
- Pandora Box, Chimera, UMT, AMT v1.3.6.7 (14 Des, OPPO/Realme/
  OnePlus MT6833 daftar tanpa log): chip/brand lain atau generik,
  nol changelog/log baru 29 Des menyeberang ke Transsion MT6833.

## 8. Pembanding pasca-patch — tetap pra-Des

- **Oppo A79 (CPH2553/2557):** nol paket patch Des 2026
  terindeks. Query 29 Des hanya daftar dukungan vendor (Cheetah
  10 Des, AMT 14 Des, TSM 10 Des — bukan paket), spesifikasi, dan
  roadmap ColorOS 17 Des tanpa A79. Primer OPPO Security tidak
  tuntas sesi ini (catatan izin); vonis brutal7/8/10/12/13 berdiri
  atas crawl + primer brutal10.
- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 29 Des]** SamFrew
  latest build tetap `A146PXXSMEZK1`, rilis 15 Des 2026, patch
  **November 2026 (2026-11-05)**, 49/51 region di patch itu.
  Nol build sesudah EZK1 terindeks. **[KARANGAN label — gugur]**
  SamsungMagazine "December security update" minggu 51 vs primer
  SamFrew patch Nov 5: EZK1 **bukan** paket patch-Des untuk diff
  CVE-2026-68669.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- Jalur diff pasca-patch tetap menunggu paket Des 2026+ vendor
  MT6833 mana pun yang masih didukung; belum ada terindeks.

## 9. OTA P661N + isi V660

- **OTA:** **[PRIMER, Moli 29 Des]** OTAChecker P661N-GL tetap
  "10 OTAs · Android 13 · Built Feb 2024 – Jul 2025", newest
  `250723V660` (Jul 2025) "No update · checked 7 days ago", semua
  incremental (terakhir V641→V660 99,93 MB). Nol full OTA resmi
  terindeks.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** listing publik tunggal tetap HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip`, 6,76 GB, listing
  2026-11-29 12:34:39, 78 visits/1 download (crawl sesi ini;
  primer Moli tidak tuntas, dibuka brutal9 — catatan izin).
  Query nama persis: **nol mirror, nol daftar isi, nol hash, nol
  scatter/preloader terpublikasi**. RomPalace tetap tanpa entri
  P661N terindeks. Isi V660 tidak terverifikasi; paket scatter DA,
  bukan OTA, tidak diunduh sesi ini.
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Nilai V660 tidak berubah: bahan diff preloader pasca-V641 **bila**
  diperoleh sah dan diverifikasi hash/offset; unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik
terindeks per 29 Des 2026 ±19:04 WIB**. Pengecualian eksplisit
(1% + di luar cakupan): (a) grup privat Telegram/WhatsApp/
Facebook dan menu vendor di balik login/kredit/akun tidak
disentuh; (b) komentar YouTube tak terindeks teks; (c) OTA/paket
belum terindeks, isi V660, log teknisi tak terpublikasi;
(d) build/state slot/misc/efuse unit brick tidak diketahui —
offset TXWIN dan cabang recovery/META hanya sekuat asumsi itu;
(e) batch fetch Moli sesi ini persetujuannya tidak terjawab tepat
waktu — bagian tak tuntas (grep Zenofex, tab cvefeed, primer
HalabTech/OPPO/tg.me) tidak diulang, isi dari crawl + primer
brutal9–13, masih butuh persetujuan user bila mau diulang;
(f) fork/issue GitHub tak terindeks pencarian bisa terlewat.
Ketiadaan publik bukan bukti mustahil; cukup untuk "tidak
terbukti, tidak berubah".

Pantau berikutnya hanya bila berubah: commit/issue TXWIN, log
pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama repo selain
repo sendiri, log sesi MDMFixTool/ART/Cheetah/TSM Transsion
MT6833 patch 2024+, paket Oppo A79 patch Des / Samsung sesudah
EZK1, bulletin MediaTek Jan 2027, entri mt6833 di Zenofex, daftar
isi/hash V660 atau full OTA P661N terindeks. Lapangan tetap:
capture Phoenix → cek LK/recovery (catat build layar recovery
bila muncul) → TXWIN donor (variabel FS/HS + polling host).
