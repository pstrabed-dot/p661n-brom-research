# Brutal21-C — DA2023 vs DA2024: signer SAMA, oracle offline ADA di preloader

Offline read-only, 29 Des 2026. HP tidak disentuh, tidak ada
PoC/payload/flash/pesan, tidak ada unduhan binary. Acuan:
`brutal11-gerbang-da1.md` (gerbang g), `brutal12-da2023.md`
§5–6, `brutal11-seclib.md` §4, `brutal19-seclib-asn1.md` §7
(PSS). Semua hash/offset/verify di bawah dihitung ulang run
ini dari berkas lokal; verify PSS dijalankan dua jalur
independen (implementasi manual MGF1-SHA256 + library
`cryptography`), hasil sama.

**VONIS — KOREKSI brutal11/12: generasi signer DA2023 vs
DA2024 TERPUTUS offline, dan jawabannya SAMA. Kunci publik
verifikasi D7 ternyata compiled-in di image preloader acuan
(modulus 256 B di VA `0x2684E8`, file `0x685D8`), bukan
hanya di seccfg/efuse unit seperti diasumsikan brutal12 §5
("kunci publik unit tidak ada di berkas lokal mana pun" —
gugur). DA1+DA2 pasangan Dec-2023 DAN DA1+DA2 pasangan
Nov-2024 keempatnya lolos RSA-PSS (e=65537, SHA-256,
MGF1-SHA256, salt 32 B, trailer `0xBC`) di bawah modulus
yang sama persis itu. Konsekuensi deterministik: skenario
(b) brutal12 §5 (rotasi signer di antara 2023–2024) MATI;
pasangan 2023 BUKAN kandidat kedua untuk gerbang signer —
di unit mana pun, D7 menerima 2023 iff menerima 2024.
Bila unit brick berotasi sesudah Nov-2024, keduanya gugur
bersama; bila sekelas acuan, keduanya lolos bersama.
Metadata kontainer/DA1 sendiri tidak membawa cert/key-id
(§4) — oracle-nya adalah blob kunci preloader, dan oracle
yang sama bisa memvonis DA kandidat masa depan mana pun
begitu berkasnya ada, tanpa perangkat.**

## 1. Rantai kunci D7: dua blob 256 B, yang dipakai yang kedua

Preloader acuan `preloader_b_143_8ysh.img` 4.194.304 B
sha256 `44a9722d…717d9`, VA = file + `0x1FFF10` (sama
brutal11). Slot A `preloader_a_1_trrv.img` sha256
`0a8b7957…b73` membawa dua blob yang byte-identik.

| Blob | VA | File | sha256 | Head/tail |
|---|---|---|---|---|
| K1 | `0x2683E8` | `0x684D8` | `0d14f0d60adae669340b6d297295097d53aa89f9efe061f4dd370f3ed43ac1f9` | `bf41bf60…` / `…e45fb` |
| K2 | `0x2684E8` | `0x685D8` | `896816173967ac2c2f86b4583562af58a1d95bf949f304d8f253d824ef76ee20` | `c3386814…` / `…ee0c1` |

Keduanya modulus RSA-2048 ganjil, berdampingan persis
sebelum tabel policy `0x2685E8` (brutal12-policy §1).
Urutan muat (disassembly run ini):

1. `sec_init 0x23C704` di `0x23C7F6–0x23C800` memuat **K1**
   via `0x249A80(buf,0x100)` (GOT `0x269B88` → `0x2683E8`)
   ke global kunci `0x276A04` (GOT `0x269C44`), flag
   `0x276B04` = 1.
2. Handler D7 di `0x208C5E` memanggil `0x23C864` SEBELUM
   verify; fungsi itu di `0x23C864–0x23C870` memuat ulang
   kunci dari **K2** (GOT `0x269B8C` → `0x2684E8`),
   menimpa K1. Gagal muat ⇒ assert baris `0x42`.
3. Verify `0x208C84–0x208C92`: `0x23C854(da, len−sig_len,
   da+len−sig_len, sig_len)` → tail `seclib_verify
   0x249AB8`: SHA-256 atas code, byte-reverse sig+kunci
   (`0x24AFD6`), RSA publik e=65537 (brutal20 §1), PSS
   `0x24B62A` salt dipaku = hLen (brutal19 §7), sukses
   hanya return 0 + flag==1.

Jadi kunci penentu gerbang g adalah K2, dan K2 ada di
berkas lokal. K1 teridentifikasi bukan kunci D7: K1
byte-identik dengan modulus di `tecno.auth` lokal
(2256 B, blok di file `0x2B8`/`0x4C4`/`0x6D0` — persis
kandidat yang uji negatifnya dilaporkan brutal12 §5;
negatif itu sekarang terjelaskan: kunci yang salah),
muncul di DA2-2024 kontainer file `0xB9AB8` (DA2 file
`0x646C4`, wilayah modulus SLA DA2), dan di cert issuer
image lokal (lk/tee/mcupm/dtbo/sspm/dpm/spmfw/logo hasil
scan byte run ini). Pola konsisten: K1 = kunci
image-cert/SLA-auth, K2 = kunci signer DA (DAA) yang
hanya muncul di preloader. Label peran K1 = inferensi
dari sebaran itu, keyakinan sedang-tinggi; peran K2 =
terbukti rantai kode + verify §2, keyakinan tinggi.

