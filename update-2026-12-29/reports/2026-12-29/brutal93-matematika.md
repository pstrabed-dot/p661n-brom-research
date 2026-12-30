# Brutal93 sudut E — Matematika probabilitasnya sendiri: U bukan probabilitas, plafon bukan plafon, 60% bukan ambang keputusan — 31 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/flash/kirim/
beli/login. Bahan dibaca asli run ini: `brutal71-ledger-
jujur.md` (buku panel71), `brutal64-penentu60.md`,
`brutal89-sintesis-mentok.md`, `brutal90-panel.md`,
`brutal91-panel.md`, `brutal92-panel.md`,
`brutal92-gabungan.md`. Semua angka di bawah dihitung
ulang Python run ini dari faktor buku panel71:
A=0,0005, g=0,561, p(QMU)=0,35, p(sesi)=0,94, 0,85, 0,90,
floor 0,25, B=0,14025, S=0,09, Q=0,36, L=0,0013,
R=0,0003. Aritmetika buku **benar persis**:
U=0,6176377227799%, U(S_b=1)=5,2048781706700%.
Yang diserang bukan aritmetikanya, melainkan status
matematis angka itu.

## Vonis

**Model cacat sebagai probabilitas; berdiri hanya
sebagai sensitivitas kondisional berlabel placeholder,
dan kesimpulan kualitatif "jauh di bawah 60%" tetap
robust di semua perbaikan yang sah.** Tiga cacat
mengikat: (1) U mengalikan besaran beda jenis —
probabilitas marginal, kondisional tak terpartisi,
severity Q yang bukan probabilitas, dan konvensi
floor — jadi U bukan P(unbrick) dalam definisi mana
pun yang konsisten; (2) "plafon 5,2048781706700%"
bukan plafon model, hanya nilai satu titik sensitivitas
(S_b=1, semua faktor lain ditahan di placeholder),
dan buku sendiri memuat nilai lebih besar yang sah
secara aljabar (A=1 → 8,60%; garpu-a B_a=g,S_a=1 →
20,33%); (3) titik 13 digit dari placeholder 2 digit
tanpa denominator adalah presisi teater — interval
jujur dari rentang buku sendiri lebar 14,7×, dan titik
headline memakai S=0,09 yang ledger sendiri sudah
pensiunkan. Angka alternatif yang sah ada di §6:
interval/sensitivitas, bukan titik. Target 60% sah
sebagai gerbang laporan pilihan user, **tidak sah
sebagai ambang keputusan** mencoba/menunggu/membayar
(§7): break-even mencoba bisa di bawah 1%.

## 1. U bukan probabilitas: empat besaran beda jenis dikalikan

Rumus buku: `E = A·0,20·0,40 + B·S·Q`,
`U = 1-(1-E)(1-L)(1-R)`, `B = g·floor[p(QMU)·p(sesi)·0,85·0,90]`.

- **Q_DA=0,36 bukan probabilitas.** Brutal64/66/71
  sendiri: "label mutu/severity, bukan frekuensi",
  "tidak sah sebagai probabilitas terukur maupun
  severity di dalam produk". Konsekuensi yang belum
  ditarik: bila Q severity (utilitas hasil parsial
  0–1), U adalah **skor utilitas harapan**, bukan
  P(unbrick), dan membandingkannya ke target
  "kemungkinan ≥60%" adalah galat kategori. Dibaca
  sebagai probabilitas hasil (Q dibuang dari produk):
  P ≈ A·0,20 + B·S = **1,272%** di titik, dan
  **14,035%** pada S_b=1 — 2,78× headline. Bila Q
  sebaliknya P(repair|storage), ia probabilitas
  tanpa denominator dan tanpa daftar event hasil.
  Buku memakai dua-duanya bergantian; salah satu
  harus dipilih, dan pilihan itu menggerakkan angka
  2,78× — lebih besar dari semua Δ yang diperdebatkan
  brutal83–92 digabung (0,00pp).
- **E bukan probabilitas di seluruh kubus faktor.**
  B=S=Q=1 ⇒ E=1,00004 ⇒ U=100,004%. Jumlah dua suku
  rute tanpa inklusi-eksklusi A∩B dan tanpa partisi
  event; di titik kini overlap ≤0,00056pp (kecil),
  tapi rumus yang bisa >100% bukan rumus probabilitas,
  ia aproksimasi massa kecil yang tidak dilabeli begitu.
  Sama untuk L aditif (slot+unlock berbagi gerbang LK).
