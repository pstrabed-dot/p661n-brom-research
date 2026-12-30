# Brutal24 B — Recovery `tran_otg_enable` + aktivasi USB host, tuntas offline

30 Des 2026. Offline statis bahan lokal. **Tidak PoC, tidak eksekusi binary
perangkat, tidak flash, tidak sentuh HP, tidak kirim pesan.** Unit brick anonim.
Titik berangkat: brutal16 §4 (gerbang `tran_otg_enable`), brutal19 §7–8
(modul vendor/DTB), brutal21 §3 (klaster USB), brutal22-kernel-usb
(primer host bersyarat gerbang yang sama). Brutal24 menutup sisi
prop/init/DTB/module-param/menu-state dan membedah penulis/pembaca gerbang
sampai instruksi. Offset modul = offset `.text` kecuali disebut file offset.

## 0. Vonis ringkas

1. **Satu-satunya penulis `tran_otg_enable=1` yang bisa jalan tanpa
   userspace adalah `tran_otg_probe` sendiri, dan syaratnya kini lengkap:**
   node DTBO `tran,otg_fun` bind **dan** device `tran,chg_fun` ditemukan
   **dan** kata boot-mode `atag,boot[2] != 0`. Bila device `tran,chg_fun`
   tidak ada, probe gagal `-ENODEV` **sebelum** menulis enable — syarat ini
   belum tercatat di brutal16. Bila `atag,boot` absen/tidak terbaca,
   boot-mode tetap 0 (alokasi ter-zero) dan enable tetap 0.
2. **Koreksi brutal16 §4.2:** penulis variabel hanya dua fungsi —
   `tran_otg_probe` (`.text+0x14fc`) dan `store_OTG_CTL`
   (`.text+0x1dd4`, `+0x1e7c`). `tran_otg_enable_vbus` dan `otg_work_func`
   hanya **membaca** (relokasi `.bss+0x40` mereka semua `ldr`). Konsumen
   `tran_get_otg_enable` di seluruh ramdisk hanya dua modul:
   `extcon-mtk-usb.ko` dan — baru, belum di brutal16 — `tcpc_class.ko`
   (satu call site di `pd_dpm_send_source_caps` `.text+0x1be64`).
3. **Prop/init/module-param: negatif tuntas.** Tidak ada prop yang dibaca
   rantai OTG (tiga prop `ro.vendor.tran.*otg*` tidak punya konsumen di
   ramdisk), tidak ada `.rc` yang menulis `OTG_CTL`/role/vbus, dan
   `tran_otg.ko`/`extcon-mtk-usb.ko` tidak punya module param sama sekali.
   Param musb yang berbau host/vbus adalah tuning/test, bukan gerbang
   enable, dan tidak disetel cmdline mana pun di bahan.
4. **Menu/state recovery tidak menggerbangi host.** Tidak ada service,
   prop, atau state menu yang menulis enable. State yang relevan hanya
   konflik peran: gadget FunctionFS terikat UDC yang sama saat
   sideload/adb/fastboot (`sys.usb.config`), vs jendela menu diam
   (`sys.usb.config=none`, UDC dilepas). Colok saat menu diam adalah
   jendela host terbersih secara teori; perilaku role-switch melawan
   gadget terikat belum dibedah di musb vendor (pengecualian lama tetap).
5. **Nilai boot-mode recovery: bukti tidak langsung menguat, bukti
   perangkat tetap nol.** Enum MTK di modul acuan konsisten
   0=normal, 2=recovery, 8/9=KPOC/LPOC (bukti §5). Bila LK menulis
   `atag,boot[2]=2` untuk recovery seperti enum itu, probe menulis
   enable=1 dan host menyala tanpa init/menu. Penulis `atag,boot` di LK
   tidak ter-xref sesi ini (PIC/GOT, §5) — jadi status tetap
   **dugaan kuat bersyarat**, bukan terbukti menyala. Peluang unbrick
   tidak berubah; ini menutup peta aktivasi, bukan menambah jalur.

