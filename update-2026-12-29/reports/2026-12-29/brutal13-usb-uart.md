# Brutal13 — Sakelar USB↔UART preloader P661N (29 Des 2026)

Offline murni. HP tidak disentuh, tidak flash, tidak PoC, tidak
kirim pesan. Unit brick anonim. Bahan: ledger brutal12
(`brutal12-cakupan99.md` §3.1/§5, celah offline nomor satu) +
binary acuan `preloader_b_143_8ysh.img` sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(4.194.304 B, dihitung ulang sesi ini), VA = file + `0x1FFF10`,
Thumb-2, disassembly Capstone linear `0x201000–0x24F700`
(125.512 insn, sama dengan hitungan brutal12). Xref string dicari
tiga cara: literal absolut (nol), movw/movt (nol), dan pola
PC-relatif `ldr rX,[pc,#imm]` + `add rX,pc` (4.720 situs) —
cara ketiga yang menemukan ketiganya, masing-masing tepat satu
situs. Pemanggil fungsi dicari dari seluruh scan BL/B.W +
pointer absolut di file.

## Vonis ringkas

**MATI sebagai permukaan host baru pra-auth, HIDUP sebagai
diagnosis log. Keyakinan tinggi.** Sakelar USB↔UART bukan
protokol: tidak ada VID/PID yang diperiksa, tidak ada byte host
yang dibaca, tidak ada parser perintah UART di preloader.
Pemicunya murni fisik — VolUp + VolDown ditahan saat
`platform_init` **dan** kabel UART khusus yang terdeteksi secara
elektris dari line-state D+/D− — lalu pin USB di-mux ke UART dan
log preloader dialihkan keluar lewat UART. Sesudah switch, host
hanya bisa *menerima* log; preloader tidak punya jalur RX UART
sama sekali (satu-satunya akses UART-nya adalah putc polling).
String `UART META` adalah jalur terpisah di ujung boot-ke-LK:
bila mode META (boot_mode=1) dan satu global pendamping =1, log
dipindah ke UART2 — itu soal tujuan log untuk LK/meta
userspace, bukan perintah baru, dan gerbangnya tetap rantai
META lama yang sudah divonis di ledger. Koreksi kecil ke
ledger lama: gerbang 3keys **tidak** menulis boot_mode;
yang ditulis global lain (init 1 → 2) plus flag log UART
(§4). Jadi label "boot_mode=2 meta/UART" di brutal9/timing
tidak persis — yang terbukti kode adalah mux pin + log UART,
bukan penetapan mode boot.

## 1. Koreksi offset string

Offset di tugas/brutal12 menunjuk tengah string. Awal string
sebenarnya (byte pertama, termasuk `\n` pembuka):

| String | File (awal) | VA | Xref tunggal (ldr+add pc) |
|---|---|---|---|
| `\n[USB] Switch to UART mode!!\n` | `0x57db3` | `0x257cc3` | `0x2352ee`/`0x2352f2` |
| `\n[USBD] Prolific/FTDI UART cable inserted!\n` | `0x5cb51` | `0x25ca61` | `0x240e10`/`0x240e12` |
| `%s UART META Connected, Switch log port to UART2...\n` | `0x586ee` | `0x2585fe` | `0x2367be`/`0x2367c2` |

Nol literal absolut dan nol movw/movt untuk ketiganya; xref
PC-relatif di atas satu-satunya. Artinya tidak ada tabel
pointer tersembunyi yang mengarah ke string ini dari tempat
lain.

## 2. Detektor kabel: `0x240da4` (uuswitch_check)

Satu-satunya pemanggil: `0x235c2c`. Isi fungsi:

1. Konfigurasi register PHY USB `0x11e40368`, `0x11e4036c`,
   `0x11e40320`, `0x11e40318` (clear/set bit terpilih,
   `0x240daa–0x240df4`) — menyiapkan pin D+/D− untuk dibaca
   sebagai GPIO/line-state, bukan enumerasi.
2. Delay 800 µs (`mov r0,#0x320; bl 0x23e24c` di `0x240df6`).
3. Baca `0x11200620` (PRB0), printf
   `\n[USBD] USB PRB0 LineState: %x\n` (`0x240dfc–0x240e08`),
   lalu uji persis: `(line_state & ~0x40) == 0x80`
   (`bic r6,#0x40` `0x240e04`; `cmp r6,#0x80` `0x240e0c`).
4. Lolos → printf Prolific/FTDI (`0x240e10`), return 1.
   Gagal → pulihkan register PHY (delay 10 ms + 2 ms),
   printf `\n[USBD] USB cable/ No Cable inserted!\n`
   (`0x240e50`), return 0.

**Tidak ada pemeriksaan VID/PID, descriptor, atau data host
di fungsi ini** — kabel Prolific/FTDI dikenali dari tanda
elektrisnya di pin (pull/line-state), bukan dari identitas
USB-nya. Host tidak bisa memalsukan syarat ini lewat software
di kabel USB biasa; syaratnya keadaan pin fisik. Semantik
persis bit PRB0 (bit7 set, bit6 diabaikan) adalah tafsir
register — pola ujinya sendiri persis seperti di atas.

