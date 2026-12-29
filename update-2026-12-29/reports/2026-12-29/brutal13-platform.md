# Brutal13 — sisir semua platform publik P661N/MT6833 (29 Des 2026)

Web publik saja, tanpa login/beli/pesan/grup privat/sentuh HP/flash/
unduh paket. Unit brick anonim. Cek live 29 Des 2026 mulai ±18:32 WIB.
Acuan anti-ulang: `brutal12-platform.md` (cutoff ±18:13 WIB) +
`brutal11-full-ota-hunt.md` + `brutal10-platform.md` +
`brutal8-platform-lateral.md` + `brutal7-platform.md`.
Primer dibuka via Moli kecuali disebut crawl
pencarian. Label: **[PRIMER]** dibuka langsung, **[LOG]** log perangkat
terpublikasi, **[KLAIM]** vendor/blog tanpa log uji, **[AGREGATOR]**
indeks/CVE/forum pihak ketiga. Karangan = gugur eksplisit.

Catatan alat/izin: satu batch fetch Moli (HalabTech V660, OPPO Security,
tg.me Mubira) tidak tuntas sesi ini — HalabTech gagal fetch, OPPO hanya
kerangka advisories tanpa daftar model, tg.me hanya kerangka mirror,
dan persetujuan untuk bagian itu tidak terjawab tepat waktu sehingga
bagian tersebut tidak dilakukan penuh dan tidak diulang. Isi ketiganya
diambil dari crawl pencarian sesi ini + primer brutal9/10/11/12. Itu
batas cakupan, bukan bukti isi, dan masih butuh persetujuan user bila
mau diulang.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal12** (±20 menit sebelumnya; semua permukaan "baru terindeks"
adalah material lama di ledger, klaim vendor tanpa log, atau agregator
karangan yang gugur sesudah dibuka). Nol log BROM 0x0003 MT6833
Transsion, nol TXWIN/EP0-overflow baru, nol PoC/patch-diff
CVE-2026-68669 (klaim "1 PoC" cvefeed tetap repo riset sendiri;
klaim "3 PoC repos" SOCRadar tetap tanpa repo/log yang bisa dibuka),
nol PL-exploit MT6833 Transsion berlog, nol DA/auth bocor baru,
nol dump BootROM MT6833. Pembanding Oppo A79 / Samsung A14 tetap
pra-patch-Des 2026. OTA P661N: vonis brutal11/12 berdiri — nol full
OTA, 10 incremental, build terakhir 250723V660, "No update"; V660
scatter tetap listing tunggal tanpa daftar isi/hash publik. Sisa hidup
ledger tetap: TXWIN primitif + capture Phoenix + cek LK
fastboot/recovery. Probabilitas unbrick gratis tidak digeser oleh
platform putaran ini (panel11: tengah ±0,5%, penilaian).

## 1. GitHub repo/issue/code

- **[PRIMER, Moli 29 Des ±18:32 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap 7 commit, 5 fork,
  10 star, root hanya `DogdBypassDAA-rodin(1).zip` + README + LICENSE;
  README overflow pre-handshake `service_interrupts()` / buffer 0x400
  sama persis brutal10/12. Nol commit/issue/fork pengembangan, nol
  MT6833. https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 29 Des]** `Zenofex/SoC-BootROMs`: katalog MediaTek
  tetap 48 image; grep `mt6833` pada halaman ter-fetch = **0 hasil**
  (dihitung ulang sesi ini). Dump BootROM MT6833 tetap tidak ada.
  https://github.com/Zenofex/SoC-BootROMs
- Query GitHub MT6833 BROM/SLA/DAA/TXWIN 29 Des: topik `brom` tetap
  **24 repo** (Samsung A14 rescue updated 8 Nov, Xiaomi Kamakiri/LK,
  `WUNELEZI1/mtkclient-rs` tanpa MT6833, generik) + `bkerler/mtkclient`
  (V6 patched, chip lain) + LK MT6833 Odin 25 Des (LK custom, bukan
  pintu BROM/preloader Transsion). Nol repo/issue PoC baru.
  http://github.com:443/topics/brom
