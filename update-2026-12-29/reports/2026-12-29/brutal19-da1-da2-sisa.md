# Brutal19 sudut B — DA1 luar closure + isi handler DA2 pasca-SLA (P661N MT6833)

Tanggal bedah: 29 Des 2026. Offline saja. Tanpa PoC/payload. HP tidak disentuh.

## Acuan binary

- `MT6833_2.bin` 771152 byte, sha256 terverifikasi ulang run ini:
  `fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`
- DA1: file offset `0x39DC`, len `0x51A18` (code `0x51918` + sig `0x100`), VA `0x200000`.
  Semua offset DA1 di bawah = VA.
- DA2: file offset `0x553F4`, len `0x6705C` (code `0x66F5C` + sig `0x100`), VA `0x40000000`.
  Semua offset DA2 di bawah = offset region, VA = `0x40000000+off`.

## Vonis ringkas

1. **DA1 punya tahap input host sebelum registry yang belum masuk ledger.**
   Main DA1 `0x201700` menjalankan sync, environment setting, dan
   `cmd_set_hw_init_parameter` sebelum registrasi perintah `0x20A018` dan
   dispatcher `0x2031FC`. Permukaan pra-SLA DA1 jadi bukan hanya 21 handler
   terdaftar. Dari tahap ini **tidak ditemukan primitif kontrol baru**;
   yang ada konfigurasi sah host (log, project, skip_erase_boot2,
   ufs_provision, dram bug-fix addr) plus dua tepi kelas DoS
   (`len_byte=0`, heap exhaustion). Keyakinan tinggi untuk fakta tahapnya,
   sedang untuk "tidak ada primitif" (konsumen field belum semua tuntas).
2. **"228 fungsi luar closure" sebagian besar bukan kode misterius.**
   Isinya driver varian storage UFS/eMMC, PMIC/I2C/clock, DRAMC/EMI, USB,
   dan library download/format codebase bersama. Library download DA1
   terbukti mati keterjangkauan: entry ada di ops table, nol caller internal
   terbukti selain storage-ctrl life-cycle kode 9 konstan. Keyakinan
   sedang-tinggi.
3. **Tidak ada primitif host-taint pra-SLA baru yang terbukti.**
   Kandidat kedua lama (boot_to wrap `0x20233C`) tetap satu-satunya jalur
   kontrol pra-SLA; run ini tidak mengubah penilaian brutal8/9.
4. **Pasca-SLA, `set_rsc_info` melemahkan policy img_auth secara nyata.**
   Handler `0x6A34` menulis 256 byte ke offset pilihan host di partisi
   bernama mana pun yang ditemukan pir, tanpa cek policy `0x11BEC`, dan
   hanya mengecek `offset < size`, bukan `offset+0x100 <= size`.
   Ini **bukan bypass SLA** — tetap butuh sesi SLA — tetapi di dalam sesi
   SLA ia menembus perlindungan img_auth/dl_forbidden per potongan 256 byte,
   dapat diulang. Keyakinan sedang-tinggi untuk fakta handler; dampak fisik
   ke partisi img_auth bergantung pir/storage ops, belum diuji perangkat.
5. **Dynamic partition map dan sparse parser terikat bounds.**
   Map host divalidasi (magic, nama cocok, range urut/tidak tumpang tindih,
   total ≤ ukuran partisi), sparse write diklip ke range list. Tidak
   ditemukan jalur keluar partisi dari keduanya. Keyakinan sedang.
6. **OTP/eFuse/cert/UFS-config pasca-SLA adalah kemampuan sah sesi SLA**,
   ukuran tetap atau terikat partisi bernama tetap; tidak ada yang
   mengubah sboot/lock/policy table dari handler. Penulis global sensitif
   (lock `0x4006CA98`, policy table `0x40065FB0`, latch SLA) tidak ada di
   band handler. Keyakinan sedang-tinggi.

## Metode dan selisih hitungan

- Recursive-descent Thumb (Capstone) sendiri: call graph BL/BLX-imm, tail
  branch, literal/string xref. Tidak mengikuti TBB/TBH switch table dan
  tidak menyelesaikan semua `blx` register.
