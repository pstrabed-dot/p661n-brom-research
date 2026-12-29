# Brutal13 — Recovery dalam P661N: minadbd, parser payload/proto, filesystem SD, input UI

Tanggal bedah: 29 Des 2026. Offline murni, analisis statis.
**Tidak ada eksekusi binary, tidak ada flash, tidak ada sentuh HP, tidak ada kirim pesan.**
Unit brick anonim; tidak ada identitas pemilik/unit di laporan ini.
Titik berangkat: `brutal10-recovery-bedah.md` + `brutal12-cakupan99.md` (folder sama).
Tugas ini menutup lubang brutal12 §3.4: protokol minadbd, parser payload/proto
update_engine, parser filesystem SD, input sentuh/tombol `librecovery_ui`, auth adbd,
merge snapshot internal. Brutal10 baru memetakan gerbangnya; di sini parsernya.

## 0. Vonis ringkas

1. **Tidak ditemukan bypass baru.** Semua parser yang dibedah berada di belakang
   gerbang yang sudah dipetakan brutal10, atau permukaannya sempit dengan cek
   rentang yang terbukti di instruksi.
2. **Temuan baru terpenting — `.map` di SD adalah taint pra-signature terkuat di
   userspace recovery.** Isi file `.map` (ukuran, block size, ranges, dan **path
   block device bebas**) diparse dan path itu dibuka `O_RDONLY` sebelum whole-file
   signature paket hasil FUSE diverifikasi. Itu baca-arbitrer sebagai "paket",
   bukan tulis, dan hasilnya tetap masuk verifier. Bukan eksploitasi terbukti.
3. **Temuan vendor baru — anti-crack.** Reason `trigger_anti_crack_exception`
   mengunci recovery ke menu Reboot/Power off saja. Gerbang tambahan penyempit
   jalur sah, di luar peta brutal10. Siapa menulis reason itu tidak diketahui.
4. **Auth minadbd memang dilewati di state sideload/rescue** (bukan shell bebas):
   dispatcher service allowlist persis, mode rescue vs sideload dipisah flag.
5. **Urutan payload bersih:** header → metadata signature (bila mandatory) →
   proto manifest → per-op **hash dicek sebelum decompress/tulis**. Decompressor
   (bz2/xz/brotli/bsdiff/puffdiff) hanya menerima data yang hash-nya lolos,
   pada jalur paket bertanda tangan.
6. **Parser filesystem SD sesungguhnya tidak ada di bahan.** FAT/exFAT ada di
   kernel built-in boot image; vendor_boot acuan tidak memuatnya. Ini
   pengecualian terbesar laporan ini (lihat §10).
7. Peluang unbrick gratis **tidak berubah** dari brutal12 (±0,1–1,8%, tengah
   ±0,5%, penilaian bersyarat). Brutal13 tidak menambah jalur hidup; ia
   menutup permukaan yang sebelumnya belum dienumerasi.

## 1. Bahan dan hash

Sumber: `vendor_boot_141_inys.img`, 67.108.864 B,
sha256 `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188`.
Header `VNDRBOOT` v4, page 4096, header_size 2128 (`0x850`),
kernel_addr `0x40080000`, ramdisk_addr `0x51100000`,
cmdline `bootopt=64S3,32N2,64N2`, dtb_size 191.487, dtb_addr `0x47c80000`.
Ramdisk LZ4-legacy di file `0x1000`, 24.367.067 B,
sha256 `8e572b097d6d38d12dca8c6df7e821236c05f529b0a8a93da7cbfd14bfa55a44`.
Cpio 61.816.576 B, 689 entri,
sha256 `8eb0765e483c44bc3854ecfc5bc39577b45cdf316ac486b76859e2d99eadb55c`.
Semua cocok brutal10. Build acuan V571, Android 12, SPL `2025-01-05`.

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `system/bin/minadbd` | 198.704 | `ff594cc65d2a5c3cedc16115c6c230c6f12433654ab97b5b7068512bbccb6d9f` |
| `system/bin/recovery` | 1.859.120 | `000e58443768d3e1a518776f71d3822ea26b541ea7886b682164f8195411b615` |
| `system/bin/update_engine_sideload` | 2.228.096 | `1af9a2bec86002bde5b9a657200582559234d4bff4c6c611ec9e1405cb243c34` |
| `system/bin/fastbootd` | 1.240.096 | `e153527f4193b83793bb25f7afe8415ec835b294c6cd8a576ab3104111245fd4` |
| `system/bin/adbd` | 2.112.416 | `ea2188e1d49acba1bd391c9bd7a982117f9f14e18c3c4b390e6337038aacdf8d` |
| `system/bin/snapuserd` | 848.360 | `02372181903837571599e19d8d8b7ad24727c2c54f2a3d2d02971d65578fa073` |
| `system/lib64/librecovery_ui.so` | 330.096 | `52d74f1a3e6655835135586780758ef64e1eaf839b0dc4dcb68c3791ae0a4571` |
| `system/lib64/libfusesideload.so` | 52.984 | `851a03beed27312e923061e5f200353f0a14b572a6b694b801ca424edcd82701` |
| `system/lib64/libziparchive.so` | 79.768 | `0e0b6a6b1d34aab681bb562c1d468b44e3c50d9af8c2a99c8507b1307d1337e5` |
| `system/lib64/libfs_mgr.so` | 526.296 | `104aa6d7a5f7942612926ce57eff90225d23b505a2c97529e452ac6c73f29b7e` |
| `system/lib64/liblp.so` | 165.512 | `524e991935c7adb9631aa71236ca29d2008f021e60a8e2a2c6bd1ba73318916e` |
| `system/lib64/libfec.so` | 78.064 | `da1be2a93d3e17c62dc54b6c68031e2c7b38df70b883b574098fce71bf5186b9` |
| `system/lib64/libprotobuf-cpp-lite.so` | 482.432 | `8ee4bce785b01da9d5ca38de8f903c104f53bc644acfc2834114e92ba2f816e1` |
| `system/lib64/libpng.so` | 230.688 | `1834675b4f78c04b6270f0ad1230a488f794a7ef29689f7f51e1b304bc2208e0` |
| `system/etc/recovery.fstab` | 6.274 | `5fe44705472b27ac4ed60e104e63713cc101bb2478671285b5b8d4db01e3c337` |
| `init.recovery.mt6833.rc` | 1.266 | `3e4b6080151657b9cf5911391e2195348e7ab122f8ca244077ed3627048b4318` |
| `system/etc/init/hw/init.rc` | 6.003 | `fed76f351520c2ab9183c0f993f374482fd031ab2e8eb038b953defc412e8b56` |

Offset di laporan ini = offset file = VA PIE binary terkait, kecuali disebut lain.
Xref string hanya dikutip bila pola ADRP+ADD/LDR terverifikasi dalam jendela dekat
atau dari nama fungsi MiniDebugInfo + call site. Anotasi string otomatis yang
melewati batas fungsi tidak dipakai sebagai bukti.

### Metode baru: MiniDebugInfo

Semua binary utama punya `.gnu_debugdata` (ELF symtab terkompresi XZ), diekstrak
statis tanpa eksekusi. Jumlah simbol `nm`: minadbd 373, recovery 1.257,
update_engine_sideload 3.753, librecovery_ui 182, libfusesideload 16,
libziparchive 90, libfs_mgr 205, liblp 42, libfec 26, libprotobuf-cpp-lite 147,
snapuserd 2.090. `adbd` tidak punya `.gnu_debugdata`.

Ini memberi nama fungsi nyata dan menutup sebagian "penyebut recovery" kosong di
brutal12, tetapi **bukan** closure baris-per-baris: fungsi static tak bernama
tetap ada, dan tidak semua simbol dibaca. Klaim cakupan di §10 dibatasi ke
permukaan yang benar-benar dienumerasi di laporan ini.

## 2. Temuan vendor di luar AOSP murni

### 2.1 Anti-crack: `tran_anti_crack_exception`

- Fungsi `tran_anti_crack_exception(Device*)` di recovery `0xd1714`,
  dipanggil `bl 0xd1714` di `0xcf190`.
- String pemicu `trigger_anti_crack_exception` `0x3c091`, xref `0xce55c`,
  dibandingkan dengan reason perangkat di `0xce504–0xce570`.
- Di dalam fungsi: `Custom recovery UI. ` `0x38b3a` xref `0xd1754`;
  `Error: Trigger anti-crack exceptions. ` `0x3a32e` xref `0xd177c`;
  ` Your can reboot or power off now.` `0x370d4` xref `0xd17b8`.
- Menu hanya dua item: ` Reboot system now` `0x324a3` xref `0xd1850` dan
  ` Power off` `0x370fd` xref `0xd1874`.

