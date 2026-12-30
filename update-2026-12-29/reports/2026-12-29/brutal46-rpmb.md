# Brutal46 — RPMB pra-SLA DA1: clear write-protect persisten, kunci, handler host (P661N MT6833)

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/kirim/beli/login, unit brick anonim.
Bahan: `MT6833_2.bin` 771.152 B sha256 dihitung ulang
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`
(DA1 file `0x39DC` len `0x51A18` VA `0x200000`; DA2 file
`0x553F4` len `0x6705C`, offset = offset region);
kontainer 2023 `MT6833_1.bin` sha256
`3d3b463eba3a01d7e97d674c9c5ba25aeebc0331d0d5e65db2a42e4d9e23ad91`
(DA1 `0x39DC`/`0x516F8`, DA2 `0x550D4`/`0x65D9C`).
Acuan brutal45 (platform_init), brutal42 §5.4, brutal27
(registry DA1), brutal26/29 (DA2/2023). Semua offset di
bawah disassembly Capstone Thumb sendiri run ini.
Fakta = kode; inferensi standar UFS/RPMB ditandai.

**VONIS: clear-WP RPMB adalah tulis persisten
pra-SLA nyata dan tak bersyarat host, tapi ia
severity/efek-samping sesi, BUKAN jalur
storage/unbrick.** (1) Setiap `platform_init` DA1
yang lolos init UFS menjalankan
`ufs_clr_write_protect 0x2088B8` untuk BOOT1, BOOT2,
USER berurutan, wp_type 4, argumen tetap, tanpa
input host, return hanya dilog — jalur wp_type 4
tidak membaca conf-block dulu, jadi tulis
terauntentikasi RPMB (counter+1 per partisi yang
sukses) diulang tiap sesi walau WP sudah bersih
(§1). (2) Host pra-SLA tidak bisa baca/tulis RPMB
lewat handler mana pun: DA1-2024 tidak punya handler
RPMB/storage-r/w (brutal27, 20 handler hidup);
satu-satunya ekstra 2023 `0x40010`
check_rpmb_key_status hanya query status 4 B dan
pada UFS ioctl-nya bahkan jatuh ke error (§3);
DA2 pra-SLA 7 entri identik kedua generasi tanpa
RPMB (brutal26/29). Fungsi RPMB data-read/write dan
program-key tidak ada di DA1/DA2 — string-nya yatim
tanpa xref pool (§3.3). (3) Kunci RPMB tidak datang
dari host/proinfo/frp: HMAC memakai kunci turunan
seclib label `"RPMB KEY"` (`0x238924→0x238C0C`),
dihapus dari RAM sesudah pakai; `frp` tidak ada
sebagai string di DA1/DA2, `proinfo` hanya dibaca
internal `set_atm_mode` (§2). (4) Risiko sesi:
pembakaran write-counter RPMB berulang (maks 3
tulis DA1 + 3 lagi di init DA2), WP LU tertinggal
terbuka persisten bila sesi putus sesudah DA1, dan
kegagalan clear yang ditelan diam-diam — tapi tanpa
primitif tulis storage pra-SLA, WP terbuka tidak
memberi host apa pun yang bisa dipakai; pasca-SLA
flash penuh sudah tersedia tanpa ini. p(sesi)/g/B
tidak digeser; yang berubah hanya label sesi DA1:
**tidak read-only**.

## 1. Fungsi persis, syarat, argumen, yang berubah persisten

Rantai (DA1-2024; DA2-2024 padanan persis di
`0xFC94→0xFB78→0xFAF0`, dipanggil init DA2
`0xFDBE` sesudah registrasi blkdev — jadi clear
diulang di DA2 sebelum/pada init-nya sendiri):

- Pemanggil tunggal DA1: wrapper init UFS
  `0x20895C`, call `0x2089E2 bl 0x2088B8`, hanya
  sesudah probe `0x206B90` sukses dan blkdev
  terdaftar; return hanya dilog (`0x2089E2–F6`,
  brutal42/45). Syarat satu-satunya: strap UFS +
  init UFS sukses. Env/host tidak mengendalikan
  isi, urutan, atau bisa-tidaknya.
- `ufs_clr_write_protect 0x2088B8`: tiga call
  `0x20879C` dengan `(r0=0, r1=partisi 1/2/3,
  r2=0 blknr, r3=0 blkcnt, stack wp_type=4)`
  (`0x2088BA–916`); gagal pertama menghentikan
  sisanya, return error itu yang dilog pemanggil.
  String gagal per partisi pool `0x20891C–28` =
  `Clear UFS_LU_BOOT1/BOOT2/USER write protect
  fail` (`0x240624/0x240651/0x24067E`), nama fungsi
  pool `0x208928` = `ufs_clr_write_protect`
  (`0x24FED9`).
- `0x20879C` (log-name `ufs_set_write_protect`,
  pool `0x20889C`=`0x24FB67`) adalah dispatcher
  wp_type: 1/2 → `rpmb_ufs_set_wp 0x20838C`
  (baca conf, ubah entri, tulis); 3 → return 0
  tanpa tulis (`0x20883A–50`); **4 → `0x208714`
  clear langsung** (`0x208852–5A`); lain/partition
  tak dikenal → error `0x28`/log. Jadi jalur init
  tidak pernah membaca conf-block yang ada.
- `0x208714`: nol-kan nonce 16 B (`0x207D30`
  menimpa `0x275200`, pool `0x207D54`), frame
  `0x275100` byte[1]=`0x10`, baca write-counter
  `rpmb_authen_read_counter 0x208110` (2 exec-cmd
  5 dtk, brutal42), lalu
  `rpmb_authen_secure_write_protect_conf_block_write
  0x207DD0` (3 exec-cmd: write, result-read,
  result-response; frame request type `0x600` di
  `+0x1FE`, respons type 6 dicek `0x207F9A–A0`,
  result `&0x7F` dicek, bit expired dicek
  `0x207FE2–F6`, MAC respons diverifikasi, counter
  respons harus counter-lama+1 `0x20805E–68`).

Isi conf-block yang ditulis (`0x207DD0`,
`0x207E2C–EAC`, buffer `0x275100` 0x200 B di-nol-kan
dulu): byte[0]=partisi−1, byte[1]=`0x10`,
entri di `+0x10` = 0 untuk wp_type 4 (bandingkan
wp_type lain: `(wp_type<<1)|1`, `0x207E84–8A` —
inferensi: bit enable + tipe WP), field
blknr/blkcnt di `+0x18/+0x1C` di-nol-kan untuk
BOOT1/2; untuk USER (partisi 3) byte[1] tetap
`0x10` lewat jalur `(sb+1)<<4` dengan sb=0 dan
field `+0x18/+0x1C` diisi rev dari argumen
counter-pointer/nilai — apa adanya dari kode,
semantik field inferensi. Yang persisten di
perangkat (inferensi standar UFS SWP): entri
Secure-WP conf-block di RPMB LU untuk LU itu
menjadi WP-mati, dan write-counter RPMB naik 1
per tulis sukses. Tidak ada tulis ke isi
BOOT1/BOOT2/USER, GPT, atau partisi mana pun di
rantai ini; yang dibuka adalah proteksinya, bukan
isinya. DA1-2023 punya fungsi yang sama (string
pool xref `0x208868`, handler ekstra §3.2 satu-
satunya beda permukaan).

## 2. Kunci RPMB, proinfo, frp

- MAC frame: `rpmb_hmac 0x2380B0` (dipanggil
  `0x207EE0/0x208006` write, `0x20829A` counter,
  `0x208520` conf-read) memeriksa request-type
  frame (`+0x11A`: 2, 4–7, `0x200`, `0x400`,
  `0x700` lolos), lalu kunci 32 B dari
  `0x238924(0, buf, 0x20)` (`0x23817E`), HMAC-SHA256
  `0x237FB4`, kunci di-nol-kan sesudahnya
  (`0x2381C4–CA` atas buffer global `0x277384`).
- `0x238924` = key-derive seclib: label pool
  `0x2389E8–F4` = `0x200A64 "RPMB KEY"` + potongan
  label turunan, call `0x238C0C`, gagal → buffer
  kunci di-nol-kan + log `key_derive fails(0x%x)`
  (`0x24F788`). Kunci tidak dibaca dari storage,
  tidak diterima dari host, tidak ditampilkan.
  Konsekuensi: clear hanya sukses bila kunci
  turunan cocok dengan kunci yang terprogram di
  RPMB perangkat; bila kunci RPMB belum terprogram
  atau beda (mis. board/UFS gantian), read-counter
  gagal MAC → clear gagal → dilog saja, init tetap
  sukses, sesi lanjut. Offline tidak bisa tahu
  keadaan kunci unit anonim.
- `proinfo`: satu-satunya xref DA1 pool
  `0x204C38` di `set_atm_mode 0x204BBC` (caller
  tunggal `0x237EFA`, seclib) — cari partisi,
  baca 8 B di offset partisi+`0x15E` lewat
  storage-ops. Bukan sumber kunci RPMB, bukan
  handler host. DA2 pool `0xBCDC/0x66414` kelas
  sama. `frp`: nol string di DA1/DA2 kedua
  generasi (scan run ini). Kaitan FRP/RPMB yang
  dikenal dari Android (token FRP di RPMB) tidak
  disentuh DA sama sekali: tidak ada baca/tulis
  data RPMB (§3.3), jadi clear-WP tidak menghapus,
  membaca, atau melemahkan data FRP — hanya entri
  WP LU di conf-block yang sama-sama di RPMB LU.

## 3. Bisakah host pra-SLA baca/tulis RPMB?

### 3.1 DA1-2024 — tidak

Registry 22 entri/20 handler hidup (brutal27):
get-info (emmc/ufs/ram/chip/usb), version,
packet-length, init_dram, ram_test,
sram_write_test, life_cycle, set_reset_key,
shutdown, boot_to. Nol handler storage read/write,
nol RPMB, nol register. Satu-satunya jalan host
menyentuh RPMB adalah tidak langsung dan tak
terkendali: memicu sesi DA1 itu sendiri
(platform_init §1). Host tidak bisa memilih
partisi, wp_type, blknr/blkcnt, isi conf, atau
mengulang clear dalam satu sesi — clear jalan
sekali per init, sebelum notify SYNC/dispatcher.

### 3.2 DA1-2023 `0x40010` — baca-status, dan di UFS error

Handler `0x202E68 devc_check_rpmb_key_status`:
storage-type dari `0x204A8C`, struct stack
`{0x11,0}`, call storage-ops `+0x10`
(`[0x238ED0+0x10]=0x201FB5`) dengan
`(type, 8, 0, 0, &struct, 4, 0)`, kirim 4 B
struct, return status ops. Wrapper `0x201FB4`
memilih ops UFS (type `0x30`, base `0x238EF4`,
ioctl `0x208CC1`) atau eMMC (type 1/2, base
`0x238F14`, ioctl `0x20AB11`), cmd diteruskan = 8.
Di ioctl UFS `0x208CC0` cmd 8 jatuh default error
(TBB `0x208CE0`, cmd 1–0x12; cmd `0x11` yang
menyetel field hba `+0x12C` tidak terjangkau dari
handler ini karena cmd tetap 8 dan struct[0]=`0x11`
bukan cmd). Di eMMC cmd 8 menulis `0x11` ke struct
keluaran dan return 0 (`0x20AB84–88`) — konstanta,
bukan bacaan RPMB. Jadi bahkan di 2023 handler ini
tidak membaca counter/conf/data dan tidak menulis
apa pun; nilai informasinya nol di UFS, dan ia
dihapus di 2024. Koreksi label lama "query status
RPMB": yang fakta hanya nama handler + struct
`0x11`; tidak ada transaksi RPMB di bawahnya pada
kedua cabang storage.

### 3.3 Fungsi RPMB lain — tidak ada yang terjangkau host

Inventaris fungsi RPMB DA1-2024 dari xref BL run
ini: read-counter `0x208110` (3 caller: set-WP,
clear, conf-read), SWP-conf-write `0x207DD0`
(2 caller), SWP-conf-read+check di dalam
`rpmb_ufs_set_wp 0x20838C` (caller hanya
dispatcher wp_type 1/2, yang caller-nya hanya
clear-loop wp_type 4 — jadi set-WP tidak pernah
jalan di init), clear `0x208714` (1 caller),
dispatcher `0x20879C` (3 caller, semua clear-loop).
Program-key dan data-read/write: string
`authen_key pointer NULL 0x240067`,
`Authentication Key Program Success 0x2402A5`,
`RPMB Key has been written! 0x240231` nol xref
pool (scan step-2 run ini) di DA1 maupun DA2 —
fungsi tidak terkompilasi/terjangkau, string yatim
library. Frame-type yang benar-benar dibangun:
counter `0x200`, SWP-write `0x600`, SWP-read
`0x700`; tidak ada frame data `0x300/0x400`.
DA2: pra-SLA 7 entri tanpa RPMB (brutal26);
`0x40010` DA2-2023 hanya pasca-SLA (brutal29);
clear-WP DA2 jalan di init DA2 sendiri (`0xFDBE`),
bukan perintah host. Pasca-SLA host memang bisa
flash penuh — RPMB tidak menambah apa pun di sana.

## 4. Risiko sesi DA1 + severity vs jalur

1. **Sesi DA1 tidak read-only.** Sekali init UFS
   lolos: maks 3 tulis RPMB terauntentikasi
   (BOOT1/2/USER), berhenti di gagal pertama.
   Ditambah init DA2: maks 3 lagi. Ini di luar
   configure-LU brutal43 sebagai tulis persisten
   kedua/ketiga di init biasa (brutal45 §3.4).
2. **Write-counter terbakar tiap sesi** walau WP
   sudah bersih, karena jalur wp_type 4 tidak
   membaca conf dulu. Counter RPMB berhingga
   (kode memeriksa bit expired, `0x207FE2`); batas
   numerik perangkat tidak dibaca offline, jadi
   tidak diberi angka — tapi sesi DA1 berulang
   tanpa hasil (mis. uji g berulang) menghabiskan
   counter yang sama yang dibutuhkan operasi RPMB
   sah lain, dan counter habis = tulis RPMB sah
   berikutnya gagal permanen (inferensi standar).
   Ini risiko nyata terbesar sudut ini, arahnya
   merusak, bukan membuka.
3. **WP tertinggal terbuka.** Bila sesi putus
   sesudah DA1 (gagal SLA, timeout, power-cycle),
   entri WP LU tetap 0 persisten sampai ada yang
   menyetelnya lagi; DA sendiri tidak pernah
   menyetel WP di jalur init. Siapa yang menyetel
   ulang di boot normal (LK/Android) tidak dibaca
   run ini. Terbuka ≠ bisa ditulis host: pra-SLA
   tetap nol handler tulis storage (§3), dan
   jalur tulis lain (fastboot terkunci, dsb) tidak
   terbukti di ledger. Severity pelemahan
   pertahanan-berlapis, bukan primitif.
4. **Kegagalan ditelan.** Kunci tak cocok, counter
   expired, MAC gagal: clear gagal, log saja, init
   sukses, host tidak diberi tahu lewat status
   sesi. Jadi "DA1 lolos" tidak membuktikan WP
   bersih, dan "WP bersih" tidak bisa dijadikan
   sinyal apa pun oleh host pra-SLA (tidak ada
   handler baca-status yang bekerja, §3.2).
5. **Nonce nol tetap** (`0x275200` di-nol-kan tiap
   clear, frame byte[1]=`0x10`): perlindungan
   replay bertumpu pada counter+MAC respons, yang
   dicek kode. Tidak ditemukan jalan host
   menyuntik frame/nonce — frame dibangun internal
   dari argumen tetap.

Vonis jalur: **severity saja.** Clear-WP tidak
membuka storage (nol handler tulis pra-SLA),
tidak membuka RPMB data/FRP (fungsi tidak ada),
tidak membantu SLA/boot_to (tidak ada kaitan kode
ke auth), dan tidak menggeser g/p(sesi)/B. Nilai
operasionalnya satu: catat di protokol sesi bahwa
tiap percobaan DA1 yang mencapai init UFS
membakar maks 3 counter RPMB + meninggalkan WP
terbuka — alasan tambahan meminimalkan sesi
percobaan, bukan alasan menambah sesi.

## 5. Pengecualian eksplisit (99%)

- Nol uji perangkat; keadaan kunci RPMB terprogram,
  nilai counter, isi conf-block, dan WP aktual unit
  anonim tidak dibaca offline. Sukses clear di unit
  nyata tidak diklaim.
- Semantik field conf-block, wp_type, dan counter
  berhingga adalah inferensi standar UFS/RPMB dari
  cabang kode + string; datasheet tidak dibaca.
  Yang fakta: offset, byte yang ditulis, urutan
  call, argumen tetap, return ditelan.
- Scan xref BL/pool linear Capstone skipdata;
  struct-escape/`blx` ops formal tetap pengecualian
  yang sama (brutal20/40/45). Ketiadaan fungsi
  program-key/data keyakinan sedang-tinggi dari
  nol xref string + inventaris frame-type, bukan
  bukti formal ketiadaan kode mati tak terxref.
- Cabang eMMC RPMB (`mmc_rpmb_*`) tidak diaudit
  baris demi baris; tidak terjangkau strap UFS dan
  handler 2023 di eMMC hanya konstanta (§3.2).
- Build DA unit bisa beda dari acuan `fd05df0a…`/
  `3d3b463e…`; offset milik build ini.

**Vonis akhir brutal46: clear write-protect RPMB
`0x2088B8` adalah tulis persisten pra-SLA tak
bersyarat host — BOOT1/BOOT2/USER wp_type 4,
argumen tetap, counter RPMB naik per partisi
sukses, diulang tiap init DA1 (dan DA2), return
ditelan. Host pra-SLA tidak bisa baca/tulis RPMB
lewat handler mana pun (2024: tidak ada; 2023
`0x40010`: konstanta/error tanpa transaksi RPMB;
DA2 pra-SLA: tidak ada), kunci turunan seclib
`"RPMB KEY"` bukan dari host/proinfo/frp, dan
fungsi data/program-key RPMB tidak terjangkau.
Ini severity sesi — counter terbakar, WP
tertinggal terbuka, sesi tidak read-only — bukan
jalur storage/unbrick; g/p(sesi)/B tidak digeser.**
