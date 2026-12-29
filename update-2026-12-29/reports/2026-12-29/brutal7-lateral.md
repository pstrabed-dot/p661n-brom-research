# Brutal7 lateral — asumsi ledger yang belum pernah diuji, P661N (29 Des 2026)

Offline/web publik saja. HP tidak disentuh, tidak ada flash/uji/payload.
Unit brick dianonimkan. Acuan dibaca: brutal6-gabungan, brutal5-gabungan,
brutal4-permukaan-baru, debat-panel-29des (folder ini).
Binary acuan sesi ini (hash diverifikasi ulang):
- preloader `preloader_b_143_8ysh.img` sha256 44a9722d…17d9, 4.194.304 B,
  build string file 0x5532a `20250106-150845`, VA=file+0x1FFF10, Thumb-2.
  `dump_preloader_ufs.bin` sha256 0a8b7957…b73, beda 247 B di 0x6a89c–0x6a993
  (audit-usb-endpoint) — di luar wilayah yang dibedah di sini.
- LK `lk_b_135_88ez.img` sha256 a487d88c…68a, 2.097.152 B.
- Samsung A146P `paket-b-fw/preloader_a146p_ezk1.img` 4.194.304 B.
Vonis: HIDUP / MATI / BERSYARAT + keyakinan. Tiap ide diuji ke bukti
offset/sumber, bukan brainstorming: ide yang tidak bisa diuji offline
dinyatakan begitu, bukan diklaim.

## Vonis ringkas (diisi bertahap, final di akhir file)

Tidak ada jalur unbrick free baru yang bertahan dari sudut lateral.
Dua koreksi ledger kecil + beberapa asumsi yang ternyata memang
belum teruji dan tidak bisa diuji offline (build unit brick, state
slot/misc unit, nilai fuse) — semuanya sudah tercatat sebagai
pengecualian, bukan celah baru. Rincian per ide di bawah.

## 1. Dispatcher preloader: enumerasi lengkap vs dokumentasi

Asumsi belum diuji: tabel fuzz-preloader-protokol §3 mengklaim
"daftar di atas lengkap untuk handler ini" — belum pernah
dicocokkan ulang cmp-per-cmp + dokumentasi publik.

Uji sesi ini (disassembly sendiri, Capstone Thumb-2):
rantai cmp 0x208a26–0x208b44 memberi tepat 23 nilai:
0x80, 0x95, 0xa1, 0xa2, 0xc4, 0xc5, 0xc6, 0xc7, 0xd0, 0xd1, 0xd2,
0xd3, 0xd4, 0xd5, 0xd7, 0xd8, 0xdb, 0xe1, 0xe7, 0xf0, 0xfb, 0xfd, 0xfe,
plus 0xfc lewat cabang blo 0x208b6e (fb<cmd<fd, bukan cmp eksplisit).
Total 24 perintah terjangkau.

