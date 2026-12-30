# Brutal82 — Paket siap lapangan donor P661N, pembaruan brutal59/71/80/81 — 30 Des 2026

Offline, anonim, HP tidak disentuh, tidak dikirim ke siapa
pun. Ini rancangan uji donor sacrificial + interpretasi
saja: tanpa PoC, tanpa payload siap pakai, tanpa langkah
konstruksi stream, tanpa izin eksekusi. Tiap tahap
lapangan tetap butuh keputusan eksplisit terpisah.
Bahan: brutal59 (paket lapangan + kriteria berhenti
awal), brutal71 (garpu-b dikunci panel), brutal80
(sisa event 0,85: E2/E3/E4/E8/E11/E14/E18), brutal81
(persempitan E3/E4/E11). Definisi g/S_b/Q ditelusur ke
brutal67–69 yang dirujuk brutal71.

## Vonis

Paket donor kini terurut sebagai tangga ambang terkecil
dengan diskriminator per gerbang — **g → sesi/QMU →
0,85-event → S_b → Q** — dan aturan tafsir yang mencegah
hasil donor dibaca melebihi kelasnya. Tiga batas yang
mengikat seluruh paket:

1. **Donor membuktikan mekanisme/kelas, bukan massa.**
   Satu donor lolos/gagal tidak memberi denominator
   untuk titik mana pun (g, p(QMU), 0,85, S_b, Q_DA
   semuanya placeholder/tak teridentifikasi, brutal71).
   Hasil donor sah untuk: memalsukan mekanisme,
   mengklasifikasi event, membatasi kelas generasi/
   build. Tidak sah untuk: menggeser titik, mengklaim
   keadaan unit target (E2, WP/counter, generasi),
   atau menaikkan kemungkinan ≥60%.
2. **Gerbang §0 brutal59 tetap di depan.** Sesi berbayar
   pertama sudah jalan dan gagal; capture ada/tidak,
   error persis, dan keadaan unit sesudahnya belum
   diketahui. Uji tulis apa pun dan pengulangan
   berbayar tetap ditahan sampai tiga fakta itu dibaca.
   Kredit/auth berbayar tidak dipakai di donor untuk
   "membuktikan" jalur gratis.
3. **ΔU eksak 0,00pp.** U kontinuitas tetap
   0,6176377227799%, B tetap 0,14025, sensitivitas
   garpu-b U(S_b) = 0,16395460156% + 5,04092356911·S_b
   pp berplafon 5,2048781706700% pada S_b = 1
   (brutal71/80). Paket ini tidak menyentuh vonis ≥60%:
   bahkan S_b = 1 dan 0,85 = 1 sekaligus jauh di bawah
   target.

## 1. Prinsip donor sacrificial

- Donor = unit sehat/donor terpisah yang memang
  dikorbankan untuk uji; bukan unit brick, bukan HP
  harian/satu-satunya. Keadaan donor sesudah tahap
  tidak dijamin kembali — itu premis sacrificial,
  bukan kecelakaan.
- Baseline dulu, tanpa kecuali: enumerasi USB/PID,
  identitas build/generasi donor, handshake read-only
  (paket-a brutal59), keadaan power/baterai/host.
  Tanpa baseline, hasil tahap tidak bisa ditafsir →
  jangan mulai.
- Satu variabel per sesi, satu percobaan per tahap per
  sesi. Jendela amatan (timeout, tahap chunk penanda,
  register yang dicatat) ditetapkan **sebelum** mulai.
  Hasil mentah bertimestamp disimpan apa pun hasilnya;
  laporan dari ingatan tidak diterima sebagai hasil.
