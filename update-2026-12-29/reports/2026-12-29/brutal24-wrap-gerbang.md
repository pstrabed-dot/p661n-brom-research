# Brutal24-A — DA1 wrap: gerbang sisa decode DRAM / DMA gap / chunk penyeberang / I-cache (30 Des 2026)

Offline read-only, HP tidak disentuh, tanpa PoC/payload/prosedur
eksekusi, unit brick anonim. Binary `MT6833_2.bin` sha256
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`
(dihitung ulang run ini, cocok, 771.152 B). DA1 file `0x39DC`
VA `0x200000` len `0x51A18`. Acuan dibaca ulang: brutal8-da1-wrap,
brutal9-da1-sisa, brutal17-wdt, brutal23-rs4-mt6768 (+brutal7-sisa
§2 peta mblock, fuzz-da1 handler). Semua offset disassembly
Capstone sendiri run ini. Sisir tuntas sudut offline ini;
pengecualian eksplisit §7.

**VONIS: dari empat gerbang sisa, dua tertutup offline dan satu
menyatu ke gerbang keempat yang memang donor-only.
(1) Decode DRAM TERTUTUP bersyarat varian: semua varian P661N
RAM ≥4 GiB, jadi `0x40000000–0xFFFFFFFF` seluruhnya DRAM sah
(§2). (2) I-cache TERTUTUP sebagai ketidakpastian: L1I A55/A76
sama-sama 4-way/64B (TRM Arm), closure recv maks 1 line/set di
semua ukuran yang mungkin — resident penuh bila I-cache nyala;
dan rezimnya bisa dipilih host lewat perintah DA1 normal
`ctrl_ram_test` yang mematikan I+D-cache permanen, sehingga
fetch sesudah timpa kode membaca byte segar dari SRAM (§5).
Ini membalik vonis brutal9 §1/§8 yang menutup jalur fetch.
(3) Chunk penyeberang `0xFFFFFFFF` MENYATU ke gerbang DMA gap
dan cabang counter-lebarnya jinak (§4). (4) Satu-satunya
gerbang HW yang tersisa: perilaku QMU USB saat menulis ke
BootROM/gap tak-terpetakan (±32 chunk paparan) — selesai
dengan done+actual, atau hang tanpa done (§3). Sisi software
sudah tuntas: tidak ada timeout, tidak ada cek error, actual
parsial pulih sendiri. Keyakinan kontrol bersih naik ke
penilaian ±15–30% (dari ±5–10% brutal9; angka penilaian, bukan
ukur) — seluruhnya kini bertumpu pada satu perilaku HW yang
tidak ada di binary maupun datasheet publik. Probabilitas
unbrick gratis keseluruhan tidak digeser tanpa donor.**

## 1. Fondasi terkonfirmasi ulang (ringkas, bukan temuan)

`cmd_boot_to` handler `0x20233C`: len host `[sp+0x18]`
`0x20236E`, tujuan tetap `0x40000000` `0x202370`, recv vtable
`0x202378–7A`, nol clamp. Recv DMA `0x237440`: chunk
`min(sisa,0xFC00)` `0x237462–70`, setup `0x235FE8`, cache-clean
`blx 0x2003A8(buf,chunk)` `0x23748C–92` sebelum start
`0x235FA8`, poll done `[0x277230]` `0x23749E–A6`, handler
status `0x235E60`, actual `0x235F88`, `sisa-=actual; buf+=actual`
32-bit membungkus `0x2374C6–C8`. SHA sesudah recv selesai,
hash tertanam `0x23B740` — di belakang semua gerbang di bawah
(brutal8 §4, brutal9 §6, tidak berubah). WDT mati di init DA1
(brutal17) — daftar gerbang brutal23 §5 butir 5 yang masih
menyebut "WDT tanpa pet" **basi**, dicoret.

## 2. Gerbang decode DRAM ≥3 GiB: TERTUTUP bersyarat varian

- Syarat persisnya (brutal7-sisa §2a): stream dari basis
  `0x40000000` harus melewati 3 GiB DRAM sebelum buf membungkus
  ke `0x0`. Jadi yang dibutuhkan hanya: DRAM fisik ≥3 GiB
  terpetakan kontigu mulai `0x40000000`.
- Basis DRAM `0x40000000` bukan asumsi: tujuan tetap boot_to
  dan alamat muat DA2 di kontainer yang sama, `dram buf`
  mblock preloader `0x48F00000`, LK `0x48200000` (brutal7-sisa
  §2), string DA1 `dram_baseaddress: 0x%llx, size: 0x%llx`
  `0x23C6F8`/`0x241048` (base+size 64-bit, konsisten DRAM
  melewati 4 GiB alamat fisik).
- Ukuran: varian P661N yang terdaftar publik 4/6 GiB (sebagian
  katalog menyebut 8 GiB); tidak ada varian <4 GiB. MT6833
  sendiri mendukung LPDDR4X s.d. 12 GB (datasheet publik §8).
  Maka untuk **setiap** varian P661N: `0x40000000–0xFFFFFFFF`
  = 3 GiB pertama DRAM, seluruhnya sel DRAM sah. Carveout
  (ATF/modem/dll) tetap sel DRAM — reservasi software, bukan
  lubang decode; nol bukti SMMU/MPU di jalur QMU DA1.
- Yang tidak lagi relevan: alias di atas ukuran fisik, RAM
  <3 GiB, fault di tengah DRAM. Sisa 1%: EMI unit brick dalam
  keadaan rusak/partial-self-refresh sehingga decode tidak
  normal — itu keadaan unit, bukan gerbang desain; dan build
  DA unit bisa beda dari acuan (§7).
- **Nilai: tertutup, keyakinan tinggi, bersyarat hanya pada
  varian RAM ≥4 GiB yang memang semua varian model ini.**

## 3. Gerbang DMA BootROM/gap: sisi software tuntas, HW donor-only

### 3.1 Mesin DMA teridentifikasi: QMU USB, bukan DMA generik

- Setup `0x235FE8`: ring descriptor per-endpoint stride
  `0x28`, basis `0x2736B4` (literal pool `0x2360E4`), descriptor
  `0x10` B: byte0 flag/checksum (checksum `0x235FC8`, flag
  `orn #0x7F` lalu `orr #1` `0x2360BA–D4`), next `+4`, data
  ptr `+8` (`str r8,[r6,#8]` `0x236076`), count RX `+0xC`
  (`strh r7,[r6,#0xC]` `0x23607A`), count TX `+2`. Bentuk ini
  GPD (general packet descriptor) QMU MediaTek: flag/checksum,
  next, data, len — sama kelas dengan `qmu_gpd` di driver
  publik mtu3 (flag HWO/IOC, chksum, buf_len, next, data,
  data_len; §8).
