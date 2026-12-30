# Brutal18 — Init / fs_mgr / sepolicy recovery P661N (offline)

29 Des 2026. Offline murni: tidak eksekusi binary, tidak flash,
tidak sentuh HP, tidak kirim pesan. Unit brick anonim.
Titik berangkat: brutal16 §4.5 (sudut init/fs_mgr/sepolicy belum
disentuh) + brutal13-recovery-dalam. Bahan acuan sama persis:
`vendor_boot_141_inys.img` 67.108.864 B sha256
`ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188`,
ramdisk LZ4 di file `0x1000` 24.367.067 B sha256
`8e572b097d6d38d12dca8c6df7e821236c05f529b0a8a93da7cbfd14bfa55a44`,
cpio 61.816.576 B / 689 entri sha256
`8eb0765e483c44bc3854ecfc5bc39577b45cdf316ac486b76859e2d99eadb55c`
— ketiganya dihitung ulang sesi ini, cocok brutal13.
LK pembanding: `lk_b_135_88ez.img` 2.097.152 B sha256
`a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a`
(cocok brutal13-lk-closure). Offset init/fs_mgr = offset file =
VA PIE. Offset LK = offset file.

## 0. Vonis ringkas

1. **Tidak ada permukaan host baru.** Init, fs_mgr, sepolicy,
   property service semuanya makan input ramdisk bertanda tangan,
   cmdline/bootconfig dari LK, DT, dan state partisi — tidak ada
   satu pun yang makan byte host USB/SD sebelum gerbang recovery
   yang sudah dipetakan brutal10/13.
2. **Temuan baru terpenting — dua rc tes pabrik hidup di ramdisk
   dan LK bisa memilihnya.** `init.memtester.rc` /
   `init.flashtest.rc` menjalankan `start adbd` + service tes +
   `mount_all` tranfs, dan LK menulis
   `androidboot.init_rc=/system/etc/init.memtester.rc` (boot mode
   90) atau `...init.flashtest.rc` **plus
   `androidboot.selinux=permissive`** (boot mode 91). Pemicunya
   bukan host/tombol: flag string di struct `dram_info` partisi
   (`recrety`→90, `recemmc`→91) yang ditulis alur tes LK sendiri.
   Tanpa tulis partisi, jalur ini mati oleh gerbang yang sama
   dengan semua jalur storage. Ini peta, bukan celah.
3. **`ro.vendor.tran_disable_selinux=851` mati di ramdisk.**
   String itu hanya ada di `prop.default` baris 75; grep seluruh
   689 entri ramdisk: nol konsumen binary. Nilainya pola nomor
   urut daftar prop vendor (848–855 berurutan), bukan sakelar.
   SELinux recovery acuan **enforcing dipaksa init** sesudah
   load policy (bukti §4), kecuali cmdline LK mode 91 di atas.
4. **First-stage mount dilewati total di recovery** (bukti
   instruksi §2): logical partition/AVB/dm-verity first-stage
   tidak jalan; yang mount di recovery adalah `EnsurePathMounted`
   per kebutuhan (brutal13) atas `recovery.fstab` yang sama
   persis dengan `first_stage_ramdisk/fstab.mt6833` (hash identik).
5. Peluang unbrick gratis **tidak berubah**. Brutal18 menutup
   sudut brutal16 §4.5 sebagai peta; satu-satunya kejutan
   (rc tes + permissive mode 91) ber-taint partisi.