- Berhenti = jawaban tahap itu, bukan "coba sekali
  lagi dengan variasi". Variasi = sesi baru + keputusan
  baru. Klasifikasi hasil per gerbang hanya lima kode:
  `LOLOS-KELAS` (mekanisme jalan di kelas donor ini),
  `GAGAL-MEKANISME` (tanda tangan event terbaca),
  `AMBIGU` (observasi tak cukup membedakan),
  `STOP-AMAN` (kriteria berhenti keselamatan/keadaan),
  `TAK-DIUJI` (gerbang hulu belum lolos).
- Dua observasi independen minimum untuk menamai
  event: misalnya enumerasi USB + register QMU, atau
  tahap chunk + register. Berhenti senyap sendirian
  tidak pernah cukup (lihat §4).

## 2. Diskriminator per gerbang

### 2.1 g — signer/generasi (di luar B)

- Pertanyaan: apakah kandidat DA lolos signer unit,
  epistemik atas generasi signer yang tak diketahui
  (g = 0,561 placeholder campuran skenario, brutal68
  via brutal71). Event-nya deterministik per unit;
  yang probabilistik hanya bobot era.
- Observasi terkecil: identitas build/generasi donor
  tercatat + hasil terima/tolak signer pada tahap
  paling awal sesi, sebelum transport/sesi dinilai.
  Tolak di tahap signer = g gagal untuk kelas era
  donor itu; terima + sesi terbangun = g lolos kelas
  itu, dan penilaian pindah ke gerbang berikutnya.
- Tidak membuktikan: g unit target. Donor hanya
  membatasi kelas era; g target hanya runtuh biner
  oleh identitas build/oracle signer unit target
  sendiri. Korelasi laten era-build g × 0,90 (build) ×
  S_b × Q_DA wajib dicatat di formulir, tidak
  dikalikan diam-diam (brutal71).
- Berhenti: identitas donor tak bisa diklasifikasi
  era/build-nya → tahap ini `AMBIGU`, jangan lanjut
  menafsir gerbang hilir sebagai bukti kelas mana pun.

### 2.2 Sesi + QMU — p(sesi) dan p(QMU)

- Sesi (brutal59 §3.1): sinkron awal → sync framed →
  env/hw_init → SYNC dispatcher. Diskriminator tahap:
  sinkron absen dalam jendela = transport/WDT;
  status assert kelas env = gerbang env, bukan
  transport; SYNC absen sesudah hw_init = kandidat
  hang platform/storage. Tahap gagal menentukan
  pemiliknya; jangan campur tahap DA1/DA2 di log.
- QMU gap (brutal59 §3.2, brutal81 §3): reaksi QMU
  terhadap tulis wilayah gap/ROM — inilah p(QMU),
  beda pemilik dari E4 non-gap. Diskriminator:
  done-bit vs error-bit QISAR, field RQEIR (LEN/CS
  vs ZLP), flag ZLP, BUSERR, RQCSR ACTIVE, dan apakah
  isi wilayah tujuan benar-benar berubah (done saja
  tidak cukup — discard bisa tampak selesai).
  Keluar handler hanya lewat done; error 25–28
  ditelan tanpa resume kecuali ZLP.
- Tafsir: done + isi berubah = `LOLOS-KELAS` untuk
  reaksi gap donor ini. Error tanpa done dan QISAR
  berikutnya tak datang dalam jendela = stop-senyap,
  itu jawaban, bukan kegagalan uji. BUSERR menyala =
  terminate senyap terkonfirmasi sebagai mekanisme.
- Berhenti: chunk gap pertama sudah menjawab (jangan
  kirim chunk tambahan memburu done); donor tidak
  kembali ke enumerasi normal sesudah power-cycle →
  seluruh rangkaian donor berhenti, nilai ulang
  risiko sebelum sesi apa pun lagi.

### 2.3 0,85-event — residu kontrol bersih kondisional lolos

- Definisi terkunci brutal72/80: 0,85 = 1 −
  P(E2∪E3∪E4∪E8∪E11∪E14∪E18 | lolos), lolos epistemik
  (g, QMU, sesi, build sudah dikondisikan), kontrol
  bersih = K1 garpu-b. Daftar kecil ≠ massa kecil;
  nilai tetap tak teridentifikasi, komponen bernama
  berbias membuat 0,85 terlalu rendah, bias neto tak
  teridentifikasi (brutal80).
