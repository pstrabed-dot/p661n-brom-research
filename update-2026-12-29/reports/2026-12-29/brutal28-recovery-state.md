# Brutal28 B — Recovery menu/state + sideload transport sisa

Tanggal bedah: 30 Des 2026. Metode: statis/offline saja. Tidak ada eksekusi binary perangkat, flash, sentuh HP, PoC, atau langkah eksploitasi.

## Vonis ringkas

1. **Tidak ada rantai baru** dari menu/state recovery atau transport sideload ke tulis partisi bebas / bypass signature. Peluang unbrick **tidak berubah**.
2. **Koreksi brutal24:** menu recovery diam tidak selalu `sys.usb.config=none`. Bila `ro.debuggable` benar atau `ro.boot.verifiedbootstate == "orange"`, recovery memilih gadget `adb`; selain itu `none`. Mode fastboot memilih `fastboot`. Ini mempersempit jendela OTG host “menu diam bersih”: paling bersih hanya saat state USB benar `none`; saat `adb`, konflik peran gadget FunctionFS vs host pada `musb-hdrc` kembali relevan dan belum teruji perangkat.
3. **Koreksi dugaan awal brutal28:** command minadbd `8` (`rescue-wipe`) dan `9` (`rescue-getprop`) **memang terdaftar**, tetapi hanya pada `ApplyFromAdb(..., rescue=true)`. Handler `8` memanggil `WipeData(device, false)`; handler `9` no-op sukses. Pada sideload biasa handler 8/9 tidak didaftarkan.
4. **Koreksi brutal13 soal byte auth:** `transport+0xa0` bukan auth-required; itu flag TLS. Gerbang auth adalah global terpisah yang di `main` minadbd dipaksa `0` sebelum transport dimulai, jadi CNXN sideload/rescue online tanpa AUTH. Yang terbuka tetap dispatcher allowlist, bukan shell bebas.
5. `librecovery_ui_ext.so` **ada** di ramdisk acuan dan dipakai bila `dlopen/dlsym` berhasil. Isinya `MTK_Device`; override materialnya hanya `PostWipeData` secure-wipe `nvdata`. Menu/key/invoke mewarisi `librecovery_ui.so`.
6. Socket recovery lokal hanya menerima 1 byte: `f` → `BuiltinAction 14` (Enter fastboot), `r` → `BuiltinAction 15`; byte lain ditolak/log. Socket dibuat init `stream 422 system system`, jadi bukan permukaan host USB; siapa proses lokal sahnya tidak dibuktikan di sini.

Keyakinan: tinggi untuk peta menu/state/USB/transport di bawah pada build acuan; sedang untuk nama semantik beberapa enum yang disimpulkan dari tabel/string; rendah/tidak diketahui untuk perilaku runtime unit brick, musb/TCPC, dan kesamaan build unit dengan acuan.

## Bahan dan hash

Acuan sama dengan brutal13/19/24/25:

- `vendor_boot_stock.img` 67.108.864 B, sha256 `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188`
- `vramdisk_0.cpio` 61.816.576 B, sha256 `8eb0765e483c44bc3854ecfc5bc39577b45cdf316ac486b76859e2d99eadb55c`
- `system/bin/recovery` 1.859.120 B, sha256 `000e58443768d3e1a518776f71d3822ea26b541ea7886b682164f8195411b615`
- `system/bin/minadbd` 198.704 B, sha256 `ff594cc65d2a5c3cedc16115c6c230c6f12433654ab97b5b7068512bbccb6d9f`
- `system/lib64/librecovery_ui.so` 330.096 B, sha256 `52d74f1a3e6655835135586780758ef64e1eaf839b0dc4dcb68c3791ae0a4571`
- `system/lib64/librecovery_ui_ext.so` 11.288 B, sha256 `85e2cba649d4acce99e7d465116aae3cd7fdf96560f92a3b3de615dc92ac4c2c`
- `system/etc/init/hw/init.rc` sha256 `fed76f351520c2ab9183c0f993f374482fd031ab2e8eb038b953defc412e8b56`
- `init.recovery.mt6833.rc` sha256 `3e4b6080151657b9cf5911391e2195348e7ab122f8ca244077ed3627048b4318`
- `prop.default` sha256 `da9fa08f1bd3ff505ef2035c1dbe1820906c152bb6a50d112313b10a1fe9d7b1`; nilai acuan `ro.debuggable=0`, `ro.adb.secure=1`, `persist.sys.usb.config=none`, `ro.vendor.usb.kpoc_adb=0`.

