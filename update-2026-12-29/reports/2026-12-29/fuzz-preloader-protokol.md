# Audit protokol host preloader P661N sebelum DA — 29 Des 2026

Offline/read-only. Tidak ada HP disentuh/flash/kontak. Bukan instruksi eksekusi.
Bahan: `~/workspace/your_files/dump_preloader_ufs.bin` 4.194.304 byte,
SHA-256 `0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73`,
VA = file + 0x1FFF10, build 20250106-150845. Disassembly Capstone 5.0.7
Thumb-2 sendiri + resolusi ROPI/literal + model Python validator (§5).
Koreksi atas laporan handshake-expdb.md: callback 0x22a854 **bukan**
usbdl DA, melainkan parser string mode tool (§2). Send/jump DA ada di
handler protokol D7/D5 (§3).

## Vonis

**Permukaan tertutup. Tidak ada kandidat perintah tak terdokumentasi
yang menulis storage host-controlled atau mengubah slot.** Yang bisa
diubah host sebelum DA: (1) memori hanya whitelist sempit WDT + 1
register (§4), (2) register PMIC 16-bit apa pun (§3 C6/C7), (3) boot
mode lewat string tool termasuk FASTBOOT, meta digerbang auth/forbidden
(§2), (4) flag dramtest tetap di proinfo + reset (0x95), (5) DA ke
alamat DRAM tetap 0x40200000 dengan verifikasi signature 0x100 byte
(D7) lalu jump tetap (D5). Alamat DA/jump dari host **diabaikan**.
Tidak ada perintah baca/tulis partisi, ubah misc/slot, atau tulis
memori bebas di protokol ini.

## 1. bldr_handshake 0x227ee4 — pintu masuk

- Caller tunggal main 0x22b216. Tanpa kabel (deteksi PMIC 0x2359a8
  gagal) return langsung; enumerasi USB timeout 8000 ms
  (sb=0x1f40 @0x227f20), power-key skip enumerasi paling awal tick
  ke-2 (0x227fbc–0x227fda); handshake window 2500 ms (r5=0x9c4
  @0x227f24).
- Baca maks **8 byte** ke buffer stack sp+0x20 (r4=8 @0x228034,
  clamp 0x22809c–0x2280a4). Byte pertama 0xa0 → handler protokol
  0x208930 (0x2280c6, argumen struct sp+0x2c: {1, timeout, ptr
  callback baca/tulis sp+0x18 dari GOT}, timeout 0x12c=300 ms).
  Bukan 0xa0 → byte dikonsumsi sampai 8, lalu callback mode §2
  dengan buffer itu (0x2280fc–0x22810e, blx [struct_main+8]).
- Sesudah callback sukses (return ≠0): tunggu disconnect maks
  1000 ms (0x228110–0x22817e), return 1 ke main (boot mode
  diteruskan ke LK). Gagal: return 0, boot normal lanjut.
- Store fungsi ini seluruhnya stack lokal. Buffer 8 byte tidak bisa
  overflow: bacaan di-clamp sisa r4, penunjuk maju sejumlah terbaca
  (0x2280d6–0x2280dc).

## 2. Callback 0x22a854 — parser string mode tool (koreksi label)

Argumen: r0 struct main (+4 = flag forbidden), r1 {buf8, len},
r2 struct handler (callback baca/tulis di +8). Perbandingan
strncmp 0x23df86 sepanjang min(len string, len buffer); string
dikenal (ROPI ter-resolve):

| String host | Balasan | Boot mode ditulis | Gerbang |
|---|---|---|---|
| `AT+` + `AT+NBOOT` | `AT+OK` (bukan NBOOT: `AT+UNKONWN`) | 5 (@0x22ab06) | flag forbidden → `METAFORB` |
| `METAMETA` | `ATEM0001` → baca 12 B → `ATEM0002` → baca 16 B → `ATEMATEX` | 1 (@0x22aa54) | tran_meta_auth 0x23e4dc atas 12+16 B; gagal = `tran_meta_auth failed.` return 0; forbidden → METAFORB |
| `FACTFACT` | `TCAFTCAF` | 4 (@0x22aab4) | forbidden → METAFORB |
| `ADVEMETA`/`CAF` | `ATEMEVDX` | 5 (@0x22ab06) | forbidden → METAFORB |
| `FACTORYM` | `MYROTCAF` | 6 (@0x22ab62) | baca 12 B tambahan (meta_com_id) |
| `FASTBOOT` | `OBTSAF` | 0x63=99 (@0x22aba4) | — |
| lain | — | — | return 0, boot normal |

- Global boot mode ditulis via GOT 0x26988c → 0x2744e8; meta_com_id
  GOT 0x269af4, meta_log_disable GOT 0x269af8, md_type ditulis ke
  header DA DRAM +0x81000+0x998/0x999 (0x22a93e) — bukan storage.