- Start `0x235FA8`: tulis `2` ke `0x11200800+ep*16` (RX) /
  `0x112009F0+ep*16` (TX) — register start QMU di blok USB
  `0x11200000`. Status IRQ `0x11200C00`, mask `0x11200C04`,
  register QMU lain `0x11200C60–0x11200CC4` (literal pool
  handler `0x235F4C–0x235F86`). USB2.0 OTG per datasheet —
  ini MUSB+QMU, bukan DWC3/MTU3, tapi lineage QMU/GPD sama.
- Konsekuensi penting: QMU **sudah terbukti** mengakses SRAM
  cache-share `0x200000+0x80000` — ia membaca descriptor di
  BSS `0x2736B4` dan menulis balik actual ke descriptor `+0xC`
  (dibaca `ldrh [desc+0xC]` `0x235F9E`). Jadi wilayah kode/BSS
  DA1 bukan wilayah terlarang bagi master DMA ini; yang belum
  terbukti hanya wilayah tanpa slave / ROM di bawahnya.

### 3.2 Peta paparan persis (chunk `0xFC00`, 0-based)

Peta mblock preloader (brutal7-sisa §2): `sram`
`0x100000+0x20000`, `cache share` `0x200000+0x80000`. BootROM
di `0x0` (ukuran persis MT6833 tidak ada di bahan; MT68xx
tetangga 128 KiB di katalog publik, §8 — tidak diklaim).