- **[AGREGATOR karangan — gugur]** Vulners mengindeks "TXWIN Preloader
  Exploit for MediaTek MT6989 Rothko, Working exploit (PoC) 98.2%"
  dikaitkan CVE-2026-68669 — chip lain (MT6989), skor agregator tanpa
  repo/log yang bisa dibuka. Sama brutal12. Jangan kutip sebagai PoC
  MT6833. https://vulners.com/search/tags/Preloader

## 2. CVE-2026-68669 + bulletin MediaTek/vendor

- **[PRIMER, Moli 29 Des]** Bulletin MediaTek Desember 2026:
  Published 2026-12-07, **Updated 2026-12-28**; "not aware of any
  active exploitation". Sama brutal10/12. Bulletin Januari 2027 belum
  ada (query Jan 2027 hanya mengembalikan bulletin Des + agregatornya).
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[AGREGATOR, konsisten]** Feedly (updated 27 Des): "no evidence
  that a public proof-of-concept exists". everycve/vulnerable.now/
  stack.watch/cveledger/zerokev/patchcve: public exploit none, EPSS
  ±0,37% (28 Des), record berhenti 7 Des, patch ALPS11059162/MSV-8112
  tanpa fixed version/patch-diff. Nol perubahan sejak brutal12.
  https://feedly.com/cve/CVE-2026-68669
  https://everycve.com/CVE-2026-68669
- **[KARANGAN agregator — gugur, dibuka primer Moli 29 Des]**
  cvefeed.io tetap mengklaim "1 public PoC/Exploit available at
  Github" untuk CVE-2026-68669; tab Public Exploits-nya menunjuk
  `p661n-brom-research` — repo riset sendiri, bukan PoC
  exploit (grep primer sesi ini mengonfirmasi). Sama persis
  brutal10/12. Jangan kutip sebagai PoC.
  https://cvefeed.io/vuln/detail/CVE-2026-68669
- **[KARANGAN agregator — gugur]** SOCRadar mengklaim "3 public PoC
  repositories reported; 0 marked weaponized" tanpa nama repo/log
  yang bisa dibuka, bertabrakan Feedly/everycve/zerokev "none".
  Kelas jebakan cvefeed/Vulners. Jangan kutip sebagai PoC.
  https://cve.socradar.io/cve/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" OR "0e8d:0003" MT6833 Infinix Tecno itel` 29 Des:
  kembali blog SEO generik frpb.in (0x0003 ditaruh di MT6765/68 lama,
  nol log perangkat) + TFM Tool Pro V4.0.0 8 Des (daftar 342 model
  MT6833 Tecno/Infinix/itel, **[KLAIM]** daftar tanpa log sesi —
  sudah di ledger brutal7/12). **[KLAIM generik — gugur.]**
  http://frpb.in/tools/transsion-frp-bypass
  https://forum.gsmhosting.com/vbb/f475/tfm-tool-pro-massive-update-mtk-v5-v6-xiaomi-oppo-realme-tecno-infinix-more-3458124/
- Nol log `vid_0e8d&pid_0003` + HwCode 0989 dari itel/Infinix/Tecno
  MT6833 di semua platform putaran ini.

## 4. XDA / Reddit / Hovatek

- XDA query P661N/X6711 BROM/preloader 29 Des: nol thread/post baru
  soal kasus ini. Yang kembali thread lama chip lain (Nord CE 2
  MT6877 DAA 0x7024 + Carbonara DA 2022, 9 Des; bootloop generik
  lama) — analog kelas DA-signer, bukan material Transsion MT6833,
  Carbonara/HeapBait sudah gugur di ledger untuk config ini.
  https://xdaforums.com/t/how-to-reflash-from-preloader.4812101/#post-90852781
- Reddit: `site:reddit.com MT6833 BROM preloader Infinix Tecno itel
  brick` 29 Des = **no results**. Sama brutal10/12. Platform kosong.
- Hovatek: query P661N/X6711 29 Des tidak mengembalikan thread baru
  terindeks (hasil teratas blog generik BROM + tool SEO). Analog
  brutal7/8 tetap acuan terakhir; paket V680 lama brutal11 tetap
  kelas scatter servis, bukan material baru.

## 5. YouTube / Telegram publik / blog teknisi

- YouTube query MT6833 PL-exploit Transsion Des 2026: nol video
  berlog 0x0003/TXWIN; yang terindeks agregator CVE saja. Deskripsi
  ≠ log.
