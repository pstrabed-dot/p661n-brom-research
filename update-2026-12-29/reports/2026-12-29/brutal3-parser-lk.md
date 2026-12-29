# Brutal3 sudut 4 — Parser LK bersyarat (E1), audit offline 29 Des 2026

Audit kode saja. Tidak ada uji perangkat, tidak ada PoC.

## Bahan dan konvensi offset

- LK: `~/workspace/user/files/lk_b_135_88ez.img`, 2.097.152 byte,
  sha256 `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a`
  (dihitung ulang sesi ini, cocok).
- Payload `lk` di file `0x200`, ukuran `0x1058b4`, Thumb-2 tidak
  terenkripsi/terkompresi, load `0x48200000`.
  VA = `0x48200000 + offset_file - 0x200`.
- **Semua offset di bawah adalah offset file LK**, kecuali disebut VA
  atau offset preloader.
- Produk `p661n_h334` (string file `0xae2fc`), versi bootloader
  `p661n_h334-243228bb0-20241128143023-20250106152933`.
- Konteks preloader dari `fuzz-preloader-protokol.md` §1–2 dan
  `brutal2-cakupan.md` E1; struktur LK dari `gerbang-rstcon-lk.md`.

## Vonis ringkas

| Permukaan | Vonis | Keyakinan |
|---|---|---|
| Fastboot LK secara umum | **Bersyarat hidup** — hanya bila LK benar-benar jalan dan mode 99 sampai ke LK; belum terbukti di unit brick | Tinggi (kode), rendah (keterjangkauan unit brick) |
| `flash:`/`erase:`/`boot`/ultraflash/`oem tran_unlock`/`signature` saat locked | **Mati** di dispatcher | Tinggi |
| `download:` saat locked | **Hidup bersyarat LK** — isi buffer 128 MiB di alamat tetap, tanpa eksekusi/flash langsung | Tinggi |
| `oem dump <part>` saat locked | **Hidup bersyarat LK** — baca raw 25 partisi unik allowlist, termasuk `seccfg`, `frp`, `expdb`, `nvram`, `persist`, `metadata`, `vbmeta*`, `preloader`, `lk`, `tee` | Tinggi |
| `set_active:` saat locked | **Hidup bersyarat LK** — ganti slot aktif a/b (tulis bootctrl/misc lewat fungsi slot) | Tinggi untuk pemanggilan setter; rincian tulis misc tidak dibedah baris-per-baris |
| `flashing unlock` saat locked | **Bersyarat** — handler jalan, tetapi tetap butuh `unlock_allowed` di `frp` + auth; konfirmasi tombol bisa dilewati host lewat `oem tran_skip_confirm_key` | Tinggi |
| Meta mode di LK | **Bukan parser perintah host di LK** — LK menerima mode/meta-info, lalu boot kernel/meta userspace; gerbangnya di preloader | Sedang-tinggi |
| AVB/dtbo dengan input host langsung | **Mati saat locked** — input normal dari partisi; jalur host (`flash:`, `boot`) need-unlock | Tinggi |
| Sparse flash bounds | **Cacat bounds nyata di kode, tetapi hanya sesudah unlock** — tidak ada cek sisa `download_size` per chunk | Tinggi untuk ketiadaan cek di fungsi sparse; dampak fisik tidak diuji |
| Jalur preloader→LK untuk unit matut | **Belum terbukti tercapai** — FASTBOOT bisa dipilih host tanpa auth terlihat, tetapi LK harus dimuat/dijalankan preloader | Tinggi |

Temuan terpenting untuk kasus brick: kalau LK fastboot tercapai,
locked **bukan** berarti permukaan kosong. Host tetap bisa
`download:` 128 MiB, membaca banyak partisi sensitif lewat
`oem dump`, mengganti slot aktif, reboot/continue, membaca
getvar/socid/lks/log, menyetel beberapa flag, dan memulai
`flashing unlock` (tetap digerbang frp+auth). Yang mati adalah
tulis partisi langsung, erase, boot image dari RAM, dan ultraflash.

---

## 1. Keterjangkauan preloader → LK

### 1.1 Pilihan mode oleh host di preloader

Dari `fuzz-preloader-protokol.md` §1–2 (offset preloader):

- Jendela handshake 2500 ms; parser string mode di VA preloader
  `0x22a854`.
- `FASTBOOT` → balasan `OBTSAF`, boot mode ditulis `0x63 = 99`
  (@ preloader `0x22aba4`). **Tidak ada gerbang auth/forbidden yang
  terlihat untuk FASTBOOT.**
- `METAMETA` → `ATEM0001`, baca 12 B, `ATEM0002`, baca 16 B,
  `ATEMATEX`; boot mode 1. Digerbang `tran_meta_auth`
  (preloader `0x23e4dc`) atas 12+16 B dan flag forbidden
  (`METAFORB`).
- Mode lain: `AT+NBOOT`/`ADVEMETA`/`CAF` = 5, `FACTFACT` = 4,
  `FACTORYM` = 6; semuanya selain FASTBOOT kena forbidden,
  METAMETA juga auth.
- Sesudah callback mode sukses, preloader menunggu disconnect
  maks 1000 ms lalu meneruskan boot mode ke LK. Gagal = boot normal.

Artinya host **bisa memilih** fastboot LK tanpa kredensial yang
terlihat di parser mode. Itu tidak sama dengan LK pasti jalan:
preloader tetap harus memuat dan melompat ke LK, dan LK harus
melewati init sampai thread fastboot melayani USB.

### 1.2 Penerimaan mode di LK

- Fungsi cek meta-info LK file `0x23638`: membaca struct boot-arg
  dari preloader, log `[META] Check meta info from pre-loader: %x, %x, %d`
  (string file `0xab0b0`, xref file `0x23640`). Magic struct harus
  `0x504c504c` (`PLPL`, cmp file `0x23658–0x23664`); mode di byte
  `+4` diterima bila termasuk {1, 2, 4, 5, 6, 7, `0x63`}
  (cmp file `0x2366a–0x23684`), lalu ditulis ke global boot mode
  file `0x23686–0x2368c`. Mode lain/magic salah → return 0.
- ` => META MODE` string file `0x845e0`, xref file `0x26c6`;
  `boot mode select` string file `0x84920`, xref file `0x2c02`;
  di sekitar file `0x2be8` boot mode dibandingkan `0x63` sebelum
  tahap boot-mode-select.
