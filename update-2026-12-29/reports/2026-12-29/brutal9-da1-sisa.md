# Brutal9 — DA1 wrap: gerbang sisa offline (29 Des 2026)

Offline read-only, HP tidak disentuh, tanpa PoC/payload siap pakai,
unit brick anonim. Binary `MT6833_2.bin` sha256
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`
(dihitung ulang run ini, cocok). DA1 file 0x39DC VA 0x200000 len
0x51A18; DA2 file 0x553F4 VA 0x40000000. Semua offset disassembly
Capstone sendiri run ini. Lanjut `brutal8-da1-wrap.md`; koreksi
framing §7. Chunk di bawah 0-based, chunk 0xFC00 dari buf
0x40000000, stream = (target−0x40000000) mod 2^32. Sisir 99%
sudut ini; pengecualian eksplisit §9.

**VONIS: kontrol bersih via fetch cache-clean hasil timpa
(brutal8 §4) sekarang jalur yang TIDAK mungkin, bukan penentu.
I-cache hampir pasti resident untuk seluruh loop recv (§1):
kode lama terus jalan sementara DMA menimpa memori. Konsekuensi
berbalik: loop justru bisa bertahan melewati timpa kode, dan
titik kontrol yang masuk akal pindah ke data — saved return
address di stack saat recv selesai, sebelum chunk flag/ctx
(§2–3). Itu pun bersyarat rantai panjang: DMA lolos DRAM
≥3GiB + BootROM/gap + chunk penyeberang 0xFFFFFFFF (§5), WDT
tidak memotong stream ±3GiB tanpa pet (§4), dan isi frame/flag
yang tertimpa tidak menderail loop (§3). Bila len diteruskan
melewati chunk flag/ctx/TTBR, crash/hang jauh lebih mungkin
daripada kontrol bersih. SHA bukan fixed-point murni: inti SHA
HW membaca alamat 64-bit, bukan alamat bungkus 32-bit (§6).
Keyakinan kontrol bersih keseluruhan tetap rendah, penilaian
±5–10% (turun dari 10–20% brutal8 karena jalur fetch gugur,
naik sebagian karena loop bertahan + return-address; angka
penilaian, bukan ukur). Sisa donor-only §9.**

## 1. I-cache: residensi loop recv/cache-clean

- SCTLR: crt0 0x20006C–74 `orr r0,#0x1800` (bit12 I-cache +
  bit11 branch-predict; bit0 M dan bit2 C tidak disentuh),
  syarat blx 0x204B98 @0x200060 yang isinya `movs r0,#1; bx lr`
  0x204B98–9A — selalu benar, I-cache selalu dinyalakan DA1.
  IRQ/FIQ dimask crt0 0x20000C–14 (`orr #0xC0`, msr cpsr);
  helper unmask 0x2000DC caller tunggal 0x21723E, bukan jalur
  recv. Selama recv tidak ada kode lain yang jalan selain
  closure di bawah — tidak ada tekanan eviksi dari IRQ/printf
  antar-chunk seperti diduga brutal8 §4.