## 1. Bahan dan hash

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `system/bin/init` | 2.000.336 | `d288951b3230a1140b13a4c19ce1d6db934104d610fc112b552ad8a67c194793` |
| `system/lib64/libfs_mgr.so` | 526.296 | `104aa6d7a5f7942612926ce57eff90225d23b505a2c97529e452ac6c73f29b7e` |
| `system/lib64/libselinux.so` | 101.024 | `01ceb2f9aa43182004815fb0254a2779c3a7b9be56199488c1402979cff4b3f4` |
| `sepolicy` | 1.254.768 | `da6fee85fa749c0243442034a74b30e1368f4cf42e1fa7fcb695b162136d95f9` |
| `prop.default` | 31.013 | `da9fa08f1bd3ff505ef2035c1dbe1820906c152bb6a50d112313b10a1fe9d7b1` |
| `system/etc/init/hw/init.rc` | 6.003 | `fed76f351520c2ab9183c0f993f374482fd031ab2e8eb038b953defc412e8b56` |
| `init.recovery.mt6833.rc` | 1.266 | `3e4b6080151657b9cf5911391e2195348e7ab122f8ca244077ed3627048b4318` |
| `system/etc/init.memtester.rc` | 7.094 | `bb4a9a6a08dc96bb1424f7e71050671fde0706eefb87166e77ca856ef4c9877d` |
| `system/etc/init.flashtest.rc` | 6.967 | `21255b5fa194390d47bf0682b8d5fcd32777f8004b90189ef4c22bdc29fb18de` |
| `system/etc/recovery.fstab` = `first_stage_ramdisk/fstab.mt6833` | 6.274 | `5fe44705472b27ac4ed60e104e63713cc101bb2478671285b5b8d4db01e3c337` |
| `first_stage_ramdisk/fstab.emmc` | — | `13717728b08a19739c20b3707cbc42c15a068bd33755b9066403d61c80707aa8` |
| `system/etc/memtester.fstab` | — | `4a3aec80e5a17d3569d1a28f30d38f1a5c596f7318d8d6295b24dadcc4d91acd` |
| `system/bin/memtester` | 165.504 | `057efbfa4c0d3be3bd81bb54120244b80b2ad68ee5c8bc2ce07cade99d532d19` |
| `system/bin/flashtest` | 169.064 | `8ced52b61e79bd31c3303ba169cbd9df1c2b3d37a9f0863587f3a2d5197719ca` |
| `system/etc/ueventd.rc` | 86 baris | `ec78e3003c04b10b1f5590ecf2ca5e0670cb4a1d1f07613b80ec20be5dbe97e5` |

MiniDebugInfo (`.gnu_debugdata`, diekstrak statis): init 2.394
simbol (section di file `0x1dd9eb`, `0xa4a0` B), libfs_mgr 206,
libselinux 145. Init AArch64 PIE entry `0xab000`, `.text 0xab000`,
`.rodata 0x10260`. Xref string dikutip hanya dari pola
ADRP+ADD terverifikasi; xref LK dari pola Thumb `ldr [pc,#imm]`
+ `add reg,pc` (literal PIC), target = alamat instruksi+4+nilai
literal+2..6 tergantung lebar instruksi — divalidasi pada string
yang log-nya cocok konteks.

## 2. Init: urutan boot recovery

`main` di `0xab054`: bandingkan `argv[0]` dengan `ueventd`
(string `0x11d4a`, cek `0xab094–0xab0a0`) → `ueventd_main`
`0x1360b0` dipanggil `0xab104`. Selain itu `argv[1]`:
`subcontext` `0x15548` → SubcontextMain; `selinux_setup`
`0x13b0e` → `SetupSelinux` `0x12d624` dipanggil `0xab174`;
`second_stage` `0x12cf7` → `SecondStageMain` `0xfafdc`
dipanggil `0xab184`; selain itu `FirstStageMain` `0xeae08`
dipanggil `0xab0f4`. Jadi satu binary = init tahap 1, tahap 2,
ueventd (symlink `system/bin/ueventd -> init`), subcontext,
selinux_setup.

`IsRecoveryMode` `0xc2c48`: `access("/system/bin/recovery",0)`
(string `0x13536` di `0xc2c50`, mode 0 di `0xc2c58`), benar bila
hasil 0 (`cset eq` `0xc2c64`). Di ramdisk acuan file itu ada →
mode recovery selalu benar untuk image ini; penentunya isi
ramdisk bertanda tangan, bukan cmdline.

