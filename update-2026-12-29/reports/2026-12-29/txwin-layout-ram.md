# TXWIN layout RAM buffer RX preloader P661N — 29 Des 2026

Offline murni, tanpa PoC, tanpa uji perangkat. Bahan
`preloader_b_143_8ysh.img` build `20250106-150845`, VA = file + 0x1FFF10,
Capstone Thumb-2. Lanjutan `audit-txwin.md` (cacat RX tanpa clamp
terbukti); tugas ini resolve alamat RAM + tetangga overflow.

## Vonis

**Layout ter-resolve tuntas dari GOT. Klaim TXWIN "pointer TX di bawah
RX" TIDAK persis di build ini — urutannya RX, lalu EP0, lalu TX —
tetapi itu tidak menyelamatkan: overflow RX menimpa struct EP0 dulu
(+0x414), lalu struct TX (+0x954), termasuk field pointer data
+0x10 dan offset +0x18 kedua struct, yang dibaca konsumen TX/EP0
sebagai pointer sumber dan panjang. Dampak realistis: tulis memori
terkendali host pre-auth terbukti secara layout; kontrol aliran
plausibel tapi belum terbukti; crash saja adalah lantai, bukan
langit-langit.**

## 1. Alamat absolut tiga struct URB (terbukti)

Fungsi alokasi/init URB 0x24500c memilih struct dari byte endpoint
`r3=[r1]`: bit7 (IN) → cabang `bmi` 0x24501a; nibble bawah 0 (EP0) →
`beq` 0x245014; selain itu (OUT bulk) → jatuh ke 0x24501c. Tiap cabang
`ldr r4,[pc,#imm]; add r4,pc; ldr r4,[r4]` — literal ROPI menunjuk
slot GOT, isi slot adalah alamat RAM absolut global:

| Cabang | Literal | Slot GOT | Alamat struct | Peran |
|---|---|---|---|---|
| OUT bulk (jatuh) | 0x245054 = 0x24bca | 0x269bec | **0x2759ec** | **RX** |
| EP0 (nibble 0) | 0x245058 = 0x24bc6 | 0x269bf0 | **0x275e1c** | EP0 |
| IN (bit7) | 0x24505c = 0x24bc2 | 0x269bf4 | **0x27635c** | TX |

Konfirmasi arah dari pemanggil enumerasi endpoint 0x245268–0x245298:
byte endpoint bit7 set (`bpl` gagal) → argumen `sb` (IN/TX), bit7
clear → argumen `r7` (OUT/RX); pemanggil EP0 0x244de6 terpisah.
Struct bukan heap dinamis: tiga global .bss tetap, di-memset 0x41c
di 0x245032–0x24503a, field +0x10 = struct+0x1c (pointer data),
+0x14 = 0x400 (kapasitas), +0x18 = offset terisi (0 sesudah memset).

Layout RAM (jarak antar-struct dari alamat GOT, bukan tebakan):

```
0x2759ec  RX struct  (0x41c)   data 0x275a08 .. 0x275e08
0x275e08  celah 0x14 byte      (global 0x2759d4/dc/e4/e8 ada di bawah RX)
0x275e1c  EP0 struct (0x41c)   data 0x275e38 .. 0x276238
0x276238  wilayah global lain  (0x2762c4, 0x2762c8, 0x2762e4, 0x276324)
0x27635c  TX struct  (0x41c)   data 0x276378 .. 0x276778
0x276778+ global berikutnya    (0x2767d4, 0x276808, 0x27682c, 0x276840...)
```

RX→EP0 = 0x430, EP0→TX = 0x540. Jadi V5 TXWIN "TX tepat di bawah
RX" tidak berlaku harfiah di build Transsion ini; yang tepat di
bawah RX adalah EP0, TX dua struct di bawahnya. Secara eksploitasi
beda ini soal jarak, bukan soal ada/tidaknya target pointer.

## 2. Yang tertimpa per ambang overflow (terbukti aritmetika layout)

Offset dihitung dari awal data RX 0x275a08; host mengendalikan isi
byte yang ditulis DMA RX (paket OUT HS 512B, tanpa clamp, offset
akumulatif — audit-txwin.md §2).

| Offset overflow | Alamat | Yang tertimpa |
|---|---|---|
| +0x400 | 0x275e08 | akhir struct RX; celah 0x14 byte |
| +0x414 | 0x275e1c | awal struct EP0: +0x00/+0x04 (salinan argumen init) |
| +0x424 | 0x275e2c | **EP0 +0x10 pointer data** |
| +0x428 | 0x275e30 | EP0 +0x14 kapasitas |
| +0x42c | 0x275e34 | **EP0 +0x18 offset/panjang** |
| +0x430.. | 0x275e38 | buffer data EP0 sendiri |
| +0x800 | 0x276208 | masih di dalam buffer data EP0 (berakhir 0x276238) |
| +0x830.. | 0x276238 | global 0x2762c4/0x2762c8/0x2762e4/0x276324 (belum diidentifikasi peran; di luar tiga struct) |
| +0x954 | 0x27635c | awal struct TX |
| +0x964 | 0x27636c | **TX +0x10 pointer data** |
| +0x968 | 0x276370 | TX +0x14 kapasitas |
| +0x96c | 0x276374 | **TX +0x18 offset/panjang** |
| +0x970.. | 0x276378 | buffer data TX |
| +0x1000 | 0x276a08 | melewati TX, global 0x2767d4..0x2769fc |

