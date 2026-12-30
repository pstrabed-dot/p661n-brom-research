# Brutal66 — sisir platform publik P661N/MT6833 (30 Des 2026)

Web publik saja, tanpa login/beli/kirim/grup privat/sentuh HP/
unduh paket. Cek live 30 Des 2026 ±14:56–14:58 WIB.
Baseline anti-daur-ulang: `brutal64-platform.md` (cutoff
±14:42 WIB 30 Des 2026). Material ≤cutoff = ledger.
Primer Moli (browser lokal, 14:56:36–14:57:48 WIB, 10 fetch) + `browser.search` 11 query
±14:56–14:57 WIB. Label: **[PRIMER]** dibuka langsung,
**[LOG]** log perangkat, **[KLAIM]** vendor/blog tanpa log,
**[AGREGATOR]** indeks pihak ketiga.

## Vonis ringkas

**Tidak berubah. Nol material baru sejak brutal64**
(±14:42 WIB). Nol commit/issue TXWIN baru, nol mt6833 di
Zenofex, nol bulletin Jan 2027, nol PoC/patch-diff
CVE-2026-68669 pihak lain, nol log pid_0003 MT6833 Transsion,
nol DA/auth bocor terverifikasi, nol koroborasi resmi/log
UMT v4.2, TFM tetap V4.3.0, Samsung tetap EZK1 patch Nov,
Oppo A79 nol paket patch Des, OTA P661N tetap V660
incremental, X6711 V833 listing sama / V840 nol, LI9 V933DevT
tautan tetap `#`. Probabilitas unbrick gratis tidak digeser.

## 1. TXWIN + Zenofex

- **[PRIMER Moli ±14:56 WIB]** `kasnria001/mtk_preloader_txwin_exploit`:
  **Fork 5, Star 10, 7 Commits, Issues 1** — persis ledger.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER Moli ±14:57 WIB]** `Zenofex/SoC-BootROMs/tree/main/mediatek`:
  `grep -ci mt6833` = **0**. Nol dump BootROM MT6833.
  https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

## 2. CVE-2026-68669 + bulletin

- **[PRIMER Moli ±14:57 WIB]** Januari 2027
  (`.../january-2027`): **Not Found / "page you requested is
  not available"**. Desember 2026: **Published 2026-12-07 |
  Updated 2026-12-28** — sama ledger.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[PRIMER Moli ±14:57 WIB]** vulnerable.now: Public exploit
  **None found / No exploit indexed**, patch ALPS11059162/
  MSV-8112 tanpa fixed version.
  https://vulnerable.now/CVE-2026-68669
- **[AGREGATOR crawl ±14:56 WIB]** Feedly: "no evidence that a
  public proof-of-concept exists"; patchcve: "no GitHub PoC";
  cvefeed "1 public PoC" = repo riset sendiri (deskripsi P661N).
  Nol PoC bernama repo lain, nol patch-diff.
  https://feedly.com/cve/CVE-2026-68669
  https://cvefeed.io/vuln/detail/CVE-2026-68669

## 3. Log pid_0003 + DA/auth bocor — nol

- Query MT6833 BROM pid_0003 Transsion ±14:56 WIB: hanya blog
  generik lama (ncunlock 28 hari, kuntool 18 hari, deepwiki
  mt65xx) — **[KLAIM generik, gugur]**. Nol `vid_0e8d&pid_0003`
  + HwCode 0989 itel/Infinix/Tecno MT6833.
- Query `MTK_AllInOne_DA_V3 auth_sv5_MT6833_V3` ±14:56 WIB:
  nol berkas/hash/log Transsion; hanya penjelasan generik
  DA/auth (pcnmobile, gsm6, androidmobiles). **[KLAIM, gugur.]**
  Berkas tidak diunduh.

## 4. UMT v4.2 + TFM

- **[Koroborasi resmi: NOL]** `site:ultimatemultitool.com
  UltimateMTK2 v4.2` ±14:56 WIB: **No results found**.
- **[KLAIM sindikasi, gugur]** TechByDeepak (30 Des, updated
  7 jam) + salinan Martview teks sama persis: Infinix/Tecno
  2026 security Preloader, daftar Hot/Note/Smart/Camon/Spark/
  Pova; **nol MT6833/P661N/X6711/itel di isi, nol log sesi**.
  Unduhan via Support Access + box/dongle — bukan gratis.
  https://www.techbydeepak.com/2026/12/umt-ultimatemtk2-v42-released.html
  https://www.martview-forum.com/threads/umt-ultimatemtk2-v4-2-released-infinix-tecno-2026-support.200961/
