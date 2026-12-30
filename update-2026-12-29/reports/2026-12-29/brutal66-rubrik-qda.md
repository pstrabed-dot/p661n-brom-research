# Brutal66 — Rubrik Q_DA: definisi severity, skenario kerusakan, keterukuran offline, sahkah 0,36 — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/flash/kirim/
beli/login. Bahan: brutal64 (audit produk B·S_DA·Q_DA),
brutal65 (jembatan S_DA: mekanisme storage lengkap+terinit
di DA1/DA2, reachability host pra-SLA nol), genealogi
panel11–13, pemetaan severity panel43/46/49. Ini audit
definisi+rubrik, bukan panel: tidak ada suara baru.

## Vonis

**0,36 tidak sah sebagai probabilitas terukur, dan tidak
sah sebagai "severity" di dalam produk E = B·S_DA·Q_DA.
Ia sah hanya sebagai placeholder judgment beku untuk
kontinuitas ledger, dengan label itu ditulis eksplisit.
Δ audit ini 0,00pp, U tetap 0,62% — bukan karena 0,36
terbukti benar, tapi karena tidak ada dasar offline untuk
menggantinya dengan angka lain yang lebih jujur.**

Tiga cacat, berurutan beratnya:

1. **Kategori.** Di dalam produk, Q_DA hanya bermakna
   sebagai peluang kondisional hasil dapat diterima.
   "Severity" (seberapa buruk kerusakan sampingan: data
   hilang, counter RPMB terbakar, layout LU diganti)
   adalah utilitas/kerugian, bukan peluang. Mengalikan
   peluang dengan severity menghasilkan angka tanpa
   satuan yang tidak bisa dibaca sebagai P(unbrick)
   maupun sebagai kerugian harapan. Panel43/46 sendiri
   mencatat risiko data/severity "terpisah di luar U"
   sambil tetap menaruhnya di Q_DA di dalam E — dua
   perlakuan yang bertentangan untuk besaran yang sama.
2. **Kondisional salah gerbang.** Sebagian severity yang
   dibebankan ke Q_DA terjadi otonom di init sesi, di
   luar gerbang B·S_DA: clear-WP RPMB maks 3+3 counter
   tiap init UFS lolos (panel46), configure-LU maks 4×
   tulis persisten bila pemicu config terpenuhi
   (brutal43). Peristiwa yang bisa terjadi pada sesi
   yang gagal total tidak bisa menjadi faktor
   kondisional pada keberhasilan B dan S_DA. Panel46
   mengakui ini sebagai "batas definisi"; rubrik di
   bawah memindahkannya ke ledger kerugian terpisah.
3. **Tak teridentifikasi offline.** Q_DA populasi =
   Σ wᵢ·qᵢ atas skenario kerusakan unit. Rubrik offline
   bisa mengukur qᵢ (plafon hasil per skenario, dari
   inventaris image + write-set) tapi tidak bisa
   mengukur wᵢ (distribusi penyebab brick unit anonim).
   Tanpa wᵢ, titik populasi apa pun — termasuk 0,36 —
   adalah karangan bila diklaim terukur.

## 1. Definisi yang sah (usulan kunci ledger)

```
Q_DA := P(boot normal yang dapat diterima |
          B tercapai, S_DA tercapai, write-set W,
          image-set I)
```

- **B** = kontrol tercapai (g × p(QMU) × p(sesi) × 0,85
  × 0,90, brutal64). Kegagalan sesi, termasuk sesi
  hang/putus, hanya di p(sesi).
- **S_DA** = primitif tulis menjangkau LBA/partisi yang
  dituju dan readback cocok. Sesudah brutal65 alasannya
  reachability pra-SLA, bukan init/vtable. Kata
  "berguna" di definisi lama wajib dibuang dari S_DA:
  bila S sudah berarti "tulis yang memperbaiki", Q
  menghitung perbaikan yang sama dua kali.
- **Q_DA** = isi+keadaan sesudah tulis cukup untuk boot
  yang dapat diterima. Murni soal kecukupan konten/
  state, bukan soal kerugian sampingan.
- **H (ledger kerugian, di luar U)** = severity
  otonom+sesudah-sesi: counter RPMB, WP terbuka
  persisten, layout LU, data/identitas hilang,
  eskalasi brick. H dilaporkan sebagai kelas+paparan
  per sesi, tidak pernah dikalikan ke E.
