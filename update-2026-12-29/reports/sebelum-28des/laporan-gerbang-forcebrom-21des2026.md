# Gerbang force-brom recovery P661N (selain identitas tombol)

Tanggal: 21 Des 2026. Offline murni, tidak ada HP disentuh, bukan instruksi eksekusi.
Bahan: dump `preloader_a_1_trrv.img` (VA = file offset + 0x1FFF10, build 20250106-150845),
`preloader_b_143_8ysh.img`, `expdb_14_2wgh.img`, laporan RE + identitas key1 21 Des 2026,
source MTK publik lama (sec_util.c MT6592, diakses 21 Des 2026).

Identitas tombol sudah tertutup di laporan terpisah: key 1 = **Volume Down**.
Laporan ini menilai lima gerbang lainnya.

## Vonis ringkas per gerbang

| Gerbang | Vonis |
|---|---|
| 1. `is_BR_cmd_disabled()` | **Lolos, keyakinan tinggi** (bukti kode + image stok; nilai persis unit Dani belum terukur langsung) |
| 2. Assert path img-auth-fail | **Lolos terbukti di kode**; apakah boot Dani benar-benar sampai assert itu **belum diketahui** |
| 3. `bUsbHandshakeSuccess` = 0 | **Lolos bila tanpa tool/handshake sukses**; setter tidak ditemukan di dump, enumerasi saja hampir pasti tidak mengubahnya |
| 4. Partisi "preloader" yang dihapus | Hanya **slot aktif** yang dihapus; slot lain utuh. Fallback BROM antar-slot **belum diketahui** — ini risiko terbesar yang belum tertutup |
| 5. Sesudah BROM 0x0003 | **Gerbang DA/auth tetap tertutup** untuk jalur gratis; jalan pulang tanpa auth **tidak terbukti ada** |

Kesimpulan risiko: gerbang 1–3 cenderung lolos, tetapi gerbang 4–5 membuat force-brom
tetap pertaruhan satu arah: menukar "preloader 0x2000 hidup + DA stok lolos" menjadi
"BROM 0x0003 tanpa DA/auth terbukti". Jangan dieksekusi sebelum ada bukti DA/auth BROM
atau bukti fallback slot.

---

## 1. `is_BR_cmd_disabled()` VA 0x23c6c4

Struktur fungsi (disassembly dump):

- Panggil pemeriksa tipe VA 0x249620(1). Hasil harus 1, kalau tidak return 0.
- Panggil pengambil field VA 0x249530(&out). Return harus 0 dan `out != 0`.
- Bila lolos: print `[SEC] BR cmd is disabled`, return 1.

### Pemeriksa tipe 0x249620

Membaca field pertama struct sec-config (via GOT 0x269c38):

- `0x11` → benar (return 1), tanpa syarat efuse.
- `0x22` → benar hanya bila bit efuse dari VA 0x24da94 = 1.
  Fungsi itu membaca register `0x11c10060`, mengambil bit 1 (`ubfx #1,#1`).
- `0` → salah.
- Nilai lain → assert handler VA 0x23604c, line 0x4a (74).

### Pengambil field 0x249530

- Struct kedua via GOT 0x269c30. Bila field pertamanya nonzero, langsung
  mengembalikan field offset `+0x20`.
- Bila belum terinisialisasi, parser VA 0x249400 memindai record MMM di image
  preloader: record tipe 8 dengan field u32 di `+0x2c == 0xc975e033`
  menyetel field struct `+0x20 = 1`.
- Di dump preloader A **dan** B pengguna: rantai MMM di file 0x1000,
  record tipe 8 di file 0x10bc, field di file 0x10e8 = `0xc975e033` persis.
  Jadi field `+0x20` ter-set 1 dari image preloader itu sendiri.

### Dari mana nilai 0x11

Inisialisasi sec VA 0x23c704 (dipanggil main VA 0x22af74, sangat awal):

- Cabang A (VA 0x2066c4 nonzero): struct default dibangun di stack dengan
  field[0] = field[1] = `0x11` hardcoded (VA 0x23c768–0x23c76c), lalu disalin
  ke struct sec-config oleh VA 0x2497b4/0x249758. Tipe 0x11 → pemeriksa
  tipe lolos tanpa efuse.
