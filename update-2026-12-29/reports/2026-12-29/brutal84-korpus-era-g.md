# Brutal84 — Korpus publik bertanggal build×signer MT6833 Transsion untuk g — 30 Des 2026

Sudut 1 brutal83 (§1.1 denominator korpus g). Web publik
anonim saja, diakses 30 Des 2026: tanpa login/beli/kirim,
tanpa unduh paket besar (listing/metadata saja run ini;
range-extract yang dikutip adalah hasil brutal55/62/63),
HP tidak disentuh, tanpa PoC. Bahan lokal dibaca asli:
`brutal83-audit-lengkap.md`, `brutal68-audit-b.md`,
`brutal11-full-ota-hunt.md`, `brutal22-k1k2-oracle.md`,
`brutal55-da-varian.md`, `brutal56-fw-mt6833.md`,
`brutal62-x6711-retry.md`, `brutal63-preloader-pasca2025.md`.
Unit anonim; tidak ada identitas unit/sesi di laporan ini.

## Vonis

**Korpus terbangun, kelas bukti g TIDAK berubah, ΔU
eksak 0,00pp.** U tetap 0,6176377227799%, g tetap
0,561 [0,36–0,73] placeholder campuran skenario
(brutal68), plafon S_b=1 tetap 5,2048781706700%
(brutal83), jarak ke 60% tetap 59,382pp.

Alasan struktural, bukan kekurangan listing: korpus
memberi denominator untuk **listing build publik**
(25 build bertanggal, §1), tapi g butuh denominator
**era signer preloader unit brick** — dan dua hal itu
terputus oleh fakta yang sudah ada di ledger: rantai
OTA resmi P661N tidak memuat lk/preloader di
partitionState-nya (brutal11 §2), jadi tanggal build
sistem unit (bahkan bila diketahui) tidak menentukan
tanggal/isi preloader-nya, apalagi K2 di dalamnya.
Sampel signer terverifikasi tetap berhenti di
19 Feb 2025 (§2): sesudah itu korpus hanya berisi
listing tanpa isi terverifikasi. Mengganti bobot
skenario g dengan frekuensi listing akan menukar
judgment berlabel dengan bias publikasi berlabel
frekuensi — kelas bukti sama atau lebih buruk.
Yang naik kelas hanya pernyataan sempit: "rotasi K2
nol teramati pada 3/3 preloader MT6833 Transsion
terverifikasi Okt-2024–Feb-2025 lintas 3 model",
bukan titik g.

## 1. Korpus listing bertanggal (denominator yang bisa dibangun)

Aturan hitung: satu entri = satu model×build bertanggal
unik dari listing/metadata publik (scatter atau OTA),
tanggal = tanggal di nama build/metadata OTA, bukan
tanggal halaman. Build tanpa tanggal terindeks
(KI8 V724/V697/V1242/V2342, LI9 15.1.2.170SP05
teramati jalan Des-2026 tanpa tanggal build) tidak
masuk denominator. OTA dan scatter build sama
dihitung sekali.

| Model (MT6833) | Build bertanggal terindeks | Sumber listing (akses 30 Des 2026) |
|---|---|---|
| itel P661N | 231124V680; rantai OTA 240104V7→240226V37→240322V53→240516V80→240716V87→240911V124→241113V437→250106V612→250312V631→250514V641→250723V660 (11 build OTA + 1 scatter lama = 12) | https://otachecker.com/device/Itel/itel-P661N?product=P661N-GL (primer brutal11, 29 Des 2026); scatter V680/V660 brutal11 §4 |
| Infinix X6711 | 240313V3088, 240521V3240, 250219V833, 250418V840 (4) | https://gsmmafia.com/infinix-note-30-5g-x6711-flash-file/ (V833, halaman 21 Des 2026); V840 listing GsmNex brutal63 §2; 2024 brutal33/55 |
| Tecno LI9 | 240130V836, 240314V1002, 240614V1266*, 241015V1478, 15.1.1.109SP05 (paket dirakit 11 Jul 2025), 250805V933DevT (6) | https://tecnofirmware.com/tecno-pova-6-pro-li9/ (V1478, terbit 29 Mar 2025); https://www.getdroidtips.com/tecno-pova-6-pro-firmware-flash-file/ (V836; *V1266 hanya komentar pengguna, kelas terlemah); https://lexzytechinc.com/tecno-pova-6-pro-li9-firmware/ (V1002, V933 placeholder, update 7 Des 2026); 15.1.1 brutal63 §1 |
| Tecno KI8 | 230317V1212, 230505V1478 (2) | https://lexzytechinc.com/tecno-spark-10-5g-ki8-firmware/ (V1478, update 29 Des 2026); Drive V1212 brutal55 |
| Tecno KJ8 | 240430V756 (1) | https://www.getdroidtips.com/tecno-spark-20-pro-5g-kj6-kj8-firmware-flash-file/ |

