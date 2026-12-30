# Brutal71 — Ledger jujur: sintesis brutal64–70, opsi pembukuan untuk panel — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/flash/kirim/
beli/login. Bahan hanya tujuh berkas yang dibaca asli run
ini: `brutal64-penentu60.md`, `brutal65-jembatan-sda.md`,
`brutal66-rubrik-qda.md`, `brutal67-rubrik-skor.md`,
`brutal68-audit-b.md`, `brutal69-sda-garpu-b.md`,
`brutal70-audit-non-da.md`. Ini sintesis audit, bukan
panel: **tidak ada titik baru yang diadopsi, tidak ada
Δ yang diklaim.** Aritmetika dihitung ulang Decimal.
Genealogi di bawah adalah genealogi sebagaimana
dilaporkan tujuh berkas itu; faktor yang asal-usulnya
tidak dirinci di sana ditandai begitu, bukan dilengkapi
dari ingatan.

Rumus buku kini (brutal64 §1):

```
A = 0,0005
B = g × floor[p(QMU) × p(sesi) × 0,85 × 0,90]
  = 0,561 × floor[0,35 × 0,94 × 0,85 × 0,90 = 0,251685]
  = 0,561 × 0,25 = 0,14025
E = A·S_pre·Q_pre + B·S_DA·Q_DA
  = 0,0005·0,20·0,40 + 0,14025·0,09·0,36
  = 0,00004 + 0,0045441 = 0,0045841
U = 1-(1-E)(1-L)(1-R),  L = 0,0013, R = 0,0003
  = 0,6176377227799%
```

Catatan ruang lingkup: `S_pre=0,20`/`Q_pre=0,40` tidak
masuk daftar faktor tugas ini, tapi suku A tidak bisa
dibaca tanpanya. Statusnya menurut brutal70: beku dari
rezim A lama, kondisionalnya pada residual HW A kini
tidak pernah diturunkan ulang, partisi event-nya vs `q`
di dalam A tidak pernah ditulis. Dampak kini 0,004pp.

## Vonis ringkas

**Tidak satu pun titik faktor di U adalah probabilitas
terukur berdenominator.** Satu-satunya sub-titik
berdenominator nyata di tujuh berkas adalah `L_ota=0`
(nol full OTA publik terindeks, 10/10 incremental —
brutal70). Sisanya placeholder judgment (sebagian
terstruktur/terdekomposisi, sebagian tanpa daftar
event) dan satu konvensi truncasi (floor). Di atas itu,
rantainya sendiri tidak koheren: definisi B bergeser
dari kontrol wrap/eksekusi DA1 (asal) ke boot_to/DA2
(label baru) tanpa keputusan panel, sehingga `B·S_DA`
dobel-penalti di garpu asal dan salah-harga wrap+SLA di
garpu label baru (brutal68 §4, brutal69). Karena itu
tiga opsi pembukuan di §3 bukan tiga angka saingan:
opsi 1 satu-satunya yang punya titik (warisan, Δ0),
opsi 2 dan 3 hanya teridentifikasi sebagai
rumus/batas/sensitivitas sampai panel memutuskan garpu
dan menurunkan ulang faktor yang terkait bersama-sama.
**Di ketiga opsi, jarak ke 60% adalah jurang struktur,
bukan gap kalibrasi** (brutal64): bahkan batas atas
paling longgar tiap opsi berhenti di 1,98% (opsi 2,
kondisional), 5,20% (opsi 3, `S_b=1`), dan 0,62%
(opsi 1).

## 1. Tabel faktor

Status: **sah** = titik terukur/berdenominator untuk
event yang dinyatakan; **placeholder** = judgment beku
untuk kontinuitas, bukan posterior; **konvensi** =
aturan pembukuan, bukan probabilitas. "Diskriminator
lapangan termurah" = fakta lapangan tunggal termurah
yang meruntuhkan/memisahkan faktor itu menurut tujuh
berkas; menyebutnya bukan izin menjalankannya.

