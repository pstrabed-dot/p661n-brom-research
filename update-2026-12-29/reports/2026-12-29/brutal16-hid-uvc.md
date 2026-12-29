# Brutal16 — HID CVE-2024-50302 + UVC CVE-2024-53104 vs acuan P661N, aktivasi USB host recovery

Tanggal bedah: 29 Des 2026. Offline, analisis statis bahan lokal + cek CVE publik.
**Tidak ada PoC, tidak ada eksekusi binary perangkat, tidak ada flash,
tidak ada sentuh HP, tidak ada kirim pesan.** Unit brick anonim; tidak ada
identitas pemilik/unit.
Titik berangkat: `brutal14-kernel-parser.md` §4B/§6/§7 kandidat 8–9 — HID dan
UVC ditandai "bersyarat mode host", aktivasi host di recovery belum terbukti.
Brutal16 memverifikasi dua CVE itu terhadap acuan yang sama dan membedah
rantai aktivasi host-nya sampai DTB/DTBO/modul/init.

## 0. Vonis ringkas

1. **Dua-duanya rentan secara versi/SPL, terverifikasi ulang dari bahan,
   bukan menyalin brutal14.** Kernel acuan `5.10.209-android12-9` (build
   2 Sep 2024) berada di bawah fix upstream kedua CVE (keduanya fix di
   5.10.230). SPL acuan terbaca langsung dari `prop.default` ramdisk:
   `ro.build.version.security_patch=2025-01-05` dan
   `ro.vendor.build.security_patch=2025-01-05` — di bawah SPL fix
   CVE-2024-53104 (2025-02-05) dan CVE-2024-50302 (2025-03-05).
   Config tertanam membuktikan drivernya built-in: `CONFIG_HID=y`,
   `CONFIG_USB_HID=y`, `CONFIG_HID_GENERIC=y`, `CONFIG_HIDRAW=y`,
   `CONFIG_USB_VIDEO_CLASS=y`, `CONFIG_MEDIA_USB_SUPPORT=y`.
   **Ada CVE ≠ ada eksploitasi unbrick.** Tidak ada PoC yang dibuat/diuji.
2. **UVC CVE-2024-53104 adalah primer terkuat dari dua ini.** Kelasnya
   out-of-bounds write di parser descriptor (`uvc_parse_format`/
   `uvc_parse_streaming`, frame `UVC_VS_UNDEFINED` tidak dihitung dalam
   ukuran buffer frame). Parser itu jalan saat **probe** perangkat USB
   (enumerasi), tanpa perlu userspace membuka `/dev/video*`. Jadi bila
   mode host menyala, taint-nya murni descriptor perangkat yang dicolok,
   pra-auth, pra-signature, tanpa interaksi menu recovery.
3. **HID CVE-2024-50302 adalah leak, bukan tulis — dan ada mitigasi lokal
   yang belum tervonis.** Kelasnya report buffer HID tidak di-zero saat
   alokasi, sehingga report khusus bisa membocorkan memori kernel.
   Tetapi config acuan memuat `CONFIG_INIT_ON_ALLOC_DEFAULT_ON=y`, yang
   secara prinsip men-zero-kan alokasi slab (termasuk `kmalloc` report
   buffer) kecuali dimatikan cmdline bootloader. Apakah leak benar-benar
   hidup di build ini **belum terbukti** (§3.3); status rentan versi tetap,
   dampak leak di acuan ini diturunkan jadi "belum vonis", bukan "pasti".
