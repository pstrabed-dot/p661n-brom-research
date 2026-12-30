# Brutal20 sudut B — Isi SHA-256 + bignum/HW RSA seclib preloader & DA2 P661N (MT6833)

Offline murni, read-only. HP tidak disentuh, tidak flash, tidak kirim
pesan, **tanpa PoC/payload/rantai eksploitasi siap pakai** — audit +
vonis saja. Menutup pengecualian brutal19 §10 (isi kompresor SHA-256,
isi bignum/HW RSA, nilai eksponen tetap, perilaku sig ≥ n / n genap).

Bahan (hash diverifikasi ulang sesi ini):
- Preloader slot B `preloader_b_143_8ysh.img` 4.194.304 B, sha256
  `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`,
  VA = file + `0x1FFF10`, Thumb-2. Offset di bawah = VA.
- DA `MT6833_2.bin` 771.152 B, sha256
  `fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`;
  region DA2 off 349172 len 421980, VA `0x40000000+off`.
  Offset DA2 di bawah = offset region.
Metode: Capstone 5.0.7 sendiri sesi ini dari entry persis tiap fungsi
+ pemanggilnya; brutal11/16/19 + audit-oaep titik mulai, bukan bukti
pengganti.

## 0. Vonis

**Tidak ada celah baru; vonis pra-auth/pasca-SLA brutal19 tidak
berubah.** Koreksi peta terpenting: **tidak ada kompresor SHA-256 SW
dan tidak ada bignum RSA SW di jalur seclib preloader/DA2-PSS** —
keduanya wrapper ke engine kripto HW yang sama (base literal
`0x10210000` di kedua binary). Satu-satunya bignum SW adalah jalur
OAEP SLA DA2 `0x434D8`→modexp `0x4813C`, dan itu pun modulus/
eksponen tetap dari kunci SLA, host hanya mengumpan ciphertext.

Yang terbukti sesi ini:

1. **Eksponen RSA tetap = 65537 (`0x10001`)** di kedua binary
   (PL `0x24D504`, DA2 `0x4A2C0`), dimuat sebagai operand HW slot 3
   1 word. Field `e` cert memang tidak mengalir ke operasi
   (menguatkan brutal19 §6 dengan nilai persisnya).
2. **Padding + length-encoding SHA-256 terjadi di dalam HW**, bukan
   SW: host hanya mengirim descriptor (alamat, panjang chunk,
   flag final). Tidak ada kode padding/length SW yang bisa cacat;
   yang bisa diaudit adalah pengemasan panjangnya — dan itu rapi
   (§2): chunk dipaku ≤ `0xFFFFF0`, field panjang descriptor 24-bit,
   len 0 ditolak, final-kosong ditolak.
3. **Modulus HW RSA tidak divalidasi sama sekali** di wrapper
   (ganjil/nol/kecil/bit-teratas tidak dicek, sig ≥ n tidak dicek),
   return HW selalu dilaporkan 0, poll status tanpa timeout, status
   error HW tidak dibaca (§3). Semua itu **tidak terjangkau host
   pra-auth**: modulus pra-auth = kunci OEM root-bound (sig DA) /
   kunci SLA tetap (OAEP); host hanya mengendalikan sig/ciphertext
   dan data. Modulus aneh hanya bisa masuk lewat storage-cert
   (kelas desync brutal19 §5, yang sudah memberi kendali kunci
   subjek) atau pasca-SLA — tidak ada privilege baru.
4. Fail-closed tetap: EM di-nol-kan sebelum RSA, PSS flag==1 wajib
   (brutal19 §6–§7), return SHA dicek pemanggil sig-verify
   (PL `0x24A988`), OAEP SW menolak ct > n dan modulus ≤ 0 (§4).

## 1. Peta fungsi (koreksi brutal19 §1/§10)

| Fungsi | Preloader | DA2 | Isi sebenarnya |
|---|---|---|---|
| SHA ctx init | `0x24B860`→`0x24C9E0` | `0x48D0C`→`0x49728` | reset state HW |
| SHA ctx update | `0x24B87E`→`0x24CA08` | `0x48D2A`→`0x49758` | buffer 64 B + descriptor HW |
| SHA ctx final | `0x24B944`→`0x24CA9C` | `0x48DEE`→`0x497F0` | descriptor final + baca digest HW |
| SHA one-shot | `0x24B99A`→`0x24CAC0` | `0x48E44`→`0x49814` | init+update(final)+baca |
| SHA descriptor | `0x24CC9C`/`0x24CD70`/`0x24CE64`→`0x24CEF4`/`0x24D038`/`0x24D15C` | `0x49B30`/`0x49BF8`/`0x49CF0` | bangun descriptor 6 word |
| Submit descriptor | `0x24CEC6` | `0x498D4` | poll + tulis `+0xE80..0xE94` |
| RSA publik wrapper | `0x24B85C`→`0x24CAE8` | `0x43650`→`0x4983C` | HW, selalu return 0 bila argumen non-null |
| RSA key setup | `0x24D498` | `0x49DFC` | config 2048-bit + parameter Montgomery HW |
| RSA modexp HW | `0x24D4EE` | `0x4A2B0` | operand slot + cmd `0x13` |
| RSA SW (OAEP saja) | — | `0x434D8`→`0x4813C` | bignum SW gaya mbedTLS |

