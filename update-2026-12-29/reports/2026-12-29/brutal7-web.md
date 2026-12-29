# Sapuan brutal putaran 7 (D) — web+sumber primer P661N/MT6833, 29 Des 2026

Web publik saja, tanpa login/beli/kirim pesan/sentuh HP. Unit brick anonim.
Cek live 29 Des 2026 ±12:32–12:45 WIB (crawl primer 05:33 UTC).
Acuan anti-ulang dibaca ringkas: `debat-panel-29des.md`,
`brutal6-pantau-patch.md`, `brutal5-web.md`.
Label: **[PRIMER]** resmi/repo dibuka langsung, **[LOG]** log perangkat
terpublikasi, **[KLAIM]** vendor/marketing tanpa log yang bisa diuji,
**[AGREGATOR]** indeks/CVE/forum pihak ketiga. Karangan = gugur eksplisit.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis.**
TXWIN beku commit yang sama, CVE-2026-68669 tetap tanpa PoC/patch-diff,
bulletin MediaTek tetap Des 2026 v2.1 (Jan 2027 belum ada), Oppo A79
15.0.0.21xx tetap belum terindeks, Samsung A14 P/U/U1 tetap EZK1 patch
Nov 2026, nol log BROM 0x0003 MT6833 Transsion, vendor PL-exploit tetap
klaim preloader tanpa log Transsion, dump BootROM MT6833 tetap tidak ada
di arsip publik terbesar yang dicek putaran ini (Zenofex).
Satu-satunya nama vendor yang belum tercatat di brutal5/6 — AHTOOLS PRO
dan TMT Pro — ternyata gelombang Oppo/Realme/OnePlus yang sama,
bukan Transsion. Konsisten debat panel: sisa hidup tetap TXWIN
(primitif, rantai belum jadi) + capture Phoenix + cek LK fastboot.

## 1. TXWIN — beku, label agregator baru gugur

- **[PRIMER, dibuka langsung 29 Des]** Repo
  `kasnria001/mtk_preloader_txwin_exploit`: current commit tetap
  `64fad050e28d38d39b481482a6b23ecdaaded87d`, 7 commit, 5 fork,
  10 star, root hanya `DogdBypassDAA-rodin(1).zip` + README + LICENSE.
  README tidak berubah: overflow pre-handshake 3×512B, V5 TX-pointer,
  V6 EP-struct, syarat USB High-Speed 0x200/paket, pernyataan leak
  mt6899. Nol issue/commit/fork baru yang terlihat; sama persis
  catatan brutal6 (head 6 Des, pushed 7 Des, issue 0).
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[AGREGATOR — gugur]** Vulners melabeli "TXWIN Preloader Exploit
  for MediaTek MT6989 Rothko, Working exploit (PoC) 98.2%". Di repo
  primer tidak ada MT6989/rothko/MT6833; berkasnya `rodin`, pernyataan
  menyebut mt6899. Label Vulners = penafsiran crawler, bukan PoC baru,
  bukan bukti jalan di MT6833. Jangan kutip angka 98,2% itu.
  https://vulners.com/search/tags/Preloader
- Fork `amats211/mtk_preloader_txwin_exploit` updated 6 Des 2026 —
  fork lama, bukan pengembangan baru.

## 2. CVE-2026-68669 / bulletin MediaTek — nol PoC, nol versi baru

- **[PRIMER, dibuka langsung 29 Des]** Indeks bulletin MediaTek:
  daftar 2026 berhenti di **December**; bulletin Januari 2027 belum ada.
  https://www.mediatek.com/product-security-bulletin