- **Ambang "dapat diterima" wajib dinyatakan sebelum
  angka**: mis. boot ke sistem dengan identitas utuh,
  data boleh hilang (kelas ≤ S2 di §2). Tanpa ambang
  ini Q_DA tidak punya event yang dihitung peluangnya.

Garpu brutal65 berlaku juga di sini: bila kontrol B
suatu saat berarti eksekusi arbitrer, write-set W
menjadi pilihan operator, dan Q_DA/H bergantung pada W
yang dipilih — rubrik §3 menilai W itu. Di bawah
definisi B sekarang (memilih image DA2), W belum ada;
Q_DA kondisional pada W hipotetis, satu alasan lagi ia
belum bisa jadi titik terukur.

## 2. Skala severity hasil + skenario kerusakan unit

Skala hasil akhir (sesudah rute DA, apa pun jalannya):

| Kelas | Hasil | Masuk Q_DA? | Masuk H? |
|---|---|---|---|
| S0 | Boot normal, data+identitas utuh | ya | tidak |
| S1 | Boot normal, data hilang (format) | ya bila ambang mengizinkan | ya, kelas data |
| S2 | Boot terdegradasi (identitas/kalibrasi/attestation rusak) | hanya bila ambang mengizinkan | ya |
| S3 | Recovery/fastboot saja, belum boot | tidak (kemajuan, bukan unbrick) | tidak, kecuali paparan sesi |
| S4 | Brick tak berubah, masih preloader, bisa coba lagi | tidak | paparan sesi saja |
| S5 | Brick memburuk: preloader/GPT/LU/RPMB rusak, jalur menyempit ke BROM/HW | tidak | ya, terberat |

Skenario kerusakan awal unit (wᵢ tak diketahui offline;
qᵢ = plafon hasil bila B+S tercapai dan W/I tepat):

| # | Keadaan unit | qᵢ plafon (jangkar) | Penentu qᵢ | Severity khas |
|---|---|---|---|---|
| D1 | Slot/misc/BCB salah, slot lain sehat | tinggi, 0,8–0,95 | metadata slot terbaca, image slot sehat cocok generasi | S0–S1 |
| D2 | boot/vendor_boot/vbmeta satu slot korup/mismatch | tinggi, 0,7–0,9 | image persis generasi+signer, vbmeta pasangan cocok | S0–S1 |
| D3 | LK/TEE/ATF korup, preloader hidup (PID preloader membuktikan preloader jalan) | sedang-tinggi, 0,6–0,85 | rantai verify img_auth, ARB index unit vs image | S1, S4 bila verify menolak (bisa coba lagi) |
| D4 | super/dynamic rusak, userdata+metadata utuh | sedang, 0,5–0,8 | image super generasi tepat, metadata tak disentuh | S0–S1 |
| D5 | userdata/metadata enkripsi rusak | boot mungkin, data tidak: q boot 0,5–0,8, q S0 ≈ 0 | kunci FBE di metadata/TEE/RPMB masih cocok | S1 pasti bila format |
| D6 | nvram/nvdata/proinfo/seccfg rusak atau terhapus | boot terdegradasi: q S2 0,4–0,7, q S0 rendah | backup identitas ada/tidak; seccfg lock state | S2, sebagian ireversibel |
| D7 | GPT/layout/LU-config sudah berubah (termasuk akibat configure-LU sesi lampau) | rendah-sedang, 0,2–0,5 | layout lama bisa direkonstruksi, lock atribut belum menutup | S4–S5 |
| D8 | RPMB: kunci tak cocok, counter menipis, WP state aneh | rendah, 0,1–0,4 | keadaan kunci/counter unit (tak terbaca offline) | S2/S5, counter ireversibel |
| D9 | Image yang tersedia salah generasi/signer/ARB | ≈0 untuk image itu; S4 bila preloader tak disentuh | inventaris image persis (terukur offline, §3) | S4, bukan S5 bila W disiplin |
| D10 | HW: UFS aus/LU buruk, PMIC/power, DRAM, SoC | ≈0 | tidak terbaca offline; tulis+readback bisa lolos lalu boot tetap gagal | S4–S5 |

