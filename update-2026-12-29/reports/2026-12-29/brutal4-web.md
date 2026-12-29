# Sapuan brutal putaran 4 — web material BARU hari ini saja, 29 Des 2026

Sudut 6. Web publik saja, tanpa login/beli/kirim pesan.
Acuan: `brutal3-web.md` (29 Des 2026 pagi WIB, nol material baru).
Tugas putaran ini: hanya material yang muncul/berubah sesudah sapuan
brutal3 — repo TXWIN update, PoC CVE-2026-68669, bulletin MediaTek
terbaru, paket Oppo A79 15.0.0.21xx, build Samsung A14 baru, log PL
exploit P661N/MT6833 Transsion, dump BootROM MT6833.
Semua URL diakses **29 Des 2026** (±09:17–09:30 WIB).

Label: **[PRIMER]** sumber resmi/repo/API dibuka langsung,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** changelog/marketing
vendor tanpa log P661N, **[AGREGATOR]** situs CVE/firmware pihak ketiga.

## Vonis ringkas

**Nol material baru hari ini. Vonis brutal3/ledger tidak berubah.**
TXWIN beku di commit 6 Des (fork/issue juga nol baru), CVE-2026-68669
tetap tanpa PoC publik, bulletin MediaTek tetap v2.1 (28 Des) dan
bulletin Jan 2027 belum ada, paket Oppo A79 15.0.0.21xx tetap belum
terindeks, Samsung SM-A146P tetap EZK1 patch Nov 2026, tidak ada log
PL exploit P661N/MT6833 Transsion baru, tidak ada dump BootROM MT6833.

Dua hal yang muncul di sisir ini, **keduanya bukan material baru hari
ini dan bukan bukti untuk P661N**: (1) Cheetah Tool Pro v2026.12.18.107.0
(18 Des) mengklaim "AntiCrack bypass" BROM/preloader untuk
Tecno/Infinix/itel — klaim vendor berbayar tanpa log, tanpa model/chip
MT6833 Transsion disebut, dan bagian MT6833-nya tetap Oppo/Realme/
OnePlus; belum tercatat di brutal3. (2) Repo dump partisi Wiko
BAL-AN20 MT6833 (push 28 Des 18:30 UTC) — isinya boot/lk/vbmeta dkk,
tanpa preloader/BootROM.

## 1. TXWIN repo/commit/issue/fork — beku, terkonfirmasi via API

- **[PRIMER]** GitHub API via Moli, 29 Des 2026:
  `api.github.com/repos/kasnria001/mtk_preloader_txwin_exploit/commits`
  → head tetap `64fad050e28d38d39b481482a6b23ecdaaded87d`,
  6 Des 2026 "Update README to remove leaked content details".
  Sama persis brutal2/brutal3; nol commit baru.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER]** `.../forks` → 5 fork, yang terbaru dibuat 16 Des 2026
  (NCLnclNCL), `pushed_at` semua fork ≤7 Des 2026. Nol fork aktif baru.
- **[PRIMER]** `.../issues?state=all` → kosong. Nol issue baru.

## 2. PoC CVE-2026-68669 — tetap nol publik

- **[AGREGATOR, konsisten]** Feedly (update 27 Des 2026): "There is no
  evidence that a public proof-of-concept exists", SSVC exploitation
  none, bukan KEV. StackFlag/PatchCVE/cvedato sama: record terakhir
  diubah 7 Des 2026, KEV dibaca 28 Des 23:11 UTC tetap tidak terdaftar,
  "no GitHub PoC or advisory".
  https://feedly.com/cve/CVE-2026-68669
  https://stackflag.com/vulnerabilities/cve-2026-68669-mediatek-chipset
  https://cvedato.com/cve/CVE-2026-68669
- Hubungan TXWIN = CVE ini tetap inferensi, belum dikonfirmasi resmi.

## 3. Bulletin MediaTek — tetap v2.1, dibuka primer

- **[PRIMER]** https://www.mediatek.com/product-security-bulletin/december-2026
  dibuka langsung 29 Des 2026. Tabel Versions: 1.0 (7 Des), 2.0
  (18 Des), **2.1 (28 Des, +CVE-2027-20602..20604)**. Tidak ada v2.2.
  Entri preloader satu-satunya tetap CVE-2026-68669 (MT6833 termasuk,
  CWE-787, Report Source: Internal).
