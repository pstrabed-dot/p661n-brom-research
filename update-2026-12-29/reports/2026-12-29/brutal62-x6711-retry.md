# Brutal62 — Retry X6711 V833 / KI8 V1212 Drive quota + hunt `MTK_AllInOne_DA_V3.bin`

Web publik anonim + range-extract, 30 Des 2026 ±14:18–14:25 WIB.
Tanpa login/beli/kirim/sentuh HP. Basis: brutal55 (sisa hunt
a+b), brutal34 §3 (central directory X6711 + offset entri),
brutal21 (oracle K1/K2 + parameter PSS). Artefak:
`brutal62-work/` (preloader + scatter X6711, log extract,
halaman gsmmafia; total range diambil ±259 KB dari paket
7,15 GB, paket utuh tidak diunduh).

**VONIS: quota Drive X6711 V833 PULIH — preloader Feb-2025
terambil percobaan pertama, CRC cocok central directory
brutal34, dan oracle K2-nya byte-identik acuan: slot sesudah
K1 = modulus sha256 `89681617…ee20` persis K2 P661N/LI9.
Signer DA MT6833 Transsion kini terukur stabil Des-2023 →
19 Feb 2025 lintas model (P661N/LI9/X6711); DA1+DA2 2024
lolos PSS ulang di bawah K2 yang diekstrak dari preloader
X6711 ini. KI8 V1212 quota MASIH exceeded (10/10 percobaan
halaman 2.040 B). Hunt nama persis `MTK_AllInOne_DA_V3.bin`
+ `auth_sv5_MT6833_V3.auth`: nol berkas publik terindeks,
hanya artikel generik DA/auth — nama itu tetap hanya hidup
di efuse xml paket scatter, berkasnya di tool/servis.**

## 1. X6711 V833 — quota pulih, preloader + scatter terambil

Sumber: https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/
(HTTP 200, 376.039 B sesi ini) → Drive publik
`1MFwgxtDjIHhyYUgcXyQDW81aAUjjunmZ`. Pola brutal34 §1.2:
form confirm `uc?export=download` → `drive.usercontent`
+ header Range, tanpa akun. Offset/csize/CRC dari
`brutal34-work/x6711_entries.json` (tidak perlu CD ulang).

| Entri | LH offset | csize | Hasil | CRC |
|---|---:|---:|---|---|
| `preloader_x6711u_h333.bin` | 77.080.392 | 252.757 | **try0, 206**, Content-Range `…/7154903265` | `1b0cd878` cocok |
| `MT6833_Android_scatter.txt` | 76.060.561 | 2.338 | **try0, 206** | `21d36c53` cocok |

Berkas tersimpan `brutal62-work/`:

| Berkas | Byte | sha256 |
|---|---:|---|
| `x6711_preloader_x6711u_h333.bin` | 426.036 | `ed2b0823d3db59e6133cfb392c3c58172cfcaf54fdb46dfd1760d2d34311b35d` |
| `x6711_MT6833_Android_scatter.txt` | 56.002 | `9526deef8862b7eefd3999eb75c4a8280902147fa6e3bf599c66fc86f017922b` |

Scatter: `platform: MT6833`, `project: x6711u_h333`,
storage EMMC, partisi preloader =
`preloader_x6711u_h333.bin` — chip/project terkonfirmasi
dari isi, melengkapi efuse brutal34 §3.2. Isi paket tetap
46 entri tanpa DA/auth (fakta CD brutal34, tidak berubah).

## 2. Oracle K2 Feb-2025: identik, PSS 2024 lolos ulang

Preloader build stamp `20250219-112139` di file `0x5339B`,
string `usbdl_vfy_da` di `0x4ED99` (LI9 Okt-2024:
`20241015-224945` / `0x4ED3F` — struktur sama, geser kecil).
Scan modulus byte-exact:

- K1 (`bf41bf60…e45fb`, sha256 `0d14f0d6…ac1f9` dari efuse
  xml brutal34): 3 hit, pertama file `0x65D88`
  (LI9 `0x65C78`, P661N acuan `0x684D8` brutal21).
- Slot 256 B sesudah K1 pertama (`0x65E88`): sha256
  `896816173967ac2c2f86b4583562af58a1d95bf949f304d8f253d824ef76ee20`,
  head `c3386814…`, tail `…ee0c1` = **K2 acuan byte-identik**,
  sama persis slot LI9 brutal55 §2.
- Dua hit K1 lain = salinan cert-region (slot sesudahnya
  bukan K2), pola sama LI9.

Verify independen sesi ini (PSS manual: e=65537, SHA-256,
MGF1-SHA256, salt 32, trailer `0xBC`, bit atas maskedDB
dinolkan) memakai K2 dari preloader X6711 di atas, lawan
kontainer lokal `MT6833_2.bin`:

| DA | Byte | sha256 | PSS vs K2-X6711 | Salt terpulihkan |
|---|---:|---|---|---|
| DA1 2024 (file `0x39DC`) | 334.360 | `df464021…` | **OK** | `18fb3a86…` (= brutal21) |
| DA2 2024 (file `0x553F4`) | 421.980 | `484627c1…` | **OK** | `f4c99883…` (= brutal21) |