Makna: bila reason BCB/bootloader bernilai persis string pemicu itu, recovery
terkunci ke reboot/power-off — tidak ada SD update, tidak ada rescue, tidak ada
wipe. Ini gerbang tambahan di luar brutal10 dan sifatnya menyempitkan jalur sah,
bukan celah. **Belum diketahui:** siapa menulis reason itu (LK? preloader?
userspace?), apakah relevan ke unit brick, dan apakah reason bisa dibersihkan
tanpa tulis partisi. State unit tidak diketahui (§10).

### 2.2 DLC / TKV / tranfs (belum dibedah, jangan diklaim)

- `tran_rm_dir` `0xf4d04`, `tran_get_file_path` `0xf5140`.
- String `/tranfs/recovery/` `0x365a0` xref `0xf51ac`; `/tranfs` `0x34f07`
  xref `0xf9c2c`.
- `ro.default.tran.dlc_support` `0x3ba4b` xref `0xcb4d4`;
  `tkv tran_dlc_support value=1,DLC support` `0x34892` xref `0xcb604`;
  `tkv tran_dlc_support value!=1,DLC not support` `0x31d21` xref `0xcc4bc`.

Fungsi pastinya tidak divonis di laporan ini. Dicatat sebagai permukaan vendor
yang belum dienumerasi, masuk pengecualian §10.

### 2.3 Gerbang lama tetap berlaku

Loan/PayJoy memblokir sdcard update, adb update, wipe data bila flag aktif
(brutal10). Bukti string di recovery: `Cannot do sdcard update for device is in
loan` `0x31dc7`, xref `0xd004c`. Anti-crack di atas adalah lapisan kedua yang
independen dari loan.

## 3. minadbd: transport, auth, dispatcher

`minadbd` AArch64 PIE, entry `0xd000`, `.rodata 0x5de0`, `.text 0xd000+0x1f22c`.
NEEDED penting: `libadbd_auth.so`, `libadbd_fs.so`, `libfs_mgr.so`,
`libext4_utils.so`, `libcrypto.so`, `libselinux.so`, HAL health 2.0.
Jadi minadbd bukan stub: ia membawa stack adb daemon yang cukup penuh secara
statis (transport, auth, USB FunctionFS, socket service, FUSE sideload).
Import auth/crypto terverifikasi: `adbd_auth_get_public_keys`,
`adbd_auth_notify_auth/disconnect`, `adbd_auth_prompt_user`,
`adbd_auth_prompt_user_with_id` (weak), TLS connect/disconnect,
`RSA_verify`, `SHA256`, `RSA_generate_key_ex`, `RSA_new`, `RSA_set0_key`,
`EVP_PKEY_get1_RSA/set1_RSA`. `libadbd_fs.so` hanya mengekspor `adbd_fs_config`.

### 3.1 Main dan mode

- `main` `0xd054`; `SetMinadbdSocketFd(int)` `0xd970`;
  `SetMinadbdRescueMode(bool)` `0xd97c`; `daemon_service_to_socket` `0xd98c`;
  `daemon_service_to_fd` `0xd994` (ukuran `0x79c`).
- Argumen `--socket_fd` string `0x719f` xref `0xd140`; error
  `minadbd has invalid arguments, argc: ` `0x7e91` xref `0xd230`;
  `Failed to get minadbd socket` `0x7b2b` xref `0xd510`.
- Alur terbukti dari call site: parse fd `strtoll` + cek `fcntl`;
  `SetMinadbdSocketFd` di `0xd2bc`; bandingkan argc dengan 4 di `0xd2c0`;
  `SetMinadbdRescueMode` di `0xd2cc`; string mode `rescue` `0x7822` xref
  `0xd2d4`, `sideload` `0x68e4` xref `0xd2e0`; lalu `signal`,
  `init_transport_registration` `0x1bb30` dipanggil `0xd308`,
  `usb_init` `0x22b74` dipanggil `0xd30c`, `fdevent_loop` `0x156a4`
  dipanggil `0xd320`.
- Flag rescue global byte di sekitar `0x2f390`; socket fd global di sekitar
  `0x2f2c0`. Mode ditentukan recovery saat fork, bukan oleh host.

### 3.2 Dispatcher service persis (`daemon_service_to_fd` `0xd994`)

1. `reboot:` string `0x5f07`, cek di `0xd9c8–0xd9d4`. Argumen sesudahnya hanya
   diterima bila persis salah satu: `bootloader` `0x5f0f` cek
   `0xdac0–0xdad8`; `rescue` `0x7822` cek `0xdb00–0xdb18`;
   `recovery` `0x5de0` cek `0xdb40–0xdb58`; `fastboot` `0x6fa0` cek
   `0xdb80–0xdb98`. Selain itu return -1 di `0xdba0`.
   Handler `RebootHostService` `0xe130`: target dipetakan ke kode berbeda,
   lalu `WriteCommandToFd` `0xef2c` dan `WaitForCommandStatus` `0xf02c`;
   gagal bisa `exit(2)`/`exit(3)`. Host tidak bisa reboot ke target bebas.
2. Bila flag rescue aktif (`0xda10–0xda18`):
   `rescue-install:` `0x7700` xref `0xda1c–0xda20` → `RescueInstallHostService`
   `0xe2d0`; `rescue-getprop:` `0x5f1a` xref `0xdcb8–0xdcbc` →
   `RescueGetpropHostService` `0xe328` (ukuran `0x6ac`);
   `rescue-wipe:` `0x5f2a` xref `0xdd24–0xdd28` → `WipeDeviceService` `0xe9d4`.
   `sideload-host:` tidak masuk cabang rescue.
3. Bila flag rescue tidak aktif: string persis `sideload:` (9 byte) dicek
   manual di `0xdc34–0xdc64`; bila cocok lompat `0xe124`, `exit(4)`.
   `sideload-host:` `0x75dc` xref `0xdc68–0xdc6c` → `SideloadHostService`
   `0xed64`. Rescue service tidak tersedia di mode sideload biasa.

Tidak ada service shell/sync/forward di dispatcher ini. Permukaan host =
4 target reboot + (rescue: install/getprop/wipe) atau (sideload: host-install).
`rescue-install:` dan `sideload-host:` pada akhirnya memakai jalur FUSE yang
sama, `RunAdbFuseSideload` `0xf218`; bedanya mode/flag dan status akhir.

`RescueGetpropHostService` `0xe328` membaca allowlist properti, antara lain
`rescue.battery_level` `0x60ee`, `ro.build.id` `0x7ce3`, `ro.product.device`
`0x7cef`, `ro.product.name` `0x7d01`, `ro.product.model` `0x83de`,
`ro.build.version.incremental` `0x82e4`, `ro.build.date.utc` `0x65d9`,
`ro.build.flavor` `0x6518`, `ro.build.product` `0x5de9`,
`ro.product.vendor.device` `0x5dfa`, `ro.build.tags` `0x81bf`.
Ini oracle diagnosis read-only (fingerprint/build/baterai), bukan tulis.

`WipeDeviceService` `0xe9d4`: split argumen, cek token, string `userdata`
`0x65eb`, `ParseUint` sekitar `0xeaac`, `WriteCommandToFd` sekitar `0xeacc`,
`WaitForCommandStatus` sekitar `0xeadc`, balasan `WriteFully` sekitar `0xebec`.
Error: `Failed to parse wipe device command arguments ` `0x7446`,
`Failed to parse wipe device message size in ` `0x7eb7`.
Format argumen persis belum dibaca tuntas; tidak disimpulkan di sini.
Wipe tetap di belakang gerbang loan (brutal10) dan hanya ada di mode rescue.

### 3.3 Auth: dilewati di state sideload/rescue, bukan shell bebas

Fungsi: `get_connection_string` `0x114a8`, `send_tls_request` `0x118bc`,
`send_connect` `0x119d4`, `parse_banner` `0x11c1c` (ukuran `0x990`),
`handle_packet` `0x125ac` (ukuran `0xa3c`), `handle_online` `0x1119c`,
`supported_features` `0x1c8f0`, `check_header` `0x1d1f0`,
`adbd_auth_verify` `0x20eb0`, `send_auth_request` `0x20fa0`,
`adbd_auth_verified` `0x21168`, `adbd_auth_confirm_key` `0x21228`,
`adbd_auth_tls_handshake` `0x215c0`, `usb_init` `0x22b74`,
`UsbFfsConnection::HandleRead` `0x26b74`, `::ProcessRead` `0x26f28`,
`open_functionfs` `0x289ac` (ukuran `0x81c`).

Bukti gerbang:

- `setting connection_state to kCsSideload` `0x62a8` xref `0x124e4–0x124e8`;
  `setting connection_state to kCsRescue` `0x81cf` xref `0xe84c–0xe850`.
- Di `handle_packet` cabang CNXN: byte auth-required di `[transport+0xa0]`
  dibaca `ldrb` di `0x12dbc`; `send_auth_request` (`0x20fa0`) hanya dipanggil
  di `0x12dd8` bila byte itu bukan nol. Jalur tanpa auth mencatat
  `authentication not required` `0x6e9a` xref `0x12e98`.