- Meta com type/id dibaca dari boot-arg di file `0x3fc4–0x4016`
  (log `meta com type = %d` file `0x85b90`, `meta com id = %d`,
  `meta uart port = %d`). Ini data dari preloader, bukan parser
  perintah host baru di LK.
- `disable_fastmeta`: dibaca dari byte `proinfo` di fungsi file
  `0x23c90`, log `[tran] disable_fastmeta = %d` string file
  `0xab458`, xref file `0x23cb6`/`0x23ce2`; gagal baca →
  `read_disable_fastmeta failed!` string file `0xab478`.
  Nilai byte `1` menghasilkan return 1 (file `0x23cc2–0x23cd0`).
  Pemanggil dan efek persisnya ke fast-meta tidak ditelusuri tuntas
  di audit ini; catat sebagai gerbang tambahan yang mungkin, bukan
  vonis.

### 1.3 Masuk fastboot LK dan PayJoy

- Wrapper masuk fastboot sekitar file `0x2875e`: membaca global
  boot mode, cmp `0x63` di file `0x287ea–0x287ee`.
- Bila mode `0x63`, cek PayJoy: `tran_tkv_get_payjoy_flag`
  file `0x23fc0` membaca `ro.default.financial_control`
  (string file `0xab80c`), log `[tran] %s: tkv_payjoy_flag = %d`
  string file `0xab850`; return 1 bila bit0 flag set, selain itu
  -1 (file `0x2400a–0x24012`).
- Bila flag PayJoy = 1, fungsi file `0x24044` membaca satu byte
  `frp` pada offset ukuran-`0x2ef9`. Bila byte itu `1`, boot mode
  global di-nol-kan dan, bila global lain > 2, log
  `fastboot disabled by payjoy!!!` (string file `0xad924`, xref
  file `0x288d8`) lalu tampil logo.
- **Catatan jujur:** sesudah jalur PayJoy itu, alur yang terbaca
  tetap jatuh ke pemanggilan `fastboot_init` file `0x2881c`
  (boot mode yang sudah di-nol-kan membuat cmp `0x63` gagal, lalu
  file `0x287f0` memanggil stub file `0x6d888` yang selalu return
  0, lalu lanjut init). Jadi dari potongan ini saja **tidak bisa
  diklaim PayJoy mematikan thread fastboot**; yang terbukti hanya
  boot mode dibersihkan + log. Apakah USB fastboot benar-benar
  dilayani sesudahnya bergantung state hilir yang tidak ditelusuri
  tuntas. Vonis PayJoy: **bersyarat/belum tuntas**, keyakinan
  sedang.
- Caller `fastboot_init`: file `0x28810–0x2881c`.
  `r1` dari fungsi file `0x24120`; `r0` dari fungsi file `0x4224`
  yang selalu return **`0x49100000`** (`movs r0,#0; movt r0,#0x4910`
  file `0x4224–0x422a`). Jadi download_base = `0x49100000`, tetap,
  bukan dari host.
- `fastboot_init` file `0x2957c` menyimpan `r0` ke global
  download_base VA `0x4843e02c` (file `0x295b6`), menyetel
  max-download `0x8000000` (128 MiB) ke VA `0x4843e028`
  (file `0x2958c`, `0x295ba–0x295be`), mendaftarkan 31 command,
  lalu membuat thread `fastboot` entry file `0x291ad`, stack
  `0x2000`, prioritas `0x10` (file `0x29c4c–0x29c68`).

### 1.4 Penghalang di unit locked/matut

Terbukti dari kode:

1. LK harus jalan. Gejala preloader PID hidup tidak membuktikan
   LK fastboot tercapai.
2. Mode harus sampai sebagai 99 (atau jalur tombol/misc lain yang
   menghasilkan mode fastboot; tidak diaudit di sini).
3. Baterai untuk `download:`/ultraflash harus lolos cek > 3499
   (ditafsirkan mV; lihat §4).
4. Locked mematikan command tulis/boot (dispatcher §2).
5. Meta digerbang auth+forbidden di preloader; fastboot tidak,
   tetapi hasil akhirnya tetap terkunci oleh gerbang LK.

Belum terbukti: titik berhenti unit brick (sebelum LK, saat
init LK, atau sesudahnya), nilai runtime `sec_usbdl_enabled`,
state PayJoy/`disable_fastmeta` unit itu, dan apakah slot LK yang
dimuat preloader adalah slot yang sehat.

---

## 2. Dispatcher fastboot dan gerbang per command

Registrasi command: fungsi file `0x28d44`, entry `0x18` byte:
`+0` next, `+4` prefix, `+8` panjang prefix, `+0xc` argumen
registrasi `r2`, `+0x10` argumen registrasi `r3`, `+0x14` handler.
Publish getvar: file `0x28d80`.

Loop command: thread entry file `0x291ac`.

- Buffer command global BSS sekitar file `0x109d00`; dibaca lewat
  `usb_read` maksimum `0x40` byte (file `0x29216–0x29226`), lalu
  `buf[len] = 0` file `0x29234`. Jadi satu command teks maks
  64 byte terbaca; argumen panjang terpotong di situ.
- Pencocokan prefix memakai panjang entry
  (file `0x29254–0x29264`). Ini prefix match, bukan token utuh:
  command terdaftar adalah prefix; sisa string adalah argumen.
- Handler dipanggil file `0x292b6–0x292c8` dengan
  `r0 = cmd_buf + prefix_len`, `r1 = download_base`,
  `r2 = download_size`.
- Unknown command: file `0x2926c–0x2927a`.

Semantik flag registrasi, dari dispatcher file `0x292a2–0x29328`:

- **`r2` = support-on-security.** Bila `sec_usbdl_enabled()`
  file `0x6d1a4` nonzero dan entry `+0xc == 0`, handler dilewati,
  balasan `not support on security` (string file `0xadfd4`, xref
  file `0x2930c`). Bila sec_usbdl nol, jalur file `0x292f0`
  memanggil fungsi file `0x6d72c` argumen 1; hasilnya menentukan
  apakah cek `r2` dilewati. Label persis `0x6d72c` tentatif
  (tampaknya cek secure-boot/SBC dari tipe konfigurasi).
- **`r3` = need-unlock.** Bila entry `+0x10 == 0`, handler langsung
  jalan. Bila `r3 == 1`, dispatcher memanggil `is_unlocked`
  file `0x70acc` di file `0x292b0`; hasil nol melewati handler,
  balasan akhir `not allowed in locked state`
  (string file `0xadfec`, xref file `0x29320`).