Total **25 build bertanggal, 5 model**. Distribusi era
(ambang = sampel K2 terverifikasi termuda, 19 Feb 2025):

| Era build | n/25 | % |
|---|---:|---:|
| ≤2023 | 3 | 12,0% |
| 2024 | 14 | 56,0% |
| 1 Jan–19 Feb 2025 | 2 | 8,0% |
| >19 Feb 2025 | 6 | 24,0% |

Sensitivitas definisi: scatter-saja (buang rantai OTA
P661N, sisakan V680+V660) = 15 build, pasca-19-Feb
4/15 = 26,7%. Buang V1266 yang lemah: 24 build,
pasca 6/24 = 25,0%. Jadi base rate listing pasca-era
terverifikasi stabil di kisaran **24–27%** terhadap
pilihan definisi — tapi lihat §3 kenapa angka ini
tidak boleh masuk g.

Bias korpus, dinyatakan eksplisit: (a) P661N = 12/25
(48%) karena rantai OTA-nya terindeks utuh, bukan
karena populasinya dominan; model tanpa indeks OTA
(KI8/KJ8) tampak berhenti 2023–2024 padahal itu
ketiadaan indeks, bukan ketiadaan build. (b) Listing
scatter condong ke build yang bocor ke penjual file;
build 2025–2026 justru terkunci premium/password
(LI9 15.1.1 AES berbayar brutal63, X6711 V840 toko
login, LI9 V933 placeholder) — korpus publik
mensensor persis era yang ingin diukur. (c) Nol build
MT6833 Transsion bertanggal 2026 terindeks run ini;
build termuda korpus 5 Agu 2025 (LI9 V933, listing
saja). "Nol terindeks" ≠ "nol ada" (brutal56/63).

## 2. Signer K2 terbukti per sampel (lokal/publik)

K2 = modulus signer DA di slot sesudah K1 di preloader,
sha256 `89681617…ee20` (brutal21/22). Sampel yang
isinya benar-benar terverifikasi (bukan listing):

| Sampel | Tanggal build | K2 | Bukti |
|---|---|---|---|
| DA1+DA2 Transsion 2023 | Des 2023 | PSS lolos K2 | brutal22 §5 |
| DA1+DA2 Transsion 2024 | Nov 2024 (kontainer Feb 2025) | PSS lolos K2 | brutal22 §5, brutal55 §3 |
| Preloader LI9 V1478 | 15 Okt 2024 (stamp binary) | byte-identik acuan | range-extract publik, brutal55 §2 |
| Preloader P661N acuan | 6 Jan 2025 (V571) | acuan itu sendiri | brutal21/22 |
| Preloader X6711 V833 | 19 Feb 2025 (stamp binary) | byte-identik acuan; DA 2024 PSS lolos ulang di bawah K2 ini | range-extract publik, brutal62 |

Di luar denominator MT6833 tapi searah: DA1 MT6768
Sec-2024 lolos PSS K2 yang sama (signer lintas chip,
brutal22 §5). Sampel negatif yang sah: 25 region DA
MT6833 vendor lain lokal gagal K2 (brutal22 §5) —
itu bukti K2 khas Transsion, bukan bukti rotasi.

Hitungan jujur: rotasi K2 teramati **0/3 preloader**
(3 model, Okt-2024–Feb-2025) dan **0/2 generasi DA**
(2023, 2024). Dengan n=3, batas atas 95% laju rotasi
per sampel (rule-of-three eksak 1−0,05^(1/3)) masih
63% — sampel sekecil ini tidak bisa menghargai
"tidak akan berotasi", hanya "belum teramati
berotasi s.d. 19 Feb 2025". Sesudah tanggal itu:
**nol sampel isi** — semua entri korpus pasca-Feb-2025
(§1, 6 build) berstatus listing terkunci/placeholder/
toko, preloader-nya belum pernah terambil (brutal63).
Jadi sumbu signer korpus ini adalah garis waktu
dengan ujung terverifikasi 19 Feb 2025 dan ekor
listing tak terverifikasi 20 Feb–5 Agu 2025.

## 3. Kenapa base rate era tidak menggerakkan g

Tiga putus rantai, masing-masing cukup sendiri:

1. **Build sistem ≠ build preloader.** g adalah
   P(kandidat DA lolos signer unit); signer hidup di
   preloader. OTA P661N tidak menyentuh preloader
   (brutal11 §2), dan scatter yang terverifikasi
   isinya (LI9/X6711) tidak memuat DA (brutal55/62).
   Unit di build sistem Jul-2025 bisa membawa
   preloader Jan-2025 atau lebih tua; unit build lama
   bisa saja pernah di-flash scatter baru. Korpus
   §1 mengindeks tanggal sistem/paket, bukan tanggal
   preloader terpasang di populasi unit.
