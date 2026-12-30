# Brutal29-B — Samsung A146P dispatcher terpangkas: diff keamanan vs P661N

Offline murni, read-only, audit saja. Tanpa payload/PoC/urutan exploit.
HP tidak disentuh. Basis: `brutal28-preloader-build.md` §3,
`brutal21-preloader-dispatcher.md` (semantik 24 cmd P661N),
`diff-preloader-samsung-p661n.md` (diff fungsi/TXWIN/force-BROM),
`paket-b-bahan-diff-preloader.md` (asal build). Sesi ini verifikasi
ulang sendiri dari binary: hash, scan cluster `cmp` cmd, disassembly
dispatcher kedua build, hitung literal, dan jalur GET_DESCRIPTOR
string — bukan sekadar mengutip brutal28.

Bahan terverifikasi ulang sesi ini:

| | P661N (acuan) | Samsung SM-A146P EZK1 |
|---|---|---|
| File | `lokal/preloader_b_143_8ysh.img` | `paket-b-fw/preloader_a146p_ezk1.img` |
| Ukuran | 4.194.304 B | 4.194.304 B |
| sha256 | `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9` | `b53cfdc4f86a93642d89cfd86c20866fe65dd3b3be73f70b5f68e9604cf58031` |
| Build string | `20250106-150845` @ file `0x5532a` | `20261117-103315` @ file `0x52b02` |
| Header | `UFS_BOOT` | `COMBO_BOOT` |
| Payload FILE_INFO | `0x6989c` (432.284 B) | `0x6775c` (423.772 B) |
| Dispatcher | file `0x8a20–0x90e4`, 1.732 B | file `0x82c8–0x8688`, 960 B |

VA di laporan ini = file + `0x1FFF10`, Thumb-2, sama seperti
brutal21/28. (`diff-preloader-samsung-p661n` memakai basis
`0x200000`; alamatnya geser `0xF0` dari VA di sini.)

## Vonis

1. **Pemangkasan terkonfirmasi independen dan keras: 24 cmd →
   8 cmd.** Cluster `cmp` cmd terbesar di seluruh payload A146P
   hanya 9 entri di file `0x83a4` (`FE D8 D5 D7 80 FC E7 FD FE`,
   FE dobel untuk echo-check) = 8 cmd unik
   `80/D5/D7/D8/E7/FC/FD/FE`. Tidak ada cluster kedua, tidak ada
   dispatch `tbh` di dispatcher (`tbh` A146P hanya file
   `0x34892/0x42e62/0x42ed6`, area USB/sec — sama hitungannya
   dengan P661N `0x354fe/0x447c6/0x4483a`), tidak ada
   subs-range cmd. Bentuk dispatch berubah dari rantai cmp linear
   P661N menjadi pohon `cmp`+`bhi` kecil (`0x2082cc` D8, `bhi`
   ke cabang FC/E7/FD/FE) — semua cabang terhitung, cmd tak
   dikenal kembali ke loop baca tanpa mengonsumsi argumen,
   persis perilaku desync P661N.
2. **Yang hilang adalah seluruh permukaan tulis/baca pra-auth
   selain gerbang DA.** 16 cmd hilang: baca/tulis memori
   whitelist `A1/A2/D0/D1/D2/D3/D4`, PMIC `C6/C7`, storage
   `95`, info `E1/F0/FB`, nop/echo `C4/C5/DB`. Sisa permukaan
   dispatcher A146P = terminal `80`, gerbang DA `D7→D5`, dan
   info `D8/E7/FC/FD/FE`. Ini penyempitan attack surface
   dispatcher yang nyata, bukan kosmetik.
3. **Yang TIDAK berubah justru yang paling menentukan:**
   gerbang `D7→D5` (limit, status, flag, assert), jalur
   RX/EP0 TXWIN, dan cacat indeks string GET_DESCRIPTOR
   brutal21 §4.1 — ketiganya terverifikasi sesi ini masih
   sekelas/identik bentuk di A146P (§3–§4). Jadi pemangkasan
   ini **bukan** bukti patch CVE-2026-68669/ALPS11059162 dan
   tidak menutup lead TXWIN; ia menutup permukaan cmd, bukan
   permukaan USB.
