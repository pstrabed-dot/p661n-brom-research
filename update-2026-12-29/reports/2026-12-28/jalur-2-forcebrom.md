# Jalur 2 — Force-BROM assert handler P661N (verifikasi ulang independen)

Tanggal: 28 Des 2026. Offline/read-only murni. Tidak ada HP disentuh, tidak ada
flash/tulis, tidak ada kontak ke siapa pun. Ini penilaian mekanisme + risiko,
**bukan** instruksi eksekusi.

Bahan yang dibedah sendiri run ini:
- `~/workspace/your_files/dump_preloader_ufs.bin`, 4.194.304 byte,
  SHA-256 `0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73`
  (dihitung ulang run ini, cocok), build string `20250106-150845` file 0x5532a.
- Disassembly Thumb-2 sendiri (Capstone 5.0.7, VA = file offset + 0x1FFF10),
  scan BL + ROPI menyeluruh file 0x1000–0x6a900.
- DTBO `rea-cases/mcupm-p661n/work/dtbo_a.dtb` SHA-256 `c9afc285…6636b`
  (dihitung ulang, cocok laporan lama) untuk identitas tombol.
- Sampel expdb sehat `user/files/expdb_14_2wgh.img` (41.943.040 byte) hanya
  untuk format log.
- Laporan lama 21 Des 2026 (RE preloader, identitas key1, gerbang) + repo
  `p661n-brom-research/` sebagai pembanding, bukan sumber vonis.

Kondisi acuan: UBL off, layar hitam, preloader PID 0x2000 hidup, fastboot
tidak masuk, DA stok lolos DAA+sync, target config 0x5.

---

## Vonis ringkas

| Gerbang | Vonis | Keyakinan |
|---|---|---|
| Key index 1 = Volume Down | Terbukti (DTBO board sendiri) | Tinggi |
| Pola timing 1500+1500 ms | Sampling state di 3 titik, bukan deteksi tepi | Tinggi (kode) |
| Assert mencapai handler force-brom | Jalur kode terbukti; pencapaian di unit matot **belum terukur** | Tinggi / tidak tahu |
| `bUsbHandshakeSuccess` = 0 | Enumerasi saja tidak menyentuhnya; setter bahkan tidak ditemukan di build ini | Tinggi |
| `is_BR_cmd_disabled()` | Lolos untuk image stok build ini; nilai runtime unit matot belum terukur langsung | Tinggi (inferensi kode+image) |
| Yang dinolkan | 0x800 byte offset 0, satu target "preloader" (slot aktif bila resolusi suffix; lihat nuansa) | Tinggi |
| Boot berikutnya: parkir BROM 0x0003 vs fallback slot sebelah | **Tidak diketahui** — tidak ada kode BROM di dump | Tidak tahu |
| DA/auth sesudah BROM | Belum terbukti untuk P661N; Kamakiri2 syaratnya sudah BROM | Tinggi bahwa belum terbukti |

Kesimpulan: mekanisme force-brom **nyata dan gerbang awalnya cenderung
lolos**, tetapi dua penentu nasib (fallback slot, DA/auth BROM) tetap
terbuka. Mengeksekusinya pada unit acuan hari ini = pertaruhan satu arah
yang menukar "preloader hidup + DA stok lolos + kandidat restore stok
terbuka" menjadi kemungkinan "BROM tanpa DA/auth terbukti". **Jangan
dieksekusi** sebelum salah satu penentu itu tertutup bukti.

---

## 1. Fungsi force-brom — VA 0x23cd80 (file 0x3ce70), disassembly sendiri

Urutan persis dari byte dump:

1. `0x23cd82–84`: `movs r0,#1; bl 0x229188` — `key_pressed(1)`. Bila 0 →
   return 0 (`0x23cd8a`).
2. `0x23cd8e–96`: baca byte ROPI → **0x10c034** (`bUsbHandshakeSuccess`),
   bila nonzero → return 0.
