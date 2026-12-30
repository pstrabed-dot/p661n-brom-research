# Brutal30 — Permukaan adbd ramdisk recovery: cabang menu-adb/orange/debuggable

30 Des 2026. Offline statis bahan lokal. **Tidak PoC, tidak eksekusi binary
perangkat, tidak flash, tidak sentuh HP, tidak kirim pesan.** Unit brick anonim.
Titik berangkat: brutal28 (menu diam bisa `sys.usb.config=adb` bila
`ro.debuggable` atau verifiedbootstate `orange`), brutal24/25 (OTG host
`g_boot_mode=2`), brutal14 (loan securitycom `0x3a` + PayJoy frp), brutal18
(SELinux enforcing dipaksa init, first-stage mount dilewati di recovery).
Offset adbd = VA/offset file ELF (`.text` VA = offset file).

## 0. Vonis ringkas

1. **Tidak ada rantai baru adbd → tulis partisi/unbrick untuk unit locked
   hijau. Peluang unbrick tidak berubah.** Gerbang penentu berlapis dan
   masing-masing cukup mematikan sendiri: (a) di cabang hijau gadget ADB
   tidak pernah terikat UDC dan adbd dihentikan recovery; (b) kalaupun
   gadget terikat (orange/debuggable), auth RSA tetap wajib; (c) kalaupun
   auth lolos, shell uid 2000 domain `shell` tanpa caps, SELinux enforcing,
   node block bukan miliknya; (d) `root:` ditolak di build non-debuggable.
2. **Koreksi asumsi umum #1: orange ≠ auth mati.** `auth_required` awal `1`;
   cabang hijau+non-debuggable memaksanya tetap `1` tanpa membaca prop.
   Cabang orange/debuggable membaca `ro.adb.secure` (default baca `false`)
   — tetapi `prop.default` acuan `ro.adb.secure=1`, jadi auth tetap wajib
   di semua cabang acuan.
3. **Koreksi asumsi umum #2: orange ≠ root.** Drop-privilege hanya
   bergantung `ro.secure`/`ro.debuggable`/`service.adb.root`, bukan
   verifiedbootstate. Acuan (`ro.secure=1`, `ro.debuggable=0`) selalu drop
   ke uid/gid 2000, caps dibersihkan, domain adbd `u:r:adbd:s0`, shell
   `u:r:shell:s0`. Cabang root (uid 0 + `u:r:su:s0`) butuh `ro.secure=0`
   atau debuggable + `service.adb.root=1`; service `root:` sendiri menolak
   non-debuggable persis: `adbd cannot run as root in production builds`.
4. **Temuan sempit baru: pola cacat CVE-2026-0073 ada di binary acuan ini**
   (Android 12, adbd 31.0.2), meski buletin resmi Mei 2026 mencantumkan
   Android 14–16. `adbd_tls_verify_cert` lambda membandingkan kunci dikenal
   (RSA dari daftar kunci) dengan kunci peer via `EVP_PKEY_cmp` dan
   menganggap **semua hasil bukan-nol** sebagai cocok (`cbz` hanya untuk
   hasil `0`), termasuk hasil negatif beda-tipe-kunci. Di konteks recovery
   unit locked hijau pola ini **mati dua gerbang sebelum tercapai**:
   gadget tidak terikat, dan daftar kunci dikenal tidak terbaca
   (`/adb_keys` tidak ada di ramdisk; `/data/misc/adb/adb_keys` di userdata
   FBE yang tidak ter-mount/terdekripsi di recovery). Ini audit pola
   instruksi, bukan klaim eksploitasi dan bukan PoC.
5. **jdwp/track-jdwp/track-app mati compiled-out**: stub return null/-1.
   `remount:`/`backup:`/`restore:`/`disable-verity:`/`enable-verity:`
   mengeksekusi `/system/bin/{remount,bu,disable-verity,enable-verity}`
   yang **tidak ada di ramdisk recovery** — mati exec di acuan.
6. **Loan/PayJoy bukan gerbang adbd dan adbd bukan jalan memutarnya**:
   flag securitycom `0x3a`/PayJoy hanya dibaca recovery menu/fastbootd
   (brutal14); adbd tidak membacanya, dan shell uid 2000 tidak punya jalur
   terbukti menulis `proinfo`/`frp`.

Keyakinan: tinggi untuk syarat jalan/auth/uid/domain/daftar service/pola
`EVP_PKEY_cmp` pada build acuan (simbol utuh, tidak stripped); sedang untuk
label semantik sebagian cabang; rendah/tidak diketahui untuk state unit
brick (verifiedbootstate persis, kesamaan build, isi userdata) dan isi
avtab SELinux (tidak diparse sesi ini).

