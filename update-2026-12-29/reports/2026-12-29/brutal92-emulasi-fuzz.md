# Brutal92 — Emulasi/fuzz lanjutan: komposisi dispatcher + parser + TXWIN/EP0 (sudut 92-3)

Offline, HP tidak disentuh, tanpa PoC/payload/prosedur host/flash.
Bahan: `brutal91-emulasi-fuzz.md`, `brutal87-formal-model.md`,
`brutal88-parser-diferensial.md`. Yang baru run ini bukan
mengulang hitungan ketiganya, melainkan lapis yang belum
dikerjakan ketiganya: **komposisi** — product automaton
preloader+DA1+DA2+EP0 dengan semantik reset tak diketahui,
interleaving dua buffer TXWIN/EP0, permutasi layout abstrak,
GPT level-list (bukan per-entri), seccfg temporal
(urutan LK/preloader), cert level-urutan OID, dan matriks
sensitivitas asumsi. Input tetap kelas peristiwa/field abstrak
inert; pointer hanya kelas `orig/unknown` tanpa nilai.
Skrip+output `brutal92-work/model92.py`
(sha256 `ca0862c4…3f883`) + `brutal92-work/out92.json`
(sha256 `9f2faf23…1fc`), exit 0, ±0,2 dtk. DP interleaving
divalidasi brute-force panjang ≤6 (assert di skrip).

## Vonis

**Mentok, ΔU eksak 0,00pp, nol kelas divergensi pengubah
keputusan.** Tiga karakterisasi komposisi baru terukur, semuanya
konsekuensi tabel lama, bukan permukaan baru: (1) semantik
reset terfaktorisasi sempurna — dari 16 subset
{phase,ep0,flag,latch} yang dibersihkan reset, kelas hasil
ditentukan tiga dimensi independen (masuk DA1 tanpa D7 segar
⇔ flag tidak dibersihkan; latch selamat ⇔ latch tidak
dibersihkan; fase pasca-SLA selamat ⇔ phase tidak
dibersihkan), dimensi ep0 inert total (8/8 pasangan subset
yang beda hanya ep0 identik keadaan/transisi/kelas), dan di
**semua** 16 semantik: eksekusi pasca-SLA ⇒ sukses-SLA pernah
terjadi, eksekusi DA1 ⇒ D7-sukses pernah terjadi, 0 pelanggaran
(1.264 keadaan + 6.104 transisi terhitung lintas subset).
Reset karena itu tidak bisa menciptakan otorisasi dalam model;
ia hanya bisa mempertahankan otorisasi/flag/latch yang sudah
ada — kelasnya persistensi/DoS, bukan bypass. (2) GPT
level-list: divergensi terima kernel↔preloader pada list
panjang ≤5 (3.906 list) terkarakterisasi tertutup 0 mismatch —
divergensi ⇔ ada entri terminator `start==0` atau entri
GUID-null/di-luar-range sebelum terminator pertama; entri sah
sesudah terminator ter-shadow untuk preloader tapi terlihat
kernel (1.890/3.906 list uji; distribusi uji buatan, yang
mengikat karakterisasinya). Taint tetap GPT storage internal
terpercaya (brutal88), prasyaratnya sudah punya tulis storage.
(3) Seccfg temporal: kelas tak-terdefinisi brutal88 (49 kasus
major sah + bak magic sah hash salah) bersifat menyerap —
0 dari 1.519 pasangan input-unknown × urutan {LK,preloader}
panjang ≤4 yang memuat LK teresolusi dalam model — dan
sebaliknya terjangkau dari kelas terdefinisi: 49 kasus
(major invalid, bak magic sah hash salah) sesudah satu langkah
LK masuk kelas tak-terdefinisi **bila** tulis-default LK tidak
membersihkan bak; 0 bila membersihkan. Itu satu-satunya
premis komposisi baru yang terisolasi run ini, dan kelasnya
tetap state seccfg storage, bukan gerbang pra-auth. Sisanya
mengkonfirmasi: interleaving dua buffer tidak menciptakan
akumulasi silang dalam model offset-terpisah, layout adjacency
tetap premis eksogen (permutasi hanya menghitung ruang
kemungkinan, bukan probabilitas), dan matriks 10 asumsi tak
diketahui (1.024 kombinasi) menunjukkan nol kombinasi yang
menciptakan handler storage pra-auth — yang bisa mengubah itu
hanya premis transkripsi registry brutal87 di luar matriks.
U tetap 0,6176377227799%, plafon S_b=1 tetap
5,2048781706700%, jarak ke 60% tetap 59,382pp.

