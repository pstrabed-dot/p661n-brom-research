# Brutal22 C — Nilai diagnostik OOB read GET_DESCRIPTOR + EP0 sisa tuntas

Offline murni, read-only, audit kode saja. Tanpa PoC/urutan exploit,
HP tidak disentuh. Bahan sama brutal21: `preloader_b_143_8ysh.img`
(salinan lokal `rea-cases/mcupm-p661n/work/preloader_b.img`,
4.194.304 B, sha256 `44a9722d…717d9` diverifikasi ulang sesi ini),
VA = file + `0x1FFF10`, Thumb-2. Dibaca ulang sesi ini: handler EP0
`0x2445C8–0x244B82`, copy helper `0x24458C`, TX `0x2443D0`, flush
`0x24445C`, usb_init `0x245060`, tabel string `0x268F70` dan seluruh
kata idx 6–255 (`0x268F88–0x26936C`) dihitung dari binary.

## Vonis

1. **Leak ini alat fingerprint layout/kode bersyarat, bukan oracle
   K2/seccfg/flag.** Dari 250 kata idx 6–255 hanya **20** menunjuk
   image/SRAM (idx 8, 9, 16, 17, 43–57, 60); **tidak satu pun**
   menunjuk BSS. Tidak ada kata yang berada dalam 255 B sebelum
   K2 `0x2684E8`, GOT-K2 `0x269B8C`, flag DA `0x272158`, lock
   `0x2745A4`, atau pointer seccfg `0x2769D0` — jadi ketiganya
   (K2, seccfg, flag) **tidak terbaca lewat jalur ini**, sendiri
   maupun dikombinasikan. Kombinasi dengan oracle D7 hanya menaikkan/
   menurunkan prior "build sekeluarga acuan", tidak menjawab bit K2.
2. **Subset yang aman secara kode hanya idx image, dan itu pun
   bersyarat layout sama.** Di unit yang build-nya justru belum
   diketahui, kata di idx yang sama bisa berisi nilai kelas lain
   (MMIO/null/kecil) — maka klaim "memvonis build tanpa risiko hang"
   **tidak bisa dibuat**. 230/250 idx adalah deref alamat
   MMIO/packed/kecil/null/DRAM/lain dengan perilaku fault dan efek
   samping baca yang tidak diketahui offline.
3. **State unit tidak terbaca.** String sah statis (`MT65xx
   Preloader`, `USB CDC ACM for preloader`, dst), device descriptor
   statis (VID `0x0e8d`, PID `0x2000`, bcdDevice 1.00), tidak ada
   serial/chip-id di descriptor. GET_STATUS/GET_CONFIGURATION hanya
   mencerminkan state sesi USB itu sendiri.
4. Koreksi kecil atas brutal21 §4.3: descriptor >64 B **belum
   terbukti terpotong** — flush mempertahankan state 2 bila TX
   mengembalikan >63 B, jadi kelanjutan chunk ada di kode; yang
   menentukan hasil akhir adalah FIFO HW, tidak diketahui offline.
   Cap buffer EP0 terverifikasi `0x400`, jadi batas copy murni
   `min(wLength, byte-pertama-sumber)` ≤255 B.

## 1. Mekanisme (ringkas, dari kode)

Jalur string `0x24486A–0x24487C`: basis tabel dari GOT, `r1 =
tabel[indeks]` tanpa cmp indeks vs 6, `r2 = [r1]` byte pertama,
copy helper `0x24458C` meng-clamp ke `min(wLength−offset,
cap−offset, r2, [r1])` dengan offset direset 0 sebelum dispatch
descriptor. Cap EP0: urb dialokasi `0x24500C`, memset `0x41C`,
buffer urb+`0x1C`, `[urb+0x14]=0x400` (`0x24504A`). Syarat awal
cap `>0xFE` selalu terpenuhi untuk EP0 ini. Byte pertama sumber 0 =
copy 0 B, state 2, flush kosong. Sesudah copy, state=2 dan flush
`0x24445C` dipanggil pada poll yang sama; TX `0x2443D0` menulis
byte-per-byte ke FIFO, flush mereset offset/state hanya bila TX
≤63 B, selain itu state 2 bertahan untuk poll berikutnya.

