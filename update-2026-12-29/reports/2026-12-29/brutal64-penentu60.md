# Brutal64 — Audit ledger penentu 60%: produk B·S_DA·Q_DA — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/flash/kirim/
beli/login. Bahan: `brutal52-panel.md` (definisi+gerbang
produk), `brutal61-panel.md` (emulasi handler A, Δ0),
`brutal62-panel.md` (K2 Feb-2025 sumbu g, Δ0); asal-usul
S/Q ditelusur ke panel11–13/43/46/49 karena panel52 hanya
mengunci angka, bukan definisi rinci S_DA/Q_DA. Turunan
dihitung ulang Decimal. Ini audit ledger, bukan panel:
tidak ada suara baru, tidak ada Δ yang diklaim.

## Vonis

**U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0] tidak
bergerak oleh audit ini. Target U≥60% mustahil dicapai
dengan menaikkan satu faktor mana pun, bahkan dua faktor
sekaligus ke sempurna kecuali pasangan B+S (U 36,11% pun
belum cukup). Syarat perlu yang belum pernah ditulis
eksplisit di panel52/61/62: B>0,5993 DAN S_DA>0,5993 DAN
Q_DA>0,5993 — ketiganya sekaligus, karena faktor lain
≤1. Kini B=0,14025, S_DA=0,09, Q_DA=0,36: ketiganya di
bawah ambang itu. Sudut belum tertutup terkuat berikutnya
bukan A (plafon U 8,60%) dan bukan g (plafon U 0,97%),
melainkan S_DA: warisan/keterpanggilan rutin storage
resident dari konteks kontrol DA1 — satu-satunya faktor
yang (a) headroom log terbesar, (b) sensitivitas tertinggi,
(c) bisa runtuh biner (terbukti/tidak) dari biner yang
sudah di tangan, tanpa denominator lapangan.**

## 1. Definisi persis (panel52 + asal-usulnya)

Rumus dikunci panel43–52, dikutip panel52 apa adanya:

```
A      = kontrol pra-DA (TXWIN)                         = 0,0005
g      = P(min. satu kandidat DA1 lolos signer)         = 0,561
B|DA1  = p(QMU)×p(sesi)×0,85×0,90, titik floor produk   = 0,25
         [p(QMU)=0,35, p(sesi)=0,94, produk mentah 0,251685;
          0,85=p(kontrol|lolos), 0,90=p(build) — panel49]
B      = g×B|DA1                                        = 0,14025
K      = 1-(1-A)(1-B)                                   = 0,140679875
E      = A·S_pre·Q_pre + B·S_DA·Q_DA
U      = 1-(1-E)(1-L)(1-R),  L=0,0013, R=0,0003
S_pre=0,20 Q_pre=0,40 S_DA=0,09 Q_DA=0,36
E=0,0045841 (suku A 0,00004 + suku B 0,0045441)
U=0,006176377227799
```

- **B** = peluang kontrol tercapai lewat jalur DA (DA1
  lolos signer, sesi QMU jalan, kontrol+build jadi).
  Kontrol ≠ unbrick (panel52).
- **S_DA** = P(storage bisa ditulis berguna | kontrol B).
  Asal panel10–11: `E = kontrol×storage×repair`;
  S dipecah S_pre/S_DA di panel11 karena "rutin
  partition_write/blkdev resident di preloader (state init
  tak diketahui), kontrol-di-DA1 tidak mewarisi vtable/BSS
  preloader terbukti" dan "driver storage DA2 pasca-SLA
  tak relevan dan tak terbukti" untuk kontrol DA1 pra-SLA.
  Rentang asal panel11: S_DA ±0,04–0,15 (titik 0,09);
  S_pre lebih tinggi (0,20) karena rutin resident di
  konteksnya sendiri. **S_DA rendah bukan karena storage
  tak ada, tapi karena jembatan DA1→storage tak terbukti.**
