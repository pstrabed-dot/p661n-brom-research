# Brutal23 sudut A — Korupsi perantara antar-paket TXWIN menuju seccfg `+0xFC8` + caller IRQ `0x244288`

Offline murni, read-only, audit saja. Tanpa payload/PoC/urutan.
HP tidak disentuh. Binary acuan `preloader_b_143_8ysh.img`
sha256 `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(diverifikasi ulang sesi ini), VA = file + `0x1FFF10`, Thumb-2.
Basis: brutal22-agent-team §4 (sudut terlewat), brutal20/21
(rantai seccfg/flag), brutal17 (peta paket 6–8), txwin-layout-ram.
Sesi ini: disassembly manual handler `0x2445C8`, RX `0x244288`,
TX `0x2443D0`, EP0-IN `0x24445C`, find_ep `0x244344`, reset
`0x2444D0`, speed-change `0x245388`, SET_CONFIGURATION `0x2453EC`,
usb_init `0x245060`, poll `0x24542C`, tty `0x245494`, poll-count
`0x2456A8`, handshake `0x227EE4`; graf BL + scan literal vektor.

**Vonis: korupsi perantara BUKAN kendala nilai yang mustahil —
tiap global di jalur `+0x400..+0xFC8` yang dibaca antar-paket
hanya menuntut nilai tetap-sane di fieldnya sendiri, tidak
bertabrakan dengan target seccfg di offset lain. Kendala
sebenarnya lebih awal dan lebih keras: AKUMULASI TIDAK BERTAHAN
ANTAR-PAKET DI KODE ACUAN. Di semua fase bulk OUT terbaca,
konsumen tty/poll-count menyalin isi URB RX ke ring lalu
menolkan offset RX sesudah tiap paket; satu-satunya loop
poll-tanpa-konsumen (enumerasi pra-configured) tidak bisa
menemukan endpoint bulk. Perantara pertama (`+0x400`) baru
tersentuh sesudah offset melewati cap `0x400`, yang sudah
mensyaratkan beberapa paket tanpa reset — jadi tidak ada
perantara yang bisa mematikan konsumen untuk membuka jalan
bagi dirinya sendiri (bootstrap tertutup di level kode).
Rantai seccfg brutal20/21 tetap utuh sebagai rantai kode
bersyarat; yang turun adalah plausibilitas gerbang
akumulasinya: bukan lagi sekadar "DMA HW lanjut atau tidak",
melainkan harus ada mekanisme di luar kode terbaca ini yang
menjalankan handler berulang tanpa konsumen. Peluang relatif
vs brutal22: TURUN. Sisa pengecualian HW di §5.**

## 1. Caller `0x244288` — syarat masuk persis (tiga, tuntas graf BL)

Handler tunggal `0x2445C8`, pemanggil tunggal poll `0x24542C`
(`0x245486`); nol literal alamat handler/ poll di file (scan
sesi ini) — tidak ada jalur IRQ vektor, semua poll CPU.
Poll membaca snapshot register IRQ MUSB `0x11200002/04/0A`,
menulis-balik untuk clear, memanggil handler
`(r0=mask IN/EP0, r1=mask OUT, r2=common)` hanya bila ada bit.
Urutan di dalam satu panggilan handler: reset-common →
EP0 → IN ep1,2 → OUT ep1,2. Jadi konsumen EP0/IN membaca
perantara sebelum paket bulk panggilan itu menulis lebih jauh;
paket bulk berikutnya dibaca handler panggilan berikutnya.

| Caller | Syarat masuk | URB/tujuan | Sesudah |
|---|---|---|---|
| `0x24468C` SETUP | `r0` bit0; state EP0 `[0x2694F0]==0`; CSR0 `0x11200012` bit0 set | desc = `[dev+0x1C]` entry0; URB EP0 `[0x2759D8]`; offset EP0 dinolkan `0x24468A` sebelum copy 8B FIFO `0x11200020` ke `[EP0+0x10]` | setup disalin ke `EP0+8`, parse; state → 0/1/2 |
| `0x244A9E` EP0 data-OUT | `r0` bit0; state `==1`; CSR0 bit0 set (`0x244A9A`) | desc entry0 yang sama; rute EP0 `0x2442EE`: dest `[EP0+0x10]+[EP0+0x18]`, count `[0x11200018]`, copy FIFO manual | count `≤0x40` → state=0, CSR0\|=`0x48`; count `>0x40` → state tetap 1, CSR0\|=`0x40` |
| `0x244B72` bulk OUT | `r1` bit ep (1 atau 2); `find_ep(ep,0)` ketemu; CSR ep `0x11200016` bit6 clear dan bit0 set (`0x244B66–0x244B6C`) | desc entry hasil find; rute bulk: URB `[desc+4]` wajib nonzero (`0x24429E`), DMA dest `[URB+0x10]+[URB+0x18]`, count CSR count, tunggu DMA selesai, offset += count | CSR disimpan dengan bit0 ter-clear; satu paket per ep per panggilan handler |

State EP0 `0x2694F0`, flag reset `0x2691AC`, flag address
`0x2690D0` semua di `.data`, di luar jalur overflow.
State=1 hanya dari class SETUP `bmRequestType&0x60==0x20`,
bRequest `0x20` (`0x244984`); CSR0 bit2/bit4 di awal handler
menolkan state (`0x24460C–0x24462A`). Akumulasi EP0 tertutup
kode: SETUP menolkan offset, data-OUT `≤64` B (maxpacket EP0
64 di tabel FS/HS) mengembalikan state ke 0; bertahan di
state=1 mensyaratkan count `>0x40` yang tidak diberikan
maxpacket EP0.

Endpoint nyata dari tabel descriptor `.data 0x268FD8` (FS) /
tabel HS di `0x245388`: entry1 `0x01` OUT bulk, entry2 `0x81`
IN bulk, entry3 `0x83` IN interrupt; maxpacket bulk 64 FS /
512 HS. Handler hanya melayani IN/OUT ep1,2 — ep2 tidak punya
entry, ep3 tidak dilayani. Satu-satunya sumber akumulasi
bulk adalah entry1 lewat `0x244B72`.

## 2. Akumulasi antar-paket — konsumen yang menolkan offset

Offset akumulator `[RX+0x18]` di `0x275A04` dan pointer
`[RX+0x10]` di `0x2759FC` berada SEBELUM data RX `0x275A08`:
overflow maju tidak bisa mengorupsi akumulatornya sendiri,
cap `[RX+0x14]` tidak pernah dibaca RX. Yang membunuh
akumulasi bukan korupsi, melainkan konsumen sah:

- **Fase enumerasi** (handshake `0x227F6A`): loop poll saja,
  cek configured `[0x2762C4]` tiap putaran — poll-tanpa-
  konsumen memang ada. Tetapi `find_ep` membatasi scan ke
  `[dev+0x20]` entry, yang bernilai 1 sejak usb_init dan baru
  menjadi 4 di SET_CONFIGURATION `0x2453EC` (`0x245406`).
  Pra-configured hanya entry0 (EP0) yang ter-scan; bulk OUT
  ep1 tidak ketemu, FIFO tidak dibaca handler. EP0 sendiri
  tertutup §1. Jadi jendela poll-tanpa-konsumen tidak punya
  sumber akumulasi.
- **Fase sync pasca-configured** (`0x228096` → `0x2456A8`):
  tiap putaran poll sekali, lalu bila configured dan
  `[RX+0x18]!=0`: `ring_put(ring_rx, [RX+0x10], [RX+0x18])`
  (`0x2456D6`) dan `[RX+0x18]=0` (`0x2456DE`). Satu paket
  bulk per putaran, offset dinolkan sesudahnya. Syarat skip
  tidak menolong: ring count `≥0x200` (`0x2456B0`) atau
  configured=0 (`0x2456B6`) melewati poll SEKALIGUS konsumen
  — paket berikutnya tidak dibaca, akumulasi berhenti, bukan
  berlanjut. Cek configured kedua sesudah poll (`0x2456C0`)
  hanya bisa berubah oleh korupsi paket itu sendiri, yang
  mensyaratkan offset sudah melewati `+0x8BC` (bootstrap §4).
- **Fase dispatcher/transport** (tty `0x245494`, recv
  `0x245588`): poll di awal tty, lalu TX-ring, lalu konsumen
  RX yang sama: ring_put + `[RX+0x18]=0` (`0x245510–0x245518`),
  digerbang configured. Recv besar (mis. image D7) tetap
  paket-per-paket dengan reset di antaranya. Selama cmd
  diproses handler tidak jalan sama sekali; paket host
  menunggu di FIFO/NAK, tidak menumpuk di RAM.
- **Write path** (`0x245650`): poll per chunk TX-ring, diakhiri
  tty yang mengonsumsi RX. Dipanggil sekali sebelum loop sync
  bila flag line-coding set; bukan loop poll bebas.
- **Reset bus/speed-change antar-paket** (`0x2444D0/0x245388`,
  bit common `r2` bit2): menulis `[dev+0x14]=0`, clear stall
  semua ep, dan pada HS menulis ulang field ep-array
  `+0/+8/+0x10`, `[dev+0x18]`, `[iface+0x18]`, `[string+0x18]`
  dari tabel sah — sebagian korupsi ep-array tertimpa balik.
  TIDAK menolkan offset RX/EP0/TX, configured, atau seccfg.
  Tetapi reset juga tidak menjalankan handler ekstra: tetap
  satu poll per putaran konsumen, dan re-enumerasi kembali ke
  gerbang configured/find_ep yang sama.

Aritmetika bootstrap: paket bulk maksimum 512 B HS / 64 B FS
(maxpacket tabel; count RX dari register count paket).
Cap URB `0x400`: perantara pertama tersentuh paket ke-3 HS /
ke-17 FS bila offset tidak pernah dinolkan. Konsumen menolkan
sesudah paket ke-1 di semua fase bulk terbaca. Tidak ada
satu paket pun yang melompati cap sendirian di kode ini.

## 3. Global perantara `+0x400..+0xFC8` — pembaca antar-paket

Offset dari data RX `0x275A08`. "Antar-paket" = dibaca handler
panggilan berikutnya atau konsumen di antara dua paket bulk,
bukan konsumen akhir sesudah handshake (brutal20 §3).

| Wilayah | Pembaca antar-paket | Syarat nilai agar handler/konsumen selamat | Efek bila korup |
|---|---|---|---|
| Config holder `0x275E08` (+0x400, 0x14B) | descriptor walk GET_DESCRIPTOR saja | count/pointer holder sane bila SETUP config datang | descriptor salah/crash walk; tidak menyentuh offset RX |
| URB EP0 `0x275E1C` (+0x414): `+0x10` ptr, `+0x14` cap, `+0x18` offset | hanya event EP0: SETUP (offset dinolkan, copy ke ptr, parse dari ptr), data-OUT, EP0-IN `0x24445C` (sumber `[ptr]+[desc+0x14]`, panjang offset−terkirim) | ptr menunjuk buffer terbaca/tertulis; cap `>0xFE` hanya untuk GET_DESCRIPTOR; offset konsisten | SETUP/data-OUT menjadi tulis ter-redirect (tahap-2 brutal21) atau crash; tanpa event EP0 di antara paket bulk, tidak dibaca sama sekali |
| Data EP0 `0x275E38` (+0x430) | sumber/tujuan copy EP0 saja | — | isi descriptor/setup salah |
| Iface `0x276238` (+0x830) | descriptor walk saja | pointer field sane bila walk | crash walk |
| **Ep-array `0x276254` (+0x84C, 4×0x1C)** | **tiap panggilan handler ber-IRQ IN/OUT** (`find_ep 0x244344` scan `[entry]&0xF` + `[entry]&0x80`); tty membaca langsung `[array+0x20]` URB RX, `[array+0x44]` URB TX, `[array+0x50]` | entry0 tidak boleh cocok ep1 OUT/IN lebih dulu (entry0+4/+0xC = 0 → paket dilewati, FIFO macet); entry1 byte ep cocok OUT + `[entry1+4]` nonzero menunjuk URB ber-field ptr/offset sane; entry2 cocok IN + `[entry2+0xC]` sane bila IN dilayani; `[dev+0x20]` (di bawah) >1 | bulk tidak ketemu/URB nol = akumulasi berhenti; URB ter-redirect = DMA ke basis lain dengan offset field di basis itu; reset/speed-change hanya memperbaiki `+0/+8/+0x10`, bukan pointer URB `+4/+0xC` dan offset `+0x14/+0x18` |
| **Configured `0x2762C4` (+0x8BC)** | **tiap putaran konsumen** (`0x245378` di `0x2456A8`/tty) | nonzero agar poll+konsumen jalan di fase sync; di tty poll jalan dulu baru cek | nol di fase sync = poll berhenti (akumulasi macet, bukan bebas); nol di jalur tty = poll jalan tanpa konsumen RX — satu-satunya perantara yang secara kode bisa membuka akumulasi, tetapi tak terjangkau sebelum bootstrap §4 |
| Desc-ptr `0x2762C8` (+0x8C0), ring TX `0x2762CC` (+0x8C4) | ring TX: tty/write path (`[ring]` count, pointer ring_get/put) | count/pointer ring sane bila ada kiriman IN/write di antara paket | crash/hang di jalur TX sebelum konsumen RX putaran itu; handler tidak jalan lagi sampai kembali — macet, bukan akumulasi |
| String `0x2762E4/0x276324`, holder `0x276354` (+0x8DC..) | descriptor walk saja | — | descriptor salah |
| URB TX `0x27635C` (+0x954): `+0x10` ptr, `+0x18` panjang | hanya event IN: TX copy `0x2443D0` + cek selesai `0x244B1E` (reset offset TX/desc bila sama) | ptr/panjang sane bila IN token datang | baca ter-redirect keluar USB (brutal7) / crash; tanpa IN di antara paket, tidak dibaca; tidak pernah menyentuh offset RX |
| Data TX `0x276378` (+0x970) | sumber TX copy saja | — | isi kiriman IN |
| **Ring RX `0x276778` (+0xD70)** | **tiap putaran konsumen**: `[ring]` count gerbang `≥0x200`, ring_put pointer `+8/+0xC/+0x10/+0x14` | count <0x200 dan pointer sane agar konsumen jalan normal | count besar = poll+konsumen dilewati (macet); pointer korup = ring_put menulis ke alamat korup lalu offset RX tetap dinolkan sesudahnya bila tidak crash — korupsi ring tidak menyelamatkan offset |
| **Device `0x276790` (+0xD88)** | **tiap find_ep**: `[dev+0x1C]` pointer ep-array, `[dev+0x20]` count; SETUP: `+0x14` address, `+0x15..17`, `+0x10` holder, `+4/+8` descriptor | `+0x1C` menunjuk ep-array (atau array setara), `+0x20` >1; count >4 memindai byte sesudah array sebagai entry semu | find_ep gagal/salah entry = bulk berhenti atau URB salah; SET_CONFIGURATION menulis ulang configured + `+0x20=4`, reset menulis `+0x14/+0x18` |
| Iface1/string/flag `0x2767B8..0x276844` (+0xDB0..) | descriptor walk; flag line-coding `0x276840` dibaca sekali di awal fase sync (`0x228060`) | sane bila walk | descriptor salah; flag tidak dibaca ulang antar-paket |
| WDT `0x27684C..0x27686C`, picachu `0x276870..0x276968` (vtable `+0xE9C`), seclib config `0x276968..0x2769CC` | **tidak ada** di handler/poll/tty/konsumen | — | konsumennya dispatcher-cmd/boot/auth sesudahnya (brutal20 §3.2–3.4); picachu tertimpa setter init boot. Korupsi wilayah ini tidak menghalangi dan tidak membantu akumulasi |

Pola umumnya: perantara yang dibaca antar-paket hanya tiga
kelompok — ep-array + device (find_ep), configured + ring RX
(konsumen), dan URB EP0/TX hanya bila event EP0/IN disisipkan.
Sisanya (descriptor, string, WDT, picachu, seclib config)
diam selama akumulasi. Nilai yang dituntut kelompok pertama
adalah nilai sahnya sendiri di offsetnya sendiri; tidak ada
konflik nilai dengan field seccfg di `+0xFC8` dan tidak ada
pembaca antar-paket yang memvalidasi isi buffer RX. Andaikan
akumulasi terjadi, korupsi perantara adalah kendala
konsistensi, bukan tembok — persis pertanyaan brutal22 §4,
dan jawabannya: selamat secara nilai itu mungkin di level
kode, tetapi akumulasinya sendiri yang tidak selamat (§2).

## 4. Bootstrap — kenapa perantara tidak bisa membuka jalan

Satu-satunya perantara yang mengubah perilaku konsumen adalah
configured `0x2762C4` di jalur tty (poll jalan, konsumen RX
dilewati) dan, secara tidak langsung, ep-array/device yang
mengalihkan URB. Ketiganya berada di `+0x84C` ke atas.
Mencapainya mensyaratkan offset RX sudah >0x84C, padahal
konsumen menolkan offset sesudah paket pertama (≤512 B) di
setiap fase bulk terbaca, dan fase tanpa konsumen tidak bisa
menemukan endpoint bulk. Korupsi ring RX/device/ep-array
yang sudah tercapai pun cenderung memacetkan handler/konsumen
(§3), bukan membebaskan akumulasi. EP0 sebagai sumber
alternatif tertutup reset offset SETUP + reset state
count≤64 (§1); redirect EP0 tahap-2 brutal21 mensyaratkan
pointer EP0 korup lebih dulu, yaitu bootstrap yang sama.
Tidak ditemukan di kode acuan: loop poll bebas pasca-
configured, handler IRQ di luar poll, konsumen yang melewati
reset offset sambil handler tetap jalan, atau penulis ulang
configured/offset selain SET_CONFIGURATION/konsumen sah.

## 5. Pengecualian eksplisit (yang bisa membalikkan vonis)

- Perilaku HW di luar kode: register count bulk/EP0 melebihi
  maxpacket, FIFO double-buffer yang menyerahkan dua paket
  dalam satu pembacaan DMA, DMA lanjut melewati count, atau
  IRQ USB yang menjalankan handler di luar poll. Graf BL +
  scan literal tidak menemukan jalur IRQ, tetapi konfigurasi
  interrupt controller di luar binary acuan tidak diaudit.
- Timing balapan host vs loop konsumen tidak mengubah urutan
  kode poll→konsumen per putaran; yang belum uji perangkat
  adalah apakah FIFO/NAK benar-benar menahan paket berikutnya
  selama konsumen berjalan, sesuai model MUSB yang diasumsikan
  disassembly ini.
- Build/unit lain bisa menggeser layout, count awal
  `[dev+0x20]`, atau urutan konsumen; peta ini binary acuan
  slot B saja. Pembaca base+offset tak langsung di luar
  handler/poll/tty tidak tertutup sweep ini (§3 wilayah diam
  = tidak ditemukan di jalur antar-paket, bukan mustahil
  mutlak di seluruh binary).
- Vonis ini soal mencapai seccfg lewat akumulasi bulk/EP0.
  Ia tidak mengubah semantik seccfg/flag (brutal21), kematian
  picachu (brutal20), atau permukaan lain di luar TXWIN.

## 6. Mitigasi vendor (pertahanan, ringkas)

1. Clamp RX di `0x244288` terhadap cap URB (akar, tetap).
2. Pertahankan invarian yang saat ini menyelamatkan secara
   tidak sengaja: konsumen menolkan offset tiap paket dan
   find_ep digerbang configured — jangan tambahkan loop poll
   bebas pasca-configured atau jalur IRQ handler tanpa clamp.
3. Validasi identitas ep-array/device/ring/configured sebelum
   konsumen, pisahkan arena buffer RX dari struct pointer
   USB/ring/seclib (guard/MPU), validasi pointer seccfg
   sebelum getter (brutal21 §7).
4. Regresi: enumerasi + bulk OUT berlebih pasca-configured
   dan pra-handshake harus berakhir NAK/reset bersih dengan
   offset RX, configured, ep-array, dan keputusan
   DA-verify/img-auth tetap sah.

## 7. Vonis + keyakinan

- Syarat caller `0x244A9E` (EP0 data-OUT state=1) dan
  `0x244B72` (bulk OUT ep1, satu-satunya sumber akumulasi):
  **tinggi (±90%)** — disassembly + graf BL sesi ini.
- Pembaca antar-paket per global §3 dan tuntutan nilainya:
  **tinggi** untuk jalur handler/poll/tty/konsumen yang
  dibedah tuntas; **sedang** untuk kelengkapan base+offset
  di luar jalur itu.
- Akumulasi tidak bertahan antar-paket dan bootstrap
  perantara tertutup di kode acuan: **sedang-tinggi** —
  urutan poll→konsumen→reset terbukti di semua fase, sisa
  risiko di perilaku HW §5 yang belum uji perangkat.
- Dampak ledger: rantai kode TXWIN→seccfg/flag tetap, tetapi
  gerbangnya menyempit dari "akumulasi HW" menjadi "mekanisme
  handler-tanpa-konsumen yang tidak ada di kode terbaca".
  Peluang relatif vs brutal22: **TURUN**. Penentu berikutnya
  bukan lagi nilai perantara, melainkan bukti perangkat soal
  count/FIFO/IRQ di §5 — atau permukaan lain di luar TXWIN.
