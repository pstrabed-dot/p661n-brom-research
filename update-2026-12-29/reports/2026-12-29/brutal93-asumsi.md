# Brutal93 sudut A — Audit asumsi: yang dipegang sebagai fakta vs placeholder, dan mana yang kalau salah mengubah keputusan — 31 Des 2026

Offline saja. Bahan dibaca asli run ini:
`brutal92-gabungan.md`, `brutal91-gabungan-txwin-ep0.md`,
`brutal89-sintesis-mentok.md`, `brutal71-ledger-jujur.md`
(rumus + status faktor), dan ringkasan kasus di
`~/memory/topics/aio-hardbrick.md` +
`aio-unit-case-history.md` (timeline unit/sesi).
Tidak ada lead mati dihidupkan (Kamakiri, BOOT_MISC0,
DA2-FIFO, HeapB8, crash preloader, auth-bypass tool
tetap mati; tidak dibahas ulang). Tidak ada
probabilitas baru dikarang: semua angka dampak di
bawah adalah aritmetika kondisional rumus buku
brutal71 dengan faktor lain ditahan, dihitung ulang
run ini (Decimal).

Rumus buku (brutal71):
`U = 1-(1-E)(1-L)(1-R)`,
`E = A·0,20·0,40 + B·S_DA·Q_DA`,
`A=0,0005, B=0,14025 (=g 0,561 × floor 0,25),
S_DA=0,09, Q_DA=0,36, L=0,0013, R=0,0003`
→ **U = 0,6176377227799%**, plafon garpu-b
`U(S_b)=0,16395460156% + 5,04092356911·S_b` pp,
plafon S_b=1 **5,2048781706700%**.

## Vonis ringkas

**Tidak ada asumsi yang, kalau dibalik sendirian
secara sah, mengangkat U ke dekat 60% — kecuali dua
tautologi definisi (R=1/L=1) dan redefinisi
"free/unbrick" itu sendiri.** Audit ini menemukan
tiga kelas:

1. **Bertahan sebagai fakta** (bukti langsung/kode):
   unit MT6833 dengan preloader hidup pada log
   14 Des, gerbang SLA DA2 pada binary acuan,
   urutan boot pada binary acuan, Phoenix tidak
   gratis.
2. **Gugur sebagai fakta, bertahan hanya sebagai
   placeholder/unknown yang sudah dilabeli ledger**:
   build unit = build acuan (0,90), era signer unit
   (g), keadaan slot, penyebab brick terbatas,
   ketiadaan capture, izin terkini. Ledger brutal71/
   89 sebenarnya sudah melabeli ini placeholder —
   cacatnya bukan ledger menyembunyikannya, tapi
   keputusan di luar ledger mudah membacanya sebagai
   fakta.
3. **Belum terkunci sebagai definisi** (bukan fakta,
   bukan placeholder): "free", "unbrick", dan
   populasi target 60%. Ini satu-satunya kelas yang
   bisa menggerakkan angka puluhan pp tanpa bukti
   baru — karena ia mengubah apa yang dihitung,
   bukan peluangnya. Menggerakkannya diam-diam =
   memindahkan tiang gawang.

ΔU audit ini **0,00pp**: tidak ada titik digeser.
Yang berubah adalah label kejujuran per asumsi dan
urutan keputusan yang bergantung padanya.

## Tabel sensitivitas (aritmetika buku, faktor lain ditahan)