- Observasi: tahap chunk saat derail/berhenti +
  enumerasi USB + register QMU + keadaan host/power,
  dicatat sebagai satu garis waktu. Penamaan event
  mengikuti matriks §4; anak E14 (E12/E13/E15) tidak
  dihargai/dinamai sebagai massa terpisah.
- Tidak membuktikan: massa event mana pun. Satu
  traversal donor bersih = E14 tidak terjadi di kelas
  donor ini sekali ini; bukan denominator 0,85.
- Berhenti: derail pertama di tahap mana pun mengakhiri
  traversal itu; jangan ulangi traversal yang sama di
  sesi yang sama untuk "konfirmasi".

### 2.4 S_b — reliabilitas tulis storage kondisional kontrol bersih

- Definisi garpu-b (brutal69/71): S_b = residu
  reliabilitas WP/device/state sesudah kontrol
  eksekusi DA1 tercapai; jauh di atas 0,09 secara
  urutan, < 1 struktural, numerik tak teridentifikasi.
  SLA/policy/lock bukan gerbang tulis di garpu ini —
  jangan uji/kejar ketiganya di tahap S_b. Lock/ARB
  adalah gerbang boot milik Q.
- Observasi terkecil: keadaan WP/counter terbaca atau
  tidak, hasil tulis ke wilayah donor yang memang
  dikorbankan, readback cocok/tidak, kode error
  device di bawah vtable, integritas state saat
  kontrol tercapai (stack/BSS/cache/buffer — partisi
  vs 0,85 dicatat, bukan diputuskan sepihak).
- Tafsir: tulis + readback cocok = `LOLOS-KELAS`
  reliabilitas donor ini. Gagal WP = residu S_b
  paling konkret terkonfirmasi kelasnya. Gagal device
  tanpa tanda WP = residu device. Keduanya bukan
  kegagalan otorisasi.
- Berhenti: WP/counter tak terbaca dan wilayah tujuan
  mungkin terproteksi → `STOP-AMAN` (counter
  clear-WP/configure-LU adalah paparan otonom ledger
  H, ireversibel, bukan harga yang boleh dibayar
  diam-diam); layout/generasi donor tak cocok peta
  acuan → berhenti, itu wilayah Q/D9, bukan S_b.

### 2.5 Q — penerimaan boot sesudah storage tertulis (Q_DA)

- Definisi: Q_DA = Σ w_i·q_i, q_i berjangkar rubrik
  G1–G5, w_i distribusi skenario/generasi terbuka,
  titik 0,36 placeholder beku (brutal67/71). Ambang
  hasil ≤S2 (boot normal; data hilang/identitas
  terdegradasi masih dihitung).
- Observasi: identitas image vs generasi/varian donor
  (G1), rantai verify/ARB/lock/seccfg (G2), write-set
  minimal + commit terakhir (G3), layout/LU/RPMB (G4),
  data/identitas tersentuh atau tidak (G5), lalu hasil
  boot donor: normal / recovery / gagal tahap apa.
- Tafsir: donor boot = q_i skenario donor itu
  terkonfirmasi kelasnya. Tidak membuktikan Q_DA
  populasi: w_i tetap terbuka, satu donor bukan
  distribusi penyebab/generasi unit target.
- Berhenti: generasi/varian tak cocok, ARB/lock tak
  terbaca, atau layout beda dari acuan → abort sebelum
  commit adalah hasil aman (kelas S4), bukan
  kegagalan yang boleh diterobos. Q adalah gerbang
  terakhir dan paling ireversibel; tidak pernah diuji
  sebelum S_b `LOLOS-KELAS` di donor yang sama.

## 3. Urutan ambang terkecil (tangga tahap)