- Jalur auth penuh tetap ada: token dari `/dev/urandom` `0x6aeb` xref
  `0x20fdc`, `adbd_auth_get_public_keys` dipanggil `0x20f44`,
  `adb client authorized` `0x6817` xref `0x21208`,
  `prompting user to authorize key` `0x72b5` xref `0x2135c`,
  `Invalid base64 key ` `0x85ca` xref `0x220f8–0x220fc`,
  `Failed to parse key ` `0x69ae` xref `0x22250`.
- `prop.default` acuan: `ro.adb.secure=1`, `ro.debuggable=0`. Jadi bypass auth
  bukan karena prop insecure; ia karena state koneksi sideload/rescue.

Vonis auth: dugaan brutal10 **terbukti dari kode** — sideload/rescue minadbd
tanpa otorisasi kunci, tetapi yang terbuka hanya dispatcher §3.2, bukan adb
shell. Setter persis byte `[transport+0xa0]` tidak dilacak sampai tuntas;
yang terbukti adalah ceknya dan cabang log-nya. Batas max payload/version/
features persis juga belum dibaca angka-per-angka (lihat §10).

Parser transport lain yang terbukti punya cek:
`Connection banner is too long (length = ` `0x7b6e` xref `0x11bd0–0x11bd4`;
`parse_banner: %s` `0x7a15` xref `0x1224c–0x12250`;
`check_header(): invalid magic command = ` `0x7f53` xref `0x1d360–0x1d364`;
`received packet of unexpected length while reading header` `0x620f` xref
`0x2706c–0x27070`; `received too many bytes while waiting for payload`
`0x7abf` xref `0x26f94–0x26f98`;
`Invalid A_OKAY(%d,%d), expected A_OKAY(%d,%d) on transport %s` `0x5f7b`
xref `0x12f48`. Taint host USB pra-auth nyata, tetapi parsernya sempit dan
tidak ditemukan bukti bypass di bedah ini.

### 3.4 Parser argumen sideload-host / rescue-install

`RunAdbFuseSideload` `0xf218`:

- Split argumen delimiter `:` (konstruksi `0xf254`); hasil wajib tepat 2
  string (ukuran vector `0x30` dicek `0xf288–0xf294`), selain itu
  `bad sideload-host arguments: ` `0x7925` xref `0xf54c–0xf550`, status 5.
- Field pertama (file size) `strtoll` di `0xf308`, deteksi awalan heksadesimal
  `0x/0X` di `0xf2c0–0xf2e8`, errno + sisa string dicek `0xf30c–0xf328`.
  File size wajib `>=1`: `cmp x0,#1; b.lt` di `0xf3c8–0xf3cc`.
- Field kedua (block size) `strtoll` di `0xf43c`, cek errno/sisa
  `0xf440–0xf458`; wajib muat signed 32-bit (`cmp x0,w24,sxtw`
  `0xf460–0xf468`) dan `>0` (`cmp w24,#0; b.le` `0xf470–0xf474`).
- Notify recovery `WriteCommandToFd(0, socket_fd)` di `0xf494` (gagal status 2
  di `0xf578`); buat provider FUSE (file_size, block_size, fd host, nama
  `package.zip`); `run_fuse_sideload` `0x2a240` dipanggil `0xf4d8`.
  FUSE gagal: `Failed to start fuse` `0x82cf` xref `0xf680`, status 6.
- Sesudah FUSE tunggu status recovery `WaitForCommandStatus` di `0xf588`
  (gagal status 3). Mode rescue + status bukan nol → kirim `FAILFAIL`
  `0x8649` di `0xf5a4–0xf5b0`; selain itu `DONEDONE` `0x8640` di
  `0xf5bc–0xf5c4`; tulis tepat 8 byte `WriteFully` `0xf5cc`.
- Log `sideload-host file size ` `0x7830` xref `0xf610–0xf614`,
  `, block size ` `0x60e0` xref `0xf62c`.

Taint: host mengendalikan file_size, block_size, dan seluruh byte paket lewat
FUSE sebelum recovery memverifikasi paket. Parser argumennya sempit dengan cek
rentang dasar terbukti; tidak ditemukan bukti overflow. Batas atas file_size
praktis belum dipetakan selain cek FUSE berikutnya (§4).

## 4. FUSE sideload dan block map (`.map`)

### 4.1 `run_fuse_sideload` dan batas block size

Dua salinan: statis di minadbd `0x2a240` (ukuran `0xaec`), ekspor
`libfusesideload.so` `0x619c`. Recovery mengimpor dinamis hanya
`run_fuse_sideload`, `FuseFileDataProvider::CreateFromFile`,
`FuseBlockDataProvider::CreateFromBlockMap`.

Bukti batas (salinan minadbd):

- `cmp w21,#0xfff` di `0x2a294` dan `cmp w21,#0x400,lsl #12` (= `0x400000`)
  di `0x2a29c`: block size efektif **4096 sampai 4 MiB**.
  String `block size (%u) is too small\n` `0x73d7` xref `0x2a3f8`;
  `block size (%u) is too large\n` `0x6724` xref `0x2a410`.
- `open /dev/fuse` `0x83b1` xref `0x2a45c`; `/dev/fuse` `0x6b70` xref
  `0x2a348`; mount `fuse` `0x83c0` xref `0x2a3b8`, flags `0xf` di `0x2a3c0`,
  `mount` PLT dipanggil `0x2a3c4`.
- Format mount `fd=%d,user_id=%d,group_id=%d,max_read=%u,allow_other,rootmode=040000`
  `0x73f5` xref `0x2a384` — `max_read` = block size host.
- Buffer baca request FUSE `0x8028` (`memset` `0x2a49c–0x2a4a4`, `read`
  `0x2a564`); header minimum dicek `cmp x0,#0x27` di `0x2a574`;
  opcode dibandingkan `cmp w8,#0x19` di `0x2a584` sebelum dispatch.
  `unknown fuse request opcode %d\n` `0x819f` xref `0x2abdc`;
  `Fuse kernel version mismatch: Kernel version %d.%d, Expected at least %d.6`
  `0x7e3e` xref `0x2a7c0–0x2a7c4`;
  `fuse_sideload umount failed: %s` `0x7af1`.
- `/sideload` `0x76f6` xref `0x1039c–0x103a0`; `package.zip` `0x68b2` xref
  `0x2a838–0x2a83c`. Satu file virtual saja yang disajikan.

`fetch_block(fuse_data*,unsigned int)` minadbd `0x2ad2c`, lib `0x6c88`.
Di lib, `fetch_block` memanggil `SHA256` PLT di `0x6d40` lalu membandingkan
digest byte-per-byte (`0x6d60–0x6ea4`, cabang gagal `0x6ea8`): blok ekstra
terakhir membawa hash SHA256 file dan diverifikasi sebelum data diserahkan.
String pendukung lib: `file has too many blocks (%u)` `0x3358`,
`Out of bound read, start block: %u, fetch size: %u, file size %lu` `0x31bb`,
`Failed to read fetch size: %u bytes data at offset %lu: %s` `0x31fe`,
`Failed to construct byte ranges to read, start_block: ` `0x323a`,
`block size (%u) is too large` `0x327e`.
`FuseAdbDataProvider::ReadBlockAlignedData` minadbd `0x103c0`, `::Valid`
`0x10460`. Opcode FUSE yang ditangani satu-per-satu dan cek offset/length
per opcode belum dienumerasi tuntas (§10); yang terbukti: header minimum,
dispatch opcode terbatas, batas block size, hash blok ekstra.

### 4.2 Jalur SD: `.zip` dan `.map` sama-sama lewat FUSE

`ApplyFromSdcard` recovery `0xd6058`:

- Mount helper statis `0xf7b04` dipanggil `0xd60c0` untuk `/sdcard`
  (di dalamnya `EnsurePathMounted` PLT dipanggil `0xf7b38`);
  gagal → `Couldn't mount ` `0x330b4` + `/sdcard` `0x397b1` xref
  `0xd63cc–0xd63e4`.
- File picker statis `0xd64c8` dipanggil `0xd6138` (§5.2).
- Hasil picker dicek akhiran `.map` `0x364c6`, `EndsWithIgnoreCase` dipanggil
  `0xd6184`. Tulis BCB/update bootloader message di `0xd621c` sebelum install.
- Install-via-FUSE statis `0xd5ac0` dipanggil `0xd630c`; unmount helper
  `0xf7b7c` (`EnsurePathUnmounted` PLT `0xf7b90`) dipanggil `0xd62c0` dan
  `0xd6344`. `No package file selected.` `0x324cd` xref `0xd6444`.