3. `0x23cd98–9e`: `bl 0x23c6c4` (`is_BR_cmd_disabled`), bila 0 → return 0.
4. Print `[%s] Start checking (1500 ms)` (string file 0x5b453, tag `LIB`
   file 0x5b472), `movw r0,#0x5dc` (=1500) → `bl 0x23e248` (delay,
   trampoline ke 0x23e22c, loop timer 0x23e1f8/0x23e0ec/0x23e1bc).
5. `0x23cdb6–c0`: `key_pressed(1)` lagi; bila **masih tertekan** → print
   `Key is detected`, return 0.
6. Print `Key is not detected, wait for 1500ms` (file 0x5b476), delay
   1500 lagi.
7. `0x23cdd4–dc`: `key_pressed(1)` ketiga; bila **tidak tertekan** →
   return 0. Bila tertekan → lanjut tulis.
8. `0x23cde8`: `bl 0x23cd2c` → buf = **0x10b034** (ROPI di 0x23cd2c).
   `memset(buf, r6, 0x800)` di 0x23cdf4 — r6 adalah hasil cek tombol
   kedua, yang pada titik ini **pasti 0**, jadi memset(buf,0,0x800).
9. `0x23cdf8–ce08`: `part_write("preloader", …)` VA 0x234a60; string
   `preloader` file 0x5b352; offset 64-bit r2:r3 = 0; stack = {buf, 0x800}.
10. Sukses bila return == 0x800 **atau** `sec_error_code()` (0x2263f8)
    == 0 (`0x23ce0c–16`) → print `Force brom download recovery success`
    (file 0x5b4e4), return 1. Selain itu print `Write image fail…`.

Scan BL menyeluruh run ini: **satu-satunya caller** 0x23cd80 adalah
0x235df4 di dalam fatal handler 0x235dd4. Tidak ada jalur boot normal,
combo tombol normal, atau flag persisten lain ke fungsi ini di dump.

### Timing: sampling, bukan deteksi tepi (penajaman dari laporan lama)

Kode hanya membaca state tombol di tiga titik: t≈0 (harus tertekan),
t≈1500 ms (harus lepas), t≈3000 ms (harus tertekan lagi). Konsekuensi:

- Melepas lalu menekan lagi di dalam jendela pertama **gagal** bila pada
  t=1500 tombol sedang tertekan; sebaliknya menekan sejak awal jendela
  kedua dan menahan sampai t=3000 **lolos**. Yang dinilai state di titik
  sampel, bukan gerakan.
- Manusia tidak perlu presisi tepi; cukup: tahan Vol Down sebelum assert,
  lepas segera sesudah assert terasa/terkira, tekan lagi sebelum 3 detik
  dari assert dan tahan. Kesulitan praktisnya bukan pola, melainkan
  **mengetahui kapan assert terjadi** tanpa log UART (lihat §3).
- Satu boot = satu kesempatan. Sesudah cek (sukses/gagal), handler hang
  (§3); percobaan berikutnya butuh reboot (long-press power/WDT/cabut
  daya), dan assert harus tercapai lagi.

### Identitas key 1

`key_pressed` VA 0x229188: key 8 = power via PMIC (0x237ad8); key lain =
bit active-low KP_STA basis 0x10010004. Caller key_pressed dari scan:
hanya 7 (3keys 0x235c12/26, power 0x235e02/0x236e46, force-brom ×3).
DTBO board sendiri: `kpd-hw-init-map` (string file DTBO 0xb2ae) memuat
cell BE `<115 114 …>` (ditemukan run ini di DTBO 0xa0c dan 0x6ed0) =
HW0→KEY_VOLUMEUP(115), HW1→KEY_VOLUMEDOWN(114); `kpd-hw-dl-key1`
(0xb319), `kpd-hw-factory-key` (0xb366) konsisten. **Key 1 = Volume
Down, keyakinan tinggi.** (Detail semantik array: laporan identitas
21 Des; run ini memverifikasi hash DTBO + keberadaan string/cell-nya,
bukan mengulang parse FDT penuh.)

## 2. `is_BR_cmd_disabled()` VA 0x23c6c4 — dari mana nilainya

