# Brutal92-1 — pantau pasca-patch (30 Des 2026)

Sudut: Oppo A79 5G 15.0.0.21xx/2200, Samsung SM-A146P
sesudah A146PXXSMEZK1, bulletin MediaTek Jan 2027,
ALPS11059162/CVE-2026-68669. Publik saja, tanpa
login/beli/perangkat/unduh paket. Konteks dibaca:
`brutal91-diff-platform.md` (cutoff 19:01 WIB) +
`brutal90-platform.md` (±15:53 WIB). Akses sesi ini
30 Des 2026 ±19:44–19:46 WIB; primer bercap crawl
12:45 UTC = 19:45 WIB. Label: **[PRIMER]** dibuka
langsung, **[AGREGATOR]** indeks pihak ketiga,
**[KLAIM]** tanpa log terverifikasi.

## Vonis

**ΔU = 0. Nol material pengubah keputusan.**
Satu-satunya bukti yang belum ada di brutal90/91:
agregator Device Info mencatat 1 share CPH2557
patch **Desember 2026** (dibagikan ±2 hari lalu,
≈28 Des) — tanpa nomor build, tanpa region, tanpa
isi preloader. Itu menaikkan dugaan "build patch
Des A79 sudah beredar di unit pengguna" dari nol
sumber menjadi satu sumber lemah, tapi **tidak**
menghubungkannya ke 15.0.0.2200, tidak membuktikan
ALPS11059162 masuk, dan tidak memberi bahan diff.
Samsung tetap EZK1, bulletin Jan 2027 belum ada,
CVE tetap tanpa PoC/patch-diff/fixed-version.

## 1. Oppo A79 5G — 21xx tidak ada, 2200 tetap teratas

- **[PRIMER, crawl 19:45 WIB]** ROMProvider CPH2553
  urutan utuh: `15.0.0.1801` 29 Mei 2026 →
  `15.0.0.1900` 1 Agu → `15.0.0.2000` 27 Sep →
  **`CPH2553_15.0.0.2200(EX01)` 17 Des 2026**,
  region `in`, OTA 5223,83 MB, MD5
  `ea30d48fe2f0de9f8f98c65320e16115`. **Tidak ada
  entri 21xx** di listing ini — lompatan 2000→2200.
  Query persis `"15.0.0.2100" CPH2557/CPH2553` dan
  `"CPH2553_15.0.0.2200"` ±19:45 WIB: nol hasil
  build 21xx, nol changelog/level patch 2200.
  https://romprovider.com/firmware/oppo/CPH2553/
- **[AGREGATOR, crawl 19:45 WIB — bukti baru lemah]**
  deviceinfo.app CPH2557 (OP573DL1, board
  `k6833v1_64`, hw mt6833): "Latest security patch
  seen **December 2026**, shared 2 days ago",
  kernel 6.6.118, Android 15. Distribusi share:
  Des 2026 = 1, Nov 2026 = 1, Sep 2026 = 1 (total
  3 share). Tanpa build number/region/fingerprint,
  jadi tidak bisa dipasangkan ke 2200 (CPH2553 `in`)
  maupun varian CPH2557 mana pun. Satu share juga
  bisa salah lapor/custom — kelasnya petunjuk
  pantau, bukan vonis patch terpasang.
  https://www.deviceinfo.app/devices/oppo/a79-5g/
- Sisanya ledger: log tool Sep/Nov 2026 (GMT 4 Des,
  TSM 10–11 Des patch 2026-09-01), AMT v1.3.6.7
  14 Des, Cheetah 10 Des — semua pra/pada klaim
  lama brutal90/91, nol log patch Des, nol preloader
  A79 terambil. Query `site:oppo.com A79 security
  update December 2026`: nol halaman changelog
  resmi; hasil hanya spec/rollout lama.
- Makna: kandidat bahan diff pasca-patch pertama
  yang masuk akal tetap paket 2200 (atau build
  CPH2557 setara patch Des bila teridentifikasi),
  tapi gerbangnya belum berubah: perlu (a) level
  patch terikat ke build persis, (b) preloader dari
  paket itu terambil publik, (c) diff vs preloader
  pra-patch A79/P661N menunjukkan clamp baru.
  Nol dari tiga itu terpenuhi sesi ini.

## 2. Samsung SM-A146P — belum ada sesudah EZK1

- **[PRIMER, crawl 19:45 WIB]** SamFrew SM-A146P:
  latest build tetap **`A146PXXSMEZK1`**, rilis
  15 Des 2026, patch **5 Nov 2026**, 49/51 region;
  pengecualian TGY/BRI `A146PZHSJEZK1` patch Nov
  juga, XFA/XFV tertinggal 2022. Release notes
  teratas tetap 15 Des 2026 EZK1. Nol build
  patch Des 2026/Jan 2027.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- **[AGREGATOR]** droid-developers (update
  28 Des 2026, crawl ±1 jam): tabel teratas EZK1
  patch 2026-11-05; sfirmware XID/BTE (crawl
  ±1 jam–1 hari): latest EZK1, checked Samsung
  server 15–16 Des. Senada, nol pasca-EZK1.
  https://droid-developers.com/firmware/samsung/galaxy-a14-5g-sm-a146p/
  https://sfirmware.com/firmware/SM-A146P/XID/
