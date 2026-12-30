# Brutal18 — Parser BCB misc + bootctrl LK/recovery P661N (29 Des 2026)

Offline murni, analisis statis. **Tidak PoC, tidak flash, tidak sentuh HP,
tidak kirim pesan, tidak beli/login.** Unit anonim; tidak ada identitas
pemilik/unit di laporan ini. Titik berangkat: `brutal16-cakupan-sisa.md`
§4.2/O10 (parser struct BCB + bootctrl misc belum dibedah) + O4
(retensi BCB, reachability `--update_package=@`).

## Vonis ringkas

**BCB dan bootctrl adalah dua struct berbeda di partisi `misc` yang sama,
dan tiga parsernya (preloader, LK, boot HAL recovery) memvalidasi bootctrl
dengan tiga aturan berbeda — tidak satu pun memeriksa magic DAN CRC
sekaligus di LK/HAL.** LK hanya memeriksa magic (CRC salah tetap diterima,
prioritas slot dibaca apa adanya); boot HAL hanya memeriksa CRC (magic
salah tapi CRC cocok diterima, CRC salah → struct ditimpa default dan
ditulis balik ke misc); preloader memeriksa keduanya (ledger lama).
BCB sendiri **tanpa magic, tanpa CRC, tanpa versi** di semua parser:
integritasnya nol, keamanannya murni gerbang siapa yang bisa menulis
misc. Taint host ke kedua struct dari locked hanya dua perintah LK
berargumen tetap (`set_active:_a/_b`, `reboot-fastboot`) dan, sesudah
recovery/fastbootd tercapai, boot HAL lewat fastbootd/update_engine —
tidak ada jalur host menulis field BCB bebas (command/status/recovery/
stage) atau byte bootctrl bebas dari pra-LK/pra-recovery. Cacat parser
nyata yang ditemukan semuanya kelas storage-taint DoS/overread, bukan
kontrol: `stage` BCB di-`strlen` tak terbatas di recovery, `command`
BCB di-`strcmp` tak terbatas di LK, penulis BCB LK menulis 0x800 byte
yang sebagian besar tidak diinisialisasi. **Tidak ada jalur hidup baru;
sudut brutal16 §4.2 tertutup sebagai peta, nilai utamanya diagnosis
state unit dari dump misc kelak + koreksi dua klaim ledger.**

Koreksi ledger dari putaran ini:

1. **Magic bootctrl = `0x42414342` ("BCAB" little-endian), bukan
   `ABCB`/`0x42414243`** seperti tertulis di brutal11 §6. Bukti:
   `movw #0x4342; movt #0x4241` di LK `0x4b126–0x4b12a` dan
   `0x4b4f0–0x4b4f8`, HAL `mov #0x4342; movk #0x4241,lsl#16` di
   `0xd8b8–0xd8bc`, dan byte dump misc acuan `42 43 41 42` di `+0x804`.
   Nilai brutal11 adalah transposisi nibble; kesimpulan brutal11 soal
   perilaku `set_active` tidak berubah.
2. **Retensi BCB brutal14 §6.4 sebagian tertutup**: penulisan ulang di
   awal `main` recovery mempertahankan `stage`+`reserved` dan seluruh
   argumen sisa termasuk `--reason=` (bukti §3.3); reason hanya hilang
   lewat `FinishRecovery`/clear, bukan oleh penulisan ulang awal.

## 1. Bahan dan hash

| Bahan | Ukuran | sha256 |
|---|---:|---|
| LK acuan `lk_b_135_88ez.img` | 2.097.152 | `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a` |
| vendor_boot acuan V571 | 67.108.864 | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| `system/bin/recovery` (ramdisk) | 1.859.120 | `000e58443768d3e1a518776f71d3822ea26b541ea7886b682164f8195411b615` |
| `system/lib64/libbootloader_message.so` | 111.952 | `02a47bdb6e47890ceb39b2beb0b4e40856824f5a9b30c218ee780c18df2cc084` |
| `system/lib64/hw/android.hardware.boot@1.0-impl-1.2-mtkimpl.so` | 138.808 | `2b8e2a74034478ee229b3f60a8187b436228d74fc10570e847310f4109ef3bf2` |
| `system/bin/fastbootd` | 1.240.096 | `e153527f4193b83793bb25f7afe8415ec835b294c6cd8a576ab3104111245fd4` |
| dump misc acuan 64 KiB (kepala partisi) | 65.536 | `47307d9b313db339a8d5ac105d5adb98c4e09f01aa243670d759544ccc9a1a27` |