Offset di bawah adalah virtual address/offset file ELF AArch64 pada binary acuan, kecuali disebut string offset.

## 1. Menu dan state recovery

### 1.1 Sumber state awal

- `main` recovery `0xca054` membaca bootloader message/BCB, memparse argumen boot message, mengenali command `boot-fastboot` (string `0x3d71f`) dan `boot-rescue` (string `0x376d3`), lalu menambah `--fastboot`/`--rescue`.
- `main` mencoba `dlopen("librecovery_ui_ext.so")` di sekitar `0xcb254`, `dlsym("make_device")` di `0xcb288`; fallback `make_device` bawaan `0x17b080` di `0xcb2b4`.
- Di cpio acuan, `system/lib64/librecovery_ui_ext.so` ada. `make_device` ekstensi `0x1014` membuat `ScreenRecoveryUI` + `MTK_Device`. Satu-satunya override besar `MTK_Device::PostWipeData` `0x1068`: membuka `/dev/block/by-name/nvdata` `O_RDWR` (`w1=2` di `0x10a4`), ioctl ukuran, lalu mencoba `BLKSECDISCARD`/`BLKDISCARD`/`BLKZEROOUT`. Ini hanya sesudah wipe data; bukan jalur host/menu baru.
- `BootState` dibuat sekali di `main` call `0xcb3fc`, lalu `Device::SetBootState` PLT di `0xcb408`. `BootState` ctor `0xccc74` menyalin dua string (stage, reason). Jadi reason anti-crack berasal dari state boot yang diteruskan ke `Device`, bukan dari host sideload. Pemetaan persis argumen BCB/CLI ke dua string itu tidak ditutup byte-per-byte di brutal28; jangan klaim penulis reason persis selain “state boot recovery”.
- Prop yang dibaca `main` antara lain `ro.boot.quiescent`, `ro.default.tran.dlc_support`, `ro.debuggable`, `ro.boot.verifiedbootstate`, `ro.default.financial_control`; fungsi vendor `get_securitycom_flag` dan `get_payjoy_flag` juga dipanggil.

### 1.2 Daftar menu acuan

Initializer `librecovery_ui.so` `_GLOBAL__sub_I_device.cpp` `0x1dbac` membangun `g_menu_actions` 12 item. `PopulateMenuItems` `0x1d130` hanya menyalin label dari vektor itu; `RemoveMenuItemForAction` `0x1d24c` menghapus semua item dengan action tertentu lalu populate ulang. Tidak ada syarat tampil per item di initializer; penyempitan terjadi lewat penghapusan action oleh pemanggil/state lain.

| Urutan | Label | BuiltinAction | Bukti string |
|---:|---|---:|---|
| 1 | Reboot system now | 1 | `0x13964` |
| 2 | Reboot to bootloader | 7 | `0x13a2f` |
| 3 | Enter fastboot | 14 | `0x13097` |
| 4 | Apply update from SD card | 2 | `0x13976` |
| 5 | Wipe data/factory reset | 5 | `0x14738` |
| 6 | Wipe cache partition | 6 | `0x140dd` |
| 7 | Mount /system | 10 | `0x1381f` |
| 8 | View recovery logs | 9 | `0x13eda` |
| 9 | Run graphics test | 11 | `0x14268` |
| 10 | Run locale test | 12 | `0x1447f` |
| 11 | Enter rescue | 16 | `0x14907` |
| 12 | Power off | 8 | `0x14750` |

