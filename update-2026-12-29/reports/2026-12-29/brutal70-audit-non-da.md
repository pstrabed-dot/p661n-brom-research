# Brutal70 — Audit komponen non-DA di U: A/TXWIN, L, R/EMSG — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/flash/kirim/
beli/login. Bahan: brutal64 (produk B·S_DA·Q_DA, plafon A),
brutal68 (audit B, garpu definisi), brutal69 (S_DA garpu b);
asal-usul A/L/R ditelusur ke panel11–13/23/26/61 karena
brutal64 hanya mengunci angka; gerbang L dicek ke
brutal4/5/6/9/11/13/20 (LK), brutal10/11-full-ota/28
(recovery/OTA), brutal27 (dump), brutal37 (expdb),
brutal38 (seccfg), brutal39 (audit ledger 33–38).
Turunan dihitung ulang Decimal. Ini audit ledger, bukan
panel: tidak ada suara baru, tidak ada titik digeser.

## Vonis

**ΔU audit ini eksak 0,00pp. U tetap 0,6176377227799%.
A = 0,05%, L = 0,13% [0,02–0,40], R = 0,03% tidak
digeser — bukan karena ketiganya terukur, tapi karena
tidak satu pun punya denominator yang sah untuk diganti
angka lain offline.**

| Komponen | Kelas titik | Denominator? | Sumbangan ke U kini | Plafon =1 |
|---|---|---|---|---|
| A 0,05% [0,01–0,30] | judgment orde-besaran terdekomposisi p(H)×q (panel23) | tidak: perilaku HW tak teruji | 0,00399pp | U 8,6008472412199% (Δ+7,9832095184400pp) |
| L 0,13% [0,02–0,40] | jumlah judgment slot+unlock, ota=0 berdenominator publik | hanya L_ota (0/10 full); slot/unlock tidak | 0,12937pp | U 100% (Δ+99,3823622772201pp) — tautologi definisi |
| R 0,03% [0–0,15] | judgment keberadaan capture seunit (panel11) | tidak: capture belum diketahui ada/tidak | 0,02982pp | U 100% (Δ+99,3823622772201pp) — tautologi definisi |

Perbedaan kelas yang selama ini kabur di label "non-DA":
**A adalah peluang kontrol** (masuk U hanya lewat
A·S_pre·Q_pre = A·0,08), sedangkan **L dan R sudah
peluang unbrick utuh** (masuk union langsung). Plafon
L=R=1 karena itu bukan temuan mekanisme — itu definisi
union; yang informatif adalah plafon sub-gerbangnya (§4)
dan kebutuhan sendirian ke 60%: L perlu 59,8037%, R perlu
59,7635%, A perlu 743,5% (mustahil, plafonnya 8,60%).
L adalah sumbangan non-DA terbesar (±21% dari U kini),
dan satu-satunya yang sub-gerbangnya sebagian sudah
terbukti mekanismenya jauh di atas kesan titiknya (§3) —
tapi titiknya menghargai keadaan kerusakan unit yang
tidak terbaca offline, bukan mekanisme itu. Menggesernya
atas dasar mekanisme = dobel-hitung kelas yang sama
dengan cacat B–S_DA brutal68/69, arah berlawanan.

## 1. Definisi dan asal-usul persis

Rumus terkunci (brutal64 §1):

```
A = 0,0005   kontrol pra-DA (TXWIN)
E = A·S_pre·Q_pre + B·S_DA·Q_DA,  S_pre=0,20 Q_pre=0,40
L = 0,0013   jalur sah LK/recovery
R = 0,0003   replay EMSG capture seunit
U = 1-(1-E)(1-L)(1-R) = 0,006176377227799
```

Denominator bersama yang tidak pernah ditulis eksplisit:
ketiganya **prior epistemik atas satu unit brick anonim
ini** (keadaan kerusakan/build/capture-nya tak diketahui),
bukan frekuensi populasi unit dan bukan peluang per
percobaan yang diulang. A menghargai perilaku HW/build
unit ini, L keadaan partisi unit ini, R keberadaan
artefak sesi unit ini. Frekuensi berdenominator karena
itu tidak ada bahkan secara prinsip dari bedah offline;
yang bisa meruntuhkan titik hanya bukti keadaan unit
itu sendiri (lapangan) atau bukti mekanisme yang
menghapus cabang (biner). Ini sama kelasnya dengan
g/Q_DA/0,85 (brutal66/68), bukan lebih buruk — tapi
label ledger tidak pernah menyatakannya untuk A/L/R.