- **floor bukan event.** Turunan U terhadap semua
  faktor di dalam B persis nol hampir di mana-mana,
  lalu meloncat: produk mentah 0,251685 hanya 0,67%
  relatif di atas ambang 0,25; p(QMU) turun dari 0,35
  ke bawah 0,34766 ⇒ floor 0,24 ⇒ U jatuh seketika
  0,0181pp ke 0,5995%. Tanpa floor U=0,6207%.
  Akibatnya "ΔU eksak 0,00pp" brutal83–92 sebagian
  **artefak konvensi**: bukti yang menggerakkan faktor
  B sungguhan tapi tidak menyeberang persen bulat
  tercatat Δ0, dan gerak kecil yang menyeberang
  tercatat loncatan. Δ0 adalah pernyataan pembukuan,
  bukan pernyataan bukti — panel90 (DeepSeek) sudah
  menyentuh ini, tapi headline tiap putaran tetap
  menyajikannya sebagai hasil riset.
- **Marginal vs kondisional dicampur.** Produk
  g·p(QMU)·p(sesi)·0,85·0,90 sah persis hanya bila
  tiap faktor kondisional pada semua faktor
  sebelumnya (chain rule). Definisi buku bukan itu:
  g=P(kandidat lolos signer) marginal atas era unit,
  0,90=p(build acuan berlaku) marginal, 0,85 tanpa
  daftar event sehingga kondisionalnya tak terdefinisi.
  Mengalikan marginal mengandaikan independensi yang
  ledger sendiri bantah (§3).

## 2. Placeholder tanpa denominator: titik tidak teridentifikasi, presisi 13 digit palsu

Tidak satu pun titik faktor berdenominator (brutal71,
satu-satunya pengecualian L_ota=0 publik). Secara
Bayesian titik-titik itu mean prior yang priornya tidak
pernah ditulis: S=0,09 sama cocoknya dengan
Beta(0,9;9,1) (ESS 10, SD 8,63pp) maupun Beta(90;910)
(ESS 1000, SD 0,90pp) — titik yang sama, ketidakpastian
beda 9,5×, dan buku tidak membedakannya. g=0,561:
SD 14,96pp (ESS 10) vs 1,57pp (ESS 1000). Tanpa ESS/
denominator, "U=0,6176377227799%" mengklaim ketelitian
relatif ~10^-13 dari masukan 2 digit: menggeser S
sebesar ±0,005 (setengah digit terakhirnya sendiri)
menggerakkan U ±0,0252pp = ±4,08% relatif. Digit yang
jujur paling banyak dua: **U ≈ 0,62%**, dan itu pun
hanya sebagai label kontinuitas.

Lebih dalam: **aturan update buku bukan Bayesian dan
membuat "mentok" sebagian sirkular.** Titik hanya boleh
bergerak oleh denominator lapangan atau runtuh biner;
bukti mekanisme (registry pra-SLA kosong, closure,
fuzz diferensial) yang secara logis harus menggeser
prior ke bawah, dan bukti kelas S_b "mendekati 1" yang
menggeser ke atas, sama-sama dicatat Δ0. Prior yang
tidak pernah di-update oleh bukti apa pun kecuali
denominator akan selalu menghasilkan "Δ0, mentok" —
itu konsekuensi aturan, bukan temuan tentang dunia.
Headline U memakai S=0,09 yang brutal69/71 nyatakan
dobel-penalti/pensiun di garpu-b dan salah-harga di
garpu-a: **titik headline diketahui bias oleh ledger
sendiri**, arahnya ke bawah di garpu-b (S_b kelas
0,8–1 ⇒ U 4,20–5,20%, 6,8–8,4× headline). Melaporkan
0,62% sebagai angka utama sambil menyimpan sensitivitas
4,20–5,20% di catatan kaki adalah pilihan penyajian,
bukan hasil model.

## 3. Korelasi laten: bias produk bisa dua arah, besarnya terhitung

