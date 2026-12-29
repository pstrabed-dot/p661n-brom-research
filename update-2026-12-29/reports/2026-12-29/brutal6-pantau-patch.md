# Sapuan brutal putaran 6 — sudut 6: pantau patch MT6833, 29 Des 2026

Web publik saja, tanpa login/beli/kirim pesan/sentuh HP. Unit brick anonim.
Mulai cek live 29 Des 2026 ±10:42 WIB. Semua URL di bawah diakses tanggal itu
kecuali disebut lain.
Label: **[PRIMER]** sumber resmi/repo/API dibuka langsung,
**[KLAIM]** klaim vendor/perangkat tanpa paket/log yang bisa diverifikasi,
**[AGREGATOR]** pihak ketiga (indeks firmware/CVE/forum).

Acuan anti-ulang (dibaca sebelum cek): `pembanding-pasca-patch.md`,
`brutal5-web.md`, `brutal4-web.md`.
- CVE-2026-68669, patch ALPS11059162, bulletin MediaTek 7 Des 2026,
  CWE-787 preloader, MT6833 tercantum, tanpa PoC.
- Samsung SM-A146P EZK1 (patch 5 Nov 2026, preloader build
  20261117-103315) terbukti patch belum masuk.
- Pembanding pasca-patch belum publik: Oppo A79 5G CPH2557 terlihat
  patch Des 2026 di perangkat, paket terindeks terbaru
  15.0.0.2000(EX01), ditunggu 15.0.0.21xx; Samsung A14 5G berikutnya
  ~Feb 2027; bulletin tetap v2.1 (wlan). TXWIN beku commit 6 Des.

Pertanyaan putaran ini (cek ulang live, bukan kutip putaran lalu):
1. Oppo A79 5G paket 15.0.0.21xx / patch Des 2026 terindeks?
2. Samsung SM-A146P/U/U1 build baru sesudah EZK1?
3. Bulletin MediaTek versi baru / CVE-2026-68669 PoC / patch diff publik?
4. TXWIN repo update, log BROM 0x0003 / PL exploit MT6833 Transsion baru?

## Vonis ringkas

**Tidak berubah. Nol bahan pasca-patch baru per cek live 29 Des 2026
±10:42–10:45 WIB.** Oppo 15.0.0.21xx tetap belum terindeks (patch
Des 2026 hanya terlihat di perangkat, tanpa paket), Samsung
SM-A146P/U/U1 semua tetap EZK1 patch Nov 2026, bulletin MediaTek
tetap v2.1 (28 Des) dan bulletin Jan 2027 belum ada, CVE-2026-68669
tetap tanpa PoC/patch-diff publik yang terverifikasi, TXWIN tetap
beku commit 6 Des, nol log BROM 0x0003 / PL exploit MT6833
Transsion baru. Karena tidak ada bahan pasca-patch, tidak ada
unduhan BL/firmware yang dilakukan putaran ini.

Dua jebakan agregator yang muncul dan **gugur sesudah dibuka**:
(1) SOCRadar mengklaim "3 public PoC repos" CVE-2026-68669 tanpa
menamai satu pun repo; (2) cvefeed mengklaim "1 public PoC" yang
ternyata repo riset P661N sendiri. Keduanya bukan PoC.

## 1. Oppo A79 5G CPH2557 — 15.0.0.21xx tetap belum terindeks

- **[AGREGATOR, dibuka langsung 29 Des]** deviceinfo.app halaman
  Oppo A79 5G (OP573DL1 / CPH2557): "Latest security patch seen:
  December 2026", Android 15, updated December 2026. Sama persis
  catatan pembanding: patch Des ada di perangkat pengguna, **tanpa
  nomor build/paket** yang bisa diambil.
  https://deviceinfo.app/devices/oppo/a79-5g
