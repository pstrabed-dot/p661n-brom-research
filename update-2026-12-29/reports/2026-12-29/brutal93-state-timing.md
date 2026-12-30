# Brutal93 sudut B — State persisten + timing + fisik-logis: nol primitif baru, sembilan diskriminator/risiko bertahan, ΔU 0,00pp — 31 Des 2026

Offline/dokumen publik saja, tanpa PoC, tanpa langkah
eksekusi perangkat, tanpa sentuh HP. Bahan dibaca asli
run ini: `brutal89-sintesis-mentok.md`,
`brutal90-platform.md`, `brutal90-panel.md`,
`brutal91-gabungan-txwin-ep0.md`,
`brutal91-dma-timing-ep.md`, `brutal91-storage-boot.md`,
`brutal92-gabungan.md`, `brutal92-lateral.md`,
`brutal92-emulasi-fuzz.md`, `brutal92-formal.md`
(ringkasan per sudut), plus cek silang ledger lama untuk
klaim "belum tercakup" (brutal7/13/16/18/19/21/26/37/42/43
seperlunya) dan tiga dokumen publik (timing enumerasi
USB 2.0, register FIFO MUSB, health descriptor UFS;
URL di §5). Angka model dihitung run ini (Python,
aritmetika tertutup, bukan simulasi perangkat).

Definisi vonis run ini, supaya tidak oversell:
**BERTAHAN** = layak sebagai model/audit/diskriminator/
risiko yang belum ada di 89–92; **bukan** primitif,
bukan massa. **GUGUR** = gugur sebagai primitif dan/atau
sebagai kebaruan. Kriteria primitif = brutal92-lateral §1
(terjangkau pra-auth, kontrol host, efek berguna, tidak
dobel-hitung). Tidak satu pun ide di bawah memenuhi
keempatnya; yang bertahan bertahan di kelas informasi.

## Vonis

**Nol primitif baru. ΔU eksak 0,00pp.** U kontinuitas
tetap 0,6176377227799%, plafon S_b=1 5,2048781706700%,
jarak ke 60% 59,382pp/54,795pp — persis brutal92.
Yang baru run ini tiga hal, semuanya kelas
penyempitan/risiko: (1) komposisi **biaya sesi
non-idempoten antar-sesi** — automaton brutal92 hanya
memodelkan state volatil {phase,ep0,flag,latch},
counter persisten storage/server di luarnya, jadi
"sesi percobaan gratis/diulang identik" tidak pernah
terbukti dan sebagian terbukti salah; (2) **allocator
FIFO monoton** per SET_CONFIGURATION terkuantifikasi
(maju 2.176 B/konfigurasi HS) dengan pertanyaan audit
tunggal yang belum terjawab di 89–92: ada bound/reset
atau tidak; (3) anggaran timing/fisik yang memisahkan
gagal-enumerasi/gagal-daya dari gagal-auth (enumerasi
minimum ±122 ms ≪ jendela 8.000 ms, drift kristal
≤4 ms, wrap timer gugur aritmetika). Sisanya gugur
kuantitatif atau sudah ledger lama.

Penjaga anti-daur-ulang: misc/seccfg/RPMB-WP/UFS-configure/
retry-slot sebagai primitif (brutal91 §2.4–2.7, brutal92-6),
reset menciptakan otorisasi (brutal92-3), cert/RTC expiry
(brutal16 §4.8, brutal19 §4), PMIC latch/power-cycle
(brutal3/5/19), bBootLunEn vs misc (brutal7/18),
glitch/cold-boot/side-channel/USB-PD (brutal89 §1.8, luar
cakupan) **tidak dibuka ulang** di bawah; disebut hanya
sebagai baris matriks bila perlu.

## A. State persisten antar sesi

### S1. Matriks biaya sesi: sesi tidak idempoten — BERTAHAN (risiko/model), GUGUR primitif