- `is_unlocked` file `0x70acc`: baca lock state lewat file
  `0x23618`, return 1 hanya bila state `== 3`. Kebalikannya
  file `0x70a94`: nonzero bila state `!= 3`.
- `sec_usbdl_enabled` file `0x6d1a4`: tipe konfigurasi global
  `0x11` → 1; `0x22` → cek fungsi file `0x8201c == 1`; `0` → 0;
  nilai lain → log invalid lalu 1. Nilai runtime P661N tidak
  dibuktikan dari LK saja; konteks preloader menyebut DA-verify
  tipe sec `0x11`, jadi dugaan kuat sec_usbdl aktif. Semua vonis
  "lolos security gate" di bawah memakai dugaan itu dan ditandai
  bersyarat pada titik ini. Hanya dua command yang `r2=0`:
  `signature` dan `oem off-mode-charge`.

---

## 3. Tabel command lengkap (31 registrasi)

Semua registrasi di `fastboot_init` file `0x2957c`, diekstrak dari
situs registrasi + GOT handler (GOT base file `0x10536c`).
Tidak ditemukan command terdaftar `upload`, `fetch`, `update`,
`create-logical-partition`, `delete-logical-partition`,
`resize-logical-partition`, `snapshot-update`, atau `gsi`.

| Command | Handler file | r2 security | r3 need-unlock | Locked* |
|---|---:|---:|---:|---|
| `getvar:` | `0x2aac0` | 1 | 0 | jalan |
| `signature` | `0x31a20` | 0 | 1 | mati (unlock + security) |
| `flash:` | `0x33124` | 1 | 1 | mati |
| `erase:` | `0x32d34` | 1 | 1 | mati |
| `oem dump` | `0x32790` | 1 | 0 | **jalan** |
| `oem printk-ratelimit` | `0x2a5c8` | 1 | 0 | jalan |
| `continue` | `0x2a4dc` | 1 | 0 | jalan |
| `reboot` | `0x2ab84` | 1 | 0 | jalan |
| `reboot-bootloader` | `0x2abb4` | 1 | 0 | jalan |
| `reboot-recovery` | `0x2a71c` | 1 | 0 | jalan |
| `reboot-fastboot` | `0x2a758` | 1 | 0 | jalan |
| `download:` | `0x335b8` | 1 | 0 | **jalan** |
| `oem p2u` | `0x2a680` | 1 | 0 | jalan |
| `oem dump_pllk_log` | `0x2a54c` | 1 | 0 | jalan |
| `oem off-mode-charge` | `0x2a7dc` | 0 | 0 | mati bila sec_usbdl aktif |
| `oem key` | `0x338e8` | 1 | 0 | jalan |
| `oem lks` | `0x33944` | 1 | 0 | jalan |
| `boot` | `0x2abec` | 1 | 1 | mati |
| `oem tran_skip_confirm_key` | `0x33cfc` | 1 | 0 | **jalan** |
| `flashing unlock` | `0x339c4` | 1 | 0 | jalan, digerbang internal |
| `flashing lock` | `0x33b78` | 1 | 0 | jalan, digerbang internal |
| `flashing get_unlock_ability` | `0x33864` | 1 | 0 | jalan |
| `oem get_socid` | `0x2a2c8` | 1 | 0 | jalan |
| `oem scp_status` | `0x2a840` | 1 | 0 | jalan |
| `oem scp_log_thru_ap_uart` | `0x2a918` | 1 | 0 | jalan |
| `oem usb2jtag` | `0x2a9ec` | 1 | 0 | jalan |
| `set_active:` | `0x2afe0` | 1 | 0 | **jalan** |
| `oem ultraflash:` | `0x33190` | 1 | 1 | mati |
| `oem ultraflash_en` | `0x332a8` | 1 | 1 | mati |
| `ultraflash:` | `0x33190` | 1 | 1 | mati |
| `oem tran_unlock` | `0x32728` | 1 | 1 | mati |

\* "Jalan/mati" = lolos/tidak lolos dispatcher saat locked,
sebelum cek internal handler. Semua tetap bersyarat LK fastboot
tercapai.

### 3.1 Handler locked yang berarti

**`oem dump` file `0x32790` — baca storage locked.**
Argumen efektif `cmd + len("oem dump") + 1` (jadi bentuk
`oem dump <part>` / `oem dump:<part>`). Allowlist 27 pointer di
file `0xdd090`, disalin `0x6c` byte ke stack, strcmp satu-satu
file `0x32790–0x327c8`. Isi persis (duplikat ditandai):
`expdb`, `lk`, `preloader`, `tranfs`, `boot`, `para`, `tkv`,
`persist`, `tranfs` (dup), `tee`, `logo`, `nvram`, `dtbo`,
`vbmeta`, `vbmeta_system`, `vbmeta_vendor`, `metadata`, `nvdata`,
`seccfg`, `proinfo`, `frp`, `persist` (dup), `spmfw`, `scp`,
`sspm`, `gz`, `vendor_bootmd1img`.
Cocok → log `[tran]: allow dump partition` (string file
`0xb193c`), cek partisi ada, ambil index/offset/ukuran, malloc
`0x1001`, baca per chunk `0x1000` file `0x32834–0x32890`, kirim
raw ke host lewat file `0x29174` di file `0x32862`, selesai OKAY.
Tidak cocok → `[tran]: paritition is not in permission dump`
(string file `0xb1a74`). `misc` dan GPT/`partition` tidak ada di
allowlist. Dari disassembly handler, allowlist adalah gerbang
utama yang terlihat; tidak terlihat cek unlock tambahan.
Vonis: **hidup bersyarat LK, keyakinan tinggi.** Ini permukaan
baca paling sensitif saat locked: `seccfg` (lock state), `frp`
(unlock_allowed), `expdb`, `nvram`/`nvdata`/`persist`/`metadata`,
`vbmeta*`, `dtbo`, `preloader`, `lk`, `tee`, `boot` bisa dibaca
host tanpa unlock — untuk diagnosis brick ini bernilai besar,
untuk keamanan ini lubang desain yang disengaja vendor.

**`set_active:` file `0x2afe0` — ganti slot locked.**
Argumen dibandingkan `_a` (string file `0xaf488`) dan `_b`
(string file `0xaf9d4`); cocok → panggil setter slot file
`0x4b490`; gagal → `set slot a failed!` / `set slot b failed!`;
argumen lain → `command parameter is not allowed!`
(string file `0xaefe4`). Tidak ada cek unlock di handler maupun
dispatcher. Vonis: **hidup bersyarat LK, keyakinan tinggi** untuk
pemanggilan setter; rincian byte misc/bootctrl yang ditulis
`0x4b490` tidak dibedah baris-per-baris. Nilai brick: bila slot
aktif rusak tetapi slot lain utuh, host locked bisa memindah slot
lalu reboot. Batasnya: LK yang sedang jalan berasal dari slot
yang berhasil dimuat preloader; mengganti slot tidak memperbaiki
partisi apa pun.