Tidak ada stack/return address di jalur ini sejauh peta global:
yang tertimpa adalah struct dan global .bss, bukan stack. Callback
function-pointer di tetangga dekat tidak ditemukan; target bernilai
adalah field pointer/panjang EP0 dan TX.

Catatan jumlah paket: mencapai TX pointer (+0x964) butuh ±2.404
byte terakumulasi = 5 paket HS 512B tanpa konsumen jalan di
antaranya (jendela pre-handshake 2500 ms, audit-txwin §2). Mencapai
EP0 pointer cukup 2 paket (1.060 byte). Ini aritmetika, bukan PoC.

## 3. Konsumen field tertimpa (terbukti disassembly)

- **TX 0x2443d0**: `r2=[tx+0x18]` (0x2443f4) panjang, `r1=[ep+0x14]`
  offset endpoint, `r6=[tx+0x10]`… koreksi peran: yang dibaca
  sebagai pointer sumber salin FIFO adalah `[urb+0x10]` di
  0x244428 (`ldr r2,[r7,#0x10]; add r2,r3`) lalu byte disalin dari
  `r2` ke register FIFO endpoint (0x24443e–0x244444), panjang dari
  `[urb+0x18]-[ep+0x14]` ter-clamp hanya oleh nilai itu sendiri.
  Artinya: pointer TX yang tertimpa host = preloader membaca memori
  arbitrer dan mengirimnya keluar USB (read primitive), dan/atau
  offset TX tertimpa menggeser sumber+panjang. Nilai sepenuhnya
  dari byte paket host.
- **EP0**: handler 0x2445c8 memakai struct EP0 untuk setup/control
  transfer; field +0x10/+0x18 yang tertimpa mengubah tujuan copy
  EP0 berikutnya (jalur copy manual 0x2442ee memakai
  `[urb+0x10]+[urb+0x18]` yang sama) — tulis lanjutan ke alamat
  pilihan host pada transfer EP0 berikutnya. Ini rantai tulis
  terarah yang plausibel, belum dibuktikan end-to-end offline.
- **Konsumen tty 0x245494**: membaca `[rx+0x18]`/`[rx+0x14]` dan
  menolkan offset sesudah konsumsi (0x245514–0x245518) — hanya
  jalan dari baca usbdl sesudah handshake, jadi tidak menutup
  jendela pre-handshake.

Semua nilai tertimpa dikendalikan host byte-per-byte (isi paket
OUT). Tidak ada canary/cookie di struct (memset polos 0x41c).

## 4. Vonis dampak + keyakinan

- **Tulis memori terkendali pre-auth: terbukti secara layout.**
  Overflow RX menimpa pointer+panjang EP0 pada +0x424 dan TX pada
  +0x964, keduanya field yang dipakai konsumen sebagai
  pointer/panjang. Keyakinan tinggi.
- **Read primitive via TX redirect: plausibel kuat.** Konsumen TX
  menyalin dari `[tx+0x10]` ke USB; rantai persis (timing IN token
  vs akumulasi OUT) butuh uji perangkat. Keyakinan sedang-tinggi.
- **Kontrol aliran / DA arbitrer / Secure Boot State: klaim
  penulis TXWIN, belum terbukti di P661N.** Layout kita mendukung
  bahan bakunya (pointer tertimpa, tanpa canary), tetapi rantai
  lengkapnya tidak dibangun/dibuktikan di audit ini. Keyakinan
  sedang bahwa rantai sekelas itu mungkin; rendah untuk klaim
  spesifik tanpa uji.
- **Crash saja: lantai dampak, bukan vonis.** Bahkan tanpa rantai
  apa pun, menimpa struct EP0/TX dengan data host merusak sesi
  preloader. Keyakinan tinggi.
- **Sama dengan CVE-2026-68669:** tetap kandidat terkuat, belum
  terbukti dari sumber resmi. Keyakinan sedang.

## 5. Yang masih butuh uji perangkat + uji termurah aman (rancangan)

Belum bisa diputuskan offline: (a) perilaku controller/DMA pada
akumulasi >0x400 (berhenti, wrap, atau lanjut persis kode);
(b) timing nyata jendela 2500 ms vs enumerasi host; (c) apakah
rantai TX-redirect benar menghasilkan data terbaca di host;
(d) peran global 0x2762c4–0x276324 di antara EP0 dan TX.

Uji termurah yang aman, di donor/unit sehat cadangan (bukan unit
pemilik unit brick, bukan HP satu-satunya user): host mengirim paket OUT HS
beruntun pre-handshake sejumlah terkendali (mis. total sedikit di
atas 0x400, pola byte penanda), amati: sesi crash/hang, PID
berubah, atau preloader tetap menjawab handshake sesudahnya.
Satu variabel per run, mulai dari ambang terkecil (+0x400..+0x430,
hanya celah+awal EP0), jangan langsung ke ambang TX. Risiko
realistis: hang sesi, pulih power-cycle (tulis hanya RAM sesi
preloader, bukan storage). Keputusan dan eksekusi: user, di luar
tugas ini. Capture Phoenix unit brick tetap prioritas dan tidak boleh
dikorbankan untuk uji ini.