Install-via-FUSE `0xd5ac0`: `fork` `0xd5af4`; parent `waitpid` `0xd5b10`,
stat `/sideload/package.zip` `0x33d76` xref `0xd5b24`, sleep/retry, lalu
`InstallPackage` `0xda880` dipanggil `0xd5c6c`; sesudah install stat
`/sideload/exit` `0x3303b` xref `0xd5ca8`.
Error: `Error exit from the fuse process: ` `0x353b8`,
`Timed out waiting for the fuse-provided package.` `0x3b606`.
Child/provider selection `0xd5dd4–0xd5f7c`:
`FuseBlockDataProvider::CreateFromBlockMap` PLT dipanggil `0xd5ecc`;
`FuseFileDataProvider::CreateFromFile` PLT dipanggil `0xd5f28`;
cek prefix `/sdcard` `0x397b1` di `0xd5f58–0xd5f68`, lalu `umount2` `0xd5f7c`.

Artinya paket SD `.zip` pun disajikan lewat FUSE file provider, bukan dibaca
langsung sesudah picker; `/sdcard` bisa di-unmount sesudah provider membuka
file. Paket `.map` memakai block-map provider.

### 4.3 Block map: format, path bebas, ranges — taint pra-signature terkuat

Ekspor `libfusesideload.so` (dynsym): `FuseFileDataProvider::CreateFromFile`
`0x5180`, `::ReadBlockAlignedData` `0x51c8`,
`FuseBlockDataProvider::ReadBlockAlignedData` `0x5518`,
`FuseBlockDataProvider::CreateFromBlockMap` `0x5864`,
`run_fuse_sideload` `0x619c`, `fetch_block` `0x6c88`,
`RangeSet::Parse` `0x7504`, `RangeSet::GetSubRanges` `0x7f90`,
`BlockMapData::ParseBlockMapFile` `0x9be0`.
Recovery punya salinan statis: `RangeSet::Parse` `0x1acd0c` (1088 B),
`BlockMapData::ParseBlockMapFile` `0x1aae40` (1908 B).

Format file dari `ParseBlockMapFile` lib `0x9be0`:

- `ReadFileToString` PLT `0x9c20`, `Trim` `0x9c38`, `Split` `0x9c5c`
  (per baris). Terlalu pendek → `Block map file is too short: ` `0x396b`
  xref `0x9ce8`.
- Baris ukuran diparse `sscanf` format `%lu%u` `0x370f` xref `0x9d5c`
  (file size + block size); gagal → `Failed to parse file size and block
  size: ` `0x35d7` xref `0x9de8`; ukuran tidak valid →
  `Invalid size in block map file: size ` `0x34f9` xref `0x9e4c`,
  `, blksize ` `0x3602` xref `0x9e64`.
- Jumlah range `%zu` `0x3989` xref `0x9e90`; tiap range `%lu%lu` `0x3636`
  xref `0x9f00`, dimasukkan `RangeSet::PushBack` PLT `0x9f50`;
  gagal → `Failed to parse block map header: ` `0x398d` xref `0x9fb8`,
  `failed to parse range ` `0x3760` xref `0xa0cc`,
  `Invalid range: ` `0x30a4` xref `0xa150`.
- String cek lain: `Invalid number of tokens: ` `0x3186`,
  `Number of tokens must be even: ` `0x32b6`, `Empty or negative range: `
  `0x31a1`, `Mismatching number of tokens: ` `0x3661`,
  ` total number of blocks: ` `0x311c`,
  `, fuse_block_size_ % source_block_size_=` `0x313e`,
  ` total number of blocks the range contains is ` `0x33ba`,
  `Empty filename` `0x30e6`, `failed to open block device ` `0x30b4`,
  `failed to map range ` `0x30d1`.
  Di recovery: `Invalid ranges: remaining blocks ` `0x39cb9`,
  `Invalid ranges: remaining_size ` `0x39cdb`,
  ` is missing between two ranges: ` `0x363a2`,
  `exceeds the limit of current RangeSet: ` `0x3b58e`.

Path block device: `CreateFromBlockMap` `0x5864` memanggil
`ParseBlockMapFile` PLT di `0x58ac`, mengambil string pertama hasil parse
(path), lalu `__open_2` PLT di `0x58f4` dengan flags `mov w1,wzr` di `0x58f0`
= **O_RDONLY**. Tidak terlihat allowlist/prefix check pada path di jendela
`0x5864–0x5940`; gagal buka → `Failed to open ` `0x3167` xref `0x5ad8`.
Retry hanya untuk EINTR (`cmp w8,#4` `0x591c`).

Vonis `.map`: isi file di SD mengendalikan ukuran, block size, ranges, dan
path yang dibuka read-only oleh recovery (root), lalu byte dari path/ranges itu
disajikan sebagai `/sideload/package.zip`. Semua ini terjadi **sebelum**
whole-file signature diverifikasi (§6). Ini kandidat taint pra-auth terkuat di
userspace recovery. Batasnya jelas:

- Baca saja (O_RDONLY), bukan tulis. Isi hanya masuk verifier/hash; tidak ada
  jalur keluar ke host/SD yang terbukti di bedah ini.
- Paket hasil tetap harus lolos whole-file signature satu releasekey (§6).
  Menunjuk partisi berisi OTA resmi tersimpan tidak mengubah gerbang itu.
- Syarat berlapis: recovery tercapai + menu SD dipilih manual + tidak loan +
  anti-crack tidak mengunci + filesystem SD terbaca kernel.
- Overflow size/range dan tumpang-tindih range belum dibuktikan ada bug;
  string cek di atas menunjukkan validasi ada, bukan ketiadaannya.

## 5. Filesystem SD dan file picker

### 5.1 Mount: userspace mencoba exFAT, parser di kernel

`recovery.fstab` baris relevan persis:

```text
/devices/platform/11240000.mmc* auto auto defaults voldmanaged=sdcard1:auto,encryptable=userdata
/devices/platform/mt_usb* auto vfat defaults voldmanaged=usbotg:auto,encryptable=userdata
```

`init.rc`: `mkdir /sdcard`, `mkdir /sideload`, `EXTERNAL_STORAGE=/sdcard`;
USB gadget configfs/FunctionFS VID `0x18D1`, sideload/adb PID `0xD001`,
fastboot PID `0x4EE0`; `sys.usb.controller="musb-hdrc"`,
`sys.usb.ffs.aio_compat=1`. Service adbd disabled secara deklarasi, tetapi
`init.recovery.mt6833.rc` start adbd saat `ro.debuggable=0` (brutal10:
shell tetap tidak bebas karena dispatcher/state).

`libfs_mgr.so` bukti mount SD:

- `voldmanaged=` `0x196fa` xref `0x5f0cc–0x5f0d0`;
  `Warning: voldmanaged= flag malformed: ` `0x16964` xref `0x5f1c8–0x5f1cc`.
- `This is sdcard device,try mount type exfat` `0x180cf` xref
  `0x3327c–0x33280`; `vfat` `0x19864` xref `0x2e84c`, `0x32d04`, `0x3f708`;
  `exfat` `0x1d593` xref `0x32d1c`, `0x32d90`.
- Di `0x32c7c–0x32e60`: `mount` PLT, perbandingan tipe `vfat`, cek
  `fs_mgr_filesystem_available`, retry mount `exfat`; fallback `erofs`/`ext4`
  untuk kasus lain.
- Ekspor: `fs_mgr_do_mount_one` `0x2e794`, `fs_mgr_mount_all` `0x29188`,
  `fs_mgr_do_mount` `0x34134`, `ReadDefaultFstab` `0x618a4`,
  `ReadFstabFromFile` `0x5d904`.
- Check_fs hanya `/system/bin/e2fsck` `0x1beea` dan `/system/bin/fsck.f2fs`
  `0x1bf09`; tidak ada fsck FAT/exFAT.

Inventaris ramdisk: **tidak ada** `vold`, tidak ada `fsck_msdos`/`fsck.exfat`,
tidak ada modul `.ko` filesystem bernama vfat/exfat/fuse/ntfs/ext4/f2fs/erofs.
Modul yang ada antara lain `mtk-mmc.ko`, `sd_tray.ko`, `musb_hdrc.ko`,
`musb_main.ko`, `mtk-kpd.ko`, `mtk-pmic-keys.ko`, `adaptive-ts.ko`,
`chipone_icnl99xx.ko`, panel/display, UFS, charger/PD.

Kesimpulan: SD `auto auto` + helper vendor mencoba exFAT untuk sdcard device;
USB-OTG dinyatakan vfat di fstab. Parser FAT/exFAT/FUSE/MMC/USB sesungguhnya
ada di **kernel built-in boot image**, yang tidak termasuk vendor_boot acuan.
Brutal13 memvonis permukaan mount/picker/FUSE userspace, **tidak** memvonis
parser kernel. `/sdcard_dev2` string `0x34597` xref `0xfb244` ada di recovery;
kapan ia dipilih vs `/sdcard`, apakah USB-OTG benar-benar muncul di picker,
dan status SD adoptable/terenkripsi/GPT-MBR di unit brick tidak diketahui.

### 5.2 File picker