| Pembalikan asumsi | U hasil | Δ vs 0,6176% | Catatan |
|---|---|---|---|
| B=0 (signer era salah total / tak ada DA1 lolos) | 0,1640% | −0,454pp | lantai garpu-b S_b=0 sama |
| g=1 (signer pasti lolos, B=0,25 floor) | 0,9727% | +0,355pp | signer sempurna pun <1% |
| R=0 (capture pasti tidak ada) | 0,5878% | −0,030pp | massa R kecil; nilai informasinya yang besar (korelasi g/B) |
| L=0 (LK pasti tak tercapai) | 0,4883% | −0,129pp | |
| A=0 (TXWIN/EP0 residual nol) | 0,6136% | −0,004pp | A hampir tak menentukan angka |
| A=1 (kontrol pra-DA pasti) | 8,6008% | +7,983pp | plafon satu faktor brutal71 |
| Q_DA=0 (hasil tulis tak pernah jadi boot) | 0,1640% | −0,454pp | penyebab brick lebih luas dari dugaan |
| Q_DA=1 | 1,4242% | +0,807pp | |
| S_DA=1 (= S_b=1 garpu-b) | 5,2049% | +4,587pp | plafon teridentifikasi |
| B=1 | 3,3988% | +2,781pp | |
| R=1 / L=1 | 100% | — | **tautologi**: R/L didefinisikan sebagai P(capture sah)/P(jalur LK unbrick) dengan kondisional sesudahnya terlipat ≈1 tanpa dekomposisi (brutal71). Mengutip 100% dari capture/LK yang terbukti = kesalahan kelas, bukan temuan |

Pelajaran tabel: asumsi unit/build/signer/slot/
penyebab semuanya hidup di dalam B, Q_DA, L, R yang
plafon satu-faktornya 1,4–5,2%. Tidak ada satu pun
yang salahnya menjelaskan jarak 59,382pp ke 60%.
Jarak itu struktural (brutal71 §5), bukan akibat
satu asumsi keliru.

## Audit per asumsi

Format: asumsi → bukti pendukung → falsifikasi
full software/offline (tanpa perangkat, tanpa sesi
baru) → dampak kalau salah.

### 1. Unit: ini P661N MT6833, preloader hidup, UBL off, storage terbaca

- **Bukti**: log PC 14 Des — PID 0x2000 preloader,
  handshake OK, HW 0x0989/MT6833, config 0x5
  (SBC+DAA aktif, SLA preloader nonaktif), Send DA
  klasik diterima (checksum 0xBD76), DA1 sync,
  UFS 128 GB terbaca, Stage 3a PASSED. Ini bukti
  langsung terkuat di seluruh kasus.
- **Batas bukti**: itu keadaan 14 Des, sebelum sesi
  Phoenix 29 Des. "Preloader hidup sekarang" adalah
  ekstrapolasi, bukan fakta. UBL off adalah laporan,
  bukan bacaan seccfg unit.
- **Falsifikasi offline**: audit konsistensi artefak
  yang sudah ada (log, screenshot, checksum DA,
  HW code vs tabel MT6833) — bisa memalsukan
  *identitas model*, tidak bisa memalsukan
  *keadaan hari ini*. Keadaan hari ini tidak
  terfalsifikasi offline secara definisi.
- **Dampak kalau salah**: identitas salah → seluruh
  bedah binary acuan tak relevan, U tak terdefinisi
  (bukan nol — kelasnya gugur). Keadaan berubah
  sejak 14 Des (mis. sesi 29 Des menulis sesuatu) →
  Q_DA/L/R bergerak bersama, arah tak diketahui.
- **Status: BERTAHAN** untuk identitas + keadaan
  14 Des; **UNKNOWN** untuk keadaan kini.

### 2. Build: build unit ≈ build acuan yang dibedah (faktor 0,90)

- **Bukti**: tidak ada bukti langsung. 0,90 adalah
  placeholder beku panel24 (brutal71): "peta build
  acuan berlaku untuk unit/sesi". Korpus brutal84:
  25 build bertanggal/5 model, tapi tanggal build
  sistem tidak menentukan preloader (OTA tanpa
  preloader), dan nol sampel isi pasca-19-Feb-2025.
  Build HP sehat user (preloader 20250106) bukan
  build unit brick — meminjamnya adalah asumsi,
  bukan data.
- **Falsifikasi offline**: cocokkan string build/
  identitas DA dari artefak sesi yang sudah ada
  terhadap acuan; inventaris DA offline menutup
  cabang taksonomi (brutal92-2) tapi tidak memberi
  massa. Tanpa artefak sesi, tidak terfalsifikasi
  offline.