Bila faktor B dibaca sebagai marginal (definisi buku),
joint-nya hanya terikat Fréchet:
P(g∩QMU∩sesi∩0,85∩0,90) ∈ [0; 0,35], produk mentah
0,1412. Jadi B sah secara matematis bisa sampai
**2,48×** nilai buku (korelasi positif sempurna) atau
nol — produk titik memilih satu nilai di tengah tanpa
justifikasi. Pasangan era-build saja: g∩0,90 ∈
[0,461; 0,561] vs produk 0,5049 (±~11% relatif).
Contoh campuran era yang konsisten dengan marginal
buku: dua era 50/50, (g,0,90)=(1;1) dan (0,122;0,80)
⇒ marginal persis 0,561 dan 0,90, joint benar 0,5488
vs produk 0,5049 — produk **meremehkan 8,7%** karena
latent yang sama. Arah sebaliknya juga ada: residu
0,85/p(QMU)/p(sesi) yang tumpang tindih event
(dobel-hitung kegagalan yang sama) membuat produk
**melebih-lebihkan** peluang lolos. Dua bias berlawanan
tanda, tak satu pun terukur: tanda bias bersih B tidak
diketahui. Sebaliknya union E/L/R hampir tak sensitif:
Fréchet union ∈ [0,458%; 0,618%], independensi memberi
0,618% — galat independensi di lapis union ≤0,16pp,
kecil karena massanya kecil. Jadi independensi yang
mahal adalah di dalam produk B dan sambungan B–S,
bukan di union akhir; audit korelasi harus fokus di
sana (brutal71 §2 sudah memetakan gugusnya, tapi
headline tetap produk marginal).

## 4. "Plafon" 5,2048781706700% bukan plafon

Angka itu U(S_b=1) dengan **semua faktor lain ditahan
di placeholder titik**. Sebagai plafon model ia gugur
oleh buku sendiri:

| Variasi sah secara aljabar | U |
|---|---|
| S_b=1 saja (headline "plafon") | 5,2049% |
| A=1 saja | 8,6008% |
| g=1 dan S_b=1 (B=0,25) | 9,1496% |
| Semua faktor B di ujung atas rentangnya + S_b=1 | 12,4958% (12,8570% bila A/L/R juga ujung atas) |
| Garpu-a: B_a=g, S_a=1 (brutal71 opsi 2) | 20,3276% |
| B=S=1 | 36,1064% |
| B di ujung atas rentang + S_b=1 + Q=1 | 34,4191% |

