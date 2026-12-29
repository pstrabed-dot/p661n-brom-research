# Brutal9 — Peta stack + frame konsumen USB preloader (audit permukaan protokol, offline)

Offline murni, read-only. Unit anonim, tidak sentuh HP, tidak flash,
tidak PoC/payload. Binary acuan `preloader_b_143_8ysh.img`
sha256 `44a9722d…717d9`, VA = file + `0x1FFF10`, Thumb-2 (entry ARM).
Disassembly Capstone sendiri sesi ini; ledger `brutal7-agent-team.md`
dipakai sebagai titik mulai, bukan bukti pengganti.

**Vonis peta: stack preloader BUKAN di BSS `0x27xxxx`. Stack =
`0x200000..0x200C00` (3 KiB) di bawah image `0x201000`, SP awal
`0x200BFC`, canary bawah `0xDEADBEEF` di `0x200000`. Overflow linear
RX (data `0x275A08`, tumbuh ke alamat naik) menjauhi stack — tidak
ada return address di jalur linear itu. SP pra-handshake
deterministik persis (rantai frame tetap, polling bukan ISR, IRQ/FIQ
dimask crt0): handler USB `0x2445C8` selalu masuk dengan
SP=`0x200A9C`, LR tersimpan di `0x200A98`. Global paket-6+ sesudah TX
terpetakan konsumennya di §4; satu-satunya yang tanpa konsumen
tertemukan adalah flag `0x276840` (hanya di-nol-kan init).**

## 1. Stack: init SP, ukuran, lokasi RAM (terbukti crt0)

Entry ARM `0x201000` (file `0x10F0`): branch `0x201004→0x201020`,
register di-nol-kan `0x201028–0x201060` (termasuk `sp=0`, `lr=0`),
mode SVC + mask IRQ/FIQ `0x2010D0–0x2010EC` (CPSR `0xD3`, lalu
`|0xC0`), D-cache off `0x2010F0–0x2010FC`. Nol-kan dua wilayah:
`0x102180..0x10E038` (`0x201100–0x201120`, literal `0x201008/0C`)
dan BSS `0x270000..0x277730` (`0x201124–0x201144`, literal
`0x201010/14`). Lalu stack, `0x201148–0x201168`:

- `r0 = 0x200000` (literal `0x201018`), `r1 = 0x264708`
  (literal `0x20101C`); `[0x264708] = 0xC00` di image.
- `str 0xDEADBEEF, [0x200000]` (`0x201150–0x201154`, literal
  `0x2011F8`) — penanda dasar stack.
- `sp = 0x200000 + (0xC00 − 4) = 0x200BFC`
  (`0x201158–0x201164`: `ldr r1,[r1]; sub r1,#4; add r1,r0,r1;
  mov sp,r1`).
- `pc = [0x20120C] = 0x22AF19` → main Thumb `0x22AF18`
  (`0x201168–0x20116C`, `0x201208`).

Jadi: dasar `0x200000`, nominal `0xC00` byte, puncak pakai
`0x200BFC`, celah `0x200C00..0x201000` sebelum image. Satu stack
SVC saja yang disetel crt0; tidak ada stack IRQ/FIQ/ABT terpisah
di crt0, dan scan Thumb seluruh image hanya menemukan satu
`mov sp,reg` (`0x24ED78`, epilog fungsi non-USB, bukan rantai ini)
— sisanya `push/pop/sub sp,#imm/add sp,#imm`. Koreksi ledger:
"stack top `0x271000`" di `brutal7-sisa-binary/brutal8-da1-wrap`
adalah peta DA1, **bukan** preloader ini; BSS preloader
`0x270000..0x277730` berisi global/ring buffer, bukan stack.
Canary `0xDEADBEEF`: literalnya hanya muncul sekali di image
(`0x2011F8`); tidak ditemukan pembaca/pemeriksanya di scan
literal — penanda pasif, bukan stack-protector aktif (pengecualian
§5: akses via base+offset tidak tertutup scan literal).