`DoFirstStageMount(bool)` `0xf12fc`: panggil `IsRecoveryMode`
`0xf1320`; bila recovery, log `First stage mount skipped
(recovery mode)` (string `0x15fe7`, xref `0xf142c`) dan kembali
sukses tanpa mount (`mov w8,#1` `0xf1338`). Jalur non-recovery
baru masuk `FirstStageMount::Create` `0xed67c` /
`DoCreateDevices` `0xedc28` / `DoFirstStageMount` `0xee8b4`.
Artinya di recovery: tidak ada mount logical system/vendor/
product, tidak ada dm-verity/AVB first-stage, tidak ada DSU.
Snapshot merge yang menggantung tetap urusan recovery binary
(brutal13 §7.3), bukan init.

Modul kernel recovery: `lib/modules/modules.load.recovery`
189 baris (vs `modules.load` 166) — daftar dari ramdisk, dimuat
init tahap awal; string `modules.load.recovery` `0x1578e` dan
`/modules.load.recovery` `0x1ad81` di init. Isi `.ko` tidak
diaudit di sini (brutal16 O5, belum berubah).

## 3. Pemilihan rc: `ro.boot.init_rc` dan rc tes pabrik

`SecondStageMain` memilih file rc utama dari properti
`ro.boot.init_rc` (string `0x203ae`, xref `0xfc0b0`): nilai
dibaca lewat property lookup di `0xfc0d8–0xfc0e4`; bila kosong,
default `/system/etc/init/hw/init.rc` (string `0x104c8`, xref
`0xfc134`, disalin `0xfc120–0xfc154`); hasilnya di-parse
(`bl 0xe824c` di `0xfc160`), lalu direktori `/system/etc/init`
(string `0x13f95`, xref `0xfc174`) ikut di-parse `0xfc19c`.
`ro.boot.*` berasal dari `androidboot.*` cmdline/bootconfig LK
(string `androidboot.` `0x14924`, `ro.boot.` `0x1f462` di init)
dan bersifat read-only sesudah property service jalan — host
tidak bisa mengubahnya dari recovery.

Di `/system/etc/init` hanya ada `mtk-plpath-utils.rc` (1.350 B,
symlink preloader_raw + service `mtk.plpath.utils.link` disabled)
dan `snapuserd.rc` (178 B, service disabled, socket
`snapuserd` 0660). Keduanya tidak membuka permukaan host.

Yang tidak ada di ledger sebelum ini: dua rc alternatif utuh di
`system/etc/`:

- `init.memtester.rc`: `on fs` → `trigger memtester` →
  `mount_all /system/etc/memtester.fstab` (hanya tranfs ext4,
  dua baris by-name/platform), `write /proc/mtprintk "0"`,
  `start console`, `start adbd`, `start memtester_service`
  (`/system/bin/memtester`, seclabel `u:r:recovery:s0`).
- `init.flashtest.rc`: pola sama, `trigger flash_tester` →
  mount_all fstab yang sama, `start console`, `start adbd`,
  `start flash_test_service` (`/system/bin/flashtest`).
- Keduanya: service `console /system/bin/sh` class core,
  disabled, user shell, seclabel `u:r:shell:s0`; adbd
  `--root_seclabel=u:r:su:s0 --device_banner=recovery` disabled
  secara deklarasi tetapi di-start eksplisit trigger tes;
  gadget USB configfs=0 (android_usb lama), `enable 1` ditulis
  trigger. Apakah adbd di mode ini memberi shell bebas tidak
  dibedah (binary adbd sama dengan brutal13, dispatcher/state
  beda karena bukan minadbd sideload) — dicatat pengecualian,
  bukan diklaim.

Siapa memilih rc itu — LK acuan, terbukti rantai penuh:

1. Fungsi cek tes `0x74a1c` (dipanggil awal boot `bl 0x74a1c`
   di `0x2b48`, sesudah video init): baca struct 0x234 B
   (`mov w1,#0x234` `0x74a52`, baca via `bl 0x764e0` `0x74a6a`,
   tulis balik `bl 0x76548`), log `[DRAM_TEST][FLASH_TEST]
   trigger type:%d, result: %d` (string `0xcb6f0`, xref
   `0x74a72`). Field string di struct+4 dibandingkan
   (`strlen`+`strncmp` `0x74a80–0x74a90` dst):
   `recrety` (`0xcb728`, xref `0x74a5a`) → cabang `0x74bd4`;
   `recemmc` (`0xcb794`, xref `0x74a96`) → cabang `0x74b7a`;
   `recload` (`0xcb730`, xref `0x74ab0`) → jalur lain.
   Struct ini `dram_info` partisi: string `read dram_info from
   partition failed` `0xcfe64`, `set dram_info to partition
   failed` `0xcfea8`, dan flag ditulis LK sendiri —
   `[DRAM_TEST] set REC_RETRY_FLAG, then reboot` `0xcbcd4`,
   `[FLASH_TEST] set REC_EMMC_FLAG, then reboot` `0xcb908`.
2. Cabang recrety memanggil setter `bl 0x76320` di `0x74bd8`:
   setter di `0x76320` menulis byte flag struct+0x1e=0,
   +0x1f=1 dan **boot_mode=90** (`movs r4,#0x5a` `0x76332`,
   `str r4,[r2]` `0x76338`). Cabang recemmc memanggil
   `bl 0x7635c` di `0x74b7e`: setter `0x7635c` menulis
   +0x1e=1, +0x1f=0, **boot_mode=91** (`movs r4,#0x5b`
   `0x7636e`). Hanya dua call site BL ke kedua setter di
   seluruh kode LK (scan BL `0x200–0x84000`).
3. Pembangun cmdline LK membaca boot_mode (`ldr r3,[sp,#0x50]`
   lalu `ldr r3,[r3]` `0x26f0c–0x26f10`): mode 1 dan 4–6 ke
   cabang `0x27270`; `cmp r3,#0x5a` `0x26f1e` → `0x26fbe`
   append `androidboot.init_rc=/system/etc/init.memtester.rc`
   (string `0xacfd0`, xref `0x26fbe`, append `bl 0x2b800`
   `0x26fc2`); `cmp r3,#0x5b` `0x26f22` → append
   `androidboot.selinux=permissive` (string `0xad004`, xref
   `0x26f26`) lalu `androidboot.init_rc=/system/etc/init.
   flashtest.rc` (string `0xad024`, xref `0x26f2e`), keduanya
   via `bl 0x2b800` `0x26f2a/0x26f32`.

Vonis rantai ini: **hidup sebagai mekanisme, mati oleh
gerbang**. Pemicu satu-satunya yang terbukti adalah flag
`dram_info` partisi yang ditulis alur tes LK (reboot berflag),
bukan tombol, bukan host, bukan BCB/misc yang dikenal ledger.
Menulis flag itu butuh tulis partisi — persis kemampuan yang
tidak ada. Bila state unit kebetulan membawa flag itu (tidak
diketahui, pengecualian §8), boot berikutnya masuk rc tes
dengan adbd start dan, khusus mode 91, SELinux permissive —
itu akan terlihat dari perilaku USB/log, bukan bisa dipaksa
dari luar. String tetangga `androidboot.init_rc=%s` `0xacf54`
+ `/system_ext/etc/init/hw/meta_init.system.rc` `0xacf6c`
adalah jalur meta mode (system_ext tidak ter-mount di
recovery, §2) — mati di recovery acuan.