Catatan penting: **tidak ada item menu “Apply update from ADB”** pada daftar acuan. Sideload biasa masuk lewat argumen `--sideload`; rescue lewat `--rescue`/BCB `boot-rescue`/action 16. Caller `ApplyFromAdb` di `start_recovery`: `0xd0130` bool `0`, `0xd0878` bool `0`, `0xd08d8` bool `1` (rescue). Pemetaan action menu ke caller pertama tidak perlu diasumsikan sebagai item ADB karena labelnya tidak ada.

`HandleMenuKey` `0x1d494`: key di luar rentang khusus menghasilkan `-1/-3/-4`; penghitung tersembunyi naik dan pada hitungan 7 mencetak `boot in recovery reason is [%s]` (`0x13856`). Itu hanya log reason, bukan pembuka menu/state baru.

### 1.3 Anti-crack, loan, quiescent

- `start_recovery` `0xcdcd0` membaca `GetStage()`/`GetReason()`, log `stage is [%s]` dan `reason is [%s]`. Reason persis `trigger_anti_crack_exception` (string `0x3c091`, compare `0xce55c–0xce570`) menandai jalur anti-crack; caller tunggal `tran_anti_crack_exception` `0xd1714` adalah `0xcf190`.
- `tran_anti_crack_exception` menampilkan `Error: Trigger anti-crack exceptions.` dan `Your can reboot or power off now.`, dengan label ` Reboot system now` (`0x324a3`) dan ` Power off` (`0x370fd`). Sesuai brutal13: menu dikunci ke reboot/power-off. Brutal28 tidak menemukan jalan keluar dari state itu lewat menu/socket/USB.
- Loan/PayJoy/security adalah gerbang penyempit: string `Cannot do wipe data for device is in loan` `0x32fe6`, `Cannot do adb update for device is in loan` `0x3c0bf`, `Cannot do sdcard update for device is in loan` `0x31dc7`. Tabel persis action→gerbang tidak ditutup; vonis aman: loan hanya menolak aksi, tidak membuka aksi lain.
- `ro.boot.quiescent` hanya memilih mode UI diam/log `Quiescent recovery mode.`; tidak ditemukan pengaruhnya ke USB config selain keputusan umum di `main`.

### 1.4 Socket recovery lokal

- Init: `service recovery /system/bin/recovery`, `socket recovery stream 422 system system`, `seclabel u:r:recovery:s0`.
- `ListenRecoverySocket` `0xccda4`: mengambil fd socket bernama `recovery` (string `0x31d50`), `listen(...,4)`, accept berulang, membaca tepat 1 byte.
- Byte `0x66` (`f`) → atomic `BuiltinAction=14`; byte `0x72` (`r`) → `BuiltinAction=15`; lalu memanggil vtable UI offset `0x88` untuk membangunkan UI. Byte lain: log `Unrecognized char from socket ` (`0x348fa`), tidak mengubah action.
- Ini permukaan lokal antar-proses recovery, bukan host USB. Tanpa proses lokal yang sudah punya akses socket, tidak ada rantai dari sideload/menu ke socket ini yang terbukti.

## 2. State USB: menu, sideload, rescue, fastboot

### 2.1 Keputusan awal di `main`

`SetUsbConfig` `0xcd10c` menulis `sys.usb.config` (string `0x35328`), lalu menunggu `sys.usb.state` (string `0x37dcf`) sama dengan nilai diminta; argumen timeout `0x7fffffffffffffff` di `0xcd18c`. Tafsir aman: tunggu sangat panjang/praktis tanpa batas pendek; signature helper tunggu tidak dibedah sampai nama resmi.

Keputusan `main` sekitar `0xcb7c0–0xcbb58`:

| Kondisi | Nilai diinginkan | Bukti |
|---|---|---|
| mode fastboot | `fastboot` | string `0x3705b`, disiapkan `0xcb7fc` |
| bukan fastboot, `ro.debuggable` benar | `adb` | cek `0xcb808–0xcb850`, pilihan `adb` `0x3caef` di `0xcb934` |
| bukan fastboot, `ro.boot.verifiedbootstate == "orange"` | `adb` | prop `0x38afc`, compare `orange` `0x3b5d5` di `0xcb8c8–0xcb8d0` |
| selain itu | `none` | pilihan `none` `0x34326` di `0xcb928` |