Jarak ke permukaan USB: data RX `0x275A08` berada `0x74E0C` byte
di atas puncak stack dan overflow-nya naik menjauhi stack.
Kontrol aliran via stack, kalau ada, harus lewat konsumen pointer
tertimpa (brutal7 §3.1), bukan tabrakan linear — rantai itu tetap
belum terbukti dan tidak dibangun di sini.

## 2. Frame handler USB + LR tersimpan + kedalaman

Konvensi tabel: SP masuk = SP saat `bl` tiba; slot LR = SP masuk−4
(push menaruh LR di alamat tertinggi frame); SP frame = sesudah
prologue. Semua frame ukuran tetap (push + `sub sp,#imm`).

### 2.1 Rantai pra-handshake (enumerasi, sebelum byte handshake)

| Kedalaman | Fungsi | Frame | SP masuk | Slot LR | SP frame |
|---|---|---|---|---|---|
| 1 | main `0x22AF18` | push8+`sub 0xD8`=`0xF8` | `0x200BFC` | `0x200BF8` (=0) | `0x200B04` |
| 2 | handshake `0x227EE4` (bl `0x22B216`) | push8+`sub 0x38`=`0x58` | `0x200B04` | `0x200B00` | `0x200AAC` |
| 3 | poll USB `0x24542C` (bl `0x227F6E`) | push{r0,r1,r2,lr}=`0x10` | `0x200AAC` | `0x200AA8` | `0x200A9C` |
| 4 | handler `0x2445C8` (bl `0x245486`, satu-satunya caller) | push8+`sub 0x28`=`0x48` | `0x200A9C` | `0x200A98` | `0x200A54` |
| 5 | RX/EP0 copy `0x244288` (bl `0x24468C/0x244A9E/0x244B72`) | push{r4–r7,lr}=`0x14` | `0x200A54` | `0x200A50` | `0x200A40` |
| 5 | descriptor copy `0x24458C` | push6=`0x18` | `0x200A54` | `0x200A50` | `0x200A3C` |
| 5 | EP0 IN `0x24445C` | push8=`0x20` | `0x200A54` | `0x200A50` | `0x200A34` |
| 5 | TX copy `0x2443D0` (bl `0x244B10`) | push8=`0x20` | `0x200A54` | `0x200A50` | `0x200A34` |
| 5→6 | SET_CONFIGURATION `0x2453EC`→EP config `0x244C48` | `0x10`→`0xC` | `0x200A54`→`0x200A44` | `0x200A50`→`0x200A40` | `0x200A38` |

Bukti prologue/epilog: main `0x22AF18/0x22AF22`; handshake
`0x227EE4/0x227EE8`, epilog `0x22816C–0x22816E`; poll
`0x24542C`, lokal status IRQ di `[sp+5..7]`
(`0x245434–0x245482`), epilog `0x24548A–0x24548C`; handler
`0x2445C8/0x2445CC`, lokal `[sp]=arg0`, `[sp+0x18]=arg1`,
`[sp+0x1C/0x20]` status EP0, epilog `0x244B82–0x244B84`;
`0x244288` push `0x244288`, pop `0x2442E8/0x2442EC` (tanpa lokal,
tanpa subcall — leaf; LR di `0x244316/0x244320` dipakai sebagai
register data FIFO di jalur EP0, bukan alamat balik, dan
dipulihkan dari stack oleh pop).
Pemakaian stack terdalam rantai non-printf di atas:
`0x200BFC−0x200A34 = 0x1C8` dari `0xC00`. Jalur printf handler
(`0x23A48C`, push `0x10`+push `0x10` lalu `0x23A37C`) lebih dalam
dan tidak dihitung tuntas (§5).

usb_init `0x245060` (bl `0x227F40`, sebelum loop poll): frame
push12=`0x30`, SP masuk `0x200AAC`, slot LR `0x200AA8`, SP frame
`0x200A7C`, epilog `add sp,#0x10; pop8` `0x2452AA–0x2452AC`
(r0–r3 push = scratch argumen). Kembali sebelum enumerasi,
SP pulih persis.