## 2. Verify PSS: 2023 dan 2024 satu signer

Parameter persis kode: RSASSA-PSS, e=65537, hash SHA-256
atas code (`len−0x100`), MGF1-SHA256, salt 32 B,
emBits `0x800`, trailer `0xBC`, bit atas maskedDB nol.

| Berkas | Byte | sha256 (awal) | K2 | Salt PSS terpulihkan |
|---|---|---|---|---|
| DA1 2023 (kontainer `MT6833_1.bin` `3d3b463e…`, file `0x39DC`) | 333.560 | `e3b53693…` | **OK** | `8ee88686c92c0e5187fcca66d7cca04f270acbe5ab0cdfe10506daca4dd6cb1d` |
| DA2 2023 (file `0x550D4`) | 417.180 | `aa612896…` | **OK** | `d3310bf491a6340f98bbe57bc49cbc40c70ca54587f2421613b450421ff1d0b3` |
| DA1 2024 terbukti (kontainer `MT6833_2.bin` `fd05df0a…`, file `0x39DC`) | 334.360 | `df464021…` | **OK** | `18fb3a86e9b8ad09d4b8f04dc1d979afb2802e51990b08bddaffd84c02d5c320` |
| DA2 2024 (file `0x553F4`) | 421.980 | `484627c1…` | **OK** | `f4c9988360d33f59577714322439d65bd6503e189db062e0611652d89f193d8e` |

Kontrol negatif run yang sama:

- Keempatnya **gagal** di bawah K1 (trailer EM salah) dan
  di bawah K2-terbalik/sig-terbalik — bukan artefak
  endian.
- `DA1-spliced.bin` (`2e6406aa…`, code diubah 32 B di hash
  DA2, tail sama): struktur PSS lolos sampai PS/separator,
  lalu H mismatch di bawah K2 — persis perilaku yang
  diramalkan brutal11 §3b, sekarang terukur offline.
  Kontainer kamakiri-pair region DA1-nya byte-identik
  spliced, hasil sama.
- 28 entri berkas DA lokal lain yang diuji (termasuk
  duplikat antar-folder): DA1/DA2 vendor lain brutal11
  §5.2 (2020/2021/2022, Oppo/Realme/oplus/Vivo/Honor
  kontainer `DA_PL_M6833_HONOR.bin` `2e6baf96…` DA1+DA2,
  `MT6833_DA2_from-saidanimelek26.bin` `21ef28d3…`) —
  **semuanya gagal** K2 maupun K1 (trailer salah /
  sig ≥ n). Vonis S5 brutal11 (vendor lain g=0 di tipe
  `0x11`) naik dari sedang-tinggi menjadi terukur untuk
  berkas-berkas ini, terhadap preloader acuan.

Catatan samping: K1 tidak ditemukan di kontainer 2023
maupun Honor, hanya di DA2-2024 — modulus SLA DA2
berbeda antar generasi itu tidak diaudit run ini;
relevan untuk SLA di dalam DA2, tidak untuk gerbang D7/g.

## 3. Implikasi ke gerbang g (menggantikan brutal11 S2, brutal12 §5–6)

1. **S2 brutal11 terputus**: DA1 terbukti Nov-2024 di
   preloader "generasi 2023" bukan lagi tak-terputus —
   karena signer-nya satu, pertanyaan generasi 2023-vs-
   2024 tidak ada. Yang tersisa hanya: apakah K2 unit
   brick sama dengan K2 acuan (build `20250106`) atau
   sudah berotasi sesudahnya.
2. **Pasangan 2023 dicoret sebagai kandidat signer.**
   Nilai tunggal yang diberikan brutal12 §6.2 (unit tua
   menolak 2024 di D7 tetapi menerima 2023) mustahil
   secara kriptografi: satu kunci privat menandatangani
   keduanya. Menguji 2023 sesudah bukti `0x7024` dengan
   DA1-2024 teridentifikasi tidak memberi informasi
   signer apa pun — hasil D7-nya sudah diketahui: sama.
   (Peta wrap brutal12 §2–3 tetap sah sebagai peta kode,
   hanya alasan memilihnya yang gugur.)
3. Bila bukti Phoenix `0x7024` + DA teridentifikasi =
   pasangan terbukti (brutal11 S7): unit = pasca-rotasi
   K2 (atau DA korup, tertutup bila hash cocok), dan
   jalan keluarnya hanya DA Transsion yang ditandatangani
   K2-baru — yang kini bisa **divonis offline sebelum
   menyentuh perangkat**: kandidat sah untuk unit
   sekelas acuan iff PSS-nya lolos K2 di atas; kandidat
   untuk unit pasca-rotasi tidak bisa divonis tanpa
   preloader unit/generasi itu (blob K2-nya yang
   dibutuhkan, bukan perangkat hidupnya).
