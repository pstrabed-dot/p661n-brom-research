# Sapuan brutal putaran 3 — web P661N, 29 Des 2026 pagi WIB

Sudut 7. Web publik saja, tanpa login/beli/unduh tool/zip/kirim pesan.
Acuan: `brutal2-web.md` (29 Des 2026 pagi, nol material baru) — putaran ini
memakai kata kunci berbeda (EN/ID/ZH, nama tool+versi, frasa log vendor,
`15.0.0.21`, `brom.bin`, EMSG, DA2-FIFO) agar tidak mengulang query lama.
Semua URL diakses **29 Des 2026**.

Label: **[PRIMER]** sumber resmi/repo/API dibuka langsung,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** changelog/marketing
vendor tanpa log P661N, **[AGREGATOR]** situs CVE/firmware pihak ketiga.

## Vonis ringkas

**Nol material baru untuk P661N. Vonis ledger/brutal2 tidak berubah.**
TXWIN beku di commit 6 Des, CVE-2026-68669 tetap tanpa PoC publik,
bulletin MediaTek tetap v2.1 (28 Des), paket Oppo A79 patch Des tetap
belum terindeks, Samsung SM-A146P tetap EZK1 patch Nov, tidak ada dump
BootROM MT6833, tidak ada DA/EMSG bocor baru, tidak ada tool gratis
baru yang terbukti SLA-bypass Transsion MT6833/P661N.

Yang ketemu di sisir ulang dan **belum tercatat di brutal2** (tetapi
semuanya sudah ada sebelum 29 Des dan tidak material untuk P661N):
gelombang "2026 preloader exploit" MT6833 khusus **Oppo/Realme**
(UMT v4.1 9 Des, TMT Pro 10 Des, AHTOOLS 18 Des) — lognya menunjukkan
`SLA:OFF` di sisi Oppo, jadi bukan bukti menembus SLA Transsion;
CM2MT2 3.22 (13 Des) tanpa MT6833 Transsion; repo rescue Samsung
MT6833 via BROM (Nov); katalog BootROM publik yang terkonfirmasi
**tidak** punya MT6833.

## 1. TXWIN repo/commit/issue/fork — beku, terkonfirmasi via API

- **[PRIMER]** GitHub API via Moli, 29 Des 2026:
  `api.github.com/repos/kasnria001/mtk_preloader_txwin_exploit/commits`
  → head tetap `64fad050e28d38d39b481482a6b23ecdaaded87d`,
  6 Des 2026 "Update README to remove leaked content details".
  Sama persis dengan brutal2; nol commit baru.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- Query beda (`"mtk_preloader_txwin_exploit" fork OR issue OR commit`,
  ZH `MT6833 preloader 漏洞 TXWIN`) hanya mengembalikan repo yang sama
  (7 commit, 5 fork, 0 release) + fork amats211 "Updated Dec 6, 2026".
  Nol issue/PoC/fork aktif baru.
- Vulners "TXWIN MT6989 Rothko PoC" muncul lagi, tetap tanpa sumber
  yang bisa dibuka dan chipnya V6 MT6989, bukan MT6833.
  https://vulners.com/search/tags/Preloader

## 2. PoC CVE-2026-68669 — tetap nol publik

- **[AGREGATOR, konsisten]** Feedly (update 27 Des), cve.tools,
  vuln.today, flawdb, everycve — semua: "no public PoC / no public
  exploit", SSVC exploitation none, bukan KEV, record terakhir diubah
  7 Des 2026. Query ZH juga jenuh di agregator yang sama.
  https://feedly.com/cve/CVE-2026-68669
  https://vuln.today/cve/CVE-2026-68669
- Hubungan TXWIN = CVE ini tetap inferensi, belum dikonfirmasi resmi.

## 3. Log PL exploit / UnlockTool / UMT / Infinity MT6833 Transsion

