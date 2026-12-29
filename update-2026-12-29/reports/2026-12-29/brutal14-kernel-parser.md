# Brutal14 — Kernel boot P661N: parser FAT/exFAT/FUSE/MMC/USB/HID terjangkau recovery/SD

Tanggal bedah: 29 Des 2026. Offline, analisis statis bahan lokal + cek CVE publik.
**Tidak ada eksekusi binary perangkat, tidak ada flash, tidak ada sentuh HP,
tidak ada kirim pesan.** Unit brick anonim; tidak ada identitas pemilik/unit.
Titik berangkat: `brutal13-recovery-dalam.md` §5.1/§10.1 — parser filesystem SD
sesungguhnya ada di kernel built-in boot image, yang waktu itu tidak ada di bahan.
Brutal14 menutup lubang itu: boot image acuan lokal ditemukan dan dibedah.

## 0. Vonis ringkas

1. **Kernel acuan ditemukan dan terikat ke vendor_boot acuan brutal13.**
   Boot stok lokal memuat kernel gzip; sesudah dekompresi statis:
   `Linux version 5.10.209-android12-9-00021-g591df1b05194-ab12385099`,
   build 2 Sep 2024. Modul vendor di ramdisk recovery acuan
   (`mtk-mmc.ko`, `musb_hdrc.ko`, `sd_tray.ko`, `mtk-kpd.ko`) semuanya
   `vermagic=5.10.209-android12-9+ SMP preempt mod_unload modversions aarch64`.
   Jadi pasangan boot↔vendor_boot ini konsisten satu rilis GKI, bukan tebakan.
2. **Semua parser yang ditanyakan built-in (`=y`), bukan modul:**
   `CONFIG_VFAT_FS=y`, `CONFIG_EXFAT_FS=y`, `CONFIG_FUSE_FS=y`,
   `CONFIG_MMC=y` + `CONFIG_MMC_BLOCK=y`, `CONFIG_USB_STORAGE=y`,
   `CONFIG_USB_UAS=y`, `CONFIG_USB_HID=y` + `CONFIG_HID_GENERIC=y`,
   `CONFIG_EFI_PARTITION=y` + `CONFIG_MSDOS_PARTITION=y`.
   Config tertanam (`IKCFG_ST`) berhasil diekstrak utuh dari Image, jadi ini
   bukti config build nyata, bukan dugaan dari nama file.
3. **Taint SD pra-signature sekarang terpetakan sampai kernel:** kartu SD
   mengendalikan respons MMC (CID/CSD/SCR), tabel partisi GPT/MBR, superblock
   dan direktori exFAT/VFAT, lalu nama file picker — semuanya diparse kernel
   **sebelum** whole-file signature paket diverifikasi (urutan brutal13 §6).
   Ini permukaan pra-auth terbesar yang tersisa, lebih besar dari userspace.
4. **Kernel ini tua terhadap CVE parser publik.** 5.10.209 (Sep 2024) berada
   di bawah versi fix upstream untuk beberapa CVE kelas parser yang relevan
   dan terjangkau SD/USB secara prinsip, antara lain exFAT double-free
   CVE-2025-38206 (fix 5.10.239), HID info-leak CVE-2024-50302 (fix 5.10.230,
   SPL Android 2025-03-05; acuan SPL 2025-01-05), UVC CVE-2024-53104
   (fix 5.10.230), FUSE CVE-2026-100047 (fix 5.10.275), dan GPT parser
   CVE-2026-143295 (fix 5.10.276). Detail + kualitas sumber di §6.
   **Ada CVE ≠ ada eksploitasi unbrick.** Tidak ada PoC yang diuji, tidak ada
   bukti crash/leak/double-free bisa diubah jadi tulis partisi di recovery ini.
5. **USB host/OTG di recovery belum terbukti menyala.** Driver host ada
   (`musb_hdrc.ko` memuat host+gadget, `tran_otg.ko` ada di
   `modules.load.recovery`, prop `ro.vendor.tran.sw_otg_support=1`), tetapi
   init recovery mengonfigurasi gadget FunctionFS (peripheral) secara default.
   Apakah mode host benar-benar aktif saat recovery menunggu menu — dan
   apakah USB-OTG muncul di picker — tetap belum terbukti (pengecualian §8).
   Jalur USB yang **pasti** terjangkau adalah gadget: host PC → musb gadget →
   FunctionFS → minadbd (sudah dibedah brutal13).