- Flag forbidden: r7=[struct_main+4], bit31 set → jalur METAFORB
  (0x22a932–0x22a946 dst). Ini yang diisi main dari efuse META DIS.
- **FASTBOOT dari host nyata** (mode 99 ke LK), tetapi itu hanya
  memilih mode LK; UBL off tetap mengunci flash fastboot. Bukan
  tulis storage/slot. Meta/factory sama: mode saja, tulis meta ada
  di LK dan METAMETA digerbang challenge-response.
- Parsing: semua bacaan lanjutan panjang tetap (12/16 byte) ke
  buffer stack sp+0x14/sp+0x20; tidak ada panjang dari host.

## 3. Handler protokol 0x208930 — dispatcher perintah

Sync: pola 4 byte `a0 0a 50 05` (literal VA 0x24ef3d), state
machine fp = jumlah cocok (0x208962–0x2089c0), tiap byte dibalas
komplemennya (~byte, 0x208992–0x2089ba), timeout total 300 ms
(sl, cek 0x208964–0x20896a) → return −1. Sesudah sync: bila
[struct]==1 dan cek 0x23a22c==0, panggil 0x240d5c(0xe1000) +
0x23a304(1) (0x2089c2–0x2089d8, persiapan download internal).
Loop perintah (0x2089fc): baca 1 byte, echo byte itu kecuali 0xfe,
dispatch; **tidak ada timeout di loop perintah**, perintah tak
dikenal diabaikan (balik baca byte berikut). Helper: send16
0x208718, send32 0x208740, recv16 0x208774, recv32 0x2087a4 —
semua big-endian, panjang tetap, nilai host di-echo balik di
hampir semua perintah. Return callback recv diabaikan helper;
caller menginisialisasi variabel 0 sehingga gagal baca = nilai 0.

| Cmd | Arti (dari kode) | Parsing & batas | Efek |
|---|---|---|---|
| 0x80 | reset/power | send16 0, delay 100 | loop kick WDT + cek power (0x208d6a) |
| 0x95 | dramtest proinfo | tanpa argumen host | baca proinfo 0x234 B (0x24b334), tulis "dram"+byte4 di +8, tulis balik proinfo (0x24b06c→part_write), reset 0x2459cc. **Tulis storage tetap internal, isi bukan dari host** |
| 0xa1/0xd3 | write16 mem | recv32 addr, recv32 count; addr genap, count≠0, count×2 tak overflow (0x208860) | validator §4, lalu recv16 per kata → [addr+i×2]; a1 tanpa status awal/akhir, d3 dengan |
| 0xa2/0xd0 | read16 mem | addr bit31=0, count≠0, overflow dicek (0x2087e4) | validator §4, send16 per kata |
| 0xc4 | echo32 pair | recv32×2, echo keduanya | status 0; tidak ada efek lain (0x208a5c) |
| 0xc5/0xdb | nop | — | status 0 |
| 0xc6 | read PMIC | recv16 reg | 0x2379f8 reg, mask 0xffff; send status + nilai |
| 0xc7 | write PMIC | recv16 reg, recv16 val | 0x237a38 reg=val mask 0xffff. **Reg PMIC 16-bit apa pun, tanpa whitelist** (low-level 0x238f5c/0x238f6a hanya menolak bit >16) |
| 0xd1 | read32 mem | addr %4=0, count≠0, count×4 overflow dicek (0x208e5c) | validator §4 r2=1, send32 per kata |
| 0xd4 | write32 mem | sama (0x208eba) | validator §4 r2=0, recv32 per kata → memori |
| 0xd5 | jump DA | recv32 addr (di-echo, **diabaikan**) | hanya bila flag DA-verified=1, kalau tidak status 0x7024; tulis argumen {0x58885168,1,3} di 0x401ffff4, cache ops, jump tetap 0x40200000 via 0x22ae30 (0x208ce8) |
| 0xd7 | send DA | recv32 addr (diabaikan), recv32 len, recv32 sig_len; len>0x400000 → assert download.c:0x22a | recv len byte → **0x40200000 tetap**, checksum XOR16 dikirim; verifikasi §6; gagal → memset DA 0 + assert download.c:0x257 |
| 0xd8 | target config | — | send32 bit efuse: 0x24da94→bit0, 0x24daf8→bit1, 0x24dae8→bit2 |
| 0xe1 | chip id | — | send32 0x10 + 16 byte 0x24919c (nol bila gagal) |
| 0xe7 | soc id | — | send32 0x20 + 32 byte 0x2491cc (nol bila gagal) |
| 0xf0 | cek konstanta | recv32 | status 0 bila nilai == 0x08825252, selain itu −1 |
| 0xfb | versi | — | send16 7, send16 0 |
| 0xfc | hw subcode | — | send16 [0x8000004], [0x8000008], [0x800000c] |
| 0xfd | hw code | — | send16 [0x8000000] |
| 0xfe | — | tanpa echo | send byte 3 |

