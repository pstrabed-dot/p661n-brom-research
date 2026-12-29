# Brutal17 — Peta global .bss sesudah TX, paket 6–8 (TXWIN, offline)

Offline murni, read-only. Unit anonim, HP tidak disentuh, tidak flash,
tidak PoC/payload/rantai siap pakai. Menutup sisa O1 brutal16
(target function-pointer global paket 6+) sebagai **peta mitigasi**.
Binary acuan `preloader_b_143_8ysh.img` sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(diverifikasi ulang sesi ini), VA = file + `0x1FFF10`, Thumb-2,
BSS `0x270000..0x277730` (brutal9 §1). Metode sesi ini: scan LE32
aligned+unaligned seluruh file untuk pointer absolut ke rentang,
sweep Thumb Capstone `0x201100..0x268F00` dengan pelacakan simbolik
`ldr [pc,#imm]` → `add reg,pc` (PC-rel) dan deref GOT, plus inventaris
`blx/bx reg` (183 situs) — tiap hit kunci diverifikasi disassembly
manual. Basis brutal9 §4 (paket 7 awal) dipakai, bukan diulang
sebagai temuan baru.

**Vonis peta: rentang paket 6–8 (`0x276378..0x276A08` dari data RX
`0x275A08`, HS 512 B/paket) berisi tepat SATU pointer vtable/ops yang
di-dispatch lewat `bx/blx` — `0x2768A4` (picachu ops, paket 8) —
dan nol function-pointer/callback di wilayah USB/WDT/seclib sisanya.
Konsumen dispatch picachu itu seluruhnya jalur init DVFS/efuse
(`0x2463xx–0x2468xx`), bukan handler USB (nol `blx/bx reg` di
`0x244000..0x245800`) dan bukan loop handshake. Sisanya pointer data
(ring/device/descriptor/seclib-struct) dan skalar. Ini menutup
pertanyaan brutal16 O1 sebagai peta; ia tidak membuktikan kontrol
aliran — gerbang HW akumulasi paket (brutal7 §5/brutal16 D1) dan
timing konsumen sesudah overwrite tetap belum uji perangkat.**

## 1. Batas paket (offset dari data RX `0x275A08`, HS)

| Paket | Offset | Wilayah |
|---|---|---|
| 6 | `+0xA00..+0xC00` | masih data TX (`0x276378..0x276778`, URB TX `0x27635C` ptr `+0x964` paket 5) |
| 7 | `+0xC00..+0xE00` | akhir data TX, ring RX, device, iface1, string descriptor |
| 8 | `+0xE00..+0x1000` | string, flag, config2, WDT/RGU, picachu, seclib, stdlib — berakhir persis `0x276A08` |

## 2. Enumerasi global `0x276778..0x276A08` + konsumen

### 2.1 USB (paket 7–8 awal) — pointer data, nol callback

Sudah terpetakan brutal9 §4, diringkas untuk kelengkapan rentang:
ring RX `0x276778` (`+0xD70`, struct `0x18`, konsumen ring_put/get
`0x20770C/0x2076D8`, poll-count `0x2456A8`); device `0x276790`
(`+0xD88`, `0x28`, konsumen usb_start `0x244DC8`, handler via
`[0x2759E0]`, descriptor walk `0x24475A–0x244788`); iface1 `0x2767B8`
(`+0xDB0`, walk `0x2447C0–0x244850`); string descriptor
`0x2767D4/0x276808/0x27682C` (tabel `0x268F70[3/2/1]`, GOT slot
`0x268F7C/78/74`); flag `0x276840` (`+0xE38`, hanya di-nol-kan
usb_init via GOT `0x269BFC`, konsumen lain tidak ditemukan — sweep
sesi ini mengonfirmasi 2 hit, keduanya init); config2 `0x276844`
(`+0xE3C`, array holder, walk `0x2447AA–0x2447B4`). Tidak ada field
completion-callback di struct USB ini: field URB/EP yang terpetakan
brutal7/brutal9 seluruhnya pointer buffer/count/status, dan
inventaris `blx/bx reg` sesi ini nol di seluruh kode USB
`0x244000..0x245800`.

