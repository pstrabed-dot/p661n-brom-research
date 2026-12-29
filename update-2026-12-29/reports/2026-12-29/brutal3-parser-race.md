# Brutal-3 sudut 6: parser cert/GFH sisa + race IRQ offline — P661N, 29 Des 2026

Offline murni, HP tidak disentuh, tanpa PoC/payload/uji perangkat.
Bahan `preloader_b_143_8ysh.img`, VA=file+0x1FFF10, disassembly
Capstone Thumb-2 sendiri run ini. Acuan: `brutal2-cakupan.md` tabel
43 (D3/D7/D8/D10, A15/A16), `fuzz-preloader-parser.md`,
`audit-txwin.md`, `txwin-layout-ram.md`, `timing-assert.md`.

## Vonis ringkas

| Item | Vonis | Keyakinan |
|---|---|---|
| D3 UTF-16 GPT 0x223ddc | **TT bersih**: tulis maks 0x24B, buffer tujuan 0x50B, tidak overflow; hanya truncasi/alias nama | tinggi |
| D7 para/PICACHU | Input partisi `para_a/b` storage via `part_load`; parser percaya size/count section tanpa cek batas 1MB → OOB read bila image ter-craft, tapi sirkular (auth image) | sedang-tinggi |
| D8 EMI record preloader | Input record di image preloader sendiri; checksum+magic, count loop tanpa clamp eksplisit terlihat; sirkular penuh, nilai unbrick **nol** | sedang |
| Race IRQ USB | **Bukan race IRQ**: tidak ada IRQ sama sekali — enable IRQ USB dimatikan eksplisit, handler hanya dipanggil polling. Akumulasi TXWIN deterministik dari urutan poll; sisa tak-terputuskan = FIFO/NAK/DMA hardware + timing host | tinggi (kode), hardware tetap BT |
| WDT timeout | **Tidak disetel preloader** (length/mode-enable tak pernah ditulis di jalur boot); nilai runtime warisan BROM/default, tak terputuskan offline | tinggi |
| Sisa cert/GFH non-storage | Hanya verify DA host 0x249ab8: sig RSA mentah ukuran tetap 0x100, tanpa parsing ASN.1/cert dari host. Sisanya storage/image sendiri | tinggi |

## 1. D3 — konversi nama UTF-16 GPT 0x223ddc: TT, tidak overflow

Fungsi (r0=dst, r1=src UTF-16), disassembly penuh 0x223ddc–0x223e0a:

- `ldrh r3,[r1]; ands r3,#0xff00; bne 0x223dfe` — hanya karakter
  **pertama** yang dicek high-byte-nya.
- Jalur normal: loop indeks r3 mulai 0, `ldrh r2,[r5,r3,lsl#1]`,
  NUL → keluar, `strb r2,[r4,r3]`, r3++, `cmp r3,#0x23; bne`.
  Maks 0x23 karakter (indeks 0..0x22), lalu `strb 0,[dst+0x23]`.
  **Tulis total maks 0x24 byte, baca src maks 0x46 byte**
  (35 unit UTF-16, di dalam field nama entri GPT 72B di +0x38).
- Jalur high-byte pertama ≠0: `memcpy(dst,src,0x23)` (0x23dfbc)
  lalu `dst[0x23]=0` — menyalin byte mentah UTF-16 apa adanya.
  Sama-sama terikat 0x24B tulis / 0x23B baca.
- Karakter sesudah pertama tidak dicek: high-byte dibuang `strb`
  (truncasi low-byte). Efeknya hanya alias nama partisi
  (mis. U+016C 'l' ≡ 'l'), bukan overflow. Nama hasil tetap
  NUL-terminated maks 35 char.

Buffer tujuan kedua caller (scan BL: tepat 2 caller):

- 0x22448e (parser GPT 0x224374): dst=`[sl+0x10]` = **0x102194**
  (diisi 0x2245d2 dari GOT 0x269a9c), global berikutnya yang
  teridentifikasi 0x1021e4 → kapasitas implisit **0x50B** > 0x24B.
- 0x224236 (parser tabel partisi lain): dst stride **0x50** per
  entri (`0x50*r7+0x798a4`), tulis 0x24B muat.

Sisa tepi (bukan D3, milik D2): baca src bisa melewati akhir chunk
GPT 0x1000 bila entri terakhir chunk terpotong — OOB **read**
terbatas ≤0x46B dari awal nama, input storage, dampak nama sampah.
D3 naik BT→**TT**.

## 2. D7 — para/PICACHU: input storage terauth, bounds lemah, sirkular