6. **Tidak ditemukan bypass baru.** Brutal14 mengubah status lubang kernel
   dari "tidak ada di bahan" menjadi "terpetakan: parser ada, built-in,
   taint pra-signature nyata, beberapa CVE publik di atas versi ini,
   eksploitasi ke unbrick tidak terbukti". Peluang unbrick gratis tidak
   dinaikkan oleh laporan ini; penilaian brutal12/13 tetap berlaku.

## 1. Bahan dan hash

Boot acuan dipilih dari bahan lokal: `bootv612_137_q506.img` (stok; salinan
identik ditemukan di tiga lokasi workspace lain dengan hash sama).
Boot slot lain lokal (`boot_b_136_tbwu.img`) **ditolak sebagai acuan**:
kernelnya `5.10.272-v1llhaze!-Sheena` custom, bukan stok.

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `bootv612_137_q506.img` (boot header v4) | 41.943.040 | `d5aec591b6feb410cfcde31186a50b7f1b8ac38fbe4d6d7f842b0729a5bf2845` |
| kernel terkompresi (gzip, offset `0x1000`) | 19.612.717 | `1b6f5d53a12bff14d890efbc5268feb6781212de983d76bdb06a208917e7e92b` |
| Image hasil dekompresi statis | 46.848.116 | `141f88275562c16fa98bdb8567860dc417c4983186db626738fa0059916abe91` |
| config tertanam hasil ekstrak IKCFG | 181.302 | `2e00daafa1914404bfe54c6172a58c133eb990134b8702572485090919fc82d0` |
| `vendor_boot_141_inys.img` (acuan brutal13) | 67.108.864 | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| ramdisk vendor LZ4-legacy | 24.367.067 | `8e572b097d6d38d12dca8c6df7e821236c05f529b0a8a93da7cbfd14bfa55a44` |
| cpio hasil dekompresi (689 entri) | 61.816.576 | `8eb0765e483c44bc3854ecfc5bc39577b45cdf316ac486b76859e2d99eadb55c` |

Header boot v4: `kernel_size=19612717`, `ramdisk_size=1380092`,
`header_size=1584`, `header_version=4`, os_version terdekode Android 12.0.0,
patch level header 2024-11, signature size 4096. Ramdisk boot sendiri tidak
dibedah di sini (recovery ada di vendor_boot, brutal13).

Offset di laporan ini = offset file Image hasil dekompresi, kecuali disebut
lain. String versi kernel di Image `0x212aff8`:
`Linux version 5.10.209-android12-9-00021-g591df1b05194-ab12385099
(build-user@build-host) (Android (7284624, based on r416183b) clang version
12.0.5 ...) #1 SMP PREEMPT Mon Sep 2 13:26:35 UTC 2024`.
`IKCFG_ST` di `0x1a34220`, `IKCFG_ED` di `0x1a3dc7f`.
Config: 5.360 entri tercatat, 1.858 `=y`, **0 `=m`** — semua yang built-in
memang menyatu di Image; modul vendor (197 `.ko` di ramdisk) adalah modul
out-of-tree GKI yang dimuat init, bukan hasil config ini.
`CONFIG_CMDLINE="stack_depot_disable=on kasan.stacktrace=off
kvm-arm.mode=protected cgroup_disable=pressure cgroup.memory=nokmem"`,
`CONFIG_LOCALVERSION=""`, `CONFIG_LOCALVERSION_AUTO=y`.

Ikatan pasangan boot↔vendor_boot: vermagic modul recovery acuan persis
`5.10.209-android12-9+` (lihat §0.1), dan `modules.load.recovery` memuat
189 modul termasuk `phy-mtk-tphy.ko`, `musb_hdrc.ko`, `musb_main.ko`,
`mtk-mmc-autok.ko`, `mtk-mmc-dbg.ko`, `mtk-mmc.ko`, `sd_tray.ko`,
`mtk-pmic-keys.ko`, `mtk-kpd.ko`, `extcon-mtk-usb.ko`, `tran_otg.ko`.
Catatan jujur: boot acuan berlabel v612 dan vendor_boot acuan build V571
(brutal13); yang terbukti sama adalah rilis kernel GKI-nya. Build persis
unit brick bisa beda (§8).

## 2. Peta parser: config + bukti string

### 2.1 Filesystem