- **Dampak kalau salah**: layout offset, perilaku
  handler, kecocokan image (Q_DA), dan era signer
  (g) bergerak bersama — korelasi laten era-build
  brutal71 §2. Di rumus buku ia tersembunyi di
  dalam floor B, jadi dampak numeriknya tak
  terlihat sampai produk menyeberang persen bulat:
  Δ0 beruntun sebagian artefak floor, bukan bukti
  asumsi ini aman.
- **Status: GUGUR sebagai fakta**; placeholder
  berlabel, jangan dikutip sebagai kemiripan
  terukur.

### 3. Signer: kandidat DA1 lolos signer unit (g=0,561), DA2 di belakang SLA

- **Bukti**: dua lapis beda kelas. (a) Gerbang SLA
  DA2 pada binary acuan: terbukti kode (registry
  DA2 hanya lewat SLA, brutal87/91/92) — fakta
  acuan. (b) Era signer unit: signer K2 stabil
  3/3 preloader terverifikasi Okt-2024–Feb-2025 +
  2/2 generasi DA, rotasi teramati 0, nol sampel
  pasca-19-Feb-2025 (brutal84/89). g=0,561 adalah
  campuran skenario berbobot judgment, bukan
  frekuensi.
- **Falsifikasi offline**: verifikasi rantai cert +
  hash-pin DA1↔DA2 pada binary yang dipegang
  (sudah: brutal92-2, kelas B tak terjangkau karena
  signer K2 + hash terpaku); cari sampel isi
  pasca-era di korpus yang dipegang — hasil nol
  saat ini adalah celah akses, bukan bukti tak ada
  rotasi. Era unit sendiri tidak terfalsifikasi
  offline.
- **Dampak kalau salah**: rotasi signer → B=0 →
  U=0,1640% (−0,454pp) dan seluruh garpu-b runtuh
  ke lantainya; keputusan donor/DA berubah total
  meski angkanya kecil. Sebaliknya g=1 hanya
  U=0,9727%. Asimetri ini penting: signer adalah
  gerbang biner keputusan, bukan pengungkit angka.
- **Status: BERTAHAN** gerbang SLA acuan;
  **GUGUR sebagai fakta** era signer unit.

### 4. Slot: slot lain mungkin sehat, set_active bisa menyelamatkan (L_slot=0,10%)

- **Bukti**: mekanisme kondisional LK terbukti kode
  (fastboot/set_active hidup locked, brutal70);
  keadaan slot unit nol data. L_slot =
  0,02×0,10×0,50 seluruhnya prior keadaan
  (P(LK tercapai)×P(slot lain sehat|LK)×
  P(boot|sehat)); "slot sehat" sendiri tak pernah
  didefinisikan (successful=1? retry utuh? log
  bersih? — brutal70 gerbang 4b). GPT/misc HP sehat
  user (58 entri, slot B aktif, successful=1)
  membuktikan model, bukan unit brick.
- **Falsifikasi offline**: kunci definisi "sehat"
  dan partisi L sebagai union bersyarat LK (kerja
  definisi, Δ0); parser misc/bootctrl pada binary
  acuan sudah terpetakan. Keadaan slot unit tidak
  terfalsifikasi offline.
- **Dampak kalau salah**: L=0 → U=0,4883%
  (−0,129pp). Sebaliknya LK terbukti hidup bukan
  L=1 (tautologi tabel di atas): ia menggerakkan
  L, g, Q_DA bersama sebagai bukti keadaan
  (brutal71 §2 butir 4), dan nilai kondisionalnya
  P(unbrick|LK)=6,5% tersirat tak pernah
  dipertahankan panel mana pun.
- **Status: GUGUR sebagai fakta**; prior keadaan
  berlabel, definisi "sehat" belum terkunci.

### 5. Penyebab brick: scatter kepleset ke mcupm, kerusakan terbatas partisi software

- **Bukti**: laporan timeline — matot sejak scatter
  kepleset ke mcupm (1 Des); sesudahnya AUP crash-
  preloader + full flash menulis tapi tetap hitam,
  Penumbra connect tapi tak bisa pasang image, TFM
  crash gagal. Ini laporan tangan kedua, bukan
  write-set terbaca. Asumsi tersembunyi: full flash
  AUP tidak menulis GPT/seccfg/RPMB/preloader yang
  salah, efuse/ARB/WP utuh, storage sehat — padahal
  "full flash menulis" justru membuka kemungkinan
  kerusakan lebih luas dari mcupm saja.