4. **Aktivasi USB host di recovery: rantai lengkap ada dan sebagian besar
   digerakkan hardware, bukan init — tetapi satu gerbang perangkat tetap
   belum terbukti.** DTB: `usb0@0x11200000` `dr_mode="otg"` +
   `usb-role-switch`, `extcon_usb` `status="okay"`, TCPC
   `mediatek,usb_type_c`. DTBO lokal memuat node `tran_otg`
   (`compatible="tran,otg_fun"`, `support_otg_dcp`) yang tidak ada di DTB
   dasar. `modules.load.recovery` (189 modul) memuat seluruh rantai:
   `phy-mtk-tphy.ko`, `musb_hdrc.ko`, `musb_main.ko`, `extcon-mtk-usb.ko`,
   `tran_otg.ko`, `tcpc_class.ko`, `tcpc_mt6360.ko`, charger stack.
   `extcon-mtk-usb.ko` mengimpor `usb_role_switch_set_role`,
   `tran_get_otg_enable`, `tran_otg_enable_vbus` dan memuat string
   `switch role to host`, `otg plug in,turn on vbus!`.
   Gerbangnya: `tran_otg_enable` (`.bss`, default 0) hanya ditulis 1 oleh
   `tran_otg_probe` bila boot mode dari `atag,boot` ≠ 0, atau oleh sysfs
   `OTG_CTL` yang **tidak ditulis init recovery mana pun** (grep `.rc`
   nol hasil untuk otg/vbus/host). Nilai boot mode persis saat recovery
   tidak ada di bahan — itu pertanyaan perangkat (§4, §7).
5. **Reachability dua-duanya = satu gerbang yang sama.** Bila host tidak
   menyala di recovery, HID/UVC tidak terjangkau sama sekali (jalur gadget
   FunctionFS tidak menyentuh parser HID/UVC host). Bila host menyala,
   keduanya terjangkau plug-and-parse tanpa persetujuan UI: UVC di probe
   descriptor, HID di probe + report. Tidak ada gerbang menu/signature
   di antara colok dan parser kelas.
6. **Primer ≠ offset.** Primer (bug kelas tulis/leak di kernel recovery,
   pra-signature) nyata secara versi+config untuk UVC, bersyarat untuk
   HID. Offset (mengubahnya jadi tulis partisi internal/unbrick) tidak
   terbukti: tidak ada rantai eksploitasi untuk build ini, hardening
   acuan berat (CFI, shadow call stack, PAC/BTI config, KASLR,
   `STRICT_KERNEL_RWX`, SLAB freelist hardened, UBSAN trap), dan konteks
   recovery tidak memberi userspace bebas untuk tahap lanjut.
   Peluang unbrick gratis **tidak dinaikkan** oleh laporan ini;
   penilaian brutal12/13/14 tetap berlaku.

## 1. Bahan dan hash (diverifikasi ulang sesi ini)

Bahan yang sama dengan brutal14, diekstrak statis ulang sesi ini; semua
hash cocok persis dengan catatan brutal14 §1, jadi acuan tidak bergeser.

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `bootv612_137_q506.img` | 41.943.040 | `d5aec591b6feb410cfcde31186a50b7f1b8ac38fbe4d6d7f842b0729a5bf2845` |
| Image kernel hasil dekompresi statis | 46.848.116 | `141f88275562c16fa98bdb8567860dc417c4983186db626738fa0059916abe91` |
| config tertanam IKCFG | 181.302 | `2e00daafa1914404bfe54c6172a58c133eb990134b8702572485090919fc82d0` |
| `vendor_boot_141_inys.img` | 67.108.864 | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| cpio ramdisk hasil dekompresi | 61.816.576 | `8eb0765e483c44bc3854ecfc5bc39577b45cdf316ac486b76859e2d99eadb55c` |
| DTB vendor_boot (container 191.487 B) | 191.487 | `27b75872edc8bbc71497014beabdf558261b7a7512e937e39dfe4632a76e3277` |
| `dtbo_a_128_w7xl.img` / `dtbo_b_129_6ygo.img` | 8.388.608 | `501f6dfe8d55af77…` / `be529bf58dfb5c67…` (prefix) |

