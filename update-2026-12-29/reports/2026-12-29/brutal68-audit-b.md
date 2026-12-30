# Brutal68 — Audit dekomposisi B: g × p(QMU) × p(sesi) × 0,85 × 0,90, floor 0,25 — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/flash/kirim/
beli/login. Bahan: brutal64 (produk B·S_DA·Q_DA), brutal65
+ panel65 (jembatan S_DA, garpu definisi kontrol), brutal66
(rubrik Q_DA: placeholder beku), brutal67 (skor rubrik,
ΔU 0). Asal-usul ditelusur grep ke panel9–52 + brutal8/24
(wrap) + brutal27 (dispatcher/sesi). Ini audit ledger,
bukan panel: tidak ada suara baru, tidak ada titik digeser.

## Vonis

**ΔU audit ini eksak 0,00pp. U tetap 0,6176377227799%,
B tetap 0,14025. Bukan karena dekomposisi B terbukti
benar — karena tidak satu pun faktornya punya denominator
yang sah untuk diganti angka lain offline.**

Per faktor:

| Faktor | Vonis | Denominator? | Titik geser offline? |
|---|---|---|---|
| g = 0,561 | placeholder judgment **terdekomposisi** (campuran skenario), bukan posterior terukur | tidak: bobot skenario subjektif | tidak; hanya runtuh biner oleh identitas build/oracle signer lapangan |
| 0,85 p(kontrol\|lolos) | placeholder judgment **tanpa daftar event**, beku sejak panel24 | tidak | tidak; sisa event-nya dinamika HW donor-only |
| 0,90 p(build) | placeholder judgment beku sejak panel24, **berkorelasi laten dengan g** | tidak: tak ada distribusi build unit | tidak; inventaris DA menutup cabang, bukan massa |
| floor 0,25 | **konvensi pembulatan judgment**, bukan probabilitas | tidak relevan | bisa diubah panel kapan saja, tapi itu perubahan definisi, bukan bukti (efek +0,00306pp, §5) |

Temuan terberat bukan di dalam B, tapi di sambungannya:
**definisi B sudah bergeser diam-diam.** B asal (panel24)
= kontrol bersih wrap boot_to (fetch kode DA1 hasil timpa
DMA, brutal8/24) — itu eksekusi di konteks DA1, garpu (b)
panel65. Panel65 melabel ulang B sebagai "kontrol =
boot_to/DA2" garpu (a) demi Δ0 S_DA. Dua-duanya tidak
koheren dengan faktor tetangganya (§4): di garpu asal,
S_DA = 0,09 menghukum reachability storage yang justru
dibuka kontrol B (dobel-penalti); di garpu label baru,
p(QMU) × 0,85 menghargai wrap yang tidak dibutuhkan jalur
boot_to normal dan gerbang SLA tidak dihargai di mana pun
di B. Produk B·S_DA·Q_DA karena itu tidak bisa dibaca
sebagai rantai kondisional yang bersih di garpu mana pun
tanpa penurunan ulang bersama B/0,85/S_DA. Audit ini
menandai, tidak menggeser: menggeser satu sisi saja =
dobel-hitung atau karangan, persis vonis panel65.

## 1. Genealogi persis

- **Panel9–11**: B|DA1 generik 5–10% (titik 7,5%),
  judgment kontrol DA1; S_DA = 0,09 lahir di sini
  (panel11, alasan warisan vtable/state preloader).
  Belum ada dekomposisi B|DA1.
- **Brutal24-A (bedah wrap)**: gerbang wrap menyusut 4→1
  (decode DRAM tertutup varian, I-cache tertutup dua arah
  termasuk rezim ram_test cache-off, chunk penyeberang
  menyatu, sisa = perilaku QMU di BootROM/gap).
  "Keyakinan kontrol bersih ±15–30% (angka penilaian,
  bukan ukur)".
