# Brutal26-B — EMSG replay: syarat tuntas kode DA2 + rancangan analisis capture offline

Offline/read-only, 30 Des 2026. HP tidak disentuh. Tanpa PoC,
tanpa payload, tanpa skrip kirim/replay — laporan ini hanya
memetakan syarat dari kode dan merancang analisis capture
yang (kalau ada) sudah terekam dari sesi sah sendiri.

Acuan utama sesuai tugas: brutal10 (4 berkas), brutal11
(5 berkas), brutal22 (6 berkas) di folder ini. Karena
brutal10 nol menyebut EMSG dan brutal11/22 hanya menyebutnya
di panel + oracle K1/K2, syarat kode dirinci dari laporan
DA2 yang dirujuk rantai itu sendiri: `lead-hrid-emsg.md`,
`fuzz-da2-praauth.md`, `audit-oaep-48518.md`,
`alternatif-praauth-slot.md`, `paket-a/INSTRUKSI-CAPTURE-PHOENIX.md`,
dan akar bedahnya `../bedah-28des/jalur-4-emsg-sla.md`.
Tidak ada disassembly baru run ini; semua offset/hash adalah
warisan terverifikasi laporan-laporan itu, disebut supaya
bisa dicek ulang, bukan bukti baru.

## Vonis ringkas

1. **Mekanisme replay utuh menurut kode DA2 acuan, syaratnya
   sempit dan bisa dienumerasi tuntas (§2).** EMSG sah untuk
   HRID[0:8] unit itu, tertangkap utuh byte+panjangnya, di
   sesi DA2 yang belum ter-latch, sesudah `0x40013` di sesi
   yang sama, pada DA2 bermodulus SLA yang sama — itu perlu
   dan (menurut kode) cukup. Random sesi, waktu, expiry,
   counter, model, dan versi DA secara eksplisit **bukan**
   syarat.
2. **Yang belum ada bukan syarat kode, tapi bahannya:**
   belum diketahui ada capture EMSG unit target, format sesi
   Phoenix persis belum teramati, dan replay belum pernah
   diuji di perangkat. Brutal11-panel: "DA2 pra-SLA mati
   selain EMSG replay seunit bersyarat capture", R ±0–0,15%
   (titik 0,03%); brutal22-panel: ΔR=0 — modulus SLA
   2023=2024 identik menghapus pembeda versi, tapi "tak
   cipta capture/buktikan anti-replay" (koreksi C4). Laporan
   ini tidak menggeser R; ia menajamkan apa yang harus
   dibuktikan capture supaya R hidup/mati secara biner.
3. **Capture yang bernilai bukan cuma blob-nya.** Blob tanpa
   challenge pendahulu + status sesudahnya + identitas DA
   tidak membuktikan ikatan unit maupun keabsahan. Paket
   bukti minimum dirinci §4; analisis offline-nya §5;
   matriks keputusan §6.

## 1. Posisi di rantai gerbang (konteks brutal10/11/22)

Replay tidak berdiri sendiri; ia gerbang terakhir DA2,
bukan pengganti gerbang sebelumnya:

- Unit harus enumerasi sebagai preloader (PID `0x2000`) dan
  DA1 harus lolos verifikasi signer preloader (gerbang g
  brutal11), lalu DA2 lolos hash `boot_to` dari DA1.
  EMSG tidak membantu satu pun tahap ini. Sesi Phoenix yang
  terbukti mencapai SLA sekaligus membuktikan g=1 untuk DA
  yang dipakai sesi itu (brutal11-gerbang-da1 §7); sebaliknya
  `0x7024` dengan DA teridentifikasi = g=0 untuk DA itu dan
  EMSG tidak relevan di sesi tersebut.
- Di DA2, registry pra-auth `0x11B68` hanya mendaftarkan
  4 devctrl: `0x40013` (challenge), `0x2000B` (EMSG),
  `0x2000C` (all-in-one, tidak diparse pra-SLA), `0x40016`
  (status SLA=1). Registry besar `0x11888` (permukaan
  baca/tulis partisi) hanya dipanggil dari cabang sukses
  handler `0x2000B` di `0x69D0`, sesudah `bl sla_verify`
  `0x69C2` — pemanggil tunggal, tanpa jalur pointer-tabel
  lain (fuzz-da2-praauth §1). Cabang predikat=0 ke registry
  besar adalah kode mati (predikat konstanta 1).