Urutan ini sekaligus urutan kondisional definisi dan
urutan ireversibilitas menaik. Tahap tak boleh dilompati:
hasil tahap hilir tanpa gerbang hulu `LOLOS-KELAS`
tidak punya pemilik faktor.

| Tahap | Ambang | Syarat masuk | Keluar sah |
|---|---|---|---|
| 0 | Dokumen: tiga fakta sesi berbayar pertama (brutal59 §0) + keputusan eksplisit tahap ini | — | fakta terbaca, atau tahap berbayar/tulis tetap tertahan |
| 1 | Baseline read-only donor + klasifikasi era/build (g/0,90) | donor sacrificial teridentifikasi | baseline tercatat; era terklasifikasi atau `AMBIGU` berhenti |
| 2 | Cek LK satu boot read-only bila tercapai (brutal59 §2) | baseline tahap 1 | diagnosis slot/unlock/log; fastboot tak enumerasi = selesai, jangan power-cycle memburu |
| 3 | Sesi DA1 terbangun (p(sesi)) | g kelas donor lolos | SYNC dispatcher; gagal tahap = pemilik tahap itu |
| 4 | Sanitasi QMU non-gap (taksonomi E4 dasar) | sesi jalan | done normal wilayah sah; error-bit di sini = E4, bukan p(QMU) |
| 5 | QMU gap satu ambang (p(QMU)) | tahap 4 bersih | done+isi berubah / stop-senyap / BUSERR — satu jawaban, selesai |
| 6 | Traversal 0,85-event berpenanda tahap (E2/E3/E4/E8/E11/E14/E18) | tahap 5 `LOLOS-KELAS` | kontrol bersih K1, atau derail terklasifikasi §4 |
| 7 | S_b: tulis sacrificial + readback | kontrol bersih tahap 6 | readback cocok / gagal WP / gagal device |
| 8 | Q: boot acceptance donor | S_b `LOLOS-KELAS`, image cocok generasi | boot ≤S2 / abort aman pra-commit / gagal boot terklasifikasi G1–G5 |

Catatan tangga: tahap 6 adalah jendela paparan
terpanjang (stream ±3 GiB, E3) dan satu-satunya tempat
E14 bisa teramati (derail di penanda tahap akhir);
karena itu semua diskriminator murah (tahap 1–5) wajib
habis dulu. TXWIN/EP0 (brutal59 §3.3) bukan anak tangga
paket ini — primitif terpisah, kriteria berhentinya
tetap berlaku bila diputuskan sebagai rangkaian sendiri,
dan hasilnya tidak mengisi gerbang mana pun di atas.

## 4. Matriks pembeda E3 / E4 / E14

| Observasi | E3 disconnect/power | E4 queue-stop non-gap | E14 induk diversi gagal |
|---|---|---|---|
| Enumerasi USB | hilang (disconnect/VBUS) atau host suspend/stall | utuh | utuh |
| QISAR/RQEIR | diam, tanpa bit error | bit25/26 menyala; field LEN/CS, atau EP/MAC; ZLP sendirian bukan E4 fatal | tanpa bit error QMU yang menjelaskan derail |
| Wilayah/tahap chunk | tahap mana saja, risiko naik sepanjang stream panjang | wilayah non-gap (DRAM/SRAM/kode) | penanda tahap akhir: sesudah setup awal bersih, derail sebelum DMA penanda berikutnya (rezim B); derail kepala loop sesudah penanda itu = batas rezim terlewati; derail poll/actual penanda terakhir dengan loop lama utuh = rezim A, bukan B (brutal80) |
| Resume | tidak ada; retry host = desync permanen | handler menelan, resume hanya ZLP; recv besar hanya sesudah done | stream lanjut menimpa closure; anaknya kerusakan stack/flag/TTBR, bukan event terpisah |
| Host/power | kabel/host/VBUS/baterai/proteksi PMIC otonom adalah tersangka utama; software timer/WDT/PMIC tertutup (brutal81) | host framing (LEN) atau MAC/kabel (EP); CS tertutup sebelum penanda akhir, HDR wimax tertutup, TX tanpa aktivitas (brutal81) | host/power bersih; kegagalan diversi itu sendiri |

