# Audit parser preloader P661N — permukaan tanpa SLA (29 Des 2026)

Offline read-only, tidak ada HP disentuh. Dump
`~/workspace/your_files/dump_preloader_ufs.bin` sha256 `0a8b7957…b73`,
VA=file+0x1FFF10, disassembly ulang sendiri (Capstone Thumb) untuk
0x224374, 0x249400, 0x249530, 0x249620, 0x234b54, 0x234adc, 0x206d44,
0x235ed8 + xref string expdb/boot_para/proinfo. GPT asli:
`hasil-gpt-misc.txt` (58 entri, tanpa preloader_a/b, misc slot B
0x9e/0x9f). Acuan: bedah-28des jalur-9, bedah-29des partisi-bootlu,
alternatif-praauth-slot, handshake-expdb, laporan hash-data 21 Des.

## Vonis global

**Semua parser ini makan input dari storage, bukan dari host.**
Host tanpa SLA tidak punya jalur tulis partisi (registry pra-auth DA2
hanya info/EMSG/status; DA1 tanpa tulis storage — alternatif-praauth
§1). Jadi bug parser di bawah hanya bernilai bila (a) isi storage
unit sudah korup/tercraft dari flash sebelumnya, atau (b) sesudah
jalur tulis terbuka — dan pada (b) restore stok mendominasi.
Tidak ada parser yang memberi tulis/pindah-slot/lolos-auth dari host
pra-SLA. Yang hidup hanya efek internal boot: retry slot misc
(syarat successful=0) dan assert img-auth.

## 1. Parser GPT 0x224374

- Input: GPT region generik 3 (user LU) via 0x224584; header 0x5c byte
  dibaca caller, entri di-chunk 0x1000.
- Host control tanpa SLA: **tidak** (GPT hanya bisa ditulis pasca-SLA).
- Celah batas nyata di kode: tidak terlihat cek signature "EFI PART"
  maupun CRC header/entri di 0x224374; total byte = count×entry_size
  64-bit (umull 0x2243a0) tapi stride entri **hardcode 0x80**
  (fp+=0x80 di 0x224482) mengabaikan entry_size header; first/last
  LBA dipotong u32 (+0x20/+0x28), size=last-first+1 wrap u32 tanpa
  cek last≥first (0x2244d4–d8); nama UTF-16 +0x38 dikonversi
  0x223ddc (batas konversi belum diaudit). Entri kosong dilewati
  hanya bila first|last==0.
- Dampak bila GPT ter-craft: alias LBA partisi → part_read/write
  internal (misc default, log expdb, lookup force-BROM) bisa
  diarahkan ke LBA lain di user LU. Di GPT asli P661N tidak ada
  entri preloader, jadi force-BROM tetap mati. Crafting GPT =
  butuh tulis SLA dulu. **Bukan pintu masuk.**

## 2. Parser MMM / sec config 0x249400, 0x249530, 0x249620

- Input: record MMM di image preloader sendiri (boot LU), diparse
  malas oleh getter sec config. Tipe 0 = struct cert/auth, tipe 3 =
  cert, tipe 8 field 0xc975e033 → flag BR-cmd-disabled +0x20.
- Host control: **tidak**; mengubahnya = menulis preloader boot LU.
- Celah batas: loop offset fp += u16 len di +4 (0x2494f6–fa) tanpa
  batas akhir image dan tanpa cek len≠0 (len 0 = loop tak berujung
  pada record yang sama); magic dicek tiap iterasi (bic top byte,
  0x24941a). Tipe 0 byte+0x1b==5: pointer r6 = r4+([+0x20]−[+0x2c])
  tanpa cek (0x24944c–52), lalu baca r6+0x530/0x54c dan memcpy 0x20
  dari r6+0x54c — OOB read/copy ke struct sec bila record ter-craft.
  0x249620: tipe 0x11 lolos, 0x22 gerbang efuse, lain assert 0x4a.
- Dampak: hanya dari preloader ter-craft yang sudah terpasang dan
  lolos verifikasi BROM — sirkular. **Bukan pintu masuk.**

## 3. Cert chain / cert2 (verifikasi ringkas, tidak diulang penuh)

- Sesuai jalur-9 + hash-data 21 Des: ekstraktor cert2 first-OID-wins
  tak terjangkar TBS, hash data 0x24a14c memcmp 32 byte di
  0x24a186, gagal assert partition.c:284. Perilaku parser keyakinan
  tinggi (emulasi kode asli), penerimaan perangkat belum terbukti.
- Input: image di partisi storage. Host control tanpa tulis SLA:
  **tidak**. Celah ini asuransi pasca-tulis/pasca-unbrick, bukan
  kunci pintu (argumen dominasi jalur-9 tetap berlaku).

## 4. part_load 0x234b54 + header image 0x234adc

- Input: partisi storage per slot (SSPM→TEE→LK, lalu loop
  0x227870 image lain; MCUPM/GZ di rantai yang sama menurut expdb
  sehat). Flag auth sp+0x14 = bit1 dari 0x23cbf4→0x23cae0
  (img_auth_required global), bukan per-image dari host.
