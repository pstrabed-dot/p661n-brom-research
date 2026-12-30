# Brutal87 — Model formal/simbolik dispatcher+registry + fuzz diferensial parser antar-generasi (sudut brutal83 §1.4–1.5)

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
prosedur host/flash/kirim/beli/login. Bahan: tabel laporan
lama saja — brutal83 §1.4–1.5 (sudut), brutal21
(dispatcher preloader 24 cmd), brutal27 (registry+latch
DA1), fuzz-da2-praauth (registry pra/besar DA2, latch,
transport), brutal14 (registry besar pasca-SLA 12 major +
28 devctrl efektif), brutal29 (diff generasi 2023↔2024),
brutal54 (fuzz model lama), brutal65/71 (reachability,
U). Tidak ada binary dibuka run ini; tidak ada solver
SMT terpasang (z3 absen, dicek run ini, tidak diinstall)
— yang dijalankan: model keadaan inert + BFS exhaustif
atas abstraksi berhingga (prosedur keputusan untuk model
itu) + bukti invarian induktif + aritmetika simbolik
tertutup + fuzz diferensial model parser. Skrip+output
di `/tmp/b87/` (model.py sha256 `89ff245e…37e09b`,
out.json `e3217415…c8f51bf`, seed 87, exit 0, ±9 dtk);
model abstrak kode/status saja, nol byte urutan host.

## Vonis

**Sertifikat untuk vonis lama terbit — bersyarat
premis transkripsi tabel, dan ΔU eksak 0,00pp.**
Dalam model keadaan yang ditranskrip dari tabel
brutal21/27/14/29 + fuzz-da2: (1) handler pasca-SLA
DA2 **tidak tercapai** tanpa peristiwa sukses-SLA
eksogen — BFS pra-auth exhaustif 4 keadaan × 28
transisi, 0 pelanggaran, fase pasca tidak pernah
masuk; dengan peristiwa sukses-SLA dimasukkan, BFS
8 keadaan × 64 transisi membuktikan setiap eksekusi
pasca didahului sukses-SLA itu, latch+ fase monoton
naik, nol transisi pembersih. (2) Preloader: lompatan
D5 dalam model hanya dari flag=1, flag hanya disetel
peristiwa D7-sukses (BFS 2 keadaan × 52 transisi
kelas-cmd, 0 pelanggaran). (3) DA1: irisan registry
hidup (20 kode 2024, 21 kode 2023) dengan kelas
handler storage/partisi pasca-SLA = **∅ di kedua
generasi** — keterjangkauan storage dari registry DA1
nol secara himpunan, bukan sekadar tak teramati.
(4) Fuzz diferensial parser antar-generasi menemukan
**persis divergensi yang sudah di ledger, nol baru**:
registry pra-SLA DA2 identik (0 divergensi / 999.931
kode uji), DA1 beda tepat satu kode baca-status
2023, validator ram_test 2023⊋2024 dengan karakterisasi
tertutup persis kelas wrap yang brutal29 catat,
bounds-check pasca-SLA 2024 yang brutal29 catat,
transport/latch identik. U tetap 0,6176377227799%,
plafon S_b=1 tetap 5,2048781706700%, jarak ke 60%
tetap 59,382pp (brutal71/83). Ini persis hasil yang
brutal83 §1.4 ramalkan: pembuktian ulang mekanisme,
bukan permukaan baru — nilainya menaikkan vonis
"reachability pra-SLA nol" dari enumerasi manual
menjadi teorema atas model eksplisit, dengan premisnya
disebut satu-satu (§4) supaya jelas bagian mana yang
tetap bertumpu pada disassembly lama.

## 1. Model keadaan inert (transkripsi tabel → mesin)

Tiga mesin abstrak, input = kelas peristiwa, bukan
byte: kode tak dikenal / handler terdaftar berstatus
{ok, melatch, exempt} / peristiwa autentikasi eksogen
{sukses, gagal} / handler sekali-pakai.