Hash LK/vendor_boot/recovery/lib cocok brutal11/13/14 (dihitung ulang
sesi ini). Boot HAL MTK adalah bahan baru putaran ini — ia ada di
ramdisk recovery acuan tetapi belum pernah dibedah ledger (scan string
seluruh ramdisk: hanya HAL ini + update_engine_sideload yang menyebut
`bootctrl`/`boot_control`). Offset LK = offset file (VA =
`0x48200000 + offset - 0x200`); offset ELF = offset file = VA PIE.

## 2. Peta misc: empat struct, empat offset

| Offset misc | Struct | Ukuran | Parser acuan |
|---:|---|---:|---|
| `0x0000` | BCB `bootloader_message` | `0x800` | LK `0x236a0/0x23774`, recovery lib `0x8724` dst |
| `0x0800` | bootctrl `bootloader_control` | `0x20` | preloader `0x206d44`, LK `0x4b110`, HAL `0xd3e8/0xdd88` |
| `0x1000` | ota_result u32 | `0x4` | LK `0x237e8` baca, `0x23858` tulis |
| `0x8000` | `misc_virtual_ab_message` | `0x40` | lib `0x9bf0/0x9cb4`, HAL `0xe35c` |

Dump misc acuan membuktikan peta ini pada state sehat: BCB `0x0–0x7ff`
seluruhnya nol; bootctrl di `0x800` = `5f 62 00 00 | 42 43 41 42 |
01 02 00 00 | 9e 00 9f 00 | 00… | cd 53 f1 45`; virtual-AB di `0x8000`
= `02 b0 0a 74 56 00…`. Di luar keempatnya dump 64 KiB nol kecuali
sisa kecil di `0x8080/0x80c0` (di luar struct mana pun yang dibedah;
tidak divonis).

## 3. BCB `bootloader_message` (misc+0, 0x800 byte)

### 3.1 Field dan validasi: tidak ada

| Field | Offset | Ukuran | Konsumen acuan |
|---|---:|---:|---|
| `command` | `+0x00` | 32 | LK `0x23774`, recovery `main 0xca48c` |
| `status` | `+0x20` | 32 | recovery `main 0xca57c` (log saja) |
| `recovery` | `+0x40` | 768 (`0x300`) | recovery `main 0xca690` (baris argumen) |
| `stage` | `+0x340` | 32 | recovery `main 0xca3d4` (BootState) |
| `reserved` | `+0x360` | 1184 (`0x4a0`) | tidak dibaca LK/recovery/HAL acuan |

Tidak ada magic/CRC/versi/checksum di field mana pun dan tidak ada
parser yang memeriksanya: lib recovery membaca tepat `0x800` byte di
offset 0 (`read_bootloader_message_from 0x8724`, `mov w1,#0x800`
`0x872c`, read-fully `0x873c` dengan lseek persis + open O_RDONLY),
menulis tepat `0x800` byte (`write_misc_partition 0x827c`: open
O_WRONLY, lseek persis `0x82f8–0x8308`, write-fully, fsync
`0x8320–0x832c`). `slot_suffix` **bukan** field BCB di acuan ini —
string itu di lib/HAL adalah properti `ro.boot.slot_suffix`; suffix
slot tinggal di bootctrl `+0x0` (§4). Siapa pun yang bisa menulis
misc bisa menulis BCB yang diterima penuh; gerbangnya adalah akses
tulis misc, bukan format.

### 3.2 Parser recovery `main` (0xca054): tiga field aman, satu tidak

- `command`: `memchr(command,0,0x20)` di `0xca48c–0xca498`; ada NUL →
  `strlen`, tidak ada → salin 32 byte + NUL paksa `0xca4f4`. Aman.
  Nilai yang dikenali sesudahnya hanya dua, perbandingan panjang+isi
  persis: `boot-fastboot` (13, string `0x3d71f`, cmp `0xcac9c–0xcacbc`)
  → argumen `--fastboot` ditambahkan; `boot-rescue` (11, string
  `0x376d3`, cmp `0xcacec–0xcad0c`) → `--rescue`. Command lain
  (termasuk `boot-recovery`, `bootonce-bootloader`) tidak mengubah
  argumen di recovery — itu urusan LK/Android.