Perintah lain (0xd6, 0xd9, 0xda, 0xdc–0xdf, 0xe0, 0xe2–0xe6,
0xe8–0xef, 0xf1–0xfa, 0xff, dst): tidak ada cabang dispatch,
diabaikan. Enumerasi dispatch dibaca dari rantai cmp
0x208a26–0x208b4a — daftar di atas lengkap untuk handler ini.

## 4. Validator memori 0x23cca8/0x23cc38 — whitelist sempit

- Wrapper 0x23cca8: `cmn addr,len` carry (addr+len ≥ 2^32) →
  print "addr + len overflow!!" (string file 0x5b3f3) return −1.
- 0x23cc38: r2≠0 (read) cek 3 range tabel file 0x688e0; r2=0
  (write) cek 2 range tabel file 0x688d0. Kontainmen 0x23cc14:
  addr ≥ awal, addr+len > addr, addr+len ≤ akhir range. Di luar
  → print "[SEC_REGION] Not Allowed" return −1; status protokol
  0x1000/0x1001.
- Isi tabel (dibaca dari dump):

| Arah | Range | Catatan |
|---|---|---|
| read+write | 0x10007000 len 0x1000 | wilayah WDT |
| read+write | 0x1001a080 len 4 | satu register |
| read saja | 0x11f10000 len 0x1000 | SRAM |

DRAM DA 0x40200000, preloader, misc/bootctrl, storage: **di luar
whitelist, baca maupun tulis ditolak**. Ini menutup peek/poke
memori bebas dari protokol preloader (beda dari DA2 yang memang
sudah mati pra-auth).

## 5. Emulasi parser/validator (model Python dari kode)

Model kontainmen + wrapper dijalankan atas 10 kasus tepi: tulis
WDT penuh lolos, straddle akhir range ditolak, register 4-byte
persis lolos, +4 ditolak, tulis range read-only SRAM ditolak,
baca SRAM lolos, baca/tulis DRAM DA ditolak, wrap 0xfffffff0+0x20
ditolak, len 0 ditolak. Semua cocok prediksi kode. Count
read/write16/32 dicek overflow sebelum validator (count×2/×4
dibandingkan count, 0x208810/0x208894/0x208e86/0x208ee4), addr
alignment dicek (genap untuk 16-bit, %4 untuk 32-bit), jadi
tidak ada jalan len raksasa membungkus validator.

## 6. Send DA D7 — verifikasi

- Len ≤0x400000 untuk recv (assert di atasnya), tetapi verifikasi
  menolak len >0x60000 (status 0x1d10, 0x208c64), sig_len ≥ len
  ditolak (0x1d18), sig_len harus persis 0x100 (0x23c854 cmp
  r3,#0x100, selain itu −1) lalu verify 0x249ab8 atas ekor
  [addr+len−sig_len]. Gagal: status 0x7024, DA di-memset 0,
  assert. Sukses: byte flag DA-verified=1 (0x208cdc–0x208ce6),
  status 0 — prasyarat D5.
- Gerbang sec: 0x249620(1)==0 → print `usbdl_vfy_da:disabled`
  dan lolos tanpa verify (0x208c48–0x208c5c). Untuk image stok
  tipe sec 0x11 fungsi itu return 1 (bedah gerbang 21/28 Des),
  jadi verify **aktif** di P661N stok. 0x23c864 assert bila cek
  hash internal gagal, selain itu return 0.
- Checksum XOR16 hanya integritas transport, bukan keamanan;
  yang menentukan signature. Alamat host tidak dipakai sama
  sekali: recv dan jump selalu 0x40200000.

## 7. Fakta / inferensi / tidak tahu

- **Fakta:** daftar perintah lengkap dari dispatch; whitelist
  memori persis dari tabel; alamat DA/jump tetap; 0x95 menulis
  proinfo tetap + reset; PMIC write tanpa whitelist reg; string
  mode + mode FASTBOOT 99; meta digerbang auth/forbidden.
- **Inferensi:** nama perintah (read16/write PMIC/dramtest) dari
  perilaku kode + string download.c/proinfo, bukan dokumentasi
  vendor. Arti bit target config D8 dari fungsi efuse yang sama
  dengan laporan gerbang.
- **Tidak tahu:** perilaku LK sesudah mode FASTBOOT/meta dipilih
  (di luar dump preloader); apakah reg PMIC tertentu bisa
  mengubah keadaan daya yang berguna selain reset; build unit
  matot bisa beda. Tidak satu pun membuka tulis storage/slot
  dari protokol ini.

## Kesimpulan untuk misi gratis

Protokol host preloader **tertutup**: tidak ada perintah
tersembunyi tulis storage, ubah slot/misc, atau poke memori
bebas. Sisa permukaan nyata hanya PMIC write (daya/reset),
boot-mode FASTBOOT/meta (mode LK, tetap terkunci UBL off), dan
DA signed ke alamat tetap. Jalur gratis tidak bertambah dari
sini; Phoenix lewat preloader tetap jalur utama.