Konsekuensi diagnostik: yang bisa keluar per request dibatasi byte
pertama sumber — bukan wLength host. Sumber yang byte pertamanya
kecil hanya membocorkan segitu, walau isinya panjang.

## 2. Klasifikasi idx 6–255 (nilai .data awal file)

Hitungan ulang sesi ini, klasifikasi ketat per rentang alamat.
Sebagian kata adalah field struct ter-packing, bukan pointer murni —
tetap dideref sebagai alamat oleh handler.

| Kelas | Jumlah | Idx | Sumber baca / risiko |
|---|---|---|---|
| Image/SRAM | 20 | 8, 9, 16, 17, 43–57, 60 | §3; satu-satunya kelas aman bersyarat |
| MMIO-ish `0x1xxxxxxx` | 103 | tersebar 6, 74–255 | 91 kata `0x11C1xxxx` (tabel register), 5 `0x1001A2xx`, sisanya `0x10002405` (idx6, ter-packing), `0x10210A64`, `0x1B050300`–`0x1F050300` ter-packing. Baca register tak dikenal; memcpy byte-per-byte bisa kena clear-on-read/FIFO; fault/hang tak diketahui |
| Lain/tinggi | 79 | tersebar | sentinel `0xFFFFFFFF` berulang, `0x80808080`, `0xA5A5A5A5`, byte descriptor ter-packing (`0x2010508` dst), alamat `0x00400000`/`0x00F00000`/`0x02000000`/`0x7EF00000`. Hampir pasti tak terpetakan → fault/hang |
| Kecil `<0x10000` | 31 | 7, 15, 20, … 251 | nilai 1/0x40/0x200/0xC00 dst sebagai alamat rendah; alias BROM/SRAM atau fault, tak diketahui |
| Null | 14 | 42, 81, 82, 86, 87, 156, 162, 168, 174, 180, 186, 192, 198, 252 | deref alamat 0 |
| DRAM | 3 | 11 `0x40000002`, 59 `0x48C00000`, 61 `0x48200000` | DRAM belum tentu terinisialisasi pada fase EP0 awal; isi tak terinterpretasi, risiko tak diketahui |
| BSS `0x26A8B0–0x27FFFF` | **0** | — | tidak ada pointer variabel/state sama sekali |

Catatan runtime: nilai di atas adalah isi .data awal. Struct
descriptor/endpoint sesudah tabel sebagian dibangun ulang usb_init
di BSS; kata idx 43–57 berbentuk tabel pointer fungsi dan idx
8/9/16/17 template descriptor, keduanya wajar statis (inferensi),
tapi tidak ada jaminan file = runtime untuk semua 250 kata.

## 3. Subset image — isi dan nilai fingerprint

| Idx | Sumber | Byte pertama (=batas leak) | Isi |
|---|---|---|---|
| 8, 9 | `0x268FE8`, `0x268FCC` | 8 | template endpoint descriptor, identik 8 B |
| 16, 17 | `0x268FBC`, `0x268FC4` | 8 | template endpoint descriptor |
| 43–53 | `0x2481FD–0x248C05` (ganjil, Thumb) | 181 (`0xB5` push) | kode fungsi |
| 54, 57 | `0x2484C1`, `0x248479` | 40 (`0x28`) | kode fungsi |
| 55, 56 | `0x248981`, `0x2480A5` | 233 (`0xE9`) | kode fungsi |
| 60 | `0x200000` | tak diketahui dari file | basis image; pemetaan file di titik ini padding header, isi runtime = awal image termuat, bukan byte file |

Hash acuan (sha256 16 hex pertama, atas byte yang ter-copy menurut
byte pertama; kolom 64 B bila pengiriman terpotong FIFO):

