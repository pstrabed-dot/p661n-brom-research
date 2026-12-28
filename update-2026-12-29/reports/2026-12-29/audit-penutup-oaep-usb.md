# Audit penutup OAEP + USB bawah — P661N (29 Des 2026)

Satu laporan gabungan dari tiga audit offline penutup celah cakupan terakhir:
OAEP decoder DA2, endpoint/control-transfer preloader, dan low-level USB
byte-read DA1. Vonis gabungan: **ketiganya tertutup, tidak ada primitif
gratis baru.** Sisa tidak-tahu DA2 pra-auth dan lapisan USB bawah habis.

Catatan: satu cacat laten jalur FIFO bulk DA1 tanpa clamp ditemukan, tetapi
mode itu mati (flag DMA=1 sesudah init USB, tidak ada penulis yang
mengosongkannya), jadi tidak bisa dipicu host di sesi DA1 normal.


---

## 1. OAEP decoder DA2 (0x48518 wrapper / 0x483B0 decoder)

# Audit OAEP decoder DA2 P661N — 29 Des 2026

Offline/read-only, HP tidak disentuh, tanpa payload. Biner:
`MT6833_2.bin` 771152 byte sha256 `fd05df0a…53d02` (cocok hash terpin);
region DA2 offset file 349172 len 421980 sha256 `484627c1…fbb0`.
Metode: disassembly Thumb-2 Capstone 5.0.7 instruksi-per-instruksi
0x48518, 0x483B0, 0x482F0, 0x482B4, ekor 0x434D8, pemanggil 0x48660;
scan BL seluruh region untuk pemanggil. VA = 0x40000000+offset.
Menutup sisa tidak-tahu `fuzz-da2-praauth.md` §5–6 (OAEP terdalam).

## Koreksi peta fungsi

0x48518 bukan decoder OAEP-nya; ia wrapper `rsa_oaep_decrypt_single`:
mode r0 wajib 1 atau 2 (0x48534–0x48548, `(mode-1)>1` unsigned →
error 12), cek null semua argumen (0x4854A–0x48576, error 1–10),
buffer EM di stack sp+0x18..sp+0x118 tepat 0x100 byte, `*emlen`
lokal sp+0x10 diinisialisasi 0x100 (0x48528), `*outlen` lokal
sp+0x14 diinisialisasi 0xBE (0x4852C–0x48530). Urutan: RSA publik
0x434D8 (0x48598) → hanya bila kembali 0, OAEP decode 0x483B0
(0x485BA) → sukses: `*outlen_caller = outlen_lokal` (0x485C2–0x485C4),
kembali 0. Gagal RSA → 11, gagal OAEP (kode apa pun) → 14.
Pemanggil tunggal 0x48518 = 0x486CA (chunk decoder); pemanggil
tunggal 0x483B0 = 0x485BA. Tidak ada jalur masuk lain statis.

Ekor RSA 0x434D8: hasil bignum r6 dibandingkan `*outlen` (0x435D2–
0x435D8, `bls` unsigned); lebih besar → error -6 tanpa copy.
Memset+export hanya sesudah cek itu (0x435FC–0x43614). EM stack
0x100 tidak bisa dilewati dari jalur ini. Keyakinan tinggi.

## Decoder 0x483B0 per jalur

Argumen: r0=EM, r1=len, r2=out, r3=&outlen (masuk = kapasitas).
Frame sp 0x124: lHash harap sp+0x00 (0x20, memcpy literal
0x483BE–0x483CC), mask seed sp+0x20 (0x20, memset 0x483D0–0x483D6),
mask DB sp+0x40 (0xDF, memset 0x483DA–0x483E0). Total 0x11F < 0x124.

1. **Cek argumen** (0x483E4–0x483FE): out null→8, &outlen null→9,
   EM null→10, len != 0x100 persis→11. Tidak ada len host yang
   mengalir ke sini: wrapper menetapkan 0x100 konstan.
