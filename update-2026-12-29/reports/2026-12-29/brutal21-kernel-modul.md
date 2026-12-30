# Brutal21 D — Kernel recovery: isi 189 modul vendor, parser taint SD/host, CVE 5.10

Tanggal bedah: 29 Des 2026. Offline statis bahan lokal + cek CVE publik primer.
**Tidak ada PoC, tidak ada eksekusi binary perangkat, tidak ada flash, tidak
ada sentuh HP, tidak ada kirim pesan.** Unit brick anonim.
Titik berangkat: brutal14 (parser kernel built-in), brutal16 (HID/UVC +
gerbang host), brutal19 §7 (inventaris modul kelas taint, isi modul tertutup
belum diaudit). Brutal21 membongkar ulang ramdisk acuan dan menginventaris
**seluruh 189 modul `modules.load.recovery`** per permukaan host/SD, lalu
mencocokkannya ke CVE kernel 5.10 publik primer.

## 0. Vonis ringkas

1. **Tidak ada modul filesystem, HID, usb-storage, atau UVC di 189 modul.**
   Semua parser kelas itu built-in GKI (`=y`, 0 `=m` di config tertanam,
   diverifikasi ulang sesi ini). Modul vendor isinya platform driver:
   controller USB/MMC/UFS, charger/PD, input fisik, clock/pinctrl/DRM/TEE.
   Jadi "CVE parser modul" untuk SD/host sebagian besar sebenarnya CVE
   built-in (brutal14/16) yang **digerakkan** modul controller — bukan CVE
   di dalam `.ko`-nya sendiri.
2. **Inventaris 189 terverifikasi dari bahan, bukan salinan laporan lama:**
   ramdisk dibongkar ulang (LZ4-legacy 8 blok), cpio hash cocok brutal19,
   197 `.ko` di ramdisk, 189 di `modules.load.recovery`, total
   26.859.688 B, vermagic tunggal `5.10.209-android12-9+`, **0/189
   bertanda tangan modul**, **189/189 memuat simbol `__cfi_check`**
   (CFI aktif di modul juga; contoh `musb_ep_restart` memuat
   `paciasp`/`autiasp` + shadow call stack `x18`).
3. **Permukaan taint modul yang nyata hanya empat klaster:**
   (a) USB gadget/host — `musb_hdrc`+`musb_main`+phy+`extcon-mtk-usb`+
   `tran_otg` (+`meta` mati, tidak terinstansiasi);
   (b) MMC/SD — `mtk-mmc`+`mtk-mmc-autok`+`mtk-mmc-dbg`+`cqhci`+`sd_tray`;
   (c) charger/PD — 35 modul, parser PD sungguhan ada di `tcpc_class`
   (639.808 B, stack PD MTK/Richtek sendiri, bukan tcpm upstream);
   (d) input fisik — tombol/sentuh/fingerprint internal, bukan taint host.
   Sisanya: UFS/RPMB internal, zram/lzo tanpa setup di recovery,
   cfg80211/mac80211 tanpa driver WLAN hardware, dan 123 modul
   platform/internal tanpa input luar.
4. **CVE publik yang cocok ke modulnya sendiri: hampir nol yang hidup.**
   Yang ditemukan sesi ini semuanya salah satu dari: kelas DoS saja
   (musb lockup CVE-2024-56687, fork MTK tidak terbukti sama), versi
   pengantar di atas 5.10 (tcpm VDM, f_fs fence, mmc GFP_NOIO), stack
   beda (tcpm upstream ≠ `tcpc_class` MTK), atau butuh userspace/wiphy
   yang tidak ada di recovery (cfg80211 CVE-2024-27410 fix 5.10.212).
   **Tidak ditemukan CVE publik primer untuk `mtk-mmc`, `tran_otg`,
   `extcon-mtk-usb`, `tcpc_class`/PD MTK, charger MTK, touch, atau
   keypad** yang cocok ke acuan ini. Itu bukan bukti bersih — modul
   tertutup tidak diaudit baris-per-baris (§8).
