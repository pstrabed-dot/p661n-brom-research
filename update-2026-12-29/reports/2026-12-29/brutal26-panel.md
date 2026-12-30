# Brutal26 — Panel debat R1+R2+R3 atas 2 sudut brutal26 — 30 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli, tanpa
payload/PoC. Bahan: `brutal26-da2-sisa.md`,
`brutal26-emsg-replay.md`. Jangkar panel25: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], B|DA1 27% [14–38], B 15,15% [5,04–27,74],
K 15,19% [5,05–27,96 joint], S_pre 0,20 Q_pre 0,40 S_DA 0,09
Q_DA 0,36, E 0,495% [0,164–0,923], L 0,13% [0,02–0,40],
R 0,03% [0–0,15], U 0,65% [mekanis 0,214–1,349; envelope
longgar 0,1–2,0]. Transkrip `panel26-raw/` (prompt-r1/r2/r3,
keluaran+meta ter-anonimkan, `run_panel26.py`). Materi ke panel
hanya teknis anonim unit brick, tanpa nama/token. Prompt hemat:
fakta ringkas, batas keluaran 450/350/300 kata, cap DeepSeek
12k, Gemini 8k, Groq 12k/6k→4,5k, OpenRouter 6k; DeepSeek/
Gemini high, Groq medium (pelajaran panel25: high 8–10k kosong).

Peserta: DeepSeek `hms/deepseek-v4.1-flash-free` via 9Router lokal
high (R1+R2+R3 keluar), Gemini
`gemini-3-flash-preview` thinkingLevel=high (R1 keluar, R2 429
kuota), Groq `openai/gpt-oss-120b` medium 12k (R1 keluar, R2 429
TPD habis), Groq `qwen/qwen3.8-27b` medium (R1 429 OTPM cap 12k
→ retry cap 6k keluar; R2 429 TPD), OpenRouter ultra→lightning
429 free-models-per-day. Suara hidup: R1 empat, R2+R3 DeepSeek.

Token DeepSeek (100M sekali pakai, usage estimated): R1
11.782 + R2 5.066 + R3 5.516 = **22.364 tercatat panel ini**;
kumulatif 6.760.503+22.364 = **6.782.867** + tak tercatat lama
(panel19-R3/panel20-R2-kosong/panel23-R1-max/panel24-R2-pertama).
Lainnya: Gemini R1 total 3.605 (thoughts 1.401); Groq-gptoss
R1 5.736; Qwen R1 6.255; OpenRouter nol. Hemat tercatat vs
panel25 (23.701).

Definisi dikunci sama panel25: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 2023/2024 lolos D7); B=g×B|DA1;
K=1-(1-A)(1-B); E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay EMSG capture seunit;
U=1-(1-E)(1-L)(1-R). SLA berbayar di luar U. Ekor recovery
tak-terkuantifikasi di luar titik/rentang/envelope, jangan
dijumlah ke L. Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**ΔSEMUA 0 persis: K 15,19% [5,05–27,96 joint] Δ0, U 0,65%
[mekanis 0,214–1,349; envelope longgar 0,1–2,0] Δ0, R 0,03%
[0–0,15] Δ0; A/g/B|DA1/B/E/L/S/Q Δ0.** Brutal26 menutup
permukaan dan menajamkan syarat, bukan menggeser probabilitas:
(1) DA2 tuntas ulang — pra-SLA persis 7 entri/4 devctrl hidup,
nol handler tersembunyi, nol baca/tulis pra-SLA, pasca-SLA
12 major+28 devctrl terbedah semua, register/update-fw mati
dua lapis (gerbang konstanta + allowlist kosong/validator
stub), nol penulis global sensitif — mengkonfirmasi permukaan
sempit yang sudah dihargai S_DA/Q_DA sejak panel11/22; naik
maupun turun = hitung dobel/karangan. Gerbang dominan K/U
tetap g×QMU, tak disentuh isi handler DA2 pasca-SLA.
(2) EMSG replay syarat perlu+cukup tuntas menurut kode
(OAEP modulus sama, HRID[0:8], capture utuh, sesi belum latch,
0x40013 sesi sama; random/expiry/counter/versi bukan syarat)
— tapi R adalah peluang bahan capture seunit ada+utuh, bukan
peluang mekanisme; belum ada bukti capture baru, bedah sendiri
menolak menggeser R. Nilai brutal26: matriks biner hidup/mati
R + paket bukti capture minimum, dan DA2 handler selesai
dibedah jangan diulang. Angka tetap judgment terstruktur
panel-panel lama, bukan posterior terukur.

## R1

- DeepSeek: Δsemua 0, aritmetika eksak cocok jangkar
  (B 0,15147; K 0,151894; E 0,004948; U 0,006539).
- Gemini: Δ~0, mikro E 0,488/U 0,648. **Mikro gugur** (C4):
  eliminasi handler spekulatif tak pernah masuk E; penentu
  MMIO/OTA menyimpang (MMIO hanya syarat daftar 0x20011
  pasca-SLA, OTA sudah di L/ekor).
- Groq-gptoss: B|DA1 27→30, Q_DA 0,36→0,42, R 0,03→0,01,
  K 16,87, U 0,78. **Gugur** (C1–C3).
