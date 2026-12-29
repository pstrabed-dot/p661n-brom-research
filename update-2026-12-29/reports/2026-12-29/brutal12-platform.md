# Brutal12 — sisir semua platform publik P661N/MT6833 (29 Des 2026)

Web publik saja, tanpa login/beli/pesan/grup privat/sentuh HP/flash/
unduh paket. Unit brick anonim. Cek live 29 Des 2026 ±18:01–18:13 WIB.
Acuan anti-ulang: `brutal10-platform.md` (cutoff ±17:17 WIB) +
`brutal11-full-ota-hunt.md` (±17:26–17:45 WIB, koreksi OTA) +
`brutal8-platform-lateral.md` + `brutal7-platform.md`.
Primer dibuka via Moli kecuali disebut crawl
pencarian. Label: **[PRIMER]** dibuka langsung, **[LOG]** log perangkat
terpublikasi, **[KLAIM]** vendor/blog tanpa log uji, **[AGREGATOR]**
indeks/CVE/forum pihak ketiga. Karangan = gugur eksplisit.

Catatan alat/izin: satu batch fetch Moli (HalabTech V660, OPPO Security,
tg.me Mubira) tidak tuntas sesi ini — HalabTech timeout stylesheet,
grep OPPO kosong, tg.me hanya kerangka mirror, dan persetujuan untuk
bagian itu tidak terjawab tepat waktu sehingga bagian tersebut tidak
dilakukan dan tidak diulang. Isi ketiganya diambil dari crawl pencarian
sesi ini + primer brutal9/10/11. Itu batas cakupan, bukan bukti isi,
dan masih butuh persetujuan bila mau diulang.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak
brutal10** (±45–55 menit sebelumnya; semua permukaan "baru terindeks"
adalah material lama di ledger, klaim vendor tanpa log, atau agregator
karangan yang gugur sesudah dibuka). Nol log BROM 0x0003 MT6833
Transsion, nol TXWIN/EP0-overflow baru, nol PoC/patch-diff
CVE-2026-68669 (klaim "1 PoC" cvefeed tetap repo riset sendiri),
nol PL-exploit MT6833 Transsion berlog, nol DA/auth bocor baru,
nol dump BootROM MT6833. Pembanding Oppo A79 / Samsung A14 tetap
pra-patch-Des 2026. OTA P661N: vonis brutal11 berdiri — nol full OTA,
10 incremental, build terakhir 250723V660, "No update"; V660 scatter
tetap listing tunggal tanpa daftar isi/hash publik. Sisa hidup ledger
tetap: TXWIN primitif + capture Phoenix + cek LK fastboot/recovery.
Probabilitas unbrick gratis tidak digeser oleh platform putaran ini
(panel11: tengah ±0,5%, penilaian).

## 1. GitHub repo/issue/code

- **[PRIMER, Moli 29 Des 18:01 WIB]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: tetap 7 commit, 5 fork,
  10 star, root hanya `DogdBypassDAA-rodin(1).zip` + README + LICENSE;
  README overflow pre-handshake `service_interrupts()` sama persis
  brutal10. Nol commit/issue/fork pengembangan, nol MT6833.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 29 Des]** `Zenofex/SoC-BootROMs`: katalog MediaTek
  tetap 48 image; grep `mt6833` pada halaman ter-fetch = **0 hasil**
  (ada mt6768/mt6789/mt6853/mt6855/mt6877/mt6893/mt6895 dst).
  Dump BootROM MT6833 tetap tidak ada.
  https://github.com/Zenofex/SoC-BootROMs
- Query GitHub MT6833 BROM/SLA/DAA/TXWIN 29 Des: hanya repo ledger
  lama (topik `brom` tetap 24 repo: Samsung A14 rescue, Xiaomi
  Kamakiri, `WUNELEZI1/mtkclient-rs` tanpa MT6833, generik) +
  `bkerler/mtkclient` (V6 patched, chip lain). Nol repo/issue PoC baru.
  http://github.com:443/topics/brom
- **[AGREGATOR karangan — gugur]** Vulners mengindeks "TXWIN Preloader
  Exploit for MediaTek MT6989 Rothko, Working exploit (PoC) 98.2%"
  dikaitkan CVE-2026-68669 — chip lain (MT6989), skor agregator tanpa
  repo/log yang bisa dibuka, kelas jebakan cvefeed/SOCRadar brutal6/7/10.
  Jangan kutip sebagai PoC MT6833. https://vulners.com/search/tags/Preloader

## 2. CVE-2026-68669 + bulletin MediaTek/vendor

- **[PRIMER, Moli 29 Des]** Bulletin MediaTek Desember 2026:
  Published 2026-12-07, **Updated 2026-12-28**; "not aware of any
  active exploitation". Sama brutal10. Bulletin Januari 2027 belum ada
  (query Jan 2027 hanya mengembalikan bulletin Des + agregatornya).
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[AGREGATOR, konsisten]** Feedly (updated 27 Des): "no evidence
  that a public proof-of-concept exists". vulnerable.now/cve.now/
  flawdb/cveledger/stack.watch/vuln.today: public exploit none,
  EPSS ±0,37%, record berhenti 7 Des, patch ALPS11059162/MSV-8112
  tanpa fixed version/patch-diff. Nol perubahan sejak brutal10.
  https://feedly.com/cve/CVE-2026-68669
  https://vulnerable.now/CVE-2026-68669