- **Panel24 C4 — kelahiran 0,85 dan 0,90**: dekomposisi
  koordinator dibuat untuk mereproduksi 15–30% itu:
  p(QMU) 0,30 [0,15–0,45] × p(sesi) 0,90 [0,75–0,98] ×
  **p(kontrol|lolos) 0,85 [0,65–0,95]** ×
  **p(build) 0,90 [0,75–0,98]** = 20,7% → titik judgment
  20%. Panel24 sendiri: "judgment terstruktur
  berdekomposisi, bukan posterior terukur". Arah
  derivasinya terbalik: total judgment dulu (15–30%),
  faktor residu kemudian — 0,85/0,90 adalah pengisi agar
  produk mendarat di tengah rentang itu, bukan hasil
  hitung event. C6 panel24: S/Q Δ0, "fetch bersih sudah
  di kontrol bersih, naikkan S/Q = dobel" — di sinilah
  B naik 7,5%→20% sementara S_DA warisan panel11
  ditahan, tanpa memeriksa kondisional S_DA pada
  kontrol wrap (lihat §4).
- **Panel25/27/31/35**: p(QMU) 0,30→0,40→0,35, p(sesi)
  0,90→0,93→0,94 digeser berulang dengan alasan
  mekanisme; **0,85/0,90 tidak pernah diturunkan ulang**,
  rentang individunya hilang dari definisi terkunci
  sejak panel27 (yang tersisa hanya label
  p(kontrol|lolos)/p(build)). Panel32: dua usul geser
  0,85 (→0,60, →~0,20) gugur premis (salah tahap
  SELinux/shell) — benar gugur, tapi akibatnya 0,85
  tidak pernah diuji dari tahap yang benar pun.
- **Panel39/47**: keberatan anggota "0,85/0,90 tak
  terdefinisi" dijawab "ada di prompt R1:
  p(kontrol|lolos)/p(build)" — label, bukan definisi
  event. Definisi terkunci panel43–65 hanya menyalin
  label itu.
- **g**: campuran panel12 (S1 0,35×1 + S2 0,20×0,5 +
  S3 0,43×0,1 + S4 0,02×1 = 0,513; LR Phoenix odds 0,85
  → 0,47), dipecah panel13 (S2a/S2b/S2c, r = 0,75
  [0,6–0,85], S3 0,437 g|S3 = 0,1, S4 0,005), menyatu
  panel21 (signer DA2023 = DA2024 membunuh S2b; massa
  g = 1 sebesar 0,538 + S2c 0,025×0,75 + S3 0,437×0,1 =
  pra 0,60045; LR Phoenix odds 0,85 → **0,561
  [0,36–0,73]**). Catatan: LR odds 0,85 di g dan faktor
  0,85 di B|DA1 adalah dua angka berbeda yang kebetulan
  sama; ledger tidak pernah mencampurnya, tapi pembaca
  mudah tertukar — label wajib dibedakan.
- **Floor**: panel24 20,7→20 "titik judgment diskon",
  panel25 27,54→27, diformalkan panel27 sebagai
  "judgment floor produk" (floor ke persen bulat),
  dikunci panel31+ ("bukan produk mentah, bukan max").
  Kini produk 0,35×0,94×0,85×0,90 = 25,1685% → floor
  **25%**, B = 0,561×0,25 = 0,14025.

## 2. Definisi persis tiap faktor (yang benar-benar ada)

- **g** = P(min. satu kandidat DA1 lolos signer unit),
  epistemik atas generasi signer unit tak diketahui.
  Event kondisionalnya deterministik (lolos/gagal);
  yang probabilistik hanya bobot skenario era unit
  (S1/S2c/S3/S4) + r + g|S3 + LR Phoenix — semuanya
  judgment tanpa denominator distribusi build unit.
  Panel21 sendiri: "rentang lebar dari bobot skenario
  subjektif S1/S3, bukan r". Panel62: rotasi signer
  mati s.d. Feb-2025, sisa = build unit/pasca-Feb-2025
  tanpa denominator tanggal. Jadi g lebih jujur dari
  0,85/0,90 (campurannya tertulis, cabang bisa runtuh
  biner), tapi kelasnya sama dengan Q_DA brutal66:
  placeholder terstruktur, bukan frekuensi terukur.
  Rentang [0,36–0,73] = envelope judgment bobot
  skenario, bukan CI.