- Brutal10 tidak menambah/mengurangi syarat EMSG: peta
  storage/verify-nya menunjukkan rutin tulis resident tapi
  dispatcher tertutup dan catatan desainnya sirkular
  (butuh kontrol/tulis/DA sah dulu) — diringkas
  brutal11-panel sebagai alasan unbrick menyempit, dengan
  EMSG replay sebagai satu-satunya sisa DA2 pra-SLA.
- Brutal22-k1k2-oracle memisahkan dua modulus DA2 yang
  selama ini tertukar label: modulus **SLA/EMSG** 2023
  (file `0x4F3CC`) = 2024 (file `0x4FF38`) byte-identik,
  sha256 `4f1ef5b4…23937`, e=65537; yang berotasi
  2023→2024 adalah modulus OEM-custom cert1-root
  (M23 `e00814eb…1311` → K1 `0d14f0d6…c1f9`). Rotasi OEM/K1
  tidak menyentuh EMSG; rotasi SLA antar dua generasi ini
  terbukti tidak ada.

## 2. Syarat perlu dan cukup menurut kode DA2 acuan

Biner acuan: region DA2 421.980 B, sha256 `484627c1…fbb0`,
VA `0x40000000+off` (kontainer `MT6833_2.bin` `fd05df0a…53d02`).

### 2.1 Syarat bahan (EMSG-nya sendiri)

| # | Syarat | Dasar kode |
|---|---|---|
| B1 | Blob adalah ciphertext RSA-2048 OAEP (SHA-256, MGF1-SHA256) di bawah modulus SLA `0x4FF38` + e=65537 — yaitu diterbitkan pemegang kunci privat pasangan modulus itu (server auth), bukan dibuat lokal | `sla_verify` `0x10A4C`, pool `0x10C14`→`0x4004FF38`, eksponen pool `0x10C18`→`0x40050038` (`01 00 01`); dekripsi `bl 0x48660` di `0x10AAA`; decoder OAEP `0x483B0` (audit-oaep) |
| B2 | Plaintext hasil dekripsi ≥ `0x48` byte efektif: `plain[0:8]` bebas pilihan penerbit, `plain[8:0x48]` = hex64(SHA256(`plain[0:8]` ‖ chipid32)), chipid32 = 32 char hex dari 16 byte pertama SHA256(HRID[0:8]‖HRID[0:8]) | `0x10AE0`–`0x10B98`, banding `0x40` byte di `0x10BD6`; byte plaintext sesudah `0x48` tidak dibaca, outlen dekripsi diabaikan |
| B3 | Ikatan unit hanya **HRID[0:8]** (8 byte pertama efuse `0x11C10140/44`). HRID[8:16] tidak ikut; unit lain hanya lolos bila kebetulan berbagi HRID[0:8] yang sama — HRID adalah HW random ID per SoC, jadi itu praktis tidak terjadi (lead-hrid-emsg §1, keyakinan tinggi, belum diukur dua unit P661N) | HRID diambil dari struct challenge `+0x14`, hanya 8 byte diduplikasi (`0x10AF2`) |
| B4 | Blob tertangkap **utuh: byte persis + panjang persis** seperti dikirim host. Panjang yang diharapkan ±256 B (satu chunk OAEP); handler menerima ≤2 MB dan mendekripsi per chunk `0x100` dengan output ≤`0xBE`/chunk, jadi kelipatan 256 yang lebih panjang tidak ditolak bentuknya — tapi plaintext sah hanya butuh satu chunk | handler `0x6950` alloc/memset 2 MB; chunk decoder `0x48660`; fuzz-da2 §5 |
| B5 | DA2 yang menerima bermodulus SLA sama. Terbukti untuk pasangan 2023 dan 2024 (byte-identik, brutal22 §4); DA2 vendor/generasi lain tidak dijamin — modulus SLA P661N tidak muncul di DA generik yang dicek jalur-4 | brutal22-k1k2-oracle §4; jalur-4 §Bahan |

Catatan B4: jangan men-trim/memad blob hasil capture
"supaya rapi". Syaratnya adalah artefak persis yang pernah
diterima DA; setiap perubahan byte/panjang mengubah
ciphertext dan tidak bisa divalidasi offline (§5.3).

