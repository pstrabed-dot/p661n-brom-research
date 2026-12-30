# Brutal88 — Fuzz diferensial model parser cert/seccfg/GPT antar-implementasi (sisa brutal87 §3 / brutal83 §1.5)

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
prosedur host/flash/kirim/beli/login. Input = tupel field
abstrak inert yang sama ke dua model transkripsi tabel
laporan lama, bukan byte yang bisa diumpan ke perangkat:
cert ASN.1 preloader↔DA2 (brutal19), seccfg LK↔preloader
(brutal38), GPT kernel↔preloader (brutal16 + brutal10).
Satu-satunya binary yang dibuka run ini, karena tabel
lama tidak memuat spesifikasi terima/tolak `gpt_parse`
preloader: preloader acuan sha256 `44a9722d…717d9`
(cocok brutal19/38), disassembly audit saja
`gpt_parse 0x22475C` → inti `0x223FB8` + header-check
`0x223E58`. Skrip `/tmp/b88/model.py` sha256
`5e98988f…13d9d`, cek karakterisasi `/tmp/b88/check.py`
`9f64081c…afb9`, seed 88, exit 0.

## Vonis

**Sudut brutal83 §1.5 tertutup untuk tiga parser itu,
ΔU eksak 0,00pp, nol divergensi yang membuka jalur.**
Cert: PL↔DA2 beda persis satu kelas ledger lama
(OID.12 hash-list hanya DA2, brutal19 §4.1/§8) — 5.114
divergensi/1 jt tupel acak, semuanya kelas itu
(assert per kasus); semua cacat ASN.1 lain identik di
kedua implementasi, dan model PL adalah superset ketat
model DER-ketat referensi (62.334/1 jt diterima PL,
ditolak ketat, nol arah sebaliknya) persis daftar
brutal19 §9.1–9.4/9.9. Seccfg: divergensi LK↔preloader
persis yang brutal38 catat — dari 343 kasus exhaustif
yang spesifikasinya ada di tabel, 294 beda efek samping
(LK menulis storage, preloader tidak pernah) dan 42
beda state terbaca (major invalid + bak sah: LK
restore state bak, preloader default 1); nol kelas
baru. GPT: ini satu-satunya pasangan yang spesifikasinya
bertambah dari audit binary run ini — parser GPT
preloader ternyata jauh lebih longgar dari kernel:
tanpa cek GUID-null, tanpa cek start/end ≤ lastlba,
tanpa cek start≤end, LBA dipotong 32-bit, dan entri
`start_lba==0` menghentikan loop (bukan skip) —
karakterisasi tertutup di §3 terverifikasi 200.400
kasus, 0 mismatch. Tapi taint-nya storage internal
yang sudah dipercaya penuh (brutal10 §1.3): menulis
GPT internal mensyaratkan sudah punya tulis storage,
jadi divergensi ini kelas penyempitan taint persis
ramalan brutal83 §1.5, bukan permukaan pra-auth.
U tetap 0,6176377227799%, plafon S_b=1 tetap
5,2048781706700%, jarak ke 60% tetap 59,382pp
(brutal71/83/87).

## 1. Cert ASN.1: preloader vs DA2 (+ referensi DER-ketat)

Model dari brutal19 §2–§8: terima = parser lanjut
(bukan sig sah). Field abstrak: indeks OID, jumlah byte
panjang DER, content vs remaining, indefinite,
non-minimal, offset payload GFH vs total, content-length
OID vs harapan, duplikat OID, field di luar TBS,
panjang integer vs cap, panjang bitstring, panjang
hash/sig/modulus.

- **PL↔DA2: 5.114/1.000.000 divergensi, 100% satu
  kelas** — `oid_idx==12` diterima DA2, ditolak PL
  (batas idx 11 vs 12, brutal19 §4.1). Karakterisasi
  tertutup: divergensi ⇔ idx==12 ∧ sig==modulus==0x100
  ∧ ekstraktor lolos cap. Hash-list OID.12 DA2 yang
  len-nya bisa underflow (brutal19 §8) adalah isi
  kelas yang sama, bukan kelas kedua. Ukuran buffer
  cert beda (PL 0x1000, DA2 0x2000, brutal19 §2) tidak
  menghasilkan kelas terima/tolak beda di model —
  hanya menggeser titik OOB-read kelas yang sama.