- Ukuran cache TIDAK ada di binary. Sapu mcr/mrc p15 seluruh
  DA1 run ini: CLIDR/CCSIDR hanya dibaca helper set/way
  D-cache 0x200264/0x2002F0 (mrc p15,1,c0,c0,1 @0x200264;
  CSSELR p15,2 @0x20028C dengan InD=0; CCSIDR @0x200294) —
  geometri D ditanya ke HW saat runtime, nilai tidak tertanam.
  Nol baca CTR, nol query I-cache. Satu-satunya konstanta
  geometri: line 64B diasumsikan helper range (bic #0x3F,
  add #0x40 @0x2003AC–B4). Ukuran/associativity L1I = HW,
  pengecualian §9.
- Invalidasi I-cache: ICIALLU (mcr p15,0,c7,c5,0) tepat 3
  situs — cache-off 0x200200, cache-on 0x20024C, clean+inv
  0x20040C. Caller: cache-off hanya ram_test 0x233FF2;
  cache-on nol caller di sapu BL/BLX linear; 0x200400 caller
  klaster 0x204F0C–0x2058B8 (bukan recv). Nol ICIMVAU di
  seluruh DA1. Di closure recv (§4) nol ICIALLU. DCCIMVAC
  per chunk (0x2003B0) membersihkan D-cache atas buf, tidak
  menginvalidasi I-cache — baris instruksi lama tidak
  tersentuh DMA maupun clean.
- Working set panas per chunk: recv 0x237440–4CA (~0x90B),
  setup 0x235FE8–0x2360DE (~0xF6B), IRQ-status 0x235E60–F48
  (~0xE8B, hanya saat flag 0), start/status/actual/checksum
  0x235F88–0x235FE4, cache-clean 0x2003A8–3D0, memset
  0x200550. Total <1KiB, dipanggil ±50 ribu kali — jauh di
  bawah L1I berapa pun yang masuk akal untuk kelas SoC ini.
  Indeks set (line 64B): cache-clean 14, memset 21, recv 81,
  IRQ 121, start/actual/status 126, setup/checksum 127
  (indeks 128-set; pola sama 64/256-set). Maksimal 3 line
  berbagi satu set (126) — resident penuh bila associativity
  ≥3; bila 2-way, satu line set 126/127 bisa tereviksi tiap
  chunk dan fetch ulang dari memori tertimpa sesudah chunk
  #49968. Associativity tidak terbukti offline (§9), tapi
  cache-clean (set 14, sendirian) resident di semua skenario
  itu.
- Vonis §1: fetch byte host di cache-clean 0x2003A8 sesudah
  chunk #49964 praktis tidak terjadi. Kode lama jalan terus.
  Yang dibaca segar dari memori tertimpa adalah DATA: literal
  pool recv 0x237510 dimuat ulang tiap iterasi (ldr r3/r8/r7
  0x237460–6C), literal hash-ptr handler dimuat ulang tiap
  iterasi banding (0x2023DE), flag/ctx/stack (§3) — dengan
  catatan D-cache: crt0 tidak menyalakan C-bit, keadaan
  warisan preloader tidak terbukti; bila D-cache aktif dan
  line literal resident, bacaan data pun bisa stale.

## 2. Stack DA1: lokasi + isi frame recv

Top: sp=0x271000−0x10=0x270FF0 (literal 0x2000D0, crt0
0x200094–9C). Rantai frame terverifikasi run ini:

| Frame | Bukti | Ukuran |
|---|---|---|
| main 0x201700 | push {r3,r4,r5,lr} 0x201700 | 0x10 |
| dispatcher 0x2031FC | push {r4–r8,lr} 0x2031FC, sub #8, sub #0x80 0x203200–04; handler blx [r5+0xC] 0x2032B0, ctx literal 0x238E88 @pool 0x2032E8 | 0x98 |
| handler boot_to 0x20233C | push {r4–r7,lr} 0x20233C, sub #0x54 0x202340 | 0x68 |
| timing wrapper 0x204D30 | push {r4,r5,r6,lr} 0x204D30 (ctx [0]=0x204D31) | 0x10 |
| framing 0x20330C | push {r3–r8,sb,lr} 0x20330C, sub #0x80 0x203316 (§7) | 0xA0 |
| transport wrapper 0x237AF0 | push {r3,r4,r5,lr} 0x237AF2 | 0x10 |
| recv DMA 0x237440 | push {r3–r8,sb,lr} 0x237440, nol lokal | 0x20 |

Jumlah 0x1D0 → sp recv ≈0x270E20, saved LR recv di
sp+0x1C ≈0x270E3C, terdalam setup 0x235FE8 push 12 reg
(0x30) + checksum 0x235FC8 push {r4,lr} → ≈0x270DE8.
**Absolut bersyarat**: transport di bawah framing adalah
vtable runtime ([0x238E98+8] nol di image, diisi init) —
bila ada frame tambahan antara framing dan 0x237AF0, semua
absolut geser turun; ukuran frame di atas persis dari kode.

Isi yang menentukan:
- Recv: r4=sisa, r5=buf hidup di register, bukan stack.
  Saved r3–sb + LR hanya dibaca saat pop {…,pc} 0x23750A.
  Selama loop, stack tertimpa DMA tidak mengganggu loop:
  push/pop callee per chunk menulis segar lalu membaca
  tulisannya sendiri.
- Handler lokal (sp handler): +4 status, +8 len, +0xC
  outlen, +0x10 header 0x10 (len di +0x18, ldr 0x20236E),
  +0x20 hashbuf 0x30 (add r5,sp,#0x20 0x2023A0). Status
  [sp+4] menentukan lompat DA2 vs tolak (cmp/blt
  0x202446–4A) — tapi hanya tercapai bila return path utuh.
- Wrapper/framing/timing saved LR berurutan di atas frame
  recv; return berjenjang membaca semuanya.

## 3. Urutan timpa persis: kode → stack/BSS → ctx/TTBR/flag

| Chunk# | Buf | Isi tertimpa | Bacaan CPU berikutnya |
|---|---|---|---|
| 49932 | 0xFFFFD000–0xCC00 | menyeberang 0xFFFFFFFF, BootROM 0x0 @off 0x3000 | §5 |
| 49964 | 0x1F5000–0x204C00 | crt0, cache-clean 0x2003A8, memset 0x200550, handler, literal hash-ptr 0x2024C8 — sekaligus | chunk berikut: blx cache-clean + memset di setup, fetch I-cache lama (§1); literal pool handler baru dibaca sesudah recv |
| 49965–67 | 0x204C00–0x234000 | sisa kode tengah, tabel cmd 0x20A0D8, WDT pet 0x216414 | tidak dieksekusi selama recv |
| 49968 | 0x234000–0x243C00 | IRQ 0x235E60, setup 0x235FE8, recv 0x237440, literal pool 0x237510, hash const 0x23B740 | poll loop + iterasi berikut fetch I-cache lama; literal pool dibaca segar tiap iterasi (data) |
| 49969–70 | 0x243C00–0x263400 | akhir image 0x251920, gap | — |
| 49971 | 0x263400–0x273000 | BSS awal 0x270000, seluruh stack aktif §2, ctx 0x272D70 | loop tidak membaca saved frame; push callee segar. Return sesudah chunk ini = pop pc dari memori tertimpa |
| 49972 | 0x273000–0x282C00 | ctx 0x2735B4 (@off 0x5B4), tabel deskriptor USB 0x2736B4, tabel TTBR 0x273BC0 (@0xBC0), flag done 0x277230/status 0x277234/0x277238 (@0x4230) | **derail paling mungkin**: poll membaca flag done di tengah DMA chunk ini; iterasi berikut status gate cmp #1 0x237458 (≠1 → jatuh PIO 0x2374CC), ctx endpoint [0x2735B4+4] ldr 0x237474, deskriptor setup |

- TTBR: tabel 0x273BC0 hanya dibaca HW walker saat TLB
  miss. Blok 1GiB VA 0x0–0x3FFFFFFF (kode/stack/flag)
  translasinya hampir pasti resident TLB selama loop;
  buf DMA tidak lewat MMU CPU. Timpa TTBR karena itu
  kemungkinan inert selama recv — baru menentukan pada
  exception/VA blok baru sesudahnya. Syarat MMU aktif
  tetap ram_test pertama (brutal8 §2).
- BSS per chunk yang benar-benar dibaca: flag done
  [0x277230] poll 0x23749E, flag [0x277238] cmp #1
  0x2374AC, status [0x277234] gate 0x235FBC, ctx
  [0x2735B4+4], deskriptor 0x2736B4. Semuanya di chunk
  #49972, sesudah stack. Jendela bersih (secara urutan)
  adalah len berhenti sesudah #49971 sebelum #49972
  menderail — di luar itu crash/hang dominan.
- Nilai tertimpa adalah pilihan host, jadi timpa ≠ otomatis
  rusak untuk lokasi bernilai diketahui (literal, TTBR,
  flag); yang tidak diketahui offline adalah nilai dinamis
  (deskriptor USB, ctx runtime, saved register dispatcher)
  dan timing tulis DMA di dalam chunk flag. Itu gerbang
  isi, bukan gerbang urutan — urutan di atas persis.

## 4. WDT pet di jalur recv: TIDAK ADA

- Fungsi pet teridentifikasi: 0x216414 `str 0x1971 →
  [0x10007008]` (WDT_RESTART, literal pool 0x216420).
  Caller BL tunggal di seluruh DA1: 0x22EEF0, di loop
  training EMI/DDR 0x22EEC8. Nol pointer 0x216415 di image.
- Keluarga WDT lain: mode toggle 0x2161AC (tulis
  [0x10007000] key 0x22000000 ±bit5), disable 0x2163F8
  (bic #1 [0x10007000]), config/reset 0x2162A8 (float
  detik, hang-loop str 0x1209 @0x21637E), wrapper 0x216428
  hanya via pointer tabel 0x238F60.
- Closure recv lengkap run ini: stub 0x235DD0 (bx lr),
  status 0x235FBC, setup 0x235FE8 (→cache-clean, memset,
  checksum 0x235FC8), cache-clean 0x2003A8, start
  0x235FA8, IRQ-status 0x235E60 (nol call), actual
  0x235F88. Nol pet, nol tulis 0x10007xxx, nol timeout
  counter. Framing/timing wrapper juga nol pet (timer
  baca 0x20A498 saja).
- Vonis: stream ±3GiB (≈1,3–1,8 mnt HS, hitungan brutal8)
  berjalan tanpa pet DA1. Apakah WDT aktif dari
  preloader/DA1-init dan periodenya: tidak terbukti dari
  binary ini (disable/config via vtable runtime) —
  donor-only. Bila WDT aktif < durasi stream, wrap mati
  di tengah DRAM sebelum 0x0.

## 5. Chunk menyeberang 0xFFFFFFFF

- Tepat satu chunk: #49932 buf 0xFFFFD000 len 0xFC00,
  0x3000 byte sebelum batas, 0xCC00 sesudahnya ke
  0x0–0xCC00 (BootROM). Ini juga chunk pertama menyentuh
  BootROM — dua gerbang brutal8 menyatu di sini.
- Cache-clean chunk ini: r2=buf+len membungkus 0xCC00,
  r0=0xFFFFD000; loop do-while 0x2003B0–BC menjalankan
  DCCIMVAC tepat 1 line lalu blo gagal. Bukan fault;
  sisa chunk tidak di-clean (relevan hanya bila D-cache
  aktif warisan).
- Deskriptor setup: buf str [desc+8] 0x236076, count
  strh [desc+0xC] 0x23607A — alamat 32-bit penuh, count
  16-bit. Perilaku counter DMA di batas: HW, tiga cabang
  yang bisa dibedakan offline dari sisi software:
  (a) wrap internal → chunk selesai, loop lanjut normal;
  (b) berhenti di batas dengan done + actual parsial
  (ldrh [ep+0xC] 0x235F9E) → software pulih sendiri:
  sisa−=aktual, buf+=aktual membungkus 0x2374C6–C8,
  chunk berikut setup di buf terbungkus. Parsial bukan
  fatal di kode ini; (c) bus-error/hang tanpa done →
  poll selamanya (nol timeout, §4), atau actual=0
  berulang → setup chunk sama selamanya. Cabang mana
  yang nyata = donor-only.
- Aktual > chunk tidak dicek (sisa underflow, brutal8
  §1) — kepercayaan HW, bukan host langsung.

## 6. Hash konstan 0x23B740: bukan fixed-point murni

- Isi 0x23B740 (32B): `d9556aff…99 65f801`. Terverifikasi
  hitung run ini: = SHA256(DA2[:0x66F5C]) persis (DA2
  file len 0x6705C, 0x100 trailer di luar hash). Bukan
  SHA256 DA2 utuh (`484627c1…`).
- Banding handler: outlen ditulis wrapper SHA 0x237FA4
  (`movs r3,#0x20; str [r4]` 0x237FAC–AE), loop banding
  0x2023DA–E8 sepanjang outlen, literal ptr 0x2024C8
  dimuat ulang tiap iterasi 0x2023DE. Hash const dan
  literalnya sama-sama tertimpa sebelum SHA bisa jalan
  (chunk #49968 dan #49964).
- Inti SHA bukan CPU: 0x237F28 → update 0x2382A0
  memperlakukan pointer sebagai 64-bit (vdup/vshr
  0x2382AC–B0), chunk maks 0xFFFFF0 (literal pool
  0x23832C), pointer += 0xFFFFF0 64-bit (vadd 0x2382F0,
  konstanta pool 0x238320), submit HW-crypto 0x23870C →
  0x238510 dengan bit alamat tinggi dikemas deskriptor
  (orr r3,r8,lsl #16 0x2385B8). Translasi VA→PA identitas
  0x238388 (strd r0,r1,[r2]).
- Konsekuensi: byte yang di-hash untuk offset stream
  >0xC0000000 adalah alamat fisik 64-bit
  0x1_00000000+, BUKAN byte bungkus di 0x0+/DA1 yang
  ditulis DMA. Persamaan fixed-point (digest tertanam di
  dalam data yang di-hash) hanya berlaku bila decode
  fisik meng-alias 0x1_0023B740 kembali ke 0x23B740 —
  tidak terbukti. Tanpa alias: yang dihadapi preimage
  terhadap byte fisik tak dikenal/tak terkontrol di atas
  4GiB, bukan fixed-point yang bisa diselesaikan offline.
  Dengan alias persis: fixed-point SHA-256 penuh,
  infeasible. Dua-duanya mati sebagai jalur lolos SHA
  yang bersih; SHA hanya relevan bila return path §2
  utuh, yang urutan §3 tunjukkan bukan keadaan default.

## 7. Koreksi framing (audit vs brutal8)

Brutal8 §1 menyederhanakan len: recv handler bukan
langsung DMA. Framing 0x20330C membaca header paket 12B
dulu (blx [r6+8] 0x203334), cek magic [r5] 0x203336–3C,
banding *len_ptr vs header[8] 0x20334A–52 (len < payload
→ error), *len_ptr = header[8] 0x203360, baru recv payload
0x203364–68. Jadi len DMA efektif boot_to = field payload
header paket kedua; len dari payload pertama hanya
kapasitas cek. Tetap host-controlled 32-bit, tetap nol
clamp terhadap DRAM/DA1 — vonis wrap brutal8 tidak
berubah, mekanismenya lebih persis. SHA len = len efektif
yang sama ([sp+8] handler).

## 8. Vonis kontrol bersih vs crash

- Urutan gerbang yang masih menentukan, persis:
  (1) decode DRAM ≥3GiB + DMA BootROM/gap + cabang chunk
  #49932 (§5); (2) WDT/sesi tanpa pet (§4); (3) I-cache
  resident — sekarang penolong loop, bukan penghalang,
  kecuali associativity 2-way (§1); (4) isi dinamis
  chunk #49972 flag/ctx/deskriptor (§3); (5) return path
  stack (§2). SHA/hash (§6) di belakang semuanya.
- Crash/hang adalah hasil default bila stream diteruskan
  jauh: derail flag/status di #49972, pop pc tak terkendali
  di return, atau hang poll tanpa timeout. Kontrol bersih
  mensyaratkan semua gerbang di atas lolos sekaligus dan
  len berhenti di jendela §3 — mungkin secara urutan kode,
  tidak terbukti di HW mana pun.
- Keyakinan: kode/urutan/frame tinggi; I-cache resident
  cache-clean tinggi, seluruh closure sedang-tinggi
  (associativity); kontrol bersih keseluruhan ±5–10%
  penilaian. Probabilitas unbrick gratis keseluruhan
  tidak digeser hanya dari offline ini.

## 9. Pengecualian eksplisit (tidak diklaim)

- Decode DRAM fisik ≥3GiB, alias di atas ukuran fisik,
  DMA tulis BootROM 0x0 + gap 0x120000–0x200000, cabang
  HW chunk #49932 — donor-only.
- Ukuran/associativity L1I, keadaan D-cache/MMU/VBAR/WDT
  warisan preloader, periode WDT bila aktif — tidak ada
  di binary ini.
- Absolut stack bersyarat frame transport runtime (§2);
  nilai dinamis ctx/deskriptor/saved-register dan timing
  tulis DMA dalam chunk flag tidak diketahui offline.
- Perilaku HW-crypto SHA di alamat fisik >4GiB (alias vs
  fault vs baca DRAM lain) tidak terbukti.
- Sapu caller linear bisa melewatkan caller via vtable
  runtime; build unit brick bisa beda dari acuan.
- Nol uji perangkat/payload. Diskriminator donor termurah
  tetap ledger lama — keputusan user, jangan unit
  brick/HP satu-satunya.
