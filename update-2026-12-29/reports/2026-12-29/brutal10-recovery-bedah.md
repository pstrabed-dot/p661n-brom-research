# Brutal10 — Bedah recovery / update_engine_sideload / fastbootd P661N (29 Des 2026)

Offline saja. Tidak eksekusi, tidak flash, tidak sentuh HP, tidak kirim
pesan. Unit brick anonim. Acuan: `brutal9-lk-recovery-oracle.md` folder
ini; putaran ini membedah binary di dalam vendor_boot acuan yang sama
dan **mengoreksi satu vonis brutal9** (§2).

## Bahan + verifikasi sesi ini (hash dihitung ulang)

| Bahan | Ukuran | sha256 |
|---|---|---|
| `vendor_boot_141_inys.img` | 67.108.864 B | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| vendor ramdisk (LZ4-legacy, file `0x1000`, 24.367.067 B) | — | `8e572b097d6d38d12dca8c6df7e821236c05f529b0a8a93da7cbfd14bfa55a44` |
| ramdisk cpio terdekompresi (689 entri) | 61.816.576 B | `8eb0765e483c44bc3854ecfc5bc39577b45cdf316ac486b76859e2d99eadb55c` |
| `system/bin/recovery` | 1.859.120 B | `000e58443768d3e1a518776f71d3822ea26b541ea7886b682164f8195411b615` |
| `system/bin/update_engine_sideload` | 2.228.096 B | `1af9a2bec86002bde5b9a657200582559234d4bff4c6c611ec9e1405cb243c34` |
| `system/bin/fastbootd` | 1.240.096 B | `e153527f4193b83793bb25f7afe8415ec835b294c6cd8a576ab3104111245fd4` |
| `system/bin/minadbd` | 198.704 B | `ff594cc65d2a5c3cedc16115c6c230c6f12433654ab97b5b7068512bbccb6d9f` |
| `system/lib64/librecovery_ui.so` | 330.096 B | `52d74f1a3e6655835135586780758ef64e1eaf839b0dc4dcb68c3791ae0a4571` |
| `system/etc/security/otacerts.zip` | 1.192 B | `26fb2f1bd9cc3517a6a75a384a595f1dc7c9757aa6b5e89c1d928058af326ed8` |
| `prop.default` | 31.013 B | `da9fa08f1bd3ff505ef2035c1dbe1820906c152bb6a50d112313b10a1fe9d7b1` |

- Header `VNDRBOOT` v4, page 4096, header_size 2128 (`0x850`),
  kernel_addr `0x40080000`, ramdisk_addr `0x51100000`,
  cmdline `bootopt=64S3,32N2,64N2`, dtb_size `0x2ebff`
  (magic DTB `d00dfeed` di file `0x173e040`), ramdisk table 1 entri
  di file `0x176d000`: size 24.367.067, offset 0, **type 1
  (platform)**, nama kosong. Tidak ada entri type 2 (recovery);
  recovery hidup di ramdisk platform.
- **Identitas build acuan persis** (`prop.default`):
  fingerprint `Itel/P661N-GL/itel-P661N:12/SP1A.210812.016/250106V571:user/release-keys`,
  display id `P661N-H334IJKL-T-GL-250106V571`, incremental
  `250106V571`, Android 12 (SDK 31), **SPL `2025-01-05`**
  (`ro.build.version.security_patch` + `ro.vendor.build.security_patch`),
  build date utc `1736147065`, `ro.build.product=p661n_h334`,
  device per-partisi `itel-P661N`, `ro.secure=1`, `ro.debuggable=0`,
  `ro.adb.secure=1`, `ro.virtual_ab.enabled=true`,
  `ro.virtual_ab.compression.enabled=true`,
  `ro.virtual_ab.userspace.snapshots.enabled=true`,
  `ro.vendor.build.dont_use_vabc=true`,
  `ro.product.ab_ota_partitions=boot,system,vendor`.
- Semua offset di bawah = offset file = VA PIE binary bersangkutan
  (`.rodata`/`.text` VA sama dengan offset file di ketiga binary).
  Xref dibuktikan pola ADRP+ADD, bukan tebak string.
- **Peringatan bahan sama seperti brutal9:** acuan ini build V571
  dari unit/riwayat lain, **bukan** dump unit brick. Build, SPL,
  slot, isi misc/metadata/persistent unit brick belum diketahui.

## Vonis ringkas

1. **Koreksi brutal9 §3: sideload incremental exact-source MATI di
   recovery acuan ini, bukan hidup bersyarat.**
   `update_engine_sideload` menolak payload incremental di recovery
   karena snapshot tidak bisa dibuat (§2). Yang bisa sideload hanya
   **full OTA** bertanda tangan releasekey, pre-device cocok,
   timestamp tidak lebih tua (atau downgrade sah), SPL tidak turun
   (atau bit spl_downgrade). Exact-source fingerprint hanya relevan
   untuk full OTA downgrade, bukan lagi syarat utama.