- **PL vs DER-ketat** (referensi dari mitigasi brutal19
  §11, bukan implementasi perangkat): 62.334/1 jt
  diterima PL ditolak ketat, **0** diterima ketat
  ditolak PL (assert). Seluruh selisihnya kelas ledger:
  panjang DER num≤127/wrap/indefinite/non-minimal
  (§2), offset GFH tanpa cek ≤total (§3), memcmp OID
  tanpa content-length (§4.1), duplikat + field luar
  TBS (§5), integer kosong, hash ≠0x20 (§4.3). Fuzz
  model tidak bisa menemukan kelas di luar transkripsi
  — nilainya membuktikan daftar brutal19 konsisten dan
  lengkap *terhadap modelnya*, bukan terhadap binary.
- LK tidak punya parser cert ASN.1 yang sebanding:
  verifikasi LK adalah AVB/libavb (brutal18, safe-add
  u64, descriptor persis) — grammar beda, input sama
  tidak bermakna; kontrasnya kualitatif saja: implementasi
  LK ketat di tempat seclib PL/DA2 longgar, tapi keduanya
  storage/pasca-SLA, jadi tidak ada divergensi yang bisa
  dilintasi host pra-auth (brutal19 §1 taint map tetap).

## 2. Seccfg: LK vs preloader (exhaustif)

Model brutal38 §3–§4: major sah/tidak × bak
magic/hash × state major/bak ∈ {0,1,2,3,4,5,99} =
392 kasus; 49 kasus (major sah, bak magic sah tapi
hash salah) spesifikasinya tidak ada di tabel —
dikeluarkan sebagai tak-diketahui, tidak direka.
Sisa 343:

| Kelas | Kasus | Beda state | Beda efek samping |
|---|---|---|---|
| Major invalid, bak sah | 49 | 42 (bak state ≠1) | 49 (LK restore-tulis) |
| Keduanya invalid | 147 | 0 (sama-sama 1) | 147 (LK tulis default) |
| Major sah, bak magic salah | 98 | 0 | 98 (LK hapus bak) |
| Major sah, bak sah | 49 | 0 | 0 |

Karakterisasi tertutup: beda state ⇔ major invalid ∧
bak sah ∧ state_bak≠1; beda efek samping ⇔ bukan
(major sah ∧ bak sah). Versi/ukuran/`EEEE`/rentang
lock_state/sisa partisi di luar +0x78 diabaikan kedua
parser (brutal38 §1) — di model tidak menghasilkan
divergensi, konsisten. Ini persis vonis brutal38 dalam
bentuk hitungan: preloader baca-saja major-saja, LK
self-heal menulis; oracle dump pasca-heal tetap tidak
pasif. Nol kelas baru.

## 3. GPT: kernel vs preloader (audit binary terbatas)

Spesifikasi preloader dari disassembly run ini
(`0x223E58` header, `0x223FB8` inti, wrapper
`0x22475C` coba LBA 1 lalu alternate di last-LBA):

- Header: signature 8 B + CRC32 header atas
  `header_size` byte + `my_lba` == LBA yang diminta.
  **Tidak ada cap `header_size`** sebelum CRC membaca
  sejauh itu dari buffer header DRAM (arena +0x614A0,
  buffer entries +0x624A0, brutal10) — header_size
  besar = CRC membaca keluar buffer header, kelas
  OOB-read storage. Tidak ada cek revision, protective
  MBR, first/last usable di fungsi ini.
- Entries: `num_entries ≤ 0xC0`, `entry_size == 0x80`,
  total entries dibulatkan ke blksz ≤ 0x4000 (jadi
  num efektif ≤128 untuk blksz 512 maupun 4096 —
  num 129–192 lolos cek pertama, gugur cek ukuran),
  CRC32 entries wajib cocok. `partition_entry_lba`
  dipercaya sebagai alamat baca.
- Per entri: loop berhenti total pada entri pertama
  dengan `start_lba==0` (`0x2241C6–0x224204`, bukan
  skip); selain itu entri diterima tanpa cek GUID,
  tanpa cek start/end terhadap kapasitas, tanpa cek
  start≤end. Yang disimpan: `start` 32-bit rendah,
  `nr_sects = (end32+1−start32) mod 2^32`
  (`0x22425C–0x22429A`), atribut 32-bit rendah, nama.
  Batas akses sesudahnya hanya `partition_op`
  offset+len ≤ nr_sects×blksz (brutal10 §1.1) — nr_sects
  hasil wrap entri terbalik jadi raksasa, jadi cek itu
  tidak mengurung apa pun untuk entri seperti itu.

