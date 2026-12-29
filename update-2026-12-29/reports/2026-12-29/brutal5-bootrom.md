# Brutal5 Sudut 1 — BootROM MT6833 tidak langsung (29 Des 2026)

Fokus tunggal: cara masuk BROM 0x0003 cmd-enabled Itel P55 5G P661N
MT6833, lewat dump BootROM SoC saudara yang BELUM dibedah.
Unit brick dianonimkan. Offline/web publik; HP tidak disentuh.

Ledger mati (tidak didaur ulang): combo/download key, crash preloader,
Force-BROM mati bersyarat, BOOT_MISC0/USBDL praktis mati
(permanent-disable GFH 0xc975e033 mendahului USBDL; dump
MT6761/6765/6768/6853), Kamakiri2 syarat BROM, test point tak
terbit + hardware ditolak, DA2-FIFO mati.
Acuan: brutal4-gabungan-29des.md, brutal3-gabungan-29des.md,
brutal-bootmisc-permanent-disable.md (folder ini).

Label: [KODE] = dibaca langsung dari dump/binary sesi ini;
[PUBLIK] = sumber publik dibuka; [EKSTRAP] = ekstrapolasi ke MT6833.

## Tahap 1 — katalog dump (berjalan)

(menyusul)

### Katalog [PUBLIK] 29 Des 2026

Zenofex/SoC-BootROMs (48 image MediaTek, commit a43e2695, dibuka
29 Des 2026): https://github.com/Zenofex/SoC-BootROMs
Modern segenerasi MT6833 yang ada: MT6761, MT6765, MT6768, MT6771,
MT6789, MT6853, MT6855, MT6877, MT6893, MT6895 (+ lama MT65xx/67xx/81xx/83xx/87xx).
TIDAK ada: MT6833, MT6835, MT6878, MT688x, MT6873, MT6781/6785 —
nol dump publik di katalog ini; pencarian web sesi ini tidak
menemukan katalog dump BootROM MTK lain yang memuatnya
(penumbra/mtkclient = payload, bukan dump ROM).

Sudah dibedah putaran lalu: MT6761/6765/6768/6853.
Baru dibedah sesi ini [KODE]: MT6877 (96KiB, sha256 c92d848d…),
MT6855 (128KiB, 16a3ddb7…), MT6789 (128KiB, fa847757…),
MT6893 (128KiB, 27481e78…), MT6895 (128KiB, c924bff1…),
MT6771 (128KiB, 133ff750…, generasi lebih tua, pembanding).
Hash MT6768/MT6853 unduhan ulang cocok laporan permanent-disable.

### Urutan keputusan main — identik bentuk di 6 dump baru [KODE]

