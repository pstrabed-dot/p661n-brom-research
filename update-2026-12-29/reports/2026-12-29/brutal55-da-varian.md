# Brutal55 — DA varian vendor/build lain MT6833: hunt publik + diff signer/SLA/da_ver/handler

Web publik anonim (Moli + browser.search) + range-extract,
30 Des 2026 ±13:34–13:41 WIB. Tanpa login/beli/kirim/sentuh HP.
Basis: brutal21 (signer K2), brutal29 (diff handler 2023/2024),
brutal33 (hunt bahan baru, X6711/LI9 belum di tangan),
brutal49 (da_ver efuse). Artefak: `brutal55-work/`
(preloader LI9 + scatter + efuse xml, total ±484 KB dari
paket 6,89 GB; paket utuh tidak diunduh).

**VONIS: nol DA Transsion/vendor MT6833 build lain yang
gratis-terambil sesi ini — jujur nol, bukan "tidak ada".
Yang DIDAPAT: paket LI9 V1478 (241015) ter-range-extract
central-directory-nya (75 entri, 6.892.005.626 B) dan
terbukti TIDAK memuat DA sama sekali; preloader-nya
(build 20241015-224945) memuat K1+K2 byte-identik acuan
P661N, jadi signer MT6833 Transsion stabil sekurang-
kurangnya Des-2023 → Okt-2024 lintas model (P661N/LI9).
Diff lokal tuntas: hanya pasangan Transsion 2023/2024 yang
lolos PSS K2, hanya DA2 mereka (+ DA_BR MT6789 2025) yang
memuat modulus SLA `4f1ef5b4…`, dan hanya mereka yang
punya getter da_ver `{1,7,2}`/`{1,7,4}` — semua DA vendor
lain lokal (Oppo/Realme/oplus/Vivo/Honor/generik
2020–2023) gagal K2+K1, nol modulus SLA itu, nol getter
da_ver bentuk itu. Kandidat pasca-2024 tetap terkunci
akses: X6711 V833 + KI8 V1212 Drive quota-exceeded,
LI9 15.1.x premium/kredit/placeholder, ROM Palace LI9
klaim "7 file gratis" = halaman 404 terverifikasi Moli.**

## 1. Hunt publik sesi ini

| Kandidat | Build | Akses publik | Hasil |
|---|---|---|---|
| Tecno LI9 V1478 `Tecno_Pova_6_Pro_LI9_MT6833_OP_V1478_241015` | 15 Okt 2024 | Drive gratis via tecnofirmware.com/tecno-pova-6-pro-li9/ | **Range-extract berhasil** (§2); nol DA di paket |
| Infinix X6711 `250219V833` | 19 Feb 2025 | Drive gratis via gsmmafia | Quota exceeded (halaman 2.040 B), sama brutal33 — belum pulih |
| Tecno KI8 `Tecno_KI8_MT6833_V1212_230317.zip` | 17 Mar 2023 | Drive publik (hasil search) | Quota exceeded juga |
| LI9 15.1.1/15.1.2 (250710–260421) | 2025–2026 | firmwaredrive listing; mobifirmware PREMIUM; firmware.mrauthtool login+1 kredit; findmyrom OTA zip (bukan scatter/DA) | Listing saja, nol berkas gratis; tidak diambil (login/kredit di luar izin) |
| LI9 ROM Palace "7 file gratis direct" | — | rompalace.com/tecno/li9/ | **404** (Moli + curl, 11.127 B halaman 404) — klaim SEO, konsisten API not_found brutal33 |
| LI9 V836 `240130` filefirmware "Mirror 1 Free" | 30 Jan 2024 | Halaman tanpa href unduh terbaca (Moli kosong) | Tidak terambil; pra-2024, nilai diff rendah |
| Infinity CM2 DA `DA_BR_MT6833.c8d9`, `MTK_AllInOne_DA_v2401.dec5.39b336e8`, `v2310/v2312.bf41` | 2023–2024 | Log forum publik (gsmhosting/martview), berkas di box berbayar | Nama/hash-suffix saja, nol berkas; v2401 bahkan tidak memuat MT6833 di daftar chip log-nya |
| `MTK_AllInOne_DA_V3.bin` + `auth_sv5_MT6833_V3.auth` | nama dari efuse xml LI9 (§2) | Search nama persis | Nol hasil berkas; hanya artikel generik DA/auth |
| DA encyclopedia 2026 / AMT / EFT / TFM | — | Klaim vendor | Tanpa berkas/hash MT6833 Transsion yang bisa dibuka — gugur, sama brutal33 |

