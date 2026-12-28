# Jalur 5 — Klaster CVE (BROM/free unbrick P661N MT6833)

Tanggal akses semua URL: **28 Desember 2026**. Read-only, tanpa login/beli/hubungi siapa pun.
Konteks: Itel P55 5G P661N, MT6833, DA protokol V5, preloader build 20250106-150845, matot UBL off preloader PID 0x2000.
Bahan lokal dibaca: `laporan-cve-brom-p661n-21des2026.md`, `~/memory/topics/aio-hardbrick.md`.
Kelas vonis sama seperti laporan 21 Des: (a) masuk BROM 0x0003, (b) sesudah BROM, (c) lewat preloader/DA yang sudah diterima.

## Metode + log Moli (wajib)

- Skill `moli-browser` dibaca. Halaman publik dibuka Moli dulu (`~/tools/bin/moli fetch --dump markdown`).
- **Moli sukses:** bulletin MediaTek www.mediatek.com Februari 2025 (19.770 byte), Agustus 2025 (percobaan ke-2; ke-1 timeout load), November 2025, Desember 2026, dan **seluruh 24 bulletin Jan 2025–Des 2026** (semua OK percobaan 1 di sapuan massal, 3.439–58.028 byte).
- **Moli gagal:** `corp.mediatek.com/product-security-bulletin/February-2025` dan `.../August-2025` — timeout 25 dtk menunggu parser-blocking stylesheet. Dialihkan ke varian `www.mediatek.com/...` yang sama isinya (sukses), bukan ke Chromium.
- **Moli tidak cukup:** halaman NVD `https://nvd.nist.gov/vuln/detail/CVE-2024-20141` hanya render "Loading CVE Information" (JS). Dialihkan ke **API primer NVD** `https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=<ID>` dan **API primer CVE.org/CVE Program** `https://cveawg.mitre.org/api/cve/<ID>` via curl — keduanya HTTP 200 untuk 8/8 CVE. Ini menutup celah lama "NVD/CVE.org tidak dibuka langsung".
- Pencarian penemu sumber: `browser.search` bahasa Inggris. Kata kunci persis:
  - `CVE-2024-20141 NVD MediaTek V5 DA`
  - `CVE-2025-20639 CVE-2025-20641 CVE-2025-20642 MediaTek bulletin February 2025`
  - `CVE-2026-68669 MediaTek preloader MT6833 NVD`
  - `CVE-2025-20696 MediaTek DA MT6833 NVD`
  - `CVE-2025-20730 MediaTek preloader MT6833 NVD cve.org`
  - `"CVE-2024-20141" OR "CVE-2024-20142" proof of concept github exploit`
  - `"CVE-2025-20639" OR "CVE-2025-20641" OR "CVE-2025-20642" github PoC exploit`
  - `"CVE-2026-68669" github proof of concept exploit preloader`
  - `"CVE-2025-20696" github PoC exploit MediaTek DA`
  - `MediaTek "Flash Tool V5 Lib adaptor" "old-arch Lib" DA library host`
  - `"ALPS09291146" MediaTek patch DA`
- Tidak ada sumber login/paywall/403 yang ditemui di jalur ini. Agregator (Feedly, SOCRadar, PatchCVE, dll) hanya dipakai untuk status PoC dan dilabeli agregator. **Tidak klaim 100% internet.**

## Fakta primer bersama (8 CVE)

Sumber per CVE = bulletin MediaTek + record CVE.org (CNA MediaTek + ADP CISA) + NVD API, semua diakses 28 Des 2026.
URL pola: `https://www.mediatek.com/product-security-bulletin/<Bulan-Tahun>`, `https://cveawg.mitre.org/api/cve/<ID>`, `https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=<ID>`, halaman manusia `https://nvd.nist.gov/vuln/detail/<ID>` / `https://www.cve.org/CVERecord?id=<ID>`.

- **MT6833 tercantum eksplisit di kedelapan CVE** (bulletin + CNA affected list). Keyakinan: tinggi (primer langsung).
- **Tidak ada versi tambalan/fixed version yang dicantumkan** di record mana pun; hanya Patch ID + bulan bulletin. Jadi "build kita pra/pasca patch" tidak bisa diputus dari tanggal bulletin saja. Catatan penting: bulletin Feb 2025 menyatakan OEM dinotifikasi patch **minimal 2 bulan sebelum publikasi** 3 Feb 2025 — artinya patch Feb 2025 bisa saja sudah ada sebelum build preloader 20250106. Inferensi "build Jan 2025 pasti belum terpatch" **tidak sah** tanpa bedah biner. Keyakinan: tinggi soal pernyataan bulletin, rendah soal status patch build kita.
- **SSVC CISA-ADP di record CVE.org: Exploitation = none, Automatable = no untuk 8/8** (penilaian tertanggal hari publikasi masing-masing; untuk klaster Feb 2025 itu penilaian 3 Feb 2025, bukan pemantauan 2026). Referensi record hanya vendor advisory, tidak ada tag Exploit/PoC.
- **PoC publik terverifikasi: tidak ditemukan untuk satu pun** dari 8 CVE dalam pencarian di atas (hasil hanya agregator yang menyatakan tidak ada PoC/eksploitasi). Ini "tidak ditemukan", bukan bukti mutlak tidak ada.

