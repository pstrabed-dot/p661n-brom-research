# Fuzz/audit tuntas DA2 pra-auth + transport P661N — 29 Des 2026

Offline/read-only, HP tidak disentuh. Biner: `da2_region.bin` 421980 byte,
sha256 `484627c1…fbb0` (dihitung ulang, cocok jalur-1/4), VA = 0x40000000+off.
Metode run ini: disassembly Thumb-2 sendiri (Capstone 5.0.7) registry,
dispatcher, recv inti, 4 handler pra-SLA, get_random, sla_verify, RSA chunk;
scan BL encoding manual seluruh region (linear sweep desync di literal pool);
fuzz model transport/state/RSA-aritmetika (`fuzz_model_da2.py`,
output `fuzz-model-da2.txt`). Unicorn tidak tersedia di pytools, jadi
emulasi biner handler TIDAK dijalankan — fuzz-nya model dari disassembly,
disebut eksplisit supaya tidak diklaim lebih.

## Vonis ringkas

Tidak ditemukan primitif baca/tulis partisi pra-SLA, tidak ada perintah
tak terdaftar yang bisa dipanggil lewat id mentah, tidak ada jalan
melewati `sla_verify` selain EMSG sah seunit (replay bersyarat, jalur-4).
Permukaan pra-SLA persis: 2 major (sentinel + dispatcher devctrl) dan
4 devctrl. Sisa temuan kelas DoS/desync saja. Keyakinan tinggi untuk
registry/dispatcher/transport; sedang untuk parser OAEP terdalam
(0x48518 tidak dibedah instruksi-per-instruksi run ini).

## 1. Registry: enumerasi + siapa memanggilnya

Scan BL manual (decode encoding BL semua offset genap, target dalam
region): `registry_besar` 0x11888 hanya dipanggil di **0x69D0**
(cabang sukses handler 0x2000B, sesudah `bl sla_verify` 0x69C2).
`registry_pra` 0x11B68 hanya dipanggil **0x1DDC** (init).
`sla_verify` 0x10A4C hanya dipanggil **0x69C2**. Tidak ada literal u32
(thumb maupun polos) menunjuk ketiganya di seluruh file — tidak ada
jalur pointer-tabel lain yang terlihat statis.

Registry pra 0x11B68 (disassembly sendiri):
- devctrl 0xE0000→NULL (sentinel), major 0x10000→0x4920 (unsupported),
  major 0x10009→0x70B8 (dispatcher devctrl),
  devctrl 0x40013→0x6890, 0x2000B→0x6950, 0x2000C→0x67F0,
  0x40016→0x6F54 (pool 0x11BB8–0x11BE0).
- Ekor 0x11BA6: `bl predikat 0x4A974`; predikat = `movs r0,#1; bx lr`
  (konstanta 1, dibaca sendiri). Cabang predikat=0 → tail-call
  registry_besar 0x11BB0 adalah **kode mati** di build ini.

Registry besar 0x11888: 12 major (0x10001 immediate di 0x1188A, lalu
0x10002–0x10007, 0x1000B–0x1000F dari pool 0x11A18+) dan 31 devctrl
(call site 0x118F0–0x11A06; kode pool antara lain 0x40001–0x40014,
0x20002/20009/2000A/2000D/2000E/2000F/20010/20011/20012,
0x80001–0x80005/0x80007, 0xE0003). Semua hanya terdaftar sesudah
sla_verify sukses. Register major 0x700C hanya dipanggil dari dua
registry ini (14 call site); register devctrl 0x7064 hanya dari dua
registry ini (36 call site) — tidak ada registrasi liar di tempat lain.

## 2. Dispatcher + id mentah + latch

