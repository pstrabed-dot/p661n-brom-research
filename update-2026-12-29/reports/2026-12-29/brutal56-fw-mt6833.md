# Brutal56 — Sampel firmware MT6833 tambahan + pantau pasca-patch

30 Des 2026 ±13.34 WIB. Publik anonim saja: browser.search + Moli.
Tanpa login/beli/kirim, HP tidak disentuh. Acuan: brutal22-k1k2-oracle.md,
diff-preloader-samsung-p661n.md.

**VONIS NOL JUJUR: tidak ada sampel preloader MT6833 BARU yang berhasil
di-range-extract run ini, dan tidak ada build MT6833 pasca-patch
(CVE-2026-68669, bulletin MediaTek 7 Des 2026, Patch ID ALPS11059162,
MSV-8112) yang ditemukan publik di Transsion/Samsung/Oppo. Build
terbaru tiap vendor semuanya dibangun SEBELUM 7 Des 2026, jadi belum
bisa memvonis patch masuk atau K2 berotasi. Satu-satunya kontinuitas
yang terukur run ini: preloader Samsung terbaru lokal (EZK1) nol
K1/K2 Transsion — memang beda vendor, bukan rotasi.**

## 1. Build terbaru per vendor (hasil hunt)

| Vendor | Model MT6833 | Build terbaru ditemukan | Tanggal build | vs patch 7 Des 2026 |
|---|---|---|---|---|
| Samsung | SM-A146P (A14 5G, D700) | A146PXXSMEZK1, Android 15, patch 5 Nov 2026, bootloader M/22 | 17 Nov 2026 | sebelum; sudah lokal `paket-b-fw/preloader_a146p_ezk1.img` |
| Samsung | SM-A226B (A22 5G, D700) | A226BXXSBDZC3, Android 13, patch 1 Jan 2025 | rilis 30 Mar 2026 (XID/XXV/THL) | sebelum; patch level lama |
| Oppo | CPH2617 (A59 5G, D6020) | 15.0.0.1800EX01_260407 (juga 1603EX01_20260127, 1602EX01_20251230) | 7 Apr 2026 | sebelum |
| Oppo | CPH2321 (A53s 5G, D700) | CPH2321export_11_C.15_2022101316580000 | 13 Okt 2022 | jauh sebelum |
| Transsion/Infinix | X6711 (Note 30 5G, D6080) | V840_250418 (X6711-H333EHI-U-GL-250418V840) | 18 Apr 2025 | sebelum |
| Transsion/itel | P661N (P55 5G) | MT6833_GL_V124_240911 (juga V446_230911) | 11 Sep 2024 | sebelum; acuan lokal build preloader 20250106 |
| Transsion/Tecno | LE8 (Pova 5G) | — | — | BUKAN MT6833: MT6877/D900, coret dari daftar |

Catatan: klaim tool berbayar (MDMFixTool 24 Des 2026 "MT6833 Preloader
Mode", TSM Pro 17 Des 2026 Transsion preloader AUTH 2026 patches,
EFT Pro 7 Des 2026 Oppo/Realme MT6833) adalah klaim vendor tool,
bukan sampel firmware, tidak diverifikasi, tidak dibeli.

## 2. Range-extract: semua gagal, alasan terukur

- Samsung EZK1: halaman SamFrew via Moli terbaca (7,2 GB ZIP, standard
  free speed-limited), tapi tidak ada URL file langsung yang bisa
  di-Range; FOTA resmi `fota-cloud-dn.ospserver.net/firmware/XID/
  SM-A146P/version.xml` (juga SM-A226B, SM-A146B, EUX) = Access Denied
  Akamai dari VM ini. Preloader EZK1 toh sudah lokal dari paket-b.
- Oppo CPH2617 1800: oppostockrom.com Moli timeout 25 dtk;
  firmwarefile.com Moli = "Your request was blocked";
  filewale.com Moli = SSL EOF. Paketnya .ofp terenkripsi
  (OPlus EDL/MSM, butuh auth) — range-extract ZIP pun tidak
  langsung memberi preloader plaintext.
- Transsion X6711 V840 / P661N V124: listing firmwarefile/
  flashfilefirmware/filewale/mobifirmware, mirror free/paid di balik
  halaman unduh; mobifirmware menandai V840/V833 PREMIUM. Tidak ada
  direct link anonim yang terverifikasi run ini; tidak login/beli
  sesuai batas tugas. Moli flashfilefirmware P661N terbaca normal
  (1 file, V124, link checked) tapi tanpa URL file mentah di markdown.

## 3. Kontinuitas K2 (yang benar-benar diukur run ini)

K1/K2 diambil ulang dari `preloader_b_143_8ysh.img` file
0x684D8/0x685D8; sha256 cocok brutal22 persis:
K1 `0d14f0d60adae669340b6d297295097d53aa89f9efe061f4dd370f3ed43ac1f9`,
K2 `896816173967ac2c2f86b4583562af58a1d95bf949f304d8f253d824ef76ee20`.

Scan byte-exact atas `paket-b-fw/preloader_a146p_ezk1.img`
(4.194.304 B, sha256 `b53cfdc4f86a93642d89cfd86c20866fe65dd3b3be73f70b5f68e9604cf58031`,
build string `20261117-103315`):
K1 = **nol**, K2 = **nol**. Sesuai brutal22 §2 (K2 eksklusif preloader
P661N; K1 root image Transsion) — Samsung memang kunci vendor sendiri.
Ini BUKAN bukti rotasi K2 dan BUKAN bukti patch; diff 29 Des sudah
menunjukkan EZK1 tanpa bounds-check baru di fungsi host terpetakan,
kemungkinan belum memuat ALPS11059162 (build 17 Nov < bulletin 7 Des,
konsisten).

Untuk Transsion/Oppo tidak ada preloader baru terambil, jadi
kontinuitas K2 pasca-2024 (brutal22 §5: DA termuda lokal Nov-2024)
tetap **belum terputus**. Jangan klaim K2 masih hidup/mati di build
baru dari data run ini.

## 4. Pantau pasca-patch: pemicu konkret

1. Samsung SM-A146P build patch Des 2026/Jan 2027 (dukungan keamanan
   s.d. 31 Jan 2027 menurut SamFrew/samdb): kandidat pertama yang
   mungkin memuat ALPS11059162. Begitu muncul, ambil BL saja,
   ekstrak preloader.img.lz4, diff fungsi host vs EZK1 + scan K1/K2
   (tetap nol yang diharapkan) — nilai utamanya lokalisasi patch.
2. Oppo CPH2617 build >1800EX01 (mis. 19xxEX01, 2026 akhir/2027):
   hanya berguna bila ada jalur .ofp plaintext/range anonim; saat
   ini tertutup.
3. Transsion MT6833 build bertanggal 2026 (X6711/P661N/itel lain):
   belum ada satu pun di listing publik run ini; bila muncul,
   preloader-nya langsung uji K1/K2 byte-exact + PSS oracle DA
   pasangannya — itu yang memutus rotasi K2.
4. Bulletin MediaTek Jan 2027: cek apakah ALPS11059162 disebut
   terintegrasi / ada CVE preloader lanjutan.

## 5. Batas

Search publik + 4 fetch Moli + 4 curl FOTA + 1 scan lokal. Listing
firmware pihak ketiga bisa tertinggal dari OTA resmi; "tidak
ditemukan publik" ≠ "tidak ada". Tanggal build dari nama file/
listing, bukan dari binary, kecuali Samsung EZK1 dan P661N lokal.