## Per CVE

### CVE-2024-20141 — V5 DA, CWE-123 write-what-where
- Bulletin Feb 2025 (terbit 2025-02-03): Title "Write-what-where condition in DA", Severity High, deskripsi "In V5 DA, possible OOB write due to missing bounds check… physical access, no additional execution privileges, user interaction needed." Affected Android 12–15, MT6833 eksplisit. Patch ID ALPS09291402, Issue MSV-2073 (CNA).
- NVD: Analyzed, CVSS primer 6.6 `AV:P/AC:L/PR:N/UI:R`; CISA-ADP 6.8 `UI:N` — **UI bertentangan antar-skorer**; deskripsi CNA bilang UI needed. CWE CNA 123, NVD primer 787.
- Sisi: **device DA** (judul "in DA" + deskripsi "In V5 DA", patch ID sendiri, beda dari klaster Flash Tool di bawah). Keyakinan sedang-tinggi. Syarat implisit: DA V5 rentan sudah dimuat/diterima preloader — di Dani DA stok memang lolos, tapi DA mana persisnya yang rentan belum dipetakan.
- Vonis: (a) tidak. (c) **kandidat utama tetap**, belum terbukti, tanpa PoC. Keyakinan relevansi: sedang.

### CVE-2024-20142 — V5 DA, CWE-787 OOB write
- Sama seperti 20141: Title "Out-of-bounds write in DA", High, "In V5 DA…", MT6833 eksplisit, Android 12–15, Patch ALPS09291406 / MSV-2070. NVD status Modified, primer 6.6 `AV:P/UI:R`, CISA 6.2.
- Sisi device DA, keyakinan sedang-tinggi. Vonis: (a) tidak, (c) kandidat utama kedua, tanpa PoC. Keyakinan sedang.

### CVE-2025-20639 — "Flash Tool V5 Lib adaptor", CWE-787
- Bulletin Feb 2025: Title persis di atas, Medium, tapi deskripsi generik "In DA, possible OOB write… physical, no priv, UI needed", MT6833 eksplisit, Android 12–15. Patch **ALPS09291146** / MSV-2060 — Patch ID yang sama untuk seluruh klaster 20638–20643 (semua berjudul Flash Tool V5 …).
- NVD Analyzed 6.6 `AV:P/UI:R`; CISA 6.2.
- Sisi: **diduga host** (library SP Flash Tool V5 di PC), bukan DA di perangkat. Dasar inferensi: nama komponen "Flash Tool … Lib adaptor", satu patch bersama enam CVE Flash Tool, berlawanan dengan 20141/20142 yang berjudul "in DA" + patch sendiri. Tapi deskripsi CNA tetap "In DA" dan affected-nya chipset/Android — MediaTek tidak menjelaskan. Keyakinan dugaan host: sedang. **Turun peringkat** dari kandidat (c) sampai terbukti device-side.
- Vonis: (a) tidak. (c) lemah/ragu sisi. Tanpa PoC.

### CVE-2025-20641 — "Flash Tool V5 old-arch Lib", CWE-787
- Bulletin sama, Medium, deskripsi generik "In DA…", MT6833 eksplisit, Patch ALPS09291146 / MSV-2058.
- NVD primer 6.6 `AV:P/UI:R`, tapi **CISA-ADP 7.3 dengan `AV:L`** (Local, bukan Physical) — satu-satunya di klaster Feb yang AV-nya Local. Itu menguatkan dugaan komponen host/lokal, bukan permukaan USB perangkat. Inferensi, keyakinan sedang.
- Vonis: (a) tidak. (c) lemah/ragu sisi, paling condong host di antara ketiganya. Tanpa PoC.

### CVE-2025-20642 — "Flash Tool V5 old-arch Lib", CWE-787
- Bulletin sama, Medium, Patch ALPS09291146 / MSV-2057, MT6833 eksplisit. NVD Modified 6.6 `AV:P/UI:R`; CISA 6.2.
- Sisi diduga host seperti 20639, keyakinan sedang. Vonis: (a) tidak, (c) lemah/ragu. Tanpa PoC.