- Query exact 29 Des: `"CPH2557_15.0.0.21" OR "CPH2557 15.0.0.2100"
  OR "CPH2553_15.0.0.21" firmware` dan `"CPH2557" "15.0.0.2000"
  firmware OTA` → **nol paket 15.0.0.21xx, nol paket patch Des
  2026**. Yang muncul hanya paket lama (CPH2557 GDPR
  14.0.0.20EX01, Feb 2024, filewale) dan panduan OTA downloader
  generik. Paket terindeks terbaru tetap 15.0.0.2000(EX01) per
  ledger; tidak ada yang lebih baru terindeks hari ini.
- **[PRIMER, dibuka langsung 29 Des]** OPPO Security Center
  (security.oppo.com/en/mend): halaman advisories sudah menunjuk
  "Patches package of 12, 2026" (Android Security Bulletin
  Desember 2026), tetapi **tanpa daftar model/build** di halaman
  itu — tidak membuktikan CPH2557 menerima ALPS11059162, dan
  tidak memberi paket untuk diunduh.
  https://security.oppo.com/en/mend
- **[KLAIM/log teknisi, bukan paket]** Postingan 29 Des 2026
  (TSM PRO 2026.12.27) pada CPH2557 menunjukkan patch
  **2026-07-01**, build 9 Jul 2026 — unit patch lama, bukan
  patch Des. Log teknisi lain bulan ini: patch Sep 2026
  (4/10/11 Des). Nol log CPH2557 patch Des 2026.
  https://www.facebook.com/saiman.cross/posts/pfbid0rroAdzVDuLggzGcW1sf9g1vBRNoa6MFNv8erVSXkEH9Ve4ArxgZqNZ5HuJ23MHntl
- **Jebakan kode model:** hasil "CPH2557 Android 15 flash file"
  build `CPH2557_11.F.71_2710_202610301807` adalah **Oppo F25
  Pro 5G, MT6877 (Dimensity 7050)** — kode CPH2557 dipakai dua
  model beda chip. Bukan A79 MT6833, jangan diambil sebagai
  pembanding. https://smgroupmaster.com/files/oppo-f25-pro-5g-cph2557-11-f-71-2710-202610301807-flash-file/30785

Vonis §1: tidak berubah. Yang ditunggu tetap paket OTA/OFP
15.0.0.21xx (atau nomor apa pun berpatch Des 2026+) terindeks
publik; patch level Des pun belum membuktikan ALPS11059162 masuk.

## 2. Samsung SM-A146P/U/U1 — semua tetap EZK1 patch Nov 2026

- **[AGREGATOR terindeks, dibuka langsung via Moli 29 Des]**
  samdb.org tiga model, newest-first:
  - SM-A146P: **A146PXXSMEZK1**, patch Nov 2026, binary 22,
    latest di 47 region, 75 build.
  - SM-A146U: **A146USQSLEZK1**, patch Nov 2026, binary 21,
    latest di 12 region, 36 build.
  - SM-A146U1: **A146U1UESNEZK1**, patch Nov 2026, binary 23,
    latest di 18 region, 45 build.
  https://samdb.org/model/SM-A146P
  https://samdb.org/model/SM-A146U
  https://samdb.org/model/SM-A146U1
- **[AGREGATOR, konsisten]** firmwareindex SM-A146U: latest
  A146USQSLEZK1 rilis 9 Des 2026 (ATT) / 14 Des (TMB);
  droid-developers SM-A146P "Update, 28 December 2026" tetap
  A146PXXSMEZK1 patch 2026-11-05; samfrew XID sama, build
  17 Nov 2026, changelist 31154426. Nol build sesudah EZK1,
  nol patch Des 2026/Jan 2027 di ketiga model.
  https://firmwareindex.com/samsung/sm-a146u/
  https://droid-developers.com/firmware/samsung/galaxy-a14-5g-sm-a146p/

Vonis §2: tidak berubah. Kandidat Samsung pertama tetap build
berikutnya ~Feb 2027 (quarterly, support s.d. 31 Jan 2027).

