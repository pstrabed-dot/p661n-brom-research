# Brutal33 — Hunt bahan baru publik: DA/preloader Transsion pasca-2025, DA MT6789, firmware P661N pasca-V660

Web publik saja (Moli + pencarian), 30 Des 2026 ±06:11–06:30 WIB.
Tanpa login/beli/pesan/sentuh HP/flash/PoC. Unduhan hanya potongan
kecil publik gratis via range-request dari paket firmware publik
(DA/preloader/scatter/flash.xml, total <1,3 MB dari paket 6,77 GB;
paket utuh tidak diunduh). Basis: brutal28-preloader-build,
brutal29-da-generasi-diff, brutal22-k1k2-oracle, brutal31-platform.
Artefak sesi: `brutal33-work/` (DA_BR.bin, preloader X6880,
scatter MT6789, flash.xml).

**VONIS: (1) Oracle RS4 TERTUTUP TERBUKTI. DA MT6789 Transsion
build 2025-06-13 (Infinix X6880, paket RU V1530 250613) berhasil
diambil potongannya; DA1+DA2-nya lolos PSS persis dengan blob
`fce5968b…` (slot sesudah-K1 di preloader RS4 2024 dan di
preloader X6880 20250613, byte-identik), gagal K1 dan K2.
Jadi `fce5968b…` = modulus signer DA MT6789 Transsion, stabil
2024→2025, bukan K2. (2) Modulus SLA di DA2 MT6789 Jun-2025 =
byte-identik modulus SLA DA2 MT6833 2023/2024
(`4f1ef5b4…23937`): kunci SLA tidak berotasi lintas chip dan
lintas 2023→2025. OEM cert root DA2 MT6789 = K1 (sama DA2-2024
MT6833). (3) DA/preloader Transsion MT6833 pasca-20250106:
dua kandidat nyata teridentifikasi tapi belum di tangan —
X6711 `250219V833` (Drive publik, kuota Drive intermiten) dan
LI9 `250805V933` (link placeholder/members). Nol DA MT6833
pasca-2025 yang terverifikasi hash sesi ini. (4) Firmware P661N
pasca-V660: nol; HalabTech V660 diam di 87 visits/1 download
(naik 1 visit dari brutal31), isi/hash tetap nol. Arah bukti
(1)+(2): rotasi signer/SLA Transsion terbukti tidak terjadi di
keluarga tetangga selama ±15 bulan — mendukung, bukan membuktikan,
K2 unit brick = K2 acuan; angka g panel tidak digeser laporan ini
sendiri.**

## 1. Bahan baru yang DIDAPAT + dibedah: X6880 MT6789 (250613)

Sumber primer dibuka Moli: halaman anyfirmware X6880 (updated
22 Des 2026), file `Infinix_Hot_50_Pro_Plus_X6880_MT6789_RU_V1530_250613_MXML.zip`,
tautan Drive publik gratis tanpa login.
https://www.anyfirmware.com/download-infinix-hot-50-pro-plus-x6880-firmware-file/

Range-request terverifikasi: ukuran paket 6.771.452.693 B,
88 entri ZIP64. Potongan yang diambil + sha256:

| Berkas | Ukuran | sha256 |
|---|---|---|
| `download_agent/DA_BR.bin` | 768.496 | `1a9c21f271ca6f0ed9a260ce1580dde8f4508b034d8022a21d64c5bebf8625c1` |
| `preloader_x6880_h8912.bin` (= `preloader_raw.img`) | 379.916 | `11d8aa9a476937a32e0c4d862c9b902a227b7550531a4e940559504b57f6a3af` |
| `MT6789_Android_scatter.txt` | 66.038 | `cb2f0aa090d4755963472513b7b1902630937a9b28ca4bd9d790b1161bcf0396` |
| `download_agent/flash.xml` | 554 | `489959ce421cdcfca8447bdc7a0de67ae9dcd849d6bbb5973807f0499bffc511` |

`flash.xml`: project `x6880_h8912`, build_time
`2025-06-13 13:39:37`, security_version 3.0, key_version V5,
efuse_enable yes, tran_auth_version V1. Scatter platform MT6789.
Preloader build stamp `20250613-133850`, `usbdl_vfy_da` ada.
DA header: `MTK_DOWNLOAD_AGENT`, `MTK_DA_v6_2025-06-13 13:39:37`
— DA generasi v6/XML, beda format dari kontainer klasik
MT6833_1/2.bin 2023/2024; tidak transferable sebagai kandidat
DA P661N, nilainya oracle signer/SLA saja.

### 1.1 Signer: blob RS4 terverifikasi PSS

- Preloader X6880: K1 3× (`0x5B768` compiled-in, `0x5C6C0`,
  `0x5C8CC` cert), K2 **nol**. Slot 256 B tepat sesudah K1
  compiled-in (`0x5B868`): sha256
  `fce5968b598ee65eb5e9323d6a5aa6def8b6c14ec44a8844e6a6a26d41f20fb0`
  — persis blob RS4 brutal22/23/28 (head `bc205d71…`, tail
  `…1c52515`, ganjil).