- **[KARANGAN agregator — gugur, dibuka primer Moli 29 Des]**
  cvefeed.io tetap mengklaim "1 public PoC/Exploit available at
  Github" untuk CVE-2026-68669; tab Public Exploits-nya menunjuk
  `p661n-brom-research` — repo riset sendiri, bukan PoC
  exploit. Sama persis brutal10. Jangan kutip sebagai PoC.
  https://cvefeed.io/vuln/detail/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" OR "0e8d:0003" MT6833 Infinix Tecno itel` 29 Des:
  kembali blog SEO generik frpb.in (0x0003 ditaruh di MT6765/68 lama,
  nol log perangkat) + TFM Tool Pro V4.0.0 8 Des (daftar 342 model
  MT6833 Tecno/Infinix/itel, **[KLAIM]** daftar tanpa log sesi —
  sudah di ledger brutal7). **[KLAIM generik — gugur.]**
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
  brick` 29 Des = **no results**. Sama brutal10. Platform kosong.
- Hovatek: query P661N/X6711 29 Des tidak mengembalikan thread baru
  terindeks (hasil teratas HalabTech V660 + blog generik). Analog
  brutal7/8 tetap acuan terakhir; paket V680 lama brutal11 tetap
  kelas scatter servis, bukan material baru.

## 5. YouTube / Telegram publik / blog teknisi

- YouTube query MT6833 PL-exploit Transsion Des 2026: nol video
  berlog 0x0003/TXWIN; yang terindeks changelog vendor lama (TSM
  v2026.12.22) + agregator CVE. Deskripsi ≠ log.
  https://www.youtube.com/watch?v=7wxchTaGh-0
- **[KLAIM lama, crawl 29 Des — sudah di ledger brutal5/7/10]**
  Telegram publik Mubira/MDMFixTool 24 Des 06:33 UTC: "World First
  MT6833 Preloader Mode Added", daftar model MT6833 termasuk X6711
  dan P55 5G (P661N). Indeks telegramindex sesi ini mengonfirmasi
  post terakhir terindeks tetap 24 Des — nol post/log baru 25–29 Des.
  Daftar model tanpa log sesi/patch level/mode uji/hasil flash.
  https://tg.me/mubiraofficial/1804
  https://telegramindex.org/view/mdmfix_tool
- **[KLAIM lama, crawl 29 Des — sudah di ledger brutal2/3/10]**
  ART v8.0.9.5 (27 Des): "Transsion MTK Without Auth", model baru
  Infinix Note 50/GT 30 + Tecno Camon 40/Pova — **bukan MT6833,
  bukan P661N/X6711**, nol log. GSM6 menandai klaim vendor belum teruji.
  https://www.techbydeepak.com/2026/12/art-v8095-download-transsion-mtk.html
  https://forum.gsmhosting.com/vbb/f475/android-root-tool-art-v8-0-9-5-transsion-mtk-without-auth-xiaomi-unisoc-3461452/
- Blog SEO/karangan lama (flashguidehub SWD generik "built-in SLA/DAA
  auth handling" tanpa versi/log/model teruji, GSM6 V6/DA generik)
  muncul lagi; sudah digugurkan brutal7/8/10, jangan kutip.
  https://flashguidehub.com/transsion-swd-2/
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup privat
  tidak disentuh.

## 6. Forum Cina / Rusia / SourceForge

- Query Cina (`MT6833 preloader 漏洞 BROM 传音 绕过 SLA`): nol writeup
  Cina baru; kembali GSM6 Inggris, CSDN lama MTK-AuthBypass V31 chip
  lama (MT6572–MT6765, mensyaratkan BROM sudah masuk), repo Xiaomi
  Kamakiri ledger. Nol 52pojie/Bilibili TXWIN/MT6833.
  https://blog.csdn.net/weixin_32770423/article/details/166076308
- Query Rusia/4PDA: nol hasil 4PDA relevan; kembali UMT v0.6 2023
  (PL-exploit Infinix MT6833, peringatan vendor force-BROM/testpoint)
  + blog vendor generik (CM2MT2 v3.22, TMT Pro MT6768/MT6835 — chip
  lain/daftar tanpa log Transsion MT6833). Nol log BROM/PL baru.
  https://halabtech.com/umtv2-umtpro-ultimatemtk2-v0-6/
- SourceForge query MT6833/mtkclient/preloader: nol proyek baru;
  teratas MTKMETAUtilityV92 2023 brutal7/10. Tetap yang terakhir.
  https://sourceforge.net/projects/gsi-rom-rmx1941/files/hardbrick%20fix/Tools/MTKMETAUtilityV92/

## 7. Vendor tool — permukaan sama, kelas sama

- MDMFixTool (24 Des, §5), ART v8.0.9.5 (27 Des, §5), TFM V4.0.0
  (8 Des, §3): klaim preloader/no-auth tanpa log Transsion MT6833;
  sudah di ledger, bukan update 28–29 Des yang relevan.
- **[KLAIM lama, crawl 29 Des — sudah di ledger brutal8]**
  Cheetah Tool Pro V2026.12.18.107.0 (20 Des): "MediaTek AntiCrack
  bypass BROM/PRELOADER" + "FULL SUPPORT MT6833" untuk
  OPPO/Realme/OnePlus — brand lain, daftar tanpa log, mensyaratkan
  akun/aktivasi. Bukan Transsion, bukan material baru.
  https://mobilforum.uz/threads/cheetah-tool-pro-official-release.9942/
  Cheetah V2026.12.22.108.0 (GSM6 25 Des): Samsung/Xiaomi/Transsion/
  Vivo additions generik, patch limit Samsung 2026-10, nol log MT6833.
- Pandora Box V10.5.16 (MT6768 Preloader Bypass Transsion), TSM
  v2026.12.22 (MT6789 + Transsion auto-detect Helio P35/G35/G37),
  Chimera (EDL SM8850/8845, 19 Des), UMT QcFire v14.6 (Samsung,
  19 Des), AMT: chip/brand lain atau daftar generik, nol changelog
  atau log baru 29 Des yang menyeberang ke Transsion MT6833.
  Cek brutal8 §7 + brutal10 §7 tetap berdiri.
  https://news.gsm6.com/categories/bootloader--frp/

## 8. Pembanding pasca-patch — tetap pra-Des

- **Oppo A79 (CPH2553/2557):** nol paket 15.0.0.21xx / patch Des
  2026 terindeks. Query 29 Des hanya mengembalikan Cheetah daftar
  dukungan A79 (10 Des, bukan paket), OTA manual patch **November
  2026**, dan roadmap ColorOS 17 Des tanpa A79 bernama. Fetch primer
  OPPO Security Center sesi ini grep kosong (batas alat, §catatan);
  vonis brutal7/8/10 berdiri atas crawl + primer brutal10.
  https://security.oppo.com/en/mend
- **Samsung A14 (SM-A146P/U/U1):** **[PRIMER, Moli 29 Des]**
  SamFrew latest build tetap `A146PXXSMEZK1`, rilis 15 Des 2026,
  patch Nov 2026 (2026-11-05). Nol build sesudah EZK1 di semua
  region terindeks; droid-developers (cek 28 Des) konsisten.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- Jalur diff pasca-patch tetap menunggu paket Des 2026+ vendor
  MT6833 mana pun yang masih didukung; belum ada yang terindeks.

## 9. OTA P661N + isi V660

- **OTA:** **[PRIMER, Moli 29 Des]** OTAChecker P661N-GL tetap
  "10 OTAs · Android 13 · Built Feb 2024 – Jul 2025", newest
  `250723V660` (Jul 2025) "No update · checked 7 days ago", semua
  incremental (terakhir V641→V660 99,93 MB). Vonis brutal11 berdiri
  persis: nol full OTA resmi terindeks, distribusi incremental-only.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **V660 isi:** satu-satunya listing publik tetap HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip`, 6,76 GB, tanggal listing
  2026-11-29, 78 visits/1 download (crawl sesi ini; primer Moli
  timeout sesi ini, dibuka brutal9). Query nama persis +
  `250723V660` + `P661N-H334`: **nol mirror, nol daftar isi, nol
  hash, nol scatter/preloader terpublikasi**. RomPalace tetap tanpa
  entri P661N (brutal10). Isi V660 tetap tidak terverifikasi; paket
  scatter DA, bukan OTA, tidak memenuhi gerbang full-OTA brutal11,
  tidak diunduh sesi ini.
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Nilai V660 tidak berubah: bahan diff preloader pasca-V641 **bila**
  diperoleh sah dan isinya diverifikasi hash/offset; sebagai
  unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik terindeks
per 29 Des 2026 ±18:13 WIB**. Pengecualian eksplisit (1% + di luar
cakupan): (a) grup privat Telegram/WhatsApp/Facebook dan menu vendor
di balik login/kredit/akun tidak disentuh; (b) komentar YouTube tak
terindeks teks; (c) OTA/paket belum terindeks, isi V660, dan log
teknisi tak terpublikasi; (d) build/state slot/misc/efuse unit brick
tidak diketahui — offset TXWIN dan cabang recovery/META hanya
sekuat asumsi itu; (e) batch fetch Moli HalabTech/OPPO/tg.me sesi ini
tidak tuntas dan persetujuannya tidak terjawab tepat waktu — tidak
diulang, isi dari crawl + primer brutal9/10/11, masih butuh
persetujuan bila mau diulang; (f) fork/issue GitHub yang tidak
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