2. **Tulis sebelum padding sah**: memset(out, 0, *outlen)
   0x48400–0x4840A — satu-satunya tulis ke out sebelum validasi,
   terikat kapasitas pemanggil (0xBE dari wrapper/chunk). Bukan OOB.
3. **MGF1 0x482F0** dipanggil dua kali dengan panjang konstan:
   seed=DB-masked len 0xDF → mask 0x20 (0x4840E–0x48416), lalu
   seed=EM[1..32] len 0x20 → mask 0xDF (0x4843A–0x48440).
   Isi MGF: malloc(seedlen+4), memcpy seed, counter big-endian
   4 byte di ekor (0x4833A–0x4835A), SHA-256 satu tembak 0x48E44,
   copy `min(sisa,0x20)` ke out+counter*0x20 (0x48392–0x483A4),
   loop counter < ceil(outlen/32) (0x48326–0x48338). Dengan
   panjang konstan kedua panggilan: tidak ada overflow aritmetika,
   tidak ada tulis melewati mask stack 0x20/0xDF. Gagal malloc/
   hash → error naik, decoder berhenti (0x4841C, 0x48446).
4. **Unmask seed** 0x48420–0x48438: tepat 32 iterasi, baca
   mask[i], baca-tulis EM[1+i] in-place. EM[0] tidak disentuh.
5. **Unmask DB** 0x4844A–0x48462: tepat 0xDF iterasi, baca-tulis
   EM[33..255] in-place. Tidak melewati EM 0x100.
6. **Cek lHash** 0x48464–0x4846E: memcmp 0x114E0 atas DB[0..31]
   vs lHash harap, 0x20 byte. Gagal → log + dump lHash/DB via
   0x482B4 (fungsi log byte, bukan zeroize: hanya membaca),
   kembali 14. Out tetap nol dari langkah 2. Catatan: memcmp
   bukan constant-time dan byte Y=EM[0] tidak pernah dicek
   (standar OAEP menuntut Y=0) — dua-duanya tidak memberi
   primitif di sini: satu percobaan SLA per sesi (latch), dan
   EM adalah hasil RSA publik atas ciphertext host, jadi
   mengendalikan EM tetap butuh kunci privat; lHash+PS+0x01
   tetap wajib.
7. **Scan PS** 0x484AE–0x484C0: mulai EM+65 (DB+32), r5 mulai
   0x20 (sisa loop seed, tidak direset — disengaja, jadi penghitung
   posisi). Byte nol → r5++; berhenti saat byte nonzero atau
   r5==0xDF. Byte nonzero harus 0x01, selain itu → 15.
   - Semua nol sampai EM[255]: r5=0xDF, msglen=0xDE-0xDF=
     0xFFFFFFFF (underflow nyata di 0x484C6), TAPI perbandingan
     unsigned `msglen > *outlen` (0x484CA–0x484CC, `bhi`)
     menangkapnya → kembali 9 sebelum memcpy. Underflow tidak
     terjangkau sebagai tulis. Ini titik paling rawan fungsi ini
     dan ia tertutup oleh `bhi`, bukan `bgt`.
   - Separator 0x01 di posisi PS k (0..190): msglen=0xDE-(0x20+k)
     =190-k, persis sisa DB. k=190 → msglen 0, src=EM+256,
     memcpy len 0 (tanpa baca). k=189 → msglen 1, src EM[255].
8. **Copy keluar** 0x484C2–0x484D8: `msglen > *outlen` unsigned →
   9, tanpa tulis dan tanpa mengubah *outlen. Lolos →
   `*outlen=msglen`, memcpy(out, DB+r5+1, msglen). msglen ≤0xBE
   dan ≤ kapasitas. Batas 0xBE dihormati dari dalam decoder,
   bukan asumsi pemanggil — asumsi fuzz-da2-praauth §5 terbukti.

## Vonis