## 1. Bahan dan hash (dihitung ulang sesi ini)

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `vendor_boot_141_inys.img` (V571) | 67.108.864 | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| `bootv612_137_q506.img` | 41.943.040 | `d5aec591b6feb410cfcde31186a50b7f1b8ac38fbe4d6d7f842b0729a5bf2845` |
| `system/bin/adbd` (ramdisk vendor_boot) | 2.112.416 | `ea2188e1d49acba1bd391c9bd7a982117f9f14e18c3c4b390e6337038aacdf8d` |
| `system/bin/minadbd` | 198.704 | `ff594cc65d2a5c3cedc16115c6c230c6f12433654ab97b5b7068512bbccb6d9f` |
| `system/bin/recovery` | 1.859.120 | `000e58443768d3e1a518776f71d3822ea26b541ea7886b682164f8195411b615` |
| `system/lib64/libadbd_auth.so` | — | `b0a4a3e1d852df9011c39615f18dd489d849c3775d303b4d40bae7d18f691874` |
| `sepolicy` | 1.254.768 | `da6fee85fa749c0243442034a74b30e1368f4cf42e1fa7fcb695b162136d95f9` |
| `prop.default` | 31.013 | `da9fa08f1bd3ff505ef2035c1dbe1820906c152bb6a50d112313b10a1fe9d7b1` |

- adbd: ELF64 AArch64 PIE, **not stripped** (symtab 5.753 entri), BuildID
  `d9316d0c55ff7252c9a9dd7844b5ae50`, `.text` `0x94000–0x1bbe44`.
- Versi: string `31.0.2` di `0x13391`, dipakai `adb_version` `0x98c8c`.
- Build acuan: fingerprint
  `Itel/P661N-GL/itel-P661N:12/SP1A.210812.016/250106V571:user/release-keys`,
  Android 12, SDK 31, `ro.build.version.security_patch=2025-01-05`.
  Header `bootv612` terpisah: OS 12.0.0, patch level header 2024-11 —
  adbd yang dibedah berasal dari ramdisk vendor_boot V571, bukan boot V612;
  kesamaan adbd unit brick dengan acuan tidak diketahui.
- Prop penentu di `prop.default`: `ro.debuggable=0` (baris 103),
  `ro.secure=1`, `ro.adb.secure=1`, `persist.sys.usb.config=none`,
  `ro.vendor.usb.kpoc_adb=0`.

## 2. Syarat persis adbd jalan di recovery unit locked hijau

### 2.1 Dua hal berbeda: proses hidup vs gadget terikat

- Init: `service adbd /system/bin/adbd --root_seclabel=u:r:su:s0
  --device_banner=recovery`, `disabled`, socket `adbd stream 660 system
  system`, `seclabel u:r:adbd:s0` (`init.rc:76-79`).
- `init.recovery.mt6833.rc`: `on fs && property:ro.debuggable=0` →
  `write cmode 2`, `start adbd`. Jadi di acuan proses adbd **selalu sempat
  start** pada tahap `fs`, sebelum recovery jalan (`class_start default`
  pada `on boot`, sesudah `late-init` → `fs`/`post-fs`).
- `adbd_main` `0x94078`: sesudah drop-privilege, `adbd_auth_init` `0x945dc`,
  cek `access("/dev/usb-ffs/adb/ep0")` `0x945e4`, lalu `usb_init` `0xc0668`
  membuka FunctionFS dan menulis descriptor; `sys.usb.ffs.ready=1`
  disetel dari jalur FFS. **Descriptor siap ≠ terikat UDC.**
- Ikatan UDC hanya dari trigger init:
  `sys.usb.config=adb && sys.usb.ffs.ready=1 && sys.usb.configfs=1` →
  PID `0xD001`, symlink `ffs.adb`, `write UDC ${sys.usb.controller}`
  (`musb-hdrc`). `sys.usb.config=none` configfs → UDC `"none"`,
  `stop adbd`, `stop fastbootd`, `sys.usb.ffs.ready=0`.
- Keputusan `sys.usb.config` awal ada di recovery `main` (brutal28 §2.1):
  fastboot → `fastboot`; `ro.debuggable` benar **atau**
  `ro.boot.verifiedbootstate == "orange"` → `adb`; selain itu → `none`.

