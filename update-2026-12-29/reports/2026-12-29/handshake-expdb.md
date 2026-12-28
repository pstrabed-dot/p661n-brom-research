# Bedah 29 Des 2026 — setter bUsbHandshakeSuccess + format expdb P661N

Offline/read-only murni. Tidak ada HP disentuh, tidak ada flash/tulis,
tidak ada kontak ke siapa pun. Bukan instruksi eksekusi.
Acuan: `bedah-28des/jalur-2-forcebrom.md` §4 dan §8 butir 1+6.

Bahan:
- `~/workspace/your_files/dump_preloader_ufs.bin`, 4.194.304 byte,
  SHA-256 `0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73`
  (dihitung ulang run ini, cocok laporan 28 Des), VA = file + 0x1FFF10,
  build `20250106-150845`.
- Sampel expdb sehat `~/workspace/user/files/expdb_14_2wgh.img`,
  41.943.040 byte (0x2800000),
  SHA-256 `639087e95135149f5c157295a6df7a87004e2a355cc774cd62ea2cae69f9c281`
  (dihitung run ini).

---

## 1. Setter flag `bUsbHandshakeSuccess` (byte 0x10c034)

### Vonis

**Tidak ada setter yang ditemukan sejauh scan menyeluruh di bawah.
Flag hampir pasti selalu 0 pada build ini** (keyakinan tinggi, bukan
mutlak: lihat sisa celah di akhir bagian ini). Ini menguatkan §4
laporan 28 Des dari "setter tidak ditemukan" menjadi "seluruh rantai
handshake + callback + handler protokol dibedah dan tidak ada satu pun
store yang bisa mencapai 0x10c034, dan tidak ada pointer turunan di
image yang menunjuk ke sana".

Konsekuensi praktis: gerbang handshake force-brom lolos **bahkan bila**
tool sempat menyelesaikan handshake protokol, sejauh flag ini yang
dinilai. Alasan tetap menghindari tool sebelum assert bukan flag ini,
melainkan sesi DA yang sukses menghilangkan assert-nya sendiri
(§3 laporan 28 Des).

### Metode scan persis (run ini, Capstone 5.0.7 Thumb-2)

1. Linear sweep file 0x1000–0x6a900 (180.948 instruksi terdecode,
   skipdata). Catatan jujur: sweep ini ikut mendecode sebagian
   rodata/literal pool sebagai instruksi semu; karena itu hasil scan
   tidak dipakai mentah-mentah, melainkan disaring ke pola yang hanya
   bermakna bila urutan instruksinya koheren (butir 2–4).
2. Resolusi konstanta: setiap `ldr rX,[pc,#imm]` yang diikuti
   `add rX,pc` dalam 6 instruksi berikutnya dihitung target
   ROPI-nya (literal bertanda + PC instruksi add). Ditambah
   `adr`, pasangan `movw/movt`, `mov` immediate besar, dan literal
   absolut tanpa add-pc.
3. Scan nilai u32 mentah seluruh file (langkah 2 byte): cari nilai
   persis 0x10c034, 0x10c000, dan semua nilai di rentang
   0x10a000–0x10e000 (pointer GOT/.data awal yang bisa jadi pointer
   turunan ke flag).
4. Enumerasi semua store (`str/strb/strh/strd/stm`) dengan
   displacement 0x2c–0x3c base bukan sp/pc, dan semua `strb`
   per (base, displacement).
5. Disassembly manual tiga fungsi rantai handshake (di bawah),
   termasuk resolusi callback `struct+8` sampai ke fungsi nyatanya,
   dan pemeriksaan store non-stack di ketiganya.
6. Scan BL: caller `bldr_handshake` 0x227ee4 hanya 0x22b216 (main);
   caller handler 0x208930 hanya 0x2280c6; caller force-brom
   0x23cd80 hanya 0x235df4. Tidak ada jalur masuk lain ke rantai ini.

### Hasil scan konstanta/pointer

