# Lead BOOT_MISC0/USBDL_FLAG — sisir web publik 29 Des 2026

Tanggal akses semua sumber: 29 Des 2026. Read-only, tanpa login/kontak.
Label: [source]=kode publik, [log]=log perangkat, [klaim]=klaim vendor/blog.

## Vonis ringkas

Nilai magic persis yang ditulis source publik: **`0x444CFFFD`**
= `USBDL_MAGIC 0x444C0000 | USBDL_TIMEOUT_MASK 0x0000FFFC | USBDL_BIT_EN 0x1`.
Bit `USBDL_BROM 0x2` justru **dibersihkan** driver kaeru
(`usbdl_reg &= ~USBDL_BROM`), jadi jangan tulis `0x444CFFFF`.

Dua gerbang menentukan, dua-duanya belum tertutup untuk P661N:
1. **RST_CON retention tidak bisa diset host.** Whitelist tulis preloader
   hanya `0x1001a080` len 4 (BOOT_MISC0) + WDT. `MISC_LOCK_KEY 0x1001a100`
   dan `RST_CON 0x1001a108` di luar whitelist. Bila bit retention
   BOOT_MISC0 belum 1 dari boot, nilai yang ditulis host hilang saat reset
   dan host tidak punya jalan menyalakannya.
2. **BR cmd permanent-disable kemungkinan besar membatalkan USBDL.**
   Record MMM P661N `0xc975e033` adalah persis
   `GFH_BROM_SEC_CFG.m_cmd_mode_permanent_dis`. BootROM
   `check_brom_cmd_disabled()` mengunci USBDL bila field itu ada, selama
   preloader utuh terbaca. Tidak ada bukti publik flag USBDL mengalahkan
   permanent-disable; desain force-brom recovery (gerbang
   is_BR_cmd_disabled=1 lalu hapus header preloader) justru menyiratkan
   GFH harus hilang dulu agar BROM cmd hidup.

Jadi lead ini **hidup sebagai uji murah non-destruktif, tapi peluang
parkir BROM cmd-enabled rendah** sampai dua gerbang di atas terbukti
sebaliknya di unit. Kalaupun parkir 0x0003 dengan cmd enabled, barulah
Kamakiri2 mengubah segalanya (lihat §4).

## 1. Source publik: nilai, mode, SoC

[source] kaeru driver USBDL (commit 2c7749f, git.kaerulabs.com):
- `BOOT_MISC0_OFFSET 0x80`, `MISC_LOCK_KEY_OFFSET 0x100`,
  `RST_CON_OFFSET 0x108` dari `CONFIG_SECURITY_AO_BASE`.
- `MISC_LOCK_KEY_MAGIC 0xAD98`, `USBDL_BIT_EN BIT(0)`,
  `USBDL_BROM BIT(1)`, `USBDL_TIMEOUT_MASK GENMASK(15,2)=0xFFFC`,
  `USBDL_MAGIC 0x444C0000`.
- `mtk_set_boot_mode(mode, timeout_ms)`: timeout digeser ke mask,
  mode nonzero -> set BIT_EN, mode 0 -> clear BIT_EN, **selalu clear
  USBDL_BROM**, OR magic, lalu urutan lock/RST_CON/relock/tulis flag.
- `mtk_reboot_emergency()` = set boot mode + WDT reset.
  URL: https://git.kaerulabs.com/r0rt1z2/kaeru/commit/2c7749f93bd556e3b1a809f146b0585bc8f7ad68?style=split&whitespace=ignore-eol&show-outdated=

[source] Board kaeru menulis alamat absolut SECURITY_AO=0x1001a000:
Huawei MatePad T8 kobe2lte/wifi, Huawei Enjoy 10e modena1, Motorola
malta (E7 family) dan E22/borag — semua pola identik:
`0x1001A100=0xAD98; 0x1001A108|=1; 0x1001A100=0;
0x1001A080=0x444C0000|0xFFFC|1; reset`.
Commit message kobe2: satu-satunya cara lama masuk bootrom = test point,
metode ini menggantikannya, termasuk via komunikasi Preloader (FACTORYM).
URL: https://git.kaerulabs.com/r0rt1z2/kaeru/src/commit/dcdf8c63f432d56363a764ad4439232a50104829/board/huawei/board-kobe2lte.c
URL: https://github.com/R0rt1z2/kaeru/issues/23

[source] SECURITY_AO base 0x1001a000 juga di dtsi MT6785
(security_ao syscon@1001a000 reg 0x1000).
URL: https://git.tuxy.dev/tuxy/begonia-pmos/src/branch/main/patches/modem/0100-begonia-modem-bringup-2026-11-21.patch

Tidak ditemukan source publik MT6833/MT6768 spesifik untuk register ini.
Alamat 0x1001a080 di P661N cocok whitelist bedah lokal, itu bukti
terkuat base yang sama; semantik bit diasumsikan sama = inferensi.

## 2. MISC_LOCK melindungi apa