### 2.2 tty / usbdl (pasca-configured, gerbang brutal7 tetap)

usbdl read `0x245588` dipanggil handshake `0x2280A6` (SP masuk
sama `0x200AAC`); di dalamnya tty service `0x245494` memanggil
poll yang sama — handler masuk lebih dalam `0x38` byte:

| Fungsi | Frame | SP masuk | Slot LR | SP frame |
|---|---|---|---|---|
| usbdl read `0x245588` | push8=`0x20` | `0x200AAC` | `0x200AA8` | `0x200A8C` |
| tty `0x245494` (bl `0x2455AE`) | push6=`0x18` | `0x200A8C` | `0x200A88` | `0x200A74` |
| poll `0x24542C` (bl `0x245498`) | `0x10` | `0x200A74` | `0x200A70` | `0x200A64` |
| handler `0x2445C8` | `0x48` | `0x200A64` | `0x200A60` | `0x200A1C` |
| `0x244288` | `0x14` | `0x200A1C` | `0x200A18` | `0x200A08` |

usbdl write `0x2455E4` (push8=`0x20`) dan write2 `0x245650`
(push6=`0x18`, epilog pop-lr lalu tail `b.w 0x245538`) dipanggil
lewat wrapper vtable `0x227E64` (push{r3,lr}=`0x8`, tabel
`0x2659E0`) / handshake `0x228068`; read wrapper `0x227E7C`
(push6=`0x18`, tabel `0x2659E4`) memanggil poll-count
`0x2456A8` (push4=`0x10`) + read `0x245588`. SP absolut jalur
vtable bergantung pemanggil protokol di atasnya — hanya relatif
yang dipetakan (§5). tty caller lain: wait-configured
`0x245538` (push4=`0x10`, bl `0x245550`, tail-entry `0x245584`),
write `0x245638`, write2 `0x245692`. Semua frame tetap, tanpa
alloca/VLA di rantai USB ini.

## 3. Determinisme SP pra-handshake

Deterministik, keyakinan tinggi, dengan syarat eksplisit:

1. SP awal konstan dari crt0 (§1); main adalah entry langsung,
   bukan dipanggil fungsi lain.
2. Rantai main→handshake→poll→handler satu-satunya jalur masuk
   handler (scan BL: caller `0x2445C8` hanya `0x245486`; caller
   handshake hanya `0x22B216`). Cabang main bisa melewati
   handshake sama sekali (`0x22B200–0x22B214`), tetapi bila
   masuk, SP di tiap titik §2.1 sama.
3. Polling, bukan ISR: IRQ/FIQ dimask crt0 dan tidak ditemukan
   unmask di rantai main/handshake/poll; status USB dibaca
   register `0x11200002` di poll `0x24542E–0x245482`. Tidak ada
   frame exception yang menyela.
4. Frame semua tetap; loop poll/handshake mengembalikan SP
   persis tiap iterasi (epilog §2), jadi iterasi enumerasi
   berulang tidak menggeser SP. Kedalaman subcall handler
   bergantung request (tabel §2.1 baris 5), titik masuk handler
   tidak.
5. Yang tidak deterministik dari offline: isi stack (sisa
   printf/init), perilaku HW USB (brutal7 §5), dan apakah build
   unit lain identik. Alamat SP/LR-nya sendiri tidak bergantung
   data host.

## 4. Global `.bss` tetangga sesudah TX (paket 6+) + konsumennya

Offset dari data RX `0x275A08`; HS 512 B/paket: paket 6 berakhir
`+0xC00` (masih data TX), paket 7 `+0xE00`, paket 8 `+0x1000`.
Wilayah ini baru tertimpa paket 7–8, sesudah EP0 (3) dan TX (5).

