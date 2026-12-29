# Gerbang (b) BOOT_MISC0 vs permanent-disable — bedah BootROM publik 29 Des 2026

Pertanyaan: record GFH_BROM_SEC_CFG `m_cmd_mode_permanent_dis = 0xc975e033`
di preloader P661N — apakah BootROM menghormati USBDL flag
`BOOT_MISC0=0x444CFFFD` meski permanent-disable aktif? Kalaupun parkir
PID 0x0003, cmd-enabled atau cmd-disabled?

Tanggal akses semua sumber web: 29 Des 2026. Web publik + file lokal saja,
tidak ada HP disentuh, tidak ada uji tulis.

## Vonis gerbang (b): GAGAL (keyakinan tinggi, ±90–95%)

Bukan "tetap terbuka". Urutan cek BootROM terbaca langsung dari dump
BootROM publik 4 SoC MediaTek, dan polanya identik di keempatnya:

1. `check_brom_cmd_disabled()` dipanggil **sebelum** keputusan USBDL.
2. Bila ia mengembalikan locked (efuse ATAU GFH permanent-disable),
   BootROM **melompati seluruh keputusan USBDL** — flag BOOT_MISC0
   tidak pernah dibaca di jalur itu — dan langsung lanjut memuat
   preloader.
3. Flag USBDL hanya dibaca di dalam fungsi keputusan USBDL, yang hanya
   tercapai bila locked == false.

Akibat untuk P661N (preloader utuh terbaca, record `0xc975e033` ada):
tulis `0x444CFFFD` + reset **tidak memarkir BROM sama sekali** — bukan
parkir cmd-disabled, melainkan balik normal ke preloader PID 0x2000.
Tidak ada handshake BROM, Kamakiri2 tidak bisa mulai. Ini menutup
gerbang (b) secara mekanisme, di atas gerbang (a) RST_CON yang sudah
condong gagal (`gerbang-rstcon-lk.md`).

Sisa 5–10% ketidakpastian: dump BootROM MT6833 persis tidak ada di
arsip publik yang ditemukan; vonis adalah ekstrapolasi dari
MT6761/MT6765/MT6768/MT6853 yang kode ceknya identik bentuk, konstanta,
dan alamat registernya. Bukan bukti perangkat P661N.

## Bukti primer: dump BootROM publik dibedah langsung

Arsip komunitas dump mask-ROM: Zenofex/SoC-BootROMs (48 image MediaTek
MT65xx–MT68xx; tidak ada MT6833 di katalog).
URL: https://github.com/Zenofex/SoC-BootROMs (akses 29 Des 2026)

Empat dump diunduh dan dibedah Thumb (Capstone) sesi ini:

| SoC | ukuran | sha256 |
|---|---|---|
| MT6761 | 131072 | `7edbaadf29abc2cb7cdd8f4edde830d5eb987196a0cda2a72f0706de33c19614` |
| MT6765 | 131072 | `102847bbbaf36683df46ba7d5114257fcf66b8fdf630134a0d9c82f0aac3842c` |
| MT6768 | 131072 | `557da6f0ff48c1d404f23eb8e014a0903dee8f3520bdd739ea40b2c51eeb710e` |
| MT6853 | 98304 | `3074310746e0375d002d95c70d36af8a100f94e44de61f9c6e5fcb2f4029c16d` |

URL pola: `https://raw.githubusercontent.com/Zenofex/SoC-BootROMs/main/mediatek/mt6765.bootrom.bin`
(dan mt6761/mt6768/mt6853), akses 29 Des 2026.

### 1. Cek flag USBDL (BOOT_MISC0) — semantik persis

MT6765 `0x20d4` (identik MT6761 `0x2088`, MT6768 `0x1fd8`, MT6853 `0x4370`;
pool literal `0x1001a080` di keempatnya):