- **0,85 p(kontrol|lolos)**: tidak pernah ada daftar
  event-nya di panel mana pun. Isi yang bisa
  direkonstruksi dari panel24: residu dinamika kontrol
  sesudah QMU lolos + sesi jalan — fetch segar vs
  I-cache residu, isi dinamis chunk penimpa, timing
  flag DMA/stack/TTBR tertimpa, heterogenitas wilayah
  ROM/gap/SRAM. Sebagian isi itu kemudian ditutup
  bedah berikutnya (I-cache dua arah brutal24,
  dispatcher brutal27, transport brutal31) dan
  dikreditkan ke p(sesi)/p(QMU) — **tanpa 0,85 pernah
  dikurangi/dinaikkan**, jadi batas event-nya kini
  tidak diketahui: tidak bisa dibuktikan tidak dobel,
  karena tidak pernah ditulis apa yang di dalamnya.
  "Lolos" pun ambigu di label-label belakangan:
  panel32 menggloss "kontrol DA1 pasca-signer", panel65
  "jalur boot_to/DA2" — padahal dalam produk, lolos
  yang dimaksud urutan faktor adalah lolos QMU+sesi
  (signer sudah di g, di luar B|DA1).
- **0,90 p(build)**: P(build DA acuan cukup sama dengan
  build yang jalan di unit/sesi sehingga peta gerbang
  (offset, chunk, cache-clean, dispatcher) berlaku).
  Panel24 menolak p(build) = 0,70 (campur OTG) dan = 1
  ("katalog bukan unit"); brutal27 §8 mencantumkan
  "build DA unit vs acuan" sebagai gerbang hidup.
  Tidak ada katalog distribusi build, tidak ada
  denominator sesi; 0,90 [0,75–0,98] judgment murni.
- **Floor 0,25**: truncasi produk persen ke bilangan
  bulat. Bukan event, bukan probabilitas; konvensi
  konservatif ledger. Rentang B|DA1 [13–35] adalah
  "judgment skala jangkar" (panel27: diskala rasio
  p(sesi); panel35: 14–38→13–35 judgment), bukan
  propagasi rentang faktor: produk ekstrem rentang
  kini (p(QMU) [0,20–0,52] × p(sesi) [0,88–0,98] ×
  0,85 [0,65–0,95] × 0,90 [0,75–0,98]) = 8,58–47,44%,
  jauh lebih lebar dari [13–35]. Rentang itu sah hanya
  sebagai envelope judgment berlabel, sama statusnya
  dengan rentang g/Q_DA.

## 3. Matriks dobel-hitung

| Pasangan | Dobel? | Alasan |
|---|---|---|
| 0,85 × g | tidak numerik, label ambigu | signer di g; 0,85 residu pasca-QMU/sesi. Gloss "pasca-signer" panel32 mengaburkan, produknya sendiri tidak dobel |
| 0,85 × p(QMU) | **tak bisa dibuktikan tidak** | cabang p(QMU) (discard+done / parsial pulih / stop) sudah memuat pemulihan software sesudah actual parsial; chunk penyeberang, flag DMA tertimpa, fetch sesudah done bisa dihitung di kedua faktor. p(QMU) digeser panel25/35 tanpa menyentuh 0,85 |
| 0,85 × p(sesi) | **tak bisa dibuktikan tidak** | p(sesi) residu panel27/31 memuat transport/init-platform-brick/D-cache warisan; 0,85 residu memuat cache/fetch/dinamika sesi ±3 GiB. D-cache/cache-state muncul di alasan kedua faktor; partisi event tidak pernah ditulis. Panel27 hanya mempartisi build dari sesi, bukan 0,85 dari sesi |
| 0,85 × S_DA | **ya, di garpu asal** | §4: kontrol wrap = eksekusi DA1; S_DA menghukum reachability storage pra-SLA yang dibuka eksekusi itu |
| 0,85 × Q_DA | sebagian, kecil | crash/eskalasi brick (kelas S5 brutal66) adalah kegagalan 0,85 sekaligus severity di Q_DA/H; Q_DA placeholder severity (brutal66) membuat tumpang tindih ini tak terkuantifikasi |
| 0,90 × g | **korelasi laten, bukan kondisional bersih** | era build unit yang sama menentukan signer (g) dan kesamaan build DA (0,90). 0,90 tidak pernah didefinisikan kondisional pada lolos signer; mengalikan dua marginal atas variabel laten yang sama bukan P(g ∧ build). Arah bias: unit era acuan ⇒ keduanya lolos bersama, unit lebih baru ⇒ keduanya gagal bersama — produk marginal meremehkan massa gabungan era-cocok |
| 0,90 × p(QMU)/p(sesi) | korelasi laten | build menentukan kode recv/chunk/dispatcher yang perilakunya dihargai p(QMU)/p(sesi); panel27 mempartisi build dari sesi secara deklarasi, bukan pengukuran |
| 0,90 × S_DA/Q_DA | korelasi laten | generasi yang sama menentukan stack storage (S_DA) dan kecocokan image (Q_DA D9/G1 brutal67). Tiga faktor menghargai ketidakpastian generasi yang sama dari tiga sisi |
| g × p(QMU)/p(sesi) | bersih secara definisi | signer vs perilaku HW/sesi, event beda tahap |
| floor × apa pun | bukan dobel, tapi menyembunyikan | floor menyerap gerak kecil semua faktor B|DA1 (§5); Δ0 beruntun panel31–65 sebagian artefak floor, bukan bukti faktor diam |