**Cabang hijau + non-debuggable (unit locked acuan):** adbd start sesaat
di `fs`, gadget tidak pernah terikat (belum ada yang menyetel
`sys.usb.config=adb`), lalu recovery menyetel `none` → init menghentikan
adbd dan melepas UDC. Host USB tidak pernah melihat interface ADB di menu
recovery. Jendela `fs`→recovery-main bukan jendela host: tanpa bind UDC
tidak ada enumerasi interface, jadi tidak ada balapan yang bisa dimenangkan
host dari luar. Ini fakta urutan init.rc + trigger, bukan uji perangkat.

### 2.2 Penulis tiap prop penentu; bisa dipengaruhi host/storage tanpa tulis?

| Prop | Penulis di acuan | Nilai acuan | Dipengaruhi host/storage tanpa tulis partisi? |
|---|---|---|---|
| `ro.debuggable` | `prop.default` ramdisk (image bertanda tangan); `ro.*` sekali set | `0` | Tidak terbukti. Tidak ada konsumen SD/OTG/sideload yang menyetelnya sebelum signature; cmdline `androidboot.*` dipetakan init ke `ro.boot.*`, bukan `ro.debuggable` (tidak ada string `androidboot.debuggable` di init acuan) |
| `ro.boot.verifiedbootstate` | LK via cmdline/bootconfig `androidboot.verifiedbootstate` dari state AVB lock | unit locked = `green` (inferensi AVB baku, bukan bahan unit) | Tidak. Mengubahnya = mengubah lock state/verifikasi LK; jalur preloader/DA tertutup vonis lama, bukan permukaan recovery |
| `ro.adb.secure` | `prop.default` | `1` | Tidak terbukti; sama seperti `ro.debuggable` |
| `ro.secure` | `prop.default` | `1` | Tidak terbukti |
| `service.adb.root` | `restart_root_service` adbd (butuh sesi terauth + debuggable) atau proses lokal berhak setprop | tidak disetel | Tidak dari host tanpa auth; trigger init `on property:service.adb.root=1` → `restart adbd` hanya bereaksi sesudah prop disetel pihak lokal |
| `sys.usb.config` | recovery `main`/`ApplyFromAdb`, trigger init | diputuskan recovery | Tidak dari host; host hanya melihat hasil bind/tidak |
| `persist.sys.usb.config` | persist props `/data/property` | `none` di prop.default | `/data` tidak ter-mount sebelum recovery jalan (brutal18), userdata FBE `latemount` + `fileencryption=...v2` di fstab; persist unit tidak terbaca sebagai taint awal |

Catatan: `ro.vendor.tran_usbdebug=951` dan `ro.vendor.tran_disable_selinux=851`
di prop.default adalah nomor urut daftar prop vendor; brutal18 membuktikan
nol konsumen untuk `tran_disable_selinux` di ramdisk. Sesi ini tidak
menemukan konsumen `tran_usbdebug` di adbd/recovery/minadbd (grep string
binary); jangan jadikan sakelar.

### 2.3 Cabang orange/debuggable (pembanding, bukan unit locked)

Bila verifiedbootstate `orange` atau `ro.debuggable=1`: recovery menyetel
`sys.usb.config=adb`, init mengikat `ffs.adb` ke `musb-hdrc`, host melihat
interface ADB (VID `0x18D1` PID `0xD001`) dengan banner `recovery`.
Konflik peran gadget-vs-OTG-host brutal24/28 tetap berlaku di cabang ini.
Semua §3 di bawah adalah permukaan cabang ini; di cabang hijau permukaan
itu tidak terjangkau sama sekali.

## 3. Bila adbd jalan (cabang orange/debuggable): auth, uid, domain, service

### 3.1 Auth RSA wajib di semua cabang acuan

`adbd_main` `0x94078`:

1. Baca `ro.boot.verifiedbootstate` (`0x10610`, `GetProperty` `0x94118`),
   bandingkan `"orange"` (`0x12124`, compare `0x94150`) → `w19`.
2. `__android_log_is_debuggable()` `0x941a4` (membaca `ro.debuggable`).
3. `w8 = (!debuggable) & ~orange` (`bic` `0x941b0`); bila `w8 != 0`
   lompat `0x941b4 → 0x94210`, **melewati** pembacaan `ro.adb.secure`.
4. Selain itu (orange atau debuggable): `auth_required =
   GetBoolProperty("ro.adb.secure", false)` (`0x941bc`, call `0x941ec`),
   disimpan ke global `auth_required` `0x1c4e04` (GOT `0x1c2740`).
5. Nilai awal `auth_required` di `.data` (file offset `0x1c3e04`) = `1`.

