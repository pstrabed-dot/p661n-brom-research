# Brutal79 — Koherensi literal/flag/stack/BSS + stream lanjut (E12–E14) — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
langkah eksekusi/flash/kirim/beli/login. Bahan:
brutal72 E12–E14 (konvensi K1, residu 0,85),
brutal78 (E15 anak E14, E9 tertutup kondisional),
brutal8/9/24 untuk urutan chunk. Verifikasi ulang
run ini ke binary lokal: DA `MT6833_2.bin` 771.152 B
sha256 `fd05df0a…3d02` cocok acuan; DA1 file `0x39DC`
VA `0x200000` len `0x51A18`, sha256 DA1
`df464021…4749c8`. Metode: disassembly Capstone
crt0/recv/setup/handler/prologue frame, sapu literal
seluruh DA1, aritmetika chunk `0xFC00`. Fakta =
offset run ini; inferensi ditandai. Audit mekanisme,
bukan panel: tidak ada titik digeser.

## Vonis

**Di rezim B, E12 dan E13 tertutup sebagai event
mandiri — keduanya anak kegagalan-diversi yang sama
dengan E14, persis pola E15 di brutal78. E14 tetap
terbuka, tapi batas waktunya di rezim B bukan chunk
49972: diversi harus terjadi sebelum DMA chunk
49968 menimpa closure recv, karena sesudah itu loop
yang kembali mengeksekusi memori tertimpa, bukan
loop lama yang membaca literal/stack tak koheren.
Jendela 49971/49972 (stack lalu flag) hanya nyata
di rezim A (I-cache resident) atau cabang
loop-bertahan lain. State DA1 pada fetch kontrol
pertama rezim B (setup chunk 49965) koheren penuh
menurut konstruksi urutan — stack/BSS/ctx/
deskriptor/TTBR/flag/literal belum tertimpa satu
pun — dengan satu catatan: deskriptor chunk 49965
belum terprogram saat fetch itu, dan kode
main/dispatcher/handler di memori sudah tertimpa
chunk 49964. Pengaruh ke 0,85: nol geser (E12–E14
tidak pernah dihargai terpisah di residu gabungan);
yang dihapus adalah dobel potensial E12+E13+E15 di
atas E14. ΔU eksak 0,00pp; U tetap
0,6176377227799%, B tetap 0,14025.**

## 1. Urutan chunk persis (fakta aritmetika + literal)

Chunk `0xFC00` dari buf `0x40000000`, 0-based,
dihitung ulang run ini (cocok brutal9 §3/brutal24
§3.2/brutal78 §4):

| Chunk | Wilayah | Yang tertimpa, offset dalam chunk |
|---|---|---|
| 49964 | `0x1F5000–0x204C00` | gap, lalu kode DA1 `0x200000` @`0xB000`: crt0, cache-clean `0x2003A8` @`0xB3A8`, main `0x201700`, handler `0x20233C`, dispatcher `0x2031FC` |
| 49965 | `0x204C00–0x214800` | kode tengah; **setup chunk ini = titik fetch kontrol rezim B** (§2) |
| 49966–67 | `0x214800–0x234000` | kode tengah/akhir; closure recv belum tersentuh |
| 49968 | `0x234000–0x243C00` | handler status `0x235E60` @`0x1E60`, setup `0x235FE8`, recv `0x237440` @`0x3440`, literal pool recv `0x237510` @`0x3510`, hash const `0x23B740` |
| 49969–70 | `0x243C00–0x263400` | akhir image `0x251920` (literal crt0 `0x2000CC`, run ini), gap |
| 49971 | `0x263400–0x273000` | BSS awal `0x270000` @`0xCC00`, seluruh stack aktif (§3), ctx `0x272D70` @`0xF970` |
| 49972 | `0x273000–0x282C00` | ctx `0x2735B4` @`0x5B4`, ring deskriptor `0x2736B4` @`0x6B4`, tabel TTBR `0x273BC0` @`0xBC0`, flag `0x277230/34/38` @`0x4230/34/38`, akhir BSS `0x2773D0` @`0x43D0` |