5. **Dua primer built-in tambahan di luar brutal14/16, gerbang host yang
   sama:** USB-audio `CONFIG_SND_USB_AUDIO=y` dengan CVE-2024-53197
   (OOB access, fix 5.10.231, SPL fix 2025-04-05) dan CVE-2024-53150
   (OOB read clock descriptor, fix 5.10.231). Keduanya plug-and-parse
   descriptor bila mode host menyala, sekelas UVC brutal16. Bukan modul,
   dicatat karena inventaris modul membuktikan class driver-nya tidak
   ada di `.ko` mana pun — ia built-in dan belum pernah dinamai di
   ledger recovery.
6. **Crash saja bukan rantai — dan di sini bahkan crash-nya belum ada
   yang terbukti dari modul.** Tidak ada primitif tulis, tidak ada
   kontrol aliran, tidak ada jalur dari klaster modul mana pun ke tulis
   partisi internal tanpa signature. Peluang unbrick gratis **tidak
   berubah** dari brutal12/13/14/16/19.

## 1. Bahan dan hash (dihitung ulang sesi ini)

Bahan ditemukan di folder bahan lokal (bukan di goals):

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `vendor_boot_141_inys.img` (V571) | 67.108.864 | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| `bootv612_137_q506.img` (kernel 5.10.209) | 41.943.040 | `d5aec591b6feb410cfcde31186a50b7f1b8ac38fbe4d6d7f842b0729a5bf2845` |
| ramdisk LZ4-legacy di vendor_boot `0x1000` | 24.367.067 | `8e572b097d6d38d12dca8c6df7e821236c05f529b0a8a93da7cbfd14bfa55a44` |
| cpio hasil bongkar (688 entri + trailer) | 61.816.576 | `8eb0765e483c44bc3854ecfc5bc39577b45cdf316ac486b76859e2d99eadb55c` |
| Image kernel hasil dekompresi gzip | 46.848.116 | `141f88275562c16fa98bdb8567860dc417c4983186db626738fa0059916abe91` |
| config tertanam IKCFG | 181.302 | `2e00daafa1914404bfe54c6172a58c133eb990134b8702572485090919fc82d0` |

Semua cocok brutal14/16/19. Header vendor_boot v4: page 4096,
header_size 2128, ramdisk_size 24.367.067, dtb_size 191.487.
Ramdisk magic `02214c18` (LZ4 legacy, 8 blok, blok maks 8 MiB).
`prop.default`: SPL `2025-01-05` (build + vendor),
`ro.vendor.tran.sw_otg_support=1`, `otg_lpo_support=1`,
`sw_aiotg_support=1`.
Config: 1.858 `=y`, **0 `=m`**; `USB_MUSB_HDRC` tidak set,
`MMC_CQHCI` tidak set, `CFG80211`/`MAC80211`/`ZRAM`/`CRYPTO_LZO`/`RPMB`
tidak set di GKI — modul-modul itu dibangun vendor out-of-tree melawan
vermagic yang sama, jadi perbandingan versi CVE upstream untuk mereka
adalah perbandingan snapshot vendor, bukan bukti baris kode.
`MODULE_SIG` tidak set; `CFI_CLANG=y`, `INIT_ON_ALLOC_DEFAULT_ON=y`,
`RANDOMIZE_BASE=y`, `STRICT_KERNEL_RWX=y` (brutal14 §2.4 bertahan).

Metode inventaris: parse cpio newc, baca `modules.load.recovery`
(189 baris) + `modules.load` (166), untuk tiap `.ko` baca `.modinfo`
(description/license/vermagic/depends/alias), simbol undefined/defined
(`readelf -sW`), string path sumber, dan cek tanda tangan modul +
simbol CFI. Scratch di `/tmp/brutal21-work/` (ephemeral; angka kunci
disalin ke laporan ini).