Disassembly sendiri:

- `0x23c6c6–cc`: panggil pemeriksa tipe 0x249620(1); harus return 1.
- `0x23c6da–e8`: panggil pengambil field 0x249530(&out); harus return 0
  dan `out != 0`. Lolos → print `[SEC] BR cmd is disabled`, return 1.

Pemeriksa tipe 0x249620: field pertama struct via GOT **0x269c38**;
`0x11` → benar tanpa syarat; `0x22` → benar hanya bila bit efuse
(0x24da94, register 0x11c10060 bit 1) = 1; `0` → salah; lain → assert
line 0x4a di 0x24965c.

Pengambil field 0x249530: struct via GOT **0x269c30**; bila field
pertamanya nonzero, kembalikan field `+0x20`. Bila belum terinisialisasi,
parser MMM 0x249400 (input via GOT 0x269c34) memindai record image:
record tipe 8 (`ldrh [r4,#6]==8` di 0x2494de) dengan u32 `[r4,#0x2c]`
== `0xc975e033` (0x2494e4–ea) menyetel `[struct+0x20]=1` (0x2494f4).
Di dump ini record itu ada persis: file **0x10bc**, u16@+4=0x30 (len),
u16@+6=8 (tipe), field file **0x10e8 = 0xc975e033** (dibaca run ini).

Inisialisasi sec 0x23c704 (dipanggil main 0x22af74, sangat awal):

- **Koreksi kecil atas laporan lama:** 0x2066c4 bukan global, melainkan
  fungsi pencari node linked-list berdasarkan tipe (`bl 0x2066c4` dengan
  r0=1 di 0x23c724; jalan di list via `[r3,#0x1c]`, cocokkan `[r3]`).
- Cabang node ditemukan (r6≠0): struct default di stack field[0]=
  field[1]=`0x11` hardcoded (0x23c768–6c) → pemeriksa tipe lolos tanpa
  efuse.
- Cabang node tidak ditemukan: `is_BR_cmd_disabled()` dipanggil langsung
  (0x23c73a); bila 0 → assert line 0xc6 (0x23c74c). Unit stok yang boot
  melewati titik ini pada cabang tersebut pun harus sudah bernilai 1.

Fakta vs inferensi: kode + record MMM di image ini membuktikan gerbang
lolos **untuk image stok build ini**. Nilai runtime di unit matot
(build preloader persisnya, record MMM-nya) **belum terukur**. Target
config 0x5 dan expdb `sbc_en/img_auth_required` bukan nilai yang dibaca
fungsi ini — tidak membuktikan apa-apa soal gerbang ini.

Bisa diukur read-only? Tidak ada jalur baca runtime langsung yang
terbukti (peek memori DA belum terbukti ada/aman). Pengganti terkuat:
readback read-only preloader kedua slot unit matot lewat DA stok yang
sudah lolos, lalu cek hash/build + u32 file 0x10e8. Bila identik build
ini, gerbang tertutup secara inferensi kuat.

## 3. Assert apa saja yang sampai handler

Assert handler tunggal VA 0x23604c (print `<ASSERT> %s:line %d`,
panggil 0x236038, tail-call fatal handler 0x235dd4). Fatal handler:
print, `bl 0x23cd80` di 0x235df4 (hasil diabaikan), lalu tunggu power
lepas maks 3×5000 ms (0x235e00–16), hang loop 0x235e18. **Tidak ada
reset otomatis** sesudah force-brom sukses; BROM (bila terjadi) baru
muncul pada boot berikutnya.

Scan BL run ini: **47 caller** assert handler di image. Di fungsi load
partisi 0x234b54 ada lima, terverifikasi satu-satu:

| VA assert | Line | Pemicu |
|---|---|---|
| 0x234c32 | 234 (0xea) | verifikasi cert chain gagal (0x249e8c ≠ 0) |
| 0x234c54 | 240 (0xf0) | cek lanjutan 0x24ba28 ≠ 0 |
| 0x234d58 | 153 (0x99) | overlap wilayah image (cek rentang) |
| 0x234d88 | 159 (0x9f) | overlap wilayah image (cek rentang) |
| 0x234e28 | 284 (0x11c) | hash data gagal: 0x24a14c ≠ 0, print img-auth-fail |