| Chunk# | Buf | Wilayah |
|---|---|---|
| 49932 | `0xFFFFD000–0xCC00` | ekor DRAM → menyeberang → BootROM/gap (§4) |
| 49933–49947 | `0xCC00–0xF9000` | BootROM + gap `0x20000–0x100000` |
| 49948 | `0xF9000–0x108C00` | gap, lalu SRAM `0x100000` @off `0x7000` (heap arena `0x101000`) |
| 49949 | `0x108C00–0x118800` | SRAM, ekor gap `0x120000` |
| 49950–49963 | `0x118800–0x1F5000` | gap `0x120000–0x200000` (896 KiB) |
| 49964 | `0x1F5000–0x204C00` | gap, lalu kode DA1 `0x200000` @off `0xB000` |
| 49965–49970 | `0x204C00–0x263400` | kode DA1 (recv-loop+pool `0x237440` di 49968) |
| 49971 | `0x263400–0x273000` | BSS + stack aktif |
| 49972 | `0x273000–0x282C00` | ctx/deskriptor/TTBR/flag — derail bila diteruskan |

Jadi paparan wilayah ROM/tanpa-slave = ±32 chunk berurutan,
bukan satu chunk. Heap arena tertimpa di 49948 tidak mengganggu
loop (closure recv nol malloc); descriptor ring di BSS, bukan
heap.

### 3.3 Sisi software: tidak ada jalan keluar selain done

- Handler status `0x235E60`: spin sampai `[0x11200C00]`
  nonzero `0x235E62–68`, W1C, AND mask `[0x11200C04]`
  `0x235E6A–70`. Done diset bila bit status ∈ {0,1,2,3,8,9,10,11}
  (`tst` `0x235E74–AC`; bit9 via `lsls #0x16`+`movmi`, bit8 via
  `ubfx` bila bit9=0). Bit 25 → flag disconnect `[0x277238]`;
  bit 27–31 → bersihkan mask QMU `0x11200C60–CC4`. Bila tidak
  ada bit done: **loop balik spin** `0x235F40–42` — interrupt
  error-saja ditelan lalu menunggu interrupt berikutnya.
- Nol timeout di handler maupun poll loop; nol cek error di
  recv; actual tidak dicek terhadap chunk. Tiga cabang HW dan
  akibat software-nya sudah persis:
  (a) QMU menyelesaikan GPD (done + actual=chunk) walau tulis
  bus-nya error/dibuang → loop lanjut normal, gerbang lolos.
  (b) QMU berhenti di tengah dengan done + actual parsial →
  software pulih sendiri (`buf+=actual` membungkus), chunk
  berikut setup di alamat terbungkus; host harus terus
  memasok byte, tapi loop tidak mati.
  (c) QMU berhenti tanpa done (queue halt, error IRQ di luar
  bit done, atau interconnect tanpa default-slave sehingga
  transaksi tidak pernah dijawab) → spin selamanya, WDT mati
  (brutal17) jadi tidak ada reset penyelamat. Ini satu-satunya
  cabang fatal.
- Cache-clean CPU per chunk atas buf gap/BootROM mendahului
  DMA tiap chunk: `DCCIMVAC` `0x2003B0` per 64B. Baris D-cache
  untuk alamat buf tidak pernah dimuat CPU (CPU tidak membaca
  buf), jadi operasi ini miss di semua chunk; perilaku
  arsitektur umum A55: maintenance-by-VA yang miss tidak
  mengeluarkan transaksi bus. Bila MMU aktif (rezim §5B) peta
  DA1 memetakan seluruh 0–4 GiB RW (brutal8 §2) sehingga tidak
  ada fault translasi. Sub-gerbang ini dinilai jinak, tapi
  tidak terbukti di silikon MT6833 (§7).