- Cabang B (VA 0x2066c4 = 0): `is_BR_cmd_disabled()` dipanggil langsung di
  VA 0x23c73a; bila hasilnya 0 → assert line 0xc6 (198) di VA 0x23c74c.
  Artinya unit stok yang boot normal pada cabang ini pun harus sudah
  `is_BR_cmd_disabled() == 1`, kalau tidak boot berhenti di sini.

Dua cabang sama-sama bermuara: pada image stok yang boot, gerbang ini benar.
Ini bukti tidak langsung yang kuat, bukan pengukuran di unit Dani.

### Hubungan dengan data Dani yang sudah ada

Target config BROM `0x5` (SBC+DAA aktif, SLA inactive) dan expdb
`sbc_en=1`, `img_auth_required=1` **bukan** nilai yang dibaca fungsi ini.
Tidak ada bukti kode yang menyamakan target config dengan field sec-config
0x11/0x22 atau field `+0x20`. Jadi data itu tidak membuktikan gerbang ini
lolos di unit Dani; yang membuktikan cenderung lolos adalah kode inisialisasi
+ record MMM di image stok.

Yang belum diketahui: versi/build preloader persis di unit Dani dan apakah
record MMM tipe 8-nya sama. Readback preloader Dani (read-only lewat DA yang
sudah lolos) akan menutup ini tanpa risiko tulis.

**Vonis gerbang 1: lolos, keyakinan tinggi; belum terukur langsung di unit Dani.**

---

## 2. Assert path

- Assert handler tunggal VA 0x23604c: print file/line, panggil VA 0x236038,
  lalu tail-call VA 0x235dd4.
- VA 0x235dd4 adalah satu-satunya pemanggil force-brom check VA 0x23cd80
  (BL di 0x235df4, scan BL seluruh image: hanya satu caller). Sesudah check,
  handler menunggu power key lalu hang loop.
- Scan BL: 47 caller assert handler di image, termasuk jalur partisi.

Jalur verifikasi image (fungsi load partition VA 0x234b54):

- Cert chain gagal → assert `partition.c` line 234 (0xea) di VA 0x234c32.
- Pemeriksaan lanjutan gagal → assert line 240 (0xf0) di VA 0x234c54.
- Hash data gagal (VA 0x24a14c) → print `img auth fail` lalu assert
  `partition.c` line **284** (0x11c) di VA 0x234e28.
- Ketiganya memanggil handler yang sama VA 0x23604c → force-brom check.

Jadi kegagalan verifikasi image **terbukti di kode** melewati handler yang
memanggil force-brom check. Bukan handler lain.

Yang belum diketahui: apakah boot unit Dani benar-benar mencapai assert
verifikasi itu. Gejala Dani (layar hitam, preloader 0x2000 hidup, DA lolos)
konsisten dengan kegagalan sesudah preloader jalan, tetapi tanpa log UART/
expdb unit Dani tidak bisa dipastikan assert mana yang tercapai, atau apakah
boot berhenti di jalur non-assert (mis. hang/retry tanpa assert). Bila boot
Dani tidak pernah assert, pola tombol tidak akan pernah diperiksa.

Urutan main juga penting: sec init (0x22af74) → `bldr_handshake` VA 0x227ee4
(dipanggil 0x22b216) → load/verifikasi image sesudahnya. Jadi assert
img-auth terjadi **sesudah** jendela handshake USB. Konsekuensinya di gerbang 3.

**Vonis gerbang 2: jalur kode lolos terbukti; pencapaian assert di unit Dani belum diketahui.**

---

## 3. `bUsbHandshakeSuccess` byte 0x10c034

- Di dump, byte ini hanya dibaca satu kali: force-brom check VA 0x23cd8e
  (ROPI literal 0xffecf2a0 + PC = 0x10c034). Scan ROPI seluruh image untuk
  target 0x10c000–0x10c0ff hanya menemukan pembaca itu. Scan `movw/movt`
  0xc034/0x10c0 dan `strb [reg,#0x34]` tidak menemukan setter yang masuk akal
  (satu-satunya `strb.w sb,[r4,#0x34]` di 0x24052a adalah pengisian struct
  USB descriptor, bukan flag ini).