- Satu-satunya konstanta ter-resolusi yang menunjuk **persis**
  0x10c034 adalah pembacanya sendiri: `ldr r3,[pc,#…]` 0x23cd8e,
  literal di VA 0x23ce4c = 0xffecf2a0, `add r3,pc` 0x23cd90.
- Konstanta terdekat di bawahnya: 0x10b034 (buffer memset 0x800
  force-brom, delta tepat −0x1000; satu-satunya referensi
  0x23cd2c/0x23cd2e). Terdekat di atas: 0x10d038 (0x23cd4c) dan
  0x10dc00 (literal absolut 0x236462, 0x240012). **Tidak ada
  konstanta basis struct di 0x10c000–0x10cfff selain flag itu
  sendiri**, jadi tidak ada `strb [basis,#0x34]` yang basisnya
  ter-resolusi ke halaman flag.
- Peta global RAM dari konstanta ROPI: klaster padat
  0x10a5e8–0x10b034, lalu kosong sampai flag 0x10c034, lalu
  0x10d038/0x10dc00. Flag duduk sendirian sesudah buffer 0x800
  di 0x10b034 (0x10b034+0x800 = 0x10b834; masih ada celah
  0x7c00 sebelum flag — bukan ekor buffer itu).
- Nilai u32 mentah 0x10c034 dan 0x10c000: **nol kemunculan** di
  seluruh file. Nilai u32 di rentang 0x10a000–0x10e000 ada 86:
  84 di antaranya tabel GOT/.data file 0x699a0–0x69b78 menunjuk
  global 0x10a5e4–0x10ae7c (tidak ada yang ≥0x10b034), dua
  sisanya 0x10bf00 di file 0x310aa dan 0x10c8e0 di file 0x67c84
  (konteks literal/data, bukan pointer ke flag; keduanya pun
  tidak sama dengan 0x10c034 dan tidak ada store
  berdisplacement yang menjembatani selisihnya di rantai
  handshake). Jadi tidak ada pointer awal GOT/.data yang bisa
  di-dereference lalu ditulis untuk mencapai flag.
- Store berdisplacement 0x34 base bukan sp: ada puluhan `str`
  (bukan `strb`) di seluruh image — semuanya akses field struct
  biasa; tidak satu pun basisnya ter-resolusi ke 0x10c000.
  Satu-satunya `strb […,#0x34]` base bukan sp adalah
  0x24052a `strb.w sb,[r4,#0x34]` (pengisian struct USB
  descriptor, sama dengan temuan 21/28 Des).

### Rantai handshake dibedah satu-satu

**`bldr_handshake` 0x227ee4** (caller tunggal main 0x22b216,
argumen struct di `sp+0x6c` main): enumerasi USB timeout 8000 ms
(sb=0x1f40 di 0x227f20), dengarkan byte sync: `ldrb r2,[r6]`
0x2280aa, `cmp r2,#0xa0` 0x2280ac. Byte 0xa0 → handler protokol
0x208930 (0x2280c6, argumen struct lokal `sp+0x2c`, timeout
0x12c). Sesudah handler, callback `blx r3` 0x22810e dengan
r3 = `[struct_arg+8]` (0x228102–0x22810c). Store di fungsi ini
seluruhnya ke stack lokal; tidak ada store ke global RAM mana pun.

**Callback struct+8 teridentifikasi** (baru run ini): main mengisi
struct di 0x22b18a–0x22b190 — `+0` = sl (0), `+4` = sl (lalu
di-OR 1 di 0x22b1e4 bila kondisi tertentu), `+8` = r3 hasil ROPI
0x22b182/0x22b188 = **0x22a855** (Thumb) → fungsi **0x22a854**
(usbdl/download). Fungsi ini dibedah: isinya negosiasi download
(baca header DA via callback baca/tulis `[r4]`/`[r4+4]`, tulis
field DA `strb [r2,#0x998]`/`[r2,#0x999]` di 0x22a93e/0x22a942
dengan r2 = alamat muat DA + 0x81000 — itu header DA di DRAM,
bukan flag). Store globalnya hanya lewat pointer GOT
(`str r7,[r3]` 0x22a8d0, `str r3,[r2]` 0x22a988, `str r1,[r7]`
0x22a9b6) yang target awalnya termasuk tabel GOT di atas
(≤0x10ae7c). Tidak ada referensi konstanta ke 0x10c034, tidak
ada panggilan ke fungsi setter semacam `sec_set_usb_handshake_status`
— nama itu pun tidak ada sebagai string di dump.