## 3. Bulletin MediaTek / CVE-2026-68669 PoC / patch diff — nol baru

- **[PRIMER, dibuka langsung via Moli 29 Des]** Bulletin Desember
  2026 tabel Versions berhenti di **2.1 (28 Des 2026,
  +CVE-2027-20602..20604)**; sebelumnya 1.0 (7 Des), 2.0 (18 Des).
  Tidak ada v2.2. Entri CVE-2026-68669 tidak berubah: subcomponent
  preloader, Medium, CWE-787, MT6833 termasuk, Report Source:
  Internal. Indeks bulletin primer: daftar 2026 berhenti di
  Desember (published 2026-12-07), **bulletin Januari 2027 belum
  ada**.
  https://www.mediatek.com/product-security-bulletin/december-2026
  https://www.mediatek.com/product-security-bulletin
- **[PRIMER API, 29 Des]** GitHub Advisory GHSA-rr86-f4f4-q9c3:
  published 2026-12-07T03:32:08Z, updated 2026-12-07T15:32:49Z —
  tidak berubah, isinya ringkasan CVE, bukan PoC.
  GitHub API search repositories `q=CVE-2026-68669` →
  **total_count 0**; `q=ALPS11059162` → **total_count 0**.
  https://github.com/advisories/GHSA-rr86-f4f4-q9c3
- **[AGREGATOR, konsisten]** Feedly (updated 27 Des 2026): "no
  evidence that a public proof-of-concept exists", exploitation
  none. PatchCVE: "No known exploit … no GitHub PoC or
  advisory", record modified 7 Des 2026. CVE Ledger: "Public
  exploits: none known yet", record last updated 7 Des 2026,
  EPSS 0,37% (28 Des), bukan KEV.
  https://feedly.com/cve/CVE-2026-68669
  https://www.patchcve.com/reference/cve/CVE-2026-68669
  https://cveledger.app/cve/CVE-2026-68669