Major 0x7160, devctrl 0x70B8 (disassembly sendiri):
- Pencocokan **exact compare** kode host vs node registry
  (major 0x71E2, devctrl 0x70FE), jalan linked-list sampai sentinel
  0x10000/0xE0000. Id tak terdaftar → sentinel: major balas
  0xC0010003, devctrl balas 0xC0010004. Tidak ada fallback,
  tidak ada indeks array dari id host, tidak ada mask/range yang
  membuat id asing jatuh ke handler terdaftar. **Id mentah tidak
  membuka apa pun.** Fakta kode, keyakinan tinggi.
- Latch: status handler dengan bit atas `11` dan
  `(status+0x3FFEFFFD) mod 2^32 > 1` → latch global 0x400692EC=1
  (major 0x7222–0x7244). Terhitung: 0xC0010003/0xC0010004 tidak
  melatch; 0xC0010001, 0xC0010005, 0xC0010006, 0xC002004A,
  0xC0020004, 0xC0020042 melatch.
- Sesudah latch: major hanya 0x10007 dan 0x10009 dilayani
  (pool 0x7264=0x10007, cek +2 di 0x71FC–0x7200; keduanya belum
  terdaftar pra-SLA selain 0x10009 dispatcher), devctrl hanya
  0x40015 (pool 0x7158) yang **tidak terdaftar di registry mana
  pun** → sentinel. Jadi satu error serius (termasuk satu EMSG
  gagal, satu all-in-one kedua, satu magic/length transport salah
  yang statusnya naik ke handler) menutup sesi DA2. Sesi baru =
  ulang DA dari awal.
- Fuzz model state (200.000 sesi acak × 12 perintah, EMSG sah tidak
  pernah disuplai): handler pasca-SLA tercapai **0 kali**.

## 3. Transport recv inti 0x729C

Disassembly sendiri 0x729C–0x7314:
- Header 12 byte dibaca ke stack; hanya **magic** [0] yang dicek
  (=0xFEEEEEEF pool 0x7320, gagal → 0xC0010005). **Field type [4]
  tidak pernah dibaca** — type apa pun diterima. Fakta baru run ini;
  dampaknya nol karena handler ditentukan kode perintah, bukan type.
- Clamp 0x72DA–0x72F0: `cmp kapasitas, length; bhs` unsigned —
  length > kapasitas → 0xC0010006, payload **tidak dibaca**
  (tertahan di stream → desync sesi, DoS saja). Length ≤ kapasitas
  → `*kapasitas = length`, low-level read tepat length byte.
  Length 0 lolos (read 0 byte).
- Return low-level read diabaikan recv inti maupun handler;
  buffer blob di-memset-nol dulu oleh handler, jadi short-read =
  sisa nol deterministik, bukan OOB.
- Fuzz model transport: 576 kasus (4 kapasitas × 18 length batas
  termasuk 0xFFFFFFFF × magic × type) → pelanggaran tulis>kapasitas
  **0**.

Nuansa handler (baru dirinci): status recv **diabaikan** handler
0x2000B/0x2000C. Bila recv gagal (magic salah/length>kapasitas),
`*len` global tetap = kapasitas (0x200000/0x800000), sehingga:
- 0x2000B tetap memanggil sla_verify atas buffer nol 2MB penuh
  (8192 chunk RSA nol → gagal 0xC002004A → latch). DoS waktu saja.
- 0x2000C tetap menyetel flag sekali-pakai=1 (0x6856–0x685A) walau
  blob tidak diterima — menghanguskan slot all-in-one sesi itu.
  Konsumen blob hanya pasca-auth; pra-SLA tidak diparse.
Alloc gagal di ketiga handler blob/info → loop tak berujung
(`b .` 0x68DA/0x6998/0x6842) = hang sesi, bukan primitif.

## 4. Empat handler pra-SLA

- **0x40013 get_dev_fw_info 0x6890**: tanpa recv host. Alloc 2MB,
  memset, get_random 0x10974 mengisi struct 0x44 (versi 0x10005,
  random HRID-XOR-1-byte-TRNG, HRID×2+nol), kirim 0x44, free.
  Flag pernah-get_random disetel di 0x10A20. Permukaan host: nol.