| Parser | Config | Bukti string di Image |
|---|---|---|
| FAT/VFAT/MSDOS | `FAT_FS=y MSDOS_FS=y VFAT_FS=y` | `fs/fat/inode.c` `0x20665bd`, `fs/fat/fatent.c` `0x2074b63`, `fs/fat/namei_vfat.c` `0x207bc2c`, `fs/fat/dir.c` `0x2082fbb`, `bogus number of reserved sectors` `0x20533be`, `invalid access to FAT bad cluster (entry 0x%08x)` `0x202f226` |
| exFAT | `EXFAT_FS=y`, iocharset `utf8` | `fs/exfat/inode.c` `0x20f4012`, `fs/exfat/dir.c` `0x205f5f6`, `fs/exfat/cache.c` `0x2042a8b`, `failed to recognize exfat type` `0x20fcc56`, `invalid access to exfat cache (entry 0x%08x)` `0x20e08ff` |
| FUSE | `FUSE_FS=y`, `CUSE` tidak set, `VIRTIO_FS=y` | `fs/fuse/dev.c` `0x203b2fc`, `fs/fuse/inode.c` `0x203b30a`, `fs/fuse/file.c` `0x2082fc8`, `fuse: init (API version %i.%i)` `0x20b619d`, string passthrough `0x20cb108`/`0x20e0954` |
| Lain built-in | `EXT4_FS=y F2FS_FS=y EROFS_FS=y OVERLAY_FS=y INCREMENTAL_FS=y` | — |
| Tidak ada | NTFS/NTFS3 tidak ada, `SQUASHFS` tidak set, ISO9660/UDF/HFS tidak tercatat `=y` | — |

Artinya mount SD di recovery hanya bisa mendarat di exFAT/VFAT (sesuai
helper userspace brutal13 §5.1: sdcard dicoba exFAT, USB-OTG dinyatakan
vfat). ext4/f2fs/erofs built-in melayani partisi internal
(metadata/userdata/tranfs/system), bukan SD picker; tidak ada jalur
userspace recovery yang me-mount SD sebagai ext4/f2fs/erofs yang terbukti.
NTFS di SD/USB tidak akan ter-mount oleh kernel ini.

### 2.2 Blok, partisi, MMC/SD

- Config: `MMC=y MMC_BLOCK=y MMC_SDHCI=y MMC_SDHCI_PLTFM=y`,
  `MMC_CQHCI` tidak set, `EFI_PARTITION=y MSDOS_PARTITION=y`,
  `PARTITION_ADVANCED` tidak set, `SCSI=y BLK_DEV_SD=y`.
- String: `drivers/mmc/core/sd.c` `0x20666da`,
  `drivers/mmc/core/block.c` `0x203b51c`, `drivers/mmc/core/core.c`
  `0x21097cb`, `drivers/mmc/core/sdio.c` `0x20f41ad`,
  `GPT:Alternate GPT header not at the end of the disk.` `0x2036c10`,
  `GPT:partition_entry_array_crc32 values don't match` (strings),
  `drivers/scsi/sd.c`, `drivers/scsi/scsi_scan.c` (strings).
- Host controller SD sesungguhnya **bukan** SDHCI generik: DTB vendor_boot
  memuat node `mmc@11230000` dan `mmc@11240000` (yang kedua persis path
  fstab `11240000.mmc*` untuk sdcard), dan drivernya modul vendor
  `mtk-mmc.ko` 210.120 B, sha256
  `86c7b47d15e132d6a8373deeec2f7c3ca40f229957430c6f307c9ba0ee24d817`,
  `description=MediaTek SD/MMC Card Driver`. Simbol terbukti antara lain
  `msdc_drv_probe`, `msdc_cmd_done`, `msdc_data_xfer_done`, `msdc_dma_setup`.
  `sd_tray.ko` 13.688 B, sha256
  `d0f62a541d32ada6e42880663dd5fe9e7b9eeb362d01977595cf368937fa6eea`,
  simbol `tran_get_sd_tray_insert_status`.
- Jadi rantai SD = modul vendor `mtk-mmc` (host, DMA, IRQ) + core MMC
  built-in (inisialisasi kartu SD/SDIO, parsing CID/CSD/SCR, block layer)
  + parser partisi GPT/MBR built-in + parser exFAT/VFAT built-in.
  `CONFIG_MMC_SDHCI=y` tidak berarti jalur SDHCI terpakai di perangkat ini;
  CVE khusus sdhci/dw_mmc host lain tidak otomatis relevan (§6).

### 2.3 USB: host, storage, HID, gadget

