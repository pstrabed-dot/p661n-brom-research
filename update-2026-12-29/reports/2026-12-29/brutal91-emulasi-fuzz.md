# Brutal91 — Emulasi inert + fuzz dispatcher/parser TXWIN/EP0 (sudut D)

Offline, HP tidak disentuh, tanpa PoC/payload/prosedur host/flash.
Bahan dibaca asli run ini: `brutal87-formal-model.md`,
`brutal88-parser-diferensial.md`,
`brutal21-preloader-dispatcher.md`, `brutal27-da1-dispatcher.md`,
`audit-txwin.md`, `brutal89-sintesis-mentok.md`. Satu cek silang
di luar enam file, disebut eksplisit di §2: `brutal20` soal ring.
Yang dibangun: model keadaan inert transkripsi tabel — input kelas
peristiwa abstrak, ukuran paket, kode request abstrak; pointer
"tertimpa" hanya kelas keadaan `orig/unknown` tanpa nilai, tanpa
byte payload, tanpa alamat target. Skrip+output di
`brutal91-work/model91.py` (sha256 `ce285465…5fbb`) +
`brutal91-work/out91.json` (sha256 `322e0dc6…57db`), seed 91,
exit 0, ±3,4 dtk.

## Vonis

**Mentok, ΔU eksak 0,00pp, nol temuan pengubah keputusan.**
Model mengkonfirmasi aritmetika ledger dan memetakan persis tiga
premis yang tidak bisa diputuskan enam file — dan ketiganya bukan
urusan fuzz lagi, melainkan audit layout/disassembly (sudut lain)
atau fakta hardware. (1) Akumulasi RX: 2×512 = 0x400 persis cap
dan persis akhir struct, **belum** OOB; byte pertama paket ketiga
adalah byte OOB pertama, 3×512 = 512 B melewati cap/akhir struct
— overflow dalam model iff jumlah sejak reset konsumen terakhir
>0x400 (exhaustif 262.144 urutan, 0 pelanggaran invarian).
(2) SETUP sesudah pointer EP0 "tertimpa" **tidak terputuskan dari
tabel**: overflow RX maju tidak bisa menimpa field struct-nya
sendiri (ptr/cap/offset semua sebelum data), jadi pointer EP0
hanya berubah bila struct EP0 berada sesudah data RX di memori —
layout itu dinyatakan belum terbukti oleh audit-txwin sendiri —
dan kalaupun berubah, hasil SETUP berikutnya bergantung sumber
baca field SETUP (copy di tempat lain vs buffer URB) yang tidak
dispesifikasi enam file; BFS kedua cabang memberi hasil berlawanan.
(3) Dispatcher pra-handshake yang hidup hanyalah dispatcher
request EP0: standard {0,1,5,6,8,9,10} + class CDC {0x20–0x23},
vendor/reserved selalu stall; 24 cmd preloader tidak tercapai
tanpa handshake+sync dan registry DA1 tidak tercapai tanpa
D7-sukses→D5 di semua cabang BFS. (4) Divergensi parser yang
ditemukan fuzz exhaustif persis kelas ledger: EP0 melayani 704/
65.536 kombinasi bmRequestType×bRequest, 679 di antaranya ditolak
referensi ketat (direction/recipient diabaikan), descriptor
string indeks tak-tercek 250/256 indeks, nol kelas baru; parser
cert/seccfg/GPT dan antar-generasi sudah ditutup brutal87/88 dan
tidak diulang. U tetap 0,6176377227799%, plafon S_b=1 tetap
5,2048781706700%, jarak ke 60% tetap 59,382pp (brutal89).

## 1. Premis transkripsi (satu-satunya pengikat model↔binary)

- **P1** URB struct 0x41c: ptr +0x10, cap 0x400 di +0x14, offset
  +0x18, data +0x1c (audit-txwin §2). Konsekuensi aritmetika:
  data+0x400 = struct+0x41c, byte OOB pertama tepat di akhir struct.
- **P2** RX bulk/EP0: `offset += count` tanpa cek cap; offset
  kembali nol hanya bila konsumen membaca (audit-txwin §2).
- **P3** EP0: SETUP 8 B di-copy dengan offset direset 0 lalu
  append; state 0=setup/1=data-OUT/2=data-IN; class-OUT append di
  offset, total ≤0x40 → state0, lebih → tetap state1, tanpa clamp
  cap, wLength/direction/recipient class diabaikan (brutal21 §4).