- **Koreksi ledger:** 0xd2 tidak ada di tabel fuzz-preloader-protokol.
  0xd2 beq 0x208dce = entri yang sama persis dengan 0xa1
  (movs r0,#1; bl 0x208860 write16), sedangkan 0xd3 masuk 0x208dd2
  (r0=0, varian dengan status). Jadi 0xd2 = alias persis 0xa1,
  bukan handler baru. Dokumentasi publik justru menamai 0xd2
  CMD_WRITE16 dan 0xa1 CMD_LEGACY_WRITE (catatan protokol BROM
  turunan sumber GPL Alps/Fairphone, via DeepWiki no-alexa,
  diakses 29 Des 2026) — artinya yang "tak terdokumentasi" di sini
  adalah alias legacy-nya, bukan sebaliknya.
- Perintah terdokumentasi BROM yang TIDAK ada di dispatcher ini:
  0xd6 CMD_JUMP_BL, 0xe2 SEND_AUTH, 0xe3 SLA (nama dari dokumentasi
  mtkclient publik, diakses 29 Des 2026) — ketiganya jatuh ke
  `bne 0x2089fc` (diabaikan, baca byte berikut). Konsisten ledger:
  auth/SLA bukan di preloader, tapi di DA2.
- Perintah di dispatcher yang tidak terdokumentasi publik:
  0x80 (reset/power), 0x95 (dramtest proinfo), 0xc4 (echo32),
  0xc6/0xc7 (PMIC), 0xdb (nop alias 0xc5), 0xe1/0xe7 (chip/soc id),
  0xf0 (cek konstanta 0x08825252). Semua sudah terbedah handler-nya
  di ledger; tidak ada yang menulis storage host-controlled
  selain 0x95 (isi tetap internal) — vonis lama berdiri.

**Vonis: MATI sebagai celah baru, keyakinan tinggi (±95%).**
Enumerasi kini lengkap cmp-per-cmp; satu-satunya temuan adalah
alias 0xd2=0xa1. Sisa 5%: build unit brick bisa beda (§2).

## 2. Build preloader unit brick beda dari acuan

Asumsi ledger: semua offset/vonis memakai build 20250106-150845
dari unit sehat. Unit brick: build tidak diketahui (pengecualian
brutal5/6, belum pernah diuji apakah bisa diketahui pra-auth).

Uji: perintah identifikasi yang ada di dispatcher (§1) —
0xfb balas konstanta 7,0 (0x208b60: movs r0,#7; send16; movs r0,#0),
0xfd/0xfc hw code/subcode dari 0x8000000-an (silikon, bukan build),
0xd8 config efuse, 0xe1/0xe7 chip/soc id. Tidak ada perintah yang
mengembalikan string build/tanggal; string `20250106-150845`
file 0x5532a hanya dicetak log (`%s Build Time: %s` 0x55317),
dan log tidak keluar lewat USB bulk protokol ini (CDC ACM hanya
membawa protokol; vendor request ditolak, audit-usb-endpoint §2).
Descriptor USB juga tidak membedakan build: bcdDevice template
file 0x69088 = 1.00 tetap, iSerial 0.

Akibat yang belum pernah dinyatakan eksplisit di ledger:
- Vonis yang bergantung offset persis (TXWIN +0x424/+0x964,
  whitelist validator, GFH type8) hanya sekuat asumsi build sama.
  Bila unit brick build lain (mis. firmware <v612 vs ≥v612, garis
  firmware di memory), layout global bisa geser dan uji donor
  build-acuan tidak otomatis transfer.
- Sebaliknya vonis mekanisme (GFH permanent-disable mengunci,
  dispatcher tertutup, DA verify) tidak bergantung offset dan
  terbukti lintas build/vendor (diff Samsung: mayoritas kode
  identik, permukaan host tanpa perubahan bounds).
- Pembeda build pra-auth yang tersisa hanya perilaku: mis. apakah
  string mode FASTBOOT dibalas, config 0xd8, hw subcode. Itu
  membedakan kelas, bukan build persis.

**Vonis: BERSYARAT/tidak teruji, keyakinan tinggi bahwa offline
tidak bisa diputuskan.** Bukan celah: build beda tidak membuka
jalur, hanya melemahkan transfer offset TXWIN. Kill-criterion
termurah tetap bukti Phoenix/log sesi unit brick.

## 3. GFH type8 Samsung=0 dipinjam: tiga cara, tiga gerbang

Fakta diverifikasi ulang sesi ini (parse header sendiri):
GFH type8 @file 0x10bc (magic MMM 0x014d4d4d, len 0x30, type 8),
field +0x2c = file 0x10e8: P661N 0xc975e033, A146P 0x00000000.
Header FILE_INFO @0x1000 keduanya sama bentuk (load 0x200f10,
payload P661N 0x6989c vs Samsung 0x6775c).

Ide lateral yang diuji:
a) **Kirim preloader Samsung sebagai DA via 0xd7.** Mati dua lapis:
   verifikasi DA menolak len >0x60000 (0x208c64, status 0x1d10)
   sedangkan payload preloader saja 0x6775c > 0x60000; dan sig
   harus persis 0x100 byte diverifikasi kunci vendor P661N
   (0x249ab8), tanda tangan Samsung tidak lolos. Keyakinan tinggi.
b) **DA Samsung MT6833 (SLA lebih longgar) ke preloader P661N.**
   Gerbangnya sama: DA diverifikasi preloader sebelum jump
   (flag DA-verified 0x208cdc, D5 menolak tanpa flag status
   0x7024). Kelonggaran SLA ada di dalam DA2 sesudah jump;
   sebelum jump yang menentukan tanda tangan DA1. DA vendor lain
   hanya lolos bila ditandatangani kunci yang sama — tidak ada
   bukti publik Transsion/Samsung berbagi kunci DA, dan ledger
   DA bedah menunjukkan DA stok P661N sendiri yang dipakai
   Phoenix. Keyakinan sedang-tinggi MATI; sisa: belum ada yang
   membandingkan hash kunci publik di cert DA Samsung vs P661N
   offline (bahan DA Samsung tidak ada lokal).