### 2.2 Syarat sesi (keadaan DA2 saat blob diserahkan)

| # | Syarat | Dasar kode |
|---|---|---|
| S1 | DA1+DA2 sudah jalan di unit itu (gerbang g + hash DA2, §1) dan registry pra-auth terdaftar | fuzz-da2 §1; brutal11-gerbang-da1 §2/§7 |
| S2 | `0x40013` pernah dipanggil **di sesi DA2 yang sama** sebelum `0x2000B` dinilai. Isi challenge tidak dibandingkan — hanya flag `*0x4006B7EC=1` yang dicek, dan itu pun **sesudah** dekripsi | `sla_get_random` `0x10974` set flag `0x10A1A`–`0x10A20`; cek flag `0x10AC4`–`0x10ACA`, gagal → `0xC0020004` "SLA random data invalid." |
| S3 | Sesi belum ter-latch: belum ada error serius sebelumnya di sesi ini. Satu `0x2000B` gagal (dekripsi `0xC002004A` atau mismatch/flag `0xC0020004`) melatch dispatcher (`0x400692EC=1`); sesudahnya devctrl praktis hanya sentinel sampai sesi DA diulang dari awal | fuzz-da2 §2 (latch major `0x7160`, devctrl sesudah latch hanya `0x40015` tak terdaftar) |
| S4 | Framing transport benar: header 12 B magic `0xFEEEEEEF`, length ≤ kapasitas handler 2 MB. Field type tidak dibaca. Length > kapasitas → payload tidak dibaca, stream desync, dan handler tetap memanggil `sla_verify` atas buffer nol → gagal + latch | recv inti `0x729C`, clamp `0x72DA`–`0x72F0`; fuzz-da2 §3 |

Rekonsiliasi dua laporan yang tampak bertentangan:
jalur-4 mencatat `sla_verify` sendiri tidak punya counter
dan flag tidak dinolkan sesudah gagal, sehingga "EMSG boleh
dicoba berulang dalam sesi". Itu benar di level fungsi,
tapi **tidak berlaku di level sesi**: latch dispatcher
(fuzz-da2, lebih baru dan lebih lengkap) menutup sesi
sesudah satu kegagalan serius. Vonis yang mengikat:
**satu percobaan SLA per sesi DA2; gagal = ulang sesi dari
awal, bukan lockout permanen.** Sukses kedua dalam sesi
yang sama hanya mendaftarkan duplikat registry besar,
tanpa handler baru (brutal14 §5) — tidak ada nilai
mengulang EMSG yang sudah lolos.

### 2.3 Yang secara eksplisit BUKAN syarat

Dibuktikan tidak dibaca/dibandingkan di `sla_verify`
(jalur-4, fuzz-da2 §5, lead-hrid-emsg §3):

- Random sesi challenge (deterministik per unit:
  SHA256(HRID[0:8]‖HRID[0:8])[0:16] di-XOR 1 byte TRNG di
  4 byte pertama; satu-satunya xref ke alamat random ada
  di `sla_get_random` sendiri). Challenge sesi capture
  tidak perlu sama dengan challenge sesi replay.
- Timestamp, expiry, nonce, counter percobaan, lockout
  permanen — tidak ada field-nya di plaintext yang dibaca
  maupun di fungsi.
- Versi/hash DA, model, versi SLA secara eksplisit — hanya
  modulus + algoritma yang mengikat (B5). Karena itu
  EMSG dari sesi DA2-2023 sah secara kriptografi di
  DA2-2024 dan sebaliknya (brutal22 §4 implikasi a).
- Nilai `plain[0:8]` itu sendiri (bebas penerbit, hanya
  masuk hash B2), plaintext sesudah `0x48`, HRID[8:16],
  MEID/chip-id usbdl `0xe1`.
- Kredit/saldo/server saat replay: server hanya berperan
  saat EMSG **diterbitkan**; DA tidak menghubungi siapa
  pun saat menilai. Kebijakan server tidak mengubah
  perilaku DA sesudah blob ada.

### 2.4 Mode gagal dan kode yang membedakannya