- Region DA dari header DA_BR: DA1 file `0xBC` s.d. `0x63C94`
  (code 408.280 B + sig 256 B), DA2 file `0x63C94` s.d. EOF
  (code 359.516 B + sig 256 B). PSS manual MGF1-SHA256,
  e=65537, salt 32 B, trailer `0xBC` (metode brutal22):
  - DA1: **lolos `fce5968b…`**, salt
    `fb814ab9e905b4a37847c7ac0524062704bfb703690f7e3e9838d2ee24beb498`;
    gagal K1/K2 (trailer salah).
  - DA2: **lolos `fce5968b…`**, salt
    `2f610eab297d6f565699a5f7935faa085a2dfc84b0ee5c0894e8daaeda7774ea`;
    gagal K1/K2.
- Kesimpulan: signer DA Transsion per-keluarga chip (MT6833=K2,
  MT6789=`fce5968b…`, MT6768=K2 per brutal22), stabil RS4
  build 20240322/20240523 → X6880 20250613. Label "kandidat
  modulus signer-DA RS4 belum uji PSS" di brutal22/23/28
  **gugur, diganti terbukti**.

### 1.2 SLA + OEM di DA2 MT6789 Jun-2025

- Scan byte-exact modulus SLA MT6833 (`4f1ef5b4…23937`,
  brutal22 §4) di DA_BR: **1 hit**, file `0xB8DE4`
  (offset region DA2 `0x55150`), diikuti eksponen `01 00 01`
  di `0xB8EE4`. Modulus SLA yang sama dipakai DA2 MT6833
  2023, DA2 MT6833 2024, dan DA2 MT6789 2025.
- K1 di DA_BR: 1× di `0xB738C` (wilayah DA2) — OEM cert root
  DA2 MT6789 = K1, sama seperti DA2-2024 MT6833 (brutal22).
  K2 nol di seluruh DA_BR.
- String DA2: `<sla version="3.0">`, `SLA EMSG Received.`,
  `2024_09_03 da_ver : 3` — versi SLA/DA tidak naik dari era
  2024 yang dikenal; tidak ada bukti generasi SLA baru.
- Implikasi ledger: gerbang SLA bukan variabel rotasi kunci;
  yang membedakan antar chip/generasi tetap signer DA (K2 vs
  `fce5968b…`) dan penegakan di preloader, bukan modulus SLA.

## 2. Kandidat MT6833 pasca-20250106: ada, belum di tangan

| Kandidat | Build | Akses | Status sesi ini | Relevansi |
|---|---|---|---|---|
| Infinix Note 30 5G X6711 `X6711-H333EHI-U-GL-250219V833` | 19 Feb 2025 | Drive publik gratis via gsmmafia (halaman 21 Des 2026) | Range head 512 B **berhasil sekali** (zip 7.154.903.265 B, entri pertama `APDB_MT6853_S01__W2409`), percobaan berikut kena halaman "Quota exceeded" Drive (2040 B) berulang | Preloader+DA Transsion MT6833-class pasca-acuan bila chip terkonfirmasi dari scatter; uji K2 langsung. Chip **belum** terkonfirmasi: nama APDB MT6853 ≠ bukti SoC, varian X6711 lain terindeks MT6893/MT6833 |
| Tecno Pova 6 Pro LI9 `LI9-H335AB-V-BASE-250805V933DevT.7z` 6,8 GB | 5 Agu 2025 (Android 15/HiOS 15) | lexzytechinc, tautan unduh `#` placeholder + "Members Link" | Listing saja, nol berkas; pencarian nama persis nol mirror publik | Kandidat terbaik tanggalnya untuk K2/DA MT6833 2025; penghalang akses, bukan ketiadaan |
| LI9 `V1478 241015` (tecnofirmware), `V836_240130`, `V1002 240314` | 2024 | Drive gratis (klaim halaman) | Tidak diambil: pra-acuan 20250106, nilai diff K2 nol | — |
| X6711 `MT6833_V3240_240521` / `V3088_240313` | 2024 | getdroidtips | Pra-acuan, tidak diambil | — |
| KJ8 Spark 20 Pro 5G `KJ8_MT6833_V756_IN_240430` | 2024 | getdroidtips/tecnofirmware | Pra-acuan | — |

Sumber: https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/
dan https://lexzytechinc.com/tecno-pova-6-pro-li9-firmware/
dan https://tecnofirmware.com/tecno-pova-6-pro-li9/

Catatan LI9: catatan update regional Tecno (via ringkasan
pihak ketiga) menunjukkan update LI9 berlanjut Jul 2025–Mei 2026
(`LI9-15.1.1` → `LI9-15.1.2`), jadi build MT6833 Transsion
2025–2026 memang ada di jalur OTA; paket scatter publiknya
yang tidak terindeks gratis.

## 3. P661N pasca-V660 + listing lain

