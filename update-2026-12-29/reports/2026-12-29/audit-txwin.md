# Audit TXWIN di preloader P661N — 29 Des 2026

Offline/read-only, tanpa PoC, tanpa uji perangkat. Bahan:
`preloader_b_143_8ysh.img` build `20250106-150845`, VA = file + 0x1FFF10,
disassembly Capstone Thumb-2 sendiri. Sumber primer lead:
https://github.com/kasnria001/mtk_preloader_txwin_exploit (README dibaca
langsung 29 Des 2026; zip di repo tidak diunduh/dijalankan).

## Vonis

**Mekanisme inti TXWIN ADA di binary P661N kita — rentan secara kode,
keyakinan tinggi untuk cacatnya, sedang untuk eksploitasi penuhnya.**
Jalur RX bulk preloader menyalin paket host ke buffer URB 0x400 byte
**tanpa cek kapasitas**, dan offset buffer terakumulasi antar-paket
sampai konsumen membacanya. Ini persis kelas CWE-787 yang dideskripsikan
TXWIN dan kandidat mekanisme CVE-2026-68669. Yang belum terbukti
offline: layout persis sesudah buffer RX (klaim "pointer TX di bawah
RX" untuk V5) dan rantai sesudah overflow. Koreksi atas
`audit-usb-endpoint-preloader.md`: clamp yang ditemukan laporan itu
ada di jalur **TX** (0x2443d0), bukan RX — jalur RX tidak ter-clamp.

## 1. Klaim TXWIN persis (README repo, dibaca 29 Des 2026)

- Preloader lama: panjang paket USB dari hardware tanpa cek → paket
  >0x400 overflow buffer USB 0x400. MTK "menambal" dengan
  `service_interrupts()` sebagai virtual interrupt: operasi USB menulis
  ke cycle buffer lalu fungsi itu memindah data hardware↔buffer,
  **tanpa cek kapasitas buffer tujuan**; fungsi clear terpisah
  menolkan panjang + mengembalikan pointer ke awal.
- Sebelum handshake (USB Download/Meta), preloader mengirim "READY"
  berulang dan memanggil service_interrupts 3x; tiga paket 512B pada
  timing/urutan khusus memicu overflow **pre-handshake** — SLA/auth
  OEM tidak bisa mencegah.
- V5: pointer TX buffer tepat di bawah RX buffer → timpa pointer →
  redirect TX → selesaikan handshake → echo mechanism tulis memori →
  timpa Secure Boot State → DA arbitrer tanpa verifikasi.
  V6: struct EP di bawah RX, forge struct redirect RX langsung.
- Syarat: USB High Speed (paket 0x200). Paket 64B butuh hardware
  khusus mencegah SET_CONFIGURATION (sebelum itu clear tidak jalan).
- Penulis klaim menemukan Jul–Agu (tahun tak ditulis), bocor, dijual
  untuk bypass DAA mt6899, lalu deskripsi dibuka 26 Nov 2026.
  Tidak ada kode/PoC MT6833 di repo; zip = program bocoran mt6899.

## 2. Padanan di preloader P661N

### Buffer URB 0x400 — cocok persis

Alokasi 0x24500c: struct 0x41c byte di-memset (0x245036–0x24503a),
data di +0x1c (`add.w r3,r4,#0x1c; str r3,[r4,#0x10]` 0x24503e–48),
**kapasitas 0x400 di +0x14** (0x24504a–4e). Field: +0x10 pointer data,
+0x14 kapasitas, +0x18 offset/length terisi. Tiga struct global
dipilih menurut bit arah endpoint (literal GOT 0x269bea/0x269bee/
0x269bf2) — EP0/RX/TX.

### RX bulk 0x244288 — TANPA clamp (inti cacat)

Dipanggil handler IRQ 0x2445c8 jalur bulk OUT (0x244b72) dan EP0
(0x244a9e). Untuk endpoint ≠0:

- count r4 = register hardware RX count `[base+0xa]` (0x2442a8),
  murni dari hardware/host, maks paket HS 512 (descriptor HS bulk
  512, file 0x690ac–0x690c7; fungsi kecepatan 0x245388).
- tujuan r6 = `[urb+0x10] + [urb+0x18]` (0x2442ac–ba): pointer data
  + offset terakumulasi.
- r6 ditulis ke register DMA tujuan `0x11200208` (0x2442be), count
  ke `0x1120020c`, trigger `0x11200204` (0x2442c2–d4), tunggu selesai
  (0x2442d8–dc). Hardware menyalin count byte ke tujuan itu.
- `[urb+0x18] += count` (0x2442e0–e4). **Tidak ada perbandingan
  terhadap kapasitas [urb+0x14]=0x400 di seluruh fungsi.**
- Jalur EP0 (0x2442ee–): copy manual FIFO→`[urb+0x10]+[urb+0x18]`
  (0x2442f6–328), count dari register, juga tanpa clamp kapasitas,
  offset sama-sama terakumulasi (0x2442de–e4 bersama).

Offset hanya kembali nol bila konsumen membaca: tty service 0x245494
mengonsumsi ring dan menolkan `[urb+0x18]` sesudah baca
(0x245514–18), atau handler bulk IN menolkan saat TX selesai
(0x244b1e–2e, itu struct TX). Selama host mengirim paket OUT
beruntun tanpa konsumen jalan di antaranya, offset melewati 0x400
dan DMA menulis melewati akhir buffer struct 0x41c.

### TX 0x2443d0 — ter-clamp (beda dengan RX)

`r2=[urb+0x18]-[ep+0x14]; if count>=r2 count=r2` unsigned
(0x2443f4–404), negatif → log tanpa salin. Jalur ini yang diaudit
laporan endpoint sebelumnya; clamp-nya nyata tapi hanya TX.

### Jendela pre-handshake — ada

`bldr_handshake` 0x227ee4: init USB 0x245060 (0x227f40), loop
enumerasi memanggil polling `service_interrupts` padanan kita
0x24542c (0x227f6e) yang meneruskan IRQ ke handler 0x2445c8
(0x245486), window handshake 2500 ms, string "READY" ada di binary
(file 0x53d19, VA 0x253c29). Konsumen tty 0x245494 hanya jalan dari
jalur baca usbdl 0x245588 (0x2455ae) — sebelum handshake selesai,
paket OUT yang masuk terakumulasi di buffer RX tanpa dikonsumsi.
Itu persis kondisi TXWIN: overflow sebelum auth apa pun.

### Yang belum terbukti offline

- **Layout sesudah buffer RX.** Tiga struct URB global; alamat RAM
  persisnya lewat GOT/ROPI tidak ter-resolve tuntas di audit ini,
  jadi klaim V5 "pointer TX tepat di bawah RX" belum terkonfirmasi
  untuk build ini. Overflow-nya sendiri tidak butuh klaim itu:
  menulis melewati struct 0x41c pasti menimpa data global tetangga,
  apa pun itu.
- **Secure Boot State / echo / DA arbitrer**: rantai sesudah overflow
  klaim penulis, tidak diaudit/dibangun di sini (batas tugas: audit,
  bukan PoC).
- Perilaku controller: count register hardware dipercaya apa adanya;
  apakah DMA berhenti di batas tertentu tidak terdokumentasi lokal.

## 3. Vonis + dampak realistis

- **Rentan: ya, secara kode.** Cacatnya terbukti disassembly:
  RX DMA/manual copy tanpa cek kapasitas 0x400, offset akumulatif,
  jendela pre-handshake tanpa konsumen, HS 512 tersedia.
  Keyakinan tinggi.
- **Sama dengan CVE-2026-68669?** Kandidat terkuat sejauh ini:
  CWE-787 OOB write preloader, MT6833 terdaftar, deskripsi TXWIN
  26 Nov mendahului bulletin 7 Des, patch ALPS11059162. Belum
  terbukti sama dari sumber resmi. Keyakinan sedang.
- **Dampak realistis:** minimal crash/hang sesi preloader (tulis
  global tetangga). Kontrol aliran/DA arbitrer adalah klaim penulis
  untuk V5 umumnya, masuk akal dari mekanismenya (tulis memori
  pre-auth di EL3 preloader, tanpa canary/PAC di preloader lama
  menurut penulis), tapi **belum terbukti di P661N** — butuh layout
  RAM persis + uji perangkat, keduanya di luar audit offline ini.
  Parkir BROM bukan hasil langsung mekanisme ini; hasilnya (kalau
  rantai penulis berlaku) melewati DAA/SLA dari dalam preloader,
  yang justru mengobati kasus unit brick tanpa BROM.
- **Bukti penentu berikutnya:** (1) resolve alamat RAM tiga struct
  URB + tetangga sesudah RX dari GOT/init; (2) uji perangkat
  terkendali di unit sehat/donor (bukan unit brick, bukan HP
  satu-satunya user tanpa jalan pulang) — keputusan user, di luar
  tugas ini.

## Kesimpulan

TXWIN bukan lead kosong: cacat intinya ada persis di preloader
P661N build kita, pre-handshake, sebelum SLA/DAA. Ini permukaan
gratis pertama yang terbukti rentan secara kode sejak ledger
ditutup. Vonis full-free berubah dari "tidak ada permukaan" menjadi
"ada cacat pre-auth terbukti, eksploitasi penuh belum terbukti".
Prioritas lapangan tidak berubah: capture Phoenix unit brick tetap nomor
satu dan tidak boleh dikorbankan untuk uji ini.
