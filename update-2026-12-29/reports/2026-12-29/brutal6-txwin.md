# Brutal6 Sudut 2: TXWIN rantai endgame P661N — 29 Des 2026

Offline saja, rancangan saja. Jangan eksekusi/uji perangkat, jangan PoC
siap tembak. Pemilik unit brick dianonimkan ("unit brick").
Binary `preloader_b_143_8ysh.img` build 20250106-150845,
sha256 44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9,
VA = file + 0x1FFF10, Thumb. Konteks terkunci di tugas: RX struct
0x2759ec data 0x275a08, EP0 0x275e1c, TX 0x27635c; EP0 ptr +0x424,
TX ptr +0x964 dari data RX; jendela pre-handshake 2500 ms, polling
murni; 3 paket HS = 0x600 terbukti kode.

## Kerangka
1. Identifikasi final global EP0..TX incl 0x2762c8 (penulis/konsumen/efek)
2. Konsumen pointer EP0 & TX (read/write primitive, syarat paket 4/5)
3. Mekanisme primitif -> kontrol aliran / storage langsung / verifikasi
   boot berikutnya; nilai ulang "endgame bukan SLA bypass" (DeepSeek brutal2)
4. Rancangan uji donor bertahap ambang terkecil, 1 variabel/run,
   kriteria berhenti/tinggalkan, risiko donor
5. Vonis + keyakinan + bukti offset/disassembly

## Temuan bertahap
(menyusul — diisi dari disassembly sendiri sesi ini)