**Bersih. Tidak ada OOB read/write, overflow, atau tulis sebelum
padding sah yang melewati kapasitas, di semua jalur gagal maupun
sukses.** Decoder menghormati batas output 0xBE secara internal
(cek unsigned 0x484CC), panjang input dikunci 0x100, semua loop
berbatas konstan, MGF1 berbatas konstan, underflow all-zero-PS
tertangkap `bhi`. Dua cacat higienis non-primitif: Y=EM[0] tidak
dicek, memcmp lHash tidak constant-time + dump DB ke log saat
gagal — tidak bisa dipakai tanpa kunci privat dan dengan latch
satu percobaan per sesi. Keyakinan tinggi (disassembly penuh
fungsi + kedua helper + wrapper + ekor RSA; yang tidak dibedah:
isi SHA-256 0x48E44 dan bignum RSA 0x434D8 di luar cek outputnya,
keduanya menerima panjang konstan dari jalur ini).

Konsekuensi: sisa tidak-tahu OAEP di fuzz-da2-praauth tertutup.
Vonis DA2 pra-auth mati sebagai bypass kini tanpa pengecualian
parser terdalam. Yang tersisa dari daftar audit: low-level USB
byte-read DA1/endpoint preloader (target terpisah).


---

## 2. Endpoint/control-transfer preloader

# Audit USB endpoint/control-transfer preloader P661N — 29 Des 2026

