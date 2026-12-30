# Brutal19 sudut A — Parser ASN.1/DER + RSA internal seclib preloader & DA2 P661N (MT6833)

Offline murni, read-only. HP tidak disentuh, tidak flash, tidak kirim
pesan, **tanpa PoC/payload/rantai eksploitasi siap pakai** — audit +
vonis saja. Menutup pengecualian brutal11 §8 / brutal16 §11 (isi
parser ASN.1, padding, bignum/RSA, perbandingan hash belum diaudit
baris-per-baris).

Bahan (hash diverifikasi ulang sesi ini):
- Preloader slot B `preloader_b_143_8ysh.img` 4.194.304 B, sha256
  `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`,
  VA = file + `0x1FFF10`, Thumb-2. Offset di bawah = VA.
- DA `MT6833_2.bin` 771.152 B, sha256
  `fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`;
  region DA2 off 349172 len 421980, sha256 `484627c1…fbb0`,
  VA `0x40000000+off`. Offset DA2 di bawah = offset region.
Metode: Capstone 5.0.7 sendiri sesi ini dari entry persis tiap
fungsi primitif + pemanggilnya; brutal11/15/16 + audit OAEP titik
mulai, bukan bukti pengganti. Scratch disassembly:
`brutal19-work/sudut-a/`.

## 0. Vonis

**Tidak ada celah host-taint pra-auth di sudut ini.** Satu-satunya
permukaan seclib yang bisa diumpan host sebelum auth adalah sig DA
preloader (tanpa ASN.1, PSS ketat §7) dan ciphertext SLA DA2 (OAEP,
sudah bersih di audit-oaep-48518). Parser ASN.1 yang cacat (§2–§5)
hanya terjangkau dari **storage** (cert-chain preloader saat boot)
atau **host pasca-SLA** (image/ext-sig DA2, sesudah otorisasi server
berbayar) — tegas bukan pintu free-unbrick untuk unit brick locked
preloader `0x2000` + DA2 SLA internal.

Cacat parser nyata, semuanya kelas yang sama di kedua binary
(codebase seclib yang sama):

1. **Desinkronisasi TBS ↔ ekstraksi OID (kelas CVE-2025-20730)**
   tetap inti: sig diverifikasi atas TBS hasil scan SEQ pertama,
   field diekstrak scan OID independen dari awal payload, duplikat
   tidak ditolak, first-success-wins (§5). Berlaku juga di DA2,
   bukan cuma preloader — brutal16 belum menandainya eksplisit.
2. **Panjang DER tanpa batas**: jumlah byte panjang s.d. 127,
   dibaca melampaui remaining, content-length wrap 32-bit,
   indefinite/non-minimal diterima (§2).
3. **Offset payload GFH `[hdr+0x34]` tanpa cek ≤ total** di
   cert1/cert2 kedua binary: cursor+remaining bisa wrap keluar
   buffer cert (§3).
4. **Memcmp OID tanpa cek content-length**: baca menyeberang batas
   elemen, prefix-match diterima (§4).
5. Kecil: OOB-read 1–2 B ekstraktor integer, `out_len=0xFFFFFFFF`
   saat content kosong (octet), hash-list OID.12 DA2 len underflow
   (§4, §8).