- Hitungan fungsi sangat sensitif definisi. Linear sweep 2-byte menghasilkan
  false-positive BL di literal pool/data.
- Hasil run ini: DA1 linear BL-target 893, push-prologue 518. Closure
  handler+dispatcher+recv+EMI+ram_test saja: 183 fungsi. Ditambah main dan
  ops table awal: reachable 709, outside push 155. Ops table penuh
  `0x238E88–0x238FE8`: reachable 924, outside push tinggal 33.
- Angka ini **tidak mereplikasi persis 228/371 ledger** (brutal12/brutal7).
  Itu selisih metode (definisi closure, ops table, switch table), bukan
  bukti ledger salah. Yang menentukan host-taint adalah siapa memanggil
  fungsi dan argumen apa, bukan sekadar di luar closure BL handler.

## DA1 pra-registry (pra-SLA, sebelum command loop)

Urutan main `0x201700` sebelum dispatcher: init runtime `0x2037DC`,
channel init ops `[0x238E98]=0x203030`, `0x209DD4`, sync `0x203758`,
environment `0x203438`, hw_init `0x203560`, ops timer/clock, EMI init,
`0x209E44`, registrasi `0x20A018`, notify SYNC `0x2037BC`, dispatcher
`0x2031FC`.

Registrasi tunggal terkonfirmasi run ini: caller `register_major 0x2030A8`
dan `register_devctrl 0x203100` hanya dari `0x20A018`; dispatcher hanya
dari main; environment/hw_init hanya dari main. Tidak ada registrasi
kedua/dispatcher fallback.

### Sync `0x203758`

- Recv 4 byte; kata harus `0x434E5953` (`SYNC` LE); mismatch → log
  `sync signal mismatch. halt.` lalu loop hang `b.` di `0x2037A4`.
- Notify `0x2037BC` mengirim `SYNC` sama. Kelas: gerbang urutan/DoS sesi.

### Environment setting `0x203438`

- Recv 4 byte, magic harus `0x00010100` (literal `0x203538`); salah → log
  halt + hang loop `0x203522–0x20352C`.
- Recv kedua kapasitas `0x14` ke `buf+0x40`; cek versi DA `0x237F2C`;
  kirim status sebelum menyalin field.
- Field host → runtime params global `0x2713C0`: `+4` log_level,
  `+8` log_channel, `+0xC` system_os, `+0x34` ufs_provision (byte & 3).
- Default runtime `0x2037DC`: packet `+0x10/+0x14=0x1000`, cap
  `+0x18=0x2000000`, project `+0x28=1`, skip_erase `+0x2C=0`.
- Cek versi `0x237F2C`: `0x238D54` mengisi struct `{1,7,4}`; `0x238214`
  membaca word efuse; popcount dibandingkan nilai tersimpan `[sp+0xC]`;
  versi lebih rendah → `0xC0020053`. Ini anti-rollback versi DA, bukan
  gerbang host yang bisa dilonggarkan dari field environment.
- Penilaian: host sah mengatur log/system/ufs_provision. Tidak ada bukti
  field ini melemahkan hash DA2/SLA. `ufs_provision=1 force` paling
  sensitif; konsumen persis runtime `+0x34` di storage init belum
  dituntaskan — jangan klaim provisioning paksa terbukti hanya dari setter.

### HW init parameter `0x203560`

- Magic `0x00010101` (literal `0x203714`); count byte pertama recv kedua,
  maksimum 255 parameter.
- Per parameter: `len_byte` dari recv 4 byte; alloc `0x2097BA(0x40,
  len_byte)` = malloc `0x40*len_byte` + memset nol; recv payload kapasitas
  `len_byte` (framing clamp); discriminator di payload `+8`.
- Cabang: `1` charger → pointer global `0x271170` (tidak di-free);
  `2` project → memcpy `0x18` ke `0x271008`, runtime `+0x28` =
  `[0x271008+0x14]`; `3` dram → u64 payload `+0x18` ke `0x271078`;
  `4` setting → payload `+0x14` ke runtime `+0x2C` skip_erase_boot2;
  selain itu free.