### Gelombang PL-exploit MT6833 Oppo (belum di brutal2, bukan Transsion)
- **[KLAIM]** UMT UltimateMTK2 **v4.1, 9 Des 2026**: "Oppo/Realme
  MT6833 Dimensity 6020 Preloader Mode" 34 model + MT6877, temp-root.
  Dongle berbayar; catatan vendor sendiri: force BROM bisa gagal di
  security baru, pakai test point. Komentar di postingan vendor:
  "Now waiting for transition devices preloader exploit" — Transsion
  belum ikut. https://www.martview-forum.com/threads/all-new-update-umtv2-umtpro-ultimatemtk2-v4-1-oppo-preloader-and-universal-temp-root.199534/
- **[LOG vendor, gagal]** GSM-Forum 10 Des 2026, Oppo A78 5G MT6833
  via UMT v4.1, `BOOT CFG: OPPO MT6833 2026 PRELOADER`:
  `Sec. Config: [SBA:ON] [SLA:OFF] [DAA:ON]`, DA1+DA2 terkirim OK,
  partisi terbaca, **Reset FRP Failed**. Ini jalur DA Oppo dengan
  SLA mati — secara mekanisme beda dari P661N yang SLA-nya hidup.
  Bukan bukti bypass SLA Transsion.
  https://forum.gsmhosting.com/vbb/f970/oppo-a78-5g-mtk-6833-2026-frp-failed-3458238/
- **[KLAIM]** TMT Pro V3.0.1.5 (10 Des) "Advanced Preloader Exploit
  MT6833/MT6877, No Need Auth, No Need Testpoint" — daftarnya
  Oppo/Realme/OnePlus saja (termasuk A79 CPH2553/CPH2557), lisensi
  berbayar, tanpa log. https://mobilforum.uz/threads/tmt-pro-tool-v3-0-1-5.9890/
- **[KLAIM]** AHTOOLS PRO 2026.12.18.0 (17–18 Des): "2026 preloader
  exploit MT6833 Realme/Oppo/OnePlus, FRP/flash tanpa auth/kredit".
  Tetap Oppo-family, tanpa log, tanpa Transsion/P661N.
  https://www.facebook.com/teknogsm.cpid.frp.icloud.auth/posts/pfbid0zAR5aNsPciS2gRd6hMEqcNbhhggoGrzibF2PGDrwcg5khZ9ftGzg2MJTGhgcaGKrl
- **[KLAIM lama]** UMT v3.2 (3 Mar 2026) "new BROM exploit MT6833/
  MT6877", teruji Oppo A79 CPH2553, syarat preloader valid + test
  point untuk security baru. Berbayar, jalur hardware — bukan baru,
  bukan P661N. https://gsmmeta.com/news/umt-mtk-v32-released-03-03-2026-download-link

### UnlockTool / Infinity / TSM — tidak ada MT6833 Transsion baru
- **[AGREGATOR]** UnlockTool terbaru tetap **2026.12.27.0** (dicek
  29 Des): MT6765/MT6768 Transsion patch 2026 + Exynos 850.
  2026.12.22.0 = MT6835 Transsion + MT6991 Oppo. Nol build
  28/29 Des, MT6833 tidak ikut. https://tsmtool.ru/en/download/unlocktool/
- **[KLAIM]** Infinity CM2MT2 **3.22, 13 Des 2026** (dongle fw 0172):
  fix GPT kedua untuk perangkat mati/terhapus, perubahan DA download,
  model-model rugged/Tecno KO2. Tidak menyebut MT6833 Transsion/
  P661N, tanpa log PL. Versi "v3.22" di situs SEO aggregator sama
  dengan rilis ini, bukan rilis lain.
  https://www.mobilerdx.com/download-infinity-chinese-miracle-2-mtk-latest-update/
- TSM Pro 2026.12.17/22 Transsion PL-auth tetap MT6835 lalu MT6765
  (sama brutal2); DarsUnlocker/ArcusX hanya loader bajakan untuk
  login tool berbayar, bukan bypass SLA.