Nuansa penting: assert cert (234/240) dan hash (284) **digerbangi flag
auth per-image** `[sp,#0x14]` — `cbz` di 0x234c0c dan 0x234e04 melewati
seluruh verifikasi+assert bila flag 0. Jadi assert hanya tercapai untuk
image yang ditandai wajib-auth. Assert lain di image (sec init 0xc6,
tipe sec-config 0x4a, dll) juga bermuara ke handler yang sama — force-
brom check dievaluasi pada assert **apa pun**, bukan khusus img-auth.

Urutan main: sec init (0x22af74) → … → `bldr_handshake` (dipanggil
0x22b216) → load/verifikasi image sesudahnya. Jadi assert img-auth
berada **sesudah** jendela handshake USB. Bila tool menyelesaikan
handshake + Send DA, sesi DA mengambil alih dan assert boot itu mungkin
tidak pernah terjadi. Bila tanpa tool, jendela enumerasi 8000 ms
(sb=0x1f40 di 0x227f20) + handshake 2500 ms (r5=0x9c4 di 0x227f24)
lewat dulu sebelum load image — assert, bila ada, kira-kira belasan
detik sesudah daya masuk (inferensi urutan, bukan pengukuran unit).

Belum terukur: apakah boot unit acuan benar-benar mencapai assert
(apa pun), atau berhenti di jalur non-assert (hang/retry/return error
tanpa assert — fungsi load juga punya jalur return −1 tanpa assert,
mis. 0x234e62). Gejala (preloader hidup, DA lolos, layar hitam)
konsisten dengan assert verifikasi, tetapi juga konsisten dengan
kegagalan non-assert sesudah handshake window. Tanpa expdb/UART unit
itu, ini **tidak tahu**.

## 4. Gerbang handshake USB: enumerasi ≠ handshake selesai

`bldr_handshake` VA 0x227ee4 (disassembly sendiri): enumerasi USB
(timeout 8000 ms), lalu dengarkan byte sync: `ldrb; cmp #0xa0` di
0x2280aa–ae; byte 0xa0 = awal handshake protokol, dilanjutkan handler
0x208930 (timeout 0x12c) dan callback usbdl via `blx [struct+8]` di
0x22810e. Power tertekan melewati enumerasi (0x227fc0–d8).

Flag 0x10c034: scan run ini (ROPI seluruh image, movw/movt 0xc034/
0x10c0, pointer absolut 0x0010c034 di file, `strb […,#0x34]`):
- Satu-satunya referensi ROPI ke 0x10c034 adalah **pembaca** di
  0x23cd8e. Tidak ada pointer absolutnya di image.
- `strb #0x34` hanya tiga: dua ke stack, satu pengisian struct USB
  descriptor (0x24052a) — bukan flag ini.
- Tidak ada referensi ROPI ke basis 0x10c000 yang bisa jadi struct
  induk flag.

Fakta: tidak ditemukan setter flag di build ini. Inferensi (keyakinan
tinggi, bukan mutlak — setter via aritmetika pointer yang lolos scan
tidak tereliminasi 100%): flag kemungkinan **selalu 0** pada build ini,
sehingga gerbang ini lolos bahkan sesudah handshake. Yang pasti dari
kode: **enumerasi saja** (kabel tercolok, PID 0x2000 muncul di PC,
tanpa tool mengirim 0xa0) tidak menyentuh flag. Skenario teraman tetap
tanpa tool yang menyelesaikan handshake sebelum assert — bukan karena
flag terbukti disetel, melainkan karena setter-nya tidak terbukti
tidak ada, dan karena sesi DA yang sukses menghilangkan assert-nya
sendiri.

## 5. Yang dinolkan persis, dan resolusi nama partisi