- `status`: disalin 32 byte mentah + NUL di `+0x20` (`0xca598–0xca5ac`),
  hanya untuk log. Aman, tanpa semantik.
- `recovery`: byte terakhir field dipaksa NUL (`strb wzr,[sp,#0x4ef]`
  `0xca694` = struct`+0x33f`) sebelum `strlen` `0xca6a8`. Aman.
  Baris pertama wajib persis `recovery` (8 byte, `0xca768–0xca788`),
  baris sisanya jadi argumen (brutal14 §4.1, tidak dibuka ulang).
- **`stage`: `strlen(stage)` tak terbatas di `0xca3e4`** — tidak ada
  `memchr`/batas 32 sebelum PLT strlen, dan tidak ada NUL paksa di
  `+0x35f`. Bila `stage`+`reserved` (1184+32 byte sampai akhir struct
  `0x800`) tanpa NUL sama sekali, strlen membaca melewati struct BCB
  di stack recovery sampai NUL kebetulan/stack guard. Kelas:
  overread/DoS storage-taint; syaratnya misc ter-craft/korup penuh
  tanpa NUL — penulisnya harus sudah punya tulis misc, jadi bukan
  celah host dan bukan jalur unbrick. Dicatat sebagai cacat parser
  nyata, bukan kandidat.

### 3.3 Penulis BCB dan retensi

- `update_bootloader_message_in_struct` lib `0x903c`: nol-kan
  `command`+`status` (`stp q0` `0x9074`) dan `recovery`
  (`memset +0x40,0x300` `0x9078–0x9084`), `strlcpy command=
  "boot-recovery"` ukuran `0x20` (`0x9088–0x909c`), bangun
  `"recovery\n"` + tiap argumen + `\n`, `strlcpy` ke field recovery
  ukuran `0x300` (`0x9154–0x9164`). **`stage` dan `reserved` tidak
  disentuh** — nilai lama bertahan melewati update.
- `update_bootloader_message` lib `0x9240`: memset stack `0x800`,
  baca BCB lama, update-in-struct, tulis `0x800`. Jadi retensi
  stage/reserved berlaku juga di jalur tulis penuh.
- `main` recovery memanggil update itu di `0xcac60` dengan vektor
  argumen sisa (argumen sesudah nama program, disalin `0xcabe0`
  dst) **sebelum** cek command `boot-fastboot/boot-rescue`
  (`0xcac78` dst). Konsekuensi: argumen BCB termasuk `--reason=…`
  dan `--update_package=@…` ditulis ulang apa adanya ke misc di awal
  boot recovery; ia hanya hilang bila `FinishRecovery` mencapai
  `clear_bootloader_message` (lib `0x8e8c`: memset `0x800` + tulis)
  atau penulis lain menimpa. Crash/power-loss di tengah recovery =
  argumen persisten ke boot berikutnya. Ini menutup sebagian
  pengecualian retensi brutal14 §6.4 dengan bukti instruksi.
- `write_reboot_bootloader` lib `0x93a4`: baca BCB; `command[0]!=0` →
  gagal `Bootloader command pending.` (string `0x5de8`, cek
  `0x943c–0x9450`); kosong → `strlcpy command="bootonce-bootloader"`
  (`0x9490–0x94a4`), tulis seluruh `0x800` (field lain dipertahankan).
  Satu-satunya cek semantik BCB di lib, dan sifatnya anti-timpa,
  bukan validasi.
- LK penulis `0x236a0` (dipanggil handler `reboot-fastboot`
  `0x2a75a`): alokasi `0x800` (`0x236a2–0x236aa`), salin
  `"boot-fastboot"` ke buffer stack, `memcpy` `0x440` byte stack →
  alokasi (`0x236de–0x236e6`), `partition_write("misc",0,0x800)`
  (`0x2370a–0x23720`). **Buffer tidak di-memset**: yang di-nol-kan
  hanya `strlen+1` byte pertama stack (`0x236c0–0x236ca`); sisa
  `0x440-14` byte stack dan `0x800-0x440` byte heap ditulis apa
  adanya ke misc. Jadi sesudah `reboot-fastboot`, field
  status/recovery/stage/reserved BCB berisi sisa memori LK, bukan
  nol — recovery tetap aman karena command dikenali persis dan
  field recovery dipaksa NUL di ujung, tetapi `stage` hasil
  sampah itu masuk strlen tak terbatas §3.2. Kebocoran isi memori
  ke storage + nondeterminisme state; bukan kontrol host (host
  hanya memicu, isinya bukan pilihan host).
