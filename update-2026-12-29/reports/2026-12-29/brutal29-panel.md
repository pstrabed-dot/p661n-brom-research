# Brutal29 — Panel debat R1+R2+R3 atas 2 sudut brutal29 — 30 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli, tanpa
payload/PoC. Bahan: `brutal29-da-generasi-diff.md`,
`brutal29-samsung-dispatcher.md`. Jangkar panel28: A 0,05%
[0,01–0,30], g 0,561 [0,36–0,73], p(sesi) 0,93 [0,85–0,99],
B|DA1 28% [14–39] (produk 28,458→judgment floor 28),
B 15,71% [5,04–28,47], K 15,75% [5,05–28,68 joint],
S_pre 0,20 Q_pre 0,40 S_DA 0,09 Q_DA 0,36,
E 0,513% [0,164–0,946], L 0,13% [0,02–0,40],
R 0,03% [0–0,15], U 0,67% [mekanis 0,214–1,372 bersyarat R
titik; envelope longgar 0,1–2,0]. Transkrip `panel29-raw/`
(prompt-r1/r2/r3, keluaran+meta ter-anonimkan org/user-id
diganti ANON, `run_panel29.py`). Materi ke panel hanya teknis
anonim unit brick, tanpa nama/token; R1 fakta mentah tanpa
vonis koordinator. Prompt hemat: batas 450/350/300 kata, cap
DeepSeek R1 12k (kosong→retry 14k keluar), R2 9k, R3 9k
(kosong→retry 14k keluar), Gemini 8k, Groq-gptoss 8k,
Groq-qwen 1,8k-low, OpenRouter 6k; DeepSeek/Gemini high,
Groq medium (qwen low).

Peserta: DeepSeek `hms/deepseek-v4.1-flash-free` via 9Router
127.0.0.1:20128 high (R1+R2+R3 keluar, R1/R3 via retry),
Gemini `gemini-3-flash-preview` thinkingLevel=high (R1 keluar
— kuota pulih sesudah panel28 — R2+R3 429 kuota), Groq
`openai/gpt-oss-120b` medium 8k (R1 keluar; R2 429 TPD;
R3 429 TPD dua kali lalu keluar sesudah tunggu reset),
Groq `qwen/qwen3.8-27b` low (HTTP 200 tapi kosong R1+R2+R3:
cap 1.800 habis reasoning_tokens 1.800, nol teks), OpenRouter
ultra→lightning 429 free-models-per-day semua ronde.
Suara hidup: R1 tiga, R2 satu (DeepSeek), R3 dua.

Token DeepSeek (100M sekali pakai, usage estimated): R1 retry
12.995 + R2 7.566 + R3 retry 5.580 = **26.141 tercatat panel
ini**; kumulatif 6.832.985+26.141 = **6.859.126** + tak
tercatat (R1 pertama kosong cap12k dan R3 pertama kosong cap9k,
usage kosong dua-duanya; + tak tercatat lama
panel19/20/23/24/27/28). Lainnya: Gemini R1 5.184; Groq-gptoss
R1 5.096 + R3 1.881 = 6.977; Groq-qwen usage tercatat
3.499+2.751+2.402 tapi nol keluaran; OpenRouter nol.

Definisi dikunci sama panel28: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer); B=g×B|DA1;
K=1-(1-A)(1-B); E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R). SLA berbayar di luar U. Ekor
recovery/OTG tak-terkuantifikasi di luar titik/rentang/
envelope, jangan dijumlah ke L. Kontrol vs unbrick
terpisah; karangan gugur.

## Vonis

**Δ0 titik+rentang semua: K 15,75% [5,05–28,68 joint] Δ0,
L 0,13% [0,02–0,40] Δ0, U 0,67% [mekanis 0,214–1,372
bersyarat R titik; envelope longgar 0,1–2,0] Δ0;
A/g/p(sesi)/B|DA1/B/E/R Δ0.** Alasan: (1) Diff generasi DA
menutup pertanyaan, bukan membuka tuas: signer K2 + modulus
SLA sama (g Δ0, tak ada kandidat baru), permukaan pra-SLA
2023 tak lebih longgar kecuali satu baca-status RPMB, latch/
wrap/recv/sesi ram_test 0/0 identik (p(sesi)/B|DA1 Δ0), dan
seluruh kelonggaran 2023 (register r/w allowlist 6 alamat,
meta_boot_flag, tanpa bounds write_otp/set_rsc) duduk
pasca-SLA di balik gerbang yang sama — keadaan di mana flash
penuh 2024 pun sudah tersedia, jadi bukan tuas free-unbrick
dan tak menggeser B|DA1 yang menilai kontrol pra-SLA.
Overflow ram_test 2023 mensyaratkan init_dram sukses lalu
pattern destruktif yang melatch, di luar urutan sesi sah.
Hardening 2024 juga tak mencabut opsi pasangan 2023 (signer
sama, pasangan terpaku hash), jadi arah "generasi baru lebih
ketat ⇒ B|DA1 turun" salah logika kandidat. (2) Dispatcher
Samsung 2026 terpangkas 24→8 cmd terverifikasi independen
tapi vendor/build lain, tak transferable ke unit acuan 2025,
dan yang menentukan justru tak berubah: gerbang D7→D5,
TXWIN RX/EP0 tanpa clamp baru, cacat indeks string
GET_DESCRIPTOR masih ada — konfirmasi lineage, bukan bukti
kontrol pra-DA (A sudah 0,05% karena akumulasi/bootstrap
tertutup di kode acuan; OOB-read/crash descriptor bukan
kontrol), dan bukan bukti patch CVE. Motif pemangkasan tak
terbedakan dari satu build. (3) Tak ada fakta slot/OTA/
unlock (L Δ0) atau capture (R Δ0); E/K/U turunan Δ0.
Rentang tak dipersempit: handler bersama belum di-diff
baris-per-baris, identitas 6 alamat allowlist belum
terverifikasi, motif Samsung belum terbedakan. Angka tetap
judgment terstruktur panel-panel lama, bukan posterior
terukur.