Tulis: `part_write` 0x234a60 → lookup nama 0x2347e8 (flag r2=0) →
`part_rw` 0x23493c (r0=1 tulis, offset 64-bit 0, buf, len 0x800;
cek batas ukuran partisi 0x23496a–84; tulis storage tipe-3 via
0x23dee0 di 0x2349c2).

Resolusi nama 0x2347e8 (disassembly sendiri, nuansa baru):

1. Bila nama persis `"preloader"` ada di tabel partisi runtime
   (0x2347c8 → 1 di 0x23480c), nama dipakai **apa adanya**, tanpa
   suffix.
2. Bila tidak, dicoba `"preloader_a"` (suffix `_a` file 0x4f852
   ditempel di 0x234826–46); bila `_a` pun tidak ada → error 0x200000.
3. Bila `_a` ada, suffix dipilih dari slot boot saat ini
   (0x207068 membaca metadata AB/misc, string `Current boot:
   Preloader_a/b` file 0x4f816/0x4f837): flag 0 → suffix **slot
   aktif** (`_a` di 0x234898 / `_b` di 0x2348a6), flag 1 → slot lain.
   Jalur force-brom memakai flag 0.

Jadi yang dinolkan: **0x800 byte pertama satu target** — entri
`"preloader"` persis bila ada (pemetaannya ke boot LU mana tidak
terbukti dari dump), atau `preloader_<slot aktif>` bila resolusi
suffix. Slot sebelah tidak disentuh oleh tulis ini. Laporan lama
"hanya slot aktif" benar pada cabang suffix; cabang nama-persis adalah
kemungkinan tambahan yang belum tereliminasi karena tabel partisi
runtime unit tidak ada di bahan.

Isi 0x800 byte pertama dump ini: magic `UFS_BOOT` (0x0), field header
kecil (0xc–0x224), sisanya padding 0xff (0x2b4–0x7ff seluruhnya 0xff).
GFH/MMM `FILE_INFO` di 0x1000 dan seluruh kode **tidak** ikut dinolkan;
0x800–0xfff (seluruhnya 0xff) juga utuh. Artinya kerusakan fisiknya
sempit: header boot saja. Bila suatu saat ada jalur tulis dari BROM,
yang perlu dipulihkan hanya 0x800 byte itu — tetapi jalur tulis itu
sendiri yang belum terbukti (§7).

Catatan kejujuran sukses: kondisi sukses `return==0x800 OR
sec_error_code()==0` bisa mencetak "success" walau tulis pendek/gagal
bila kode error kebetulan 0, dan handler mengabaikan return. Print
sukses (kalaupun terlihat via UART) bukan bukti mutlak header ternolkan;
bukti mutlaknya perilaku boot berikutnya / readback.

## 6. Boot berikutnya: parkir BROM 0x0003 atau fallback slot sebelah?

**Tidak diketahui.** Dump ini preloader; tidak ada kode BootROM di
bahan. Yang ada hanya:

- Fakta: desain fitur ini (nolkan header agar boot berikut masuk BROM)
  menyiratkan pada platform asal tidak ada fallback yang membatalkan
  efeknya. Itu inferensi desain, bukan bukti perilaku BROM MT6833
  dengan dua UFS boot LU.
- Fakta: preloader sendiri sadar slot (metadata AB di misc, string
  Current boot Preloader_a/b) — tetapi itu kode preloader yang sudah
  jalan, bukan pemilih boot LU di BROM.
- Tidak ditemukan di workspace/repo bukti publik P661N/MT6833 yang
  menutup ini (force-brom sukses → PID teramati).

Dua cabang hasil:
- **Fallback:** boot berikut memuat preloader slot sebelah utuh →
  kembali PID 0x2000, force-brom gagal total, tetapi header slot aktif
  tetap rusak dan metadata slot bisa tak konsisten. Kerusakan terbatas,
  kandidat restore stok masih hidup.
- **Parkir BROM:** PID 0x0003, preloader utuh di slot sebelah tidak
  terjangkau tanpa DA/auth BROM atau ubah boot LU. Kandidat restore
  stok lewat DA preloader **tertutup**.