- LK pembaca `0x23774`: alokasi `0x1800`, baca misc lewat `0x3dac`,
  salin `0x440` byte ke stack (`0x23792–0x2379a`), lalu
  `strcmp(stack,"boot-recovery")` `0x237a4–0x237aa` dan
  `strcmp(stack,"boot-fastboot")` `0x237b0–0x237b6`; cocok → mode
  boot global = 2 (`0x237bc–0x237c6`), return 1. **Tidak ada batas
  32 byte**: command tanpa NUL dalam `0x440` byte pertama membuat
  strcmp membaca melewati salinan stack. Sama kelasnya dengan
  §3.2: storage-taint overread/DoS, syarat misc ter-craft.
  `bootonce-bootloader` tidak dikenali pembaca LK ini (nol string
  `bootonce` di LK) — nilai itu untuk tahap lain/Android.

### 3.4 Taint BCB

- **Storage**: penuh. Semua field diterima tanpa integritas oleh
  LK dan recovery; semantiknya: command memilih mode
  (recovery/fastboot di LK, fastbootd/rescue di recovery), baris
  recovery menjadi argumen recovery termasuk `--update_package=`,
  `--wipe_data`, `--reason=` (gerbang hilirnya brutal10/13/14/15,
  tidak berubah). Reachability `--update_package=@…` (brutal15)
  tetap bersyarat penulis misc — putaran ini membuktikan tidak ada
  penulis BCB bebas di LK locked/recovery host selain di bawah.
- **Host pra-LK (preloader/DA)**: nol. Tidak ada handler tulis misc
  pra-SLA (ledger lama, konsisten).
- **Host LK locked**: hanya `reboot-fastboot` menulis BCB, isinya
  tetap + sampah memori (§3.3); `reboot-recovery` menulis RTC,
  bukan BCB (brutal11). Host tidak memilih satu byte pun field BCB.
- **Host recovery/fastbootd**: minadbd/fastbootd tidak mengimpor
  penulis BCB (fastbootd hanya impor IBootControl; recovery impor
  read/write/update/clear untuk alurnya sendiri). Reboot dari
  fastbootd adalah reboot biasa, bukan tulis BCB bebas. Argumen
  sideload/rescue adalah argumen proses, bukan BCB persisten,
  kecuali recovery sendiri menuliskannya ulang (§3.3).

## 4. Bootctrl `bootloader_control` (misc+0x800, 0x20 byte)

### 4.1 Field

| Field | Offset | Isi acuan sehat | Bukti |
|---|---:|---|---|
| `slot_suffix[4]` | `+0x00` | `"_b\0\0"` | dump; LK setter `0x4b4d8–0x4b504`, HAL default `0xd898–0xd8b0` |
| `magic` u32 | `+0x04` | `0x42414342` | LK `0x4b126`, HAL `0xd8b8`, dump |
| `version` u8 | `+0x08` | `1` | LK default `0x4b1b0–0x4b1b6`, HAL `0xd8c0–0xd8d0` |
| `nb_slot` u8 (bit0–2) | `+0x09` | `2` | LK `bfi #0,#3` `0x4b1ac`, HAL `0xdbac–0xdbb4` |
| `recovery_tries` u8 | `+0x0a` | `0` | tidak dibaca parser acuan mana pun di putaran ini |
| pad | `+0x0b` | `0` | — |
| `slot_info[0]` u16 | `+0x0c` | `0x009e` | byte0: priority bit0–3=14, retry bit4–6=1, successful bit7=1 |
| `slot_info[1]` u16 | `+0x0e` | `0x009f` | priority 15, retry 1, successful 1 |
| `slot_info[2..3]` | `+0x10/+0x12` | `0` | HAL default menulis 4 slot `0xdbe0–0xdc30`; LK hanya 2 |
| reserved | `+0x14..0x1b` | `0` | — |
| `crc32` u32 | `+0x1c` | `0x45f153cd` | CRC32 zlib atas `+0x00..0x1b` (dihitung ulang, cocok persis) |