```
0x20d4 ldr  r0, [pc]        ; 0x1001a080 BOOT_MISC0
0x20d6 ldr  r0, [r0]
0x20d8 movw r1, #0x444c
0x20dc cmp  r1, r0, lsr #16 ; magic atas == 0x444C ?
0x20e0 bne  fail
0x20e2 lsls r1, r0, #31     ; bit0 USBDL_BIT_EN harus 1
0x20e4 beq  fail
0x20e6 lsls r0, r0, #30     ; bit1 USBDL_BROM harus 0
0x20e8 bmi  fail
       return 1
```

Terbukti: nilai yang diterima persis kelas `0x444Cxxxx` bit0=1 bit1=0,
jadi `0x444CFFFD` benar dan `0x444CFFFF` ditolak — cocok driver kaeru
yang membersihkan USBDL_BROM (`lead-bootmisc-web.md`).

Satu-satunya pemanggil cek flag ini (MT6765): `0x1e44`, di dalam fungsi
keputusan USBDL `0x1e14`. Timeout dari bit [15:2] dibaca fungsi
`0x20fa` (`ubfx r0,r0,#2,#14`), dipanggil `0x1d06` saat init struktur
keputusan. Tidak ada pembaca BOOT_MISC0 lain di jalur boot.

### 2. check_brom_cmd_disabled — GFH permanent-disable

MT6765 `0xbddc` (MT6761 `0xbca8`, MT6768 `0xc1ac`, MT6853 `0xea80`),
bentuk identik keempatnya:

```
bl   efuse_is_brom_cmd_disabled   ; !=0 -> code|=0x8000, locked=1
movs r0, #8                       ; GFH_BROM_SEC_CFG
bl   get_bl_gfh
cbz  r0, skip                     ; GFH tidak ada -> tidak mengunci
ldr  r0, [r0, #0x2c]              ; m_cmd_mode_permanent_dis
ldr  r1, [pc]                     ; 0xc975e033 (pool: MT6765 0xbe70,
cmp  r0, r1                       ;  MT6761 0xbd3c, MT6768 0xc234,
bne  skip                         ;  MT6853 0xeb08)
orr  code, code, #0x4000
movs locked, #1
skip:
movs r0, #7                       ; GFH_BROM_CFG: 'R' (UART) -> bit0,
...                               ;  'U' (USB) -> bit1 cmd_dis_bitfield
return locked
```

Catatan penting: bila header preloader tidak terbaca/tidak ada,
`get_bl_gfh(8)` mengembalikan NULL dan permanent-disable **tidak**
mengunci. Itulah sebabnya test point / hapus header preloader membuka
BROM cmd — GFH-nya hilang, bukan flag yang menang. Di P661N preloader
utuh dan terbaca (unit parkir di preloader), jadi cabang NULL ini
tidak berlaku.

### 3. Urutan di main: permanent-disable menang, flag tak dibaca

Pemanggil tunggal `check_brom_cmd_disabled` di tiap dump, pola identik:

MT6765 main `0xb580`:
```
0xb598 bl   0xdd90          ; muat header BL (sumber GFH)
0xb5a8 bl   0xbddc          ; check_brom_cmd_disabled()
0xb5ac cbnz r0, 0xb5f0      ; locked -> lompat
...                         ; (hanya bila tidak locked:)
0xb5de bl   0x1e14          ; keputusan USBDL (di dalamnya cek flag)
0xb5e8 cmp  r5, #1 / #2     ; hasil: masuk USBDL / timeout / lanjut
0xb5f0 b    0xb69e          ; jalur muat+jump preloader
```

Sama persis: MT6761 `0xb474 bl 0xbca8; cbnz -> 0xb4bc`, keputusan USBDL
`bl 0x1dc8` hanya sesudahnya; MT6768 `0xb9c4 bl 0xc1ac; cbnz -> 0xba0e`,
keputusan `bl 0x1d18`; MT6853 `0xe296 bl 0xea80; cbnz -> 0xe2e0`,
keputusan `bl 0x40b0`. Di keempatnya cabang locked melompati panggilan
keputusan USBDL seluruhnya.

