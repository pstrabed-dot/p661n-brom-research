# Brutal20 sudut D — LK sisa di luar closure 358/2242 + parser fastboot dalam (29 Des 2026)

Offline murni. Tidak PoC/payload, tidak sentuh HP, tidak flash/kirim.
Acuan: `brutal11-lk-command.md` (31 command), `brutal13-lk-closure.md`
(closure host 358/2.242), `brutal18-avb-lk.md` (AVB storage-taint),
ledger aio-hardbrick. LK `lk_b_135_88ez.img`
2.097.152 B, sha256 dihitung ulang
`a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a`.
Semua offset = offset file; VA = `0x48200000 + offset - 0x200`.

## Vonis ringkas

**Tidak ada host-taint pra-auth baru di luar ledger.** Parser
fastboot dalam (framing command, `download:` size, `getvar:`
variable, argumen `oem`) semuanya berbatas keras: command maks
`0x40` B dalam buffer `0x1000`, respons INFO/OKAY/FAIL ter-cap
`0x40`, format string selalu literal (argumen host hanya `%s`),
ukuran download ter-trunkasi low32 lalu di-cap `0x8000000`,
variable hanya bisa dibaca dari list publish init, argumen `oem`
hanya memilih literal tetap. Env para, FDT, logo, SSPM, MCUPM
semuanya **storage-taint atau tidak ada loader-nya di LK** —
dinyatakan tegas: **storage-taint bukan tuas** dari locked,
karena host locked tidak punya tulis storage bebas untuk
mengumpannya (brutal11 §7, brutal13 §8). Tiga cacat parser
storage nyata ditemukan/ditegaskan (env tanpa terminator,
`logo-offset` sprintf ke malloc 4, cap ukuran logo signed) —
semuanya mensyaratkan storage sudah bisa ditulis/ditempa,
jadi kelasnya sama dengan ledger lama, bukan celah host.

## 1. Recount closure + sisa fungsi

Metode ulang sesi ini: disassembly Thumb linear `0x200–0x84000`
(skipdata), scan BL langsung + pointer Thumb payload/GOT,
batas fungsi = gabungan target BL + pointer + handler dikenal.
Hasil: **2.255 batas, closure host 360 fungsi** (thread
`0x291ac` + 23 handler hidup, depth maks 9), closure 7 handler
mati-locked 1.293. Selisih ±2/±13 dari brutal13 (358/2.242,
1.245) murni beda enumerasi pointer/batas — bukan fungsi host
baru; brutal13 §9 sudah menandai angka ini ±. Sisa di luar
closure host (±1.895 batas) terpetakan kasar per akar:
handler mati-locked (flash/erase/boot/ultra/tran_unlock/
signature), jalur boot `load_images` `0x2a080`, AVB/libavb
(brutal18), libfdt/ufdt overlay, loader image generik,
display/logo, modem/SCP/DPM/SPMFW, kedump/DFD, charger/thermal,
library (printf/malloc/string/zlib). Tidak ada akar sisa yang
inputnya host selain yang sudah di closure: pemanggil
`usb_read` `0x28e64` hanya 3 situs (`0x29226` thread command,
`0x31b72` download, `0x2d3dc` penulis sparse di closure
flash mati); pemanggil `usb_write` `0x28f40` hanya 2
(`0x31b3e` DATA, `0x3341e` ultraflash mati). Callback gadget
USB/EP0 sudah tertutup brutal13 §2. **Keyakinan: tinggi**
(penyebut ±, arah taint tidak berubah).

## 2. Parser fastboot dalam

### 2.1 Framing command (thread `0x291ac`)

- Buffer command di-memset `0x1000` B (`0x29216–0x2921e`),
  `usb_read(buf, 0x40)` (`0x29226`), NUL ditulis di
  `buf[actual]` (`0x29234`). Panjang tepat `0x40` aman
  (NUL di +`0x40`, buffer `0x1000`). Return negatif →
  state 3, sesi USB mati (`0x2922c–0x29284`).
- **NUL tertanam**: semua pencocokan C-string (`strncmp`
  prefix `0x29260`, handler baca argumen sebagai C-string),
  jadi byte sesudah NUL pertama diabaikan total. Tidak ada
  strip newline: `getvar:all\n` gagal strcmp persis,
  sedangkan handler prefix menerima suffix apa pun
  (brutal11 §1/§8, ditegaskan).