Clock/power engine: PL refcount di `0x24C9A0` (tulis `0x18000000` /
`0x08000000` ke MMIO literal), DA2 tulis langsung `0x18000000` ke
`0x10001088` (literal `0x497E0`/`0x49890`). Base engine `0x10210000`
literal PL `0x24CA94` dkk, DA2 `0x4980C`/`0x4988C`.

Taint tidak berubah dari brutal19 §1: host pra-auth hanya sig DA
preloader (data+sig, modulus OEM) dan ciphertext SLA DA2 (modulus/
eksponen kunci SLA tetap); sisanya storage atau pasca-SLA.

## 2. SHA-256: pengemasan panjang, padding, length

### 2.1 Ctx API identik kedua binary

Ctx: `[+0]` total bit 64-bit, `[+0x28]` buflen, `[+0x2C]` flag,
`[+0x30]` buffer 64 B. State kompresi **tidak ada di ctx** — hidup
di HW; ctx hanya buffering ekor.

- Init (`0x24B860`/`0x48D0C`): nol-kan buflen+total, reset HW.
  Null ctx → error −1.
- Update (`0x24B87E`/`0x48D2A`): null ctx/data dan buflen > `0x40`
  ditolak (error −1/−2/−3); len 0 = sukses no-op. Data digabung ke
  buffer; blok penuh dikirim HW non-final, **selalu menyisakan
  1..64 B di buffer** (chunk langsung hanya bila sisa > `0x40`,
  `0x24B8A4`/`0x48D4C`) — jadi final tidak pernah kosong untuk
  pesan tak-kosong, termasuk kelipatan 64 persis.
- Final (`0x24B944`/`0x48DEE`): buflen 0 → error −4 (pesan kosong
  atau final ganda ditolak); buflen > `0x40` → −3. Selain itu buffer
  dikirim descriptor **final=1** lalu digest dibaca dari HW.
  Total bit ctx diperbarui (`0x24B960–0x24B976`) tapi **tidak
  diteruskan ke HW** — akuntansi mati; HW menghitung panjangnya
  sendiri dari descriptor update/final. Tidak ada jalur host untuk
  memalsukan length-encoding selain lewat panjang data itu sendiri.
- One-shot (`0x24CAC0`/`0x49814`): init → update(data,len,final=1)
  → baca digest. **len 0 → error 1** di `0x24CA08`/`0x49758`
  (cbz len), jadi hash pesan kosong tidak pernah dihasilkan jalur
  ini; pemanggil yang butuh hash kosong akan gagal tertutup.

### 2.2 Chunking + field panjang descriptor

Pengirim HW (`0x24CA08` PL, `0x49758` DA2): len dipecah chunk
≤ `0xFFFFF0` (literal `0x24CA98` / `0x497D8`), pointer maju 64-bit
dengan carry (`0x24CA62–0x24CA66`), chunk non-final flag 0, chunk
terakhir flag final dari pemanggil. Descriptor 6 word ditulis
`0x24CEC6`/`0x498D4` ke `base+0xE80..0xE94` sesudah poll
`[base+0xE9C]` nibble bawah ≠ 0 (tanpa timeout).

Field panjang di pembangun descriptor update `0x24D038`:
`w1 = ((len & 0xFFFFFF) << 2) | 2` (`0x24D0CE–0x24D0DE`), flag final
byte terpisah memilih jalur tunggu-status. Chunk ≤ `0xFFFFF0` <
2^24, jadi **tidak ada truncasi** untuk semua pemanggil internal
yang teramati; truncasi hanya mungkin bila pemanggil internal baru
melewati chunking — tidak ditemukan. Alamat descriptor 64-bit
(lo/hi) dari konversi `0x24C978`/`0x24C990` (cache clean/invalidate
+ phys, dipanggil sebelum/sesudah submit di `0x24CD70`).