- Source MTK publik lama (sec_util.c MT6592): flag yang sama disetel lewat
  `sec_set_usb_handshake_status(BOOL)`. Di dump P661N fungsi setter terpisah
  tidak ditemukan; kemungkinan ter-inline di jalur handshake DA atau memang
  tidak pernah disetel pada build ini. Dua-duanya tidak bisa dibedakan dari
  dump saja.
- Bahasa polosnya: syaratnya adalah **belum ada handshake protokol preloader
  yang sukses** sebelum assert. Enumerasi USB biasa (kabel tercolok, port
  COM muncul di PC) bukan handshake protokol; tidak ada bukti enumerasi saja
  mengubah byte ini. Yang berisiko mengubahnya adalah tool yang menyelesaikan
  handshake PID 0x2000 (dan apalagi Send DA) sebelum assert terjadi.
- Karena assert img-auth berada sesudah jendela `bldr_handshake`, skenario
  tanpa kabel/tool sama sekali membuat flag tetap 0 dengan keyakinan tinggi.
  Skenario kabel tercolok tanpa tool: hampir pasti tetap 0. Skenario tool
  tersambung dan handshake sukses: tidak diketahui, jangan diandalkan.

**Vonis gerbang 3: lolos bila tanpa handshake sukses; setter persis belum ditemukan.**

---

## 4. Partisi "preloader" yang dihapus 0x800 byte

Force-brom check menulis 0x800 byte nol ke partisi bernama `"preloader"`
offset 0 lewat VA 0x234a60 → lookup VA 0x2347e8 → tulis VA 0x23493c.

Lookup nama (VA 0x2347e8) menambahkan suffix slot:

- String `"_a"` VA 0x24f762 dan `"_b"` VA 0x24f741; string log
  `Current boot: Preloader_a/b` VA 0x24f723/0x24f744.
- Suffix aktif dibaca dari metadata AB (VA 0x207068, membaca misc).
- Dengan flag yang dipakai jalur tulis ini (r6=0), suffix yang ditempel adalah
  suffix **slot aktif saat ini**. Jadi yang dihapus header-nya adalah
  `preloader_<slot aktif>` saja; slot satunya tidak disentuh.

Pemetaan fisik: preloader A/B P661N berada di UFS boot LU terpisah
(dump A dan B masing-masing 4.194.304 byte, header `UFS_BOOT`, kode identik,
beda hanya 247 byte blok ekor). Tidak ada scatter/GPT P661N di workspace yang
memetakan nama partisi ini lebih jauh dari itu; pemetaan boot LU persis
(LU0/LU1) adalah inferensi dari konvensi MTK UFS, bukan bukti file lokal.

Pertanyaan penentu yang **belum tertutup**: bila header preloader slot aktif
rusak, apakah BROM MT6833 mencoba boot LU slot lain, atau langsung parkir
PID 0x0003?

- Bila BROM fallback: boot berikutnya memuat preloader slot sebelah yang utuh,
  unit kembali ke preloader 0x2000, force-brom gagal total tetapi tidak
  merusak apa pun secara permanen (header slot aktif tetap rusak sampai ditulis
  ulang, dan slot aktif metadata bisa jadi tidak konsisten).
- Bila BROM tidak fallback: boot berikutnya parkir BROM 0x0003 persis seperti
  desain fitur ini, dan satu-satunya preloader yang masih utuh di slot sebelah
  tidak terjangkau tanpa DA/auth atau perubahan boot LU.
- Desain fitur MTK ini sendiri (menghapus header agar masuk BROM) menyiratkan
  pada platform asal tidak ada fallback yang membatalkan efeknya; tetapi itu
  inferensi desain, bukan bukti perilaku BROM MT6833 dengan dua boot LU.
  Tidak ditemukan bukti publik P661N/MT6833 yang menutup ini.