- **Packet >0x40**: `usb_read` memprogram GPD sebesar chunk
  diminta (`0x40`); sisa byte bulk tidak dibuang parser —
  ia menjadi bacaan command berikutnya. Ini desync protokol
  yang sepenuhnya dikendalikan host sendiri (host yang sama
  menulis command berikutnya), tanpa kenaikan hak: command
  hasil desync tetap melewati dispatcher + gerbang locked
  yang sama. **Mati sebagai celah; catatan perilaku saja.**
- Urutan cek = kebalikan registrasi (prepend `0x28d70`).
  Tumpang-tindih prefix yang hidup hanya `reboot` vs
  `reboot-*` dan `oem dump` vs `oem dump_pllk_log`, keduanya
  dimenangkan bentuk panjang. `boot` terdaftar sesudah
  `reboot` tapi tidak menelan `reboot…` (beda huruf pertama).
- Argumen maks = `0x40` − panjang prefix. `oem key` tepat
  32 char butuh total 41 B, muat. Nama partisi `oem dump`
  maks ±55 char, dibandingkan strcmp ke allowlist.
- Satu thread, tanpa konkurensi command; IRQ USB hanya
  completion. `download_size` global di-nolkan sebelum DATA
  dan hanya disetel pada sukses persis (§2.2), jadi command
  gagal tidak mewariskan ukuran lama ke handler lain —
  dan handler konsumen buffer semuanya mati locked.

### 2.2 `download:` size parser `0x31a70` (dalam)

- Hex 64-bit manual via tbb (`0x31a94`): digit/upper/lower,
  **berhenti di char non-hex pertama, sisa diabaikan**.
  Konsekuensi yang belum tercatat eksplisit di ledger:
  `download:0x10` = ukuran **0** (parse `0`, berhenti di
  `x`), `download: 10`/`download:-1`/`download:+10` = 0
  (char pertama non-hex), `download:` kosong = 0. Semua
  sah: `DATA00000000` + OKAY, `download_size=0`.
- Maks 55 digit hex (batas command `0x40`): akumulasi
  64-bit **wrap modulo 2^64**, lalu high dword dibuang
  (`movs r5,#0` `0x31afa`) — ukuran efektif low32 hasil
  wrap, baru di-cap `> 0x8000000` FAIL `data is too large`
  (`0x31b1c–0x31b20`). Aliasing ukuran hanya memilih
  berapa byte host sendiri menulis ke buffer download
  `0x49100000` yang tanpa konsumen eksekusi/tulis locked.
- Urutan gerbang: cek baterai (`0x31a58`, harus >3499)
  **sebelum** cap ukuran; `download_size=0` disetel
  (`0x31b16`) sebelum balasan raw `DATA%08x` snprintf
  cap `0x40` di stack (`0x31b22–0x31b3e`, kirim
  `usb_write` langsung, bukan INFO). Baca kurang/gagal →
  FAIL + state=3 (`0x31bf6–0x31c14`), sesi mati.
  Jalur ultra `0x3336c` (parser hex sama, lalu baca
  langsung ke partisi) hanya bila dua global ultraflash
  nonzero (`0x335c6/0x335d0`), tidak bisa diaktifkan
  locked. **Vonis: mati; quirk `0x`-prefix dicatat untuk
  klien, bukan celah. Keyakinan tinggi.**

### 2.3 `getvar:` variable parser `0x2aac0` (dalam)

- Nama dibandingkan **strcmp persis**; `all` mengiterasi
  list publish, tiap var di-snprintf cap `0x40`
  `"%s: %s"` ke stack `0x48` (`0x2aaf4–0x2ab00`),
  truncation fallback strncpy `0x3f` + NUL (`0x2ab08–
  0x2ab16`). Nama+value panjang (partition-type/size dari
  GPT) terpotong di respons, tidak overflow.