CRC adalah CRC-32 standar (polinom terbalik `0xedb88320`, init
`0xffffffff`, xor-akhir `0xffffffff`) atas 28 byte pertama struct,
disimpan little-endian di `+0x1c`: HAL `BootloaderControlLECRC`
`0xd2cc` (tabel dibangun `0xd2e0–0xd3b0`, loop tepat `0x1c` byte
`0xd3b4–0xd3dc`, `mvn` akhir `0xd3e0`); LK `0x5c82c` (polinom
`0x04c11db7` bentuk normal `0x5c848–0x5c85c`, init -1 `0x5c83a`,
dipanggil selalu dengan len `0x1c`: `0x4b19c`, `0x4b1f8`). CRC
bukan MAC: siapa pun yang menulis misc bisa menghitungnya.

### 4.2 Tiga parser, tiga aturan validasi

| Parser | Baca | Validasi | Bila gagal |
|---|---|---|---|
| Preloader `0x206d44` | misc/bootctrl `0x800/0x20` | magic **dan** CRC (ledger: partisi-bootlu §4, fuzz-preloader §5) | default `0xff/0x7f` ditulis balik |
| LK `0x4b110` | cache global dulu; miss → `partition_read("misc",0x800,0x20)` `0x4b136–0x4b146` | **magic saja** `0x4b130–0x4b134`, ulang `0x4b150–0x4b162`; CRC tidak pernah dibandingkan saat baca | sintesis default di RAM (suffix `_a`, version 1, nb_slot 2, kedua slot `0x7f` dengan successful dibersihkan, CRC dihitung) `0x4b164–0x4b1c2`; tidak ditulis ke misc oleh jalur baca |
| HAL `Init 0xdd88` + `LoadBootloaderControl 0xd3e8` | open misc, lseek `0x800` persis `0xd450–0xd45c`, read `0x20` `0xd464–0xd474` | **CRC saja**: hitung `0xe05c–0xe060`, banding tersimpan `+0x1c` `0xe064–0xe06c`; magic tidak dibandingkan | `InitDefaultBootloaderControl 0xd850` + `UpdateAndSaveBootloaderControl 0xd614` menimpa misc `0x800/0x20` dengan default (suffix dari slot berjalan, slot berjalan `0xf7`, lain `0x77`/0) |

Konsekuensi divergensi, dinyatakan persis:

- Struct magic-benar/CRC-salah: **LK menerima** dan memakai
  priority/retry/successful apa adanya; preloader dan HAL menolak
  (HAL menimpa default — destruktif terhadap state slot bila HAL
  init jalan di recovery/Android dengan misc korup-CRC).
- Struct magic-salah/CRC-benar (CRC dihitung ulang penulis):
  **HAL menerima** termasuk suffix/priority apa adanya; LK dan
  preloader menolak ke default `_a`/prioritas sama.
- Tidak ada parser yang memeriksa `version`, `nb_slot` (selain HAL
  mengambil `nb_slot&7` di `0xe1a4–0xe1b0` sesudah CRC lolos),
  `recovery_tries`, atau kewajaran suffix saat baca. LK
  `get_active 0x4b340`: magic cek ulang `0x4b350–0x4b35c`, lalu
  priority nibble `+0xc` vs `+0xe` saja (`0x4b372–0x4b38c`, seri →
  slot 0); successful/retry/suffix diabaikan untuk pilihan aktif.
  LK `get_slot_info 0x4b3ea`: indeks ≤1, magic, unpack
  priority/retry/successful `0x4b450–0x4b464`. Getter retry
  `0x4b5d4`, successful `0x4b65c`, bootable `0x4b6c0` pola sama.
  Getter khusus `0x4b638` membaca byte `+0x1b` (reserved), meng-nol-
  kannya, menulis balik seluruh struct — satu-satunya konsumen
  reserved yang ditemukan; semantiknya tidak divonis.

### 4.3 Penulis bootctrl dan urutan boot-region

- LK `set_active` setter `0x4b490`: indeks dari strcmp persis
  `_a`/`_b` (`0x4b2e4`), baca `0x4b110(buf,0)`, tulis suffix target,
  magic, byte slot target = `0x7f` (priority 15, retry 7,
  successful 0) `0x4b508–0x4b50a`, priority slot lain di-cap
  `0xf→0xe` saja `0x4b50e–0x4b522` (retry/successful lain
  dipertahankan), lalu **set boot region dulu** `0x4b0bc(target)`
  di `0x4b526` — gagal → abort tanpa tulis misc; sukses → tulis
  misc `0x4b110(buf,1)`.