Picker statis sekitar `0xd64c8`: `opendir` PLT `0xd6514`, `readdir`
`0xd6580`/`0xd65a4`; nama disaring akhiran `.zip` `0x3d789` xref `0xd671c`
dan `.map` `0x364c6` xref `0xd6748` (case-insensitive); daftar di-sort
(call `0xd70d8` di `0xd6854`/`0xd6864`); judul
`Choose a package to install:` `0x3710a` xref `0xd6890`.

Taint SD pra-signature di userspace: nama file, jumlah entri direktori,
panjang nama, struktur direktori. Nama file juga taint tampilan (§8).
Belum ada bukti bug; permukaan ini kecil dibanding parser kernel di bawahnya
yang tidak ada di bahan.

## 6. Urutan verifikasi paket: signature sebelum zip/metadata

Fungsi recovery: `main` `0xca054` (ukuran `0x2b34`), `ApplyFromAdb`
`0xd38a4` (ukuran `0xd10`), `AdbInstallPackageHandler` `0xd45b4`,
`AdbRebootHandler` `0xd47c8`, `ApplyFromSdcard` `0xd6058` (ukuran `0x470`),
`InstallPackage` `0xda880` (ukuran `0x2568`), `verify_package` `0xdcde8`
(ukuran `0x360`), `FilePackage::ReadFullyAtOffset` `0xe15f8`,
`FilePackage::GetZipArchiveHandle` `0xe19b8`,
`MemoryPackage::ReadFullyAtOffset` `0xe0fa4`, `load_volume_table` `0xf728c`
(ukuran `0x6b8`), `setup_install_mounts` `0xf9738`, `format_volume` `0xf7ba4`
(ukuran `0x1830`), `FinishPendingSnapshotMerges` `0xe1d64`,
`CreateSnapshotPartitions` `0xe1ef0`.

`InstallPackage` `0xda880` urutan call penting:

- `setup_install_mounts` `0xf9738` dipanggil `0xda934`.
- `verify_package` `0xdcde8` dipanggil `0xda9a0`.
- **Sesudah** verify baru call cek metadata `0xd8720` di `0xdaa24`, lalu
  `0xdd658`, `0xe682c` (wilayah SPL), `0xd8bd8`, `0xd9e5c`, `0xda3e4`.
- `Failed to parse metadata in the zip file` `0x397d7` xref `0xdcb24`;
  `Failed to fork update binary` `0x31e18` xref `0xdcc48`.

`verify_package` `0xdcde8`: path `/system/etc/security/otacerts.zip`
`0x38ba4` xref `0xdce2c`; load keys call `0xe31a0` di `0xdce58`;
`Verifying update package...` `0x324f8` xref `0xdce94`; whole-file verify
call `0xe210c` di `0xdceb0`; `Signature verification failed` `0x3bb61` xref
`0xdd0c8`; `Failed to load keys` `0x397c3` xref `0xdd11c`.

Whole-file verifier sekitar `0xe210c`:
`bootable/recovery/install/verifier.cpp` `0x3a3c4`;
`not big enough to contain footer` `0x34967` xref `0xe21c4`;
`footer is wrong` `0x37ec3` xref `0xe225c`;
`signature start: ` `0x3542d` xref `0xe2320`;
` is larger than comment size: ` `0x38c63` xref `0xe2338`;
`Failed to read footer` `0x36b18` xref `0xe23ec`;
`comment is ` `0x385ca`, ` bytes; signature is ` `0x344bb`,
` bytes from end` `0x33e44`.

Kesimpulan taint: untuk paket `.zip` biasa, parser zip central directory /
metadata / payload **bukan** gerbang pertama; whole-file signature terhadap
satu releasekey di `otacerts.zip` diverifikasi sebelum metadata isi dibaca.
Yang tetap taint pra-signature: footer/comment/signature-length parser di
verifier, pembacaan file/FUSE provider, filesystem SD + picker, dan khusus
jalur `.map` parser block map/RangeSet (§4.3).

Recovery meneruskan `payload_properties.txt` `0x353ee` (xref `0xd9eac`,
`0xda30c`, `0xda374`) sebagai `--headers=` `0x35405` ke
`/system/bin/update_engine_sideload` `0x31df5` xref `0xda024`. Jadi header
payload (§7) berasal dari isi zip yang sudah lolos whole-file signature.

### 6.1 Zip dan metadata.pb: pasca-signature

`libziparchive.so`: `OpenArchiveInternal` `0x865c` (ukuran `0xa3c`) versi
MiniDebugInfo; ekspor dynsym antara lain `ZipArchive::InitializeCentralDirectory`
`0x92a8`, `CentralDirectory::Initialize` `0xc360`,
`ParseZip64ExtendedInfoInExtraField` wilayah `0x956c`,
`zip_archive::Inflate` ekspor `0x11a44`, `OpenArchiveFd` `0x119e4`,
`ExtractToMemory` `0x11a24`, `CdEntryMapZip32::Next` `0xec98`,
`CdEntryMapZip64::ResetIteration` `0xf160`.
Recovery punya salinan statis sebagian, mis. `OpenArchiveInternal` `0xe6e24`,
`extractToWriter` `0xe8f88`.

String cek ziparchive menunjukkan validasi ada:
`Zip: bad LFH offset %ld at entry %lu` `0x3a6b`;
`Zip: bad compressed length in zip (%ld + %lu > %ld)` `0x3ac7`;
`Zip: missed a central dir sig (at %lu)` `0x3b40`;
`Invalid entry name` `0x3bb1`;
`Zip: ran off the end (item #%lu, %zu bytes of central directory)` `0x3bc4`;
`Zip: extra field for entry %lu exceeds the central directory range` `0x3c05`;
`Zip: gpb flag mismatch at bit 3` `0x3c6e`;
`Invalid zip length %ld` `0x3cef`;
`Zip: The zip64 extended field in the local header MUST include BOTH original
and compressed file size fields.` `0x3d06`;
`Zip: size mismatch on inflated file (%lu vs %lu)` `0x3db0`;
`Zip: size/crc32 mismatch` `0x3e43`;
`Zip: Data size should not be 0 in zip64 extended field` `0x3f41`;
`Zip: lfh name length did not match central directory` `0x3f78`;
`Found duplicate entry %.*s` `0x4065`;
`invalid offset: %ld, read length: %zu, data length: %ld` `0x4099`.

Batas central directory/zip64/duplicate/overlap/compression method belum
diaudit baris-per-baris, tetapi urutan `InstallPackage` membuat parser ini
pasca-whole-file-signature untuk zip biasa. Pengecualian: `otacerts.zip`
sendiri diparse untuk load keys sebelum verify; isinya dari ramdisk acuan,
bukan taint SD/paket, kecuali ramdisk unit beda/termodifikasi.

Metadata proto recovery: `OtaMetadata::MergePartialFromCodedStream` `0xedaa0`,
`DeviceState::MergePartialFromCodedStream` `0xec648`,
`PartitionState::MergePartialFromCodedStream` `0xeb814`;
`libprotobuf-cpp-lite.so` 482.432 B (hash §1). Gerbang metadata/SPL sudah
dipetakan brutal10; di sini ditegaskan parser proto ini pasca-signature pada
jalur `InstallPackage`. Batas protobuf lite belum diaudit baris-per-baris.

## 7. update_engine_sideload: payload, proto, operasi

Import penting: `libfec.so`, `libziparchive.so`, `liblp.so`,
`libbootloader_message.so`, HAL boot, `libcrypto.so`. Tidak ada NEEDED
`libprotobuf-cpp-lite.so` terpisah (protobuf payload statis), tidak ada
NEEDED liblzma/liblz4/libzstd terpisah (decompressor statis).
`main` `0xc3080` mem-parse flag: `--payload` default
`file:///data/payload.bin` `0x22959` xref `0xc30c8`, `--offset`
(`The offset in the payload where the CrAU update starts. ` `0x10fb8`),
`--size` (`The size of the CrAU part of the payload...` `0x21fab`),
`--headers` (`A list of key-value pairs, one element of the list per line.`
`0x11d77`), `--status_fd`. Lalu `ApplyPayload` `0xc5914` dipanggil `0xc35a0`;
sumber `system/update_engine/aosp/sideload_main.cc` `0x1ebcc`.