### A = 0,05% [0,01–0,30] — panel23, beku sejak itu

- Asal: A 1,8% [1–3] (panel11–22, judgment kontrol
  TXWIN) runtuh di panel23 sesudah brutal23 membuktikan
  akumulasi antar-paket tidak bertahan di kode acuan
  (konsumen reset offset tiap paket, bootstrap perantara
  tertutup, EP0 tertutup, nol IRQ vektor). Sisa A =
  mekanisme HW di luar kode terbaca, didominasi count
  paket oversized host-custom yang belum uji perangkat.
- Dekomposisi panel23: p(H) orde 0,3% [0,05–1,5%] ×
  q orde 0,15 [0,05–0,25] ≈ 0,045% → titik 0,05%.
  Hasil kali intervalnya 0,0025–0,375%, rentang resmi
  [0,01–0,30] adalah judgment menyempit di dalamnya,
  **bukan propagasi interval** (panel23 R3 mencatatnya).
  q sendiri tanpa basis empiris (koreksi C5 panel23:
  seccfg/flag tahap-2/residensi — residu rantai sesudah
  gerbang HW lolos).
- Panel61 (emulasi handler): Δ0; konfirmasi eksekusi
  menaikkan kelas bukti bootstrap, residual penentu
  (count HW/FIFO/IRQ/DMA/usb_init) persis yang di-stub
  dan sudah dihargai di 0,05%. Brutal39: bahan 33–38
  tidak menyentuh TXWIN; struct seccfg on-disk brutal38
  ≠ pointer struct RAM target rantai TXWIN — jangan
  campur objek.
- S_pre/Q_pre = 0,20/0,40 lahir panel11 saat A masih
  1,8% dan mekanisme yang dibayangkan akumulasi kode;
  sesudah A runtuh jadi residual HW (panel23) kondisional
  S_pre/Q_pre pada kontrol residual itu **tidak pernah
  diturunkan ulang** — pola basi yang sama dengan
  S_DA sesudah B berubah definisi (brutal68 §4), hanya
  dampaknya kecil karena suku A kini 0,004pp.

### L = 0,13% [0,02–0,40] — panel12/13, beku sejak itu

L = L_slot + L_ota + L_unlock (panel13), dengan:

- **L_slot = 0,10%** = P(LK tercapai) 0,02 ×
  P(slot lain sehat|LK) 0,10 × P(boot|set_active sehat)
  0,50 (panel12 sintesis; panel13 mengutipnya persis).
  Ketiga faktor judgment tanpa rentang per faktor;
  rentang L [0,02–0,40] bukan propagasi ketiganya.
  Panel12 sendiri menangkap kekeliruan satuan peserta
  (0,40×0,30 = 12%, bukan 0,12%) lalu memasang
  dekomposisi ini — asal-usulnya koreksi aritmetika
  atas judgment, bukan pengukuran.
- **L_ota = 0**: satu-satunya sub-titik berdenominator
  nyata di seluruh komponen non-DA. Recovery hanya
  menerima full OTA resmi bertanda tangan (incremental
  ditolak, brutal10/28); hunt brutal11: rantai OTA
  publik model ini 10 paket, **semuanya incremental,
  nol full terindeks**. Nol ini nol publik terindeks,
  bukan nol mutlak (kanal servis internal tak terbukti
  punya/memberi paket) — labelnya wajib begitu.
- **L_unlock = 0,03%**: tanpa dekomposisi di panel mana
  pun sejak panel12 (peserta DeepSeek slot0,12+unlock0,03,
  koordinator mempertahankannya). Isi yang bisa
  direkonstruksi: LK tercapai + unlock_allowed frp +
  auth unlock lolos + flash/boot sesudahnya berguna
  (brutal11 §6: flashing unlock hidup bersyarat
  frp+auth, destruktif erase+seccfg; tran_unlock mati
  locked). Tidak pernah ditulis apakah 0,03% sudah
  memuat P(LK tercapai) — lihat inkonsistensi §3.