### 2.2 WDT/RGU `0x27684C..0x276870` (paket 8) — skalar semua

| Alamat | Offset | Isi/konsumen (bukti) |
|---|---|---|
| `0x27684C` | `+0xE44` | byte flag; tulis `0x245856–0x245858`, baca `ldrb` `0x245F24/0x245F3A` (jalur `mtk_wdt_pre_init`) |
| `0x276850` | `+0xE48` | cache nilai register RGU; getter `0x245718` (init-sekali, flag `0x27686C`), konsumen `0x24595E/0x245992/0x245C78/0x245D04/0x245E4C/0x245EEC` |
| `0x276854` | `+0xE4C` | skalar via GOT `0x269B58`; baca/tulis `0x245D2C–0x2460CE`, juga `0x236FCC` |
| `0x276858` | `+0xE50` | skalar; `0x2459A2`, tulis `0x245E1E/0x245E36` |
| `0x27685C` | `+0xE54` | cache; getter `0x2456F4` (isi dari MMIO bila nol, `0x2456F8–0x245706`) |
| `0x276860` | `+0xE58` | skalar; `0x245BC6`, tulis `0x24601A` |
| `0x276864` | `+0xE5C` | skalar; tulis `0x245F1C` |
| `0x276868` | `+0xE60` | skalar timeout/state; baca-tulis `0x245B12–0x245B94`, tulis `0x245F68` (string `apwdt_en` di fungsi yang sama) |
| `0x27686C` | `+0xE64` | flag init-sekali getter `0x245718` (`0x24571C–0x245742`) |

Konsumen WDT menulis MMIO lewat pointer literal absolut
(`0x245764`: `str r3,[r4]`, r4 = alamat MMIO dari literal pool),
bukan lewat pointer dari BSS. Nol dispatch indirek di
`0x245800..0x246200`. Fakta mitigasi: cache/flag init-sekali berarti
nilai BSS WDT yang korup sesudah init tidak di-refresh dari HW oleh
getter-nya — validasi invarian (rentang timeout, flag ∈ {0,1}) di
konsumen adalah pertahanan yang relevan, di luar clamp RX akar
(brutal9 §6.1).

### 2.3 Picachu (DVFS/efuse) `0x276870..0x276968` — satu vtable pointer

| Alamat | Offset | Isi/konsumen |
|---|---|---|
| `0x276870` | `+0xE68` | GOT `0x269C0C`; nol xref langsung di sweep (akses base+offset tak tertutup, §4) |
| `0x276874/0x276878/0x27687C` | `+0xE6C..` | skalar offset tegangan; `0x246162` (878), `0x246678–0x246870` (874/87C, string `picachu-*-v-offset`) |
| `0x276880..0x2768A0` | `+0xE78..` | struct parameter picachu (field `+0..+0x20` dari basis `0x276880`, konsumen padat `0x246B14–0x247AAE`, string `PICACHU para`); skalar efuse/voltage, nol deref-ke-call |
| **`0x2768A4`** | **`+0xE9C`** | **pointer ops/vtable** (GOT `0x269C20`). Setter `0x247FAC` dipanggil sekali dari init picachu `0x246266` dengan tabel `.data` `0x26901C` (GOT `0x269C10`, offset ROPI `−0xC0`); isi tabel = getter efuse Thumb (`0x248C05, 0x248BAD, 0x248941, …`). Dispatch `bx/blx [ops+0/+4/+0xC/+0x10/+0x14/+0x1C/+0x2C/+0x30]` di `0x247FC0–0x248072`, semua dengan cek null dulu (`cbz`). Pemanggil dispatch seluruhnya init picachu: `0x2463B6/0x2463C2/0x246430/0x24645C/0x246468/0x2464F0/0x2467E4/0x2468C4/0x2468D0/0x2468F2` |
| `0x2768A8` | `+0xEA0` | skalar (GOT `0x269C28`); tulis `0x248994` dari `uxtb` hasil baca efuse `0x22AC98` |
| `0x2768AC` | `+0xEA4` | flag skalar (GOT `0x269C1C`); set 0/1 `0x248AAE/0x248AD2`, baca `0x248360` |
| `0x2768B0` | `+0xEA8` | GOT `0x269C24`; nol xref langsung di sweep (§4) |
| `0x2768B4..0x276910` | `+0xEAC..` | buffer/array parameter (akses base+offset dari kode picachu `0x248B94–0x24922E`; field terpetakan sebagian `0x276900–0x27692B`) |
| `0x276910` | `+0xF08` | GOT `0x269C2C`; nol xref langsung di sweep (§4) |