### CVE-2026-68669 — preloader, CWE-787 OOB write
- Bulletin Des 2026 (Moli, 58.028 byte): Subcomponent preloader, Medium, "possible OOB write due to missing bounds check", MT6833 eksplisit, **Report Source: Internal**.
- CNA (terbit 2026-12-07): "In preloader… physical access, no additional execution privileges, **user interaction is not needed**." Patch ALPS11059162 / MSV-8112. Ini **mengonfirmasi primer** prasyarat yang 21 Des masih label agregator.
- NVD: **Awaiting Analysis** (belum dianalisis NVD), skor hanya CISA-ADP 6.8 `AV:P/AC:L/PR:N/UI:N`. Tidak ada fixed version.
- PoC: klaim agregator SOCRadar "3 PoC repos" (dari laporan lama) **bertentangan** dengan agregator lain yang terbaca di pencarian 28 Des: Feedly "no evidence that a public proof-of-concept exists", PatchCVE "no GitHub PoC", it-sb.ch "PoC-in-GitHub, Metasploit and Exploit-DB list nothing". Tidak ada repo yang ditemukan/dibuka. Status: klaim PoC **tidak terverifikasi, cenderung salah label otomatis**.
- Cocok P661N: komponen preloader = tahap yang hidup di Dani (PID 0x2000), MT6833 eksplisit, tanpa privilege/UI. Fungsi/input persis tidak dibuka; apakah bug ada di build 20250106 dan bisa dipicu dari antarmuka download preloader sebelum DA, belum diketahui. Bulletin Des 2026 jauh sesudah build, tapi itu tidak membuktikan bug ada di build kita.
- Vonis: (a) tidak terbukti (tidak ada bukti OOB ini memaksa BROM). (c) **kandidat preloader-stage terkuat secara prasyarat**, belum terbukti. Keyakinan relevansi: sedang.

### CVE-2025-20696 — DA, CWE-787 OOB write
- Bulletin Agu 2025 (terbit 2025-08-04): Title "Out-of-bounds write in DA", High, "In DA… physical, no priv, **user interaction needed**" (CNA), MT6833 eksplisit, Android 13–15/openWRT/Yocto/RDK-B/Zephyr, Report Source Internal. Patch ALPS09915215 / MSV-3801.
- NVD Analyzed; skor hanya CISA-ADP 6.8 `AV:P/UI:N` — UI lagi-lagi bertentangan dengan deskripsi CNA.
- Sisi: DA perangkat (judul polos "in DA", tanpa Flash Tool), tapi versi protokol DA (V5/V6) **tidak disebut** — tidak bisa dipastikan kena DA V5 P661N. Syarat: DA rentan sudah berjalan.
- Vonis: (a) tidak. (c) kandidat bersyarat DA-jalan. Tanpa PoC terverifikasi (agregator Feedly/SentinelOne: tidak ada). Keyakinan sedang-rendah.

### CVE-2025-20730 — preloader, CWE-287 improper authentication (singkat)
- Bulletin Nov 2025: Title "Improper authentication - generic in preloader", High, deskripsi bulletin terpotong ("insecure default value" saja), MT6833 eksplisit, Report Source External.
- CNA mengonfirmasi primer: "…if a malicious actor has **already obtained the System privilege**. User interaction is not needed." Patch ALPS10068463 / MSV-4141. NVD Analyzed, CISA 6.7 `AV:L/PR:H`.
- Vonis tetap: bukan (a), bukan obat matot; relevan cert2/verifikasi sesudah akses tulis + System ada. Keyakinan tinggi.

## Sapuan bulletin lain 2025–2026 (baru: 24/24 dibuka Moli)

Seluruh bulletin Jan 2025–Des 2026 di `https://www.mediatek.com/product-security-bulletin/<Bulan>-<Tahun>` dibuka dan disaring blok Title/Subcomponent preloader/DA/Flash Tool/sec boot/meta/usb + MT6833. Hasil di luar 8 CVE tugas:

| Bulan | Temuan relevan | MT6833 | Vonis |
|---|---|---|---|
| Jan 2025 | CVE-2024-20144 V6 DA OOB write | Ya | P661N V5, tidak relevan langsung. 20143/20145 V6 tanpa MT6833 |
| Feb 2025 | CVE-2025-20635 V6 DA; 20638 uninit Flash Tool V5 DA; 20640 OOB read Lib adaptor; 20643 debug old-arch Lib | 20635 tidak; sisanya ya | Baca/info saja + dugaan host; bukan bypass tulis |
| Mar 2025 | CVE-2025-20652 V5 DA OOB **read** (Patch ALPS09291215/MSV-2052, physical, UI needed — CNA) | Ya | Info disclosure saja. 20650/51/53 tanpa MT6833 |
| Apr 2025 | CVE-2025-20656/20658 DA OOB write/permission bypass | **Tidak** | Bukan kandidat |
| Mar 2026 | CVE-2026-20435 preloader baca device unique identifiers (Patch ALPS10607099/MSV-6118, physical, no UI — CNA) | Ya | Info disclosure saja |
| Apr/Agu 2026 | sec boot OOB (CVE-2026-20446/20466) | Tidak | Bukan kandidat |
| Agu/Nov/Des 2026 | DA OOB write CVE-2026-20471, CVE-2026-20553, CVE-2026-68600 | **Tidak** | Bukan kandidat MT6833 |
| Okt 2026 | meta OOB write CVE-2026-20544 | Tidak | Bukan kandidat |
| Nov 2026 | usb CVE-2026-20583 (UAF DoS) + CVE-2026-20584 (OOB write), Patch ALPS11411916 | Ya | Keduanya syarat **System privilege** (CNA) — mati untuk matot |

Bulan tanpa blok preloader/DA/sec-boot/meta/usb sama sekali: Mei, Jun, Jul, Sep, Okt, Des 2025; Jan, Feb, Mei, Jun, Jul, Sep, Okt 2026.
**Tidak ada CVE preloader/DA tulis MT6833 baru** di luar yang sudah dikenal laporan 21 Des. Keyakinan: tinggi untuk isi bulletin yang ter-render Moli; format bulletin bisa berubah dan blok tanpa kata kunci di judul bisa terlewat (lihat celah).

## Temuan baru vs laporan 21 Des 2026

1. **Celah NVD/CVE.org tertutup**: 8/8 record primer dibuka langsung (API), Patch ID/MSV semua terkonfirmasi primer, bukan agregator.
2. **Prasyarat 68669 terkonfirmasi primer**: physical, no priv, **UI tidak perlu**, Report Source Internal; NVD masih Awaiting Analysis.
3. **Prasyarat System 20730 terkonfirmasi primer CNA** (bulletin sendiri tidak menyebutnya).
4. **20639/20641/20642 turun peringkat**: satu Patch ID bersama klaster Flash Tool + judul Lib adaptor/old-arch Lib + AV:L khusus 20641 → dugaan sisi host menguat (inferensi, keyakinan sedang). Kandidat (c) device-side yang bersih tinggal 20141/20142 (+20696 bersyarat, +68669 preloader).
5. **UI bertentangan** deskripsi CNA (needed) vs vektor CISA (UI:N) pada 20141 dan 20696 — jangan pakai UI sebagai fakta tunggal.
6. **Tanggal bulletin ≠ status patch build**: OEM dinotifikasi ≥2 bulan sebelum publikasi; build 20250106 tidak otomatis pra-patch untuk bulletin Feb 2025.
7. **Sapuan 24 bulletin tuntas** (dulu hanya 12 + sisiran): tidak ada kandidat MT6833 preloader/DA tulis baru; tambahan terkonfirmasi hanya 20652 (read), 20435 (ID read), usb Nov 2026 syarat System.
8. Klaim SOCRadar "3 PoC" 68669 makin lemah: tiga agregator lain menyatakan tidak ada PoC; tetap belum ada repo yang dibuka.

## Celah cakupan

- Fungsi/input persis semua CVE tidak dibuka MediaTek; pemetaan ke dump preloader/DA P661N adalah bedah lokal jalur lain, bukan dari bulletin.
- Sisi host-vs-device 20639/20641/20642 belum terbukti; butuh bedah biner Flash Tool/DA atau sumber MediaTek yang menyebut komponen persis.
- Versi protokol DA untuk 20696 tidak disebut sumber primer mana pun yang dibuka.
- Status patch build preloader 20250106 dan DA yang dipakai Dani terhadap Patch ID di atas belum diketahui.
- Sapuan bulletin mengandalkan kata kunci judul/subcomponent hasil render Moli; CVE berjudul generik tanpa kata preloader/DA bisa terlewat. Bulletin pra-2025 tidak disapu ulang run ini.
- PoC dicari via pencarian web Inggris saja; repo tanpa menyebut ID CVE, forum berbahasa lain, dan klaim vendor berbayar tidak tercakup jalur ini.
- SSVC "exploitation none" adalah penilaian saat publikasi, bukan jaminan keadaan 28 Des 2026.