check_brom_cmd_disabled: MT6877 0xe8ec, MT6855 0xf6e0, MT6789 0xf574,
MT6893 0xe7b8, MT6895 0xddac, MT6771 0xded8. Masing-masing pemanggil
tunggal di main, pool konstanta 0xc975e033 ada di keenamnya, cek
GFH tipe 8 field +0x2c, NULL -> tidak mengunci (bentuk sama laporan
lalu). Cek flag BOOT_MISC0 magic 0x444c ada di keenamnya
(movw #0x444c tunggal per dump).

Main (contoh MT6877, alamat lain di tabel bawah):
1. bl muat-header-BL (0xdf66); bl(9,0); bl ambil-nilai -> simpan;
   bl(9,1)  [sebelum check_brom di semua dump]
2. bl check_brom_cmd_disabled (0xe102); cbnz locked -> 0xe14c ->
   0xe194 jalur muat+jump preloader. Keputusan USBDL TIDAK dicapai.
3. Tidak locked: bit0 cmd_dis (UART 'R') == 0 -> bl keputusan-UART
   (0xe588); !=0 -> set flag 0x20, lompat handler cmd (0xe160);
   ==0 -> set 0x40, lanjut.
4. bit1 cmd_dis (USB 'U') set -> lompat 0xe194 (muat preloader),
   keputusan USBDL dilewati.
5. bl keputusan-USBDL (0x3ea8): hasil 1 -> bl tunggu-USBDL (0x3c64),
   !=0 -> set 2 -> handler cmd; ==0 -> set 0x10, log (0x1027,1),
   muat preloader. Hasil 2 -> set 0x10, log (0x1027,2), muat
   preloader. Hasil lain -> muat preloader.

| SoC | check_brom | caller main | locked lompat | keputusan USBDL | tunggu USBDL | handler cmd |
|---|---|---|---|---|---|---|
| MT6877 | 0xe8ec | 0xe102 | 0xe14c->0xe194 | 0x3ea8 | 0x3c64 | 0x8308 (via 0xe160) |
| MT6855 | 0xf6e0 | 0xea1c | bne 0xeaec | 0x3ff8 | 0x3d5c | 0x8418 (via 0xeab8) |
| MT6789 | 0xf574 | 0xe8ac | 0xe91e->0xe97a | 0x3d5a | 0x3abe | 0x809e (via 0xe946) |
| MT6893 | 0xe7b8 | 0xdfce | 0xe018->0xe060 | 0x3d40 | 0x3afc | 0x81a0 (via 0xe02c) |
| MT6895 | 0xddac | 0xd596 | 0xd5e0->0xd628 | 0x2eaa | 0x2c64 | 0x755a (via 0xd5f4) |
| MT6771 | 0xded8 | 0xd6a2 | 0xd6c6->0xd756 | 0x3ad4 | (menyusul) | (menyusul) |

Pengecualian bentuk: MT6855 + MT6789 punya cabang ekstra SEBELUM
keputusan USBDL (langkah 4b): bl 0x8488/0x810a; bila kembali 0 DAN
4 word di memori cocok 4 magic pool -> set flag 2, langsung handler
cmd, keputusan USBDL dilewati. MT6877/6893/6895/6771 tidak punya
cabang ini di main. Identifikasi magic + fungsi: tahap berikutnya.

Catatan: handler cmd yang sama juga dipanggil di awal jalur muat
preloader (MT6893 0xe060 bl 0x81a0; MT6895 0xd628 bl 0x755a) —
artinya fungsi itu bukan murni handler; perlu dibedah: kemungkinan
"cmd mode check / download agent gate" yang mengembalikan 1 bila
harus parkir. Tahap berikutnya.

Koreksi label tabel di atas: kolom "handler cmd" sebenarnya getter
efuse 0x11c10120/0x11f10130 bit12 (MT6893 0x81a0, MT6877 0x8308,
MT6855 0x8418, MT6789 0x809e, MT6895 0x755a); bit12==1 hanya
menjalankan sled 17 nop (anti-glitch/delay), lalu cabang sama.
Handler cmd sebenarnya sesudahnya (MT6855 0x104b8, dipanggil
0xeb66 bila bit status 0x22 ter-setel; jalur muat preloader
MT6855 0xeb16 bl 0xe77c lalu jump 0xe46e).

## Tahap 2 — isi keputusan USBDL [KODE] MT6877 0x3ea8 / MT6855 0x3ff8

Init struct keputusan (MT6877 0x3d2e, MT6855 0x3e76), bentuk identik:
- mode byte default 7 = bit0 key + bit1 flag + bit2 auto.
- GFH_BROM_CFG (tipe 7) ada + field+8 bit4 -> mode = byte[0x52]|3
  (bit2 auto bisa dimatikan GFH, bit0/1 selalu dipaksa hidup).
- GFH tidak ada + efuse base+0x20 bit2 -> bit2 auto dibersihkan.
- timeout default 0x9c40 = 40000 ms untuk ketiga mode; GFH field
  +0x58 (key, bit7) / +0x5c (flag, bit8) / +0xc (auto, bit1)
  menimpa; timeout flag BOOT_MISC0 bit[15:2] detik menimpa lagi
  (0x3fff = tanpa batas -> -1); lantai 0xbb8 = 3000 ms.
- download-key: global boot-mode == 3 (MT6877 byte 0x102870,
  MT6855 word 0x102dcc == 0x46464646) -> struct[4]=1.

Keputusan, urutan persis:
1. bit0 + key tertekan -> mode key, timeout key.
2. else bit1 + BOOT_MISC0 valid (magic 0x444c, bit0=1, bit1=0;
   alamat MT6877/6789/6893/6771 0x1001a080, MT6855/6895
   0x1c00b080) -> mode flag, timeout flag.
3. else bit2 auto -> fungsi auto adalah stub `return 1`
   (MT6877 0x3df2, MT6855 0x3f42): selalu terpilih.
4. Tidak ada mode -> return 0 -> muat preloader.
5. Mode terpilih -> init USB + tunggu enumerasi state==3
   (MT6855 0x5544; kick WDT tiap 5000 iterasi poll, keluar bila
   poll host/VBUS gagal): enumerasi gagal/tidak ada host ->
   return 2 -> muat preloader. Enumerasi sukses -> return 1.
6. Return 1 -> tunggu handshake 4 byte (MT6855 0x3d5c, byte ROM
   0x14a04, echo komplemen) sampai deadline mode; kick WDT tiap
   10000 ms, log "[USBDL] Waiting ... over 1 min" berkala.
   Handshake sukses -> handler cmd (parkir 0x0003 cmd-enabled,
   status bit 0x02). Timeout -> return 0 -> muat preloader.

UART (sebelum USB, hanya bila bit0 cmd_dis 'R' tidak setel):
jendela 150 ms handshake UART (MT6877 0xe588, 0x96 ms, byte ROM
0x13234); sukses -> handler cmd status 0x20. Gagal -> lanjut USB.
Ini jalur parkir selain download key, tapi tetap di belakang
gerbang locked yang sama.

Cabang magic MT6855/MT6789 saja [KODE]: state keamanan ter-encode
redundan di SRAM (pasangan 0x102d24/28 = fc9ea5db/47513826 dan
0x102d38/3c = 75ae6bc2/e934fd5a; pasangan lain 2c/30, 40/44,
48/4c dipakai cek anti-glitch di belasan titik) + efuse
0x11c10120 bit12 == 0 -> langsung handler cmd, melewati keputusan
USBDL. Konstanta magic nol di MT6768/6771/6853/6877/6893/6895.
Cabang ini tetap sesudah check_brom: locked atau USB-disable
tetap melompatinya. Bukan penembus permanent-disable; penulis
state tidak ditemukan sebagai store langsung di dump (init
keamanan), makna persis state belum teridentifikasi publik.
[EKSTRAP] MT6833 segenerasi MT6853/6877: cabang ini kemungkinan
tidak ada.

check_brom detail [KODE] keenam dump baru: efuse base+0x60 bit8
-> locked 0x8000; GFH8 +0x2c == 0xc975e033 -> locked 0x4000;
GFH7 byte[0x53]=='R' -> bit0, byte[0x54]=='U' -> bit1;
MT6877 tambahan reg 0x100056f0 bit16 -> bit1 (MT6855 stub 0);
bila bit0+bit1 dua-duanya setel, bit0 dibersihkan (UART dibuka
kembali, USB tetap mati). get_bl_gfh (MT6855 0x11c30): header
NULL / byte[0xd]<4 / half[0xe]>=0xff -> semua GFH NULL; tipe
0,2,3,7,8 hanya dikembalikan bila half[0xe]==0.

## Tahap 3 — celah antara permanent-disable dan fallback

| Skenario | Hasil di dump saudara [KODE] | Untuk unit brick [EKSTRAP] |
|---|---|---|
| Header preloader terbaca + permanent-disable (keadaan unit) | locked -> keputusan USBDL/UART/auto tidak pernah dicapai, flag/key/host tidak dibaca; langsung muat preloader | MATI, keyakinan ±95% (10 dump total sekarang: 6761/65/68/71/89, 6853/55, 6877, 6893/95 bentuk sama) |
| Storage gagal total / header NULL | get_bl_gfh NULL -> locked hanya dari efuse; mode default 7, auto stub=1 -> enumerasi USB sukses + handshake -> parkir cmd-enabled. GFH absen juga berarti efuse bit2 bisa mematikan auto, sisa key/flag | HIDUP bersyarat — inilah mekanisme force-BROM/rail-UFS yang sudah di ledger (mati bersyarat/lemah), bukan jalur baru; syaratnya header benar-benar tak terbaca + efuse cmd-disable mati (belum diketahui) |
| Header korup sebagian: GFH8 hilang/versi half[0xe]!=0, GFH lain ada | get_bl_gfh(8) NULL -> tidak locked -> keputusan tercapai | Bersyarat menulis header = wilayah force-BROM lama; dari host pra-auth tidak ada penulisnya. Bukan jalur baru |
| Header utuh tapi isi preloader korup / entry GFH0 NULL / load gagal | jalur muat: MT6855 0xe77c gagal -> fatal 0xe670(1): counter 'SR' di misc + RST_CON + trigger WDT reset, hang menunggu reset. Loop reset, tidak parkir BROM | MATI: crash/load-fail sesudah locked tidak membuka BROM (memperkuat ledger crash preloader) |
| Timeout handshake USBDL | return 0 -> muat preloader; WDT di-kick selama tunggu, tidak ada parkir permanen | MATI sebagai pemicu |
| USB enumeration gagal / host absen | return 2 -> muat preloader | MATI sebagai pemicu |
| Watchdog | kick berkala di tunggu enumerasi/handshake (10 dtk); fatal memakai WDT sebagai reset; tidak ada cabang "WDT expire -> parkir cmd" di main/keputusan | MATI: WDT hanya reset loop / dijaga hidup, bukan pintu |
| UART handshake 150 ms | parkir cmd via UART bila tidak locked + 'R' tidak setel | MATI di unit (locked mendahului); bukan celah |
| Magic state 6855/6789 | parkir langsung bila state cocok + bit12=0, tetap sesudah locked-check | MATI di unit; kemungkinan tidak ada di MT6833 |
| Download key / BOOT_MISC0 flag / auto | tiga mode keputusan, semua sesudah locked-check | MATI di unit (ledger lama, kini 10 dump) |

## Vonis akhir sudut 1 brutal5

- **Tidak ada jalur parkir BROM cmd-enabled baru.** Enam dump
  saudara yang belum dibedah (MT6877, MT6855, MT6789, MT6893,
  MT6895, MT6771) semuanya: permanent-disable/efuse locked
  melompati seluruh keputusan UART+USBDL (key/flag/auto),
  persis pola 4 dump lama. Total 10 SoC, nol pengecualian.
  Keyakinan ±95% untuk MT6833 [EKSTRAP]; sisa 5% = dump MT6833
  persis tidak ada publik (katalog 48 image Zenofex/SoC-BootROMs
  dibuka 29 Des 2026, MT6833/6835/6878/688x absen).
- **Satu-satunya celah mekanisme tetap yang lama:** header
  preloader tak terbaca -> GFH NULL -> tidak locked -> auto/key/
  flag parkir. Itu force-BROM (mati bersyarat) / rail UFS
  (lemah, donor-only) di ledger, bukan temuan baru. Nilai baru
  sesi ini: auto-mode stub return 1 + timeout/enumerasi/handshake
  terpetakan, jadi bila header hilang, parkir tidak butuh
  download key — cukup host USB enumerasi + handshake dalam
  timeout (default 40 dtk, lantai 3 dtk).
- **Fallback sesudah locked tidak ada:** load preloader gagal =
  fatal reset loop WDT + counter, bukan BROM. Timeout, enumerasi
  gagal, watchdog expire: semua balik muat preloader atau reset.
- Temuan sampingan terlabel: cabang magic anti-glitch hanya
  MT6855/MT6789; BOOT_MISC0 0x1c00b080 di MT6855/6895 vs
  0x1001a080 di MT6877/6789/6893/6771 (MT6833 yang terakhir,
  dari preloader lokal); get_bl_gfh mensyaratkan half[0xe]==0.

## Sumber primer (akses 29 Des 2026)

1. Dump MT6877/MT6855/MT6789/MT6893/MT6895/MT6771 (+ ulang
   MT6768/MT6853, hash cocok laporan lama), Zenofex/SoC-BootROMs
   https://github.com/Zenofex/SoC-BootROMs — dibedah Thumb
   langsung sesi ini, alamat + hash di tahap 1.
2. Lokal: brutal-bootmisc-permanent-disable.md,
   brutal3/4-gabungan-29des.md (folder ini).