Rc normal recovery (`init.rc` + import
`/init.recovery.${ro.hardware}.rc` baris 1): service ueventd/
charger/recovery/adbd(disabled)/fastbootd(disabled), gadget
configfs VID 0x18D1 PID sideload/adb 0xD001 fastboot 0x4EE0
(baris 90–175), `init.recovery.mt6833.rc` set
`sys.usb.configfs=1`, controller `musb-hdrc`, start adbd saat
`ro.debuggable=0` (baris 6–10), symlink preloader_a/b +
`mtk_plpath_utils` exec seclabel update_engine (baris 12–29).
Semua sudah terpetakan brutal10/13; tidak ada service lain.

## 4. Sepolicy: enforcing dipaksa, tran_disable mati

`sepolicy` ramdisk: magic kernel policy `8cff7cf9` +
`SE Linux` di offset 0, 1.254.768 B. Contexts menyertai:
plat_file 708 baris, vendor_file 1.341, system_ext_file 65,
plat_property 1.215, vendor_property 1.114,
system_ext_property 306; odm/product contexts 0 B (kosong).
Tidak ada `.cil` di ramdisk — policy monolitik, bukan split.

`SetupSelinux` `0x12d624` urutan terbukti:

- Baca `/proc/cmdline` (string `0x15f03`, xref `0x12d65c`)
  hanya untuk mencari `init.mtklogdebuggable=1` (konstanta
  immediat `0x12d6d4–0x12d700`, memchr `i` `0x12d70c`) →
  `SetMTKLOGDISABLERATELIMIT` `0xc4118` dipanggil `0x12d760`.
  Ini soal rate-limit log MTK, **bukan** sakelar SELinux.
- Buka policy: coba `/system/etc/selinux/plat_sepolicy.cil`
  (string `0x21d3a`, xref `0x12d800`, `access` mode 4
  `0x12d808`); gagal → buka `/sepolicy` (string `0x21dda`,
  xref `0x12d838`, flags `0x88000`) dan mmap
  (`bl 0xb0118` `0x12d858`). Di ramdisk acuan jalur monolitik
  yang kena. Log `Failed to open monolithic SELinux policy`
  `0x12346` xref `0x12dbc4`; `Loading SELinux policy` `0x110a2`
  xref `0x12dc10`; `Opening SELinux policy from monolithic
  file` `0x13151` xref `0x12dde8`.
- Load: `security_load_policy(data,len)` PLT `0x1d7910`
  (GOT `0x1dd318` = `security_load_policy` per rela.plt)
  dipanggil `0x12d968`.
- Enforcing: `security_getenforce()` PLT `0x1d7920`
  (GOT `0x1dd320`) dipanggil `0x12d9a0`; bila hasil != 1,
  `security_setenforce(1)` PLT `0x1d7930` (GOT `0x1dd328`)
  dipanggil `0x12d9ac–0x12d9b0`. Tidak ada cabang permissive
  di fungsi ini; satu-satunya sumber permissive yang terbukti
  adalah cmdline LK mode 91 (§3), yang bekerja di level
  kernel/libselinux sebelum setenforce ini — interaksi persis
  keduanya di runtime tidak dibedah (pengecualian §8), dan
  tidak diklaim salah satu menang.
- Sesudah itu tulis `/sys/fs/selinux/checkreqprot` (string
  `0x1c277`, jalur `WriteFile` `0xbcadc` dipanggil `0x12da28`,
  nilai `"0"` dari `0x12da08`), restorecon awal, lalu exec
  tahap berikutnya dengan argumen `second_stage`
  (`0x12db0c–0x12db24`).

`ro.vendor.tran_disable_selinux=851` (`prop.default` baris 75,
diapit `tran_atmwifi=850` dan `tran_duallens_cali=852`):
grep biner seluruh ramdisk untuk string itu hanya mengenai
`prop.default` sendiri. Nol konsumen di init, recovery,
adbd, libselinux, libfs_mgr, maupun binary lain ramdisk.
Konsumennya, bila ada, di system/vendor partition yang tidak
ter-mount di recovery (§2) — untuk recovery acuan vonisnya
MATI. Pertanyaan brutal15 §6.4 / brutal16 §4.5 tertutup.