Inti cacatnya sama seperti Q_DA (brutal66) dan S_DA
(brutal65): faktor residu tanpa daftar event tidak bisa
diaudit dobelnya. Bedanya, g punya campuran tertulis
sehingga korelasi latennya dengan 0,90 bisa ditunjuk
persis; 0,85 tidak punya apa-apa untuk ditunjuk.

## 4. Cacat sambungan B–S_DA (temuan utama)

Urutan sejarahnya menentukan:

1. Panel11: S_DA = 0,09 untuk "kontrol-di-DA1" generik
   B|DA1 5–10%, alasan warisan/state tak terbukti.
2. Panel24: B|DA1 naik ke 20% karena kontrol **wrap**
   (fetch cache-clean hasil timpa = aliran kontrol di
   konteks DA1, brutal8 §1/§4, brutal24-A). S_DA
   ditahan Δ0 dengan alasan C6 "fetch bersih sudah di
   kontrol bersih, naikkan S/Q = dobel" — alasan itu
   terbalik: fetch bersih adalah persis peristiwa yang
   membuat reachability storage berhenti jadi gerbang
   izin dan jadi soal alamat+argumen (brutal64 §3 butir
   3, brutal65 §3: blkdev tervtable terinit sebelum
   dispatcher, BSS/stack belum tertimpa pada chunk
   kontrol). Kondisional S_DA pada kontrol wrap tidak
   pernah diturunkan ulang.
3. Brutal65 membuktikan mekanisme storage lengkap+
   terinit di DA1/DA2 dan reachability host pra-SLA
   nol, lalu panel65 mengunci garpu (a) kontrol =
   boot_to/DA2 (S_DA Δ0 + bendera turun) dan garpu (b)
   PC arbitrer = label tanpa massa. Tapi garpu (b)
   bukan hipotesis baru: **itulah definisi asal B sejak
   panel24** — p(QMU) hanya ada di produk karena wrap
   menulis ke gap/BootROM; jalur boot_to normal ke DA2
   tidak membutuhkan QMU gap sama sekali. Panel65
   memperlakukan definisi asal sebagai garpu alternatif
   dan label baru sebagai definisi berlaku, tanpa panel
   mana pun memutuskan perubahan definisi itu.

Akibatnya dua bacaan, keduanya tidak koheren:

- **Garpu asal (wrap)**: B = 0,14025 menghargai
  eksekusi DA1; S_DA = 0,09 lalu menghukum lagi
  ketiadaan pintu host pra-SLA yang eksekusi itu
  bypass. Produk B·S_DA meremehkan suku DA dengan
  faktor yang tidak bisa dihitung offline (kondisional
  storage pada kontrol wrap belum pernah diturunkan;
  brutal65: cenderung mendekati kelas p(link UFS),
  bukan 0,09). Ini dobel-penalti, bukan dobel-kredit.
