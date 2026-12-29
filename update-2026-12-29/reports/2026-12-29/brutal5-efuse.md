# Brutal-5 sudut 2: efuse/secure-boot config penentu BROM cmd-disable — P661N MT6833, 29 Des 2026

Offline + web publik. HP tidak disentuh. Pemilik unit brick anonim.
Bahan: preloader `preloader_b_143_8ysh.img` (4.194.304 B, sha256
`44a9722d…717d9`, VA=file+0x1fff10), LK `lk_b_135_88ez.img`
(2.097.152 B, sha256 `a487d88c…68a`), DA `MT6833_2.bin` (771.152 B,
sha256 `fd05df0a…02`), pembanding lokal Samsung SM-A146P preloader
`paket-b-fw/preloader_a146p_ezk1.img` (sha256 `b53cfdc4…031`).
Ledger mati tidak dibuka: combo, crash, Force-BROM bersyarat,
BOOT_MISC0 praktis mati, Kamakiri2 syarat BROM, DA2-FIFO mati.

## Vonis ringkas (bertahap, diperbarui di bawah)

1. **BROM cmd-disable di P661N BUKAN ditentukan config 0x5.**
   Config 0x5 = tiga bit efuse SBC/SLA/DAA di register
   `0x11c10060` bit1/bit3/bit2 (getter preloader, §1). Pengunci
   BROM cmd adalah dua sumber terpisah di `check_brom_cmd_disabled()`
   BootROM: (a) efuse brom-cmd-disable (bit8 menurut dekompilasi
   publik MT6761 — register persis MT6833 belum terbukti), ATAU
   (b) GFH_BROM_SEC_CFG `m_cmd_mode_permanent_dis=0xc975e033` di
   header preloader. Di P661N (b) **terbukti ada** (file 0x10e8);
   status (a) **tidak diketahui dan tidak perlu diketahui** selama
   header preloader utuh terbaca — (b) saja sudah mengunci.
   Keyakinan tinggi (binary lokal + 4 dump BootROM publik,
   brutal-bootmisc-permanent-disable.md).
2. **Variasi antar-brand MT6833 terbukti di GFH, bukan (terbukti)
   di efuse:** preloader Samsung A146P lokal GFH type8 +0x2c = **0**
   (tidak ada permanent-disable), P661N = `0xc975e033`. Type7
   (BROM_CFG) keduanya sama kecuali field timeout. Jadi unit
   MT6833 yang BROM-nya bisa cmd-enabled ada secara desain —
   yang header preloader-nya tidak membawa permanent-disable dan
   efuse-nya tidak dibakar. Itu keputusan build/vendor, bukan
   variasi unit/region yang teramati.
3. **Pra-auth yang bisa dibaca host:** target config (cmd 0xd8,
   SBC/SLA/DAA), MEID (0xe1), SOCID (0xe7), BOOT_MISC0 + WDT + SRAM
   (whitelist READ32), HRID hanya via DA2 devctrl 0x40013 pra-SLA.
   Register efuse mentah `0x11c10060`/`0x11c10140` di luar
   whitelist — tidak bisa dibaca langsung pra-auth. LK
   `oem get_socid` bersyarat LK tercapai. Detail §3.

## 1. Efuse config 0x5 — register dan bit persis [KODE]

Empat getter berurutan di preloader, semua membaca register yang
sama (pool literal file 0x4db90 dst = `0x11c10060`):

| Getter VA | Isi | Bit reg 0x11c10060 | Pemakai terbukti |
|---|---|---|---|
| 0x24db08 | `and r0,#1` | bit0 | (belum ada caller BL ditemukan scan ini) |
| 0x24da94 | `ubfx r0,#1,#1` | bit1 | cmd 0xd8→config bit0; 0x249620/0x2496ac (tipe sec 0x22); 0x2274fa; 0x24a3c4 |
| 0x24dae8 | `ubfx r0,#2,#1` | bit2 | cmd 0xd8→config bit2 |
| 0x24daf8 | `ubfx r0,#3,#1` | bit3 | cmd 0xd8→config bit1; main 0x22b1ae (seclib_brom_meta_mode/META DIS) |