- List variable: publish `0x28d80` prepend entry `0xc` B,
  update `0x28e00` menimpa value semua entry bernama sama,
  delete `0x28da4`, lookup `0x28e28` mengembalikan match
  pertama (terbaru). Host tidak punya command publish/
  update/delete; satu-satunya mutasi value dari command
  hidup: `off-mode-charge` (helper `0x2a788` menimpa
  pointer value ke literal `"0"`/`"1"`) dan
  `max-download-size` sesudah `download:` (wrapper
  `0x330dc` → update `0x28e00` atau lookup `0x28e28`).
  Nilai lain snapshot init (brutal11 §3.1), termasuk
  has-slot/partition-type/size dari GPT storage.
- Nama variable dari host tidak pernah jadi format,
  tidak pernah di-`atoi`, tidak menyentuh FDT/env saat
  dibaca. **Vonis: mati, baca murni. Keyakinan tinggi.**

### 2.4 Argumen `oem` — matriks parser

Empat pola saja di 23 handler hidup, tidak ada pola kelima:
(1) **suffix diabaikan** (continue/reboot*/lks/get_socid/
tran_skip/flashing*): argumen tidak dibaca sama sekali;
(2) **prefix strncmp** lawan literal (` on`/` off`,
` 1`/` 0`): ` 1XYZ` lolos, argumen lain jatuh ke query
(scp/usb2jtag) atau FAIL unknown-argument
(printk/p2u/off-mode-charge) — nilai yang ditulis selalu
literal dari handler, bukan potongan argumen;
(3) **strcmp persis** (`set_active:` `_a`/`_b`, getvar);
(4) **pemisah tepat 1 char + sisa persis** (`oem dump`
nama allowlist, `oem key` tepat 32 char ke buffer global
`0x21` B + NUL, konsumen tidak ada — brutal13 §3).
Tidak ada handler hidup yang menjalankan `atoi/strtol/
sscanf` atas argumen host (pemanggil `atoi` `0x36400` di
closure host hanya membaca nilai env, §3), tidak ada
argumen yang jadi nama file/partisi bebas, offset, atau
panjang. **Vonis: mati. Keyakinan tinggi.**

### 2.5 Respons + format string

Helper INFO `0x290f4`, FAIL `0x2919c`→`0x29064`, OKAY
`0x29378`→`0x29064`: semuanya snprintf cap `0x40` ke
buffer statis dengan format literal (`INFO%s`/`FAIL%s`/
`OKAY%s` kelasnya), truncation fallback strncpy `0x3f`+NUL,
kirim `usb_write` timed `0x28fc8` timeout `0x1388`.
Di closure host: 26 situs snprintf `0x36b70`, **0 situs
sprintf tak-terbatas `0x36b9c`**, 32 situs INFO, 23 FAIL,
21 OKAY — format di semua situs handler adalah literal
PIC; argumen host (≤`0x40` B) hanya masuk sebagai `%s`
atau tidak sama sekali. Log `0x359a0` memang vsprintf
tak-terbatas ke stack `0x124`, tapi formatnya literal dan
argumen host-nya terikat panjang command; argumen storage
panjang (env/GPT) tidak ditemukan mengalir ke log dari
command hidup (env dibaca sebagai atoi/strcmp, §3).
**Vonis: tidak ada format-string host. Keyakinan
sedang-tinggi** (audit situs langsung; indirect call
vtable storage/PMIC tidak di-resolve satu-satu, brutal13 §9).

## 3. Env para parser (dalam, sesudah brutal13 §4)

Format/sig/checksum aditif/area read-only sudah tuntas di
brutal13 §4; putaran ini memeriksa batas parser-nya:

- **Get core `0x54c04`**: scan NUL entri dibatasi
  `0x4000`, tapi relatif ke awal entri (`buf+8`), jadi
  entri tanpa NUL yang mengisi ujung area membuat scan
  membaca sampai ±`buf+0x4008` — baca heap OOB kecil
  (≤8 B) sebelum berhenti. Compare nama sendiri terikat
  NUL entri. Mensyaratkan para ber-checksum-sah tapi
  tanpa terminator: **storage-taint, bukan tuas.**