## 3. Fungsi switch: `0x2352ec`

Satu-satunya pemanggil: `0x235c3c`. Tanpa argumen, tanpa
return value yang dipakai, ekornya tail-call printf
`0x23a48c` dengan string Switch. Isinya murni read-modify-write
register:

- `0x11e40318`: clear bit23 (`0x2352ec–0x2352f8`).
- `0x11e40368`: set bit3, set bit18, clear bit31–30, set
  bit30, clear bit29, set bit28, set bit27, set bit26, lalu
  clear bit5–4, set bit4, set bit2, set `0xba0000`
  (`0x2352fa–0x23537e`).
- `0x11e4036c`: set bit18, bit17, bit16 (`0x23533c–0x235354`).
- `0x11e40320`: set bit17 (`0x235356–0x23535e`).
- `0x10005600`: clear bit1–0, set bit0 (`0x235380–0x235390`)
  — pola pinmux (mode fungsi pin).

Tidak ada tulis memori, tidak ada perubahan descriptor,
tidak ada inisialisasi protokol. Ini mux pin USB→UART di
level PHY/pinmux. Nama register per bit tidak ada di binary;
label "PHY/pinmux" adalah tafsir dari alamat `0x11e40xxx`
(blok yang sama dipakai detektor §2) dan `0x10005xxx`.

## 4. Gerbang pemicu: 3keys di `platform_init` `0x235a50`

Satu-satunya pemanggil platform_init: `0x22af5a`, sesudah
init UART `0x240d5c` (`0x22af4e`) dan jauh sebelum handshake
USB host. Urutan persis `0x235c04–0x235c58`:

1. printf `vproc/vsram run as hw default` (`0x235c04`),
   `bl 0x22909c` = `mtk_kpd_gpio_set` (string-nya sendiri,
   `0x2290aa`).
2. `key_pressed(0)` `0x229188` di `0x235c12` — key0 = VolUp
   (ledger brutal9 §3; fungsi ini membaca matriks keypad
   `0x10010004`, bit clear = tertekan, key8 = power khusus).
   Tidak tertekan → lompat ke jalur normal `0x235c4e`.
3. Delay 20 ms (`0x235c1e`), `key_pressed(1)` di `0x235c26`
   — key1 = VolDown. Tidak tertekan → jalur normal.
4. `bl 0x240da4` detektor kabel (§2) di `0x235c2c`.
   Return 0 → jalur normal.
5. Lolos semua: global `0x267f94` ← 2 (`0x235c32–0x235c36`,
   GOT entry `0x269b48`), `bl 0x23a240` dengan argumen 1
   (`0x235c38`), `bl 0x2352ec` switch (§3), printf
   `[PLFM] 3keys pressed: uuswitch working ...`
   (`0x235c40–0x235c48`).
6. Jalur normal: global `0x267f94` ← 1, `bl 0x23a240`
   argumen 0 (`0x235c4e–0x235c54`).

`0x23a240` adalah setter flag log UART: menulis argumen ke
`0x27455c`; getter-nya `0x23a24c`. Di jalur putc `0x23a258`,
bila flag ini nonzero, karakter log juga ditulis lewat
`0x240d7c` (UART putc: poll LSR `+0x14` bit5, tulis THR
`+0`). Jadi urutan di langkah 5 disengaja: flag log UART
dinyalakan dulu, baru switch + printf — log switch-nya
sendiri keluar lewat UART.

**Koreksi ledger:** global yang ditulis 3keys adalah
`0x267f94` (`.data`, init 1, satu-satunya xref GOT di
seluruh scan adalah penulisan ini), **bukan** boot_mode
`0x2744e8` (global yang ditulis parser string mode
FASTBOOT=99/FACTORYM=6 di `0x22ab60–0x22abac`, no-valid-slot
=2 di `0x2060c4`, dan dibaca sebagai syarat UART META §5).
Pembaca `0x267f94` tidak ditemukan di preloader lewat xref
GOT/PC-relatif — kemungkinan dibaca LK lewat boot tag atau
memang sisa; tidak bisa diputus offline (§7). Yang pasti:
3keys tidak menetapkan boot_mode, tidak menyentuh
misc/slot/storage, dan sesudahnya `platform_init` lanjut
normal (`0x235c58` dst) ke sisa init dan boot status.

## 5. UART META: jalur log terpisah di boot-ke-LK

String ketiga ada di fungsi persiapan boot-ke-LK `0x236748`
(satu-satunya pemanggil `0x236a68`, sesudah printf
`%s boot to LK by ATAG reason=%d addr=0x%x` `0x236792` dan
dump boot tag `bl 0x2353d4` `0x2367a6`):

