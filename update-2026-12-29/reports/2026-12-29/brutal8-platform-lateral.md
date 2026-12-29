# Brutal8 — platform + lateral P661N/MT6833 (29 Des 2026)

Web publik saja, tanpa login/beli/kirim pesan/grup privat/sentuh HP.
Unit brick anonim. Cek live 29 Des 2026 ±16:13–16:35 WIB.
Acuan anti-ulang dibaca dulu: `brutal7-platform.md`, `brutal7-lateral.md`,
`brutal7-web.md` (folder laporan yang sama). Primer dibuka langsung
kecuali disebut crawl pencarian. Label: **[PRIMER]** dibuka langsung,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** vendor/blog tanpa log uji,
**[AGREGATOR]** indeks/CVE/forum pihak ketiga. Karangan = gugur eksplisit.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak brutal7**
(±4 jam sebelumnya). Nol log BROM 0x0003 MT6833 Transsion, nol TXWIN/
EP0-overflow baru, nol PoC/patch-diff CVE-2026-68669, nol PL-exploit
MT6833 Transsion berlog, nol DA/auth bocor baru, pembanding Oppo A79 dan
Samsung A14 tetap pra-patch-Des. Yang "baru" di permukaan semuanya gugur
sesudah dibuka: blog SEO BROM generik, klaim SharpMTKClient/Chimera/TSM
tanpa log P661N, agregator CVE daur ulang. Lateral: dua sudut yang belum
tertulis eksplisit di brutal7-lateral — (1) recovery sideload OTA
exact-source, (2) rotasi generasi signer DA sebagai oracle diagnosis —
keduanya **bersyarat/mati sebagai unbrick**, bukti analog MT6789.
Sisa hidup ledger tetap: TXWIN primitif + capture Phoenix + cek LK
fastboot. Probabilitas unbrick gratis tidak digeser (±1–2% debat panel).

## 1. GitHub repo/issue/code

- **[PRIMER, dibuka langsung 29 Des]** TXWIN `kasnria001/mtk_preloader_txwin_exploit`:
  7 commit, 5 fork, 10 star, root hanya `DogdBypassDAA-rodin(1).zip` +
  README + LICENSE. Sama persis brutal6/7. Nol issue/fork pengembangan,
  nol MT6833. https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, dibuka langsung 29 Des]** `Zenofex/SoC-BootROMs`: grep `mt6833` pada
  katalog ter-fetch = **0 hasil**. Dump BootROM MT6833 tetap tidak ada.
  https://github.com/Zenofex/SoC-BootROMs
- Query GitHub MT6833 BROM/SLA/DAA 29 Des: hanya repo lama di ledger
  (`triath/samsung-mtk-brom-rescue` Samsung, brand lain) + satu repo
  triase generik `tsunamidevs/android-brick-triage` (klasifikasi VID:PID,
  bukan exploit) + `jietmd/oppo-mtk-fastboot-unlock` (edit preloader Oppo
  lama, mensyaratkan dump via mtkclient BROM yang tidak ada di Transsion).
  Nol repo/issue PoC baru.

## 2. CVE-2026-68669 + bulletin MediaTek

- **[PRIMER, dibuka langsung 29 Des]** Bulletin Desember 2026: tabel Versions berhenti
  **2.1 (28 Des 2026, +CVE-2027-20602..20604)**; entri CVE-2026-68669
  (preloader, Medium, CWE-787) tidak berubah; "not aware of any active
  exploitation". Bulletin Januari 2027 belum ada.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[AGREGATOR, konsisten]** Feedly (updated 27 Des): "no evidence that a
  public proof-of-concept exists". PatchCVE: "no GitHub PoC". everycve/
  ndays/cveledger: public exploit none, EPSS 0,37% (28 Des). Agregator
  baru yang muncul (stackflag, vulnerable.now, cve-list) isinya daur
  ulang record yang sama, nol PoC, nol patch diff ALPS11059162.
  https://feedly.com/cve/CVE-2026-68669