### 3.4 Yang tidak bisa diputuskan offline

Apakah BRESP `DECERR/SLVERR` dari default-slave/ROM
menghentikan queue QMU MT6833. Prinsip AXI umum: alamat tanpa
slave dijawab DECERR oleh default slave interconnect (bukan
hang), dan tulis posted bisa dibuang (§8) — tapi itu prinsip
umum, bukan bukti MT6833. Driver QMU publik (mtu3) hanya
mendokumentasikan interrupt error len/checksum/ZLP GPD, nol
interrupt bus-error — konsisten dengan dua-duanya: BRESP
diabaikan QMU (cabang a), atau halt senyap (cabang c). Nol
string/handling bus-error di jalur USB DA1 (sapu string run
ini: hanya `dl_usb.c`/`dl_usb_drv.c` lineage, tanpa pesan
error DMA). **Nilai: gerbang tunggal tersisa, murni donor;
keyakinan cabang mana yang nyata tidak bisa diberi angka dari
bahan offline — penilaian keseluruhan di kepala laporan
mengasumsikan cabang (a)/(b) tidak mustahil, bukan terbukti.**

## 4. Chunk penyeberang `0xFFFFFFFF`: menyatu ke §3, cabang lebar jinak

- Tepat satu chunk: #49932 buf `0xFFFFD000` len `0xFC00`,
  `0x3000` B sebelum batas, `0xCC00` B sesudahnya. Descriptor
  data ptr 32-bit penuh, count 16-bit — tidak ada field
  alamat-tinggi di GPD.
- Cache-clean chunk ini: `r2=buf+len` membungkus `0xCC00`,
  loop `0x2003B0–BC` menjalankan tepat 1 line lalu `blo`
  gagal (brutal9 §5 terkonfirmasi) — bukan fault.
- Burst AXI tidak boleh menyeberang 4 KiB, jadi QMU memang
  sudah memecah chunk `0xFC00` per ≤4 KiB di semua chunk;
  batas 4 GiB adalah satu batas 4 KiB biasa di antaranya.
  Yang membedakan hanya adder alamat internal QMU:
  (i) 32-bit membungkus → ekor chunk ke `0x0–0xCC00`
  BootROM/gap = persis gerbang §3, tidak ada gerbang tambahan.
  (ii) counter >32-bit zero-extended → ekor ke alamat fisik
  `0x1_00000000–0x1_0000CC00` = DRAM offset 3 GiB (sah untuk
  RAM ≥4 GiB, §2), lalu chunk berikut software `buf` sudah
  membungkus 32-bit ke `0xCC00` dan berjalan normal — cabang
  ini **jinak**, hanya `0xCC00` B mendarat di DRAM bukan ROM.
  (iii) halt di batas tanpa done → cabang fatal §3.3(c),
  sama persis dengan halt di gap.
- **Nilai: bukan gerbang mandiri. Ia lolos persis bila §3
  lolos, dan pada cabang counter-lebar ia lolos bahkan tanpa
  §3 untuk chunk ini saja (chunk 49933 dst tetap §3).**

## 5. I-cache: tertutup dua arah — resident bila nyala, segar bila dimatikan ram_test

### 5.1 Associativity/ukuran: TRM menutup yang brutal9 sisakan

- MT6833 = 2× Cortex-A76 + 6× Cortex-A55 (datasheet §8;
  L1I A76 64 KB, A55 32 KB per salinan datasheet yang sama).
- TRM Arm: L1I A55 **4-way set-associative**, line 64B, ukuran
  konfigurasi 16/32/64 KB; L1I A76 **64 KB, 4-way**, line 64B
  (§8). Core mana yang menjalankan DA1 tidak menentukan:
  dua-duanya 4-way.