- **Mekanisme**: tiap entri sesi menulis state persisten
  otonom argumen-tetap yang sudah terbukti per item di
  ledger: clear-WP membakar counter RPMB per partisi
  sukses tiap init DA1/DA2 (brutal92-6 §2.4), UFS
  configure menulis+mengunci layout maks 4×/sesi
  (brutal92-6 §2.5), retry misc decrement antar
  power-cycle bila successful=0 (brutal91 §2.7), cmd
  `0x95` proinfo isi tetap (brutal91 §1), seccfg
  self-heal LK + kelas unknown menyerap (brutal92-3 §3),
  kredit server terpakai pada sesi berbayar yang gagal
  (fakta lapangan ledger). Komposisinya: urutan sesi
  yang sama tidak mengembalikan unit ke keadaan awal;
  sebagian transisi monoton (counter naik, retry turun,
  WP terbuka menetap, lock configure menutup undo).
- **Kenapa belum tercakup**: brutal92-3 product automaton
  (1.264 keadaan, 16 semantik reset) hanya memuat state
  volatil; tidak ada dimensi counter persisten, jadi
  invarian "reset tidak menciptakan otorisasi" benar
  tapi diam soal "reset/sesi-baru tidak mengembalikan
  biaya". brutal91/92-6 menilai tiap tulis sendiri-sendiri
  sebagai severity H; matriks biaya per jenis sesi
  (preloader-saja / DA1 / DA2-pra / LK-bila-tercapai ×
  counter yang bergerak) belum pernah disusun.
- **Bukti full software**: perluas automaton brutal92
  dengan dimensi monoton abstrak {retry∈0..7,
  rpmb_counter∈{naik,tetap}, wp∈{tertutup,terbuka},
  configure_lock, kredit_server} dari transisi ledger,
  BFS cek dua sifat: (a) tidak ada urutan sesi yang
  menurunkan counter/menaikkan retry (monotonisitas),
  (b) kelas keadaan menyerap (retry=0, counter habis,
  lock tertutup) terjangkau dalam berapa sesi minimum.
  Murni model dari tabel lama, tanpa binary baru.
- **Risiko**: ini risiko arah sebaliknya — sesi
  percobaan berulang bisa menghabiskan retry/counter/
  kredit sebelum sesi yang menentukan. Menghargainya
  sebagai massa = dobel-hitung H/R; nilai sahnya hanya
  urutan keputusan (diskriminator murah dulu, brutal89 §3).

### S2. Allocator FIFO monoton per SET_CONFIGURATION — BERTAHAN (pertanyaan audit), GUGUR primitif

- **Mekanisme**: FIFO ep1+ baru diprogram di
  SET_CONFIGURATION `0x244C48`; allocator `0x268F64`
  maju maxpacket×2 per entry **tanpa reset** yang
  tercatat, nilai konfigurasi host diabaikan termasuk 0,
  tidak ada deconfigure (brutal91 §3–4). Register alamat
  FIFO MUSB generik 16-bit offset>>3 (TXFIFOADD 0x64 /
  RXFIFOADD 0x66, musb_regs.h publik) — ruang alamat
  FIFO teralamatkan maks 512 KiB, RAM FIFO fisik jauh
  lebih kecil dan ukurannya di MT6833 tidak ada di bahan.
- **Kuantifikasi run ini**: maju per konfigurasi HS
  3 entry (512,512,64) = **2.176 B**; 4 entry (+EP0 64)
  = 2.304 B; FS 3 entry = 384 B. Terhadap RAM FIFO
  hipotetis 4/8/16/64 KiB, konfigurasi HS ke-2/4/8/31
  mulai di luar RAM; wrap register 16-bit (>>3) baru di
  konfigurasi HS ke-241. Jadi bila tidak ada bound,
  efek pertama yang terjangkau adalah alamat FIFO di
  luar RAM fisik (alias/NAK/korupsi paket), bukan wrap.