4. g untuk unit sekelas acuan tetap 1 bersyarat penuh
   (brutal11 S1) dan sekarang juga berlaku untuk DA1
   2023; rentang g tanpa bukti Phoenix tidak digeser
   laporan ini — yang berubah adalah struktur
   ketidakpastiannya: satu bit (K2 unit = K2 acuan?)
   menggantikan tiga keadaan (a)/(b)/(c) brutal12.

## 4. Struktur signer/cert DA1 + metadata kontainer

- DA1 tidak membawa cert, key-id, atau metadata signer
  apa pun: bentuknya code + tail256 = signature PSS
  mentah (brutal11 §3). Tanpa modulus pembanding, dua
  signature PSS (salt acak 32 B) tidak bisa dibuktikan
  se-kunci dari signature-nya saja — tidak ada uji
  gcd/relasi aljabar yang bekerja karena EM tidak
  diketahui (salt tak diketahui 256 bit). Oracle offline
  ada **hanya** karena modulusnya tertanam di preloader.
- Header kontainer `MTK_DOWNLOAD_AGENT` ketiga kontainer
  lokal (2023/2024/Honor) identik di semua field kecuali
  string versi `MTK_AllInOne_DA_v3.3001.<tanggal>_<build>`
  dan ukuran/offset region: magic `0x22668899`, chip
  `0x6833dada`-kelas, entri region (offset/len/load-addr/
  code-len/sig-len `0x100`) — nol field vendor, signer,
  cert, atau generasi kunci. Nama berkas/tanggal kontainer
  tidak membedakan signer (Honor bertanggal 2025-01-01
  tetapi DA-nya gagal K2; 2023 dan 2024 beda tanggal
  tetapi se-signer). Metadata = bukan oracle; jangan
  pakai lagi sebagai bukti generasi.
- Cert-chain cert1/cert2 (brutal11-seclib §2,
  brutal19) adalah jalur image storage, bukan DA:
  DA1 tidak melewati ASN.1 sama sekali. Indeks kunci
  cert tunggal 0 (brutal12-policy §4.3) dan K1 yang sama
  di semua image konsisten dengan satu kunci image;
  K2 terpisah khusus DA.

## 5. DA MT6833 Transsion generasi lain: lokal + web publik

- Lokal: tepat dua pasangan Transsion (2023, 2024),
  se-signer (§2). Tidak ada DA Transsion lebih baru di
  tangan; berkas bernama "2025" lain adalah build vendor
  lain 2021/2023 dan semuanya gagal K2 terukur.
- Web publik run ini (browser.search + Moli fetch,
  29 Des 2026): hasil dominan halaman SEO/vendor tool
  (klaim "DA 2026/auth bypass" tanpa hash, tanpa log
  perangkat, sebagian salah chipset/model) — **gugur**
  sesuai aturan klaim-vendor-tanpa-log. Yang bertahan
  hanya mekanisme umum: FAQ Penumbra
  (https://penumbra.itssho.my/Penumbra/FAQ, dibuka via
  Moli) — `0x7024` = DA gagal verifikasi signature
  preloader (DAA), OEM bisa menginvalidasi DA lama
  sesudah update. Analog rotasi MT6789 Hovatek sudah di
  ledger (brutal8 §4/brutal11 §6), chip beda. Tidak
  ditemukan DA Transsion MT6833 generasi lebih baru
  dengan hash/log yang bisa diverifikasi dalam sisir
  ini; tidak ada binary diunduh.

## 6. Pengecualian eksplisit (99%)

- Build/K2 unit brick tidak diketahui: bila preloader
  unit lebih baru dari acuan `20250106` dan K2-nya
  berotasi, kedua pasangan gugur bersama — laporan ini
  memutus 2023-vs-2024, bukan K2-unit-vs-K2-acuan. Satu
  data penentu tetap tahap Phoenix (brutal11 §7).
- Peran K1 (image/SLA) inferensi sebaran byte, bukan
  rantai kode lengkap; tidak memengaruhi vonis K2.
  Perbedaan modulus SLA DA2 2023 vs 2024 tidak diaudit.
- Sisir web terbatas query run ini; ketiadaan DA baru
  publik adalah "tidak ditemukan dengan bukti", bukan
  bukti tidak ada. DA dari firmware Transsion MT6833
  pasca-2024 yang sah akan langsung teruji oleh oracle
  §2 begitu berkasnya diperoleh secara sah.
- Nol eksekusi perangkat. Oracle ini memvonis signer
  offline; gerbang sesudah g (wrap brutal9, SLA DA2)
  tidak digeser.
