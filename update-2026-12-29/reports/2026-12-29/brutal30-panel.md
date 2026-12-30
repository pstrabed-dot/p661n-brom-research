# Brutal30 — Panel debat R1+R2+R3 atas adbd recovery — 30 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli, tanpa
payload/PoC. Bahan: `brutal30-adbd-recovery.md`,
`brutal29-platform.md`. Jangkar panel29: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], p(sesi) 0,93 [0,85–0,99],
B|DA1 28% [14–39] (produk 28,458→judgment floor 28),
B 15,71% [5,04–28,47], K 15,75% [5,05–28,68 joint],
S_pre 0,20 Q_pre 0,40 S_DA 0,09 Q_DA 0,36,
E 0,513% [0,164–0,946], L 0,13% [0,02–0,40],
R 0,03% [0–0,15], U 0,67% [mekanis 0,214–1,372 bersyarat R
titik; envelope longgar 0,1–2,0]. Transkrip `panel30-raw/`
(prompt-r1/r2/r3 + prompt-r3-gptoss, keluaran+meta ter-anonimkan
org/user-id diganti ANON, `run_panel30.py`). Materi ke panel hanya
teknis anonim unit brick, tanpa nama/token; R1 fakta mentah tanpa
vonis koordinator. Prompt hemat: batas 450/350/300 kata, cap
DeepSeek R1 14k, R2/R3 9k, Gemini 8k, Groq-gptoss 8k (R3 retry
2,5k), Groq-qwen 1,8k reasoning_effort=none (cap 4k low ditolak
429 OTPM, low 1,8k panel29 habis reasoning tanpa teks; none yang
mengeluarkan suara), OpenRouter 6k; DeepSeek/Gemini high,
Groq-gptoss medium.

Peserta: DeepSeek `hms/deepseek-v4.1-flash-free` via 9Router
127.0.0.1:20128 high (R1+R2+R3 keluar; R2 pertama terpotong
171 char usage kosong, retry keluar), Gemini
`gemini-3-flash-preview` thinkingLevel=high (R1+R2 429 kuota,
R3 keluar — kuota pulih), Groq `openai/gpt-oss-120b` medium
(R1 keluar sesudah tiga 429 TPD + tunggu reset; R2 429 TPD;
R3 keluar sesudah 429 + tunggu, cap 2,5k), Groq
`qwen/qwen3.8-27b` none (R1+R2+R3 keluar), OpenRouter
ultra→lightning 429 free-models-per-day semua ronde.
Suara hidup: R1 tiga, R2 dua, R3 empat.

Token DeepSeek (100M sekali pakai, usage estimated): R1 8.124 +
R2 retry 4.354 + R3 5.712 = **18.190 tercatat panel ini**;
kumulatif 6.859.126+18.190 = **6.877.316** + tak tercatat
(R2 pertama terpotong usage kosong; + tak tercatat lama
panel19/20/23/24/27/28/29). Lainnya: Gemini R3 2.629;
Groq-gptoss R1 4.410 + R3 2.342 = 6.752; Groq-qwen
3.348+2.632+2.028 = 8.008; OpenRouter nol.

Definisi dikunci sama panel29: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer); B=g×B|DA1;
K=1-(1-A)(1-B); E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R). SLA berbayar di luar U. Ekor
recovery/OTG tak-terkuantifikasi di luar titik/rentang/
envelope, jangan dijumlah ke L. Kontrol vs unbrick
terpisah; karangan gugur.

## Vonis

**Δ0 titik+rentang+envelope semua: K 15,75% [5,05–28,68 joint]
Δ0, L 0,13% [0,02–0,40] Δ0, U 0,67% [mekanis 0,214–1,372
bersyarat R titik; envelope longgar 0,1–2,0] Δ0;
A/g/p(sesi)/B|DA1/B/E/R Δ0.** Alasan: (1) adbd mati di cabang
hijau acuan (gadget tak terikat, adbd stop), auth wajib semua
cabang acuan (orange/debuggable pun `ro.adb.secure=1`), kunci
baru tak terkonfirmasi tanpa framework, daftar kunci dikenal
tak terbaca di recovery, hasil maks shell uid2000 caps bersih
dan `root:` ditolak non-debuggable — tetapi ekor adbd
menu-adb itu **tak pernah diberi massa** di L/envelope, jadi
menutupnya tidak mencabut angka apa pun dan tidak menambah
massa: Δ0 angka, perubahan kualitatif saja. Ekor menyempit
dari "permukaan adbd belum dibedah" menjadi "tertutup pada
cabang hijau acuan; sisa kondisional hanya orange/debuggable
∧ kunci dikenal terbaca ∧ shell uid2000 terbukti bisa ke
partisi (avtab belum diparse, state/build unit tak
diketahui)" — sisa itu tetap tak-terkuantifikasi di luar
angka. (2) Pola `EVP_PKEY_cmp` bukan-nol→authorized
(CVE-2026-0073 pola, label Android 12 inferensi) terbukti
instruksi di acuan tapi **mati konteks, massa nol** semua
komponen+envelope: konjungsi syaratnya (gadget terikat ∧
STLS ∧ daftar kunci non-kosong terbaca) mati di acuan
hijau+daftar kosong, hasil maksimumnya shell uid2000 bukan
root/unbrick. Memberi massa envelope tanpa
P(orange)×P(kunci terbaca)×P(shell→partisi) = karangan
basis; ketiganya tak terukur dari bahan. (3) Platform nol
material baru; tak ada fakta TXWIN/signer/sesi/slot/OTA/
unlock/capture (A/g/B|DA1/L/R Δ0); E/K/U turunan Δ0.
Rentang tak dipersempit: state unit, avtab, kesamaan build
tetap tak diketahui. Angka tetap judgment terstruktur
panel-panel lama, bukan posterior terukur.