| Gejala | Arti menurut kode |
|---|---|
| `0xC002004A` "SLA signature invalid." | Dekripsi OAEP gagal: blob korup/terpotong, bukan OAEP di bawah modulus ini, atau panjang bukan bentuk chunk sah. Terjadi **sebelum** cek flag/HRID, jadi tidak membuktikan apa-apa soal unit |
| `0xC0020004` "SLA random data invalid." | Dekripsi lolos tapi flag `0x40013` sesi ini 0 (S2 dilanggar) |
| `0xC0020004` "SLA Mismatch." | Dekripsi + flag lolos, hash B2 tidak cocok = EMSG bukan untuk HRID[0:8] unit ini (atau plaintext bukan format B2) |
| `0xC0010005`/`0xC0010006` | Magic/length transport salah (S4); sesi ikut ter-latch lewat jalur handler |
| `0xC0010001` sesudah satu gagal | Latch S3 sudah kena; bukan vonis atas blob |
| "SLA PASS" + registry besar terdaftar | Semua B1–B5 + S1–S4 terpenuhi untuk unit+DA itu |

Dua cacat higienis decoder yang **bukan** syarat/celah:
byte Y=EM[0] tidak dicek dan memcmp lHash tidak
constant-time (audit-oaep §6) — keduanya tidak memberi
primitif tanpa kunci privat dan dengan latch satu
percobaan/sesi. Jangan jadikan dasar klaim bypass.

## 3. Kenapa capture adalah satu-satunya bahan yang kurang

- Challenge `0x40013` bersifat publik per desain (server
  membutuhkannya): struct `0x44` B = versi `0x00010005`
  `+0x00`, random16 `+0x04`, HRID16 `+0x14`, HRID16 lagi
  `+0x24` + nol `+0x34..0x43`. Dari challenge saja EMSG
  tidak bisa dibuat — butuh kunci privat server (B1).
- EMSG hanya ada sebagai blob host→device di sesi auth
  sah untuk unit itu. Tidak ada salinannya di perangkat
  yang bisa dibaca pra-SLA (registry pra-auth nol handler
  baca; whitelist usbdl preloader tidak mencakup efuse
  HRID, lead-hrid-emsg §2), dan EMSG unit lain tidak
  berguna (B3).
- Status pengetahuan saat ini (brutal11/22/23/24-panel
  konsisten): sesi berbayar Phoenix dilaporkan gagal dan
  kredit terpakai, tetapi **tahap gagal persis, identitas
  DA, dan ada/tidak capture belum diketahui**. Kredit
  terpotong saja tidak membedakan apa-apa
  (brutal11-gerbang-da1 §7). Karena itu R tetap kecil:
  ia adalah peluang capture sah seunit ternyata ada dan
  utuh, bukan peluang mekanismenya bekerja.

## 4. Paket bukti capture minimum

Capture mentah saja tidak cukup; yang membuat blob bisa
dinilai adalah konteks sesinya. Minimum (menyambung
`paket-a/INSTRUKSI-CAPTURE-PHOENIX.md`, yang sudah siap
kirim ke pemilik unit — laporan ini tidak menggantinya):

1. **Rekaman USB mentah utuh** (`.pcapng` asli, tidak
   diedit/diekspor sebagian), dimulai sebelum unit
   dicolok, tanpa filter, beserta ukuran berkas dan
   catatan interface yang direkam. Rekaman yang mulai di
   tengah sesi tidak bisa membuktikan urutan
   challenge→blob→status.
2. **Challenge pendahulu dalam sesi yang sama**: respons
   `0x40013` struct `0x44` B. Ini pengikat blob ke
   HRID unit mana (B3) — tanpa ini blob anonim.
3. **Blob `0x2000B` host→device utuh + length field
   transport-nya** (B4). Length dari header adalah
   otoritas panjang, bukan tebakan dari potongan paket.
4. **Status balasan sesudah `0x2000B`** (SLA PASS / kode
   error persis §2.4) dan kelanjutan sesi sesudahnya
   (flash jalan/gagal di tahap apa). Inilah satu-satunya
   bukti keabsahan blob yang bisa didapat tanpa kunci
   privat (§5.3).
5. **Identitas DA yang dipakai sesi itu** (nama berkas,
   hash bila bisa didapat) + versi tool + operasi yang
   dijalankan + saldo kredit sebelum/sesudah + jam
   mulai/selesai (form sesi paket-a). Identitas DA
   memutuskan apakah sesi itu membuktikan g dan modulus
   B5, atau memakai jalur auth sendiri di luar DA2 stok.