**`oem tran_skip_confirm_key` file `0x33cfc` — lewati tombol.**
Mengeset flag global = 1, balasan `set skip key OK`
(string file `0xb2638`); sudah set → `already skip`. Di
`flashing unlock` file `0x339c4`, flag itu dicek file
`0x339e8–0x339ec`: bila `== 1`, langsung lompat ke
`Start unlock flow` file `0x33a06`, melewati polling volume key
file `0x339ee–0x33a04`. Vonis: **hidup bersyarat LK, keyakinan
tinggi.** Konfirmasi fisik unlock bisa dimatikan host locked;
yang tersisa adalah gerbang frp + auth (§3.2).

**`download:`** — lihat §4. Hidup locked, isi RAM 128 MiB.

**`getvar:` file `0x2aac0`.** Jalan locked. Variabel dipublish di
init antara lain `version=0.5`, `version-preloader`,
`version-bootloader`, `version-baseband`, `has-slot:` per
partisi, `current-slot`, `slot-count=2`, `slot-successful:a/b`,
`slot-unbootable:a/b`, `slot-retry-count:a/b`, `is-userspace=no`,
`product=p661n_h334`, `secure`, `unlocked`, `serialno`,
`battery-voltage`, `battery-soc-ok`, `hw-revision`,
`erase-block-size`, `logical-block-size`, `variant`,
`max-download-size`, serta `partition-type:`/`partition-size:`
dinamis sekitar file `0x29388`. Handler membalas
`%s: %s` / `GetVar Variable Not found`; tidak terlihat parser
berbahaya dari argumen maks 64 byte. Keyakinan sedang (handler
tidak dibedah sedalam dump/download).

**`continue` file `0x2a4dc`, `reboot` file `0x2ab84`,
`reboot-bootloader` file `0x2abb4`, `reboot-recovery`
file `0x2a71c`, `reboot-fastboot` file `0x2a758`.** Semua jalan
locked. `continue` membersihkan state fastboot lalu boot lanjut
(log `phone will continue boot up after 5s...` pada satu jalur).
`reboot-recovery`/`reboot-fastboot` menulis perintah ke misc
lewat fungsi file `0x236a0` (`recovery_set_fastboot_cmd failed`
bila gagal). Ini tulis misc terbatas dari host locked, bukan
tulis partisi bebas.

**`oem key` file `0x338e8`.** Argumen sesudah prefix+1 harus
persis `0x20` (32) karakter (cmp file `0x338f2`), selain itu
`argument size is wrong`; disalin `0x21` byte ke buffer global
dan di-NUL-kan di byte `0x20` (file `0x33904–0x33922`), log
`key is '%s' and length is %d`. Ini kunci masukan untuk auth
unlock, bukan bypass sendiri.

**`oem lks` file `0x33944`.** Membaca lock state lewat file
`0x6f2fc`, balasan `lks = %d` atau `cannot get lks (ret = 0x%x)`.
Baca saja.

**`oem get_socid` file `0x2a2c8`.** Dump socid ke host
(`dump socid...`/`finish dump`). Baca saja.

**`oem dump_pllk_log` file `0x2a54c`.** Mengirim log preloader/LK
ke host (panggilan file `0x4dee8`/`0x4df14`). Baca saja, berguna
diagnosis.

**`oem printk-ratelimit` file `0x2a5c8`, `oem p2u` file
`0x2a680`.** Argumen ` on`/` off`; menyetel flag/cmdline
(`printk.disable_uart=0/1`, ratelimit on/off, flag p2u global).
Efeknya ke boot berikutnya, bukan tulis storage bebas.

**`oem scp_status` file `0x2a840`, `oem scp_log_thru_ap_uart`
file `0x2a918`, `oem usb2jtag` file `0x2a9ec`.** Argumen on/off;
menyetel flag SCP/UART/JTAG, sebagian minta reboot
(`Plz reboot system to make it applied.`,
`rebooting device for usb2jtag support..`). `usb2jtag` locked
patut dicatat: host bisa mengaktifkan mode JTAG-USB untuk boot
berikutnya tanpa unlock, sejauh handler ini. Apakah JTAG benar
terbuka di hardware sesudah reboot tidak dibuktikan offline.

**`oem off-mode-charge` file `0x2a7dc`.** `r2=0`: mati bila
sec_usbdl aktif (dugaan kuat aktif). Bila sec_usbdl ternyata
nonaktif, handler menyetel flag off-mode-charge. Vonis:
**bersyarat nilai sec_usbdl, keyakinan sedang.**

### 3.2 Unlock/lock/ability

- `flashing get_unlock_ability` file `0x33864`, jalan locked:
  membaca `unlock_allowed` dari akhir `frp` (fungsi file
  `0x33624`: offset = ukuran frp - 4, baca 4 byte), balasan INFO
  `unlock_ability = %d` lalu OKAY; frp tidak ada/gagal → FAIL.
- `flashing unlock` file `0x339c4`, jalan locked di dispatcher:
  1. Tampil layar konfirmasi file `0x33764`; tunggu volume key,
     kecuali flag skip dari `oem tran_skip_confirm_key`
     (file `0x339e8–0x33a04`).
  2. `Start unlock flow`; baca `unlock_allowed` frp file
     `0x33a0e–0x33a14`; log `unlock_allowed = 0x%x`. Nol →
     gagal (`Unlock operation is not allowed` di string set
     handler).
  3. Auth file `0x5ac1c` di file `0x33a5a`; gagal →
     `Unlock auth failed!`. Ini jalur UNLOCK_VFY yang sama
     dengan cek di init LK file `0x28aa` (`[UNLOCK_VFY] Unlock ok`
     string file `0x84708`). Rincian kriptografi auth (kunci dari
     `oem key`, data download) tidak dibedah tuntas di audit ini;
     tidak ditemukan jalan pintas auth di handler unlock selain
     skip tombol.
  4. Sukses → `Unlock auth ok!`, erase lewat file `0x3369c`
     (set_env `unlock_erase`, erase `userdata`, `metadata`,
     `md_udc`, `cache` bila ada), set lock state file `0x6f358`,
     `Unlock Pass...return to fastboot in 3s`.