2. **Menu recovery tidak punya "Apply update from ADB".** 12 item
   persis (§1): yang ada **Apply update from SD card**, **Enter
   rescue**, **Enter fastboot**. ADB sideload dicapai lewat rescue
   mode (minadbd), bukan menu ADB. Ini mengubah tanda lapangan
   brutal9 §2: adb diam di menu utama itu normal; sideload siap
   hanya sesudah Enter rescue / BCB sideload.
3. **Gerbang tambahan yang tidak ada di brutal9: loan/PayJoy.**
   Flag loan aktif memblokir sdcard update, adb update, dan wipe
   data di recovery (§1). Status unit brick soal ini belum diketahui.
4. **fastbootd locked: diagnosis + snapshot-update saja.**
   18 command terdaftar persis (§5); download/flash/erase/
   set_active/logical-partition/update-super ditolak locked dengan
   string eksplisit; getvar kaya (system-fingerprint, SPL,
   snapshot-update-status); `snapshot-update cancel|merge` tidak
   dicek locked — satu-satunya tulis sah fastbootd locked, dan
   hanya berguna bila ada snapshot OTA menggantung.
5. **RescueParty MATI untuk unit brick kelas ini** (framework
   Android, tidak ada di ramdisk; butuh boot sampai system_server).
   Rescue **mode** recovery hidup bersyarat rantai recovery utuh.
6. Tidak ada jalur di sini yang membuka BROM/SLA/tulis bebas.
   Peluang unbrick gratis tidak digeser naik; cabang OTA justru
   menyempit ke full OTA resmi yang belum terbukti ada di tangan.

## 1. Menu recovery + gerbang loan

Konstruksi menu di `librecovery_ui.so` fungsi `0x1dbac`, array item
(text, action) berurutan `0x1dbd8–0x1de90`:

| # | Item (offset string) | Action |
|---|---|---|
| 1 | Reboot system now (`0x13964`) | 1 |
| 2 | Reboot to bootloader (`0x13a2f`) | 7 |
| 3 | Enter fastboot (`0x13097`) | 14 |
| 4 | **Apply update from SD card** (`0x13976`) | 2 |
| 5 | Wipe data/factory reset (`0x14738`) | 5 |
| 6 | Wipe cache partition (`0x140dd`) | 6 |
| 7 | Mount /system (`0x1381f`) | 10 |
| 8 | View recovery logs (`0x13eda`) | 9 |
| 9 | Run graphics test (`0x14268`) | 11 |
| 10 | Run locale test (`0x1447f`) | 12 |
| 11 | **Enter rescue** (`0x14907`) | 16 |
| 12 | Power off (`0x14750`) | 8 |

Tidak ada string "Apply update from ADB" di `librecovery_ui.so`
maupun `recovery` (0 hasil); kode adb_install tetap ada di recovery
(`bootable/recovery/install/adb_install.cpp` `0x391dd`,
`Install from ADB complete` `0x3b0a4`) tapi pemicunya action 4 /
rescue / BCB, bukan menu. Di handler menu recovery
(`0xcff54` cmp action 4, `0xcff60` cmp 16=rescue):

- action 4 (adb) dan action lain apply (sdcard) sama-sama memanggil
  `get_payjoy_flag` (impor dari `libbootloader_message.so`,
  PLT `0x1ba250`, definisi lib `0x8a14`, string
  `failed to find PayJoy persistent partition` lib `0x5edf`).
  Byte flag `== 0x3a` → abort dengan
  `Cannot do adb update for device is in loan` (`0x3c0bf`,
  xref `0xcffe4`) atau
  `Cannot do sdcard update for device is in loan` (`0x31dc7`,
  xref `0xd0048`). Wipe data gerbang sama:
  `Cannot do wipe data for device is in loan` (`0x32fe6`).
  `payjoy flag is not 1  err is ` di `0x31d59`.
- Artinya: unit kredit/loan (PayJoy) yang flag-nya aktif **tidak
  bisa** OTA lokal maupun wipe dari recovery, sebagus apa pun
  paketnya. Membaca flag ini dari luar recovery tidak ada jalurnya
  di binary acuan; statusnya baru terlihat bila recovery tercapai
  dan menu dicoba — atau dari dump partisi persistent via LK
  (brutal9 §6, di luar bedah ini).

Syarat lain sebelum install: baterai
(`battery capacity is not enough for installing package: %d%% needed`
`0x37090`; ambang persen persis tidak dipetakan di sini).

## 2. Gerbang paket persisnya (recovery → update_engine_sideload)