Offline/read-only, tanpa uji perangkat dan tanpa payload. Bahan:
`preloader_b_143_8ysh.img` 4.194.304 byte, SHA-256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`,
build `20250106-150845` (string file 0x5532a), VA = file + 0x1FFF10,
disassembly Capstone Thumb-2 sendiri + resolusi ROPI. File ini identik
dengan `dump_preloader_ufs.bin` yang dipakai laporan protokol kecuali
247 byte di file 0x6a89c–0x6a993 (di luar wilayah USB ini), jadi offset
VA laporan sebelumnya berlaku.

## Vonis

**Permukaan tertutup sebagai jalur host di luar usbdl, keyakinan
tinggi.** Handler control-transfer hanya mengimplementasikan standard
request terbatas + CDC ACM class request 0x20–0x23; vendor-specific
dan reserved ditolak/stall. Tidak ada callback ke part_write, boot-mode
string parser, misc/slot, atau tulis memori bebas dari handler ini —
daftar BL lengkapnya (§3) hanya FIFO/endpoint/print/memcpy. Data bulk
endpoint masuk buffer URB berkapasitas tetap 0x400 byte dengan clamp
di jalur baca FIFO; sesudah itu isinya hanya dikonsumsi protokol usbdl
yang sudah diaudit terpisah. Tidak ditemukan primitive baru yang
mengubah state boot/memori/storage di luar whitelist usbdl.

## 1. Descriptor dan endpoint (init 0x245060)

- String descriptor dibangun UTF-16 oleh 0x244fec dari string ASCII,
  panjang tetap per string: indeks 1 `MediaTek` (0x12 byte, file
  string 0x5edd5), 2 `MT65xx Preloader` (0x22), 3
  `USB CDC ACM for preloader` (0x34), 4 `CDC ACM Data Interface`
  (0x2e), 5 `CDC ACM Communication Interface` (0x40).
- Device descriptor template file 0x69088 (VA 0x268f98):
  `12 01 00 02 02 00 00 40 8d 0e 00 20 00 01 01 02 00 01` =
  bcdUSB 2.00, class 0x02 (CDC), EP0 maxpacket 64, **VID 0x0e8d,
  PID 0x2000**, bcdDevice 1.00, iManufacturer 1, iProduct 2,
  iSerial 0, 1 konfigurasi.
- Configuration header template file 0x690f2: `09 02 46 00 02 01 03
  c0 fa` = wTotalLength 0x46, 2 interface, iConfiguration 3.
  Interface 0 = CDC communication (class 02/subclass 02/proto 01,
  iInterface 5, template file 0x690e9), interface 1 = CDC data
  (class 0x0a, iInterface 4, template file 0x690e0), lengkap dengan
  CDC functional descriptor header/call-management/ACM/union
  (file 0x69078–0x690c7).
- Endpoint template file 0x690c8, tiga entri 8 byte
  {+2 = alamat, +4 = wMaxPacketSize}: **EP1 OUT bulk 64, EP1 IN bulk
  64, EP3 IN interrupt 64 interval 16**. Varian high-speed di file
  0x690ac–0x690c7 memakai bulk 512. Fungsi 0x245388 memilih
  maxpacket menurut kecepatan (log `[USBD] USB High/Full Speed`
  file 0x5ec61/0x5ec78, xref 0x244512/0x244530).
- Struct endpoint 0x1c byte per endpoint dibangun di loop
  0x245268–0x24529e; buffer URB per endpoint dialokasi 0x24500c:
  memset struct 0x41c byte, data di +0x1c, **kapasitas 0x400 byte**
  di +0x14 (0x24504a). EP0 ikut pola yang sama.

## 2. Handler IRQ/polling 0x2445c8 — control transfer

Dipanggil polling 0x24542c yang membaca register IRQ USB dan hanya
meneruskan bila ada bit aktif (0x245478–0x245486). State machine di
global: 0 = setup, 1 = data-OUT, 2 = data-IN/status.

Setup packet: tepat **8 byte** di-memcpy (0x23dfbc) dari buffer EP0
ke struct+8 (0x244690–0x244698); tidak ada panjang dari host di
langkah ini. Dispatch dari bmRequestType & 0x60 (0x24469c–0x2446a6):

### Standard (type 0), arah IN (bit7=1), bRequest ≤ 0x0a (tbh 0x2446d6)

| bRequest | Arti | Bukti/perilaku |
|---|---|---|
| 0 | GET_STATUS | 0x2446f0: status 2 byte di buffer EP0, recipient device/interface/endpoint dibedakan dari bmRequestType & 0x1f, nilai tetap internal |
| 6 | GET_DESCRIPTOR | 0x244714, lihat bawah |
| 8 | GET_CONFIGURATION | 0x244886: 1 byte dari struct device +0x15 |
| 10 | GET_INTERFACE | 0x24488e: 1 byte dari struct device +0x17 |
| 1,2,3,4,5,7,9 | — | 0x24491a: unsupported → stall + log |

GET_DESCRIPTOR (0x244714): wValue = type<<8 | index, wLength di sb.
Type−1 ≤ 5 (tbh 0x24474a): device (len tetap 0x12, 0x24475a),
configuration (0x244776: index dicek < jumlah konfigurasi
[struct+0xc] di 0x24477c, lalu config+interface+CDC functional+
endpoint disalin berurutan), string (0x24486a: index dicek terhadap
jumlah string di 0x244874), device qualifier (len 9, 0x244768).
Interface/endpoint/other-speed → unsupported. Semua penyalinan lewat
helper 0x24458c yang meng-clamp ke **min(sisa descriptor, wLength,
byte panjang descriptor)** (0x244596–0x2445b0) lalu memcpy 0x23dfbc
dan memajukan offset; wLength raksasa tidak bisa melewati descriptor.

### Standard, arah OUT (bit7=0), 0x244898

| bRequest | Arti | Bukti/perilaku |
|---|---|---|
| 5 | SET_ADDRESS | 0x2448d0: alamat = wValue & 0x7f → struct+0x14, state=1 |
| 9 | SET_CONFIGURATION | 0x2448e0: byte konfigurasi disimpan struct+0x15/+0x16, lalu 0x2453ec mengonfigurasi 4 endpoint (EP0 + 3) ke FIFO hardware via 0x244c48; nilai konfigurasi tidak divalidasi terhadap jumlah konfigurasi |
| 1 | CLEAR_FEATURE | 0x2448f6: hanya recipient endpoint (bmRequestType & 0x1f == 2) yang dicatat log `STDREQ_CLEAR_FEATURE,ep_num=%d, dir=%d` (file 0x5ec8f, xref 0x244900); tidak ada clear-halt nyata, feature lain hanya log unsupported — keduanya tetap ACK |
| lain (termasuk 3 SET_FEATURE, 11 SET_INTERFACE) | — | 0x24491a unsupported → stall |

### Class (type 0x20), 0x24496c, bRequest 0x20–0x23 (tbb 0x24497a)

CDC ACM saja: 0x20 SET_LINE_CODING (state=1 untuk data stage,
0x244982), 0x21 GET_LINE_CODING (0x24498e: memcpy tepat 7 byte
template file 0x6904c = 921600 baud, 8N1), 0x22
SET_CONTROL_LINE_STATE (0x2449a6: wValue disimpan ke global),
0x23 SEND_BREAK (0x2449b6: no-op sukses). Di luar itu log
`[USB] CLASS REQUEST NOT SUPPORTED` (file 0x5ed7a) + stall.
Data stage SET_LINE_CODING (state 1, 0x244a82) dibaca ke buffer EP0
dan tidak diparsing menjadi state boot/storage apa pun.

### Vendor (type 0x40) dan reserved (type 0x60)

Vendor: log `[USB] ALL VENDOR-SPECIFIC REQUESTS ARE NOT
SUPPORTED!!` (file 0x5ed9d, xref 0x244a40) lalu stall. Reserved:
langsung stall tanpa dispatch (0x244a3c–0x244a48). Tidak ada vendor
request tersembunyi.

Unsupported di semua jalur: log bmRequestType/bRequest/wValue/
wIndex/wLength (file 0x5ed0b–0x5ed64) lalu bit stall EP0 diset
(0x244a48–0x244a64) — efeknya hanya stall endpoint kontrol.

## 3. Callback dan batas buffer

Daftar BL lengkap handler 0x2445c8–0x244b88: reset endpoint
0x2444d0, flush EP0 0x24445c, tulis FIFO 0x244288, memcpy 0x23dfbc,
copy descriptor ter-clamp 0x24458c, set-configuration 0x2453ec,
simpan line-coding 0x245368, cari endpoint 0x244344, stall endpoint
0x244380, baca FIFO 0x2443d0, print 0x23a48c. **Tidak ada** panggilan
ke part_write/part_read, parser string boot-mode 0x22a854, handler
usbdl 0x208930, atau fungsi storage/slot mana pun. Satu-satunya
state yang diubah host lewat control transfer: alamat USB,
konfigurasi aktif, DTR/RTS line state, dan stall/clear endpoint —
semuanya state enumerasi USB.

Endpoint data: loop IRQ hanya melayani EP1 dan EP2 bitmap IN/OUT
(0x244ade–0x244b80; EP3 interrupt tidak pernah diberi data).
Baca FIFO 0x2443d0 meng-clamp jumlah ke kapasitas URB dikurangi
offset terisi (0x2443f4–0x244404); hasil negatif → log
`something is wrong` (file 0x5ec4e) tanpa penyalinan. Tulis FIFO
0x244288 memakai panjang dari struct endpoint sendiri, bukan dari
host. Lapisan usbdl di atasnya: baca 0x245588 menyalin
min(diminta, tersedia) ke pemanggil, tulis 0x2455e4 memotong per
0x200 byte, flush 0x245538 timeout 300 ms (`usbdl_flush timeout`
file 0x5ee61). Assert `size <= USBTTY_BUFFER_SIZE` (file 0x5030c)
menjaga buffer tty 0x200 byte di jalur tulis string 0x245650.

## 4. Terbukti vs tidak tercover

- **Terbukti (kode + template):** VID/PID/descriptor/endpoint persis;
  daftar standard+class request yang ditangani lengkap dari tbh/tbb
  dispatch; vendor/reserved ditolak; clamp GET_DESCRIPTOR dan baca
  FIFO; kapasitas URB 0x400; tidak ada callback storage/boot dari
  handler control.
- **Inferensi:** nama request dari nomor bRequest standar USB/CDC;
  peran EP3 sebagai interrupt comm (descriptor saja, tidak ada
  produsen data); SET_LINE_CODING data tidak diparsing (tidak ada
  pembaca selain buffer EP0 di jalur ini).
- **Tidak tercover:** perilaku controller USB hardware sendiri
  (register MMIO 0x11200000-an ditulis 0x244288/0x244c48, semantik
  bit tidak didokumentasikan lokal); timing/race polling IRQ vs
  reset bus; build preloader unit brick bisa beda. Tidak satu pun
  memberi indikasi jalur tulis storage/memori dari host.

## Kesimpulan

Celah cakupan "endpoint/control-transfer belum diaudit terpisah"
tertutup: permukaannya enumerasi CDC ACM standar, request vendor
ditolak eksplisit, semua penyalinan ter-clamp, dan tidak ada jalan
host mengubah boot/memori/storage di luar whitelist usbdl yang
sudah divonis tertutup di laporan protokol. Jalur gratis tidak
bertambah dari lapisan ini; prioritas tetap capture Phoenix.


---

## 3. Low-level USB byte-read DA1

# Audit low-level USB byte-read DA1 P661N — 29 Des 2026

Offline/read-only, tanpa uji perangkat, tanpa payload. Binary:
`files/MT6833_2.bin` sha256 `fd05df0a…3d02` (771152 B), region DA1
offset file 14812, len 334360, sha256 `df464021…749c8`, VA = off +
`0x200000`. Metode: disassembly Capstone Thumb sendiri.

## Peta callback (menutup sisa fuzz-da1 §4.1)

Struct channel `0x238E98`: `+0=0x203031` (init), `+4=0x237B11`
(probe), `+8/+0xC/+0x10/+0x14` nol di file — diisi init `0x203030`:

- Probe nonzero (USB): sumber `0x238F34` → recv `chan+8=0x237AF0`,
  send `chan+0xC/+0x10=0x237AD0`, flush `chan+0x14=0x20A740`
  (dari `0x238FA0+8`). Init USB `0x237A54` memanggil `0x236264`
  yang mengeset flag DMA global `0x277234=1` (`0x2362B8`).
- Probe nol (UART): sumber `0x238ECC` → recv `0x20A6DC`,
  send `0x20A6F0`; `+0x10/+0x14=0x20A740` bila `0x20A174()!=0`,
  selain itu nol (send-core memeriksa NULL, `0x203404`).

Recv core `0x20330C` memanggil `[chan+8]` dua kali: header 12B ke
buffer stack (frame `0x80`, align 64), magic `0xFEEEEEEF` dicek
(`0x203336`–`0x20333C`), kapasitas handler vs length host dicek
`bhs` (`0x20334A`–`0x203352`) sebelum payload dibaca ke buffer
handler. Paket ditolak = desync sesi (DoS saja).

## Jalur byte (len ≤ 12): persis panjang

USB recv `0x237AF0`: len>12 → bulk `0x237440`; selain itu loop
`getc 0x2373F8` + `strb [r5],#1` sampai `r5==buf+len`
(`0x237AF8`–`0x237B06`). Len 0: langsung kembali. Tidak ada tulis
melewati len; short-read = poll tanpa timeout (hang, bukan overflow).

