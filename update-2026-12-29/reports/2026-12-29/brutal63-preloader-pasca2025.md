# Brutal63 — Hunt preloader Transsion MT6833 pasca-Feb-2025 (LI9 15.1.x / X6711 V840)

Web publik anonim + range-extract, 30 Des 2026 ±14:28–14:35 WIB.
Tanpa login/beli/kirim/sentuh HP. Basis: brutal62 (K2 stabil
terukur s.d. X6711 V833 19 Feb 2025; sisa gerbang LI9 15.1.x +
X6711 V840 18 Apr 2025), brutal55/56 (listing premium/kredit).
Artefak: `brutal63-work/` (header 7z/RAR LI9, struktur JSON,
txt password, halaman GsmNex/addrom, log probe; total range
diambil ±443 KB, paket utuh tidak diunduh).

**VONIS NOL JUJUR untuk oracle K2 pasca-Feb-2025: preloader
pasca-Feb-2025 tetap NOL di tangan, K2 belum teruji sesudah
19 Feb 2025. Tapi satu gerbang berubah nyata: paket LI9
15.1.1 yang di brutal55 cuma listing premium/kredit kini
DITEMUKAN sebagai berkas Drive publik gratis dan terbukti
dari isinya paket scatter MT6833 asli bertanggal Jul-2025 —
hanya saja `.rar` di dalamnya terenkripsi AES password
berbayar, jadi preloader-nya tetap terkunci. X6711 V840:
satu listing baru GsmNex (6,69 GB, tanpa unduh anonim);
mirror gratis lain nol. addrom LI9 16/16 link Drive mati
404, ROM Palace API not_found untuk LI9 dan X6711.**

## 1. LI9 15.1.1 — berkas gratis ditemukan, isi terkunci password

Sumber: search `"LI9" "15.1.1"` → Drive publik
`LI9-15.1.1.109SP05(OP001PF001AZ).7z`,
id `1HJZsaXcJ_HSVTmWS4fZltrzarBletDuj`, total
5.999.393.333 B, Last-Modified 01 Aug 2025. Confirm-form
anonim jalan (bukan quota), Range 206.

Range-extract struktur 7z (tanpa unduh utuh):

- Signature header: next-header offset 5.999.393.263,
  size 38, CRC `62b949ae` cocok. Encoded header di ujung:
  stream header asli packed 325 B LZMA (props `5d00100000`)
  di file 5.999.392.970 → unpack 854 B, CRC `31d115e4`
  cocok, sha256 `b6a0b694…ad16c`.
- Header asli: 3 folder LZMA2, 6 entri. Folder0 (packed
  246.193 B di file 32) = 3 berkas kecil; folder1 (packed
  5.999.011.447 B) = satu berkas
  `LI9-15.1.1.109SP05(OP001PF001AZ).rar` unpack
  5.998.696.275 B; folder2 = `Tecno-LI9.jpg`.
- Folder0 diekstrak penuh, CRC substream cocok semua:
  `Bkash,Nagot,Rocket Payment.jpg` 208.642 B CRC `9b693d3a`,
  `Contact US FOR Password [Paid Not Free].txt` 1.843 B
  CRC `4517cfda` sha256 `955c2e38…c1099`,
  `Helpline.png` 79.751 B CRC `729e652b`. Isi txt:
  "This File Only For Paid Users … Contact US" +
  kontak/pembayaran penjual (tidak dikontak, tidak dibeli).
- Head `.rar` inner (range 65.536 B di file 246.225,
  chunk LZMA2 uncompressed 57.155 B): RAR5, header TIDAK
  terenkripsi, entri terbaca dan membuktikan paket scatter
  asli — semua entri ber-extra-record enkripsi (tipe 0x01,
  KDF count 0x0f, salt+IV per berkas, datasize kelipatan 16):

| Entri RAR (offset) | Unpack | Datasize |
|---|---:|---:|
| `installed-files-ramdisk.txt` (29) | 229 | 128 |
| `installed-files-vendor.txt` (300) | 272.668 | 37.408 |
| `MT6833_Android_scatter.txt` (37.852) | 56.013 | 2.096 |
| `efuse_MT6833.xml` (40.092) | 2.456 | 1.040 |
| `MT6833_Android_scatter.xml` (41.263) | 92.997 | 1.984 |
| `Log/ADPT_20250711-021547_0.log` (43.391) | 190 | 112 |
| `Checksum.ini` (43.649) | 501 | 288 |
| `tool_custom.ini` (44.064) | 71 | 64 |
| `logo.bin` (44.258) | 2.582.064 | 2.216.336 |

  Log `ADPT_20250711` = paket dirakit 11 Jul 2025, konsisten
  jendela LI9 15.1.1 brutal55 (250710). Scatter 56.013 B
  sekelas scatter LI9/X6711 sebelumnya. Jadi ini bukan
  listing karangan: berkasnya nyata, gratis diunduh,
  isinya AES-password. Tanpa password (berbayar, di luar
  izin) preloader Jul-2025 tidak bisa di-range-extract
  jadi plaintext — oracle K2 tidak bergerak.