Urutan gerbang sebelum payload ditulis. Gagal di gerbang mana pun =
abort sebelum tulis payload (kecuali catatan snapshot §6).

### 2a. Whole-file signature vs otacerts

- `/system/etc/security/otacerts.zip` string recovery `0x38ba4`
  (xref `0xdce28`, `0xdd070`); `failed to verify whole-file signature`
  `0x31e6b`, `Failed to verify package` `0x31e91`,
  `footer is wrong` `0x37ec3` (xref `0xe2258`),
  `whole-file signature verified against RSA key ` `0x39262`,
  `...against EC key ` `0x3785f`, `Verifying update package...`
  `0x324f8`.
- Isi otacerts: **1 sertifikat saja**, `releasekey.x509.pem`
  1.440 B, sha256 file
  `47ab7eb2cab59f96f397e2f11695acd3f606ed6b10fd27b62c4da0b49331ad81`.
  Self-signed, subject=issuer O=TRANSSION, OU=Itel, CN=RoyChen,
  RSA 2048, serial `BD6BAF5C17ED4A85`, berlaku
  2016-07-13 s.d. 2043-11-29, SHA256 fingerprint sertifikat
  `88:26:D2:06:09:F2:B5:64:67:5E:92:DD:D6:55:74:F6:F8:25:89:CA:EF:47:FB:6D:3F:87:50:BD:81:9C:CF:CD`.
  (Algoritma tanda tangan sertifikatnya sendiri sha1WithRSA;
  verifikasi paket memakai kunci publiknya.)
- Konsekuensi: paket modifikasi / scatter / OTA vendor lain /
  zip rakitan sendiri gugur di sini sebelum metadata dibaca.
  Tidak ada kunci kedua (tidak ada testkey/devkey cadangan).

### 2b. Metadata teks `META-INF/com/android/metadata` (`0x33da0`)

Fungsi cek di wilayah `0xd8e20–0xd9c40`, xref kunci:

| Cek | Bukti | Aturan persis |
|---|---|---|
| `pre-device` `0x39dc5` (xref `0xd8e9c`) vs `ro.product.device` `0x3b637` (xref `0xd8e2c`) | split `\|` dibangun di `0xd8f04` (`0x7c02`) | Salah satu nilai pre-device (daftar pisah `\|`) harus sama dengan `ro.product.device` unit. Acuan: device per-partisi `itel-P661N` (prop gabungan disintesis init). `p661n_h334` adalah `ro.build.product`, bukan nilai ini. |
| serial paket `Package is for serial ` `0x330d2`, `ro.serialno` `0x3cb50` (xref `0xd8fd0`) | — | Bila metadata memuat daftar serial, serial unit harus termasuk. Paket retail normal tidak memuatnya. |
| `pre-build-incremental` `0x3b0f5` (xref `0xd9304`) vs `ro.build.version.incremental` `0x3cb5c` (xref `0xd929c`) | — | Bila terisi, harus sama persis incremental unit (acuan `250106V571`). |
| `pre-build` `0x3b10b` (xref `0xd94b4`) vs `ro.build.fingerprint` `0x35855` (xref `0xd944c`) | `Package is for source build ` `0x3587c` (xref `0xd9ad8`, `0xd9b58`) | Bila terisi, salah satu fingerprint sumber (pisah `\|`) harus sama persis fingerprint unit. Inilah exact-source. |
| `post-timestamp` `0x32515` (xref `0xd95b8`) vs `ro.build.date.utc` `0x3494b` (xref `0xd9560`) | `Update package is older than the current build, expected a build newer than timestamp ` `0x3b115`, ` but package has timestamp ` `0x33720`, ` and downgrade not allowed.` `0x35f03` | Timestamp paket lebih tua dari build unit = abort, kecuali downgrade sah di bawah. |
| `ota-downgrade` `0x3d0a7` (xref `0xd96f4`), nilai `yes` dicek `0xd9768–0xd9790` | `Downgrade package must have a pre-build version set, not allowed.` `0x3777b` (xref `0xd9bd8`) | Downgrade hanya bila `ota-downgrade=yes` **dan** `pre-build` terisi (yang lalu wajib exact-source di atas). Tanpa pre-build = abort walau ota-downgrade=yes. |
| `post-build-incremental` `0x35f1f` (xref `0xdaf00` di fungsi SPL/metadata.pb) | — | Dibaca bersama metadata.pb; bukan pengganti pre-build. |

Ada cabang `Skip package metadata check for ota type ` `0x33dbe`
(xref `0xd999c`, return sukses `0xd99bc`): tipe OTA tertentu di
`metadata.pb` melewati cek metadata teks ini. Tipe persis yang
di-skip tidak dipetakan tuntas di putaran ini; cabang ini **tidak**
membuka paket tak bertanda tangan karena gerbang 2a tetap di depan,
dan tidak mengubah gerbang payload 2d.