c) **Header GFH Samsung ditempel ke payload P661N** (atau
   sebaliknya) supaya BootROM membaca type8=0. Mati: header
   adalah bagian image bertanda tangan di boot LUN; host pra-auth
   tidak punya penulis storage (dispatcher §1, whitelist memori
   sempit), jadi tidak ada cara menanam header pinjaman ke unit
   brick. Ini force-BROM lama dengan baju baru. Keyakinan tinggi.

**Vonis: MATI, keyakinan tinggi (a,c), sedang-tinggi (b).**
GFH=0 Samsung membuktikan permanent-disable keputusan vendor
(brutal5-efuse), bukan tuas yang bisa dipinjam host.

## 4. State slot/partisi tak terduga

Asumsi ledger: slot aktif rusak, sebelah mungkin sehat, misc valid.
State lain diuji ke kode:

- **Kedua prioritas 0:** pemilih slot 0x205fc8 menulis boot_mode=2
  (string PL file 0x4f88c `no valid slot! boot_mode: %d`;
  alternatif-praauth-slot §3 langkah 6). Mode 2 = recovery
  (brutal5-lk-pintu: RTC bit4 → mode 2 recovery; 3keys juga
  boot_mode=2); di LK boot mode select file 0x37a0, mode dari
  PLPL valid ∈ {1,2,4,5,6,7,0x63} dipertahankan. Recovery tetap
  butuh LK+AVB+vendor_boot utuh, tidak membuka tulis.
  Host tidak bisa memaksa prioritas 0 pra-auth (penulis metadata
  0x206d44 hanya logika internal). **MATI sebagai tuas host,
  keyakinan tinggi; sebagai state unit: bersyarat isi misc.**
- **Misc magic/CRC rusak:** default prioritas A=15 > B=7 ditulis
  balik (0x206e6a). Lateral: bila kerusakan unit brick sebenarnya
  di slot B aktif dan A sehat, misc korup justru menolong — tapi
  host tidak bisa mengorup misc tanpa jalur tulis, dan Phoenix
  yang gagal diduga salah step belum diketahui menulis apa.
  **BERSYARAT state unit, bukan aksi host, keyakinan tinggi.**
- **successful=1 tapi slot rusak sesudahnya:** retry tidak pernah
  berkurang (0x207394 bit7) — power-cycle sia-sia. Ini kasus
  paling mungkin untuk salah-flash sesudah boot sukses, dan
  ledger sudah menyatakannya; yang belum: tidak ada pembeda
  pra-auth antara successful 0/1 dari host (misc tidak terbaca
  pra-SLA), jadi uji power-cycle buta. **BERSYARAT, tak terukur.**
- **GPT primer korup, sekunder utuh:** PL punya parse GPT dengan
  string `Failure/Success to find valid GPT` (file 0x52ccb/0x52d27)
  dan LK eksplisit `Parsing Primary GPT` 0xbeb98 lalu
  `Parsing Secondary GPT` 0xbec00, plus GPT_Update menulis
  pmbr/pheader/pentries/sheader (0xbecc8–0xbeeac). Jadi GPT primer
  korup tidak otomatis fatal bila sekunder valid — koreksi nuansa
  brutal4-lk ("GPT korup tapi lk ditemukan = LK jalan"): mekanismenya
  memang fallback sekunder. Siapa memanggil GPT_Update di LK belum
  terpetakan sesi ini; tidak ada `oem gpt` di daftar oem LK
  (enumerasi string oem sesi ini: dump, printk-ratelimit, p2u,
  dump_pllk_log, off-mode-charge, key, lks, tran_skip_confirm_key,
  get_socid, scp_status, scp_log_thru_ap_uart, usb2jtag, ultraflash,
  ultraflash_en, tran_unlock, unlock). **BERSYARAT state GPT,
  keyakinan sedang-tinggi untuk fallback, rendah untuk pemicu update.**