**Vonis gerbang 4: penghapusan hanya slot aktif terbukti di kode; fallback BROM antar-slot belum diketahui. Ini ketidakpastian terbesar.**

---

## 5. Sesudah BROM 0x0003

Penilaian risiko, bukan rencana eksekusi:

- Kamakiri2 butuh BROM murni PID 0x0003 dan jalur USB yang sanggup control
  transfer. MT6833 punya payload kamakiri publik (mtkclient
  `mt6833_payload.bin`), dan ada log publik MT6833 BROM + kamakiri2 jalan.
  Tetapi log itu bukan P661N/Transsion dengan target config 0x5; di P661N
  belum ada bukti publik kamakiri2 menembus sampai DA yang bisa menulis.
- Gerbang sesudah BROM yang tetap berdiri: SBC aktif, DAA aktif (DA harus
  bertanda tangan vendor yang benar), DA ARB menghalangi DA lama, kunci
  privat Itel P661N tidak beredar publik, DA stok yang dibedah hanya
  `MT6833_2.bin` tanpa auth. SLA inactive adalah satu-satunya kabar baik dan
  itu sudah berlaku sekarang di preloader.
- Jalan pulang menulis ulang header preloader dari BROM tanpa auth:
  **tidak terbukti ada** untuk P661N. Secara teori, bila kamakiri2 + DA
  generic benar-benar jalan, menulis boot LU adalah operasi DA biasa
  (contoh publik di chipset MTK lain menulis boot1/boot2 lewat mtkclient).
  Tetapi rantai itu di P661N putus di gerbang DA/auth yang sama yang selama
  ini menghalangi. Tanpa rantai itu, pemulihan tersisa auth berbayar yang
  terbukti untuk model ini, service center, atau jalur hardware yang sudah
  ditolak untuk kasus Dani.
- Perbandingan dengan kondisi sekarang: hari ini unit Dani masih punya
  preloader 0x2000 hidup, DA stok lolos, UFS terbaca, dan kandidat restore
  set stok koheren (±65–70%, belum terbukti) masih terbuka. Force-brom yang
  berhasil masuk 0x0003 tetapi gagal di DA/auth menutup kandidat itu dan
  menyisakan unit yang lebih sulit dari sekarang.

**Vonis gerbang 5: gerbang DA/auth sesudah BROM gagal terbukti untuk jalur gratis yang diketahui; jalan pulang tanpa auth belum diketahui/tidak terbukti.**

---

## Ringkasan risiko untuk HP Dani

- Gerbang tombol (Vol Down), `is_BR_cmd_disabled`, assert path, dan flag
  handshake semuanya cenderung lolos di atas kertas. Itu membuat force-brom
  **mungkin secara mekanisme**, bukan aman.
- Dua hal yang menentukan nasib unit justru belum tertutup: (a) apakah BROM
  fallback ke slot preloader sebelah, (b) apakah ada DA/auth yang jalan
  sesudah 0x0003. Hasil terburuk realistis: unit pindah dari "mentok
  preloader, DA lolos, kandidat restore terbuka" menjadi "mentok BROM,
  tanpa DA/auth, kandidat restore tertutup".
- Urutan yang masuk akal tetap: tutup dulu kandidat restore set stok lewat
  DA yang sudah lolos (diawali read-only), dan/atau buktikan DA/auth BROM di
  unit donor identik. Force-brom hanya layak dipertimbangkan sesudah salah
  satu dari itu berubah, bukan sebelumnya.
- Readback read-only yang menutup celah tanpa risiko: preloader kedua slot
  unit Dani (record MMM tipe 8 + build), expdb unit Dani (assert/img-auth
  terakhir), dan metadata slot aktif. Itu menutup gerbang 1 dan 2 secara
  langsung di unitnya.

Sumber publik diakses 21 Des 2026:
- https://git.kaerulabs.com/mediatek-stuff/proprietary_bootable_bootloader_preloader_mt6592/raw/branch/master/src/security/sec_util.c
- https://github.com/bkerler/mtkclient/blob/HEAD/README-USAGE.md