- **Garpu label baru (boot_to/DA2)**: B menghargai
  wrap (p(QMU) × 0,85 × 0,90) untuk peristiwa yang
  tidak membutuhkannya, dan gerbang SLA — satu-satunya
  gerbang handler tulis DA2 (brutal65 §4) — tidak
  dihargai di B maupun dinyatakan sebagai isi S_DA
  secara eksplisit sampai panel65. B sebagai "kontrol"
  di garpu ini melebih-lebihkan dan S_DA menanggung
  SLA diam-diam.

Audit ini tidak memilih garpu dan tidak menggeser
titik: memilih garpu asal menuntut S_DA diturunkan
ulang dari nol bersama 0,85 (panel65 syarat yang sama,
arah berlawanan); memilih garpu label baru menuntut
B|DA1 diturunkan ulang tanpa p(QMU)/wrap dan SLA
dihargai eksplisit. Keduanya keputusan panel dengan
penurunan bersama, bukan Δ audit. Yang wajib dicatat
sekarang: **label B di ledger ("kontrol tercapai lewat
jalur DA", brutal64) menyembunyikan pergeseran definisi
panel24→panel65; B·S_DA·Q_DA bukan rantai kondisional
bersih sampai garpu diputuskan dan diturunkan bersama.**

## 5. Aritmetika eksak (Decimal) dan sensitivitas diagnostik

Baseline: produk 25,1685% → floor 25%, B = 0,14025,
E = 0,0045841, **U = 0,6176377227799%**. Δ audit:
**0,00pp eksak** (tidak ada titik digeser).

Diagnostik di bawah **bukan usulan geser** — menunjukkan
harga tiap cacat bila panel kelak menurunkan ulang:

- Tanpa floor (produk mentah 0,251685): B = 0,141195285,
  U = 0,6206955470169%, Δ = **+0,0030578242370pp**.
  Floor meremehkan B sebesar 0,67% relatif; kecil, tapi
  murni konvensi.
- Floor = fungsi tangga: turunan lokal semua faktor
  B|DA1 terhadap U adalah **nol** sampai produk
  menyeberang persen bulat. Margin kini: produk boleh
  turun ×0,993305 (0,85→0,844309, 0,90→0,893975,
  p(sesi)→0,933707, p(QMU)→0,347657) sebelum floor 24,
  dan harus naik ×1,033037 (0,85→0,878082,
  0,90→0,929734) sebelum floor 26. Asimetri ini
  (panel49 mencatatnya untuk p(sesi)) berarti Δ0
  beruntun tidak membuktikan faktor-faktor itu stabil.
- g di luar floor, linear: dU/dg = 0,8087043159pp per
  satuan g. g = 0,36 → U 0,4550881552840%; g = 0,73 →
  U 0,7543087521670%; g = 1 → U 0,9726589174600%
  (plafon brutal64); g = 0 → U 0,1639546015600%.
- Endpoint rentang warisan panel24 (floor dihitung
  ulang): 0,85 = 0,65 → U 0,5087537736871%;
  0,85 = 0,95 → U 0,6720796973263%; 0,90 = 0,75 →
  U 0,5269010985359%; 0,90 = 0,98 → U 0,6539323724775%;
  keduanya rendah → 0,4543117991407%; keduanya tinggi
  → 0,7083743470239%. Rentang diagnostik ini bukan
  rentang U sah (endpoint judgment, korelasi laten
  §3 diabaikan).
- Plafon faktor sempurna (floor ulang): 0,85 = 1 →
  U 0,6902270221751%; 0,90 = 1 → U 0,6539323724775%;
  keduanya 1 → U 0,7446689967215%. Bahkan menghapus
  kedua placeholder seluruhnya tidak menyentuh vonis
  60% (brutal64: B = 1 pun U 3,40%).

## 6. Apa yang bisa menggerakkan tiap titik secara sah

- **g**: identitas build unit / identitas DA sesi
  berbayar / oracle signer pasca-Feb-2025 (panel52/62)
  — semuanya lapangan atau mirror yang belum ada.
  Offline hunt DA bernama bisa menutup cabang
  kondisional (g|S3), bobot S3 tetap tanpa denominator.
  Titik tidak bisa digeser offline.
- **0,85**: pertama-tama daftar event tertulis yang
  mempartisinya dari p(QMU)/p(sesi)/S_DA/Q_DA (audit
  definisi, bisa offline, Δ0). Sesudah itu sisa
  event-nya dinamika fetch/DMA HW — donor segenerasi
  saja yang memutuskan; bedah kode berikutnya hanya
  menaikkan kelas bukti, seperti panel61 untuk A.
- **0,90**: peta kandidat DA lolos-signer vs generasi
  pasangan (panel52 #2) + inventaris build DA bisa
  menutup cabang identitas; massa tetap butuh
  distribusi build unit (lapangan) atau identitas DA
  sesi. Korelasi laten dengan g menuntut keduanya
  diturunkan sebagai campuran era bersama, bukan dua
  marginal dikalikan.
- **Floor**: keputusan konvensi panel. Rekomendasi
  audit: pertahankan selama titik lain placeholder
  (mengganti ke produk mentah memberi presisi semu
  +0,00306pp), tapi labeli "konvensi truncasi", bukan
  bagian dari probabilitas.
- **Sambungan B–S_DA (§4)**: satu-satunya penurunan
  ulang yang bernilai besar, dan wajib bersama:
  panel memutuskan garpu definisi B secara eksplisit
  (wrap asal vs boot_to/DA2), lalu menurunkan ulang
  0,85 + S_DA (+ SLA bila garpu label baru) sebagai
  satu rantai kondisional. Menggeser S_DA sendirian
  (panel65) atau B sendirian sama-sama dobel.

## 7. Rekomendasi label ledger

1. "0,85 p(kontrol|lolos) — placeholder judgment
   panel24, tanpa daftar event, rentang warisan
   [0,65–0,95] bukan CI; partisi vs p(QMU)/p(sesi)
   belum pernah ditulis."
2. "0,90 p(build) — placeholder judgment panel24,
   rentang warisan [0,75–0,98] bukan CI; berkorelasi
   laten era-build dengan g/S_DA/Q_DA, bukan kondisional
   bersih."
3. "g 0,561 — campuran skenario judgment panel12/13/21,
   bobot tanpa denominator; rentang [0,36–0,73]
   envelope judgment. LR odds 0,85 ≠ faktor 0,85."
4. "floor 25% — konvensi truncasi persen bulat
   panel24/27; produk mentah 25,1685%."
5. "B — definisi bergeser panel24 (kontrol wrap) →
   panel65 (boot_to/DA2) tanpa keputusan panel; garpu
   belum diputuskan, B·S_DA belum rantai kondisional
   bersih."

**Vonis akhir brutal68: 0,85 dan 0,90 adalah placeholder
judgment beku panel24 sekelas Q_DA — 0,85 tanpa daftar
event sehingga dobelnya vs p(QMU)/p(sesi) tak bisa
dibuktikan tidak ada, 0,90 berkorelasi laten era-build
dengan g/S_DA/Q_DA sehingga produknya bukan rantai
kondisional bersih; g placeholder terdekomposisi tanpa
denominator bobot skenario; floor 0,25 konvensi truncasi
(efek −0,00306pp vs produk mentah, turunan lokal nol).
Temuan utama: definisi B bergeser diam-diam dari kontrol
wrap panel24 (eksekusi DA1) ke boot_to/DA2 panel65,
membuat B·S_DA dobel-penalti di garpu asal dan
salah-harga wrap+SLA di garpu label baru — penurunan
ulang wajib bersama dan keputusan garpu eksplisit,
bukan geser satu faktor. ΔU eksak 0,00pp, U tetap
0,6176377227799%, B tetap 0,14025. Keyakinan tinggi
pada genealogi/definisi (teks panel dikutip); keyakinan
sedang pada arah bias korelasi laten (struktur era,
bukan data).**