- **Boot LUN UFS menunjuk slot lain dari misc:** suffix slot dari
  prioritas misc (0x207068), sedangkan preloader sendiri dimuat
  BootROM dari boot LUN aktif. Ketidakcocokan keduanya berarti
  preloader slot X memuat LK slot Y — pasangan PL/LK beda bisa
  halt mblock (LK file 0x3cd38, magic 0x99999999 versi 2).
  Host pra-auth tidak bisa mengubah bBootLunEn (atribut UFS,
  hanya DA pasca-auth). **MATI sebagai tuas, BERSYARAT sebagai
  penjelasan gejala, keyakinan sedang.**

## 5. Mode charger / META / FACTORYM dari sudut state tak terduga

- **Baterai sangat rendah / charger saja:** mode 99 melewati cek
  sw_ocv di LK platform_init (brutal4-lk), tapi download/ultraflash
  tetap cek >3499 mV. Preloader: charger-type detection file
  0x50069, `USB/charger boot` 0x58b47; tanpa kabel handshake
  langsung return (fuzz-preloader-protokol §1). Lateral yang belum
  diuji: menahan sesi protokol preloader (loop perintah tanpa
  timeout, WDT di-kick tiap iterasi 0x2089fc→0x2358d0→0x245970
  RESTART) sebagai "mode cas aman" — unit tidak boot LK, tidak
  decrement retry lagi (decrement sudah terjadi di platform_init
  sebelum handshake), dan PMIC bisa dibaca 0xc6 untuk memantau
  tegangan. Apakah arus cas benar mengalir selama preloader
  menahan sesi belum terbukti offline (charger init preloader
  ada, tapi kebijakan cas penuh ada di LK KPOC/kernel).
  **BERSYARAT, nilai diagnosis/preservasi, bukan unbrick,
  keyakinan sedang untuk mekanisme tahan-sesi, rendah untuk cas.**
- **META forbidden flag:** flag bit31 struct main dari efuse
  META DIS (0x24daf8); bila terbakar, METAMETA/FACTFACT/ADVEMETA
  → METAFORB. FACTORYM (mode 6) dan FASTBOOT (99) tidak
  digerbang flag itu di tabel parser — asimetri yang sudah di
  ledger. Lateral: FACTORYM hanya membaca 12 B meta_com_id lalu
  set mode; kemampuan tulisnya hidup di LK/kernel meta yang
  belum terbukti terjangkau dan tidak diaudit. **BERSYARAT LK,
  keyakinan tinggi untuk gerbang preloader, tidak tahu untuk
  isi meta userspace.**
- **Prefix string mode terpotong:** parser membandingkan
  strncmp sepanjang min(strlen target, len buffer)
  (0x22ab76–0x22ab8a untuk cabang FASTBOOT; pola sama cabang lain).
  Akibat kode: prefix unik yang cocok diterima, mis. `FAS`
  cukup untuk mode 99, `FACTO` untuk FACTORYM, sedangkan `F`/`FA`
  tertangkap cabang FACTFACT lebih dulu dan `M` masuk METAMETA
  lalu tetap digerbang tran_meta_auth 12+16 B. Tidak ada mode
  baru dan tidak ada auth yang terlewati; nilai praktis nol
  karena string penuh sudah diketahui. **HIDUP sebagai perilaku
  kode, MATI sebagai celah, keyakinan tinggi.** (Syarat: len
  buffer = byte diterima; buffer kosong tidak memanggil callback
  menurut alur handshake — belum diuji perangkat.)

## 6. Timing/race host