Catatan anti-dobel per skenario: D9 adalah kegagalan
inventaris (masuk qᵢ lewat gerbang image §3, bukan
p(sesi)); D10 bukan kegagalan storage-write (S_DA bisa
tercapai penuh di D10 — readback cocok di media yang
sekarat), jadi D10 memang milik Q. Sebaliknya sesi
hang karena configure-LU tulis ke-4 (brutal43) milik
p(sesi), sedangkan layout yang tertinggal sesudahnya
milik H/D7 — peristiwa sama, dua akibat, dua ledger,
tidak dobel selama yang dihitung beda (kegagalan sesi
vs keadaan persisten).

## 3. Rubrik terukur offline (mengukur qᵢ dan H, bukan wᵢ)

Enam gerbang, masing-masing dinilai dari artefak yang
bisa diperiksa tanpa HP: **lolos / gagal / tak
diketahui**, dengan bukti bernama. Aturan gabung:
gagal keras di gerbang mana pun ⇒ qᵢ = 0 untuk
skenario itu; "tak diketahui" memasang plafon (bukan
diskon persen karangan); qᵢ dilaporkan sebagai pita
jangkar §2, bukan titik dua desimal.

| Gerbang | Yang diukur offline | Bukti | Gagal keras bila |
|---|---|---|---|
| G1 Image persis | tiap partisi di W: hash, generasi build, signer, ukuran vs partisi | inventaris image + scatter/GPT acuan | satu partisi tanpa image generasi tepat |
| G2 Verify/ARB/policy | rantai cert/hash per partisi, img_auth_required, ARB index image vs lantai yang diketahui | peta policy (brutal12/13: policy tak memotong Q, auth hanya menutup image editan) | image editan/tak bertanda di jalur auth hidup |
| G3 Write-set minimal+urutan | daftar partisi disentuh, byte total, preloader/GPT disentuh atau tidak, urutan (yang kritis terakhir/tidak sama sekali), readback per partisi | rencana W tertulis | preloader/GPT di W tanpa jalan balik terbukti |
| G4 Layout/LU/RPMB/seccfg | W menyentuh config LU, RPMB, seccfg, WP atau tidak; paparan otonom sesi (clear-WP 3+3, configure maks4) dicatat ke H | peta brutal42/43/46 | tulis config persisten tanpa rekonstruksi layout terbukti |
| G5 Data+identitas | userdata/metadata/nvram/proinfo disentuh atau tidak; backup sebelum tulis ada atau tidak | rencana W + inventaris backup | format/hapus identitas tanpa backup, bila ambang menuntut S0 |
| G6 Plafon HW | tidak terukur offline — selalu "tak diketahui" | — | tidak pernah gagal keras offline; memasang plafon qᵢ < 1 di semua skenario |

Yang rubrik ini hasilkan secara sah: (a) qᵢ per
skenario sebagai pita berjangkar bukti; (b) kelas H
per rencana sesi (paparan counter/layout/data);
(c) daftar "tak diketahui" yang persis menunjuk data
lapangan yang kurang. Yang tidak bisa dihasilkannya:
wᵢ. Data penentu wᵢ semuanya lapangan dan berdenominator:
distribusi penyebab brick pada unit sekelas (log sesi
berhasil/gagal dengan tahap persis, isi misc/slot
metadata, keadaan seccfg/RPMB/LU-config, versi build
unit). Satu unit anonim tanpa log tahap — keadaan
sekarang — memberi wᵢ nol informasi; mengisi wᵢ dari
intuisi lalu mengalikan qᵢ hanya memindahkan karangan
dari Q ke w.

Uji kewajaran rubrik: rencana W disiplin (G1–G5 lolos,
preloader/GPT/LU/RPMB tak disentuh) pada skenario
D1–D4 memberi qᵢ 0,6–0,95 — jauh di atas 0,36. Artinya
0,36, bila dibaca sebagai Q kondisional §1, secara
implisit mengklaim massa besar di D7–D10 (layout/RPMB/
HW/salah image). Klaim itu mungkin benar, tapi tidak
pernah dinyatakan, apalagi diukur. Di sinilah 0,36
paling tidak jujur: ia menyembunyikan distribusi
skenario yang pesimistis di dalam label "severity".

## 4. Genealogi 0,36 — kenapa tidak sah sebagai titik

- Panel11: Q tunggal ±0,25–0,55 (titik 0,38),
  dinyatakan "penilaian, bukan ukur", turunan rentang
  repair panel10 0,25–0,60. Tidak ada dekomposisi.
