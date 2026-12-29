# Diff preloader Samsung A146P (20261117) vs P661N (20250106) — lokalisasi CVE-2026-68669

Tanggal: 29 Des 2026. Murni offline, HP tidak disentuh.

## Vonis ringkas

**Lokasi bug CVE-2026-68669 TIDAK teridentifikasi, dan tidak menyempit secara berarti.**
Alasan utamanya bukan diff-nya berisik — justru sebaliknya: kedua preloader ternyata
sangat mirip (552 dari 656 fungsi P661N identik persis urutan mnemonic-nya dengan
padanan Samsung), dan **tidak ada satu pun fungsi permukaan host yang bertambah
bounds check** di build Samsung. Kesimpulan paling masuk akal: build Samsung
17 Nov 2026 ini **kemungkinan besar belum memuat patch ALPS11059162**, atau patch-nya
berada di kode yang tidak terpetakan sebagai fungsi oleh analisis ini (lihat cakupan).
Keyakinan: tinggi untuk "tidak ada bounds-check baru di fungsi yang terpetakan";
sedang untuk "patch belum masuk build Samsung" (inferensi, bukan bukti langsung).

## Bahan (terverifikasi ulang sebelum pakai)

| | Samsung SM-A146P | P661N |
|---|---|---|
| File | `paket-b-fw/preloader_a146p_ezk1.img` | `preloader_b_143_8ysh.img` |
| Ukuran | 4.194.304 byte | 4.194.304 byte |
| sha256 | `b53cfdc4f86a93642d89cfd86c20866fe65dd3b3be73f70b5f68e9604cf58031` | `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9` |
| Header | `COMBO_BOOT` | `UFS_BOOT` |
| Build string | `20261117-103315` @ file 0x52b02 | `20250106-150845` @ file 0x5532a |
| Payload (FILE_INFO len) | 0x6775c (423.772 B) | 0x6989c (432.284 B) |

Tidak ada string `ALPS11059162` di kedua binary (sudah diketahui untuk Samsung).

## Peta payload

Kedua file layout-nya sama: header boot 0x0–0xfff, GFH di 0x1000
(`FILE_INFO` 0x38 byte, lalu record type 1/7/2/8), kode mulai ±0x10f0,
runtime base 0x200000 (alamat fungsi cocok dengan ledger, mis. handler USB
endpoint P661N di 0x2446b8, ledger mencatat 0x2445c8 untuk fungsi IRQ/polling-nya).
Payload berisi kode Thumb-2 + string + data; string ≥8 char tersebar sampai
±0x6a3c4 (Samsung) / 0x6a1e0 (P661N) dari awal file.

## Metode

1. String: Samsung 5.062 unik, P661N 5.127 unik, **4.119 sama** — basis kode yang sama.
2. Rizin 0.9.1 dicoba dulu: mode ARM hanya menemukan 33 KB fungsi (salah mode),
   mode Thumb batas fungsinya berisik (fungsi raksasa 86 KB). Diganti Ghidra.
3. Ghidra 12.2 headless, `ARM:LE:32:Cortex`, BinaryLoader base 0x200000,
   auto-analysis penuh, skrip ekspor per fungsi: alamat, ukuran, jumlah `cmp`,
   urutan mnemonic, string yang direferensikan, lalu ekspor kedua berisi
   teks instruksi lengkap per fungsi.
   Hasil: **P661N 656 fungsi / 147.778 byte kode; Samsung 675 fungsi / 149.426 byte.**
4. Pencocokan fungsi tiga lapis:
   a. hash urutan mnemonic persis;
   b. untuk pasangan identik unik, diff operand ternormalisasi
      (alamat branch/literal 0x2xxxxx dimask, immediate dipertahankan);
   c. untuk yang tidak identik, kemiripan urutan mnemonic (SequenceMatcher)
      + string bersama (Jaccard).

## Hasil

### 1. Mayoritas kode identik
- **552/656 fungsi P661N (84%) identik persis urutan mnemonic-nya** dengan fungsi Samsung.
- Dari 464 pasangan identik yang unik, hanya **19 yang beda operand**, dan semuanya
  bukan bounds check host: offset struct UFS (+0x28), konstanta DRAM
  (`cmp r5,#0x16` vs `#0x18`; `cmp r3,#0x7` vs `#0x8`; `cmp r0,#0x6` vs `#0x7`),
  nomor baris assert, dan satu beda vendor di fungsi force-BROM (di bawah).