Property service: `StartPropertyService` `0x1186ac`, dipanggil
`0xfb998` di SecondStageMain. Sumber prop: `prop.default`
ramdisk (`ro.adb.secure=1` baris 101, `ro.debuggable=0` baris
103, `ro.build.type=user` baris 45, fingerprint V571 baris
811), `androidboot.*` cmdline → `ro.boot.*`, contexts dari
`*_property_contexts` ramdisk (path string `0x183fe`
`/plat_property_contexts`, `0x12f65`, `0x17bdd`, `0x18416`,
`0x195c3`), area `/dev/__properties__` (`0x19eff`),
persistent `/data/property/persistent_properties` (`0x20dec`)
— `/data` tidak ter-mount sebelum recovery jalan, jadi
persist prop bukan taint awal recovery. Cek SELinux per
setprop ada di init (import `selinux_check_access`,
`selinux_set_callback`); audit baris-per-baris property
service tidak dilakukan (pengecualian §8) — taintnya proses
lokal recovery yang sudah tergerbang, bukan host.

## 5. fs_mgr: parser fstab dan sumbernya

Ekspor kunci libfs_mgr (dynsym): `fs_mgr_mount_all` `0x29188`
(6.620 B), `fs_mgr_do_mount_one` `0x2e794`, `fs_mgr_do_mount`
`0x34134`/`0x3370c`, `ReadFstabFromFile` `0x5d904` (1.900 B),
`ReadDefaultFstab` `0x618a4` (1.612 B), `ReadFstabFromDt`
`0x60670` (4.496 B), `EnsurePathMounted` `0x3f9a0`,
`EnsurePathUnmounted` `0x3fb64`, `GetEntryForMountPoint`
`0x5cd68`, `SkipMountingPartitions` `0x60178`. Parser inti
`ReadFstabFile` `0x5e070` (MiniDebugInfo), dipanggil
`0x5d9c8` (dari ReadFstabFromFile) dan `0x61440`.

Sumber fstab yang bisa dibaca parser ini, semua tepercaya/
storage: file ramdisk (`/etc/recovery.fstab` string init
`0x1cd4b` xref `0x155d20`; `/first_stage_ramdisk/fstab.`
`0x1a8b2` xref `0x155b28` + suffix dari
`androidboot.fstab_suffix` — LK menulis
`androidboot.fstab_suffix=emmc` string LK `0x845f0`, memilih
`fstab.emmc` vs `fstab.mt6833`), DT (`android,fstab` string
`0x1722c` xref `0x60758`, `/fstab` `0x17a68` xref `0x607a8`,
`/fstab/compatible` `0x1766a`, `/fstab/status` `0x18f11` di
ReadFstabFromDt), cmdline/bootconfig (`/proc/cmdline`
`0x1934b` xref `0x622f0` dan `0x6849c`, `/proc/bootconfig`
`0x186c6` xref `0x68370` — untuk slot_suffix/vbmeta, string
`slot_suffix` `0x16e92`, `androidboot.vbmeta.digest`
`0x187d1`, `androidboot.vbmeta.device_state` `0x17385`).
Tidak ada sumber fstab dari SD/host. Flag parser
(`voldmanaged=` `0x196fa`, `first_stage_mount` init `0x18623`
xref `0x153144`, `avb=`/`logical`/`slotselect`/`formattable`/
`encryptable=` di fstab acuan) hanya menafsirkan file acuan.

