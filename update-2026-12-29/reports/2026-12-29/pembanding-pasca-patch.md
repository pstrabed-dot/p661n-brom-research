# Pembanding preloader MT6833 pasca-patch CVE-2026-68669 — sisiran 29 Des 2026

Target: firmware MT6833 build Des 2026/Jan 2027, patch level Des 2026+, yang BL/preloader-nya
bisa diambil publik, untuk diff bounds-check lawan Samsung SM-A146P EZK1
(preloader 20261117-103315, patch 5 Nov 2026, terbukti belum ada bounds check baru —
lihat diff-preloader-samsung-p661n.md).

## Vonis

**Per 29 Des 2026 tidak ada paket firmware MT6833 pasca-patch yang tersedia publik.**
Keyakinan tinggi untuk Samsung/Xiaomi (daftar build resmi terindeks), sedang untuk
Oppo/Realme/Vivo/Transsion (OTA tidak selalu terindeks publik).

Satu pengecualian parsial: Oppo A79 5G (CPH2557, MT6833) terlihat menjalankan
patch Desember 2026 di perangkat pengguna, tetapi paket firmware-nya belum terbit publik.

Catatan penting: patch level Android Des 2026 pun belum membuktikan patch MediaTek
ALPS11059162 ikut masuk; patch vendor chipset bisa tertinggal satu siklus dari patch level.

## Bukti per model (build terbaru + patch level, dicek 29 Des 2026)

### Samsung (MT6833)
| Model | Build terbaru | Patch | Rilis | Catatan |
|---|---|---|---|---|
| SM-A146P A14 5G | A146PXXSMEZK1 | 5 Nov 2026 | 8–15 Des 2026 | sudah diunduh+didiff, belum ber-patch |
| SM-A146U A14 5G US | A146USQSLEZK1 | 5 Nov 2026 | 9–15 Des 2026 | build 20 Nov 2026, changelist sama 31154426 |
| SM-A146U1 | A146U1UESNEZK1 | 5 Nov 2026 | 15 Des 2026 | quarterly, support s.d. 31 Jan 2027 |
| SM-A136B A13 5G | A136BXXSDDZC1 | 1 Nov 2025 | 8 Apr 2026 | support berakhir 31 Des 2025 |
| SM-M136B M13 5G | M136BXXSFDZE4 | 5 Mei 2026 | 17 Jun 2026 | update berakhir |
| SM-A226B A22 5G | A226BXXSBDZC3 | 1 Jan 2025 | 30 Mar 2026 | EOL |
| SM-A146B A14 5G India | A146BXXSGDZK2 | 5 Nov 2026 | 1 Des 2026 | **Exynos 1330, bukan MT6833** — jangan salah ambil |

A14 5G quarterly: build berikutnya realistis Feb 2027 (patch Jan/Feb 2027),
itu kandidat pembanding Samsung pertama yang mungkin memuat ALPS11059162.
Support berakhir 31 Jan 2027, jadi mungkin hanya satu build lagi.

### Oppo/Realme (MT6833/Dimensity 6020)
- Oppo A79 5G CPH2557: patch Des 2026 terlihat di 1 laporan perangkat pengguna
  (deviceinfo.app, kernel 6.6.118, Android 15). Paket publik terbaru yang terindeks:
  full OTA CPH2557_15.0.0.2000(EX01) terdaftar 20 Okt 2026 (qlmflasherpro, banyak region),
  sebelumnya 15.0.0.1800EX01 build 11 Mar 2026 (berbayar di gsmxbook).
  Build patch Des 2026 (kemungkinan 15.0.0.21xx) belum terindeks publik per 29 Des 2026.
- Realme Narzo 60 RMX3750: terbaru RMX3750_15.0.0.1910(EX01), patch Jul 2026, 18 Sep 2026
  (realmeupdater). Quarterly, berikutnya mungkin patch Okt/Des tapi belum terbit terindeks.

### Vivo
- Y28 5G V2315 (D6020): patch terbaru terlihat Sep 2026. Y36 5G support tertutup.
  Vivo sendiri mencatat patch chipset vendor bisa tidak masuk paket bulan berjalan.

### Xiaomi
- Redmi Note 11 5G / Poco M4 Pro 5G (D810, MT6833): EOL, HyperOS 1 Android 13 terakhir,
  masuk daftar end-of-support Mar/Nov 2026. Tidak akan ada build pasca-patch.

### Transsion
- Model D6020 Transsion (Spark 10 5G dll) support tertutup; tidak ditemukan build
  patch Des 2026 terindeks. P661N sendiri mentok V660 patch Jul 2025.

## Konsekuensi

1. Diff pasca-patch belum bisa jalan sekarang; bahan pembanding belum ada di ruang publik.
2. Pantau dua kanal: (a) Samsung A14 5G build berikutnya (~Feb 2027, sebelum support
   berakhir 31 Jan 2027 — kalau build itu tidak muncul, Samsung selesai);
   (b) paket OTA/OFP Oppo A79 5G 15.0.0.21xx begitu terindeks.
3. Begitu salah satu muncul: unduh BL/preloader saja (jalur FUS Samsung sudah terbukti;
   Oppo full OTA zip berisi payload, preloader di dalamnya), ekstrak, diff fungsi
   permukaan host lawan EZK1 dengan metode Ghidra yang sama.
4. Vonis ledger CVE-2026-68669 tidak berubah: kandidat tanpa PoC, lokasi bug belum terpetakan.

## Sumber (diakses 29 Des 2026)
- samdb.org/model/SM-A146P, SM-A146U, SM-A136B, SM-M136B, SM-A226B
- samfrew.com/devices/galaxy-a14-5g/sm-a146p, sm-a146u, sm-a146u1, sm-a146b
- droid-developers.com firmware SM-A146P (cek 28 Des 2026), SM-A226B, Poco M4 Pro 5G
- deviceinfo.app/devices/oppo/a79-5g (patch Des 2026, 1 share), vivo Y28 5G
- qlmflasherpro.com CPH2557_15.0.0.2000(EX01) 20 Okt 2026
- realmeupdater.com/RMX3750 (15.0.0.1910, patch Jul 2026)
- vivo.com/en/security (catatan patch chipset bisa tertinggal)