- **[AGREGATOR — klaim gugur, dibuka langsung 29 Des]** SOCRadar
  menulis "PoC repos: 3 / 3 public PoC repositories reported",
  tetapi halaman yang sama hanya mencantumkan 3 referensi
  (bulletin MediaTek, NVD, GHSA yang dilabeli "Exploit, Third
  Party Advisory") dan **tidak menamai satu pun repo PoC**.
  Angka 3 itu tidak terverifikasi dan bertabrakan dengan GH API
  search 0 + Feedly/PatchCVE. Tidak dihitung PoC.
  https://cve.socradar.io/cve/CVE-2026-68669
- **[AGREGATOR — klaim gugur, dibuka langsung 29 Des]** cvefeed
  menulis "1 public PoC/Exploit available at Github" untuk CVE
  ini; satu-satunya repo yang didaftarkannya adalah **repo riset
  BROM P661N sendiri** (lahir 20 Des 2026, "linked 4 different
  CVEs") — repo riset, bukan PoC eksploitasi. False positive
  crawler. https://cvefeed.io/vuln/detail/CVE-2026-68669
- Patch diff publik ALPS11059162: nol. Tidak ada diff, tidak ada
  fixed-version per perangkat yang dinamai sumber mana pun di
  atas (cvedato/everycve: fixed version not listed, record
  terakhir diubah 7 Des 2026).

Vonis §3: tidak berubah. CVE tetap kandidat tanpa PoC; hubungan
TXWIN = CVE ini tetap inferensi belum terkonfirmasi resmi.

## 4. TXWIN / log BROM 0x0003 / PL exploit MT6833 Transsion — nol baru

- **[PRIMER GitHub API via Moli, 29 Des]** TXWIN
  `kasnria001/mtk_preloader_txwin_exploit`: head commit tetap
  `64fad050e28d38d39b481482a6b23ecdaaded87d` (6 Des 2026,
  "Update README to remove leaked content details"),
  `pushed_at` 2026-12-07T02:15:29Z, forks_count 5 (fork terbaru
  dibuat 16 Des 2026, semua `pushed_at` ≤7 Des),
  open_issues_count 0, daftar issue kosong. Satu-satunya komentar
  commit (19 Des 2026) bukan teknis. Nol update.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- Query 29 Des `"pid_0003" MT6833 Infinix Tecno itel BROM`:
  **nol log 0x0003 Transsion MT6833**. Satu-satunya log pid_0003
  MT6833 yang muncul = Xiaomi evergo (preloader_evergo.bin,
  UMT, Jan 2024, config SBA+SLA+DAA) — brand/chip-generasi lain,
  bukan Transsion. Sisanya panduan driver/BROM generik.
  https://forum.gsmhosting.com/vbb/f970/28-01-24-umtv2-umtpro-ultimatemtk2-v1-1-infinix-tecno-itel-preloader-mode-3259702/index2.html
- Query EN/ID PL exploit P661N/MT6833 Transsion 29 Des: jenuh di
  listing lama (Hovatek "don't work on 2024 security patch and
  above", AMT/TFM/TSM "P661N – AUTH" berbayar tanpa log).
  Vendor gelombang Desember tidak bergerak hari ini:
  MDMFixTool MT6833 preloader mode tetap klaim 24 Des (entri
  thread berikutnya 26 Des = Samsung FRP, bukan MT6833);
  Cheetah AntiCrack tetap v2026.12.18.107.0 (18 Des, MT6833 hanya
  Oppo/Realme/OnePlus); UnlockTool terbaru tetap
  **2026.12.27.0** (checked 29 Des 07:30, MT6765/MT6768
  Transsion + Exynos 850, MT6833 tidak ikut). Nol log sukses
  baru dari nama mana pun.
  https://gsmrent.ru/forum/topic/79-obnovleniya-mdmfix
  https://cheetah-tool.com/updates/10/380
  https://tsmtool.ru/en/download/unlocktool/

Vonis §4: tidak berubah, konsisten brutal5: yang menyeberang ke
Transsion MT6833 adalah klaim preloader-mode berbayar tanpa log,
bukan pintu BROM 0x0003.

## Kesimpulan

Cek live putaran 6 (29 Des 2026 ±10:42–10:45 WIB; 10 query web
EN/ID + sumber primer dibuka langsung: bulletin+indeks MediaTek,
OPPO Security Center, GitHub API TXWIN/GHSA/search, samdb
P/U/U1, deviceinfo A79; agregator SOCRadar/cvefeed dibuka untuk
menguji klaim PoC-nya): **vonis ledger/pembanding tidak berubah
di keempat pertanyaan.** Tidak ada bahan pasca-patch yang bisa
diambil hari ini, jadi tidak ada unduhan BL/firmware dan tidak
ada ukuran file untuk dicatat.

Pantau berikutnya (tidak berubah dari pembanding-pasca-patch):
(a) paket Oppo A79 5G 15.0.0.21xx/berpatch Des 2026+ begitu
terindeks — hati-hati tabrakan kode CPH2557 F25 Pro MT6877;
(b) Samsung A14 5G build sesudah EZK1 (~Feb 2027, sebelum
support berakhir 31 Jan 2027); (c) bulletin MediaTek Jan 2027 /
v2.2; (d) log sukses MDMFixTool/T-Tool MT6833 Transsion atau
log pid_0003 Transsion MT6833 dari siapa pun. Begitu (a)/(b)
muncul: catat build/patch level/link persis, ambil BL/preloader
saja, diff lawan EZK1. Prioritas lapangan tetap capture Phoenix
unit brick (anonim) dulu.

Batas sapuan: grup privat Telegram/WhatsApp/Facebook, menu vendor
sesudah login, database firmware/DA berbayar, OTA yang belum
terindeks, dan log teknisi tak terindeks tidak terjangkau.
Ketiadaan di publik ≠ bukti mutlak tidak ada; cukup untuk vonis
"tidak terbukti, tidak berubah".

