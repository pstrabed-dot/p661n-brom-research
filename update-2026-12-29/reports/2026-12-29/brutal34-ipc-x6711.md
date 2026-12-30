# Brutal34 — Residual IPC avtab (shell/adbd → socket/binder/service) + retry X6711 V833

30 Des 2026. Offline statis + range-extract publik gratis. **Tidak PoC,
tidak eksekusi binary perangkat, tidak flash, tidak sentuh HP, tidak
kirim pesan, tidak login/beli.** Unit brick anonim (MT6833, U≈0,67%).
Basis: brutal32 (avtab block), brutal30 (adbd recovery), brutal33 §1/§2
(pola range-extract + kandidat X6711). Artefak: `brutal34-work/`.

## 0. Vonis ringkas

**(A) IPC residual TERTUTUP untuk shell uid2000; satu-satunya allow
nyata yang menyentuh layanan recovery hidup adalah milik domain
`adbd`, bukan `shell`, dan isinya hanya protokol 2-char recovery
socket (`r`/`f` → aksi menu), di belakang gerbang gadget+auth
brutal30 yang sudah mati untuk unit locked hijau.**

1. **Inventaris socket nyata di ramdisk recovery hanya 4**:
   `recovery` (stream 422 system:system), `adbd` (660 system:system,
   disabled), `snapuserd` (0660 system:system, disabled/oneshot),
   `property_service` (internal init). Tidak ada socket
   vold/servicemanager/hwservicemanager/logd/uncrypt/zygote/dumpstate
   yang hidup — binary-nya pun **absen** dari ramdisk (213 entri
   `system/bin`, cek nama-per-nama). Label file_contexts untuk socket
   itu ada, lawan bicaranya tidak.
2. **Shell → recovery socket: DITOLAK SELinux.** Shell tidak punya
   `recovery_socket:sock_file write` dan tidak punya
   `recovery:unix_stream_socket connectto` (ekspansi atribut penuh,
   termasuk warisan `appdomain`/`netdomain`/`domain`). DAC mode 422
   justru memberi write ke other — jadi penentunya murni SELinux,
   dan shell kalah. Yang boleh connectto recovery hanya `adbd` dan
   `fastbootd` (+recovery sendiri, init bind).
3. **Adbd → recovery socket: DIIZINKAN** (`adbd -> recovery_socket:
   sock_file {write}`, `adbd -> recovery:unix_stream_socket
   {connectto}`). Protokolnya terbaca dari binary recovery: baca
   1 byte, `r` (0x72) → aksi 15, `f` (0x66) → aksi 14, selain itu
   "Unrecognized char from socket". Fastbootd terbukti mengirim `r`
   ke `/dev/socket/recovery` (jalur reboot-ke-recovery). Jadi permukaan
   adbd-domain ini, kalaupun tercapai host terauth lewat forwarding
   adbd (brutal30 §3.3), hanya bisa memicu aksi menu recovery
   (kembali-ke-recovery / masuk-fastbootd — label aksi inferensi,
   §2.3), bukan tulis partisi, bukan wipe, bukan sideload. Dan
   fastbootd sendiri tetap menolak flash di locked (vonis lama).
4. **Binder: shell/adbd boleh membuka node** (`binder_device`/
   `hwbinder_device:chr_file` rw penuh, DAC 0666 ueventd) **dan**
   punya `binder {call transfer}` ke servicemanager/hwservicemanager
   + sejumlah HAL/service — **tetapi tidak ada servicemanager,
   hwservicemanager, vold, keystore, gatekeeperd di ramdisk**, jadi
   tidak ada context manager dan tidak ada handle yang bisa didapat.
   Ke domain yang benar-benar hidup (recovery/fastbootd) shell/adbd
   **tidak** punya `binder call` sama sekali: daftar WHO
   recovery/fastbootd:binder hanya hal_bootctl_server,
   hwservicemanager, servicemanager, tnev (+system_suspend_server
   untuk recovery) — semuanya transfer/call dari pihak yang absen.
5. **service_manager/hwservice_manager: find/list saja, nol add.**
   Shell: 340 entri `service_manager {find}` + 1 `list`
   (servicemanager), 9 `hwservice_manager` (8 find + 1 list).
   Adbd: 2 find service_manager, 4 find hwservice. Tanpa
   servicemanager/hwservicemanager hidup, find itu tidak punya lawan.