- **Falsifikasi offline**: rekonstruksi write-set
  dari scatter/konfigurasi tool yang sudah dipegang
  (partisi apa saja yang akan disentuh full flash
  kelas itu) dan cocokkan dengan timeline laporan;
  ini memalsukan *klaim kerusakan terbatas* bila
  write-set mencakup partisi gerbang. Isi partisi
  unit tetap tidak terfalsifikasi offline.
- **Dampak kalau salah**: kerusakan bersama
  (vbmeta/super/userdata/seccfg/RPMB WP) → Q_DA→0
  kelasnya, U→0,1640%; dan set_active slot tidak
  menyembuhkan kerusakan bersama (brutal70).
  Penyebab adalah asumsi yang paling diam-diam
  menopang Q_DA=0,36 — w_i distribusi penyebab
  nol informasi offline (brutal71).
- **Status: GUGUR sebagai fakta**; timeline laporan
  bertahan sebagai laporan, batas kerusakan unknown.

### 6. Urutan boot: BootROM→preloader→(MCUPM)→LK→AVB/slot, preloader hidup = rantai awal utuh

- **Bukti**: pada binary acuan urutan dan gerbangnya
  terpetakan (img_auth preloader, MCUPM dijaga cert
  dan dimuat sebelum LK, AVB LK, ARB OTP, RPMB WP,
  slot misc — brutal91 storage/boot; sertifikat
  dispatcher brutal87 bersyarat premis transkripsi
  P1–P6, tiga premis TXWIN P8/P9/P10 terputuskan
  brutal92-4). Enumerasi preloader + DA1 sync +
  UFS terbaca 14 Des konsisten dengan rantai awal
  yang jalan sejauh itu pada tanggal itu.
- **Asumsi tersembunyi**: (a) urutan acuan = urutan
  unit (bergantung asumsi 2, faktor 0,90);
  (b) enumerasi USB = init DRAM/storage utuh —
  padahal kelas kegagalan parsial yang tetap
  enumerasi tidak terpetakan tuntas; p(sesi)=0,94
  menghargai ini tanpa denominator.
- **Falsifikasi offline**: lacak jalur init acuan —
  kegagalan mana yang masih enumerasi/handshake
  (emulasi inert + baca kode, kelas brutal91/92);
  scan ulang premis P1–P6 ke binary DA (sisa
  brutal92). Ini memalsukan (b) sebagai klaim
  umum; keadaan unit tetap lapangan.
- **Dampak kalau salah**: p(sesi)/0,85/0,90 bergerak
  bersama di dalam floor B — tak terlihat di U
  sampai ambang persen bulat; keputusan yang
  berubah adalah interpretasi log sesi berikutnya,
  bukan angka hari ini.
- **Status: BERTAHAN** untuk acuan; **UNKNOWN**
  pemetaannya ke unit (warisan asumsi 2).

### 7. Definisi "free" dan "unbrick" dan target 60% — belum terkunci

Ini bukan asumsi fakta; ini pilihan definisi yang
selama ini dipakai tanpa dikunci eksplisit, dan
satu-satunya tuas puluhan pp yang tersedia offline.

Varian "free" yang tercampur dalam ledger/misi:

| Varian | Akibat ke pembukuan |
|---|---|
| (a) Total Rp0 termasuk biaya yang sudah keluar | Sesi Phoenix berbayar yang sudah terjadi tidak boleh jadi fondasi jalur; R hanya sah bila capture ada tanpa biaya baru yang disyaratkan |
| (b) Marginal Rp0 mulai sekarang (biaya Phoenix sunk) | Replay capture hasil sesi berbayar lalu = "free" ke depan; R naik kelas keputusan, bukan massa |
| (c) Software free & open source (misi AIO 5 Des) tapi auth server sekali bayar | Gagal definisi misi; jalur Phoenix/AMT di luar U secara definisi, bukan karena peluangnya kecil |
| (d) Gratis lewat garansi/promo servis | L memasukkan servis = redefinisi panel (brutal86/89); kelayakan garansi unit nol data; promo Carlcare berakhir 31 Des 2026 belum terbukti berlaku salah-flash |
| (e) Free tapi hardware/donor sacrificial diizinkan | Ditolak user untuk kasus pemilik unit; memasukkannya mengubah ruang keputusan, bukan U software ini |