- Panel12: Q dipecah Q_pre 0,40 / Q_DA 0,36. Rasio
  0,90 persis — diskon 10% rute DA tanpa mekanisme
  yang diturunkan; tidak ada peristiwa bernama yang
  menghargai tepat 10% itu. Pemecahan ini
  mempertahankan orde E, bukan mengukur apa pun.
- Panel13: "policy tak memotong Q" — benar untuk
  image stok, tapi berarti Q tidak pernah diuji
  terhadap gerbang verify; G2 rubrik di atas baru
  sekarang memisahkannya.
- Panel43/46: severity nyata bernama masuk (layout
  LU diganti total, clear-WP counter 3+3, WP terbuka
  persisten), Q_DA tetap 0,36 Δ0 dengan alasan
  "sudah di Q sejak panel43/45" dan "tak punya
  rubrik/skala terkalibrasi" (panel46). Bila Q adalah
  severity, severity baru yang terbukti harus
  menggerakkannya atau ada penyeimbang bernama; bila
  Q adalah peluang hasil, severity otonom di luar
  gerbang B·S tidak boleh ada di dalamnya. Keduanya
  tidak bisa benar sekaligus — Δ0 panel43/46 sah
  hanya di bawah definisi §1 + H terpisah, yang belum
  pernah dikunci ledger.
- Non-identifiabilitas, contoh: campuran
  (D1–D4 40% × q 0,8) + (D7–D8 30% × q 0,1) +
  (D10 30% × 0) = 0,35; campuran (20% × 0,9) +
  (50% × 0,36) + (30% × 0) = 0,36 persis. Dua dunia
  yang sangat beda (yang pertama: perbaiki inventaris
  dan Q naik; yang kedua: Q mentok di skenario
  tengah) memberi titik sama. Titik tanpa campuran
  tidak memandu tindakan apa pun.
- Sensitivitas (Decimal, faktor lain baseline
  brutal64): Q_DA 0 → U 0,164%; 0,10 → 0,290%;
  0,25 → 0,479%; 0,36 → 0,618%; 0,55 → 0,857%;
  0,80 → 1,172%; 1 → 1,424%. Bahkan Q sempurna tidak
  mengubah vonis 60% (brutal64); kesalahan definisi
  Q adalah soal kejujuran ledger, bukan soal target.

## 5. Rekomendasi ledger

1. **Bekukan 0,36, ganti labelnya**: "Q_DA 0,36 —
   placeholder judgment warisan panel12, bukan
   posterior, bukan severity; pita sensitivitas
   warisan Q panel11 0,25–0,55 dipakai hanya untuk
   uji sensitivitas, bukan rentang Q_DA terukur."
   Mengganti titik sekarang dengan angka rubrik
   karangan melanggar aturan panel52 yang sama.
2. **Kunci definisi §1 + ledger H terpisah** sebelum
   panel berikutnya menyentuh Q: severity otonom
   (clear-WP, configure-LU, WP persisten) pindah ke
   H; Q hanya kecukupan isi/state kondisional B+S+W+I
   dengan ambang kelas hasil dinyatakan.
3. **Kerja offline berikutnya yang sah**: skor rubrik
   §3 terhadap inventaris image + rencana W konkret
   yang benar-benar di tangan (G1–G5), hasilkan tabel
   qᵢ per skenario D1–D10 + kelas H per sesi. Itu
   menaikkan kelas bukti dan menunjukkan skenario mana
   yang sudah tertutup offline (D9 bisa ditutup penuh
   oleh inventaris persis), tanpa mengarang wᵢ.
4. **Titik Q hanya boleh bergerak** oleh (a) denominator
   lapangan distribusi skenario/hasil, atau (b)
   runtuhnya cabang biner bernama (mis. inventaris
   image persis terbukti lengkap ⇒ massa D9 keluar
   dari campuran — itupun butuh massa D9 awal yang
   dinyatakan, bukan disembunyikan di 0,36).

**Vonis akhir brutal66: rubrik Q_DA bisa dan harus
dibuat terukur offline di lapis qᵢ+H (§2–§3); titik
populasi 0,36 tidak sah sebagai peluang terukur
maupun severity, sah hanya sebagai placeholder beku
berlabel jujur. Δ0,00pp, U tetap 0,62%. Keyakinan
tinggi pada cacat kategori+kondisional (definisi,
bukan data); keyakinan sedang pada pita qᵢ §2
(jangkar judgment, menunggu skor rubrik G1–G5 atas
inventaris nyata).**