Bila `sys.usb.state` belum sama, recovery lebih dulu `SetUsbConfig("none")` caller `0xcbaf0`, lalu `SetUsbConfig(nilai_diinginkan)` caller `0xcbb20`.

Implikasi OTG: brutal24 benar bahwa menu tidak menulis `tran_otg_enable`; tetapi asumsi “menu diam = gadget lepas” hanya benar pada cabang `none`. Pada cabang `adb`, gadget ADB terikat ke UDC yang sama (`musb-hdrc`) sehingga konflik host/gadget belum tertutup. Pada acuan `ro.debuggable=0`, penentu praktis adalah verified boot state unit; nilai unit brick tidak diketahui.

### 2.2 Trigger init

`init.recovery.mt6833.rc`: `sys.usb.configfs=1`, `sys.usb.controller="musb-hdrc"`, `sys.usb.ffs.aio_compat=1`. Pada `fs && ro.debuggable=0`: tulis `cmode 2`, `start adbd`. Jadi proses adbd bisa hidup sebelum gadget terikat.

`system/etc/init/hw/init.rc`:

- `sys.usb.config=adb`: `start adbd`; bila `sys.usb.ffs.ready=1` dan configfs, PID `0xD001`, symlink `ffs.adb`, bind UDC `${sys.usb.controller}`, `sys.usb.state=adb`.
- `sys.usb.config=sideload`: trigger configfs tidak memulai adbd; bila ffs ready, PID `0xD001`, symlink `ffs.adb`, bind UDC, `sys.usb.state=sideload`.
- `sys.usb.config=fastboot`: `start fastbootd`; PID `0x4EE0`, function `ffs.fastboot`.
- `sys.usb.config=none` configfs: UDC `"none"`, `stop adbd`, `stop fastbootd`, `sys.usb.ffs.ready=0`, hapus symlink function, `sys.usb.state=none`.

### 2.3 Transisi `ApplyFromAdb`

`ApplyFromAdb` `0xd38a4`:

1. Baca `sys.usb.state`; bila bukan `none`, `SetUsbConfig("none")` caller `0xd39b8`. Ini melepas UDC dan menghentikan adbd/fastbootd lewat init.
2. Bangun map handler minadbd (lihat §3).
3. `socketpair` sekitar `0xd3ec4`, `fork` `0xd3f4c`.
4. Child `execv("/system/bin/minadbd", ["--socket_fd", fd] + (rescue ? ["--rescue"] : []))`; string `/system/bin/minadbd` `0x3cb20`, `--socket_fd` `0x37752`, `--rescue` `0x3b5cc`. Mode rescue ditentukan recovery, bukan host.
5. Parent `SetUsbConfig("sideload")` caller `0xd402c` untuk sideload maupun rescue; bedanya hanya argumen minadbd dan handler 8/9.
6. Parent menjalankan `ListenAndExecuteMinadbdCommands` thread dan join, lalu `waitpid` minadbd.
7. Akhir: `SetUsbConfig("none")` caller `0xd422c`; bila state awal bukan `none`, pulihkan state awal dengan `SetUsbConfig(state_awal)` caller `0xd4298` (cek `none` di `0xd4258–0xd4290`).

Tabel state ringkas:

| State | sys.usb.config/state | Proses | Gadget |
|---|---|---|---|
| Menu cabang normal | `none` | adbd mungkin sempat start di `fs`, lalu dihentikan transisi `none` | lepas |
| Menu debuggable/orange | `adb` | adbd | `ffs.adb` terikat `musb-hdrc` |
| Sideload argumen | `sideload` | minadbd, adbd dihentikan dulu | `ffs.adb` oleh minadbd |
| Rescue | `sideload` | minadbd `--rescue`, adbd dihentikan dulu | sama, handler 8/9 aktif |
| Fastboot menu/BCB | `fastboot` | fastbootd | `ffs.fastboot` |
| Anti-crack | mengikuti keputusan awal `main`; tidak ada tulis USB khusus di handler anti-crack | — | tidak membuka transport baru |
| Loan | tidak ada tulis USB khusus yang terbukti; hanya penolakan aksi | — | penyempit |