- CVE-2026-68600 (DA integer overflow) yang muncul lagi di blog GSM6
  8 Des: sudah di ledger (daftar chip mulai MT6835, kelas HeapBait/
  Carbonara gugur). Bukan material baru.

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" OR "0e8d:0003" MT6833 Infinix Tecno itel` 29 Des:
  yang kembali hanya blog SEO generik (kuntool/ncunlock/frpb — panduan
  VID:PID, nol log perangkat, nol model MT6833 Transsion teruji) dan
  DeepWiki chip lama. **[KLAIM generik — gugur sebagai bukti.]**
  https://kuntool.info/blog/mediatek-brom-mode-guide
  https://ncunlock.com/mediatek-brom-mode/
- Nol log `vid_0e8d&pid_0003` + HwCode 0989 dari itel/Infinix/Tecno MT6833
  di semua platform putaran ini.

## 4. XDA / Reddit / Hovatek

- XDA: thread yang sama persis brutal7 (X6711 relock 0xC0060003, P661N
  red-state "All of them can't fix", brick X6711 "stuck at preloader").
  Nol thread/post baru. https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/page-4#post-89728233
- Reddit: `site:reddit.com MT6833 BROM preloader Infinix Tecno brick`
  29 Des = **no results**. Platform kosong untuk kasus ini.
- **[LOG gagal, dibuka primer 29 Des — analog MT6789, bukan MT6833]**
  Hovatek 11–12 Des 2026, Infinix Hot 40 Pro X6837 (MT6789) bootloop
  locked: DA baru stage1/2 boot OK tapi SLA "Server is not authenticated.
  Locked"; DA lama ditolak preloader `DAA_SIG_VERIFY_FAILED 0x7024`
  (signer preloader lebih baru dari DA); OTA recovery asli terverifikasi
  tapi abort karena source-build tidak cocok. Tanpa balasan solusi di
  halaman ter-fetch. Nilai lateral di §9.1–9.2.
  https://www.hovatek.com/forum/thread-50505.html