### 2c. SPL `META-INF/com/android/metadata.pb` (`0x3545f`)

Fungsi `bootable/recovery/install/spl_check.cpp` (`0x3c746`),
wilayah `0xe65d8–0xe6a1c`:

- SPL target dari DeviceState post di metadata.pb
  (`build.tools.releasetools.DeviceState.security_patch_level`
  `0x34a08`); SPL unit dari `ro.build.version.security_patch`
  `0x3c105` (xref `0xdac80`). Acuan: **2025-01-05**.
- `Current SPL: ` `0x3a44e`, ` Target SPL: ` `0x3b67d`,
  `old spl: ` `0x38cb6`, ` new spl: ` `0x3bc19`.
- Target SPL < SPL unit → `Denying OTA because it's SPL downgrade`
  `0x377bd` (xref `0xdcb84`), **kecuali** metadata.pb memasang bit
  spl_downgrade/downgrade:
  `SPL downgrade detected, but OTA package explicitly permitts this...Permitting update anyway. Installing a SPL downgrade OTA can cause /data fail to decrypt and device fails to boot.`
  `0x39296` (xref `0xe6804`). Jadi SPL downgrade bukan mustahil
  mutlak, tapi hanya paket resmi yang secara eksplisit mengizinkan,
  dan risikonya /data gagal dekripsi.
- SPL target tidak terbaca / SPL unit gagal dibaca:
  `Failed to get device's current security patch level. Target SPL is `
  `0x34e02`; ada jalur ` treating this as non-spl-downgrade, permit OTA install...`
  `0x3aa17` untuk keadaan tertentu — jangan diandalkan sebagai celah;
  itu perilaku error-path acuan, bukan janji build unit brick.

### 2d. Payload: incremental ditolak, full menimpa slot target tanpa snapshot

Recovery memilih jalur dari isi zip: ada `payload.bin` (`0x324ec`,
xref `0xd9f70`) + `payload_properties.txt` (`0x353ee`) →
fork `/system/bin/update_engine_sideload` (`0x31df5`, xref
`0xda020`); tidak ada → `META-INF/com/google/android/update-binary`
(`0x34409`, xref `0xda430`) (§7).

Di `update_engine_sideload`, fungsi
`dynamic_partition_control_android.cc` (`0x22a53`) `0xdadbc`:

- `IsRecovery()` gagal → log `IsRecovery() failed.` (`0x18eeb`,
  baris 1246) return false (`0xdaeec`).
- Manifest payload memuat penanda incremental (partisi dengan info
  sumber; loop cek bit6 di `0xdae00–0xdae34`) →
  `Cannot sideload incremental OTA because snapshots cannot be created.`
  (`0x1ed47`+`0x13525`, xref `0xdae64`, baris 1249), lalu bila minor
  version payload == 2 tambahan log
  `Sideloading incremental updates on devices launches Virtual A/B is not supported.`
  (`0x16913`+`0x13531`, xref `0xdaecc`, baris 1252). Return false.
  **Ini gerbang yang membunuh incremental exact-source brutal9.**
  Identifikasi bit6 sebagai penanda incremental disimpulkan dari
  teks log fungsi itu sendiri; pemetaan field proto persisnya
  tidak dibuktikan terpisah (proto lite, tanpa nama field).
- Payload full (tanpa penanda incremental) →
  `Will overwrite existing partitions. Slot ` (`0x1d4d2`) +
  ` may be unbootable until update finishes!` (`0x129d5`, baris
  1258), return true (`0xdb070`).
- Fungsi pasangan `0xdb0a0`:
  `Not using snapshot on VAB device because sideloading.` (`0x1ed11`,
  xref `0xdb1d0`); `Must use snapshot on VAB device when target build supports VAB and not sideloading.`
  (`0x22b75`). Jadi sideload full **tidak** memakai snapshot/COW:
  partisi slot target ditimpa langsung. Gagal di tengah = slot
  target bisa tidak bootable; slot sumber tidak ditimpa payload,
  tapi bootctrl/slot aktif sesudahnya menentukan apa yang dicoba
  boot berikutnya. Ini bukan operasi read-only dan bukan A/B aman
  seperti OTA normal dari Android.
- Di dalam payload tetap ada verifikasi manifest/payload signature
  dan hash (`Verified correct signature ` `0x1225e`,
  `Payload hash matches value in payload.` `0x14495`,
  `ErrorCode::kPayloadTimestampError` `0x112e1`,
  `Timestamp check failed with` `0x12879`): timestamp payload juga
  dicek terhadap build unit, lapis kedua sesudah metadata.
  Downgrade boot image: `Downgrade of boot image is detected, but permitting update because device does not prevent boot image downgrade`
  `0xdc83`, prop `ro.build.ab_update.gki.prevent_downgrade_version`
  `0x16018` — acuan tidak memasang pencegahan itu di prop.default;
  gerbang SPL/timestamp di atas tetap berlaku.