## 3. Protokol recovery ↔ minadbd

`WriteCommandToFd` minadbd `0xef2c` menulis tepat 8 byte: ASCII `COMD` + int32 command little-endian mentah. `WaitForCommandStatus` `0xf02c` membaca 8 byte: `STAT` + int32 status mentah.

`ListenAndExecuteMinadbdCommands` recovery `0xd4918`: epoll timeout `0x493e0` ms = 300 detik (`0xd4a10–0xd4a1c`), baca 8 byte, cek `COMD` string `0x3e16e`, command wajib `<10` (`cmp w27,#0xa` di `0xd4aec`), cari handler di map, balas `STAT`+status. Return handler berupa pasangan byte: byte rendah menentukan status balasan (negasi), byte kedua menentukan lanjut menunggu. Command tak dikenal/tak ada handler: log unsupported, tanpa balasan `STAT` yang terlihat, lalu `kill(pid_minadbd, SIGKILL)` sekitar `0xd5014–0xd501c`. Timeout epoll juga kill minadbd.

Handler yang didaftarkan `ApplyFromAdb`:

| Command | Sideload biasa | Rescue | Handler |
|---:|---|---|---|
| 0 | ya | ya | `AdbInstallPackageHandler` `0xd45b4` |
| 2 | ya | ya | `AdbRebootHandler` `0xd47c8` → action 1 |
| 3 | ya | ya | `AdbRebootHandler` → action 7 |
| 4 | ya | ya | `AdbRebootHandler` → action 17 |
| 5 | ya | ya | `AdbRebootHandler` → action 18 |
| 6 | ya | ya | `AdbRebootHandler` → action 19 |
| 8 | tidak | ya | lambda `$_2` `0xd5a58`: `WipeData(device,false)`, return `0x100 \| success` |
| 9 | tidak | ya | lambda `$_3` `0xd5ab8`: return `0x101` |
| 1,7 | tidak teridentifikasi | tidak teridentifikasi | tidak ada handler terbukti |

Bukti registrasi 8/9: cabang rescue `tbz w19,#0` di `0xd3cc8`; insert key `8` di `0xd3d98`, vtable lambda `0x1bc6c8`; insert key `9` di `0xd3e24`, vtable `0x1bc710`. Vtable slot invoke menunjuk `0xd5a58` dan `0xd5ab8`.

`AdbInstallPackageHandler`: stat `/sideload/package.zip`, retry sleep 1 detik saat `ENOENT` (batas sekitar 14 pemeriksaan; hitungan persis tidak dijadikan vonis), lalu `FilePackage` + `InstallPackage` `0xda880`, stat `/sideload/exit`, return `0x100 | (InstallResult==0)`. Signature paket tetap gerbang brutal13/19.

`AdbRebootHandler`: tabel di `0x31ca0` bernilai `(7,17,18,19,33,0,28,0)` untuk command 3–6 dibaca sebagai action 7/17/18/19; command lain termasuk 2 → action 1. Nama resmi action 17/18/19 tidak dipetakan dari simbol; konteks minadbd adalah reboot fastboot/recovery/rescue. Return `1`: status sukses dan listener berhenti.

## 4. Transport minadbd / FunctionFS

### 4.1 Main minadbd dan auth

`main` minadbd sekitar `0xd054`: parse `--socket_fd`, `SetMinadbdSocketFd` `0xd970`; bila argc menunjukkan `--rescue`, `SetMinadbdRescueMode(true)` `0xd97c` dan banner type `rescue`, selain itu `sideload`. Di `0xd2fc–0xd304`, global auth-required (GOT `0x2dbf0`) ditulis `0` sebelum `init_transport_registration` `0x1bb30` dan `usb_init` `0x22b74`.

Akibatnya pada CNXN: `handle_packet` `0x125ac` memanggil `handle_offline`, `atransport::update_version` `0x1c8c0`, `parse_banner` `0x11c1c`; bila flag TLS `transport+0xa0` nol dan global auth nol, langsung `handle_online` + `send_connect`. Ini konsisten brutal13 “auth dilewati”, dengan koreksi letak flag.