| Faktor (titik buku) | Status | Denominator? | Korelasi laten / dobel | Diskriminator lapangan termurah |
|---|---|---|---|---|
| `A = 0,0005` kontrol pra-DA/TXWIN [0,01–0,30]% | placeholder orde-besaran terdekomposisi `p(H)×q` (panel23 via brutal70); mekanisme kode tertutup, sisa residual HW | tidak; perilaku HW tak teruji, rentang bukan propagasi interval | `q` tak terpartisi vs `S_pre/Q_pre`; overlap `A∩B` di E tanpa suku koreksi (≤0,00056pp); korelasi keadaan unit dengan L/R, union mengandaikan independen | uji HW count/FIFO/DMA donor segenerasi, atau datasheet yang menutup cabang count biner (brutal70 §5); bedah/emulasi kode berikutnya Δ0 |
| `g = 0,561` P(min. satu kandidat DA1 lolos signer) [0,36–0,73] | placeholder **terdekomposisi** campuran skenario era unit; cabang bisa runtuh biner, bobotnya judgment | tidak; tak ada distribusi build/tanggal unit | **korelasi laten era-build dengan 0,90** (variabel laten sama, dua marginal dikalikan), juga ke S_DA/Q_DA lewat generasi; bersih vs p(QMU)/p(sesi) secara definisi. LR odds 0,85 di g ≠ faktor 0,85 di B | identitas build unit / identitas DA sesi yang sudah terjadi / oracle signer pasca-Feb-2025 (brutal64/68); artefak sesi yang sudah ada dulu, bukan sesi baru |
| `p(QMU) = 0,35` [0,20–0,52] | placeholder; digeser berulang atas alasan mekanisme (brutal68), genealogi rinci tidak ada di tujuh berkas | tidak ditunjukkan di tujuh berkas | partisi event vs 0,85 tak bisa dibuktikan tidak dobel (pemulihan sesudah actual parsial, chunk/flag/fetch bisa dihitung dua kali); korelasi laten build dengan 0,90 | log donor segenerasi (brutal64 penentu #6); offline hanya audit siapa siapkan clock/reset |
| `p(sesi) = 0,94` [0,88–0,98] | placeholder dekat plafon; `p(sesi)=1` pun hanya U 0,6358% (brutal64) | tidak ditunjukkan di tujuh berkas | partisi vs 0,85 tak bisa dibuktikan tidak dobel (cache/transport/init muncul di alasan keduanya); korelasi laten build dengan 0,90; anti-dobel severity sesi vs Q/H wajib dijaga (brutal66) | transkrip/log satu sesi bertahap persis (sync → platform_init → dispatcher → tahap gagal); tanpa tahap persis, kegagalan sesi tak bisa dipilah dari 0,85 |
| `0,85` p(kontrol\|lolos) [0,65–0,95] warisan | placeholder **tanpa daftar event**, beku sejak panel24; residu pengisi agar produk mendarat di rentang judgment 15–30%, arah derivasi terbalik (brutal68 §1) | tidak | dobel vs p(QMU)/p(sesi) tak bisa dibuktikan tidak; **dobel-penalti vs S_DA di garpu asal**; sebagian tumpang tindih severity S5 vs Q_DA/H; label "lolos" ambigu (signer vs QMU+sesi) | tidak ada diskriminator lapangan yang bermakna sebelum daftar event tertulis mempartisinya (kerja definisi offline, Δ0); sesudah itu sisa dinamika fetch/DMA hanya donor segenerasi yang memutuskan (brutal68 §6) |
| `0,90` p(build) [0,75–0,98] warisan | placeholder beku sejak panel24; peta build acuan berlaku untuk unit/sesi | tidak; tak ada katalog distribusi build | **korelasi laten era-build dengan g**, p(QMU)/p(sesi), S_DA, Q_DA (generasi sama dihargai dari banyak sisi); bukan kondisional bersih pada lolos signer | identitas/hash build DA sesi vs acuan — fakta yang sama yang menggerakkan g dan R; inventaris DA offline hanya menutup cabang, bukan massa |
| `floor 0,25` atas produk 0,251685 | **konvensi** truncasi persen bulat (panel24/27 via brutal68), bukan event/probabilitas | tidak relevan | bukan dobel, tapi menyembunyikan gerak: turunan lokal semua faktor B\|DA1 terhadap U nol sampai produk menyeberang persen bulat; Δ0 beruntun sebagian artefak floor. Efek kini −0,00306pp vs produk mentah | tidak ada — keputusan konvensi panel; rekomendasi brutal68 pertahankan selama titik lain placeholder, labeli truncasi |
| `S_DA = 0,09` | placeholder yang **justifikasinya sudah diganti dua kali**: panel11 warisan/state preloader (tertutup salah lapis, brutal65) → panel65 reachability pra-SLA garpu (a). Di garpu asal (b) angka ini dobel-penalti dan tidak defensible sebagai kondisional (brutal69); rentang asal 0,04–0,15 mati di kedua garpu | tidak di garpu mana pun; residu garpu (b) = WP/device/integritas-state tanpa frekuensi | vs 0,85 (partisi state/buffer belum ditulis), vs 0,90/g/Q_DA (era-build/generasi), vs Q_DA bila kata "berguna" tidak dibuang dari definisi S (brutal66) | bergantung garpu: (a) tahap persis sesi yang membuktikan registry tulis DA2 terbuka/SLA lolos; (b) bukti tulis+readback sesudah kontrol tercapai + keadaan WP unit. Tanpa pilihan garpu, diskriminatornya sendiri tak terdefinisi |
| `Q_DA = 0,36` | placeholder judgment warisan panel12 (diskon rasio 0,90 dari Q_pre tanpa mekanisme); **tidak sah sebagai probabilitas terukur maupun severity** di dalam produk (brutal66); q_i per skenario kini berjangkar rubrik G1–G5/inventaris V612 Base (brutal67), w_i tetap terbuka | tidak; w_i distribusi penyebab/generasi/varian unit nol informasi offline | severity otonom (clear-WP 3+3, configure-LU maks4, WP persisten) terjadi di luar gerbang B·S — milik ledger H, bukan Q; korelasi generasi dengan g/0,90/S_DA (D9/G1); sebagian vs 0,85 (S5) dan L_unlock | generasi/varian unit + keadaan misc/GPT/seccfg/RPMB terbaca + tahap gagal persis (brutal67 §5); titik populasi tetap butuh denominator distribusi skenario/hasil, satu unit hanya membuka w sebagian |
| `L = 0,0013` [0,02–0,40]% jalur sah LK/recovery | jumlah placeholder: `L_slot 0,10%` (0,02×0,10×0,50, prior keadaan partisi) + `L_unlock 0,03%` (tanpa dekomposisi) + **`L_ota 0` sah berdenominator publik terindeks** (10/10 incremental; bukan nol mutlak) | hanya L_ota; slot/unlock tidak; rentang bukan propagasi faktor | aditif bukan union bersyarat LK (slot+unlock berbagi gerbang LK, unlock menelan slot); korelasi laten kerusakan+generasi dengan E; L_unlock vs Q_DA sebagian; tersirat P(unbrick\|LK)=6,5% tak pernah dinyatakan, rentang atas menyiratkan 20% | satu boot LK terencana: enumerasi fastboot LK + getvar product (bukan OBTSAF), urutan baca brutal70 §5 — diskriminator biner gerbang LK; mekanisme fastboot/dump/set_active kondisional LK sudah terbukti kode, yang rendah prior keadaannya |
| `R = 0,0003` [0–0,15]% replay EMSG capture seunit | placeholder judgment P(capture sah seunit ada+utuh) panel11; mekanisme replay tuntas di kode (brutal26 via brutal70), kondisional sesudah capture tidak terdekomposisi | tidak; capture belum diketahui ada/tidak | **korelasi terkuat tersembunyi vs g/B**: capture membuktikan DA1 lolos signer + DA2 jalan, jadi R dan g bergerak bersama; R tanpa S/Q sendiri (mengandaikan tulis+hasil ≈1 atau terlipat, tak dinyatakan); overlap hasil dengan A | tiga fakta sesi yang sudah terjadi: capture ada/tidak+utuh, tahap gagal persis, identitas DA (brutal70 §5) — meruntuhkan R biner sekaligus menggerakkan g/B/0,90, wajib dinilai bersama |

Bacaan jujur tabel ini: yang "sah" di ledger bukan
titik-titiknya, melainkan (i) mekanisme yang terbukti
di kode (stack storage DA1/DA2 terinit+tervtable,
reachability pra-SLA nol, gerbang SLA registry DA2,
fastboot/dump/set_active kondisional LK, mekanisme
replay EMSG, inventaris image V612 Base + write-set W*),
(ii) `L_ota=0` publik terindeks, dan (iii) aritmetika
kondisionalnya. Titik-titiknya adalah harga judgment
atas keadaan satu unit anonim yang tidak terbaca
offline (brutal70 §1: prior epistemik satu unit, bukan
frekuensi populasi, bukan peluang per percobaan).
Rentang-rentang warisan adalah envelope judgment,
bukan CI, dan tidak boleh dipropagasi seolah interval
kepercayaan bersama.

## 2. Korelasi laten: peta ringkas

Empat gugus, urut dampak ke koherensi rantai:

1. **Sambungan B–S_DA (garpu definisi).** Cacat
   terbesar bukan numerik tapi definisional: faktor B
   (p(QMU), 0,85) menghargai kontrol wrap/eksekusi
   DA1, S_DA=0,09 menghargai ketiadaan pintu host
   pra-SLA. Di garpu asal itu dobel-penalti; di garpu
   label baru B menghargai wrap yang tak dibutuhkan
   boot_to dan SLA tak dihargai eksplisit di B
   (brutal68 §4). Tak ada perbaikan satu faktor.
2. **Era-build/generasi unit** menggerakkan g, 0,90,
   p(QMU)/p(sesi) (kode yang perilakunya dihargai),
   S_DA (stack storage), Q_DA (kecocokan image D9/G1)
   bersama-sama. Mengalikan marginal-marginalnya
   bukan P(gabungan); arah bias g×0,90: produk
   marginal meremehkan massa gabungan era-cocok
   (brutal68 §3). Penurunan bersama wajib berbentuk
   campuran era, bukan lima marginal.
3. **Residu tanpa daftar event** (0,85, q di A,
   L_unlock, kondisional R, severity di Q_DA lama):
   dobelnya tak bisa dibuktikan tidak ada karena
   isinya tak pernah ditulis. Ini kelas cacat yang
   sama di brutal66/68/70.
4. **Keadaan unit yang sama** (kerusakan partisi,
   sesi yang sudah terjadi) menggerakkan L, R, g/B,
   Q_DA bersama; union `1-(1-E)(1-L)(1-R)` dan jumlah
   aditif L mengandaikan independensi/partisi yang
   tidak terbukti. Bukti lapangan apa pun (LK hidup,
   capture ada, identitas DA) wajib menggerakkan
   semua faktor terkait sekaligus, bukan satu-satu.

Floor menutupi semua ini sebagian: selama produk
B|DA1 tidak menyeberang persen bulat, gerak faktor
di dalamnya tak terlihat di U sama sekali (brutal68 §5).

## 3. Tiga opsi pembukuan untuk panel berikutnya

Di semua opsi, "U eksak" berarti eksak sebagai
aritmetika kondisional pada placeholder yang ditahan;
tidak satu pun opsi membuat U teridentifikasi sebagai
probabilitas empiris, karena A/Q_DA/L/R (dan g/0,90)
tetap placeholder tanpa denominator di ketiganya.
Yang berbeda antar opsi adalah koherensi definisi dan
faktor mana yang dinyatakan tak teridentifikasi.

### Opsi 1 — Buku kini, Δ0 (kontinuitas)

Pertahankan semua titik dan label apa adanya, dengan
label kejujuran brutal66–70 ditempel (placeholder,
konvensi floor, garpu belum diputuskan).

```
U = 0,6176377227799%   Δ = 0,00pp eksak
```

- Teridentifikasi: aritmetika; mekanisme di balik
  label; L_ota=0 publik.
- Tak teridentifikasi: setiap titik sebagai
  probabilitas; koherensi B·S_DA (garpu menggantung).
- Jarak ke 60%: **59,382pp**. Produk B·S_DA·Q_DA
  kini 0,0045441, perlu ≥0,5993191 — **131,89×** di
  bawah perlu; B, S_DA, Q_DA ketiganya wajib >0,5993
  serentak (brutal64), kini 0,14025/0,09/0,36.
  Satu faktor sempurna pun plafonnya B=1→3,40%,
  S_DA=1→5,20%, Q_DA=1→1,42%, A=1→8,60%.
- Harga opsi ini: angka tunggal yang bisa dikutip,
  dibayar dengan rantai yang diketahui tidak koheren.
  Sah hanya sebagai buku kontinuitas berlabel, bukan
  sebagai posterior.

### Opsi 2 — Garpu-a konsisten (B diturun ulang)

Kunci definisi kontrol B = jalur boot_to/DA2 (label
panel65), buang harga wrap dari B: p(QMU) dan 0,85
keluar dari B|DA1, SLA dihargai eksplisit satu tempat
— di S_DA=0,09 sebagai harga reachability/registrasi
(brutal69 §5.3(iii)), atau dipindah ke B dengan S_DA
diturun ulang juga. Panel wajib memilih penempatan
SLA itu; tujuh berkas tidak memutuskannya.

Dengan penempatan SLA di S_DA dan placeholder lain
ditahan (g, S_DA, Q_DA, A, L, R):

```
B_a = g × x,   x = P(sesi boot_to/DA2 tercapai | signer lolos)
U(B_a) = 0,16395460156% + 3,2348172636 · B_a   (pp, B_a satuan)
x tak teridentifikasi dari tujuh berkas ⇒ B_a ∈ [0, 0,561]
U ∈ [0,16395460156%, 1,9786870864396%]   (batas, bukan titik)
```

- Teridentifikasi: rumus dan batas kondisional di
  atas; bahwa B lama 0,14025 tidak boleh dipakai di
  garpu ini (ia harga wrap).
- **Tak teridentifikasi: x** (tak ada titik/rentang
  sesi boot_to di tujuh berkas), dan karenanya titik
  U. Mengisi x dari p(sesi)/0,90 lama = memakai
  residu wrap dengan label baru, tidak sah tanpa
  daftar event baru. Bila SLA dipindah ke B, S_a ikut
  tak teridentifikasi dan batas di atas tidak berlaku;
  batas absolut paling longgar garpu ini (B_a=g,
  S_a=1, Q ditahan) U=20,327648878% — tetap bukan
  titik, hanya plafon aljabar.
- Jarak ke 60%: bahkan ujung atas batas kondisional
  1,98% berjarak **58,02pp**; B_a=1 absolut pun
  U=3,39877186516% (jarak 56,60pp). Dengan S_DA/Q_DA
  ditahan, perlu B_a=18,4975 — mustahil; produk perlu
  32,97× di atas produk maksimum garpu ini
  (B_a=g). Garpu-a memperbaiki koherensi, tidak
  mendekatkan 60%.

### Opsi 3 — Garpu-b asal (S_b sensitivitas, 0,85 daftar event)

Kunci definisi asal B = kontrol bersih wrap/eksekusi
konteks DA1 (panel24), pertahankan B=0,14025
**kondisional** pada daftar event 0,85 yang wajib
ditulis dan dipartisi vs p(QMU)/p(sesi)/S_b (khususnya:
"kontrol bersih" termasuk integritas stack/BSS/cache/
buffer, atau hanya PC — brutal69 gerbang 10). S_DA
diganti S_b = P(storage tertulis berguna | kontrol
eksekusi DA1): struktural terbuka, kelas mendekati 1
dikurangi residu WP/device/state, **numerik tak
teridentifikasi** (brutal69 §3). Maka U dilaporkan
sebagai sensitivitas, bukan titik:

```
U(S_b) = 0,16395460156% + 5,04092356911 · S_b   (pp, S_b satuan)
       (B, Q_DA, A, L, R ditahan pada placeholder buku)
S_b = 0,50 → U = 2,6844163861150%
S_b = 0,70 → U = 3,6926010999370%
S_b = 0,80 → U = 4,1966934568480%
S_b = 0,90 → U = 4,7007858137590%
S_b = 0,95 → U = 4,9528319922145%
S_b = 1,00 → U = 5,2048781706700%   (plafon; S_b<1 struktural)
```

- Teridentifikasi: urutan S_b jauh di atas 0,09,
  batas S_b≤1 dan S_b<1 (residu WP/device nyata),
  tabel harga keputusan di atas.
- **Tak teridentifikasi: titik/rentang S_b**, dan B
  sendiri bila daftar event 0,85 menggeser partisi
  (tabel di atas kondisional B ditahan; menggeser
  S_b sendirian tanpa definisi ulang 0,85 tidak sah,
  brutal69 §5.3). Mengutip kelas p(link UFS) sebagai
  angka S_b juga tidak sah: link sudah terkondisi
  sukses sesi di kondisional ini.
- Jarak ke 60%: plafon S_b=1 berjarak **54,795pp**;
  dengan B/Q_DA ditahan perlu S_b=11,8701 — mustahil;
  produk perlu 11,87× di atas produk plafon garpu ini.
  B dan Q_DA tetap di bawah syarat perlu >0,5993
  masing-masing. Garpu-b adalah opsi paling koheren
  dengan faktor B yang ada dan menaikkan U beberapa
  pp sebagai sensitivitas, tapi vonis 60% tak tersentuh.

## 4. Yang wajib diputuskan panel (bukan audit ini)

1. **Garpu definisi B**: (a) boot_to/DA2 dengan B
   diturun ulang, atau (b) asal wrap/eksekusi DA1
   dengan S_b + daftar event 0,85. Diam = opsi 1
   dengan inkoherensi yang sudah diketahui.
2. **Penempatan SLA** bila garpu-a (di S_DA atau di B,
   satu tempat, eksplisit).
3. **Daftar event 0,85** dan partisinya, bila garpu-b
   (dan label "lolos" dikunci di garpu mana pun).
4. **Bentuk laporan U**: titik kontinuitas berlabel
   placeholder (opsi 1), batas kondisional (opsi 2),
   atau sensitivitas kondisional garpu (opsi 3) —
   ketiganya tidak boleh dikutip sebagai posterior.
5. Label pendamping yang sudah disepakati audit
   brutal66–70 dan tinggal dikunci: Q_DA placeholder
   + definisi kondisional B+S+W+I + ambang kelas hasil
   + ledger H terpisah; L sebagai union bersyarat LK
   dengan P(unbrick|LK) tersirat dinyatakan; R
   didekomposisi kondisional sesudah capture; floor
   dilabeli konvensi truncasi; campuran era-build
   untuk g×0,90×S_DA×Q_DA dinyatakan, bukan marginal
   dikalikan diam-diam.

Tidak ada keputusan di daftar ini yang bisa diambil
dari bukti offline tambahan di lapis yang sama:
mekanisme sudah tuntas di brutal65/67/69/70, yang
kurang adalah keputusan definisi panel dan fakta
keadaan unit/sesi di lapangan (identitas build/DA,
tahap gagal, capture, boot LK) — masing-masing
menggerakkan beberapa faktor sekaligus (§2 butir 4).

## 5. Kesimpulan jarak ke 60%

| Opsi | U yang teridentifikasi | Jarak ke 60% | Penghalang |
|---|---|---|---|
| 1 Buku kini Δ0 | 0,6176377227799% titik warisan | 59,382pp; produk 131,89× di bawah perlu | B, S_DA, Q_DA ketiganya <0,5993; rantai tak koheren |
| 2 Garpu-a, B turun ulang | rumus+batas [0,164%, 1,979%] kondisional; titik tak teridentifikasi (x) | ≥58,02pp di ujung atas batas; perlu B_a=18,50 mustahil pada S/Q ditahan | x tak ada datanya; S_DA/Q_DA tetap placeholder rendah |
| 3 Garpu-b asal, S_b sensitivitas | sensitivitas 2,68–5,20% untuk S_b 0,5–1; titik tak teridentifikasi (S_b, partisi 0,85) | ≥54,80pp di plafon S_b=1; perlu S_b=11,87 mustahil pada B/Q ditahan | B=0,14025 dan Q_DA=0,36 tetap <0,5993 |

**Vonis akhir brutal71: ledger U seluruhnya placeholder
judgment + satu konvensi truncasi, dengan satu-satunya
sub-titik berdenominator L_ota=0 publik terindeks;
mekanisme di baliknya sebagian besar terbukti, titik-
titiknya tidak, dan sambungan B–S_DA tidak koheren di
garpu mana pun sampai panel memutuskan definisi B.
Opsi 1 memberi U 0,6176377227799% Δ0 sebagai buku
kontinuitas berlabel jujur; opsi 2 (garpu-a) hanya
teridentifikasi sebagai U=0,16395460156%+3,2348172636·B_a
dengan B_a tak teridentifikasi, batas kondisional
[0,164%, 1,979%]; opsi 3 (garpu-b asal) hanya
teridentifikasi sebagai sensitivitas
U=0,16395460156%+5,04092356911·S_b, plafon 5,20487817067%
pada S_b=1, titik S_b tak teridentifikasi dan kondisional
daftar event 0,85. Tidak ada titik baru yang diadopsi
audit ini. Di ketiga opsi U≥60% mustahil dicapai dari
faktor yang teridentifikasi — jarak terdekat pun
54,80pp di plafon aljabar opsi 3 — karena syarat perlu
B, S_DA, Q_DA ketiganya >0,5993 serentak tidak dipenuhi
dan tidak bisa dipenuhi satu-dua faktor sendirian.
Keyakinan tinggi pada status/genealogi/aritmetika
(teks tujuh berkas + Decimal run ini); keyakinan sedang
pada arah bias korelasi laten (struktur, bukan data).**