- Batas: `len_byte>=1` → alloc ≥ `0x40`, payload ≤ `len_byte`, baca field
  `+8/+0x14/+0x18` dan memcpy `0x18` di dalam alloc nol. Payload pendek =
  field nol, bukan OOB.
- Tepi `len_byte=0`: alloc `malloc(0)`, recv kapasitas 0, baca discriminator
  `[alloc+8]` berpotensi OOB heap read. Perilaku allocator dan isi heap
  belum dibuktikan; host toh bisa mengatur project/skip_erase/dram addr
  secara sah lewat parameter normal. Kelas: kandidat tepi belum terbukti,
  nilai primitif lemah/DoS, bukan bypass.
- Count 255 + parameter tipe 1 berulang membocorkan alloc dan menimpa
  `0x271170`: heap exhaustion = DoS pra-registry.
- Project runtime `+0x28` relevan ke DA2 (brutal17: cabang YOCTO
  `+0x28==2` di partition lookup). Host DA1 memang bisa menyetelnya
  sebelum DA2; konfigurasi sah, bukan pelemah SLA itu sendiri.
- Konsumen `0x271170`/`0x271008`/`0x271078`: literal occurrence hanya di
  writer (dan default init `0x203854` untuk `0x271078`). Konsumen mungkin
  lewat base struct terhitung; nol literal bukan bukti mati.

### DA2 tidak menjalankan environment/hw_init sendiri

String environment/hw_init ada di DA2 (offset ±`0x4DE6F–0x4E13B`), tetapi
magic `0x00010100`/`0x00010101` dan pointer string itu tidak ada di wilayah
kode DA2. Main DA2 `0x1CD0` membaca boot-arg `0x4006ED50` magic
`0xFE4A4D42`, menyalin runtime params ke `0x400727D8`, lalu
`registry_pra 0x11B68`, notify, dispatcher `0x7160`. Jadi nilai environment/
hw_init dibawa DA1→DA2 lewat boot-arg; string DA2 sisa codebase bersama,
bukan permukaan pra-SLA DA2 yang hidup.

## DA1 luar closure per klaster

- `0x205000–0x20A000`: 58 push, dominan UFS/RPMB.
- `0x20A000–0x211000`: 67 push, dominan SD/eMMC.
- `0x201000–0x205000`: 13 push library bootstrap/storage.
- `0x234000–0x239000`: 17 push USB/assert.
- DRAMC/EMI/PMIC `0x211000–0x234000` masuk reachable bila ops table penuh
  + main dihitung; bukan sisa mati.
- Sisa 33 push di luar reachable ops-penuh: subfungsi thread/list
  `0x20156C`, UFS OTP `0x207A64/0x207AEC/0x207B68`, eMMC OTP/boot
  `0x20AB18/0x20FAD4/0x20FDE8`, SD/eMMC tuning/block
  `0x20C714/0x20CA1C/0x20CADC/0x20CBC8`, USB resource/assert dan subfungsi
  `0x2346C8…0x236F3C`. Sebagian dipanggil dari switch TBB yang descent
  tidak ikuti; bukan otomatis mati total.
- Pointer table `0x239074…0x23A2A8` menunjuk I2C/PMIC/RTC/USB: ops varian,
  bukan registry perintah host.

### Ops table dan library download mati

Ops/platform struct `0x238E88–±0x238FE8`: framing/recv/send, channel, WDT,
timer, clock, I2C/PMIC, USB, EMI (`0x233D68/0x233E44/0x233E64/0x234170`,
ram_test `0x233FA4`), storage checksum/pir, storage library
`+0x108 0x201E40` / `+0x10C 0x201F78` / `+0x110 0x201FBC` /
`+0x114 0x202018`, UFS ops mulai `0x238FAC`, eMMC ops mulai `0x238FCC`.

- `0x201E40` download/format library, `0x201F78` validasi tipe storage,
  `0x202018` storage_flush: nol BL caller linear; scan deref ops
  `+0x108/+0x10C/+0x114` hanya menemukan field struct UFS/eMMC.
