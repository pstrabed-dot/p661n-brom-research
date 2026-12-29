# Brutal13 — Panel debat R1+R2+R3 atas hasil brutal12 — 29 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli. Bahan:
`brutal12-panel.md` (jangkar: kontrol ±2,5–9,3% tengah ±5,3%,
unbrick gratis ±0,1–1,6% tengah ±0,42%, g≈0,47),
`brutal12-policy-imgauth.md` (auth hidup semua, default sama
keras, sboot/sec-type compiled-in 0x11), `brutal12-da2023.md`
(kandidat kedua, peta wrap berpindah, signer tak terputus),
`brutal12-cakupan99.md` (99% permukaan host pra-auth saja),
`brutal12-platform.md` (nol material baru). Transkrip mentah panel dikecualikan dari repo. Materi publik anonim, tanpa token/data
pribadi, prompt hanya penilaian gerbang/probabilitas.

Peserta + setting: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router reasoning_effort=max (3/3 ronde); Gemini
`gemini-3-flash-preview` thinkingLevel=high; Groq
`openai/gpt-oss-120b` + `qwen/qwen3.8-27b`
reasoning_effort=high; OpenRouter
`nvidia/nemotron-3.5-lightning:free` reasoning.effort=max.
Label nama disuntik runner semua ronde.

Token DeepSeek (kuota 100M sekali pakai): panel13 R1 30.794 +
R2 32.503 + R3 33.419 = **96.716**; kumulatif tercatat
238.110+96.716 = **334.826**. Lainnya panel13: Gemini 26.446;
GPT-OSS 31.574 tanpa satu pun keluaran (R1 kosong cap
reasoning 12.000, R2 429 TPD, R3 kosong cap 16.384); Qwen
18.151 (R1 429 TPD, R2 kosong cap 16.384, R3 429 OTPM);
Lightning 47.216 (R1 terpotong cap, R3 terpotong).

Definisi dikunci di prompt: A kontrol pra-DA; g2024 =
P(DA1 terbukti Nov-2024 lolos D7+D5 di unit ini) epistemik
generasi signer; g_eff = P(min. satu kandidat 2024/2023
lolos, berurutan, reboot antar-oracle diasumsikan);
B = g_eff×B|DA1; K = 1-(1-A)(1-B); E = A·S_pre·Q_pre +
B·S_DA·Q_DA; L = L_slot+L_ota+L_unlock; R replay;
U = 1-(1-E)(1-L)(1-R). Kontrol dan unbrick dinilai terpisah;
karangan gugur.

## Vonis

**Brutal12 menggeser kontrol naik nyata, unbrick naik tipis;
satu-satunya penggerak titik adalah DA2023.** Kandidat kedua
menambah massa S2b (rotasi signer di antara Dec-2023 dan
Nov-2024: 2024 gugur D7, 2023 lolos) ke g: g_eff ≈ 0,55
lawan g2024 ≈ 0,46, Δ ≈ +8,2 poin pasca-Phoenix. Policy
auth-hidup menutup upside default-permisif/image editan dan
memangkas bobot S4 (sec longgar) 0,02→0,005, tapi nol efek
titik ke A/B/S/Q/L — Q didefinisikan atas tulis benar stok
bertanda tangan, yang lolos auth hidup. Cakupan99 dan
platform-nol nol efek titik: lubang UART/LK-closure/pasca-SLA
hanya ekor rentang, platform nol mematok L_ota=0 dan tak
menyentuh R (capture seunit). Koordinator: **kontrol
±2,8–10,1% (tengah ±5,8%), unbrick gratis ±0,1–1,7% (tengah
±0,44%, penilaian)** — dari panel12 ±2,5–9,3%/±5,3% dan
±0,1–1,6%/±0,42%. Final peserta terkuat DeepSeek orde benar
(K6,03% U0,44% sesudah koreksi satuan) tapi bobot skenarionya
dirombak tanpa dasar; Gemini/Lightning gugur, Groq tanpa
keluaran sama sekali panel ini.

## R1 — usul + serangan jangkar