- HalabTech `P661N-H334IJKLN-T-GL-250723V660.zip` 6,76 GB:
  crawl <1 jam, **87 visits / 1 download** (brutal31: 86/1),
  listing 2026-11-29, nol isi/hash/scatter/preloader
  terpublikasi, nol mirror nama persis. Akses unduh tidak
  dicoba (login/kredit di luar izin).
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- OTA P661N: tidak ada build pasca `250723V660` terindeks sesi
  ini (pencarian nama persis + V641/V660 hanya HalabTech);
  konsisten brutal31 (OTAChecker newest Jul 2025).
- Hovatek: P661N hanya paket lama `231124V680` 4,11 GB (Mega);
  indeks itel Hovatek tidak memuat build 2025. X6880 alternatif
  Hovatek `X6880-15.1.2.145SP10_OP001PF001AZ` 7,31 GB (Mega,
  via anyfirmware) — DA/preloader-nya mungkin lebih baru dari
  250613, tidak diambil (Mega terenkripsi, oracle §1 sudah
  tertutup; nilai tambah hanya tanggal DA).
- Needrom: pencarian `site:needrom.com` itel P661N/Infinix
  MT6833 = nol hasil.
- ROM Palace (arsip Transsion gratis, API publik): query API
  itel/p661n, infinix/x6711, infinix/x666, itel/s666ln,
  infinix/x6880 semuanya `not_found` (Moli, primer). Model
  target tidak ada di arsip itu.
- MobiFirmware: halaman kategori itel memuat entri P661N tanpa
  build/hash terbaca dari hasil pencarian; tidak dibuka lebih
  dalam (tidak ada indikasi build pasca-V660).
- RS4 `S666LN-MA66BABCDEFLMNQ-T-OP-250516V1582`: listing
  blogspot Jun 2025, tautan berlabel "Download Link Paid" +
  jasa remote — berbayar, tidak diambil. Relevansi turun:
  oracle signer MT6789 sudah tertutup §1 tanpa paket ini.
- DA Auth All-in-One (firmwaresfile, halaman diperbarui
  16 Des 2026): berkas MediaFire `MTK_AllInOne_DA.bin`
  17,43 MB **diunggah 2022-08-11** (primer Moli) — generik lama,
  bukan DA pasca-2025; tidak diunduh.
- GitHub (API pencarian repo): `MT6833 DA` 3 repo (2 repo riset
  sendiri + modul kernel), `MT6789 DA` 6 (kernel/log, nol DA
  Transsion), `transsion DA download agent` 0, `infinix DA auth`
  0, `MT6833 preloader` 2 (riset sendiri + tool Xiaomi).
  Nol DA/preloader Transsion baru di GitHub terindeks.
- Klaim vendor/blog (ART v8.0.9.5 "Transsion MTK without auth"
  Des 2026, DA encyclopedia 2026, AMT/TSM): tanpa berkas
  DA/preloader/hash yang bisa dibuka untuk MT6833 Transsion —
  gugur sebagai bahan, konsisten brutal31.

## 4. Dampak ledger

1. **Oracle RS4 tutup**: jangan lagi labeli `fce5968b…`
   "belum terverifikasi". Signer DA = per-keluarga chip,
   stabil ≥15 bulan di MT6789.
2. **SLA modulus tutup lintas chip/tahun**: satu modulus
   2023→2025 MT6833+MT6789. Rotasi SLA bukan penjelasan
   kegagalan apa pun di ledger.
3. **g (signer K2 unit brick)**: bukti tidak langsung
   menguatkan arah "K2 tidak berotasi" (signer tetangga stabil,
   SLA stabil, OEM root stabil K1), tapi bit K2 MT6833 pasca-
   Nov-2024 tetap hanya bisa diputus bahan §2 atau uji
   perangkat. Angka panel tidak digeser dari laporan ini.
4. **Sisa hunt yang bernilai**: (a) retry range-extract X6711
   V833 sesudah kuota Drive pulih (preloader+DA+scatter saja,
   pola §1) — uji K2 + chip dari scatter; (b) mirror publik
   LI9 V933/15.1.2 bila muncul; (c) isi V660 bila akses sah
   berubah. Selain itu permukaan bahan-baru jenuh per sesi ini.

## 5. Pengecualian eksplisit (99%)

- X6711 V833: hanya 512 B head terbaca; chip, isi, hash,
  preloader/DA belum terverifikasi. Kuota Drive bisa pulih
  (±24 jam menurut halaman Drive) — "belum di tangan" bukan
  "tidak ada".
- LI9 V933: keberadaan dari satu listing pihak ketiga;
  tautan placeholder, berkas tidak diverifikasi.
- DA_BR X6880 adalah DA v6/XML MT6789: kesimpulan signer/SLA
  berlaku untuk berkas itu; tidak ada klaim DA ini jalan di
  P661N/MT6833, dan format v6 tidak dibandingkan handler-level
  dengan DA klasik MT6833 sesi ini.
- Pencarian web = permukaan terindeks publik per 30 Des 2026
  ±06:30 WIB; grup privat, menu login/kredit, dan paket belum
  terindeks di luar cakupan. Nol eksekusi perangkat.