2. **Listing ≠ populasi.** §1 bias (a)–(c): frekuensi
   listing mengukur kebocoran file + indeks OTA,
   bukan distribusi era unit yang brick. Memakai
   24–27% sebagai bobot S3 pasca-Feb-2025 berarti
   mengasumsikan unit brick adalah sampel acak dari
   listing publik — asumsi yang dibantah struktur
   korpusnya sendiri (satu model 48%).
3. **Era bukan event rotasi.** Bahkan distribusi era
   unit yang sempurna tidak memberi g tanpa
   P(rotasi | era pasca-Feb-2025), dan itu persis
   yang nol sampelnya (§2). Panel62 sudah memvonis
   ini untuk satu sampel Feb-2025; korpus 25 listing
   tidak menambah satu pun sampel isi sesudahnya,
   jadi vonisnya berlaku utuh.

Akibatnya bobot skenario g (massa g=1 0,538 + S2c
0,025×0,75 + S3 0,437×0,1, LR Phoenix 0,85 →
0,561, brutal68) tidak punya pengganti sah dari
korpus ini. Diagnostik saja (bukan usulan): dU/dg =
0,8087043159pp per satuan g, jadi bahkan g=1 pun
U hanya 0,9726589174600% dan g=0 pun 0,1639546015600%
(brutal68 §5) — seluruh sumbu g, sempurna sekalipun,
berada 59pp dari target. Korpus ini karena itu
tidak bisa, dalam keadaan terbaiknya sekalipun,
mengubah vonis ≥60%.

## 4. Yang benar-benar berubah

- Ledger kini punya denominator listing eksplisit
  (25 build/5 model, era 12/56/8/24%) menggantikan
  ketiadaan korpus yang ditunjuk brutal83 §1.1 —
  nilainya kejujuran/audit, sesuai prediksi brutal83.
- Pernyataan rotasi dipersempit ke bentuk yang bisa
  dikutip: 0/3 preloader + 0/2 generasi DA, ujung
  terverifikasi 19 Feb 2025, ekor listing s.d.
  5 Agu 2025 tanpa isi.
- Target sampel berikutnya jadi persis satu kelas:
  isi preloader satu build pasca-19-Feb-2025 dari
  daftar §1 (X6711 V840, LI9 15.1.1/15.1.2/V933,
  P661N V660 scatter) — satu sampel itu memutus
  P(rotasi|era) biner untuk build tersebut; listing
  tambahan tanpa isi tidak menambah apa-apa.
  Aksesnya saat ini premium/password/toko/placeholder
  semua; di luar izin run ini, tidak dikejar.

## 5. Pengecualian eksplisit (99%)

(a) Korpus = listing yang terindeks pencarian publik
30 Des 2026 + ledger brutal11–63; build yang tidak
terindeks (OTA model selain P661N, scatter regional,
kanal servis internal) tidak terhitung — denominator
ini denominator publikasi, bukan produksi.
(b) Tanggal build dari nama paket/metadata; hanya
LI9 V1478, X6711 V833, P661N acuan yang tanggalnya
dari stamp binary/isi terverifikasi.
(c) V1266 LI9 kelas komentar pengguna; sensitivitas
tanpa dia diberikan §1.
(d) K2 unit brick vs acuan tetap satu bit tak
terputus; korpus tidak menyentuhnya.
(e) Nol unduhan paket, nol login/beli, nol uji
perangkat run ini; range-extract yang dikutip milik
brutal55/62/63 dengan batasnya masing-masing.

**Vonis akhir brutal84: korpus publik bertanggal
MT6833 Transsion terbangun — 25 build/5 model
(P661N 12, LI9 6, X6711 4, KI8 2, KJ8 1), era
≤2023 12,0% / 2024 56,0% / Jan–19Feb2025 8,0% /
pasca-19Feb2025 24,0% (scatter-saja 26,7%) — dan
signer K2 terbukti stabil pada 3/3 preloader
terverifikasi (LI9 15 Okt 2024, P661N 6 Jan 2025,
X6711 19 Feb 2025) + 2/2 generasi DA 2023/2024,
rotasi teramati 0, nol sampel isi sesudah
19 Feb 2025. Kelas bukti g TIDAK berubah: tetap
placeholder campuran skenario tanpa denominator
unit, karena tanggal build sistem tidak menentukan
preloader (OTA tanpa preloader, brutal11), frekuensi
listing bukan distribusi populasi unit (P661N 48%
korpus, era 2025 tersensor premium/password), dan
P(rotasi|era pasca-Feb-2025) tetap nol sampel.
ΔU eksak 0,00pp, U tetap 0,6176377227799%, g tetap
0,561, jarak ke 60% tetap 59,382pp; g sempurna pun
U 0,973%. Nilai korpus ini kebersihan ledger dan
satu target sampel persis (isi preloader satu build
pasca-19-Feb-2025), bukan kedekatan ke target.
Keyakinan tinggi pada hitungan korpus/sampel K2
(dihitung run ini dari listing+ledger); keyakinan
sedang pada kelengkapan korpus (pengecualian (a)).**