6. **vold/fastbootd/snapuserd/update_engine tidak terjangkau shell**:
   vold absen (shell→vold hanya `fd use` warisan appdomain + `key
   search` domain, nol binder call, nol connectto); fastbootd tanpa
   socket unix (FunctionFS uid1000), shell nol binder/connectto ke
   fastbootd; snapuserd socket 0660 + shell/adbd nol
   write/connectto (hanya recovery/fastbootd/update_engine) —
   shell memang boleh set `ctl_snapuserd_prop` (start snapuserd via
   property_service) tetapi tetap tidak bisa bicara ke socket-nya;
   update_engine_sideload binary ada tanpa service/socket, shell
   nol IPC ke update_engine.
7. **Property service adalah satu-satunya IPC shell yang hidup
   penuh** (`shell -> property_socket:sock_file {write}`,
   `shell -> init:unix_stream_socket {connectto}`), isinya daftar
   set-prop terbatas brutal32 §6 (ctl_dumpstate/bugreport/gsid/
   snapuserd, powerctl, dll) — tidak ada prop yang membuka
   gadget/auth/root/partisi di acuan. Adbd set-prop lebih sempit
   (adbd/powerctl/mdnsd/ffs/shell).

**(B) X6711 V833: kuota Drive PULIH SEBAGIAN — central directory +
2 berkas kecil berhasil ditarik; chip TERKONFIRMASI MT6833; paket
TIDAK memuat DA/auth sama sekali.**

8. Paket `X6711-H333EHI-U-GL-250219V833` (Drive publik gsmmafia,
   7.154.903.265 B, ZIP64 46 entri): head/tail/central-directory
   berhasil via range-request sesudah halaman virus-scan Drive
   memberi uuid confirm (tanpa login). Kuota kemudian intermiten
   lagi ("Quota exceeded" 2040 B berulang).
9. **Chip = MT6833, fakta isi paket**, bukan nama APDB: entri
   `MT6833_Android_scatter.txt`, `efuse_MT6833.xml` (isi terambil,
   CRC cocok: `<chip-name>MT6833</chip-name>`),
   `MDDB_InfoCustomAppSrcP_MT6833_S00_...`. Keraguan brutal33
   (APDB MT6853 / varian MT6893) **gugur untuk paket ini**.
10. **DA tidak ada di paket**: 46 entri lengkap terdaftar, nol
    `download_agent/`, nol `MTK_AllInOne_DA*`, nol `*.auth`.
    `efuse_MT6833.xml` menyebut DA eksternal
    `MTK_AllInOne_DA_V3.bin` + `auth_sv5_MT6833_V3.auth` — keduanya
    tidak disertakan. Jadi paket ini **tidak** memberi DA MT6833
    pasca-2025; nilainya tinggal preloader (uji K2) + scatter.
11. Modulus sbc-pub-key di efuse xml = **K1**
    (sha256 `0d14f0d6…`, sama K1 brutal22) — konsisten, bukan
    temuan baru. Enable_DAA/SBC true, Enable_SLA false di template
    efuse (template pabrik, bukan state unit mana pun).
12. Preloader+scatter isi: lihat §3.3 status akhir sesi (kuota
    intermiten; retry tercatat). K2 belum terputus dari sesi ini
    kecuali dinyatakan lain di §3.3.

Keyakinan: **tinggi** untuk (A) isi avtab+inventaris ramdisk acuan
dan (B) daftar entri/chip/ketiadaan DA (central directory + CRC
berkas terambil). Peluang unbrick **tidak berubah** (U≈0,67%):
(A) menutup residual IPC yang ditinggalkan panel32/33, (B)
mengkonfirmasi kandidat MT6833 tetapi tanpa DA di dalamnya.

## 1. Bahan dan metode