- Ekor recovery/OTG + sisa adbd-recovery tidak pernah
  diberi massa di L/U/envelope (definisi terkunci
  panel32+; brutal28/30/34/39 menutup cabangnya untuk
  locked hijau). L karena itu bukan "semua jalur sah",
  hanya slot+ota+unlock.

### R = 0,03% [0–0,15] — panel11, beku sejak itu

- Definisi: replay EMSG capture **seunit** (panel23+:
  "R replay EMSG capture seunit"). Mekanisme menurut
  kode DA2 tuntas dienumerasi brutal26: blob sah untuk
  HRID[0:8] unit itu, tertangkap utuh, sesi DA2 belum
  ter-latch, modulus SLA sama (2023=2024 byte-identik,
  brutal22); random sesi/waktu/expiry/counter/model
  eksplisit bukan syarat. Syarat yang belum ada bukan
  kode, tapi bahannya: capture belum diketahui ada,
  format sesi berbayar persis belum teramati, replay
  belum uji perangkat (brutal26 vonis).
- Titik 0,03% karena itu menghargai **P(capture sah
  seunit ternyata ada dan utuh)** (brutal26 §3), bukan
  P(mekanisme bekerja|capture). Dekomposisi kondisional
  sesudah capture (g lolos, sesi, tulis, hasil berguna)
  tidak pernah ditulis — R melompat langsung ke
  unbrick utuh tanpa S/Q-nya sendiri (§2).
- Panel11 memasang 0,03% [0–0,15] sebagai judgment;
  peserta yang memasang R=0 mutlak ditolak panel11
  (capture belum diketahui ≠ terbukti tidak ada).
  Sejak itu Δ0 beruntun; brutal39: modulus SLA sama
  lintas chip tidak memperluas replay (tetap terikat
  HRID+capture seunit).

## 2. Matriks dobel-hitung

| Pasangan | Dobel? | Alasan |
|---|---|---|
| A × B | overlap kecil, rumus setengah benar | K = 1-(1-A)(1-B) menghargai union kontrol, tapi E = A·0,08 + B·0,0324 menjumlah tanpa suku overlap A∩B. Batas atas overcount ≈ A·B·0,08 = 0,00056pp — tak material, tapi E bukan union yang bersih |
| A × S_pre/Q_pre | **tak bisa dibuktikan tidak** | q panel23 memuat residu rantai tahap-2/seccfg/residensi; S_pre menghargai keterjangkauan storage resident, Q_pre mutu hasil. Partisi event q vs S_pre/Q_pre tidak pernah ditulis, dan S_pre/Q_pre beku dari rezim A lama (§1). Sama cacatnya dengan 0,85 brutal68, dampak kini ≤0,004pp |
| A × L | korelasi keadaan, bukan dobel numerik | kontrol pra-DA dan LK tercapai sama-sama bergantung keadaan rantai boot/partisi unit; A sukses juga bisa mengubah state yang L hargai. Union (1-E)(1-L) mengandaikan independen — arah bias tak terhitung offline, magnitudo ≤ min(E,L) |
| A × R | overlap hasil | keduanya berujung bypass auth yang sama; capture ada ⇒ sesi DA pernah jalan ⇒ keadaan unit yang A hargai ikut berubah. Independensi union tidak terbukti |
| L_slot × L_unlock | **aditif tanpa partisi** | L menjumlah, bukan union: keduanya mensyaratkan LK tercapai (korelasi positif kuat lewat gerbang yang sama) dan unlock sukses menelan nilai slot (flash bebas ⊃ set_active). Overcount numerik ≤0,00003pp bila independen, tapi struktur aditifnya salah kelas: yang benar union bersyarat LK |
| L × B/S_DA/Q_DA | korelasi laten kerusakan+generasi | LK tercapai membuktikan lk/sspm/mcupm/logo slot aktif utuh (brutal4) — informasi keadaan yang juga menggerakkan g/build/S_DA/Q_DA. L diperlakukan independen dari E di union; bukti LK hidup di lapangan wajib menggerakkan keduanya bersama, bukan L saja |
| L_unlock × Q_DA | sebagian | sesudah unlock, hasil flash tetap bergantung kecocokan image/generasi — isi Q_DA. L_unlock 0,03% tidak menyatakan apakah mutu hasil itu di dalamnya |
| R × B/g | **korelasi terkuat, tersembunyi** | R mensyaratkan DA1 lolos signer + DA2 jalan (brutal26 §1: EMSG tidak membantu gerbang g). Capture yang membuktikan R sekaligus membuktikan g=1 untuk DA sesi itu — B naik bersama R. Ledger menghargai R independen dan g sudah ditekan LR kegagalan sesi berbayar (brutal68 §1); dua harga atas peristiwa sesi yang sama, partisinya tidak pernah ditulis |
| R × S_DA/Q_DA | R tanpa S/Q sendiri | replay lolos membuka registry tulis DA2 (brutal26), tapi tulis berguna + boot berguna sesudahnya adalah persis S/Q. R=0,03% sebagai unbrick utuh mengandaikan kondisional itu ≈1 atau sudah terlipat di 0,03% — tidak dinyatakan. Di garpu B asal (brutal69) S_DA|b kelas mendekati 1 membuat andaian ini lebih masuk akal, tapi tetap andaian |
| L/R × envelope | label | rentang A/L/R judgment, bukan CI; U mekanis yang memuat endpointnya bukan interval kepercayaan bersama (panel23/64) |