Tidak ada uji read-only pada unit matot yang bisa membedakan cabang ini;
yang bisa menutupnya hanya bukti donor identik yang dikorbankan, atau
dokumentasi/log BROM MT6833 yang spesifik. Keduanya belum ada.

## 7. DA/auth sesudah BROM

- Kamakiri2 nyata dan publik, payload MT6833 ada, dan menurut dokumen
  repo ia menonaktifkan SBC/DAA/SLA di BROM sehingga DA tak bertanda
  tangan bisa dimuat — **syaratnya sudah parkir BROM 0x0003 murni**
  (plus jalur USB control-transfer/WinUSB, beda driver COM preloader).
- Untuk P661N/Transsion config 0x5 (SBC+DAA aktif, SLA inactive):
  **belum ada bukti publik** Kamakiri2 tembus sampai DA yang bisa
  menulis di model ini. DA stok yang dibedah hanya MT6833_2 tanpa auth;
  DA lama kena DA ARB; kunci privat Itel tidak publik; tulis DA2 butuh
  jawaban SLA server Transsion (bedah DA 24 Des).
- Jalan pulang menulis ulang header 0x800 dari BROM tanpa auth:
  **tidak terbukti ada** untuk P661N. Secara teori rantai Kamakiri2 +
  DA generik menuliskannya sebagai operasi DA biasa (contoh chipset
  MTK lain), tetapi rantai itu putus persis di gerbang yang belum
  terbukti di model ini.

## 8. Yang masih belum terukur + uji read-only termurah

| # | Unknown | Uji read-only termurah | Menutup apa |
|---|---|---|---|
| 1 | Boot unit mencapai assert? Assert mana? | Readback **expdb** unit lewat DA stok yang sudah lolos (read-only), cari log preloader terakhir: sampel sehat membuktikan expdb memuat log `[PART]…img auth ok/fail`, `sbc_en`, `img_auth_required`. Cari `<ASSERT>`/line/img-auth-fail | Gerbang assert (§3) |
| 2 | Build/record MMM preloader unit = build ini? | Readback preloader_a + preloader_b read-only, hash + u32 file 0x10e8 + build string | `is_BR_cmd_disabled` (§2) |
| 3 | Slot aktif + metadata AB unit | Readback misc (metadata AB) read-only | Target suffix (§5), konteks fallback |
| 4 | Tabel partisi runtime: ada entri persis `preloader` atau hanya `_a/_b`? | Readback GPT + info boot LU read-only lewat DA yang sama; bandingkan nama | Cabang resolusi nama (§5) |
| 5 | Timing assert relatif enumerasi | **Watcher PID pasif tanpa handshake**: catat timestamp muncul/hilang PID 0x2000 saat daya masuk, tanpa tool mengirim 0xa0. Enumerasi saja terbukti tidak menyentuh flag (§4). Dwell 0x2000 ≈ jendela handshake; sesudahnya assert/hang tidak memunculkan PID baru | Perkiraan kapan pola tombol harus dimulai; juga membuktikan tidak ada PID 0x0003 spontan |
| 6 | Setter flag handshake benar-benar tidak ada? | Offline: emulasi/scan lanjutan jalur 0x208930 + callback usbdl mencari store ke 0x10c034 via pointer turunan. Tanpa HP | §4 jadi mutlak atau gugur |
| 7 | Fallback slot BROM MT6833 | **Tidak ada uji read-only di unit matot.** Termurah: cari log/dokumentasi BROM MT6833 spesifik; penutup mutlak hanya donor identik dikorbankan | §6 — penentu terbesar |
| 8 | Kamakiri2+DA tulis di P661N config 0x5 | Tidak bisa di unit matot tanpa BROM dulu. Termurah: log publik model/chipset+config sama; penutup mutlak donor BROM | §7 |

Peringatan uji: pola tombol force-brom itu sendiri **bukan uji aman** —
bila semua gerbang lolos, ia langsung menolkan header. Tidak ada mode
latihan pada unit target. Pada unit sehat assert tidak terjadi, jadi
pola tidak bisa dilatih/dibuktikan di sana juga.

