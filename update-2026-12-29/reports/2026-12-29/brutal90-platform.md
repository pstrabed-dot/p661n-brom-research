# Brutal90 — sisir platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, tanpa login/beli/kirim/grup privat/sentuh HP/
unduh paket. Cek live 30 Des 2026 ±15:52–15:53 WIB.
Baseline anti-daur-ulang: `brutal82-platform.md` (cutoff
±15:42–15:43 WIB 30 Des 2026); angka U/plafon dari
`brutal89-sintesis-mentok.md`. Material ≤cutoff = ledger.
Primer dibuka langsung 9 URL (1× 404) + pencarian publik
11 query ±15:52–15:53 WIB. Label: **[PRIMER]** dibuka
langsung, **[LOG]** log perangkat, **[KLAIM]** vendor/blog
tanpa log, **[AGREGATOR]** indeks pihak ketiga.

Catatan kesegaran: sebagian salinan primer bercap crawl
08:42 UTC = 15:42 WIB (persis jendela brutal82), LI9
08:44 UTC = 15:44 WIB, Feedly 08:53 UTC = 15:53 WIB.
Jadi primer bercap 15:42 membuktikan keadaan pada cutoff,
bukan sesudahnya; jendela pasca-cutoff ditutup query
pencarian live ±15:52–15:53 WIB + 404 bulletin + Feedly
segar. Lihat pengecualian (f).

## Vonis ringkas

**Tidak berubah. Nol material baru sejak brutal82**
(±15:43 WIB). Nol commit TXWIN baru (tetap 7 commit,
Fork 5, Star 10, commit `64fad05…`), nol mt6833 di
Zenofex, bulletin Jan 2027 tetap HTTP 404, nol
PoC/patch-diff CVE-2026-68669 pihak lain, nol log
pid_0003 MT6833 Transsion, nol DA/auth bocor
terverifikasi, nol koroborasi resmi UMT v4.2, TFM tetap
V4.3.0, Samsung A146P tetap EZK1 patch Nov 2026, Oppo
A79 nol paket patch Des 2026, OTA P661N tetap V660
incremental, listing X6711 V833 + LI9 V933/V1002 tidak
berubah. Probabilitas unbrick gratis tidak digeser:
U 0,6176377227799%, **Δ0**, plafon sensitivitas S_b
5,2048781706700% pada S_b=1, target ≥60% belum tercapai.

## 1. TXWIN + Zenofex mt6833

- **[PRIMER, crawl 15:42 WIB]** `kasnria001/mtk_preloader_txwin_exploit`:
  **Commits 7, Stars 10, Forks 5, Releases 0**, commit
  kini `64fad050e28d38d39b481482a6b23ecdaaded87d` —
  persis ledger brutal82. Query nama repo ±15:53 WIB
  nol hasil repo/fork/issue baru (hasil hanya mtkclient/
  topik generik pra-cutoff).
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, crawl 15:42 WIB]** `Zenofex/SoC-BootROMs/tree/main/mediatek`:
  daftar berkas dibaca utuh (mt6572–mt8735w, terdekat
  mt6789/mt6853/mt6855), **nol entri mt6833**. Query
  `"mt6833.bootrom" OR "MT6833 BootROM" dump Zenofex`
  ±15:53 WIB: nol dump baru, hanya repo Zenofex
  (updated 22 hari) + topik brom generik.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. Bulletin Jan 2027 + CVE-2026-68669

- **[PRIMER ±15:53 WIB]** Januari 2027: **HTTP 404** —
  sama ledger brutal82. Query bulletin Jan 2027
  ±15:53 WIB: hasil teratas tetap bulletin Desember
  2026 (Published 2026-12-07), nol halaman Jan 2027
  terindeks. Slug pola bulan; Desember 2026 tidak
  dibuka ulang sesi ini.
  https://www.mediatek.com/product-security-bulletin/january-2027
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER, crawl 15:42 WIB]** vulnerable.now: Public
  exploit **None found / No exploit indexed**, fixed
  version tidak terdaftar, patch ALPS11059162/MSV-8112,
  mentions 7 hari 0, record last updated Dec 7 2026.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR, crawl 15:53 WIB]** Feedly segar:
  "no evidence that a public proof-of-concept exists",
  Updated 2026-12-29T11:05:33Z — pra-cutoff. Query PoC
  ±15:53 WIB: patchcve "no GitHub PoC", flawdb/blacktree/
  zerokev senada, semua pra-cutoff. Nol PoC bernama repo
  lain, nol patch-diff.
  https://feedly.com/cve/CVE-2026-68669
  https://www.patchcve.com/reference/cve/CVE-2026-68669

## 3. Log pid_0003 + DA/auth bocor — nol

- Query `MT6833 BROM pid_0003 itel Infinix Tecno log`
  ±15:53 WIB: hanya blog generik lama (droid-developers
  updated 9 hari, frpb.in, topik brom GitHub crawl
  2 hari, TFM forum 8 Des, sindikasi UMT pra-cutoff) —
  **[KLAIM generik, gugur]**. Nol log
  `vid_0e8d&pid_0003` itel/Infinix/Tecno MT6833, nol
  **[LOG]** perangkat.