Hasil acuan: hijau+non-debuggable → auth `1` paksa; orange/debuggable →
auth = `ro.adb.secure` = `1` dari prop.default. **Tidak ada cabang acuan
dengan auth mati.** Auth mati hanya bila image membawa `ro.adb.secure=0`
**dan** (orange atau debuggable) — bukan bahan ini.

Alur packet `handle_packet` `0x9a2e8`:

- CNXN (`0x9a380`): `handle_offline`, `update_version`, `parse_banner`
  `0x99958`; bila transport TLS (`transport+0xa0 != 0`, `0x9a73c`) →
  `send_tls_request` `0x995f8`; selain itu bila `auth_required`
  (`0x9ab00–0x9ab14`) → `send_auth_request` `0xbb8c4` (token 20 byte dari
  `/dev/urandom`, string `0xe701`); bila auth tidak wajib →
  `handle_online` + `send_connect` (`0x9ab2c`).
- AUTH type 2 (`0x9a414`): `adbd_auth_verify` `0xbb51c` memeriksa tanda
  tangan token terhadap daftar kunci dikenal (`adbd_auth_get_public_keys`
  PLT, lambda `IteratePublicKeys`); cocok → `adbd_auth_verified`
  `0xbba8c`. Gagal berulang dibatasi jeda (`sleep_for` di jalur gagal
  `0x9a888`, penghitung di `transport+0xe8`).
- AUTH type 3 (`0x9a40c`): kunci publik host disimpan ke transport lalu
  `adbd_auth_confirm_key` `0xbbb4c` → `adbd_auth_prompt_user[_with_id]`
  ke framework lewat socket `adbd` init. **Di recovery tidak ada
  framework/system_server** yang menjawab prompt; kunci baru tidak pernah
  terkonfirmasi dari menu recovery. Yang bisa lolos hanya kunci yang
  sudah ada di daftar dikenal.
- Daftar kunci dikenal (`libadbd_auth.so` string): `/data/misc/adb/adb_keys`
  (`0x2cd1`) dan `/adb_keys` (`0x2ad3`). Di ramdisk acuan `/adb_keys`
  **tidak ada**; `/data` kosong di ramdisk dan userdata FBE tidak
  ter-mount/terdekripsi di recovery, jadi daftar terbaca kosong pada
  keadaan menu recovery biasa. Wipe data pun menghapus kunci itu.
- STLS (`0x9a624`): host dapat memicu `adbd_auth_tls_handshake` `0xbc12c`
  kapan saja sesudah transport ada; verifikasi sertifikat klien memakai
  `adbd_tls_verify_cert` `0xbbee4` terhadap daftar kunci yang sama.
  TLS bukan jalan memutar daftar kunci — kecuali pola cacat §3.4.

### 3.2 uid, gid, caps, domain

Drop-privilege `adbd_main` sesudah `minijail_new` `0x94248`:

- Supplementary gids 13 nilai di `0x13dfc`, dipasang `0x94278`:
  `1011, 1007, 1004, 3003, 3002, 3001, 1028, 1015, 3006, 3009, 3011,
  1078, 1079` (adb, log, input, inet, net_bt, net_bt_admin, sdcard_r,
  sdcard_rw, net_bw_stats, net_bw_acct, uhci, ext_data_rw, ext_obb_rw —
  nama grup adalah pemetaan AID baku, inferensi label).
- `ro.secure` dibaca `0x9428c` (default `true`), `__android_log_is_debuggable`
  `0x942c4`, `service.adb.root` dibaca `0x942d8`. Keputusan drop (`w20`,
  `0x94330–0x94404`): drop bila `ro.secure && (!debuggable ||
  service.adb.root != "1")`, atau `service.adb.root == "0"`.
  Acuan: `1 && (1 || …)` → **drop**.
- Drop: bila non-debuggable `minijail_use_caps(0xc0)` `0x94418` (bit
  CAP_SETGID/CAP_SETUID untuk proses drop itu sendiri), `change_gid(2000)`
  `0x94424`, `change_uid(2000)` `0x94430`, `minijail_enter` `0x94438`,
  lalu `cap_clear_flag` tiga set (`0x94474/0x94498/0x944bc`) +
  `cap_set_proc` `0x944dc`. Hasil: adbd uid/gid **2000 (shell)**, caps
  bersih, domain tetap `u:r:adbd:s0` dari seclabel init (tidak ada setcon
  di cabang drop).