Handler cmd 0xd8 di 0x208d98–0x208dbc: `bl 0x24da94`→bit0,
`bl 0x24daf8`→orr #2, `bl 0x24dae8`→orr #4, send32. Nama bit
config (konvensi usbdl/mtkclient, konsisten log publik
`[SBA:ON][SLA:OFF][DAA:ON]`): bit0=SBC/SBA, bit1=SLA, bit2=DAA.
Jadi config 0x5 ⟺ reg `0x11c10060` bit1=1 (SBC), bit3=0 (SLA
BROM/preloader mati), bit2=1 (DAA). SLA DA2 internal Transsion
bukan bit ini — itu gerbang EMSG di DA2 sesudah DA jalan.

Catatan: bit3 yang sama dipakai main sebagai META DIS
(`seclib_brom_meta_mode`, string file 0x55403; `%s META DIS`
0x5541c) — satu bit efuse menggerbangi SLA-BROM dan meta mode
sekaligus di build ini. Bit0 getter 0x24db08 tanpa caller BL
dalam scan ±0x200f10–0x26a000: kandidat bit lain (mis. JTAG/
debug) **tidak diklaim** tanpa bukti pemakai.

## 2. Pengunci BROM cmd — efuse vs GFH [KODE + PUBLIK]

Urutan BootROM (4 dump publik MT6761/6765/6768/6853, laporan
brutal-bootmisc): `check_brom_cmd_disabled()` = efuse
brom-cmd-disabled (bit8, dekompilasi Shomy MT6761) ATAU GFH
type8 +0x2c == `0xc975e033` → locked, keputusan USBDL dilompati.
GFH type7 `m_brom_cmd_dis` ('R'/'U') bitfield terpisah.

Header lokal terverifikasi ulang sesi ini (parse GFH 0x1000):

| Record | P661N | Samsung A146P |
|---|---|---|
| type7 len 0x64 @0x1044 | word+8=0x90, sisanya 0, +0x58=0x1388 | word+8=0x90, sisanya 0, +0x58=0x2ffff |
| type2 len 0x14 @0x10a8 | 0, 0x10, 0x80 | identik |
| type8 len 0x30 @0x10bc | +0x2c (file 0x10e8) = `0xc975e033` | +0x2c = **0** |

Preloader P661N sendiri mem-parse ini: 0x249400 loop record,
type8 +0x2c==0xc975e033 (0x2494e0–0x2494f4) → flag struct +0x20;
`is_BR_cmd_disabled` 0x23c6c4 = sec-type getter 0x249620 harus 1
(tipe 0x11 lolos; 0x22 gerbang efuse bit1 via 0x24da94) DAN
0x249530 out (flag +0x20) nonzero. Konstanta 0xc975e033 juga di
pool kode file 0x49604. Samsung: konstanta hanya di pool kode
(file 0x47d4c), tidak di header.

Artinya: permanent-disable P661N adalah **keputusan build
Transsion** yang ditanam di header preloader yang ditandatangani,
bukan sifat silikon MT6833 dan bukan (terbukti) efuse yang
dibakar. Samsung memilih tidak menanamnya di build A146P ini.

## 3. Bisa dibaca dari mana pra-auth — peta persis

| Jalur | Yang terbaca | Syarat | Bukti |
|---|---|---|---|
| Preloader cmd 0xd8 | config bit0-2 saja (SBC/SLA/DAA) | handshake preloader, tanpa auth | handler 0x208d98–0x208dbc [KODE] |
| Preloader 0xe1 / 0xe7 | MEID 16B (0x24919c) / SOCID 32B (0x2491cc) | sama | fuzz-preloader-protokol §3 |
| Preloader READ32 0xd1 | hanya WDT 0x10007000/0x1000, BOOT_MISC0 0x1001a080/4, SRAM 0x11f10000/0x1000 | sama | validator 0x23cc38, tabel file 0x688d0/0x688e0 |
| DA1 devctrl (22 registry) | info eMMC/UFS/RAM/versi/baseband/USB speed; **nol** efuse/HRID | DA1 stok lolos DAA | fuzz-da1-semua-handler §1–2; sbc_get internal 0x238244=bit1 0x11c10060 hanya gerbang sram_write_test mati |
| DA2 devctrl pra-SLA (4) | 0x40013 challenge struct 0x44: HRID16 di +0x14 (+ulang +0x24); 0x2000B EMSG; 0x2000C; 0x40016 | DA2 jalan, sebelum SLA | fuzz-da2-praauth §1; lead-hrid-emsg §2 |
| DA2 pasca-SLA | cmd_read/write_efuse, READ/WRITE/LOCK OTP, RPMB (string DA file 0xa5200/0xa4f69/0xa2701) | **SLA lolos dulu** — mati pra-auth | brutal4-permukaan-baru N3 |
| LK fastboot | `oem get_socid` handler file 0x2a2c8 (r2=1,r3=0: jalan locked), `oem dump` 25 partisi, getvar | LK tercapai (bersyarat isi partisi slot aktif) | brutal3-parser-lk §3; brutal4-lk-terjangkau |

