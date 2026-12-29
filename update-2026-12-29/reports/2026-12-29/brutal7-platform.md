# Sapuan brutal putaran 7 — platform lain P661N/MT6833, 29 Des 2026

Web publik saja, tanpa login/beli/kirim pesan/grup privat/sentuh HP.
Unit brick anonim. Cek live 29 Des 2026 ±12:33 WIB; halaman primer
yang dibuka crawl 29 Des 2026 05:34 UTC kecuali disebut lain.
Label: **[PRIMER]** repo/halaman resmi dibuka langsung,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** vendor/blog/YouTube
tanpa log yang bisa diuji, **[AGREGATOR]** indeks/forum/CVE pihak ketiga.
Karangan = gugur eksplisit, tidak dikutip sebagai cara.

Acuan anti-ulang dibaca ringkas sebelum cek: `brutal6-pantau-patch.md`
(TXWIN beku commit 6 Des, CVE-2026-68669 tanpa PoC, SOCRadar/cvefeed
gugur), `brutal5-web.md` (nol log BROM 0x0003 Transsion MT6833 sukses;
vendor = klaim preloader; pintu BROM brand lain tidak menyeberang),
`debat-panel-29des.md` (tidak ada usul panel bertahan; sisa hidup
ledger = TXWIN primitif + capture Phoenix + cek LK fastboot).
Putaran ini hanya platform: GitHub repo/issue/code, XDA, Reddit,
YouTube deskripsi/komentar publik, Telegram publik, forum Cina/Rusia
publik, SourceForge, blog teknisi.

## Vonis ringkas

**Tidak berubah. Nol log BROM 0x0003 MT6833 Transsion, nol TXWIN/
overflow preloader baru, nol PL exploit MT6833 baru yang terverifikasi,
nol tool vendor baru yang menyeberang ke Transsion config 0x5.**
Yang ditemukan di platform lain hanya: (1) pengulangan klaim vendor
lama (UMT/CF-Tools/UnlockTool/Hydra PL-exploit 2023–2024, TFM/MRST
deskripsi YouTube), (2) log gagal lama XDA/Hovatek, (3) repo GitHub
yang mensyaratkan BROM sudah terbuka (Xiaomi RPMB) atau tidak
mendukung MT6833 (mtkclient-rs), (4) blog/PyPI karangan AI yang gugur
sesudah dibuka. Reddit, forum Cina, dan 4PDA Rusia: nol hasil relevan.

## 1. GitHub repo / issue / code search

- **[PRIMER, dibuka langsung 29 Des]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: commit kini tetap
  `64fad050e28d38d39b481482a6b23ecdaaded87d`, 7 commit, 5 fork,
  10 star, root hanya `DogdBypassDAA-rodin(1).zip` + README + LICENSE.
  README sama: overflow pre-handshake 3×512B via `service_interrupts()`,
  V5 TX-pointer, V6 EP-struct, syarat USB High-Speed 0x200/paket,
  statement leak mt6899. Nol issue/commit/fork pengembangan baru,
  nol MT6833/P661N di repo. Sama persis brutal6.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- Query code/issue 29 Des: `"service_interrupts" preloader overflow
  TXWIN`, `"CVE-2026-68669" github exploit PoC`, `site:github.com
  MT6833 "Target config: 0x5" preloader` → tidak ada repo/issue PoC
  baru. Yang kembali hanya repo TXWIN di atas, agregator CVE
  (Feedly/PatchCVE: "no evidence public PoC" / "no GitHub PoC"),
  dan issue mtkclient chip lain (Realme MT6768 config 0x5, DA
  anti-rollback — bukan MT6833, bukan Transsion).
  https://feedly.com/cve/CVE-2026-68669
  https://www.patchcve.com/reference/cve/CVE-2026-68669
- **[PRIMER repo, tidak menyeberang]** `Jz8Root/xiaomi-hyperos-
  bootloader-unlock`: RPMB/seccfg MT6833 (gold/light) terbukti di
  Xiaomi, **prasyarat eksplisit "Kamakiri BROM access"**. Pintu
  masuk BROM-nya yang tidak ada di Transsion; repo ini tidak
  menyediakan pintu itu. Bukan lead baru.
  https://github.com/jz8root/xiaomi-hyperos-bootloader-unlock/blob/HEAD/README.md