Penyelesaian: hanya descriptor final yang menunggu status
(`0x24D3D8`: poll `[base+0xA00]` ≠ 0 lalu `[base+0xBA0]`, 1 = ok,
selain 0/1 = error; tanpa timeout). Error chunk non-final baru
muncul di tunggu final — tetap fail-closed karena return SHA dicek:
sig-verify PL `0x24A988` (cbnz → error), sig DA host
`0x249B1A–0x249B28` gagal `0x102004` (brutal11 §4), one-shot
meneruskan error update/final apa adanya.

### 2.3 Yang tidak bisa diaudit SW

Kompresi, padding `0x80…length`, dan lebar counter panjang internal
adalah silikon. Konsekuensi taint:

- Host/storage mengendalikan **isi + panjang** data; panjang yang
  sampai ke HW adalah panjang yang sudah dipaku pemanggil (sig DA:
  len data DA terikat buffer unduhan, brutal11; TBS: panjang hasil
  wrap parser brutal19 §5 — HW meng-hash persis sepanjang itu,
  tidak menambah/mengurangi; image: panjang header storage/pasca-SLA).
- Length-extension lewat API tidak ada: final mengosongkan buflen
  dan final kedua ditolak; update sesudah final tanpa init akan
  mengirim descriptor ke state HW pasca-final yang perilakunya
  tak diketahui, tapi tidak ada pemanggil yang melakukannya dan
  host tidak punya akses API ini — semua pemanggil teramati
  init-dulu (one-shot, ctx init eksplisit).
- State HW global tunggal: dua ctx bergantian tanpa init akan
  saling merusak hash. Konteks boot/DA single-thread; tidak ada
  permukaan host untuk menyela di tengah operasi. Bukan celah,
  tapi alasan hash tidak boleh diinterleave vendor.
- Overflow panjang total ≥ 2^32: chunking + pointer 64-bit aman di
  SW; counter HW tak diketahui lebarnya, tapi data sebesar itu
  tidak muat buffer unduhan/image yang dipaku pemanggil di atas.

## 3. HW RSA: register interface, modulus, sig ≥ n, fault/timing

### 3.1 Urutan persis (PL `0x24CAE8`, DA2 `0x4983C`)

1. Argumen null → error 2/3; selain itu **selalu return 0**
   (PL `0x24CB3A`, DA2 `0x49878`) apa pun hasil HW.
2. Key setup `0x24D498`/`0x49DFC`: config ukuran dari bit-length
   (PL: len byte pemanggil `0x100` → `<<3` = 2048; DA2: konstanta
   `0x800`), `0x24D8A4`/`0x49EAC` menulis `[base+0x81C]=1`, tabel
   slot `+0x90..0xB0`, dsb; modulus dimuat slot 0 (0x40 word);
   rangkaian cmd `8` berulang `0x24D580`/`0x4A008` menghitung
   parameter Montgomery; hasil 5 word dibaca ke keystruct `0x14` B.
3. Modexp `0x24D4EE`/`0x4A2B0`: config 2048 lagi; operand dimuat
   `0x24D944`/`0x49F4A`: slot 0 = modulus 0x40 word, slot 1 =
   keystruct 5 word, slot 2 = sig 0x40 word, **slot 3 = eksponen
   `0x10001` 1 word** (PL `0x24D504–0x24D50A`, DA2
   `0x4A2C0–0x4A2C4`). Cmd `0x13` via `0x24D8EC`/`0x49EF4`
   (word perintah dirakit bitfield, ditulis `[base+0x80]` sesudah
   poll `[base+0xB0]` bit0). Hasil slot 4 dibaca 0x40 word
   `0x24D9D2`/`0x49FD8`; `[base+0x81C]=0` (`0x24D8E4`/`0x49EEC`).
4. Muat operand `0x24D944`: poll `[base+0xB4]` bit0, tulis alamat
   slot `[base+0xD4]`, stream word ke `[base+0xD8]`, padding nol
   ke kelipatan 4 word + sisa kapasitas slot dari `[base+0x90+
   slot*4]`. Baca hasil: `[base+0xE4]` alamat, `[base+0xDC]` data.
   Panjang operand tidak dicek terhadap kapasitas slot di fungsi
   ini; semua pemanggil teramati memaku 0x40/5/1 word.

### 3.2 Modulus genap/nol/kecil, sig ≥ n

**Tidak ada validasi SW sama sekali**: tidak ada cek ganjil, nol,
bit teratas, ambang minimum, maupun sig < n di wrapper, key setup,
atau modexp — config hanya dari bit-length 2048 tetap. Perilaku HW
atas n genap/nol/kecil atau sig ≥ n tidak bisa ditentukan offline
(kandidat: hasil sampah, status error yang tidak dibaca, atau
hang di poll tanpa timeout). Dampaknya dibatasi taint + gerbang
sesudahnya:

- Pra-auth sig DA: n = kunci OEM root-bound, host hanya sig+data.
  Sig ≥ n / sig aneh paling jauh menghasilkan EM sampah/hang;
  EM di-nol-kan dulu dan PSS flag==1 wajib (brutal19 §6–§7), jadi
  sampah tidak bisa lolos kecuali menembus PSS itu sendiri.
  Hang = DoS sesi preloader yang memang dikendalikan host
  (reboot mengakhiri), bukan lompatan auth.
- Cert storage/pasca-SLA: n issuer terikat root/subject
  (brutal19 §5–§6). n kecil/genap/nol hanya masuk bila ekstraksi
  desync brutal19 sudah memberi kendali field kunci — saat itu
  penyerang sudah memegang kunci subjek pilihannya, kelemahan
  modulus tidak menambah apa-apa. n ber-leading-zero bernilai
  kecil yang lolos cek panjang `0x100` (brutal19 §6) tetap harus
  cocok root/subject persis.
- Timing: eksponen tetap publik, n dan sig publik; tidak ada
  rahasia di operasi publik ini. Timing HW tak terukur offline
  dan tidak relevan untuk vonis.
- Fault: tidak ada redundansi/verifikasi ulang hasil HW; satu
  fault fisik yang mengubah EM/hash tetap harus lolos PSS
  trailer+PS+H′ persis. Injeksi fault fisik di luar model
  free-unbrick software unit brick; dicatat sebagai pengecualian.

## 4. Bignum SW OAEP DA2 `0x434D8` → modexp `0x4813C`

Satu-satunya bignum SW; taint host pra-auth hanya ciphertext
`0x100` B, modulus+eksponen dari kunci SLA tetap pemanggil
`0x48518` (audit-oaep). Struktur gaya mbedTLS mpi (init `0x47194`,
free `0x47298`, read_binary `0x47D6C`, cmp `0x47BF0`, mul `0x47810`,
square `0x47892`, mod `0x47C38`).

- Wrapper `0x434D8`: semua argumen null ditolak; tiga bignum
  di-init dengan pembersihan berurutan bila gagal; read_binary
  ketiganya dicek. **ct > n ditolak** (`0x4359A–0x435BC`:
  cmp(n,ct)==−1 → error −5); ct == n lolos dan menghasilkan 0 →
  OAEP decode gagal tertutup. Hasil lebih besar dari `*outlen`
  ditolak sebelum copy (audit-oaep, `0x435D2–0x435D8`); export
  right-aligned sesudah memset.
- Modexp `0x4813C`: eksponen negatif ditolak, **modulus ≤ 0
  ditolak** (`0x48174–0x4817C`, ble → error −3) — jadi n nol/
  negatif SW tertutup, beda jalur HW. Modulus genap tidak ditolak
  tapi juga tidak dibutuhkan: reduksi generik mod-per-langkah
  (`0x47C38` sesudah tiap square/mul), bukan invers Montgomery,
  jadi n genap/kecil tetap terhitung benar secara matematis;
  dengan n SLA tetap hal ini tidak terjangkau host.
- Square-and-multiply bit-per-bit dari MSB (`0x481E2–0x4827C`):
  cabang atas bit eksponen, mul hanya bila bit 1 — **tidak
  constant-time**, tapi eksponen publik tetap; yang bocor lewat
  timing hanya pola bit eksponen publik + ukuran operand host
  sendiri. Bukan oracle rahasia.
- Kegagalan alokasi di grow/mul/mod diteruskan sebagai error dan
  bignum dibersihkan (`0x48286–0x4829A`); assert null base/out
  (`0x4814E–0x48162`) = log + loop hang, tidak terjangkau dari
  pemanggil yang sudah cek null.
- Isi helper mul/square/div tidak diaudit baris-per-baris
  (pengecualian §6); antarmuka, cek tanda/nol, urutan, dan
  fail-closed-nya yang diverifikasi. Pencocokan versi mbedTLS /
  CVE hulu tidak dilakukan (offline, tanpa sidik versi di binary
  yang teramati sesi ini).

## 5. Vonis per kandidat