- **[PRIMER, dibuka langsung 29 Des]** Bulletin Desember 2026 tabel
  Versions berhenti di **2.1 (28 Des 2026, +CVE-2027-20602..20604)**;
  1.0 (7 Des), 2.0 (18 Des). Entri CVE-2026-68669 tidak berubah:
  subcomponent preloader, Medium, CWE-787, MT6833 termasuk,
  Report Source: Internal. Halaman yang sama menyatakan belum ada
  eksploitasi aktif yang diketahui vendor.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[AGREGATOR, konsisten, dicek 29 Des]** Feedly (updated
  27 Des 2026): "no evidence that a public proof-of-concept exists",
  exploitation none. PatchCVE: "No known exploit … no GitHub PoC".
  cvedato: bukan KEV (katalog 2026.12.28 dibaca 29 Des 03:42 UTC),
  fixed version tidak terdaftar, record terakhir 7 Des 2026.
  VulDB: "exploit is not publicly available", timeline berhenti 7 Des.
  Query GitHub `"CVE-2026-68669" OR "ALPS11059162" exploit` tidak
  mengembalikan repo PoC mana pun (hanya agregator CVE).
  https://feedly.com/cve/CVE-2026-68669
  https://www.patchcve.com/reference/cve/CVE-2026-68669
  https://cvedato.com/cve/CVE-2026-68669
- Jebakan lama tetap gugur (brutal6): SOCRadar "3 PoC repos" tanpa nama
  repo; cvefeed "1 public PoC" = repo riset P661N sendiri. Putaran ini
  cvefeed masih menampilkan klaim yang sama — bukan material baru.
  https://cvefeed.io/vuln/detail/CVE-2026-68669
- Patch diff ALPS11059162: nol. Hubungan TXWIN = CVE ini tetap
  inferensi, belum terkonfirmasi resmi.

## 3. Oppo A79 5G — 15.0.0.21xx tetap belum terindeks

- Query exact 29 Des: `"CPH2557" "15.0.0.21"`, `"15.0.0.2000" OR
  "15.0.0.2100" CPH2553/CPH2557 OTA` → **nol paket 15.0.0.21xx,
  nol paket patch Des 2026**. Paket terindeks terbaru tetap
  15.0.0.2000(EX01) per ledger brutal6.
- **[LOG teknisi, bukan paket]** Log CPH2557 terbaru yang muncul:
  29 Des 2026 TSM patch **2026-07-01** (build 9 Jul 2026);
  14 Des patch 2026-11-01 (build 30 Okt 2026); 11 Des patch
  2026-09-01; 4 Des Galaxy Multi Tool preloader FRP patch Sep 2026.
  Patch tertinggi yang berlog = Nov 2026, belum Des, dan log FRP
  preloader Oppo tidak membuktikan isi preloader pasca-patch.
  https://www.facebook.com/saiman.cross/posts/pfbid0rroAdzVDuLggzGcW1sf9g1vBRNoa6MFNv8erVSXkEH9Ve4ArxgZqNZ5HuJ23MHntl
- **[KLAIM]** MDMFixTool daftar Oppo MT6833 (11 Des, A79 CPH2553/2557
  termasuk) = daftar dukungan, tanpa log/paket.
  https://www.gsmzone.com/post/8845
- Jebakan kode CPH2557 = F25 Pro MT6877 (brutal6) tetap berlaku.

Vonis §3: tidak berubah. Ditunggu tetap paket OTA/OFP berpatch
Des 2026+ terindeks publik; patch level saja belum membuktikan
ALPS11059162 masuk.

## 4. Samsung A14 5G — P/U/U1 tetap EZK1 patch Nov 2026

- **[AGREGATOR terindeks, dicek 29 Des]** SM-A146P latest
  **A146PXXSMEZK1** (binary 22, patch Nov 2026, 47 region);
  SM-A146U **A146USQSLEZK1** (binary 21, patch Nov 2026);
  SM-A146U1 **A146U1UESNEZK1** (binary 23, patch Nov 2026,
  build 23 Nov 2026). Nol build sesudah EZK1, nol patch Des 2026/
  Jan 2027 di ketiga model. Support s.d. 31 Jan 2027.
  https://samdb.org/model/SM-A146P
  https://samdb.org/model/SM-A146U
  https://firmwareindex.com/samsung/sm-a146u1/
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146u1