Getc USB `0x2373F8`: flag DMA==1 → ring `0x237338`; selain itu
FIFO byte dari struct `0x272D70` (index `+0`, count `+4`, buffer
`+8`), reset index/count saat habis (`0x23741C`–`0x237430`).

Ring DMA `0x237338`: bila count 0, program DMA satu paket ke
`struct+8` sebesar `0x40` (FS) / `0x200` (HS) (`0x237366`–
`0x237388`, setup `0x235FE8`, trigger `0x235FA8`), tunggu flag
selesai `0x277230`, count += aktual dari `0x235F88` (`0x2373B8`–
`0x2373C2`), lalu ambil 1 byte, index++ (`0x2373C4`–`0x2373D2`).
Prefetch ini terjadi sebelum magic header divalidasi, tetapi
tulisannya terprogram tetap ke buffer ring 0x200 — bukan ke
buffer handler. Kepercayaan sisa: count aktual hardware ≤
panjang terprogram; tidak ada clamp software atas count aktual.

UART recv `0x20A6DC` → `0x20A598`: loop byte persis `buf..buf+len`,
error getc menghentikan dengan status (`0x20A5A0`–`0x20A5B4`).
Len 0 langsung sukses. Bersih.

## Jalur bulk USB (len > 12)

`0x237440`: flag DMA dibaca `0x235FBC` (global `0x277234`).