- Urutan: baca header 0x200 → parse header → cert chain 0x249e8c
  (assert 234) → cek versi 0x24ba28 (assert 240) → muat data ke
  load_addr dari header → hash data 0x24a14c (assert 284).
  **Data dimuat sebelum hash dicek.**
- Celah batas: 0x234adc hanya cek magic header, mengeluarkan
  load_addr [+0x28], size [+4], field [+0x2c] tanpa cek terhadap
  ukuran partisi; cek overlap wilayah reserved (assert 153/159,
  0x234d58/0x234d88) hanya bila flag sp+0x44 nonzero. Header
  ter-craft bisa mengarahkan muatan menimpa RAM preloader sebelum
  assert hash — kelas bug nyata, tapi inputnya image storage.
- Host control: **tidak** tanpa tulis SLA. Di unit matot, image
  korup yang sudah terpasang hanya menghasilkan assert/hang,
  bukan kontrol host.

## 5. Metadata misc/bootctrl 0x206d44 / pemilih slot 0x205fc8

- Input: misc offset 0x800, 0x20 byte tetap. Parser paling rapi:
  magic 0x42414342 di +4, CRC32 +0x1c, konversi format AVB,
  korup → default 0xFF/0x7F ditulis balik internal.
- Host control: **tidak** (tidak ada handler tulis pra-SLA;
  penulis internal hanya dipicu logika boot).
- Efek hidup satu-satunya: retry decrement/mark-unbootable/pindah
  slot otomatis, digerbangi successful slot aktif=0 + slot sebelah
  sehat (alternatif-praauth §3). Misc sehat user 0x9e/0x9f =
  successful 1, mekanisme terkunci. Bukan bug parser, fitur boot.

## 6. expdb

- Preloader menyentuh expdb sebagai log: baca header 0x34 byte
  (0x22970a part_read, cek ukuran/magic) dan 0x10 byte
  (0x23e880), tulis log internal part_write 0x234a60
  (0x229782/0x229a6c/0x229ac0). Rekaman boot ditulis LK;
  fatal handler tidak flush (handshake-expdb §2).
- Host control: **tidak**. Parser minimal ukuran tetap; offset
  tulis dibatasi cek batas part_rw terhadap ukuran partisi.
  Bug realistis mentok log korup/DoS boot, bukan auth/slot.

## 7. boot_para / proinfo / para

- boot_para (xref 0x207e90): dibaca 0x800 byte lalu diverifikasi
  seperti image — cert chain 0x249e8c + hash 0x24a14c
  (0x207eb4/0x207ed2), konteks anti-rollback. Input storage,
  host tidak mengendalikan tanpa SLA; gagal = jalur error/assert,
  bukan lolos.
- proinfo: read_meta_proinfo 0x235ed8 baca tetap 0x400 byte,
  banding string FACTORY 8 byte, flag meta di offset tetap
  +0xbda/+0xbdd dalam buffer; tran_rw_proinfo 0x24b040/0x24b300
  baca/tulis internal. Meta mode tetap digerbangi tran_meta_auth
  untuk METAMETA. Parser offset-tetap, tidak ada panjang dari data.
- para/PICACHU: parameter kalibrasi tegangan dari storage
  (string picachu_*), belum dipetakan penuh; tidak ada bukti
  input host atau jalur ke auth/slot. Ditandai belum tuntas,
  nilai realistis rendah.

## Tabel ringkas

| Parser | Input | Host tanpa SLA? | Bug batas realistis | Ujung tulis/slot/auth? |
|---|---|---|---|---|
| GPT 0x224374 | storage user LU | tidak | tanpa CRC/sig, stride hardcode, size wrap, LBA u32 | hanya bila GPT ter-craft (butuh SLA) |
| MMM/sec 0x249400 | image preloader | tidak | loop len u16 tanpa batas, pointer tipe-0 unchecked | sirkular, bukan pintu |
| cert2 | image storage | tidak | first-OID-wins (terbukti offline) | pasca-tulis saja |
| part_load/header | image storage | tidak | load_addr/size header unchecked, muat sebelum hash | crash/assert dari image korup |
| misc/bootctrl | storage 0x20B | tidak | rapi (magic+CRC) | retry internal syarat successful=0 |
| expdb | storage log | tidak | minimal ukuran tetap | log korup/DoS |
| boot_para | storage | tidak | diverifikasi cert+hash | tidak |
| proinfo | storage offset tetap | tidak | tidak ada len dari data | meta digerbangi auth |

## Sisa tidak tahu

Batas konversi nama UTF-16 0x223ddc, parser PICACHU/para penuh,
dan apakah header image SSPM/TEE/LK/MCUPM di unit matot korup
(assert tercapai) — penutupnya readback image+expdb unit target,
bukan fuzzing host. Fuzzing parser ini dari host pra-SLA tidak
punya saluran input; fuzz offline hanya membuktikan crash kelas
yang sudah terpetakan.