6. **Folder log tool utuh** sesudah sesi, disalin apa
   adanya. Log teks hampir pasti tidak mencetak blob
   biner, tapi tahap/error/identitas DA biasanya di sana.

Keamanan bahan: EMSG tertangkap = kredensial bearer
seunit permanen menurut kode ini; HRID = identifier unit.
Keduanya disimpan offline seperti kunci, tidak disebar/
diunggah, dan dalam laporan hanya disebut sebagai hash.
Capture hanya dari sesi sah milik sendiri.

## 5. Rancangan analisis capture (offline)

Urutan ini dirancang supaya setiap langkah hanya memakai
bahan §4, tanpa menyentuh unit dan tanpa mengulang sesi
berbayar. Tidak ada langkah yang membutuhkan kunci
privat, dekripsi, atau pembuatan blob baru.

### 5.1 Integritas dan garis waktu

- Hash semua berkas paket §4 saat diterima; kerja hanya
  di salinan, asli tidak diubah. Catat ukuran pcapng vs
  form (selisih = bahan tidak utuh sejak awal).
- Susun garis waktu sesi dari rekaman: enumerasi/PID →
  kirim DA1 → `boot_to` → DA2 jalan → urutan devctrl →
  status akhir. Tahap terjauh yang terbukti menentukan
  vonis g dan apakah SLA pernah dicapai
  (matriks brutal11-gerbang-da1 §7 dipakai apa adanya).
- Periksa kelengkapan rekaman: paket hilang/drop yang
  dilaporkan perekam, jeda tak wajar di tengah transfer
  bulk, rekaman berhenti sebelum status akhir. Capture
  dengan lubang di sekitar `0x2000B` turun kelas jadi
  "blob tidak terbukti utuh" (B4 gugur), bukan "blob
  salah".

### 5.2 Identifikasi kandidat dan cek bentuk

- Kandidat EMSG = payload host→device sesudah challenge
  `0x40013` dalam sesi yang sama, dalam framing transport
  DA (header 12 B magic `0xFEEEEEEF` + length). Bila tool
  ternyata tidak melewati devctrl DA2 stok, kandidat
  dicari dari bentuknya (blob ±256 B host→device sesudah
  challenge apa pun) dan vonisnya diturunkan jadi
  "jalur auth tool sendiri, belum terpetakan" — capture
  tetap bernilai sebagai bukti jalur itu.
- Cek bentuk yang bisa diputus offline:
  (a) length field = jumlah byte payload tereassembly,
  ≤2 MB; (b) panjang kelipatan 256 (diharapkan tepat
  256); (c) challenge pendahulu berbentuk struct `0x44`
  versi `0x00010005`, HRID di `+0x14` sama dengan duplikat
  `+0x24`, ekor `+0x34..0x43` nol; (d) random16 konsisten
  dengan HRID challenge itu menurut rumus §2.3 (selisih
  hanya boleh di 4 byte pertama, pola XOR 1 byte) —
  ketidakkonsistenan berarti challenge bukan dari DA2
  acuan atau rekaman tercampur sesi; (e) hanya satu
  percobaan `0x2000B` sebelum status akhir/latch, sesuai
  S3 — percobaan kedua sesudah gagal yang tetap dilayani
  berarti DA/jalur bukan DA2 acuan.
- HRID dari challenge hanya dibandingkan sebagai hash
  lokal terhadap HRID unit target bila nilai acuan itu
  sudah ada dari sesi read-only sebelumnya; jangan
  mempublikasikan nilai mentahnya di laporan.

### 5.3 Batas validasi offline (yang tidak bisa diputus)

- **Plaintext/OAEP tidak bisa diverifikasi offline.**
  Tanpa kunci privat, tidak ada cara membedakan blob sah
  B1+B2 dari 256 byte acak hanya dari isinya. Satu-satunya
  bukti keabsahan adalah perilaku DA di sesi capture itu
  sendiri: SLA PASS sesudah blob itu (§4 butir 4) =
  B1–B3 terbukti untuk HRID challenge pendahulunya.
- Blob + status error dekripsi (`0xC002004A`) tidak
  membedakan "blob korup/terpotong" vs "blob bukan untuk
  modulus ini" vs "rekaman lubang" — ketiganya tetap
  terbuka; jangan divonis salah satu.