Bahkan variasi satu faktor A=1 menembus "plafon".
Sebutan brutal89 "plafon aljabar paling longgar yang
teridentifikasi" dan brutal90 "terkurung plafon yang
sama" karena itu **salah label**: yang benar
"sensitivitas S_b kondisional placeholder lain".
Bedanya bukan kosmetik — argumen mentok brutal89–92
("kandidat massa sisa pun terkurung plafon, jadi Δ
gerbang 0") bertumpu pada plafon itu. Argumennya
bertahan dalam bentuk lebih lemah (§6: bahkan 20–34%
masih <60%), tapi tidak dalam bentuk "5,20% adalah
batas atas". Plafon juga kondisional daftar rute
lengkap: massa rute tak termodel u masuk sebagai
U=1-(1-U0)(1-u); closure binary baru 16–62%
(brutal86) tidak membuktikan u=0. Untuk mencapai 60%
dari titik perlu u=59,75% — sangat besar, jadi rute
tak dikenal bukan penyelamat yang masuk akal, tapi
ia membuat 5,20% bukan teorema.

## 5. Definisi U yang tidak pernah dikunci

- **Sekali coba vs berulang.** Bila U peluang per
  percobaan independen, 148 percobaan mencapai 60%
  di titik, 18 di S_b=1. Tapi untuk unit ini percobaan
  identik tidak independen: keadaan unit deterministik,
  U adalah kredens epistemik atas keadaan tetap —
  mengulang metode yang sama tidak mengompound.
  Multiplisitas yang sah (banyak kandidat DA) sudah di
  dalam g. Buku tidak menyatakan U per apa; pembaca
  bisa (dan panel sesekali) membacanya dua-duanya.
- **Per unit ini vs populasi.** Titik-titik buku prior
  atas satu unit anonim (brutal70/71), bukan frekuensi
  populasi P661N brick. U populasi bisa jauh beda
  (campuran unit LK-hidup/unlock/era lama); U unit
  pemilik unit terkondisi fakta yang sudah diketahui tentang
  unitnya. Satu angka dipakai untuk dua pertanyaan.
- **Horizon waktu.** U tanpa t tidak terdefinisi:
  P(free unbrick dengan bahan hari ini) ≠ P(pernah,
  menunggu leak/patch/servis). Dengan hazard leak
  konstan λ, mencapai 60% dalam 1/2/5/10 tahun perlu
  λ=91,6/45,8/18,3/9,2% per tahun. Model adalah
  snapshot; target dibaca seolah timeless. Opsi
  menunggu (§7) tidak punya tempat di model.
- **"Free" dan "unbrick" tak terdefinisi di rumus.**
  Garansi/servis resmi (brutal86), kredit, donor,
  hardware, data selamat vs sekadar boot — semua
  keputusan definisi yang menggerakkan L/Q/R lebih
  besar daripada Δ putaran mana pun, diputuskan
  diam-diam oleh pilihan faktor, bukan dinyatakan.
  Q severity adalah tempat definisi "unbrick"
  bersembunyi (§1).

## 6. Angka alternatif yang sah (interval, bukan titik)

Propagasi interval rentang buku sendiri
(g 0,36–0,73; p(QMU) 0,20–0,52; p(sesi) 0,88–0,98;
0,85 0,65–0,95; 0,90 0,75–0,98; A 0,01–0,30%;
L 0,02–0,40%; R 0–0,15%), dihitung run ini:

- B ∈ [0,0288; 0,3431] (floor), bukan 0,14025 titik.
- S=Q ditahan di titik: **U ∈ [0,114%; 1,679%]** —
  lebar 14,7×; titik 0,62% di dalamnya tanpa status
  istimewa. Monte Carlo uniform independen atas
  rentang yang sama (ilustratif, rentang bukan CI):
  median 0,687%, IQR [0,563%; 0,819%], 95% [0,364%;
  1,085%]. Kopula komonotonik (korelasi positif penuh
  antar faktor): 95% melebar ke [0,142%; 1,604%] —
  korelasi laten memperlebar interval, sesuai §3.
- S_b ∈ [0,1] bebas, faktor lain rentang: U sampai
  **12,857%**; MC S_b uniform: median 2,239%, 95%
  [0,378%; 6,284%] (komonotonik: [0,225%; 9,438%]).
- Kelas S_b garpu-b 0,8–1, faktor lain titik:
  **U ∈ [4,197%; 5,205%]** — ini interval headline
  yang jujur bila garpu-b dipilih.
- Q dibaca severity, P(hasil) tanpa Q: 1,272% titik,
  14,035% pada S_b=1.

**Yang robust:** semua alternatif sah di atas, termasuk
yang paling longgar yang masih terikat rentang buku
(12,86%), garpu-a aljabar (20,33%), bahkan skenario
B-ujung-atas+S_b=1+Q=1 (34,42%), tetap di bawah 60%.
Jarak odds: dari titik perlu odds naik 241×, dari
S_b=1 perlu 27,3×. Kesimpulan "belum 60%, dan tidak
dekat" **berdiri**; yang gugur hanya ketelitian titik,
label plafon, dan klaim Δ0 sebagai bukti.

## 7. Apakah 60% target yang benar secara keputusan?

60% adalah gerbang laporan pilihan user ("kabari hanya
saat kemungkinan ≥60%") — sah sebagai preferensi,
tapi tiga ambang keputusan berbeda dicampur jadi satu:

1. **Ambang klaim/lapor.** Optimalnya
   p\*=L_FP/(L_FP+L_FN) dari kerugian klaim palsu vs
   diam palsu. 60% menyiratkan klaim palsu 1,5× lebih
   buruk dari diam palsu — rasio yang tidak pernah
   dinyatakan atau dipertahankan. Untuk pemilik unit, klaim
   palsu (harapan, menunda servis berbayar/promo yang
   kedaluwarsa) vs diam palsu (membayar padahal ada
   jalan gratis) tidak jelas 1,5:1.
2. **Ambang mencoba.** Mencoba metode gratis pada unit
   yang sudah brick: p\*=C/V. Ilustratif V=Rp1,0–1,5jt,
   biaya coba setara Rp10rb ⇒ p\*=0,67–1,00% — titik
   buku 0,62% sudah di sekitar break-even, interval
   garpu-b 4,20–5,20% jauh di atasnya (EV coba pada
   5,20%, V=1,5jt, C=10rb: +Rp68rb). Risiko memperburuk
   (data, kelayakan servis) harus masuk C, tapi tidak
   ada aritmetika wajar yang membuat ambang coba 60%
   untuk unit yang sudah mati. Menunggu 60% sebelum
   mencoba adalah keputusan yang salah di bawah model
   buku sendiri.
3. **Ambang menunggu/informasi.** Nilai informasi
   tertinggi justru fakta termurah: tiga fakta sesi
   yang sudah terjadi (capture/error/keadaan) berbiaya
   nol dan menggerakkan R/g/0,90 bersama — skenario
   capture terbukti saja menggerakkan R dari 0,03%
   menuju orde puluhan persen (R=0,5 ⇒ U=50,29%),
   satu-satunya tuas yang mendekati gerbang. Sebaliknya
   EVPI terhadap gerbang 60% untuk semua kerja offline
   lapis ini persis nol di bawah model sendiri (bahkan
   S_b=1 tidak menyeberang), jadi putaran offline
   berikutnya bernilai nol *untuk gerbang itu* — tapi
   bernilai positif untuk ambang coba. Model yang
   hanya mengenal gerbang 60% tidak bisa membedakan
   keduanya, dan alokasi riset mengikutinya secara
   membabi buta. Opsi menunggu juga punya harga
   kedaluwarsa (promo/servis berubah, unit diganti)
   yang tidak dimodelkan (§5 horizon).

Perbaikan keputusan: pisahkan tiga ambang secara
eksplisit — lapor ≥60% (preferensi user, pertahankan),
coba bila p > C/V dengan C memuat risiko memperburuk,
dan beli/ambil informasi bila VOI > biaya (tiga fakta
sesi: VOI besar, biaya nol, ambil dulu sebelum putaran
offline mana pun).

## 8. Kesimpulan

**Model cacat di mana:** (i) U mengalikan marginal,
kondisional tak terpartisi, severity non-probabilitas,
dan konvensi floor — bukan P(unbrick) dalam definisi
konsisten mana pun, dan rumus E bisa >100%;
(ii) titik 13 digit dari placeholder tanpa denominator/
ESS, memakai S=0,09 yang ledger sendiri pensiunkan,
dengan aturan update non-Bayesian yang memproduksi
Δ0/mentok secara sirkular; (iii) "plafon 5,2049%"
bukan plafon — buku sendiri memuat 8,60–20,33% yang
sah aljabar, dan interval rentang buku mencapai
12,86%; (iv) definisi U (per coba/per unit/populasi/
horizon/free/unbrick) tidak dikunci, dan tiap pilihan
menggerakkan angka lebih besar dari Δ putaran mana pun;
(v) korelasi laten era-build/residu membuat bias produk
B tak bertanda diketahui, Fréchet B∈[0;0,35] vs titik
0,14025.

**Angka alternatif yang sah:** bukan titik. Garpu-b
kelas S_b 0,8–1: U∈[4,20%;5,20%]. Rentang buku penuh
S=Q titik: U∈[0,114%;1,679%]. S_b bebas + rentang:
sampai 12,86%. Q severity dibuang: P(hasil) 1,27%
titik / 14,04% S_b=1. Semua tetap jauh di bawah 60%
(odds perlu naik 27–241×), jadi **vonis "target ≥60%
belum tercapai dan tidak dekat" berdiri**, sedangkan
titik 0,6176377227799%, label plafon, dan Δ0-eksak
sebagai bukti **gugur**. 60% pertahankan hanya sebagai
gerbang laporan; ambang mencoba break-even-nya orde
≤1%, dan informasi termurah (tiga fakta sesi) adalah
satu-satunya tuas ber-VOI besar yang tersisa.
Keyakinan tinggi pada aritmetika/interval/Fréchet
(dihitung run ini); sedang pada arah bias korelasi
(struktur, bukan data); angka keputusan §7 ilustratif
berlabel, bukan data lapangan.