- Jendela: enumerasi 8000 ms, handshake 2500 ms, sync protokol
  timeout total 300 ms, sesudah sync loop perintah **tanpa
  timeout** dan WDT di-kick tiap iterasi (§5). Race yang diuji:
  (a) kirim byte pertama 0xa0 lalu diam — sesi tertahan di sync
  sampai 300 ms lalu return −1, boot lanjut; bukan parkir.
  (b) sync lengkap lalu diam — tertahan di loop perintah selama
  recv callback menunggu; apakah recv USB punya timeout internal
  tidak terpetakan offline (callback dari GOT struct handler).
  Bila recv tanpa timeout, host bisa menahan preloader tanpa
  batas (preservasi §5); bila timeout, kembali boot. **BERSYARAT,
  keyakinan sedang; penentu ada di implementasi recv usbdl
  0x245588 yang belum dibedah baris-per-baris untuk timeout.**
- **Disconnect di tengah D7 (send DA):** DA belum terverifikasi,
  flag DA-verified belum set, D5 menolak; disconnect sesudah
  verify tapi sebelum jump = flag hilang bersama sesi/RAM.
  Tidak ada state persisten yang bisa di-race. **MATI, tinggi.**
- **Dua host / hub reset di tengah enumerasi:** SET_ADDRESS/
  SET_CONFIGURATION tanpa validasi nilai (audit-usb-endpoint §2)
  hanya mengubah state enumerasi; reset bus mengulang enumerasi
  dalam jendela yang sama, tidak membuka keputusan BootROM
  (GFH sudah mengunci sebelum preloader jalan). **MATI, tinggi.**
- **Power-key skip enumerasi tick ke-2** (0x227fbc): tombol fisik
  bisa memotong jendela handshake — relevan hanya sebagai
  penjelasan kegagalan capture, bukan celah. **MATI, tinggi.**

## 7. Descriptor USB aneh / kecepatan paksa

- Descriptor terbukti template tetap: VID 0x0e8d PID 0x2000,
  CDC ACM, EP1 bulk + EP3 interrupt, iSerial 0
  (audit-usb-endpoint §1). Host tidak bisa mengubah descriptor
  yang disajikan; GET_DESCRIPTOR ter-clamp min(sisa, wLength).
  String index di luar jumlah ditolak. **MATI, keyakinan tinggi.**
- **Paksa full-speed (hub FS/kabel):** template endpoint FS bulk
  64 vs HS bulk 512 (file 0x690c8 vs 0x690ac), dipilih menurut
  kecepatan negosiasi (0x245388). Ini variabel TXWIN yang belum
  pernah masuk ledger: akumulasi RX menuju +0x424 butuh ±3 paket
  HS (0x600 terbukti kode) vs ±17 paket FS 64 B, dengan pola
  FIFO/interrupt per paket yang berbeda. Arah efeknya tidak bisa
  diputuskan offline — FS bisa menolong akumulasi (paket kecil,
  lebih banyak kesempatan polling) atau membunuh (clamp per
  transfer). **BERSYARAT donor, keyakinan rendah-sedang bahwa ini
  variabel nyata; wajib jadi satu variabel uji donor TXWIN,
  bukan diklaim.** Sama untuk EP0 control transfer bersamaan
  bulk (SET_LINE_CODING data stage dibaca ke buffer EP0 tanpa
  parse — audit-usb-endpoint §2; interaksi timing-nya dengan
  RX bulk belum terpetakan).
- **SET_CONFIGURATION nilai sembarang** mengonfigurasi ulang
  4 endpoint ke FIFO (0x2453ec) tanpa validasi: host bisa
  memicu re-init endpoint di tengah sesi. Efek ke state protokol
  (buffer URB dibersihkan?) belum terbedah; tidak ada callback
  storage/boot dari handler control (daftar BL lengkap
  audit-usb-endpoint §3). **BERSYARAT sempit, keyakinan rendah,
  nilai diagnosis donor saja.**

## 8. String/fungsi mati yang ternyata terjangkau

- `download keys are pressed` file 0x545f4: dead string tanpa xref
  (alternatif-masuk-brom, fuzz-rea) — combo download key memang
  tidak ada di build ini. **MATI, tinggi.**
- `METASLA` file 0x5be10 bukan string mode host; itu challenge
  tran_meta_auth (brutal-preloader-takterpetakan: kirim METASLA,
  recv 9 B, respons hash 16 B). Terjangkau tapi digerbang hash.
  **MATI pra-auth, tinggi.**
- `Force brom download recovery success` file 0x5b4e4: fungsi
  force-BROM ada (0x23ce70, diff Samsung) tapi pemicunya state
  boot LUN/storage, bukan host; vonis mati bersyarat ledger
  berdiri. **MATI sebagai tuas host, tinggi.**