- Config host/class: `USB=y USB_STORAGE=y USB_UAS=y USB_HID=y HID=y
  HIDRAW=y HID_GENERIC=y` plus banyak HID vendor `=y` (Apple, Logitech,
  Microsoft, Sony, Nintendo, Wacom, multitouch, dll),
  `USB_VIDEO_CLASS=y` (UVC), `USB_ACM=y`, USB-net beberapa `=y`,
  `USB_XHCI_HCD=y USB_EHCI_HCD=y USB_DWC3=y` (generik GKI; bukan controller
  perangkat ini), `USB_MUSB_HDRC` **tidak set** di config GKI.
- Controller nyata = modul vendor `musb_hdrc.ko` 739.168 B, sha256
  `6ad794a1a813e58c1149f42ce2a7e85a2f5d7ae99b8521c823985070fd9861de`,
  `description=Inventra Dual-Role USB Controller Driver, v6.0`.
  Simbol host dan gadget dua-duanya ada: `musb_host_rx`,
  `musb_host_packet_rx`, `musb_gadget_setup`, `musb_gadget_queue`, dst.
  Pendukung: `musb_main.ko` 13.632 B, `phy-mtk-tphy.ko` 184.784 B,
  `extcon-mtk-usb.ko` 39.400 B, `tran_otg.ko` 54.040 B sha256
  `48b453f86254c9b85748fc8cc7952464223eb4cecf2b350056bfc84d10b1bd4c`
  (simbol `tran_get_otg_enable`, `tran_otg_enable_vbus`, string
  `fake_typec_otg_detect`, `drvvbus_high`).
- String built-in: `drivers/usb/storage/uas.c` `0x209dfc6`,
  `usb-storage` `0x203fea8`, `drivers/usb/core/hub.c`, `drivers/usb/core/hcd.c`
  (strings), `drivers/hid/hid-core.c` `0x2049824`,
  `drivers/hid/usbhid/hid-core.c` `0x20583fb`, `hid-generic` `0x2039d70`,
  `parsing report descriptor failed` (strings).
- Gadget: `USB_GADGET=y USB_CONFIGFS=y USB_F_FS=y USB_CONFIGFS_F_FS=y`
  dan fungsi lain `USB_F_HID=y USB_F_MASS_STORAGE=y USB_F_ACM=y` dst.
  String `functionfs` `0x204ec88`, `configfs-gadget` (strings).
  Init recovery hanya membuat `ffs.adb` + `ffs.fastboot` (brutal13);
  fungsi gadget lain ada di kernel tetapi tidak diaktifkan init acuan.
- Input: `INPUT_EVDEV=y INPUT_UINPUT=y KEYBOARD_GPIO=y`; modul recovery
  `mtk-kpd.ko` 25.888 B dan `mtk-pmic-keys.ko` 23.496 B untuk tombol fisik,
  `adaptive-ts.ko`/`chipone_icnl99xx.ko` untuk sentuh. Ini menutup
  pertanyaan brutal13 §8: keyboard HID USB **bisa** muncul sebagai
  `/dev/input/event*` bila mode host menyala dan driver HID bind — yang
  belum terbukti adalah mode host-nya di recovery, bukan drivernya.

### 2.4 Hardening build

Terbukti dari config: `CFI_CLANG=y` (+shadow, bukan permissive),
`SHADOW_CALL_STACK=y`, `ARM64_PTR_AUTH=y`, `ARM64_BTI=y`+`BTI_KERNEL`,
`STACKPROTECTOR_STRONG=y`, `HARDENED_USERCOPY=y` (tanpa fallback),
`SLAB_FREELIST_RANDOM=y`, `SLAB_FREELIST_HARDENED=y`,
`INIT_ON_ALLOC_DEFAULT_ON=y`, `INIT_STACK_ALL_ZERO=y`,
`RANDOMIZE_BASE=y` (KASLR), `RELOCATABLE=y`, `STRICT_KERNEL_RWX=y`,
`STRICT_MODULE_RWX=y`, `VMAP_STACK=y`, `UBSAN=y`+`UBSAN_TRAP=y`+
bounds, `KASAN=y` mode `KASAN_HW_TAGS` (MTE), `KFENCE=y`,
`SECURITY_SELINUX=y`, `LSM="lockdown,yama,loadpin,safesetid,integrity,selinux,smack,tomoyo,apparmor,bpf"`,
`KEXEC` tidak set, `PROC_KCORE` tidak set.
Catatan: config `=y` tidak membuktikan fitur hardware aktif (PAC/BTI/MTE
bergantung CPU; MTE pada kelas SoC ini diragukan aktif). `MODULE_SIG`
tidak set — tetapi pemuatan modul di recovery hanya oleh init dari ramdisk
bertanda tangan rantai boot; tidak ada jalur muat modul dari SD/USB yang
terbukti. `IO_URING=y BPF_SYSCALL=y USERFAULTFD=y` ada di kernel, tetapi
recovery tidak memberi shell/userspace bebas untuk memakainya (brutal13).