**Handler protokol 0x208930** (dispatcher perintah preloader
sesudah sync 0xa0: perintah 0x80/0x95/0xa1/0xa2/0xc4–0xc7/
0xd0–0xd8/0xdb/0xe1/0xe7/0xf0/0xfb/0xfd/0xfe dst): store
non-stack-nya hanya `str r7,[r5]` 0x2089f2 (r5 = slot GOT hasil
ROPI 0x2089dc/0x2089e8, menyimpan pointer struct argumen ke
variabel global penunjuk — target slot di wilayah GOT
0x26xxxx/0x27xxxx, bukan 0x10c034) dan store byte ke buffer
stack via pre-decrement (0x20895c, 0x2089b4, 0x208a1a,
0x208b50). Callback baca/tulis USB diambil dari `[r7+8]`
(struct `sp+0x18` handshake, diisi dari tabel GOT 0x2659e0 di
0x228026–0x228042). Tidak ada store ke flag, tidak ada
konstanta halaman flag.

### Fakta / inferensi / tidak tahu

- **Fakta:** tidak ada referensi konstanta, pointer GOT/.data
  awal, atau store ter-resolusi yang mencapai 0x10c034 selain
  pembacanya; rantai handshake→handler→callback 0x22a854 tidak
  menulis ke sana; tidak ada string/fungsi setter.
- **Inferensi (keyakinan tinggi):** flag selalu 0 di build ini
  (variabel .bss yang setter-nya terbuang/tidak di-link pada
  build Transsion ini; nama `bUsbHandshakeSuccess` sendiri
  inferensi dari source MTK lama). Gerbang handshake lolos
  tanpa syarat tool.