Model MT6833 Transsion lain yang disisir query-nya
(KJ8, LH8n, X671B Note 12 Pro 5G 220527V603 Hovatek
Mega): nol paket scatter+DA gratis baru; X671B hanya
komponen Mega terpisah tanpa DA.

## 2. LI9 V1478 range-extract: nol DA, K2 sama

Metode: Drive confirm-form → suffix/tail range → ZIP64
EOCD (offset 6.892.005.528) → central directory
13.157 B di cdoff 6.891.992.371,
75 entri. Hanya 4 entri kecil diambil utuh:

| Berkas | Byte | sha256 |
|---|---|---|
| `preloader_li9_h335.bin` | 425.428 | `809e1d1d83a7a640d8960b7858eb210e8f9d3307f607881a884b677a2aa0d901` |
| `MT6833_Android_scatter.txt` | 56.007 | `2104d8954c44274f643cbb5b307a1d6f166417c5047c8ee43302f4c8f6a1c15b` |
| `efuse_MT6833.xml` | 2.456 | `be78ca112c0c4a10c41309b978df257909ec634a8a7a884b5ed60d0e5d1854a1` |
| `version.csv` | 336 | `ceb1f7a5c25a1ee2538d824cb7073dbcc3883a876b1cb9231d432ac709157206` |

- Isi paket: scatter platform MT6833 project `li9_h335`,
  preloader/boot/lk/super/dll — **nol entri DA/auth**
  di 75 entri (cek nama central directory utuh).
  DA memang tidak dikirim di paket scatter Transsion;
  ia hidup di tool/servis. Ini menjelaskan kenapa hunt
  DA lewat firmware scatter selalu nol: bukan belum
  ketemu, memang tidak ada di paket kelas ini.
- `efuse_MT6833.xml` menyebut DA eksternal yang
  diharapkan tool: `MTK_AllInOne_DA_V3.bin` +
  `auth_sv5_MT6833_V3.auth`, secure-ctrl DAA+SBC true,
  SLA false, sbc-pub-key PSS e=010001 n=`BF41BF60…`
  = K1. Nama DA/auth itu target hunt berikutnya,
  sesi ini nol berkasnya (§1).
- Preloader build stamp `20241015-224945`, string
  `usbdl_vfy_da` ada. Scan modulus: K1
  `0d14f0d6…` 3× (pertama file `0x65C78`), slot
  sesudahnya `0x65D78` = K2 `89681617…` byte-identik
  K2 acuan P661N (brutal21), tepat 1 hit aligned.
  Jadi preloader LI9 Okt-2024 memverifikasi DA dengan
  kunci yang sama dengan pasangan 2023/2024 lokal —
  signer per-keluarga chip, stabil lintas model.

## 3. Diff signer/SLA/da_ver/handler vs 2023/2024 lokal

Metode run ini: PSS manual (e=65537, SHA-256, MGF1,
salt 32, trailer BC; DB bit-atas dinolkan — tanpa itu
DA2-2024 tampak gagal palsu) lawan K2/K1 dari preloader
LI9 §2; scan byte-exact modulus SLA `4f1ef5b4…23937`
(region DA2-2024 `0x4FF38`) dan K1; pola getter da_ver
Thumb `01 21 07 22 <N> 23 80 E8 0E 00` (= stm {1,7,N},
brutal49); string handler `devc_/ctrl_/cmd_`.

| Berkas | Build | PSS K2 | Modulus SLA | K1 di DA2 | da_ver getter | Transsion |
|---|---|---|---|---|---|---|
| DA1+DA2 2023 (`MT6833_1.bin` `3d3b463e…`) | Dec 2023 | **OK/OK** | DA2 ya | tidak (M23, brutal22) | **2** (DA1+DA2) | DA2 ya |
| DA1+DA2 2024 (`MT6833_2.bin` `fd05df0a…`) | Nov 2024/Jan 2025 | **OK/OK** | DA2 ya | ya | **4** (DA1+DA2) | DA2 ya |
| Honor `DA_PL_M6833_HONOR.bin` `2e6baf96…` | kontainer 2025-01-01, DA1 Apr 2022 | gagal | tidak | tidak | tidak ada | tidak |
| Oppo/Realme `15_2025` DA1/DA2 | May 2021 | gagal | tidak | tidak | tidak ada | tidak |
| Vivo `2025` DA1/DA2 | Dec 2023 | gagal | tidak | tidak | tidak ada | tidak |
| oplus DA1 (2) | Nov 2021/Mar 2022 | gagal | tidak | tidak | tidak ada | tidak |
| Generik DA1/DA2 2020, (1) 2021, Preloader 2022 | 2020–2022 | gagal | tidak | tidak | tidak ada | tidak |
| `MT6833_DA2_from-saidanimelek26` `21ef28d3…` | — | gagal | tidak | tidak | tidak ada | tidak |
| X6880 `DA_BR.bin` MT6789 (pembanding) | Jun 2025 | gagal (signer `fce5968b…`) | **ya** | ya | tidak ada (format v6) | ya |