- Closure fetch per chunk dihitung ulang run ini (line 64B):
  stub `0x235DD0`, IRQ `0x235E60–0x235F48`, actual/start/
  status/checksum `0x235F88–0x235FE4`, setup
  `0x235FE8–0x2360DE`+veneer, cache-clean `0x2003A8–0x2003D0`,
  memset jalur len-`0x10` `0x200550–0x2005B8`, recv
  `0x237440–0x23750A` = **20 line, 1.280 B**. Tabrakan set:
  maks **1 line/set** untuk 64 set (16 KB), 128 set (32 KB),
  maupun 256 set (64 KB); dengan +1 line prefetch sesudah tiap
  fungsi pun maks 2/set pada 64 set, 1/set lainnya. Jauh di
  bawah 4 way — tidak ada eviksi antar-line closure, IRQ/FIQ
  dimask crt0 `0x20000C–14`, nol `ICIALLU`/`ICIMVAU` di closure
  (sapu brutal9 §1 terkonfirmasi: ICIALLU hanya
  `0x200200/0x20024C/0x20040C`, nol caller recv).
- Koreksi brutal9 §1: hitungan "maks 3 line berbagi set 126"
  menghitung indeks fungsi, bukan line; enumerasi line penuh
  menunjukkan nol tabrakan. Vonis arahnya sama, lebih kuat:
  **bila I-cache nyala, fetch byte host di cache-clean/recv
  sesudah chunk 49964/49968 praktis tidak terjadi** — kode lama
  resident, yang dibaca segar hanya data (literal pool, flag,
  stack), titik kontrol rezim ini tetap saved-LR stack sesudah
  chunk 49971 sebelum derail 49972 (brutal9 §2–3, tidak berubah).

### 5.2 Rezim kedua yang brutal8/9 lewatkan: ram_test mematikan I-cache permanen

- Cache-off `0x2001B0`: arg bit1 → D-cache dimatikan
  (SCTLR.C dibersihkan `0x2001D4–D8`) + clean/invalidate
  set/way; arg bit0 → I-cache dimatikan (SCTLR.I dibersihkan
  `0x2001F4–F8`); selalu `ICIALLU` `0x200200`. Cache-on
  `0x20020C` **nol caller** di seluruh DA1 (sapu BL/BLX run
  ini). Jadi sekali mati, I+D-cache tidak pernah dinyalakan
  lagi oleh DA1.
- Satu-satunya caller cache-off: ram_test impl `0x233FA4`
  @`0x233FF2` dengan arg `3` (I+D mati), lalu MMU init
  `0x201250` + enable `0x201290`, flag sekali `0x23A174`
  dibersihkan. Urutan ini hanya pada ram_test **pertama** dan
  hanya sesudah validasi range lolos (`0x233FB4–FD6`: start/size
  64-bit terhadap dram_size `[0x271140+0x28]`).
- ram_test terjangkau sebagai perintah DA1 normal:
  devctrl `0xE0002` → handler `ctrl_ram_test` `0x202D78`
  (recv struct `0x38`, start `[sp+0x18]`, size `[sp+0x20]`,
  ops EMI `0x238F70+0x10` = `0x233FA5` @`0x202E20–2A`), nol cek
  auth di handler — DA1 memang tahap pra-SLA. Range kecil/nol
  lolos validasi (size=0: pattern loop langsung keluar,
  fuzz-da1; start=size=0 lolos bahkan bila dram_size belum
  terisi, dari aritmetika cmp `0x233FB8–FD6`).