`transport+0xa0` hanya diset `1` pada STLS (`0x128e8–0x128f4`) sebelum `adbd_auth_tls_handshake` `0x215c0`. AUTH packet bila `transport+0xa0 != 0` diabaikan (`0x126c4`); bila nol, AUTH type 2 diverifikasi, type 3 confirm key, type lain offline. Karena global auth sudah 0, AUTH tidak diperlukan untuk online; jalur AUTH/TLS tidak memberi service tambahan yang terbukti.

### 4.2 State packet

- Ctor `atransport` `0x23088`: online byte `+0x20=0`, version default `0x01000000` di `+0x110`, max_payload `0x100000` di `+0x118`, ConnectionState argumen di `+0x138`. `usb_ffs_open_thread` membuat transport dengan state `4` di `0x22e2c–0x22e30` (offline).
- `handle_online` `0x1119c` set `+0x20=1`. `handle_offline` `0x112a0` set state `4`, `+0x20=0`, tutup semua socket.
- `parse_banner` memetakan token pertama banner host: `bootloader=5`, `device=6`, `recovery=8`, `sideload=9`, `rescue=10`, default host `7`. Ini state label transport dari banner; dispatcher service tidak terbukti memakai label ini untuk membuka service di luar allowlist. Mode rescue/sideload yang menentukan service tetap flag lokal dari argumen minadbd.
- OPEN/OKAY/CLSE/WRTE mensyaratkan online byte `+0x20 != 0`. OPEN juga mensyaratkan arg0 nonzero dan arg1 nol; service name diambil dari payload dengan memangkas NUL ekor, lalu `create_local_service_socket` `0x1894c` dan `create_remote_socket` `0x18cf8`, balas `send_ready`.
- OKAY/CLSE/WRTE memakai `find_local_socket`; ID nol/tidak dikenal ditolak atau dibalas close sesuai cabang. Packet command tak dikenal hanya log `handle_packet: what is %08x?!` (`0x6108`) lalu selesai.
- `check_header` `0x1d1f0`: magic packet harus komplemen command (`msg.magic == ~msg.command`, `0x1d214–0x1d224`) dan `data_length <= transport.max_payload` (`0x1d228–0x1d234`). `update_version` membatasi version maksimum `0x01000001` dan max_payload maksimum `0x100000`; host hanya bisa menurunkan.
- Payload size harus sama `data_length` sebelum dispatch handle_packet; ketidakcocokan tidak masuk handler service.

### 4.3 Dispatcher service

`daemon_service_to_fd` `0xd994` adalah allowlist prefix:

- `reboot:` dengan argumen kosong/bootloader/rescue/recovery/fastboot → `RebootHostService` `0xe130`, command recovery 2/3/6/5/4 sesuai brutal13.
- `rescue-install:` → `RescueInstallHostService` `0xe2d0` (FUSE install, command 0).
- `sideload-host:` → `SideloadHostService` `0xed64` (FUSE sideload, command 0).
- `rescue-getprop:` → `RescueGetpropHostService` `0xe328`, command 9 sesudah nilai prop ditulis ke host.
- `rescue-wipe:` → `WipeDeviceService` `0xe9d4`, command 8; argumen tepat dua token, token pertama `userdata`, token kedua ukuran balasan `>=8` (brutal19).

Tidak ditemukan service shell/file/sync/forward bebas di dispatcher minadbd acuan. `create_local_service_socket`/`service_to_fd` tidak dibedah baris-per-baris sampai semua cabang nama lokal; vonis dibatasi: tidak ada bukti service di luar allowlist di atas pada jalur OPEN minadbd.

Penting: service rescue di minadbd tetap dapat dipanggil namanya pada sideload biasa, tetapi command 8/9 tidak punya handler recovery pada mode itu; listener recovery akan unsupported/kill minadbd. Untuk getprop, nilai bisa sempat terkirim sebelum command 9; itu oracle baca prop, bukan tulis. Untuk wipe, wipe hanya mencapai `WipeData` pada rescue sejati.