Inti cacatnya sama seperti B/Q_DA/S_DA: faktor residu
tanpa daftar event (q, L_unlock, kondisional R) tidak
bisa diaudit dobelnya. Bedanya, magnitudo A/R kecil
sehingga cacatnya tidak material ke U kini; L material
(0,129pp) dan cacat aditif/korelasinya persis di gerbang
LK yang juga jadi diskriminator lapangan termurah.

## 3. L didekomposisi: gerbang mana yang bukti offline-nya sudah lebih kuat dari titiknya

Rantai yang diminta: LK tercapai → fastboot jawab →
dump → tulis/unbrick. Pemetaan ke faktor buku:
0,02 menghargai dua gerbang pertama sekaligus tanpa
memisahkannya, 0,10 menghargai keadaan slot lain,
0,50 menghargai boot sesudah set_active; dump tidak
punya faktor — ia diskriminator, bukan massa.

| Gerbang | Bukti offline | Vonis vs titik |
|---|---|---|
| 1. LK tercapai (0,02) | Syarat persis terpetakan tuntas (brutal4 tabel 15 gerbang): memilih mode fastboot tanpa auth mudah, tapi rantai sesudahnya tak bisa dilompati host; lk/sspm/mcupm slot aktif korup ⇒ nol, logo unsigned ⇒ rendah, rantai utuh ⇒ **tinggi**. Keadaan partisi unit aktual belum diketahui | 0,02 bukan peluang mekanisme — itu prior P(rantai slot aktif utuh) atas kerusakan yang tak terbaca. Bukti mekanisme **kondisional** jauh lebih kuat dari 0,02; bukti **tak-bersyarat** untuk unit ini nol. Titik tidak bisa digeser offline, tapi labelnya wajib "prior keadaan", bukan "peluang LK menjawab" |
| 2. Fastboot jawab \| LK tercapai (terlipat di 0,02) | Thread fastboot selalu dibuat sesudah apps_init (brutal4 gerbang 14–15); 23/31 command hidup locked, 6 murni baca (brutal11); closure host terpetakan 358/2.242 (brutal13), parser dalam berbatas keras (brutal20); LK bukan pintu BROM (brutal5) | **Gerbang terkuat bukti offline-nya**: kondisional pada LK jalan, jawab fastboot mendekati deterministik menurut kode acuan. Memisahkannya dari gerbang 1 menunjukkan seluruh ketidakpastian L_slot ada di keadaan partisi, bukan di perilaku LK. Sisa: enumerasi USB gadget belum dipetakan tuntas (brutal4 lubang), PayJoy belum tuntas |
| 3. Dump \| fastboot jawab (tanpa faktor) | Oracle baca terkuat locked (brutal27): allowlist 25 unik, seccfg utuh, expdb utuh; expdb/pllk jauh lebih kaya dari kesan lama — peta GPT 18/18 boot sampel sehat, slot/retry/lock/cert/tool/fastboot-cmd rutin tercatat (brutal37); seccfg hanya 0x78 B diparse, state 3=unlocked, self-heal LK menulis sebelum dump (brutal38) | Mekanisme dump terbukti kuat, **nilai unbrick-nya nol langsung** (brutal39: oracle menaikkan nilai informasi bersyarat LK tercapai, bukan massa; jangan hargai dua kali). Dan dump **tidak bisa membuktikan slot lain sehat utuh**: misc/GPT mentah di luar allowlist, suffix slot nonaktif ditolak (brutal27) — bukti sehat hanya getvar successful/retry + log expdb, parsial dan asimetris (positif menentukan, negatif lemah, brutal37/39). Gerbang "terbukti sehat" panel12 karena itu lebih lemah dari yang dekomposisi 0,10×0,50 andaikan |
| 4a. Tulis set_active \| fastboot (di 0,50) | set_active hidup locked, argumen persis slot, menulis bootctrl (brutal11/18); flash/erase/boot mati locked | Mekanisme tulisnya terbukti; yang tidak terbukti adalah hasil boot-nya. 0,50 menghargai hasil, bukan tulis |
| 4b. Boot \| slot sehat (0,50) | Slot sehat terbukti successful ⇒ boot orde puluhan persen kondisional (panel12/13 diskriminator: LK hidup+slot sehat ⇒ L_slot kondisional ≈50%). Tapi partisi bersama (userdata/metadata/super logis) dan AVB/vbmeta tidak ikut berganti slot; kerusakan bersama tidak disembuhkan set_active | 0,50 judgment tanpa denominator; arah bias tak diketahui. Bila "sehat" berarti successful=1+retry utuh+log bersih, 0,50 mungkin konservatif; bila "sehat" hanya berarti belum terbukti korup, 0,50 optimistis. Definisi sehat tidak pernah dikunci — itu cacatnya, bukan angkanya |
| 4c. Unlock (0,03% aditif) | flashing unlock hidup bersyarat frp+auth, erase+seccfg destruktif; get_unlock_ability membaca frp; seccfg state 3 satu-satunya pembuka dispatcher (brutal11/38); sboot/img_auth bukan field seccfg, auth hidup semua state (brutal38/39) | Inkonsistensi internal: bila P(LK)=0,02 dari L_slot berlaku sama, L_unlock 0,03% menyiratkan P(unlock berguna\|LK)=1,5% dan L total menyiratkan P(unbrick\|LK)=6,5% (slot 5% + unlock 1,5%). Angka tersirat itu tidak pernah dinyatakan/dipertahankan panel mana pun. Rentang atas L 0,40% menyiratkan P(unbrick\|LK)=20% pada P(LK) yang sama — rentang dan dekomposisi tidak koheren satu sama lain |