| # | Kandidat | Vonis | Taint |
|---|---|---|---|
| 5.1 | Padding/length SHA cacat SW | Tidak ada SW-nya; HW + pengemasan rapi | — |
| 5.2 | Truncasi panjang descriptor SHA | Bukan celah; chunk `0xFFFFF0` < field 24-bit | host/storage panjang terikat pemanggil |
| 5.3 | Hash kosong / final ganda / length-extension API | Ditolak (−4/error 1); tak ada pemanggil update-pasca-final | — |
| 5.4 | Error HW SHA diabaikan | Bukan celah; status final dicek, return dicek pemanggil | — |
| 5.5 | Eksponen cert e=1 / e lemah | Bukan celah; eksponen tetap 65537 terbukti | — |
| 5.6 | Modulus HW genap/nol/kecil, sig ≥ n | Tanpa validasi SW, perilaku HW tak diketahui; **tak terjangkau host pra-auth**, PSS menggerbang | storage/pasca-SLA saja |
| 5.7 | Return RSA HW selalu 0, status error tak dibaca | Fail-closed via EM nol + PSS flag==1 | — |
| 5.8 | Poll HW tanpa timeout (SHA+RSA) | DoS/hang saja, host sudah mengendalikan sesi | host pra-auth, tanpa gain auth |
| 5.9 | Timing modexp SW/HW | Bukan celah; eksponen+modulus+sig publik | — |
| 5.10 | OAEP SW ct ≥ n / n ≤ 0 / n genap | ct>n dan n≤0 ditolak; ct==n→0 gagal OAEP; n genap terhitung generik, n tetap SLA | host ct saja |
| 5.11 | State SHA HW global, ctx interleave | Tak ada permukaan host; konteks single-thread | — |
| 5.12 | Fault fisik hasil HW | Di luar model software; PSS tetap gerbang | fisik |

Dampak ke free-unbrick unit locked (preloader `0x2000` + DA2 SLA):
**nol tambahan** dari sudut ini. Permukaan host pra-auth (sig DA
PSS, ciphertext OAEP) tetap bersih sejauh isi kripto yang bisa
diaudit SW; sisa risiko berpindah murni ke silikon (§6).

## 6. Pengecualian eksplisit (sisir 99% sudut ini)

- Silikon engine `0x10210000`: kebenaran kompresor SHA-256,
  padding/length-encoding, lebar counter panjang, perilaku modexp
  atas n genap/nol/kecil dan sig ≥ n, timing, dan status error
  persisnya tidak bisa diaudit dari binary. Semua butuh perangkat
  donor; tidak dieksekusi di sini.
- Helper bignum SW DA2 (mul `0x47810`, square `0x47892`, div/mod
  `0x47C38`/`0x480B0`/`0x47FA4`, grow `0x474A6`) diaudit
  antarmuka+cek error, bukan baris-per-baris; versi/CVE hulu
  mbedTLS tidak dicocokkan.
- Op engine lain di region yang sama (varian hash `0x24CB54`/
  `0x24CB88`/`0x24CC64` PL dan padanannya DA2, op simetris lain)
  hanya dipastikan berbagi jalur descriptor yang sama; tidak
  diaudit satu-satu karena di luar jalur seclib yang dipetakan
  brutal11/16/19.
- Konversi alamat/cache `0x24C978`/`0x24C990` (bit tipe alamat
  1/2/3) dibaca semantiknya, bukan dibuktikan koherensinya untuk
  semua tipe buffer; buffer seclib teramati DRAM biasa.
- Binary acuan ≠ dump unit brick; build lain bisa geser offset.
  Nilai runtime (kunci OEM/fuse unit, status HW) tidak diketahui.

## 7. Mitigasi vendor (pertahanan)

1. Validasi modulus sebelum HW: ganjil, bit teratas set, sig < n;
   baca status error HW dan teruskan sebagai return, jangan
   selalu 0.
2. Timeout semua poll engine (`+0xE9C`, `+0xA00`, `+0xB0`, `+0xB4`)
   dengan reset engine saat kedaluwarsa.
3. Dokumentasikan/uji perilaku HW n genap/nol dan counter panjang
   SHA; kunci ctx SHA agar tidak bisa interleave/update-pasca-final.
4. Modexp SW constant-time bila suatu hari dipakai kunci privat;
   untuk operasi publik saat ini tidak wajib.

## 8. Keyakinan

- Peta HW vs SW + eksponen 65537 + pengemasan SHA §1–§3:
  **tinggi (±90%)**, disassembly entry-persis kedua binary,
  fungsi yang sama.
- Tidak ada celah host pra-auth baru dari sudut ini: **tinggi**
  untuk lapis SW; silikon pengecualian §6 adalah satu-satunya
  sisa tak-terbukti, dan tidak ada bukti positif cacatnya.
- Perilaku HW atas modulus/sig aneh: **tidak diketahui** (bukan
  "aman") — vonisnya bertumpu pada taint + gerbang PSS, bukan
  pada klaim HW berperilaku benar.