- **Kenapa belum tercakup**: brutal91 mencatatnya satu
  kalimat "wilayah FIFO hardware, bukan tulis RAM";
  brutal21 sudah menandai "menggerus ruang FIFO HW;
  batas/efek persisnya belum" — sejak itu tidak ada
  kuantifikasi dan tidak ada audit bound/reset.
  Matriks 10 asumsi brutal92-3 tidak memuat dimensi ini.
- **Bukti full software**: audit statis binary acuan
  saja — (a) caller yang menulis allocator (init,
  disconnect `0x244DB8`, reset handler) ada/tidak,
  (b) cek bound sebelum tulis RXFIFOADD/TXFIFOADD
  ada/tidak, (c) RAMINFO/CONFIGDATA terbaca dari
  konstanta binary atau tidak. Tiga jawaban biner
  menutupnya: ada reset/bound ⇒ gugur total; tidak ada
  ⇒ kelasnya tetap DoS/korupsi FIFO dalam sesi, karena
  FIFO bukan RAM dan tidak ada konsumen auth/storage
  dari isi FIFO yang alias (syarat 3 brutal92-6 tetap
  gagal tanpa bukti konsumen baru).
- **Risiko**: mengklaimnya primitif = mengulang
  kesalahan kelas TXWIN tanpa akumulasi; efek realistis
  sesi rusak, bukan otorisasi. Nilai sah: satu audit
  murah menutup sisa tidak-tahu tertua di permukaan USB.

### S3. State server SLA/kredit antar sesi — BERTAHAN (risiko tak diketahui), GUGUR primitif

- **Mekanisme**: otorisasi DA2 bergantung server;
  token EMSG sendiri tanpa timestamp/expiry/nonce/
  counter/lockout di sisi device (brutal26). Yang tidak
  ada di bahan sama sekali: state sisi server antar
  sesi — kredit per akun/perangkat, lockout/rate-limit
  sesudah gagal berulang, ikatan sesi ke identitas unit.
  Fakta lapangan satu-satunya: kredit sesi berbayar
  terpakai walau gagal (ledger brutal89/92).
- **Kenapa belum tercakup**: 89–92 memperlakukan SLA
  sebagai gerbang biner per sesi; dimensi antar-sesi
  server tidak pernah dinyatakan sebagai tidak-tahu
  eksplisit, padahal ia masuk matriks biaya S1.
- **Bukti full software**: dokumen/log yang sudah ada
  saja (tiga fakta sesi brutal89 §3: capture, error
  persis, keadaan unit) + dokumen publik vendor soal
  kredit; tidak ada cara offline membuktikan lockout
  ada/tidak. Diskriminatornya tetap fakta lapangan,
  bukan bedah.
- **Risiko**: mengandaikan "coba lagi gratis" bisa salah
  dua arah (kredit/lockout); mengandaikan lockout ada
  juga tidak terbukti. Label jujur: tidak diketahui,
  massa nol, jangan dihargai.

### S4. Health/link state UFS sebagai penjelas gagal pasca-auth — BERTAHAN (diskriminator info), GUGUR primitif

- **Mekanisme**: UFS mengekspos health descriptor
  (bPreEOLInfo 0x01 normal/0x02 ≥80% blok cadangan/
  0x03 ≥90%, life-time-est A/B per 10%; JEDEC JESD220,
  dokumen publik §5) dan DA init memang membaca
  device/vendor/HPB/health descriptor (brutal42/43).
  Unit aus/urgent bisa gagal tulis/readback sesudah
  semua gerbang auth lolos — itu faktor hasil Q,
  bukan gerbang S. Link state (hibernation/power-mode,
  brutal45) serupa: gagal bangun link meniru brick
  di level sesi.
- **Kenapa belum tercakup**: 89–92 memuat UFS hanya
  sebagai configure/WP severity; health descriptor
  sebagai diskriminator "auth lolos tapi storage
  menolak" tidak pernah dipisah dari WP/counter
  (brutal69 gerbang 6). brutal66 D10 menyebut UFS aus
  ≈0 tanpa denominator — tetap ≈0, tapi kelas
  penjelasnya belum dipetakan ke tahap log.