### P661N langsung — nol log baru
Query ID `itel P55 5G P661N auth bypass gratis Desember 2026` jenuh
di: Hovatek Feb 2026 ("Don't work on 2024 security patch and above"
untuk ROM2box), listing AMT/TFM/TSM "P661N – AUTH" berbayar tanpa
log, dan klaim Phoenix V7.0.5 "auth gratis" lama yang sudah gugur
(auth nyata berkredit). Phoenix V10.7.0 (Des 2026, aggregator) tetap
akun+kredit, tanpa log P661N baru.
https://www.hovatek.com/forum/post-251387.html
https://t.me/s/PhoenixServiceToolUpdates/1991

## 4. Bulletin MediaTek — tetap v2.1, dibuka primer

- **[PRIMER]** https://www.mediatek.com/product-security-bulletin/december-2026
  dibuka langsung 29 Des 2026. Tabel Versions di kaki bulletin:
  1.0 (7 Des), 2.0 (18 Des), **2.1 (28 Des, +CVE-2027-20602..20604
  wlan)**. Tidak ada v2.2. Entri preloader satu-satunya tetap
  CVE-2026-68669 (MT6833 termasuk, Report Source: Internal);
  entri DA satu-satunya CVE-2026-68600 (daftar chip mulai MT6835,
  MT6833 tidak termasuk). Bulletin Jan 2027 belum muncul di hasil
  sisir. "Not aware of any active exploitation in the wild."

## 5. Oppo A79 5G CPH2557 patch Des — paket tetap belum terindeks

- Query `"CPH2557" "15.0.0.21"` nol paket 15.0.0.21xx; yang muncul
  lagi jebakan F25 Pro MT6877 (`CPH2557_11.F.71_2710_202610301807`)
  dan log teknisi patch Sep–Nov 2026.
  https://smgroupmaster.com/files/oppo-f25-pro-5g-cph2557-11-f-71-2710-202610301807-flash-file/30785
- **[AGREGATOR]** Indeks file CPH2557 teratas masih build lama:
  15.0.0.1801EX01 (7 Mei 2026), 15.0.0.1200EX01 (5 Agu 2025),
  15.0.0.701EX01. Tidak ada paket patch Des 2026 yang bisa diambil
  publik. Vonis pembanding pasca-patch tidak berubah.
  https://filewale.com/files/tag/Oppo%20A79%205G%20CPH2557

## 6. Samsung SM-A146P — tetap EZK1 patch Nov

- **[AGREGATOR terindeks, konsisten]** samdb/samfrew/droid-developers
  (halaman dicek 28 Des): terbaru tetap **A146PXXSMEZK1**, patch
  5 Nov 2026, rilis 8–15 Des 2026, 47 region. Nol build patch
  Des 2026/Jan 2027.
  https://samdb.org/model/SM-A146P
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **[PRIMER repo, konteks BROM Samsung]** `triath/samsung-mtk-brom-rescue`
  (dibuat 8 Nov 2026): Galaxy A14 5G SM-A146U MT6833 diselamatkan
  via tulis BROM mtkclient + Odin same-version. Samsung memang bisa
  masuk BROM; ini bukan jalur untuk P661N yang mentok preloader
  0x2000 + SLA. Catatan jendela preloader ±2,5 dtk/17 dtk di repo itu
  konsisten dengan ledger, bukan temuan baru.
  https://github.com/triath/samsung-mtk-brom-rescue

## 7. Dump BootROM MT6833 — tidak ada di katalog publik terbesar

- **[PRIMER]** `Zenofex/SoC-BootROMs` dibuka langsung 29 Des 2026
  (178 commit, katalog MediaTek 48 image): daftar MTK melompat
  mt6789 → mt6853; pencarian `mt6833` di halaman = **nol hasil**.
  Tidak ada dump BootROM MT6833 publik di arsip ini.
  https://github.com/Zenofex/SoC-BootROMs