4. **Motif tidak terbukti.** Samsung lama lokal (A146U 2023,
   A226B/E426B, A145R) masih 23 cmd (brutal28 §3: set acuan
   minus `95`, `FC` eksplisit), jadi pemangkasan bukan sifat
   bawaan Samsung/MT6833; ia muncul di build A146P 2026 ini.
   Apakah sebabnya hardening sengaja, konfigurasi build
   (`user_low_ship_MULTI_CERT`), atau alur servis Samsung yang
   tidak butuh cmd itu — tidak bisa dibedakan dari satu build.
   Untuk P661N tidak transferable: tidak ada build Transsion
   MT6833 pasca-20250106 lokal (brutal28 §1/§6).

## 1. Bukti pemangkasan (sesi ini)

- Scan Capstone `skipdata` payload `0x1000–0x70000`, kumpul
  `cmp` immediate `0x80–0xFE`, cluster jarak ≤`0x60`:
  P661N cluster terbesar file `0x8b02` n=24
  (`FE D3 C5 A1 80 95 A2 C4 D0 C6 C7 D1 D2 E1 D7 D4 D5 D8 DB
  FB E7 F0 FD FE`; `FC` via `blo`, brutal21) vs A146P file
  `0x83a4` n=9 di atas. Cluster terbesar berikutnya di A146P
  n=8 di file `0x31ad0` dengan nilai acak non-cmd — bukan
  dispatcher kedua.
- Disassembly dispatcher utuh A146P file `0x82c8–0x8688`
  (entry VA `0x2081d8`, loop cmd `0x20829e`, echo kecuali FE
  `0x2082b4`, handler `80` `0x2082e2`, `FC/FD` `0x20832c/
  0x208340`, `D7` `0x20834c`, `D5` `0x20849e`, `D8`
  `0x208522`, `E7` `0x208548`, return −1 `0x208582`):
  374 instruksi vs 664 di P661N; ukuran 960 B vs 1.732 B
  (−45%). Payload total juga lebih kecil 8.512 B walau build
  22 bulan lebih baru.
- Nomor baris assert di sumber yang sama ikut menyusut,
  konsisten file dispatcher yang memang dipangkas, bukan
  cmd disembunyikan: assert len D7 P661N `0x22a` (554) vs
  A146P `0x116` (278); assert gagal D7 `0x257` (599) vs
  `0x143` (323); assert D5 `0x274` (628) vs `0x160` (352).
- Handler hilang bukan cuma tak terjangkau dari cmp:
  literal validator SRAM `0x11F10000` P661N 1× (file
  `0x688f0`, tabel whitelist brutal21 §2) vs A146P **0×**;
  magic oracle `F0` `0x08825252` 1× (file `0x8ecc`) vs
  **0×**; string `proinfo` (cmd `95`) ada vs **tidak ada**.
  Sebaliknya kode PMIC/WDT secara umum tetap ada di binary
  (string `pmic`/`efuse` tetap, literal `0x10007000` 8× vs
  7×, `0x1001A080` 3× vs 1×) — yang dicabut adalah
  keterjangkauan dari dispatcher, bukan seluruh subsistem.
  Klaim presisi: permukaan host dicabut; kode pendukung
  sebagian ikut hilang (tabel validator/magic/proinfo),
  sebagian tetap untuk pemakai internal.

## 2. Diff keamanan per permukaan

Semantik cmd P661N dari brutal21 §2; status A146P dari §1.