Tambahan: bahkan bila tidak locked, bit1 cmd_dis_bitfield (GFH_BROM_CFG
USB-disable 'U') juga melompati keputusan USBDL
(MT6765 `0xb5d8 lsls #30; bmi 0xb69e`). Untuk P661N ini tidak relevan —
permanent-disable sudah mengunci lebih dulu.

**Terbukti (4 dump, keyakinan sangat tinggi untuk SoC-SoC itu): siapa
menang = GFH permanent-disable. Flag BOOT_MISC0 tidak punya jalur
mengalahkan locked; ia hanya pemicu masuk USBDL pada perangkat yang
BROM cmd-nya memang tidak dikunci.**

## Koroborasi literatur

- Shomy, "Hacking the Kyocera KY-42C" (MT6761, terbit 6 Jul 2026):
  dekompilasi `check_brom_cmd_disabled()` yang sama persis (efuse bit8,
  `m_cmd_mode_permanent_dis == 0xc975e033` -> locked, kode 0x4000;
  GFH_BROM_CFG 'R'/'U'), dan "later on the BootROM checks whether USBDL
  is allowed". Firmware baru KY-42C menyalakan BROM Cmd Perm Dis di
  preloader dan BROM USBDL mati; penulis menyimpulkan jalan keluar
  teoritis hanya hapus preloader / test point (GFH hilang), lalu
  memakai exploit preloader — tidak pernah mencoba/mengklaim flag
  USBDL sebagai penembus. URL: https://itssho.my/blog/article/unlocking-kyocera-ky42c
  (akses 29 Des 2026)
- README shomy/kyocera-ky-42c-unlock: "bootrom usbdl has been disabled
  via the BROM SECCFG GFH. This means that BROM USBDL is not available".
  URL: https://git.kaerulabs.com/shomy/kyocera-ky-42c-unlock (akses 29 Des 2026)
- Dokumen MTK Secure Boot (salinan publik): "BROM command is permanently
  disabled once the pre-loader is downloaded to target" — kebijakan
  desain yang sama, walau dokumen lama (era MT6735/SECRO).
  URL: https://www.ziliaoku.com/res/info_0c94a715e70348bd8768e5725e2f3367.html
  (akses 29 Des 2026)
- kaeru (R0rt1z2): driver USBDL + board Huawei kobe2/modena1, Motorola
  malta/borag menulis `0x444CFFFD` dengan urutan lock/RST_CON/relock
  dari LK yang sudah unlocked; commit kobe2 menyebut cara lama masuk
  bootrom hanya test point dan metode flag menggantikannya.
  URL: https://github.com/R0rt1z2/kaeru/issues/23 ;
  https://git.kaerulabs.com/r0rt1z2/kaeru/src/commit/dcdf8c63f432d56363a764ad4439232a50104829/board/huawei/board-kobe2lte.c
  (akses 29 Des 2026)

## Kenapa sukses kaeru tidak membuktikan flag mengalahkan permanent-disable

Perangkat kaeru (Moto E22 MT6765, Huawei MatePad T8 MT8768, Enjoy 10e,
Moto E7 family) berhasil parkir BROM via flag dari LK unlocked. Tetapi
tidak ada satu pun sumber yang menunjukkan preloader perangkat-perangkat
itu membawa `m_cmd_mode_permanent_dis = 0xc975e033`. Penjelasan yang
konsisten dengan kode BootROM MT6765 di atas: GFH permanent-disable di
perangkat itu tidak disetel (locked==false), sehingga keputusan USBDL
tercapai dan flag bekerja sebagaimana desainnya. "Hanya bisa test
point" sebelum kaeru cukup dijelaskan oleh tidak adanya pemicu
software (tombol/flag) yang terjangkau user, bukan oleh permanent-disable.