Kesimpulan §3: **ya, ada gerbang yang bukti offline-nya
sudah jauh lebih kuat dari kesan titiknya — gerbang 2
(fastboot jawab|LK) dan mekanisme dump/set_active
(gerbang 3/4a) terbukti menurut kode acuan.** Tapi
ketiganya kondisional pada gerbang 1, dan gerbang 1
(keadaan rantai slot aktif unit ini) persis yang tidak
terbaca offline. L=0,13% karena itu tidak bisa
dinaikkan atas dasar bukti mekanisme tanpa dobel-hitung:
mekanisme sudah dihargai sebagai kondisional ≈1 di
dalam dekomposisi, yang rendah adalah prior keadaannya.
Satu boot LK terencana adalah diskriminator binernya
(panel12/13, brutal6/9: tanda sah = enumerasi fastboot
LK + getvar product, bukan OBTSAF) — hasil positif
meruntuhkan 0,02 ke ≈1 dan L kondisional ke orde
6,5% menurut dekomposisi buku sendiri (U kondisional
orde 7%), hasil negatif mematok L≈0,03% (sisa unlock
yang pun mensyaratkan LK, jadi praktis L≈0). Itu nilai
informasi, bukan massa ex-ante.

## 4. Aritmetika eksak (Decimal) dan plafon