- **Tidak tahu / sisa celah yang tidak tereliminasi mutlak:**
  (a) store lewat pointer hasil aritmetika runtime yang tidak
  ter-resolusi statis (mis. basis dari argumen/heap + offset
  besar) — tidak ditemukan kandidatnya di rantai handshake,
  tapi scan statis tidak bisa membuktikan negatif mutlak;
  (b) nilai awal flag bila .bss tidak di-nol-kan startup —
  tidak ada bukti startup melewatkan wilayah ini, dan perilaku
  umum preloader menolkan .bss; (c) build preloader unit matot
  bisa beda dari build ini — penutupnya tetap readback
  preloader unit itu (uji #2 laporan 28 Des).

---

## 2. Format log expdb + apa yang harus dicari di expdb unit matot

### Struktur sampel sehat (fakta dari file)

- Ukuran 0x2800000. Wilayah 0x0–0x24fffff seluruhnya nol.
  Log menumpuk di ekor: blok nonzero mulai ±0x2500000 sampai
  0x27ff0f2; 4 KiB terakhir adalah wilayah config
  (`expdb_write offset 41938944` = ukuran − 4096, terlihat di
  log LK).
- Isinya **riwayat banyak boot, bukan boot terakhir saja**:
  18 kemunculan `[PMIC]Preloader Start`, 18 `[AB] Current boot:
  Preloader_b`, 18 `boot to LK`, 18 `welcome to lk`, tersusun
  berurutan menaik offset (Preloader Start di 0x2609d5a,
  0x2628405, 0x264582f, … 0x27ea5e6). Tiap rekaman = log
  preloader + log LK satu boot sehat (±0x1c000–0x28000 byte),
  ditulis LK lewat `LK_LOG_STORE` (header `sram buff header
  0x11df00 … sig 0xcdab3412, buff_size 0x40000, pl log size
  0x…@0x400`, `get last boot flag= 0x3/0x7`, `start save pllk
  log`, `part_size 41943040`).
- Semua 18 boot sampel sehat dan mencapai LK; semuanya
  `[TOOL] USB enum timeout (Yes), handshake timeout(Yes)` +
  `#T#bldr_handshake=0` (tidak ada tool). Nol kemunculan
  `ASSERT`, `img auth fail`, `Force brom` di sampel — wajar,
  sampelnya sehat; format baris gagalnya diambil dari string
  preloader sendiri di bawah.

### Format persis baris yang dicari (dari string dump preloader)

Preloader log tidak berprefix timestamp di baris [PART]/[SBC]
(beda dari log LK yang berprefix `[ms]`). String format di
dump (offset file):

| Cari | Format persis | Offset string |
|---|---|---|
| Assert | `<ASSERT> %s:line %d %s` → mis. `<ASSERT> partition.c:line 284 …` | file 0x585a5 |
| Assert lain | `ASSERT FAIL at %s[%d]!` | file 0x50efb |
| Hash gagal | `[SBC] img auth fail(0x%x)` | file 0x618ec |
| Hash lolos | `[SBC] img auth ok` | file 0x61906 |
| Cert mulai | `[SBC] cert verify, part = %s, img = %s...` lalu `ok` / `fail, ret = 0x%x` | file 0x618ad / 0x618d6 |
| Verifikasi | `[SBC] Verification Pass` / `[SBC] Verification Fail(0x%x)` | file 0x61858 / 0x61870 |
| Force-brom mulai | `[LIB] Start checking (1500 ms)` | file 0x5b453 |
| Force-brom tombol | `[LIB] Key is detected` / `[LIB] Key is not detected, wait for 1500ms ` / `[LIB] Key is not detected` | file 0x5b4a2 / 0x5b476 / 0x5b50f |
| Force-brom sukses | `[LIB] Force brom download recovery success` | file 0x5b4e4 |
| BR cmd | `[SEC] BR cmd is disabled` | file 0x5b07e |

Urutan baris sehat per image (dari sampel, contoh lk):
`[PART] img_auth_required = 1` → `[PART] Image with header,
name: lk, addr: FFFFFFFFh, mode: FFFFFFFFh, size:1071284,
magic:58881688h` → `sbc_en = 1` (×2) → `[SBC] cert verify,
part = lk_b, img = lk...ok` → `[PART] part: lk_b img: lk cert
vfy(26 ms)` → `[PART] load speed: …` → `[SBC] img auth ok` →
`[PART] part: lk_b img: lk vfy(5 ms)`. Image yang dimuat
berurutan: tinysys-sspm (sspm_b), lk (lk_b), atf+tee (tee_b),
gz (gz_b), tinysys-mcupm-RV33_A (mcupm_b), pi_img (pi_img_b),
lalu `[PLFM] boot to LK by ATAG …`, `[BLDR] jump to …`.
Penanda awal rekaman: `[PMIC]Preloader Start`, `[AB] Current
boot: Preloader_a/b`, `[BLDR] Build Time: 20250106-150845`,
`#T#before bldr_handshake=1`, `[BLDR] Tool connection is
unlocked`, `[TOOL] USB enum timeout (Yes/No), handshake
timeout(Yes/No)`, `#T#USB handshake=…`, `#T#bldr_handshake=…`.

Di expdb unit matot, yang menentukan: rekaman **paling akhir**
(offset terbesar) yang memuat `Preloader Start` — apakah sesudah
`[TOOL] … handshake timeout` baris [PART] berhenti di image
tertentu dengan `cert verify …fail, ret = 0x…` /
`[SBC] img auth fail(0x…)` / `<ASSERT> …:line 234/240/284`,
atau rekaman terakhir justru boot sehat lama yang mencapai LK
(artinya boot matot tidak tercatat — lihat nuansa penulis).

### Nuansa penulis — ini yang mengubah cara membaca expdb matot

- **Fakta:** rekaman di sampel ditulis LK (`LK_LOG_STORE …
  start save pllk log`) dari buffer log RAM (DRAM
  0x7ffbf000/0x40000, header SRAM 0x11df00). Preloader sendiri
  juga punya kode log-store yang mereferensikan string `expdb`
  (ROPI di 0x2296f2, 0x2298a2, 0x2299fc, 0x22a076, 0x22a2a2,
  0x23e7c4 dst), tetapi **fatal handler 0x235dd4 tidak memanggil
  flush expdb**: isinya hanya print, `bl 0x23cd80` (force-brom
  check, 0x235df4), tunggu power lepas maks 3×5000 ms
  (0x235e00–0x235e16), lalu hang `b 0x235e18`. Tidak ada tulis
  storage di jalur assert.
- **Inferensi (keyakinan tinggi):** boot yang assert di
  preloader dan tidak pernah mencapai LK **kemungkinan besar
  tidak meninggalkan rekaman baru di expdb**; log assert-nya
  hidup di buffer RAM dan hilang saat daya putus/reboot, kecuali
  boot berikutnya mencapai LK dan LK menyimpan sisa buffer itu
  (`get last boot flag` menunjukkan LK memang memeriksa boot
  sebelumnya — tetapi pada unit matot boot berikutnya juga
  tidak mencapai LK). Jadi expdb unit matot paling mungkin
  menunjukkan boot sehat terakhir sebelum kerusakan, bukan boot
  assert-nya.
- **Akibat cara baca:** menemukan `<ASSERT>`/`img auth fail`
  di expdb matot = bukti kuat assert tercapai (dan line/image
  persisnya). **Tidak** menemukannya **bukan** bukti assert
  tidak tercapai — itu hasil yang memang diharapkan dari
  mekanisme penulisnya. Uji expdb (§8 butir 1 laporan 28 Des)
  karena itu asimetris: positif menentukan, negatif tidak
  menutup apa-apa. Penanda tidak langsung yang masih berguna
  dari expdb matot: build time + slot pada rekaman terakhir,
  dan apakah rekaman terakhir terpotong di tengah log
  preloader (tanpa `boot to LK`) — rekaman terpotong seperti
  itu, bila ada, adalah bukti boot tidak mencapai LK.
- **Tidak tahu:** apakah kode log-store preloader sendiri
  (0x229xxx/0x23e7xx) dipanggil di jalur download-mode exit
  atau sebelum jump LK sehingga sebagian log preloader tetap
  tertulis tanpa LK; caller persisnya belum ditelusuri run ini.
  Sampel sehat tidak bisa membedakan karena semua bootnya
  mencapai LK.

---

## Temuan baru vs laporan 28 Des

1. Callback `struct+8` teridentifikasi: fungsi 0x22a854
   (diisi main 0x22b18e), dibedah — tidak ada setter flag.
2. Handler protokol 0x208930 + `bldr_handshake` 0x227ee4:
   store non-stack terenumerasi, tidak ada yang mencapai
   0x10c034; caller tunggal masing-masing terverifikasi scan BL.
3. Scan konstanta/pointer diperluas: nol nilai u32 0x10c034/
   0x10c000 di file; 86 pointer GOT/.data rentang
   0x10a000–0x10e000 semuanya ≤0x10ae7c (selain dua literal
   konteks lain); tidak ada basis struct di halaman flag.
   Vonis flag: selalu 0, keyakinan tinggi (sisa celah disebut
   eksplisit, bukan diklaim mutlak).
4. expdb = riwayat ±18 boot di ekor partisi, ditulis LK;
   format persis baris assert/img-auth/cert/force-brom
   terpetakan dari string preloader + urutan baris sehat sampel.
5. Nuansa asimetris expdb: fatal handler tidak flush expdb,
   jadi boot assert yang tidak mencapai LK kemungkinan tidak
   tercatat; expdb negatif tidak membuktikan assert absen.
   Ini melemahkan nilai uji #1 §8 sebagai penutup gerbang
   assert — watcher PID pasif (#5) dan readback preloader
   (#2) relatif naik nilainya.