- **[PRIMER repo, tidak relevan]** `WUNELEZI1/mtkclient-rs` (Rust):
  daftar chip terdukung MT6768/MT6769/MT6771/MT8183/MT8385/MT8666 —
  **MT6833 tidak ada**. Klaim BROM/preloader generik tanpa log
  Transsion. Gugur sebagai jalur P661N.
  https://github.com/WUNELEZI1/mtkclient-rs
- **[KLAIM — gugur]** `image-anarchy` di PyPI mengaku "SLA
  Authentication - Infinix/Tecno/itel device unlock", "BROM Register
  Access CMD 0xDA", integrasi mtkclient. Halaman primernya sendiri
  membuka dengan "This project is completely created by A.I." dan
  nol log perangkat, nol model/chip MT6833 teruji, nol mekanisme.
  Kelas karangan AI; jangan kutip, jangan unduh sebagai jalur.
  https://pypi.org/project/image-anarchy/
- Repo lama yang kembali di pencarian dan sudah di ledger, tidak
  dihitung baru: `triath/samsung-mtk-brom-rescue` (Samsung A14
  MT6833 BROM 0e8d:0003, brand lain), `Zenofex/SoC-BootROMs`
  (48 image MediaTek, MT6833 tidak ada), fork mtkclient generik.

## 2. XDA

- **[LOG gagal, dibuka primer 29 Des]** Thread Infinix Note 30 5G
  X6711 MT6833 relock/red-state: SPFT `STATUS_ERR (0xC0010001)` +
  `STATUS_BROM_CMD_SEND_DA_FAIL (0xC0060003)`, auth bypass
  "Handshake Failed", dirujuk mtkclient issue 1224 (Dimensity 6080
  tidak ada DA). Di thread yang sama pengguna P661N: Red State
  sesudah OEM unlocking dimatikan, MTK Auth Bypass + SPFT + MTK
  Bypass Utility + MTKClient "All of them can't fix", tanpa
  balasan solusi gratis. OP akhirnya dibantu AMT berbayar.
  Ini log kegagalan paling relevan; bukan log 0x0003 sukses.
  https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/page-4#post-89728233
- **[LOG anekdot gagal]** Thread brick X6711 lain: "transsion
  patched device… stuck at preloader mode! MTK Client exploitation
  method fails", crash preloader ke BROM gagal, saran akhir toko/
  tool berbayar. Konsisten brutal5, bukan material baru.
  https://xdaforums.com/t/bricked-infinix-note-30-5g-after-flashing-twrp-and-gsi-cant-install-mtk-drivers.4718286/
- Query `site:xdaforums.com P661N OR "itel P55 5G" BROM preloader
  unbrick` 29 Des: selain thread di atas hanya permintaan
  boot/vbmeta dan root red-state lama. Nol thread BROM/testpoint/
  TXWIN P661N.

## 3. Reddit

- Query `site:reddit.com MT6833 BROM preloader exploit Transsion
  unbrick` 29 Des: **no results**. Query longgar Reddit X6711
  brick/mtkclient mengembalikan XDA, bukan Reddit. Vonis: platform
  ini kosong untuk kasus ini; ketiadaan hasil bukan bukti mustahil,
  hanya nol material publik terindeks.

## 4. YouTube (deskripsi publik; komentar tidak terindeks berlog)

- **[KLAIM — gugur sebagai bukti]** "UMT Pro UltimateMTK2 v3.3 …
  New BROM Exploit": deskripsi dibuka primer 29 Des mengklaim
  "Enhanced BROM Exploit MT6877/MT6833, Android 15/16 ready", tapi
  link setup masih placeholder harfiah "[Insert your blog link
  here…]", nol log, nol model Transsion, nol PID/config. Ini
  changelog marketing daur ulang (UMT v3.2 BROM exploit MT6833
  sudah di brutal3, model terujinya Oppo A79), bukan log baru.
  https://www.youtube.com/watch?v=m3Tin7coDpQ