Loader `picachu_load_para_img` **0x246ff8**, caller tunggal
0x2462a0 (init kalibrasi 0x2461cc, dipanggil platform-init
0x236952, pra-handshake):

- Nama partisi dari global default `para` + suffix `_a`/`_b`
  (slot), disalin ke stack 0x20B dengan cek panjang total ≤0x1f
  (0x247028–0x24705e) — bagian ini rapi.
- Lookup partisi 0x2347a8, reserve mblock DRAM **1MB**
  (0x22c43c, arg 0x100000), muat via **`part_load` 0x234b54**
  (0x247140) — jalur image yang sama dengan SSPM/TEE/LK:
  cert chain + hash bila `img_auth_required` (D4). **Input bukan
  host, bukan partisi bebas**: image `para_a/b` di storage.
- Sesudah muat, parser/dump 0x247194–0x247ef0: header
  magic/version/chip_id/date hanya **dicetak, tidak dibandingkan**
  (tidak ada cmp magic di seluruh loader selain panjang nama,
  slot 1/2, dan loop count). Pointer section dibangun akumulasi:
  misc di base+0x10, frequency sesudahnya, lalu voltage/margin/
  rule/efuse digeser sebesar field size/count dari misc
  (`picachu_frequency_size` dst; entri frequency/voltage 8B
  count `[misc+0x14]/[+0x18]`, margin 0x3cB count `[+0x1c]`,
  dst). **Tidak ada cek pointer/count terhadap ukuran image
  1MB maupun ukuran partisi** di loader.
- Akibat bila image ter-craft: OOB read DRAM melewati mblock
  1MB saat dump + nilai kalibrasi tegangan (offset DVFS)
  dari data di luar image dipakai pemanggil. Tulis dari parser
  sendiri tidak terlihat (hanya global pointer section + print);
  efek tulisnya lewat pemrograman tegangan PMIC di init
  kalibrasi, nilai dari image itu sendiri.

Vonis: cacat bounds nyata kelas D4, tapi **sirkular** — crafting
`para` yang lolos `part_load` auth butuh tulis storage pasca-SLA
atau kunci; pada titik itu restore stok mendominasi. Bukan pintu
masuk, bukan jalur auth/slot. D7 BT→**TT mekanisme, nilai
unbrick nol** (keyakinan sedang-tinggi; pemakaian nilai sesudah
dump tidak baris-per-baris, tapi tidak mengubah vonis input).

## 3. D8 — EMI record preloader: image sendiri, sirkular penuh

Parser/seleksi EMI di dramc init sekitar **0x220e80–0x2213d6**
(string `decode_emi_info` 0x221384, `update_emi_setting`
0x2213ac, `emi checksum failed` 0x220f46):

- Input dibaca dari **image preloader sendiri** (record EMI
  tertanam, dibaca via 0x206b2c/0x206b48 sebesar header 0x28 +
  array record), bukan partisi, bukan host. Jalan pra-handshake
  di platform-init; PID hidup di unit acuan membuktikan lolos.
- Gerbang: magic header `0x9502` (0x220ea4–ac), checksum 16-bit
  0x21f974 atas header 0x28 dan atas array **0x420B**
  (0x220f2e–44), seleksi record stride **0x58** yang cocok
  chip/efuse ID (loop 0x2210ea–0x22118a, field +0x48/+0x10/+0x18
  dibandingkan), tipe DRAM dari field record divalidasi ke
  himpunan nilai sah (0x2211ac–0x221238, di luar itu assert
  dramc line 0x731/0x737).
- Kelemahan: loop seleksi `sl < count` (signed, 0x2210f0) dengan
  count dari header/global **tanpa clamp eksplisit ke
  0x420/0x58 = 12 record** yang terlihat di loop; count
  ter-craft + checksum 16-bit yang dihitung ulang (bukan
  kriptografis) → OOB read global melewati array, field hasil
  dipakai konfigurasi EMI/DRAMC. Sumber persis count tidak
  ditelusuri tuntas run ini — itu pengecualian eksplisitnya.

Nilai unbrick jujur: **nol**. Mengubah record = menulis preloader
di boot LU yang harus lolos verifikasi BROM dulu; unit yang
preloader-nya jalan sampai PID 0x2000 sudah membuktikan EMI
record-nya sah. Ini bukan permukaan host/storage bebas.
D8 BT sebagian→**TT kelas + input, sisa count-source TI**.

## 4. Race IRQ: terputuskan dari kode — tidak ada IRQ