Isi `recovery.fstab` (= `fstab.mt6833`, 157 baris) yang
relevan vonis: system/system_ext/vendor/product logical
erofs/ext4 `avb=vbmeta_system`/`avb` first_stage_mount
(baris 9–20, tidak jalan di recovery per §2); metadata ext4
check formattable first_stage (28); userdata f2fs
fileencryption aes-256-xts:aes-256-cts:v2+inlinecrypt
keydirectory `/metadata/vold/metadata_encryption` (30);
tranfs ext4 first_stage nofail (37); protect1/2, nvdata,
nvcfg, persist ext4 check formattable (41–47); SD
`/devices/platform/11240000.mmc* auto auto
voldmanaged=sdcard1:auto,encryptable=userdata` (53); USB-OTG
`/devices/platform/mt_usb* auto vfat
voldmanaged=usbotg:auto,encryptable=userdata` (57); frp/
nvram/proinfo/lk/misc/boot/vbmeta*/tee/scp/sspm/mcupm/md/
gz/spmfw/dtbo/otp/tkv emmc defaults (60–138); tr_* logical
avb_keys `/vendor/etc/tran_avb.pubkey` nofail (144–157).
`fstab.emmc` beda hanya: tanpa system ext4 cadangan, userdata
tanpa `+inlinecrypt_optimized`, usbotg tanpa
`encryptable=userdata`, tanpa tranfs/tkv/tr_* — varian
penyimpanan, bukan permukaan baru.

Mount SD/OTG userspace sudah divonis brutal13 §5.1 (helper
exfat `0x180cf` xref libfs_mgr `0x33280`, vfat `0x19864` xref
`0x32d08`, exfat `0x1d593` xref `0x32d20`; tidak ada vold/
fsck FAT di ramdisk). Tambahan sesi ini hanya penegasan
sumber: entry voldmanaged datang dari fstab ramdisk, device
path dari ueventd/kernel — struktur filesystem kartu tetap
taint kernel (brutal14/15), bukan parser fs_mgr.

Vendor di libfs_mgr: `/proc/tran_metadata` string `0x16f84`
xref `0x3803c`, log `write /proc/tran_metadata successful`
`0x18cbb` — antarmuka kernel vendor untuk metadata; isi/
pemicu tidak dibedah, taintnya proses lokal tergerbang.
`This imgfile fstab is slimsys,try mount type ext4` `0x19ec6`
— fallback mount vendor, sama kelasnya.

## 6. Ueventd

`ueventd.rc` 86 baris: subsystem input → `/dev/input`
(baris 15–17), `/dev/input/* 0660 root input` (63),
`/dev/bus/usb/* 0660 root usb` (66), `/dev/mtp_usb`,
`/dev/usb_accessory` (67–68). Node block by-name dibuat
ueventd dari uevent kernel + DT/GPT — nama partisi taint
storage, parsernya kernel/ueventd init (string
`/system/etc/ueventd.rc` `0x1974e`, `/vendor/ueventd.rc`
`0x1d60c`, `/odm/ueventd.rc` `0x1c2e2`; vendor/odm tidak
ter-mount di recovery). Tidak ada aturan ueventd yang
menjalankan program dari device baru.

## 7. Tabel taint