- Konsekuensi rezim ini (sebut rezim B; tanpa ram_test =
  rezim A §5.1): I-cache mati → fetch membaca SRAM segar;
  D-cache mati → flag/literal/stack dibaca segar; MMU nyala
  dengan peta identitas penuh 0–4 GiB RW+exec (brutal8 §2) →
  tidak ada fault translasi di cache-clean maupun fetch.
  Titik fetch host pertama secara urutan kode: setup chunk
  49965 memanggil cache-clean `0x2003A8` (sudah tertimpa chunk
  49964) dari `0x23606E–72` — sebelum DMA 49965 mulai, jauh
  sebelum stack (49971) dan flag/ctx (49972) tertimpa.
  Mode fetch ARM (blx alamat genap). Isi byte di titik itu
  urusan payload — **tidak dirancang di laporan ini**.
- L2 tidak menyelamatkan kode lama di rezim B: `DCCIMVAC`
  per chunk atas buf chunk 49964 (`0x1F5000–0x204C00`)
  membersihkan+menginvalidasi line L1D/L2 wilayah kode
  **sebelum** DMA menimpanya, jadi salinan basi L2 untuk line
  cache-clean sudah dibuang sebelum fetch pertama. (Prinsip
  maintenance-by-VA ke PoC; SCTLR.C=0 tidak meniadakan operasi
  maintenance. Label: arsitektur umum Arm, bukan ukur MT6833.)
- Syarat rezim B yang tersisa: dispatcher menerima devctrl
  sebelum boot_to dalam sesi yang sama (urutan perintah normal
  DA1; tidak ada gerbang state yang terlihat di dispatcher
  devctrl `0x203154` maupun handler), dan cache-off tidak
  di-reset oleh init_dram/boot_to sesudahnya (nol caller
  cache-on membuktikan sisi DA1; sisi preloader tidak relevan
  sesudah DA1 jalan).

### 5.3 Nilai gerbang I-cache