- Satu-satunya terbukti dipanggil handler DA1: `0x201FBC` storage-ctrl
  dispatch lewat handler storage_life_cycle `0x202FC4`, argumen
  `(dev, 9, 0, 0, 0, 0, 0)` — kode 9 konstan.
- UFS ctrl `0x208D80` switch kode 1–18 (TBB `0x208DA0`): kode 5 =
  `ufs_aio_otp_get_lock_status 0x207AEC`, kode 9 = life-cycle descriptor,
  kode 12 = indirect `[dev+0x1C4]`, 13–18 tulis field konfigurasi dev.
  Handler DA1 hanya memakai kode 9; kasus lain tidak host-tainted dari
  handler terdaftar.
- Vonis: library download/upload/read/format DA1 ada di binary + ops
  table, tidak terdaftar, tidak ada pemanggil internal terbukti untuk
  entry download/validasi/flush. Mati oleh keterjangkauan, bukti lebih
  persis dari sekadar registry. Pengecualian lama tetap:
  `cmd_sram_write_test 0x202E74` mati ganda feat konstanta 0, rantai
  `check_parameter 0x2021A0`/`download_data 0x201CFC` sudah diaudit ledger.

### Kandidat primitif DA1

Tidak ada yang baru terbukti. Boot_to wrap tetap kandidat kedua lama
(brutal8/9, kontrol bersih ±5–10% bersyarat). Tepi hw_init `len_byte=0`
dan heap exhaustion kelas DoS belum terbukti lebih dari itu.

## DA2 pasca-SLA per kelompok handler

Semua di bawah **pasca-SLA** kecuali disebut lain. Handler mati konstanta
(`0xE0003` ctrl_read_register `0x65C8`, `0x20009` set_register_value
`0x664C`, `0x20010` set_update_fw `0x6CA0`) isinya lengkap di binary;
gerbang registrasi konstanta brutal14 adalah alasan mati, bukan isi aman.

### `set_rsc_info 0x6A34` — pelemah policy utama

- Recv struct kapasitas `0x148` ke stack; field: `+0x00` u64 offset,
  `+0x08` nama partisi, `+0x50` dtbo_index (hanya dilog), data tulis
  mulai `+0x48` panjang `0x100`.
- Lookup nama `pir_get_partition_info 0x74B4`; cek hanya
  `offset < part_info size`; gagal → `0xC004000B`.
- Tulis via storage ops `0x40064D00` entry `+4` (write `0xBFE0`) ke
  `part_offset + offset_host`, panjang `0x100`.
- Tidak ada cek policy `0x11BEC`/img_auth/dl_forbidden di handler, dan
  tidak ada cek `offset+0x100 <= size`: tulis bisa menyeberang akhir
  partisi bernama bila offset dekat akhir, bergantung storage ops/GPT.
- Nama host bebas: jalur tulis 256 byte ke partisi bernama mana pun yang
  ditemukan pir, berulang dengan offset berbeda. Pasca-SLA, jadi bukan
  bypass SLA; melemahkan img_auth di dalam sesi SLA.
- Belum diverifikasi: apakah storage ops bawah membatasi, dan apakah nama
  seperti lk/preloader/mcupmfw benar ditemukan pir pada layout acuan.

### `set_dynamic_partition_map 0x6ED4` + konsumen

- Handler kecil: alloc `0x148` ke global `0x400691FC` bila nol, memset,
  recv `0x148` dari host, tanpa parsing di handler.
- Konsumen di download: `0x273C` cek magic `0x534D5348` (`HSMS`), nama
  `+8` cocok nama partisi, field `+0x50` nonzero; `0x2778` salin entries
  `+0x48` sepanjang `0x100` (16 entry stride `0x10`); `0x27B8` validasi
  range urut, tidak tumpang tindih, total ≤ ukuran partisi, hasilkan
  range list `0x180`.
- Sparse/bulk write `0x20C8` memakai `0x2960` mengklip offset+panjang ke
  range list; di luar range → `0xC0010001`.
- Vonis: map tidak bisa mengarahkan tulis keluar partisi/dynamic range
  selama validasi `0x27B8` berlaku. Tidak ditemukan bypass policy nama
  lewat map.