- **Set core `0x54f1c`**: scan hapus-entri-lama
  (`0x54fde–0x55066`) **tanpa batas sama sekali** —
  mencari `\0\0` melewati akhir buffer `0x4000` bila env
  sah-checksum tidak berterminator ganda. Host bisa
  *memicu* scan ini (`oem scp_status 1` dsb) tapi tidak
  bisa *menciptakan* keadaan pemicunya dari locked:
  set_env literal selalu menulis terminator dan flush
  utuh, env invalid di-nolkan saat init. **Storage-taint
  host-triggered, bukan host-taint. Bukan tuas.**
- Konsumen nilai env di closure host hanya atoi
  (`scp` `0x1e26c`, `scp_ap_uart` `0x1e3e8`, `usb2jtag`
  `0x1fb90/0x1fbd8`) dan strcmp; nilai yang bisa ditulis
  host hanya `0`/`1`. Konsumen di luar host: `hibboot`/
  `resume` → cmdline cap `0xc8` (brutal13 §7),
  `logo-offset*` → atoi `0x39f5a` (§5), `MTK_DEVICE_ID`,
  `md1_ccb_cap_gear`, `off-mode-charge`. Semua nilai
  bebas hanya dari para tempaan.
- `set_env` 13 situs BL terenumerasi ulang, cocok
  brutal13; tidak ada situs baru, tidak ada nama/nilai
  dari argumen host. **Vonis: mati dari host.**

## 4. FDT parser LK (dalam)

- FDT yang disentuh command hidup hanya getter atas
  `lk_main_dtb` tertanam (bagian image LK ber-cert):
  `oem scp_status` query → `0x1e21c` →
  `fdt_path_offset` `0x37f24` + `fdt_getprop` `0x37c1c`
  properti status, `strncmp(prop, "okay", len)` dengan
  len dari FDT (`0x1e250–0x1e268`), lalu env `scp`
  atoi menimpa. Helper getprop-u32 `0x16bc4` di closure
  host memeriksa len>0 sebelum baca cell BE
  (`0x16bec–0x16bfc`). Host tidak memasok path, nama
  properti, maupun blob.
- Overlay/merge (dtbo `0x2c65c`, dconfig `0x2bdd4`,
  merge `0x2c0ec`, ufdt `0x3b168–0x3ca54`, libfdt
  `0x372dc–0x38xxx`) di luar closure host, input blob
  storage ber-cert-chain+hash (brutal13 §5). Tidak ada
  command hidup yang memanggil `fdt_setprop`/overlay;
  satu-satunya setprop FDT adalah SSPM reserved-memory
  di jalur boot (`0x1f090`, §5).
- **Vonis: mati dari host; parser FDT/overlay adalah
  storage-taint di belakang cert. Bukan tuas.**

## 5. Logo / SSPM / MCUPM loader verify

- **Logo**: dimuat sekali di platform init `0x282c`,
  sebelum fastboot. Urutan: verify `0x1f36c("logo")`
  (`0x2c40`) — bila `img_auth_required`, cert-chain
  `0x6d9c4` + version/hash `0x6dcdc`, gagal = assert
  `0x32e4` — lalu load generik `0x3cc4`→`0x3a54`
  (`0x2c90`, header magic `0x58881688`, ukuran vs
  partisi, nama strncmp `0x20`, lewati entri cert2),
  cap `logo_size <= 0x1000000` (`0x2c94`, assert
  `0x3212`). Cap ini **signed** (`bgt`): return negatif
  loader lolos cap — tapi hanya tercapai bila verify
  lolos/dimatikan auth, dan buffer logo kemudian
  diparse show-logo (header offset/count, decompress
  zlib `0x39044` dengan avail_in/out dari header,
  `calculate_logo_offset` `0x39f2c` membaca env
  `logo-offset*` atoi). `set_logo_offset` `0x39e28`
  menulis env via **sprintf `"%d"` ke malloc(4)**
  (`0x39e2c–0x39e46`) — offset ≥4 digit menimpa chunk
  (praktis teredam rounding allocator, tidak diklaim
  exploitable). Fastboot-logo `0x23dbc` dipanggil dari
  mt_boot `0x2875c` sebelum fastboot_init, bukan dari
  command. Semua input partisi `logo` + env para:
  **storage-taint, bukan tuas.** `oem dump logo` baca saja.