| # | Permukaan | Sumber taint | Posisi vs gerbang | Bukti kunci | Vonis |
|---|---|---|---|---|---|
| 1 | Pemilihan rc utama | `ro.boot.init_rc` dari cmdline LK | Pra-recovery, LK tepercaya | string `0x203ae` xref `0xfc0b0`, default `0x104c8` xref `0xfc134` | MATI host; penentu LK |
| 2 | Rc memtester/flashtest + adbd/console/tes | Flag `dram_info` partisi | Tulis partisi dulu | LK `0x74a1c`, setter `0x76320/0x7635c`, mode 90/91 `0x26f1e/0x26f22`, string `0xacfd0/0xad024` | Hidup mekanisme, MATI gerbang |
| 3 | SELinux permissive | Cmdline LK mode 91 saja | Sama #2 | string LK `0xad004` xref `0x26f26` | MATI gerbang |
| 4 | `tran_disable_selinux=851` | prop.default ramdisk | — | grep ramdisk: nol konsumen | MATI (bukan sakelar) |
| 5 | Sepolicy load + enforcing | `/sepolicy` ramdisk | Image bertanda tangan | `security_load_policy` `0x12d968`, setenforce(1) `0x12d9b0` | Enforcing dipaksa |
| 6 | First-stage mount/AVB/logical | fstab ramdisk+DT | Dilewati di recovery | `IsRecoveryMode` `0xc2c48`, skip `0xf1320/0x15fe7` | Tidak jalan di recovery |
| 7 | Parser fstab fs_mgr | File ramdisk, DT, cmdline/bootconfig | Tepercaya/storage | `ReadFstabFile` `0x5e070`, DT `0x60670`, cmdline xref `0x622f0` | MATI host/SD |
| 8 | Mount SD/OTG voldmanaged | Struktur FS kartu di kernel | Pra-signature, kernel | fstab baris 53/57, exfat helper `0x33280` | Vonis brutal13/15 tetap |
| 9 | Property service | Proses lokal + cmdline + prop.default | Di dalam recovery | `StartPropertyService` `0x1186ac`, contexts ramdisk | MATI host; audit penuh pengecualian |
| 10 | Ueventd node/perizinan | Uevent kernel, GPT/DT | Storage/kernel | ueventd.rc baris 63/66 | MATI host |
| 11 | Modul `modules.load.recovery` | Daftar ramdisk | Image bertanda tangan | 189 baris, string init `0x1578e` | Isi .ko pengecualian O5 |
| 12 | `/proc/tran_metadata` libfs_mgr | Proses lokal | Di dalam recovery | string `0x16f84` xref `0x3803c` | Tak dibedah; kelas lokal |

## 8. Cakupan 99% dan pengecualian eksplisit

Klaim sah: **99% permukaan init/fs_mgr/sepolicy/property/
ueventd pada ramdisk acuan V571 + rantai pemilihan rc di LK
acuan** sudah dipetakan dengan bukti hash/offset di atas.
Bukan 99% masalah, bukan 99% state unit.

Pengecualian: (1) build/state unit brick bisa beda — termasuk
flag `dram_info` recrety/recemmc, boot_mode, cmdline persis,
dan apakah unit pernah masuk alur tes LK; nol data unit.
(2) Perilaku adbd/console/memtester/flashtest bila rc tes
benar-benar jalan (shell bebas atau tidak, USB function apa
yang naik) tidak dibedah dan tidak dieksekusi. (3) Interaksi
runtime `androidboot.selinux=permissive` vs setenforce(1)
init tidak dibuktikan. (4) Property service, parser rc init
(`ParseConfig` `0x13caf0`), parser contexts libselinux, dan
isi sepolicy (aturan per domain) tidak diaudit
baris-per-baris; yang divonis sumber taint + gerbangnya.
(5) Isi `.ko` recovery, DTB penuh, dan kernel parser tetap
pengecualian brutal13/14/16. (6) Konsumen
`tran_disable_selinux` di system/vendor tidak dicari karena
partisi itu tidak ter-mount di recovery acuan; vonis MATI
berlaku untuk recovery, bukan Android normal.

**Vonis akhir brutal18: sudut init/fs_mgr/sepolicy tertutup
sebagai peta. Satu temuan nyata — rc tes pabrik memtester/
flashtest dipilih LK boot mode 90/91 dari flag dram_info
partisi, mode 91 sekalian SELinux permissive — ber-taint
tulis partisi sehingga tidak mengubah peluang unbrick.
`tran_disable_selinux` bukan sakelar di recovery; enforcing
dipaksa init; first-stage mount tidak jalan di recovery;
fstab hanya dari ramdisk/DT/cmdline. Penentu termurah tetap
bukti Phoenix (brutal16 L1), bukan putaran offline lagi.**