Baseline: E = 0,45841%, **U = 0,6176377227799%**.
Δ audit: **0,00pp eksak** (tidak ada titik digeser).

Plafon satu komponen sempurna (komponen lain baseline):

| Komponen =1 | U plafon | ΔU |
|---|---|---|
| A=1 (kontrol pasti) | 8,6008472412199% | +7,9832095184400pp |
| L=1 (unbrick sah pasti) | 100% | +99,3823622772201pp |
| R=1 (replay unbrick pasti) | 100% | +99,3823622772201pp |

Plafon A terikat S_pre·Q_pre=0,08 (brutal64: 8,60%);
plafon L/R tautologi union (§Vonis). Yang informatif:

Sub-plafon A (dekomposisi panel23): p(H)=1 ⇒ A=15% ⇒
U 1,8117245892199% (Δ+1,1940868664400pp); q=1 ⇒
A=0,30% ⇒ U 0,6376057305799% (Δ+0,0199680078000pp).
Seluruh ketidakpastian A ada di p(H) HW, bukan q.

Sub-plafon L_slot (faktor lain baseline, L_unlock tetap):
P(LK)=1 ⇒ L=5,03% ⇒ U 5,4937123714069%
(Δ+4,8760746486270pp); P(sehat|LK)=1 ⇒ L=1,03% ⇒
U 1,5132432704869% (Δ+0,8956055477070pp);
P(boot|sehat)=1 ⇒ L=0,23% ⇒ U 0,7171494503029%
(Δ+0,0995117275230000pp). Gerbang LK adalah pengungkit
L terbesar, dan ia biner di lapangan.

Endpoint rentang warisan (diagnostik, bukan rentang U sah):
A=0,01% ⇒ U 0,6144428415319%; A=0,30% ⇒ 0,6376057305799%;
L=0,02% ⇒ U 0,5081748225046%; L=0,40% ⇒ 0,8863193870920%;
R=0 ⇒ U 0,5878140670000%; R=0,15% ⇒ 0,7369323458995000%.
Sensitivitas titik: dU/dA = 7,9872pp/satuan,
dU/dL = 99,5117pp/satuan, dU/dR = 99,4122pp/satuan —
L/R sensitif karena definisi union, bukan karena
mekanismenya dekat. Kebutuhan sendirian ke U=60%:
L ≥ 59,8037%, R ≥ 59,7635%, A ≥ 743,5% (mustahil).
Tidak ada komponen non-DA yang mendekati penentu 60%
tanpa bukti keadaan unit yang meruntuhkannya biner —
dan runtuh biner pun (LK hidup, capture ada) hanya
membawa U kondisional ke orde satu digit menurut
dekomposisi buku sendiri, bukan 60% (brutal64).

## 5. Apa yang bisa menggerakkan tiap titik secara sah

- **A**: uji HW count/FIFO/DMA di donor segenerasi atau
  datasheet MUSB yang menutup cabang count oversized
  secara biner (panel23/61 penentu). Bedah/emulasi kode
  berikutnya Δ0 (panel61: residual persis yang di-stub).
  Bersamaan wajib: partisi event q vs S_pre/Q_pre dan
  penurunan ulang S_pre/Q_pre untuk rezim residual HW.
- **L**: satu boot LK terencana dengan urutan baca
  brutal39 §3 (log pra-heal dulu, expdb utuh sebelum
  command tulis, seccfg dibaca pasca-heal, jangan probe
  flashing lock/unlock) — diskriminator biner gerbang 1
  sekaligus pembaca keadaan slot/seccfg/expdb. Offline
  hanya bisa: kunci definisi "slot sehat", tulis
  L sebagai union bersyarat LK (bukan jumlah), nyatakan
  P(unbrick|LK) tersirat 6,5% eksplisit, dan labeli
  L_ota=0 sebagai nol publik terindeks. Itu audit
  definisi, Δ0.