- **[PRIMER Moli ±14:57 WIB]** TFM tfmtool.com/downloads:
  teratas tetap **TFM Tool Pro V4.3.0** (22 Des). Indeks lain
  pra-cutoff (AMT v1.3.6.7 14 Des klaim MT6833 Oppo, Cheetah
  10 Des beta MT6833) — klaim tanpa log Transsion. **[KLAIM.]**
  https://tfmtool.com/downloads

## 5. Samsung A146P + Oppo A79

- **[PRIMER Moli ±14:57 WIB]** SamFrew SM-A146P latest tetap
  `A146PXXSMEZK1`, released Dec 15 2026, patch Nov 2026.
  Nol build pasca-EZK1 di crawl ±14:57 WIB.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **Oppo A79 CPH2553/2557:** nol paket patch Des 2026
  terindeks ±14:57 WIB; hasil hanya klaim tool pra-cutoff +
  catatan OTA patch November 2026 (gauss, crawl 14 jam) —
  pra-Des, bukan bahan diff pasca-patch CVE.

## 6. OTA P661N + X6711 + LI9

- **[PRIMER Moli ±14:57 WIB]** OTAChecker P661N-GL: newest
  `13 250723V660 (Jul 2025)`, incremental 250514V641→V660
  99.93 MB, checked 7 days ago. Nol full OTA / pasca-V660.
  https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL
- **X6711:** **[PRIMER Moli]** gsmmafia tautan persis
  `X6711-H333EHI-U-GL-250219V833` sama ledger; query V840/
  V833 ±14:57 WIB hanya noise — nol V840, nol mirror gratis
  tak terenkripsi baru, nol hash/isi. Paket tidak diunduh.
  https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/
- **LI9:** **[PRIMER Moli]** lexzytechinc Last Updated
  December 7 2026; `250805V933DevT` 6.8 GB dan V1002 6.1 GB,
  **Download Link/Link2 keduanya `#`** — sama ledger. Indeks
  lain lama (tecnofirmware V1478 2025, getdroidtips V836) —
  bukan mirror baru V933. Nol hash/isi terverifikasi.
  https://lexzytechinc.com/tecno-pova-6-pro-li9-firmware/

## 7. XDA/Reddit/Hovatek/YouTube

Query gabungan ±14:57 WIB: nol thread/post/video baru kasus
ini; teratas generik lama (XDA OnePlus MT6877 9 Des,
flashguidehub, gsm6). Nol Reddit/Hovatek relevan.

## Batas + pengecualian eksplisit (99%)

Vonis berlaku 99% untuk material publik terindeks per
30 Des 2026 ±14:58 WIB, jendela sejak brutal64 ±14:42 WIB.
Pengecualian: (a) grup privat + menu vendor balik
login/kredit/dongle tidak disentuh; (b) komentar YouTube tak
terindeks; (c) OTA/paket/isi V660/X6711/LI9 belum terindeks,
log teknisi tak terpublikasi; (d) build/state/efuse unit
brick tak diketahui; (e) primer HalabTech/telegramindex tidak
diulang (izin kedaluwarsa brutal19); (f) fork/issue GitHub tak
terindeks bisa terlewat; (g) klaim SOCRadar tanpa nama repo
tetap gugur, bukan bukti ketiadaan mutlak; (h) UMT v4.2
sindikasi penulis sama tanpa log — menu balik dongle tak
disentuh; (i) bulletin Jan 2027 dicek slug pola bulan —
slug beda bisa terlewat; (j) paket tidak diunduh, jadi isi/
enkripsi mirror lama tidak diverifikasi sesi ini.

Pantau hanya bila berubah: commit TXWIN, entri mt6833
Zenofex, bulletin Jan 2027, PoC CVE bernama repo lain, log
pid_0003 Transsion, DA/auth berhash+log, koroborasi resmi/log
UMT v4.2, Samsung pasca-EZK1, Oppo A79 patch Des, full OTA
P661N, X6711 V840/mirror, LI9 tautan terisi.