- **P4** Dispatch EP0 `bmRequestType & 0x60`: standard/class CDC
  0x20–0x23/vendor stall-log/reserved stall (brutal21 §4).
- **P5** Descriptor tipe 1/2/3/6 dilayani; indeks config dicek
  (0 dan 1 sama-sama config0), indeks string **tidak dicek**
  (tabel sah 6 entri), indeks device/qualifier diabaikan
  (brutal21 §4.1).
- **P6** 24 cmd preloader hanya sesudah handshake byte-pertama +
  sync; flag DA-verified hanya disetel D7-sukses, hanya dibaca
  gerbang D5, tidak direset dispatcher (brutal21 §1–3, brutal87).
- **P7** DA1 registry hidup 20 kode, latch monoton penulis
  tunggal, sentinel tak melatch, registry ∩ storage = ∅
  (brutal27 §2–3, brutal87 §2).
- **P8 (tak diketahui)** Layout memori sesudah buffer RX —
  audit-txwin §2 eksplisit: belum terkonfirmasi. Model: cabang
  eksogen `no_assumption` vs `adjacent_ep0`.
- **P9 (tak diketahui)** Sumber baca field SETUP sesudah copy 8 B
  (copy di tempat lain vs buffer URB) — tidak dispesifikasi enam
  file. Model: cabang eksogen.
- **P10 (tak diketahui dari enam file)** Gerbang poll "ring RX
  <0x200" (brutal21 §4): ring itu offset URB atau ring tty
  terpisah tidak dispesifikasi enam file. Model: cabang eksogen.

## 2. Akumulasi buffer RX 0x400 vs paket HS/FS

Aritmetika eksak run ini (bukan inferensi):

| Ukuran paket seragam | Paket minimum melewati cap | Total | Lewat cap |
|---|---|---|---|
| 512 (HS bulk) | 3 | 1536 | 512 |
| 511 | 3 | 1533 | 509 |
| 256 | 5 | 1280 | 256 |
| 128 | 9 | 1152 | 128 |
| 64 (FS bulk / EP0) | 17 | 1088 | 64 |
| 32 / 16 / 1 | 33 / 65 / 1025 | 1056 / 1040 / 1025 | 32 / 16 / 1 |

- **2×512 bukan overflow**: total 1024 = cap = akhir struct
  persis. Klaim "tiga paket" audit-txwin konsisten aritmetika:
  paket ketiga ukuran berapa pun >0 mulai menulis OOB, dan
  3×512 menulis 512 B melewati akhir struct.
- Exhaustif urutan panjang ≤6 atas ukuran {0,1,63,64,65,511,512}
  + peristiwa konsumen-reset (262.144 urutan, 80.154 di antaranya
  berakhir overflow): invarian `overflow ⇔ jumlah sejak reset
  terakhir > 0x400` berlaku 100%, 0 pelanggaran. Artinya dalam
  model tidak ada akumulasi "sebagian": satu konsumen baca di
  antara paket mengembalikan offset ke nol dan menghapus seluruh
  progres; overflow menuntut paket-paket itu tiba **tanpa**
  konsumen jalan di antaranya. Apakah hardware/poll memberi
  jendela itu adalah fakta timing, di luar model (§6).
- **Overflow maju tidak menyentuh field struct-nya sendiri**:
  ptr +0x10, cap +0x14, offset +0x18 semuanya sebelum data +0x1c,
  dan tulisan mulai di data. Jadi dalam model offset tidak bisa
  dikorupsi oleh overflow-nya sendiri (tidak ada self-limiting
  lewat offset), cap tidak berubah, dan pointer RX sendiri tidak
  tertimpa. Yang bisa tertimpa hanya objek yang letaknya sesudah
  data RX — itu P8.
- Cabang P10 menentukan hidup/mati jalur bulk dalam model: bila
  gerbang `<0x200` berlaku atas offset URB, paket berikutnya
  tertahan begitu offset ≥512, total maksimum <0x200+512 ≤1023
  dan overflow bulk **tidak tercapai** (BFS §3). Bila ring itu
  ring tty terpisah, gerbang itu tidak menyentuh akumulasi URB
  dan 3×512 tercapai pra-handshake. Cek silang di luar enam file:
  brutal20 menyebut ring RX tty sebagai buffer terpisah dari data
  RX dan gerbang `<0x200` sebagai poll-count ring itu — cabang
  `gate=urb` karena itu kemungkinan besar salah baca brutal21 §4,
  tapi enam file tugas ini sendiri tidak memutuskannya, dan model
  melaporkan kedua cabang apa adanya.