- `flashing lock` file `0x33b78`: pola sama (layar file
  `0x337f0`, polling key/skip, set lock state file `0x6f358`,
  erase file `0x3369c` pada satu jalur). Mengunci ulang dari
  host locked tidak membantu brick dan bisa menghapus data bila
  state memang unlocked; catat sebagai permukaan destruktif
  bersyarat LK.
- `oem tran_unlock` file `0x32728` **mati locked** (`r3=1`):
  SHA1 argumen (file `0x326d4`), 5 byte pertama digest di-hex
  jadi 10 karakter (file `0x32664`), dibandingkan hardcoded
  `aaeafe6dab` (string file `0xb18dc`, cmp file
  `0x32746–0x32750`). Cocok → set global allow_fastboot VA
  `0x483166d0` = 1 (file `0x3275e–0x3276a`), yang melewati cek
  private `tkv`/`tranfs` di flash/erase. Karena handler sendiri
  need-unlock, truncated-SHA1 40-bit ini **tidak** membuka locked
  state lewat dispatcher yang dibedah. Tetap desain lemah
  bersyarat: sesudah unlock, allow_fastboot bisa dibuka dengan
  pengetahuan 40 bit hash. Audit ini tidak membuat PoC/bruteforce.

---

## 4. Parser `download:`

Wrapper file `0x335b8`: jalur normal memanggil parser file
`0x31a70`; bila ultraflash aktif, jalur file `0x335e8–0x33604`
memanggil file `0x32fd0` lalu parser ultra file `0x3336c`
(ultraflash mati locked, lihat §5.4); kondisi lain bisa tail-call
file `0x330dc` (pengatur publish `max-download-size`).

Parser normal file `0x31a70`:

- Argumen sesudah `download:` diparse hex 64-bit manual
  (tabel cabang file `0x31a8c–0x31aec`; digit file `0x31bb8`,
  upper file `0x31b9e`, lower file `0x31ad0`). Tidak terlihat cek
  overflow selama shift 64-bit; buffer command maks 64 byte
  membatasi digit.
- Sesudah parse, high dword dibuang: file `0x31afa` meng-nol-kan
  `r5`. Ukuran efektif = low 32-bit. Ukuran > 4 GiB tertrunkasi
  modulo 2^32 **sebelum** cek batas.
- Cek baterai file `0x31a58`: fungsi file `0x1bf28` argumen 5,
  hasil harus `> 0xdab` = 3499 (ditafsirkan mV); gagal →
  `low power, need battery charging.` string file `0xb11cc`.
- Cek ukuran file `0x31b1c–0x31b20`: bila max-download
  (`0x8000000`, 128 MiB) < ukuran low32 → `data is too large`
  string file `0xb11f0`.
- Balasan `DATA%08x` string file `0xb1204` (snprintf file
  `0x31b22–0x31b2c`).
- Alamat muat tetap `0x49100000` (caller §1.3), global
  download_base VA `0x4843e02c`, download_size VA `0x4843e024`,
  max_download VA `0x4843e028`. Rentang tulis host:
  `0x49100000 .. 0x49900000` maks.
- download_size di-nol-kan sebelum baca (file `0x31b16`);
  `usb_read(download_base, size)` file `0x31b70–0x31b72`;
  sukses → download_size = ukuran (file `0x31b86`),
  `USB Transmission OK`, OKAY. Gagal → `Read USB error`, state
  fastboot disetel 3 (file `0x31c08–0x31c12`) yang membuat
  usb_read/write berikutnya langsung gagal.

`usb_read` file `0x28e64`: chunk maks `0x4000` byte
(file `0x28ec8–0x28ed2`), request `{buf, len, callback}` di-queue
ke USB stack file `0x528e4`, tunggu file `0x24430`; panjang
aktual dibaca dari request `+4` file `0x28eb4`, loop mengurangi
sisa dan memajukan pointer; aktual != chunk diminta → berhenti,
return total. Bila aktual > chunk, sisa bisa underflow tetapi
cabang keluar; overflow fisik bergantung USB stack/DMA yang
menulis melebihi panjang terprogram. Itu kelas kepercayaan count
hardware, **belum diaudit, bukan celah terbukti**.

Vonis download locked: **hidup bersyarat LK, keyakinan tinggi.**
Host mengisi sampai 128 MiB data arbitrer di alamat tetap.
Trunkasi 64→32 bit ada, tetapi cek max sesudah trunkasi menutup
overflow ukuran terhadap batas 128 MiB yang dinyatakan. Tidak ada
eksekusi/flash langsung dari download; konsumen buffer
(`flash:`, `boot`, ultraflash) semuanya need-unlock. Nilai
locked-nya hanya sebagai staging yang tidak bisa dipakai, kecuali
digabung permukaan lain yang tidak ditemukan di audit ini.

---

## 5. Flash/erase/boot/ultraflash (mati locked, dirinci untuk vonis bersyarat)

Semua jalur di §5 need-unlock di dispatcher. Rincian ini untuk
menilai apa yang terbuka **sesudah** unlock dan apakah ada parser
image yang bocor ke locked lewat jalan lain. Tidak ditemukan
jalan lain itu.

### 5.1 Flash

Wrapper `flash:` file `0x33124`: cek global ultraflash; jalur
normal memanggil file `0x32c40`; ultraflash aktif → file
`0x32fd0`; flag lain → tail-call file `0x330dc`.
File `0x32c40` menangani `singlebootloader` (string file
`0xb1b0c`): cek magic/count (`NOT UNI_BOOTLOADER_MAGIC OR COUNT
OVERFLOW.` bila count > `0x250` atau ukuran tidak wajar,
file `0x32c7c–0x32c92`), lalu per sub-image memanggil core file
`0x32934`. Nama sub-image yang terlihat: `lk`, `tee1`/`tee2`,
`logo`/`LOGO`, `atf`/`ATF`, `preloader`/`PRELOADER`, satu string
file `0xbbeb0` belum diidentifikasi.

Core tulis partisi file `0x32934` (`r0=part`, `r1=download_base`,
`r2=download_size`):

- Ukuran nol langsung cabang file `0x32946–0x32948`.
- Partisi private `tkv` (string file `0x84740`) dan `tranfs`
  (string file `0xb1aa4`): bila allow_fastboot nonzero, cek
  dilewati + log `Include transsion flag allow to fastboot!!!`
  (file `0x3295e–0x32974`); nol →
  `private partition '%s' forbidden to fastboot`.