## R1

- DeepSeek: Δ0 semua titik+rentang+envelope, aritmetika
  eksak (B 15,708, K 15,750146, E 0,512939, U 0,672080).
  Kontribusi: jawaban (a)/(b) paling bersih — ekor tanpa
  massa = Δ0, pola EVP massa nol mati konteks. Penentu
  pertamanya dikoreksi C2: "signer DA1 biaya SLA" campur
  gerbang (g ≠ SLA).
- Groq-qwen (suara pertama qwen sejak cap/effort diubah):
  Δ0 semua. Overclaimnya **gugur** (C2): "orange ⇒ massa
  langsung muncul di L/E" (orange saja tak cukup);
  "definitif/mustahil/dead code" absolut (state/avtab tak
  diketahui); pola EVP dibaca "bypass kunci baru" (padahal
  iterasi kunci dikenal); label tahap salah (recovery
  "pre-DA", B "berbasis DA2/SLA", p(sesi)/B|DA1
  "probabilitas bisnis pihak ketiga", R "bug hardware");
  tabel tanpa K, envelope tanpa rentang mekanis.
- Groq-gptoss (keluar sesudah tiga 429 TPD): usul
  p(sesi) 0,93→0, B|DA1/B/K/E/U→0. Premisnya **gugur total**
  (diverifikasi koordinator, diakui sendiri di R3):
  p(sesi) adalah faktor sesi DA di produk B|DA1
  (0,40×0,93×0,85×0,90), bukan sesi adbd — adbd mati tak
  menyentuhnya; L dibaca "latency" (padahal
  L_slot+L_ota+L_unlock); aritmetikanya pun tak konsisten
  (K→A=0,05% ditulis Δ−15,75→0; U=0 padahal L,R>0;
  E sisa A dibulatkan hilang). Jawaban (a)/(b)-nya sendiri
  (ekor tanpa massa, EVP mati konteks) justru Δ0 —
  bertentangan dengan tabelnya.
- Gemini 429 kuota, OpenRouter 429: nol suara R1.

Koreksi C1–C3 (diverifikasi balik ke laporan brutal30):
C1 usul koordinator Δ0 semua + ekor menyempit kualitatif,
sisa kondisional tetap di luar angka.
C2 overclaim dua suara Δ0 digugurkan, angka Δ0 dinilai
terpisah (termasuk campur-gerbang DeepSeek).
C3 pola CVE massa nol: konjungsi syarat mati konteks,
produk tiga peluang tak terukur, label CVE inferensi pola.
Usul gptoss R1 belum masuk C1–C3 (keluar sesudah R2 jalan);
koreksinya diberikan eksplisit di prompt R3-gptoss.

## R2

- DeepSeek terima C1–C3 penuh, Δ0 semua (retry; pertama
  terpotong 171 char). Penentu usulnya dinilai ulang
  koordinator: parse avtab murah tapi hanya menutup sisa
  kondisional, bukan gerbang angka; "baca daftar kunci via
  recovery/OTG" bukan penentu murah yang sah dirumuskan
  tanpa jalur baca terbukti — observasi donor yang benar.
- Groq-qwen terima C1–C3, Δ0 semua. Cacat tabelnya:
  envelope 0,1–2,0 ditempel ke baris A juga (itu envelope
  U) — salah tempat, angka Δ0 tetap. Mengulang prompt di
  kepala jawaban (buang token, bukan cacat substansi).
- Gemini 429, Groq-gptoss 429 TPD, OpenRouter 429: nol
  suara R2 selain dua di atas. Dissent R1 (gptoss) belum
  menjawab koreksi di R2 karena 429 — dijawab di R3.

## R3

- DeepSeek verifikasi aritmetika eksak penuh, terima
  bersyarat. Cacat 1-nya **gugur** (pengulangan panel29):
  p(sesi) memang masuk B|DA1 lewat produk faktornya, bukan
  ambigu/hilang. Cacat 2–3 (koefisien E tanpa dasar di
  sintesis, envelope bukan turunan) catatan epistemik lama
  yang sah, bukan gerak angka.
- Gemini (kuota pulih) verifikasi aritmetika eksak, terima
  sintesis. Cacatnya sebagian gugur: A dibaca "kegagalan
  adbd" (A=TXWIN pra-DA, bukan adbd) dan korelasi negatif
  A–B diklaim tanpa basis; penentu JTAG/raw-key userdata
  di luar cakupan software-only — karangan penentu, gugur;
  fstab/FBE sudah terbukti di bahan, bukan penentu baru.