- Query `MTK_AllInOne_DA_V3 auth_sv5 MT6833 Transsion`
  ±15:53 WIB: nol berkas/hash/log Transsion; hanya
  penjelasan generik DA/auth (pcnmobile, gsm6, sekin,
  androidmobiles) — **[KLAIM, gugur]**. Berkas tidak
  diunduh.
  https://pcnmobile.com/what-do-the-download-agent-scatter-and-authentication-files-do-in-sp-flash-tool/
  https://gsm6.com/mtk-auth-da-file-download-agent-matching/

## 4. UMT resmi + TFM

- **[Koroborasi resmi: NOL]** `site:ultimatemultitool.com
  UltimateMTK2 v4.2` ±15:53 WIB: **No results found** —
  sama brutal76/82. Klaim sindikasi v4.2 (techbydeepak,
  updated 8 jam lalu = pra-cutoff) tetap tanpa log,
  ledger. Nol log sesi UMT MT6833/P661N/X6711.
  https://www.techbydeepak.com/2026/12/umt-ultimatemtk2-v42-released.html
- **[PRIMER, crawl 15:42 WIB]** TFM downloads: teratas
  tetap **TFM Tool Pro V4.3.0** (Published 2026-12-22).
  Nol rilis baru.
  https://tfmtool.com/downloads

## 5. Samsung A146P + Oppo A79

- **[PRIMER, crawl 15:42 WIB]** SamFrew SM-A146P latest
  tetap `A146PXXSMEZK1`, released Dec 15 2026, patch
  November 2026 (Nov 5, 2026), 49/51 region. Query
  A146P ±15:53 WIB: nol build pasca-EZK1 (droid-
  developers update 28 Des tetap EZK1; SamMobile
  16 Des EZK1).
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 CPH2553/2557:** nol paket patch Des 2026
  terindeks ±15:53 WIB; hasil hanya klaim tool
  pra-cutoff (Cheetah 10 Des 2026, MT6833 BETA) +
  panduan patch Des generik + satu OTA manual patch
  November 2026 — bukan bahan diff pasca-patch.
  https://cheetah-tool.com/updates/10/377

## 6. OTA P661N + mirror X6711/LI9

- **[PRIMER, crawl 15:42 WIB]** OTAChecker P661N-GL:
  newest `13 250723V660 (Jul 2025)`, incremental
  250514V641→V660 99.93 MB, checked 7 days ago,
  10 OTA semua incremental. Query OTA P661N ±15:53 WIB:
  nol full OTA / pasca-V660 (hasil hanya listing
  firmware generik pra-cutoff).
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **[PRIMER, crawl 28 Des 19:18 UTC]** X6711 listing
  tidak berubah: `X6711-H333EHI-U-GL-250219V833`,
  Published 2026-12-21. Query nama persis ±15:53 WIB:
  hanya listing yang sama + noise. Nol mirror/build
  X6711 baru (V840 tetap terkunci akses, ledger).
  https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/
- **[PRIMER, crawl 15:44 WIB]** LI9 listing tidak
  berubah: *Last Updated: December 7, 2026*, Latest
  Build **V1002**, Firmware Version V1002/V933, berkas
  tampak `LI9-H335AB-U-OP-240314V1002` 6.1 GB; V933
  hanya disebut di tabel (isi `250805V933DevT` ledger
  brutal61/62 tidak tampil di salinan ini). Query LI9
  ±15:53 WIB: nol build/mirror baru. Paket tidak
  diunduh, isi/enkripsi tidak diverifikasi sesi ini.
  https://lexzytechinc.com/tecno-pova-6-pro-li9-firmware/

## Batas + pengecualian eksplisit (99%)

Vonis berlaku 99% untuk material publik terindeks per
30 Des 2026 ±15:53 WIB, jendela sejak brutal82
±15:43 WIB. Pengecualian: (a) grup privat + menu
vendor balik login/kredit/dongle tidak disentuh;
(b) komentar YouTube tak terindeks; (c) OTA/paket
belum terindeks, log teknisi tak terpublikasi;
(d) build/state/efuse unit brick tak diketahui;
(e) fork/issue GitHub tak terindeks bisa terlewat —
Issues TXWIN tidak tampil di salinan primer sesi ini,
hanya commit/star/fork/release; (f) sebagian salinan
primer bercap crawl 15:42 WIB (=cutoff brutal82),
bukan fetch segar pasca-cutoff — perubahan 15:43–15:53
WIB hanya tertutup query pencarian live + 404 bulletin
+ Feedly crawl 15:53 WIB, jadi perubahan primer yang
belum terindeks pencarian bisa terlewat; (g) bulletin
Jan 2027 dicek slug pola bulan — slug beda bisa
terlewat, Desember 2026 tidak dibuka ulang; (h) paket
tidak diunduh, isi/enkripsi mirror X6711/LI9 lama tidak
diverifikasi sesi ini; (i) query OR gabungan
P661N/X6711/LI9 menghasilkan noise generik nol relevan
— bukan bukti, diganti query nama-persis terpisah di §6.

Pantau hanya bila berubah: commit TXWIN, entri mt6833
Zenofex, bulletin Jan 2027, PoC CVE bernama repo lain,
log pid_0003 Transsion, DA/auth berhash+log,
koroborasi resmi/log UMT v4.2, Samsung pasca-EZK1,
Oppo A79 patch Des, full OTA P661N, mirror/build baru
X6711/LI9.