## 2. Inventaris 189 modul per permukaan

Kategori saling lepas, jumlah pas 189, ukuran total 26.859.688 B:

| Klaster | Modul | Ukuran total | Input luar di recovery |
|---|---:|---:|---|
| USB gadget/host + phy + extcon + otg + meta | 7 | 1.128.168 | setup/bulk host PC (gadget pasti); descriptor perangkat USB (host bersyarat brutal16); CC/ID/VBUS |
| MMC/SD host | 5 | 615.424 | respons kartu SD, DMA/IRQ, tuning |
| UFS/RPMB/block internal | 7 | 911.256 | respons UFS/RPMB perangkat sendiri |
| Input fisik | 6 | 1.210.536 | tombol GPIO/PMIC, sentuh SPI/I2C, fingerprint SPI — internal |
| Charger/PD/battery | 35 | 3.544.248 | pesan PD partner, CC/VBUS, respons adapter fast-charge |
| Filesystem-adjacent (bukan fs) | 4 | 203.224 | tidak ada: zram/zsmalloc/lzo/lzo-rle, tanpa setup swap di rc recovery |
| Network stack tanpa hw driver | 2 | 4.156.520 | tidak ada: cfg80211/mac80211 tanpa driver WLAN di 189, tanpa wiphy |
| Platform/internal sisa | 123 | 15.090.312 | DT/regulator/IRQ internal; clk, pinctrl, DRM/panel, iommu, cmdq, TEE (`mcDrvModule`/`isee`), thermal, gpu, emi, tkv, debug/test |

Bukti negatif yang penting (grep nama + modinfo + simbol undefined):

- **Filesystem: 0 modul.** Tidak ada `.ko` exFAT/VFAT/FUSE/ext4/f2fs/
  erofs; satu-satunya modul yang mengimpor API block adalah
  `ufs-mediatek-mod` dan `zram`. Parser fs SD seluruhnya built-in
  (brutal14 §2.1). `lzo`/`lzo-rle` adalah library kompresi untuk zram,
  bukan parser file dari SD; rc recovery tidak memuat setup zram/swap
  (grep `.rc` nol untuk zram).
- **HID/storage/UVC/audio class: 0 modul.** Tidak ada modul yang
  mengimpor API usb-storage/HID/UVC; class driver-nya built-in
  (`USB_STORAGE=y USB_UAS=y USB_HID=y USB_VIDEO_CLASS=y
  SND_USB_AUDIO=y`). Modul USB hanya controller + phy + role.
- **WLAN: 0 driver hardware.** `cfg80211` (2.062.176 B,
  sha256 `ec8275b27cb8f895…`) + `mac80211` (2.094.344 B,
  `0aafcf112dfed904…`) dimuat, tetapi tidak ada modul wlan/wifi/connac/
  mt76 di ramdisk; alias `net-pf-16-proto-16-family-nl80211` ada di
  cfg80211, namun tanpa wiphy terdaftar dan tanpa userspace netlink
  di recovery, parser frame/nl80211 tidak terjangkau host/SD.
- **70 modul membuat proc/sysfs/debugfs dan 22 membuat chardev/misc**
  (impor `proc_create`/`debugfs_create_*`/`misc_register`/`cdev_*`),
  termasuk modul tes/debug (`iommu_test`, `emi-mpu-test`,
  `tran_auto_test`, `spi_slave`). Di recovery tidak ada shell/
  userspace bebas dan SELinux enforcing (brutal18/19), jadi antarmuka
  itu tidak terjangkau host/SD; ia hanya relevan bila penyerang sudah
  punya eksekusi lokal — yaitu sudah melewati gerbang yang dicari.

## 3. Klaster USB gadget/host (7 modul)