- **DA2**: keadaan `(fase∈{pra,pasca}, latch, aio)`.
  Registry pra hidup = {dispatcher devctrl, 4 devctrl
  incl. handler SLA + all-in-one} (fuzz-da2 §1);
  registry besar = 12 major + 28 devctrl efektif 2024
  / 32 efektif 2023 (brutal14 §1–2, brutal29 §2.3),
  terdaftar hanya oleh transisi sukses-SLA. Kode
  pasca di fase pra = tak terdaftar → sentinel exempt,
  tanpa eksekusi, tanpa latch. Latch=1 → handler
  ditolak pra-eksekusi kecuali pengecualian yang tak
  terdaftar (0x40015) / shutdown pasca. Sukses-SLA
  adalah satu-satunya transisi `pra→pasca`; gagal-SLA
  melatch. All-in-one kedua melatch.
- **DA1**: keadaan `(latch)` + himpunan registry hidup
  20 (2024) / 21 (2023, +1 baca-status RPMB)
  (brutal27 §2, brutal29 §2.1); tidak ada fase SLA,
  tidak ada handler storage di himpunan (diuji §2).
- **Preloader**: keadaan `(flag_DA, hidup)`, 24 cmd
  brutal21 §2 sebagai kelas + tak dikenal; flag hanya
  disetel kelas D7-sukses, D5 terminal dua arah dan
  hanya melompat bila flag=1, 0x80/0x95/D7-gagal
  terminal, cmd lain flag-netral.

Premis transkripsi yang mengikat model ke binary
(semuanya dari laporan lama, tidak diverifikasi ulang
run ini): **P1** caller tunggal registry_besar di
cabang sukses handler SLA + nol literal pointer ke
registry/sla_verify (fuzz-da2 §1); **P2** predikat
SLA-enabled konstanta 1 → tail registry_besar dari
registry_pra mati (fuzz-da2 §1, brutal29 §2.2);
**P3** exact-match kode, sentinel sebelum match, nol
indeks/mask dari id host (fuzz-da2 §2, brutal27 §3);
**P4** penulis latch tunggal set-1, nol penulis 0
selain zero-BSS, literal latch hanya di pool dua
dispatcher tiap binary (brutal27 §3.3, brutal29 §3);
**P5** daftar registry per generasi persis tabel
brutal14/27/29; **P6** flag preloader penulis tunggal
D7-sukses, pembaca tunggal gerbang D5, tak pernah
direset dispatcher (brutal21 §3).

## 2. Bukti keterjangkauan (BFS exhaustif + invarian)

Hasil jalan run ini (model.py di atas):

| Mesin | Ruang | Hasil |
|---|---|---|
| DA2 pra-auth (sukses-SLA dikeluarkan dari alfabet) | 4 keadaan tercapai, 28 transisi | eksekusi pasca **0**, fase pasca **0**, pelanggaran 0 |
| DA2 penuh | 8 keadaan, 64 transisi | 4 transisi eksekusi pasca, **semuanya** dari keadaan yang riwayatnya memuat sukses-SLA; latch/fase tak pernah turun; pelanggaran 0 |
| Preloader | 2 keadaan hidup, 52 transisi kelas | 1 transisi lompat D5, hanya flag=1 sesudah D7-sukses; pelanggaran 0 |
| DA1 himpunan | registry ∩ kelas storage {download/upload/format/write/read/format-part/OTP/efuse} | **∅** 2023 dan 2024 |

Invarian induktif (bentuk simbolik teorema yang sama,
berlaku untuk urutan input sepanjang apa pun, bukan
hanya BFS): `I(s) ≡ fase=pasca ⇒ sukses-SLA pernah
terjadi ∧ latch monoton ∧ aio monoton`. Basis: keadaan
awal pra, latch=0. Langkah: per kasus input §1 —
satu-satunya transisi yang mengubah fase adalah
sukses-SLA itu sendiri; kode pasca di fase pra jatuh
sentinel (P3+P5); latch hanya 0→1 (P4); tidak ada
input kelas yang menulis fase/latch turun. Maka
`eksekusi handler pasca-SLA ⇒ sukses-SLA mendahului`
untuk semua jejak model. BFS exhaustif adalah cek
mekanis invarian itu atas abstraksi berhingga;
keduanya membuktikan hal yang sama di dua bentuk.
Analog preloader: `flag=1 ⇒ D7-sukses pernah terjadi`
(P6), lompatan mensyaratkan flag. Analog DA1 bukan
temporal tapi himpunan: tanpa anggota storage di
registry, tidak ada jejak dispatcher yang mengeksekusi
storage — konsisten brutal65 (mekanisme storage ada
dan terinit, pintu host-nya yang tidak ada).