Vonis §4: tidak berubah. Kandidat Samsung pertama tetap build
berikutnya (~Feb 2027 per ledger; bisa juga tidak pernah datang
sebelum support berakhir).

## 5. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" MT6833 Infinix Tecno itel` 29 Des: satu-satunya
  log pid_0003 MT6833 = Xiaomi evergo lama (UMT, SBA+SLA+DAA,
  preloader_evergo.bin — sudah tercatat brutal6). Log Transsion
  pid_0003 yang muncul = Tecno BD4a **MT6761** dan Infinix Note 10
  generasi lama — chip lain. Nol log `vid_0e8d&pid_0003` + HwCode
  0989 dari unit itel/Infinix/Tecno MT6833.
  https://forum.gsmhosting.com/vbb/f970/28-01-24-umtv2-umtpro-ultimatemtk2-v1-1-infinix-tecno-itel-preloader-mode-3259702/index2.html
- **[LOG lama, bukan BROM]** Log P661N paling konkret yang ketemu:
  UnlockTool 2025.08.08 META erase FRP — masuk via
  `PRELOADER:0E8D:2000` lalu META `0E8D:2007`, build V641 patch
  2025-05-05, unit hidup. Ini jalur META unit sehat, bukan BROM,
  bukan flash unit brick, bukan exploit baru.
  https://pinoytechnician.com/threads/itel-p661n-p55-5g-password-frp-done-sa-ut-tool.240699/
- **[KLAIM lama]** Phoenix V7.0.5 "Authorization FREE, P661N
  supported, Preloader/Brom" = changelog vendor lama tanpa log
  P661N; klaim gratisnya sudah gugur di lapangan (kredit terpakai,
  ledger). Tidak ada log Phoenix P661N baru di publik putaran ini.
  https://t.me/s/PhoenixServiceToolUpdates/1991
- **[AGREGATOR — gugur]** techsaft/HalabTech melabeli P661N
  "AMT/TFM/TSM supported, BROM" dari daftar dukungan tool.
  Label database, tanpa log enumerasi. Tidak dihitung bukti.
  https://techsaft.tech/m/itel/p55-5g-auth

## 6. Tool vendor PL exploit — nama baru, gelombang sama, nol log Transsion

- **[KLAIM, nama belum di brutal5/6]** AHTOOLS PRO 2026.12.18.0
  (16–17 Des): "Realme/Oppo/OnePlus MT6833 Preloader Exploit 2026",
  FRP/flash tanpa auth/credit. Brand-nya Oppo/Realme/OnePlus saja,
  **tanpa Transsion, tanpa log**. Kelas sama gelombang Desember.
  https://www.facebook.com/teknogsm.cpid.frp.icloud.auth/posts/pfbid0zAR5aNsPciS2gRd6hMEqcNbhhggoGrzibF2PGDrwcg5khZ9ftGzg2MJTGhgcaGKrl
- **[KLAIM, nama belum di brutal5/6]** TMT Pro V3.0.1.5 (10 Des):
  "Advanced Preloader Exploit, no auth, no testpoint" MT6833/MT6877
  daftar Oppo/Realme saja, tanpa log, tanpa Transsion.
  https://mobilforum.uz/threads/tmt-pro-tool-v3-0-1-5.9890/
- **[KLAIM]** EFT Pro 7 Des: MT6833 Oppo/Realme/OnePlus [BETA]
  FRP/format — sama, bukan Transsion. https://www.gsmzone.com/post/8606
- MDMFixTool MT6833 Transsion preloader (24 Des) hanya di-repost
  27 Des dengan grafik yang sama — **bukan update/log baru**.
  UnlockTool tetap 2026.12.27.0 (MT6765/MT6768 Transsion + Exynos
  850, MT6833 tidak ikut). Cheetah tetap v2026.12.18.107.0
  (MT6833 hanya Oppo/Realme/OnePlus; AntiCrack Transsion tanpa
  chip/log). Nol log sukses MT6833 Transsion dari nama mana pun.
  https://gsmtools365.com/unlocktool-7/
  https://cheetah-tool.com/updates/10/380