- **[KLAIM]** Deskripsi TFM Tool Pro V4.0.0 (MT6833, Tecno/Infinix/
  Itel disebut) dan MRST MTK V3.3 (`INFINIX_v5.type3.mt6833`):
  daftar fitur/chip saja, tanpa log sesi, tanpa patch level unit
  Transsion, tanpa mode (preloader vs BROM) yang bisa diuji.
  Kelas sama gelombang vendor brutal5. TFM listing P661N-AUTH
  berbayar sudah tercatat brutal3.
  https://www.youtube.com/shorts/Qe-xGQH_0CQ
  https://www.youtube.com/watch?v=l0paWjPCN4A
- Query YouTube P661N hard brick/unbrick/preloader auth dan
  MT6833 PL exploit 29 Des: nol video berlog 0x0003 Transsion,
  nol TXWIN. Yang muncul tutorial FRP/vendor dan firmware listing.

## 5. Telegram publik (channel publik saja, tanpa gabung/kirim)

- **[KLAIM lama, dibuka primer 29 Des]** CF-Tools Pro V3.0.5
  (13-09-2024): "Exploit Preloader INFINIX|ITEL|TECNO V2/V3/V4
  (2024 Patch)" MT6833 termasuk, X6711 dan KI8 ditandai **BETA**,
  tanpa log. Ini changelog 2024 yang sudah disinggung brutal5
  ("CF-Tools/Hydra/Infinity changelog preloader lama"), bukan
  exploit baru dan bukan BROM.
  https://t.me/s/cftools_channel/244
- **[KLAIM lama]** UMT dongle channel mengulang UltimateMTK2 v0.8
  PL_EXPLOIT Infinix MT6833 (tested Smart 7/Tecno Pop 7 Pro, chip
  lain) + peringatan vendor sendiri "Force BROM may not work on
  new security, use Test Point instead". T-Tool Pro beta, SIM-
  Unlocker, Griffin, Octoplus, Hydra di channel publik semuanya
  pola sama: preloader auth/PL exploit daftar chip, nol log
  MT6833 Transsion, sebagian kredit berbayar.
  https://t.me/s/umtdongle?before=1214
  https://t.me/s/TtoolPro?after=299
- Nol channel publik TXWIN/CVE-2026-68669/overflow preloader yang
  terindeks. Grup privat tidak disentuh sesuai batas tugas.

## 6. Forum Cina / Rusia publik

- Query Cina 29 Des (`MT6833 preloader 漏洞 BROM 绕过 SLA DAA 传音`,
  `联发科 preloader 溢出 TXWIN 漏洞 MT6833 安全启动绕过`): yang kembali
  hanya agregator CVE berbahasa Inggris (Feedly/it-sb/everycve,
  semua "no public PoC") dan blog/vendor Inggris. **Nol writeup
  Cina, nol forum Cina (52pojie/CSDN/Bilibili terindeks) soal
  TXWIN/MT6833 Transsion.** Pernyataan leak di repo TXWIN menyebut
  grup chat, tapi tidak ada salinan publik terjangkau yang
  terindeks — jangan karang isinya.
- Query Rusia/4PDA 29 Des (`4pda MT6833 preloader BROM Infinix
  Tecno`, `site:4pda.to X6711/KI8 прошивка`): hasil 4PDA hanya
  thread diskusi/firmware model lain (Zero 30 5G, Note 30 Pro/VIP),
  encoding rusak, nol log BROM/PL exploit MT6833 Transsion.
  Sisanya daur ulang changelog UMT v0.7 yang sama.

## 7. SourceForge

- **[PRIMER, lama]** Hasil teratas `MTKMETAUtilityV92` di proyek
  GSI-ROM-RMX1941: changelog berhenti 28.02.2023, fitur "Crash
  Preloader Brom / Disable Auth" generik era kamakiri, parser
  MT6781/MT6789 saja. Bukan MT6833, bukan pasca-patch Transsion.
  https://sourceforge.net/projects/gsi-rom-rmx1941/files/hardbrick%20fix/Tools/MTKMETAUtilityV92/