Pertanyaan persis tugas — pernahkah flag terbukti memarkir BROM
cmd-enabled di perangkat secured + permanent-disable set? **Tidak
ditemukan satu pun kasus publik.** Dan kode BootROM 4 SoC menunjukkan
mekanisme itu memang tidak ada: locked melompati pembacaan flag.
Secured (SBC/DAA, config 0x5 P661N) sendiri bukan pengunci USBDL —
yang mengunci adalah efuse/GFH cmd-disable; SLA DA2 tetap urusan
sesudah DA jalan dan tidak berubah oleh flag.

## Inferensi ke MT6833/P661N — batasnya

- Terbukti: mekanisme + urutan di MT6761/6765/6768/6853; alamat
  BOOT_MISC0 `0x1001a080`, magic `0x444C`, konstanta `0xc975e033`,
  offset field GFH `+0x2c`, tipe GFH 8/7 — semuanya sama dengan yang
  ditemukan di preloader P661N lokal (whitelist usbdl, record MMM).
- Inferensi (keyakinan tinggi): BootROM MT6833 memakai kode keputusan
  yang sama; MT6768/MT6853 adalah saudara segenerasi terdekat dan
  polanya tidak berubah antar generasi yang teramati. Dump MT6833
  persis tidak ditemukan publik (katalog SoC-BootROMs tidak memuatnya;
  pencarian mtkclient hanya payload Kamakiri2, bukan dump ROM).
- Asumsi dari konteks terkunci: record `0xc975e033` di preloader stok
  adalah yang dibaca BootROM unit brick (preloader utuh terbaca).
  Bila header preloader unit ternyata tidak terbaca BootROM, cabang
  NULL berlaku dan kesimpulan berbalik — tetapi gejala unit (parkir
  preloader PID 0x2000, DA lolos) justru membuktikan header terbaca.

## Akibat praktis

Lead tulis BOOT_MISC0 dari host mati di dua gerbang independen:
(a) RST_CON retention condong tidak ter-setel dan host tidak bisa
menyetelnya; (b) kalaupun flag bertahan, permanent-disable membuat
BootROM tidak pernah membacanya selama header preloader utuh.
Uji tulisnya sendiri non-destruktif (balik ke preloader), tapi nilai
informasinya sekarang rendah: hasil yang diramalkan kode adalah
PID tetap 0x2000. Satu-satunya jalan flag ini hidup adalah bila GFH
permanent-disable hilang dari header yang dibaca BootROM — yang
merupakan wilayah force-BROM/hapus-header, bukan flag.

## Sumber (semua akses 29 Des 2026)

1. Dump BootROM MT6761/MT6765/MT6768/MT6853, Zenofex/SoC-BootROMs —
   https://github.com/Zenofex/SoC-BootROMs (raw per file di
   raw.githubusercontent.com/Zenofex/SoC-BootROMs/main/mediatek/).
   Dibedah langsung sesi ini; hash di tabel atas.
2. Shomy, Hacking the Kyocera KY-42C —
   https://itssho.my/blog/article/unlocking-kyocera-ky42c
3. shomy/kyocera-ky-42c-unlock README —
   https://git.kaerulabs.com/shomy/kyocera-ky-42c-unlock
4. kaeru issue #23 (Moto E22) — https://github.com/R0rt1z2/kaeru/issues/23
5. kaeru board-kobe2lte —
   https://git.kaerulabs.com/r0rt1z2/kaeru/src/commit/dcdf8c63f432d56363a764ad4439232a50104829/board/huawei/board-kobe2lte.c
6. MTK Secure Boot doc (salinan publik) —
   https://www.ziliaoku.com/res/info_0c94a715e70348bd8768e5725e2f3367.html
7. Lokal: `lead-bootmisc-web.md`, `gerbang-rstcon-lk.md` (folder sama).