- **[KLAIM — gugur]** ToroBoro/MTK Beast guide mengklaim 558+ model
  termasuk Transsion, tetapi tabelnya menukar HwCode
  (MT6833 ditulis 0x0922, MT6877 ditulis 0x0989 — terbalik dari log
  nyata 0989=MT6833). Dokumen generik tidak andal, nol log. Gugur.
  https://toroboro-tool.com/downloads/TOROBORO_MTK_BEAST_USER_GUIDE_EN.pdf

## 7. Dump BootROM MT6833 — tetap tidak ada; arsip acuan terverifikasi

- **[PRIMER, dibuka langsung 29 Des]** `Zenofex/SoC-BootROMs`
  (commit a43e2695, 178 commit): katalog MediaTek 48 image
  MT65xx–MT68xx. Pencarian `mt6833` di katalog = **nol hasil**.
  Tetangga yang ada: mt6761, mt6765, mt6768, mt6771, mt6789,
  mt6853, mt6855, mt6877, mt6893, mt6895 — MT6833 tidak termasuk,
  juga tidak ada mt6835/mt6989. Ini arsip publik BootROM terbesar
  yang terverifikasi putaran ini; ketiadaan di sini memperkuat
  vonis ledger "BootROM MT6833 nol dump publik", dan repo ini
  layak jadi titik pantau tunggal untuk dump baru.
  https://github.com/Zenofex/SoC-BootROMs
- Query `MT6833 BootROM dump brom dump github` selain itu hanya
  mengembalikan repo lama (triath Samsung rescue, mtkclient fork,
  honor-mtk-unlocker LK-only) — nol dump BROM MT6833 baru.
- Catatan samping **[PRIMER]**: katalog Zenofex mencantumkan
  kontributor kasnria001 untuk dump Kirin (checkm30) — penulis
  TXWIN memang peneliti BootROM/preloader aktif, tapi itu tidak
  menambah bukti TXWIN jalan di MT6833.

## Kesimpulan

Putaran D (15 query EN/ID + primer dibuka langsung: repo TXWIN,
indeks+bulletin Des MediaTek, katalog Zenofex): **vonis tidak
berubah di semua delapan sudut.** Material "baru" yang muncul
semuanya gugur sesudah dibuka: label Vulners MT6989 Rothko
(agregator, repo primer tidak menyebutnya), AHTOOLS/TMT/EFT
(gelombang Oppo yang sama, bukan Transsion), repost MDMFixTool
27 Des (grafik 24 Des), label BROM database P661N (tanpa log),
guide ToroBoro (HwCode terbalik). Yang benar-benar baru hanya
konfirmasi negatif yang lebih kuat: arsip BootROM Zenofex
terverifikasi tanpa MT6833, dan log teknisi Oppo A79 tertinggi
berpatch Nov 2026 (belum Des).

Pantau berikutnya (tidak berubah): (a) paket Oppo A79 15.0.0.21xx/
berpatch Des 2026+ terindeks; (b) Samsung A14 build sesudah EZK1;
(c) bulletin MediaTek Jan 2027 / Des v2.2; (d) commit/issue TXWIN
baru atau PoC CVE-2026-68669 bernama repo yang bisa dibuka;
(e) log pid_0003 Transsion MT6833 atau log sukses MDMFixTool/
T-Tool MT6833 Transsion; (f) entri mt6833 di Zenofex/SoC-BootROMs.
Prioritas lapangan tetap capture Phoenix unit brick + cek LK
fastboot read-only (debat panel), bukan menunggu web.

Batas sapuan: grup privat Telegram/WhatsApp/Facebook, menu vendor
sesudah login, database DA/firmware berbayar, OTA belum terindeks,
log teknisi tak terindeks tidak terjangkau. Ketiadaan di publik
bukan bukti mutlak tidak ada; cukup untuk vonis "tidak terbukti,
tidak berubah". Keyakinan tinggi pada vonis itu untuk cakupan
publik per 29 Des 2026 ±12:45 WIB.