## 1. Product automaton + semantik reset (baru)

Mesin gabungan fase {enum, configured, preloader, DA1,
DA2-pra, DA2-pasca, dead} × ep0 × flag-DA × latch-DA1 ×
latch-DA2 × riwayat {D7, SLA} × kesegaran {D7, SLA} ×
eksekusi {DA1, pasca}. Transisi dari premis brutal91 P4/P6,
brutal87 §1; satu asumsi komposisi dinyatakan eksplisit:
**A-load** DA2-pra terjangkau dari DA1 tak-terlatch (bahan
tidak menspesifikasi transisi muat DA1→DA2; cabang ini
dimasukkan juga ke matriks §5). Peristiwa reset
diparameterkan 16 subset dari {phase, ep0, flag, latch} yang
dibersihkan; riwayat pengamat tidak pernah dibersihkan.

| Hasil BFS per subset | Rentang 16 subset |
|---|---|
| Keadaan tercapai | 22–190 |
| Transisi | 106–912 |
| Pelanggaran invarian otorisasi | **0 di semua subset** |

Karakterisasi tertutup (terverifikasi 16/16 subset, tiap
kelas tepat 2 subset karena dimensi ep0 duplikat inert):

- Masuk DA1 tanpa D7 segar sejak reset terakhir ⇔ `flag`
  tidak dibersihkan reset. Reset di antara D7-sukses dan
  lompatan D5 tidak menghalangi apa pun bila flag selamat;
  bila flag dibersihkan, D7 segar wajib lagi. Tidak ada
  semantik reset yang memberi flag tanpa D7 pernah terjadi.
- Latch DA1/DA2 selamat reset ⇔ `latch` tidak dibersihkan
  (8/16 subset). Latch yang selamat = penolakan menetap
  sesudah reset, kelas DoS/persistensi.
- Fase pasca-SLA selamat reset ⇔ `phase` tidak dibersihkan
  (8/16 subset). Bila phase dibersihkan, masuk pasca lagi
  menuntut rantai penuh D7→DA1→DA2-pra→sukses-SLA lagi dalam
  model; tidak ada jalan pintas reset.
- Invarian yang bertahan di semua semantik:
  `eksekusi pasca ⇒ sukses-SLA pernah`, `eksekusi DA1 ⇒
  D7-sukses pernah`, vendor/reserved EP0 tidak mengubah
  keadaan apa pun di fase mana pun (transkripsi brutal91 P4
  diperluas ke semua fase product — bila EP0 vendor ternyata
  dilayani di fase DA, itu mematahkan premis P4, bukan
  temuan model ini).

Nilai run ini: pertanyaan "reset/usb_init menginisialisasi
ulang apa" (brutal91 §6.3, tak terputuskan) kini terpetakan
penuh — jawaban apa pun dari audit/donor hanya memilih satu
dari 8 kelas efektif di atas, dan tidak satu pun kelasnya
membuka otorisasi. Yang tetap tak diketahui adalah subset
mana yang benar di binary; itu audit, bukan fuzz.

## 2. TXWIN/EP0 dua buffer + layout (komposisi)