- Header sub-image singlebootloader: ukuran di `+4`, align 16
  lalu + `0x200` (file `0x32a06–0x32a12`); sisa download kurang →
  `not enough remaining length`.
- Permission per partisi lewat file `0x70b08`
  (file `0x32a1c–0x32a26`); gagal →
  `failed to get download permission for partition '%s'` atau
  `download for partition '%s' is not allowed`. Fungsi `0x70b08`
  sendiri tipis: set `*out=1`, panggil file `0x18784`/`0x18808`,
  dan pada satu jalur set `*out=0` + error `0x2014` lewat file
  `0x70bac`. Semantik penuh permission (tabel partisi di
  `0x18784`/`0x18808`) tidak dibedah tuntas.
- Sebelum tulis, file `0x324c8` dipanggil file `0x32a52`.
  Wilayah itu memuat cek nama `zimage`/`ramdisk`, batas
  `0x3400000` file `0x32518`, dan SHA1 file `0x32664–0x3271c`.
  Ini tampak seperti penyesuaian kernel/ramdisk + hash untuk
  keperluan tertentu, **bukan** verifikasi tanda tangan image
  yang terbukti. Jangan klaim sebagai verifikasi AVB.
- Magic sparse `0xed26ff3a` di awal image → sparse flash file
  `0x32014` (file `0x32a5c–0x32a80`); selain itu raw flash file
  `0x31c8c`.

Raw flash file `0x31c8c`:

- Nama khusus `partition` (string file `0xb1264`) dan
  `auth_cert` (string file `0xb12b4`) punya jalur sendiri.
- `boot`/`boot_a`/`boot_b` dicek magic `ANDROID!`
  (string file `0x85454`, file `0x31d76–0x31da6`); gagal →
  `image is not a boot image`.
- Ukuran image dibandingkan ukuran partisi 64-bit
  (file `0x31dc4–0x31dde`); terlalu besar → `size too large`.
- Jalur CERT: parse cert file `0x2b4c0` di file `0x31eee`, gagal
  → `CERT file format is invalid.`; tulis CERT head block dan
  CERT file `0x31f34–0x31f9c`.
- Flash preloader bisa ditolak `flash preloader is not permitted.`
  (string file `0xb1418`, cabang file `0x31f1c–0x31f32`),
  bergantung atribut storage/partisi.
- `flash is write protected.` string file `0xb1304`, cabang
  file `0x31f9e`.
- **Tidak terlihat verifikasi AVB/vbmeta pada flash raw biasa**
  dalam potongan yang dibedah: yang ada magic boot, ukuran
  partisi, permission, private, CERT untuk partisi tertentu.
  Itu masuk akal untuk fastboot unlocked (verifikasi AVB terjadi
  saat boot, §6), tetapi vonis "tanpa AVB sama sekali di flash"
  dibatasi pada jalur yang dibedah; fungsi permission/cert tidak
  ditelusuri sampai daun.

Sparse flash file `0x32014`:

- Header standar: magic, major/minor, file_hdr_sz, chunk_hdr_sz,
  blk_sz, total_blks, total_chunks (log file `0x320a8–0x320fe`).
- Span `blk_sz * total_blks` dihitung 64-bit
  (file `0x32066–0x32090`), dibandingkan ukuran partisi;
  overflow/terlalu besar → `sparse image size span overflow.`
  string file `0xb14e8`.
- `file_hdr_sz` dibandingkan download_size
  (file `0x32094–0x32098`); lebih besar → `sparse image header
  invalid.`
- Loop chunk mulai file `0x32136`: chunk blocks vs sisa
  total_blks (`sparse chunk blocks bigger than total blocks.`),
  span chunk vs partisi 64-bit file `0x32174–0x32194`
  (`sparse chunk size overflow.` / `sparse chunk size is too
  big.`), tipe `0xCAC1..0xCAC4` file `0x321a2–0x321b2`
  (unknown → `Unknown chunk type`), RAW chunk_sz harus persis
  chunk_hdr_sz + blocks*blk_sz (file `0x322e0–0x322ea`), FILL
  harus chunk_hdr_sz+4 (file `0x3223a–0x32244`), DONT_CARE harus
  chunk_hdr_sz (file `0x321ba–0x321c0`); akhir: wrote blocks
  harus sama total_blks (file `0x32200–0x32218`).
- **Cacat bounds (terbukti di kode, hanya sesudah unlock):**
  sesudah cek `file_hdr_sz <= download_size`, download_size
  tidak dipakai lagi di loop chunk (registernya ditimpa
  total_chunks di file `0x3210e`). Pointer chunk `fp` maju
  sebesar chunk_sz dan data RAW dibaca dari pointer itu untuk
  ditulis ke partisi, tanpa cek `fp + chunk_sz <=
  download_base + download_size`. Header/chunk yang mengklaim
  data melebihi yang di-download akan membaca RAM sesudah buffer
  download dan menuliskannya ke partisi, atau fault. Demikian
  pula field header di `+0xc..+0x14` dibaca sebelum cek
  file_hdr_sz, jadi download sangat kecil yang hanya memuat
  magic bisa membuat parser membaca field dari RAM lama.
  Dampak: baca RAM ke storage/crash oleh host **yang sudah
  unlock** — bukan jalur locked, bukan bypass. Keyakinan tinggi
  untuk ketiadaan cek di fungsi ini; perilaku fisik tidak diuji.

### 5.2 Erase

Handler file `0x32d34`: cek private `tkv`/`tranfs` + allow_fastboot
sama seperti flash; jalur `auth_cert` baca cert partition
(`cannot read cert partition.`), update/erase CERT head block
32K (`Erase CERT: At[0x%llx] Len[32K]`); permission format lewat
file `0x70b34` (`failed to get format permission for partition
'%s'` / `format for partition '%s' is not allowed`);
`Partition table doesn't exist`, `Cannot get preloader partition
in GPT`, `Erase error.` Mati locked di dispatcher.

### 5.3 Boot

Handler `boot` file `0x2abec`, need-unlock. Memparse header
Android boot image dari download_base: log magic/kernel
size/kernel addr/rootfs size/page size (file
`0x2ac2c–0x2ac66`); page-size wajib diisi
(`Please specify the storage page-size in the boot header!`);
cek kernel/ramdisk address di dalam memori, tidak overlap LK
(`invalid kernel address: overlap with lk`), tidak overlap
download image (`0x49100000` region, file `0x2ad4a–0x2ad7e`),
kernel/ramdisk tidak saling overlap, `incomplete bootimage`
bila ukuran melebihi download. Lolos → cmdline tambahan
(`lcm=`, `fps=`, `vram=`), OKAY, lalu boot linux.
Tidak terlihat verifikasi AVB di handler `boot` sendiri dalam
potongan yang dibedah; gerbangnya adalah need-unlock di
dispatcher. Mati locked.

