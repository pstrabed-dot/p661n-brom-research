# Brutal14 — Panel debat R1+R2+R3 atas hasil brutal13 — 29 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli. Bahan:
`brutal13-panel.md` (jangkar kontrol ±2,8–10,1% tengah ±5,8%,
unbrick gratis ±0,1–1,7% tengah ±0,44%), `brutal13-usb-uart.md`
(UART mati log saja), `brutal13-lk-closure.md` (closure host
358/2.242), `brutal13-recovery-dalam.md` (.map taint
pra-signature + anti-crack), `brutal13-platform.md` (nol).
Transkrip `panel14-raw/` (prompt-r1/r2/r3, keluaran+meta per
peserta, `run_panel14.py`). Materi publik anonim, tanpa
token/data pribadi, prompt hanya gerbang/probabilitas.

Peserta+setting: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router reasoning_effort=max (3/3); Gemini
`gemini-3-flash-preview` thinkingLevel=high (3/3); Groq
`openai/gpt-oss-120b`+`qwen/qwen3.8-27b` reasoning_effort=high
(R1 saja: GPT-OSS 429 TPD, Qwen kosong cap reasoning 16.384;
sesudah 429 Groq tidak dipanggil lagi R2/R3); OpenRouter
`nvidia/nemotron-3.5-lightning:free` reasoning.effort=max
(R1 kosong cap 16.000, R2/R3 keluar). Label nama disuntik runner.

Token DeepSeek (100M sekali pakai): R1 38.831 + R2 26.053 +
R3 34.048 = **98.932**; kumulatif 334.826+98.932 = **433.758**.
Lainnya: Gemini 15.875; Groq Qwen 18.725 tanpa keluaran,
GPT-OSS 429; Lightning 44.876.

Definisi dikunci: A kontrol pra-DA; g2024/g_eff gerbang signer
DA1; B=g_eff×B|DA1; K=1-(1-A)(1-B); E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R). Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**Brutal13 tidak menggeser titik kontrol maupun unbrick.**
Empat fakta semuanya nol titik: UART menghapus kandidat bernama
UART-RX dari ekor A (massa UART tak pernah didekomposisi, jadi
batas atas A tak bisa diturunkan angka); closure LK menaikkan
keyakinan + menghapus kandidat bernama ekor S/L (358/2.242
fraksi fungsi, bukan probabilitas; LK pasca-DA, nol A/K);
recovery .map adalah permukaan bernama baru ΔE_rec≥0
tak-terkuantifikasi di dalam gerbang recovery-terjangkau
(bukan S_DA, bukan terbukti nol, tak masuk titik E), anti-crack
memotong sub-jalur SD-update pasca-boot yang di luar definisi
L panel13 (potongan butuh P(reason aktif|recovery) tak
diketahui); platform nol nol titik+ekor, R tak tersentuh.
Koordinator: **kontrol ±2,8–10,1% (tengah ±5,8%; aritmetika
titik eksak B=4,125% memberi K=5,85%, selisih pembulatan
panel13 bukan pergeseran), unbrick gratis ±0,1–1,7% (tengah
±0,44%, penilaian)**. Rentang = joint panel13, bukan produk
endpoint independen. DeepSeek terkuat 3 ronde; Gemini R1/R2
karangan magnitudo, R3 menerima koreksi; Lightning R2 aritmetika
salah, R3 salinan benar; Groq nol keluaran lagi.

## R1

- DeepSeek: semua nol titik/rentang, −kandidat bernama ekor,
  aritmetika benar K5,8 U0,44. Serangan label rentang sah
  (endpoint B bawah 1,8 bukan 1,9; E/U endpoint ≠ rentang
  joint). Cacat kecil: ".map nol E" terlalu keras (bukan
  terbukti nol), anti-crack "di luar L" tanpa sub-jalur
  pasca-boot.
- Gemini: A1,8→1,55 atas 3→2,5, anti-crack potong L20%,
  S_pre dipotong "A buta tanpa RX", .map perkuat S_DA,
  F4 tahan R — semua tanpa fraksi/mekanisme, gugur.
  Diskriminator karangan: .map di kernel (sebenarnya
  userspace), menu anti-crack⇒L=0.
- GPT-OSS 429 TPD; Qwen kosong cap; Lightning kosong cap.