Timing adalah fakta mitigasi utamanya: setter + semua dispatch
picachu berada di jalur init yang berjalan sebelum sesi download
(usb_init dipanggil handshake `0x227F40`, brutal9 §2; picachu init
bukan bagian handler/poll USB). Apakah ada jalur re-init picachu
sesudah enumerasi USB tidak ditemukan di sweep BL sesi ini —
pemanggil setter hanya satu (`0x246266`). Jadi sebagai peta:
pointer ini ada di rentang paket 8, konsumen call-nya init-time;
klaim lebih jauh dari itu butuh bukti perangkat/timing yang tidak
ada offline.

### 2.4 Seclib/stdlib `0x276968..0x276A08` (paket 8 akhir) — pointer data

| Alamat | Offset | Isi/konsumen |
|---|---|---|
| `0x276968` | `+0xF60` | nilai/pointer diteruskan ke `0x249400` (`0x249554/0x249592/0x2495FE`, GOT `0x269C34`) |
| `0x27696C` | `+0xF64` | struct config skalar field `+0/+4/+8/+0xC/+0x10/+0x20` (GOT `0x269C30`; konsumen `0x249530–0x2495C6`, kode error `0x100000/0x104000`) |
| `0x276970..0x2769D0` | `+0xF68..` | buffer/state seclib (akses base+offset, `0x249540–0x249670` sebagian) |
| `0x2769D0` | `+0xFC8` | pointer struct seccfg+`0x3C` (GOT `0x269C38`; set `0x2497D8` dari hasil `0x23CD38`+`0x3C` di init seclib `0x2497B4`); konsumen deref skalar `[ptr]`,`[ptr+4]`,`[ptr+0xC]` dibanding `0x11/0x22` (`0x249620/0x249678/0x24971C`), memcpy `0x38` B dari `[ptr]` (`0x249784–0x249786`) |
| `0x2769D4` | `+0xFCC` | pointer struct sejenis (GOT `0x269C3C`; set `0x249892`, deref skalar `0x249816–0x249910`, string `seclib_img_auth_load_sig` di fungsi yang sama) |
| `0x2769D8` | `+0xFD0` | GOT `0x269C40`; nol xref langsung di sweep (§4) |
| `0x2769F8/0x2769FC/0x276A00` | `+0xFF0..` | tiga skalar/pointer stdlib (GOT `0x269B74/78/7C`); set bersama `0x23C69C/0x23C6AA/0x23C6B2` (jalur `security_sync_preloader`), konsumen `0x249992–0x249A4E` (string `STDLIB`) |
| `0x276A04` | `+0xFFC` | GOT `0x269C44`; nol xref langsung di sweep (§4) — kata terakhir paket 8 |

Konsumen seclib berjalan di jalur auth image (sesudah handshake,
saat DA/LK dimuat), bukan di handler USB; deref-nya skalar/memcpy
tanpa validasi rentang pointer yang terlihat di titik-titik di atas.
Nol `blx/bx reg` di `0x249000..0x24B000` pada inventaris sesi ini.

### 2.5 Batas sesudah paket 8 (konteks, di luar rentang tugas)

`0x276A08..` (paket 9+) melanjutkan stdlib/seclib (`0x276B04/0x276B08/
0x276B0C/0x276B10`, `0x276B9C/0x276BBC/0x276BC0` dari scan GOT) —
tidak dienumerasi di sini; dicatat supaya batas paket 8 tidak dibaca
sebagai akhir BSS (BSS berakhir `0x277730`).

## 3. Fakta peta mitigasi (pertahanan)