- Query `github MT6833 bootrom dump brom.bin` selain itu hanya
  mengembalikan repo Samsung/Xiaomi di atas (keduanya syarat sudah
  bisa BROM/Kamakiri) dan dump firmware lama REVVL 6 Pro (2024).
  Xiaomi `gold` MT6833 unlock (Jun 2026) juga syarat Kamakiri BROM.

## 8. DA MT6833 bocor / EMSG / DA2-FIFO — nol baru

- Query EMSG hanya mengembalikan commit lama penumbra (Feb–Mar 2026):
  patch `sla_verify` heapbait/heapb8 untuk DA XML V6 + catatan
  string EMSG tidak ada di DA Oplus. Kelas yang sudah gugur untuk
  DA XFlash P661N di ledger; tidak ada EMSG/replay baru.
  https://git.kaerulabs.com/shomy/penumbra/commits/commit/3542394a1d848b1f04fd63eec1b32c9f23497a91/core/src/exploit
- Query DA2-FIFO hanya mengembalikan exploit DA1 heap MT6789/
  MT8781V (Sploitus 17 Des, DA XML V6, dummy SLA) — sama seperti
  brutal2, bukan MT6833/XFlash.
  https://sploitus.com/exploit?id=6305F24E-BE12-5827-8C69-193987E73200&utm_source=rss&utm_medium=rss
- DA MT6833 yang terindeks tetap koleksi lama (androidmtk Sep 2025,
  Hovatek "Tecno 2024 Security MT6833 DA") tanpa provenance baru
  dan tanpa bukti menembus SLA P661N firmware sekarang.
  https://www.hovatek.com/archive/filecollection/Tecno/2024%20Security

## 9. Tool auth gratis baru — semua klaim, chip/model lain

- ART v8.0.9.5 (28 Des): Transsion PL "without auth" untuk
  Note 50/GT 30 Pro/Camon 40/Pova 7 (generasi baru, bukan MT6833,
  itel tidak disebut), berlisensi, tanpa log. Sama brutal2.
  https://androidroottool.com/download/
- Knox Wizard v0.9.94, DarsUnlocker TSM, ArcusX Loader v3.9.2.5
  (28 Des): klaim/loader login, MT6765/MT6768, tanpa log
  MT6833 Transsion/P661N. Sama brutal2.
- AHTOOLS "tanpa auth/kredit" di §3 adalah satu-satunya klaim
  gratis-berbunyi-exploit MT6833 bulan ini, tetapi daftarnya
  Oppo-family dan tanpa log — tidak bisa dihitung untuk P661N.

## Kesimpulan

Putaran 3 = **nol material baru**, dengan sisir terbukti: 20 query
beda bahasa/frasa + 4 sumber primer dibuka langsung (GitHub API
TXWIN, bulletin MediaTek, katalog BootROM Zenofex, log GSM-Forum).
Satu-satunya pola yang layak dicatat: vendor-vendor komersial
serentak memasarkan "2026 preloader exploit" MT6833 untuk
Oppo/Realme sejak 9–18 Des, tetapi log satu-satunya yang terbuka
menunjukkan SLA mati di sisi Oppo dan FRP-nya pun gagal; komentar
vendor sendiri mengakui Transsion masih ditunggu. Itu konsisten
dengan vonis lama: belum ada cara gratis terbukti masuk
BROM/SLA-bypass P661N, TXWIN tetap lead hidup satu-satunya dan
repo-nya beku. Prioritas lapangan tidak berubah: capture Phoenix
pemilik unit brick dulu; pantau paket Oppo 15.0.0.21xx, build Samsung berikutnya,
dan apakah gelombang PL-exploit vendor menyeberang ke Transsion
MT6833 dengan log `SLA:ON` yang sukses.

Batas sapuan: grup privat Telegram/WhatsApp, menu vendor sesudah
login, database DA/firmware berbayar, dan log teknisi tak terindeks
tidak terjangkau. Ketiadaan di publik ≠ bukti mutlak tidak ada;
cukup untuk vonis "tidak terbukti, tidak berubah".