- **Interleaving eksak DP** urutan panjang ≤20 atas alfabet
  kelas {bulk-512, ep0-64, konsumen-bulk, konsumen-ep0}
  (offset terpisah: bulk mulai 0, EP0 mulai 8 pasca-SETUP
  state-1; total 1.466.015.503.701 urutan): overflow bulk
  saja 721.308.869.824, EP0 saja 103.778, keduanya 18.924,
  tidak keduanya 744.706.511.175. Angka absolut adalah
  cermin alfabet uji; yang mengikat: (a) tidak ada akumulasi
  silang — overflow tiap kanal persis fungsi jumlah kanal itu
  sejak konsumennya sendiri (konsisten brutal91 §2, kini
  untuk dua kanal bersamaan); (b) overflow keduanya menuntut
  minimum 3+16=19 peristiwa append tanpa konsumen di
  antaranya (aritmetika brutal91), jadi mustahil di urutan
  ≤18; (c) cabang offset-bersama (satu offset untuk dua
  kanal — **bukan** premis bahan, sensitivitas saja) berbeda
  klasifikasi pada 350.170.990.763 urutan: bila audit kelak
  menunjukkan offset memang terpisah per URB seperti premis
  brutal91 P1–P3, seluruh divergensi cabang itu gugur.
- **Ambang EP0 eksak**: ukuran paket data pertama 0–64
  exhaustif, state bertahan ⇔ ukuran ≥57 (8 nilai: 57–64),
  dan untuk kedelapannya tambahan paket 64 B minimum menuju
  lewat cap sama: 15, total 16 paket (brutal91 §2
  terkonfirmasi bentuk tabel penuh; ukuran pertama yang
  lebih besar tidak mengurangi jumlah paket karena cap
  0x400 dan langkah 64).
- **Wrap offset**: lebar field offset tidak ada di bahan;
  sensitivitas 16-bit → wrap sesudah 128 paket bulk-512,
  32-bit → 8.388.608 paket; byte OOB pertama di paket
  ketiga pada kedua lebar. Wrap karena itu tidak pernah
  mendahului OOB dalam model — kelas self-limiting lewat
  wrap gugur untuk kedua lebar, tanpa perlu tahu lebar
  sebenarnya.
- **Permutasi layout**: 24 urutan linear abstrak
  {data-RX, struct-EP0, data-EP0, objek-lain}: struct-EP0
  sesudah data-RX pada 12/24, sesudah data-EP0 12/24,
  sesudah salah satu 16/24, sesudah keduanya 8/24, pertama
  (tak terjangkau overflow maju mana pun) 6/24, persis
  sesudah data-RX 6/24. **Ini hitungan ruang kemungkinan,
  bukan probabilitas** — layout binary bukan undian seragam;
  12/24 tidak boleh dibaca 50%. Premis P8 brutal91 tetap
  eksogen penuh; yang ditambah run ini hanya peta kelasnya:
  overflow EP0 dan overflow bulk menjangkau himpunan target
  yang berbeda kecuali pada 8/24 urutan struct-sesudah-
  keduanya, jadi kedua jalur tulis tidak saling menggantikan
  sebagai bukti adjacency.
- Konsumen tiap paket (cabang koreksi brutal91 gabungan):
  offset bulk maksimum 512 < cap 0x400, overflow bulk tak
  tercapai — konsisten, tidak diulang sebagai temuan.

## 3. Parser level komposisi (cert/seccfg/GPT)

- **GPT list** (tipe entri abstrak A sah-keduanya, B
  GUID-null, C `start==0`, D di-luar-range, E terbalik;
  list panjang ≤5, 3.906 list): identik persis 6 list
  (semua-A, panjang 0–5); divergensi terima 3.843,
  divergensi ukuran entri-E yang diterima keduanya 1.771,
  shadowing pasca-terminator 1.890, entri ekstra preloader
  (B/D sebelum terminator) 2.562. Karakterisasi tertutup
  0 mismatch: divergensi terima ⇔ C hadir ∨ (B/D sebelum C
  pertama); divergensi ukuran ⇔ E sebelum C pertama;
  shadowing ⇔ entri diterima-kernel sesudah C pertama.
  Konsekuensi yang belum dinyatakan brutal88: satu entri C
  di awal membuat **seluruh** sisa list tak terlihat
  preloader sementara kernel melihatnya — divergensi
  list-level maksimum bukan per-entri. Kelas taint tidak
  berubah: GPT internal terpercaya, menulisnya prasyarat
  (brutal88 §3). `num_entries` 0–255 × blksz {512,4096}:
  diterima tepat 129 nilai (0–128) di kedua blksz, 64 nilai
  (129–192) lolos cek `≤0xC0` tapi gugur cek ukuran —
  aritmetika brutal88 terverifikasi exhaustif. Span buffer
  header ke buffer entries 0x1000 (offset brutal88);
  sweep `header_size` 0–8191: 4.097 nilai ≤0x1000, 4.095
  di atasnya — hanya aritmetika span, ukuran buffer header
  sebenarnya tidak ada di bahan.