### 5.4 Ultraflash

- `oem ultraflash_en` file `0x332a8`, need-unlock: argumen
  on/off, set/kosongkan global ultraflash, log
  `Enable ultra-flash.` / `Disable ultra-flash.` /
  `Current ultra-flash setting:%s`.
- `oem ultraflash:`/`ultraflash:` file `0x33190`, need-unlock:
  ultraflash mati → `Ultra-flash Disabled. [%s]`; argumen kosong
  → `ultra flash arg is null.`; nama partisi dipisah `#`
  (file `0x331d6–0x331de`), panjang > `0x1f` → `name too long.`,
  disalin maks `0x1f` + NUL di byte `0x1f`
  (file `0x331e0–0x3320e`), lalu file `0x330dc`.
- File `0x330dc`: bila global ultraflash-state nol dan argumen
  nonzero, publish `max-download-size` menjadi string
  `0x200000000` (8 GiB, file `0x330fc–0x33106`); selain itu
  membaca publish lama. Ini hanya string getvar; parser ultra
  yang menentukan batas nyata.
- Parser download ultra file `0x3336c`: parse hex 64-bit,
  balasan `DATA%08llx` string file `0xb1eb0`, cek baterai sama,
  ambil nama partisi global + ukuran partisi, log
  `download part_name[%s] base_addr[0x%llx] part_max_sz[0x%llx]
  down_len [0x%llx]`, streaming tulis lewat file `0x2d4c4`
  di file `0x334c8` (thread `write_storage_proc`). Bounds
  streaming persis di `0x2d4c4` tidak dibedah tuntas.
- Semua ultraflash need-unlock: **mati locked**, termasuk
  pengaktifannya. Jadi `download:` locked tidak bisa dialihkan
  ke streaming partisi lewat ultraflash.

### 5.5 Signature

Handler file `0x31a20` hanya membalas
`Signature command not supported` (string file `0xb11ac`).
Need-unlock + `r2=0`. Mati ganda saat locked/security.

---

## 6. Meta mode, AVB, dtbo — input host?

### 6.1 Meta

- Gerbang host ada di preloader: `METAMETA` + tran_meta_auth
  12+16 B + forbidden (§1.1). Tanpa auth itu, mode 1 tidak
  dipilih host.
- Di LK tidak ditemukan tabel command meta host seperti fastboot.
  Yang ada: penerimaan mode/meta-info (§1.2), meta com type/id
  dari boot-arg (file `0x3fc4–0x4016`), cmdline
  `androidboot.meta_log_disable=1/0` (string file
  `0xad884`/`0xad8a4`), dan string
  `/system_ext/etc/init/hw/meta_init.system.rc` yang menunjuk
  meta userspace di Android.
- Kesimpulan: LK meneruskan ke kernel/meta userspace; parser
  perintah meta (NV/calibration) bukan di LK ini. Vonis:
  **meta LK = bersyarat auth preloader + LK/kernel jalan;
  parser meta host di LK mati/tidak ada, keyakinan sedang-tinggi**
  (ketiadaan tabel command dibuktikan dari registrasi fastboot
  lengkap + string/xref meta yang terkumpul, bukan dari
  pembacaan setiap fungsi LK).
- `disable_fastmeta` dari proinfo (§1.2) bisa menjadi gerbang
  tambahan; efek persis belum tuntas.

### 6.2 AVB/vbmeta

- libavb utuh di LK: string path `platform/common/avb/libavb/...`
  file `0xc24e4–0xc5330`, kode sekitar file `0x5c000–0x62264`;
  ops `avb_hal_verify_public_key`,
  `avb_hal_validate_public_key_for_partition`, rollback index
  OTP, lock_state, `oem_avb_key`, `vbmeta_avb_key`.
- Wrapper AVB file `0x6299a–0x63608`: log
  `[avb] img_auth_required = %d` (string file `0xc54c4`, xref
  file `0x629aa`), `[avb] invalid boot image type`, suffix slot,
  verification state, extract, cmdline
  `androidboot.vbmeta.hash_alg`, min_ver/OTP update, persist
  vbmeta digest, baca `seccfg` untuk lock state
  (file `0x62a82`, `0x62e2c`).
- Input normal: partisi storage saat boot normal/recovery.
  Host locked hanya bisa menyentuh AVB lewat:
  1. `flash:` vbmeta/boot — mati locked;
  2. `boot` image download — mati locked;
  3. `set_active:` + reboot — memilih slot lain yang sudah ada,
     AVB tetap memverifikasi slot itu saat boot;
  4. `oem dump vbmeta*` — baca saja.
- Vonis: **parser AVB dengan input host langsung mati saat
  locked, keyakinan tinggi.** AVB tetap gerbang boot sesudah
  set_active/reboot; mengganti slot tidak melewati AVB.

### 6.3 dtbo

- `parse_dtbo_tbl` (string file `0xaf474`), kode sekitar file
  `0x2c58e`: cek magic dt_table_header
  (`[dtbo_offset]dt_table_header magic is not correct:0x%x`),
  `dt_entry_cnt is out of bound: %u, max:%u` (string file
  `0xaf8a4`), index >= num_of_dtbo disetel 0
  (`Error: dtbo_entry_idx %d >= num_of_dtbo %d.` /
  `Set dtbo_entry_idx to 0 for error handling!` file
  `0x2c50a–0x2c514`).
- Load dtbo by name file `0x2c630` dst: baca partisi
  `dtbo_a`/`dtbo` (string file `0xaf488`/`0xaf48c`), verifikasi
  cert SBC (`[SBC] image %s cert vfy pass`, panggilan file
  `0x6d9c4` di file `0x2c724`; `[SBC] %s vfy pass` file
  `0x2c7ca–0x2c7e0`), cap `dtbo_total_len` cmp `0x8000000`
  file `0x2c79c–0x2c7a0`, cap overlay cmp `0x80000` file
  `0x2c804–0x2c808`, lalu FDT overlay.
- ODM dtbo dan FDT overlay (dconfig cert verify, FDT magic,
  merged size vs DTB_MAX_SIZE) ada di wilayah file
  `0x2bd48–0x2ca70`.
