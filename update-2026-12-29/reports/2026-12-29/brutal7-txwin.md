# Brutal7 Putaran A: TXWIN tuntas offline P661N — 29 Des 2026

Offline saja, rancangan saja. JANGAN eksekusi, jangan PoC siap pakai.
Unit brick dianonimkan. Binary `preloader_b_143_8ysh.img` build
20250106-150845, sha256 44a9722d…17d9, VA = file + 0x1FFF10, Thumb-2.
Keadaan terkunci dari ledger (debat-panel, brutal5/6-gabungan,
txwin-layout-ram, audit-txwin, brutal6-txwin kerangka, brutal4-global):
primitif tulis pre-auth hidup; RX struct 0x2759ec data 0x275a08;
EP0 0x275e1c ptr +0x424 dari data RX; TX 0x27635c ptr +0x964;
3 paket HS = 0x600 terbukti kode, paket 4/5 hardware belum uji.

## Kerangka
1. Identifikasi final global EP0..TX (0x276238–0x27635c dll)
2. Konsumen pointer EP0 & TX + syarat timing/paket 4/5
3. Rantai endgame: mekanisme ke kontrol aliran / storage /
   verifikasi boot; nilai ulang "endgame bukan SLA bypass"
4. Rancangan uji donor bertahap ambang terkecil, kriteria berhenti
   eksplisit (rancangan saja)
5. Vonis + keyakinan + pengecualian

## Temuan bertahap
(menyusul dari disassembly sendiri sesi ini)

### Tahap 1 — peta final EP0..TX (disassembly sendiri, usb_init 0x245060)
Koreksi/perluasan brutal4-global: wilayah bukan mulai 0x276238 saja;
celah sesudah RX dan sesudah TX berisi struct descriptor aktif, dan
0x2762c8 teridentifikasi. Urutan RAM + offset dari data RX 0x275a08:

| Offset | Alamat | Isi final | Konsumen / efek tertimpa |
|---|---|---|---|
| +0x400 | 0x275e08 | config-list entry 0xc: [0]=2,[4]=desc,[8]=0x276844; lalu 0x275e14 holder 8B: [0]=1,[4]=0x2767b8 iface1 | GET_DESCRIPTOR config walk 0x24477a–0x24485e via device+0x10; nilai host = pointer/count descriptor walk |
| +0x414 | 0x275e1c | EP0 URB: +0 ep ptr,+4 device ptr,+8 setup copy,+0x10 data ptr,+0x14 cap,+0x18 len | §2 |
| +0x830 | 0x276238 | interface2 0x1c: +0 desc+9,+4/+8 desc,+0xc/+0x10 GOT ptr,+0x14=1,+0x18 desc HS | descriptor walk 0x2447c0–0x24485e; speed-change 0x245388 menulis +0x18 |
| +0x84c | 0x276254 | EP array 4×0x1c: EP0, EP1 OUT, EP81 IN, EP83 IN; field +0 addr,+4 URB OUT,+8 maxpkt OUT,+0xc URB IN,+0x10 maxpkt IN,+0x14 TX terkirim,+0x18 sisa/status | find_ep 0x244344, handler IN/OUT 0x244ac4/0x244b3c, tty 0x245494, SET_CONFIGURATION 0x2453ec→0x244c48 (FIFO/maxpkt hardware) |
| +0x8bc | 0x2762c4 | usb_configured (getter 0x245378, setter 0x2453ec) | handshake 0x227f72, tty 0x24549c/0x2454f8, poll RX 0x2456b6; tertimpa 0 = konsumen RX berhenti, tertimpa nonzero = gerbang terbuka |
| +0x8c0 | 0x2762c8 | **pointer tabel descriptor 0x268f70** (init 0x24512a–0x24513a via GOT 0x269be4) | GET_DESCRIPTOR string 0x24486a–0x244878: r1=[[0x2762c8]+idx*4], len=[r1]; tertimpa = sumber string EP0 pilihan host |
| +0x8c4 | 0x2762cc | ring TX tty 0x18: +0 count,+4 cap 0x400,+8 read_ptr,+0xc write_ptr,+0x10 base 0x271538,+0x14 end 0x271938 (init 0x207670) | ring_get 0x2076d8 / ring_put 0x20770c, tty 0x245494, usbdl write 0x2455e4/0x245650 |
| +0x8dc | 0x2762e4 | string "CDC ACM Communication Interface" len 0x40 | hanya dibaca descriptor; tertimpa = isi string saja |
| +0x91c | 0x276324 | string "CDC ACM Data Interface" len 0x2e, berakhir 0x276352, celah 0xa | sama |
| +0x954 | 0x27635c | TX URB (dibagi EP81+EP83 IN, alloc 0x24500c by direction) | §2 |
| +0x978.. | 0x276378 | data TX 0x400; sesudahnya 0x276778 ring RX, 0x276790 device struct, 0x2767b8 iface1, string 0x2767d4/0x276808/0x27682c, flag 0x276840, config2 0x276844 | paket 6+ wilayah ini; di luar kebutuhan rantai minimal |

Bukti kunci: usb_init literal ROPI ter-resolve (0x245074→ring RX
0x276778, 0x2450ac→ring TX 0x2762cc, 0x2450fc→0x276324,
0x245114→0x2762e4, 0x245132→EP array 0x276254, 0x2451de→0x276238);
GOT scan: satu-satunya xref 0x2762c8 = slot 0x269be4, literal offset
-0xec hanya di 0x2448cc (handler) + 0x245300 (init). Keyakinan tinggi.