String versi kernel di Image `0x212aff8`:
`Linux version 5.10.209-android12-9-00021-g591df1b05194-ab12385099`,
build 2 Sep 2024. `IKCFG_ST` `0x1a34220`, `IKCFG_ED` `0x1a3dc7f`.
Build ramdisk: `ro.build.display.id=P661N-H334IJKL-T-GL-250106V571`,
`ro.build.version.security_patch=2025-01-05` (`prop.default`).
Modul kunci (ukuran, sha256, vermagic semuanya
`5.10.209-android12-9+ SMP preempt mod_unload modversions aarch64`):

| Modul | Ukuran | sha256 |
|---|---:|---|
| `musb_hdrc.ko` | 739.168 | `6ad794a1a813e58c1149f42ce2a7e85a2f5d7ae99b8521c823985070fd9861de` |
| `tran_otg.ko` | 54.040 | `48b453f86254c9b85748fc8cc7952464223eb4cecf2b350056bfc84d10b1bd4c` |
| `extcon-mtk-usb.ko` | 39.400 | `f8d3d382ffe567ff85c87ea4c8fa76e0378ab038f2d3d649ac9c9b8beeb68f11` |
| `musb_main.ko` | 13.632 | `aa96d3b834847d197f6e00404ff8be09a50ac6ecef05c0334b3dbb11b6d0299f` |

Offset di laporan ini = offset file Image hasil dekompresi untuk kernel,
offset `.text` modul untuk modul, kecuali disebut lain.

## 2. CVE-2024-53104 — UVC OOB write

### 2.1 Primer publik

- Judul fix upstream: "media: uvcvideo: Skip parsing frames of type
  UVC_VS_UNDEFINED in uvc_parse_format". Frame tipe `UVC_VS_UNDEFINED`
  tidak diperhitungkan saat menghitung ukuran buffer frame di
  `uvc_parse_streaming`, sehingga penulisan frame berikutnya bisa keluar
  batas buffer (CWE-787). File yang disentuh fix:
  `drivers/media/usb/uvc/uvc_driver.c`, dibangun oleh
  `CONFIG_USB_VIDEO_CLASS`.
- Rentang rentan: 2.6.26 sampai sebelum fix per cabang; cabang 5.10 fix
  di **5.10.230**. Commit mainline `ecf2b43018da`, commit cabang 5.10
  `faff5bbb2762` (dyad kernel CNA). URL primer yang muncul di hasil
  pencarian sesi ini:
  `https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ecf2b43018da9579842c774b7f35dbe11b5c38dd`
- Android: ditambal di bulletin Februari 2025, SPL fix **2025-02-05**
  (A-378455392 menurut ringkasan publik). Masuk CISA KEV 5 Feb 2025
  ("physical escalation of privilege"). Dilaporkan sebagai bagian rantai
  eksploitasi Android yang ditemukan Amnesty International (bersama
  CVE-2024-50302 dan CVE-2024-53197) — laporan sekunder
  (BleepingComputer/The Hacker News, Mar 2025), bukan bukti untuk
  perangkat ini.

### 2.2 Vs acuan

- `CONFIG_USB_VIDEO_CLASS=y`, `CONFIG_MEDIA_USB_SUPPORT=y`,
  `CONFIG_MEDIA_SUPPORT=y`, `CONFIG_VIDEO_DEV=y` — built-in, bukan modul;
  tidak ada langkah autoload yang bisa gagal/menahan.
- Bukti string Image: `uvcvideo` `0x20321ad` (dan beberapa kemunculan
  berikutnya), `UVC non compliance` `0x204f69e`/`0x20a2c37`/`0x20b9341`.
  Path `drivers/media/usb/uvc/uvc_driver.c` tidak muncul sebagai string
  (wajar; path sumber tidak selalu tertanam), jadi bukti keberadaan
  bertumpu config + string driver, bukan path.