- Input normal: partisi dtbo storage, sesudah verifikasi cert.
  Host locked: `flash:` dtbo mati, `boot` mati, `oem dump dtbo`
  baca saja, `set_active:` hanya memilih slot.
- Vonis: **parser dtbo input host langsung mati saat locked,
  keyakinan tinggi.** Parser dtbo tetap permukaan boot dari
  storage; audit bounds dtbo baris-per-baris di luar cakupan
  sudut ini.

---

## 7. Vonis per permukaan

| # | Permukaan | Vonis | Keyakinan | Bukti kunci |
|---|---|---|---|---|
| 1 | Pilih FASTBOOT di preloader | Hidup (mode saja) | Tinggi | preloader VA `0x22a854`, mode 99 @ `0x22aba4`, tanpa auth terlihat |
| 2 | LK fastboot tercapai di unit brick | **Bersyarat, belum terbukti** | Rendah untuk unit brick | LK harus jalan; thread file `0x291ad` |
| 3 | Dispatcher gerbang unlock | Mati untuk need-unlock saat locked | Tinggi | file `0x292ac–0x292c8`, `is_unlocked` `0x70acc`, balasan `0xadfec` |
| 4 | Gerbang security `r2` | Bersyarat nilai sec_usbdl; dugaan aktif | Sedang | file `0x292a2–0x29310`, `0x6d1a4` |
| 5 | `download:` locked | Hidup bersyarat LK | Tinggi | handler `0x335b8`, parser `0x31a70`, base `0x49100000`, max 128 MiB |
| 6 | `oem dump` locked | Hidup bersyarat LK | Tinggi | handler `0x32790`, allowlist file `0xdd090` |
| 7 | `set_active:` locked | Hidup bersyarat LK | Tinggi | handler `0x2afe0`, setter `0x4b490` |
| 8 | `flash:`/`erase:` locked | Mati | Tinggi | registrasi `r3=1`, dispatcher |
| 9 | `boot` locked | Mati | Tinggi | handler `0x2abec`, `r3=1` |
| 10 | Ultraflash locked | Mati | Tinggi | handler `0x33190`/`0x332a8`, `r3=1` |
| 11 | `oem tran_unlock` locked | Mati | Tinggi | handler `0x32728`, `r3=1`, hardcoded `aaeafe6dab` file `0xb18dc` |
| 12 | `flashing unlock` locked | Bersyarat frp+auth; tombol bisa di-skip host | Tinggi | handler `0x339c4`, skip `0x33cfc`, auth `0x5ac1c`, frp `0x33624` |
| 13 | Getvar/socid/lks/log locked | Hidup bersyarat LK, baca saja | Tinggi-sedang | handler `0x2aac0`/`0x2a2c8`/`0x33944`/`0x2a54c` |
| 14 | Reboot/continue locked | Hidup bersyarat LK | Tinggi | handler `0x2a4dc`/`0x2ab84`/`0x2abb4`/`0x2a71c`/`0x2a758` |
| 15 | Flag locked (printk/p2u/scp/usb2jtag/key) | Hidup bersyarat LK | Sedang-tinggi | handler `0x2a5c8`/`0x2a680`/`0x2a840`/`0x2a918`/`0x2a9ec`/`0x338e8` |
| 16 | `oem off-mode-charge` | Bersyarat sec_usbdl | Sedang | handler `0x2a7dc`, `r2=0` |
| 17 | Meta parser di LK | Tidak ada/mati; gerbang di preloader | Sedang-tinggi | mode accept `0x23638`, meta com `0x3fc4`, tran_meta_auth preloader |
| 18 | AVB input host locked | Mati | Tinggi | wrapper `0x6299a`, jalur host need-unlock |
| 19 | dtbo input host locked | Mati | Tinggi | parse `0x2c58e`, load+cert `0x2c630`, jalur host need-unlock |
| 20 | Sparse bounds | Cacat nyata, hanya sesudah unlock | Tinggi (kode) | sparse `0x32014`, tiada cek sisa download_size di loop chunk |
| 21 | USB actual-count overflow | Belum terbukti | Rendah | `usb_read` `0x28e64`, kepercayaan count HW |
| 22 | PayJoy mematikan fastboot | Belum tuntas | Sedang | flag `0x23fc0`, frp byte `0x24044`, log file `0xad924`, init tetap terpanggil `0x2881c` |

## 8. Lubang cakupan audit ini

- Nilai runtime `sec_usbdl_enabled`, lock state, PayJoy,
  `disable_fastmeta`, dan titik berhenti unit brick: tidak bisa
  dibuktikan offline dari LK slot B ini.
- Auth unlock file `0x5ac1c` (UNLOCK_VFY) tidak dibedah
  kriptografinya; vonis hanya "tidak ada jalan pintas terlihat
  di handler unlock selain skip tombol".
- Permission partisi file `0x18784`/`0x18808`, CERT file
  `0x2b4c0`, streaming ultraflash file `0x2d4c4`, setter slot
  file `0x4b490`, dan USB stack file `0x528e4` tidak dibedah
  sampai daun.
- AVB/dtbo bounds baris-per-baris di luar cakupan; yang dinilai
  hanya keterjangkauan input host.
- LK yang dibedah slot B build ini; slot A/build lain bisa
  berbeda. vbmeta dump yang ada hanya 4.096 B, tidak dipakai
  untuk vonis AVB di sini.
- Semua vonis "hidup" berarti hidup **bila LK fastboot
  tercapai**. Untuk unit matut, gerbang itu belum lolos bukti.

## 9. Implikasi untuk kasus brick (tanpa uji perangkat)

1. Kalau suatu saat unit menunjukkan fastboot LK, permukaan
   locked yang paling bernilai adalah `oem dump` (baca
   `expdb`/`seccfg`/`frp`/`vbmeta*`/`preloader`/`lk` untuk
   diagnosis), `getvar: all`-setara variabel yang dipublish,
   `flashing get_unlock_ability`, `oem lks`, `oem dump_pllk_log`,
   dan `set_active:` + reboot bila slot lain diduga utuh.
2. `download:` locked tidak membuka flash/boot; jangan berharap
   staging image bisa dieksekusi locked.
3. `flashing unlock` tetap butuh unlock_allowed + auth walaupun
   tombol bisa di-skip; skip-key bukan bypass unlock.
4. Meta bukan jalan pintas LK; gerbang auth-nya di preloader.
5. Prioritas bukti lapangan tetap: apakah LK tercapai sama
   sekali di unit brick. Tanpa itu, seluruh permukaan LK ini
   bersyarat.