- `rtc_recovery_flow`/`rtc_init_after_recovery` (file
  0x64ecc/0x64e6c, wilayah string DA?) dan `invalid susbdl
  config` 0x61590: susbdl sudah terpetakan (gerbang sec_usbdl,
  brutal3-parser-lk); rtc recovery belum ditemukan xref host-nya
  di ledger dan tidak ada perintah dispatcher yang mengarah ke
  sana (§1 enumerasi lengkap). **MATI pra-auth, sedang-tinggi.**
- Fungsi DA efuse/OTP/RPMB ada tapi registry DA1 tidak
  mendaftarkannya dan DA2 digerbang SLA (brutal4 N3).
  **MATI pra-SLA, tinggi.**

## 9. Jalur LK/recovery sisa

- LK tercapai = dump 25 partisi + set_active + reboot-bootloader
  (brutal6-lk, siap lapangan). Lateral yang belum: **recovery
  di vendor_boot slot sebelah** hanya terjangkau bila LK jalan
  DAN AVB lolos DAN misc BCB mengarah recovery; fastbootd
  locked tetap tidak menulis. RescueParty/userspace tidak
  diaudit (di luar LK) dan butuh boot linux yang justru rusak.
  **BERSYARAT berlapis, keyakinan tinggi mekanismenya, peluang
  unit tidak terukur.**
- `oem usb2jtag` locked jalan (flag + reboot, brutal4 N1) tapi
  fuse JTAG belum terbukti terbuka; usb2jtag butuh kernel/
  recovery jalan untuk mux. **BERSYARAT LK+boot, rendah.**
- Logo korup bisa panic LK sebelum fastboot walau LK utuh
  (verify file 0x1f36c, mode 99 tidak melewati; hanya mode 1
  meta yang melewati logo). Lateral yang diuji dan GUGUR:
  pembeda diagnosis via mode meta — yang melewati logo verify
  hanya mode 1 (METAMETA, digerbang tran_meta_auth), sedangkan
  ADVEMETA mode 5 dan FACTORYM mode 6 tidak melewati logo
  (brutal4-lk: cmp mode 1 saja). Jadi pembeda gratis tidak ada;
  logo tetap tersangka yang tidak bisa dipisahkan pra-auth dari
  LK/sspm/mcupm korup. **MATI sebagai pembeda, keyakinan
  sedang-tinggi (kode).**

## 10. Kombinasi dua primitif lemah

Primitif yang hidup: TXWIN (tulis RAM pre-auth, rantai belum
jadi), PMIC 0xc6/0xc7 (register apa pun), whitelist WDT+1 reg,
string mode (FASTBOOT/FACTORYM/ADVEMETA), 0x95 dramtest+reset,
tahan sesi protokol, retry slot otomatis, LK dump/set_active
bersyarat.

- **TXWIN + PMIC:** PMIC reset sesudah overflow menghapus RAM
  preloader — pointer hasil overflow tidak persisten lintas
  reset, jadi PMIC hanya berguna sebagai pemicu boot ulang
  terkendali, bukan pengunci hasil TXWIN. Sebaliknya rail UFS
  (§ledger) + TXWIN tidak saling menguatkan: rail menargetkan
  header tak terbaca di BootROM, TXWIN menargetkan RAM preloader
  yang justru tidak jalan bila header hilang. Dua jalur saling
  eksklusif, bukan rantai. **MATI sebagai rantai, tinggi.**
- **TXWIN + string mode:** overflow terjadi di jendela
  pre-handshake; sesudah itu parser string mode membaca buffer
  8 B dari stack, bukan global yang ditimpa TXWIN (EP0/TX
  struct). Tidak ada bukti konsumen pointer EP0/TX adalah
  parser mode. Bila rantai TXWIN suatu hari memberi kontrol
  aliran, string mode tidak menambah apa-apa (mode 99 sudah
  gratis tanpa overflow). **MATI sebagai penguat, sedang-tinggi.**