- idx43 `984f4a6321fa3d61` / 64B `2a357dcc8cf052e2`; idx44
  `7ea1926c91131a7b`/`d485a59bf50c3178`; idx45
  `b3139dee80779668`/`bfb63910b4760ecb`; idx46
  `f52190f3025a7db1`/`2dccb9db96dd5b1a`; idx47
  `0efe29ef0779a178`/`30e83d934dc20a12`; idx48
  `5eb23851f83e5c80`/`72276b7b3b6cc461`; idx49
  `e5dc25ba99c77ec1`/`f74678a33e9a3add`; idx50
  `abb6e9d6de434ba6`/`205b8790c445d36b`; idx51
  `fcc4745491fe5145`/`da1d3ba7d033a614`; idx52
  `ffd961ff6fb5b05e`/`44f081958d00257f`; idx53
  `c8d45ff017e5fc7c`/`04f4d174f8833f3a`; idx54 `1cfbb89570897a43`;
  idx55 `c29cf601e949aef1`/`8906eaa10ece776c`; idx56
  `8b95358cb0705920`/`1da3f37f21dcaf74`; idx57 `f97c6dda2036f729`.
- idx8/9 `c5d1928398045d59`; idx16 `865a0440cd135a24`; idx17
  `298a38ca534f8ceb` (masing-masing 8 B).

Nilai diagnostiknya nyata tapi sempit: kecocokan potongan kode
`0x248xxx` membuktikan layout tabel + isi kode itu sama dengan
acuan; perbedaan membuktikan build/layout beda (atau kata runtime
beda). Ia tidak membuktikan keseluruhan image sama — K2 di
`0x2684E8`, tabel policy, dan blob lain berada di luar semua
rentang yang terjangkau, dan rotasi kunci tidak harus mengubah
kode `0x248xxx` sama sekali.

## 4. K2 / seccfg / flag — kombinasi oracle

- **K2 langsung: tidak.** K2 `0x2684E8` (brutal21-da-generasi)
  tidak berada dalam `[v, v+255]` untuk kata idx mana pun; sumber
  image terdekat adalah template descriptor `0x268FBC` ke atas
  (copy hanya maju) dan kode `0x248xxx` yang jauh. GOT-K2
  `0x269B8C` juga di luar jangkauan idx ≤255 (kata terakhir
  `0x26936C`).
- **Seccfg: tidak.** Pointer struct `0x2769D0` dan lock `0x2745A4`
  adalah BSS; nol kata idx menunjuk BSS, dan tak ada kata dalam
  255 B sebelum keduanya. Arena struct-nya sendiri pun tak bisa
  dialamati karena pointer-nya tak terbaca.
- **Flag DA `0x272158`: tidak**, alasan sama. State sesi dispatcher
  tidak punya cermin di permukaan descriptor.
- **Kombinasi dengan oracle D7:** leak hanya mengubah prior.
  Kode cocok acuan ⇒ build sekeluarga acuan lebih mungkin, bit K2
  tetap belum terjawab (kunci bisa berotasi tanpa mengubah potongan
  kode yang terbaca). Kode beda ⇒ vonis K2-acuan gugur sebagai
  asumsi, tapi K2 unit tetap tak diketahui. Tidak ada kombinasi
  yang mengubah leak ini menjadi vonis K2/seccfg/flag; oracle D7
  tetap satu-satunya penentu bit K2, dengan terminalitasnya sendiri
  (brutal21 §3).

## 5. Risiko hang — jujur per kelas

- Idx image (selain 60): baca SRAM statis, tanpa MMIO, tanpa fault
  **bila layout unit sama dengan acuan**. Syarat itu persis yang
  ingin dibuktikan, jadi risikonya sirkular: pada build berlayout
  beda, idx yang sama bisa berisi kata MMIO/null dan perilakunya
  kembali tak diketahui. Risiko kecil untuk keluarga build yang
  sama, bukan nol, dan tidak bisa dinyatakan "tanpa risiko".