## 1. Bahan dan hash (dihitung ulang sesi ini)

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `vendor_boot_141_inys.img` (V571) | 67.108.864 | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| `bootv612_137_q506.img` | 41.943.040 | `d5aec591b6feb410cfcde31186a50b7f1b8ac38fbe4d6d7f842b0729a5bf2845` |
| `dtbo_a_128_w7xl.img` | 8.388.608 | `501f6dfe8d55af77f6a3507e44d632bf2b1a59e4bade731cc2525ee7ec21b7cf` |
| `dtbo_b_129_6ygo.img` | 8.388.608 | `be529bf58dfb5c671678d5fdd0d2a8f35223ae4586806925bdd1a299e4fe4fbe` |
| overlay FDT di dalam kedua DTBO (identik a=b) | 48.196 | `c9afc285337ea2dd9cdca60a2aef4596ff07514ed7e13544b6ac92fa23f6636b` |
| `lk_b_135_88ez.img` | 2.097.152 | `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a` |
| `tran_otg.ko` | 54.040 | `48b453f86254c9b85748fc8cc7952464223eb4cecf2b350056bfc84d10b1bd4c` |
| `extcon-mtk-usb.ko` | 39.400 | `f8d3d382ffe567ff85c87ea4c8fa76e0378ab038f2d3d649ac9c9b8beeb68f11` |

Ramdisk dibongkar ulang: vendor_boot v4, page 4096, ramdisk LZ4-legacy
di `0x1000` (24.367.067 B), cpio 61.816.576 B — cocok brutal16/19/21.
DTB di `0x173e000`, 191.487 B, wrapper MTK `d7b7ab1e` + FDT di `+0x40`.
Semua hash modul cocok brutal16 §1 persis; acuan tidak bergeser.

## 2. Gerbang `tran_otg_enable`: penulis, pembaca, nilai

- Variabel: `int tran_otg_enable` di `.bss+0x40` `tran_otg.ko`, awal 0.
  `tran_get_otg_enable` `.text+0x938` (20 B) hanya `ldr`+`ret`.
- **Penulis lengkap** (semua relokasi `.bss+0x40` di modul, dicek satu-satu):
  `tran_otg_probe` `str` di `+0x14fc`; `store_OTG_CTL` `str` di `+0x1dd4`
  dan `+0x1e7c`; `show_OTG_CTL`/`tran_otg_enable_vbus`/`otg_work_func`
  hanya `ldr` (`+0x1d30`, `+0x624/+0x6dc/+0x768/+0x884`, `+0x1874/+0x18a4`).
  Tidak ada penulis lain di modul, dan variabel tidak diekspor
  (ekspor hanya `tran_get_otg_enable`, `tran_otg_enable_vbus`,
  `tran_set_otg_plug_in`, `tran_get_otg_plug_in`,
  `tran_get_otg_hight_temp_flag`, `emark_line_check`).
- **Konsumen lintas modul** (scan undefined-symbol 197 `.ko`):
  `extcon-mtk-usb.ko` (`tran_get_otg_enable`, `tran_otg_enable_vbus`,
  `tran_set_otg_plug_in`) dan `tcpc_class.ko` (`tran_get_otg_enable` di
  `pd_dpm_send_source_caps` `.text+0x1be64`, plus
  `tran_get_otg_hight_temp_flag`). Tidak ada konsumen lain.
- **Semantik nilai** (dari perbandingan di kode): `0`=mati,
  `1`=OTG host enable, `2`=mode boost/reverse-charge teregulasi suhu.
  Bukti: `mtk_usb_extcon_detect_cable` mensyaratkan `enable==1` persis
  (`cmp w0,#1; b.ne` extcon `.text+0xd0c`) sebelum VBUS+role host;
  `otg_work_func` hanya menjalankan regulasi suhu/boost bila
  `enable==2` (`cmp #2` `+0x18b4`); `store_OTG_CTL` menerima 0–2
  (`cmp w3,#3; b.hs` tolak `+0x1da8`) dan transisi 2→1 mematikan VBUS
  dulu + `msleep(100)` (`+0x1e28–0x1e64`). Probe menulis **1**, nilai
  yang persis diminta jalur host extcon.