Fungsi kunci: `UpdateAttempterAndroid::ApplyPayload` `0xc5914` (ukuran
`0x1a6c`), `DeltaPerformer::DeltaPerformer` `0xcfef0`,
`::CreatePayloadVerifier` `0xedf38`, `::Write` `0xee104`,
`::ValidateManifest` `0xeed40`, `::ParseManifestPartitions` `0xef288`,
`::ValidateOperationHash` `0xf066c`, `::PerformReplaceOperation` `0xf0a24`,
`::PerformZeroOrDiscardOperation` `0xf0bc0`, `::PerformSourceCopyOperation`
`0xf0cec`, `::PerformSourceBsdiffOperation` `0xf0e10`,
`::PerformPuffDiffOperation` `0xf104c`, `::ExtractSignatureMessage` `0xf11e4`,
`::IsManifestValid` `0xf149c`, `::PreparePartitionsForUpdate` `0xf14a4`,
`::CheckTimestampError` `0xf314c`,
`PayloadMetadata::ParsePayloadHeader` `0xfba98`,
`PartitionWriter::Init` `0xfeb54`, `::PerformReplaceOperation` `0xff190`,
`::PerformZeroOrDiscardOperation` `0xff354`, `::PerformSourceCopyOperation`
`0xff534`, `::PerformSourceBsdiffOperation` `0x100274`,
`::PerformPuffDiffOperation` `0x100cdc`,
`DynamicPartitionControlAndroid::PreparePartitionsForUpdate` `0xd8ba8`.

### 7.1 Header → metadata signature → proto manifest

Fungsi parse metadata payload sekitar `0xeda34` (nama static belum pasti):

1. Parse header call di `0xedaa0` ke wilayah `PayloadMetadata::ParsePayloadHeader`
   `0xfba98`. Cek: `Bad payload format -- invalid delta magic: ` `0x136f7`
   xref `0xfbb1c–0xfbb20`; `Overflow detected on manifest size.` `0x244ce`
   xref `0xfbcb8–0xfbcbc`; `Bad payload format -- unsupported payload version: `
   `0x16c57` xref `0xfbcf4–0xfbcf8`;
   `Overflow detected on metadata and signature size.` `0x252bf` xref
   `0xfbd60–0xfbd64`; magic `CrAU010` tercatat di strings `0x273d8`.
2. Ukuran metadata + metadata signature tidak melebihi payload:
   `The size of the metadata_size(` `0x12c46`,
   ` or metadata signature(` `0x10519`,
   ` is greater than the size of the payload` `0x1ac07`.
3. `Trusting metadata size in payload = ` `0x1ac65` xref `0xedc3c–0xedc50`.
4. `CreatePayloadVerifier` `0xedf38` dipanggil `0xedc78`;
   `Verifying using certificates: ` `0xd30e` xref `0xee010`;
   `Failed to read public key` `0x19f04`.
5. Validasi metadata signature call `0xfbe4c` di `0xedc98`:
   `Unable to decode base64 metadata signature: ` `0x1efb4` xref `0xfbf14`;
   `Unable to compute actual hash of manifest` `0x1c9af` xref `0xfc104`;
   `Computed actual hash of metadata has incorrect size: ` `0x13723` xref
   `0xfc144`; `Missing mandatory metadata signature in both Omaha ` `0x1222a`
   xref `0xfc1f8–0xfc1fc` + `response and payload.` `0x1ae48`;
   `Metadata hash signature matches value in Omaha response.` `0x1efe1` xref
   `0xfc270`; `Manifest hash verification failed. Decrypted hash = ` `0x1fbdf`
   xref `0xfc2c4`; `Verified correct signature ` `0x1225e` xref
   `0xfc9c4–0xfc9c8`.
6. Cabang gagal: byte mandatory di `[obj+0x70]` dibaca `0xedd08`;
   bila mandatory → `Mandatory metadata signature validation failed`
   `0x1d5c3` xref `0xedd40`, abort; bila tidak →
   `Ignoring metadata signature validation failures` `0x24224` xref
   `0xedd90`, lanjut.
7. Parse manifest proto call `0xfbd8c` di `0xeddb4`;
   cek `size >= manifest_offset + manifest_size_` `0x19197` xref `0xfbdd8`;
   protobuf parse call `0x1ba940` di `0xfbe18`;
   gagal → `Unable to parse manifest in update file.` `0x1d5f2` xref
   `0xeddfc–0xede00`.

Penentu mandatory: tabel properties di `.data.rel.ro` —
`/system/etc/security/otacerts.zip` `0x26fee` pointer file `0x20dcc0`,
`FILE_SIZE` `0x272b1` pointer `0x20dbf8`, `FILE_HASH` `0x272bb` pointer
`0x20dc00`, `METADATA_SIZE` `0x272c5` pointer `0x20dc08`,
`METADATA_HASH` `0x272d3` pointer `0x20dc58`. Ini `payload_properties.txt`
yang diteruskan recovery sebagai `--headers=` (§6). Jadi mandatory ditentukan
isi paket yang sudah lolos whole-file signature: paket resmi membawa
`METADATA_HASH`, cabang "ignoring" hanya tercapai bila header itu absen —
yang pada jalur sah berarti paket tidak lengkap, bukan bypass, karena
whole-file signature + operation hash + payload signature akhir tetap berlaku.
Setter persis byte `[obj+0x70]` dari header belum dilacak instruksi-per-instruksi;
yang terbukti adalah cabang dan sumber headernya.

### 7.2 Operasi: hash sebelum decompress/tulis

`DeltaPerformer::Write` `0xee104` urutan call terbukti:

- `ValidateOperationHash` `0xf066c` dipanggil `0xee2cc`.
- **Sesudah** itu baru: `PerformReplaceOperation` `0xf0a24` di `0xee35c`,
  `PerformZeroOrDiscardOperation` `0xf0bc0` di `0xee3ac`,
  `PerformSourceBsdiffOperation` `0xf0e10` di `0xee400`,
  `PerformPuffDiffOperation` `0xf104c` di `0xee454`,
  `PerformSourceCopyOperation` `0xf0cec` di `0xee4a8`.
- Metadata/manifest: parse `0xeda34` dipanggil `0xee644`,
  `ValidateManifest` `0xeed40` di `0xee65c`,
  `ParseManifestPartitions` `0xef288` di `0xee7a0`,
  `ExtractSignatureMessage` `0xf11e4` di `0xeeafc`.
- `Starting to apply update payload operations` `0x1bc3a` xref
  `0xeea60–0xeea64`.

Cek operation hash: `Missing mandatory operation hash for operation `
`0x19018` xref `0xf095c–0xf0960`;
`Hash verification failed for operation ` `0x12107` xref `0xf0858–0xf085c`;
`buffer_.size() >= operation.data_length() failed.` `0x1054c`;
`operation.src_length() % block_size_ == 0 failed.` `0xee49`;
`!operation.has_data_offset() failed.` `0xee24`;
`buffer_offset_ == operation.data_offset() failed.` `0x120d5`.
Payload akhir: `Payload hash matches value in payload.` `0x14495` xref
`0xf3b54–0xf3b58`; `Skipping hash verification for signature operation `
`0x1bcdf`; timestamp `Timestamp check failed with` `0x12879` xref
`0xbf56c–0xbf570`, `ErrorCode::kPayloadTimestampError` `0x112e1` xref
`0xe2bbc–0xe2bc0`.

Operasi yang ada sebagai string: `REPLACE_BZ` `0xef60`, `DISCARD` `0xf962`,
`ZERO` `0x15de2`, `BROTLI_BSDIFF` `0x19189`, `REPLACE_XZ` `0x1c9a4`,
`SOURCE_COPY` `0x1d78f`, `PUFFDIFF` `0x1d79b`, `SOURCE_BSDIFF` `0x2170b`,
`REPLACE` `0x22ed0`. String `ZUCCHINI` tidak ditemukan pada grep sesi ini;
tidak diklaim mutlak tidak ada.

Decompressor statis: `BZ2_decompress` `0x11abcc` (ukuran `0x3388`),
`BzipExtentWriter::Write` `0x101c18`, `XzExtentWriter::Write` `0x107260`
(string `XZ_FORMAT_ERROR` `0xd633`, `XZ_DATA_ERROR` `0x1d86b`,
`XZ_MEMLIMIT_ERROR` `0x1934e`), `bsdiff::BrotliDecompressor::Read` `0x119850`,
`BrotliDecoderDecompressStream` `0x130bb8`, puffin
(`PuffinExtentStream::Read` `0x101484`, `puffin::PuffinStream::Read`
`0x10d06c`), `DirectExtentWriter::Write` `0xf676c`,
`DirectExtentWriter::Init` `0xf6c30`.

Vonis op: pada jalur normal, data op yang belum terverifikasi hash **tidak**
mencapai decompressor/tulis extent — hash dicek dulu di `0xee2cc`.
Batas extent terhadap ukuran partisi target dan validasi dynamic partition
metadata manifest vs metadata super yang sudah ada belum dibedah tuntas (§10).
Incremental OTA exact-source tetap mati di sideload (brutal10: snapshot tidak
bisa dibuat di recovery); hanya full OTA resmi yang bersih, dan keberadaannya
di kanal servis tetap belum terindeks.

### 7.3 Verity/FEC/dynamic partition/snapshot