## 3. Rantai taint SD (pra-signature)

Urutan yang terbukti dari bahan gabungan brutal13+14:

1. Kartu dimasukkan / sudah terpasang saat recovery boot → `sd_tray` +
   `mtk-mmc` probe, core MMC inisialisasi: respons kartu (OCR/CID/CSD/SCR,
   status, data blok) adalah taint perangkat keras pertama. Parsernya
   core MMC built-in + modul vendor host.
2. Block layer membaca tabel partisi: parser GPT (`EFI_PARTITION`) dan
   MBR (`MSDOS_PARTITION`) built-in atas isi sektor awal kartu.
3. Menu SD dipilih manual (gerbang loan/anti-crack brutal13 tetap) →
   `EnsurePathMounted` → helper mencoba exFAT untuk sdcard device →
   parser superblock/direktori/bitmap/upcase exFAT, atau VFAT bila itu
   yang cocok. Mount terjadi sebelum picker, jauh sebelum signature.
4. Picker `opendir/readdir` → nama/jumlah entri dari direktori hasil parse
   kernel dirender ke UI (taint nama file brutal13 §5.2).
5. File `.zip`/`.map` dipilih → FUSE provider userspace → whole-file
   signature (brutal13 §6). Baru di sini gerbang kriptografi bekerja.

Kesimpulan: **seluruh langkah 1–4 adalah taint SD pra-signature di kernel.**
Tidak ada fsck FAT/exFAT userspace (brutal13 §5.1) yang menyaring sebelum
kernel; kernel adalah parser pertama dan satu-satunya untuk struktur SD.

## 4. Rantai taint USB

Dua arah yang harus dibedakan:

**A. Gadget (pasti terjangkau).** Host PC → `musb_hdrc` gadget →
FunctionFS built-in (`USB_F_FS`) → minadbd/recovery userspace.
Taint host: setup packet, bulk data ADB. Parser kernel di jalur ini:
musb gadget (modul vendor) + FunctionFS + configfs gadget.
Dispatcher/auth sesudahnya sudah divonis brutal13 §3. Tidak ada temuan
kernel baru yang membuka shell dari jalur ini.

**B. Host/OTG (driver ada, aktivasi di recovery belum terbukti).**
Bila mode host menyala: perangkat USB mengendalikan descriptor
device/config/interface/endpoint (parser USB core built-in), lalu driver
kelas bind otomatis tanpa persetujuan UI recovery: `usb-storage`/`uas`
(SCSI inquiry, kapasitas, lalu partisi GPT/MBR, lalu VFAT sesuai fstab
`usbotg` vfat), HID (report descriptor parser `hid-core`, report masuk
evdev), UVC, ACM, USB-net. Ini permukaan plug-and-parse klasik.
Bukti pendukung aktivasi: `tran_otg.ko` + `extcon-mtk-usb.ko` di
`modules.load.recovery`, prop `ro.vendor.tran.sw_otg_support=1`,
`ro.vendor.tran.otg_lpo_support=1`, fstab baris `mt_usb* ... usbotg`.
Bukti penahan: init recovery mengonfigurasi gadget FunctionFS dan
`sys.usb.controller="musb-hdrc"`; tidak ditemukan perintah init acuan yang
menyalakan host/VBUS di recovery; brutal13 mencatat kemunculan USB-OTG di
picker belum diketahui. Vonis: **kandidat taint bersyarat aktivasi host**,
bukan jalur terbukti.

## 5. FUSE kernel

`CONFIG_FUSE_FS=y`, string passthrough ada di Image (fitur FUSE passthrough
hadir di build ini), tetapi provider sideload userspace (brutal13 §4)
adalah server FUSE biasa satu file `package.zip`; tidak ada bukti ia
memakai passthrough/backing file. Taint ke parser FUSE kernel bersifat
tidak langsung: server adalah recovery/minadbd tepercaya yang menyusun
reply dari byte paket host/SD dengan batas yang sudah divonis brutal13
(block size 4096–4 MiB, header minimum, hash blok ekstra). Host/SD tidak
menulis reply FUSE mentah ke kernel. Jadi FUSE kernel bukan permukaan
taint langsung setara exFAT; CVE FUSE yang relevan pun umumnya butuh
server FUSE penyerang atau operasi tulis/copy tertentu (§6).

