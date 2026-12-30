# Brutal31 — Audit transport/sesi DA1 pra-registry + short-read (P661N MT6833)

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/kirim/beli, unit brick anonim. Binary
`MT6833_2.bin` 771.152 B sha256 dihitung ulang run ini
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`.
DA1 file `0x39DC`, VA `0x200000`, len 334.360 (`0x51A18`).
Acuan: brutal27 (dispatcher/latch), brutal24 (wrap/QMU),
brutal29 (generasi), brutal28-panel (jangkar U≈0,67%,
B|DA1 28%, g 0,561), brutal19 (pra-registry), brutal17 (WDT).
Semua offset VA DA1, disassembly Capstone sendiri run ini.

**VONIS: transport DA1 deterministik tapi tanpa toleransi
kesalahan sama sekali — tidak ada timeout, retry, sequence,
resync, atau drain. Satu-satunya "pemulihan" adalah WDT
10 detik yang masih hidup selama tahap pra-registry, dan
sesudah platform_init mematikannya semua kegagalan sesi
permanen sampai reset/power-cycle eksternal.** Temuan yang
mengikat sesi ram_test 0/0 → boot_to: (1) DA1 mengirim satu
byte raw `0xC0` sebelum sync dan host wajib mengonsumsinya
terpisah dari framing (§2); (2) tahap sync/env/hw_init +
init awal berjalan di bawah WDT warisan preloader — host
lambat >±10 detik dari jump D5 = reset ke preloader, bukan
hang permanen, dan hang-gate pra-registry pun diselamatkan
WDT yang sama (§2.3, koreksi framing brutal27 "mati total");
(3) framing 12 B: magic salah / payload melebihi kapasitas
→ error `0xC0010005/6` dan payload **tidak didrain**, jadi
satu desync meracuni seluruh aliran (§3); (4) short-read
(payload header lebih kecil dari kapasitas) diterima diam-diam
di semua handler, field sisa = sampah stack yang bisa
di-priming host dari perintah sebelumnya — tapi priming
hanya mereproduksi nilai pilihan host sendiri, tidak ada
field auth/latch/dram_size/cache yang tinggal di stack,
jadi **bukan primitif**, hanya jebakan latch/hang/destruktif
bila tidak disengaja (§5); (5) probing kode tak dikenal aman
dari latch persis seperti brutal27, dengan framing jawaban
beda per level dan syarat payload kode tepat 4 B — payload
kode pendek mengulang byte perintah sebelumnya (§6).
Sisa p(sesi) sesudah audit ini: bukan transport lagi,
tinggal init platform/storage di keadaan unit brick dan
perilaku QMU (brutal24). Angka panel tidak digeser laporan
ini. Keyakinan tinggi fakta kode; perilaku HW/USB host
tetap donor.

## 1. Jalur D5 jump → dispatcher (urutan persis)

D7 sukses → flag → D5 jump (brutal11/21, tidak dibuka ulang).
Di DA1:

1. crt0 ARM `0x200000`: relokasi, IRQ/FIQ mask `0x20000C`,
   SCTLR |= `0x1800` (I-cache+BP, D-cache tidak disentuh),
   sp `0x270FF0`, BSS `0x270000–0x2773D0` dinolkan, main
   `0x201700` dipanggil `0x2000C0`. **Main return tidak
   punya jalan pulang**: sesudah `blx main` di `0x2000C0`
   hanya pool literal (`0x2000C4` dst) — dispatcher keluar
   (§6) = eksekusi pool, kelas crash/hang permanen.
2. Main: boot-arg `0x271310` magic `0x58885168` (salin 12 B
   bila cocok, selain itu nol); heap init `0x209788`; bila
   bit0 boot-arg `+8` = 0, ops timer `0x215FF0`; runtime
   init `0x2037DC` (checksum_level=2, log_level=2,
   log_channel=1, packet `0x1000/0x1000`, cap `0x2000000`,
   project=1, reset_key `0x68`, skip_erase=0); channel init
   `0x203030`; `0x209DD4` (dram base `0x40000000`, bukan
   size); **sync `0x203758` → environment `0x203438` →
   hw_init `0x203560`** (§2); ops timer `0x238ED8`
   (+0, +0xC kalibrasi); PMIC init hanya bila boot-arg `+8`
   == 0; EMI release ops+4 hanya bila bit1 `+8` = 0 (arg
   preloader `{…,1,3}` melewati keduanya); platform_init
   `0x209E44` — **langkah pertamanya mematikan WDT**
   (`0x209E48–4E` ops power `+0x1C`, brutal17) lalu
   storage/dll; registry `0x20A018`; notify SYNC
   `0x2037BC`; dispatcher major `0x2031FC`. Tidak ada loop
   pemulihan di titik mana pun.

Channel dipilih sekali di `0x203030` dari bit6 byte
`0x11200001` (`0x23756C`): nonzero → USB (raw recv
`0x237AF0`, raw send `0x237AD0`, log = raw send sama);
nol → UART1 115200 (`0x20A6B8`, baud `0x1C200`) + log
UART2 921600 (`0x20A708`) yang selalu ada (cek
`0x20A174` konstanta 1). Unit brick via USB preloader
berada di cabang USB selama VBUS terbaca; cabang UART
hanya relevan donor UART. Pilihan tidak bisa diganti
perintah (switch_usb hanya kecepatan, §5).

## 2. Tiga tahap host pra-registry

Semua recv/send di bawah lewat framing §3 kecuali disebut
raw. Return recv framing hanya dua error: magic
`0xC0010005`, kapasitas `0xC0010006` (§3).

### 2.1 Sync `0x203758`

- DA1 **mengirim 1 byte raw `0xC0`** (`0x20375E–78`: byte
  di stack, channel `+0xC` raw send len 1) sebelum recv.
  Byte ini di luar framing; host yang membacanya sebagai
  awal header paket desync sejak byte pertama. Ledger
  lama tidak mencatat byte ini.
- Recv framed kapasitas 4, buffer **diisi awal nilai 4**
  (`0x203786`), return recv **diabaikan**. Kata harus
  `0x434E5953` ("SYNC" LE). Mismatch — termasuk framing
  error, payload pendek (byte sisa `04 00 00`), payload
  >4 (kapasitas error, payload tidak didrain) — → log
  lalu hang loop `0x2037A4`, tanpa status ke host.
- Tidak ada ack sync. Notify SYNC yang sama dikirim
  framed sesudah registry (`0x2037BC`), itu penanda
  dispatcher siap, bukan jawaban sync tahap ini.

### 2.2 Environment `0x203438`

- Recv framed 4 B, magic `0x00010100`; return **dicek**:
  error/magic salah → kirim status framed 4 B (nilai
  error recv, atau status lama bila magic salah) lalu
  hang `0x20352C`.
- Recv framed kedua kapasitas `0x14` ke `buf+0x40`;
  return dicek, error → status + hang. Payload pendek
  diterima: field sisa sampah stack (§5).
- Cek versi DA `0x237F2C` (efuse popcount vs nilai
  tersimpan build; lebih rendah → `0xC0020053`) — bukan
  field host, tidak bisa dilonggarkan dari payload.
  Gagal → status + hang.
- Sukses: kirim status 0 framed **sebelum** menyalin
  field: payload `+0`→runtime `+4` log_level, `+4`→`+8`
  log_channel, `+8`→`+0xC` system_os, byte `+0xC` &3 →
  `+0x34` ufs_provision. Return send diabaikan.
- log_channel menentukan dua hal sekaligus: bit0 = log
  raw UART2, bit1 = log framed type-2 di kanal data
  (§3.3) **dan** IRQ-mask refcount selama framing
  recv/send (`0x201328`/`0x2013C4` → ARM `0x2000EC`
  set I-bit / `0x2000DC` clear). log_level: log info
  jalan bila ≤2, error bila ≤4 (`0x201D68` + cmp di call
  site). Nilai aman sesi minimal: log_channel 0/1 dan
  log_level >4 (§7) — log framed type-2 yang tidak
  didemux host adalah sumber desync klasik.

### 2.3 HW init `0x203560` + jendela WDT

- Recv framed 4 B magic `0x00010101`, return dicek;
  salah → status framed + hang `0x203706`.
- Recv framed kedua 4 B: byte pertama = count parameter
  (0–255). Return **tidak dicek**; buffer masih berisi
  magic, jadi payload 0 byte → count = `0x01` dan DA1
  menunggu satu parameter yang host tidak kirim.
- Per parameter: recv framed 4 B, byte pertama =
  len_byte, return tidak dicek (byte sisa = count/len
  sebelumnya). Alloc `0x2097BA(0x40, len_byte)` =
  malloc(len_byte, align 0x40) — **koreksi brutal19**:
  bukan `0x40*len_byte`, bukan calloc. Alloc gagal →
  status + hang. Memset nol hanya len_byte
  (`0x2035D4`), recv framed payload kapasitas len_byte,
  return tidak dicek. Discriminator payload `+8`:
  1 charger (pointer global, leak), 2 project (memcpy
  `0x18`, runtime project dari `+0x14`), 3 dram (u64
  `+0x18`), 4 setting (skip_erase dari `+0x14`), selain
  itu free. len_byte < `0x20` membaca field di luar
  payload/memset ke heap tetangga — OOB baca kelas
  sampah, bukan primitif (host bisa menyetel field yang
  sama secara sah dengan len normal). len_byte=0:
  malloc(0), discriminator `[alloc+8]` OOB heap.
  Count besar + tipe 1 berulang = heap exhaustion.
- Selesai: kirim status framed = status recv len
  terakhir (0 normal). Count=0 sah: langsung status.
- **WDT**: preloader meng-pet lalu jump, periode 10
  detik (brutal17); DA1 baru mematikan WDT di awal
  platform_init, sesudah sync/env/hw + timer/PMIC/EMI.
  Jadi seluruh tahap §2 + init awal berbatas ±10 detik
  dari jump. Host lambat, hang-gate §2.1–2.3, dan alloc
  assert hw_init semuanya berakhir reset WDT ke
  preloader `0x2000` — sesi bisa diulang dari D7/D5,
  bukan permanen. Pengecualian brutal17 tetap: saklar
  `rstmode=0` di cmdline bisa meniadakan penyelamatan
  ini; keadaan unit tidak diketahui offline. Sesudah
  platform_init, WDT mati permanen dalam sesi DA1.

## 3. Framing transport persis

### 3.1 Paket data 12 B

Recv `0x20330C(buf, len_ptr)`, send `0x20339C(buf, len)`,
wrapper timing `0x204D30`/`0x204CF4` (statistik saja).

- Header 12 B LE: `[+0]` magic **`0xFEEEEEEF`** (pool
  `0x203390`/`0x2033E0`; byte kawat `EF EE EE FE`),
  `[+4]` type (send selalu 1; **recv tidak memeriksa
  field ini**), `[+8]` payload_len u32.
- Recv: raw-recv header 12 B (return raw diabaikan,
  §3.2); magic salah → return `0xC0010005`, **payload
  tidak dibaca/didrain**. `*len_ptr` (kapasitas) <
  payload_len → return `0xC0010006`, payload tidak
  didrain. Selain itu `*len_ptr = payload_len`, raw-recv
  payload tepat payload_len, return **selalu 0** —
  short-read fisik, disconnect, dan error raw tidak
  pernah menjadi error framing.
- Send: header `{magic, 1, len}` + payload, dua raw-send,
  return selalu 0, error raw diabaikan. Tidak ada ack,
  sequence, checksum, atau retransmisi di lapisan ini.
- Payload_len boleh 0 dan boleh lebih kecil dari
  kapasitas handler: itu short-read §5. Payload_len
  lebih besar dari kapasitas adalah error kapasitas +
  desync permanen aliran (payload tertinggal dibaca
  sebagai header berikutnya).

### 3.2 Raw USB/UART: poll tanpa timeout

- USB recv `0x237AF0`: len ≤12 byte-FIFO poll
  `0x2373F8`; len >12 DMA QMU `0x237440` chunk
  `min(sisa,0xFC00)`, poll done tanpa timeout, actual
  parsial mengurangi sisa dan lanjut (brutal24 §3.3).
  Return raw selalu 0; return internal DMA (1 bila flag
  disconnect `[0x277238]` set) dibuang pemanggil.
  Disconnect di tengah recv = poll selamanya atau jalur
  byte-FIFO `0x2374CC`, bukan error yang naik.
- USB send `0x237AD0`: len ≤12 byte-FIFO; >12 DMA TX
  `0x23721C` chunk `0xFC00`/FIFO 64/512, poll tanpa
  timeout, return selalu 0.
- UART recv `0x20A598`: byte loop, penghitung timeout
  `[dev+0x28]` diisi −1 saat init (`0x20A698`) = praktis
  tanpa timeout; error bit `0x86` hanya me-reset
  penghitung. UART send spin TX-empty.
- Konsekuensi: **retry host atas timeout adalah racun**.
  DA1 tidak pernah menyatakan paket hilang; byte ulangan
  dikonsumsi sebagai header/payload berikutnya. Satu-
  satunya retry sah = sesi baru sesudah reset/power-cycle
  (atau reset WDT pra-platform_init).

### 3.3 Paket log type-2 (hanya bila log_channel bit1)

Log framed `0x2033EC`: header **16 B** `{magic, 2,
len+4, 1}` + string len, lewat kanal data yang sama.
Host wajib demux berdasarkan header `[+4]` dan membaca
16 B header log vs 12 B header data; host yang mengira
semua paket 12 B desync pada log pertama. Dengan
log_channel 0/1 paket ini tidak ada di kanal data
(log pergi UART2 atau mati).

## 4. Framing jawaban per kelas perintah

Semua paket di bawah framed type-1; "ack" = payload 4 B
nilai 0, "status" = payload 4 B status handler.

| Kelas | Urutan kawat |
|---|---|
| Major dikenal (`boot_to/init_dram/shutdown/switch_usb/sram`) | ack → [data handler] → status handler sendiri |
| Devctrl dikenal | ack (major) → ack (devctrl) → [data/log] → status |
| Major tak dikenal (termasuk `0x10000`) | status `0xC0010003` saja, tanpa ack |
| Devctrl tak dikenal (termasuk `0xE0000`) | ack (major) → status `0xC0010004`, tanpa ack kedua |
| Latch, major dikenal non-pengecualian | status `0xC0010001` saja, handler tidak jalan |
| Latch, devctrl dikenal | ack (major) → status `0xC0010001`, handler tidak jalan |
| `ram_test` | ack → ack → log string (len strlen) → status |
| get-info devctrl | ack → ack → data tetap → status 0 |
| `switch_usb` | ack → status 0 **sebelum** ganti kecepatan |
| `shutdown` | ack → status 0 → tidak pernah return |

Host yang membaca jumlah paket salah (mis. mengira
devctrl satu ack) desync pada perintah berikutnya
walau semua byte benar. Ini syarat sesi, bukan
ketidakpastian: urutannya deterministik dari dispatcher
`0x2031FC`/`0x203154` (brutal27 §3 terkonfirmasi ulang).

## 5. Short-read + stack tak dinolkan: peta per handler

Mekanisme tunggal: framing menerima payload_len <
kapasitas, menulis tepat payload_len byte, memperbarui
`*len_ptr`, return 0. Hampir semua handler mengabaikan
return recv **dan** `*len_ptr` hasil, buffer stack tidak
dinolkan. Field di luar payload = isi stack sebelumnya
pada alamat frame yang sama — deterministik bila host
mem-priming lewat perintah sebelumnya di kedalaman frame
yang sama/beririsan (mis. struct ram_test dan header
boot_to beririsan sebagian), sampah bila tidak.

| Handler | Kapasitas | Return/len dicek? | Akibat short-read |
|---|---|---|---|
| sync | 4 | tidak/tidak | buffer awal 4 → mismatch → hang (WDT reset) |
| env magic / payload | 4 / `0x14` | ya/ya | payload pendek: log/system/ufs sampah disalin sesudah status 0 |
| hw magic / count / len / payload | 4/4/4/len | ya/tidak/tidak/tidak | count/len byte warisan buffer; field parameter heap sampah; desync menunggu parameter |
| major code | 4 | **ya** (error = dispatcher keluar) | payload <4: byte sisa = kode perintah sebelumnya (buffer loop sama) → perintah lama terulang; pertama kali sampah frame init |
| devctrl code | 4 | tidak/tidak | buffer awal saved-r1 (=4 dari ack major); payload pendek = kode campuran, umumnya tak dikenal `0xC0010004`; framing error pun jatuh ke kode sampah, bukan keluar |
| `boot_to` header | `0x10` | tidak/tidak | len `[hdr+8]` sampah/priming → recv blob kapasitas len sampah; framing error blob → status `0xC0010006` + latch; lolos → DMA + SHA mismatch `0xC0070004` + latch |
| `init_dram` len + blob | 4 / len host | tidak/tidak | len sampah → alloc assert hang (permanen, WDT sudah mati) atau blob nol + field `+0x6C/+0x70` OOB bila len < `0x70`; gagal EMI → latch |
| `shutdown` | `0x1C` | tidak/tidak | field PMIC/USB/baterai sampah, tetap status 0 lalu hang loop — sesi berakhir apa pun |
| `switch_usb` | 4 | tidak/tidak | nilai sampah (0 → default `0x0E8D2001`) ke ops kecepatan; return 0, tapi transport bisa putus/re-enumerate di kecepatan tak terduga |
| setter `0x20002/03/04` | 4 | tidak/tidak | nilai sampah tersimpan runtime + ops baterai/checksum/reset-key; return 0, tidak latch |
| `ram_test` | `0x38` | tidak/tidak | start/size u64 sampah/priming. Sebelum init_dram (dram_size=0): sampah nonzero → `0xC004000B` latch, cache belum mati. Sesudah init_dram: sampah dalam range → pattern destruktif; di luar → latch |
| `sram_write_test` | `0x38` | tidak tercapai | gerbang mati return `0xC002000C` sebelum recv; latch |
| get-info/`life_cycle` | — | — | tidak recv; `life_cycle` status ctrl apa adanya, `0xCxxxxxxx` melatch |

**Vonis eksploitasi: tidak ada.** Semua nilai yang bisa
di-priming adalah nilai yang host bisa kirim langsung
dalam payload penuh perintah yang sama; tidak ada
perbandingan terhadap rahasia stack, dan state sensitif
sesi (latch `0x273DC8`, dram_size `0x271168`, flag cache
`0x23A174`, registry) tinggal di BSS/.data, bukan stack.
Short-read hanya mengubah kegagalan host menjadi
kegagalan yang lebih buruk: latch (ram_test/boot_to/
init_dram), hang permanen (init_dram alloc, shutdown),
transport putus (switch_usb), atau perintah lama
terulang (major code pendek — berbahaya bila perintah
sebelumnya boot_to/shutdown). Untuk sesi ram_test 0/0,
payload struct wajib penuh `0x38` dengan start=size=0
eksplisit; mengandalkan short-read untuk nol adalah
judi sampah stack.

## 6. Probing + latch (persisnya)

- Kode tak dikenal kedua level tidak melatch
  (`0xC0010003/4` dikecualikan rumus latch brutal27 §3),
  tidak memanggil handler, dan tetap dijawab sama
  sesudah latch. Probing aman **hanya** dengan payload
  kode tepat 4 B dan pembacaan jawaban persis §4;
  payload kode pendek bukan probe, itu pengulangan
  perintah (§5), dan payload kode >4 = error kapasitas
  di major → dispatcher keluar permanen.
- Latch disetel satu-satunya penulis `0x2032DE`, tidak
  ada pembersih selain BSS crt0 sesi baru. Sesudah latch
  yang tersisa: kode tak dikenal, devctrl tak dikenal,
  shutdown. Tidak ada perintah reset sesi; pemulihan =
  power-cycle/reset eksternal lalu D7/D5 ulang (WDT
  sudah mati, USB disconnect tidak me-reset DA1).
- Dispatcher keluar hanya bila recv kode major framing
  error (magic/kapasitas) → main return → pool literal
  (§1.1). State=3 mati (brutal27). Jadi desync aliran
  di batas perintah = crash permanen, bukan latch yang
  masih bisa diprobe.

## 7. Kegagalan: permanen vs ulang sesi

| Kegagalan | Fase | Akibat | Pemulihan |
|---|---|---|---|
| Host lambat / hang sync-env-hw / alloc hw | pra-platform_init, WDT hidup | reset ±10 dtk ke preloader | ulang D7/D5 (syarat rstmode §2.3) |
| Magic env/hw salah, versi DA gagal | pra-registry | status + hang → reset WDT | ulang sesi |
| Init platform/storage hang | sesudah WDT mati di awal platform_init | hang permanen | power-cycle/reset eksternal |
| Registry/ram_test alloc assert | dispatcher | hang permanen | power-cycle |
| Status `0xCxxxxxxx` handler (ram_test/init_dram/sram/life_cycle/boot_to hash) | dispatcher | latch, sesi berguna selesai | power-cycle + sesi DA1 baru |
| Desync framing di kode major | dispatcher | keluar → crash pool | power-cycle |
| Desync di dalam handler | handler | handler jalan sampah + aliran rusak; ujungnya latch/hang/crash di atas | power-cycle |
| USB disconnect / host timeout + retry | kapan pun sesudah WDT mati | poll selamanya / desync | power-cycle; retry byte dilarang |
| switch_usb nilai salah | dispatcher | status 0 lalu transport berubah | re-enumerate host bila bisa, selain itu power-cycle |
| shutdown | dispatcher | status 0, langkah PMIC, hang loop | power-cycle (atau mati sesuai field) |

Tidak ada kegagalan pasca-platform_init yang pulih
sendiri. USB reset dari host tidak terbukti me-reset
state DA1 (flag disconnect hanya mengubah jalur recv);
jangan hitung sebagai pemulihan tanpa bukti donor.

## 8. Syarat sesi minimal + rancangan uji donor

Urutan syarat yang dibaca dari kode (bukan resep wrap;
berhenti sebelum boot_to). Donor segenerasi, bukan unit
brick; kriteria berhenti tiap tahap:

1. D7 lolos → D5 jump; catat waktu jump. **Berhenti**
   bila `0x7024`/assert (itu vonis g, bukan transport).
2. Konsumsi byte raw `0xC0`; kirim sync framed payload
   tepat 4 B. **Berhenti** bila `0xC0` tidak datang
   sebelum ±10 dtk (reset WDT = ulangi sesi, catat).
3. Env: magic + payload penuh `0x14`, log_channel 0/1,
   log_level >4, ufs_provision 0. Harapkan status 0.
   **Berhenti** pada status nonzero/hang >10 dtk.
4. Hw_init: magic + count + parameter len ≥ `0x20`
   penuh, atau count 0. Harapkan status 0. Seluruh
   tahap 2–4 + init harus selesai <±10 dtk dari jump;
   notify SYNC framed adalah bukti lolos jendela WDT
   dan registry. **Berhenti** bila notify tidak datang
   dan tidak ada reset (hang platform_init permanen).
5. Probe aman: major tak dikenal → satu status
   `0xC0010003`; devctrl tak dikenal → ack + status
   `0xC0010004`. Payload kode tepat 4 B. **Berhenti**
   bila jumlah paket beda dari §4 (host desync).
6. get_ram_info `0x4000C`: ack+ack+data `0x30`+status 0;
   dram_size terbaca 0 sebelum init_dram (brutal27 §4).
   Jangan sisipkan init_dram/sram/life_cycle sebelum
   ram_test — ketiganya risiko latch tanpa syarat.
7. ram_test `0xE0002` payload penuh `0x38`,
   start=size=0: ack+ack+log+status 0. Ini titik
   cache-off+MMU permanen (brutal27 §6). **Berhenti**
   pada status nonzero apa pun: sesi ter-latch, jangan
   lanjut boot_to, power-cycle donor untuk sesi baru.
8. Sesudah status 0 tahap 7, syarat sesi untuk boot_to
   terpenuhi dari sisi transport/dispatcher. Uji donor
   berhenti di sini; boot_to normal DA2 pasangan adalah
   uji terpisah, wrap di luar rancangan ini.

Uji latch/desync/short-read hanya sesudah urutan di atas
lolos, di donor, satu variabel per sesi, dengan
power-cycle antar sesi — ketiganya merusak sesi secara
desain (§5–§7).

## 9. Audit vs ledger

- **KONFIRMASI**: latch/framing ack brutal27, ram_test
  0/0 tanpa init_dram, cache-off permanen, WDT mati
  sesudah init DA1 (brutal17), header 12 B brutal9 §7,
  registry/handler brutal27/29.
- **BARU**: byte raw `0xC0` pra-sync; jendela WDT ±10
  dtk mencakup sync/env/hw (hang pra-registry pulih
  via reset, bukan mati total); magic persis
  `0xFEEEEEEF` + error `0xC0010005/6` + payload error
  tidak didrain; type header recv tidak diperiksa;
  log type-2 header 16 B + IRQ-mask log_channel bit1;
  short-read diterima semua handler + peta §5 +
  priming tanpa gain; major code pendek mengulang
  perintah sebelumnya; dispatcher keluar = main return
  ke pool literal; retry host = desync.
- **KOREKSI**: brutal19 alloc hw_init `0x40*len_byte`
  + payload pendek field nol → malloc(len_byte),
  memset len_byte, field luar payload heap sampah;
  brutal27 §1 "sesi salah tahap mati total" →
  pra-platform_init diselamatkan WDT (syarat rstmode).
- **TETAP HIDUP**: init platform/storage keadaan unit
  brick (hang sesudah WDT mati tidak terlihat offline),
  perilaku QMU gap/ROM brutal24, g signer, build DA
  unit vs acuan, rstmode unit, konsumen ufs_provision.

## 10. Pengecualian eksplisit (99%)

- Nol uji perangkat; urutan §8 syarat dari kode +
  rancangan uji donor, bukan bukti sesi unit brick
  pernah mencapai dispatcher.
- Isi ops di bawah handler (PMIC/baterai/USB speed/
  storage-ctrl/EMI) antarmuka+return saja; status
  persis life_cycle/init_dram di unit tidak diketahui.
- Perilaku USB host (short packet, ZLP, reset,
  re-enumerate switch_usb) dan QMU disconnect tidak
  diuji; yang dibuktikan hanya poll tanpa timeout dan
  return raw yang dibuang.
- Scan caller/literal linear; pemanggilan pointer ops
  di luar band handler tidak tertutup formal.
- Build DA1 unit bisa beda dari acuan `fd05df0a…`;
  semua offset/nilai milik build ini.

**Vonis akhir brutal31: gerbang sesi sebelum ram_test
0/0 → boot_to kini persis dan deterministik — konsumsi
`0xC0`, sync/env/hw penuh dan tepat dalam jendela WDT
±10 detik, log dimatikan dari kanal data, payload selalu
penuh kapasitas, jumlah ack/status dibaca persis §4,
tidak ada perintah berisiko latch sebelum ram_test, dan
tidak ada retry byte apa pun. Short-read dan probing
tidak memberi primitif; keduanya hanya cara merusak sesi
bila ceroboh. Kegagalan pra-platform_init pulih via WDT,
semua kegagalan sesudahnya permanen sampai power-cycle.
Sisa penentu jalur B tetap QMU gap/ROM dan g, ditambah
satu sisa sesi yang memang donor-only: init
platform/storage di keadaan unit brick.**