- Partisi yang ditulis = daftar partisi di manifest payload paket
  itu sendiri (bukan daftar tetap binary). `ro.product.ab_ota_partitions=boot,system,vendor`
  di prop acuan adalah daftar OTA build, bukan jaminan isi paket
  lain. Paket full resmi yang tidak memuat lk/preloader tidak akan
  memperbaiki lk/preloader yang rusak, sebagus apa pun sideload-nya.

### 2e. Kasus paket yang lolos, dinyatakan persis

| Paket | Vonis mekanisme acuan |
|---|---|
| Full OTA resmi, pre-device cocok, post-timestamp ≥ build unit, SPL target ≥ SPL unit, tanda tangan releasekey §2a | **Lolos semua gerbang** (satu-satunya kasus bersih). pre-build boleh kosong. |
| Full OTA resmi build sama persis (timestamp sama, SPL sama) | Lolos gerbang timestamp/SPL (tidak lebih tua, tidak downgrade). Tetap menimpa slot target tanpa snapshot. |
| Full OTA downgrade resmi: `ota-downgrade=yes` + `pre-build` = fingerprint unit persis + bit spl_downgrade bila SPL turun | Lolos bersyarat; risiko /data gagal dekripsi dinyatakan binary sendiri. Exact-source wajib di kasus ini saja. |
| Incremental OTA resmi exact-source sekalipun | **Ditolak di §2d** sesudah lolos metadata. Exact-source tidak menyelamatkannya. |
| Full OTA tanpa pre-build tapi timestamp lebih tua / SPL turun tanpa bit izin | Abort §2b/§2c sebelum tulis. |
| Scatter firmware, OTA model lain, zip modifikasi, paket tanpa tanda tangan releasekey | Abort §2a/§2b. Bukan paket sideload. |

Untuk acuan V571, paket bersihnya berbunyi: full OTA resmi
`itel-P661N`, timestamp ≥ `1736147065`, SPL ≥ `2025-01-05`,
ditandatangani kunci §2a. Untuk unit brick, angka pembandingnya
adalah build/SPL unit itu sendiri — yang belum diketahui. Full OTA
resmi P661N tidak terindeks publik di ledger folder ini (brutal8
§9.1, brutal9 §3); ketiadaan di ledger bukan bukti tidak ada di
kanal servis.

## 3. Jalur ADB sideload persisnya

- Pemicu sah: menu **Enter rescue** (action 16) → recovery reboot
  ke rescue (`Rebooting to recovery/rescue...` `0x38506`,
  `boot-rescue` `0x376d3`, argumen `--rescue` `0x3b5cc`) →
  `Waiting for rescue commands...` `0x39209`. Perintah rescue yang
  dikenal string-nya: `sideload` `0x35337`,
  `sideload_auto_reboot` `0x35340`, `wipe_data` `0x3a324`,
  `reboot` `0x39d7c`, `rescue` `0x39d5e`. BCB
  `--sideload`/`--rescue` dari Android/LK adalah pemicu setara
  (mekanisme AOSP; string argumen ada, penulis BCB-nya di luar
  ramdisk ini).
- Transport: minadbd, bukan adbd biasa. Recovery fork
  `/system/bin/minadbd` (`0x3cb20`), FUSE di `/sideload`
  (`0x397b9`), paket tampil sebagai `/sideload/package.zip`
  (`0x33d76`), keluar lewat `/sideload/exit` (`0x3303b`).
  minadbd: `sideload-host:` `0x75dc`, `package.zip` `0x68c6`,
  `bootable/recovery/minadbd/minadbd.cpp` `0x68be`.
  `You need adb 1.0.32 or newer to sideload` `0x34dad`;
  `Now send the package you want to apply to the device with "adb sideload <filename>"...`
  `0x3baf6` wilayah. USB: `sys.usb.config=sideload`, VID `0x18D1`,
  PID `0xD001` (`system/etc/init/hw/init.rc` baris 156–161);
  `Failed to set usb config to sideload` `0x3304a`.
- adbd biasa: service ada (`init.rc` 76–79,
  `--device_banner=recovery`), `init.recovery.mt6833.rc` start adbd
  saat `ro.debuggable=0`, tapi `ro.adb.secure=1` + `ro.debuggable=0`
  = shell adb butuh otorisasi kunci yang sudah dipercaya; menu
  tidak menyediakan Enable ADB. **Jangan hitung adb shell sebagai
  jalur diagnosis unit brick.** Yang tanpa otorisasi hanya
  sideload minadbd, dan itu hanya menerima paket untuk gerbang §2.