- **Bukti full software**: diff/audit jalur error init
  UFS DA (descriptor mana dibaca, nilai health
  diperiksa/ditelan, error mana jadi assert-hang
  `0x209FA4` brutal40/45) + peta tahap-log: kegagalan
  di tahap mana konsisten dengan health-urgent vs
  WP-aktif vs link-gagal. Tanpa unit, hasilnya tabel
  interpretasi capture, bukan vonis unit.
- **Risiko**: health descriptor tidak terjangkau host
  pra-auth (nol handler, brutal92-6) — oracle-nya
  hanya lewat log sesi yang sudah terjadi. Jangan
  jadikan alasan sesi baru.

### S5. State host USB persisten — BERTAHAN (diskriminator false-negative), GUGUR primitif

- **Mekanisme**: sisi host menyimpan state antar sesi:
  driver instance/binding untuk VID 0x0E8D PID 0x2000,
  selective suspend port, penomoran COM untuk CDC ACM,
  cache descriptor. State ini menentukan apakah
  enumerasi selesai jauh di dalam jendela 8.000 ms
  (brutal91) dan apakah sync 0xa0 2.500 ms berkonsumen
  tercapai — kegagalan di sini meniru "device menolak"
  padahal gerbang device belum pernah dinilai.
- **Kenapa belum tercakup**: 91 mengoreksi timing sisi
  device; sisi host hanya disebut sepintas di ledger
  lama (brutal11: host/driver/polling bukan vonis
  signer). Anggaran gabungan host+device belum disusun.
- **Bukti full software**: model anggaran T1 di bawah +
  daftar observable di capture/log yang sudah ada
  (kecepatan HS/FS dari maxpacket, tahap terakhir yang
  tercapai) sebagai pemisah kelas gagal. Dokumen spec
  publik, tanpa perangkat.
- **Risiko**: atribusi salah dua arah; state host tidak
  mengubah otorisasi device satu bit pun (syarat 3 gagal).

### S6. Taksonomi reset-survival — BERTAHAN sebagai peta, GUGUR kebaruan/primitif

- **Mekanisme**: jenis reset menentukan state yang
  selamat: WDT reset (SRAM/flag mungkin selamat,
  brutal92-3 faktorisasi), PMIC power-cycle (PONSTS/
  POFFSTS, boot-reason, brutal19/37), VBUS lepas
  (enumerasi ulang penuh). Misc/RPMB/seccfg selamat
  semua reset; flag/latch volatil hanya sebagian.
- **Kenapa dicatat**: 92 memodelkan subset yang
  dibersihkan reset secara abstrak; pemetaan subset ↔
  jenis reset fisik belum ditulis sebagai satu tabel.
  Itu pekerjaan dokumen, bukan permukaan baru.
- **Bukti full software**: tabel dari brutal5/19/37/92-3;
  sel yang tidak ada di bahan dilabeli tidak-tahu,
  bukan diisi tebakan.
- **Risiko**: cold-boot/remanence di luar cakupan
  brutal89 §1.8 — peta ini informasi interpretasi log,
  bukan jalur.

## B. Timing/race bukan TXWIN

### T1. Anggaran enumerasi host vs jendela 8.000/2.500 ms — BERTAHAN (model info)

- **Angka dokumen publik** (USB 2.0, §5): debounce
  attach ≥100 ms, reset ≥10 ms, reset recovery ≥10 ms,
  SET_ADDRESS recovery 2 ms ⇒ lantai spec ±**122 ms**
  sebelum descriptor/config; Windows menambah retry
  enumerasi maks 3× dengan jeda 500 ms dan timeout
  reset port 5 dtk (sumber sekunder §5, label bukan
  spec). Terhadap jendela enumerasi device 8.000 ms
  (brutal91): enumerasi normal selesai di ±2% jendela;
  yang bisa menghabiskan jendela adalah retry host +
  driver-load, bukan spec. Jendela sync 2.500 ms
  sesudah configured berkonsumen — bukan jendela
  akumulasi (brutal91, tidak dibuka ulang).