- **[KLAIM lama, crawl 29 Des — sudah di ledger brutal5/7/10/12]**
  Telegram publik MDMFixTool 24 Des 06:33 UTC: "World First MT6833
  Preloader Mode Added", daftar model MT6833 termasuk X6711 dan
  P55 5G (P661N). Indeks telegramindex sesi ini mengonfirmasi post
  terakhir terindeks tetap 24 Des — nol post/log baru 25–29 Des.
  Daftar model tanpa log sesi/patch level/mode uji/hasil flash.
  Fetch primer tg.me sesi ini hanya kerangka mirror (batas alat,
  §catatan). https://telegramindex.org/view/mdmfix_tool
- **[KLAIM lama, crawl 29 Des — sudah di ledger brutal2/3/10/12]**
  ART v8.0.9.5 (27 Des): "Transsion MTK Without Auth", model baru
  Infinix Note 50/GT 30 + Tecno Camon 40/Pova — **bukan MT6833,
  bukan P661N/X6711**, nol log.
  https://www.techbydeepak.com/2026/12/art-v8095-download-transsion-mtk.html
- Blog SEO/karangan lama (GSM6 V6/DA generik, ROMDEVELOPER TOOL
  15 Des "BROM Authentication Bypass" tanpa model/log Transsion
  MT6833, CM2MT2 v3.22 generik) muncul lagi; sudah digugurkan
  brutal7/8/10/12, jangan kutip.
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup privat
  tidak disentuh.

## 6. Forum Cina / Rusia / SourceForge

- Query Cina (`MT6833 preloader 漏洞 BROM 传音 绕过 SLA`): nol writeup
  Cina baru; kembali GSM6 Inggris, CSDN lama MTK-AuthBypass V31 chip
  lama (MT6572–MT6765, mensyaratkan BROM sudah masuk), repo Xiaomi
  Kamakiri ledger. Nol 52pojie/Bilibili TXWIN/MT6833.
  https://blog.csdn.net/weixin_32770423/article/details/166076308
- Query Rusia/4PDA: nol hasil 4PDA relevan; kembali UMT v0.6/v0.8
  2023 (PL-exploit Infinix MT6833, peringatan vendor
  force-BROM/testpoint) + blog vendor generik. Nol log BROM/PL baru.
  https://halabtech.com/umtv2-umtpro-ultimatemtk2-v0-6/
- SourceForge query MT6833/mtkclient/preloader: nol proyek baru
  terindeks; hasil teratas GitHub ledger lama. Tetap yang terakhir
  brutal7/10/12.

## 7. Vendor tool — permukaan sama, kelas sama

- MDMFixTool (24 Des, §5), ART v8.0.9.5 (27 Des, §5), TFM V4.0.0
  (8 Des, §3): klaim preloader/no-auth tanpa log Transsion MT6833;
  sudah di ledger, bukan update 29 Des yang relevan.
- **[KLAIM lama, crawl 29 Des — sudah di ledger brutal8/12]**
  Cheetah Tool Pro V2026.12.18.107.0 (20 Des): "MediaTek AntiCrack
  bypass BROM/PRELOADER" + "FULL SUPPORT MT6833" untuk
  OPPO/Realme/OnePlus — brand lain, daftar tanpa log, mensyaratkan
  akun/aktivasi. Bukan Transsion, bukan material baru.
  https://mobilforum.uz/threads/cheetah-tool-pro-official-release.9942/
  Cheetah V2026.12.22.108.0 (GSM6 25 Des): Samsung/Xiaomi/Transsion/
  Vivo additions generik, patch limit Samsung 2026-10, nol log MT6833.
- Pandora Box, TSM v2026.12.22, Chimera, UMT, AMT v1.3.6.7
  (14 Des, OPPO/Realme/OnePlus MT6833 daftar tanpa log): chip/brand
  lain atau daftar generik, nol changelog atau log baru 29 Des yang
  menyeberang ke Transsion MT6833. Cek brutal8 §7 + brutal10/12 §7
  tetap berdiri. https://news.gsm6.com/categories/bootloader--frp/

## 8. Pembanding pasca-patch — tetap pra-Des

