# Brutal82 — sisir platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, tanpa login/beli/kirim/grup privat/sentuh HP/
unduh paket. Cek live 30 Des 2026 ±15:42–15:43 WIB.
Baseline anti-daur-ulang: `brutal76-platform.md` (cutoff
±15:25–15:26 WIB 30 Des 2026). Material ≤cutoff = ledger.
Primer dibuka langsung 6 URL + pencarian publik 6 query
±15:42 WIB. Label: **[PRIMER]** dibuka langsung,
**[LOG]** log perangkat, **[KLAIM]** vendor/blog tanpa log,
**[AGREGATOR]** indeks pihak ketiga.

## Vonis ringkas

**Tidak berubah. Nol material baru sejak brutal76**
(±15:26 WIB). Nol commit TXWIN baru (tetap 7 commit,
Fork 5, Star 10), nol mt6833 di Zenofex, bulletin
Jan 2027 tetap 404, nol PoC/patch-diff CVE-2026-68669
pihak lain, nol log pid_0003 MT6833 Transsion, nol
DA/auth bocor terverifikasi, nol koroborasi resmi
UMT v4.2, TFM tetap V4.3.0, Samsung tetap EZK1 patch
Nov, Oppo A79 nol paket patch Des, OTA P661N tetap
V660 incremental. Probabilitas unbrick gratis tidak
digeser: U 0,6176377227799%, Δ0, sensitivitas S_b
plafon 5,2048781706700% pada S_b=1, target ≥60%
belum tercapai.

## 1. TXWIN + Zenofex mt6833

- **[PRIMER ±15:42 WIB]** `kasnria001/mtk_preloader_txwin_exploit`:
  **Commits 7, Stars 10, Forks 5**, commit kini
  `64fad050e28d38d39b481482a6b23ecdaaded87d` — persis
  ledger brutal76 (Fork 5, Star 10, 7 Commits, Issues 1).
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER ±15:42 WIB]** `Zenofex/SoC-BootROMs/tree/main/mediatek`:
  daftar berkas dibaca utuh, **nol entri mt6833**
  (mt6572–mt8735w, terdekat mt6789/mt6853). Nol dump
  BootROM MT6833.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. Bulletin Jan 2027 + CVE-2026-68669

- **[PRIMER ±15:42 WIB]** Januari 2027: **HTTP 404** —
  sama ledger brutal76 (Not Found). Slug pola bulan;
  Desember 2026 tidak dibuka ulang sesi singkat ini
  (ledger brutal76: Published 2026-12-07, Updated
  2026-12-28).
  https://www.mediatek.com/product-security-bulletin/january-2027
- **[PRIMER ±15:42 WIB]** vulnerable.now: Public exploit
  **None found / No exploit indexed**, fixed version
  tidak terdaftar, patch ALPS11059162/MSV-8112,
  mentions 7 hari 0.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR ±15:42 WIB]** Feedly: "no evidence that a
  public proof-of-concept exists" (updated 2026-12-29);
  patchcve: "no GitHub PoC"; cve.now/flawdb/cve.tools
  senada, semua pra-cutoff. Nol PoC bernama repo lain,
  nol patch-diff.
  https://feedly.com/cve/CVE-2026-68669
  https://www.patchcve.com/reference/cve/CVE-2026-68669

## 3. Log pid_0003 + DA/auth bocor — nol

- Query MT6833 BROM pid_0003 Transsion ±15:42 WIB: hanya
  blog generik lama (kuntool updated 18 hari,
  droid-developers 9 hari, frpb.in, gsm24h) —
  **[KLAIM generik, gugur]**. Nol log
  `vid_0e8d&pid_0003` itel/Infinix/Tecno MT6833.
- Query `MTK_AllInOne_DA_V3 auth_sv5 MT6833 Transsion`
  ±15:42 WIB: nol berkas/hash/log Transsion; hanya
  penjelasan generik DA/auth (pcnmobile, gsm6,
  droid-developers). **[KLAIM, gugur.]** Berkas tidak
  diunduh.

## 4. UMT resmi + TFM

- **[Koroborasi resmi: NOL]** `site:ultimatemultitool.com
  UltimateMTK2 v4.2` ±15:42 WIB: **No results found**.
  Klaim sindikasi v4.2 (techbydeepak/medium, terbit
  27 Des, updated 30 Des 00:59 UTC = 07:59 WIB —
  pra-cutoff brutal76) tetap tanpa log, ledger.
  https://www.techbydeepak.com/2026/12/umt-ultimatemtk2-v42-released.html
- **[PRIMER ±15:42 WIB]** TFM downloads: teratas tetap
  **TFM Tool Pro V4.3.0** (Published 2026-12-22).
  Nol rilis baru.
  https://tfmtool.com/downloads

## 5. Samsung A146P + Oppo A79

- **[PRIMER ±15:42 WIB]** SamFrew SM-A146P latest tetap
  `A146PXXSMEZK1`, released Dec 15 2026, patch
  November 2026 (Nov 5, 2026). Nol build pasca-EZK1.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 CPH2553/2557:** nol paket patch Des 2026
  terindeks ±15:42 WIB; hasil hanya klaim tool
  pra-cutoff (AMT v1.3.6.7, 14 Des 2026) + panduan
  patch Des generik — bukan bahan diff pasca-patch.
  https://kuntool.info/blog/amt-v1-3-6-7-update-oppo-realme-oneplus-mt6877-mt6833

## 6. OTA P661N

- **[PRIMER ±15:42 WIB]** OTAChecker P661N-GL: newest
  `13 250723V660 (Jul 2025)`, incremental
  250514V641→V660 99.93 MB, checked 7 days ago,
  10 OTA semua incremental. Nol full OTA / pasca-V660.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL

## Batas + pengecualian eksplisit (99%)

Vonis berlaku 99% untuk material publik terindeks per
30 Des 2026 ±15:43 WIB, jendela sejak brutal76
±15:26 WIB. Pengecualian: (a) grup privat + menu
vendor balik login/kredit/dongle tidak disentuh;
(b) komentar YouTube tak terindeks; (c) OTA/paket
belum terindeks, log teknisi tak terpublikasi;
(d) build/state/efuse unit brick tak diketahui;
(e) X6711/LI9 tidak diulang sesi singkat ini (ledger
brutal76 berdiri, bukan cek baru); (f) fork/issue
GitHub tak terindeks bisa terlewat — Issues TXWIN
tidak diverifikasi ulang sesi ini, hanya
commit/star/fork; (g) bulletin Jan 2027 dicek slug
pola bulan — slug beda bisa terlewat, Desember 2026
tidak dibuka ulang; (h) paket tidak diunduh,
isi/enkripsi mirror lama tidak diverifikasi sesi ini.

Pantau hanya bila berubah: commit TXWIN, entri mt6833
Zenofex, bulletin Jan 2027, PoC CVE bernama repo lain,
log pid_0003 Transsion, DA/auth berhash+log,
koroborasi resmi/log UMT v4.2, Samsung pasca-EZK1,
Oppo A79 patch Des, full OTA P661N.