1. **Clamp RX di sumber** tetap akar (brutal9 §6.1): seluruh rentang
   §2 hanya terjangkau bila akumulasi bulk pra-handshake melewati
   cap `0x400` — perbaiki di `0x244288`, bukan per-konsumen.
2. **Validasi pointer ops picachu** `0x2768A4` sebelum dispatch:
   harus persis tabel `.data` yang dikenal (`0x26901C`) — cek null
   yang ada (`cbz` di `0x247FC8` dst) tidak memeriksa identitas
   tabel. Pola sama untuk pointer seclib `0x2769D0/0x2769D4`
   (rentang arena seccfg) dan pointer ring/device/descriptor
   (brutal9 §6.4).
3. **Invarian skalar WDT/picachu**: flag ∈ {0,1}, cache register dan
   offset tegangan dalam rentang HW; getter init-sekali
   (`0x245718/0x2456F4`) sebaiknya re-validasi, bukan percaya BSS
   selamanya.
4. **Isolasi layout**: buffer RX berbatasan langsung dengan struct
   pointer USB lalu WDT/picachu/seclib tanpa guard yang diperiksa;
   pisahkan arena buffer dari arena pointer (guard/canary aktif
   atau MPU), pertahankan stack terpisah yang sudah ada (brutal9 §1).
5. **Regresi vendor**: enumerasi + bulk OUT berlebih pra-handshake
   HS/FS harus berakhir NAK/reset bersih; sesudahnya init picachu/
   seclib dan sesi download normal harus tetap jalan (menguji
   timing konsumen §2.3/§2.4 sekaligus).

## 4. Pengecualian eksplisit (1% + di luar cakupan)

- HW belum uji: akumulasi paket 6–8 pra-handshake, NAK/STALL,
  FS vs HS, polling host (warisan brutal7 §5/brutal16 D1). Peta ini
  tidak menaikkan/menurunkan peluang primitif; magnitudo tetap
  wilayah donor.
- Lima global ber-GOT tanpa xref langsung di sweep
  (`0x276870, 0x2768B0, 0x276910, 0x2769D8, 0x276A04`) dan buffer
  base+offset (`0x2768B4..0x276968`, `0x276970..0x2769D0`) bisa
  punya konsumen tak langsung yang tidak tertutup pelacakan
  simbolik linear (desync literal pool, pointer diteruskan antar-
  fungsi). Vonis "nol callback" = tidak ditemukan di sweep +
  inventaris `blx/bx`, bukan terbukti mustahil.
- Flag `0x276840` sama seperti brutal9: tanpa konsumen ditemukan,
  bukan terbukti mati.
- Timing init picachu/seclib vs enumerasi disimpulkan dari graf BL
  statis binary acuan; urutan runtime unit lain/build lain bisa
  beda. State/build/efuse unit anonim nol data.
- Isi field struct picachu `0x276880..` dan seclib `0x27696C..`
  dipetakan sebagai skalar dari pola akses, bukan dari definisi
  struct sumber; nama field adalah tebakan berlabel, alamat/offset/
  konsumennya yang terbukti.

## 5. Vonis + keyakinan

- Enumerasi alamat/offset/konsumen §2: **tinggi (±90%)** — scan GOT
  tuntas (unaligned nol), sweep xref + verifikasi manual titik
  kunci; pengecualian base+offset §4.
- Satu-satunya vtable dispatch di rentang = picachu ops `0x2768A4`
  (`+0xE9C`, paket 8), konsumen init-time: **tinggi** untuk
  keberadaan/dispatch-nya, **sedang** untuk klaim timing
  (graf statis, bukan trace runtime).
- Nol function-pointer/callback USB/WDT/seclib di rentang:
  **sedang-tinggi** (inventaris `blx/bx` tuntas atas sweep linear;
  desync pool adalah sisa risikonya).
- Dampak: sisa O1 brutal16 tertutup sebagai peta. Tidak ada
  permukaan kontrol-aliran baru yang terbukti hidup sesudah
  overwrite; penentu tetap gerbang HW donor (D1) dan bukti
  lapangan Phoenix (L1), persis seperti vonis brutal16.