- Gerbang loan §1 berlaku juga untuk adb update. Baterai §1 berlaku.

Syarat rantai: seluruh rantai recovery brutal9 §1b (LK + boot +
vendor_boot + dtbo + vbmeta* slot aktif lolos AVB + kernel +
recovery userspace) + layar/tombol bisa memilih Enter rescue +
host adb ≥1.0.32 + paket §2e. Peluang unit: rendah, belum terukur;
lebih rendah dari kesan brutal9 karena menunya bukan ADB dan
paketnya harus full.

## 4. Apply update dari storage (SD card)

- Menu item 4 §1 → `Choose a package to install:` `0x3710a`,
  mount point `/sdcard` `0x397b1` dan `/sdcard_dev2` `0x34597`,
  label `SD card` `0x3774a`. `recovery.fstab` acuan:
  `/devices/platform/11240000.mmc*` `voldmanaged=sdcard1:auto`,
  `/devices/platform/mt_usb*` `vfat voldmanaged=usbotg:auto` —
  jadi kartu microSD dan USB-OTG sama-sama dideklarasikan;
  mana yang benar-benar muncul di pemilih berkas build unit brick
  tidak bisa dipastikan dari acuan.
- Sesudah berkas dipilih, gerbangnya **persis §2** (signature,
  metadata, SPL, payload full saja, loan, baterai). Storage hanya
  mengganti transport; tidak melonggarkan satu gerbang pun.
  Internal storage `/data` yang terenkripsi bukan sumber paket di
  jalur ini (tidak ada menu apply dari internal storage).
- Nilai tambahnya nyata tapi sempit: tidak butuh host adb, dan
  paket bisa disiapkan di kartu. Syaratnya recovery tercapai +
  layar/sentuh/tombol jalan + kartu terbaca + paket §2e + tidak
  loan. Peluang unit: rendah, sekelas §3; keduanya mati bersama
  bila rantai recovery putus atau paket full tidak ada.

## 5. fastbootd command locked

Registrasi command di fastbootd `0x9a524–0x9ab40`, 18 command,
handler dari tabel `0x129180` langkah 8:

| Command | Handler | Locked (acuan) |
|---|---|---|
| `getvar` | `0x91178` | **Boleh** (diagnosis, di bawah) |
| `download` | `0x954ac` | Ditolak: `Download is not allowed on locked devices` `0x10458`, xref `0x95540` |
| `flash` | `0x972f8` | Ditolak: `Flashing is not allowed on locked devices` `0xfdda` |
| `erase` | `0x94bdc` | Ditolak: `Erase is not allowed on locked devices` `0xebcb` |
| `set_active` | `0x9577c` | Ditolak: `set_active command is not allowed on locked devices` `0x11c9c`, xref `0x9580c` |
| `create-logical-partition` | `0x96754` | Ditolak: `Command not available on locked devices` `0x12b9f`, xref `0x967f4` |
| `delete-logical-partition` | `0x96c54` | Ditolak sama, xref `0x96cf4` |
| `resize-logical-partition` | `0x96ed8` | Ditolak sama, xref `0x96f78` |
| `update-super` | `0x9756c` | Ditolak sama, xref `0x97600` |
| `snapshot-update` | `0x979f4` | **Tidak dicek locked** (§6) |
| `oem` | `0x951f4` | Hanya `oem postwipedata userdata` (`0x11c75`) via fastboot HAL; selain itu `Unable to do OEM command` `0xefdd` |
| `gsi` | `0x97708` | `gsi wipe`/`gsi disable` (`wipe` `0xe413`, `disable` `0xd110`); urusan DSU, bukan unbrick |
| `fetch` | `0x97e14` | Ditolak di user build: `Fetch is not allowed on user build` `0x1260d`, xref `0x97e40` (acuan user/release-keys) |
| `reboot`, `reboot-bootloader`, `reboot-recovery`, `reboot-fastboot`, `shutdown` | `0x95e50/0x95f98/0x96224/0x960e0/0x95d0c` | Boleh; masing-masing menghabiskan boot berikutnya |

Tidak terdaftar: `continue`, `boot`, `flashing unlock/lock`,
`oem` bebas. Jadi fastbootd locked tidak bisa boot image, tidak
bisa unlock, tidak bisa dump (`fetch` mati di user build).

- Penentu locked: fungsi `0xa125c` membaca
  `ro.boot.verifiedbootstate` (`0x107f5`), locked = nilai bukan
  `orange` (`0x1203c`, banding 6 byte `0xa12d8–0xa12f8`); prop
  hilang/pendek → locked=1 (`0xa1318`). Fail-closed. Unit brick
  locked normal (green/yellow) = semua penolakan di atas berlaku.