- Indeks bulletin primer (https://www.mediatek.com/product-security-bulletin)
  dan query "January 2027": bulletin Jan 2027 belum muncul; daftar 2026
  berhenti di Desember.

## 4. Oppo A79 CPH2557 paket 15.0.0.21xx — tetap belum terindeks

- Query `"CPH2557" 15.0.0.21` dan `"15.0.0.21" CPH2553 OR CPH2557`
  (29 Des): nol paket 15.0.0.21xx. Yang muncul hanya klaim tool lama
  (Cheetah 10 Des, EFT Pro 7 Des, AMT v1.3.6.7 14 Des — semua
  Oppo/Realme/OnePlus MT6833 berbayar, tanpa paket firmware) dan log
  teknisi patch Sep–Okt 2026. Tidak ada paket patch Des 2026 yang
  bisa diambil publik. Vonis pembanding pasca-patch tidak berubah.

## 5. Samsung SM-A146P — tetap EZK1 patch Nov

- **[AGREGATOR terindeks, konsisten]** samdb/samfrew/droid-developers
  (dicek ulang 29 Des; halaman droid-developers "Update, 28 December
  2026"): terbaru tetap **A146PXXSMEZK1**, patch 5 Nov 2026, rilis
  8–15 Des 2026, 47 region. Nol build patch Des 2026/Jan 2027.
  https://samdb.org/model/SM-A146P
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
  https://droid-developers.com/firmware/samsung/galaxy-a14-5g-sm-a146p/

## 6. Log PL exploit P661N / MT6833 Transsion — nol log baru

- Query EN `MT6833 Transsion preloader exploit SLA bypass itel Tecno
  Infinix log December 2026`, `"P661N" preloader auth bypass log SLA`,
  ID `itel P55 5G P661N unbrick auth gratis 29 Desember 2026`:
  jenuh di listing lama — Hovatek Feb 2026 ("Don't work on 2024
  security patch and above"), AMT/TFM/TSM "P661N – AUTH" berbayar
  tanpa log, klaim Phoenix V7.0.5 "auth gratis" lama yang sudah gugur.
  Nol log PL exploit P661N/MT6833 Transsion baru.
- **[KLAIM, 18 Des, belum di brutal3]** Cheetah Tool Pro
  **v2026.12.18.107.0**: "NEW AntiCrack Bypass Method — BROM/Preloader
  Mode" untuk TECNO/Infinix/itel/VILLAON, plus "MT6833 & MT6877 FULL
  SUPPORT" khusus Oppo/Realme/OnePlus. Tool berbayar, tanpa log,
  tanpa model P661N/MT6833 Transsion disebut, AntiCrack ≠ bukti
  menembus SLA Transsion. Bukan material hari ini.
  https://cheetah-tool.com/forum/thread/200/CHEETAH-TOOL-PRO-V202612181070-NEW-2026-UNISOC-EXPLOIT-EXPANDED-DEVICE-SUPPORT-961
  https://forum.gsmhosting.com/vbb/f1146/cheetah-tool-pro-v2026-12-18-107-0-new-2026-unisoc-exploit-expanded-device-support-3458850/
- **[AGREGATOR]** UnlockTool terbaru tetap **2026.12.27.0** (dicek
  29 Des 07:30 di tsmtool): MT6765/MT6768 Transsion patch 2026 +
  Exynos 850; 2026.12.22.0 = MT6835 Transsion + MT6991 Oppo. Nol build
  28/29 Des, MT6833 tidak ikut.
  https://tsmtool.ru/en/download/unlocktool/

## 7. Dump BootROM MT6833 — tetap nol

- **[PRIMER]** `Zenofex/SoC-BootROMs`: commit terakhir 26 Des 2026
  (Exynos 9925/2200), README mentah digrep `mt6833` = **0 hasil**
  (29 Des 2026). Katalog MediaTek tetap tanpa MT6833.
  https://github.com/Zenofex/SoC-BootROMs
- Query `MT6833 bootrom dump brom.bin github` + GitHub API search
  repo: hanya repo lama (Samsung BROM rescue Nov, Xiaomi gold,
  REVVL 6 Pro 2024). Satu-satunya push segar: **[PRIMER]**
  `3695861920/wiko-bal-an20-locked-root` (Wiko BAL-AN20 MT6833,
  push 28 Des 2026 18:30 UTC) — tree isinya boot/dtbo/lk/recovery/
  vbmeta/vendor_boot, **tanpa preloader, tanpa BootROM**. Bukan dump
  BootROM, bukan material hari ini.
  https://github.com/3695861920/wiko-bal-an20-locked-root

## Kesimpulan

Putaran 4 = **nol material baru hari ini (29 Des 2026)**, dengan
cakupan terbukti: 9 query web (EN/ID) + 6 sumber primer dibuka
langsung via Moli/GitHub API (TXWIN commits/forks/issues, bulletin
MediaTek Des 2026, katalog+commit BootROM Zenofex, tree repo Wiko).
Semua vonis brutal3 berdiri persis: TXWIN beku 6 Des, CVE-2026-68669
tanpa PoC, bulletin v2.1, Oppo 15.0.0.21xx belum terindeks, Samsung
EZK1, PL exploit MT6833 Transsion nol log, BootROM MT6833 nol dump.
Satu-satunya catatan tambahan: klaim AntiCrack Transsion Cheetah
18 Des (vendor, tanpa log) — pantau apakah muncul log `SLA:ON`
sukses MT6833 Transsion dari gelombang vendor ini; sampai itu ada,
tidak mengubah vonis "belum ada cara gratis terbukti". Prioritas
lapangan tidak berubah: capture Phoenix unit brick dulu.

Batas sapuan: grup privat Telegram/WhatsApp, menu vendor sesudah
login, database DA/firmware berbayar, dan log teknisi tak terindeks
tidak terjangkau. Ketiadaan di publik ≠ bukti mutlak tidak ada;
cukup untuk vonis "tidak terbukti, tidak berubah".