- Konteks jadwal dari halaman SamFrew yang sama:
  quarterly security updates, "Security updates
  until Jan 31, 2027". Jadi build berikutnya —
  bila ada — kemungkinan patch Jan 2027 dan bisa
  jadi yang terakhir; itu justru kandidat diff
  pasca-ALPS11059162 terkuat dari jalur Samsung,
  tapi per 30 Des 19:45 WIB belum terbit/terindeks.
  EZK1 (build 17 Nov 2026, patch 5 Nov) tetap
  kontrol negatif pra-patch per brutal91.

## 3. Bulletin MediaTek Jan 2027 — belum terbit

- **[PRIMER, crawl 19:45 WIB]** Indeks bulletin:
  tahun teratas **2026**, bulan teratas December;
  **tidak ada seksi 2027**. Slug
  `january-2027` → **HTTP 404** sesi ini.
  Query "MediaTek product security bulletin
  January 2027": hasil teratas bulletin Desember
  2026 (published 7 Des 2026).
  https://www.mediatek.com/product-security-bulletin
  https://www.mediatek.com/product-security-bulletin/january-2027
  https://www.mediatek.com/product-security-bulletin/december-2026
- Celah slug jujur: indeks menunjukkan slug tidak
  seragam (Feb 2026 = `feb-2026`), jadi varian
  slug Jan 2027 lain tidak bisa disingkirkan hanya
  dari 404 pola `january-2027`; tapi ketiadaan
  seksi 2027 di indeks primer menutupnya jauh
  lebih kuat daripada 404 saja.

## 4. ALPS11059162 / CVE-2026-68669 — diam

- **[AGREGATOR, crawl <1–7 jam]** CVE Ledger,
  PatchCVE, FlawDB, Tenable, VulDB, everycve
  senada: published 7 Des 2026, record last
  updated 7 Des 2026, preloader OOB write missing
  bounds check, Patch ID ALPS11059162 / MSV-8112,
  MT6833 termasuk daftar affected, CVSS 6.8,
  EPSS 0,37% (29 Des), SSVC exploitation none,
  bukan KEV, **no fixed version, no GitHub PoC,
  no public exploit**. Nol patch-diff pihak lain.
  https://cveledger.app/cve/CVE-2026-68669
  https://www.patchcve.com/reference/cve/CVE-2026-68669
  https://flawdb.com/CVE-2026-68669
- **[KLAIM agregator bertentangan, gugur]**
  SOCRadar menyebut "3 public PoC repositories"
  tanpa menamai repo, berdampingan rujukan GHSA
  advisory — bertentangan PatchCVE/FlawDB/it-sb
  ("PoC-in-GitHub, Metasploit, Exploit-DB list
  nothing") dan tanpa URL repo yang bisa dibuka.
  Kelasnya noise agregator, bukan PoC. Bila repo
  bernama muncul, kelasnya naik untuk dicek.
  https://cve.socradar.io/cve/CVE-2026-68669
  https://www.it-sb.ch/en/cve.php?id=CVE-2026-68669

## Celah cakupan (jujur)

(a) Paket OTA A79 2200 tidak diunduh (batas tugas)
— isi preloader/level patch-nya tetap tak diketahui;
2200 bisa saja patch Nov/Des tanpa terindeks.
(b) Share Device Info n=1 tanpa build — bisa salah,
bisa region lain, tidak terikat 2200.
(c) Build 21xx bisa ada di region/varian yang
tidak terindeks ROMProvider/query sesi ini.
(d) Samsung: cek via agregator firmware publik;
build di server Samsung yang belum terindeks
agregator bisa terlewat; CSC carrier kecil di luar
51 CSC SamFrew tidak disisir satu-satu.
(e) Bulletin: slug varian + halaman belum terindeks
indeks bisa terlewat (lihat §3).
(f) Grup privat, menu vendor balik login/kredit,
komentar tak terindeks tidak disentuh.
(g) Salinan crawl bisa tertinggal menit terakhir;
jendela sejak brutal91 hanya ±45 menit.

**Vonis akhir brutal92-1: ΔU 0 — A79 listing tetap
2200 (17 Des 2026) tanpa 21xx dan tanpa level patch
terikat; satu share agregator patch Des 2026
CPH2557 adalah petunjuk lemah pertama build patch
Des beredar, bukan bahan diff; Samsung A146P tetap
EZK1 patch 5 Nov 2026, kandidat berikutnya patch
Jan 2027 menjelang akhir dukungan 31 Jan 2027;
bulletin Jan 2027 belum ada di indeks primer +
slug 404; CVE-2026-68669/ALPS11059162 tetap tanpa
PoC, patch-diff, dan fixed version per 30 Des 2026
19:45 WIB. Pemicu pantau berikutnya: build A79
terikat patch ≥Des 2026 + preloader terambil,
build A146P pasca-EZK1, seksi 2027 di indeks
bulletin, repo PoC/patch-diff bernama.**