- Groq-qwen: Δsemua 0, alasan sama koordinator (mekanisme≠
  bahan, S/Q konfirmasi bukan kenaikan). Cacat kecil: penentu
  #2 "generate blob OAEP" di luar definisi R/SLA berbayar,
  ΔU potensial karangan kasar — tak dipakai.
- OpenRouter 429: nol suara.

Koreksi C1–C5 (diverifikasi balik ke 2 laporan):
C1 gptoss salah definisi: B|DA1=p(QMU)0,40×0,90×0,85×0,90
gerbang DA1 pra-DA2; isi DA2 pasca-SLA tak menyentuh faktornya.
ΔK-nya pun 1,68pp bukan 1,78.
C2 Q_DA naik karangan arah: fakta baru mematikan handler dua
lapis + nol penulis sensitif; tahu pasca-SLA tak membuka tulis
pra-SLA. Turun pun tak berdasar (tak ada celah terdaftar yang
dieliminasi dari S/Q).
C3 R turun tanpa bukti baru: absensi capture terverifikasi
sudah basis R 0,03 sejak panel11, bukan update Bayesian kedua;
syarat tuntas juga tak menaikkan R (bahan≠mekanisme).
C4 Mikro Gemini karangan presisi, Δ=0 bersih.
C5 Usul koordinator Δsemua 0 + penentu berikut (sintesis).

## R2

- DeepSeek terima C1–C5 penuh, angka final = usul koordinator.
  Cacat tersisa yang dicatat: rentang B|DA1 lebar/titik
  bulat 27 dari 27,54; envelope U lebar; R belum biner.
- Gemini 429 kuota, Groq gptoss+qwen 429 TPD habis: nol suara
  R2 (gptoss tak sempat membela C1–C3; koreksi definisi tetap
  berdiri dari teks R1-nya sendiri).

## R3

- DeepSeek menolak sintesis dengan 3 cacat; **cacat utama
  ditolak koordinator**: klaim E salah substitusi g·B bukan B
  keliru baca definisi — B memang terdefinisi g×B|DA1=15,15%,
  jadi E=A·S_pre·Q_pre+B·S_DA·Q_DA=0,495% benar; angka
  tandingannya 0,879% memakai B|DA1=27% sebagai B.
  Cacat sah yang dicatat: rentang mekanis U [0,214–1,349]
  mengunci R di titik 0,03 (propagasi penuh R [0–0,15] =
  [0,184–1,467]) dan envelope [0,1–2,0] bukan turunan
  definisi — keduanya memang status lama panel25 (mekanis
  bersyarat titik R; envelope judgment longgar eksplisit),
  bukan alasan menggeser titik. Label ditulis apa adanya
  di sintesis supaya tak dikutip sebagai CI/propagasi penuh.

## Sintesis koordinator

- Titik final = panel25 persis: A 0,05% [0,01–0,30],
  g 0,561 [0,36–0,73], **B|DA1 27% [14–38]**,
  B 15,15% [5,04–27,74], **K 15,19% [5,05–27,96 joint]**,
  S_pre 0,20 S_DA 0,09 Q_pre 0,40 Q_DA 0,36,
  E 0,495% [0,164–0,923], **L 0,13% [0,02–0,40]**,
  **R 0,03% [0–0,15]**, **U 0,65% [mekanis 0,214–1,349
  bersyarat R titik; envelope longgar 0,1–2,0]**. Jangan
  kutip presisi; rentang K joint, U mekanis, envelope U
  beda status, bukan CI bersama.
- Yang tertutup offline run ini: permukaan handler DA2
  pra+pasca-SLA tuntas (sisa hanya semantik ops/storage/
  seclib di bawah handler + bit MMIO 0x20011, keduanya
  pasca-SLA/ekor, Δnumerik 0); syarat replay EMSG tuntas
  sebagai matriks biner. DA2 handler + syarat EMSG jangan
  dibedah ulang tanpa bahan baru.
- Yang diam: semua angka. Gerbang hidup tetap g (bit K2/DA
  sesi), QMU discard-vs-stop (sisa B|DA1), capture R,
  sesi ram_test, ekor recovery/OTG di luar L.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar yang sudah terjadi — tahap gagal + identitas
  DA + capture EMSG ada/tidak (bit g+R termurah; DA
  teridentifikasi 0x7024 ⇒ g=0, K≈A≈0,05%, U≈0,16%; capture
  utuh+SLA PASS seunit ⇒ R hidup biner); (2) uji donor
  segenerasi satu paket: QMU tulis gap/ROM done vs stop +
  urutan sesi ram_test→boot_to (p(QMU)+p(sesi), donor bukan
  unit brick); (3) observasi recovery nyata log boot mode 2/
  otg enabled + kesamaan LK/DTBO/BCB unit (ekor OTG saja).
- Pelajaran panel: 3 dari 4 suara R1 Δ0 sepakat; dissenter
  gptoss cacat definisi klasik (info pasca-gerbang dikreditkan
  ke gerbangnya) — koreksi definisi yang memutus, bukan
  rata-rata. Groq medium+cap naik menghidupkan dua suara R1
  (panel25 kosong), tapi TPD Groq habis di R2 dan kuota
  Gemini/OpenRouter tetap pengikat. Token DeepSeek tercatat
  22.364, kumulatif 6.782.867 + tak tercatat.