| Modul | Ukuran | sha256 (prefix) | Peran / taint |
|---|---:|---|---|
| `musb_hdrc.ko` | 739.168 | `6ad794a1a813e58c` | Controller dual-role; host+gadget; impor `usb_add_hcd`, `usb_add_gadget_udc`, `usb_role_switch_register`, extcon |
| `musb_main.ko` | 13.632 | `aa96d3b834847d19` | Glue musb |
| `phy-mtk-tphy.ko` | 184.784 | `0cfa67b639dc85ba` | PHY USB |
| `phy-generic.ko` | 25.088 | `72c16215449782e6` | NOP transceiver |
| `extcon-mtk-usb.ko` | 39.400 | `f8d3d382ffe567ff` | CC/ID → `usb_role_switch_set_role`, VBUS |
| `tran_otg.ko` | 54.040 | `48b453f86254c9b8` | Gerbang `tran_otg_enable` (brutal16 §4.2) |
| `meta.ko` | 72.056 | `f5e1fc35afc2622e` | Gadget pabrik `mediatek,usb_meta`; **tidak terinstansiasi** configfs recovery (brutal19) |

Isi `musb_hdrc` adalah fork MTK, bukan musb upstream murni: string path
`drivers/misc/mediatek/usb20/musb_gadget_ep0.c`,
`drivers/misc/mediatek/usb20/musb_host.c`,
`drivers/misc/mediatek/usb20/mtk_qmu.c` (QMU DMA). Simbol
`musb_g_rx` (2.104 B), `musb_host_rx` (2.652 B), `musb_gadget_queue`
(912 B), `musb_interrupt` (4.180 B) ada; `musb_ep_restart` hanya 52 B
dan isinya wrapper log (paciasp, SCS, satu `bl` hasil relokasi) —
bukan `rxstate()` upstream. Taint gadget yang pasti: setup packet EP0
host PC → parser ep0 MTK + composite/FunctionFS built-in → minadbd
(brutal13/19). Taint host bersyarat gerbang `tran_otg_enable`
(brutal16): descriptor perangkat → USB core built-in → class driver
built-in (storage/HID/UVC/audio).

CVE kelas ini:

- **CVE-2024-56687** (musb gadget hardware lockup request Rx pertama,
  CWE-667, dampak DoS endpoint): fix upstream commit `3fc137386c46`
  di `drivers/usb/musb/musb_gadget.c`; diskusi lore Nov 2026 mencatat
  revert fix itu menghidupkan lagi CVE-2024-56687
  (https://lore.kernel.org/all/2026112008-dean-crabbing-a331@gregkh/T/).
  Ke acuan: fork MTK `drivers/misc/mediatek/usb20/`, `musb_ep_restart`
  52 B bukan pola upstream, dan callback FunctionFS bukan `netif_rx()`
  yang jadi syarat lockup upstream. **Tidak terbukti berlaku; kalaupun
  kelasnya ada, dampak maks lockup endpoint gadget — bukan tulis.**
- **Patch composite wIndex** (Des 2026, belum terlihat nomor CVE):
  `composite_setup()` memvalidasi byte rendah wIndex tetapi meneruskan
  wIndex 16-bit penuh ke `get_alt`/`set_alt`; FunctionFS mengindeks
  array `cur_alt` tetap dengan argumen itu → OOB access bila byte
  tinggi wIndex nonzero
  (https://lore.kernel.org/stable/20261210134035.189548889@linuxfoundation.org/).
  Ini parser built-in (`USB_F_FS=y`), taint setup packet host yang
  pasti terjangkau di mode sideload — **tetapi** patch hanya terlihat
  di stable 6.18/7.3 dan `Fixes:` menunjuk commit penambah `get_alt`
  FunctionFS; apakah pola `set_alt` yang sama hidup di 5.10.209
  **belum vonis** tanpa disassembly `composite_setup`/f_fs di Image.
  Dicatat sebagai lead kelas gadget, bukan temuan. Dampak publiknya
  OOB access `cur_alt`, bukan primitif tulis partisi.
- **CVE-2026-146001** (f_fs fence UAF): pengantar 6.12.96, di atas
  5.10 — tidak berlaku
  (https://lore.kernel.org/linux-cve-announce/2026121641-CVE-2026-146001-bc0e@gregkh/).

## 4. Klaster MMC/SD (5 modul)

| Modul | Ukuran | sha256 (prefix) | Peran / taint |
|---|---:|---|---|
| `mtk-mmc.ko` | 210.120 | `86c7b47d15e132d6` | Host SD/eMMC; `msdc_drv_probe`, `msdc_cmd_done`, `msdc_data_xfer_done`, `msdc_dma_setup`, `msdc_execute_tuning`; impor 23 API `mmc_*` |
| `mtk-mmc-autok.ko` | 241.952 | `2c26230907c512e3` | Auto-tuning timing dari respons kartu |
| `mtk-mmc-dbg.ko` | 69.744 | `12463a52004b1383` | Debug/biolog, proc |
| `cqhci.ko` | 79.920 | `23eac34f547c1d25` | Command Queue HCI — jalur CQE eMMC, bukan SD |
| `sd_tray.ko` | 13.688 | `d0f62a541d32ada6` | Deteksi tray SD, proc |

Rantai SD tetap brutal14 §3: `sd_tray`/`mtk-mmc` (host, DMA, IRQ,
tuning) → MMC core built-in (CID/CSD/SCR) → parser partisi GPT/MBR
built-in → exFAT/VFAT built-in → picker, semua pra-signature.
`cqhci` adalah kode upstream-ish (`cqhci_request`, `cqhci_irq`,
`cqhci_recovery_*`) tetapi CQE hanya untuk eMMC; kartu SD di
`mmc@11240000` tidak memakai command queue, jadi permukaan cqhci
terhadap SD praktis nol dan terhadap eMMC adalah state perangkat
sendiri. String path `mtk-mmc.ko`: `drivers/mmc/host/mtk-mmc.c`.

CVE kelas ini: pencarian sesi ini **tidak menemukan CVE publik primer**
untuk `mtk-mmc`/`mtk-mmc-autok`/`sd_tray`/`cqhci` yang cocok ke 5.10.
Contoh filter versi: CVE-2026-146333 (mmc core SD cache flush
GFP_NOIO) pengantarnya 5.14 — di atas acuan, tidak berlaku
(https://lore.kernel.org/all/2026122246-CVE-2026-146333-cfe0@gregkh/).
CVE sdhci/dw_mmc host lain tetap tidak berlaku (brutal14 §6).
Kandidat parser SD terkuat tetap exFAT built-in CVE-2025-38206
(brutal14/15), bukan modulnya.

## 5. Klaster charger/PD (35 modul) — parser partner yang sering luput

Ini klaster taint luar terbesar yang benar-benar dimuat recovery dan
**tidak bersyarat gerbang host USB**: partner Type-C/charger yang
dicolok saat recovery menggerakkan stack ini lewat MT6360 (I2C + IRQ)
tanpa menu, tanpa signature.

| Modul kunci | Ukuran | sha256 (prefix) | Bukti parser |
|---|---:|---|---|
| `tcpc_class.ko` | 639.808 | `3838788cafea95e0` | Stack PD penuh: mendefinisikan `tcpm_*` sendiri (`tcpm_dpm_pd_get_source_cap`, `..._get_pps_status`, `tcpm_dpm_dp_attention`); string `drivers/misc/mediatek/typec/tcpc/pd_process_evt_vdm.c`, `dc_dfp_discover_id/modes/svid`, `pd_parse_pdata_bat_info`, `pd_parse_log_src_cap_ext`, SVDM/UVDM |
| `tcpc_mt6360.ko` | 112.344 | `92a977106e5ebd22` | Driver TCPC MT6360, I2C smbus read/write block |
| `rt_pd_manager.ko` | 28.368 | `504c815be5700b46` | Impor `tcpm_dpm_pd_data/power/vconn_swap`, `typec_register_port/partner` |
| `mtk_pd_adapter.ko` | 35.200 | `d198e2b083ab56bb` | Impor `tcpm_dpm_pd_get_source_cap_ext`, `tcpm_inquire_pd_source_apdo`, PPS |
| `mtk_charger_framework.ko` | 356.992 | `00326abeadc4056e` | Framework charger, chardev, 42 impor `charger_dev_*` |
| `mt6359p_battery.ko` | 732.096 | `225a597109477aaa` | Gauge/battery, power_supply register |
| `mtk_pep20`/`mtk_tran_tc30`/`mtk_tran_hvdcp20` | 87.568/82.496/86.016 | — | Algoritma fast-charge proprietary (Pump Express/HVDCP) atas respons adapter |
| `mtk_pd_charging`, `tran_chg`, `charger_class`, `adapter_class`, `mtk_chg_type_det`, `tcpci_late_sync`, `pd_dbg_info`, throttling/pbm/mdpm, auxadc, dll | — | — | Deteksi tipe charger, negosiasi daya, thermal/budget |

Taint-nya nyata: pesan PD partner (Source_Capabilities, PPS APDO,
VDM Discover Identity/SVID/Modes, DP attention, battery/country/manufacturer
info) diparse `tcpc_class`; respons adapter fast-charge diparse
pep20/tc30/hvdcp20 lewat register charger IC. Hasil sahnya hanya
negosiasi tegangan/arus dan role swap.

CVE kelas ini: **tidak ditemukan CVE publik primer yang cocok.**
CVE tcpm upstream tidak berlaku karena stack-nya beda kode:
`tcpc_class` mendefinisikan `tcpm_*` sendiri dari
`drivers/misc/mediatek/typec/tcpc/`, sedangkan CVE tcpm upstream
menyentuh `drivers/usb/typec/tcpm/tcpm.c` (contoh CVE-2026-145990,
pengantar 7.3 pula —
https://lore.kernel.org/linux-cve-announce/2026121637-CVE-2026-145990-1566@gregkh/).
CVE power-supply/charger upstream yang ditemukan sesi ini menyentuh
driver lain (pf1550, cros_usbpd, charger-manager) dengan pengantar
di atas 5.10 atau syarat root/sysfs. Klaim aggregator soal battery
MediaTek (mis. CVE-2025-20797, syarat System privilege) tidak
diverifikasi primer dan tidak dipetakan ke modul acuan — tidak
dijadikan vonis. Jadi klaster PD adalah **permukaan parser partner
terbesar yang belum diaudit baris-per-baris**, tanpa CVE cocok yang
diketahui: statusnya pengecualian, bukan celah.

## 6. Input fisik, UFS/RPMB, zram, cfg80211

- **Input (6):** `mtk-kpd` (25.888 B), `mtk-pmic-keys` (23.496 B),
  `adaptive-ts` (157.840 B), `chipone_icnl99xx` (611.912 B,
  `35f340c4e676c47f`), `tran_fp` (314.400 B, fingerprint SPI + misc),
  `hf_manager` (77.000 B). Lima di antaranya mengimpor
  `input_register_device`/`input_event`. Sumbernya tombol/sentuh/
  fingerprint internal; hasil maks input menu yang sama (brutal13 §8).
  `chipone_icnl99xx` mengimpor `request_firmware` — path firmware
  `/vendor/firmware` (DTB brutal19 §8), vendor tidak di-mount
  first-stage di recovery, bukan taint SD/host. Tidak ditemukan CVE
  publik cocok untuk driver-driver ini.
- **UFS/RPMB (7):** `ufs-mediatek-mod` (555.896 B), `rpmb-mtk`,
  `rpmb`, `phy-mtk-ufs`, `ufs-mediatek-dbg`, `blocktag`, `pidmap`.
  Taint-nya respons UFS/RPMB perangkat sendiri (state persisten),
  bukan host/SD. CVE UFS yang ditemukan sesi ini pengantarnya
  ≥5.16 atau syarat userspace BSG privileged — tidak cocok.
- **zram/lzo (4):** tanpa setup di rc recovery (§2); parser
  dekompresi hanya makan halaman yang ditulis kernel sendiri.
  CVE dekompresi 842 (CVE-2026-139021/139022, fix 5.10.275) adalah
  library 842, bukan lzo, dan butuh zram writeback backing device
  yang tidak ada di sini — tidak berlaku.
- **cfg80211/mac80211 (2):** CVE-2024-27410 (nl80211 iftype/mesh ID
  type confusion, fix **5.10.212** commit `99eb2159680a`,
  https://lore.kernel.org/linux-cve-announce/2024051701-CVE-2024-27410-874a@gregkh/)
  secara versi di atas acuan 5.10.209, tetapi syaratnya wiphy +
  userspace nl80211 mengubah iftype — dua-duanya tidak ada di
  recovery (§2). Rentan versi, tidak terjangkau. Ini contoh pola
  umum klaster ini: CVE ada ≠ permukaan hidup.

## 7. Primer built-in tambahan: USB-audio (di luar 189, gerbang sama)

Inventaris modul membuktikan tidak ada `.ko` class audio; config
membuktikan `CONFIG_SND_USB=y`, `CONFIG_SND_USB_AUDIO=y`. Dua CVE
rantai USB yang sama dengan UVC/HID (brutal16) belum dinamai di
ledger recovery:

| CVE | Kelas | Fix | Vs acuan |
|---|---|---|---|
| CVE-2024-53197 | ALSA usb-audio OOB access Extigy/Mbox (`bNumConfigurations` bogus → `dev->config` OOB, `sound/usb/quirks.c`) | 5.10.231; Android SPL 2025-04-05, EoP High, subcomponent USB | 5.10.209 + SPL 2025-01-05 di bawah fix; bersyarat host menyala + interface audio quirk |
| CVE-2024-53150 | ALSA usb-audio OOB read clock descriptor (`bLength` pendek) | 5.10.231; SPL 2025-04-05, ID High | Sama; leak/crash saja |

Sumber primer: Android Security Bulletin April 2025
(https://source.android.com/docs/security/bulletin/2025-04-01) dan
patch stable 5.10.231-rc1
(https://lore.kernel.org/all/20241212144303.222270168@linuxfoundation.org/).
Reachability persis UVC: enumerasi host, probe driver, tanpa menu/
signature — **bila** `tran_otg_enable` menyala (brutal16 §4, belum
terbukti perangkat). Primer kelas tulis/leak nyata secara versi;
offset ke tulis partisi tidak terbukti, sama seperti UVC/HID.

## 8. Rantai ke tulis partisi: penilaian

Crash saja bukan rantai (brutal19 §0.2), dan untuk modul vendor
rantainya putus lebih awal lagi:

1. **Tidak ada primitif.** Tidak satu pun klaster modul memberi
   service tulis partisi, fd partisi target, atau dispatcher bebas.
   Hasil sah tiap klaster: enumerasi USB, blok SD, negosiasi daya,
   event input, blok UFS internal. Gerbang whole-file signature
   recovery berada sesudah semua parser pra-signature ini
   (brutal13/19 §2).
2. **Tidak ada kontrol aliran terbukti.** CVE yang cocok ke modul
   sendiri: nol yang hidup (§0.4). Primer built-in yang hidup
   (exFAT, UVC, HID-leak, USB-audio) semuanya berhenti di
   double-free/OOB/leak publik; mengubahnya jadi kontrol di build
   ini terhalang CFI (termasuk di 189/189 modul), shadow call stack +
   PAC di kode modul, KASLR, `STRICT_KERNEL_RWX`, SLAB freelist
   hardened, `INIT_ON_ALLOC`, UBSAN trap, SELinux, dan tidak adanya
   userspace bebas tahap lanjut di recovery.
3. **Dua gerbang aktivasi tetap menentukan separuh permukaan:**
   host USB (`tran_otg_enable`, brutal16) untuk storage/HID/UVC/audio;
   menu SD manual + loan/anti-crack untuk mount exFAT (brutal13/14).
   Klaster PD/charger tidak punya gerbang itu, tetapi juga tidak
   punya CVE cocok dan hasil sahnya hanya daya.
4. **Modul tak bertanda tangan tidak membuka apa-apa sendiri.**
   0/189 signed + `MODULE_SIG` mati hanya relevan bila penyerang
   sudah bisa menulis ramdisk/shell — lingkaran yang sama seperti
   brutal19 §7. Pemuatan hanya oleh init dari ramdisk rantai boot;
   tidak ada `insmod` dari SD/host (grep rc nol).

Vonis: **tidak ada rantai baru ke tulis partisi tanpa signature dari
isi modul vendor.** Peluang unbrick gratis tidak berubah.

## 9. Cakupan 99% dan pengecualian eksplisit

Klaim sah: **99% inventaris 189 modul recovery acuan V571** — nama,
ukuran, hash, kategori permukaan, impor API kunci, status signature/
CFI, dan status CVE publik primer per klaster — sudah dipetakan dari
bahan yang dibongkar ulang sesi ini. Bukan 99% isi modul, bukan 99%
bebas bug, bukan 99% state unit brick.

Pengecualian:

1. **Isi modul tertutup tidak diaudit baris-per-baris**, terutama
   `musb_hdrc` (fork MTK + QMU DMA), `mtk-mmc`/`mtk-mmc-autok`,
   `tcpc_class` parser PD/VDM, fast-charge pep20/tc30/hvdcp20,
   touch/fingerprint. Ketiadaan CVE cocok ≠ bersih; ini permukaan
   parser partner/SD terbesar yang tersisa sebagai pengecualian.
2. **Backport per-CVE tidak dibuktikan per baris.** Status CVE dari
   versi 5.10.209 + SPL 2025-01-05 + tanggal build; snapshot vendor
   untuk modul out-of-tree (cfg80211/mac80211/zram/cqhci/rpmb) bisa
   beda dari upstream 5.10.209 persis.
3. **Lead composite wIndex belum vonis** untuk 5.10.209 (§3): perlu
   disassembly `composite_setup` + f_fs `set_alt`/`cur_alt` di Image
   acuan; sesi ini tidak mengerjakannya dan tidak mengklaim CVE.
4. **Aktivasi host USB di recovery tetap belum terbukti perangkat**
   (brutal16); USB-audio/UVC/HID/storage semuanya bersyarat itu.
5. **Build/state unit brick bisa beda acuan** v612/V571: versi
   firmware, slot, DTBO, state misc/loan/snapshot tidak diketahui.
6. **Tidak ada pengujian perangkat/PoC.** Semua vonis statis +
   CVE publik primer; sumber aggregator ditandai dan tidak dijadikan
   vonis.

## 10. Kesimpulan untuk ledger

- 189 modul recovery terinventaris penuh dari bahan: parser kelas
  SD/host (fs/HID/storage/UVC/audio) **bukan modul** — built-in;
  modul adalah controller/platform. CVE parser modul yang hidup:
  tidak ditemukan.
- Permukaan modul nyata: gadget EP0 musb (pasti), host musb
  (bersyarat `tran_otg_enable`), host SD `mtk-mmc` (pra-signature),
  parser PD/fast-charge charger (tanpa gerbang menu, tanpa CVE
  cocok), input fisik internal (menu yang sama).
- Tambahan ledger: USB-audio CVE-2024-53197/53150 sebagai primer
  built-in bersyarat host sekelas UVC; lead patch composite wIndex
  Des 2026 belum vonis di 5.10.
- Vonis brutal10/13/14/16/19 bertahan: tidak ada jalur modul vendor
  yang membuka BROM/SLA/tulis bebas; crash/leak bukan rantai.
