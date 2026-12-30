# Brutal91 sudut A — TXWIN/EP0: akumulasi DMA hardware, timing, reachability pra-handshake (offline)

Offline murni, read-only. Tanpa PoC/payload/urutan eksekusi, HP tidak
disentuh. Binary `preloader_b_143_8ysh.img` sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(diverifikasi ulang run ini), VA = file + `0x1FFF10`, Thumb-2,
disassembly Capstone sendiri run ini. Dibaca: `audit-txwin`,
`brutal7-txwin` (file lokal hanya Tahap 1/peta; klaim primitif
diverifikasi ulang dari handler sendiri di bawah), `brutal17`,
`brutal20`, `brutal21`, `brutal22`, `brutal23`, `brutal89`, plus
`brutal25/35/36` untuk konteks QMU (bukan bahan utama).

**Vonis: mentok, dan satu koreksi material atas ledger. Jendela
pra-handshake BUKAN 2500 ms: enumerasi pra-`SET_CONFIGURATION`
berjalan sampai 8000 ms (poll EP0 saja, bulk ep1 tidak ter-scan),
2500 ms adalah jendela sync `0xa0` SESUDAH configured, di mana
konsumen menolkan offset RX sesudah tiap paket. DMA-nya bukan QMU
melainkan HSDMA Mentor per-paket; tidak ada batas hardware 0x400
yang perlu ditembus — yang tertutup adalah akumulasi antar-paket
di level kode (brutal23 terkonfirmasi utuh run ini), dan lapis
hardware yang bisa membaliknya menyempit ke tiga perilaku tak
terdokumentasi lokal: count RX melebihi maxpacket, FIFO
menyerahkan >1 paket dalam satu pembacaan, atau handler jalan di
luar poll. EP0 pra-config terjangkau penuh selama 8 detik tetapi
terbatas 64 B per transaksi dengan offset direset tiap SETUP.
Tidak ada temuan pengubah keputusan; ΔU = 0.**

## 1. Koreksi timing: 8000 ms enumerasi + 2500 ms sync

`bldr_handshake 0x227EE4`, dibaca ulang penuh run ini:

- `0x235A30` adalah stub `movs r0,#0; bx lr`. Cabang
  `0x227EF6 cmp r0,#1` ke jalur timeout-tak-hingga
  (`sb=0, r5=0`, `0x227EFA–0x227F06`) **mati di build ini**.
  Jalur hidup selalu `0x227F08`: `sb=0x1F40=8000`
  (`0x227F20`), `r5=0x9C4=2500` (`0x227F24`).
- `0x2359A8` (deteksi kabel/VBUS; menginisialisasi PHY
  `0x244E14/0x244E74` bila terdeteksi) harus return nonzero,
  selain itu handshake keluar sebelum USB (`0x227F10–0x227F1C`).
- Urutan: `usb_init 0x245060` (`0x227F40`) → delay 1000 µs
  (`0x227F44`, satuan delay `0x23E24C` adalah µs: konversi
  `0x23E11C` ×13 tick/µs) → disconnect `0x244DB8` (clear
  soft-connect POWER `0x11200001` bit6) → timer mulai
  `0x227F52` → disconnect lagi `0x227F58` → connect
  `0x244DA8` (POWER |= `0x61`) `0x227F5C`. Jadi enumerasi host
  baru mungkin sesudah connect; tidak ada jendela EP0 sebelum
  `usb_init` selesai, dan `sec_init` sudah jalan jauh sebelumnya
  di `main` (`0x22AF74`, sebelum handshake `0x22B216`).
- Loop enumerasi `0x227F6A–0x227FDC`: kick WDT `0x2358CC`
  (= `0x245970`, tulis `0x1971` ke register restart WDT), poll
  `0x24542C`, cek configured `0x245378`. **Tidak ada konsumen
  RX di loop ini.** Keluar bila configured, atau elapsed
  (`0x23E1A8`, satuan ms) > 8000 (`0x227F86–0x227F88`), atau
  cabang skip power-key tiap ±1000 ms (`0x227F90–0x227FDC`,
  string `Enumeration(Skip): powerkey pressed`).