- Query SourceForge MT6833/mtkclient/preloader exploit selebihnya:
  bypass lama Redmi 6A, recovery PitchBlack, proyek bootloader
  generik 2022. Nol proyek TXWIN/PL exploit MT6833.

## 8. Blog teknisi / agregator firmware

- **[KARANGAN — gugur total, dibuka primer 29 Des]** Blogspot
  "How to Unlock Bootloader on Infinix/Tecno/Itel (2025)":
  mengarang `python mtk.py brute` untuk SLA/DAA, file
  `DA_PL_Infinix_X6833.bin` "leaked", `mtk payload` root shell,
  model salah "Itel P55 5G (P665LN)", hash SHA-256 terpotong
  karangan (`a1f2…c9e4`), timeline sejarah palsu (kamakiri baru
  48 jam sesudah patch Juli 2025). Nol log. Jangan kutip satu
  baris pun sebagai cara.
  https://hosbootloader.blogspot.com/2025/07/how-to-unlock-bootloader-on-infinix.html
- **[KLAIM — gugur]** Panduan ToroBoro/MTK Beast: mengklaim 558+
  model terverifikasi tapi HwCode MT6833 ditulis `0x0922`
  (seharusnya 0x0989) dan MT6877/MT6833 tertukar label Dimensity.
  Dokumen generatif; sudah digugurkan juga di brutal7-web.
  https://toroboro-tool.com/downloads/TOROBORO_MTK_BEAST_USER_GUIDE_EN.pdf
- **[LOG/forum lama, dibuka primer 29 Des]** Hovatek P661N
  (Feb 2026): saran ROM2box disable auth dijawab moderator
  "Don't work on 2024 security patch and above"; downgrade
  V446 ke unit V124 dijawab "can't, if u try u will get blank".
  Sudah di ledger brutal3/4/6; dikonfirmasi ulang, bukan baru.
  https://www.hovatek.com/forum/post-251387.html
- Listing firmware P661N (flashfilefirmware/romprovider/
  mobifirmware): paket V124/V446 + instruksi SPFT generik
  "hold Volume Down", tanpa DA/auth yang bekerja, tanpa log.
  Agregator unduhan, nilai bukti nol untuk pintu masuk.
  https://flashfilefirmware.com/firmware/itel-p55-5g-p661n-firmware-stock-rom/
- Jebakan agregator lama tetap gugur (brutal6, dicek ulang via
  pencarian): SOCRadar "3 public PoC repos" CVE-2026-68669 tanpa
  nama repo; Vulners "TXWIN MT6989 Rothko PoC 98.2%" padahal repo
  primer rodin/mt6899. Keduanya bukan PoC MT6833.
  https://cve.socradar.io/cve/CVE-2026-68669
  https://vulners.com/search/tags/Preloader

## Batas sapuan dan yang dipantau

Tidak disentuh: grup privat Telegram/WhatsApp/Facebook, menu vendor
berbayar di balik login/kredit, unduhan tool/firmware, komentar
YouTube yang tidak terindeks teks. Ketiadaan di Reddit/Cina/4PDA
adalah ketiadaan terindeks per 29 Des 2026, bukan bukti tidak ada
di ruang privat.

Pantau berikutnya hanya bila salah satu berubah: (a) commit/issue
baru repo TXWIN atau fork yang menambah target V5 MT6833;
(b) log publik `vid_0e8d&pid_0003` + HwCode 0989 dari unit
itel/Infinix/Tecno; (c) PL exploit vendor dengan log sesi Transsion
MT6833 patch 2024+ (bukan daftar chip); (d) writeup Cina/Rusia
TXWIN yang benar-benar terbuka. Sampai itu ada, vonis ledger
berdiri: sisa hidup TXWIN primitif (rantai belum jadi) + capture
Phoenix + cek LK fastboot, sesuai debat panel.