- Search nama persis `LI9-15.1.1.109SP05` / `OP001PF001AZ`
  / `15.1.2.170SP05`: nol mirror lain terindeks. Password
  tidak dicari/dibrute-force (di luar izin; KDF 2^15 +
  AES-256 memang tidak untuk ditebak).

## 2. X6711 V840 — listing GsmNex saja, nol mirror gratis

- Search persis `X6711-H333EHI-U-GL-250418V840`: nol berkas.
  Query longgar menemukan halaman GsmNex
  `gsmnex.com/index.php?a=downloads&b=file&id=13318`:
  nama persis V840, Filesize 6.69 GB, tanggal listing
  2026-12-16, visits 18 — halaman toko (Login/Register,
  cart USDT), nol form/link unduh anonim di HTML
  (36529 B tersimpan). Tidak login/beli.
- `X6711 TOUCH FIX AFTER UPDATE BY GSM SURAJIT.rar` Drive
  publik id `1xN44VM9kU1OL1QHoE4shYdBvtI_7MIRK`,
  5.332.877.054 B, Last-Modified 28 Sep 2024: RAR5 header
  terenkripsi (blok pertama tipe 0x04 encryption header),
  dan tanggalnya pra-Feb-2025 — gugur dua-duanya, tidak
  diekstrak lebih jauh.
- gsmmafia X6711 tetap V833 (sudah diambil brutal62);
  getdroidtips tetap build 2024. V840 gratis: nol.

## 3. Mirror lain yang dicek sesi ini — semua nol

- addrom LI9: halaman 200, tabel 16 link Drive tanpa label
  build; probe confirm 16/16 = Error 404 (log tersimpan).
- ROM Palace API publik: `brand=tecno&code=li9` dan
  `brand=infinix&code=x6711` dua-duanya `not_found` 404 —
  konsisten brutal55 (LI9 404), X6711 juga tidak ada.
- tecnofirmware LI9 tetap V1478 241015 (sudah brutal55);
  lexzytechinc LI9 tetap V1002/V933 2024; droid-developers
  hanya menunjuk tecnofirmware/romprovider.
- Sinyal samping LJ6n intro3 (klaim build 251223): gugur —
  LJ6 = Pova 7 4G MT6789, LJ6n tanpa sumber kedua,
  pola SEO karangan. Bukan MT6833.

## 4. Dampak ledger + sisa hunt

1. **Oracle K2 tetap berhenti di 19 Feb 2025.** Tidak ada
   bukti baru rotasi/tidak-rotasi signer sesudah itu;
   g tidak digeser laporan ini.
2. Yang berubah: LI9 15.1.1 naik kelas dari "listing
   premium" jadi "berkas nyata terverifikasi isi-header,
   terkunci password penjual". Gerbangnya kini persis
   satu: mirror tak-terenkripsi build yang sama (atau
   15.1.2), bukan lagi keberadaan paketnya.
3. Sisa hunt urut nilai: (a) mirror LI9 15.1.x tanpa
   password / X6711 V840 gratis bila muncul — preloader
   Jul-2025/Apr-2025 langsung oracle K2; (b) pantau
   GsmNex V840 + Drive LI9 id di atas (quota/password
   bisa berubah); (c) KI8 V1212 retry (nilai rendah,
   brutal62).
4. Jangan ulang: addrom LI9 (16 link mati), ROM Palace
   LI9/X6711 (not_found terukur API), touch-fix X6711
   (header terenkripsi + Sep-2024), LJ6n intro3.

## 5. Pengecualian eksplisit (99%)

- Isi `.rar` LI9 hanya terbaca header 9 entri pertama;
  entri preloader tidak teramati langsung (di belakang
  logo.bin 2,2 MB datasize, walk header lintas chunk
  LZMA2 tidak dilakukan) — keberadaannya disimpulkan
  dari pola paket scatter MT6833 + scatter/efuse/log
  yang teramati, bukan diamati. Enkripsi per-entri
  teramati di 9/9 entri itu.
- "Nol mirror gratis" = nol terindeks/terprobe sesi ini,
  bukan bukti tidak ada di bundle tertutup/berbayar.
- Keaslian paket LI9 tidak diverifikasi ke Transsion;
  header RAR + nama entri + tanggal log konsisten,
  isinya tidak bisa diverifikasi tanpa password.
- Nol eksekusi perangkat, nol login/beli/kirim/kontak
  penjual, nol brute-force password.