- **Oppo A79 (CPH2553/2557):** nol paket 15.0.0.21xx / patch Des
  2026 terindeks. Query 29 Des hanya mengembalikan daftar dukungan
  vendor (Cheetah 10 Des, EFT 7 Des, AMT 14 Des, MDMFixTool 11 Des —
  bukan paket) dan spesifikasi. Fetch primer OPPO Security Center
  sesi ini hanya kerangka advisories tanpa daftar model (batas alat,
  §catatan); vonis brutal7/8/10/12 berdiri atas crawl + primer
  brutal10. https://security.oppo.com/en/mend
- **Samsung A14 (SM-A146P):** **[PRIMER, Moli 29 Des]** SamFrew
  latest build tetap `A146PXXSMEZK1`, rilis 15 Des 2026, patch
  **November 2026 (2026-11-05)**, 49/51 region di patch itu. Nol
  build sesudah EZK1 di semua region terindeks.
  **[KARANGAN label — gugur]** SamsungMagazine menyebut EZK1 bagian
  "December security update" minggu 51; primer SamFrew menunjukkan
  patch level-nya Nov 5, jadi EZK1 **bukan** paket patch-Des untuk
  diff CVE-2026-68669. https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- Jalur diff pasca-patch tetap menunggu paket Des 2026+ vendor
  MT6833 mana pun yang masih didukung; belum ada yang terindeks.

## 9. OTA P661N + isi V660

- **OTA:** **[PRIMER, Moli 29 Des]** OTAChecker P661N-GL tetap
  "10 OTAs · Android 13 · Built Feb 2024 – Jul 2025", newest
  `250723V660` (Jul 2025) "No update · checked 7 days ago", semua
  incremental (terakhir V641→V660 99,93 MB). Vonis brutal11/12
  berdiri persis: nol full OTA resmi terindeks, distribusi
  incremental-only.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** satu-satunya listing publik tetap HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip`, 6,76 GB, tanggal listing
  2026-11-29 12:34:39, 78 visits/1 download (crawl sesi ini; primer
  Moli gagal fetch sesi ini, dibuka brutal9 — batas alat §catatan).
  Query nama persis + `250723V660` + `P661N-H334`: **nol mirror, nol
  daftar isi, nol hash, nol scatter/preloader terpublikasi**.
  RomPalace tetap tanpa entri P661N (brutal10/12). Isi V660 tetap
  tidak terverifikasi; paket scatter DA, bukan OTA, tidak memenuhi
  gerbang full-OTA brutal11, tidak diunduh sesi ini.
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Nilai V660 tidak berubah: bahan diff preloader pasca-V641 **bila**
  diperoleh sah dan isinya diverifikasi hash/offset; sebagai
  unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik terindeks
per 29 Des 2026 ±18:32 WIB**. Pengecualian eksplisit (1% + di luar
cakupan): (a) grup privat Telegram/WhatsApp/Facebook dan menu vendor
di balik login/kredit/akun tidak disentuh; (b) komentar YouTube tak
terindeks teks; (c) OTA/paket belum terindeks, isi V660, dan log
teknisi tak terpublikasi; (d) build/state slot/misc/efuse unit brick
tidak diketahui — offset TXWIN dan cabang recovery/META hanya
sekuat asumsi itu; (e) batch fetch Moli HalabTech/OPPO/tg.me sesi ini
tidak tuntas dan persetujuannya tidak terjawab tepat waktu — tidak
diulang, isi dari crawl + primer brutal9/10/11/12, masih butuh
persetujuan user bila mau diulang; (f) fork/issue GitHub yang tidak
terindeks pencarian bisa terlewat. Ketiadaan publik bukan bukti
mustahil; cukup untuk "tidak terbukti, tidak berubah".

Pantau berikutnya hanya bila berubah: commit/issue TXWIN, log
pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama repo selain
repo sendiri, log sesi MDMFixTool/ART/Cheetah Transsion MT6833
patch 2024+, paket Oppo A79 15.0.0.21xx / Samsung sesudah EZK1,
bulletin MediaTek Jan 2027, entri mt6833 di Zenofex, daftar
isi/hash V660 atau full OTA P661N terindeks. Lapangan tetap:
capture Phoenix → cek LK/recovery (catat build layar recovery bila
muncul) → TXWIN donor (variabel FS/HS + polling host).