- **Seccfg temporal** (392 input brutal88, 343 terdefinisi,
  49 tak-terdefinisi; urutan {LK, preloader} panjang ≤4,
  31 urutan): state sesudah LK lalu preloader = state LK
  pada 343/343; LK sesudah preloader = LK langsung 343/343
  (preloader baca-saja, komposisi tidak menambah efek);
  LK idempoten state 294/343, idempoten storage 245/343.
  Dua kelas tak-idempoten terkarakterisasi: 49 kasus
  (major invalid, bak magic salah hash sah) berubah storage
  pada LK kedua (hapus bak) tanpa berubah state; 49 kasus
  (major invalid, bak magic sah hash salah) **masuk kelas
  tak-terdefinisi pada LK kedua** bila tulis-default tidak
  membersihkan bak (0 bila membersihkan) — premis baru
  terisolasi, kelas state-storage. Kelas tak-terdefinisi
  asal menyerap: 49 input × 31 urutan = 1.519 pasangan,
  0 teresolusi oleh urutan yang memuat LK; urutan
  preloader-saja membaca major tanpa menyelesaikan apa pun.
  Tidak ada urutan komposisi yang mengubah vonis brutal88.
- **Cert urutan OID** (alfabet indeks {0,1,11,12,13},
  panjang ≤5, 3.906 urutan; syarat lain diasumsikan lolos
  seperti brutal88): divergensi PL↔DA2 1.001 urutan,
  karakterisasi 0 mismatch — divergensi ⇔ indeks 12 hadir
  ∧ 13 absen, persis kelas OID.12 brutal88 di level urutan;
  urutan duplikat diterima keduanya 348. Urutan/duplikasi
  tidak menciptakan kelas kedua. Bound buffer sweep ukuran
  0–0x3000 (12.289 nilai): 4.096 nilai melewati bound PL
  0x1000 saja, 4.096 melewati keduanya, 4.097 tidak
  keduanya — divergensi bound, bukan terima/tolak, persis
  catatan brutal88 terkuantifikasi.

## 4. Katalog invarian + falsifier

| Invarian (dalam model) | Bergantung premis | Falsifier |
|---|---|---|
| Eksekusi pasca-SLA ⇒ sukses-SLA pernah, semua semantik reset | brutal87 P1–P5 | registrasi registry liar / match tak-exact |
| Eksekusi DA1 ⇒ D7-sukses pernah, semua semantik reset | brutal91 P6 | penulis flag kedua |
| Reset hanya mempertahankan, tak menciptakan otorisasi | transisi §1 | handler reset yang menyetel flag/latch/fase |
| Overflow kanal ⇔ jumlah kanal sejak konsumennya >0x400, tanpa silang | brutal91 P1–P3 | offset bersama / konsumen parsial |
| Wrap offset tak mendahului OOB (lebar 16/32) | cap 0x400 | cap efektif jauh lebih besar |
| Divergensi GPT list ⇔ C ∨ B/D-sebelum-C | brutal88 §3 | skip (bukan terminasi) di binary lain |
| Unknown seccfg menyerap; defined→unknown 49 bersyarat bak | brutal88 §2 | spesifikasi bak-hash-salah dari audit |
| Divergensi cert urutan ⇔ 12 hadir ∧ 13 absen | brutal88 §1 | batas indeks beda di build unit |

## 5. Matriks sensitivitas asumsi