[source] Kernel MTK security_ao.c (mt6873, masp/asfv2): komentar persis
"configure to make misc register live after system reset" lalu urutan
unlock MISC_LOCK_KEY -> RST_CON |= RST_CON_BIT(idx) -> relock -> baru
tulis BOOT_MISC2. URL:
https://os.unplugged.com/werunplugged/unplugged-kernel/src/commit/d30235b04cd3197d935dd42181b0730359fa010c/drivers/misc/mediatek/masp/asfv2/mach/mt6873/security_ao.c

Kesimpulan: lock melindungi **RST_CON** (bit retention per register
BOOT_MISC), bukan penulisan BOOT_MISC itu sendiri — kaeru dan kernel
sama-sama menulis BOOT_MISC sesudah relock. Bit0 RST_CON = retention
BOOT_MISC0 (kaeru `RST_CON |= 1` untuk USBDL_FLAG di offset 0x80).

Konsekuensi host P661N: whitelist hanya BOOT_MISC0. Bila RST_CON bit0
sudah 1 (diset preloader/LK/kernel saat boot normal — belum terukur,
bisa dibaca host? whitelist read mencakup 0x1001a080 len4 saja menurut
laporan protokol; RST_CON di luar), tulis magic + reset WDT cukup.
Bila bit0=0, nilai hilang saat reset dan lead mati dari host.

## 3. BR cmd disabled vs USBDL flag

[source/log RE] Blog shomy Kyocera KY-42C MT6761 (6 Jul 2026,
https://itssho.my/blog/article/unlocking-kyocera-ky42c): BootROM
`check_brom_cmd_disabled()` membaca efuse bit dan GFH preloader;
`m_cmd_mode_permanent_dis == 0xc975e033` -> locked=true, kode 0x4000;
GFH_BROM_CFG bisa disable UART ('R')/USB ('U') terpisah. Firmware baru
mengunci BROM USBDL hanya lewat flag GFH itu (efuse tidak dibakar);
jalan keluar teoritisnya hapus preloader atau test point, karena GFH
hilang. Penulis akhirnya pakai exploit preloader, bukan USBDL flag.

P661N: record MMM tipe 8 field file 0x10e8 = 0xc975e033 persis (bedah
lokal), dan is_BR_cmd_disabled() cenderung 1. Itu field yang sama.
Artinya selama preloader utuh, BootROM punya alasan permanen menolak
BROM cmd. Urutan cek USBDL flag vs check_brom_cmd_disabled di BootROM
MT6833 tidak ada di publik; tidak ada kasus Transsion/secure-boot di
mana flag USBDL terbukti mengalahkan permanent-disable. Klaim vendor
UMT "Force BROM may not work on new security, use Test Point instead"
untuk Transsion MT6833 konsisten dengan itu [klaim].
URL: https://t.me/s/umtdongle?before=1214

Inferensi desain: force-brom recovery digerbangi is_BR_cmd_disabled=1
karena tujuannya menghapus GFH pembawa permanent-disable itu. Kalau
flag USBDL saja cukup, fitur hapus header tidak perlu ada.

## 4. Sesudah parkir BROM: DA/auth config 0x5

Parkir saja tidak mengubah config: SBC+DAA aktif, SLA BROM/preloader
inactive, SLA DA2 tetap. DA stok lolos tapi tulis kena SLA server;
DA generik ditolak DAA.

Yang berubah hanya bila BROM cmd benar-benar enabled: Kamakiri2
payload MT6833 publik ada dan terbukti di MT6833 brand lain
[log XDA: kamakiri2 payload terkirim, DA xflash jalan, GPT terbaca;
target config contoh 0xe7 SBC/SLA/DAA semua True].
URL: https://xdaforums.com/t/resolved-please-help-me-get-back-to-stock-rom.4504227/
Payload patcher menonaktifkan SBC/DAA/SLA di sesi BROM (fusebuffer),
sehingga DA tak bertanda tangan bisa menulis. Untuk P661N config 0x5
belum ada log sukses; gerbangnya persis cmd-enabled di atas.

Bila parkir tapi cmd disabled: tidak ada handshake, Kamakiri tidak
bisa mulai, hasil setara tidak masuk BROM. Power cycle berikutnya
kembali normal karena header preloader utuh dan flag timeout habis/
direset BROM — non-destruktif, itu nilai uji ini.

## Uji penentu termurah (urutan)
1. Baca BOOT_MISC0 + (bila whitelist read mengizinkan di luar laporan)
   RST_CON sebelum apa pun; catat nilai awal.
2. Tulis 0x444CFFFD ke 0x1001a080, baca balik (bukti tulis nempel).
3. Reset via whitelist WDT 0x10007000. Amati PID: 0x0003 parkir vs
   0x2000 balik preloader vs hang.
4. Bila 0x0003: handshake BROM + target config; cmd enabled atau tidak
   langsung terbaca. Baru sesudah itu Kamakiri2 dinilai.