Aturan ambigu: berhenti senyap + enumerasi utuh +
tanpa bit error = himpunan {E3-stall/suspend, E4
bit24 formal, E11-SEA, E14, E18} — catat `AMBIGU`
dengan himpunannya, jangan paksa satu nama. E3 bisa
tampak sebagai E4 (stall tanpa bit error) dan bit24
E4 tampak sebagai E3/E14 (brutal81); hanya pasangan
observasi (enumerasi + register, atau tahap +
register) yang boleh menamai.

## 5. E2, E8, E11 (dan E18)

- **E2 EMI unit.** Tanda: sesi normal donor tidak
  stabil, atau instabilitas muncul di tahap chunk
  wilayah DRAM sesudah inisialisasi lolos (kegagalan
  EMI kasar sudah terkondisi keluar oleh "lolos",
  brutal80). Diskriminator termurah: kestabilan sesi
  normal + tahap chunk saat instabilitas. Donor
  segenerasi hanya membatasi kelas; keadaan silikon
  unit target tidak terbukti oleh donor mana pun.
  Berhenti: instabilitas sesi normal → jangan masuk
  tahap 5–6, hasilnya `GAGAL-MEKANISME` E2-kelas,
  bukan p(QMU)/0,85.
- **E8 tulis kode SRAM ditolak (formal/kecil).** Tanda:
  chunk kode done + actual penuh tetapi isi wilayah
  kode tidak berubah (discard/ditolak) vs berubah.
  Done saja tidak cukup. Nol bukti binary ke arah
  penolakan (DEVAPC-default tahap DA, brutal80);
  hanya donor yang memutuskan, dan satu hasil hanya
  kelas donor itu.
- **E11 cache-clean/SEA (terbuka-kecil).** Semua kelas
  MMU fault pada maintenance tertutup aturan Arm +
  deskriptor rezim B; sisa hanya external abort
  IMP-DEF pada maintenance miss/Device atau walk,
  SEA asinkron bit-A terbuka, nol handler (brutal81).
  Tanda: derail tepat di batas chunk **sebelum** DMA
  chunk VA-novel pertama berjalan (jendela maintenance
  tertutup DSB sebelum resume), enumerasi utuh, tanpa
  bit error QMU. Derail sesudah DMA berjalan bukan
  maintenance chunk itu. Sifat asinkron SEA
  mengaburkan batas waktu — diskriminator tahap
  menguat tapi tidak mutlak; tanpa syndrome/reset-
  reason, E11 vs E14/E18 di penanda yang sama tetap
  `AMBIGU` sebagian.
- **E18 tak terenumerasi.** Tidak ada diskriminator
  khusus: anomali yang tidak cocok tanda tangan
  E2/E3/E4/E8/E11/E14 sesudah matriks §4 diterapkan
  dicatat E18/`AMBIGU`, tidak dipaksa masuk kelas
  bernama dan tidak dihargai dua kali (butir yang
  sudah jadi E8/E11 bukan E18 lagi, brutal80).

## 6. Kriteria berhenti lintas tahap

Berhenti seluruh rangkaian donor (bukan hanya tahap)
bila: donor tidak kembali ke baseline enumerasi/
handshake sesudah power-cycle; enumerasi PID berubah
tak terduga; keadaan power/termal tak aman; log
mentah bertimestamp tidak terekam (hasil tak bisa
ditafsir, mengulang tanpa log membakar donor kedua
untuk nol informasi); atau tahap menyentuh wilayah
yang tidak dikorbankan (identitas/data donor di luar
kesepakatan sacrificial).

