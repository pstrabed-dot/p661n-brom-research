# Brutal4 Sudut 1: GLOBAL TXWIN 0x2762c4–0x276324 — 29 Des 2026

Offline saja. Binary `preloader_b_143_8ysh.img` build 20250106-150845,
base/VA = file + 0x1FFF10. RX struct 0x2759ec data 0x275a08,
EP0 0x275e1c, TX 0x27635c. Overflow: EP0 ptr +0x424, TX ptr +0x964
dari data RX. Wilayah tugas: global 0x2762c4–0x276324, tertimpa
SEBELUM pointer TX.

## Kerangka (diisi bertahap)
1. Metode xref (ROPI/GOT literal scan + disassembly konsumen)
2. Peta tiap alamat di rentang (slot GOT -> global -> xref)
3. Per global: nama/fungsi, penulis, konsumen, efek tertimpa
4. Urutan tertimpa vs pointer TX + ambang paket
5. Vonis + keyakinan + bukti

## Temuan bertahap
(menyusul)

### Tahap 1 — scan GOT (LE32 aligned, seluruh file 0x400000)
Hanya EMPAT alamat di 0x2762c4–0x276324 yang punya entry GOT/literal
absolut di binary (scan aligned + unaligned, unaligned nol):
- GOT 0x269bf8 (file 0x69ce8) -> 0x2762c4
- GOT 0x269be4 (file 0x69cd4) -> 0x2762c8
- GOT 0x268f84 (file 0x69074) -> 0x2762e4
- GOT 0x268f80 (file 0x69070) -> 0x276324
Tetangga: GOT 0x269bf4 -> TX 0x27635c; GOT 0x269bec -> RX 0x2759ec.
Artinya rentang 0x2762c4–0x276324 (0x61 byte) bukan 25 global lepas:
kemungkinan 2-4 struct/array (gap c8->e4 = 0x1c, e4->324 = 0x40),
akses lain via base+offset. Berikutnya: xref ROPI ke 4 slot GOT ini.

### Tahap 2 — peta wilayah EP0..TX (terbukti disassembly usb_init 0x245060)
Koreksi tahap 1: 0x2762e4/0x276324 bukan slot GOT; keduanya pointer
di tabel descriptor .data 0x268f80/0x268f84, diakses via struct
descriptor. Peta penuh sesudah buffer data EP0 (berakhir 0x276238):
- 0x276238 struct interface 0x1c (memset 0x2451fe; +4=0x268f88,
  +8=0x268fd4, +0x18=0x268f90/0x268fcc sesudah speed-change)
- 0x276254 array endpoint 4x0x1c = 0x70, berakhir tepat 0x2762c4.
  Init 3 EP (0x245268 loop), field: +0 nomor EP, +4 URB RX (OUT),
  +8 maxpacket, +0xc URB TX (IN), +0x10 maxpacket.
- 0x2762c4 flag usb_configured: getter 0x245378, diset 1 oleh
  0x2453ec yang dipanggil handler EP0 SET_CONFIGURATION (bRequest 9,
  0x244898 cmp #9 -> 0x2448e0 -> bl 0x2453ec). Handshake 0x227f72
  polling getter ini; tty service 0x24549c/0x2454f8 gerbangnya.
- 0x2762c8: GOT 0x269be4 ada, xref ROPI nol sejauh scan (cek lanjut).
- 0x2762cc ring buffer TX tty, struct 0x18 persis sampai 0x2762e4:
  +0 count, +4 kapasitas 0x400, +8 read_ptr, +0xc write_ptr,
  +0x10 base 0x271538, +0x14 end 0x271938. Init 0x207670 dari
  0x2450b4. ring_put 0x20770c, ring_get 0x2076d8.
  Pasangannya ring RX 0x276778 base 0x271138 (init 0x207608).
- 0x2762e4 buffer string descriptor USB "CDC ACM Communication
  Interface" (src 0x25ed30), header len 0x40 type 3, dibangun
  0x244fec dari 0x245126; berakhir tepat 0x276324.
- 0x276324 buffer string "CDC ACM Data Interface" (src 0x25ed19),
  len 0x2e, dari 0x245110; berakhir 0x276352, celah 0xa ke TX URB.
Urutan tertimpa dari data RX 0x275a08: interface +0x830, EP array
+0x84c, configured +0x8bc, 0x2762c8 +0x8c0, ring TX +0x8c4..+0x8dc,
string comm +0x8dc, string data +0x91c, TX URB +0x954, TX ptr +0x964.