Varian "unbrick" yang tercampur:

| Varian | Akibat |
|---|---|
| Boot Android stok persisten | Definisi kerja Q_DA sekarang (write-set W* + AVB/ARB/RPMB utuh) |
| Boot sekali / boot ROM apa pun | Q_DA lebih longgar kelasnya; angka baru tak teridentifikasi tanpa daftar event |
| Data userdata utuh | Lebih ketat; full-flash penyebab (asumsi 5) bisa menggugurkannya sebelum mulai |
| Fastboot/LK tercapai saja | Bukan unbrick; menghargainya di L = dobel nilai informasi (brutal70) |
| Partisi berhasil ditulis | Bukan unbrick; S_b tanpa Q |

Target 60%: ledger menghargai **prior epistemik
satu unit anonim** (brutal71), bukan frekuensi
populasi dan bukan peluang per percobaan. Kalau
60% dimaksudkan "metode bekerja pada populasi
P661N brick" atau "pada unit ini", denominatornya
beda kelas dan angka buku tidak menjawab yang
satu maupun yang lain sebagai posterior.

- **Falsifikasi offline**: tidak ada — definisi
  tidak difalsifikasi, dikunci. Kerja offline yang
  sah: tulis definisi terpilih + turunkan ulang
  faktor yang terkait bersama (garpu B brutal71
  §4), Δ diumumkan sebagai redefinisi, bukan
  temuan.
- **Dampak kalau "salah"**: terbesar dari semua
  asumsi, dan satu-satunya yang bisa mendekati
  60% tanpa fakta baru — persis karena itu ia
  tidak boleh digeser diam-diam.
- **Status: BELUM TERKUNCI** — keputusan panel/
  user, bukan audit ini.

### 8. Pemilik/izin: unit milik pemilik unit, izin riset software, tanpa hardware, HP sehat user bukan subjek uji

- **Bukti**: misi + penolakan jalur hardware untuk
  pemilik unit tercatat; izin riset BROM/free-unbrick
  100% dari user (28 Des) untuk kerja Muse;
  batas HP user tidak disentuh sampai 100%.
  Izin *terkini dari pemilik unit* untuk langkah
  lapangan apa pun tidak ada di ledger — yang ada
  izin riset dari user, bukan persetujuan pemilik
  atas tindakan pada unitnya.
- **Falsifikasi offline**: audit dokumen saja
  (catatan izin yang sudah ada); persetujuan
  terkini tidak terfalsifikasi offline.
- **Dampak kalau salah**: U tidak bergerak satu
  digit — dan itu pelajarannya: **U adalah angka
  kemungkinan teknis, bukan angka keputusan.**
  Izin gugur = gerbang aksi 0/1 di luar rumus;
  mengutip U tanpa gerbang ini melebih-lebihkan
  kesiapan bertindak.
- **Status: BERTAHAN** batas riset; **UNKNOWN**
  izin lapangan terkini pemilik.

### 9. Data Phoenix: sesi 29 Des gagal, kredit terpakai, capture/error/keadaan unknown

- **Bukti**: laporan user 29 Des ±09.53 WIB —
  Phoenix sudah dijalankan, gagal (diduga salah
  step), kredit terpakai. Capture aktif atau
  tidak, error persis, keadaan unit sesudahnya:
  nol data di ledger (brutal89/91/92 konsisten).
  Phoenix tidak gratis (auth minimal 5 kredit)
  adalah fakta terpisah yang bertahan.
- **Asumsi tersembunyi yang mudah menyusup**:
  (a) "gagal" = tidak menulis apa-apa — padahal
  gagal sesudah tulis parsial mengubah asumsi
  1/4/5 sekaligus; (b) "kredit terpakai" = SLA
  lolos — padahal kredit bisa terpakai pada tahap
  sebelum/penolakan SLA; (c) capture tidak ada —
  padahal unknown ≠ tidak ada, dan R=0,0003
  menghargai ketidaktahuan itu sebagai angka.