- Versi 5.10.209 < 5.10.230 dan SPL 2025-01-05 < 2025-02-05: dua jalur
  perbandingan sama-sama di bawah fix. Build kernel Sep 2024 juga
  mendahului commit fix Nov 2024, jadi backport diam-diam sebelum build
  tidak mungkin untuk commit itu; backport sesudahnya akan menaikkan SPL
  atau versi — tidak terlihat di acuan. Keyakinan rentan: **tinggi**.
- Reachability: parser descriptor UVC jalan di probe interface kelas
  video saat enumerasi host. Tidak butuh buka device node, tidak butuh
  streaming, tidak butuh menu recovery. Syarat satu-satunya: mode host
  menyala dan perangkat mempersembahkan interface UVC (§4).
- Dampak yang terbukti publik: OOB write di konteks probe kernel.
  Mengubahnya jadi kontrol eksekusi/tulis partisi di build ini tidak
  terbukti dan terhalang hardening brutal14 §2.4. `INIT_ON_ALLOC` tidak
  memitigasi OOB write ini.

**Vonis UVC: primer nyata (kelas tulis, plug-and-parse), bersyarat
aktivasi host; offset unbrick tidak terbukti.**

## 3. CVE-2024-50302 — HID info-leak

### 3.1 Primer publik

- Judul fix upstream: "HID: core: zero-initialize the report buffer".
  Report buffer dipakai banyak driver dengan cara berbeda; tanpa
  zero-initialize, report khusus bisa membocorkan memori kernel
  (CWE-908, use of uninitialized resource). File yang disentuh fix:
  `drivers/hid/hid-core.c`, dibangun oleh `CONFIG_HID`.
- Rentang rentan: sejak 3.12 sampai sebelum fix per cabang; cabang 5.10
  fix di **5.10.230**, commit cabang `d7dc68d82ab3`, commit mainline
  `177f25d1292c`. URL primer dari hasil pencarian sesi ini:
  `https://git.kernel.org/stable/c/177f25d1292c7e16e1199b39c85480f7f8815552`
- Android: ditambal di bulletin Maret 2025, SPL fix **2025-03-05**
  (A-380395346 menurut ringkasan publik); Google menyatakan eksploitasi
  terbatas/targeted. Masuk CISA KEV 4 Mar 2025. Rantai Amnesty yang sama
  dengan §2.1 (sekunder).

### 3.2 Vs acuan

- `CONFIG_HID=y`, `CONFIG_USB_HID=y`, `CONFIG_HID_GENERIC=y`,
  `CONFIG_HIDRAW=y`, `CONFIG_INPUT_EVDEV=y` — built-in.
- Bukti string Image: `drivers/hid/hid-core.c` `0x2049824`,
  `drivers/hid/usbhid/hid-core.c` `0x20583fb`, `hid-generic` `0x2039d70`,
  `parsing report descriptor failed` `0x2050442`.
- Versi 5.10.209 < 5.10.230, SPL 2025-01-05 < 2025-03-05, build Sep 2024
  mendahului commit fix Okt 2024. Status rentan versi: **tinggi**.
- Reachability: butuh mode host + perangkat HID yang bind ke usbhid +
  report yang memicu jalur leak. Di recovery tidak ada userspace pembaca
  hidraw; penerima leak yang relevan adalah perangkat itu sendiri
  (report yang dikirim balik kernel) atau event evdev ke UI recovery.
  Leak sendirian tidak menulis apa pun; nilai praktisnya dalam rantai
  publik adalah membantu eksploitasi bug tulis pendamping (mis. UVC).

### 3.3 Mitigasi lokal yang belum tervonis: INIT_ON_ALLOC

Config acuan: `CONFIG_INIT_ON_ALLOC_DEFAULT_ON=y`,
`CONFIG_INIT_ON_FREE_DEFAULT_ON` tidak set, cmdline tertanam tidak memuat
`init_on_alloc=0`, bootargs DTB dasar juga tidak. Bila init_on_alloc
benar-benar aktif saat runtime, alokasi `kmalloc` report buffer sudah
ter-zero oleh allocator dan leak alokasi-pertama tertutup — fix upstream
jadi redundan di build ini. Yang belum diketahui dari bahan:

1. Cmdline final dari bootloader (LK bisa menambah `init_on_alloc=0`
   demi performa; tidak ada di bahan).
2. Apakah jalur leak persisnya alokasi-pertama atau pemakaian ulang
   buffer yang sama antar-report/driver (zero saat alokasi tidak menutup
   sisa isi pemakaian sebelumnya dalam alokasi yang sama).
3. Perangkat Android pada rantai Amnesty bisa beda config/cmdline;
   eksploitasi di sana tidak membuktikan leak hidup di acuan ini.

Karena itu vonis HID diturunkan satu tingkat dari brutal14: bukan
"leak publik nyata di acuan ini", melainkan "rentan versi, leak di
build ini belum vonis karena mitigasi allocator potensial".

**Vonis HID: primer leak bersyarat host + bersyarat mitigasi
init_on_alloc; bukan jalur tulis; offset unbrick tidak terbukti.**

## 4. Aktivasi USB host di recovery

### 4.1 Yang terbukti ada

- **DTB dasar** (dekompilasi `dtc` sesi ini): `usb0@0x11200000`
  `compatible="mediatek,mt6833-usb20"`, `dr_mode="otg"`,
  `usb-role-switch`, `mode=<0x02>`, `multipoint=<0x01>`;
  `extcon_usb` `compatible="mediatek,extcon-usb"`, `status="okay"`,
  `tcpc="type_c_port0"`, endpoint terhubung ke usb0;
  `usb_type_c@4e` `compatible="mediatek,usb_type_c"`,
  interrupt `usbid_evt`; regulator `usb-otg-vbus` di bawah mt6360 chg.
- **DTBO lokal** (kedua slot, 1 entry, 48.196 B): node `tran_otg`
  `compatible="tran,otg_fun"`, pinctrl `otg_gpio_low/high`,
  `meta_gpio_low/high`, properti `support_otg_dcp`; node `tran_battery`
  `compatible="tran,chg_fun"`. Node `tran,otg_fun` **tidak ada di DTB
  dasar** — tanpa DTBO yang cocok, `tran_otg_probe` tidak bind.
  Kesesuaian DTBO lokal dengan unit brick tidak diketahui (§7).
- **Modul recovery**: 189 entri `modules.load.recovery` memuat
  `phy-generic.ko`, `phy-mtk-tphy.ko`, `musb_hdrc.ko`, `musb_main.ko`,
  `extcon-mtk-usb.ko`, `tran_otg.ko`, `tcpc_class.ko`, `tcpc_mt6360.ko`,
  `rt_pd_manager.ko`, `mt6360-core.ko`, `mt6360_pmu_chg.ko`,
  `charger_class.ko`, `tran_chg.ko`, `mtk_charger_framework.ko`.
  Jadi rantai TCPC → extcon → role switch → musb host + VBUS charger
  semuanya dimuat di recovery, bukan hanya di Android normal.
- **extcon**: simbol `mtk_usb_extcon_probe`, `mtk_usb_extcon_update_role`,
  `mtk_usb_idpin_handle`, `extcon_otg_notifier`,
  `mtk_extcon_tcpc_notifier`; impor `usb_role_switch_set_role`,
  `tran_get_otg_enable`, `tran_otg_enable_vbus`, `tran_set_otg_plug_in`,
  `register_tcp_dev_notifier`, `tcpm_inquire_remote_cc`; string
  `switch role to host`, `otg plug in,turn on vbus!`,
  `otg plug out,turn off vbus!`, `otg enabled,turn on vbus when boot on!`,
  `otg disabled now,wait turn on otg setting!`,
  `otg plug in,wait turn on otg setting!`.