## 6. CVE kelas parser terhadap 5.10.209

Metode: hanya CVE yang (a) subsistemnya terbukti `=y`/modul di bahan,
(b) versi fix upstream 5.10 di atas 209 atau SPL fix di atas acuan, dan
(c) kelasnya parser/taint SD-USB. **Peringatan backport:** perbandingan
versi upstream bukan bukti mutlak untuk kernel Android GKI; vendor/Google
bisa backport tanpa naik nomor. Untuk CVE sesudah build Sep 2024 dan
sesudah SPL acuan 2025-01-05, ketiadaan fix adalah dugaan kuat, bukan
bukti disassembly per-CVE. Laporan ini tidak mengklaim eksploitasi.

| CVE | Kelas / subsistem | Fix upstream | Relevansi ke bahan | Vonis |
|---|---|---|---|---|
| CVE-2025-38206 | exFAT double-free jalur error mount (`delayed_free`/upcase) | 5.10.239 | `EXFAT_FS=y`; mount SD exFAT adalah jalur sah recovery; diterbitkan Jul 2025, sesudah SPL acuan | **Kandidat terkuat kelas SD**: parser mount pra-signature. Dampak terbukti publik = double-free; jadi tulis/unbrick tidak terbukti |
| CVE-2024-50013 | exFAT memory leak inisialisasi | 5.10.227 | `EXFAT_FS=y` | Leak saja; bukan jalur unbrick |
| CVE-2026-63808 | exFAT use-after-free `exfat_find_dir_entry` (klaim aggregator) | 5.10.260 (klaim aggregator) | `EXFAT_FS=y`, pencarian entri direktori | Dicatat **aggregator-only**, belum diverifikasi sumber primer; jangan jadikan vonis |
| CVE-2026-45915 | FAT parent link-count underflow saat rmdir di image korup | 5.10.252 (paket distro) | `VFAT_FS=y`, tetapi recovery picker tidak melakukan rmdir di SD | Reachability rendah di recovery |
| CVE-2025-40265 | VFAT `sb_min_blocksize` panic sektor 8 KiB | sesudah 209 | SD sektor tetap 512; USB-storage bisa melaporkan geometri lain | Reachability rendah/bersyarat perangkat |
| CVE-2024-50302 | HID core info-leak report buffer tak ter-zero | 5.10.230; Android SPL 2025-03-05 | `HID=y USB_HID=y`; acuan SPL 2025-01-05 di bawah fix; dilaporkan dieksploitasi terbatas di Android (bulletin Mar 2025) | Nyata sebagai leak, **bersyarat mode host USB** (§4B); leak saja bukan unbrick |
| CVE-2024-53104 | UVC frame parsing OOB write | 5.10.230 | `USB_VIDEO_CLASS=y` | Bersyarat host + perangkat UVC; di luar jalur SD/paket |
| CVE-2026-100047 | FUSE launder folio inode bad | 5.10.275 | `FUSE_FS=y` tetapi server tepercaya, operasi tulis FUSE di sideload terbatas | Reachability rendah (§5) |
| CVE-2026-143295 | GPT parser: entri LBA terbalik lolos validasi | 5.10.276 | `EFI_PARTITION=y`; tabel partisi SD/USB diparse sebelum mount | Kandidat parser pra-mount; dampak publik = partisi bogus/I-O di luar partisi pada disk yang sama, bukan tulis ke eMMC/UFS internal |
| CVE-2026-98232 | SCSI/USB-storage CDL OOB | hanya ≥6.5 | Kernel 5.10 | **Tidak berlaku** — contoh filter versi |
| CVE-2025-71200 / CVE-2024-53127 | sdhci-dwcmshc / dw_mmc host lain | — | Host SD nyata `mtk-mmc.ko`, bukan dw_mmc/sdhci platform | **Tidak berlaku** ke jalur SD perangkat ini |
| MMC core / mtk-mmc | — | — | Pencarian CVE publik sesi ini tidak menemukan CVE parser SD-core/mtk-mmc yang cocok | Bukan bukti bersih; modul vendor tertutup tidak diaudit baris-per-baris |