## 3. `tran_otg_probe` (`tran_otg.ko` `.text+0xedc`, 1.868 B): syarat persis

Urutan yang menentukan enable:

1. `devm_kmalloc(pdev+0x10, 0x2d8, gfp=0xdc0)` `+0xf04–0xf10`
   (gfp memuat `__GFP_ZERO`, jadi `info` ter-zero; boot-mode default 0).
   Gagal → `-ENOMEM`.
2. Boot-mode: `of_find_node_opts_by_path("/chosen")` (`.rodata+0x689`,
   file `0x3ca9`) atau `"/chosen@0"` (`.rodata+0x19d`, file `0x37bd`),
   lalu `of_get_property(node,"atag,boot")` (`.rodata+0x2ce`, file
   `0x38ee`) di `+0xf54–0xf98`. Kata ketiga `atag,boot[2]` disimpan ke
   `info+0x26c` (`ldr w8,[x0,#8]` `+0xfb0`), log
   `chg_commn boot mode = %d` (file `0x3a69`). Node/properti absen →
   log `chg_comn failed to get boot chosen/atag,boot`, boot-mode tetap 0.
3. Properti DT node `tran_otg` dibaca dengan default aman bila absen:
   `support_otg_dcp`→`info+0x240`, `otg_dcp_by_pmic`→`+0x241`,
   `otg_dcp_ctrl_type`→`+0x264` (default 1; nilai 2 memaksa `+0x241=1`),
   `support_ext_otg`→`+0x242`, `fake_typec_otg_detect`→`+0x243`, plus
   angka boost/temp (`otg_boost_curr_max/min`, `boost_period`,
   `otg_revercharge_limit_temp`, dll) — semua hanya parameter VBUS/boost,
   tidak satu pun menulis enable. Di DTBO acuan hanya `support_otg_dcp`
   yang ada (§6), jadi sisanya default.
4. Pinctrl `otg_gpio_low/high`, `meta_gpio_low/high`, `drvvbus_*`,
   `otg_ovp_*`, `otg_dcp_*` di-lookup (`+0x1284–0x1490`); kegagalan
   hanya `_dev_err`, **tidak** menggagalkan probe.
5. **Gerbang device charger:** `of_find_compatible_node(NULL,NULL,
   "tran,chg_fun")` (`.rodata+0x360`) + `of_find_device_by_node`
   `+0x1494–0x14b0`. Tidak ditemukan → `g_tran_otg_info=NULL`, return
   `-ENODEV` (`mov w20,#-0x13` `+0x14c8`) **sebelum** enable ditulis dan
   sebelum sysfs dibuat. Di DTBO acuan `tran_battery`
   (`compatible="tran,chg_fun"`, `status="okay"`) ada di fragment yang
   sama dengan `tran_otg`, jadi syarat ini terpenuhi di acuan — tetapi
   DTBO unit brick yang beda/rusak bisa mematikan seluruh rantai di sini.
6. **Tulis enable:** `ldr w8,[info,#0x26c]; cbz w8,+0x1504` `+0x14d0–0x14d8`.
   Boot-mode `!=0` → log `otg ftm init`, `mov w9,#1; str w9,[.bss+0x40]`
   `+0x14f4–0x14fc`, dan `misc_register(otg_ftm_miscdev)` `+0x1500`.
   Boot-mode `==0` → lompat, enable tetap 0, miscdev tidak didaftarkan.
7. Sysfs dibuat tanpa syarat boot-mode: `device_create_file` `OTG_CTL`
   (`.data+0x140`) pada **device `tran,chg_fun`** (`x21+0x10`) di
   `+0x1594–0x15ac` — bukan pada device `tran_otg`; `version_info`
   (`.data+0x160`) dan `otg_debug` (`.data+0x180`) pada device
   `tran_otg` sendiri (`+0x15e0`, `+0x15f0`). Kegagalan `OTG_CTL`
   menggagalkan probe (`cbnz w0,+0x1614`, `g_tran_otg_info=NULL`).