- Groq-gptoss verifikasi aritmetika cocok, terima sintesis,
  dan **mengakui sendiri** tiga kesalahan R1-nya (label
  p(sesi), L latency, U=0 mustahil) — dissent R1 resmi
  gugur oleh penulisnya. Penentunya generik
  (mitigasi/kepatuhan/kompleksitas) — karangan, gugur.
- Groq-qwen **menolak** sintesis atas "inkonsistensi
  aritmetika" — gugur premis: A=0,05% dibaca 0,05 (5%),
  sehingga K/E/U hitungannya (19,92/0,91/1,07) salah
  satuan persen; dengan A=0,0005 aritmetika sintesis eksak
  (tiga verifikasi lain + hitung ulang koordinator).
  Penentunya mencampur STLS/adbd ke B|DA1 — salah tahap,
  gugur. Bukan dissent substansi.
- OpenRouter 429: nol suara. Sintesis berdiri dari R1 tiga
  suara (dua Δ0, satu usul gugur premis+diakui penulisnya)
  + R2 dua penerimaan + R3 tiga verifikasi terima, dissent
  substansi nol.

## Sintesis koordinator

- Titik final = jangkar panel29 persis: A 0,05%
  [0,01–0,30], g 0,561 [0,36–0,73], p(sesi) 0,93
  [0,85–0,99], B|DA1 28% [14–39] (produk 28,458),
  B 15,71% [5,04–28,47], **K 15,75% [5,05–28,68 joint]**,
  S_pre 0,20 S_DA 0,09 Q_pre 0,40 Q_DA 0,36,
  E 0,513% [0,164–0,946], **L 0,13% [0,02–0,40]**,
  R 0,03% [0–0,15], **U 0,67% [mekanis 0,214–1,372
  bersyarat R titik; envelope longgar 0,1–2,0]**.
  ΔK 0,00pp, ΔL 0,00pp, ΔU 0,00pp vs panel29. Jangan
  kutip presisi; rentang K joint-aritmetika, U mekanis,
  envelope U beda status, bukan CI bersama. Dissent
  substansi: nol (usul gptoss diakui gugur penulisnya;
  penolakan qwen salah satuan persen).
- Yang tertutup offline run ini: permukaan adbd ramdisk
  cabang menu-adb (hijau gadget mati, auth semua cabang,
  kunci tak terbaca, shell uid2000, root: ditolak, jdwp
  stub, remount/verity absen) dan pola EVP_PKEY_cmp
  terpetakan mati-konteks. Jangan dibedah ulang tanpa
  bahan build/state baru; sisa kondisionalnya hanya
  avtab + state unit.
- Yang bergerak: tidak ada angka; ekor recovery menyempit
  kualitatif. Yang diam: semua komponen. Gerbang hidup
  tetap g (signer DA1), QMU discard-vs-stop, capture R,
  transport/init-brick sisa sesi, ekor OTG + sisa
  kondisional adbd di luar L.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar yang sudah terjadi — tahap gagal +
  identitas DA + capture ada/tidak (bit g+R termurah;
  DA teridentifikasi 0x7024 ⇒ g=0, K≈A≈0,05%, U≈0,16%;
  capture utuh+SLA PASS seunit ⇒ R hidup biner);
  (2) parse avtab SELinux acuan offline (murah; menutup
  atau membuka sisa kondisional shell→partisi, nol gerak
  angka yang diharapkan); (3) uji donor segenerasi satu
  paket: QMU tulis gap/ROM done vs stop + urutan sesi
  ram_test 0/0→boot_to + observasi recovery donor
  (enumerasi ADB hijau vs orange, kunci terdaftar terbaca
  atau tidak — observasi saja) + runtime musb adb-vs-OTG
  (donor, bukan unit brick); (4) state unit brick yang sah
  terbaca (verifiedbootstate/build) bila jalur sah muncul
  — jangan dahulukan (1)–(3), dan jangan beri massa sisa
  kondisional sebelum (2)+(3)+(4) bersamaan.
- Pelajaran panel: qwen akhirnya bersuara dengan
  reasoning_effort=none cap 1,8k (low habis reasoning,
  cap 4k kena OTPM) — tapi kualitas label/aritmetika
  persennya lemah, perlakukan sebagai suara cek kasar;
  Gemini kuota pulih di R3; Groq-gptoss TPD makin mengikat
  (R1 tiga 429, R2 hilang, R3 cap kecil + tunggu) dan
  kesalahan label tahapnya kelas baru (p(sesi) adbd,
  L latency) — definisi terkunci wajib diulang tiap ronde;
  OpenRouter tetap 429 harian. DeepSeek cap14k R1 langsung
  keluar, R2 cap9k bisa terpotong. Karangan yang gugur
  konsisten kelasnya: salah label tahap, absolut
  definitif/mustahil, massa tanpa basis, penentu di luar
  cakupan. Token DeepSeek tercatat 18.190, kumulatif
  6.877.316 + tak tercatat.