## R1

- DeepSeek: Δ0 semua titik+rentang, aritmetika eksak
  (B 15,708, K 15,750146, E 0,512939, U 0,672080).
  Kontribusi: pemisahan terbukti/dugaan paling bersih.
  Satu overclaim kecil dikoreksi C2: "2024 K1 lebih ketat"
  belum terbukti (rotasi OEM, arah tak terpetakan).
- Gemini: Δ0 semua titik+rentang. Kontribusi: suara Δ0
  independen kedua + paritas DA2/SLA. Overclaimnya
  **gugur** (C2): hardening Samsung "menekan batas atas
  B|DA1" (vendor lain, tahap preloader≠DA); "gerbang USB
  masih terbuka" (descriptor OOB-read/crash ≠ kontrol, A
  kecil karena bootstrap tertutup); recv-DMA tanpa cek
  actual sebagai "vektor baru" penahan E (wrap lama, sudah
  basis B|DA1); "token SLA identitas statis" karangan
  (modulus identik ≠ token statis); K2 "valid global
  MT6833" dan "DA2 mustahil" absolut. Daftar penentunya
  mengulang temuan, bukan penentu — diabaikan.
- Groq-gptoss: usul B|DA1 28→20% [12–30], B 11,2, K 11,3,
  E 0,368, U 0,53 (aritmetika usulnya sendiri benar).
  Premisnya **gugur** (C1): "6 entry pre-SLA 2023 hilang"
  salah fakta (DA2 pra-SLA identik 7 entri; ekstra DA1
  tepat 1 baca-status; 6 = alamat allowlist pasca-SLA);
  ekstra pasca-SLA dibaca sebagai vektor bypass otorisasi
  padahal di balik gerbang SLA; bounds write_otp/set_rsc
  dicampur celah ram_test; pemangkasan Samsung dipakai
  memperkuat penurunan B|DA1 (tak transferable). Daftar
  "cacat"-nya karangan baru (magic-string validator, race
  init_dram) — gugur, tak dipakai.
- Groq-qwen kosong (cap habis reasoning), OpenRouter 429:
  nol suara.

Koreksi C1–C3 (diverifikasi balik ke 2 laporan):
C1 usul turun B|DA1 gugur premis di atas + logika kandidat:
hardening 2024 tak mencabut pasangan 2023, B|DA1 dinilai
atas kandidat terbaik pra-SLA.
C2 overclaim dua suara Δ0 digugurkan, angka Δ0 dinilai
terpisah (termasuk K1-lebih-ketat DeepSeek).
C3 usul koordinator Δ0 titik+rentang semua, rentang tak
dipersempit (alasan vonis).

## R2

- DeepSeek terima C1–C3 penuh, Δ0 semua. Penentu usulnya
  dinilai ulang koordinator: identitas 6 alamat MMIO
  nilai rendah untuk U (pasca-SLA saja, bukan urutan
  pertama); diff handler bersama/assert 2024 penutup
  pengecualian nilai rendah-sedang.
- Gemini 429 kuota, Groq-gptoss 429 TPD, Groq-qwen kosong,
  OpenRouter 429: nol suara R2 selain DeepSeek. Dissent
  R1 (gptoss) belum menjawab C1 di R2 karena 429 — dijawab
  substansi di R3.

## R3

- DeepSeek verifikasi aritmetika eksak penuh, terima
  sintesis sebagai estimasi terkalibrasi bukan probabilitas
  tervalidasi. Cacat sahnya diterima sebagai catatan
  epistemik lama: rentang bukan CI/joint terukur (korelasi
  tak ditetapkan; label joint K = aritmetika rentang),
  envelope U beda status dari rentang mekanis, pembulatan
  sentral tak eksak untuk rekonstruksi. Satu koreksi:
  p(sesi) memang masuk B|DA1 lewat produk faktornya
  (0,40×0,93×0,85×0,90), bukan di luar model; dan penentu
  usulnya "apakah longgar 2023 terjangkau pra-SLA" sudah
  terjawab registry brutal29 (tidak, kecuali baca-status)
  — bukan penentu baru.
