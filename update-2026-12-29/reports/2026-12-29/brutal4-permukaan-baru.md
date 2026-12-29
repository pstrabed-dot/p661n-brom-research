# Brutal4 sudut5: permukaan belum pernah disentuh (lateral) — P661N MT6833, 29 Des 2026

Offline saja, HP tidak disentuh, tanpa PoC/payload/uji perangkat.
Acuan: `brutal2-cakupan.md` (43 permukaan A1–E6) + `brutal3-gabungan-29des.md`
(TXWIN satu-satunya primitif H; DA2-FIFO mati; PMIC 0xc7 TT; LK TT bersyarat).
Binary (sha256): `preloader_b_143_8ysh.img` 44a9722d… (4.194.304 B,
VA=file+0x1FFF10, Thumb), `lk_b_135_88ez.img` a487d88c… (2.097.152 B,
offset file, Thumb), `MT6833_2.bin` fd05df0a… (771.152 B; DA1 file
14812..349171, DA2 file 349172..).
Metode: strings+offset ketiga binary, xref PC-relative Thumb
(ldr [pc,#imm]+add pc) untuk PL, cek laporan bedah-29des agar tidak
mendaur ulang ledger. Vonis: **HIDUP**=jalur host pra-auth nyata,
**BERSYARAT**=butuh LK jalan/fisik/state unit, **MATI**=tidak terjangkau
host pra-auth dari bukti binary. Keyakinan per kandidat.

**Hasil inti: tidak ada primitif host pra-auth baru.** Yang benar-benar
belum jadi baris sendiri di tabel 43 adalah permukaan bersyarat/fisik/
self-write di bawah; semuanya di bawah TXWIN. Nilai terbesarnya
diagnosis/retry, bukan bypass SLA.

## 1. Kandidat yang layak baris baru (belum tersendiri di tabel 43)

### N1. LK `oem usb2jtag` + SCP-log-UART + p2u/printk — BERSYARAT LK, keyakinan sedang-tinggi (handler), rendah (JTAG HW benar terbuka)
- Bukti: LK string file 0xae4a4 `oem usb2jtag`, 0xa8254
  `[USB2JTAG] usb2jtag_hw_init`, 0xaeb3c `rebooting device for usb2jtag
  support..`, 0xad380 `usb2jtag_mode=1`; handler file 0x2a9ec
  (push/mov/ldr pc-rel, argumen on/off). Sama kelas: 0xae488
  `oem scp_log_thru_ap_uart`, 0xae478 `oem scp_status`, 0xae3d0
  `oem p2u`, 0xae29c `oem printk-ratelimit`.
- Sudah disinggung `brutal3-parser-lk.md` §3.1 (locked jalan, flag +
  reboot), tapi di tabel 43 hanya lump di E1. PL hanya 0x6206e
  `[%s] jtag_cfg=%x`; DA efuse dump menyebut `jtag_dis/jtag_sw_con/
  jtag_sec_passwd_en` (file 0x514e7/0x51567/0x515ba, salinan DA2
  0xb4e78 dst) — gerbang fuse JTAG mungkin menutup HW walau flag LK
  disetel. Nilai fuse unit tidak diketahui offline.
- Host pra-auth: hanya bila LK fastboot tercapai (gerbang E1 belum
  terukur di unit brick) + reboot. Bukan jalur preloader/DA.

### N2. Preloader self-write storage: PL_LOG_STORE + tran_devmsg + kalibrasi — MATI sebagai jalur host, keyakinan tinggi; nilai diagnosis sedang
- Bukti PL: 0x546ba `PL_LOG_STORE` (38 xref PC-rel, mis. VA
  0x229290), 0x54865 `write log to emmc error`, 0x54c02
  `reboot_count %d, save_to_emmc %d` (xref VA 0x229f26), 0x54d9f
  `early_save_pllog`, 0x54b19 `write preloader/lk log addr/size/offset`
  (+ATF/GZ/kernel log 0x54b5b/0x54b92/0x54bc8). Transsion:
  0x54e1c `tran_devmsg`, 0x5c152 `partition_write tran_devmsg_desc
  failed` (xref VA 0x23ec22), 0x5c188 `partition_write devmsg failed`,
  0x5c1bb `illegal devmsg size:%d` (xref VA 0x23f0dc); LK salinan
  0xbbea4 `TRAN_DEVMSG_LK`, 0xc56ac `Tran record dm verity and slot
  info to devmsg`.
- Kalibrasi: PL 0x51d56 `[FAST_K] Save calibration result to emmc`
  (xref VA 0x21f06e), 0x52506 `PL_VERSION is updated, erase the DRAM
  shu_data` (xref VA 0x220d8a dst), 0x55dc2 `clean_dram_calibration_data
  done` (xref VA 0x22d28e).
- Di tabel 43 hanya lump D6 (expdb/proinfo) + D7/D8 (para/EMI).
  Permukaan sebenarnya: PL sendiri menulis log/devmsg/kalibrasi ke
  storage sebelum/sesudah handshake, dan membaca header-nya boot
  berikutnya. Input host pra-auth tidak terbukti masuk ke isi/offset
  (offset dari partisi/flag internal); klaim rantai log-poisoning =
  spekulasi, tidak diklaim. Nilai nyata: log PL/LK tersimpan bisa
  dibaca via LK `oem dump`/`oem dump_pllk_log` bila LK tercapai.

### N3. DA efuse/OTP/RPMB handler eksplisit — MATI pra-SLA, keyakinan tinggi
- Bukti DA2: 0xa4f69 `cmd_write_efuse` (literal VA 0x4004fb75 di
  pool file 0x5b000, handler ±file 0x5aff4), 0xa5200 `cmd_read_efuse`,
  0xa2701 `READ OTP: offset=%d`, 0xa273c `WRITE OTP`, 0xa2bb4
  `LOCK OTP`, 0xa50ea `cmd_write_otp_zone`, 0xa51c8 `cmd_read_otp_zone`,
  0xa5078 `devc_lock_otp_zone`; efuse blow engine 0xb61c6
  `Enter Efuse Write`, 0xb568c `USB ID blow is enabled`, jtag/usbdl
  fuse dump 0xb4ce5–0xb505e. RPMB: 0xa67b9 dst auth-key program,
  0xb6a6c `interface_check_RPMB_key_status`, WP boot1/boot2
  (salinan DA1 0x43ebf–0x43f9a).
- Salinan DA1 ada (0x4015b READ OTP, 0x52835 Enter Efuse Write) tapi
  registry DA1 terenumerasi 22/22 tanpa handler ini
  (`fuzz-da1-semua-handler.md`: library tak terdaftar tak terjangkau
  dispatcher). Di DA2 registry besar hanya sesudah sla_verify (C1/C9).
  Jadi D11 yang tadinya "BT peta isi" kini: handler ada, gerbang SLA.
- PL sisi baca/internal: 0x58c0f `EFUSE Self Blow` (xref VA 0x237028,
  konteks main/init, bukan cmd host), 0x5bf2b `[ANTI_ROLLBACK] set da
  otp ver`, 0x5c30c `tran_get_efuse_da_ver`, devinfo 0x620c0
  `devinfo data index out of range` (xref VA 0x24db8a), 0x6218d
  `[DEVINFO] noz protect`. LK: 0xc1984 `androidboot.blow_disbrom=%d`,
  0xd5e70 `Already blow Disable_BROM_CMD`. Semua internal/post-auth.

### N4. Persistensi reset: RTC SPAR/BBPU + PMIC scratch + WDT DDR-reserve — BERSYARAT, keyakinan sedang
- Bukti PL: RTC 0x5a9d8 `irqsta/pdn1/pdn2/spar0/spar1` , 0x5aa22
  `new_spare0..3`, 0x5ab45 `clearing spar`, 0x58ba4 `rtc_bbpu_power_on`,
  0x5891e `RTC boot!`; PMIC 0x59160 `RG_RSV_SWREG`, 0x59094
  `TOP_RST_MISC`, MT6315 0x56b61 `set TOP_RST_MISC`; WDT/DDR
  0x5f12d `WDT DDR reserve mode success`, 0x52246 `DRAM CHAN-A is in
  self-refresh`, 0x555ae `SSPM Start %s ddr reserved mode`.
  LK: 0xa6f48 `Set_RTC_Fastboot_Mode`, 0xb02bc `kedump: ddr reserve
  mode enabled`. DA salinan RTC/WDT sama (0x4a293 dst, 0x49db9).
- Tabel 43: E3 (WDT/RTC flag) + A9 (PMIC) lump; yang belum dipetakan
  tersendiri ialah bit SPAR/scratch yang bertahan lintas reset dan
  DRAM self-refresh lintas WDT reset. Host bisa menyentuh PMIC via
  0xc6/0xc7 (A9, power-cycle hidup) dan WDT via whitelist A3/A10,
  tetapi peta bit SPAR/boot-reason sudah dinilai bersyarat di
  brutal3-pmic; tidak ada bukti bit mana memaksa BROM/fastboot.
  Jangan diklaim force-BROM. Nilai: retry/diagnosis sesudah capture.

### N5. Modem CCCI + consys di LK — BERSYARAT LK/storage, keyakinan sedang-tinggi
- Bukti LK: 0xade64 `load modem image in fastboot mode to get radio
  version`, 0xae568 `modem already loaded in fastboot_init`,
  0xa9ae8 `ccci parse check-header: amms_pos_size/consys_size/
  udc_support/nv_cache_size`, 0xa99ec `ccci share memory not
  initialized`, 0xbcb94 `ccci_ld_md_sec.c`, 0x8f9c0 `md1 effused,no
  need power off`. PL hanya nama partisi 0x57d3a `connsys_wifi_a/b`,
  0x57d1d `nvram`, vmodem rail. DA hanya `modem_a/b`, `nvram` nama
  partisi + md_power_down.
- Belum ada baris di 43 (D10 coprocessor lump tidak menyebut modem).
  Parser check-header/share-memory inputnya image modem di storage,
  dimuat LK fastboot; host locked tidak terbukti bisa mengganti image
  (flash mati E1). META kalibrasi RF hidup di kernel/meta, bukan di
  ketiga binary ini sebagai cmd host pra-auth.

### N6. DFD/kedump/mrdump/ram-console — BERSYARAT fisik/boot-reason, keyakinan sedang
- PL: 0x53517 `ram console using SRAM/DRAM`, 0x53643 `gz ramconsole
  pa/sz`, 0x5460f `LASTPC latch may be corrupted due to DFD_muc`,
  0x5a642 `RAM_CONSOLE mrdump_addr/size`. LK: 0x83bc0 `mrdump boot`,
  0x84598 `dfd_trigger_status`, 0x84ca0 `kedump:full pmic reset!`,
  0x8f108 `[mcupm] dump failed pclrsp/lastlog`, SCP/SSPM dump.
- Bukan input host; pemicu crash/WDT/PMIC. Nilai diagnosis bila LK
  tercapai (dump log), risiko: kedump full PMIC reset mengubah state
  — jangan picu sebelum capture Phoenix. Di 43 hanya tersirat D6/E3.

## 2. Sudut yang diminta, vonis per sudut

- **META/FACTORYM**: PL token 0x54f2c METAMETA, 0x54fc7 ADVEMETA,
  0x54fd9 FACTORYM, 0x55032 METAFORB, 0x55403 seclib_brom_meta_mode;
  fastmeta GPIO 0x5842a `Detect fastmeta pin` (xref VA 0x235e8a),
  0x55446 `In fast meta, bypass usb handshake`, proinfo 0x58528
  `[proinfo] FACTORY! matched` (xref VA 0x235f96). Sudah A1/E1 +
  alternatif-praauth-slot: ADVEMETA/FACTORYM tanpa tran_meta_auth di
  PL tetapi hanya set boot-mode LK + flag forbidden; fastmeta =
  pin fisik/proinfo. **BERSYARAT LK/fisik, bukan primitif baru,
  keyakinan tinggi.**
- **Charger/off-mode**: PL 0x50069 charger-type detection, 0x5011b
  `No Charger, Power OFF`, 0x58b47 `USB/charger boot`; LK KPOC
  0x84678, 0xa82f0 kernel_power_off_charging_detection, 0xae3ec
  `oem off-mode-charge` (handler 0x2a7dc, mati bila sec_usbdl aktif
  per brutal3-parser-lk); DA 0x448b0 probe charger 6362/6360,
  `disable_Charger` simbol DA1 0x545e8. E2 lump. **BERSYARAT,
  keyakinan tinggi.** Type-C hanya LK DT + subpmic_typec_read/write
  byte 0xc0c14/0xc0c30 (I2C internal); PL/DA nol string Type-C/PD.
- **USB gadget lain**: negatif terbukti string-level — PL hanya
  0x5edef `USB CDC ACM for preloader` (xref VA 0x2450e6), DA
  `ACM DATA/COMMU` (0x52ec6/0xb6857), LK `only one gadget supported`
  0xbdb30. RNDIS/mass-storage/MTP: 0 string di PL/LK/DA.
  **MATI (tidak ada gadget lain), keyakinan tinggi untuk string,
  sedang untuk descriptor biner tanpa string.** A6 tetap acuan.
- **UART debug**: PL 0x57db4 `[USB] Switch to UART mode!!` (xref VA
  0x2352a2), 0x586ee `UART META Connected, Switch log port to UART2`
  (xref VA 0x2367be), 0x5cb52 `Prolific/FTDI UART cable inserted!`
  (sudah brutal-preloader-takterpetakan: cek PHY/GPIO, flag saja,
  tidak ada parse RX host di PL). LK 0xad298 `usb2uart_mode=1`,
  meta uart port 0x85bb8. DA log_channel uart/usb 0x40d9c.
  **MATI host-USB / fisik saja, keyakinan tinggi.** B10/C10 tetap.
- **eFuse/RPMB**: lihat N3. **MATI pra-SLA, tinggi.**
- **Secure element/TEE mailbox**: secure-element/keymaster/
  gatekeeper 0 string PL/LK/DA. TEE: PL gz_init path 0x53094,
  0x53459 `gz rpmb_key fail` (xref VA 0x227368), 0x53605 `gz devinfo
  area30`, 0x5549a trustzone pre init, SSPM/MCUPM load 0x554bb–0x55673;
  LK 0x84b4c `SMC call to ATF from LK` (DEVAPC), mailbox hanya DT
  `mediatek,mailbox-gce*` 0x111c0c (display GCE, bukan TEE mailbox).
  **MATI host pra-auth (input image storage), tinggi.** D10 lump.
- **Watchdog/RTC/thermal**: N4 + thermal PL hanya 0x59039
  `[PMIC]THERMALSTATUS` dump (xref VA 0x237dee); LK thermistor DT
  0x115680 dst + 0xbfc30 battery over-temperature. Tidak ada parser
  thermal host. **Thermal MATI, tinggi; WDT/RTC BERSYARAT, sedang.**
- **DRAM training data**: PL dramc/CBT training 0x518f5, shuffle,
  FAST_K/shu_data N2; DA init_dram B6/B7 sudah TT. **MATI host
  selain blob EMI sah DA1, tinggi.** D7/D8 lump.
- **Display/touch/sensor/fingerprint/NFC**: PL nol display/touch;
  LK LCM/DSI/backlight/LED/vibrator (0x83a2c, 0x847d0, 0x848ec),
  touch/fingerprint/NFC hanya DT/prop (0xad078 touch,lcm_name,
  0x11204c fingerprint, 0x132bbc nfc-ctl). Input fisik keypad saja.
  **MATI host, tinggi.**
- **I2C/SPI/GPIO**: driver DMA I2C di PL 0x53de1 dst, LK 0x83d3c,
  DA 0x473b5 — ke PMIC/charger/sub-PMIC internal, parameter dari
  kode tetap. Host hanya via PMIC 0xc7 (A9) / LK. **MATI langsung,
  tinggi.**
- **SD/MSDC/eMMC varian**: PL msdc GPD pool 0x50b58, eMMC CID/log;
  LK 0x86424 `disable mmc0 when ufs boot`. Unit UFS; kode eMMC =
  varian A13. **MATI/varian, sedang-tinggi.**
- **Crypto HW/TRNG**: PL 0x5a766 trng NOT ready, 0x5a7a9 hacc fail;
  DA sla_get_random. A14/C7 lump. **MATI, tinggi.**

## 3. Vonis akhir sudut 5

Tidak ada permukaan host pra-auth baru yang hidup. Tabel 43 layak
ditambah 6 baris bersyarat/mati N1–N6 (usb2jtag LK, PL self-write
log/devmsg/kalibrasi, DA efuse/OTP/RPMB post-SLA, persistensi
RTC/PMIC/DDR-reserve, modem CCCI LK, DFD/kedump) — semuanya untuk
kelengkapan cakupan + diagnosis, tidak mengubah urutan: TXWIN lead
satu-satunya, capture Phoenix dulu, lalu LK tercapai? (oem dump/
usb2jtag), PMIC power-cycle. Pengecualian: descriptor USB biner
tanpa string, nilai fuse JTAG/SPAR/sec_usbdl unit brick, dan parser
header log/devmsg boot-berikutnya belum baris-per-baris — dinyatakan,
bukan diklaim tertutup.