- getvar yang bernilai diagnosis (string + wilayah handler
  `0x91ca8` dst): `is-userspace` `0x11fd5` (=yes membedakan dari
  LK), `current-slot` `0x12948`, `slot-count` `0x11119`,
  `slot-successful` `0x12b46`, `slot-unbootable` `0xf37f`,
  `system-fingerprint` `0xe16e`, `vendor-fingerprint` `0xfd87`,
  `security-patch-level` `0xf6d2`, `snapshot-update-status`
  `0xe93a`, `partition-size` `0xf38f`, `partition-type` `0xebbc`,
  `is-logical` `0x107a6`, `battery-voltage` `0x107b1`,
  `battery-soc-ok` `0xddfc`, `max-download-size` `0x10446`,
  `version-bootloader` `0x10dcf`, `version-os` `0x13248`,
  `serialno` `0x12c43` (catat lokal saja, jangan disebar).
  **system-fingerprint + security-patch-level dari fastbootd
  menjawab syarat paket §2e tanpa layar recovery** — nilai
  diagnosis tertinggi fastbootd untuk cabang OTA.
- Masuk fastbootd: menu Enter fastboot (action 14) atau BCB
  `boot-fastboot`; USB VID `0x18D1` PID `0x4EE0`
  (`init.rc` 170–175), service `fastbootd` `init.rc` 81–84,
  HAL `android.hardware.fastboot@1.0-impl-mtk.so` di ramdisk.
  Syarat rantai sama dengan recovery (brutal9 §1c): AVB slot aktif
  harus lolos sampai recovery userspace. Peluang unit: rendah;
  nilainya diagnosis + §6, bukan tulis bebas.

## 6. Snapshot / merge

- Konfigurasi acuan: Virtual A/B, userspace snapshots (snapuserd,
  service `system/etc/init/snapuserd.rc`, socket `snapuserd`),
  kompresi dinyatakan enabled tapi `dont_use_vabc=true`.
  State snapshot hidup di `/metadata/ota` (string recovery
  `0x3424b`), bukan di partisi yang bisa dibaca host locked.
- Recovery menangani merge saat boot:
  `Update state in recovery:` `0x34724`,
  `Waiting for merge to complete: %.2f` `0x377fd`,
  `Unexpected merge-needs-reboot state in recovery.` `0x361f2`,
  `Device cannot merge while not booting from new slot` `0x3db7e`,
  `Cannot begin a merge if an update has not been verified`
  `0x39a14`, `Snapshots cannot be written in first-stage init or recovery`
  `0x35b73`. Wipe data: `Wipe will be scheduled. Allowing forward merge of snapshots.`
  `0x350dc`; bila status update tidak bisa dicek/diselesaikan,
  wipe ditolak: `Unable to check update status or complete merge, cannot wipe partitions.`
  `0x337e8`.
- fastbootd `snapshot-update cancel|merge` (handler `0x979f4`):
  argumen selain `cancel` (`0x1115b`) / `merge` (`0xeff6`) →
  `Invalid parameter to snapshot-update` `0x12e6f`. Tidak ada
  panggilan cek locked `0xa125c` di handler ini (beda dari
  flash/erase/logical di §5) — disengaja AOSP: membatalkan atau
  menyelesaikan snapshot OTA adalah operasi pemulihan sah di
  perangkat locked. Balasan keadaan: `No snapshot merge is in progress`
  `0xfa75`, `Unable to finish snapshot merge` `0xe1e4`,
  `Could not determine update status` `0xce88`.
- Vonis jalur: **hidup bersyarat sempit.** `cancel` hanya menolong
  bila brick disebabkan OTA VAB yang snapshot-nya menggantung
  (state initiated/snapshotted di /metadata, slot sumber masih
  sehat) dan fastbootd tercapai; ia membatalkan update, bukan
  memperbaiki partisi rusak. `merge` hanya sah bila booting dari
  slot baru yang sudah terverifikasi; memaksa merge ke slot rusak
  adalah tulis yang memperburuk. Tanpa bukti state snapshot
  (getvar `snapshot-update-status` dulu), keduanya bukan langkah
  pertama. Peluang unit: sangat rendah tanpa riwayat OTA
  menggantung yang terbukti; naik jadi nyata hanya bila getvar
  menunjukkan status snapshot bukan none.

## 7. Jalur sah lain yang ada di binary