Jadi rantai oracle brutal21/55 memanjang satu mata rantai
nyata pasca-acuan P661N (V571, 6 Jan 2025): preloader
Transsion MT6833 bertanggal 19 Feb 2025 memverifikasi DA
dengan kunci yang sama dengan pasangan 2023/2024 lokal.
Rotasi signer di jendela Des-2023 → Feb-2025: **tidak
terjadi** di tiga model yang terukur. Ini bukti langsung
(bukan lagi tidak langsung brutal55 §4.1) untuk sumbu
signer; bit yang tetap hanya diputus perangkat adalah
K2 di build unit brick itu sendiri.

## 3. KI8 V1212 — quota masih exceeded

`Tecno_KI8_MT6833_V1212_230317.zip`, Drive publik
`1HtzSwW_9xJ5Jzf6eBt0Bxs0SiQnEDnzk` (hasil search nama
persis sesi ini, satu-satunya hit Drive). Range head
512 B: **10/10 percobaan** halaman "Quota exceeded"
2.040 B, nol byte ZIP — sama brutal55, belum pulih
(±7 jam sesudah brutal55; X6711 pulih di jendela yang
sama, jadi quota per-berkas, bukan per-IP sesi ini).
Nilai KI8 memang rendah: build 17 Mar 2023, pra-acuan,
hanya akan menambah titik oracle 2023 yang sudah padat.
Retry berikutnya opsional, bukan gerbang.

## 4. Hunt `MTK_AllInOne_DA_V3.bin` nama persis — nol berkas

Query sesi ini (browser.search): `"MTK_AllInOne_DA_V3.bin"`,
`"auth_sv5_MT6833_V3.auth"`, `"MTK_AllInOne_DA_V3" MT6833`,
`"DA_BR_MT6833" download`, plus nama persis V833/KI8.
Hasil: nol berkas/halaman unduh untuk nama V3/auth itu;
yang muncul artikel generik DA-vs-scatter-vs-auth
(pcnmobile/gsm6/macmyths), DA encyclopedia 2026
(advancedsetting, klaim tanpa berkas MT6833 Transsion —
gugur sama brutal33/55), dan nama tetangga
`MTK_AllInOne_DA.bin`/`DA_SWSEC.bin` (bukan nama persis,
bukan kandidat: signer-nya bukan K2, brutal55 §3).
Lokal: nol berkas bernama itu di workspace; string-nya
hanya di efuse xml X6711/LI9 + prompt panel.
Konsisten kesimpulan struktural brutal34/55: DA+auth
hidup di tool flash/servis Transsion, tidak di paket
scatter publik dan tidak terindeks sebagai berkas lepas.
DA Transsion MT6833 pasca-Nov-2024 tetap **nol di tangan**
— yang bergerak sesi ini oracle-nya, bukan DA-nya.

## 5. Dampak ledger + sisa hunt

1. **Sumbu signer menguat nyata, g tidak digeser laporan
   ini.** K2 stabil terukur s.d. Feb-2025 lintas model;
   skenario "signer berotasi sesudah Nov-2024 sehingga DA
   2024 ditolak preloader baru" mati untuk build
   Feb-2025. Sisa ketidakpastian signer = build unit
   brick vs acuan + build pasca-Feb-2025 (LI9 15.1.x /
   X6711 V840 Apr-2025, keduanya masih terkunci akses
   brutal55/56).
2. Sisa hunt urut nilai: (a) LI9 15.1.x / X6711 V840
   scatter bila mirror gratis muncul — preloader-nya
   oracle K2 pasca-Feb-2025; (b) berkas
   `MTK_AllInOne_DA_V3.bin`/`auth_sv5_MT6833_V3.auth`/
   `DA_BR_MT6833.c8d9` di bundle tool publik gratis bila
   muncul; (c) KI8 V1212 retry quota (nilai rendah).
3. Jangan ulang: hunt DA lewat paket scatter Transsion
   (nol DA terverifikasi isi LI9+X6711), DA encyclopedia/
   klaim vendor tanpa berkas, nama DA generik tetangga
   sebagai kandidat D7.

## 6. Pengecualian eksplisit (99%)

- Preloader X6711 tidak didisassembly; peran slot K1→K2
  diwarisi rantai kode P661N brutal21 + posisi/isi slot
  identik di tiga preloader. Keaslian paket gsmmafia
  tidak diverifikasi ke Transsion; CRC cocok CD paket
  itu sendiri, dan K2-nya cocok acuan — pemalsuan yang
  lolos dua-duanya tidak masuk akal, tapi tetap dicatat.
- "Nol berkas DA_V3" = nol terindeks publik sesi ini
  (search terindeks), bukan bukti berkas tidak ada di
  bundle tool tertutup/berbayar.
- KI8 quota = observasi 10 percobaan sesi ini; bisa
  pulih kapan saja seperti X6711.
- Build unit brick vs acuan tetap tidak diketahui
  offline. Nol eksekusi perangkat, nol login/beli/kirim.