`store_OTG_CTL` (`.text+0x1d5c`, 312 B): `kstrtouint` basis 10, nilai
0–2, lalu tulis enable + `tran_otg_enable_vbus(nilai)`; no-op bila nilai
sama dan sudah plug-in. Atribut mode `0x1b4` = 0664 (`.data+0x148`).
Path nyata terkonfirmasi label SELinux ramdisk:
`/sys/devices/platform/odm/odm:tran_battery/OTG_CTL`
(`vendor_file_contexts:1308`, label `sysfs_OTG_CTL_file`), dan
`/dev/otg_ftm` label `otg_ftm_device` (`vendor_file_contexts:1085`).
Siapa yang boleh menulis menurut policy biner tidak dibedah; yang
terbukti: tidak ada penulis userspace di ramdisk (§4) dan tidak ada
shell/userspace bebas di recovery (brutal18/19/21).

`otg_ftm` miscdev (`.data+0x0`, minor `0xff` dinamis, nama `.rodata+0xc2`
file `0x36e2`): hanya terdaftar bila boot-mode `!=0`. Ioctl-nya
(`otg_ftm_ioctl` `.text+0xb94`) hanya dua perintah
`0x40046b0f`/`0x40046b10` (FTM_OTG_TEST_GPIO_OTG_CTL/META_CTL) yang
memilih pinctrl `otg_gpio`/`meta_gpio` low/high — **tidak menulis
enable, tidak menyalakan VBUS/role**. Jadi miscdev ini penanda
boot-mode non-normal, bukan tuas aktivasi.

## 4. Prop / init / module param: negatif tuntas

- **Prop:** `prop.default` memuat `ro.vendor.tran.otg_lpo_support=1`
  (baris 394), `ro.vendor.tran.sw_otg_support=1` (395),
  `ro.vendor.tran.sw_aiotg_support=1` (396), `persist.sys.usb.config=none`
  (112/764/797/831/857), `ro.vendor.usb.kpoc_adb=0` (634). Grep biner
  seluruh `system/bin`, `system/lib64`, `init` ramdisk untuk
  `sw_otg_support|otg_lpo_support|sw_aiotg|OTG_CTL|otg_ftm`: **nol
  konsumen**. Prop itu deklarasi fitur untuk Android normal (Settings),
  bukan dibaca recovery/kernel. Kernel/modul tidak membaca prop Android.
- **Init `.rc`:** grep seluruh `.rc` ramdisk untuk
  `otg|vbus|OTG_CTL|role|host`: nol hasil relevan (hanya `hostname`,
  `vhost-vsock`). `init.recovery.mt6833.rc` hanya
  `sys.usb.configfs=1`, `sys.usb.controller="musb-hdrc"`,
  `sys.usb.ffs.aio_compat=1`, `write .../cmode 2`, `start adbd` saat
  `ro.debuggable=0`. `system/etc/init/hw/init.rc` hanya membangun gadget
  configfs `ffs.adb`+`ffs.fastboot` (VID `0x18D1`, PID `0xD001`/`0x4EE0`)
  dan mengikat UDC pada `sys.usb.config=sideload|adb|fastboot`; pada
  `none` UDC ditulis `"none"` dan adbd/fastbootd dihentikan. Tidak ada
  service vold/OTG yang menulis `OTG_CTL` (tidak ada binary-nya di
  ramdisk). `ueventd.rc` hanya izin `/dev/bus/usb/*` 0660 root:usb —
  izin node sesudah enumerasi, bukan aktivasi.