Koreksi C1–C9: magnitudo tanpa fraksi gugur; 16% fungsi≠
peluang; .map gerbang recovery bukan B, tak-terkuantifikasi≠
terbukti nol; anti-crack vs definisi L; TX log observabilitas
bukan RX perintah; F4≠R; rentang joint; diskriminator
diluruskan; nilai diagnosis TX.

## R2

- DeepSeek: terima C1–C9, koreksi diri ΔE_rec≥0
  tak-terkuantifikasi, anti-crack sub-jalur pasca-boot di
  luar L, tabel tetap, label rentang joint. Bersih.
- Gemini: magnitudo karangan baru (−15% permukaan RX,
  S_pre+5% TX, S_DA0,075, L_slot−25%), K=A+B+E salah rumus
  dobel-hitung, .map disebut paska-verifikasi (faktanya
  pra), E_rec diklaim tak dihitung. Gugur angka.
- Lightning: arah nol/tak-terkuantifikasi mirip DeepSeek tapi
  E dihitung pakai K5,8 menggantikan B (0,3312% ditulis
  0,28), accept/reject kacau. Gugur angka.

Koreksi M1–M6: magnitudo Gemini + rumus K; .map pra-signature
label konsisten; anti-crack definisi L; TX log tanpa
P(log terbaca)+peta keputusan tak masuk titik; rentang joint
+ titik K eksak 5,85; ekor bernama tanpa massa tak menurunkan
batas atas.

## R3

- DeepSeek final bersih: A1,8 B4,125 K5,85 E0,278 L0,13
  R0,03 U0,437→0,44, status F1–F4 persis M1–M6. Penentu
  pilihannya xref .map/anti-crack offline — termurah tapi
  nilai rendah (reachability .map sudah terbukti bedah;
  yang belum: penulis reason anti-crack + batas parser).
- Gemini: terima semua, tabel benar K5,85 U0,437; label
  L "Leaked" salah, penentu donor+xref gabungan bukan
  termurah, klaim kondisional lewati verifikasi karangan.
- Lightning: tabel salinan benar, status F1/F3
  tak-terkuantifikasi, penentu log UART bersyarat. Sah
  sebagai angka, bukan temuan.

## Sintesis koordinator

- Titik tetap panel13: A1,8% [1–3], g2024 0,46, g_eff 0,55,
  B|DA1 7,5%, B4,125%, **K5,85% titik aritmetika / ±5,8%
  penyajian [2,8–10,1 joint]**, S_pre0,20 S_DA0,09 Q_pre0,40
  Q_DA0,36, E0,278% [0,05–1,1 joint] + ΔE_rec≥0
  tak-terkuantifikasi di luar titik, L0,13% [0,02–0,40]
  (slot0,10 ota0 unlock0,03), R0,03%, **U0,44% [0,1–1,7
  joint]**. Brutal13 = penutup lubang peta (UART, closure LK,
  recovery) + platform nol; nilainya keyakinan dan ekor
  bernama yang gugur, bukan massa peluang baru. Satu-satunya
  permukaan bernama baru yang hidup di ekor: .map
  pra-signature (read-only, ke verifier, gerbang recovery)
  dan sub-jalur SD-update yang bisa dipotong anti-crack —
  dua-duanya tak terkuantifikasi dari fakta, jangan dijumlah
  ke E/L dan jangan disebut terbukti nol.
- Penentu berikutnya urut nilai: (1) bukti tahap+identitas DA
  Phoenix (menggerakkan g/K/U, posterior panel13 tetap);
  (2) satu boot LK 6 command baca murni tanpa combo UART
  (L_slot kondisional); (3) donor segenerasi/uji DA2023;
  (4) offline termurah: xref penulis reason anti-crack +
  batas parser .map (hanya memutus ekor F3); (5) log UART
  kabel khusus = diagnosis pemilik unit, nilai kondisional
  tanpa P(log terbaca) tak masuk angka.
- Pelajaran panel: peserta yang mengarang magnitudo dari
  fakta kualitatif (Gemini R1/R2: 20%, 15%, 25%) selalu
  gugur; "nol titik + ekor bernama tak-terkuantifikasi"
  adalah jawaban sah bila massa kandidat tak pernah
  didekomposisi. Groq nol keluaran dua panel beruntun
  (429+cap reasoning) — jangan andalkan; Lightning cap/
  salinan. DeepSeek max konsisten terkuat, token panel ini
  98.932.