| Offset | Alamat | Isi (init) | Konsumen |
|---|---|---|---|
| `+0xD70` | `0x276778` ring RX `0x18` | count0, cap`0x400`, read=write=base`0x271138`, end`0x271538` (init `0x207608` dari `0x2450A8`; struct `+0/+4/+8/+0xC/+0x10/+0x14`) | tty put `0x24550A–0x245510`→ring_put `0x20770C`; usbdl read get `0x2455CC`→ring_get `0x2076D8`; poll-count `0x2456A8` baca `[ring]` `0x2456AE/0x2456E4`, gerbang `<0x200` |
| `+0xD88` | `0x276790` device `0x28` | memset `0x24513E`; `+4`=desc `0x268F90`, `+8`=`0x268FF8`, `+0xC`=1, `+0x10`=config list `0x275E08`, `+0x18`b=0, `+0x1C`=EP array, `+0x20`=1, `+0x24`b=`0x40` | usb_start `0x244DC8` (arg `0x2452A4`): `[0x2759E0]`=device, EP0 URB dari `[dev+0x1C]`; handler via `[0x2759E0]` `0x244652/0x244666/0x244A82` + EP0 URB`+4`; descriptor walk `dev+4/+8/+0xC/+0x10` `0x24475A–0x244788`; speed `0x245388` tulis `dev+0x18`=1; SET_CONFIGURATION `0x2453FE–0x245406` tulis `dev+0x20`=4 |
| `+0xDB0` | `0x2767B8` iface1 `0x1C` | memset `0x2451BA`; `+0`=`0x268FEA`, `+0x14`=2, `+0x18`=`0x268F5E` | holder `0x275E14` `[+4]`=iface1; descriptor walk via holder `0x2447C0–0x244850` (field `+0/+4/+8/+0xC/+0x10` desc, `+0x14` count EP, `+0x18` tabel EP); speed `0x245394–0x24539E` ganti `+0x18` |
| `+0xDCC` | `0x2767D4` string `0x34` | "USB CDC ACM for preloader" (src `0x25ECFF`, build `0x2450E4–0x2450F8`) | tabel descriptor `0x268F70[3]`; GET_DESCRIPTOR string `0x24486A–0x24487C` |
| `+0xE00` | `0x276808` string `0x22` | "MT65xx Preloader" (src `0x25ECEE`, `0x2450CC–0x2450E0`) | tabel `[2]`, konsumen sama |
| `+0xE24` | `0x27682C` string `0x12` | "MediaTek" (src `0x25ECE5`, `0x2450B8–0x2450C8`; berakhir `0x27683E`) | tabel `[1]`, konsumen sama |
| `+0xE38` | `0x276840` flag `0x4` | di-nol-kan usb_init via GOT slot `0x269BFC` (offset `−0xD4` dari GOT base `0x269CD0`, literal `0x2452D0`, store `0x2450A6`) | **tidak ditemukan konsumen lain**: literal `−0xD4` hanya di `0x2452D0`, nol ROPI langsung ke `0x276840`, nol entry absolut selain GOT slot. Kemungkinan sisa link/tidak dipakai build ini |
| `+0xE3C` | `0x276844` config2 `0x8` | array 2 holder: `[0]`=`0x275E14` (iface1), `[4]`=`0x276354` (iface2 `0x276238`), init `0x24516E–0x245198`; dirujuk config list `0x275E08[+8]` | descriptor walk `0x2447AA–0x2447B4`: `holder=[config2+idx*4]`, lalu `[holder]`=count, `[holder+4]`=iface |

Sesudahnya `0x27684C` (`+0xE44`) sudah global subsistem lain
(byte ditulis `0x245850–0x245858`), bukan USB descriptor.
Ring get/put (`0x2076D8/0x20770C`) percaya penuh field ring:
read/write pointer, base, end, count dipakai tanpa validasi
rentang — hanya wrap `ptr==end→base` (`0x2076F4–0x2076F8`,
`0x207720–0x207728`). Sama untuk device/iface/config2: pointer
di-dereference tanpa cek selain null di beberapa titik walk
(`0x24475C`, `0x2447B6`, `0x2447DE`). Ini peta konsumen, bukan
rantai eksploitasi; syarat HW paket 7–8 tetap brutal7 §5.