- **Module param:** `.modinfo` `tran_otg.ko` dan `extcon-mtk-usb.ko`
  tidak punya `parm=`/`parmtype=` sama sekali (hanya alias
  `of:N*T*Ctran,otg_fun` / `mediatek,extcon-usb`, `depends=charger_class`
  / `tcpc_class,tran_otg`). Scan `parm*` 197 modul untuk
  otg/vbus/host/role: hanya `musb_hdrc.ko` (`vbus_control`, `vbus_on`,
  `host_plug_test_*`, `mtk_host_*`, `musb_host_db_*` — tuning/test
  controller). Tidak ada yang menyetelnya: cmdline boot.img kosong,
  bootargs DTB dasar tidak memuat param modul USB, vendor_boot cmdline
  hanya `bootopt=64S3,32N2,64N2`, dan first-stage init memuat modul
  tanpa argumen param di bahan. Param test musb bukan gerbang enable
  dan tidak terjangkau tanpa tulis cmdline/shell.
- **Urutan muat:** `modules.load.recovery` 189 entri; `phy-mtk-tphy` #69,
  `musb_hdrc` #70, `musb_main` #71, `tcpc_class` #120, `tcpc_mt6360`
  #121, `extcon-mtk-usb` #125, `tran_otg` #127. Posisi list bukan urutan
  probe: `modules.dep` menyatakan `extcon-mtk-usb` dan `tcpc_class`
  bergantung pada `tran_otg`, jadi pemuat menyelesaikan dependensi
  (tran_otg dimuat sebelum konsumennya) — enable sudah diputuskan
  probe tran_otg sebelum extcon membaca gerbang di probe-nya sendiri.

## 5. Nilai boot-mode: enum dari modul acuan, penulis LK belum ter-xref

Bukti enum dari bahan yang sama (bukan ingatan):

- `adaptive-ts.ko` `mtk_get_boot_mode` `.text+0x6c80`: baca
  `atag,boot[2]` (`ldr w3,[x0,#8]` `+0x6d24`), tolak `>9`
  (`cmp #9; b.hi` `+0x6d28`), mask `0x52` (bit 1,4,6) → return 2,
  mask `0x304` (bit 2,8,9) → return 1 + log `bootmode don't load touch`.
  Jadi nilai sah 0–9 dan bit 2 sekelas KPOC (8/9) untuk touch.
- `mediatek-drm.ko` `_parse_tag_bootmode` `.text+0x2054`:
  `(bootmode & ~1) == 8` adalah cek KPOC (`and w8,#0xfffffffe; cmp #8`
  `+0x20bc–0x20c0`, string `_parse_tag_bootmode KPOC(%d)`).
- `mtk_pd_adapter.ko` string `set bootmode=8, boottype=2` untuk jalur
  KPOC-nya; `tran_chg.ko` `tran_chg_get_bootmode` `.text+0x928` membaca
  `atag,boot[2]` yang sama lewat phandle `bootmode` (sentinel awal 11).

Pola ini persis enum MTK baku 0=NORMAL, 1=META, 2=RECOVERY, 3=SW_REBOOT,
4=FACTORY, 5=ADVMETA, 6=ATE_FACTORY, 7=ALARM, 8=KPOC, 9=LPOC — label
nama per nilai adalah pengetahuan pola MTK, **bukan** string di bahan;
yang terbukti dari bahan hanya rentang 0–9, 8/9=KPOC/LPOC, dan
pengelompokan bit di atas. Di bawah enum itu recovery=2 `!=0`, sehingga
probe menulis enable=1.

Yang belum terbukti: penulis `atag,boot` di LK acuan. String `atag,boot`
ada di LK file `0xaccfc` dan format `g_boot_mode=%d` di `0xbfd0c`, tetapi
scan literal-pool VA (`0x48200000+off-0x200`, brutal20) tidak menemukan
xref langsung — LK memakai PIC/GOT. Tanpa xref itu, nilai persis yang
LK tulis untuk recovery unit ini tetap inferensi enum, bukan bukti
instruksi. Ini pengecualian nomor satu yang sama dengan brutal16,
kini dipersempit: yang kurang hanya satu nilai yang ditulis LK.