Sumber CVE dicek 29 Des 2026 dari hasil pencarian publik (NVD/lore.kernel.org/
bulletin Android/aggregator sesuai label di tabel). URL primer yang dipakai:
CVE-2025-38206 NVD `https://nvd.nist.gov/vuln/detail/cve-2025-38206`;
CVE-2026-100047 lore `https://lore.kernel.org/all/2026113015-CVE-2026-100047-2c19@gregkh/`;
CVE-2026-143295 lore `https://lore.kernel.org/all/2026120332-CVE-2026-143295-a2d4@gregkh/`;
CVE-2024-50302 bulletin Android Mar 2025 (SPL fix 2025-03-05) via ringkasan
publik; CVE-2026-63808 aggregator saja.

Pola besarnya: kernel Sep 2024 ini tertinggal ±2 tahun dari fix parser
publik per Des 2026. Itu menaikkan **plausibilitas adanya bug parser yang
bisa di-crash dari SD**, tetapi lompatan crash→kontrol→tulis partisi
internal→unbrick tetap tidak terbukti dan terhalang hardening §2.4,
SELinux, dan tidak adanya userspace bebas di recovery untuk tahap lanjut.

## 7. Tabel taint per kandidat

| # | Kandidat | Sumber taint | Posisi vs gerbang | Bukti kunci | Vonis |
|---|---|---|---|---|---|
| 1 | MMC core + `mtk-mmc.ko` | Respons kartu SD | Pra-mount, pra-signature | `drivers/mmc/core/sd.c` Image `0x20666da`; `mtk-mmc.ko` sha `86c7b47d…`, di `modules.load.recovery` | Parser pertama SD; CVE cocok tidak ditemukan sesi ini; modul vendor belum diaudit dalam |
| 2 | Parser partisi GPT/MBR | Sektor awal SD/USB | Pra-mount | `EFI_PARTITION=y MSDOS_PARTITION=y`; GPT string Image `0x2036c10`; CVE-2026-143295 fix 5.10.276 | Taint nyata; dampak publik terbatas ke disk yang sama |
| 3 | exFAT | Superblock/dir/bitmap/upcase SD | Mount, pra-signature | `EXFAT_FS=y`; `fs/exfat/inode.c` `0x20f4012`; CVE-2025-38206 fix 5.10.239 | **Kandidat parser SD terkuat**; eksploitasi unbrick tidak terbukti |
| 4 | VFAT/MSDOS | BPB/FAT/dir SD/USB | Mount, pra-signature | `VFAT_FS=y`; `fs/fat/inode.c` `0x20665bd` | Taint nyata; CVE cocok reachability rendah di recovery |
| 5 | FUSE kernel | Reply server recovery/minadbd | Pra-signature paket, tidak langsung | `FUSE_FS=y`; `fs/fuse/dev.c` `0x203b2fc` | Server tepercaya; bukan taint mentah host/SD |
| 6 | USB gadget FunctionFS+musb | Host PC setup/bulk | Pra-auth minadbd | `USB_F_FS=y`; `functionfs` `0x204ec88`; `musb_hdrc.ko` sha `6ad794a1…` | Jalur pasti; vonis brutal13 bertahan |
| 7 | USB host core + storage/UAS/SCSI | Descriptor + inquiry + blok USB | Pra-mount, bersyarat host aktif | `USB_STORAGE=y USB_UAS=y`; `uas.c` `0x209dfc6`; fstab `usbotg` vfat | Driver ada; aktivasi host di recovery belum terbukti |
| 8 | HID + evdev | Report descriptor/report USB | Bersyarat host aktif | `USB_HID=y HID_GENERIC=y`; `hid-core.c` `0x2049824`; CVE-2024-50302 fix SPL 2025-03-05 | Leak publik nyata; hanya ganti input / leak, bukan tulis |
| 9 | UVC/ACM/USB-net | Descriptor/frame USB | Bersyarat host aktif | `USB_VIDEO_CLASS=y USB_ACM=y`; CVE-2024-53104 fix 5.10.230 | Di luar jalur paket; bersyarat host |
| 10 | Tombol/sentuh fisik | evdev modul vendor | Di luar paket | `mtk-kpd.ko`, `mtk-pmic-keys.ko`, `adaptive-ts.ko` di recovery load | Hanya menu yang sama (brutal13 §8) |
| 11 | ext4/f2fs/erofs internal | Partisi internal persisten | State persisten, bukan SD | `EXT4_FS=y F2FS_FS=y EROFS_FS=y`; fstab internal | Bukan permukaan SD picker |
| 12 | NTFS/squashfs/ISO/UDF | — | — | Tidak `=y` di config | Tidak ter-mount; permukaan tertutup |