Model kernel dari brutal16 §3: skip bila GUID null /
start>lastlba / end>lastlba; entri terbalik diterima,
ukuran `(end−start+1) mod 2^64`. Fuzz grid 324 kasus:
261 divergensi (kelas tumpang-tindih, urutan prioritas
hitungan: GUID-null 144, di luar lastlba 68, terbalik
33, start==0 13, trunc32 3); acak 1 jt: 874.249 —
angka acak hanya cermin distribusi uji buatan, yang
mengikat karakterisasi tertutupnya, terverifikasi
200.400 kasus 0 mismatch:

- Kernel terima ⇔ ¬GUID-null ∧ start≤last ∧ end≤last.
  Preloader terima ⇔ start≠0. (Header sah diasumsikan
  sama; cek header beda kelas di atas.)
- Keduanya terima ⇒ ukuran sama ⇔ (start≤end ∧
  end−start+1<2^32) ∨ start=end+1 (ukuran 0 dua-duanya).
  Di luar itu: kernel wrap u64, preloader trunc/wrap
  u32 — beda nilai, sama-sama menerima.

Penilaian: divergensi nyata dan lebih tajam dari yang
tabel lama sebut (brutal10 hanya "dipercaya penuh"),
termasuk dua detail baru yang terukur run ini —
terminasi start==0 dan header_size tanpa cap — tapi
seluruhnya di dalam taint GPT storage internal.
Kernel memparse GPT kartu SD penyerang (brutal16,
dampak same-disk); preloader memparse GPT LU internal
yang isinya bukan taint host. Menulis GPT internal
adalah prasyaratnya, yaitu sudah punya yang dicari.
Tidak ada jalur dari divergensi ini ke pra-auth,
SLA, atau tulis bebas. GPT LK/DA2: tabel lama tidak
memuat spesifikasi parser-nya (DA2 hanya policy nama
sgpt/pgpt, brutal14) — tidak dimodelkan, tidak direka;
itu sisa cakupan yang dinyatakan, kelasnya sama.

## 4. Vonis ΔU + pengecualian

- **ΔU eksak 0,00pp.** U 0,6176377227799%, plafon
  5,2048781706700%, jarak 59,382pp (brutal71). Tidak
  ada titik digeser, vonis mati dibuka, atau lead baru:
  cert/seccfg divergensinya persis ledger, GPT
  divergensinya storage-trusted. Sudut brutal83 §1.5
  tertutup sebagai daftar divergensi terkarakterisasi,
  bukan eksploitasi — persis batas yang §1.5 tetapkan.
- Pengecualian 99%: (a) fuzz atas model transkripsi,
  bukan fuzz binary — divergensi nol di luar kelas
  ledger berarti tabel konsisten, bukan binary terbukti
  identik; satu-satunya spesifikasi baru dari binary
  adalah GPT preloader §3 (tiga fungsi, build acuan,
  hash di kepala). (b) 49 kasus seccfg bak-hash-salah
  dan parser GPT LK/DA2 tidak dispesifikasikan bahan —
  dikeluarkan, bukan diisi tebakan. (c) Model cert
  mengabstraksi sig/RSA/PSS sebagai gerbang terpisah
  (brutal19 §7 bersih); terima parser ≠ terima cert.
  (d) Keadaan unit (GPT/seccfg/cert asli, build) tetap
  nol data; faktor 0,90 ledger berlaku. (e) Nol uji
  perangkat; tidak ada prosedur yang diturunkan.

**Vonis akhir brutal88: fuzz diferensial model inert
yang sama ke dua implementasi menutup sisa brutal87 —
cert PL↔DA2 beda persis kelas OID.12 DA2 saja
(5.114/1 jt, assert per kasus) dengan semua cacat
ASN.1 brutal19 identik di keduanya; seccfg LK↔preloader
exhaustif 343 kasus terdefinisi beda persis kelas
brutal38 (294 efek samping tulis LK, 42 state restore,
karakterisasi tertutup); GPT kernel↔preloader beda
struktural dan terkarakterisasi penuh (kernel skip
GUID-null/di-luar-lastlba, preloader terima semua
start≠0 dengan trunc32 + terminasi start==0 +
header_size CRC tanpa cap dari audit binary terbatas
run ini) — tapi taint GPT preloader adalah storage
internal terpercaya, prasyaratnya sudah punya tulis
storage. ΔU eksak 0,00pp, U tetap 0,6176377227799%,
plafon 5,2048781706700%. Keyakinan tinggi pada
aritmetika fuzz + offset GPT run ini; keyakinan vonis
binary lain = keyakinan tabel brutal16/19/38.**