- Jalur EP0 class-OUT terpisah dari bulk: mulai offset 8 sesudah
  SETUP; paket data pertama ≤56 B membuat total ≤0x40 → state0,
  akumulasi berhenti; paket pertama ≥57 B membuat state tetap 1
  dan append berlanjut tanpa clamp. 16×64 B → offset 1032, lewat
  cap 8 B (15×64 = 968, belum lewat). Ini aritmetika jalur tulis
  EP0 yang sudah di ledger brutal21 §4.3/brutal7, bukan temuan
  baru; syarat state-nya (paket pertama harus cukup besar) adalah
  bentuk eksak dari aturan total ≤0x40 di tabel.
- SET_ADDRESS memakai state1 yang sama dengan data-OUT class dan
  diterapkan pada SETUP berikutnya (brutal21 §4.2): apakah paket
  EP0-OUT berikutnya ditafsir data-stage (append di offset 8)
  atau status-stage (tanpa append) tidak dispesifikasi enam
  file — dicatat sebagai cabang tak-terputuskan ketiga di lapis
  EP0, kelasnya state/DoS, bukan gerbang auth.

## 3. BFS fase + SETUP sesudah pointer EP0 tertimpa

Mesin fase abstrak: enum → configured → jendela handshake →
dispatcher preloader → DA1, dengan ep0_state, offset RX/EP0 eksak
(dibatasi 2048), flag DA, latch DA1, kelas pointer EP0. Delapan
kombinasi cabang P8×P9×P10; hasil yang mengikat:

| Cabang | Keadaan/transisi BFS | Overflow RX pra-handshake | Pointer EP0 unknown | SETUP sesudahnya |
|---|---|---|---|---|
| gate=tty, layout=no_assumption | 2.628 / 17.070 | tercapai | **tidak tercapai** (tanpa asumsi layout, model tidak menurunkan penimpaan apa pun) | — |
| gate=tty, layout=adjacent_ep0, setup_read=copy_elsewhere | 6.701 / 43.508 | tercapai | tercapai (asumsi eksogen) | dispatch normal, tujuan copy tak diketahui |
| gate=tty, layout=adjacent_ep0, setup_read=urb_buffer | 6.701 / 43.508 | tercapai | tercapai (asumsi eksogen) | input dispatch tak diketahui |
| gate=urb, layout apa pun | 1.116 / 5.640 | **tidak tercapai** | tidak tercapai | — |

- Jejak kelas terpendek cabang tty+adjacent (kelas peristiwa,
  bukan prosedur): SET_CONFIG → 3× paket bulk-512 → SETUP. Itu
  seluruh isi klaim urutan dalam model; tidak ada langkah model
  yang memberi nilai pada pointer unknown atau menunjukkan
  dispatch membaca dari tempat yang terkendali.
- Di **semua** cabang: dispatcher preloader tanpa peristiwa
  handshake = tidak tercapai; DA1 tanpa D7-sukses = tidak
  tercapai; latch DA1 yang sudah setel tidak pernah bersih;
  overflow EP0 class-OUT tercapai (jalur §2, tidak digerbang
  offset bulk). Ini mengkonfirmasi brutal87 dalam mesin yang
  memuat fase EP0/handshake, bukan bukti binary baru.
- Kesimpulan SETUP: pertanyaan "urutan SETUP sesudah pointer EP0
  tertimpa" punya jawaban bersyarat tiga lapis — (a) tertimpanya
  sendiri menuntut P8 yang belum terbukti, (b) hasil SETUP
  menuntut P9 yang tidak dispesifikasi, (c) kalaupun keduanya
  menguntungkan, model tidak memuat nilai pointer, isi copy, atau
  konsumen berikutnya, jadi tidak ada rantai yang bisa dinilai.
  Fuzz urutan peristiwa abstrak 200.000 sekuens (seed 91) atas
  alfabet 15 kelas peristiwa: 0 pelanggaran invarian fase/flag/
  akumulasi — invarian itu berlaku per konstruksi transisi,
  nilainya cek konsistensi model, bukan bukti perangkat.

## 4. Dispatcher pra-handshake menerima request apa saja

Fase enum/configured/jendela handshake, sebelum sync dispatcher:

- **EP0 standard** dilayani persis bRequest {0 GET_STATUS,
  1 CLEAR_FEATURE, 5 SET_ADDRESS, 6 GET_DESCRIPTOR,
  8 GET_CONFIGURATION, 9 SET_CONFIGURATION, 10 GET_INTERFACE};
  {3 SET_FEATURE, 11 SET_INTERFACE} dan semua bRequest standard
  lain stall. SET_CONFIGURATION nilai berapa pun (termasuk 0)
  tetap mengonfigurasi (brutal21 §4.2).
- **EP0 class CDC** {0x20, 0x21, 0x22, 0x23} dilayani dengan
  direction dan recipient diabaikan; class lain stall.
- **Vendor dan reserved: nol dilayani** (0/256 bRequest masing-
  masing), stall — tidak ada vendor request tersembunyi di tabel.
- **24 cmd preloader: tidak satu pun** sebelum handshake+sync;
  byte cmd tak dikenal sesudah sync pun hanya diabaikan tanpa
  mengonsumsi argumen (desync, brutal21 §1), 232/256 byte bukan cmd.
- **Registry DA1 20 kode: tidak satu pun** sebelum D7-sukses→D5;
  kode tak dikenal jatuh sentinel tanpa latch, exact-match saja
  (1 jt kode u32 acak seed 91: 0 hit persis; 80 kode tetangga ±1/±2
  dari kode sah: 40 hit, semuanya karena kode sah berkelompok
  berurutan — tetangga yang hit adalah kode sah lain, bukan
  penerimaan longgar).
- Tidak ada request pra-handshake di tabel yang menyentuh
  auth/SLA/storage/boot-mode; konsumen EP0 hanya
  FIFO/endpoint/descriptor/flag line-coding (brutal21 §4.3).

## 5. Divergensi parser (fuzz diferensial run ini)

- **EP0 vs referensi ketat** (referensi = direction+recipient
  harus sah, bukan implementasi perangkat): exhaustif 65.536
  kombinasi bmRequestType×bRequest. Model melayani 704
  (standard 448 + class 256), stall 64.832. Divergensi 679,
  semuanya model-melayani/ketat-menolak: 427 standard
  direction/recipient diabaikan, 252 class direction/recipient
  diabaikan. Referensi ketat hanya melayani 25 kombinasi dan
  **nol** di antaranya di-stall model — model adalah superset
  ketat persis di kelas pengabaian brutal21 §4, nol kelas baru.
- **Descriptor tipe×indeks** exhaustif 65.536: divergensi 761 =
  string tipe3 indeks 6–255 tak-tercek **250** (kelas OOB-read
  brutal21 §4.1, satu-satunya yang berbahaya), device tipe1
  indeks diabaikan 255 + qualifier tipe6 indeks diabaikan 255
  (panjang tetap, jinak), config tipe2 indeks1 alias config0
  **1**. Nol divergensi arah sebaliknya.
- **Preloader vs DA1**: grammar beda kelas — byte tak dikenal
  preloader diabaikan diam-diam dan menggeser tafsir byte
  berikutnya (desync adalah state machine-nya), kode tak dikenal
  DA1 dijawab sentinel eksplisit tanpa latch di dua level.
  Keduanya exact-match tanpa indeks/mask dari host (P6/P7);
  tidak ada input abstrak yang diterima satu parser sebagai
  perintah storage/auth dan ditolak yang lain, karena tidak ada
  perintah seperti itu di kedua tabel pra-gerbang.
- **Regresi, bukan temuan**: predikat latch DA1 bentuk tertutup
  brutal87 dicek ulang 1 jt status acak, 0 mismatch. Divergensi
  antar-generasi (brutal87) dan cert/seccfg/GPT
  antar-implementasi (brutal88) tidak diulang; run ini menambah
  hitungan exhaustif EP0/descriptor di atas kelas yang sama.

## 6. Batas model vs hardware nyata (eksplisit)

Model ini membuktikan aritmetika dan keterjangkauan **di dalam
transkripsi tabel**. Ia tidak membuktikan, dan tidak bisa
membuktikan dari bahan ini:

1. **Pengiriman paket**: apakah controller/host benar-benar
   menyerahkan tiga paket bulk 512 B beruntun sebelum konsumen/
   poll membaca, apakah endpoint bulk menerima data sebelum
   konfigurasi penuh, dan apa yang dilakukan DMA saat tujuan
   melewati buffer (tulis terus, berhenti, fault) — audit-txwin
   sendiri mencatat perilaku controller tidak terdokumentasi lokal.