Yang **rapi**: padding RSA-PSS ketat (bukan PKCS#1 v1.5 longgar),
salt dipaku = hLen, trailer/top-bits/PS/separator semua dicek (§7);
ekstraktor cap-checked unsigned sebelum memcpy (tidak ada
write-overflow dari panjang ASN.1, §4); modulus wajib tepat
`0x100` B, eksponen RSA **tetap dari implementasi** — field `e` di
cert tidak dipakai operasi RSA, jadi tidak ada jalur `e=1` (§6);
perbandingan hash early-exit hanya atas data publik (§8).

## 1. Peta fungsi + taint (tegas host vs storage)

Preloader (VA) ↔ DA2 (offset region), fungsi yang sama:

| Fungsi | Preloader | DA2 | Input / taint |
|---|---|---|---|
| DER length | `0x24A1CC` | `0x43654` | buffer cert |
| Element reader | `0x24A2D0` | `0x436B0` | cursor global |
| Integer extract | `0x24A214` | `0x437DC` | elemen |
| Bitstring extract | `0x24A280` | `0x4378C` | elemen |
| OID search | `0x24A470` (idx ≤11) | `0x43A18` (idx ≤12) | cursor global |
| Key extract OID.1/.3 | `0x24A5D8`/`0x24A784` | `0x43B58`/`0x43C18` | cert |
| Field extract generik | `0x24A6A4` | inline per-OID di cert | cert |
| Sig verify (TBS+OID.0) | `0x24A7E4` | `0x43CFC` | cert |
| Cert1 / Cert2 | `0x24AA34`/`0x24AD50` | `0x43F8C`/`0x4436C` | cert |
| Root bind | `0x24A3C0` | `0x43848` | blob OID.2 + fuse/custom |
| PSS verify | `0x24B62A` | `0x43274` | EM hasil RSA |
| MGF1-SHA256 | `0x24B584` | `0x431D4` | H dari EM |
| RSA publik | `0x24B85C`→`0x24CAE8` | `0x43650`→`0x4983C` (HW) | sig `0x100` B |
| SHA-256 | `0x24B99A` | `0x48E44`→`0x49814` | TBS/image |
| Memcmp | `0x24AF00` | `0x446DC` | hash/kunci publik |

Taint per antarmuka masuk:

| Antarmuka | Taint | Pra-auth? |
|---|---|---|
| PL cert-chain `0x249E8C` → cert1/cert2 | **storage** (partisi, buffer tetap `0x1000`) | boot, bukan host |
| PL img hash `0x24A14C` | storage | boot |
| PL sig DA `0x249AB8` via wrapper `0x23C854` | **host** (data+sig, `sig_len` dipaku `0x100` dua lapis, brutal11 §4) | **ya — satu-satunya**; tanpa ASN.1, §7 |
| PL sec-type/img-auth | seccfg/efuse storage | bukan host |
| DA2 `seclib_image_check 0x469BC` | host image | **tidak** — di bawah SLA (brutal14/15) |
| DA2 ext-sig `0x46774` | host file | tidak — pasca-SLA |
| DA2 versi storage `0x460E4` | storage | pasca-SLA juga |
| DA2 SLA OAEP `0x48518/0x483B0` | host ciphertext | ya, tapi bukan ASN.1; bersih (audit-oaep) |

Konsekuensi: semua cacat §2–§5 butuh kemampuan menulis image/cert
ke storage atau sesi SLA sah lebih dulu. Untuk unit brick (locked,
tanpa SLA gratis) sudut ini tidak menambah permukaan.

## 2. Parser panjang DER `0x24A1CC` / `0x43654`

Semantik: `r0`=ptr elemen, `r1`=&hdr_len (tanpa tag), `r2`=&content_len.
Return **selalu 0** di semua jalur (`0x24A210` / `0x43698`).

- Baca `buf[1]` tanpa tahu remaining (`0x24A1D6` / `0x4365E`).
  Pemanggil element reader hanya menjamin remaining > 0 dan
  tag ≠ 0 (§3), jadi elemen 1 byte di ujung buffer = OOB-read.
- Long form: `num = len_byte & 0x7F` (s.d. **127**), `hdr_len =
  num+1`; loop akumulasi `content = byte | content<<8` membaca
  `buf[2..buf+1+num]` tanpa batas remaining (`0x24A1F8–0x24A20E` /
  `0x43680–0x43696`). Baca s.d. ~127 B melewati ujung elemen/buffer;
  content-length **wrap modulo 2^32** untuk num > 4.
- `0x80` indefinite: num=0 → hdr_len=1 → diperlakukan short-form
  content_len=`0x80`. Non-minimal (leading zero byte panjang,
  long-form untuk nilai kecil) diterima. `0xFF` (reserved DER)
  diterima sebagai num=127.
- Tidak ada cek: num ≤ 4, content ≤ remaining, encoding minimal.

Dampak langsung bukan write (ekstraktor cap-checked §4), tapi
desinkronisasi: element reader menghitung advance dari
hdr_len+1+content_len yang bisa wrap kecil (§3), dan TBS length
sig-verify wrap (§5). Buffer cert PL `0x1000`/DA2 `0x2000` di DRAM;
OOB-read mendarat di memori tetangga yang umumnya terpetakan —
kelas DoS/desync, bukan primitif tulis terbukti.

## 3. Element reader `0x24A2D0` / `0x436B0` + offset GFH `[0x34]`

- Gerbang masuk: remaining (global, signed) ≤ 0 → error
  (`0x24A2E2–0x24A2E6` / `0x436C2–0x436C6`); tag byte 0 → error.
  Sesudah itu DER length §2 dipanggil tanpa remaining.
- Tag dibandingkan persis 1 byte (`0x24A31E–0x24A326` /
  `0x436F6–0x436FC`); high-tag-number form tidak didukung, hanya
  mismatch. Expected content-length (bila ≠ 0) dibandingkan persis
  (`0x24A328–0x24A338` / `0x436FE–0x4370E`) — dipakai mis. BIT
  STRING kunci `0x10F`.
- Mode (argumen stack): 1 = enter (advance hdr+1, BIT STRING +2
  melewati unused-bits), 2 = skip (advance hdr+1+content), 0 =
  advance penuh untuk primitif, enter untuk constructed
  (`tag & 0x20`) (`0x24A342–0x24A39E` / `0x43710–0x4376E`).
  **Error tag/panjang tetap menggerakkan cursor** — semantik scan:
  pemanggil yang retry akan melewati elemen itu; pemanggil yang
  fail berhenti. Ini yang membuat OID search bisa memindai.
- Advance vs remaining: `remaining < advance` → remaining=0 +
  error (`0x24A36A–0x24A38E` / `0x43722–0x43732`). Tapi advance
  sendiri wrap 32-bit (§2): content raksasa yang wrap ke total
  kecil lolos cek ini dan cursor mendarat di dalam content yang
  diklaim. Remaining berkurang sebesar total wrap, tetap positif.
- Cursor/remaining global tanpa ikatan ke buffer asal sesudah
  inisialisasi cert: cert1 PL `0x24AA98–0x24AAB0`, cert2 PL
  `0x24AD96–0x24ADB2` (brutal11 §2.3), cert1 DA2
  `0x43FEC–0x43FF8`, cert2 DA2 `0x443C6–0x443D4` (brutal16 §3):
  payload = `buf + [hdr+0x34]`, remaining = `total − [hdr+0x34]`,
  **[hdr+0x34] tidak dicek ≤ total**. Offset > total → cursor di
  luar buffer cert (PL buffer tetap `0x1000`, DA2 blok ≤ `0x2000`
  di dalam chunk host) dan remaining wrap raksasa positif; scan
  OID/ekstraksi membaca memori sesudah buffer. Ekstraktor tetap
  cap-checked untuk tulis, jadi dampak = OOB-read + nilai
  key/hash/versi dari memori tetangga yang lolos/tidak lolos
  perbandingan sesudahnya; bukan write-overflow. Taint: storage
  (PL) / host pasca-SLA (DA2).

## 4. OID search, integer, bitstring extract

### 4.1 OID search `0x24A470` / `0x43A18`

- Indeks OID kustom dibatasi: PL `idx > 11` → error
  (`0x24A488–0x24A48E`), DA2 `idx > 12` (`0x43A28–0x43A30`, .12 =
  hash-list). Encoding OID yang diharapkan dibangun dari tabel
  string internal (stack `0x40` B, cap encode `0x3F`
  `0x24A4F6–0x24A506` / `0x43A88–0x43A98`) — input tabel, bukan
  host/storage, tidak ada overflow dari taint.
- Loop scan: baca elemen tag 6 mode 0; error → elemen berikutnya;
  remaining habis → not-found (`0x24A57A–0x24A5B2` /
  `0x43AFA–0x43B36`). Duplikat OID tidak ditolak di sini maupun
  di ekstraktor (§5).
- **Memcmp isi OID tanpa cek content-length elemen**: banding
  sepanjang OID harapan dari `elemen+hdr+1`
  (`0x24A59C–0x24A5AC` / `0x43B20–0x43B30`), expected-length
  element reader diisi 0. Content lebih pendek → baca menyeberang
  ke byte sesudah elemen (bisa false-match lintas batas); content
  lebih panjang → prefix-match diterima, ekor diabaikan. Sama di
  kedua binary.

### 4.2 Integer extract `0x24A214` / `0x437DC`

- Cap 0 → error. DER length dibaca ulang dari elemen.
- Baca byte content pertama **sebelum** cek panjang/cap
  (`0x24A23C` / `0x43804`): content_len=0 tetap membaca 1 B
  sesudah header; jalur leading-zero membaca byte kedua juga
  (`0x24A244` / `0x4380C`). OOB-read 1–2 B, tanpa tulis.
- Leading `0x00` hanya dibuang bila byte berikutnya sign-bit
  (`0x24A240–0x24A248` / `0x43808–0x43810`); selain itu integer
  negatif/leading-zero diperlakukan magnitudo unsigned apa adanya.
  Tidak ada penolakan negatif, nol, atau non-minimal.
- Panjang hasil (sesudah strip) `> cap` unsigned → error, selain
  itu memcpy persis sepanjang itu (`0x24A24A–0x24A268` /
  `0x43812–0x43830`). **Tidak ada write-overflow**; cap pemanggil:
  kunci n/e `0x100`, versi/sw_id/rollback `4`.
- content_len=0 → sukses panjang 0. Untuk versi/sw_id itu nilai
  ctx lama/nol (ctx di-reset pemanggil); untuk kunci, n_len=0
  ditolak cek `==0x100` sesudahnya (§6), e_len=0 tidak ditolak
  tapi e tidak dipakai RSA (§6).

### 4.3 Bitstring extract `0x24A280` / `0x4378C`

- Asumsi BIT STRING: hasil = content−1, sumber =
  `elemen+hdr+2` (melewati unused-bits byte tanpa memeriksa
  nilainya 0) (`0x24A2A0–0x24A2B4` / `0x437AC–0x437C0`).
- `content−1 > cap` unsigned → error; memcpy cap-checked.
  content_len=0 → `out_len = 0xFFFFFFFF` **ditulis sebelum** cek
  cap gagal (`0x24A2A2–0x24A2AA` / `0x437AE–0x437B6`); semua
  pemanggil yang ditemukan memeriksa return error sebelum memakai
  out_len (sig: retry/fail; hash: retry OID berikutnya; blob:
  fail) — tidak ditemukan pemakai out_len pasca-error.
- content_len=1 → sukses panjang 0. Hash cert2 (cap `0x20`)
  **tidak dicek == 0x20 sesudah ekstrak** di PL
  (`0x24AE2C–0x24AE4A`) maupun DA2 (`0x4444A4–0x4444B4`,
  `0x4444FE–0x44450E`); perbandingan image tetap `0x20` B atas ctx
  yang di-reset nol, jadi hash pendek = ekor nol — butuh preimage
  SHA-256 berekor nol, bukan celah praktis. Sig dicek `==0x100`
  (§5), blob OID.2 cap `0x20C`, nama OID.8/OID.4 cap `0x20`.

## 5. TBS, urutan sig-verify vs ekstraksi (inti CVE-class)

Sig verify PL `0x24A7E4` / DA2 `0x43CFC`, urutan persis:

1. Scan dari awal payload: elemen SEQ mode 0 (enter), lalu SEQ
   berikutnya mode 2 (skip); yang kedua = TBS, panjang TBS =
   `hdr+content+1` wrap 32-bit (`0x24A846–0x24A8A8` /
   `0x43D3A–0x43D8A`). Gagal di tengah → retry scan dari cursor
   berjalan. Tidak ada ikatan TBS ini adalah elemen pertama/
   satu-satunya, dan panjangnya tidak dibandingkan remaining
   selain lewat advance wrap §3.
2. Cursor di-restore ke awal payload; OID.0 dicari scan
   independen, SEQ di-skip, BIT STRING diekstrak cap `0x200`,
   panjang sig wajib `==0x100` (`0x24A8E0–0x24A98E` /
   `0x43DBA–0x43E52`).
3. SHA-256 atas TBS sepanjang hasil wrap langkah 1
   (`0x24A97A–0x24A982` / `0x43E3E–0x43E48`), RSA publik, PSS §7.

Ekstraksi field **sesudah** sig sah, scan OID independen dari awal
payload lagi: cert1 subject/versi/sw_id/nama PL
`0x24AC72–0x24ACF0` / DA2 `0x441DE–0x442F0`; cert2 hash/versi
PL `0x24AE2A–0x24AE6A` / DA2 `0x44445A–0x4445F6`. Ekstraktor
generik PL `0x24A6A4`: simpan cursor awal, loop OID search +
value; gagal ekstrak → lanjut occurrence berikutnya; **sukses
pertama langsung keluar** (`0x24A6E4–0x24A742`). DA2 pola sama
inline per field (retry label mis. `0x444478`, `0x4444D4`).

Jadi tidak ada ikatan kriptografis bahwa field terekstrak berada
di dalam TBS yang di-hash: TBS pendek/wrap + field di luar TBS,
atau duplikat OID, diterima parser sejauh scan menemukannya.
Ini persis mekanisme CVE-2025-20730 yang sudah dibuktikan emulasi
ledger untuk preloader; sesi ini menegaskan **kode DA2 identik
strukturnya**, jadi cert-chain DA2 (image/ext-sig pasca-SLA,
versi storage) berbagi cacat yang sama. Syarat tetap: sudah bisa
menulis cert/image (storage) atau sesi SLA — bukan pra-auth.
Penerimaan perangkat atas konstruksi apa pun tetap belum terbukti
(gerbang donor ledger), dan laporan ini tidak menyusun konstruksinya.

Urutan lain yang benar: cert1 issuer key + blob OID.2 dibandingkan
(e dan n, termasuk varian UTF-16 blob) **sebelum** root bind dan
sig verify (PL `0x24AAC2–0x24AC6A`, DA2 `0x43FFE–0x441D2`);
cert2 issuer dibandingkan persis subject cert1 (n+e) sebelum sig
verify (PL `0x24ADBE–0x24AE26`, DA2 `0x443DC–0x4444E`).

## 6. Kunci, root bind, eksponen

- Struct kunci `0x208` B di-memset, preset len `0x100/0x100`;
  n di `+0` len `+0x100`, e di `+0x104` len `+0x204`, masing-masing
  cap `0x100` (§4.2). Key extract: OID → NULL → BIT STRING
  expected content `0x10F` mode enter → SEQ → INTEGER n →
  INTEGER e (PL `0x24A5D8–0x24A69E`, DA2 `0x43B58–0x43C16`).
  BIT STRING `0x10F` memaku total ukuran kunci ter-encode, tapi
  pembagian n/e di dalamnya fleksibel sejauh cap masing-masing.
- Modulus wajib tepat `0x100` B di cert1 issuer (PL
  `0x24AC4A–0x24AC52`, DA2 `0x441B8–0x441C0`) dan cert2 issuer
  (PL `0x24AE0A–0x24AE0E`, DA2 `0x44438–0x4443C`). Nilai n tidak
  dicek ganjil/≥ ambang/leading byte nonzero — n ber-leading-zero
  bernilai kecil lolos cek panjang, tapi n issuer terikat root
  (di bawah) dan n subject terikat sig cert1, jadi kelemahan n
  adalah soal penerbitan, bukan parser.
- Root bind PL `0x24A3C0` / DA2 `0x43848`: efuse sbc_en nyala →
  SHA-256 blob OID.2 (panjang hasil ekstrak) harus sama hash fuse
  `0x20` B (PL `0x24A3D6–0x24A418`, DA2 `0x43860–0x43896`);
  sbc_en mati → modulus issuer dibandingkan kunci OEM custom
  terkompilasi sepanjang n_len saja (PL `0x24A426–0x24A440`, DA2
  `0x4391C–0x4392C`, custom diisi `0x45F88` len `0x100`).
  Blob OID.2 sendiri dibandingkan ke issuer n+e sebelum itu (§5),
  jadi di jalur fuse e ikut terikat hash blob; di jalur custom
  yang terikat hanya modulus — **tetapi** lihat poin berikut.
- **Eksponen cert tidak dipakai operasi RSA.** Yang disalin ke
  kunci verify global hanya modulus `0x100` B (PL cert1
  `0x24AC54–0x24AC66`, cert2 `0x24AE10–0x24AE22`; DA2 cert1
  `0x441C4–0x441CE`, cert2 `0x44440–0x4444A`), lalu byte-reverse.
  Wrapper RSA PL `0x24CAE8` (init kunci `0x100`/`0x40` word
  `0x24CB0A–0x24CB36`) dan DA2 HW `0x4983C`→init `0x49DFC`
  (2048-bit, parameter eksponen tetap di `0x49E12–0x49E40`)
  tidak membaca field e cert. Jadi e=1/even/0 di cert tidak
  mengubah verifikasi; sig hanya sah bila penandatangan memakai
  eksponen tetap implementasi. Bukan celah, tapi e cert murni
  dekoratif/compare-only — mismatch e tidak ditolak eksplisit.
- Return RSA publik **diabaikan** pemanggil sig verify (PL
  `0x24A9B6`, DA2 `0x43E6A`); buffer EM di-nol-kan `0x100` B
  sebelumnya (PL `0x24A95E–0x24A976`, DA2 `0x43E26–0x43E3A`),
  kegagalan RSA → EM nol → PSS gagal di trailer. Fail-closed.
  Sig ≥ n: jalur SW OAEP mengecek eksplisit (audit-oaep); jalur
  HW/SW PSS ini mengandalkan reduksi implementasi + PSS gagal —
  isi bignum/HW pengecualian §10.

## 7. Padding RSA-PSS `0x24B62A` / `0x43274` + MGF1

Ini **RSASSA-PSS**, bukan PKCS#1 v1.5 — tidak ada kelonggaran
Bleichenbacher/DigestInfo. Argumen pemanggil tetap: hash `0x20`,
EM `0x100`, hLen `0x20`, emBits `0x800`, &flag.

Cek berurutan (PL / DA2): alokasi 4×`0x100` gagal → error;
hash/flag null → error, `*flag=0` di awal; emLen=ceil(emBits/8)
≤ `0x100`; hLen ≤ emLen; emLen ≥ hLen+`0x22`; EM len == emLen
(`0x24B69A–0x24B6C0` / `0x4331C–0x4335A`); trailer `0xBC`
(`0x24B6C2–0x24B6CC` / `0x4337A–0x43384`); maskedDB/H dipisah
persis; bit atas maskedDB harus nol (`0x24B6E8–0x24B6F8` /
`0x4338E–0x433B8`); MGF1; DB = maskedDB XOR mask; bit atas DB
di-mask; PS nol sepanjang emLen−hLen−salt−2 dengan **salt dipaku
= hLen**; byte separator harus `0x01`; M′ = 8×`0x00` ‖ hash ‖ salt
(hLen); H′ dibandingkan H `0x20` B; `*flag` hanya diisi 1 sesudah
semua lolos, pemanggil wajib flag==1 (PL `0x24B724–0x24B7AE`,
`0x24A9E0–0x24A9EE`; DA2 `0x433C8–0x43472`, `0x43E8A–0x43E94`).

- MGF1 PL `0x24B584` / DA2 `0x431D4`: counter BE 4 B mulai 0,
  SHA-256(seed‖counter), salin byte-per-byte tepat outLen,
  seed/out null ditolak, ctx+hash di-zeroize di keluar. Panjang
  dari pemanggil konstan (`0x20`→`0xDF`); tidak ada overflow.
- Alokasi/memset/free: buffer `0x100`, memset keluar sepanjang
  emLen ≤ `0x100` (error path memaku `0x100`). Tidak ditemukan
  OOB tulis dari argumen pemanggil tetap ini.
- PS scan + memcmp H early-exit: EM adalah hasil RSA publik atas
  sig penyerang/storage; tidak ada rahasia yang bocor lewat
  timing di antarmuka lokal ini, dan menempa EM tetap butuh
  kunci privat. Bukan primitif.

Sig DA preloader host-taint (§1) memakai PSS yang sama persis
(`0x249B76–0x249B98` brutal11 §4): sig_len dipaku, hash data
SHA-256, flag==1 wajib. **Permukaan host pra-auth ini bersih**
sejauh audit antarmuka+padding; sisa pengecualian isi bignum §10.

## 8. Perbandingan hash + hash-list OID.12 (DA2)

- Hash image: dua wilayah SHA-256 dibandingkan `0x20` B
  byte-per-byte early-exit (DA2 `0x446DC` di `0x46CCA/0x46CD8`
  brutal16 §6; PL `0x24AF00` `0x24A0D2–0x24A0E6`, memcmp
  `0x24AF04–0x24AF22`). Nilai hash publik dari cert; bukan celah
  timing. Ikatan hash sekuat ekstraksi cert2 §5, bukan memcmp-nya.
- Root/custom/issuer/subject compare juga early-exit atas kunci
  publik (§5–§6). Bukan celah.
- Hash-list OID.12 DA2 (tidak ada di PL, idx maks 11): offset =
  elemen+hdr+2−basis cert, len = content−1, disimpan ctx
  `+0x58/+0x5C` **tanpa cek batas buffer cert**
  (`0x4453C–0x44578`). content_len=0 → len `0xFFFFFFFF`.
  Konsumen ext-sig membandingkan hash chunk `0x20` B berjalan
  dari pointer itu dan mengurangi sisa (brutal15 §3.4): len
  raksasa = baca hash pembanding melewati buffer ext-sig
  (OOB-read/oracle perbandingan, potensi crash), offset juga
  hanya sekuat scan §3. Tapi field ini di dalam cert2 yang
  sig-nya harus sah atau desync §5 sudah memberi kendali
  hash-list — tidak ada privilege baru di luar kelas §5, dan
  taint-nya host pasca-SLA. Tetap cacat batas yang layak
  diperbaiki vendor.

## 9. Vonis per kandidat

| # | Kandidat | Vonis | Taint |
|---|---|---|---|
| 9.1 | TBS↔ekstraksi OID desync, duplikat, first-success-wins | **Celah parser nyata** (kelas CVE-2025-20730), PL+DA2; syarat tulis storage / SLA | storage / host pasca-SLA |
| 9.2 | DER length num≤127, OOB-read, content wrap, indefinite | Cacat nyata, penguat desync 9.1; bukan write terbukti | sama |
| 9.3 | `[hdr+0x34]` payload offset tanpa cek ≤ total | Cacat nyata OOB-read scan | sama |
| 9.4 | OID memcmp tanpa content-length | Cacat nyata cross-boundary/prefix | sama |
| 9.5 | Host pra-auth via ASN.1 | **Tidak ada** — ASN.1 tidak terjangkau host pra-auth | — |
| 9.6 | Sig DA host: padding longgar / sig_len | Bukan celah; PSS ketat, len dipaku, flag==1 | host pra-auth, bersih |
| 9.7 | e cert = 1 / e tidak terikat root custom | Bukan celah; e tidak dipakai RSA, eksponen tetap | — |
| 9.8 | Ekstraktor integer/bitstring write-overflow | Bukan celah; cap unsigned sebelum memcpy | — |
| 9.9 | OOB-read integer 1–2 B, out_len underflow content=0 | Cacat kecil, pemanggil cek error | storage/pasca-SLA |
| 9.10 | Hash cert2 len ≠ 0x20 tidak dicek | Bukan celah praktis (ekor nol, preimage) | — |
| 9.11 | Hash-list OID.12 offset/len tanpa batas | Cacat batas DA2, di bawah payung 9.1 | host pasca-SLA |
| 9.12 | Memcmp/PS early-exit timing | Bukan celah (data publik, lokal) | — |
| 9.13 | RSA return diabaikan | Fail-closed via EM nol + PSS trailer | — |
| 9.14 | n kecil/leading-zero, integer negatif | Soal penerbitan/ikatan root, bukan parser | — |

## 10. Pengecualian eksplisit (sisir 99% sudut ini)

- Isi kompresor SHA-256 (`0x24B99A` PL, `0x49814` DA2) dan isi
  bignum/HW RSA (`0x24D498/0x24D4EE` PL, `0x49DFC/0x4A2B0` DA2,
  SW `0x434D8` jalur OAEP) tidak diaudit baris-per-baris;
  yang diaudit wrapper, batas panjang, urutan, dan fail-closed-nya.
  Nilai eksponen tetap persis tidak dibaca dari konstanta HW/SW —
  yang terbukti: field e cert tidak mengalir ke operasi.
- Nilai runtime: sbc_en + hash fuse unit, isi memori tetangga
  buffer cert (dampak OOB §2–§3), kunci custom terkompilasi,
  perilaku HW RSA atas sig ≥ n / n genap. Semua butuh perangkat
  donor; tidak dieksekusi di sini.
- Binary acuan ≠ dump unit brick; build lain bisa geser offset.
  Penerimaan perangkat atas 9.1 belum terbukti.
- Pemanggil tak langsung (vtable/callback) di luar BL langsung
  yang terlihat tidak tertutup; taint map §1 bertumpu brutal11/15/16
  untuk routing di atas seclib.
- All-in-one, skip-list md1, sw_id=0, anti-rollback OTP: sudah
  brutal16, tidak diulang selain kaitan taint-nya.

## 11. Mitigasi vendor (pertahanan)

1. Ikat ekstraksi ke TBS: parse satu struktur, tolak duplikat OID,
   tolak field di luar TBS yang di-hash (perbaikan 9.1).
2. DER ketat: num ≤ 4, content ≤ remaining, tolak indefinite/
   non-minimal/`0xFF`; cek `[hdr+0x34] ≤ total` dan
   offset+panjang payload dalam buffer.
3. OID memcmp wajib content-length == panjang harapan; hash
   wajib == `0x20`; hash-list offset+len dalam buffer cert,
   tolak content kosong.
4. Tolak integer negatif/non-minimal/kosong untuk kunci/versi;
   cek n ganjil + bit teratas; bandingkan e cert ke eksponen
   tetap atau pakai e terikat root secara eksplisit.
5. Periksa return RSA publik; memcmp constant-time untuk
   kebersihan, walau bukan primitif di sini.

## 12. Keyakinan

- Peta fungsi/taint + semantik primitif §1–§4: **tinggi (±90%)**,
  disassembly entry-persis kedua binary, fungsi yang sama.
- 9.1 celah parser: **tinggi** di lapis parser (PL+DA2), belum
  terbukti di perangkat; bukan jalur host pra-auth — keyakinan
  tinggi. Dampak ke free-unbrick unit locked: **nol** sejauh
  sudut ini, karena gerbangnya storage-write/SLA.
- PSS §7 bersih: **tinggi** untuk padding/MGF1/urutan; isi
  bignum/HW pengecualian §10.
- 9.2–9.4, 9.9, 9.11 sebagai cacat kode: **tinggi**; dampak
  runtime persis (memori tetangga) **sedang**, belum uji perangkat.