- **Nilai**: capture/log yang berhenti sebelum
  configured adalah bukti kelas host/enumerasi, bukan
  bukti signer/SLA; yang berhenti sesudah sync adalah
  kelas device. Pemisah ini belum ditulis eksplisit
  di 89–92.
- **Bukti full software**: model anggaran di atas +
  klasifikasi tahap capture yang sudah ada. Risiko:
  angka Windows sekunder, jangan jadikan denominator.

### T2. Wrap timer GPT pada deadline — GUGUR aritmetika

- Timer elapsed = selisih tick GPT (`0x23E1A8`,
  brutal91 §6), konversi 13 tick/µs diasumsikan 13 MHz.
  Counter 32-bit pada 13 MHz wrap tiap 330,4 dtk;
  selisih unsigned tetap benar untuk interval
  ≪330 dtk, deadline 8/2,5 dtk jauh di bawahnya.
  Wrap tidak bisa memperpanjang/memperpendek jendela
  kecuali lebar counter <±27 bit (8 dtk×13 MHz =
  1,04×10^8 tick) — tidak ada bahan yang menunjukkan
  itu, dan mengandaikannya = karangan. **Gugur**;
  falsifier tunggal: audit lebar counter di binary.

### T3. Drift kristal/suhu vs deadline — GUGUR kuantitatif

- Toleransi frekuensi USB HS ±500 ppm (spec §5);
  500 ppm × 8.000 ms = **4,0 ms**, 100 ppm = 0,8 ms.
  Orde 0,05% jendela — tidak mengubah kelas hasil
  enumerasi/sync. Suhu menggeser drift dalam pita yang
  sama. **Gugur** sebagai permukaan; fisika-logisnya
  tertutup angka, bukan opini.

### T4. Blocking log UART handler vs deadline/WDT — BERTAHAN (penyempitan DoS), GUGUR primitif

- **Mekanisme**: handler request tak dikenal mencetak
  log UART (`0x244926` dst, brutal91 §6); loop tanpa
  kick WDT selama handler jalan; deadline dicek hanya
  di kepala loop. Waktu blokir parametrik run ini:
  80 char @115200 8N1 = 6,94 ms, @921600 = 0,87 ms;
  200 char = 17,36/2,17 ms. Baud log preloader tidak
  ada di bahan (brutal13 hanya init baud/format).
- **Kenapa belum tercakup**: 91 mencatat "handler lama
  menggeser deadline efektif" tanpa kuantifikasi dan
  tanpa batas jumlah log per request.
- **Bukti full software**: audit statis — baud dari
  konstanta init UART, panjang string log per cabang
  dispatcher, ada/tidak rate-limit log. Hasil terbaik
  mempersempit kelas DoS sesi; tidak ada konsumen
  auth dari waktu blokir (syarat 3 gagal).
- **Risiko**: jangan dibaca sebagai race menuju
  otorisasi; ini murni batas hang/timeout sesi.

### T5. Race sampling VBUS/tombol boot-mode — GUGUR kebaruan