- **0x2000B set_remote_sec_policy 0x6950**: alloc 2MB, memset, recv
  kapasitas 2MB, predikat SLA=1 → sla_verify(buf,len) 0x69C2;
  sukses → registry_besar 0x69D0; gagal → status naik, latch.
  Tidak ada parsing policy; blob = EMSG.
- **0x2000C set_all_in_one_signature 0x67F0**: alloc 8MB sekali
  (flag 0x400692E0; kedua → 0xC0020042 + latch), memset, recv
  kapasitas 8MB, simpan pointer/len global (0x4006ED4C/0x400692D8),
  tidak diparse pra-SLA, tidak pernah di-free. Maksimum host:
  habiskan 8MB heap + hanguskan slot.
- **0x40016 status 0x6F54**: kirim predikat (=1) 4 byte, tanpa input.

## 5. Parsing blob EMSG / sla_verify / RSA chunk

sla_verify 0x10A4C dibaca ulang penuh: modulus pool 0x10C14→
0x4004FF38 (256B), eksponen 3B, dekripsi dulu (bl 0x48660 di
0x10AAA), baru cek flag, ikatan HRID[0:8], banding hex64
plaintext[8:0x48]; outlen dekripsi diabaikan, plaintext di luar
0x48 tidak dibaca, random sesi tidak dibandingkan (jalur-4 utuh).

RSA chunk 0x48660 dibaca sendiri: tolak len/outlen/pointer nol
(0x48672–0x48684); temp=malloc(len); loop chunk 0x100, output per
chunk dibatasi argumen 0xBE (0x486A0), akumulasi r5 tanpa cek
eksplisit vs len; gagal chunk → free + memset buf nol + error;
sukses → memset buf, memcpy(buf,temp,r5), *outlen=r5.
Aritmetika seluruh len 1..2MB (model):
- Chunk terakhir membaca 256B dari buf+start; start maks membuat
  bacaan tidak pernah melewati alloc handler 2MB (0 kasus).
- Formal maxout=ceil(len/256)*190 bisa > len untuk 369 nilai len
  kecil, TAPI chunk parsial terakhir zero-padded tidak bisa jadi
  OAEP sah tanpa ciphertext berkunci privat yang ekornya nol
  persis; chunk penuh saja maxout ≤ len untuk semua len
  (0 kasus). Jadi overflow temp/copy-back tidak terjangkau host
  tanpa kunci privat. Inferensi kuat, bergantung OAEP-decrypt
  0x48518 menghormati batas output 0xBE dan hanya menulis sesudah
  padding sah — fungsi itu tidak dibedah penuh run ini (sisa
  tidak-tahu eksplisit).
- len bukan kelipatan 256 / len kecil: chunk nol/parsial gagal
  dekripsi → 0xC002004A → latch. Satu percobaan per sesi tetap.

## 6. Cakupan + sisa tidak-tahu

Tercover tuntas: kedua registry + call site registrasi, kedua
dispatcher + latch + id mentah, recv inti + clamp + type, 4 handler
pra-SLA, get_random, sla_verify, RSA chunk aritmetika, state fuzz.
Tidak tercover: isi OAEP-decrypt 0x48518 dan low-level USB byte-read
(0x127F8) instruksi-per-instruksi; emulasi biner (Unicorn absen);
perilaku heap allocator 0x11056/0x11050 atas alloc 2MB/8MB berulang
lintas handler dalam satu sesi (fragmentasi/kehabisan = hang alloc,
dinilai DoS); handler pasca-SLA (di luar misi, digerbang registry).

## Vonis

Jalur DA2 pra-auth **mati sebagai bypass** dengan cakupan di atas.
Yang hidup hanya: EMSG replay seunit bersyarat tertangkap (jalur-4),
dan kelas DoS sesi (desync, latch, hang alloc, hanguskan all-in-one).
Tidak ada primitif baca/tulis partisi, tidak ada id mentah, tidak
ada clamp-gap. Uji perangkat tidak direkomendasikan dari jalur ini.