- Idx 60: alamat basis image, baca SRAM wajar aman dari fault,
  tetapi byte pertama/isi runtime tidak bisa diramal dari file.
- 230 idx lain: deref MMIO/ter-packing/kecil/null/DRAM-awal.
  Perilaku fault CPU, efek samping baca register, dan apakah
  exception berujung hang/reset/WDT — semuanya tidak diketahui
  offline. Kelas ini DoS tak terprediksi, bukan diagnostik.
- Tidak ada konsumen auth/storage dari hasil baca; leak tidak
  mengubah state selain buffer EP0 dan state USB. Nilai serang
  tetap info-leak/DoS pra-auth seperti vonis brutal21.

## 6. EP0 handler — sisa tuntas (verifikasi ulang sesi ini)

- Dispatch standard: hanya `bmRequestType & 0x60 == 0`; bit arah
  `0x80` memilih jalur GET vs SET; bit recipient diabaikan di jalur
  GET. `bRequest > 10` unsupported/stall.
- GET_DESCRIPTOR: tipe−1 ≤5; 1=device (indeks diabaikan, len
  `0x12`), 2=config (indeks 0 dan 1 sama-sama config0, indeks ≥2
  ditolak signed), 3=string (indeks tak dicek — temuan brutal21),
  4/5 unsupported, 6=qualifier (indeks diabaikan, len 9), tipe 0
  dan >6 unsupported. `wIndex`/language ID tidak pernah dibaca di
  jalur ini.
- GET_DESCRIPTOR arah OUT jatuh ke handler SET (cmp 5/9/1), selain
  itu unsupported. GET_STATUS/GET_CONFIGURATION/GET_INTERFACE,
  SET_ADDRESS, SET_CONFIGURATION (nilai 0 tetap configured),
  CLEAR_FEATURE log-saja: sama seperti brutal21 §4.2, terverifikasi.
- Class CDC `0x20–0x23`, direction/recipient/wLength diabaikan,
  data-OUT append tanpa clamp cap (jalur ledger lama); vendor
  `0x40` log+stall; reserved `0x60` stall. Tidak ada request
  tersembunyi di luar daftar ini.
- Flush/TX: koreksi §Vonis-4. Cap EP0 `0x400` terverifikasi;
  batas leak murni byte pertama sumber (≤255) dan wLength.

## 7. Terbukti vs inferensi vs tidak tahu

- **Terbukti (binary sesi ini):** klasifikasi 250 kata + hitungan
  per kelas; nol pointer BSS; K2/seccfg/flag/lock/GOT-K2 di luar
  jangkauan 255 B semua kata; batas leak = byte pertama sumber;
  cap EP0 `0x400`; flush mempertahankan state 2 bila TX >63;
  wIndex tak dibaca; string/device descriptor statis.
- **Inferensi:** idx 43–57 tabel pointer fungsi statis; `0x11C1xxxx`
  tabel register; idx 60 membaca awal image termuat; kecocokan kode
  = build sekeluarga (bukan image identik).
- **Tidak tahu:** perilaku fault/efek baca 230 idx non-image di
  perangkat; pengiriman >64 B melewati FIFO HW; isi runtime kata
  .data yang ditulis ulang; layout build unit brick.

## 8. Dampak ke ledger

- Tambah: leak GET_DESCRIPTOR = **fingerprint layout/kode
  bersyarat** (hash acuan §3), **bukan** oracle K2/seccfg/flag dan
  bukan pembaca state unit. Bit K2 tetap hanya dijawab oracle D7;
  leak hanya menggeser prior build.
- Koreksi: descriptor >64 B belum terbukti terpotong (flush
  state-2 bertahan); cap EP0 `0x400` eksplisit.
- Vonis unbrick/SLA/TXWIN tidak berubah. Mitigasi vendor tetap:
  cek `indeks < 6` sebelum deref tabel string.