- Sesudah configured: READY ditulis bila flag line-coding set
  (`0x228060–0x228068`, satu-satunya caller tulis `0x245650`),
  timer direset `0x22805E`, loop sync `0x228092–0x2280E6`:
  kick WDT, poll-count `0x2456A8` (poll + konsumen + reset
  offset), deadline elapsed > 2500 (`0x22806E–0x228076`),
  byte `0xa0` membuka dispatcher `0x208930` (`0x2280C6`),
  byte lain = garbage diabaikan + delay 20000 µs (`0x2280DE`).

Koreksi atas `audit-txwin`/memory ("jendela pre-handshake
2500 ms, paket OUT terakumulasi"): angka 2500 ms benar tetapi
fasenya salah label. Fase tanpa konsumen adalah 8000 ms
enumerasi; fase 2500 ms justru fase berkonsumen. Ini tidak
membuka akumulasi (lihat §3), tetapi mengubah peta timing yang
dipakai menilai reachability: EP0 punya 8 detik, bukan 2,5.

## 2. DMA: HSDMA Mentor per-paket, bukan QMU, tanpa batas 0x400

RX bulk `0x244288` dibaca ulang instruksi-per-instruksi:

- Count `r4 = ldrh [0x1120000E+0xA]` sesudah INDEX ditulis ep
  (`0x2442A4–0x2442A8`): RXCOUNT terindeks `0x11200018` untuk
  ep terpilih, 16-bit, dari hardware.
- Tujuan `r6 = [URB+0x10] + [URB+0x18]` (`0x2442AC–0x2442BA`),
  ditulis ke DMA_ADDR `0x11200208` (`0x2442BE`), count ke
  `0x1120020C` (`0x2442CC`), kontrol `strh (ep<<4)|0x601` ke
  DMA_CNTL `0x11200204` (`0x2442C6–0x2442D4`), poll bit0
  DMAEN sampai clear (`0x2442D8–0x2442DC`), lalu
  `[URB+0x18] += count` (`0x2442E0–0x2442E4`). Cap
  `[URB+0x14]=0x400` tidak pernah dibaca di fungsi ini.
- Decode kontrol terhadap peta DMA_CNTL datasheet MT7623N
  (brutal35 §2): BURST_MODE bit10:9 = 3, ENDPNT bit7:4 = ep,
  DMAMODE bit2 = 0, DMADIR bit1 = 0 (RX), INTEN bit3 = 0,
  DMAEN bit0 = 1. **Ini HSDMA Mentor klasik, bukan QMU**:
  nol akses register QMU `0x11200800..0x11200Cxx` di seluruh
  jalur USB preloader (sapu literal run ini; QMU hanya hidup
  di DA1, brutal36). Seluruh diskusi discard/stop QMU
  brutal25/35 tidak berlaku untuk lapis ini.
- Konsekuensi "DMA >0x400": tidak ada konsep 0x400 di
  hardware. DMA menulis `count` byte (≤ maxpacket, §4) ke
  alamat SRAM yang diberikan kode. Bila offset sudah melewati
  cap, tujuan adalah SRAM BSS biasa dan tidak ada alasan
  hardware berhenti di batas buffer — batas itu hanya ada di
  field software yang tidak dicek. Gerbangnya bukan "DMA mau
  melewati 0x400 atau tidak" melainkan "offset bisa sampai
  >0x400 atau tidak" (§3). Keyakinan tinggi, bersyarat
  tujuan tetap SRAM terpetakan.
- BUSERR bit8 DMA_CNTL tidak pernah dicek: poll hanya bit0.
  Menurut PSPG Mentor (brutal35 §2) bus error menghentikan
  transfer dan DMAEN clear — kode tetap menambah offset
  sebesar count penuh dan lanjut. Untuk tujuan SRAM ini tidak
  relevan; relevan hanya bila tujuan sudah ter-redirect ke
  alamat tak terpetakan (tahap sesudah primitif, di luar
  sudut ini). Poll DMAEN juga tanpa timeout dan tanpa kick
  WDT: DMA macet = hang sampai WDT me-reset (timeout WDT
  tidak terukur offline).
- DMAMODE=0: satu paket per pemrograman DMA; kode memprogram
  ulang alamat+count tiap paket. Tidak ada descriptor ring,
  tidak ada akumulasi di hardware antar-paket — akumulasi
  hanya bisa hidup di field offset software `[URB+0x18]`.

## 3. Akumulasi antar-paket: tertutup kode di semua fase (brutal23 terkonfirmasi)

Sapu BL run ini atas `0x201100..0x269000`: caller poll
`0x24542C` hanya enumerasi `0x227F6E`, tty `0x245498`,
tulis `0x24568C`, poll-count `0x2456BC`; caller handler
`0x2445C8` hanya poll `0x245486`; caller RX `0x244288` hanya
tiga situs handler. Nol literal alamat handler/poll di file
(brutal23) — tidak ada jalur IRQ; semua poll CPU.

| Fase | Poll tanpa konsumen? | Bulk ep1 terjangkau? | Offset RX sesudah paket |
|---|---|---|---|
| Enumerasi ≤8000 ms | Ya (`0x227F6E`) | **Tidak**: `find_ep 0x244344` scan hanya `[dev+0x20]` entry = 1 sejak `usb_init` (`0x24515E`), entry0 addr 0 ≠ ep1 | — |
| Sync ≤2500 ms | Tidak | Ya (count=4 sejak SET_CONFIGURATION `0x245406`) | Dinolkan poll-count `0x2456DE` sesudah ring_put |
| Dispatcher/transport | Tidak | Ya | Dinolkan tty `0x245518` sesudah ring_put |
| Tulis READY `0x245650` | Poll di loop chunk `0x24568C`, konsumen di akhir `0x245692` | Ya | Satu chunk (READY 5 B, ring TX kosong) = maks 1 poll sebelum konsumen; caller lain tidak ada di preloader |

Detail yang mengunci:

- Handler satu paket per ep per panggilan: OUT loop
  `0x244B3C–0x244B82` ep1 lalu ep2 (ep2 tanpa entry),
  syarat RXCSR `0x11200016` bit6 (SentStall) clear dan bit0
  (RxPktRdy) set (`0x244B66–0x244B6C`), sesudah DMA RxPktRdy
  di-clear dengan menulis snapshot CSR & ~1 (`0x244B6E–0x244B78`).
- Syarat skip konsumen tidak membuka akumulasi: ring RX count
  ≥0x200 atau configured=0 di poll-count melewati poll
  sekaligus konsumen (`0x2456B0–0x2456BA`) — paket berikutnya
  tidak dibaca handler, tertahan FIFO/NAK hardware.
- Reset bus antar-paket (`0x2444D0`, IntrUSB bit2 di handler
  `0x2445DA–0x2445E8`): clear stall semua ep (`0x244380`),
  speed-change, tulis ulang maxpacket terindeks — tetapi
  **tidak** menolkan offset RX/EP0/TX, configured, atau
  `[dev+0x20]`, dan tidak menjalankan handler ekstra.
  Re-enumerasi sesudah configured tetap masuk fase
  berkonsumen karena configured tidak pernah di-clear.
  SET_CONFIGURATION nilai berapa pun (termasuk 0) selalu
  set configured=1 + count=4 (`0x2448E0–0x2448F0` →
  `0x2453EC`); tidak ada jalur deconfigure.
- Bootstrap perantara brutal23 §4 tetap berlaku persis:
  global pertama yang bisa mengubah perilaku konsumen
  (configured +0x8BC, ep-array +0x84C) mensyaratkan offset
  sudah >0x84C, padahal konsumen menolkan sesudah paket
  pertama ≤512 B di semua fase bulk terjangkau, dan fase
  tanpa konsumen tidak bisa menemukan ep1.

Sisa pengecualian hardware (tidak bisa diputuskan offline,
menyempit dari daftar brutal23 §5): (a) RXCOUNT melebihi
maxpacket terprogram; (b) FIFO double-buffer (§4)
menyerahkan dua paket dalam satu DMA/pembacaan count;
(c) handler berjalan di luar poll (interrupt controller di
luar binary tidak diaudit). Di luar tiga itu, akumulasi
tertutup. Keyakinan sedang-tinggi.

## 4. Packet size HS/FS, FIFO, NAK/flow

- Tabel endpoint FS `0x268FD8` (default `usb_init`,
  `0x245264`): ep1 OUT bulk 64, ep81 IN bulk 64, ep83 IN
  interrupt 64 interval 0x10. Tabel HS `0x268FBC`: ep1/ep81
  bulk 512, ep83 tetap 64. Device descriptor `0x268F98`:
  bcdUSB 0x0200, EP0 maxpacket 64, VID 0x0E8D PID 0x2000.
- Speed-change `0x245388` hanya dipanggil reset handler
  bila POWER bit4 (HS) set (`0x2450A–0x2451A`); ia menulis
  ulang field ep-array dari tabel HS dan pointer descriptor
  config/iface, **tanpa** memprogram FIFO. FIFO size/address
  baru diprogram di SET_CONFIGURATION via `0x244C48` per
  entry: RXCSR |= 0x90 (ClrDataTog+FlushFIFO) untuk OUT,
  TXCSR |= 0x48 untuk IN, RXFIFOSZ `0x11200062` /
  TXFIFOSZ `0x11200063` = kode ukuran | 0x10, alamat FIFO
  dari allocator `0x268F64` yang maju maxpacket×2 per entry.
  Kode ukuran: 512→6, 64→3; bit4 = double-packet buffering.
  Jadi sesudah configured, FIFO ep1 adalah 2×512 B (HS) /
  2×64 B (FS): hardware bisa menerima dua paket
  back-to-back, paket kedua tertahan di FIFO selama DMA
  paket pertama, sesudah itu NAK sampai RxPktRdy di-clear
  handler. Double-buffer menahan paket di FIFO, bukan di
  RAM — tidak mengubah aritmetika offset.
- Sebelum SET_CONFIGURATION, FIFO ep1 belum diprogram kode
  ini sama sekali (panggilan `0x244C48` di `usb_init`
  `0x24525E` dengan r1=0 langsung return `0x244C4E`).
  Apakah OUT token ke ep1 pra-config di-ACK/NAK/STALL oleh
  hardware dengan FIFO reset-default tidak terdokumentasi
  lokal — tetapi tidak menentukan, karena handler tidak
  akan pernah membaca FIFO itu (find_ep gate §3) dan
  RxPktRdy yang tak pernah di-clear berarti NAK permanen
  sesudah FIFO (bila ada) penuh. Data pra-config tidak
  mencapai RAM lewat jalur ini di level kode.
- Aritmetika cap: HS paket ke-3 menyentuh +0x400, FS paket
  ke-17 — keduanya mensyaratkan offset tidak dinolkan
  antar-paket, yang §3 tunjukkan tidak terjadi. Satu paket
  tunggal tidak pernah melompati cap 0x400 di HS (512) apalagi
  FS (64), selama RXCOUNT menghormati maxpacket.
- SET_CONFIGURATION berulang memprogram ulang FIFO dan
  memajukan allocator FIFO tanpa reset; itu wilayah FIFO
  hardware, bukan tulis RAM, dan tidak mereset offset RX.
  Dicatat sebagai fakta, bukan permukaan baru.

## 5. EP0 pra-handshake: terjangkau 8 detik, terbatas 64 B/transaksi

- SETUP: state EP0 `[0x2694F0]==0` + CSR0 `0x11200012` bit0
  → offset EP0 dinolkan `0x24468A`, copy FIFO manual
  `0x2442EE–0x244332` sebanyak RXCOUNT `0x11200018` ke
  `[EP0+0x10]+0`, memcpy 8 B ke field setup `EP0+8`
  (`0x244690–0x244698`). Copy manual tanpa clamp cap, tetapi
  count dibatasi maxpacket EP0 64 oleh hardware (syarat
  yang sama kelasnya dengan §3a). Offset direset tiap
  SETUP, jadi SETUP berulang tidak terakumulasi.
- Data-OUT class: state=1 hanya dari SET_LINE_CODING
  (`0x244984`); `0x244A82–0x244AB2`: count ≤0x40 → state=0,
  CSR0 |= 0x48; count >0x40 → state tetap 1. Bertahan di
  state=1 mensyaratkan satu paket >64 B di EP0, yang
  maxpacket-nya 64. Satu transaksi data-OUT maks 64 B ke
  `[EP0+0x10]+[EP0+0x18]`, offset awal 0 dari SETUP.
- Primitif tahap-2 brutal7/21 (SETUP menulis ke pointer EP0
  yang sudah tertimpa) terkonfirmasi bentuknya dari kode di
  atas, tetapi prasyaratnya — pointer EP0 korup lebih dulu —
  adalah bootstrap yang sama dengan §3. EP0 sendiri tidak
  menyediakan jalan mencapai korupsi pertama.
- GET_DESCRIPTOR string OOB-read brutal22 tidak berubah:
  fingerprint bersyarat, bukan oracle state.

## 6. Watchdog/timer

- WDT di-kick tiap iterasi loop enumerasi (`0x227F6A`) dan
  sync (`0x228092`), dan tiap iterasi recv-timeout
  dispatcher (`0x227E96`). Tidak ada batas WDT di dalam
  kedua jendela selama loop berputar.
- Loop tanpa kick: poll DMAEN `0x2442D8`, copy EP0 manual,
  handler secara umum (termasuk print log UART pada request
  tak dikenal `0x244926` dst). Hang di titik-titik itu
  berakhir reset WDT atau tidak adalah perilaku hardware;
  timeout WDT tidak terukur dari binary ini.
- Timer elapsed ms dari tick GPT (`0x23E130` konversi,
  `0x23E1A8` selisih). Deadline dicek hanya di kepala loop;
  satu panggilan handler/poll yang lama menggeser deadline
  efektif, tetapi tidak membuka poll ekstra tanpa konsumen.

## 7. Fakta vs inferensi

Terbukti dari binary run ini: stub `0x235A30`; 8000/2500 dan
fasenya; urutan usb_init→disconnect→timer→connect; HSDMA
per-paket + decode kontrol + BUSERR tak dicek + poll tanpa
timeout; caller poll/handler/RX tuntas sapu BL; find_ep gate
dan count 1→4; konsumen+reset offset di poll-count/tty;
reset tidak menolkan offset/configured; tabel FS/HS dan
maxpacket; FIFO diprogram hanya di SET_CONFIGURATION dengan
double-buffer; EP0 reset offset per SETUP dan batas state
data-OUT; kick WDT per iterasi kedua loop.

Inferensi berlabel: label bit CSR/FIFO MUSB (peta Mentor
standar + datasheet MT7623N brutal35, bukan dokumen MT6833);
NAK sesudah FIFO penuh (perilaku MUSB standar); DMA tujuan
SRAM tidak berhenti di 0x400 (tidak ada register batas di
jalur pemrograman); satuan ms/µs timer-delay (konversi
13 tick/µs terbaca, frekuensi tick diasumsikan 13 MHz).

Tidak tahu (hardware/donor saja): RXCOUNT vs maxpacket di
silikon ini; perilaku FIFO ep1 pra-config; double-buffer
menyerahkan paket gabungan atau tidak; interrupt USB di
luar poll; timeout WDT; perilaku bus error HSDMA MT6833
persis.

## 8. Keyakinan per gerbang + dampak ledger

| Gerbang | Vonis | Keyakinan |
|---|---|---|
| DMA menulis melewati cap bila offset sudah >0x400 (tujuan SRAM) | Ya, tak ada batas HW | Tinggi |
| Akumulasi offset antar-paket bulk | Tertutup kode semua fase; sisa 3 pengecualian HW §3 | Sedang-tinggi |
| Bulk ep1 pra-SET_CONFIGURATION mencapai RAM | Tidak di level kode (find_ep gate) | Tinggi |
| EP0 pra-config terakumulasi | Tidak; reset per SETUP, ≤64 B/transaksi | Tinggi (bersyarat maxpacket EP0 dihormati HW) |
| Timing 8000 enumerasi / 2500 sync | Terbukti; koreksi label ledger | Tinggi |
| Rantai sesudah primitif (seccfg/flag) | Warisan brutal20/21, tidak diubah run ini | — |

Dampak: koreksi timing dicatat (8000 ms enumerasi tanpa
konsumen tetapi tanpa bulk; 2500 ms sync berkonsumen) dan
gerbang "DMA >0x400" dinyatakan bukan gerbang hardware
melainkan gerbang akumulasi software yang tertutup kode.
Tidak ada massa yang bergerak: **U kontinuitas tetap
0,6176% (0.6176377227799%), plafon sensitivitas tetap
5,20% (5.2048781706700%), ΔU = 0,00pp**, persis brutal89.
Free unbrick belum tercapai; target ≥60% belum tercapai.
Penentu berikutnya tetap fakta lapangan/donor brutal89 §2–3,
bukan putaran bedah TXWIN berikutnya — sudut DMA/timing/EP
ini mentok di tiga pengecualian hardware §3 yang hanya bisa
diputuskan unit donor, bukan dari meja.