- **Rail + retry slot:** power-cycle rail menghabiskan retry
  hanya bila successful=0; rail sendiri berisiko korupsi FTL.
  Menggabungkan keduanya menumpuk risiko tanpa menaikkan peluang
  salah satu gerbang (bit8 efuse tetap penentu BROM, successful
  tetap penentu slot). **MATI sebagai rantai, tinggi; urutan
  lapangan tetap retry murah dulu, rail donor-only.**
- **0x95 dramtest + slot:** 0x95 menulis flag dramtest proinfo +
  reset; boot berikutnya preloader membaca proinfo. Tidak ada
  bukti flag dramtest mengubah pemilih slot/suffix; efeknya
  kalibrasi DRAM. Reset-nya sendiri setara power-cycle untuk
  retry (decrement di platform_init boot berikutnya), jadi 0x95
  adalah pemicu retry jarak jauh tanpa tombol — nilai kecil
  nyata bila successful=0, tapi menulis proinfo (state berubah)
  sehingga bukan read-only. **BERSYARAT, keyakinan sedang;
  jangan pakai sebelum bukti Phoenix terbaca.**
- **Tahan sesi + PMIC baca:** §5 — preservasi + pantau tegangan
  tanpa boot LK. **BERSYARAT, nilai diagnosis.**
- **FASTBOOT string + set_active:** sudah jalur LK ledger;
  lateral pembeda logo via meta gugur (§9).

## 11. Kesalahan konfigurasi vendor MT6833 lain yang bisa dipinjam

- GFH type8=0 (Samsung): §3, mati dipinjam.
- Config 0xe7/0xe5/0xe1 (Xiaomi/Oppo/Cricket BROM cmd-enabled):
  dijelaskan GFH+efuse vendor (brutal5-efuse); bukan konfigurasi
  yang bisa disuntik host ke unit Transsion. **MATI, tinggi.**
- DA vendor lain SLA longgar: §3b, gerbang tanda tangan DA1.
- Preloader vendor lain sebagai DA: §3a, len+sig mati.
- Scatter/auth file vendor lain: auth file diverifikasi kunci
  vendor (0xe2 SEND_AUTH tidak ada di dispatcher preloader §1;
  auth hidup di DA2 pasca-jump). **MATI pra-auth, tinggi.**
- Satu-satunya "pinjaman" yang hidup adalah pengetahuan:
  diff pasca-patch vendor lain untuk lokalisasi CVE (sudah
  jalan, brutal6-pantau-patch nol perubahan per 29 Des 10.42 WIB).

## Vonis akhir lateral

Tidak ada jalur unbrick free baru. Hasil nyata putaran ini:
1. Koreksi enumerasi dispatcher: 24 perintah, 0xd2 alias persis
   0xa1 (terdokumentasi CMD_WRITE16), 0xd6/0xe2/0xe3 terdokumentasi
   BROM tidak ada di preloader ini. Keyakinan tinggi.
2. Prefix string mode diterima kode (min-length strncmp) — perilaku
   nyata, bukan celah. Keyakinan tinggi.
3. Pembeda logo via meta GUGUR: hanya mode 1 METAMETA (auth)
   melewati logo verify; ADVEMETA/FACTORYM tidak. Logo korup
   tetap tersangka tak terpisahkan pra-auth.
4. Variabel donor TXWIN baru: paksa full-speed (bulk 64 vs 512)
   mengubah pola akumulasi paket; arah efek tak terputuskan
   offline. Bersyarat, rendah-sedang.
5. Tahan sesi protokol (loop tanpa timeout, WDT di-kick) sebagai
   preservasi/pantau PMIC; timeout recv internal belum terpetakan.
   Bersyarat, sedang.
6. Asumsi yang tetap tak teruji offline dan tidak bisa diputuskan
   dari binary acuan: build unit brick (offset TXWIN hanya
   sekuat asumsi build sama), successful/retry/misc/GPT unit,
   bit8 efuse, fuse JTAG, isi meta/recovery userspace.
   Semuanya pengecualian lama, bukan celah baru.

Urutan lapangan tidak berubah: bukti Phoenix gagal dulu, satu
boot terencana cek LK (brutal6-lk), TXWIN donor dengan
variabel FS/HS, rail donor-only. Probabilitas unbrick gratis
tetap ±1-2% (debat-panel), tidak digeser putaran ini.
