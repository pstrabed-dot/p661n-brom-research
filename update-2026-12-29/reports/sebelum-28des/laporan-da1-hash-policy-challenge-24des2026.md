# Bedah offline DA1/DA2 P661N: hash DA2, policy 0x2000B, asal challenge, handler pra-auth (24 Des 2026)

Offline murni. Tidak ada HP disentuh, tidak ada patch dibuat.
Bahan: `MT6833_2.bin` 771152 byte, sha256
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`.
Kontainer: DA1 file offset `0x94`… ukuran `0x51A18`, muat `0x200000`;
DA2 file offset `0x553F4`, ukuran `0x6705C` (421980), muat `0x40000000`,
ukuran kode `0x66F5C` (421724) + signature `0x100` (256).
Dump Ghidra lama di `~/workspace/rea-cases/da2-sla-re/work/`
(`dump_da1_booto.txt`, `dump_batch3.txt`, `dump_handlers.txt`,
`dump_sla_core.txt`) + dump baru `dump_24des_q234.txt` (24 Des 2026).

## 1. DA1 verifikasi hash DA2 — jangkauan PENUH, patch 0x10A4C masuk

Fakta kode (`cmd_boot_to` DA1 `FUN_0020233c`):

- Host mengirim header 0x10 byte, lalu DA2 ke alamat hardcode
  `0x40000000` sepanjang length dari header (`0x0020236e`–`0x0020237a`).
- Hash dihitung `func_0x00237fa4(0x40000000, length, out, &hashlen)`
  di `0x002023b6`, dibandingkan byte-per-byte ke hash tertanam yang
  ditunjuk literal `0x002024C8` → **`0x0023B740`** (offset DA1
  `0x3B740`), loop compare `0x002023da`–`0x002023e8`.
- Mismatch: DA2 di RAM dinolkan (`memset 0x40000000` di `0x00202416`)
  dan status diisi literal `0x002024C4` = **`0xC0070004`** — persis
  error DA_HASH_MISMATCH di perangkat 29 Nov 2026.

Fakta hitung ulang (offline, 24 Des 2026):

- SHA-256(DA2 region[0:421724]) =
  `d9556aff71ab7401c2d738b30dfef112d67e9464420d7dfff51e7bb09965f801`
  — identik 32 byte dengan hash tertanam di DA1 `0x0023B740`.
- SHA-256(DA2 penuh 421980) tidak cocok. Jadi yang di-hash adalah
  seluruh kode DA2 tanpa 256 byte signature ekor, hashlen 32.

Vonis Q1, keyakinan tinggi: hash menutupi **seluruh kode DA2**
(0..421723). Patch di offset region `0x10A4C` masuk rentang.
DA2 patch + DA1 stok = `0xC0070004`, DA2 dinolkan. Lingkaran
terkonfirmasi; tidak ada jangkauan sempit yang bisa dimanfaatkan.
Satu-satunya byte di luar hash adalah signature ekor 256 byte,
yang tidak dieksekusi sebagai kode DA2.

Catatan jujur: length berasal dari header host. Host yang mengirim
length lebih pendek dari 421724 akan menghasilkan hash atas potongan
itu saja, yang tetap harus sama dengan hash tertanam 32 byte —
tidak membantu memasukkan kode patch, karena byte yang dibandingkan
adalah hash SHA-256 penuh atas byte yang dikirim.

## 2. Argumen policy 0x2000B — tidak ada policy yang diparse

Fakta kode (`devc_set_remote_sec_policy` `FUN_40006950`):

- Handler mengalokasi buffer 0x200000, menerima blob host ke buffer
  itu (`0x400069a2`–`0x400069a8`), lalu langsung memanggil
  `sla_verify(buffer, length)` di `0x400069c2` bila predikat
  `FUN_4004A974()` nonzero (konstanta 1 di binary ini).
- Tidak ada pembacaan field policy dari blob sebelum `sla_verify`,
  tidak ada cabang nilai policy, tidak ada mode remote yang
  mempercayakan keputusan ke host. Blob itu adalah EMSG SLA itu
  sendiri (RSA OAEP, didekripsi di dalam `sla_verify`).
- Literal `DAT_40006A28` = 0, jadi cabang alternatif di
  `0x400069aa` (lewati sla_verify) adalah kode mati di build ini.
- Sesudah `sla_verify` kembali 0 barulah `FUN_40011888`
  (registrasi perintah besar) dipanggil di `0x400069d0`.

Vonis Q2, keyakinan tinggi: tidak ada nilai argumen yang melewati
verifikasi lokal. Yang host kendalikan hanya isi EMSG, dan itu
diverifikasi kriptografis. Nama "remote sec policy" adalah warisan
nama perintah stok MTK; di build Transsion ini isinya murni SLA.

## 3. Asal challenge — dibangkitkan DA, tapi TIDAK dibandingkan; replay seunit terbuka

Fakta kode:

- `devc_get_dev_fw_info` (`0x40013`, `FUN_40006890`) memanggil
  `sla_get_random` (`FUN_40010974`) dan mengirim hasilnya ke host:
  struktur 0x44 byte di `0x4006B7F0` berisi versi `0x10005`,
  random 16 byte di +4, HRID 16 byte di +0x14, hash 32 byte di +0x24.
  Sukses menyetel flag `*0x4006B7EC = 1` (`0x40010a20`).
- "Random" itu deterministik per unit: `FUN_400121E8` menghitung
  SHA-256 atas HRID[0:8] yang diduplikasi (register efuse
  `0x11C10140`/`0x11C10144`), mengambil 16 byte pertama. Satu-satunya
  unsur berubah adalah 1 byte TRNG (`FUN_400496FC`) yang di-XOR ke
  4 byte pertama random di `0x400109bc`–`0x400109d2`.
- `sla_verify` (`FUN_40010A4C`) sesudah dekripsi RSA OAEP EMSG:
  - hanya memeriksa flag `*0x4006B7EC != 0` (`0x40010ac8`) — artinya
    `sla_get_random` pernah dipanggil sesi ini; flag lalu dinolkan
    pada jalur gagal (`0x40010adc`);
  - menghitung SHA-256(plaintext[0:8] || hex(SHA-256(HRID16)))
    dan membandingkannya ke hex di plaintext[8:0x48]
    (`0x40010b40`–`0x40010bd6`);
  - **tidak pernah membaca random yang dibangkitkan** — xref ke
    `0x4006B7F4` hanya dari `sla_get_random` sendiri (dump
    `dump_24des_q234.txt`), dan tidak ada perbandingan
    plaintext[0:8] terhadap random sesi;
  - tidak ada nonce, timestamp, atau pengikat sesi lain di fungsi ini.
- Pengikat identitas yang ada: HRID unit (hash-nya masuk hitungan).
  EMSG unit lain gagal karena HRID beda.

Vonis Q3, keyakinan tinggi untuk mekanisme kode, sedang untuk
praktiknya: challenge secara formal dibangkitkan DA, tetapi
kesegarannya tidak diverifikasi. **EMSG sah yang pernah diterbitkan
untuk unit yang sama dapat diputar ulang** di sesi berikutnya:
panggil `0x40013` dulu (menyetel flag), lalu kirim EMSG lama ke
`0x2000B`. Plaintext[0:8] bebas dipilih penerbit EMSG, karena DA
hanya memeriksa hash atasnya + HRID.
Batasan praktis: ini hanya berguna bila ada EMSG sah yang tertangkap
dari sesi auth berbayar sebelumnya untuk unit itu sendiri. Tanpa
EMSG tertangkap, tidak ada yang bisa diputar — ini bukan bypass
gratis untuk unit yang belum pernah diauth. Belum diuji di perangkat.

## 4. Audit empat handler pra-auth — tidak ada store alamat host

Fakta kode per handler:

- `0x40004920` (major `0x10000`, sentinel unsupported): hanya
  mengirim status `0xC0010003` ke host. Tidak membaca input,
  tidak ada store selain stack.
- `0x40006F54` (devctrl `0x40016`, SLA status): mengirim predikat
  `FUN_4004A974()` (=1) 4 byte ke host. Tidak membaca input host.
- `0x40006890` (devctrl `0x40013`, `devc_get_dev_fw_info`):
  alokasi 0x200000, `sla_get_random` mengisi struktur tetap,
  kirim ke host, bebaskan. Tidak ada input host yang menjadi
  alamat atau panjang store. Literal `DAT_40006948` = 0, cabang
  alternatif mati.
- `0x400067F0` (devctrl `0x2000C`, `devc_set_all_in_one_signature`):
  alokasi tetap 0x800000, terima blob host ke buffer heap itu
  (`0x4000684e`–`0x40006854`), set flag sekali-pakai
  `*0x400692E0 = 1`; panggilan kedua ditolak `0xC0020042`.
  Tujuan store adalah buffer alokasi, bukan alamat dari host.

Vonis Q4, keyakinan tinggi untuk handler-nya sendiri: tidak ada
store ke alamat hasil hitungan/host-controlled di empat handler ini,
jadi tidak ada primitif tulis pra-auth dari registry DA2.
Sisa jujur: batas panjang terima pada callback transport
(`param_1[0]`) untuk blob 0x2000C/0x2000B tidak diaudit di sini —
overflow heap lewat length host adalah pertanyaan terpisah di
lapisan transport, bukan handler.

## Ringkasan vonis

1. Hash DA1 atas DA2: penuh (421724 byte kode), patch `0x10A4C`
   masuk. DA2 patch + DA1 stok mati `0xC0070004`. Keyakinan tinggi.
2. Policy `0x2000B`: tidak ada argumen policy; blob = EMSG,
   diverifikasi sebelum registrasi. Tidak ada nilai pelolos.
   Keyakinan tinggi.
3. Challenge: dibangkitkan DA dan deterministik per unit, tetapi
   tidak dibandingkan di `sla_verify`; yang mengikat hanya HRID.
   Replay EMSG seunit terbuka secara kode, syaratnya EMSG sah
   tertangkap dari sesi auth sebelumnya. Keyakinan tinggi (kode),
   belum diuji perangkat.
4. Empat handler pra-auth: tidak ada primitif tulis alamat host.
   Keyakinan tinggi.

Konsekuensi: jalur non-BROM yang tersisa bukan patch DA2, bukan
policy, bukan handler pra-auth — melainkan (a) auth server resmi,
atau (b) replay EMSG seunit bila pernah ada sesi auth tertangkap.
Di luar itu, BROM tetap satu-satunya pintu patch DA1/DA2.