Handler (string, bukan registry — registry tuntas
brutal29 untuk 2023/2024): DA1 semua vendor 33 string
handler kecuali DA1-2024 32 (selisih = `0x40010`
check_rpmb_key_status yang dihapus, brutal29 §2.1);
DA2 vendor 59–62 string, semua memuat
`check_rpmb`/`set_meta_boot`/`read_register` yang di
DA2-2024 Transsion dimatikan/dihapus — pola hardening
2024 itu khas Transsion, bukan tren vendor lain.
`DA SLA Customer Disabled.` ada di Vivo/Preloader/
Honor, tidak di Oppo/generik — string cabang log,
bukan bukti SLA mati (brutal11). String `da_ver` ada
1–3× di DA vendor tapi tanpa getter `{1,7,N}`:
anti-rollback efuse bentuk brutal49 belum ditemukan
di DA vendor lokal mana pun.

Kesimpulan diff: tidak ada varian lokal yang lebih
longgar di gerbang mana pun yang relevan — signer
gagal total di D7, SLA modulus beda (auth vendor
sendiri), da_ver getter tidak ada bukan berarti lolos
(DA-nya tidak pernah jalan di preloader Transsion).
Satu-satunya sumbu yang masih bisa bergerak adalah
DA Transsion MT6833 pasca-Nov-2024 (da_ver ≥5?
signer rotasi?) dan itu persis yang terkunci akses §1.

## 4. Dampak ledger + sisa hunt

1. **g tidak bergerak.** K2 stabil Des-2023→Okt-2024
   lintas P661N/LI9 menambah bukti tidak langsung
   arah "tidak berotasi", sama kelas brutal33 §4;
   bit K2 pasca-Nov-2024 tetap hanya diputus DA/
   preloader pasca-2024 atau uji perangkat.
2. **Paket scatter Transsion = nol DA** terverifikasi
   isi (LI9), bukan asumsi. Hunt DA lewat firmware
   scatter LI9/X6711/KJ8 kelas ini sia-sia untuk DA;
   nilainya hanya preloader (oracle K2) + scatter.
   X6711 V833 tetap bernilai sebagai preloader
   Feb-2025, bukan sebagai DA.
3. Target hunt yang tersisa, urut nilai: (a) retry
   X6711 V833 sesudah quota Drive pulih — ambil
   preloader+scatter saja, cek slot sesudah K1;
   (b) berkas bernama `MTK_AllInOne_DA_V3.bin` /
   `auth_sv5_MT6833_V3.auth` / `DA_BR_MT6833.c8d9`
   di bundle tool publik gratis bila muncul;
   (c) LI9 15.1.x scatter bila mirror gratis muncul
   (preloader-nya oracle K2 2025–2026).
4. Jangan ulang: ROM Palace LI9 (404), DA
   encyclopedia/vendor claim tanpa berkas, DA vendor
   lokal sebagai kandidat D7 (gagal PSS terukur).

## 5. Pengecualian eksplisit (99%)

- Nol DA baru terambil = hasil akses sesi ini
  (quota/premium/404), bukan bukti DA pasca-2024
  tidak ada. LI9 15.1.2.170SP05 dan X6711 V840
  terindeks listing, isinya belum terverifikasi.
- Diff handler vendor = level string + getter pola,
  bukan registry/disassembly per vendor; cukup untuk
  vonis signer/SLA/da_ver karena DA vendor gagal di
  gerbang pertama (PSS K2).
- Preloader LI9 tidak didisassembly; peran K1/K2
  diwarisi brutal21 (rantai kode P661N) + posisi slot
  identik. Build unit brick vs acuan tetap tidak
  diketahui offline.
- Nol eksekusi perangkat, nol login/beli/kirim.