### 1.1 (A) Bahan acuan — sama persis brutal32/30, dihitung ulang

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `vendor_boot_141_inys.img` (V571) | 67.108.864 | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| vendor ramdisk fragment 0 (LZ4 legacy, offset 4096) | 24.367.067 | `8e572b097d6d38d12dca8c6df7e821236c05f529b0a8a93da7cbfd14bfa55a44` |
| ramdisk cpio | 61.816.576 | `8eb0765e483c44bc3854ecfc5bc39577b45cdf316ac486b76859e2d99eadb55c` |
| `sepolicy` | 1.254.768 | `da6fee85fa749c0243442034a74b30e1368f4cf42e1fa7fcb695b162136d95f9` |
| `system/bin/recovery` | 1.859.120 | `000e58443768d3e1a518776f71d3822ea26b541ea7886b682164f8195411b615` |
| `system/bin/fastbootd` | 1.240.096 | `e153527f4193b83793bb25f7afe8415ec835b294c6cd8a576ab3104111245fd4` |
| `system/bin/snapuserd` | 848.360 | `02372181903837571599e19d8d8b7ad24727c2c54f2a3d2d02971d65578fa073` |

Hash vendor_boot/cpio/sepolicy/recovery sama dengan brutal28/30/32.
Ekstrak ulang sesi ini: fragment LZ4-legacy di offset 4096
didekompresi blok-per-blok (8 MiB), cpio newc 688 entri
(`brutal34-work/ramdisk_filelist.txt`).

Parse avtab: program C sendiri (`brutal34-work/dump_policy.c`,
libsepol sistem static) `policydb_read` rc=0, sisa buffer 0,
nel=55.521 — sama brutal32. Dump lengkap types/attrmap/classes/
perms/avtab di `brutal34-work/policy_dump.txt` (74.171 baris),
query ekspansi atribut source+target di
`brutal34-work/ipc_query.txt`. Semantik ekspansi sama brutal32 §1:
allow berlaku bila src avtab ∈ atribut(domain) dan tgt avtab ∈
atribut(tipe target). Shell value 3359 (atribut: appdomain,
coredomain, domain, hal_display_iris(_client),
hal_feature_irisfeature(_client), mlstrustedsubject, netdomain);
adbd value 628 (coredomain, domain, mlstrustedsubject, netdomain).
Warisan appdomain/netdomain untuk shell **dihitung** — query tanpa
itu akan meremehkan permukaan shell.

### 1.2 (B) Bahan X6711

Sumber primer: halaman gsmmafia (dibuka Moli, 30 Des 2026),
`X6711-H333EHI-U-GL-250219V833` → tautan Drive publik gratis.
https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/
Range-request pola brutal33 §1: halaman `uc?export=download`
memberi form virus-scan (confirm+uuid); unduhan
`drive.usercontent.google.com/download?...&confirm=t&uuid=...`
dengan header Range. Tanpa login, tanpa akun, potongan total
<1,1 MB dari paket 7,15 GB; paket utuh tidak diunduh. Uuid tidak
dicatat (efemeral). Pencarian nama persis V833: hanya gsmmafia,
nol mirror publik lain sesi ini.

## 2. (A) Residual IPC — hasil query

### 2.1 Inventaris socket + layanan hidup di ramdisk recovery

Service terdefinisi di rc yang benar-benar diparse recovery
(`system/etc/init/hw/init.rc` + import
`/init.recovery.${ro.hardware}.rc` + direktori `/system/etc/init`
berisi `mtk-plpath-utils.rc` dan `snapuserd.rc`; brutal18 §init):

| Service | Socket (init rc) | Mode/owner | Domain | Keadaan |
|---|---|---|---|---|
| ueventd | — | — | ueventd | critical, hidup |
| charger | — | — | charger | critical |
| recovery | `recovery` stream | **422** system:system | recovery | hidup, menu |
| adbd | `adbd` stream | 660 system:system | adbd | disabled; start via fs/usb trigger (brutal30) |
| fastbootd | — (FunctionFS `/dev/usb-ffs/fastboot` 0770 uid1000) | — | fastbootd | disabled; start via `sys.usb.config=fastboot` |
| snapuserd | `snapuserd` stream | 0660 system:system | snapuserd | disabled oneshot, user root |
| mtk.plpath.utils.link | — | — | (exec update_engine di post-fs) | disabled oneshot |
| init property_service | `property_service` (internal init, `/dev/socket/property_service`) | — | init | hidup |