## 5. Pengecualian eksplisit (sisir 99% sudut ini)

- HW USB belum uji: akumulasi paket 3/5/7/8 pra-handshake,
  NAK/STALL, IN sesudah SET_CONFIGURATION (warisan brutal7 §5).
- Kedalaman printf `0x23A48C→0x23A37C` dan subcall non-USB
  handler tidak dihitung tuntas; SP titik masuk handler tetap
  seperti §2.1, SP terdalam sesaat bisa lebih rendah.
- SP absolut jalur vtable usbdl (`0x227E64/0x227E7C`) bergantung
  pemanggil protokol; hanya frame relatif dipetakan.
- Konsumen flag `0x276840` via base+offset tak langsung (mis.
  dari config2−4) tidak tertutup scan literal/ROPI/GOT; vonis
  "tanpa konsumen" = tidak ditemukan, bukan terbukti mati.
- Pemeriksa canary stack via akses tak langsung sama seperti di
  atas; yang terbukti hanya tidak ada literal kedua.
- Build unit lain bisa beda layout/frame; peta ini binary acuan
  saja. Isi stack runtime dan timing tidak dipetakan offline.

## 6. Rekomendasi mitigasi vendor (pertahanan, bukan PoC)

1. **Clamp RX di sumbernya** (`0x244288` jalur bulk): count DMA =
   `min(count_HW, cap − offset)`; bila `offset >= cap`, NAK/stall
   endpoint, jangan program DMA. Ini menutup akar brutal7.
2. **Validasi invarian URB sebelum konsumen** EP0/TX/tty:
   `ptr` harus persis buffer struct sendiri (atau rentang BSS
   yang diizinkan), `cap == 0x400`, `offset <= cap`; gagal =
   reset endpoint/sesi, bukan lanjut copy.
3. **Reset offset semua URB** di SET_CONFIGURATION dan di awal
   SETUP (sudah ada untuk EP0 `0x24468A`; samakan RX/TX), dan
   jangan terima bulk OUT sebelum configured kecuali dibuang
   dengan clamp.
4. **Validasi pointer descriptor/ring/device** sebelum deref:
   tabel descriptor, config list/holder, iface, ring
   base/end/read/write/count harus di dalam arena BSS yang
   dikenal; string `bLength` dibatasi ukuran buffer tujuan.
5. **Isolasi layout**: pisahkan buffer RX dari struct pointer
   (guard/canary antar-struct yang benar-benar diperiksa, atau
   MPU region), dan jadikan canary dasar stack pemeriksaan aktif
   berkala. Stack yang sudah terpisah dari BSS (§1) dipertahankan.
6. **Uji regresi vendor**: enumerasi + bulk OUT berlebih
   pra-handshake di HS/FS harus berakhir NAK/reset bersih,
   bukan korupsi struct tetangga §4.

## 7. Vonis + keyakinan

- Stack `0x200000..0x200C00`, SP awal `0x200BFC`, canary bawah:
  **tinggi (±95%)**, aritmetika crt0 langsung.
- Frame/LR/kedalaman §2 dan determinisme SP pra-handshake §3:
  **tinggi (±90%)** untuk rantai polling; pengecualian printf/
  vtable §5 tidak menggeser titik masuk handler.
- Konsumen global paket-6+ §4: **tinggi** kecuali flag
  `0x276840` (sedang: tidak ditemukan ≠ terbukti tak dipakai).
- Dampak: peta ini menutup pertanyaan "stack di mana/LR di mana"
  dan mengoreksi stack-top DA1 yang sempat terbaca sebagai
  preloader. Ia tidak menaikkan bukti rantai kontrol aliran/
  unbrick; gerbang HW brutal7 tetap penentu.