- **Q_DA** = mutu/severity hasil rute DA sesudah sesi
  lolos (label panel43/49: "Q_DA = label mutu/severity
  jalur DA di E, bukan frekuensi sesi"). Isinya severity
  kondisional: layout/data berubah sesudah sesi lolos,
  clear-WP RPMB counter maks3+3 (panel46), risiko data —
  dicatat di Q, bukan dobel di p(sesi). Panel13: policy
  tak memotong Q; auth hidup hanya menutup jalur image
  editan yang tak pernah di dalam Q. **Panel46 mengakui
  Q_DA tak punya rubrik/skala** — 0,36 judgment tanpa
  dekomposisi terukur, beku sejak panel13.
- Kondisional 0,98 bukan penggerak, tidak dikalikan
  (panel49–52). Anti-dobel p(sesi) panel31+40–52 utuh.
- Panel61/62 tidak mengubah definisi apa pun: 61 murni
  gerbang A, 62 murni sumbu signer di dalam g; keduanya
  Δ0 dan menyatakan nol kontribusi ke B|DA1/S_DA/Q_DA.

Catatan audit: panel52 menulis "mutu/severity
S_DA·Q_DA baseline 0,0324" — label itu melebur dua hal
beda. S_DA adalah keterjangkauan storage (mekanisme),
Q_DA mutu hasil (severity). Meleburnya menyembunyikan
bahwa keduanya butuh bukti yang sama sekali berbeda.

## 2. Aritmetika penentu (Decimal, dihitung ulang)

```
E_min (L,R tetap)      = 1-0,40/((1-0,0013)(1-0,0003))
                       = 0,599359130859314
perlu B·S_DA·Q_DA      ≥ 0,599319130859314
kini                   = 0,0045441   (131,89× di bawah perlu)
```

Plafon satu faktor sempurna (faktor lain baseline):

| Faktor =1 | U plafon |
|---|---|
| B=1 | 3,39877186516% |
| S_DA=1 | 5,20487817067% |
| Q_DA=1 | 1,42418549384% |
| A=1 (panel61) | 8,60084724122% |
| g=1 → B=0,25 (panel62) | 0,97265891746% |

Plafon dua faktor sempurna: B=S=1 → U 36,10636864156%
(masih <60); B=Q=1 → 9,14955811156%; S=Q=1 →
14,16652007131%. **Tidak ada pasangan yang cukup;
ketiga faktor wajib naik bersama.**

Syarat perlu per faktor (dua lain =1): masing-masing
>0,599319130859314. Jarak kini: B perlu ×4,27, S_DA
×6,66, Q_DA ×1,66 — dan itu pun hanya bila dua lainnya
sempurna, yang mustahil untuk B (lihat §3).

Kombinasi perlu S_DA·Q_DA menurut B:

| B | perlu S_DA·Q_DA | bila S_DA=Q_DA |
|---|---|---|
| 0,14025 (kini) | 4,2732 — mustahil | — |
| 0,25 (g=1) | 2,3973 — mustahil | — |
| 0,50 | 1,1986 — mustahil | — |
| 0,70 | 0,8562 | 0,9253 |
| 0,90 | 0,6659 | 0,8160 |
| 1,00 | 0,5993 | 0,7742 |

Sensitivitas titik baseline (pp U per satuan faktor):
dU/dS_DA=5,0409 > dU/dB=3,2348 > dU/dQ_DA=1,2602.
Headroom log menuju perlu (ln131,89=4,882): S_DA maks
ln(1/0,09)=2,408 (49% kebutuhan), B ln(1/0,14025)=1,964
(40%), Q_DA ln(1/0,36)=1,022 (21%). Jumlah ketiganya
5,394 > 4,882 — secara aljabar cukup hanya bila ketiganya
mendekati sempurna serentak.

Uji kewajaran: bahkan titik optimistis jauh di luar
rentang ledger (B=0,35, S_DA=0,30, Q_DA=0,60) hanya
U=6,45%; (0,50/0,50/0,80) hanya 20,13%. Gap 60% bukan
gap kalibrasi — gap struktur.

## 3. Bukti offline apa yang bisa menaikkan tiap faktor

Aturan panel52–62 berlaku: mekanisme persis ≠ massa baru
tanpa frekuensi berdenominator; Δ sah hanya dari
denominator lapangan atau bukti rantai penuh yang
meruntuhkan ketidakpastian biner. Di bawah ini dibedakan
**bisa menggerakkan titik** vs **hanya kelas bukti**.

### B = g × p(QMU) × p(sesi) × 0,85 × 0,90 (floor)

- **g (0,561)**: penggerak sah = identitas build unit
  brick vs acuan + oracle signer pasca-Feb-2025 (panel62:
  rotasi mati s.d. 19 Feb 2025 lintas 3 model, sisa =
  build unit/pasca-Feb-2025 tanpa denominator distribusi
  tanggal). Offline murni hanya bisa: peta kandidat
  lolos-signer vs generasi pasangan (panel52 penentu #2),
  hunt DA pasca-Nov-2024 bernama + preloader oracle K2
  pasca-Feb-2025 bila mirror gratis muncul (#5). Itu
  menaikkan kelas bukti; titik g hanya sah bergerak bila
  massa S3 0,437 bisa dipilah — butuh tanggal build unit
  (lapangan) atau denominator distribusi build (tak ada).
  Plafon: g=1 → U 0,97%. **g bukan penentu.**
- **p(QMU) (0,35)**: diskriminator donor segenerasi
  (panel52 #6) — log donor, bukan bedah biner murni.
  Offline: audit siapa siapkan clock/reset HACC + daun
  custom HACC (panel52 #4 separuh) bisa meruntuhkan
  cabang "HACC tak pernah siap" secara biner bila urutan
  init terbukti di kode; tanpa itu Δ0 seperti panel52
  (ROM-info hanya resolusi peta keterjangkauan).
- **p(sesi) (0,94)**: sudah dekat plafon; p(sesi)=1 hanya
  U 0,6358% (panel52). Audit monitor thread/struct-escape
  DA2 + mekanisme gerbang DA-version (panel52 #4) =
  kelas bukti, bukan massa, selama anti-dobel utuh.
- **Plafon struktural B**: 0,85×0,90=0,765 mengunci
  B|DA1≤0,765 walau p(QMU)=p(sesi)=1; B>0,5993 menuntut
  g>0,783 dan p(QMU)×p(sesi)>0,783 serentak (kini 0,329;
  p(sesi)=0,94 ⇒ p(QMU)>0,834). Tak ada bukti offline
  yang pernah diajukan yang mendekati itu; B sempurna
  pun U 3,40%. **B tak bisa jadi penentu tunggal.**

### S_DA (0,09) — faktor paling bisa digerakkan offline

S_DA rendah karena satu pertanyaan biner belum terjawab
sejak panel11: **apakah kontrol di DA1 bisa memanggil
rutin storage resident preloader (partition_write/blkdev)
dengan state init yang sah, tanpa driver DA2 pasca-SLA?**
Bukti offline yang bisa meruntuhkannya (semua dari biner/
peta yang sudah di tangan, tanpa HP):

1. Call-graph + peta memori DA1: apakah alamat rutin
   storage/vtable preloader terjangkau dari konteks DA1,
   atau DA1 hidup di ruang terpisah tanpa warisan
   (panel11: "tidak mewarisi vtable/BSS terbukti" — kata
   kuncinya *terbukti*; ketiadaan bukti ≠ bukti ketiadaan).
2. Urutan init: apakah EMI/UFS/blkdev sudah di-init
   preloader sebelum DA1 jalan (state init "tak diketahui"
   panel11), dan apakah init itu bertahan/reset saat
   transisi ke DA1. Audit clock/reset HACC (panel52 #4)
   adalah separuh pertanyaan ini untuk QMU; separuh
   storage-nya belum pernah diajukan sebagai butir sendiri.
3. Struct-escape/monitor thread DA2 (panel52 #4): bila
   escape memberi kontrol arbitrer, keterpanggilan storage
   jadi soal alamat+argumen, bukan soal izin — tapi
   pemetaan anti-dobel wajib dikunci dulu: escape=kontrol
   masuk B (0,85), keterjangkauan storage spesifik masuk
   S_DA; bukti yang sama tak boleh menaikkan keduanya.
4. Emulasi level-handler untuk jalur storage (bukan
   TXWIN): panel61 membuktikan emulasi handler menaikkan
   kelas bukti tanpa massa; untuk S_DA emulasi yang
   mengeksekusi rantai DA1→storage dengan stub dinyatakan
   bisa meruntuhkan cabang mekanisme, menyisakan residual
   HW yang memang sudah dihargai di titik 0,09.

Bila (1)+(2) terbukti positif, S_DA sah meloncat keluar
rentang asal 0,04–0,15 — ini bukan Δ incremental tanpa
denominator, ini runtuhnya ketidakpastian yang menjadi
alasan titik rendah. Bila terbukti negatif, S_DA→~0 dan
seluruh jalur B mati jujur (U→±0,16% kelas g=0 panel52).
Dua arah sama-sama bernilai; inilah ciri penentu sejati.
Plafon tetap: S_DA=1 sendiri U 5,20%.

### Q_DA (0,36) — paling tak bisa digerakkan offline

- Q_DA = mutu hasil sesudah storage tertulis: apakah
  yang ditulis benar-benar menghidupkan unit (image tepat
  generasi, verify/policy, slot sehat, data/severity
  clear-WP/layout panel43/46). Separuh penentunya adalah
  **keadaan kerusakan unit brick itu sendiri** — tak
  terbaca offline; panel43 sudah memvonis P(pemicu unit)
  tak terhitung dari bukti offline.
- Offline hanya bisa: rubrik eksplisit Q_DA (panel46:
  tak punya rubrik — audit definisi, bukan massa),
  inventaris image generasi tepat yang tersedia, peta
  verify/policy per partisi. Itu menaikkan kejujuran
  label, bukan titik; menaikkan 0,36 tanpa denominator
  hasil = karangan menurut aturan panel52.
- Plafon: Q_DA=1 sendiri U 1,42%; headroom log terkecil
  (21%). **Q_DA bukan penentu; ia pengali terakhir.**

### A, L, R

A plafon U 8,60% (panel61), suku A di E hanya 0,004pp;
L/R perlu ±59,8% murni aljabar tanpa fakta (panel52).
Ketiganya tertutup sebagai penentu; jangan habiskan
putaran lagi di TXWIN/handler (panel61: emulasi berikutnya
tak menambah bukti tanpa model HW MUSB sesungguhnya).

## 4. Sudut belum tertutup terkuat berikutnya

**Audit jembatan DA1→storage (S_DA), menggabungkan butir
panel52 #4 yang selama ini terbelah**: monitor thread/
struct-escape DA2 + siapa siapkan clock/reset — dibaca
ulang sebagai satu pertanyaan: dari kontrol DA1, rutin
storage apa yang terjangkau, dengan state init apa, lewat
alamat/vtable apa. Alasan urutan ini mengalahkan urutan
panel52/61/62 (yang menaruh bukti lapangan sesi berbayar
#1 dan peta signer #2 di atas):

1. **Nilai**: S_DA sensitivitas tertinggi (5,04 pp/satuan)
   dan headroom log terbesar (49% kebutuhan). Bukti
   lapangan #1 panel52 menggerakkan terutama g — plafon
   U 0,97% walau g=1. Urutan lama mengoptimalkan faktor
   yang plafonnya paling rendah.
2. **Bisa ditutup offline**: biner/peta sudah di tangan;
   tak butuh HP, sesi berbayar, denominator, atau mirror
   yang belum muncul (banding g: butuh tanggal build unit;
   Q_DA: butuh keadaan unit; p(QMU): butuh donor).
3. **Biner**: hasil positif meruntuhkan alasan titik 0,09;
   hasil negatif membunuh jalur B secara jujur dan
   menghentikan putaran Δ0 berikutnya. Panel52–62 semua
   Δ0 karena menyentuh A/g/kelas-bukti; S_DA belum pernah
   disentuh langsung sejak panel11 membekukannya.
4. **Syarat anti-dobel dikunci sebelum bedah**: escape→B,
   keterjangkauan storage→S_DA, severity hasil→Q_DA,
   kegagalan sesi→p(sesi). Tanpa kunci ini bukti jembatan
   akan didobel seperti cacat panel43–46.

Urutan sesudahnya: (2) rubrik+dekomposisi Q_DA dan S_DA
tertulis (ledger beku sejak panel11/13 tanpa rubrik =
risiko stale; Δ0 beruntun menolak kenaikan, tak pernah
menerbitkan ulang titik dari nol); (3) peta signer/
generasi + hunt DA bernama panel52 #2/#5 (kelas bukti g);
(4) bukti lapangan sesi berbayar panel52 #1 — tetap
gerbang tiga fakta (capture? error persis? keadaan/PID
sesudah?) tapi sadar plafonnya g; (5) donor diskriminator
QMU; (6) dump BootROM persis bila muncul.

## 5. Kesimpulan jujur soal 60%

Dengan definisi ledger kini, U≥60% menuntut B, S_DA,
Q_DA ketiganya >0,60 serentak — B terhalang plafon
0,765×g×p(QMU)×p(sesi), S_DA tak terbukti jembatannya,
Q_DA bergantung keadaan unit tak terbaca. **Tak ada
bukti offline yang teridentifikasi yang bisa menaikkan
produk 131,89×; yang bisa dilakukan offline adalah
meruntuhkan satu ketidakpastian biner (S_DA) dan
merapikan rubrik (Q_DA), yang hasil terbaiknya pun
(S_DA=1) hanya U 5,20%.** Angka 60% hanya tercapai bila
definisi U diubah (mis. kondisional sesudah kontrol,
bukan peluang unbrick penuh) atau ada fakta lapangan
berdenominator yang belum ada — keduanya keputusan di
luar audit ini, bukan Δ yang boleh dikarang. Δ audit
ini: **0,00pp semua komponen, U tetap 0,62%.**