| Jalur | Bukti | Vonis |
|---|---|---|
| Wipe data/factory reset (menu) | `Wipe all user data?` `0x3771c`, gerbang loan §1, gerbang merge §6 | Hidup bersyarat recovery tercapai + tidak loan. Hanya menolong brick kelas userdata/metadata; menghapus data. Bukan unbrick partisi boot. |
| Wipe cache partition (menu) | `Wipe cache?` `0x39783`, `wipe_cache` `0x35ef2` | Nilai hampir nol di A/B modern (tidak ada partisi cache di fstab acuan). |
| Mount /system (menu) | `Mounted /system.` `0x343cb` | Diagnosis baca saja; tanpa adb shell (§3) tidak ada yang bisa diambil host dari sini. |
| View recovery logs (menu) | `/cache/recovery/last_log` `0x3301a`, `last_kmsg` `0x336a4` | Diagnosis di layar; berguna mencatat build/error persis bila recovery tercapai. |
| Paket non-A/B `update-binary` | `META-INF/com/google/android/update-binary` `0x34409` | Mekanisme hidup: paket bertanda tangan releasekey tanpa payload.bin menjalankan update-binary sebagai root recovery. Praktis mati: tidak ada paket vendor semacam itu di ledger, dan membuatnya butuh kunci §2a. |
| RescueParty (framework) | 0 string rescueparty/disable_rescue di ramdisk | **Mati** untuk brick pre-Android. Rescue mode recovery (§3) adalah hal berbeda dan tetap bersyarat rantai recovery. |
| DSU/GSI (`gsi wipe/disable`, `/metadata/gsi/dsu`) | §5 | Bukan jalur unbrick; hanya membersihkan DSU yang terpasang. |
| `oem postwipedata userdata` fastbootd | §5 | Sempit: pasca-wipe via HAL MTK; bukan tulis partisi bebas. |
| Sideload paket wipe (`read_wipe_package`, `Failed to verify wipe package` `0x3384d`) | string recovery | Tetap butuh tanda tangan otacerts; bukan celah. |

## 8. Tabel vonis per jalur untuk unit brick

| Jalur | Syarat berlapis | Peluang unit* |
|---|---|---|
| LK fastboot (brutal9) | Rantai lk/sspm/mcupm/logo slot aktif | Belum terukur; tetap cek pertama termurah |
| Full OTA via SD card | Recovery tercapai + tidak loan + kartu terbaca + paket full resmi §2e memuat partisi yang rusak | Rendah |
| Full OTA via rescue/adb sideload | Sama, transport minadbd + host adb | Rendah |
| Incremental OTA exact-source | — | **Mati** (§2d), walau paketnya ada |
| fastbootd getvar | Recovery userspace tercapai (AVB lolos) | Rendah; nilai diagnosis tinggi bila tercapai |
| fastbootd snapshot-update cancel | fastbootd + snapshot OTA menggantung terbukti getvar + slot sumber sehat | Sangat rendah tanpa bukti state |
| fastbootd flash/erase/set_active/logical | Unlock (verifiedbootstate orange) | Mati di unit locked |
| Wipe data | Recovery + tidak loan + merge bisa diselesaikan | Rendah; hanya brick userdata |
| RescueParty | Android boot sampai framework | Mati kelas brick ini |
| update-binary non-A/B | Paket bertanda tangan releasekey | Mati praktis |

\*Peluang = penilaian bersyarat dari rantai syarat, bukan angka
terukur; build/slot/isi partisi/loan/snapshot unit brick belum ada
datanya. Urutan nilai tidak berubah dari brutal9 §6 (bukti Phoenix
→ satu boot LK terencana → dump → nilai offline), dengan dua
tambahan: bila fastbootd/recovery tercapai, catat
system-fingerprint + SPL + snapshot-update-status + status loan
sebelum menyentuh menu tulis apa pun; dan pencarian paket sesudah
itu adalah **full OTA**, bukan incremental exact-source.

## Batas + pengecualian eksplisit (99%)

Vonis di atas berlaku 99% untuk **binary acuan V571 + ledger folder
ini per 29 Des 2026**. Pengecualian eksplisit (1% + di luar
cakupan): (a) build/firmware unit brick bisa beda dari acuan V571 —
menu, gerbang loan, penolakan incremental, daftar command, dan
otacerts hanya sekuat asumsi sekelas; garis recovery
boot/vendor_boot antar-build tidak diverifikasi di sini;
(b) isi partisi slot aktif, misc/BCB, /metadata (state snapshot),
partisi persistent (flag loan), dan keadaan sesudah Phoenix unit
brick tidak diketahui — peluang aktual tidak bisa diangka;
(c) pemetaan bit6 manifest sebagai penanda incremental disimpulkan
dari teks log fungsinya, bukan dari definisi proto; tipe OTA yang
melewati cek metadata (§2b) dan ambang baterai persis (§1) tidak
dipetakan tuntas; (d) keberadaan full OTA resmi P661N di kanal
servis tidak terindeks di ledger — ketiadaan bukti bukan bukti
ketiadaan; (e) perilaku rescue/BCB dan penulis BCB dari LK/Android
berada di luar ramdisk ini. Tidak ada eksekusi/flash/sentuh HP/
kirim pesan dalam putaran ini.