**Mode DMA (flag==1, mode normal sesudah init USB):** chunk =
min(sisa, `0xFC00`) (`0x237462`–`0x237470`), DMA setup
`0x235FE8(ep, buf, chunk, 1)`, cache op `blx 0x2003A8`,
trigger, tunggu selesai, aktual = `0x235F88(ep)` (halfword count
endpoint), `sisa -= aktual; buf += aktual`, loop sampai sisa 0
(`0x23745C`–`0x2374CA`). Fragmentasi/short packet ditangani loop
aktual. Risiko teoretis tunggal: aktual > chunk tidak di-clamp
software — sisa underflow dan chunk berikutnya menulis melewati
buffer. Aktual berasal dari register count hardware atas transfer
yang diprogram sebesar chunk; tidak ada bukti host bisa membuat
aktual melebihi chunk. Kelas kepercayaan-hardware, bukan bug
software terbukti. Aktual 0 berulang = loop sibuk (DoS sesi).

**Mode FIFO (flag!=1):** loop `0x2374CC`: tunggu RX-ready
`0x2367AC`, count paket `0x2367C8` (halfword register, tanpa
cap), salin `0x2365BC(ep, count, buf)` **tanpa clamp count ke
sisa** (`0x2374E6`–`0x2374F6`), `sisa -= count; buf += count`,
loop selama sisa != 0. Secara kode, paket lebih besar dari sisa
akan menulis melewati buffer handler (mis. struct stack 0x38)
dan sisa underflow. Tetapi mode ini mati di jalur USB normal:
init USB mengeset flag=1 dan satu-satunya penulis flag yang
ditemukan adalah init itu (`0x2362B8`); tidak ada penulis yang
mengosongkannya. Jalur FIFO hanya hidup bila recv dipanggil
tanpa init USB — tidak ada pemanggil seperti itu di rantai
dispatcher DA1 (init channel mendahului sesi). Vonis: cacat
laten di kode mati, bukan permukaan host yang terjangkau.
Keyakinan sedang-tinggi (berbasis enumerasi penulis flag via
literal; penulis via pointer turunan tidak terenumerasi mutlak).