## 6. DTB/DTBO: deklarasi lengkap, dua node penentu di overlay

- DTB dasar (vendor_boot): `usb0@0x11200000`
  `compatible="mediatek,mt6833-usb20"`, `dr_mode="otg"`,
  `usb-role-switch`, `mode=<2>`, `multipoint=<1>`, `num_eps=<0x10>`,
  endpoint ke `extcon_usb`; `extcon_usb`
  `compatible="mediatek,extcon-usb"`, `status="okay"`,
  `tcpc="type_c_port0"`, `mediatek,bypss-typec-sink=<1>`;
  `usb_type_c@4e` `compatible="mediatek,usb_type_c"`,
  `mt-tcpc,name="type_c_port0"`, `role_def=<5>`, interrupt `usbid_evt`,
  phandle `bootmode=<chosen>`; regulator `usb-otg-vbus` di bawah mt6360
  (4,42–5,82 V, maks 3 A dari nilai DT). `chosen/bootargs` tidak memuat
  param OTG/host; tidak ada `atag,boot` di DTB acuan (diisi LK runtime).
- DTBO a dan b: overlay FDT identik byte-per-byte (hash §1), 1 entry.
  Fragment yang sama memuat `tran_battery`
  (`compatible="tran,chg_fun"`, `status="okay"`) dan `tran_otg`
  (`compatible="tran,otg_fun"`, tanpa `status` = okay,
  `pinctrl-names="otg_gpio_low/high,meta_gpio_low/high"`,
  satu-satunya properti fitur `support_otg_dcp`). Kedua node penentu
  probe (§3 langkah 5–6) **hanya ada di overlay**; tanpa DTBO yang
  cocok/terpasang, `tran_otg_probe` tidak bind sama sekali dan enable
  tidak pernah ditulis. Kesesuaian DTBO lokal dengan unit brick tetap
  tidak diketahui (pengecualian brutal16 §7.4 bertahan).
- fstab: `/devices/platform/mt_usb* auto vfat defaults
  voldmanaged=usbotg:auto,encryptable=userdata`
  (`system/etc/recovery.fstab:57`, `first_stage_ramdisk/fstab.mt6833:57`)
  — deklarasi storage OTG, bukan aktivasi; vold penuh tidak ada di
  ramdisk recovery untuk mengeksekusinya.

## 7. Rantai colok → host, dan syarat menu/state

Sesudah enable=1, rantai hardware-driven (offset extcon):

1. Deteksi: TCPC/CC (`mtk_extcon_tcpc_notifier` `.text+0x11a0`,
   terdaftar `register_tcp_dev_notifier` di probe extcon `+0x760`) atau
   ID pin (`mtk_usb_idpin_handle` `.text+0xe0c`,
   `mtk_usb_extcon_detect_cable` `.text+0xc00`: ID gpio `==0` dan
   `emark_line_check` bit0 `==0`).
2. Gerbang: `tran_set_otg_plug_in(1)` lalu `tran_get_otg_enable()`;
   di jalur detect-cable syaratnya `==1` persis (`+0xd08–0xd10`), gagal
   → log `otg plug in,wait turn on otg setting!` dan berhenti. Di probe
   extcon (perangkat sudah tercolok saat boot) syaratnya `!=0`
   (`cbnz w0,+0x8f4` `+0x7f8`), lolos → log
   `otg enabled,turn on vbus when boot on!`, gagal → log
   `otg disabled now,wait turn on otg setting!`.
3. VBUS: `tran_otg_enable_vbus(1)` (`tran_otg.ko` `.text+0x510`) →
   `charger_dev_enable_otg` + pinctrl drvvbus/ovp + boost limit/voltage
   lewat charger_class; dijaga mutex, suhu, dan state plug-in.