- Verity: `verity_writer::CreateVerityWriter` `0x1059f8`,
  `VerityWriterAndroid::Init` `0x105a30`, `::Update` `0x105c4c`;
  `system/update_engine/payload_consumer/verity_writer_android.cc` `0xd5de`;
  `hash_tree_data_end: ` `0xd61d`;
  `Verity hash tree size does not match, stored: ` `0xe19a`;
  `Hash tree is expected to come before FEC data` `0x1214e`;
  `Invalid fec extents, fec data ends at ` `0x177dd`;
  `rounds * fec_roots * block_size == fec_size failed.` `0x137d1`;
  `partition.hash_tree_offset <= partition.fec_offset` `0x22382`;
  `Writing verity hash tree to ` `0x1a0bd`, `Writing verity FEC to ` `0x1beae`.
- `libfec.so` ekspor antara lain `fec_open` `0x783c`, `fec_read` `0x876c`,
  `fec_seek` `0x868c`, `fec_pread` `0x87fc`, `fec_get_status` `0x7788`,
  `fec_ecc_get_metadata` `0x75f8`, `fec_verity_get_metadata` `0x7308`,
  `verity_parse_header` `0xb1f4`, plus parser AVB (`avb_vbmeta_image_verify`
  `0xf2ec`, `avb_rsa_verify` `0xfb98`, descriptor validate). Isi parser FEC
  belum dibedah baris-per-baris.
- Dynamic partition: `dynamic_partition_metadata contains partition `
  `0x22155`; `UpdatePartitionMetadata(builder.get(), target_slot, manifest)
  failed.` `0x14ea8`. `liblp.so` ekspor antara lain
  `MetadataBuilder::ValidatePartitionSizeChange` `0x12c68`,
  `::ValidatePartitionGroups` `0x14d38`, `::ImportPartition` `0x15d20`,
  `::ImportExtents` `0x11dc4`, `ParseMetadata` `0x20098`,
  `SerializeMetadata` `0x236d0`, `ReadLogicalPartitionGeometry` `0x1f1c8`.
- Snapshot/COW: `CowWriter::Initialize` `0x121788`, `::AddOperation`
  `0x121c44`, `::Finalize` `0x1228ac`, `SnapshotExtentWriter::Write`
  `0x103868`, `VABCPartitionWriter::PerformZeroOrDiscardOperation` `0x102d28`.
  Tetapi sideload full tidak memakai snapshot (brutal10). Di recovery,
  `FinishPendingSnapshotMerges` `0xe1d64` dan `CreateSnapshotPartitions`
  `0xe1ef0` tetap relevan bila state `/metadata/ota` menggantung.
  `snapuserd` 848.360 B, 2.090 simbol, belum dibedah; taintnya state
  COW/metadata persisten, bukan paket SD langsung.

Vonis §7.3: taint manifest paket resmi dan metadata super persisten; hanya
relevan sesudah paket lolos gerbang sebelumnya atau state metadata sudah ada.
Bukan permukaan pra-auth.

## 8. Input UI recovery (`librecovery_ui.so`)

330.096 B, hash §1, NEEDED `libpng.so`, `libz.so`, `libbase.so`.
Ekspor penting: `PopulateMenuItems` `0x1d130`, `Device::HandleMenuKey`
`0x1d494`, `ScreenRecoveryUI::LoadAnimation` `0x23674`,
`ScreenRecoveryUI::Print` `0x23f58`, `RecoveryUI::OnKeyDetected` `0x28044`,
`RecoveryUI::OnInputEvent` `0x28838`, `RecoveryUI::OnTouchDetected`
`0x28a74`, `RecoveryUI::ProcessKey` `0x28cf4`, `RecoveryUI::TimeKey`
`0x28ed4`, `RecoveryUI::EnqueueKey` `0x28f98`, `RecoveryUI::WaitKey`
`0x2940c`, `RecoveryUI::InterruptKey` `0x295c8`,
`RecoveryUI::IsKeyPressed` `0x296fc`, `RecoveryUI::HasPowerKey` `0x297ac`,
`RecoveryUI::HasTouchScreen` `0x297b4`, `RecoveryUI::FlushKeys` `0x297bc`,
`RecoveryUI::CheckKey` `0x297ec`, `RecoveryUI::KeyLongPress` `0x2997c`,
`ScreenRecoveryUI::KeyLongPress` `0x25018`, `ev_init` `0x2aeec`,
`ev_add_fd` `0x2b4a4`, `inotify_cb` `0x2b65c` (ukuran `0x39c`),
`ev_exit` `0x2ba04`, `ev_wait` `0x2bb5c`, `ev_dispatch` `0x2bba0`,
`ev_get_input` `0x2bc4c`, `ev_sync_key_state` `0x2bcd8`,
`ev_iterate_available_keys` `0x2be10`, `ev_iterate_touch_inputs` `0x2bf3c`,
`gr_init` `0x2cfdc`, `MinuiBackendDrm::Init` `0x2de88`,
`MinuiBackendFbdev::Init` `0x393c0`, `res_create_display_surface` `0x3a098`,
`res_create_alpha_surface` `0x3ae88`.

`ev_init` `0x2aeec` bukti: `epoll_create1` PLT `0x2af80`,
`inotify_init1` PLT `0x2afac`, `inotify_add_watch` pada `/dev/input`
`0x139bc` xref `0x2afd4`, `opendir` `0x2afec`, saring nama awalan `event`
`0x13162` xref `0x2b00c` dengan `strncmp` PLT `0x2b02c`, `openat` PLT
`0x2b048`, `ioctl` PLT `0x2b080` (cek capability), `epoll_ctl` PLT
`0x2b0d0`. Jadi semua `/dev/input/event*` yang lolos cek capability ioctl
diterima, dan hotplug dipantau via inotify. Bit capability persis yang
disyaratkan belum dibaca; apakah keyboard USB/HID yang dicolokkan muncul
sebagai event device bergantung driver kernel built-in yang tidak ada di
bahan (§10). Itu pun hanya menggantikan tombol fisik, bukan membuka service
baru: menu yang bisa dipilih tetap menu recovery yang sama, termasuk gerbang
loan/anti-crack.

`WaitKey` `0x2940c`: konstanta `0xb000` dimuat `0x294a8` (basis timeout
screensaver), `steady_clock::now` PLT `0x294b4`, state screensaver
dibandingkan 0/1/2/3 di `0x29508–0x29560`.
`Timed out waiting for key input; rebooting.` `0x1345f` xref `0x24b60`
(di `ScreenRecoveryUI`, bukan `WaitKey`). Nilai timeout key persis, keycode
persis, durasi long-press, dan threshold swipe default belum dibaca angka.

String/path: `Use volume up/down and power.` `0x13a69`;
`Swipe up/down to move.` `0x13f5e`; `Swipe left/right to select.` `0x139a0`;
`Use volume up/down to switch locales and power to exit.` `0x14287`;
`ro.recovery.ui.touch_low_threshold` `0x1416e`;
`ro.recovery.ui.touch_high_threshold` `0x14191`;
`ro.recovery.ui.menu_unusable_rows` `0x12c96`;
`ro.minui.overscan_percent` `0x13168`; `ro.sf.lcd_density` `0x12ed3`;
`/dev/dri` `0x1365c`, `/dev/dri/%s` `0x1430e`, `/dev/graphics/fb0` `0x13da0`;
`/res/images` `0x1451e` dan `0x14e7a`; `intro%d%n.png` `0x12ee5`,
`loop%d%n.png` `0x13893`; `Failed to load bitmap ` `0x12b98`;
`minui doesn't support PNG depth %d channels %d color_type %d` `0x14224`;
`Expect input png to have 1 data channel, this file has %d` `0x149ef`;
`Failed to load locales from the resource files` `0x12fa6`/`0x1342f`;
`Current locale: %s, %zu/%zu` `0x12c61`; brightness
`/sys/class/leds/lcd-backlight/brightness` `0x13d2e`,
`/sys/class/backlight/panel0-backlight/brightness` `0x13d57`,
`/sys/class/backlight/pwm-backlight.0/brightness` `0x1348b`.

Taint UI: input fisik evdev tombol/sentuh; PNG/font/locale dari
`/res/images` ramdisk acuan. Parser libpng adalah permukaan bila ramdisk unit
beda, bukan jalur unbrick dari paket/SD. Satu-satunya taint SD di UI adalah
nama file picker yang dirender ke menu; batas baris/kolom dan sanitasi nama
belum dibedah. Bukan jalur unbrick terbukti.

## 9. Tabel taint per kandidat