- Tidak drop (hanya `ro.secure=0` atau debuggable+root): `minijail_enter`
  `0x94544` lalu `selinux_android_setcon(root_seclabel)` `0x94554`,
  root_seclabel dari argumen init `--root_seclabel=u:r:su:s0`. Hasil:
  uid 0, domain `su`. Bukan cabang acuan.
- Shell subprocess `StartSubprocess` `0xa6c00`: anak memeriksa
  `getcon()`; bila persis `u:r:adbd:s0` (`0x10676`, strcmp `0xa82ac`) →
  `selinux_android_setcon("u:r:shell:s0")` (`0xc5b5`, call `0xa82bc`),
  lalu `execle("/system/bin/sh")` `0xa832c`. uid anak = uid adbd (2000
  acuan). Di cabang root domain anak tetap `su` (syarat strcmp gagal).
- Service non-shell (sync/dev/socket_spec/reverse) berjalan di thread
  adbd sendiri: uid 2000, domain `adbd`, bukan `shell`.

### 3.3 Daftar service persis (dispatcher binary)

`create_local_service_socket` `0xa12e8` → `daemon_service_to_socket`
`0xa3f50` lebih dulu, lalu `service_to_fd` `0xa30ec` (socket_spec lebih
dulu, baru `daemon_service_to_fd` `0xa47ec`). OPEN mensyaratkan transport
online (`transport+0x20`, cek `0x9a58c`), jadi semua service di bawah
berada **sesudah** auth/TLS lolos.

| Service | Bukti | Keadaan di recovery acuan |
|---|---|---|
| `shell` (prefix 5, `0xa5080`) → `ShellService` `0xa39b8` | shell_v2/raw/pty | Hidup bila auth lolos; uid 2000 domain shell |
| `exec:` (`0xa50b4`) → `StartSubprocess` | subprocess langsung | Sama seperti shell |
| `sync:` (`0xa5110`) → `file_sync_service` `0xaa3d8` | stat/lstat/list/send/recv v1+v2, kompresi brotli/lz4/zstd | Hidup; jalan sebagai adbd uid 2000 domain adbd; path dibatasi izin/SELinux proses itu |
| `dev:<path>` (`0xa4fdc`) → `unix_open` `0xa52d0` | buka path apa saja sebagai adbd | Hidup; dibatasi uid/domain adbd |
| socket_spec: `tcp:`, `localabstract:`, `localfilesystem:`, `localreserved:`, `vsock:`, `acceptfd:` (`service_to_fd` `0xa3128`) | connect dari adbd | Hidup; tujuan lokal dibatasi SELinux/izin |
| `reverse:` (`0xa516c`) → `reverse_service` `0xa3670` | listener di perangkat diteruskan ke host | Hidup sesudah auth; bukan permukaan pra-auth |
| `framebuffer:` (konstanta inline `0xa48fc–0xa4920`) → `framebuffer_service` `0xaf41c` | baca framebuffer | Hidup sesudah auth; di recovery sumber grafis terbatas (tidak dibedah) |
| `reboot:` (`0xa49d8`) | non-debuggable: thread reboot internal `0xa4c5c`; debuggable: exec `/system/bin/reboot <arg>` `0xa4b84` | Hidup sesudah auth; hanya reboot |
| `root:` persis (`0xa4a28`) → `restart_root_service` `0xaf738` | uid≠0 + non-debuggable → tulis `adbd cannot run as root in production builds\n` (`0xf7c9`), tidak setprop | **Mati di acuan** |
| `unroot:` → `restart_unroot_service` `0xaf88c` | set `service.adb.root=0` | Tidak menaikkan hak |
| `tcpip:` (`0xa4eac`), `usb:` (`0xa4f74`) | restart adbd mode TCP/USB | Sesudah auth; tidak membuka auth baru |
| `reconnect` (`0xa51a4`), `spin` (`0xa5204`) | reconnect/spin service; spin menolak non-debuggable (`refusing to spin on non-debuggable build` `0x11089`) | Tidak relevan unbrick |
| `remount:` (`0xa492c`) → exec `/system/bin/remount ` | binary tidak ada di ramdisk | **Mati exec di acuan** |
| `backup:`/`restore:` (`0xa4a6c`/`0xa4c10`) → `/system/bin/bu …` | binary tidak ada di ramdisk | **Mati exec di acuan** |
| `disable-verity:`/`enable-verity:` (`0xa4ce0`/`0xa4e58`) | binary tidak ada di ramdisk | **Mati exec di acuan** |
| `jdwp:` (`0xa5024`) → `create_jdwp_connection_fd` `0xbf598` | stub return -1 (8 byte) | **Mati compiled-out** |
| `track-jdwp`, `track-app` (`0xa3f50`) → `create_jdwp_service_socket` `0xbf590` | stub return null; `init_jdwp` `0xbf5a4` no-op | **Mati compiled-out** |
| `sink:`/`source:` (`0xa3fe8`/`0xa40c0`) | socket uji internal | Sesudah auth; bukan jalur partisi |
| `abb:` / `install:` | tidak ada di dispatcher | Tidak ada |