- Deteksi kabel/VBUS `0x2359A8` + urutan
  disconnect→timer→connect sudah di brutal91 §1;
  tombol/KPOC/charger/RTC-alarm mati sebagai tuas,
  hidup sebagai tanda (brutal12 #8, brutal19 §6).
  Instant sampling yang tidak stabil adalah informasi
  interpretasi (boot-mode bisa beda antar colokan),
  bukan permukaan baru. **Gugur** dibuka ulang.

## C. Fisik-logis (informasi, bukan exploit)

### F1. Droop VBUS/kabel → fallback FS / brownout sesi — BERTAHAN (diskriminator)

- **Mekanisme+angka**: droop = I×R; R kabel/kontak
  0,5 Ω pada 0,5 A = 0,25 V, 1 Ω = 0,50 V, 2 Ω = 1,0 V
  (aritmetika run ini). Akibat logis dua kelas:
  (a) chirp HS gagal ⇒ enumerasi FS, maxpacket bulk
  64 bukan 512 (tabel brutal91 §4) — observable di
  capture dan mengubah packetization/timing sesi
  tanpa mengubah otorisasi; (b) droop di bawah ambang
  PMIC ⇒ reset/brownout di tengah sesi meniru gagal
  auth (kelas brutal4 rail UFS, arah risiko).
- **Kenapa belum tercakup**: 91 memuat tabel HS/FS
  sebagai fakta kode; kecepatan ternegosiasi sebagai
  variabel keadaan sesi di ledger interpretasi belum
  dinyatakan. Ini bukan injeksi daya (luar cakupan
  brutal89 §1.8/19) — hanya pembacaan observable.
- **Bukti full software**: klasifikasi capture/log
  yang sudah ada menurut maxpacket/tahap putus;
  model droop parametrik di atas. Risiko: tanpa
  capture, kelasnya tidak bisa diputuskan — jangan
  jadikan vonis unit.

### F2. Baterai: SOC + resistansi internal, sag di tengah sesi — BERTAHAN (risiko)

- **Mekanisme**: sesi DA menulis UFS = beban arus;
  tegangan terminal = OCV(SOC) − I×R_int, R_int naik
  saat SOC rendah/dingin. Sag melewati ambang PMIC =
  sesi mati di tahap acak, termasuk di tengah tulis —
  hasil terburuknya bukan gagal bersih tapi tulis
  parsial (kelas severity, searah S1). Charger PL hanya
  deteksi+arus awal, KPOC butuh LK+kernel (brutal12 #8);
  ambang baterai persis belum terpetakan di ledger.
- **Kenapa belum tercakup**: 89–92 tidak memuat
  anggaran energi sesi sama sekali; "keadaan unit"
  brutal89 §2 tidak merinci SOC sebagai variabel
  penjelas tahap-gagal.
- **Bukti full software**: model parametrik OCV/R_int
  dari dokumen publik sel Li-ion generik (label
  generik, bukan data unit) + peta tahap-gagal;
  audit threshold charger/battery di binary acuan
  (string/threshold FDT LK brutal13, PL belum).
  Tanpa data unit hasilnya urutan risiko, bukan angka.
- **Risiko**: jangan karang SOC unit; jangan jadikan
  alasan sesi percobaan tambahan — arahnya justru
  meminimalkan sesi (konsisten H brutal92-6).

### F3. Thermal preloader/DA — GUGUR primitif, sisa info LK

- LK: tidak ada parser thermal, hanya bootreason
  `SPM_Thermal_reboot` + threshold FDT (brutal13 §7);
  PMIC THERMALSTATUS terbaca di jalur dump (brutal19).
  Tidak ada bahan bahwa preloader/DA membaca suhu
  untuk keputusan auth/storage. Sesi panjang memanaskan
  SoC adalah fisika umum tanpa konsumen kode yang
  terbukti. **Gugur**; falsifier: xref sensor suhu di
  closure preloader/DA (audit statis).

### F4. ESD/EMI/glitch/cold-boot — GUGUR, luar cakupan

- Persis brutal89 §1.8 + brutal19: fault injection,
  rowhammer/cold-boot, side-channel timing, USB-PD/
  charger-IC tertutup aturan tanpa-HP/hardware.
  Tidak dikerjakan, tidak dihargai, tidak disebut
  sebagai sisa offline.

## D. Dampak ledger

- A (TXWIN 0,0005), B garpu-b (0,14025), L (0,0013),
  R (0,0003), H (severity): **tidak disentuh satu pun**.
  S1/S3 memperkuat alasan H/R (sesi tidak gratis)
  tanpa mengubah angka; S2/T4 kelas DoS sesi; S4/F1/F2
  diskriminator interpretasi capture; T2/T3/F3/F4
  penutup kuantitatif/ruang lingkup.
- ΔU eksak **0,00pp**; U 0,6176377227799%, plafon
  S_b=1 5,2048781706700%, jarak 59,382pp/54,795pp.
- Diskriminator mengikat tetap brutal89/91/92: tiga
  fakta sesi berbayar, sampel preloader pasca-19-Feb-2025,
  boot LK read-only, donor QMU/S_b. Audit murah baru
  yang sah dari sudut ini, urut nilai: (1) bound/reset
  allocator FIFO S2, (2) baud+panjang log T4,
  (3) jalur error health-descriptor S4 — ketiganya
  audit statis binary acuan, hasil terbaik penyempitan.

## 5. Sumber publik run ini (dokumen, bukan bukti unit)

- Timing enumerasi USB 2.0 (debounce 100 ms §7.1.7.3,
  reset 10 ms §7.1.7.5, recovery 10 ms, SET_ADDRESS
  recovery 2 ms §9.2.6.3) via ringkasan Kconfig
  Espressif USB host:
  https://git.ktag.clubk.club/Software/2024A-SW/raw/tag/32ESPecial_v02.00/managed_components/espressif__usb/Kconfig
  Retry Windows 3×/jeda 500 ms/timeout reset 5 dtk:
  sumber sekunder, label bukan spec:
  https://www.cnblogs.com/shangdawei/p/3037258.html
- Register FIFO MUSB (TXFIFOADD 0x64/RXFIFOADD 0x66
  16-bit offset>>3, EP0 FIFO 64 B non-configurable):
  https://git.ti.com/cgit/ti-linux-kernel/ti-linux-kernel/tree/drivers/usb/musb/musb_regs.h?h=ti-android-linux-6.6.y&id=08fc45806103e59a37418e84719b878f9bb32540
  Label: MUSB generik, bukan dokumen MT6833; ukuran
  RAM FIFO MT6833 tidak diketahui dari bahan.
- Health descriptor UFS (bPreEOLInfo, life-time A/B,
  JEDEC JESD220): https://wiki.friendlyelec.com/wiki/index.php/UFS
  dan https://europe.kioxia.com/content/dam/kioxia/shared/business/memory/ufs/asset/productbrief/KIOXIA_Understanding_Bad_Block_Tech_Brief.pdf

**Vonis akhir brutal93 sudut B: state persisten +
timing + fisik-logis disisir di luar lead mati
89–92 — bertahan sembilan kelas informasi/risiko (matriks
biaya sesi non-idempoten S1, allocator FIFO monoton
terkuantifikasi 2.176 B/konfigurasi HS dengan audit
bound/reset terbuka S2, state server antar-sesi tak
diketahui S3, health/link UFS diskriminator pasca-auth
S4, state host USB false-negative S5, anggaran
enumerasi 122 ms ≪ 8.000 ms T1, blocking log UART
parametrik T4, plus droop VBUS/FS-
fallback F1 dan sag baterai F2 sebagai risiko sesi);
gugur wrap timer (selisih unsigned, wrap 330 dtk ≫
deadline), drift kristal (≤4 ms), thermal preloader
(nol konsumen kode), race VBUS/tombol dan taksonomi
reset sebagai kebaruan, ESD/glitch/cold-boot luar
cakupan. Nol primitif baru, nol lead mati dihidupkan,
ΔU eksak 0,00pp: U 0,6176377227799%, plafon S_b=1
5,2048781706700%, jarak 59,382pp/54,795pp. Keyakinan
tinggi pada aritmetika model run ini; keyakinan
mekanisme = keyakinan laporan asal + dokumen publik
berlabel; nol uji perangkat, tanpa PoC/langkah
eksekusi.**