## 9. Nilai risiko destruktif

- **Sifat:** satu arah dari sisi preloader. Sesudah header slot aktif
  ternolkan, tidak ada PID 0x2000 dari slot itu; pemulihan butuh jalur
  tulis BROM yang belum terbukti, auth berbayar terbukti untuk model
  ini, atau service center. (Jalur hardware dikecualikan sesuai batasan.)
- **Probabilitas gerbang awal lolos:** tinggi di atas kertas (tombol
  terbukti, is_BR cenderung lolos, flag handshake cenderung 0), dengan
  satu unknown besar di tengah: assert tercapai atau tidak. Bila assert
  tidak tercapai, pola tombol tidak melakukan apa-apa — risiko nol,
  hasil nol.
- **Probabilitas hasil akhir baik:** tidak bisa diberi angka jujur;
  bergantung dua unknown biner (fallback vs parkir; DA/auth BROM).
  Cabang terburuk realistis lebih buruk dari kondisi sekarang: mentok
  BROM tanpa DA, kandidat restore stok tertutup, preloader utuh
  terkunci di slot sebelah.
- **Perbandingan:** kondisi sekarang masih punya aset nyata —
  preloader hidup, DA stok lolos DAA+sync, UFS terbaca, kandidat
  restore set stok koheren belum tertutup. Force-brom membakar aset itu
  untuk membeli PID 0x0003 yang nilai tukarnya belum terbukti.
- **Urutan waras:** tutup dulu unknown read-only #1–#5 (expdb, readback
  preloader/misc/GPT, watcher pasif) dan kandidat restore stok; force-
  brom hanya layak dipertimbangkan sesudah DA/auth BROM atau fallback
  slot terbukti, atau keputusan sadar mengorbankan unit demi bukti PID.

## Temuan baru vs laporan lama 21 Des

Baru/penajaman run ini:
1. Timing = sampling state 3 titik (t0/t+1500/t+3000), bukan deteksi
   tepi; strategi tahan-lepas-tahan dinilai dari state di titik sampel.
2. Koreksi: 0x2066c4 adalah fungsi pencari node tipe, bukan global.
3. Resolusi nama partisi punya cabang nama-persis `"preloader"` sebelum
   suffix slot aktif; pemetaan cabang itu belum tereliminasi.
4. Isi persis 0x800 byte yang dinolkan terpetakan (UFS_BOOT header +
   padding 0xff; GFH/kode di 0x1000+ utuh) → kerusakan sempit, tetapi
   tetap tanpa jalur pulang terbukti.
5. Kondisi sukses bisa false-positive (`OR sec_error_code()==0`) dan
   return diabaikan handler.
6. Assert cert/hash digerbangi flag auth per-image; assert apa pun
   (47 caller) mengevaluasi force-brom, bukan hanya img-auth.
7. Handshake dibedah sampai byte sync 0xa0 (0x2280aa) + timeout
   8000/2500 ms; scan setter flag diperluas (ROPI/movw/pointer
   absolut/strb) — tetap tidak ditemukan.
8. expdb sampel sehat membuktikan format log yang bisa dicari pada
   readback expdb unit matot (uji #1).

Sama dengan lama (terverifikasi ulang, bukan disalin): key1=Vol Down,
pola 1500+1500, satu-satunya caller dari assert handler, is_BR lolos
untuk image stok, tulis 0x800 slot aktif (cabang suffix), fallback slot
dan DA/auth BROM belum tertutup, jangan eksekusi sebelum penentu
tertutup.

## Batas keyakinan

- Struktur kode dump ini: tinggi (disassembly + scan sendiri).
- Perilaku unit matot spesifik: rendah/tidak tahu sampai expdb +
  readback unit dibaca.
- Perilaku BROM MT6833: tidak tahu; tidak ada kode BROM di bahan.
- Nama fungsi MTK (force-brom recovery, is_BR_cmd_disabled,
  bUsbHandshakeSuccess) inferensi dari source publik lama yang
  strukturnya identik; logika di atas tidak bergantung pada nama.