### 4.1 Handler USB murni polling, IRQ dimatikan eksplisit

- Handler 0x2445c8 punya **tepat 1 caller BL: 0x245486** di
  `service_interrupts` 0x24542c. Tidak ada pointer handler di
  tabel mana pun (scan nilai absolut 0x2445c8/0x2445c9: nol),
  tidak ada literal NVIC/GIC (0xe000e100/0x0c001000 dst: nol),
  tidak ada CPSID/CPSIE/MSR PRIMASK di kode USB (scan encoding:
  hanya false-positive di literal pool).
- Reset/init USB 0x2444d0 **menulis 0 ke IntrTxE (0x11200006),
  IntrRxE (+2), IntrUSBE (+5)** (0x2444dc–e0): enable interrupt
  controller USB dimatikan eksplisit. Yang tersisa hanya status
  register yang dibaca polling.
- `service_interrupts` 0x24542c: baca IntrTx/IntrRx/IntrUSB
  (0x11200002/+2/+8), tulis-balik untuk clear, mask bit3
  IntrUSB (suspend) dari snapshot (`and #0xf7` 0x245460 —
  suspend sendirian tidak memanggil handler), bila ada bit
  lain panggil handler sekali dengan snapshot itu.
- Handler memproses **maks 1 paket RX per endpoint per panggilan
  service** (bulk OUT 0x244b72 sekali untuk EP2, lalu selesai;
  EP1 jalur TX). Paket yang tiba di tengah handler menyetel bit
  IntrRx lagi dan diproses service berikutnya — tidak ada
  preemption, tidak ada prioritas, tidak ada masking CPU yang
  relevan. **Race IRQ vs polling tidak eksis di build ini.**

### 4.2 Siapa mengonsumsi EP OUT pra-handshake — urutan deterministik

Konsumen yang menolkan offset RX `[rx+0x18]` hanya tiga:
tty-service 0x245494 (service→TX→salin RX ke ring→nol di
0x245514–18), receive-poll 0x2456a8 (service→salin→nol
0x2456de), dan jalur baca usbdl lewat keduanya. Urutan fase:

1. **Loop enumerasi** 0x227f6a: kick WDT + service, **tanpa
   konsumen**. Tapi EP bulk baru dikonfigurasi SET_CONFIGURATION
   (0x2448f0→0x2453ec, yang sekaligus menyetel flag enumerated
   0x2762c4=1 sebelum konfigurasi EP). Iterasi berikutnya:
   service memproses maks **1 paket bulk OUT (512B, offset=512)**
   lalu cek enumerated → keluar loop. Sebelum SET_CONFIGURATION
   EP bulk belum aktif; apakah controller NAK/stall paket OUT
   ke EP belum-terkonfigurasi adalah perilaku hardware (BT).
2. **Fase handshake** 0x228060: tiap iterasi kirim READY via
   write 0x245650 — loop chunk-nya memanggil service
   (0x24568c) lalu di akhir tty-service 0x245494 yang
   **service sekali lagi sebelum** mengonsumsi+menolkan.
   Jadi dua service tanpa konsumen berurutan di jalur READY.
3. Receive-poll 0x2456a8 sesudahnya: service + konsumsi + nol.
   Bila ring tty ≥0x200, service bahkan dilewati (0x2456b0).
   Delay 20ms saat tak ada data (0x2280de): tidak ada service,
   paket hanya antre di FIFO controller.

Konsekuensi aritmetika (ini penjelasan kode untuk "3 paket"
TXWIN, bukan race): paket bulk yang sudah antre di FIFO saat
SET_CONFIGURATION selesai dapat diproses berturut-turut oleh
(1) service loop-enum terakhir, (2) service di write READY,
(3) service di tty-service penutup write — **tiga paket 512B
tanpa konsumen di antaranya, offset 512→1024→1536**, melewati
kapasitas 0x400 pada paket ketiga dan menimpa struct EP0
(+0x424 pointer) sesuai `txwin-layout-ram.md`. Sesudah itu
konsumen menyalin `[rx+0x18]` byte ke ring dan menolkan offset.

Yang **tidak** bisa diputuskan offline (pengecualian eksplisit,
kelas A15): (a) kedalaman FIFO EP OUT + perilaku NAK saat host
mengirim 3 paket HS beruntun sebelum service pertama — apakah
ketiganya benar-benar antre sebagai 3 paket terpisah; (b) RxCount
register = panjang paket pertama apa adanya saat FIFO berisi
banyak paket; (c) DMA RX berhenti/lanjut persis kode saat
tujuan melewati buffer; (d) timing enumerasi host nyata vs
loop. Ini mutlak butuh perangkat donor; urutan poll-nya sendiri
sudah pasti dari kode.

