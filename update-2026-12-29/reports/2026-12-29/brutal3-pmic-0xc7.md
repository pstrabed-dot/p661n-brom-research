# Brutal-3 sudut 3: peta efek register PMIC cmd 0xc6/0xc7 — P661N, 29 Des 2026

Offline + web publik. HP tidak disentuh, tidak ada uji perangkat/pesan.
Bahan: `preloader_b_143_8ysh.img` (4.194.304 B, SHA-256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`,
VA = file + 0x1FFF10). Catatan: hash ini **beda** dari dump di
fuzz-preloader-protokol.md (`0a8b7957…`); semua offset di bawah
diverifikasi ulang langsung di file tugas ini, bukan disalin.
Label bukti: **[KODE]** terbukti disassembly binary ini,
**[PUBLIK]** datasheet/driver/log publik, **[INFER]** inferensi.

## Vonis ringkas

1. **Power-cycle terkendali tanpa cabut baterai: HIDUP, keyakinan
   tinggi.** Register `PPCCTL0 0xa08` bit0 = `RG_PWRHOLD` — fungsi
   internal preloader sendiri 0x237c64 menulis bit itu persis sebagai
   PMIC_POWER_HOLD(hold) [KODE]. Host bisa RMW via 0xc6+0xc7.
   Dengan USB/charger terpasang, power-off PMIC lazimnya bangun lagi
   sebagai charger boot [INFER dari string boot-status preloader];
   tanpa charger unit tetap mati sampai pwrkey/charger. Ini memberi
   retry handshake/slot tanpa cabut baterai, **tetapi tidak mengubah
   slot/misc** — retry-count bootctrl hanya berkurang bila LK benar
   jalan dan mencoba slot [INFER, konsisten fuzz-preloader-parser §5].
2. **Set boot-reason yang mengubah jalur boot berikutnya: BERSYARAT,
   keyakinan sedang.** Yang bisa diset host bukan PONSTS (status
   latch), melainkan flag persisten yang dibaca preloader boot
   berikutnya: `SYSTEM_INFO_CON0 0xd9a` bit0 = flag 2sec-reboot
   [KODE: fg_set_2sec_reboot 0x2065d8 menulis reg itu], RTC
   SPAR/alarm/BBPU [PUBLIK+KODE string], dan konfigurasi
   long-press/watchdog PMIC. Efek realistis: klasifikasi boot
   (2sec/WDT/RTC vs charger/KPOC vs pwrkey), bukan mode
   fastboot/meta/BROM.
3. **Register pembuka auth/storage: MATI, keyakinan tinggi.** Tidak
   ada register PMIC yang menyentuh SLA, seccfg, efuse SoC,
   BOOT_MISC0/USBDL, atau isi UFS. PMIC hanya daya/clock/RTC/charger
   analog. Satu-satunya jembatan ke storage adalah **mematikan rail
   UFS** (VUFS/VIO18/VM18) — itu sabotase daya, bukan akses; hipotesis
   fallback BROM-nya di §5, bersyarat rendah–sedang, belum terbukti.
4. **Efek destruktif nyata: HIDUP.** Buck/LDO inti (VCORE/VPROC/
   VS1/VUFS/VUSB) dan proteksi OC/PG bisa dimatikan/digeser host
   pra-auth. Nilai misi: nol untuk unbrick, risiko: unit bisa
   power-off/loop/corrupt UFS bila rail storage diputus saat tulis.
   Jangan uji di unit brick/HP satu-satunya; donor saja, keputusan user.

## 1. Handler 0xc6/0xc7 terverifikasi [KODE]

Dispatcher 0x208930, rantai cmp: 0xc6 di 0x208a8c → 0x208f38;
0xc7 di 0x208a92 → badan inline 0x208a96. Helper send16 0x208718 /
recv16 0x208774, keduanya **big-endian** (byte tinggi dulu,
0x20871a/0x20878c). Format paket sesudah sync `a0 0a 50 05` +
echo cmd (mekanisme fuzz-preloader-protokol §3):

| Cmd | Host → device | Device → host | Efek |
|---|---|---|---|
| 0xc6 | BE16 `reg` | echo BE16 `reg`, BE16 `0`, BE16 `status`; bila status=0: BE16 `nilai` (0x208f38–0x208f7e) | baca reg PMIC 16-bit |
| 0xc7 | BE16 `reg`, BE16 `val` | echo `reg`, echo `val`, BE16 `0` **sebelum** tulis (0x208ac2–0x208ac6), lalu BE16 `status` hasil tulis (0x208ad6→0x208fe8) | tulis reg PMIC 16-bit penuh |

- Lebar: alamat 16-bit, data 16-bit. Keduanya memanggil
  `pmic_read_field 0x2379f8(reg,&out,mask=0xffff,shift=0)` /
  `pmic_write_field 0x237a38(reg,val,mask=0xffff,shift=0)`
  (movw r2,#0xffff di 0x208ace/0x208f60). **Tanpa whitelist alamat**
  di dispatcher maupun wrapper: wrapper hanya RMW mask/shift
  (0x237a22–0x237a28 baca; 0x237a62–0x237a74 tulis), low-level
  `0x238f5c/0x238f6a → 0x238e18` hanya menolak reg/val >16-bit
  (error 3/4 di 0x238ed4/0x238ed8) dan mode bukan 0/1 (error 2).
  Karena mask penuh, 0xc7 = tulis absolut; RMW bit harus dilakukan
  host sendiri (0xc6 dulu, ubah bit, 0xc7 balik) — protokol loop
  tanpa timeout memungkinkan rangkaian banyak tulis [KODE].
- Status error low-level: 2=mode, 3=reg>16bit, 4=val>16bit,
  7=pwrap belum init (0x238e3a–0x238e40 cek bit init MMIO).
  Host tidak bisa memicu 2/3/4 (lebar paket sudah 16-bit); 7 hanya
  bila pwrap init gagal — maka preloader sendiri pun tak jalan jauh.
- Bus: **PMIF/PWRAP** (PMIC wrapper, SPI-like proprietary), bukan
  SPMI dan bukan I2C. Low-level 0x238e18 menulis MMIO AP
  `0x10026880–0x10026894` (literal pool 0x238f00–0x238f10):
  WDATA lalu CMD = `reg | (write<<29)` (0x238e9e–0x238ea8), poll
  status FSM (ubfx bit3:1, tunggu 6 untuk baca 0x238ee0–0x238ee6).
  String error wrapper: `[PMIC]Reg[0x%x] pmic_wrap read/write … fail`
  (VA 0x258d6d/0x258d97). Publik: MT6359 "interfaced … using SPI
  interface by a proprietary hardware called PMIC wrapper or pwrap"
  (commit message MediaTek, via git.ti.com di §7).

## 2. Chip PMIC platform ini: MT6359 utama, bukan MT6358 [KODE]

- String binary: `[MT6359] …` banyak (VA 0x256bc3 dst),
  `MT6359 PF_CODE=%d is wrong for MT6833` (0x2592d5),
  `pmic_init_setting` 0x238a08 menulis `0xfb4 = 0x6359` (0x238a30)
  dan memeriksa PF code (ubfx bit13:3 == 5, 0x238a10–0x238a16).
  SWCID dibaca dari reg 0xa (wrapper 0x237abc; publik MT6359_SWCID
  =0xa). Jadi chip utama yang diakses 0xc6/0xc7 = **MT6359**
  (varian VP/P tidak dibedakan binary; jangan klaim suffix).
- Dua chip lain ada tapi **tidak terjangkau 0xc6/0xc7**:
  MT6360 sub-PMIC charger/Type-C via I2C (`mt6360_pmic.c` path
  string 0x257140, `mt6360_write_byte`, `mtk_subpmic` 0x258741) dan
  MT6315 buck CPU via SPMI (`mt6315_spmi_probe` 0x2641cc,
  `[MT6315]S%d BUCK_OC…` 0x2569fd). Keduanya butuh bus lain yang
  tidak diekspos protokol preloader. Konsekuensi: register charger
  utama (arus/tegangan charge, PD) **di luar jangkauan**; yang
  terjangkau di MT6359 hanya deteksi charger/BC dan fuel gauge.
- Publik penguat arsitektur MT6833: Galaxy A22 5G mainline
  "MT6359 fuel gauge, MT6360 charger" (github Dodaskot/a22x-mainline,
  §7) — platform sama, unit beda, label [PUBLIK] pendukung saja.

## 3. Peta register berbahaya (alamat = ruang MT6359 16-bit)

Sumber alamat: konstanta di binary ini [KODE] + header publik
MT6359 [PUBLIK]. Bit yang tidak disebut = tidak terverifikasi,
jangan ditebak dari chip saudara tanpa label.

### 3.1 Reset / power-off / long-press / watchdog PMIC

| Reg | Nama | Bukti & bit |
|---|---|---|
| 0xa08 | PPCCTL0, bit0 RG_PWRHOLD | [KODE] 0x237c64 PMIC_POWER_HOLD: tulis bit0=arg (0x237c88–0x237c92), baca balik, print POWER_HOLD; arg>1 ditolak, arg=0 memanggil 0x2316a4 dulu. [PUBLIK] nama PPCCTL0/RG_PWRHOLD dari driver poweroff MT6358 (keluarga sama) — nama [INFER], fungsi [KODE] |
| 0x14a / 0x14c / 0x14e | TOP_RST_MISC / _SET / _CLR | [KODE] dibaca 0x237e22; pmic_wdt_set 0x238078: `0x14c=0x20; 0x14e=0x2; 0x14c=0x1` lalu baca 0x14a. [PUBLIK] layout keluarga: bit0 RG_WDTRSTB_EN, bit1 RG_WDTRSTB_MODE, bit5 RG_WDTRSTB_DEB, bit8 key-mode/home, bit9 RG_PWRKEY_RST_EN, bit13:12 long-press TD; 0x14a=reg, 0x14c=SET alias (lore 2026-11-26, §7). Urutan pmic_wdt_set cocok persis bit5 set, bit1 clear, bit0 set → layout berlaku di MT6359 ini [KODE+PUBLIK] |
| 0xa12 | STRUP_CON12 | [KODE] log `[PMIC]STRUP_CON12[0x%x]` dibaca 0x237e0c; pmic_init 0x23828a unlock 0xa3a=0x4729 lalu clear bit10, bit9, lock 0xa3a=0; fungsi 0x237b58 (smart-reset?) unlock, clear bit12, set bit13, clear bit15:14, lock. [INFER] bit9–15 = konfigurasi long-press/smart-reset STRUP; arti per bit belum terverifikasi publik untuk MT6359 |
| 0xa3a | STRUP wkey/unlock | [KODE] pola berulang: tulis 0x4729 → ubah reg STRUP → tulis 0 (0x237b5a, 0x23828a, 0x238a42). Tanpa unlock, tulis STRUP tertentu mungkin diabaikan HW [INFER]; host bisa meniru urutan ini via 0xc7 beruntun |
| 0xa10 | STRUP (PWRHOLD terkait?) | [KODE] check-boot 0x237f66 menulis bit0=1 (unlock? tidak, langsung) dan bit0=arg di akhir 0x237fb2 |
| 0x10 | ? (status/control awal) | [KODE] 0x237f66 menulis bit0/bit8 bergantian dengan arg — kelas enable/clear status, arti belum terpetakan |
| 0x150 / 0x152 | TOP_RST_STATUS / _CLR | [KODE] dibaca 0x237ce4/0x237e52, di-clear via tulis `0x152 = status\|0x78` (0x237e92–0x237e9a). Status reset terakhir; tulis 0x150 langsung kemungkinan tak berefek [INFER] |
| 0xc / 0xe | PONSTS / POFFSTS | [KODE] dibaca check-boot 0x237cf8/0x237d1e, bit-bitnya menentukan klasifikasi (pwrkey bit1/3 dari reg 0xc; POFFSTS bit5,6,13 dst). Latch status HW; forging via tulis tidak terbukti bisa [INFER: RO/W1C] |
| 0x16/0x18, 0x1a/0x1c, 0x1e | PG_SDN_STS0/1, OC_SDN_STS0/1, BUCK_OC_SDN_STATUS | [KODE] dibaca+dilog 0x237d3c–0x237de6. Status power-good/over-current shutdown |
| 0x1430 / 0x1440 | BUCK_OC_SDN_EN / THERMALSTATUS (urutan log) | [KODE] dibaca 0x237d82/0x237d98; 0x1430 ditulis 0xff di jalur arg=0 (0x237f96). Mematikan proteksi OC = risiko HW [INFER] |
| 0x2a | TOPSTATUS | [KODE] wrapper 0x237ad8 baca bit0 dibalik = pwrkey pressed; dipakai handshake skip-enum. [PUBLIK] MT6359_TOPSTATUS=0x2a, pwrkey bit1 di driver keys — bit persis beda konteks, jangan samakan |
| 0xa16 | ? (charger/boot?) | [KODE] dibaca bit14:5 (mask 0x3ff shift5) di 0x237c18/0x2381e6, nilai <<5 dilog; kelas status charger/CHRDET [INFER] |
| 0xa0e / 0xa1a / 0xa88 | STRUP_CON?/STRUP_CON4/? | [KODE] 0xa0e dibaca check-boot, bit0+POFFSTS bit7 → boot-reason=1 (0x237f24–0x237f3a); 0xa1a dibaca bit3:2; 0xa88 bit0 dibaca 0x237b24 sesudah cek subpmic |

### 3.2 Boot reason / RTC / flag persisten

| Reg | Nama | Bukti & efek |
|---|---|---|
| 0xd9a | SYSTEM_INFO_CON0 (FG), bit0 | [KODE] fg_set_2sec_reboot 0x2065d8: bila subpmic+FG siap, tulis bit0=1, print `[fg_set_2sec_reboot]set PMIC_RG_SYSTEM_INFO_CON0_ADDR` (0x24fa45). Flag dibaca boot berikut (string `rtc_2sec_reboot_check`, `pmic: 2sec reboot!` 0x258919). Host set bit ini + power-cycle → boot berikut terklasifikasi 2sec-reboot [INFER kuat] |
| 0x588 | RTC_BBPU | [PUBLIK] MT6359_RTC_BBPU=0x588 (header MediaTek). Bit keluarga: PWREN0, BBPU2, AUTO3, CLRPKY4, RELOAD5, CBUSY6, KEY 0x43<<8 (TF-A mt8173 rtc.h, chip beda — [INFER] layout). [KODE] string rtc_bbpu_power_on/down ada di binary |
| 0x5b8/0x5ba | RTC_SPAR0/1 | [PUBLIK] header MT6359. Spare retained selama VRTC hidup; dipakai flag antar-boot oleh firmware [INFER]. Tulis RTC butuh urutan write-trigger (0x5c2 WRTGR, 0x5bc PROT, POWERKEY1/2 0x5b0/0x5b2 [PUBLIK]) — satu tulis 0xc7 tunggal mungkin tidak latch |
| 0x5b4/0x5b6, 0x590–0x5ac | RTC_PDN1/2, alarm TC/AL | [PUBLIK] header. Alarm + BBPU power-down = bangun terjadwal [INFER]; nilai misi rendah |
| 0x5c4/0x5ae | RTC_CON / OSC32CON | [PUBLIK] header. Mengacaukan = RTC/boot-time rusak, bukan jalur auth |
| — | RG_RSV_SWREG | [KODE] string log ada (0x259070) tapi alamat tidak berhasil diikat ke konstanta di audit ini. **Tidak diklaim.** Kandidat flag SW antar-boot bila alamat ketemu |

Klasifikasi boot yang dibaca preloader dari status di atas
(string VA 0x25882e–0x258a90): RTC boot, subpmic/pmic power
exception (OC/PG), long power key, 2sec reboot, power miss,
continue-reboot → force full PMIC reset, WDT normal/bypass-pwrkey,
power key, USB/charger, unknown. Host hanya bisa memengaruhi
inputnya (flag 2sec, RTC, konfigurasi reset, power-cycle nyata),
bukan menulis hasil klasifikasinya langsung.

### 3.3 Charger / fuel gauge (bagian MT6359 saja)

- Charger daya utama = MT6360 I2C, **tidak terjangkau** (§2).
  Di MT6359: blok FG 0xd00-an (0xd08/0xd0a/0xd14…0xd9a dipakai
  kode FG [KODE] scan konstanta), AUXADC 0xc58/0xc5a/0xc5c
  di-unlock/ditulis pmic_init_setting (0x238a90) lalu dikembalikan
  0, CHRDET status 0xa16/0xa88 [INFER]. Menggeser kalibrasi FG/
  AUXADC bisa membuat preloader salah baca VBAT (string
  `[PL][BATTERY] No Charger, Power OFF!` 0x25002b) → power-off
  paksa atau lolos cek baterai lemah [INFER]. Bukan auth.
- 0xe08 bit0 tulis / 0xe0a bit0 baca (wrapper 0x237af8/0x237b06,
  caller IsUsbCableIn 0x207462): kelas deteksi kabel USB [KODE
  pemakaian, nama INFER]. Memalsukan status kabel di PMIC tidak
  mengubah enumerasi USB SoC.

### 3.4 Rail daya / storage / clock

Alamat CON0 dari header publik MT6359 [PUBLIK], pemakaian di
binary [KODE] untuk sebagian (0x1d08 VUSB bit0=1 di 0x237baa;
0x1d40/0x1d64 bit0 ditulis kode USB/charger):

- Buck: VPU 0x1488, VCORE 0x1508, VGPU11 0x1588, VMODEM 0x1688,
  VPROC1 0x1708, VPROC2 0x1788, VS1 0x1808, VS2 0x1888, VPA 0x1908.
- LDO storage/IO: VEMC 0x1cb8, VIO18 0x1ca8, VM18 0x1d88,
  **VUFS 0x1d98**, VUSB 0x1d08, VEFUSE 0x1bc8, VSRAM_* 0x1e88+.
- Tabel pmic_init_setting (0x264796, 164 entri reg/val/mask/shift
  [KODE]) memprogram antara lain 0xa08,0xa0c,0xa10,0xa12,0x14a,
  buck/LDO ANA_CON dan MON — bukti ruang reg ini memang
  dikonfigurasi firmware tiap boot; perubahan host **tidak
  persisten** melewati pmic_init boot berikutnya kecuali reg
  latch/flag (§3.2) atau PMIC tidak reset (lihat §5).
- Clock: TOP_CLK_TRIM 0x388 dibaca [KODE]; blok DCXO 0x790-an
  di tabel init. Mengacaukan = hang/crash, bukan bypass.

## 4. Nilai per pertanyaan tugas

| Efek | Vonis | Keyakinan | Dasar |
|---|---|---|---|
| Power-off terkendali (PWRHOLD=0) | **Hidup** | Tinggi | [KODE] 0x237c64 + RMW host via 0xc6/0xc7 |
| Power-cycle penuh tanpa cabut baterai (charger terpasang) | **Hidup bersyarat** | Sedang–tinggi | PWRHOLD [KODE]; bangun-lagi karena CHRDET [INFER dari boot-status charger + perilaku keluarga MTK]. Tanpa charger = mati sampai pwrkey |
| Retry handshake/DA/TXWIN sesudah hang preloader | **Hidup** (bila sesi 0xc7 masih terjangkau) | Sedang | Loop protokol tanpa timeout; tapi bila preloader sudah hang total sebelum dispatcher, 0xc7 tidak terjangkau — power-cycle hanya dari sesi yang masih hidup |
| Mengubah slot/retry misc | **Mati** | Tinggi | Slot di UFS misc; PMIC tak menyentuh storage. Power-cycle hanya memberi LK kesempatan mencoba lagi bila LK jalan |
| Set boot-reason 2sec (0xd9a bit0) + cycle | **Bersyarat** | Sedang | [KODE] penulis flag + string pembaca; efek persis ke mode (lewati KPOC?) belum terbukti |
| Forging PONSTS/POFFSTS/TOP_RST_STATUS | **Mati** (kemungkinan besar) | Sedang | Latch status HW, di-clear via alias 0x152 [KODE]; tidak ada bukti writable |
| RTC SPAR/alarm/BBPU flag & wake | **Bersyarat** | Sedang | [PUBLIK] alamat; butuh urutan WRTGR; siapa membaca SPAR di jalur brick tidak diketahui |
| Long-press/WDT PMIC reconfig (0x14a,0xa12) | **Hidup** (konfigurasi) | Tinggi untuk 0x14a, sedang 0xa12 | [KODE] pmic_wdt_set + unlock STRUP. Bisa melemahkan/mempercepat reset HW; tidak membuka auth |
| Charger arus/PD (MT6360) | **Mati** | Tinggi | Bus I2C tidak diekspos; 0xc6/0xc7 hanya PMIF MT6359 |
| FG/AUXADC kalibrasi digeser | **Hidup** (sabotase ukur) | Sedang | [KODE] reg FG/AUXADC ditulis firmware; efek ke cek VBAT [INFER] |
| Rail UFS/inti dimatikan | **Hidup** (destruktif) | Tinggi alamat, sedang efek persis | [PUBLIK] CON0 + [KODE] pola bit0 LDO |
| Buka SLA/auth/seccfg | **Mati** | Tinggi | Tidak ada reg PMIC di rantai verifikasi DA/SLA |
| Masuk BROM/USBDL via PMIC | **Mati langsung; bersyarat tidak langsung §5** | Tinggi / rendah–sedang | BOOT_MISC0/USBDL di SoC, bukan PMIC |

## 5. Hipotesis turunan: rail UFS mati + reset AP tanpa reset PMIC

Satu-satunya jembatan PMIC→jalur boot yang belum tertutup:
matikan VUFS (0x1d98) dan/atau VIO18/VM18 via 0xc7, lalu reset
**AP saja** (cmd 0x80/WDT whitelist, bukan PWRHOLD) sehingga
setting PMIC bertahan; BootROM gagal baca preloader dari UFS →
fallback BROM/USBDL? Penentang: (1) urutan PSEQ PMIC saat RESETB
mungkin menyalakan lagi rail sequence tanpa peduli SW EN;
(2) BootROM mungkin mengaktifkan rail sendiri; (3) WDTRSTB_EN
bit0 0x14a yang diset pmic_wdt_set bisa mengubah reset AP menjadi
full PMIC reset sehingga setting hilang — host bisa clear bit itu
dulu via SET/CLR alias, tapi arti MODE bit1 belum pasti;
(4) fallback BootROM MT6833 saat UFS gagal belum terbukti
(ekstrapolasi D12 brutal2). **Vonis: bersyarat, keyakinan
rendah–sedang, hanya layak donor dengan capture, sesudah Phoenix
unit brick aman. Bukan instruksi eksekusi.**

Sebaliknya yang pasti: PWRHOLD power-cycle menjalankan ulang
keputusan BootROM yang sama (preloader UFS) — tidak menciptakan
BROM, tidak mengubah auth, tidak mengubah slot.

## 6. Sisa tidak tahu (jangan diklaim)

- Arti per-bit STRUP_CON12 0xa12, reg 0x10, 0xa0e, 0xa16, 0xa88,
  alamat RG_RSV_SWREG, dan apakah tulis PONSTS/POFFSTS berefek.
- Apakah PWRHOLD=0 dengan USB terpasang di unit ini bangun lagi
  sendiri atau menunggu pwrkey (perilaku CHRDET board-level).
- Persistensi setting rail melewati reset AP/WDT/full-reset.
- Build unit matot bisa beda; register MT6359 varian VP vs P.
- Datasheet MT6359 penuh tidak publik resmi; peta bit di sini
  dari binary + header/driver publik, bukan datasheet vendor.

## 7. Sumber primer publik (URL verbatim dari pencarian)

- Header register MT6359 (MediaTek, lore): https://lore.kernel.org/linux-mediatek/1580958411-2478-3-git-send-email-Wen.Su@mediatek.com/
- Layout TOP_RST_MISC + 0x14a/0x14c SET alias MT6359P: https://lore.kernel.org/linux-input/20261126000706.15649-1-iasnezhkov@gmail.com/
- MT6359 TOPSTATUS/keys: https://lore.kernel.org/linux-mediatek/20220426135313.245466-3-fparent@baylibre.com/T/
- Log boot Genio MT6359 (alamat TOP_RST_STATUS 0x150, PONSTS 0xc, POFFSTS 0xe, STRUP_CON12 0xa12, TOP_RST_MISC 0x14a): https://forum.digikey.com/t/genio-520-720-evaluation-kit-getting-started/67657
- PPCCTL0 0xa08 RG_PWRHOLD (MT6358, keluarga sama): https://git.whataco.de/medvedych/cosmo-linux618/src/commit/f9c293c91d10bb4eca80186e9e801af746365a77/kernel/delta/drivers/power/reset/mt6358-poweroff.c
- MT6833 + MT6359 FG + MT6360 charger (platform sama): https://github.com/Dodaskot/a22x-mainline
- Urutan power-on MT6359VP/A (salinan datasheet, lemah): https://www.scribd.com/document/758332750/Mt6359-Mt6359vp-A-Group-a-Power-on-Sequence-1