Binary absen dari ramdisk (cek `system/bin/<nama>` persis):
**vold, servicemanager, hwservicemanager, vndservicemanager,
keystore, gatekeeperd, logd, installd, uncrypt, dumpstate, statsd,
gsid** — semuanya absen. Yang ada: adbd, minadbd, recovery,
fastbootd, snapuserd, update_engine_sideload (tanpa service/socket,
di-exec recovery saat sideload), mtk_plpath_utils, charger, toybox
dkk (213 entri `system/bin`).

Label `/dev/socket/*` di file_contexts jauh lebih banyak
(plat: adbd, lmkd, logd, logdr/logdw, mdns(d), mtpd, rild, racoon,
zygote, fwmarkd, statsdw, uncrypt, recovery, dnsproxyd, dumpstate,
snapuserd, heapprofd, traced_*, property_service, tombstoned_*,
pdx/*; vendor: dfo, mnld, netd, rild*, agpsd*, sysctl, meta-atci,
dll) — itu label policy tergabung untuk Android normal, **bukan**
bukti socket hidup di recovery. Socket abstrak: tidak ditemukan
string nama abstrak layanan di recovery/fastbootd/snapuserd/
update_engine_sideload (grep strings; adbd hanya punya kata
`localabstract` sebagai nama service forwarding-nya sendiri).

### 2.2 Shell/adbd → socket (sock_file write + unix connectto)

Ekspansi atribut penuh, spec=allowed saja:

**Shell `sock_file {write}`** (18 entri): logdr, statsdw,
tombstoned_java_trace, logdw, dnsproxyd, fwmarkd, mdnsd,
dumpstate_socket, logd_socket, pdx_*_endpoint (4), **property_socket**,
shell_test_data_file, traced_consumer, traced_producer.
**Tidak ada**: recovery_socket, adbd_socket, snapuserd_socket,
uncrypt_socket, zygote_socket.

**Shell `unix_stream_socket {connectto}`** (15): adbd (warisan
appdomain), logd, tombstoned, mdnsd, netd, crash_dump, dumpstate,
**init**, pdx_* (4), shell, traced.
**Tidak ada**: recovery, fastbootd, vold, snapuserd, update_engine,
ueventd, charger.

**Adbd `sock_file {write}`** (8): app_data_file, **property_socket**,
**recovery_socket**, traced_consumer, logdw, dnsproxyd, fwmarkd,
mdnsd. **Adbd `connectto`** (7): adbd, appdomain, **init**,
**recovery**, traced, mdnsd, netd.

Reverse query (siapa boleh ke target hidup):

| Target | Yang boleh (selain init/self) |
|---|---|
| `recovery:unix_stream_socket connectto` | **adbd, fastbootd** |
| `recovery_socket:sock_file write` | **adbd, fastbootd** |
| `adbd_socket:sock_file write` | system_server saja (absen) |
| `snapuserd_socket:sock_file write` + `snapuserd connectto` | fastbootd, recovery, update_engine |
| `vold:unix_stream_socket connectto` | tidak ada (selain self/init bind) |

DAC melengkapi: recovery socket 422 = owner/group/other write-only
tanpa read — uid2000 lolos DAC untuk connect, SELinux yang
membedakan shell (tolak) vs adbd (izinkan). Adbd/snapuserd socket
660/0660 system:system — uid2000 kalah DAC **dan** SELinux.
Property socket: shell+adbd write diizinkan SELinux (jalur setprop
resmi), DAC diatur init.

Catatan shell→adbd connectto (warisan appdomain): itu allow ke
domain adbd untuk socketpair/fd warisan pola Android normal;
adbd di recovery tidak mendengarkan unix socket untuk shell
(socket file-nya adbd_socket 660, shell nol write) dan transport
host-nya FunctionFS. Tidak ada lawan bicara yang bisa dihubungi
shell lewat allow itu di ramdisk acuan (inferensi dari inventaris
§2.1; allow-nya sendiri fakta avtab).

### 2.3 Protokol recovery socket (binary recovery, statis)

Fungsi listener di recovery `0xccdb4`–`0xcd02c` (VA=offset file):
`android_get_control_socket` (string nama di `0x30d50` wilayah
rodata), `listen(...,4)`, loop accept → `read(fd, buf, 1)` di
`0xcce6c`–`0xcce74`, byte di `sp+0xc`:

- `cmp w26, #0x72` (`r`) di `0xccea4` → `mov w8, #0xf` (`0xccf64`)
- `cmp w26, #0x66` (`f`) di `0xcceac` → `mov w8, #0xe` (`0xcceb4`)
- selain itu → log "Unrecognized char from socket " (`0x348fa`,
  xref `0xcd000`) + char-nya, loop lagi.
- Nilai aksi disimpan atomik `stlr w8, [x19]` (`0xccf68`), lalu
  virtual call `vtable+0x88` pada objek `x20` (`0xccf6c`–`0xccf78`)
  — bangunkan UI/main loop dengan aksi itu.

Pengirim terbukti: fastbootd `0x96244` `mov w9, #0x72` (`r`),
socket+connect ke `/dev/socket/recovery` (string `0x12e9c`, xref
`0x962ac`), `write(fd, "r", 1)` — jalur "reboot to recovery" dari
fastbootd. Pengirim `f` tidak ditemukan string/xref-nya di
fastbootd/adbd sesi ini; label aksi 14=masuk-fastbootd /
15=kembali-recovery adalah **inferensi** dari pasangan char +
urutan enum aksi menu AOSP, bukan string di binary. Yang fakta:
protokolnya tepat 2 char bermakna, tidak ada payload, tidak ada
perintah wipe/flash/sideload di listener ini.

Dampak: allow adbd→recovery (§2.2) + forwarding adbd
`localfilesystem:`/`dev:` (brutal30 §3.3, jalan sebagai domain
adbd uid2000) berarti host yang **sudah** lolos gadget+auth bisa
mengirim `r`/`f` ke recovery — setara memilih menu
reboot-recovery/enter-fastbootd. Untuk unit locked hijau rantai
itu mati di gerbang gadget (brutal30 §2.1) sebelum auth, dan
fastbootd yang dimasuki tetap menolak flash locked. Ini bukan
jalur unbrick dan bukan bypass menu loan/anticrack yang berarti:
aksi yang bisa dipicu adalah aksi menu biasa, dan mencapainya
butuh sesi adbd terauth yang tidak ada di cabang hijau.
Shell lokal uid2000 sendiri tetap tidak bisa mengirim char itu
(§2.2) — diskriminasi shell-vs-adbd ini fakta avtab baru sesi ini.

### 2.4 Binder + service_manager + hwservice_manager

Node: `/dev/binder` binder_device, `/dev/hwbinder`
hwbinder_device, `/dev/vndbinder` vndbinder_device
(plat_file_contexts), DAC 0666 root:root (ueventd.rc ramdisk).
Shell: `binder_device:chr_file` + `hwbinder_device:chr_file`
{ioctl read write getattr lock append map open watch watch_reads};
adbd sama. (vndbinder_device: hanya getattr via dev_type untuk
keduanya — tidak ada rw chr_file ke vndbinder.)

`binder {call}` target (ekspansi source, raw target):
- Shell (23): appdomain, binderservicedomain, ephemeral_app,
  servicemanager (2 entri), hal_display_iris_server,
  hal_feature_irisfeature_server, credstore, dumpstate, gpuservice,
  hal_atrace_server, hal_power_server, hal_tranfac_server,
  hwservicemanager, keystore, lpdumpd, mtk_hal_camera,
  mtk_safe_halserverdomain_type, statsd, storaged, tnev,
  tran_charge_binder, tran_tp_binder.
- Adbd (6): gpuservice, hal_graphics_allocator_server,
  hwservicemanager, servicemanager, surfaceflinger, tnev.
- **Tidak ada** recovery, fastbootd, vold, snapuserd, update_engine,
  ueventd, charger, init di daftar call keduanya. Reverse:
  WHO→recovery:binder = hal_bootctl_server, hwservicemanager,
  servicemanager, system_suspend_server, tnev (call/transfer);
  WHO→fastbootd:binder = hal_bootctl_server, hwservicemanager,
  servicemanager, tnev; WHO→vold:binder = apexd, dumpstate, gsid,
  hal_health_storage_server, hal_keymaster_server, healthd,
  hwservicemanager, keystore, servicemanager, system_server,
  system_suspend_server, update_verifier, vdc. Shell/adbd tidak
  muncul di satu pun.

`service_manager`: shell 340×`{find}` + `servicemanager {list}`,
**nol add**; adbd 2×find (termasuk hidl_manager pola), nol add/list
selain itu. `hwservice_manager`: shell 8 find (hal_atrace,
hal_display_iris, hal_power, hal_renderscript, hal_tnev,
hidl_manager, mtk_safe_*) + `hwservicemanager {list}`; adbd 4 find
(hal_graphics_allocator, hal_graphics_mapper, hal_tnev,
hidl_manager). Semua find/list ini mengandaikan
servicemanager/hwservicemanager hidup sebagai context manager
binder/hwbinder — keduanya absen dari ramdisk (§2.1), jadi di
recovery tidak ada yang menjawab, dan tidak ada handle HAL yang
bisa diperoleh shell/adbd dari jalur resmi. Binder call langsung
ke recovery/fastbootd pun ditolak avtab kalaupun handle bocor dari
jalur lain (tidak ditemukan jalur bocor handle di bahan ini;
pernyataan "kalaupun" adalah semantik avtab, bukan observasi).

### 2.5 Per layanan target

| Layanan | Hidup di recovery? | Shell uid2000 bisa capai? | Adbd bisa capai? |
|---|---|---|---|
| recovery (socket) | ya, menu | **Tidak**: nol write/connectto (DAC 422 lolos, SELinux tolak) | **Ya**: write+connectto, protokol `r`/`f` saja (§2.3), di belakang gadget+auth |
| fastbootd | disabled, FunctionFS | Tidak: nol socket unix, nol binder call, nol connectto | Tidak via IPC (host fastboot adalah jalur USB-nya sendiri, gerbang locked lama) |
| vold | **absen** (binary+socket tidak ada) | Tidak: nol binder call/connectto; hanya fd-use/key-search warisan | Tidak |
| snapuserd | binary+rc ada, disabled | Start via `ctl_snapuserd_prop` set diizinkan; **bicara tidak**: nol write/connectto, DAC 0660 kalah | Tidak: nol write/connectto |
| update_engine(_sideload) | binary ada, tanpa service/socket | Tidak: nol IPC | Tidak |
| init property_service | ya | Ya, set-prop terbatas (25 tipe prop; §0.7) | Ya, 6 tipe prop |
| servicemanager/hwservicemanager | **absen** | find/list di avtab, nol lawan, nol add | find saja, nol lawan |
| ueventd/charger | ya | Hanya process getattr (domain:dir/file/process pola /proc) | sama |

Shell `property_service {set}` lengkap (25): arm64_memtag,
ctl_bugreport, ctl_dumpstate, ctl_gsid, ctl_snapuserd, debug,
dumpstate, dynamic_system, exported_dumpstate, heapprofd_enabled,
log_tag, lpdumpd, mock_ota, perf_drop_caches, powerctl,
rollback_test, shell, sqlite_log, system, system_trancmd,
system_tranfac, traced_enabled, traced_perf_enabled,
userspace_reboot_test, wifi_log (semua `_prop`). Adbd (6):
adbd_config, adbd, ctl_mdnsd, ffs_control, powerctl, shell.
Tidak ada `sys.usb.config`, `service.adb.root` (shell_prop —
perhatikan: shell_prop di daftar shell; `service.adb.root`
berlabel shell_prop di plat_property_contexts baris 49, tetapi
restart-root tetap ditolak adbd non-debuggable brutal30 §3.3, dan
shell sendiri butuh sesi adbd terauth dulu untuk ada), atau prop
partisi/verifiedboot di daftar itu. `powerctl` = reboot/poweroff
biasa. `ctl_gsid`/`ctl_dumpstate`/`ctl_bugreport`: service
gsid/dumpstate absen dari ramdisk, start-nya tidak punya binary
tujuan di acuan.

## 3. (B) Retry X6711 V833 — hasil range-extract

### 3.1 Paket dan daftar entri (fakta central directory)

- Ukuran paket **7.154.903.265 B** (Content-Range
  `bytes 0-511/7154903265`, cocok angka brutal33), ZIP64,
  **46 entri**, central directory 6.084 B di offset 7.154.896.990,
  EOCD di 7.154.903.150. Daftar lengkap:
  `brutal34-work/x6711_entries.json`.
- Entri kunci (nama, ukuran asli, CRC32, offset local header):

| Entri | Ukuran | CRC32 | LH offset |
|---|---:|---|---:|
| `APDB_MT6853_S01__W2409` | 234.299 | `b856776d` | 105 |
| `efuse_MT6833.xml` | 2.459 | `1f83156a` | 20.889.442 |
| `Checksum.ini` | 487 | `50cc9b47` | 20.738.491 |
| `MT6833_Android_scatter.txt` | 56.002 | `21d36c53` | 76.060.561 |
| `MT6833_Android_scatter.xml` | 92.986 | — | 76.063.030 |
| `preloader_x6711u_h333.bin` (=`preloader_raw.img`, CRC sama) | 426.036 | `1b0cd878` | 77.080.392 |
| `preloader.img`/`preloader_emmc.img`/`preloader_ufs.img` (CRC sama) | 430.132 | `4994b846` | 76.068.567 |
| `lk.img` | 1.372.336 | `b4332cbc` | 23.631.874 |
| `mcupm.img` | 404.656 | `dc3acfc1` | 25.308.383 |
| `vendor_boot.img` | 67.108.864 | `6bd0c38b` | 7.131.121.243 |
| `super.img` | 8.322.217.676 | `a0381cef` | 78.101.649 |

- **Tidak ada entri DA/auth**: tidak ada `download_agent/`, tidak
  ada `MTK_AllInOne_DA*`, tidak ada `*.auth`, tidak ada
  `flash.xml` di 46 entri. Ini fakta daftar entri, bukan kegagalan
  unduh. Paket scatter Transsion ini mengandaikan DA+auth eksternal
  dari tool flash.
- Nama APDB MT6853 tetap ada sebagai entri pertama, tetapi chip
  paket diputus oleh scatter/efuse/MDDB MT6833 (di bawah), persis
  peringatan brutal33 bahwa nama APDB bukan bukti SoC.

### 3.2 Berkas terambil + isi (CRC terverifikasi)

| Berkas | Ukuran | sha256 | CRC |
|---|---:|---|---|
| `x6711_Checksum.ini` | 487 | `28e2e8e0d2e3b18ad4fa749b7a05f4f3e076aa92892a6879a2c866a02134004c` | `50cc9b47` cocok |
| `x6711_efuse_MT6833.xml` | 2.459 | `e32651997488b79e41985729a1e80d73d4c6f3d8ef6f189b92b301ee787e1b1e` | `1f83156a` cocok |

`efuse_MT6833.xml` isi penentu: `<chip-name>MT6833</chip-name>`,
`<storage-type>EMMC</storage-type>`,
`<download-agent>MTK_AllInOne_DA_V3.bin</download-agent>`,
`<scatter>MT6833_Android_scatter.txt</scatter>`,
`<authentication>auth_sv5_MT6833_V3.auth</authentication>`,
rom preloader `preloader_x6711u_h333.bin`, connection BromUSB,
secure-ctrl Enable_DAA=true, Enable_SBC=true, Enable_SLA=false,
sbc-pub-key PSS e=010001 modulus 256 B sha256
`0d14f0d60adae669340b6d297295097d53aa89f9efe061f4dd370f3ed43ac1f9`
= **K1** brutal22 (head `bf41bf60…`, tail `…e45fb`).
`Checksum.ini`: TOOL=v5.2128.02, Change_ID=1739940467,
preloader checksum `0xA8CB`, daftar partisi A/B (lk, boot,
vendor_boot, mcupm, tee, super, tranfs, userdata, dll) — konsisten
paket A/B MT6833, tidak ada baris DA.

### 3.3 Scatter + preloader: status kuota

Range yang berhasil sesi ini: head 512 B, tail 1 MiB, central
directory 6.084 B (sesudah 4× quota), Checksum.ini (3× quota),
efuse xml (11× quota). Sesudah itu quota mengeras: 65 percobaan
berikut untuk scatter menerima halaman "Quota exceeded" 2040 B
berturut-turut sebelum sesi ditutup (log
`brutal34-work/x6711_extract2.log`, retry 0–64).
Status akhir sesi dicatat apa adanya di log itu; bila
`x6711_MT6833_Android_scatter.txt` / `x6711_preloader_x6711u_h333.bin`
ada di `brutal34-work/` dengan CRC cocok tabel §3.1, isinya
menyusul di addendum — **tanpa berkas itu, K2 di preloader X6711
belum teruji sesi ini** dan tidak diklaim. Yang sudah terputus
tanpa keduanya: chip MT6833 (§3.1–3.2) dan ketiadaan DA di paket.
Retry berikutnya tinggal 2 range kecil (scatter csize 2.338 B di
LH 76.060.561; preloader csize 252.757 B di LH 77.080.392) sesudah
kuota Drive pulih; pola uuid-confirm di §1.2.

Catatan nilai: preloader X6711 build 19 Feb 2025 adalah bahan
MT6833 Transsion pasca-acuan P661N (V571, 6 Jan 2025) pertama yang
terkonfirmasi chip-nya. Scan K1/K2 byte-exact di preloader itu
memutus apakah signer DA MT6833 (K2, sha256 `89681617…` brutal22)
masih sama di Feb 2025. DA-nya sendiri tetap tidak ada di paket
ini; DA MT6833 pasca-2025 masih nol di tangan (konsisten
brutal33 §2, sekarang dengan alasan struktural: paket scatter
publik Transsion memang tidak menyertakan DA/auth).

## 4. Dampak ledger

1. Residual IPC panel32/33 **tutup**: shell uid2000 tidak bisa
   mencapai recovery/vold/fastbootd/snapuserd/update_engine lewat
   socket, binder, service_manager, atau hwservice_manager di
   policy+ramdisk acuan. Satu-satunya allow IPC ke layanan hidup
   yang tidak trivial adalah adbd→recovery-socket `r`/`f`, di
   belakang gerbang gadget+auth brutal30 dan isinya aksi menu.
2. Diskriminasi shell-vs-adbd di recovery socket adalah fakta
   avtab baru: DAC 422 membuka, SELinux membedakan. Jangan lagi
   tulis "shell bisa connect recovery socket karena 422".
3. X6711 V833 naik status: dari "kandidat chip belum terkonfirmasi"
   (brutal33) menjadi **paket MT6833 terkonfirmasi, tanpa DA**.
   Hunt DA MT6833 pasca-2025 tidak akan selesai dari paket scatter
   model ini; sisa nilai X6711 = preloader uji K2 (§3.3).
4. Angka U tidak digeser laporan ini (tetap ≈0,67%): tidak ada
   jalur baru, dua residual tertutup/terkonfirmasi negatif.

## 5. Pengecualian eksplisit (99%)

1. Kesamaan build/state unit brick dengan acuan V571 tidak
   diketahui (sama brutal30/32). Vonis (A) berlaku untuk
   policy+ramdisk acuan; label runtime diasumsikan file_contexts
   acuan.
2. Enforcing diasumsikan brutal18; avtab tidak membuktikan mode
   runtime. Permissive_map kosong (brutal32).
3. Label aksi recovery-socket 14/15 (f/r) adalah inferensi;
   fakta binary-nya: 2 char, nilai 14/15, fastbootd mengirim `r`.
   Pengirim `f` tidak teridentifikasi di binary yang digrep sesi
   ini (adbd/fastbootd/recovery strings+xref terbatas).
4. "Tidak ada lawan bicara" untuk find/binder-call shell adalah
   inventaris ramdisk acuan (binary/service absen), bukan bukti
   runtime bahwa proses tidak bisa muncul dari partisi lain;
   first-stage mount dilewati di recovery (brutal18) dan tidak ada
   service definisi untuk mereka di rc recovery.
5. Shell→adbd connectto warisan appdomain: tidak ditemukan
   listener unix adbd untuk shell di acuan; kesimpulan "tidak ada
   lawan" adalah inferensi inventaris, allow-nya fakta.
6. X6711: isi scatter/preloader belum terverifikasi bila §3.3
   menyatakan quota; daftar entri+efuse+Checksum adalah fakta
   CRC/central-directory. Keaslian paket gsmmafia tidak
   diverifikasi ke Transsion; chip/DA-absence berlaku untuk paket
   ini apa adanya.
7. Kuota Drive intermiten adalah observasi sesi ini (±06:50–07:10
   WIB); "belum terambil" bukan "tidak ada". Mirror nama persis
   V833 nol sesi ini (pencarian web terindeks saja).