Yang **tidak** bisa dibaca pra-auth dengan jalur mana pun di atas:
register efuse mentah `0x11c10060` (termasuk bit8 kandidat
brom-cmd-disable), HRID dari preloader (0x11c10140 di luar
whitelist), isi seccfg/OTP/RPMB. Jadi status efuse bit8 unit
brick **tidak terukur** dari host pra-auth; satu-satunya bacaan
yang tersedia adalah config 0xd8 (bit SBC/SLA/DAA saja) dan HRID
via DA2. Kontras MT6761 KY-42C: di sana whitelist BROM read32
mencakup devinfo 0x11c50000 sehingga efuse bisa di-dump dari BROM
(Shomy) — di P661N whitelist preloader tidak mencakup efuse, dan
BROM-nya sendiri terkunci GFH.

## 4. Efuse brom-cmd-disable: bit8, dan LK yang membakarnya

- MT6761 (dump BootROM + dekompilasi Shomy, akses 29 Des 2026):
  `efuse_is_brom_cmd_disabled() = (DAT_11c50060 >> 8) & 1`;
  di KY-42C nilainya 0 — pengunci murni GFH firmware baru.
  https://itssho.my/blog/article/unlocking-kyocera-ky42c
- MT6833: register sec-ctrl yang sama kelasnya di `0x11c10060`
  (pool literal PL file 0x4db90/0x4dbe4/0x4dbf4/0x4dd74/0x4dd84,
  LK file 0xd6438, DA file 0x3bc2c/0x676a0; DT LK `efuse@11c10000`
  file 0x113278; nol literal 0x11c50060 di ketiga binary).
  Bit8 sebagai brom-cmd-disable di MT6833 = **inferensi layout
  sama, keyakinan sedang** — tidak ada dump BootROM MT6833 dan
  tidak ada getter bit8 yang ditemukan di PL/LK/DA lokal.
- LK P661N memuat mesin pembakarnya: string file 0xd5e54
  `[Run-Time] SEC_LOCK = %x`, 0xd5e70 `Already blow
  Disable_BROM_CMD: %d, read_data = 0x%x`, 0xd5eb4 `first time
  blow Disable_BROM_CMD`, 0xd5f24 `This field can only be blown
  once!`, plus `androidboot.blow_disbrom=%d` (brutal4 N3).
  Pola sama yang dilaporkan publik di LK Oppo/OnePlus Android 12:
  update LK membakar efuse penutup BROM (XDA DN2103, akses
  29 Des 2026). Apakah LK build ini benar-benar membakar pada
  boot normal unit retail, dan apakah unit brick sudah terbakar,
  **belum terbukti offline** — string membuktikan kemampuan,
  bukan kejadian. Ini tidak mengubah vonis: GFH saja sudah
  mengunci selama header preloader utuh; efuse hanya menentukan
  apakah BROM cmd tetap mati *sesudah* header hilang (force-BROM/
  test-point/rail-UFS hipotesis brutal4) — di situlah bit8
  menjadi gerbang penentu yang belum terukur.
- PL juga punya `EFUSE Self Blow` file 0x58c0f (xref VA 0x237028,
  konteks init internal, bukan cmd host; brutal4 N3).

## 5. Variasi antar unit/region/build/brand MT6833

Config yang dilaporkan host **bukan** satu angka tetap MT6833.
Dua lapis perbedaan harus dipisah:

**(a) Pelaporan preloader vs BROM.** Preloader P661N cmd 0xd8
hanya mengembalikan 3 bit (0x5). BROM mengembalikan bit lebih
banyak: decode terkoreksi SWJTAG=0x8, EPP=0x10, CERT=0x20,
MEMREAD=0x40, MEMWRITE=0x80, CMD_C8=0x100 (commit koreksi
mtkclient fork Shomy, akses 29 Des 2026:
https://git.kaerulabs.com/shomy/mtkclient/commits/commit/22b70becc6b9fd0fdd0f30ee0d537f544431aaea).
Log lama yang menulis "SWJTAG True" untuk 0xe7/0x5 memakai mask
salah geser — jangan pakai labelnya, pakai bitnya. Dengan decode
benar: 0xe7 = SBC+SLA+DAA+CERT+MEMREAD+MEMWRITE; 0xe5 =
SBC+DAA+CERT+MEMREAD+MEMWRITE (SLA mati); 0xe1 = SBC saja +
CERT+MEMREAD+MEMWRITE. P661N di BROM (hipotetis, belum pernah
teramati) diramalkan 0xe5 bila bit atas efuse-nya sama kelas
unit lain — ramalan, bukan fakta.

**(b) Efuse SBC/SLA/DAA memang beda antar brand/build** (log
publik, akses 29 Des 2026):

| Unit/brand | Config teramati | Arti | Sumber |
|---|---|---|---|
| Itel P661N (Transsion) | 0x5 preloader | SBC+DAA, SLA-BROM mati (SLA pindah ke DA2 internal) | binary+ledger lokal |
| Realme 8 5G / Narzo 30 5G (Oppo) | 0x5 preloader | sama persis P661N | Hovatek thread-46239; 4pda Narzo 30 5G |
| Xiaomi Redmi Note 10 5G / Poco M3 Pro | 0xe7 BROM | SBC+SLA+DAA semua hidup | XDA 4506697; GSM-Forum Hydra Poco M3 Pro |
| REVVL/TCL (T-Mobile) | 0xe7 BROM | semua hidup | XDA 4518851; Hovatek 45526/49085 |
| Cricket Dream | 0xe1 BROM | SBC saja, SLA+DAA mati → "unprotected", Kamakiri jalan | XDA 4706839 |
| Samsung A146P | GFH type8=0 (header lokal); config host belum teramati sesi ini | permanent-disable tidak ditanam | binary lokal §2 |

Jadi SLA-BROM hidup/mati adalah pilihan efuse vendor saat
produksi (Xiaomi/TCL membakar SLA+DAA, Transsion/Oppo hanya
DAA lalu SLA di DA, Cricket hampir polos). Variasi antar-unit
se-model/se-region: **tidak ditemukan bukti publik** — efuse
dibakar per batch produksi vendor, bukan per unit; yang per-unit
hanya HRID/MEID/SOCID. Variasi antar-build: GFH permanent-disable
bisa ditambah/dihapus antar firmware (KY-42C membuktikan arah
menambah; Samsung A146P build 20261117 tidak menanamnya),
dan LK bisa membakar efuse bit8 sesudah update (§4) — itu
variasi build yang nyata, bukan region.

## 6. Unit MT6833 BROM cmd-enabled terbukti publik — kenapa

Ya, banyak, dan mekanismenya konsisten dengan §2/§5:

1. **Xiaomi/REVVL/TCL config 0xe7**: parkir BROM (tombol/test
   point/preloader crash era lama), handshake jalan, Kamakiri2
   payload terkirim, config sesudah payload 0x0/0xe0 (log Hydra
   Poco M3 Pro, TCL T767W). Cmd-enabled karena GFH
   permanent-disable tidak ditanam vendor itu dan efuse bit8
   belum dibakar pada build era itu.
2. **Cricket Dream 0xe1**: BROM cmd-enabled + SLA/DAA mati →
   mtkclient "Device is unprotected… Bypassing security" tanpa
   auth sama sekali.
3. **Samsung A146U/A146P**: repo publik triath/samsung-mtk-brom-rescue
   (Nov 2026) menulis bootchain via mtkclient BROM lalu Odin;
   konsisten dengan GFH type8=0 di preloader A146P lokal §2.
   (repo triath/samsung-mtk-brom-rescue; URL verbatim hasil
   pencarian tidak bersih, tidak dikarang — lihat §Sumber)
4. **Oppo/Realme 0x5**: BROM cmd-enabled di era preloader-crash,
   lalu vendor menutup lewat patch preloader + (keluarga Oppo)
   blow efuse LK; log 2026 Oppo MT6833 menunjukkan jalur
   preloader DA dengan SLA:OFF, bukan BROM (brutal3-web §3).

Kenapa P661N beda: bukan silikon, bukan config 0x5 (Realme
0x5 yang sama pernah BROM cmd-enabled), melainkan **GFH
permanent-disable yang ditanam Transsion di header preloader**
(+ kemungkinan efuse bit8 terbakar LK, belum terukur). Selama
header itu utuh terbaca BootROM, tidak ada pemicu host
(combo/flag/crash — ledger mati) yang memarkir BROM cmd-enabled.

## 7. Vonis akhir + keyakinan + sisa tidak tahu

- Penentu BROM cmd-disable P661N = GFH type8 `0xc975e033`
  (terbukti, file 0x10e8) ATAU efuse bit8 sec-ctrl `0x11c10060`
  (layout inferensi MT6761, status unit tidak terukur pra-auth).
  Config 0x5 (SBC bit1 + DAA bit2, SLA bit3 mati di reg yang
  sama) menentukan auth DA, **bukan** cmd-disable. Keyakinan
  tinggi untuk GFH+config; sedang untuk bit8 MT6833.
- Brand MT6833 beda di dua tuas vendor: efuse SLA/DAA dan GFH
  permanent-disable. Samsung lokal membuktikan tuas kedua mati;
  Xiaomi/TCL/Cricket/Realme membuktikan tuas pertama bervariasi.
  Unit BROM cmd-enabled publik ada dan dijelaskan penuh oleh
  kedua tuas itu; tidak ada misteri per-unit.
- Nilai untuk misi: nol jalur baru. Satu-satunya pertanyaan
  efuse yang masih menentukan masa depan hipotesis lama
  (force-BROM/rail-UFS/test-point donor) adalah bit8 terbakar
  atau tidak — dan itu tidak bisa dibaca pra-auth dari host
  (§3), hanya dari log LK/expdb bila LK tercapai
  (`androidboot.blow_disbrom`, `[Run-Time] Already blow…` di
  dump log) atau dump efuse pasca-SLA. Jangan bakar sesi
  capture untuk ini; catat saja bila log LK/expdb ketangkap.
- Sisa tidak tahu: dump BootROM MT6833 tidak ada; bit8 persis
  MT6833 inferensi; apakah LK build ini membakar bit8 di boot
  normal; config BROM P661N (ramalan 0xe5) belum teramati;
  GFH brand lain (Xiaomi/Oppo/Transsion model lain) tidak
  dibedah binary sesi ini, hanya log config publik.

## Sumber web (akses 29 Des 2026)

- Shomy KY-42C (efuse bit8, GFH): https://itssho.my/blog/article/unlocking-kyocera-ky42c
- Koreksi mask target-config: https://git.kaerulabs.com/shomy/mtkclient/commits/commit/22b70becc6b9fd0fdd0f30ee0d537f544431aaea
- Xiaomi MT6833 0xe7 BROM: https://xdaforums.com/t/solved-no-recovery-no-fastboot-is-there-a-way-back.4506697/
- Poco M3 Pro Hydra 0xe7→0x0: https://forum.gsmhosting.com/vbb/f1065/xiaomi-poco-m3-pro-5g-m2103k19pg-frp-remove-hydra-tool-done-3415389/
- Realme 8 5G 0x5: https://www.hovatek.com/forum/thread-46239-page-2.html
- Cricket Dream 0xe1 unprotected: https://xdaforums.com/t/bricked-cricket-dream-preloader-wiped.4706839/post-89853700
- REVVL 0xe7: https://xdaforums.com/t/will-anyone-even-bother-to-port-any-custom-recovery-or-custom-rom-to-this-phone.4518851/post-89685932
- LK blow Disable_BROM_CMD (OnePlus/Oppo): https://xdaforums.com/t/stock-full-rom-oxygenos_11-3_a-20-eu-dn2103-unbrick-guide.4366985/page-13
- Samsung MT6833 BROM rescue: hasil pencarian GitHub triath/samsung-mtk-brom-rescue (URL verbatim hasil pencarian tidak bersih; tidak dikarang di sini)