**Tertutup sebagai ketidakpastian.** Dua rezim sama-sama
deterministik dari kode: A = resident penuh, kontrol via
stack; B = fetch segar, kontrol via panggilan cache-clean
chunk 49965. Yang dipilih rezim mana adalah urutan perintah
host, bukan keberuntungan residensi. Ini membalik framing
brutal9 §8 ("fetch cache-clean tidak mungkin, kontrol pindah
ke data") menjadi: fetch tidak mungkin **di rezim A saja**;
rezim B mengembalikan jalur fetch brutal8 dengan syarat yang
sekarang persis dan terjangkau perintah normal.

## 6. Audit vs ledger

- **KONFIRMASI**: boot_to tanpa clamp, chunk `0xFC00`,
  cache-clean per chunk, urutan timpa 49932→49972, SHA di
  belakang, WDT mati (brutal17), peta wrap generik lineage
  (brutal23 §5 — nomor chunk sama, jadi analisis ini berlaku
  kelas yang sama untuk DA1 MT6768, kecuali rezim B perlu cek
  caller cache-on di binary itu, tidak diaudit run ini).
- **BARU**: decode DRAM tertutup oleh varian RAM ≥4 GiB (§2);
  mesin DMA = QMU/GPD teridentifikasi + QMU terbukti akses
  SRAM cache-share via descriptor writeback (§3.1); peta
  paparan gap ±32 chunk persis (§3.2); bit done handler
  terdecode {0,1,2,3,8,9,10,11} + interrupt error-saja ditelan
  (§3.3); cabang counter-lebar chunk penyeberang jinak (§4);
  associativity 4-way dari TRM + enumerasi line maks 1/set
  (§5.1); rezim ram_test mematikan I+D permanen, cache-on nol
  caller, titik fetch chunk 49965 (§5.2).
- **GUGUR/dikoreksi**: "decode DRAM ≥3 GiB donor-only"
  (brutal8/9/23) → tertutup bersyarat varian; "associativity
  tidak terbukti" (brutal9 §1/§9) → 4-way kedua core;
  "fetch cache-clean praktis tidak terjadi" sebagai vonis
  tunggal (brutal9) → hanya rezim A; "WDT tanpa pet" di daftar
  gerbang brutal23 §5 → basi sejak brutal17; "chunk
  penyeberang gerbang mandiri" → menyatu §3.
- **TETAP HIDUP**: perilaku QMU/interconnect pada tulis
  BootROM/gap (§3.4) — satu-satunya penentu HW; isi dinamis
  chunk 49972 hanya menentukan rezim A bila stream diteruskan
  sejauh itu; SHA tetap di belakang semuanya.

## 7. Pengecualian eksplisit (tidak diklaim)

- Perilaku BRESP/DECERR QMU MT6833, ukuran BootROM persis,
  ada/tidaknya default-slave OKAY-discard, lebar counter
  alamat internal QMU — tidak ada di binary, tidak ditemukan
  di datasheet/driver publik yang disapu run ini.
- `DCCIMVAC` miss atas gap dan maintenance L2 saat D-cache
  mati dinilai dari prinsip arsitektur Arm umum, bukan ukur
  silikon MT6833.
- Urutan sesi persis (devctrl sebelum boot_to diterima
  dispatcher dalam keadaan unit brick, dram_size terisi,
  init_dram sudah/belum) tidak diuji perangkat; yang dibuktikan
  hanya tidak ada gerbang auth/state yang terlihat di kode
  handler+dispatcher devctrl.
- Varian RAM P661N dari katalog publik, bukan data unit brick
  anonim; build DA1 unit bisa beda dari acuan `fd05df0a…`.
- Nol uji perangkat, nol PoC/payload, nol prosedur host.
  Diskriminator donor yang menentukan tinggal satu pertanyaan
  HW §3.4 (done vs hang pada chunk wilayah gap) — keputusan
  dan eksekusi di tangan pemilik, jangan unit brick/HP satu-satunya.

## 8. Sumber publik (diakses 30 Des 2026)

- TRM Cortex-A55, L1 4-way/64B, ukuran 16/32/64 KB:
  https://developer.arm.com/documentation/100442/0200/Functional-description/L1-memory-system/About-the-L1-memory-system
- TRM Cortex-A76, L1I 64 KB 4-way/64B:
  https://developer.arm.com/documentation/100798/0401/Technical-overview/Components/Instruction-fetch
- Datasheet MT6833 (salinan sekunder; 2×A76 L1I 64 KB,
  6×A55 L1I 32 KB, LPDDR4X s.d. 12 GB, USB2.0 OTG):
  https://edaltech.com/news/technical-blog/ftfoemtgfm58113ydaiktssiafemeshttm.html
- Varian RAM P661N 4/6 GiB (katalog spesifikasi):
  https://www.cashify.in/compare/itel-p55-5g-vs-poco-m6
- GPD QMU MediaTek (flag/chksum/buf_len/next/data/data_len,
  error IRQ len/cs/zlp) di driver publik mtu3:
  https://git.gitlab.arm.com/arm-reference-solutions/u-boot/-/blame/6f617d86185b85cdfb3cb8b9ef629b5b22f69789/drivers/usb/mtu3/mtu3_qmu.c
- Prinsip AXI DECERR/default-slave (umum, bukan MT6833):
  https://www.vlsimentor.com/axi/bresp-rresp-errors
- BootROM MT68xx tetangga 128 KiB (konteks, bukan MT6833):
  https://github.com/Zenofex/SoC-BootROMs

**Vonis akhir brutal24-A: gerbang wrap DA1 menyusut dari empat
menjadi satu. Decode DRAM tertutup oleh varian RAM, I-cache
tertutup dua arah (resident 4-way bila nyala; fetch segar bila
ram_test mematikan cache lebih dulu), chunk penyeberang
menyatu ke gerbang gap. Satu-satunya yang menentukan dan hanya
donor yang bisa memutuskan: apakah QMU MT6833 menyelesaikan
tulis ke BootROM/gap dengan done+actual atau hang tanpa done.
Sisi software untuk kedua cabang sudah persis; tidak ada
gerbang offline lain yang tersisa untuk digali dari binary ini.**