Yang **tidak** dibuktikan model: bahwa premis P1–P6
benar di binary unit (itu disassembly lama atas build
acuan), perilaku di bawah handler (parser blob,
transport byte, heap, MMIO), dan jalur di luar
dispatcher (TXWIN/EP0, boot_to wrap, QMU) — model ini
sengaja hanya dispatcher+registry sesuai sudut
brutal83 §1.4. Sertifikatnya berbunyi: *jika* tabel
lama benar, *maka* reachability pra-auth nol bukan
kebetulan enumerasi melainkan konsekuensi struktural;
satu-satunya cara mematahkannya adalah mematahkan
premis (registrasi liar, penulis latch/flag kedua,
match tak-exact) — dan tiap premis sudah berupa klaim
scan yang bisa difalsifikasi per binary.

## 3. Fuzz diferensial parser model antar-generasi

Input sama ke model parser 2023 vs 2024 dari tabel
brutal29; divergensi = beda terima/eksekusi.

| Parser model | Uji run ini | Divergensi |
|---|---|---|
| Registry exact-match DA2 pra-SLA | 999.931 kode (himpunan±1 + 1 jt acak u32, seed 87) | **0** — permukaan pra identik, brutal29 §2.2 terkonfirmasi bentuk model |
| Registry DA1 | kode sama | tepat **1**: kode baca-status ekstra 2023; nol divergensi lain |
| Registry major DA2 pasca | himpunan 12 vs 12 | 0; devctrl efektif 32 vs 28 (4 ekstra 2023, semua pasca, brutal29 §2.3) |
| Validator ram_test (D,S,Z u64) | grid batas 1.331 + 1 jt acak u64 | grid 127, acak 117.783 — **semua** 2023-terima/2024-tolak kelas wrap; 2024⊆2023 selalu (0 kontra-contoh) |
| Predikat latch status | rentang C 131.072 nilai + 2 jt acak u32 vs bentuk tertutup | exempt persis {0xC0010003, 0xC0010004}; 0 mismatch |
| Transport recv (magic/len/cap) | 189 kasus batas | tulis>cap **0**; model kedua generasi identik menurut premis brutal29 §4 (bukan temuan independen) |
| Bounds-check pasca (write_otp offset≤size; set_rsc offset<size) | 64 pasangan batas | divergensi 27 / 37 pasangan, semua arah 2024-menolak — pasca-SLA saja, brutal29 §5.2 |

Karakterisasi simbolik tertutup dua parser:

- **Latch**: `(s+0x3FFEFFFD) mod 2^32 ≤ 1` ⇔
  `s ∈ {0xC0010003, 0xC0010004}` (geseran modular
  bijektif), jadi melatch ⇔ `s∧0xC0000000=0xC0000000`
  ∧ s bukan dua exempt itu — persis brutal27 §3.1,
  kini bentuk tertutup, identik 4 binary (brutal29 §3).
- **ram_test**: divergensi ⇔ `S≤D ∧ S+Z>2^64−1 ∧
  (S+Z) mod 2^64 ≤ D`. Arah ⇒: terima-2023 memberi
  dua klausa pertama/ketiga; tanpa wrap kedua
  validator setara (`S+Z≤D ⇔ D≥S∧D≥Z∧D−Z≥S`), jadi
  divergensi memaksa wrap. Arah ⇐: wrap + dua klausa
  = terima-2023, dan tolak-2024 karena `Z>D` atau
  `S>D−Z` (wrap ⇒ `S+Z>D` ⇒ salah satunya). Slice
  `D=0` (sebelum init_dram): terima di kedua generasi
  persis `(S,Z)=(0,0)` dari grid — jalur sesi sah
  brutal27/29 tidak beda generasi, divergensi hanya
  hidup sesudah init_dram sukses dan kelasnya
  destruktif/latch (brutal29 §5.1), bukan kontrol.

Parser cert/seccfg/GPT antar-implementasi (LK vs
preloader vs DA2, disebut brutal83 §1.5) **tidak**
dikerjakan run ini: tabel lama di folder tidak memuat
spesifikasi terima/tolak kedua implementasi dalam
bentuk yang bisa ditranskrip tanpa membuka binary —
membangunnya dari ingatan akan melanggar premis
"dari tabel laporan lama". Dicatat sebagai sisa
sudut §1.5 yang belum tertutup, kelasnya tetap
penyempitan taint storage/pra-gerbang, bukan jalur
unbrick unit yang sudah brick (brutal83 §1.5).