- DeepSeek: terkuat. A1,8 g2024 0,506 g_eff0,556 (S4
  0,02→0,005 renormalisasi benar; ΔDA2023 +5,1 poin via
  r=0,5) B4,17 K5,90 E0,21 L0,11 U0,35, aritmetika titik
  benar. Cacat: bukti Phoenix dibuang diam-diam (g2024
  tanpa LR odds 0,85 panel12); Q dipotong ×0,75 dan
  L_unlock 0,03→0,01 tanpa fraksi/mekanisme; r=0,5 koin
  "belum terbukti P661N" salah tafsir deterministik;
  diskriminator karangan (boot LK 6 baca diklaim uji
  basic-config 0x11, padahal tak di seccfg/dump allowlist;
  0x7024+DA2024 diklaim 2023 tak naik tanpa posterior);
  serangan panel12 tercampur atribusi (campuran 0,513→0,47
  adalah LR di odds; U0,387 milik DeepSeek panel12, bukan
  koordinator 0,42).
- Gemini: A2,0 (+0,2 titik dari UART belum dibedah),
  g2024 0,493 (S4 0,02×0 — bobot dipertahankan, kondisional
  dinolkan, terbalik dari policy), g_eff0,51 (+1,7 poin
  "celah transmisi/korupsi" karangan; g epistemik signer,
  bukan undian transmisi), Q0,30/0,25 potongan arbitrer,
  K5,75 U0,37 orde benar. Diskriminator karangan: "ID=
  0x7024" (itu kode error D7, bukan ID DA), g_eff<10%,
  UART ya→A15%.
- GPT-OSS kosong cap reasoning; Qwen 429 TPD; Lightning
  terpotong, g=mix×g2024 dobel-hitung. Gugur.

Koreksi C1–C6: LR Phoenix di odds, tak boleh hilang; Q/L_unlock
kembali tanpa fraksi permisif; S4 bobot turun bukan g|S4=0;
r=P(rotasi-di-antara|S2 & 2024 gagal) deterministik;
diskriminator LK/UART/0x7024 diluruskan; platform nol tak
menekan R.

## R2 — saling serang

- DeepSeek: menerima C1–C6 semua. r=1, Δ+11,0 poin,
  g2024 0,465 g_eff0,575 B4,31 — tapi K6,11 dari A+B
  (benar 6,03), E tetap 0,26 padahal B naik (benar 0,284),
  U tetap 0,42 (benar ±0,44), rentang sempit tak jujur
  (U0,34–0,51). Posterior diskriminator salah tiga:
  0x7024+DA2024 U tetap 0,42; Phoenix sampai SLA/flash
  g2024 hanya 0,506 (seharusnya 1 terbukti); LK hidup+slot
  sehat L_slot 0,02–0,05 (kondisional seharusnya orde
  P(boot|sehat) puluhan persen).
- Gemini: serangan C1/C2/C4/C5 sah, tapi tabel salinan
  jangkar (g_eff0,527 tapi B3,5 K5,3 U0,42 tak ikut),
  campuran dirombak S2 g2024=0/S3=0 tanpa dasar,
  Δ=w_S2 penuh ditempel ke g2024 pasca-LR tanpa posterior,
  posterior (i)/(iii) K/U tak berubah. Gugur sebagai angka.
- GPT-OSS 429 TPD; Qwen kosong cap lagi; Lightning
  karangan (campuran S1=0,40×A dsb). Gugur.

Koreksi M1–M5: K overlap + E/U hitung ulang bila B berubah;
S2 dipecah S2a kunci sama/S2b rotasi di antara/S2c lebih tua
dari 2023 (r<1 sebesar S2c); LR Phoenix utk g_eff lebih
lemah dari g2024 (Phoenix tak terbukti mencoba 2023);
posterior diskriminator hitung semua turunan; policy/
cakupan/platform nol efek titik.

## R3 — revisi final

- DeepSeek: B4,31 K6,03 E0,284 U0,44 orde dan aritmetika
  inti benar, tapi satuan runtuh di tabel (L_slot50%
  L_ota20% L_unlock3% R3% U44% — faktor dekomposisi
  L_slot mislabel jadi L_ota, persen/fraksi tercampur lagi)
  dan bobot skenario dirombak tanpa dasar (S1 0,355→0,20,
  S2 total 0,3825, g|S3 0,1→0,335) demi mempertahankan
  g_eff0,575 dengan r=0,446. Posterior (i) g_eff21,6%
  K3,39% U0,37% masuk akal dari bobotnya; (ii) U52,2%
  salah hitung (benar ±0,55%); (iii) U72% salah satuan+
  rumus (benar ±0,81–0,84%). Final sah terkuat sesudah
  koreksi satuan, bobotnya ditolak.