- Blob tanpa status sesudahnya (rekaman/log berhenti)
  = bahan belum terbukti; nilainya hanya sebesar
  peluang ia utuh dan seunit, dan satu-satunya penentu
  berikutnya adalah uji sesi read-only di unit — yang
  berada di luar rancangan offline ini dan butuh
  keputusan pemilik unit (satu percobaan per sesi, S3;
  jangan membakar sesi uji dengan blob tebakan/unit lain
  lebih dulu).
- Identitas DA yang tidak terkonfirmasi membatasi semua
  vonis: `0x7024` tanpa identitas tidak memvonis pasangan
  DA acuan, dan SLA PASS dari DA tak dikenal tidak
  membuktikan modulus B5 sama dengan DA2 acuan — hanya
  membuktikan blob sah untuk DA itu.

## 6. Matriks keputusan dari hasil analisis

| Temuan capture | Vonis R | Vonis g/DA |
|---|---|---|
| Tidak ada `0x40013`/`0x2000B` sama sekali; gagal sebelum DA2 | R mati untuk sesi ini (tidak ada bahan); mekanisme tidak berubah | Ikuti tahap gagal §2.4/brutal11 §7 (`0x7024`+DA teridentifikasi ⇒ g=0 untuk DA itu) |
| Challenge ada, tidak ada blob sesudahnya | R mati untuk sesi ini; server/tool tidak menerbitkan EMSG di sesi itu | g=1 untuk DA sesi itu (DA2 tercapai) |
| Blob utuh + SLA PASS, challenge seunit, DA teridentifikasi bermodulus sama | **R hidup seunit**: syarat §2 terpenuhi menurut kode; sisa gerbang hanya uji perangkat replay + permukaan pasca-SLA | g=1 terbukti |
| Blob utuh + SLA PASS, tapi DA tak teridentifikasi / jalur tool sendiri | R hidup bersyarat identitas DA (B5 belum terputus) | g=1 untuk DA itu saja |
| Blob + `0xC0020004` Mismatch | Blob bukan untuk HRID unit ini (atau plaintext bukan B2); R mati untuk blob ini | g=1; SLA tercapai dan menolak |
| Blob + `0xC002004A` / rekaman berlubang / blob terpotong | R tidak terputus untuk blob ini; jangan vonis korup vs salah modulus | g=1 bila DA2 tercapai |
| Blob tanpa status sesudahnya | R belum terputus; bahan tersimpan, penentu berikutnya di luar offline | Sesuai tahap terjauh terbukti |
| Tidak ada capture/log sama sekali | R tetap seperti panel: kecil, bersyarat bahan yang belum diketahui ada | g tetap tak terputus dari sesi itu |

## 7. Pengecualian eksplisit (99%)

- Semua syarat §2 adalah vonis **kode DA2 acuan**
  (`484627c1…fbb0`, pasangan 2023 modulus sama), belum
  uji perangkat replay. DA masa depan bisa membandingkan
  random sungguhan/menambah expiry; laporan ini tidak
  menjamin DA lain.
- Format sesi Phoenix persis belum teramati; Phoenix bisa
  memakai DA/jalur auth sendiri di luar DA2 stok
  (brutal11-gerbang-da1 §8). Rancangan §5 sengaja tidak
  mengasumsikan framing Phoenix = framing DA2 stok.
- HRID unik per SoC: keyakinan tinggi (semantik efuse +
  desain SLA + bukti publik lead-hrid-emsg §1), belum
  diukur dua unit P661N. Uji penutupnya murah (banding
  HRID[0:8] dua unit via `0x40013` read-only, sebagai
  hash lokal) tapi menyentuh unit, di luar laporan ini.
- Isi SHA-256 `0x48E44` dan bignum RSA `0x434D8` di luar
  cek outputnya tidak diaudit baris-per-baris
  (audit-oaep); keduanya menerima panjang konstan dari
  jalur ini, jadi tidak mengubah syarat §2.
- Angka R tidak dihitung ulang: brutal11 R ±0–0,15%
  (titik 0,03%), brutal22 ΔR=0. Laporan ini hanya
  menetapkan bukti apa yang menghidupkan/mematikan R
  secara biner (§6), sesuai urutan penentu termurah
  brutal11/22: bukti sesi berbayar yang sudah terjadi
  (tahap + identitas DA + capture ada/tidak) sebelum
  boot/uji apa pun yang menyentuh unit.