- **Falsifikasi offline**: audit artefak yang sudah
  ada saja (screenshot, bukti kredit, timestamp)
  untuk konsistensi tahap; tanpa artefak, tiga
  fakta ini tidak terfalsifikasi offline dan tetap
  diskriminator termurah (brutal89 §3) — menyebutnya
  bukan izin sesi baru.
- **Dampak kalau salah**: massa langsung kecil
  (R=0 → −0,030pp), nilai informasinya terbesar di
  ledger: capture terbukti menggerakkan R+g+B+0,90
  bersama (korelasi terkuat tersembunyi, brutal71),
  error persis memisahkan tahap signer/SLA/tulis,
  keadaan sesudahnya menentukan apakah asumsi
  1/4/5 masih berlaku. Tapi capture terbukti ≠
  U=100% (tautologi R, tabel sensitivitas):
  kondisional replay→boot wajib didekomposisi
  sebelum angka dikutip.
- **Status: BERTAHAN** sesi terjadi + kredit
  terpakai sebagai laporan; **GUGUR** tiga
  penyusup (a)(b)(c) sebagai fakta.

### 10. Meta-asumsi rumus: independensi, floor, garpu B

- Union `1-(1-E)(1-L)(1-R)` mengandaikan
  independensi yang dibantah korelasi laten
  brutal71 §2 (era-build, keadaan unit yang sama);
  floor 0,25 menyembunyikan gerak faktor B;
  definisi B bergeser wrap-DA1 vs boot_to/DA2
  tanpa keputusan panel sehingga B·S_DA dobel-
  penalti di satu garpu dan salah-harga di garpu
  lain.
- **Falsifikasi offline**: sudah dilakukan
  (brutal68/69/71) — hasilnya bukan angka baru
  tapi kewajiban memilih garpu + daftar event 0,85
  sebelum titik mana pun dikutip sebagai posterior.
- **Dampak**: U=0,6176% sah hanya sebagai buku
  kontinuitas berlabel placeholder; plafon
  5,2049% sah hanya sebagai sensitivitas garpu-b
  kondisional. Keduanya bukan posterior empiris.
- **Status: GUGUR sebagai model probabilitas**;
  bertahan sebagai pembukuan kontinuitas berlabel.

## Ide bertahan vs gugur (ringkas untuk parent)

**Bertahan:**
- Identitas unit MT6833 + preloader hidup + UFS
  terbaca per log 14 Des; gerbang SLA DA2 dan
  urutan boot pada binary acuan; Phoenix berbayar.
- Vonis struktural: jarak ke 60% bukan akibat satu
  asumsi salah — plafon satu-faktor terbesar yang
  teridentifikasi 5,2049% (S_b=1), signer sempurna
  pun 0,9727%.
- Tiga fakta Phoenix tetap diskriminator termurah;
  audit ini menambah alasan: ia juga satu-satunya
  yang menguji asumsi 1/4/5/9 sekaligus.

**Gugur (sebagai fakta; hanya placeholder/unknown):**
- Build unit = acuan (0,90), era signer unit (g),
  slot lain sehat, kerusakan terbatas mcupm,
  capture tidak ada, "gagal = tak menulis",
  izin lapangan terkini, U sebagai probabilitas
  empiris/posterior.

**Belum terkunci (keputusan, bukan bukti):**
- Definisi free (a–e), unbrick (5 varian), target
  60% satu-unit vs populasi, garpu B + daftar
  event 0,85, definisi "slot sehat". Ini satu-
  satunya kelas yang bisa menggerakkan puluhan pp
  offline — dengan mengubah yang dihitung.

**ΔU audit ini: 0,00pp.** U tetap 0,6176377227799%,
plafon garpu-b 5,2048781706700%, target ≥60% belum
tercapai. Keyakinan tinggi pada aritmetika
sensitivitas + status label (dibaca/dihitung run
ini); keyakinan keadaan unit = keyakinan laporan
timeline, dinyatakan apa adanya.