- Gemini: definisi skenario terbalik (S1 legacy 2024
  gagal, S3 rotasi pasca-2024 g=1 dua-duanya), g_eff83,9%
  Δ42,9 poin karangan, L_slot13%/L_ota3% satuan kacau,
  K7,98% U0,57% tak terderivasi dari fakta. Gugur.
- Lightning terpotong karangan. GPT-OSS kosong cap ketiga
  kalinya, Qwen 429. Groq panel ini nol keluaran.

## Sintesis koordinator

- Campuran pra-Phoenix (bobot panel12, S4 0,02→0,005
  renormalisasi): S1 0,355, S2a kunci sama 0,102, S2b
  rotasi di antara 0,076, S2c lebih tua dari 2023 0,025
  (r=0,75 [0,6–0,85]: kandidat 2023 pendahulu langsung
  satu lineage, signer pra-Dec-2023 mungkin tapi lebih
  kecil), S3 0,437 (g=0,1 dua kandidat), S4 0,005.
  g2024 pra=0,505, g_eff pra=0,581, Δpra=+7,6 poin.
  Phoenix gagal tahap/ID tak diketahui: LR odds 0,85 hanya
  pada massa g2024=1 (Phoenix tak terbukti mencoba 2023,
  jadi massa S2b tak tertekan) → posterior S1 0,326,
  S2a 0,093, S2b 0,082, S2c 0,027, S3 0,466, S4 0,005;
  **g2024≈0,46 [0,30–0,65], g_eff≈0,55 [0,36–0,73]**,
  Δpasca=+8,2 poin.
- A 1–3% (1,8; UART/cakupan hanya ekor), B|DA1 5–10%
  (7,5; sama dua generasi, handler RPMB/error-SHA inert),
  B 1,9–7,3% (4,1), **K 2,8–10,1% (5,8)**. S_pre 0,20,
  S_DA 0,09, Q_pre 0,40, Q_DA 0,36 (policy tak memotong Q;
  auth hidup hanya menutup jalur image editan yang memang
  tak pernah di dalam Q), E 0,05–1,1% (0,28: 0,144+0,133).
  L_slot 0,10% (0,02×0,10×0,50), L_ota 0, L_unlock 0,03,
  L 0,02–0,40% (0,13). R 0–0,15% (0,03; platform nol tak
  menyentuhnya). **U 0,1–1,7% (0,44)**. Carlcare jasa
  berbayar di luar unbrick gratis, tidak dihitung.
- Penentu termurah, nilai kondisional eksplisit:
  (1) Bukti Phoenix tahap+identitas DA — 0x7024 dengan
  DA=2024 teridentifikasi ⇒ g2024=0, g_eff=0,15 (S2b lawan
  S2c+S3-rotasi), K≈2,9%, U≈0,34% (DA2023 menahan U di atas
  0,30% panel12 tanpa kandidat kedua); sampai SLA/flash
  DA2024 ⇒ g=1, B=7,5%, K≈9,2%, U≈0,55%. (2) Satu boot LK
  terencana 6 command baca murni — LK hidup+slot lain
  terbukti sehat ⇒ L_slot kondisional ≈50%, U kondisional
  ≈0,84%; LK tak tercapai mematok L≈0,03%. Boot LK tidak
  menguji basic-config/S4. (3) Xref sakelar USB-UART
  offline — hanya menggerakkan ekor A, magnitudo apa pun
  sebelum xref adalah karangan. (4) Donor segenerasi
  signer / uji kandidat 2023 di donor.
- Pelajaran panel: DA2023 adalah penggerak titik pertama
  sejak TXWIN/gerbang-g — tapi nilainya seluruhnya massa
  S2b, dan r=1 (DeepSeek R2) maupun Δ42,9 poin (Gemini R3)
  sama-sama karangan; S2c wajib ada. Kekeliruan satuan
  persen/fraksi muncul lagi di final DeepSeek+Gemini
  (U44%, L_slot50%) — aritmetika tetap wajib diverifikasi
  koordinator. Q dipotong karena auth hidup dua peserta R1
  walau definisi Q atas tulis benar; definisi dikunci di
  prompt belum cukup, harus diuji di koreksi. Groq nol
  keluaran tiga ronde (cap reasoning + 429 bergantian) —
  panel berikut Groq jangan diandalkan; Lightning tetap
  salinan/karangan/terpotong.