- Tulis LK `0x4b110(buf,1)`: CRC dihitung ulang atas apa pun isi
  buffer dan disimpan `+0x1c` (`0x4b1f8–0x4b206`) tanpa cek magic,
  lalu `partition_write("misc",0x800,0x20)` `0x4b200–0x4b210` —
  **kecuali** flag inisialisasi global nol: log
  `skip bootctrl write because it's not inited` (string `0xbb3f0`,
  cabang `0x4b234–0x4b244`) dan return sukses tanpa menulis.
  Urutan gabungannya: boot region bisa sudah berubah sementara
  misc tidak — divergensi bBootLunEn vs misc yang harus diingat
  saat membaca state unit; apakah flag itu nol pada boot fastboot
  normal tidak dibuktikan offline (pengecualian).
- HAL `SetActiveBootSlot 0xe64c`: slot < nb_slot, priority target
  `0xf`, lain di-cap `0xe` (`0xe6f4–0xe76c`), retry target diisi
  `0x6f` bila belum successful, lalu `SetBootRegionSlot 0xcce0`
  (tulis bBootLunEn) dan simpan misc dengan CRC baru
  (`UpdateAndSave 0xd614`: CRC `0xd640–0xd648`, lseek `0x800`,
  write `0x20`). `MarkBootSuccessful 0xe50c`: byte slot berjalan
  `|= 0x90` (successful + retry penuh) `0xe55c–0xe564`, simpan.
  `SetSlotAsUnbootable 0xe810`: priority di-nol-kan `0xe870`,
  simpan. Semua di belakang layanan boot HAL: konsumen host-nya
  fastbootd (`set_active` userspace, gerbang locked brutal10) dan
  update_engine_sideload — keduanya mensyaratkan recovery tercapai
  dan slot aktif lolos AVB, bukan permukaan pra-LK.
- Preloader menulis balik default/retry-decrement internal
  (ledger lama; syarat successful=0). Tidak dibuka ulang.

### 4.4 Taint bootctrl

- **Storage**: penuh, dengan divergensi validasi §4.2 sebagai
  satu-satunya nuansa. Priority menentukan slot aktif LK/preloader;
  successful/retry menentukan fallback otomatis preloader.
- **Host LK locked**: `set_active:_a/_b` saja, nilai byte hasil
  sepenuhnya ditentukan kode LK, bukan host. Getvar
  current-slot/slot-successful/slot-retry-count adalah baca.
- **Host recovery**: fastbootd set_active/mark/unbootable lewat
  HAL, gerbang locked + AVB slot aktif (brutal10). Tidak ada
  perintah host menulis byte bootctrl mentah di acuan.
- **Host pra-LK**: nol tanpa SLA.

## 5. Virtual-AB message (misc+0x8000, 0x40) — penutup peta

`version` byte0 wajib 2, `magic` u32 tak-sejajar di `+1` =
`0x56740ab0`, `merge_status` di `+5`, `source_slot` di `+6`
(HAL `InitMiscVirtualAbMessageIfNeeded 0xe35c`: cek `0xe3a0–0xe3bc`,
gagal → nol-kan `0x40`, tulis version+magic, simpan; lib baca/tulis
`0x9bf0/0x9cb4` offset `0x8000` len `0x40` persis). Tanpa CRC.
`GetMiscVirtualAbMergeStatus 0xebe8`: status 2 (merging) dengan
source_slot ≠ slot berjalan dilaporkan 0. Konsumennya snapshot
merge update_engine; taint storage + HAL, gerbang recovery yang
sama. Dump acuan: version 2, magic cocok, status 0 — tidak ada
merge tertunda pada state acuan. OTA result misc+`0x1000` u32:
LK baca `0x237e8` (offset `0x1000` len 4, nilai ≠0 = ota-pass),
tulis `0x23858`; tanpa integritas, semantik log/keputusan OTA
saja, tidak divonis lebih jauh.

## 6. Vonis untuk ledger