| Permukaan | P661N 20250106 | A146P 20261117 | Nilai keamanan |
|---|---|---|---|
| Tulis memori host | `A1/D2/D3` 16-bit + `D4` 32-bit, whitelist {WDT `0x10007000`, `0x1001A080`} | **hilang** | Cabut tulis WDT (kick/konfigurasi timer) pra-auth |
| Baca memori host | `A2/D0` 16-bit + `D1` 32-bit, whitelist + SRAM `0x11F10000` | **hilang** | Cabut baca SRAM/WDT pra-auth |
| PMIC | `C6` baca + `C7` tulis reg bebas, tanpa whitelist | **hilang** | **Terbesar**: cabut manipulasi daya/reset pra-auth |
| Storage | `95` tulis flag `dram` proinfo + reset (isi tetap) | **hilang** (sudah hilang di Samsung lama) | Beda vendor lama, bukan pemangkasan 2026 |
| Info identitas | `E1` chip-id 16 B, `E7` soc-id 32 B, `D8` efuse, `FB`, `F0` oracle magic, `FC/FD` halfword `0x8000000..` | tinggal `E7/D8/FC/FD/FE` | Info-leak menyempit, tapi soc-id + efuse + MMIO halfword tetap bocor pra-auth |
| Nop/echo | `C4/C5/DB` | hilang | Nol nilai keamanan, murni permukaan |
| Terminal | `80` send16 0 + delay 100 + loop kick/cek power | sama (`0x2082e2`: send16 0, delay `0x64`, loop `0x208514`) | Tidak berubah |
| Gerbang DA | `D7` verify → flag → `D5` jump | sama persis bentuknya (§3) | Tidak berubah |
| Sync/framing | sync `a0 0a 50 05`, echo kecuali FE, cmd asing diabaikan tanpa konsumsi argumen, tanpa timeout loop | sama (sync `0x2081d8–0x208282`, echo `0x2082b4`) | Tidak berubah |
| USB EP0/RX | TXWIN + descriptor string OOB (brutal21 §4) | sama (§4) | **Tidak berubah — ini sisa risiko utamanya** |
| Signer D7 | K1/K2 Transsion (K2 eksklusif P661N) | K1/K2 nol, signer Samsung sendiri (brutal28 §4) | Beda vendor, tidak terbukti lebih lemah/kuat |
| Force-BROM | tulis mode `0x1` | tulis mode `0x11` (diff-preloader §2) | Beda konfigurasi vendor, bukan bounds check |

Catatan urutan: di P661N pun tidak ada cmd yang membuka cmd
lain — satu-satunya state antar-cmd flag DA-verified, dan
cmd memori/PMIC/storage tidak menyentuhnya (brutal21 §3).
Jadi yang dicabut A146P adalah primitif sampingan
(info/PMIC/WDT/storage), bukan anak tangga menuju auth.
Pemangkasan menurunkan dampak pra-auth, tidak mengubah
vonis gerbang DA di kedua build.

## 3. Gerbang D7→D5: identik bentuk, terverifikasi sesi ini

- D7 A146P `0x20834c`: tiga arg BE32 di-echo, `cmp.w len,
  #0x400000` `0x20837a` (assert sebelum payload, baris
  `0x116`), send16 0 sebelum payload, recv ke alamat tetap
  (literal `0x40200000` tetap 2× di kedua file), checksum
  XOR16 inline sama, lalu config-check `bl 0x247d68`,
  verify `bl 0x23bac4/0x23bab4`, `cmp.w len,#0x60000`
  `0x208420`, status `0x7024/0x1d10/0x1d18` sama persis
  P661N, gagal = memset + assert `0x235260`, sukses =
  `strb 1` ke flag `0x208492` sesudah jalur assert — urutan
  flag-sesudah-assert sama seperti P661N `0x208cdc–0x208ce4`,
  bukan pelemahan baru.
- D5 A146P `0x20849e`: arg di-echo/diabaikan, flag `cmp #1`
  `0x2084ba`, status `0x7024` + assert bila flag ≠1, sukses
  `stm {arg,1,3}` ke `0x401FFFF4` (literal tetap 1×) +
  rangkaian `blx 0x20117c/0x201190/0x201188/0x2011a8` sama
  P661N. Satu-satunya gerbang urutan tetap D7 sukses → D5;
  tidak ada cmd tersisa yang bisa menyentuh flag selain D7.
- Konsekuensi: siapa pun yang berharap build 2026
  melonggarkan/mengetatkan gerbang DA tidak dapat apa-apa
  dari diff ini. Perbedaan signer (K1/K2 nol) adalah beda
  vendor, dan modulus Samsung tidak diekstrak (brutal28 §4)
  — kekuatan verify tidak divonis sesi ini.

## 4. Yang tidak dipangkas: USB tetap permukaan terlemah