Literal terverifikasi run ini: crt0 `0x2000D0` =
`0x271000` (stack top), `0x2000D4/D8` =
`0x270000/0x2773D0` (BSS); pool recv `0x237510` =
`[0x2735B4, 0x277238, 0x272D70, 0x277230]`;
pool setup `0x2360E4` = `0x2736B4`. Sapu literal
seluruh DA1: `0x273BC0` hanya 2 situs (brutal78);
`0x277230` 4 situs, `0x277234` 3 situs, `0x277238`
4 situs, `0x2736B4` 3 situs — flag/deskriptor tidak
punya penulis tersembunyi di luar jalur yang sudah
dipetakan (sapu literal saja; akses base+offset
tidak tertutup, §6).

## 2. State yang harus koheren saat fetch kontrol rezim B

Fetch pertama bukan di recv, melainkan di dalam
setup: urutan per chunk (fakta disassembly run ini)
adalah recv `0x237440` memuat literal pool tiap
iterasi (`ldr r3` ctx `0x237460`, `ldr.w r8` ptr
flag done `0x237466`, `ldr r7` ptr flag disconnect
`0x23746C`), membaca byte endpoint `[ctx+4]`
`0x237474–7A`, menolkan kedua flag
(`str.w r3,[r8]` `0x23747E`, `str r3,[r7]`
`0x237482`), memanggil setup `bl 0x235FE8`
`0x237488`; setup (jalur RX `r3=1`, cabang
`0x235FFA`) memanggil cache-clean atas deskriptor
`blx 0x2003A8` `0x23606E` **sebelum** memprogram
deskriptor (`str.w r8,[r6,#8]` data ptr `0x236076`,
`strh r7,[r6,#0xC]` count `0x23607A`, toggle
`[sl+0x20]` `0x23607C–90`, checksum/flag GPD
`0x2360B6–D4`); sesudah setup kembali, recv
memanggil cache-clean atas buf `blx 0x2003A8`
`0x237492`, start QMU `bl 0x235FA8` `0x23749A`,
poll flag done `[sb]` `0x23749E–A6` dengan handler
status `bl 0x235E60` `0x2374A8`, cek flag disconnect
`[r7]` cmp 1 `0x2374AC–B0`, actual `bl 0x235F88`
`0x2374C2`, `sisa-=actual; buf+=actual`
`0x2374C6–C8`, cabang balik ke kepala loop
`0x23745C`.

Konsekuensi urutan untuk chunk 49965:

- Setup chunk 49964 memanggil cache-clean lama
  (DMA 49964 belum jalan); DMA 49964 menimpa
  cache-clean di memori. Setup chunk 49965 adalah
  panggilan cache-clean pertama sesudah timpa —
  titik fetch kontrol rezim B, LR = `0x236072`,
  di dalam frame setup (push 12 reg `0x235FEA`).
- **Koheren penuh saat itu (fakta urutan):** stack
  aktif, BSS, ctx `0x2735B4`, ring deskriptor
  `0x2736B4`, tabel TTBR `0x273BC0`, ketiga flag,
  literal pool recv, dan seluruh closure recv
  (`0x235E60–0x23750A`) belum tertimpa — chunk
  pertama yang menyentuhnya 49968/49971/49972.
  Register hidup: `r4`=sisa, `r5`=buf `0x204C00`,
  `r6`=endpoint, `r7/r8/sb`=ptr flag, di setup
  `sl`=entri ring, `fp=sl+0x20`, `r8`=buf,
  `r7`=chunk. IRQ/FIQ termask (crt0
  `0x20000C–14`), I/D-cache mati + MMU identitas
  (brutal78 §2). QMU belum di-start untuk chunk
  ini; tidak ada DMA berjalan saat fetch.
- **Belum terprogram saat fetch:** deskriptor chunk
  49965 masih berisi data ptr/count chunk 49964 dan
  toggle ring belum berbalik — pemrograman terjadi
  sesudah cache-clean deskriptor kembali
  (`0x236072` dst). Jadi "deskriptor koheren" di
  titik ini berarti ring utuh, bukan GPD chunk ini
  siap. Start QMU chunk ini baru di `0x23749A`,
  sesudah panggilan cache-clean kedua (buf).