Berhenti tahap itu saja bila: jendela amatan habis
(itu jawaban stop-senyap/stall, klasifikasikan, jangan
perpanjang jendela di tengah jalan); bit error/BUSERR
pertama menyala; disconnect pertama; derail pertama;
WP/counter tak terbaca di ambang S_b; ketidakcocokan
generasi/layout/ARB di ambang Q. Setiap berhenti
dicatat dengan kode §1 + observasi mentahnya.

## 7. Formulir catatan minimum (anonim)

Per sesi: kelas donor (generasi/build terklasifikasi,
tanpa identitas unit), baseline sebelum/sesudah, garis
waktu enumerasi USB, tahap gerbang + kode hasil,
tahap chunk penanda saat berhenti/derail, snapshot
register QMU (QISAR/RQEIR/REPEIR/BUSERR/RQCSR/flag),
keadaan host/power/baterai, isi wilayah tujuan berubah
atau tidak (bukan hanya done), keadaan WP/counter
terbaca atau tidak, hasil boot kelas ≤S2/S4/gagal-G,
dan korelasi era-build yang relevan. Tanpa kolom
nama/nomor unit; capture/log sesi adalah material
privat, jangan unggah/sebar (brutal59).

## 8. Aturan tafsir ke ledger

- Hasil donor mengubah **kelas bukti**, bukan titik:
  mekanisme terkonfirmasi/terpalsukan di kelas donor,
  event terklasifikasi, cabang era runtuh untuk kelas
  itu. Titik g/p(QMU)/0,85/S_b/Q_DA hanya boleh
  bergerak oleh panel dengan denominator (distribusi
  generasi/penyebab/hasil), bukan oleh satu donor.
- Kegagalan di gerbang hulu membatalkan tafsir hilir:
  E4 di tahap 4 bukan bukti p(QMU); derail tahap 6
  bukan bukti S_b/Q; gagal WP tahap 7 bukan bukti
  0,85. Pemilik faktor mengikuti tahap, bukan gejalanya
  saja.
- Sensitivitas tetap labelnya: U(S_b) plafon
  5,2048781706700%, 0,85 = 1 hanya 0,6902270221751%
  pada titik kontinuitas — keduanya jauh dari 60%
  (brutal71/80). Paket donor yang sempurna sekalipun
  tidak menutup jarak itu; ia hanya membuat kegagalan
  berikutnya bisa dinamai dengan benar.

**Vonis akhir brutal82: paket donor brutal59 kini
diperbarui dengan tangga ambang terkecil tahap 0–8
(dokumen Phoenix → baseline/g → LK read-only → sesi →
QMU non-gap → QMU gap → traversal 0,85 → S_b → Q),
diskriminator eksplisit per gerbang g/QMU/0,85-event/
S_b/Q beserta batas transfer donor→target, matriks
pembeda E3 (enumerasi hilang/stall, tanpa bit error,
paparan lingkungan) vs E4 (enumerasi utuh, bit25/26
non-gap, sisa EP/MAC + bit24 formal) vs E14 (derail
penanda tahap akhir tanpa tanda USB/QMU, anak
E12/E13/E15 bukan massa terpisah), tanda E2
(instabilitas sesi/DRAM, keadaan unit tak terbukti
donor), E8 (done tapi isi kode tak berubah), E11
(derail batas chunk sebelum DMA VA-novel, sisa SEA
IMP-DEF), E18 sebagai residu klasifikasi, dan kriteria
berhenti per tahap + lintas tahap. Tanpa PoC/payload,
tanpa eksekusi/kirim; ΔU eksak 0,00pp, U tetap
0,6176377227799%, B tetap 0,14025, plafon S_b = 1
5,2048781706700% jauh dari ≥60%. Keyakinan tinggi pada
urutan/partisi (brutal59/71/80/81 dikutip); massa tiap
gerbang tetap tak teridentifikasi sampai ada
denominator lapangan.**