- TXWIN: region RX A146P byte-ident 0,947 vs acuan, cmp
  47 vs 48, poll cmp 17=17, literal FIFO MUSB
  `0x11200018/20` 1×/1× dan `0x11200012/16` 7×/3× —
  terverifikasi ulang hitungan literalnya sesi ini, sama
  persis kedua file. Tidak ada clamp cap `0x400` baru
  (brutal28 §2, diff-preloader §2). Dispatcher menyempit,
  jalur tulis EP0 class-OUT/bulk RX tidak.
- GET_DESCRIPTOR string indeks tak-tercek brutal21 §4.1
  **masih ada di A146P**, terverifikasi sesi ini:
  `0x242f06` ambil basis tabel, `0x242f10 ldr.w r1,
  [r2,r3,lsl#2]` tanpa `cmp` indeks vs jumlah string,
  `0x242f14 ldrb r2,[r1]`, copy ter-clamp `bl 0x242c28` —
  instruksi-per-instruksi sama dengan P661N
  `0x24486a–0x24487c` (shift file −`0x1964`). Kelasnya
  tetap OOB read/crash pra-handshake, bukan tulis/auth.
  Ini bukti paling bersih bahwa pemangkasan dispatcher
  bukan audit keamanan menyeluruh atas permukaan host:
  cacat descriptor yang sudah diketahui di lineage ini
  lolos di build yang sama yang mencabut 16 cmd.
- Force-BROM, handshake 2500 ms, dan timeout sync antar-byte
  tidak di-diff ulang sesi ini; statusnya dari
  diff-preloader/brutal21 (fungsi force-BROM identik
  mnemonic, beda nilai mode `0x1` vs `0x11`).

## 5. Dampak ledger P661N

1. Asumsi "dispatcher 24 cmd = konstanta MT6833" **mati**
   (sudah di brutal28, kini terverifikasi independen):
   23 cmd Samsung lama, 8 cmd Samsung 2026, 25 cmd RS4,
   24 cmd acuan. Permukaan cmd wajib per-build.
2. Tidak ada jalur baru untuk unit brick: cmd yang hilang
   di A146P memang tidak pernah membuka auth/SLA/storage
   di P661N (brutal21 §3/§6), dan cmd yang tersisa di
   A146P adalah persis gerbang yang sudah tertutup di
   ledger. Diff ini tidak menggeser probabilitas
   TXWIN/unbrick, urutan kandidat DA, atau bit-K2.
3. Nilai risetnya dua: (a) bukti arah vendor 2026 =
   menyempitkan dispatcher, berlawanan dengan harapan
   "build baru = cmd baru"; (b) kontrol negatif untuk
   lokalisasi CVE-2026-68669 — build ini mengubah
   permukaan cmd secara besar tapi tidak menyentuh
   bounds check USB, jadi ia bukan bahan patch dan
   diff-nya tidak boleh dibaca sebagai peta patch.
4. Bahan yang masih hilang tetap sama: build Transsion
   MT6833 pasca-20250106 (apakah Transsion ikut memangkas
   tidak diketahui) dan build MT6833 terbukti pasca-patch
   ALPS11059162. Satu build Samsung 2025/2026 lain akan
   membedakan "hardening Samsung" vs "konfigurasi build
   A146P EZK1" — tanpa itu motif tetap tidak divonis.

## 6. Pengecualian eksplisit (99%)

- Verifikasi sesi ini: hash, cluster cmp, disassembly
  dispatcher utuh kedua build, literal terpilih, jalur
  string descriptor. Bukan disassembly seluruh payload;
  handler yang dipanggil dari tempat selain dispatcher
  (mis. mode tool parser sesudah handshake gagal sync)
  tidak disisir — klaim "hilang" = hilang dari dispatcher
  pra-auth, bukan bukti kode tidak ada di binary (PMIC/WDT
  justru terbukti masih ada).
- Semantik cmd sisa A146P disimpulkan dari bentuk handler
  yang sama dengan P661N + konstanta identik; framing
  byte-per-byte A146P tidak diuji perangkat. Flag
  DA-verified A146P tidak dilacak alamat BSS-nya, hanya
  pola set/baca/assert-nya.
- Perbandingan Samsung lama/RS4 mengutip brutal28, tidak
  di-disassembly ulang sesi ini. Motif pemangkasan, peran
  varian `low_ship`, dan kekuatan signer Samsung tidak
  divonis. Nol eksekusi perangkat.