### 4.3 WDT timeout dari kode: tidak disetel preloader

- Kick: 0x245970 tulis 0x1971 ke 0x10007008; dipanggil tiap
  iterasi loop enum (0x227f6a) dan handshake (0x228092) —
  selama polling jalan WDT tidak akan menembak.
- **WDT_LENGTH (0x10007004) tidak pernah ditulis** di jalur boot
  (literalnya hanya muncul di tabel dump register 0x245ea0);
  mode-config 0x2457be tidak punya caller BL; WDT_PRE 0x245bc0
  (platform-init) hanya membaca/mencetak status + menyetel bit
  IRQ di 0x10007024, tidak menyalakan/mengatur timeout.
  Disable 0x245940 hanya dari 0x2460fa bersyarat.
- Jadi timeout runtime = warisan BROM/default hardware, **tidak
  terputuskan dari dump** (konsisten timing-assert §5). Relevansi
  race: satu-satunya tunggu tanpa kick di jalur USB adalah loop
  DMA-selesai RX 0x2442d8 — bila DMA tak pernah selesai, WDT
  (bila enable dari BROM) adalah satu-satunya jalan keluar,
  durasinya tak diketahui offline.

## 5. Sisa parser cert/GFH input non-storage

Enumerasi caller (scan BL) menutup kelompok ini:

- Cert chain 0x249e8c: caller hanya boot_para (0x207eb4) dan
  part_load (0x234c18) — keduanya storage.
- MMM/sec-config 0x249400: caller hanya getter internal
  0x249556/0x249594/0x249600 — record image preloader sendiri.
- Hash image 0x24a14c: boot_para + part_load — storage.
- **Satu-satunya parser verifikasi berinput host: verify DA
  0x249ab8** (via wrapper 0x23c854, cmd D7). Isinya bukan
  parser cert: hash DA ke buffer stack 0x20B (0x24b99a),
  `sig_len` harus persis 0x100 (0x249b2a, selain itu error
  0x101007), memcpy sig 0x100B ke stack (0x249b30–36), RSA
  verify 0x24b62a dengan kunci global dari MMM, flag hasil
  `[sp+0x1c]==1`. Tidak ada ASN.1/OID/panjang dari host yang
  diparse; semua ukuran tetap. Sisa TI-nya hanya inti bignum
  RSA internal (A14 brutal2), bukan parser.
- GFH header image (0x234adc) hanya dicapai part_load storage.

Vonis: **tidak ada sisa parser cert/GFH berinput host yang belum
terpetakan** selain bignum internal A14. D10 coprocessor image
(SSPM/TEE/SCP/DPM) tetap BT sebagian tapi inputnya storage
lewat part_load yang sama — di luar kelompok non-storage ini,
tidak digali run ini.

## 6. Pengecualian eksplisit (tak terputuskan offline)

- Hardware USB: FIFO depth/NAK EP belum-terkonfigurasi dan saat
  antre 3 paket, RxCount multi-paket, perilaku DMA melewati
  buffer, suspend/resume, HS/FS nyata (A15 tetap BT).
- WDT enable/timeout runtime warisan BROM; durasi long-press
  PMIC; timing enumerasi host nyata.
- Sumber persis count record EMI (D8) dan pemakaian nilai
  kalibrasi sesudah dump PICACHU (D7) tidak baris-per-baris —
  keduanya tidak mengubah vonis input/sirkular.
- Bignum RSA internal (A14) dan parser image coprocessor
  storage (D10) tetap TI/BT seperti brutal2.
- Build unit brick bisa beda; data unit brick tetap nol.

## 7. Dampak ke tabel brutal2

- D3 BT→TT bersih. D7 BT→TT mekanisme (sirkular). D8 TI/BT→TT
  kelas+input (sirkular, nilai nol).
- A16 race IRQ: **tertutup dari kode** — tidak ada IRQ; yang
  tersisa murni A15 hardware + timing host. Urutan 3-service
  tanpa konsumen (enum→READY-write→tty-service) adalah
  mekanisme akumulasi TXWIN yang deterministik, memperkuat A5:
  syaratnya bukan memenangkan race, tapi 3 paket HS antre di
  FIFO pada jendela SET_CONFIGURATION→READY pertama.
- Prioritas lapangan tidak berubah: capture Phoenix unit brick dulu;
  uji TXWIN hanya di donor/unit cadangan atas keputusan user.
