# Brutal92-5 — sisir platform semua: MT6833 BROM/auth/UMT v3.2/TXWIN/pid_0003 Transsion (30 Des 2026)

Web/GitHub/XDA/Reddit/YouTube/Telegram publik/Facebook
publik saja. Tanpa login/beli/perangkat/unduh paket-exe/
kirim pesan/grup privat. Facebook hanya post publik yang
terbaca tanpa akun lewat indeks + 1 post dibuka langsung
tanpa login (celah di §7). Cek live 30 Des 2026
±19:44–19:46 WIB; primer GitHub/Telegram crawl
12:45 UTC = 19:45 WIB. Baseline anti-daur-ulang:
`brutal90-platform.md` (cutoff ±15:53 WIB) +
`brutal91-diff-platform.md` (cutoff 19:01 WIB) +
`brutal91-gabungan-txwin-ep0.md`. Material ≤19:01 WIB =
ledger. Label: **[PRIMER]** dibuka langsung sesi ini,
**[LOG]** log perangkat, **[KLAIM]** vendor/blog/video
tanpa log sesi, **[AGREGATOR]** indeks pihak ketiga.

## Vonis ringkas

**Tidak berubah. Nol material baru sejak brutal91
(19:01 WIB), nol material pengubah keputusan di semua
platform.** TXWIN tetap 7 commit `64fad05…`, Zenofex
tetap nol mt6833, bulletin Jan 2027 tetap HTTP 404,
CVE-2026-68669 tetap nol PoC/patch-diff pihak lain,
UMT v3.2 tetap klaim test-point+dongle+Oppo-teruji
3 Mar 2026, nol log `pid_0003` MT6833 Transsion
(itel/Infinix/Tecno), nol DA/auth bocor terverifikasi,
Reddit nol hasil, XDA/YouTube/Telegram/Facebook hanya
material ledger pra-cutoff. **ΔU jujur = 0,00pp**:
U tetap 0,6176377227799%, plafon sensitivitas S_b=1
5,2048781706700% (angka brutal89/91, tidak dihitung
ulang sesi ini), target ≥60% belum tercapai. Tidak ada
alasan menaikkan/menurunkan massa dari sisir ini:
yang ditemukan hanya pengulangan klaim vendor berbayar
tanpa log Transsion, dan ketiadaan bukti baru bukan
bukti baru.

## 1. GitHub — TXWIN, Zenofex, repo MT6833 lain

- **[PRIMER, crawl 19:45 WIB]**
  `kasnria001/mtk_preloader_txwin_exploit`: **Commits 7,
  Stars 10, Forks 5, Releases 0**, commit kini
  `64fad050e28d38d39b481482a6b23ecdaaded87d`, dibuat
  2026-11-26 — persis brutal90/91. README sama: V5
  TX-pointer / V6 EP-struct, syarat paket High-Speed
  0x200, tanpa target MT6833/P661N bernama. Zip repo
  tidak diunduh. Query nama repo sesi ini nol
  fork/issue/repo TXWIN baru terindeks.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, crawl 19:45 WIB]**
  `Zenofex/SoC-BootROMs/tree/main/mediatek`: daftar
  dibaca utuh sesi ini (mt6572–mt8735w; terdekat
  mt6789/mt6853/mt6855/mt6877), **nol entri mt6833**.
  Query dump BootROM MT6833 sesi ini: hanya repo
  Zenofex itu sendiri + repo ledger lama, nol dump baru.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek
- Repo MT6833 lain yang muncul = ledger, bukan
  Transsion: `triath/samsung-mtk-brom-rescue` (Samsung
  A14 5G SM-A146U, dibuat 2026-11-08, BROM via
  mtkclient — config Samsung, tidak transferable),
  `Jz8Root/xiaomi-hyperos-bootloader-unlock` (Xiaomi,
  syarat Kamakiri/BROM dulu), mtkclient generik
  (README: DAA+SLA+Remote-Auth = "no public solution
  currently exists"). Nol repo auth-bypass Transsion
  MT6833 baru.
  https://github.com/triath/samsung-mtk-brom-rescue

## 2. Web — bulletin, CVE-2026-68669, pid_0003, DA/auth

- **[PRIMER ±19:45 WIB]** Bulletin Januari 2027:
  **HTTP 404** — sama brutal90/91. Slug pola bulan;
  slug beda bisa terlewat (pengecualian §7).
  https://www.mediatek.com/product-security-bulletin/january-2027
- **[AGREGATOR]** CVE-2026-68669: preloader OOB write
  missing bounds check, Patch ALPS11059162 / MSV-8112,
  MT6833 termasuk, published 7 Des 2026, fixed version
  tidak terdaftar, PatchCVE "no GitHub PoC", SSVC
  exploitation None, Feedly updated 2026-12-29 —
  semua pra-cutoff. Nol PoC bernama repo lain, nol
  patch-diff, nol exploit-db/KEV.
  https://www.patchcve.com/reference/cve/CVE-2026-68669
  https://feedly.com/cve/CVE-2026-68669
- Query `"pid_0003" MT6833 itel Infinix Tecno BROM log`
  ±19:45 WIB: **[LOG] yang ditemukan bukan Transsion**
  — Xiaomi evergo/Redmi Note 10 5G (UMT v1.1,
  31 Jan 2024, `vid_0e8d&pid_0003`, Hw MT6833,
  SBA/SLA/DAA True → exploit → DA internal; config
  Xiaomi, ledger brutal91) + Aqua Redmi Note 10 5G
  lama. Sisanya panduan driver/BROM generik
  **[KLAIM]**. **Nol log pid_0003 itel/Infinix/Tecno
  MT6833.**
  https://forum.gsmhosting.com/vbb/f970/28-01-24-umtv2-umtpro-ultimatemtk2-v1-1-infinix-tecno-itel-preloader-mode-3259702/index2.html
- Query P661N BROM/auth ±19:45 WIB: Phoenix V7.0.5/
  V8.1.0 klaim lama (Nov–Des 2025, P661N terdaftar,
  auth server — ledger; sesi pemilik unit donor nyata gagal, kredit
  terpakai, capture/error belum diketahui), Hovatek
  lama ("don't work on 2024 security patch and above"),
  XDA lama P661N auth-bypass gagal. Nol metode
  software publik baru, nol DA/auth berhash+log.
  https://t.me/s/PhoenixServiceToolUpdates/1991
  https://www.hovatek.com/forum/post-251387.html
- Klaim vendor Des 2026 yang muncul lagi = ledger:
  Cheetah V2026.12.18.107.0 (18 Des, AntiCrack
  BROM/preloader Tecno/Infinix/itel + MT6833 full
  Oppo/Realme/OnePlus), AMT v1.3.6.7 (27 Des),
  TSM 2026.12.14/17/27, MDMFixTool 24 Des. Semua
  **[KLAIM]** berbayar/server/dongle tanpa log sesi
  Transsion MT6833 pid_0003; tidak ada yang berubah
  kelasnya sesi ini.
  https://cheetah-tool.com/updates/10/380

## 3. UMT v3.2 — primer Telegram + sindikasi + resmi

- **[PRIMER Telegram publik, crawl 19:45 WIB]**
  `telegram.me/s/umtdongle` menampilkan rilis
  [03-03-26] UltimateMTK2 v3.2 persis ledger: BROM
  exploit baru MT6833+MT6877, wajib preloader valid +
  test-point benar, lepas TP saat BROM terdeteksi,
  jangan short GND, model teruji A79 5G (CPH2553) +
  F27 Pro+ 5G (CPH2643) preloader termasuk paket,
  force-BROM mungkin gagal di security baru pakai TP,
  unduh via UMT Card Manager (dongle/box). Nol post
  UMT MT6833/Transsion lebih baru di salinan publik ini.
  https://telegram.me/s/umtdongle
- Sindikasi sekelas (semua 3–6 Mar 2026, pra-cutoff):
  Martview, GsmMeta (updated 2026-12-30T06:48Z =
  13:48 WIB, sebelum cutoff brutal91 — bukan material
  baru), Facebook publik 4–6 Mar 2026 (satu varian
  menyebut A78 5G CPH2653 — inkonsistensi sindikasi).
  Komentar Facebook terindeks malah memuat laporan
  gagal sebagian model pasca-v3.2 — bukan log sukses
  Transsion.
  https://www.martview-forum.com/threads/03-03-26-umtv2-umtpro-ultimatemtk-v3-2-new-brom-exploit-for-mt6877-and-mt6833.179788/
  https://gsmmeta.com/news/umt-mtk-v32-released-03-03-2026-download-link
- **[Koroborasi resmi: tetap NOL terindeks]**
  `site:ultimatemultitool.com UltimateMTK v3.2 v4.2
  MT6833` ±19:45 WIB: **No results found** — sama
  brutal76/82/90. Nol log sesi UMT di P661N/itel/
  Infinix/Tecno MT6833, nol log pid_0003 Transsion.
- **Kenapa ΔU 0:** masuknya test-point (hardware,
  ditolak user untuk kasus ini) + dongle berbayar +
  model teruji Oppo saja. Tidak menjawab gerbang-1
  (masuk BROM software tanpa bongkar) maupun SLA DA2
  Transsion. Yang mengubah kelas: log sesi Transsion
  MT6833 pid_0003 + tulis sukses tanpa TP/dongle —
  tidak ditemukan di platform mana pun sesi ini.

## 4. XDA + Reddit

- **XDA** (query site:xdaforums.com MT6833 BROM/auth/
  Transsion/P661N ±19:45 WIB): hasil lama semua —
  kamakiri/bypass_utility (2021, mt6833 terdaftar,
  syarat sudah BROM), Samsung A22 5G test-point,
  Redmi Note 10 5G/camellia, REVVL MT6833, thread
  P661N/X6711 auth-bypass gagal. Nol TXWIN, nol
  metode Transsion baru, nol post pasca-cutoff relevan.
  https://xdaforums.com/t/mod-dev-mediatek-mtk-auth-bypass-sla-daa-utility.4232377
- **Reddit** (`site:reddit.com MT6833 BROM itel P55 5G
  brick auth bypass`): **No results found** — sama
  brutal91. Nol thread/log.

## 5. YouTube

Query site:youtube.com MT6833 BROM/UMT v3.2/Transsion
±19:45 WIB: teratas UMT v3.3 klaim lama (293 hari,
"enhanced BROM exploit MT6877/MT6833", tanpa log
P661N/Transsion terverifikasi dari metadata), TSM
2026.12.14, TMT Pro, MRST, Pandora, TFM — semua
**[KLAIM]** ledger. Nol video TXWIN bernama, nol log
pid_0003 Transsion, nol video pasca-cutoff relevan.
Komentar tak terindeks = pengecualian §7.
https://www.youtube.com/watch?v=m3Tin7coDpQ
https://www.youtube.com/watch?v=1qMzje_sPjQ

## 6. Telegram publik + Facebook publik

- **Telegram publik** (query site:t.me MT6833 BROM/
  preloader/Transsion): UMT dongle (§3), Chimera
  (Oppo MT6833 A79 teruji, solusi s.d. patch Feb 2024),
  TSM 2026.12.08–27, CF-Tools/T-Tool/SIMUnlocker
  klaim preloader-exploit lama, Griffin-Unlocker
  klaim generik "bypass SLA/DAA MT6833 no testpoint"
  tanpa log/model Transsion. Semua **[KLAIM]** ledger/
  pra-cutoff; nol log sesi Transsion MT6833, nol
  TXWIN, nol post pasca-19:01 WIB terindeks.
  https://t.me/s/chimeratool_offical?before=249
  https://t.me/s/maz_gadget
- **Facebook publik** (query site:facebook.com MT6833
  preloader/BROM/Transsion): teratas sindikasi
  MDMFixTool 24 Des 2026 "World First MT6833
  Preloader Mode" Tecno/Infinix/itel di banyak grup
  publik + TSM 17 Des — ledger brutal91. Satu post
  dibuka langsung tanpa akun sesi ini: Mobile
  Hardware and Software, posted 2026-12-26 22:09,
  grafis MDMFixTool yang sama, 2 likes 0 comments —
  **[KLAIM grafis]**, nol log sesi, nol model/patch/
  pid. Nol post Facebook pasca-cutoff terindeks.
  https://www.facebook.com/aqeelmobilezone/posts/pfbid0qrhL7hgvLEi7mkiWMq2Rm72wV7oQPKUWpCZd72Q7PKTXHjaRvumMbHShBJb2kEyNl
  https://www.facebook.com/permalink.php?story_fbid=pfbid02sLCxpQPPf1tb23565Fqu7aP8TUCCdurCV5ajWKkoCjeM4fJRjvQNmhqSWVdznDDBl&id=61596352569556

## 7. Batas + celah eksplisit (99%)

Vonis berlaku 99% untuk material publik terindeks per
30 Des 2026 ±19:46 WIB, jendela sejak brutal91
19:01 WIB. Pengecualian: (a) **Facebook: hanya post
publik terindeks pencarian + 1 post dibuka tanpa akun;
grup privat, post tak terindeks, komentar di balik
login, dan isi gambar/video di luar ringkasan indeks
tidak terjangkau — celah terbesar sisir ini**;
(b) grup/channel Telegram privat + menu vendor balik
login/kredit/dongle tidak disentuh; (c) komentar
YouTube tak terindeks; (d) fork/issue GitHub tak
terindeks bisa terlewat — Issues TXWIN tidak tampil
di salinan primer, hanya commit/star/fork/release;
(e) bulletin Jan 2027 slug pola bulan saja;
(f) log teknisi tak terpublikasi / belum terindeks
menit-menit terakhir bisa terlewat; (g) paket/exe
tidak diunduh, klaim vendor tidak diuji perangkat.

Pantau hanya bila berubah: commit/fork TXWIN, entri
mt6833 Zenofex, bulletin Jan 2027, PoC/patch-diff
CVE-2026-68669 bernama repo lain, log pid_0003
Transsion MT6833, DA/auth berhash+log, log sesi
UMT/MDMFixTool/Cheetah/TSM di Transsion MT6833
tanpa TP/dongle/server, thread XDA/Reddit/YouTube/
Telegram/Facebook publik baru yang memuat log (bukan
grafis klaim).

**Vonis akhir brutal92-5: semua platform (web, GitHub,
XDA, Reddit, YouTube, Telegram publik, Facebook
publik-tanpa-akun) nol material baru sejak brutal91
19:01 WIB per 30 Des 2026 ±19:46 WIB — TXWIN diam
7 commit `64fad05…`, Zenofex nol mt6833, bulletin
Jan 2027 404, CVE-2026-68669 nol PoC/patch-diff,
UMT v3.2 tetap test-point+dongle+Oppo 3 Mar 2026
tanpa koroborasi resmi terindeks/log Transsion,
nol log pid_0003 Transsion MT6833; ΔU = 0,00pp,
U tetap 0,6176377227799%, target ≥60% belum tercapai.**