- **SSPM**: tidak ada loader image di LK (brutal13 §6,
  ditegaskan ulang: pemanggil loader generik `0x3a54`
  hanya 5 fungsi — SCP `0x1df78`, DPM `0x1ecf8`,
  dconfig `0x2bdd4`, `0x4d23e`, SPMFW `0x5a0bc` — nol
  yang men-xref nama `sspm` sebagai image). Yang ada:
  FDT reserved-memory setprop `0x1f090`, string
  bootreason/dump, allowlist `oem dump sspm`. Pemuatan
  SSPM urusan tahap sebelum LK. **Tidak ada permukaan.**
- **MCUPM**: sama — tidak ada loader. `mcupmfw` hanya
  nama di tabel partisi (`0x8eaec`, `0xd8b58`), nol xref
  kode sebagai image; yang ada kedump regdump
  `0x2217c` (`mcupm_do_regdump` `0xaa9fc`), DFD dump
  `0x18ae4`, reserved-memory FDT tertanam. MCUPM dimuat
  preloader sebelum LK (ledger). **Tidak ada permukaan
  host; dump baca saja bahkan tidak termasuk allowlist**
  (`mcupm`/`mcupmfw` tidak di daftar brutal11 §3.2).

## 6. Tabel kandidat

| # | Kandidat | Taint | Vonis locked | Bukti kunci |
|---|---|---|---|---|
| 1 | Framing command/NUL/>0x40 desync | host | MATI (desync dikendalikan host sendiri) | buf `0x1000`, read `0x40` `0x29226`, NUL `0x29234` |
| 2 | `download:` size wrap/trunkasi/`0x`=0 | host | MATI (buffer tanpa konsumen) | tbb `0x31a94`, low32 `0x31afa`, cap `0x31b1c` |
| 3 | `getvar:` nama/all | host baca | MATI | strcmp persis, snprintf cap `0x40` `0x2ab00` |
| 4 | Argumen `oem` 4 pola | host | MATI (literal saja) | §2.4; nol atoi atas argumen |
| 5 | Format string INFO/FAIL/OKAY/log | host | MATI | cap `0x40`, 0 sprintf di closure host |
| 6 | Env get OOB ≤8 B / set scan tanpa batas | storage para, host memicu | BUKAN TUAS | `0x54c04`, `0x54fde`; syarat para tempaan |
| 7 | FDT getter scp / overlay dtbo-dconfig | DT tertanam / storage+cert | MATI dari host | `0x1e21c`, `0x2c65c`, `0x2bdd4` |
| 8 | Logo verify/load/decompress/offset env | storage logo+para | BUKAN TUAS | verify `0x1f36c`, cap signed `0x2c94`, sprintf malloc4 `0x39e28` |
| 9 | SSPM loader di LK | — | TIDAK ADA | hanya FDT `0x1f090` + dump allowlist |
| 10 | MCUPM loader di LK | — | TIDAK ADA | `mcupmfw` tabel saja; kedump `0x2217c` |

## 7. Pengecualian eksplisit

(a) Angka closure ± metode batas fungsi (§1); indirect
call vtable di closure host tidak di-resolve targetnya
satu-satu. (b) Internal libfdt/ufdt, zlib decompress
`0x43270/0x4327c`, dan vsprintf core dinilai dari gerbang
masuk/keluar, bukan baris-per-baris. (c) Nilai runtime
`img_auth_required`/lock/sec_usbdl, isi para/logo/dtbo/
GPT unit brick, perilaku HW USB/QMU, dan build/slot LK
lain tidak diketahui. (d) Cacat storage §3/§5 tidak diuji
eksekusi dan tidak diklaim exploitable — dicatat sebagai
kelas parser, tegas bukan tuas unbrick. (e) AVB, modem/
SCP/DPM/SPMFW, auth token tidak dibuka ulang
(brutal13/18).

**Vonis akhir brutal20-D: sisa LK di luar closure dan
parser fastboot dalam tuntas dipetakan — framing, download
size, variable, dan argumen oem semuanya berbatas dan
literal, env/FDT/logo storage-taint di belakang cert atau
checksum (bukan tuas), SSPM/MCUPM tidak punya loader di
LK. Nol host-taint pra-auth baru; sisa hidup ledger tidak
berubah.**