10 premis tak diketahui {layout adjacency, sumber baca
SETUP, gerbang ring-URB, konsumen tiap paket, reset
membersihkan flag, reset membersihkan latch, EP0 dilayani
selama fase DA, offset bersama, SET_ADDRESS status-stage,
A-load DA2 dari DA1 tak-terlatch} = 1.024 kombinasi.
Predikat model "pointer EP0 unknown terjangkau jalur bulk"
benar pada 128/1.024 kombinasi (persis layout ∧ ¬ring-URB ∧
¬konsumen-tiap-paket; hitungan kombinatorial, bukan
probabilitas) dan hanya 3 premis itu yang flip-nya mengubah
predikat. Predikat "handler storage pra-auth terjangkau"
benar pada **0/1.024** kombinasi dan nol flip tunggal
mengubahnya: tidak ada resolusi premis-premis tak diketahui
ini, sendiri atau bersama, yang menciptakan permukaan
storage dalam model. Satu-satunya yang bisa adalah premis
di luar matriks — transkripsi registry/latch brutal87
P1–P6 salah di binary unit. Itu batas eksak nilai fuzz
lanjutan: ruang asumsi yang tersisa sudah terpetakan dan
tidak memuat keputusan.

## 6. Batas model vs hardware + vonis akhir

Batas brutal91 §6 berlaku penuh dan tidak menyusut run ini:
pengiriman paket/DMA, layout nyata, semantik sesudah
penimpaan, timing, build unit, dan isi handler di bawah
dispatcher tidak dimodelkan dan tidak bisa diputuskan dari
bahan ini. Tambahan batas run ini: (a) A-load dan cabang
offset-bersama adalah sensitivitas yang dinyatakan, bukan
premis bahan; (b) distribusi list/urutan uji buatan —
angka divergensi mentah bukan frekuensi lapangan, yang
mengikat karakterisasi tertutupnya; (c) permutasi layout
dan matriks asumsi menghitung ruang kemungkinan, bukan
probabilitas; (d) binary tidak dibuka run ini, keyakinan
vonis binary = keyakinan premis brutal87/88/91.

- **ΔU eksak 0,00pp.** U 0,6176377227799%, plafon S_b=1
  5,2048781706700%, jarak 59,382pp ke 60%. Tidak ada vonis
  mati dibuka, tidak ada lead baru, tidak ada titik
  digeser. Tiga karakterisasi komposisi baru (faktorisasi
  semantik reset 16→8 kelas efektif dengan otorisasi tak
  pernah diciptakan reset; shadowing GPT list-level;
  seccfg unknown menyerap + defined→unknown 49 bersyarat
  bak) semuanya kelas persistensi/storage-terpercaya,
  persis batas yang brutal87/88/91 ramalkan.

**Vonis akhir brutal92: lapis komposisi mentok di batas
yang sama. Product automaton preloader+DA1+DA2+EP0 atas
16 semantik reset (1.264 keadaan, 6.104 transisi, 0
pelanggaran) membuktikan dalam model reset hanya bisa
mempertahankan flag/latch/fase pasca yang sudah ada —
kelas hasil terfaktorisasi tiga dimensi independen, dimensi
ep0 inert 8/8 — dan tidak pernah menciptakan otorisasi;
interleaving dua buffer (DP eksak 1.466.015.503.701 urutan
panjang ≤20, tervalidasi brute ≤6) tanpa akumulasi silang,
ambang EP0 ≥57 dengan total 16 paket untuk kedelapan
ukuran, wrap offset tak mendahului OOB di lebar 16/32,
permutasi layout 24 hanya memetakan ruang adjacency tanpa
probabilitas; parser komposisi terkarakterisasi tertutup
0 mismatch (GPT list 3.906: divergensi ⇔ terminator ∨
ekstra-sebelum-terminator, shadowing 1.890; seccfg temporal
343/343 konvergen state, unknown 49 menyerap 0/1.519
teresolusi dan terjangkau dari 49 defined bersyarat bak;
cert urutan 3.906: divergensi 1.001 ⇔ OID.12 tanpa 13);
matriks 10 asumsi/1.024 kombinasi nol yang menciptakan
storage pra-auth. ΔU eksak 0,00pp, U tetap
0,6176377227799%, plafon 5,2048781706700%. Keyakinan tinggi
pada aritmetika/BFS/DP run ini; keyakinan vonis perangkat
= nol data, seperti sebelumnya.**