Fitur banner `supported_features` `0xb5354`: antara lain
`fixed_push_mkdir`, `fixed_push_symlink_timestamp`, `remount_shell`,
`track_app`, `sendrecv_v2` (+brotli/lz4/zstd/dry_run), `openscreen_mdns`,
`stat_v2`, `lstat_v2` (string di §1/§3.3). `track_app` diiklankan tetapi
implementasi tracker-nya stub jdwp di atas — banner bukan bukti service
hidup.

Forward dari host (`forward:`) adalah service sisi host adb, bukan
dispatcher daemon; yang ada di daemon adalah `reverse:` di atas dan
`handle_forward_request` untuk permintaan reverse-forward. Tidak ada
permukaan forward pra-auth.

### 3.4 CVE yang cocok versi/SPL persis

- SPL acuan `2025-01-05`, Android 12, adbd 31.0.2. CVE adbd yang ditemukan
  cocok pola binary: **CVE-2026-0073** (buletin Android Mei 2026, SPL
  perbaikan 2026-05-01, versi resmi tercantum Android 14/15/16/16QPR2 —
  sumber sekunder yang dibaca sesi ini; buletin resmi tidak dibuka
  langsung, label sumber itu dipertahankan).
- Pola di binary acuan, `adbd_tls_verify_cert` `0xbbee4`:
  bila `auth_required == 0` langsung lolos (`0xbbf14`, log
  `: auth not required` `0xf88b` — tidak terjadi di acuan); selain itu
  ambil pubkey sertifikat peer, iterasi kunci dikenal
  (`adbd_auth_get_public_keys` `0xbbf68`). Lambda `0xbdb6c`: kunci dikenal
  di-decode base64 (panjang `0x20c`, `0xbdc88`), `android_pubkey_decode`
  `0xbdca0`, `EVP_PKEY_new` + `EVP_PKEY_set1_RSA` `0xbdca8–0xdcb4`, lalu
  `EVP_PKEY_cmp(known, peer)` `0xbdcc4`. Hasil disimpan `w24`;
  `cbz w24, #0xbde38` (`0xbdce0`) hanya menolak hasil tepat `0`
  (kunci sama-tipe tapi beda). Hasil bukan-nol lain — termasuk negatif
  beda tipe kunci — jatuh ke `*authorized = 1` (`0xbdd08–0xbdd0c`).
  `cset eq` di `0xbdcd0` hanya untuk log. Ini persis pola logika yang
  dideskripsikan untuk CVE-2026-0073; penamaan CVE untuk build Android 12
  ini adalah inferensi pola, bukan pencantuman buletin.
- Syarat pola itu berarti apa-apa di recovery, semuanya harus lolos:
  (1) gadget ADB terikat — hanya cabang orange/debuggable, **mati di
  hijau**; (2) host memicu STLS/TLS handshake — mungkin dari host USB
  bila (1) lolos; (3) **daftar kunci dikenal tidak kosong dan terbaca**
  oleh adbd — di recovery acuan `/adb_keys` absen dan
  `/data/misc/adb/adb_keys` tidak terbaca (userdata FBE belum
  ter-mount/terdekripsi), jadi lambda perbandingan tidak pernah jalan;
  (4) hasil akhirnya shell uid 2000, bukan root — rantai partisi tetap
  §4. Syarat (1) dan (3) masing-masing mematikan pola ini untuk unit
  locked hijau di menu recovery.
- CVE lain yang sempat muncul di pencarian dan **bukan** adbd:
  CVE-2024-0031 adalah Bluetooth ATT (buletin Feb 2024), bukan permukaan
  ini. Tidak ditemukan CVE adbd lain yang cocok Android 12/SPL 2025-01-05
  dari pencarian sesi ini; itu batas cakupan pencarian, bukan bukti
  ketiadaan mutlak.

## 4. Rantai adbd → tulis partisi/unbrick: gerbang per gerbang

Andaikan cabang orange/debuggable dan auth lolos (bukan unit locked
hijau), rantai ke tulis partisi bebas tetap mati berlapis:

| Gerbang | Keadaan | Bukti |
|---|---|---|
| Gadget terikat | Hijau: tidak. Orange/debuggable: ya | §2.1, brutal28 §2 |
| Auth RSA/TLS | Wajib semua cabang acuan; kunci baru tak terkonfirmasi tanpa framework; kunci dikenal tak terbaca di recovery | §3.1, §3.4 |
| uid/caps shell | uid/gid 2000, caps bersih, supp gid terbatas | §3.2 |
| `root:` | Ditolak non-debuggable | `0xaf738`, string `0xf7c9` |
| SELinux | Enforcing dipaksa init (brutal18 §4); adbd `u:r:adbd:s0`, shell `u:r:shell:s0`; label block per partisi terpisah (`boot_block_device`, `lk_block_device`, `mcupmfw_block_device`, dll di `vendor_file_contexts`); node `/dev/block/*` tanpa aturan ueventd khusus di ramdisk (default root) | `init.rc:79`, `0xa82ac`, file_contexts; **avtab tidak diparse sesi ini** — klaim "shell tidak punya allow write block" adalah inferensi pola AOSP + label, bukan bukti avtab |
| Binary berbahaya di ramdisk | `dd`/`blockdev`/`mount`/`setprop`/`setenforce` ada (toybox), tetapi berjalan sebagai shell uid 2000 domain shell; `remount`/`bu`/`disable-verity`/`enable-verity` absen | daftar `system/bin` §3.3 |
| dm-verity/AVB | First-stage mount dilewati di recovery (brutal18); logical partition tidak ter-mount dari menu kecuali `Mount /system`; menulis partisi mentah kalaupun bisa tetap menghadapi verifikasi AVB/LK pada boot berikutnya untuk image bertanda tangan | brutal18 §2/§4, fstab `avb=vbmeta_system` |
| Locked bootloader | Orange berarti sudah unlocked — bukan keadaan unit brick; hijau berarti gadget mati di gerbang pertama | §2 |
| Loan securitycom `0x3a` / PayJoy frp | Tidak dibaca adbd; shell tidak terbukti bisa menulis `proinfo[0x2a0000]`/`frp` (node block + SELinux di atas); menu update/wipe/fastboot tetap tergerbang recovery sendiri | brutal14 |
| Anti-crack menu | Mengunci menu recovery, tidak membuka/menutup adbd; adbd tidak bisa mengubah reason BCB tanpa tulis misc (block, gerbang sama) | brutal28 §1.3 |

Kesimpulan rantai: **mati di gerbang gadget untuk hijau; mati di auth
untuk orange tanpa kunci dikenal terbaca; mati di uid/SELinux/root-refusal
untuk shell yang sah sekalipun.** Tidak ada gerbang yang "hampir lolos"
di bahan acuan. Satu-satunya pola cacat nyata (§3.4) berada di belakang
dua gerbang yang tertutup di konteks ini dan hasilnya pun hanya shell
uid 2000.

## 5. minadbd vs adbd penuh

| Aspek | minadbd (sideload/rescue) | adbd penuh (cabang adb) |
|---|---|---|
| Ukuran/hash | 198.704 B, `ff594cc6…` | 2.112.416 B, `ea2188e1…` |
| Cara start | fork+exec dari recovery `ApplyFromAdb`, argumen `--socket_fd` (+`--rescue`) | service init, `disabled`, start via `fs` trigger / `sys.usb.config=adb` |
| Gadget | `sys.usb.config=sideload`, PID `0xD001` | `sys.usb.config=adb`, PID `0xD001`, UDC sama `musb-hdrc` |
| Auth | global auth dipaksa `0` di `main` sebelum transport (brutal28 §4.1); CNXN langsung online | auth `1` semua cabang acuan; RSA token / TLS cert vs daftar kunci |
| Dispatcher | allowlist 5: `reboot:`, `rescue-install:`, `sideload-host:`, `rescue-getprop:`, `rescue-wipe:` (brutal28 §3–4) | penuh §3.3: shell/exec/sync/dev/socket_spec/reverse/framebuffer/reboot/root(unroot)/tcpip/usb/reconnect/spin/sink/source + yang mati exec/stub |
| uid/domain | anak recovery (service recovery tanpa user → root, domain `recovery`; inferensi init default) | drop uid 2000, domain adbd/shell |
| Permukaan tulis | FUSE baca paket + signature recovery; rescue-wipe hanya userdata via handler recovery | shell/sync/dev dibatasi uid 2000 + SELinux enforcing |
| Saling eksklusif | `ApplyFromAdb` menyetel `none` dulu (stop adbd) lalu `sideload`; selesai memulihkan state awal | dihentikan saat sideload/fastboot/none |