## 4. Vonis sertifikat vonis lama + ΔU

- **Bersertifikat (dalam model, premis P1–P6)**:
  reachability handler pasca-SLA pra-auth = 0
  (fuzz-da2, brutal65/71); satu gerbang D7→D5
  preloader (brutal21); registry DA1 tanpa storage
  (brutal27/65); latch tak bisa dibersihkan dan
  exempt persis dua kode (brutal27/29); permukaan
  pra-SLA antar-generasi identik kecuali satu
  baca-status DA1-2023 (brutal29).
- **Tidak naik kelas**: semua yang di luar
  dispatcher+registry — TXWIN/EP0 (termasuk OOB
  indeks string brutal21, di luar model ini), wrap
  boot_to/recv-DMA, parser blob/OAEP terdalam,
  QMU/g/S_b/w_i, keadaan unit. Model tidak menyentuh
  pengali yang mengikat (brutal83 §4).
- **ΔU eksak 0,00pp.** U kontinuitas tetap
  0,6176377227799%, plafon S_b=1 tetap
  5,2048781706700%, jarak ke 60% 59,382pp /
  54,795pp di plafon (brutal71). Tidak ada titik
  digeser, tidak ada vonis mati dibuka, tidak ada
  lead baru. Nilai run ini murni standar bukti:
  vonis reachability kini punya teorema+premis
  eksplisit yang bisa diserang per premis, bukan
  hanya enumerasi cmp-per-cmp + closure manual
  (persis kekurangan yang brutal83 §1.4 sebut).

## 5. Pengecualian eksplisit (99%)

(a) Model ditranskrip dari tabel laporan lama; binary
tidak dibuka run ini, jadi sertifikat bersyarat
P1–P6 dan build acuan laporan-laporan itu — build
unit bisa beda (faktor 0,90 ledger). (b) Abstraksi
menghapus isi handler, transport byte, timing, heap,
MMIO, dan jalur non-dispatcher; "tidak tercapai"
berlaku di dalam abstraksi itu. (c) BFS exhaustif atas
abstraksi berhingga + invarian induktif, bukan
eksekusi simbolik binary (angr/z3 tidak jalan/absen
di VM, brutal54 + cek run ini); klaim "formal" di
judul = formal atas model. (d) Fuzz diferensial
adalah fuzz model parser dari tabel brutal29, bukan
fuzz binary; divergensi nol berarti tabel kedua
generasi konsisten, bukan binary terbukti identik.
(e) Parser cert/seccfg/GPT antar-implementasi belum
dikerjakan (§3). (f) Nol uji perangkat; tidak ada
prosedur host yang bisa diturunkan dari model abstrak
ini dan tidak ada yang dianjurkan.

**Vonis akhir brutal87: sudut brutal83 §1.4 tertutup
sebagai sertifikat bersyarat — model keadaan inert
dari tabel brutal21/27/14/29 + fuzz-da2 membuktikan
(BFS exhaustif pra-auth 4 keadaan/28 transisi nol
eksekusi pasca + invarian induktif fase⇒sukses-SLA,
preloader flag⇒D7-sukses, registry DA1∩storage=∅
kedua generasi) bahwa handler pasca-SLA tak tercapai
pra-auth dalam model, dengan enam premis transkripsi
eksplisit sebagai satu-satunya titik serang. Sudut
§1.5 tertutup separuh: fuzz diferensial parser model
antar-generasi (999.931 kode registry, 1 jt tripel
ram_test, 2 jt status latch) menemukan persis
divergensi ledger lama — pra-SLA identik, satu
baca-status DA1-2023, wrap ram_test 2023 dengan
karakterisasi tertutup, bounds-check pasca 2024 —
nol divergensi baru; parser cert/seccfg/GPT
antar-implementasi tetap sisa karena tabel lama tak
cukup untuk transkripsi. ΔU eksak 0,00pp, U tetap
0,6176377227799%, plafon 5,2048781706700%. Keyakinan
tinggi pada aritmetika/BFS run ini; keyakinan vonis
binary = keyakinan premis P1–P6 laporan lama.**