4. Role: delayed work → `mtk_usb_extcon_update_role` `.text+0xe4c` →
   `extcon_set_state_sync` + `usb_role_switch_set_role` (`+0xecc`) ke
   musb (`dr_mode="otg"` + `usb-role-switch`). Enumerasi USB core dan
   bind driver kelas built-in sesudah itu tanpa menu/signature
   (brutal16 §5, brutal21 §3, brutal22 §3 — tidak diulang).

Syarat menu/state recovery:

- **Tidak ada gerbang menu.** Binary `recovery` hanya mengenal
  `sys.usb.config` ∈ {`none`,`sideload`,`fastboot`} (+`adb` dari init)
  untuk gadget; tidak ada string/penulis `OTG_CTL` di recovery/minadbd.
  Enable diputuskan saat probe modul, jauh sebelum menu tampil, dan
  tidak berubah oleh pilihan menu mana pun di bahan.
- **Konflik peran adalah satu-satunya state yang relevan.** Saat
  `sys.usb.config=sideload|adb|fastboot` dan `sys.usb.ffs.ready=1`,
  init mengikat gadget FunctionFS ke UDC `musb-hdrc` yang sama
  (`init.rc` trigger configfs). Perangkat host yang dicolok pada state
  itu memaksa role-switch melepas gadget dulu; perilaku persis musb
  vendor pada transisi itu belum dibedah (pengecualian). Saat menu diam
  (`none`), init menulis UDC `"none"` dan menghentikan adbd/fastbootd —
  jendela host terbersih secara teori.
- State persisten (BCB/misc, loan/anti-crack, `/metadata`) tidak
  menyentuh enable: tidak ada pembaca state itu di rantai OTG.
  Satu-satunya state yang menentukan adalah boot-mode runtime dari LK
  dan keberadaan DTBO yang cocok.

## 8. Vonis akhir dan pengecualian

Klaim sah: **99% peta aktivasi host recovery pada acuan V571/v612 yang
dienumerasi di sini** — penulis/pembaca gerbang sampai instruksi,
prop/init/param negatif, DTB/DTBO, sysfs/miscdev, rantai extcon→role,
syarat menu/state — sudah tertutup dengan bukti hash/offset. Bukan 99%
state unit brick, bukan bukti host menyala di unit mana pun.

Pengecualian eksplisit:

1. Nilai `atag,boot[2]` yang LK tulis untuk recovery belum terbukti dari
   instruksi LK (xref PIC/GOT belum terpecahkan) dan belum ada bukti
   perangkat. Enum modul membuat recovery=2 sangat plausibel; itu tetap
   inferensi sampai satu dari dua bukti itu ada.
2. DTBO lokal belum tentu DTBO unit; tanpa node `tran,otg_fun` +
   `tran,chg_fun` yang bind, probe mati di `-ENODEV` dan seluruh rantai
   host mati, menyisakan gadget saja.
3. Keberhasilan probe runtime tiap modul (TCPC, charger psy, pinctrl),
   perilaku CC/ID terhadap kabel/perangkat tertentu, dan konflik
   gadget-terikat vs role host di musb vendor belum diuji perangkat.
4. Policy SELinux biner untuk penulis `sysfs_OTG_CTL_file` tidak
   dibedah; tidak relevan selama tidak ada penulis userspace di ramdisk,
   dicatat agar tidak diklaim.
5. Primer host (UVC/HID/storage/audio) tetap bersyarat gerbang ini
   persis seperti brutal16/21/22; laporan ini tidak menaikkan peluang
   unbrick dan tidak menyusun langkah eksploitasi apa pun.

**Kesimpulan ledger:** aktivasi host recovery bukan lagi "mekanisme
belum dipetakan" — mekanismenya tuntas dan gerbangnya satu nilai
boot-mode dari LK plus DTBO yang bind. Penentu termurah tidak berubah:
satu observasi recovery perangkat nyata (log `chg_commn boot mode = %d`
/ `otg enabled,turn on vbus when boot on!`, atau nilai `OTG_CTL` di
sysfs tran_battery) menutupnya; tanpa itu, putaran offline berikutnya
hanya bisa mengejar xref `atag,boot` di LK.