Paradoks permukaan yang penting: minadbd tanpa auth tetapi dispatcher
sempit dan signature paket tetap gerbang; adbd dispatcher luas tetapi
auth wajib dan uid rendah. Tidak ada keadaan acuan di mana keduanya
memberi shell bebas tanpa kunci.

## 6. Tabel tertutup / terbuka sempit / belum diketahui

| Permukaan | Status | Catatan |
|---|---|---|
| Gadget adb cabang hijau | tertutup | config `none`, adbd stop, UDC lepas |
| Gadget adb cabang orange/debuggable | terbuka sempit | interface terikat, auth wajib |
| Auth kunci baru (prompt) | tertutup di recovery | tidak ada framework penjawab |
| Auth kunci dikenal | tertutup praktis di recovery | daftar kunci tidak terbaca (FBE/absen) |
| Pola `EVP_PKEY_cmp` CVE-2026-0073 | ada di binary, mati konteks | butuh gadget + kunci dikenal terbaca; hasil shell uid 2000 |
| Shell/exec/sync/dev/reverse | sesudah auth saja | uid 2000, domain shell/adbd |
| `root:` | tertutup non-debuggable | string penolakan persis |
| jdwp/track-* | tertutup | stub compiled-out |
| remount/backup/restore/verity | tertutup di ramdisk | binary absen |
| Loan/PayJoy via adbd | tidak terhubung | gerbang recovery, bukan adbd |
| avtab SELinux shell/adbd | belum diparse | label + enforcing terbukti; allow persis inferensi |
| State unit brick | belum diketahui | verifiedbootstate, build, isi userdata/adb_keys |

## 7. Rancangan uji donor (observasi saja, bukan PoC)

Hanya pada unit donor yang memang boleh diutak-atik, tanpa flash:

1. Donor locked hijau, masuk recovery menu: amati enumerasi USB host —
   harapan acuan: tidak ada interface ADB `18D1:D001` di menu diam.
2. Donor unlocked/orange (keadaan donor sendiri), recovery menu: amati
   interface ADB muncul, banner `recovery`, dan permintaan auth;
   tanpa kunci terdaftar sesi tidak online.
3. Donor yang sama sesudah kunci host terdaftar lewat Android normal:
   amati apakah sesi recovery menerima kunci itu atau tetap gagal karena
   `/data` FBE tidak terbaca — ini menguji gerbang §3.1/§3.4 syarat (3)
   secara observasi, tanpa payload khusus.
4. Catat `ro.boot.verifiedbootstate`/`ro.debuggable` hanya bila terbaca
   lewat jalur sah donor; jangan menyimpulkan state unit brick dari donor.

## 8. Pengecualian eksplisit (99%)

1. Kesamaan build/state unit brick dengan acuan V571 tidak diketahui:
   verifiedbootstate persis, `ro.debuggable`, isi userdata termasuk
   `adb_keys`, dan apakah adbd unit sama hash-nya.
2. Nilai `green` untuk locked adalah inferensi AVB baku; bahan tidak
   memuat cmdline LK unit. Cabang yang dibedah persis dari instruksi
   adalah perbandingan `"orange"` dan `ro.debuggable`.
3. Avtab SELinux biner tidak diparse sesi ini; pernyataan allow/deny
   shell/adbd terhadap block device adalah inferensi pola AOSP dari
   label file_contexts + enforcing brutal18, bukan bukti avtab.
4. Penamaan CVE-2026-0073 untuk build Android 12 ini adalah inferensi
   pola instruksi; buletin resmi (dibaca lewat sumber sekunder sesi ini)
   mencantumkan Android 14–16. Pola `EVP_PKEY_cmp != 0 → authorized`
   sendiri terbukti instruksi di binary acuan.
5. Perilaku runtime musb saat gadget terikat vs OTG host, dan urutan
   balapan `fs`→recovery-main di perangkat nyata, belum diuji perangkat;
   kesimpulan §2.1 adalah urutan init/trigger statis.
6. Pencarian CVE sesi ini terbatas; ketiadaan CVE adbd lain yang cocok
   SPL bukan bukti mutlak.
7. Laporan ini tidak menaikkan peluang unbrick, tidak membuka vonis
   tertutup brutal13/14/18/24/25/28, dan tidak menyusun langkah
   eksploitasi. Penentu berikutnya tetap observasi donor §7 atau state
   unit brick yang sah terbaca.