### Sparse parser `0x2324`

- State machine 0–5 (TBH `0x239C`): header file `0x1C` ke ctx global
  `0x400691A8`; chunk header `0xC`; tipe chunk `0xCAC1` RAW / `0xCAC2`
  FILL / `0xCAC3` DONT_CARE / `0xCAC4` CRC32, selain itu
  `0xC0040005`.
- Sisa chunk = `blk_sz * chunk_sz` umull 64-bit ke ctx `+0x30`; RAW tulis
  via `0x20C8` terklip range; FILL alloc `0x200000` pola u32, tulis per
  potongan; DONT_CARE lewati (erase ditangani `0x2280` +
  disable_sparse_erase); CRC lewati 4 byte.
- Tidak ada cek total_sz vs chunk_sz, tetapi tulis tetap terklip range
  list/partisi dan panjang chunk packet. Tidak ditemukan overflow
  primitif; offset/panjang 64-bit.

### OTP / eFuse

- `read_otp 0x5660` / `write_otp 0x5898`: offset+length u32 host, cek
  terhadap ukuran partisi `otp` tetap (offset < size, length ≤ sisa),
  alloc length, storage ctrl kode 3 lalu read/write ops. Terikat partisi
  otp; bukan jalur partisi bebas.
- `lock_otp 0x6348` / `check_otp 0x63E0`: lookup `otp`, storage ctrl,
  kirim status. Kemampuan sah pasca-SLA.
- `write_efuse 0x5B40` / `read_efuse 0x5C20`: alloc tetap `0x62D4`, recv
  tetap + arg `0xF8`, panggil ops `0x40064D70`. Tidak ada ukuran host.
  Fuse write pasca-SLA bisa berdampak lock/ARB masa depan — itu sifat
  sesi SLA, bukan pelemah gerbangnya.

### `set_cert_file 0x6BA4`

- Alloc tetap `0x8000` global `0x400692E4`, recv kapasitas `0x8000`,
  tipe storage `0xBB3C`, layout partisi `0xBB8C`, tulis `0xA290` ke
  partisi cert raw. Tanpa verifikasi tanda tangan di setter (brutal15).
  Pasca-SLA; cert buruk berdampak boot berikutnya, bukan bypass SLA.

### `set_ufs_config 0x11FC8` (bersyarat)

- Registrasi bersyarat MMIO `0x11C10060 & 0x100` + gate `0xBC54`
  (brutal14). Isi: struct host, log `force_provision`, `tw_size_gb`,
  `tw_no_red`, panggil ops `0x40064D30` berulang untuk LU config.
  Berpotensi destruktif provisioning UFS, tetapi pasca-SLA dan bersyarat
  registrasi; bukan jalur pra-SLA.

### Format, start_dl, shutdown, setter kecil, get-info

- Format/format_partition: jalur erase storage ops + skip section +
  pengecualian sgpt sudah dipetakan brutal14/15; run ini tidak menemukan
  penulis policy/latch dari handler format.
- `start_dl_info 0x62EC`: alloc, lookup `flashinfo`, panggil `0xB640`/
  `0x1E34`, tulis dl_record. Pasca-SLA; tidak ada cek policy terlihat
  untuk flashinfo, dampaknya catatan download, bukan img_auth.
- `shutdown 0x540C`, `set_reboot 0x6B60` (recv → `0x430DC`),
  `switch_usb 0x55D0`, `set_battery_opt 0x5E20`, `battery 0x653C`,
  `disable_emmc_reset 0x64D8`, `life_cycle 0x6E20`,
  `disable_sparse_erase 0x6E8C` (flag runtime `+0x30` satu arah, dikenal
  brutal14): kemampuan sesi SLA, tidak mengubah gerbang.
- Get-info (ram/packet/emmc/nand/nor/ufs/usb_speed/dram_type/random/hrid/
  chip_baseband/part_tbl_cat): input host nol/konstan, kirim data baca.
  Tidak ada policy yang dilemahkan.