- **Sudah tertimpa di memori saat fetch:**
  crt0/cache-clean/main/handler/dispatcher
  (chunk 49964). Return berjenjang ke handler/
  dispatcher karena itu tidak lagi menunjuk kode
  lama di memori, walau saved LR di stack masih
  utuh. K1 brutal72 ("stack storage pada prinsipnya
  bisa dipanggil, stream tidak lagi menimpa") tidak
  mensyaratkan kode caller lama utuh; tapi audit ini
  mencatat batasnya: koherensi di 49965 adalah
  koherensi closure recv + stack + BSS, bukan
  koherensi seluruh image.

Koreksi kecil atas brutal9 §3: status gate
`bl 0x235FBC` cmp 1 `0x237454–5A` (membaca
`[0x277234]`, literal `0x235FC4`) hanya di entry
recv, **bukan per iterasi** — cabang balik loop
`0x2374CA` menuju `0x23745C`, melewati gate. Jadi
timpa flag status `0x277234` di chunk 49972 tidak
menderail loop lewat jatuh-PIO per iterasi seperti
ditulis brutal9; derail 49972 berjalan lewat ctx/
deskriptor/flag done/disconnect (§4). Status gate
hanya menentukan bila recv dimasuki ulang.

## 3. E13 stack/BSS chunk 49971

- Frame terverifikasi ulang prologue run ini:
  main `0x201700` push4 `0x10`; dispatcher
  `0x2031FC` push6+`sub 8`+`sub 0x80` = `0x98`;
  handler `0x20233C` push5+`sub 0x54` = `0x68`;
  timing `0x204D30` push4 `0x10`; framing
  `0x20330C` push8+`sub 0x80` = `0xA0`; transport
  `0x237AF0` push4 `0x10`; recv `0x237440` push8
  `0x20`, nol lokal. Jumlah `0x1D0` dari sp awal
  `0x270FF0` (crt0 `0x200094–9C`: literal
  `0x271000` − `0x10`) → sp recv ≈`0x270E20`,
  saved LR recv ≈`0x270E3C`, terdalam setup
  push12 ≈`0x270DF0`. Absolut bersyarat frame
  vtable runtime antara framing dan transport
  (brutal9 §2) — ukuran frame fakta, absolut
  inferensi bersyarat.
- Seluruh rentang frame `0x270DF0–0x270FF0` dan
  BSS awal `0x270000–0x273000` (termasuk ctx
  `0x272D70`, yang hanya ditulis jalur keluar recv
  `0x237502–06`) berada di chunk 49971. Loop tidak
  membaca saved frame: `r4/r5` hidup di register,
  push/pop callee per chunk menulis di bawah sp
  lalu membaca tulisannya sendiri; saved register/
  LR hanya dibaca `pop.w {…,pc}` `0x23750A` dan
  return berjenjang di atasnya. Register sp sendiri
  tidak berada di memori dan tidak disentuh DMA.
- **Vonis E13: urutan tertutup (fakta); sebagai
  event mandiri tertutup di rezim B.** Chunk 49971
  hanya tercapai bila loop mengembalikan kontrol
  dan men-start DMA 49965–49971 berturut-turut;
  tapi DMA 49968 sudah menimpa closure recv, jadi
  di rezim B tidak ada loop lama yang bertahan
  sampai stack tertimpa — yang ada adalah eksekusi
  memori tertimpa sejak kepala loop sesudah 49968.
  Stack tak koheren karena itu bukan massa
  probabilitas tambahan di atas kegagalan-diversi
  E14; menghargainya terpisah adalah dobel. E13
  tetap hidup hanya di cabang rezim A (I-cache
  resident, loop lama jalan di atas memori
  tertimpa, jendela saved-LR sesudah 49971 sebelum
  49972) — dan rezim A adalah pilihan host yang
  dikunci keluar oleh rezim B (E10 brutal72), bukan
  residu. Di bawah K1, syarat "stack koheren"
  terpenuhi secara konstruksi bila diversi terjadi
  di jendela 49965–49967; bila tidak, kegagalannya
  sudah terhitung E14.

## 4. E12 literal/flag dan E14 stream lanjut 49972

**E12.** Literal pool recv dimuat ulang tiap
iterasi (§2), jadi di rezim A timpa pool chunk
49968 langsung mengubah ptr ctx/flag yang dipakai
iterasi berikut — mekanisme brutal72 benar untuk
rezim itu. Di rezim B, pool dan kode yang memuatnya
tertimpa chunk yang sama, dan fetch kepala loop
sesudah DMA 49968 mengambil kode tertimpa sebelum
literal apa pun dibaca: tidak ada keadaan "kode
lama membaca literal tak koheren". Flag done/
disconnect sendiri tidak dibaca lewat literal saat
poll — ptr-nya hidup di register (`sb`, `r7`)
sejak awal iterasi, dan handler status menulis
flag done lewat literal pool-nya sendiri
`0x235F84` (sapu run ini) yang juga tertimpa
49968. **Vonis E12: tertutup mandiri di rezim B,
anak kembali-ke-loop/E14; terbuka hanya kondisional
rezim A.** Ini mempertegas status brutal72
("terbuka, kondisional E14") menjadi: kondisional
itu sendiri adalah cabang pilihan rezim, bukan
massa residu rezim B.

**E14.** Tetap terbuka sebagai event induk:
kegagalan berhenti/diversi sebelum stream merusak
state K1. Tapi urutan kerusakan di rezim B lebih
awal dari yang ditulis brutal72:

1. DMA 49965–67 menimpa kode tengah — closure
   recv, stack, BSS masih utuh; diversi masih
   mungkin dengan state koheren §2.
2. DMA 49968 menimpa closure recv + pool + hash.
   Sesudah ini loop lama tidak ada lagi di rezim B.
   **Ini batas diversi rezim B**, bukan 49972.
3. DMA 49971 menimpa stack/BSS awal/ctx `0x272D70`
   (§3) — hanya teramati sebagai derail loop-lama
   di rezim A.
4. DMA 49972 menimpa ctx `0x2735B4` @`0x5B4`,
   deskriptor @`0x6B4`, TTBR @`0xBC0`, flag
   @`0x4230` dalam satu chunk. Urutan tulis QMU di
   dalam chunk tidak diputuskan offline
   (inferensi naik-alamat tidak dibuktikan). Bila
   loop lama masih hidup (rezim A): poll membaca
   flag done di tengah DMA — nilai tertimpa nonzero
   mengakhiri poll lebih awal, lalu actual dibaca
   dari deskriptor yang sudah tertimpa
   (`ldrh [desc+0xC]` `0x235F9E`, setup/actual
   membaca ring `0x2736B4` literal `0x235FA4/
   0x2360E4`); iterasi berikut memuat ctx tertimpa
   `[0x2735B4+4]` `0x237474` dan memprogram GPD
   dari ring tertimpa. Flag disconnect tertimpa
   =1 memicu jalur restart `0x2374B2–BE` (nolkan
   flag, start ulang, poll lagi). TTBR tertimpa
   hanya menentukan pada TLB miss blok baru
   (brutal78: anak E14, bukan saudara).
5. Stream tidak lanjut sendiri: tiap chunk
   berikutnya mensyaratkan loop kembali dari
   cache-clean, memprogram deskriptor, dan
   men-start QMU (`0x23749A`). Nol timeout di poll
   maupun handler (brutal24 §3.3) — loop yang tidak
   kembali membuat stream berhenti di chunk itu,
   bukan derail. Jadi E14 di rezim B persisnya
   adalah: kontrol di fetch 49965 (dan tiap
   panggilan cache-clean berikutnya) tidak
   menghentikan rantai setup/start sebelum DMA
   49968. Itu satu event kegagalan-diversi, dan
   E12/E13/E15 adalah nama-nama kerusakannya di
   chunk 49968/49971/49972 — bukan empat massa.

Diskriminator donor (interpretasi, bukan prosedur):
derail sesudah chunk 49965–67 dengan stack/flag
utuh = diversi gagal di jendela koheren; derail di
kepala loop sesudah 49968 = batas rezim B terlewati;
derail poll/actual di 49972 dengan loop lama utuh =
rezim A, bukan B. Tahap chunk saat derail membedakan
ketiganya.

## 5. Pengaruh ke 0,85 / ΔU eksak

| Event | Status sesudah audit ini | Alasan ringkas |
|---|---|---|
| E12 literal/flag tak koheren | **tertutup mandiri rezim B**; sisa rezim A (pilihan) | pool `0x237510` dan kode pemuatnya tertimpa chunk sama 49968; ptr flag hidup di register saat poll; kode-lama-baca-literal-tak-koheren hanya ada bila I-cache resident |
| E13 stack/BSS tertimpa sebelum K1 | **tertutup mandiri rezim B** (urutan fakta); sisa rezim A | frame `0x270DF0–0x270FF0` di chunk 49971, loop tidak membaca saved frame, sp register tak tersentuh; tapi closure recv tertimpa 49968 lebih dulu, jadi stack rusak = konsekuensi gagal-diversi, bukan massa baru |
| E14 kontrol tercapai tapi stream lanjut | **terbuka, event induk**; batas rezim B digeser ke sebelum DMA 49968 | stream lanjut mensyaratkan loop kembali + setup/start tiap chunk; kerusakan 49968 (closure) mendahului 49971 (stack) dan 49972 (ctx/deskriptor/TTBR/flag); di rezim A batas lama 49972 tetap berlaku |

- **0,85**: tidak digeser. Residu gabungan
  brutal72 tidak pernah menghargai E12/E13/E14
  terpisah; audit ini menghapus dobel potensial
  (E12+E13+E15 di atas E14) dan memindahkan batas
  E14, bukan menaikkan/menurunkan titik. Plateau
  floor `[0,844309, 0,878082)` tetap bukan titik
  tetap (brutal72 §5).
- **p(QMU)/S_b**: tidak berubah. Penerimaan tulis
  chunk 49968/49971/49972 tetap kelas E4/E14 donor;
  di bawah K1 integritas state tetap milik 0,85,
  bukan S_b.
- **ΔU eksak 0,00pp; U = 0,6176377227799%,
  B = 0,14025 (tetap).**

## 6. Pengecualian eksplisit

- Absolut sp/frame bersyarat frame vtable runtime
  yang tidak ada di image; ukuran frame dan urutan
  chunk tidak bergantung padanya, alamat persis
  saved LR bergeser bila ada frame tambahan.
- Urutan tulis QMU di dalam chunk 49972, residensi
  TLB, dan perilaku fetch Device rezim B tidak
  diputuskan offline (brutal78 §7 tetap berlaku).
- Sapu literal tidak menutup akses base+offset ke
  flag/ctx/deskriptor; vonis "penulis terpetakan"
  berarti tidak ditemukan situs lain, bukan terbukti
  tidak ada.
- Rezim A dianalisis hanya sebagai cabang
  kondisional; D-cache warisan rezim A (apakah
  bacaan literal/flag segar) tidak diputuskan di
  sini (brutal72 E10).
- Semua offset milik build acuan `fd05df0a…`;
  build unit bisa beda (0,90).
- Nol uji perangkat; diskriminator donor adalah
  tahap chunk saat derail sebagai interpretasi
  keadaan, keputusan di tangan panel/user, jangan
  unit brick/HP satu-satunya.

**Vonis akhir brutal79: di rezim B, E12 dan E13
tertutup sebagai event mandiri dan E14 tetap
terbuka sebagai event induk tunggal kegagalan-
diversi, dengan batas diversi sebelum DMA chunk
49968 — bukan 49972. State DA1 pada fetch kontrol
pertama (cache-clean deskriptor di setup chunk
49965, LR `0x236072`) koheren menurut konstruksi:
closure recv, literal pool `0x237510`, stack
`0x270DF0–0x270FF0`, BSS, ctx `0x2735B4`, ring
deskriptor `0x2736B4`, tabel TTBR `0x273BC0`, dan
flag `0x277230/34/38` belum tertimpa; deskriptor
chunk 49965 belum terprogram (pemrograman
`0x236076–D4` sesudah cache-clean kembali, start
QMU `0x23749A` sesudah cache-clean buf), dan kode
main/dispatcher/handler di memori sudah tertimpa
chunk 49964. Sesudah itu kerusakan berurutan:
49968 closure recv+pool (E12), 49971 stack/BSS
awal+ctx `0x272D70` (E13), 49972 ctx/deskriptor/
TTBR/flag (E14/E15) — di rezim B ketiganya nama
kerusakan dari satu kegagalan-diversi yang sama,
karena loop lama tidak bertahan melewati 49968 dan
stream hanya lanjut bila loop kembali men-start
chunk berikutnya; jendela stack/flag 49971–49972
sebagai derail loop-lama hanya nyata di rezim A.
Status gate `[0x277234]` hanya dibaca di entry
recv `0x237454–5A`, bukan per iterasi — koreksi
atas brutal9 §3. Pengaruh ke 0,85/p(QMU)/S_b nol
geser, dobel potensial E12+E13+E15 di atas E14
dihapus; ΔU eksak 0,00pp, U tetap
0,6176377227799%, B tetap 0,14025. Keyakinan
tinggi pada urutan chunk/frame/literal (disassembly
run ini); keyakinan sedang pada absolut stack
(bersyarat vtable) dan urutan tulis dalam chunk.**