- **musb**: dual-role terbukti simbol host+gadget (brutal14 §2.3);
  impor `usb_role_switch_register`, `extcon_get_state`,
  `devm_extcon_register_notifier` — musb mendengarkan extcon/role switch.
- **Prop**: `ro.vendor.tran.sw_otg_support=1`,
  `ro.vendor.tran.otg_lpo_support=1`,
  `ro.vendor.tran.sw_aiotg_support=1`, `persist.sys.usb.config=none`.
- **fstab**: `/devices/platform/mt_usb* auto vfat defaults
  voldmanaged=usbotg:auto,encryptable=userdata` (recovery.fstab dan
  fstab.mt6833) — jalur storage OTG memang direncanakan muncul sebagai
  `usbotg`, konsisten brutal13/14.

### 4.2 Gerbang tran_otg_enable (temuan baru sesi ini)

- `tran_otg_enable` adalah `int` di `.bss+0x40` `tran_otg.ko` →
  nilai awal **0**. `tran_get_otg_enable` (`.text+0x938`, 20 B) hanya
  membaca variabel itu.
- Penulisnya (relokasi `.bss+0x40` + disassembly capstone):
  `tran_otg_probe`, `tran_otg_enable_vbus`, `otg_work_func`,
  `store_OTG_CTL` (sysfs `OTG_CTL`, nilai sah 0–2).
- Di `tran_otg_probe`: boot mode dibaca dari properti `atag,boot` node
  `/chosen` (`of_find_node_opts_by_path` + `of_get_property`, kata
  ketiga disimpan ke `info+0x26c`, string log `chg_commn boot mode = %d`).
  Bila boot mode ≠ 0: `tran_otg_enable=1` ditulis
  (`.text+0x14f4` `mov w9,#1`; `.text+0x14fc` `str w9,[x8]`) dan miscdev
  `otg_ftm` didaftarkan (string `otg ftm init`). Bila boot mode = 0,
  enable tetap 0 sampai sysfs `OTG_CTL` ditulis userspace.
- **Init recovery tidak menulisnya.** Grep seluruh `.rc` ramdisk untuk
  otg/vbus/host/role: nol hasil. `init.recovery.mt6833.rc` hanya
  `sys.usb.configfs=1`, `sys.usb.controller="musb-hdrc"`,
  `sys.usb.ffs.aio_compat=1`, tulis `cmode 2` ke UDC, `start adbd`.
  `system/etc/init/hw/init.rc` hanya membangun gadget configfs
  `ffs.adb`+`ffs.fastboot` (VID `0x18D1`, PID sideload/adb `0xD001`,
  fastboot `0x4EE0`) dan mengikat UDC saat `sys.usb.config` =
  sideload/adb/fastboot. Tidak ada service OTG/vold penuh di ramdisk
  yang menulis `OTG_CTL` (tidak ditemukan binary vold/otg di bahan).

### 4.3 Vonis aktivasi