## State sebelum validator

- Header: 12B masuk buffer stack recv-core sebelum magic dicek;
  payload tidak dibaca sebelum magic + kapasitas lolos.
- Ring prefetch DMA menulis buffer ring tetap sebelum validasi,
  terprogram 0x40/0x200.
- Bulk DMA menulis langsung buffer handler, tetapi hanya sesudah
  recv-core memvalidasi magic dan length ≤ kapasitas, dan chunk
  terclamp sisa.
- Tidak ada callback/state host-controlled: semua blx dari struct
  channel tetap yang diisi init dari tabel statis.

## Vonis

Permukaan low-level USB DA1 **tertutup untuk mode yang hidup**:
byte path persis panjang, bulk DMA terclamp chunk dan loop
aktual, zero-length aman, short-read/fragmentasi = tunggu/loop,
bukan overflow. Dua catatan jujur: (1) count aktual DMA
dipercaya tanpa clamp software — kepercayaan hardware terprogram;
(2) jalur FIFO bulk tanpa clamp count adalah cacat laten di mode
yang tidak terjangkau sesudah init USB (flag DMA=1). Tidak ada
primitif tulis melewati buffer yang bisa dipicu host di kondisi
sesi DA1 normal, tidak ada jalan ke SLA DA2 dari lapisan ini.
Keyakinan tinggi untuk mode DMA/byte/UART, sedang-tinggi untuk
kematian mode FIFO.