## 8. Cakupan 99% dan pengecualian eksplisit

Klaim yang sah: **99% permukaan parser kernel yang dienumerasi di laporan
ini** — keberadaan/config FAT/exFAT/FUSE/MMC/USB/HID/partisi, ikatan
boot↔vendor_boot, rantai taint SD/USB, dan status CVE publik kelas parser
terhadap 5.10.209 — sudah dipetakan dengan bukti hash/offset/config.
Itu **bukan** 99% kernel, bukan 99% bebas bug, dan bukan 99% state unit.

Pengecualian eksplisit:

1. **Tidak ada audit kode baris-per-baris.** Config+string+simbol modul
   membuktikan parser ada dan terjangkau; isi fungsi parser built-in tidak
   didisassembly satu per satu (Image tanpa simbol fungsi lengkap yang
   diekstrak sesi ini; `KALLSYMS_ALL=y` ada tetapi tabelnya tidak dibedah).
2. **Modul vendor tertutup belum diaudit dalam**: `mtk-mmc.ko`,
   `musb_hdrc.ko`, `tran_otg.ko`, `phy-mtk-tphy.ko`, touch/keypad.
   Hanya hash, ukuran, vermagic, simbol, dan string kunci yang dicatat.
3. **Backport per-CVE tidak dibuktikan.** Status CVE dari perbandingan
   versi/SPL; fix bisa saja ter-backport diam-diam di build acuan, atau
   sebaliknya bug tanpa CVE ada. CVE-2026-63808 aggregator-only.
4. **Build/state unit brick bisa beda**: boot acuan v612 vs vendor_boot
   V571, versi firmware unit, slot aktif, state misc/loan/anti-crack/
   snapshot (brutal13 §10) tidak diketahui. Kernel unit bisa lebih baru
   dari 5.10.209 bila firmware-nya di atas acuan.
5. **Aktivasi USB host/OTG di recovery belum terbukti** (§4B), termasuk
   VBUS, peran dual-role musb saat gadget FunctionFS terdaftar, dan
   kemunculan usbotg di picker. Tanpa itu kandidat 7–9 tabel §7 bersyarat.
6. **Tidak ada pengujian perangkat/PoC.** Tidak ada kartu SD/USB uji,
   tidak ada crash yang direproduksi, tidak ada eksploitasi. Semua vonis
   statis + CVE publik.
7. **DTB tidak dibedah penuh** (hanya node mmc/otg dari string; container
   DTB vendor_boot 191.487 B). Konfigurasi pin/VBUS/role persis belum divonis.
8. Peluang unbrick gratis **tidak berubah** dari brutal12/13
   (±0,1–1,8%, tengah ±0,5%, penilaian bersyarat). Brutal14 menutup lubang
   bahan kernel dan menamai kandidat parser terkuat (exFAT mount,
   GPT pra-mount, HID leak bersyarat host), tetapi tidak menambah jalur
   hidup terbukti.

## 9. Kesimpulan untuk ledger

- Lubang brutal13 §10.1 **tertutup sebagai peta**: kernel acuan
  5.10.209-android12-9 terikat vermagic ke vendor_boot acuan; parser
  FAT/exFAT/FUSE/MMC/USB/HID/partisi semuanya built-in/modul recovery
  dengan bukti config hash `2e00daaf…` dan offset string Image.
- Taint SD pra-signature di kernel adalah permukaan terbesar tersisa:
  MMC → partisi → exFAT/VFAT mount → picker, semua sebelum signature.
  Kandidat CVE kelasnya nyata (exFAT CVE-2025-38206 di depan), tetapi
  crash/leak/double-free ≠ unbrick; tidak ada rantai eksploitasi terbukti.
- USB terbagi dua: gadget FunctionFS pasti terjangkau (vonis brutal13
  bertahan); host/OTG drivernya lengkap termasuk storage/HID/UVC tetapi
  aktivasinya di recovery belum terbukti — itu pertanyaan perangkat,
  bukan lagi pertanyaan bahan.
- Vonis brutal10/13 ("tidak ada jalur recovery yang membuka
  BROM/SLA/tulis bebas") **bertahan** sesudah kernelnya dibedah.