- Groq-gptoss (keluar sesudah dua 429 TPD + tunggu):
  verifikasi aritmetika cocok (E dibulatkan 0,005128 vs
  eksak 0,005129). Label "TOLAK" tapi isi cacat 1–2
  menyetujui C1/C2 (usul 20% tak terbenarkan, overclaim
  tak didukung) — kekeliruan label seperti panel28, bukan
  dissent substansi. Cacat 3-nya kacau/bertentangan
  sendiri dan penentunya generik (remediasi allowlist,
  kebijakan kontraktual) — karangan, gugur.
- Gemini/OpenRouter 429, Groq-qwen kosong: nol suara.
  Sintesis berdiri dari R1 tiga suara (dua Δ0, satu usul
  gugur premis) + R2 penerimaan + R3 dua verifikasi,
  dissent substansi nol.

## Sintesis koordinator

- Titik final = jangkar panel28 persis: A 0,05%
  [0,01–0,30], g 0,561 [0,36–0,73], p(sesi) 0,93
  [0,85–0,99], B|DA1 28% [14–39] (produk 28,458),
  B 15,71% [5,04–28,47], **K 15,75% [5,05–28,68 joint]**,
  S_pre 0,20 S_DA 0,09 Q_pre 0,40 Q_DA 0,36,
  E 0,513% [0,164–0,946], **L 0,13% [0,02–0,40]**,
  R 0,03% [0–0,15], **U 0,67% [mekanis 0,214–1,372
  bersyarat R titik; envelope longgar 0,1–2,0]**.
  ΔK 0,00pp, ΔL 0,00pp, ΔU 0,00pp vs panel28. Jangan
  kutip presisi; rentang K joint-aritmetika, U mekanis,
  envelope U beda status, bukan CI bersama. Dissent
  substansi: nol (label TOLAK gptoss R3 tanpa isi dissent).
- Yang tertutup offline run ini: diff generasi DA
  2023↔2024 (latch/wrap/pra-SLA identik, kelonggaran 2023
  pasca-SLA saja, pasangan 2023 redundan, utama tetap
  2024 terbukti) dan pemangkasan dispatcher Samsung 2026
  terverifikasi independen (24→8, D7→D5/TXWIN/descriptor
  tak berubah, bukan peta patch CVE, motif tak divonis).
  Keduanya jangan dibedah ulang tanpa bahan generasi/
  build baru.
- Yang bergerak: tidak ada. Yang diam: semua. Gerbang
  hidup tetap g (signer DA1), QMU discard-vs-stop,
  capture R, transport/init-brick sisa sesi, ekor
  recovery/OTG di luar L, celah adbd menu-adb panel28.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar yang sudah terjadi — tahap gagal +
  identitas DA + capture ada/tidak (bit g+R termurah;
  DA teridentifikasi 0x7024 ⇒ g=0, K≈A≈0,05%, U≈0,16%;
  capture utuh+SLA PASS seunit ⇒ R hidup biner);
  (2) bedah offline permukaan service adbd ramdisk cabang
  menu-adb (murah; hanya berarti digabung P(orange unit));
  (3) uji donor segenerasi satu paket: QMU tulis gap/ROM
  done vs stop + urutan sesi ram_test 0/0→boot_to +
  runtime musb cabang adb-vs-OTG state diketahui (donor,
  bukan unit brick); (4) penutup pengecualian brutal29
  murah nilai rendah: identitas 6 alamat allowlist
  pasca-SLA 2023 + diff isi handler bersama/assert 2024 +
  satu build Samsung 2025/2026 lain pembeda motif
  pemangkasan — nol gerak probabilitas yang diharapkan,
  jangan dahulukan (1)–(3).
- Pelajaran panel: Gemini kuota pulih R1 lalu 429 lagi;
  Groq-gptoss TPD jadi pengikat baru (R2 hilang, R3 perlu
  tunggu reset); Groq-qwen cap 1,8k sekarang habis
  reasoning tanpa teks (bukan 429) — cap/effort-nya perlu
  diubah bila mau suara qwen lagi; OpenRouter tetap 429
  harian. DeepSeek cap12k R1 dan cap9k R3 masih bisa
  kosong, retry 14k yang keluar dua-duanya. Karangan yang
  gugur konsisten kelasnya: membaca pasca-SLA sebagai
  pra-SLA, transfer vendor/tahap lain, overclaim absolut.
  Token DeepSeek tercatat 26.141, kumulatif 6.859.126 +
  tak tercatat.