- 113 dari 148 pasangan ber-string kemiripan mnemonic >0,995.

### 2. Permukaan host: tidak ada perubahan bounds check
Fungsi permukaan host yang teridentifikasi lewat string, semuanya identik mnemonic:

| Fungsi | P661N | Samsung | Ukuran | cmp |
|---|---|---|---|---|
| USB endpoint/control handler (`[USB] CLASS/STANDARD REQUEST NOT SUPPORTED`) | 0x2446b8 | 0x242d54 | 1.392 | 32 = 32 |
| Force-BROM (`Force brom download recovery success`) | 0x23ce70 | 0x23c0b0 | 204 | 4 = 4 |
| USB speed (`[USBD] USB High/Full Speed`) | 0x2445c0 | 0x242c5c | 150 | 2 = 2 |
| usb receive timeout | 0x227f6c | 0x226bf8 | 92 | 3 = 3 |
| susbdl config check | 0x249710 | 0x247e58 | 68 | 2 = 2 |

Satu-satunya beda operand di permukaan host: fungsi force-BROM menulis
`movs r0,#0x1` (P661N) vs `movs r0,#0x11` (Samsung) di tiga tempat — beda
konfigurasi vendor (nilai mode/flag), bukan bounds check, dan arahnya tidak
relevan ke CWE-787.

Fungsi download/DA parser tidak terjangkar string `download.c`/`DA length`
(path source tidak direferensikan fungsi yang terpetakan), tetapi fungsi-fungsi
di rentang alamat yang sama ikut tercakup pencocokan mnemonic global di atas:
tidak ada fungsi tak-tercocok yang string-nya menunjuk protokol download/usbdl/DA.

### 3. Fungsi yang berubah: semua vendor/umur, bukan patch keamanan host
- 104 fungsi P661N tidak identik; padanan terbaiknya di Samsung mayoritas
  kemiripan >0,8 dan isinya UFS/RPMB, DRAM/DVFS, log eMMC/ATF/GZ, MMC/SD,
  GPT header check (0x224464 vs 0x2237fc, sim 0,774, cmp 6=6), mblock/reserved.
- Hanya 4 pasangan ber-string dengan jumlah `cmp` naik di Samsung, semuanya
  di luar permukaan host dan kenaikannya +1: log eMMC (0x2298d8→0x2286d8),
  `aee_enable` (0x23a6b8→0x239844), UFS power ctrl (0x2417e4→0x23f2c4),
  `[CC] check` (0x24be28→0x24a014). Tidak satu pun pola cmp+b.hi ke error
  return pada data dari host; ini drift kode 22 bulan.
- 53 fungsi Samsung tanpa padanan P661N (sim <0,6): UFS power mode, watchdog
  Samsung, RPMB, DRAM shu_data, debug probe, `COMBO_BOOT` handler — fitur vendor.

### 4. Cakupan dan batas
- Fungsi terpetakan ±148 KB dari payload ±424–432 KB; sisanya string, data,
  literal pool, sertifikat/GFH, dan kemungkinan fungsi yang tidak ditemukan
  auto-analysis. Patch yang mengubah fungsi yang tidak terpetakan tidak akan
  terlihat metode ini.
- Diff mnemonic+operand tidak melihat perubahan di tabel data/konstanta
  (mis. ukuran buffer di .data) dan tidak membuktikan ketiadaan patch.
- Beda vendor + umur 22 bulan ternyata **tidak** membuat diff berisik untuk
  kode inti MediaTek; kebisingan terkonsentrasi di UFS/RPMB/DRAM/log.

## Penilaian

- Terbukti: tidak ada bounds check baru pada fungsi permukaan host yang
  terpetakan; kode inti preloader kedua build praktis sama.
- Inferensi (keyakinan sedang): build Samsung 17 Nov 2026 belum membawa
  ALPS11059162. Konsisten dengan patch level Android 5 Nov 2026 dan bulletin
  7 Des 2026 — jendela notifikasi OEM dua bulan tidak menjamin patch preloader
  masuk build kuartalan Samsung ini.
- Konsekuensi: kandidat preloader pembanding berikutnya harus build yang
  **terbukti** sesudah patch — idealnya build OEM Des 2026/Jan 2027 atau
  binary yang string/tanggalnya melewati bulletin — bukan sekadar build terbaru.
  Sampai bahan itu ada, CVE-2026-68669 tetap kandidat tanpa lokasi, dan
  vonis ledger tidak berubah.