- Syarat ganda persis: global boot_mode `0x2744e8` == 1
  (`0x2367aa–0x2367b2`, via GOT base `0x269cd0` offset
  `-0x444`) **dan** global pendamping `0x2744f4` == 1
  (`0x2367b4–0x2367bc`, offset `-0x1fc`).
- Lolos: printf UART META (`0x2367be`), lalu
  `bl 0x240c78` dengan argumen `0x11003000` (`0x2367c8`) —
  setter pointer basis UART log (global via GOT `0x269ad0`,
  yang sama dipakai putc `0x240d7c`). `0x11003000` adalah
  basis UART2; pasangan UART1 `0x11002000` dipakai init
  `0x240c88`, UART2 di-init `0x240d04` (GPIO `0x40`).

Pola yang sama di pembangun tag ATF `0x23fe28`: bila
boot_mode == 1 dan `0x2744f4` == 1, field log-UART tag
(`+0x4c`) diisi `0x11003000`, selain itu `0x11002000`
(`0x23fe88–0x23feaa`). Jadi `0x2744f4` adalah penanda
"meta lewat UART" (kelas meta_com_type) yang menentukan
tujuan log PL/ATF dan diteruskan ke LK — penulisnya tidak
tertemukan lewat xref GOT/PC-relatif di sesi ini (kemungkinan
diisi dari boot tag/proinfo; §7).

Penting: jalur ini **tidak** memanggil switch pin `0x2352ec`
dan tidak membaca apa pun dari UART. Ia hanya mengganti
basis UART tujuan log sesudah keputusan mode META diambil
di tempat lain. Masuk mode META sendiri tetap gerbang lama
ledger (string METAMETA + auth + LK + kernel + meta
userspace; brutal12 baris 23) — sakelar ini tidak
memendekkannya.

## 6. Apakah ada perintah UART / permukaan host baru?

Tidak, di preloader acuan:

- Seluruh akses basis UART (`0x11002000`/`0x11003000`
  literal dan GOT `0x269ad0`) hanya: init baud/format
  `0x240c0c`/`0x240c88`/`0x240d04`, setter basis `0x240c78`,
  dan putc `0x240d7c`. Tidak ada getc, tidak ada baca RBR,
  tidak ada poll bit RX-ready, tidak ada buffer RX.
- Dispatcher perintah preloader tetap yang 24 perintah
  lewat USB CDC (brutal12 baris 6); tidak ada dispatcher
  kedua di jalur UART.
- Sesudah switch §3, pin D+/D− ter-mux ke UART sehingga
  enumerasi USB CDC di pin itu secara fisik tidak lagi
  tersedia — switch justru *menutup* permukaan USB yang
  ada, bukan membuka yang baru. Host di ujung kabel serial
  hanya menerima log TX.
- Syarat pemicu seluruhnya fisik (dua tombol + line-state
  kabel) dan terjadi di `platform_init` sebelum handshake;
  host USB tidak punya cara memicunya dari software.

Nilai nyatanya satu: **diagnosis**. Log preloader yang
biasanya hanya ke USB/ram_console bisa dibaca lewat kabel
UART khusus pada boot yang memang menahan VolUp+VolDown —
tanda/timing, bukan tuas tulis. Itu pun keputusan lapangan
pemilik unit dengan kabel khusus; bukan langkah yang
dijalankan di sini, dan combo yang sama tetap harus
dihindari pada boot cek LK biasa karena mengalihkan pin
USB (ledger brutal9 §3).

## 7. Pengecualian eksplisit (1% + di luar cakupan)

- Build unit brick bisa beda dari acuan; offset/register di
  sini milik `44a9722d…717d9` saja.
- Semantik bit PRB0 `0x11200620` dan nama bit PHY
  `0x11e40xxx`/pinmux `0x10005600` adalah tafsir alamat —
  pola uji dan urutan RMW-nya persis, labelnya tidak.
- Pembaca global `0x267f94` dan penulis global `0x2744f4`
  tidak tertemukan lewat xref GOT/PC-relatif/pointer absolut;
  keduanya mungkin diakses lewat salinan struct boot tag
  atau dibaca LK. Ini tidak mengubah vonis (keduanya bukan
  parser), tapi label persisnya belum tertutup.
- Perilaku LK/kernel/meta userspace sesudah log pindah ke
  UART2 tidak diaudit di putaran ini; vonis META lama
  (butuh auth + rantai linux) tetap berdiri dari ledger.
- Keadaan fisik unit (tombol, kabel, line-state nyata)
  nol data; tidak ada uji perangkat dalam putaran ini.

**Vonis akhir brutal13: lubang peta nomor satu brutal12
tertutup. Sakelar USB↔UART adalah mux pin + pengalihan log
yang digerbang tombol fisik dan line-state kabel khusus,
tanpa VID/PID, tanpa RX, tanpa perintah — MATI sebagai
permukaan host pra-auth baru, HIDUP hanya sebagai kanal
log diagnosis. Ia tidak mengubah probabilitas unbrick,
tidak membuka BROM/META, dan tidak memberi host apa pun
yang belum ada di ledger.**