Rantai host **lengkap dan sebagian besar hardware-driven** (TCPC/CC atau
ID pin → extcon → role switch → musb host; VBUS lewat
`tran_otg_enable_vbus`/charger), dan semua modulnya dimuat di recovery.
Satu-satunya gerbang perangkat lunak yang ditemukan adalah
`tran_otg_enable`, dan probe sendiri menyalakannya untuk boot mode
non-normal. Recovery adalah boot mode non-normal secara konsep, jadi
**dugaan kuat host bisa menyala di recovery tanpa bantuan init** —
tetapi nilai boot mode persis yang ditulis bootloader untuk recovery
unit ini, keberhasilan probe tiap modul, perilaku TCPC terhadap kabel/
perangkat tertentu, dan konflik peran saat gadget FunctionFS terikat
(sideload/adb aktif) **tidak terbukti dari bahan**. Tanpa uji perangkat
(yang dilarang di tugas ini), aktivasi tetap "kandidat kuat bersyarat",
naik satu tingkat dari brutal14 ("belum terbukti, bukti pendukung prop+
modul") karena sekarang mekanismenya terpetakan sampai variabel gerbang
dan penulisnya, tetapi belum jadi "terbukti menyala".

Catatan arah: bila perangkat dicolok saat gadget sideload/adb sedang
terikat ke UDC yang sama, role switch harus melepas gadget dulu;
perilaku persisnya di musb vendor ini belum dibedah. Keadaan menu
recovery diam (belum masuk sideload) adalah jendela host paling bersih
secara teori — tetap teori.

## 5. Reachability gabungan

| # | Kandidat | Syarat colok | Parser pertama | Pra-signature | Vonis |
|---|---|---|---|---|---|
| 1 | UVC CVE-2024-53104 | Host menyala + interface UVC | `uvc_parse_streaming/format` saat probe | Ya, enumerasi | **Primer tulis terkuat**; offset tidak terbukti |
| 2 | HID CVE-2024-50302 | Host menyala + usbhid bind + report khusus | Report buffer HID core | Ya, sesudah probe | Primer leak bersyarat host + init_on_alloc belum vonis |
| 3 | USB storage/UAS (konteks) | Host menyala | SCSI inquiry → partisi → VFAT `usbotg` | Ya | Sudah divonis brutal14; gerbang host yang sama |
| 4 | Gadget FunctionFS | PC sebagai host | musb gadget + FunctionFS → minadbd | Pra-auth minadbd | Pasti terjangkau; tidak menyentuh HID/UVC host |

Urutan taint bila host menyala: CC/ID terdeteksi TCPC/extcon → VBUS +
role host → enumerasi USB core (descriptor device/config/interface) →
driver kelas bind otomatis tanpa persetujuan UI → parser UVC/HID.
Tidak ada gerbang menu, signature, atau auth di rantai itu. Sebaliknya
bila `tran_otg_enable` tetap 0 (boot mode terbaca 0 / probe gagal /
DTBO tidak cocok), seluruh baris 1–3 mati dan yang tersisa hanya
gadget baris 4.

## 6. Primer/offset dan peluang

- **Primer**: UVC = bug tulis plug-and-parse di kernel recovery,
  rentan versi+config keyakinan tinggi, satu gerbang aktivasi host.
  HID = bug leak rentan versi, dampak di build ini belum vonis karena
  `INIT_ON_ALLOC_DEFAULT_ON=y`. Keduanya pernah dirantai di perangkat
  Android lain menurut laporan publik sekunder; itu menaikkan
  plausibilitas kelas, bukan bukti untuk build/perangkat ini.
- **Offset**: lompatan OOB-write/leak → kontrol kernel → tulis partisi
  internal → unbrick tidak terbukti satu langkah pun untuk acuan ini.
  Hardening (CFI_CLANG non-permissive, SHADOW_CALL_STACK,
  ARM64_PTR_AUTH/BTI config, RANDOMIZE_BASE, STRICT_KERNEL_RWX,
  SLAB_FREELIST_HARDENED, HARDENED_USERCOPY, UBSAN_TRAP, SELinux)
  menaikkan biaya rantai; konteks recovery tanpa shell/userspace bebas
  menutup tahap lanjut yang biasa dipakai sesudah kernel compromise
  parsial. Tidak ada PoC, tidak ada crash yang direproduksi.
- Peluang unbrick gratis **tidak berubah** dari brutal12/13/14
  (±0,1–1,8%, tengah ±0,5%, penilaian bersyarat). Brutal16 menaikkan
  status aktivasi host dari "belum terbukti" menjadi "mekanisme
  terpetakan, dugaan kuat, satu gerbang perangkat tersisa" dan
  menamai UVC sebagai primer kelas tulis terkuat di permukaan USB —
  tanpa menambah jalur hidup terbukti.

## 7. Cakupan 99% dan pengecualian eksplisit

Klaim yang sah: **99% permukaan HID/UVC + aktivasi host yang
dienumerasi di laporan ini** — status CVE vs versi/SPL/config acuan,
bukti string/offset, rantai DTB/DTBO/modul/init/extcon/tran_otg sampai
variabel gerbangnya — sudah dipetakan dengan bukti hash/offset/simbol.
Itu **bukan** 99% kernel, bukan 99% bebas bug, dan bukan 99% state unit.

Pengecualian eksplisit:

1. **Tidak ada uji perangkat/PoC.** Host menyala atau tidak di recovery
   unit brick, nilai boot mode `atag,boot` untuk recovery, keberhasilan
   probe modul, dan perilaku TCPC/kabel persis tidak diuji. Ini gerbang
   terbesar yang tersisa untuk kedua CVE.
2. **Backport per-CVE tidak dibuktikan per baris.** Status rentan dari
   versi 5.10.209 < 5.10.230 + SPL 2025-01-05 + tanggal build mendahului
   commit fix. Fungsi `uvc_parse_format`/`hid_alloc_report_buf` di Image
   tidak didisassembly satu per satu (Image tanpa tabel simbol fungsi
   yang diekstrak sesi ini).
3. **Mitigasi `INIT_ON_ALLOC_DEFAULT_ON=y` untuk HID belum tervonis**:
   cmdline final bootloader, jalur leak persis (alokasi-pertama vs
   pakai-ulang buffer), dan keadaan runtime allocator tidak diketahui.
4. **DTBO lokal belum tentu DTBO unit.** Node `tran,otg_fun` hanya ada
   di DTBO lokal; build/slot/state unit brick bisa beda, termasuk
   kernel/SPL unit bisa lebih baru dari acuan v612/V571.
5. **Modul vendor belum diaudit dalam.** `tran_otg.ko` dibedah sampai
   gerbang enable + probe; `extcon-mtk-usb.ko`/`musb_hdrc.ko`/TCPC hanya
   simbol, impor, dan string kunci. Logika penuh role switch, konflik
   gadget-vs-host, dan VBUS tidak divonis baris-per-baris.
6. **Sumber Android/Amnesty bersifat sekunder** di laporan ini
   (ringkasan publik bulletin + laporan media); yang primer dan dibuka
   adalah commit upstream kernel + bahan lokal. SPL fix per bulletin
   dicatat apa adanya dengan label itu.
7. **Rantai eksploitasi tidak dinilai.** Laporan ini berhenti di
   primer/offset; tidak ada penilaian kelayakan eksploitasi UVC/HID di
   build ini, dan tidak ada langkah menuju PoC.
8. Peluang unbrick gratis tidak berubah (§6). Vonis brutal10/13/14
   ("tidak ada jalur recovery yang membuka BROM/SLA/tulis bebas")
   **bertahan** sesudah HID/UVC dan aktivasi host dibedah.

## 8. Kesimpulan untuk ledger

- CVE-2024-53104 (UVC): rentan versi/SPL/config keyakinan tinggi,
  primer tulis plug-and-parse saat probe, bersyarat satu gerbang
  aktivasi host. Kandidat USB terkuat sejauh ini, tetap bukan unbrick.
- CVE-2024-50302 (HID): rentan versi/SPL/config, primer leak
  bersyarat host, dampak di build ini belum vonis karena
  `INIT_ON_ALLOC_DEFAULT_ON=y`. Turun satu tingkat dari brutal14.
- Aktivasi host recovery: rantai TCPC→extcon→role switch→musb+VBUS
  lengkap di DTB/DTBO/`modules.load.recovery`; gerbang tunggal
  `tran_otg_enable` ditulis 1 oleh probe untuk boot mode non-normal
  dan tidak ditulis init recovery. Dugaan kuat bisa menyala di
  recovery, bukti perangkat tetap pengecualian nomor satu.
