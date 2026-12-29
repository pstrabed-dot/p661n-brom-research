# Paket B — bahan diff preloader MT6833 ber-patch CVE-2026-68669

Tanggal sisir: 29 Des 2026 pagi WIB.
Target: satu file preloader MT6833 build lebih baru dari dump P661N kita
(`20250106-150845`), idealnya membawa patch `ALPS11059162`
(CVE-2026-68669, bulletin MediaTek Des 2026, terbit 7 Des 2026).
Hasil: **belum ada file preloader yang berhasil diunduh.** Kandidat
terdekat ada dan teridentifikasi persis, penghalangnya akses unduh,
bukan ketiadaan firmware.

Catatan waktu patch: MediaTek menyatakan OEM diberi tahu minimal dua
bulan sebelum publikasi 7 Des 2026, jadi build OEM sekitar Okt–Nov
2026 *mungkin* sudah membawa fix, tetapi tidak ada sumber yang
membuktikan build tertentu di bawah ini memuat `ALPS11059162`.
Patch level Android bukan bukti patch preloader MediaTek masuk.

## Kandidat terurut paling baru

### 1. Samsung Galaxy A14 5G SM-A146P — A146PXXSMEZK1 (terbaik)

- Chipset MT6833 (Dimensity 700), codename `a14xm`.
- Build date **17 Nov 2026**, security patch **5 Nov 2026**,
  rilis 8–15 Des 2026 tergantung region (XID Indonesia termasuk).
- File: `SM-A146P_3_20261118153402_usyco17sas_fac.zip`,
  6.155.005.024 byte (5,73 GiB), CRC32 `C69F2419`.
- Isi arsip terkonfirmasi listing: BL
  `BL_A146PXXSMEZK1_A146PXXSMEZK1_MQB117455617_REV00_user_low_ship_MULTI_CERT.tar.md5`
  (preloader ada di dalam BL), AP, CP, CSC, HOME_CSC.
- Sumber: https://samfrew.com/download/Galaxy__A14__5G__/skpz/XID/A146PXXSMEZK1/A146POLEMEZK1
  dan https://sfirmware.com/firmware/SM-A146P/A146PXXSMEZK1-A146POLEMEZK1-A146PXXSMEZK1/
- Penghalang persis: SamFrew direct file
  (`/files/z54b5ba027e67/SM-A146P_3_20261118153402_usyco17sas_fac.zip`)
  mengembalikan HTML halaman login (Clerk `signed-out`), bukan zip,
  jadi range request tidak bisa jalan tanpa akun. sfirmware hanya
  menawarkan `SFirmwareDownloader.exe`. samdb.org link unduh kena
  Cloudflare challenge 403 dari VM ini.
- Jalan sah berikutnya: unduh lewat Frija/SamFirm dari server Samsung
  (FUS, tanpa akun) di PC, lalu ambil BL saja; atau akun SamFrew
  gratis lalu range-extract BL dari zip 5,73 GiB. Keduanya di luar
  jangkauan sesi ini (tidak login, tidak menjalankan downloader exe
  pihak ketiga yang belum terverifikasi).

### 2. Oppo A79 5G CPH2553/CPH2557 — patch Sep 2026, build 2026

- Chipset MT6833 terkonfirmasi halaman spek Oppo India.
- Bukti lapangan: log tool 4 Des 2026 menunjukkan unit CPH2553
  Android 15 ColorOS dengan security patch **September 2026**;
  log lain menunjukkan build date 6 Mei 2026, patch 2026-05-01.
- Penghalang: Oppo tidak menerbitkan firmware penuh publik; paket
  OTA lewat server Oppo (gauss-componentotamanual) tidak
  teridentifikasi URL paketnya untuk model ini dari sisir ini.
  Listing stock ROM publik yang ketemu hanya build lama 13.1.1.540.
- Sumber: https://www.oppo.com/in/smartphones/series-a/a79-5g/specs/
  dan log komunitas di hasil pencarian (bukan bukti unduhan).

### 3. Itel P55 5G P661N — V641 build 14 Mei 2025

- `P661N-H334IJKLN-T-GL-250514V641.zip`, lebih baru dari dump kita
  (Jan 2025) tetapi jauh sebelum bulletin Des 2026, jadi **bukan**
  bahan patch CVE; hanya berguna diff antar-build Transsion.
- Listing: https://filewale.com/files/p661n-h334ijkln-t-gl-250514v641zip/33809
- Firmware publik P661N lain yang terindeks mentok V124
  (`240911`, 5,24 GB). Security patch terakhir teramati di perangkat
  pengguna: Juli 2025. Tidak ada build P661N 2026 terindeks.

### 4. Samsung Galaxy A13 5G SM-A136U — A136USQSFDYJ1

- MT6833, build 7 Okt 2025, patch 1 Okt 2025. Lebih baru dari dump
  kita, sebelum bulletin. Penghalang sama: SamFrew/SamMobile.

### 5. Samsung Galaxy A22 5G SM-A226B — A226BXXSBDZC3

- MT6833, rilis 30 Mar 2026 tetapi security patch **1 Jan 2025**,
  jadi isi preloader-nya hampir pasti setara era dump kita.
  Tidak layak jadi bahan diff patch.

### Gugur

- Xiaomi/POCO MT6833 (evergreen dkk): EOL, build terakhir 2024.
- Infinix/Tecno MT6833 (Note 30 5G X6711, Hot 20 5G X666):
  firmware publik terindeks build 2022–2023 saja; Transsion tidak
  menerbitkan firmware resmi publik.
- Itel RS4 S666LN: MT6789, bukan MT6833, tidak relevan.

## Kesimpulan

Bahan diff yang benar-benar menjanjikan hanya satu:
**BL dari A146PXXSMEZK1** (build 17 Nov 2026). Firmware-nya ada,
teridentifikasi, dan gratis, tetapi tiga pintu unduh publiknya
terkunci login/Cloudflare/downloader exe dari VM ini.
Langkah berikutnya yang realistis: ambil firmware itu lewat
Frija/SamFirm (server Samsung resmi, tanpa akun) di PC, ekstrak
`preloader.img` dari BL, lalu diff lawan dump P661N
`20250106-150845`. Sampai file itu di tangan, Paket B berhenti di
daftar kandidat ini; tidak ada klaim patch sudah di tangan.