| # | Kandidat | Sumber taint | Posisi vs gerbang | Bukti kunci (offset) | Vonis |
|---|---|---|---|---|---|
| 1 | Transport minadbd (header/banner/features) | Host USB pra-auth | Pra-auth, state sideload/rescue | `check_header` `0x1d1f0`, banner too long `0x7b6e`, header length `0x620f` | Parser sempit, cek terbukti; bypass tidak ditemukan |
| 2 | Auth minadbd | Host USB | Dilewati di state sideload/rescue | byte `[transport+0xa0]` `0x12dbc`, `authentication not required` `0x6e9a`, `ro.adb.secure=1` | Terbukti dilewati; yang terbuka hanya dispatcher, bukan shell |
| 3 | Dispatcher service | Host USB pasca-CNXN | Allowlist persis, mode dipisah flag | `daemon_service_to_fd` `0xd994`, reboot target `0xdac0–0xdb98`, `sideload:` exit(4) `0xe124` | Tidak ada service bebas; reboot target terbatas 4 |
| 4 | Argumen sideload-host/rescue-install | Host: file_size, block_size | Pra-signature paket | split wajib 2 `0xf288`, size>=1 `0xf3c8`, block signed32 `0xf460` | Cek rentang dasar terbukti; overflow tidak terbukti |
| 5 | FUSE provider + fetch_block | Host/SD byte paket | Pra-signature | block 4096–4MiB `0x2a294/0x2a29c`, header min `0x2a574`, SHA256 blok ekstra `0x6d40` | Batas terbukti; opcode per-op belum tuntas |
| 6 | SD `.map` block map/RangeSet | File SD: ukuran/ranges/path | **Pra-signature, terkuat di userspace** | `ParseBlockMapFile` lib `0x9be0`, open O_RDONLY path bebas `0x58f0–0x58f4` | Baca-arbitrer sebagai paket; tetap masuk verifier; bukan tulis |
| 7 | Filesystem SD mount | Struktur FAT/exFAT SD | Pra-signature, di kernel | fstab `auto auto`, exfat retry `0x180cf`, tidak ada vold/fsck/.ko FS | Userspace terpetakan; parser kernel tidak ada di bahan |
| 8 | File picker SD | Nama/jumlah entri | Pra-signature | `opendir` `0xd6514`, saring `.zip`/`.map` `0xd671c/0xd6748` | Permukaan kecil; bug tidak terbukti |
| 9 | Whole-file verifier footer | Paket: footer/comment/sig len | Gerbang signature itu sendiri | `verify_package` `0xdcde8`, footer `0x34967`, comment vs sig `0x38c63` | Hanya footer yang taint pra-signature |
| 10 | Zip central directory/zip64/inflate | Isi zip | Pasca-whole-file-signature | `InstallPackage` verify `0xda9a0` sebelum metadata `0xdaa24`; cek zip `0x3ac7` dst | Bukan celah pra-auth pada zip biasa |
| 11 | metadata.pb proto | Isi zip | Pasca-signature | `OtaMetadata::MergePartialFromCodedStream` `0xedaa0` | Gerbang SPL brutal10; parser belum baris-per-baris |
| 12 | Payload header CrAU | Payload di zip resmi | Pasca-zip-signature, pra-metadata-signature | magic `0x136f7`, overflow `0x244ce`/`0x252bf` | Permukaan kecil, cek overflow terbukti |
| 13 | Metadata signature + proto manifest | Payload + headers properties | Proto sesudah validasi bila mandatory | validasi `0xedc98`, cabang mandatory `0xedd08`, parse `0xeddb4` | Mandatory dari `payload_properties.txt` paket resmi |
| 14 | Operasi payload + decompressor | Data op paket resmi | Hash sebelum decompress/tulis | `ValidateOperationHash` `0xee2cc` sebelum Perform* `0xee35c–0xee4a8` | Data tak terverifikasi tidak mencapai decompressor |
| 15 | Verity/FEC/dynamic/liblp | Manifest + metadata super | Pasca-gerbang paket / state persisten | `VerityWriterAndroid::Init` `0x105a30`, `ParseMetadata` liblp `0x20098` | Bukan pra-auth; belum baris-per-baris |
| 16 | Snapshot/COW/snapuserd | State `/metadata/ota` | State persisten, bukan SD langsung | `FinishPendingSnapshotMerges` `0xe1d64`, snapuserd 2.090 simbol | Sideload full tanpa snapshot; merge menggantung = pengecualian |
| 17 | Input UI evdev/PNG/locale | Fisik + ramdisk; nama file SD | Di luar paket | `ev_init` `0x2aeec`, ioctl capability `0x2b080`, inotify `/dev/input` | Bukan jalur unbrick; HID USB bergantung kernel |
| 18 | Anti-crack vendor | Reason BCB/bootloader | Gerbang menu recovery | `tran_anti_crack_exception` `0xd1714`, pemicu `0x3c091` | Penyempit jalur sah; penulis reason tidak diketahui |
| 19 | Loan/PayJoy | Flag persisten | Gerbang SD/ADB update + wipe | `Cannot do sdcard update...loan` `0x31dc7` xref `0xd004c` | Tetap berlaku (brutal10) |

## 10. Cakupan 99% dan pengecualian eksplisit

Klaim yang sah, mengikuti koreksi brutal12: **99% permukaan pra-auth userspace
recovery pada binary acuan V571 yang dienumerasi di laporan ini** — dispatcher
minadbd, argumen sideload, FUSE/block map, picker, urutan verifikasi, header
payload, cabang metadata signature, urutan hash operasi, dan input UI —
sudah dipetakan dengan bukti hash/offset. Itu **bukan** 99% masalah, bukan
99% binary, dan bukan 99% state unit brick.

Pengecualian eksplisit (yang tidak dicakup vonis di atas):

1. **Kernel tidak ada di bahan.** Parser FAT/exFAT/FUSE/MMC/USB/HID, driver
   sentuh/tombol, dan config built-in ada di boot image, bukan vendor_boot
   acuan. Lubang terbesar brutal13 ada di sini, bukan di userspace.
2. **Build/state unit brick bisa beda dari acuan V571.** Isi misc/BCB
   (termasuk reason anti-crack), metadata, persistent, loan, snapshot/COW,
   slot aktif, dan versi firmware unit tidak diketahui.
3. **Tidak ada audit baris-per-baris.** MiniDebugInfo memberi nama fungsi,
   tetapi fungsi static tak bernama tetap ada (mis. parse metadata payload
   sekitar `0xeda34`, install-via-FUSE `0xd5ac0`, picker `0xd64c8`, mount
   helper `0xf7b04/0xf7b7c` adalah nama dugaan dari perilaku/string).
   Parser zip64, protobuf lite, FEC, liblp, snapuserd, dan opcode FUSE
   per-op belum dienumerasi tuntas.
4. **Angka yang belum dibaca:** batas max payload/version/features minadbd,
   setter byte auth `[transport+0xa0]`, setter byte mandatory `[obj+0x70]`,
   format argumen rescue-wipe persis, bit capability evdev, keycode/timeout/
   long-press/threshold UI persis, batas render nama file picker.
5. **Vendor belum tuntas:** penulis reason anti-crack, fungsi DLC/TKV/tranfs,
   pemilihan `/sdcard_dev2`, kemunculan USB-OTG di picker, SD adoptable.
6. **Paket resmi belum terbukti ada.** Full OTA resmi di kanal servis tidak
   terindeks ledger (brutal10/11/12). Semua jalur paket di laporan ini
   bersyarat paket bertanda tangan releasekey yang sama.
7. **Tidak ada pengujian perangkat.** Semua vonis statis dari binary acuan;
   tidak ada eksekusi, flash, atau sentuh HP dalam bedah ini. Perilaku runtime
   (timing, error kernel, state persisten) bisa beda.
8. Peluang unbrick gratis adalah **penilaian bersyarat**, bukan angka
   terukur: tetap ±0,1–1,8% (tengah ±0,5%) dari brutal12, tidak berubah oleh
   brutal13. Sisa hidup keseluruhan tidak berubah: TXWIN/EP0 dan DA1
   boot_to wrap bersyarat, jalur sah LK→set_active/recovery full-OTA
   berlapis, oracle diagnosis, bukti Phoenix termurah. Data lapangan
   termurah yang hilang tetap tahap gagal Phoenix.

## 11. Kesimpulan untuk ledger

- Lubang brutal12 §3.4 di sisi userspace recovery **tertutup sebagai peta**:
  minadbd/auth/dispatcher, FUSE/block map, mount/picker, zip/metadata,
  payload/proto/op, verity/dynamic/snapshot, UI input — semua dengan taint
  dan vonis hash/offset di §9.
- Dua temuan baru masuk ledger: (a) `.map` path bebas O_RDONLY pra-signature
  (§4.3) — kandidat taint terkuat, bukan eksploitasi; (b) anti-crack vendor
  (§2.1) — gerbang menu tambahan, penulis reason belum diketahui.
- Tidak ada jalur recovery baru yang membuka BROM/SLA/tulis bebas. Vonis
  brutal10 ("tidak ada jalur recovery yang membuka BROM/SLA/tulis bebas")
  **bertahan** sesudah parsernya dibedah.
- Sisa yang benar-benar belum terpetakan di recovery adalah kernel
  (filesystem/input/USB) dan state persisten unit — keduanya di luar bahan
  vendor_boot acuan, dinyatakan sebagai pengecualian, bukan diklaim bersih.