### 4.4 FunctionFS

- `open_functionfs` `0x289ac` membuka `/dev/usb-ffs/adb/ep1` bulk-out, `ep0` control, `ep2` bulk-in; menulis descriptor V2 0xe4 byte ke ep0 (`write` di `0x28d20–0x28d24`), fallback V1 0x3e byte dan strings 0x20 byte bila V2 gagal; sesudah descriptor sukses set `sys.usb.ffs.ready=1` (`0x28f14–0x28f58`). Isi descriptor byte-per-byte tidak dipetakan; tidak ada bukti interface selain ADB FunctionFS dari init/configfs dan string `ADB Interface`.
- `usb_ffs_open_thread` juga memonitor `sys.usb.adb.disabled`; bila aktif, USB dipause. Ini gerbang penyempit.
- `UsbFfsConnection::ProcessRead` `0x26f28`: state baca header 0x18 byte; bila byte berlebih saat menunggu payload/header, log `received too many bytes while waiting for payload` / `received packet of unexpected length while reading header` dan koneksi masuk jalur error/stop. Reassembly tidak memberi packet tumpang-tindih yang terbukti melewati `check_header`.
- Event FunctionFS BIND/UNBIND/ENABLE/DISABLE/SETUP/SUSPEND/RESUME ditangani monitor; perlakuan control SETUP tidak dibedah sampai semua cabang. Itu sisa permukaan kernel/FFS, bukan bukti bypass.

## 5. Tabel tertutup / terbuka sempit / belum diketahui

| Permukaan | Status | Catatan |
|---|---|---|
| Menu label/action | tertutup peta | 12 item, tidak ada ADB menu |
| Anti-crack | penyempit | reboot/power-off saja |
| Loan/PayJoy | penyempit | tolak wipe/adb/sdcard; tabel persis belum |
| Socket recovery lokal | terbuka sempit lokal | 1 byte `f/r`, init socket 422 system system |
| Menu USB normal | gadget lepas | cabang `none` |
| Menu USB orange/debuggable | gadget ADB terikat | koreksi brutal24; konflik OTG belum uji |
| Sideload transport | terbuka sempit | CNXN tanpa auth, OPEN allowlist, FUSE read-only, signature paket |
| Rescue transport | terbuka sempit lebih | + getprop oracle, wipe userdata, reboot variants |
| Command 8/9 sideload biasa | mati di recovery | handler hanya rescue; kill minadbd |
| AUTH/STLS | tidak menambah service terbukti | auth global 0; TLS flag terpisah |
| Packet header | tertutup batas | magic komplemen, data_length ≤ max_payload ≤1 MiB |
| FunctionFS descriptor/SETUP | sebagian | descriptor ditulis, ready diset; isi/SETUP belum byte-per-byte |
| Kernel musb/TCPC/OTG role | belum diketahui runtime | di luar vendor_boot userspace; konflik gadget vs host belum uji |
| Build/state unit brick | belum diketahui | verifiedbootstate, BCB reason, loan, anti-crack, kesamaan build |

## 6. Dampak ke ledger

- Brutal13 tetap: `.map` SD taint pra-signature terkuat, FUSE sideload read-only, payload signature/hash tetap gerbang, anti-crack mengunci menu.
- Brutal19 tetap: max_payload, rescue-wipe argumen, FUSE opcode, metadata signature, modul hanya dari ramdisk.
- Brutal24 dikoreksi sempit: menu diam bisa `adb` pada orange/debuggable; syarat OTG probe/atag tidak berubah.
- Brutal25 tetap: atag penulis LK, recovery `g_boot_mode=2`, `fastboot boot` mematikan host OTG, DTBO overlay acuan.
- Tidak ada lead baru yang menaikkan peluang. Sisa yang masih sah disebut belum tertutup: perilaku runtime musb saat gadget `adb` terikat vs OTG host, FunctionFS SETUP/kernel, state persisten unit, dan kesamaan build unit dengan V571 acuan.