- Hovatek P661N lama (ROM2box "Don't work on 2024 security patch and
  above") terkonfirmasi ulang, bukan baru.

## 5. YouTube / Telegram publik / blog teknisi

- YouTube query MT6833 PL-exploit Transsion Des 2026: nol video berlog
  0x0003/TXWIN; yang terindeks changelog vendor + tutorial FRP lama.
- Telegram publik: UMT v0.7/v0.8 PL-exploit lama (tested Smart 7/Pop 7
  Pro, chip lain) + peringatan vendor sendiri force-BROM/testpoint;
  T-Tool/Griffin daftar chip lama. Nol channel TXWIN/CVE terindeks.
  https://t.me/s/umtdongle?before=1214
- **[KARANGAN — gugur]** Blogspot hosbootloader (`mtk.py brute`,
  `DA_PL_Infinix_X6833.bin` "leaked") dan blog SEO Ali Usama
  ("MTK Game Over", crash preloader semua MTK, nol log) muncul lagi di
  query Cina/Inggris. Sudah digugurkan brutal7; jangan kutip.
  https://hosbootloader.blogspot.com/2025/07/how-to-unlock-bootloader-on-infinix.html

## 6. Forum Cina / Rusia / SourceForge

- Query Cina (`MT6833 preloader 漏洞 BROM 传音 绕过 SLA`): nol writeup
  Cina; yang kembali changelog UMT Inggris + blog karangan di atas +
  agregator CVE. Nol 52pojie/CSDN/Bilibili terindeks soal TXWIN/MT6833.
- Query Rusia/4PDA: nol hasil 4PDA relevan; kembali UMT v0.7 2023 dan
  Telegram vendor lama. Nol log BROM/PL MT6833 Transsion.
- SourceForge: sama brutal7 — MTKMETAUtilityV92 (2023, parser
  MT6781/MT6789), bypass Redmi 6A, PitchBlack. Nol proyek MT6833.

## 7. Vendor tool — nama permukaan baru, kelas sama

- **[KLAIM, tanpa log P661N]** SharpMTKClient (alephgsm, source berbayar,
  update 2026.12.06): "MT6833 Advanced Preloader Exploit, No Auth, No
  Testpoint" — daftar modelnya Realme/Oppo; Transsion hanya disebut
  generik di daftar brand teruji tanpa model/log/patch. Kelas gelombang
  Oppo/Realme Desember yang sama; tidak menyeberang ke config Transsion
  tanpa log. https://alephgsm.com/2022/01/13/csharp-mtkclient/
- **[KLAIM]** Chimera "new MediaTek solution" (48.76, 9 Des per agregator
  RepairDock): tested Infinix Hot 30 5G (MT6833) disebut di halaman
  vendor, tapi tanpa log sesi, patch level, atau mode yang bisa diuji;
  P661N/X6711 tidak disebut. Bukan bukti unbrick unit brick.
  https://chimeratool.com/en/download/details/48.55.1157
- **[KLAIM]** TSM Pro 2026.12.27 (27 Des): changelog Transsion Preloader
  AUTH auto-detect 17 Des hanya menambah MT6835; MT6833 yang didaftar
  10 Des adalah Realme. Nol log Transsion MT6833.
  https://tsmtool.ru/en/download/tsm-tool/
- AMT v1.3.6.7 / Cheetah 2026.12.18 / UMT v4.1: sama brutal7 — Oppo/
  Realme MT6833 atau AntiCrack tanpa chip/log. Blog AMT 27 Des yang
  mengklaim log MT6833 patch 2026-06-01 adalah Oppo, bukan Transsion,
  dan server-auth berbayar. Nol update vendor 28–29 Des yang relevan.

## 8. Pembanding pasca-patch — tetap pra-Des

- **Oppo A79 (CPH2553/2557):** nol paket 15.0.0.21xx / patch Des 2026
  terindeks; log teknisi tertinggi tetap patch Sep–Nov 2026 (GMT/TSM
  FRP preloader 4–11 Des, patch 2026-09-01). AMT/UMT daftar dukungan
  bukan paket. Vonis brutal7 berdiri.
- **Samsung A14 (SM-A146P/U/U1):** latest tetap EZK1 patch Nov 2026
  (A146PXXSMEZK1, rilis s.d. 15 Des, dicek ulang 28–29 Des agregator).
  Nol build sesudah EZK1. https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Transsion sendiri sebagai donor diff:** X6711 OTA terindeks terbaru
  250418V840 (Apr 2025, otachecker dicek 3 hari lalu) — Transsion tidak
  akan memberi preloader pasca-patch Des 2026 untuk model ini. Jalur
  diff tetap menunggu Oppo/Samsung/vendor MT6833 lain yang masih
  didukung. https://otachecker.com/device/Infinix/Infinix-X6711

## 9. Lateral baru (di luar daftar brutal7-lateral)

### 9.1 Recovery sideload OTA exact-source
Asumsi belum tertulis: bila LK+recovery vendor_boot unit brick masih
hidup, OTA resmi bertanda tangan bisa dipasang dari recovery tanpa
unlock/auth — satu-satunya jalur tulis sah yang tidak butuh DA.
Bukti analog §4 (MT6789): OTA asli **terverifikasi** di recovery locked,
tapi abort bila source-build ≠ build unit ("Package is for source build
X but expected Y"), dan server OTA tidak memberi paket untuk fingerprint
yang tidak dikenal. Untuk P661N: butuh (a) recovery benar-benar tercapai,
(b) paket incremental dari build persis unit brick atau full OTA resmi —
keduanya tidak diketahui/tidak terindeks publik (listing P661N hanya
V124/V446 scatter). **Vonis: BERSYARAT berlapis, keyakinan sedang
mekanismenya, peluang unit rendah.** Nilai nyata hanya sebagai cabang
cek LK: bila recovery muncul, catat build persis dari layar recovery
sebelum apa pun — itu juga menjawab asumsi build brutal7-lateral §2.

### 9.2 Rotasi generasi signer DA sebagai oracle diagnosis
Bukti §4: preloader menolak DA generasi lama dengan `0x7024` sebelum
SLA, sedangkan DA generasi baru lolos stage1/2 lalu mati di SLA.
Artinya respons DA-stage membedakan **generasi signer preloader unit**
tanpa menulis apa pun — oracle read-only untuk kelas build unit brick,
melengkapi brutal7-lateral §2 (yang hanya menyebut config 0xd8/hw
subcode). Bukan celah: DA yang lolos tetap mati di SLA server.
**Vonis: HIDUP sebagai diagnosis, MATI sebagai unbrick, keyakinan
sedang** (analog MT6789; perilaku persis MT6833 belum teruji, dan uji
apa pun menunggu bukti Phoenix + izin lapangan).

### 9.3 Timing host: polling/driver-claim, bukan cuma jendela perangkat
Ledger timing fokus jendela perangkat (2500 ms). Bukti platform
Samsung (triath, repo primer): jendela preloader ±2,5 dtk tiap ±17 dtk
di bootloop, polling default host (300 ms) bisa melewatkannya, dan
driver kernel (cdc_acm/option) bisa merebut port sebelum tool.
Transfer ke Transsion: kegagalan capture/Phoenix bisa murni host-side
(polling/driver) tanpa berarti pintu tertutup — dan sebaliknya log
"gagal" vendor/forum tidak membuktikan mustahil. **Vonis: BERSYARAT
diagnosis, keyakinan sedang.** Variabel donor/capture berikutnya:
polling rapat + pastikan tidak ada driver lain mengklaim CDC-ACM.

### 9.4 META PID 0x2007 hanya unit sehat
Log P661N publik satu-satunya yang konkret (UnlockTool META FRP, brutal7)
masuk preloader 0x2000 → META 0x2007 pada unit hidup build V641.
META butuh LK/kernel meta jalan + tran_meta_auth; unit brick yang LK-nya
mati tidak akan enumerasi 0x2007. **Vonis: MATI untuk unit brick
LK-mati, keyakinan sedang-tinggi;** enumerasi 0x2007 bila muncul justru
bukti LK hidup (cabang §9.1).

### 9.5 Kombinasi primitif lemah tambahan
- **Oracle bundle read-only:** 0xd8 config + hw subcode + respons
  DA-stage (§9.2) + PMIC baca dalam satu sesi tahan-preloader
  (brutal7-lateral §5) = sidik kelas build/efuse/tegangan tanpa tulis.
  **HIDUP diagnosis, bukan unbrick.**
- **TXWIN + polling rapat host (§9.3):** akumulasi paket pre-handshake
  sensitif timing host; polling/burst host adalah variabel donor
  sekelas FS/HS brutal7-lateral §7. **BERSYARAT donor, rendah-sedang.**
- **Sideload + set_active:** bila recovery hidup tapi slot aktif rusak,
  sideload exact-source (§9.1) menulis slot nonaktif; tanpa paket
  exact-source kombinasi ini kosong. **BERSYARAT, rendah.**
- Charger-only/KPOC, RTC alarm, OTG phone-host: tidak ada bukti baru;
  KPOC tetap butuh LK, RTC tidak mengubah gerbang auth, OTG hanya
  varian timing host §9.3. **MATI/bersyarat diagnosis, tidak digeser.**

### 9.6 Build MT6833 vendor lain sebagai donor layout
Daftar vendor MT6833 yang masih aktif patch: Oppo/Realme (gelombang
PL-exploit Des), Samsung A14 (EZK1 Nov), Xiaomi gold/light (BROM
cmd-enabled, prasyarat Kamakiri), Chimera-tested Hot 30 5G. Tidak ada
dump preloader publik baru dari vendor mana pun putaran ini; donor diff
pasca-patch tetap menunggu paket Des 2026+ terindeks (§8).
**Vonis: tidak berubah, keyakinan tinggi untuk cakupan publik.**

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik terindeks per
29 Des 2026 ±16:35 WIB**. Pengecualian eksplisit (1% + di luar cakupan):
(a) grup privat Telegram/WhatsApp/Facebook dan menu vendor di balik
login/kredit tidak disentuh; (b) komentar YouTube tak terindeks teks;
(c) OTA/paket belum terindeks dan log teknisi tak terpublikasi;
(d) build/state slot/misc/efuse unit brick tidak diketahui — offset
TXWIN dan cabang recovery/META hanya sekuat asumsi itu; (e) analog
MT6789 §9.1–9.2 belum teruji di MT6833; (f) fork/issue GitHub yang
tidak terindeks pencarian bisa terlewat. Ketiadaan publik bukan bukti
mustahil; cukup untuk "tidak terbukti, tidak berubah".

Pantau berikutnya hanya bila berubah: commit/issue TXWIN, log
pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama repo, paket
Oppo A79 15.0.0.21xx / Samsung sesudah EZK1, bulletin MediaTek Jan 2027,
entri mt6833 di Zenofex, log vendor Transsion MT6833 patch 2024+.
Lapangan tetap: capture Phoenix → cek LK/recovery (catat build layar
recovery bila muncul) → TXWIN donor (variabel FS/HS + polling host).