- Penulis global sensitif dari band handler: lock global `0x4006CA98`
  occurrence hanya di getter `0x45D84`; policy table `0x40065FB0` hanya
  di wilayah seclib `0x4A858+`; sboot getter `0x1660` dari seclib/efuse.
  Runtime `+0x30` writes di band handler hanya disable_sparse_erase
  `0x6EAA` (dan struct lokal read_efuse `0x5CD4`). Tidak ada handler yang
  menulis latch SLA, registry, policy, sboot/lock, cap runtime `+0x18`,
  atau packet length.

## Tabel pra vs pasca SLA

| Jalur | Kelas | Vonis |
|---|---|---|
| DA1 sync/environment/hw_init | pra-SLA, pra-registry | konfigurasi sah + DoS tepi; tanpa primitif terbukti |
| DA1 21 handler terdaftar | pra-SLA | tertutup ledger; boot_to wrap kandidat kedua lama |
| DA1 library download/ops varian | pra-SLA tapi mati keterjangkauan | nol caller terbukti selain ctrl kode 9 |
| DA2 registry pra (sentinel, dispatcher, 4 devctrl) | pra-SLA | gerbang tunggal SLA, brutal14 |
| DA2 `set_rsc_info` | pasca-SLA | **melemahkan img_auth** 256B/panggilan, tanpa policy |
| DA2 dynamic_map + sparse | pasca-SLA | terikat bounds partisi/range |
| DA2 OTP/eFuse/cert/UFS-config/format | pasca-SLA (UFS-config bersyarat) | kemampuan sah sesi SLA, destruktif sesuai fungsi |
| DA2 register/update_fw handler | mati konstanta | isi ada, tidak terdaftar |
| DA2 get-info/setter kecil | pasca-SLA | baca/flag sesi, tanpa pelemah gerbang |

## Audit vs ledger

- brutal8/9: boot_to wrap tidak berubah; run ini menambah permukaan
  pra-registry yang belum tercakup framing "22/22 handler tertutup".
- brutal14: registry/pasca-SLA dan handler mati konstanta terkonfirmasi;
  isi handler yang dulu belum dibedah kini dipetakan, `set_rsc_info`
  temuan pelemah policy baru di dalam sesi SLA.
- brutal15: routing download dan cert tanpa verify setter konsisten.
- brutal16/17: policy/sw_id dan mismatch nama tidak berubah; project
  runtime `+0x28` kini terbukti bisa disetel host di tahap hw_init DA1,
  tetap konfigurasi sah.
- Tidak ada lead tertutup yang didaur ulang sebagai temuan baru.

## Pengecualian eksplisit

- Konsumen runtime `ufs_provision +0x34`, skip_erase_boot2 `+0x2C`, dram
  bug-fix addr `0x271078`, charger pointer `0x271170` belum dituntaskan
  sampai ujung driver.
- Perilaku `malloc(0)` dan isi heap untuk hw_init `len_byte=0` belum
  dibuktikan; kelas DoS sementara.
- Dampak fisik `set_rsc_info` ke partisi img_auth (pir menemukan nama apa,
  storage ops membatasi apa, tulis menyeberang akhir partisi) belum diuji
  perangkat; fakta handler saja.
- Descent tidak mengikuti TBB/TBH dan semua `blx` register; sebagian
  fungsi switch-case tampak luar closure padahal terjangkau. Hitungan
  fungsi tidak mereplikasi persis ledger.
- State unit brick tidak diketahui dari run ini; tidak ada klaim
  cara gratis unbrick. SLA tetap gerbang tunggal permukaan flash.

## Keyakinan per vonis

- Tinggi: tahap environment/hw_init DA1 pra-registry; DA2 string sisa
  codebase; registrasi DA1 tunggal.
- Sedang-tinggi: library download DA1 mati keterjangkauan; fakta handler
  `set_rsc_info` tanpa policy; tidak ada penulis global sensitif di band
  handler DA2.
- Sedang: tidak ada primitif pra-SLA baru; dynamic_map/sparse terikat
  bounds; tepi hw_init kelas DoS.
- Belum tervonis: konsumen field hw_init sampai driver, dampak fisik RSC,
  provisioning paksa UFS dari `ufs_provision=1`.