2. **Layout**: objek apa yang berada sesudah data RX/EP0 di RAM
   build unit, dan apakah pointer EP0 termasuk di dalamnya (P8).
   Tanpa itu "pointer tertimpa" adalah asumsi, bukan turunan.
3. **Semantik sesudah penimpaan**: nilai pointer hasil timpa,
   sumber baca SETUP (P9), perilaku fault baca/tulis alamat tak
   valid, efek reset-bus/usb_init menginisialisasi ulang struct.
4. **Timing/keadaan**: jendela enumerasi 8000 ms + handshake
   2500 ms, timeout sync antar-byte, ring tty penuh menahan
   SETUP di HW FIFO, CPU sibuk verify — semua di luar mesin
   keadaan tanpa waktu ini.
5. **Build unit**: semua premis milik build acuan laporan lama;
   build unit brick bisa beda (faktor 0,90 ledger). Keadaan unit
   (era signer, slot, isi storage) tetap nol data.
6. **Di bawah dispatcher**: isi handler, transport byte, heap,
   MMIO, cache/MMU/QMU, SLA — sengaja tidak dimodelkan, sama
   seperti brutal87. Invarian fuzz §3 berlaku per konstruksi;
   mengulang fuzz model yang sama tidak menambah bukti binary.

## 7. Vonis akhir + pengecualian

- Tiga premis yang menentukan, urut daya putus: **P8 layout**
  (tanpa adjacency, overflow RX tidak menyentuh pointer EP0 sama
  sekali dalam model), **P10 gerbang ring** (cabang urb membunuh
  jalur bulk; cek silang brutal20 menunjuk ring tty terpisah,
  jadi cabang itu lemah, tapi penutupnya audit poll, bukan fuzz),
  **P9 sumber baca SETUP** (menentukan dispatch normal vs input
  tak diketahui sesudah penimpaan yang diasumsikan). Ketiganya
  pertanyaan disassembly/layout sudut lain atau fakta donor;
  tidak satu pun bisa diputuskan model inert tambahan.
- **ΔU eksak 0,00pp.** U 0,6176377227799%, plafon S_b=1
  5,2048781706700%, jarak 59,382pp ke 60% (brutal89). Tidak ada
  vonis mati dibuka, tidak ada lead baru, tidak ada titik digeser:
  hasil run ini persis kelas yang brutal89 ramalkan untuk putaran
  offline berikutnya — pembuktian ulang mekanisme + pemetaan
  premis, bukan permukaan baru.
- Pengecualian 99%: (a) model transkripsi tabel, binary tidak
  dibuka run ini; keyakinan vonis binary = keyakinan premis
  P1–P7 laporan lama. (b) Referensi ketat §5 adalah konstruksi
  pembanding, bukan spesifikasi perangkat. (c) Cabang P8–P10
  dilaporkan dua arah; memilih satu cabang tanpa audit tambahan
  adalah tebakan. (d) Nol uji perangkat; tidak ada prosedur host
  yang diturunkan dari model abstrak ini dan tidak ada yang
  dianjurkan.

**Vonis akhir brutal91: model inert sudut D mentok pada batas
yang sama dengan brutal89. Akumulasi RX terkarakterisasi eksak
(2×512 = cap persis, byte OOB pertama di paket ketiga, overflow
iff jumlah sejak reset konsumen >0x400, field struct sendiri tak
tertimpa overflow maju; EP0 class-OUT 16×64 lewat cap 8 B dengan
syarat paket pertama ≥57 B), dispatcher pra-handshake persis
EP0 standard {0,1,5,6,8,9,10} + class CDC {0x20–0x23} dengan
vendor/reserved nol dan 24 cmd preloader serta registry DA1 tak
tercapai tanpa gerbangnya di semua cabang BFS, divergensi parser
exhaustif persis kelas ledger (679 pengabaian direction/
recipient EP0, 250 indeks string tak-tercek, nol kelas baru) —
dan urutan SETUP sesudah pointer EP0 tertimpa tidak terputuskan
dari tabel karena menuntut layout adjacency (P8) dan sumber baca
SETUP (P9) yang tidak dispesifikasi, dengan gerbang ring (P10)
sebagai premis ketiga. ΔU eksak 0,00pp, U tetap
0,6176377227799%, plafon 5,2048781706700%. Keyakinan tinggi pada
aritmetika/BFS/fuzz run ini; keyakinan vonis perangkat = nol
data, seperti sebelumnya.**