| Sudut | Vonis | Bukti kunci |
|---|---|---|
| BCB format/integritas | **Tidak ada** — tanpa magic/CRC/versi di semua parser | lib `0x8724/0x827c`, LK `0x236a0/0x23774`, recovery `0xca3ac` |
| BCB parser recovery | command/status/recovery dibatasi; **stage strlen tak terbatas** | `0xca48c`, `0xca598`, `0xca694`, `0xca3e4` |
| BCB parser LK | **strcmp command tak terbatas** 0x440 | `0x23792–0x237b6` |
| Penulis BCB LK | **0x800 byte sebagian tak terinisialisasi** ke misc | `0x236a2–0x23720` |
| Retensi BCB | stage/reserved + argumen sisa persisten sampai clear | lib `0x903c/0x9240`, recovery `0xcac60` |
| Bootctrl validasi | **divergen**: preloader magic+CRC, LK magic saja, HAL CRC saja | LK `0x4b130`, HAL `0xe060–0xe06c` |
| Bootctrl CRC | CRC32 standar 28 byte, bukan MAC; cocok dump acuan | HAL `0xd2cc`, LK `0x5c82c` |
| Taint host | hanya perintah tetap LK locked + HAL sesudah recovery; nol byte bebas | `0x2afe0/0x2a758`, HAL `0xe64c` |
| Virtual-AB/OTA result | terpetakan, tanpa CRC, gerbang sama | HAL `0xe35c`, LK `0x237e8` |

Kelas akhirnya sama dengan vonis brutal16 §4.2, kini dengan bukti:
**MATI OLEH GERBANG sebagai tuas unbrick, HIDUP sebagai peta
diagnosis.** Dump misc unit kelak bisa dibaca persis dengan peta
§2–§5: command/argumen BCB (termasuk reason anti-crack dan
update_package), priority/retry/successful kedua slot + CRC cocok/
tidak (membedakan parser mana yang akan menerima state itu),
merge status, ota result. Cacat overread stage/command dan tulis
tak-terinisialisasi adalah temuan kualitas parser storage-taint;
syarat pemicunya (tulis misc bebas) adalah persis kemampuan yang
tidak dimiliki host pra-auth, jadi tidak menggeser peluang
unbrick dan tidak masuk panel sebagai jalur.

## 7. Cakupan 99% dan pengecualian eksplisit

Klaim yang sah: **99% parser BCB + bootctrl + virtual-AB pada
binary acuan yang dienumerasi di laporan ini** — field/offset/
ukuran, aturan validasi tiap parser, CRC persis, penulis dan
retensinya, taint storage vs host per tahap — sudah dipetakan
dengan bukti hash/offset instruksi. Itu bukan 99% masalah, bukan
99% binary, dan bukan 99% state unit brick.

Pengecualian eksplisit:

1. **State unit brick tidak diketahui**: isi misc (BCB/bootctrl/
   virtual-AB/ota), slot, build, dan apakah flag inisialisasi
   bootctrl LK nol pada boot-nya. Semua vonis acuan V571/LK acuan;
   build lain bisa beda parser.
2. **Penulis BCB/bootctrl di Android userspace** (system/vendor,
   framework, provisioning, alat servis) di luar bahan: siapa
   menulis `--reason=`, `--update_package=`, stage, atau
   men-set successful di Android normal tidak ditunjuk.
3. **Perilaku runtime tidak diuji**: overread stage/command,
   isi sampah penulis LK, skip-write bootctrl, dan penimpaan
   default HAL adalah vonis statis; tidak ada eksekusi/flash/
   sentuh HP dalam putaran ini, dan tidak ada PoC yang dibuat.
4. **Preloader tidak dibedah ulang** sesi ini; baris preloader
   §4.2 adalah ledger lama (partisi-bootlu/fuzz-preloader) yang
   konsisten dengan magic/CRC/dump acuan, bukan bukti baru.
5. Sisa kecil dump misc di `0x8080/0x80c0`, semantik byte
   reserved bootctrl `+0x1b` (getter `0x4b638`), dan
   `recovery_tries` tidak divonis; konsumennya bila ada di luar
   binary acuan yang dienumerasi.
6. Peluang unbrick gratis tidak dihitung ulang putaran ini;
   tidak ada jalur hidup baru yang ditemukan, jadi angka panel
   terakhir tidak digeser oleh laporan ini.

**Vonis akhir brutal18: sudut BCB/bootctrl brutal16 tertutup.
BCB tanpa integritas apa pun dan bootctrl dengan validasi
divergen antar-parser adalah fakta state yang harus dibaca apa
adanya dari dump misc kelak — bukan celah host. Penentu termurah
tidak berubah: bukti tahap gagal Phoenix dan/atau dump misc unit;
tanpa itu, putaran offline berikutnya hanya menutup peta.**