- **R**: tiga fakta sesi berbayar yang sudah terjadi
  (capture ada/tidak + utuh, tahap gagal, identitas DA)
  — meruntuhkan R biner sekaligus menggerakkan g/B
  (§2), jadi wajib dinilai bersama, bukan R sendirian.
  Offline: tulis dekomposisi kondisional R (capture →
  g/sesi → tulis → hasil) supaya 0,03% menyatakan apa
  yang di dalamnya; mekanisme kode sudah tuntas
  (brutal26), bedah DA2 berikutnya Δ0 untuk R.

## 6. Rekomendasi label ledger

1. "A 0,05% [0,01–0,30] — judgment orde-besaran panel23,
   p(H) 0,3%×q 0,15, rentang bukan propagasi interval;
   q vs S_pre/Q_pre belum terpartisi, S_pre/Q_pre beku
   rezim A lama. Kontrol, bukan unbrick: plafon U 8,60%."
2. "L 0,13% [0,02–0,40] — L_slot 0,10% (0,02×0,10×0,50,
   prior keadaan partisi, faktor tanpa rentang) +
   L_ota 0 (nol full OTA publik terindeks, 10/10
   incremental) + L_unlock 0,03% (tanpa dekomposisi);
   jumlah aditif, bukan union bersyarat LK; tersirat
   P(unbrick|LK)=6,5% tak pernah dinyatakan. Mekanisme
   fastboot/dump/set_active kondisional LK terbukti
   kode acuan (brutal4/11/27/37/38) — yang rendah prior
   keadaannya, bukan mekanismenya."
3. "R 0,03% [0–0,15] — judgment P(capture EMSG seunit
   ada+utuh) panel11; mekanisme replay tuntas kode
   (brutal26) tapi kondisional sesudah capture
   (g/sesi/tulis/hasil) tidak terdekomposisi; berkorelasi
   g/B lewat sesi yang sama. Unbrick utuh di union,
   plafon tautologi."

**Vonis akhir brutal70: A, L, R ketiganya placeholder
judgment atas keadaan satu unit tanpa denominator —
A terdekomposisi p(H)×q panel23 dengan q tak terpartisi
vs S_pre/Q_pre yang beku dari rezim lama, L jumlah
aditif slot (prior keadaan 0,02×0,10×0,50 panel12) +
ota nol berdenominator publik + unlock 0,03% tanpa
dekomposisi, R judgment keberadaan capture panel11
tanpa kondisional sesudahnya dan berkorelasi g/B.
Plafon =1: A ⇒ U 8,6008472412199% (Δ+7,9832095184400pp,
terikat S_pre·Q_pre), L/R ⇒ U 100% tautologi union
(Δ+99,3823622772201pp); sub-plafon informatif L adalah
P(LK)=1 ⇒ U 5,4937123714069%. Khusus L: gerbang
fastboot-jawab|LK, dump, dan set_active mekanismenya
terbukti kuat menurut kode acuan (brutal4/11/27/37/38)
— jauh di atas kesan 0,02 — tapi ketiganya kondisional
pada keadaan rantai slot aktif yang tidak terbaca
offline, dan dump tidak bisa membuktikan slot lain
sehat utuh (misc/GPT/suffix di luar allowlist,
brutal27) serta bernilai informasi, bukan massa
(brutal39); menaikkan L atas dasar mekanisme adalah
dobel-hitung. Inkonsistensi yang wajib dicatat: L
aditif bukan union bersyarat LK, tersirat
P(unbrick|LK)=6,5% dan rentang atas menyiratkan 20%
tanpa pernah dinyatakan. ΔU eksak 0,00pp, U tetap
0,6176377227799%. Keyakinan tinggi pada genealogi/
definisi/plafon (teks panel+laporan dikutip, Decimal
dihitung ulang); keyakinan sedang pada arah bias
korelasi (struktur gerbang, bukan data).**
