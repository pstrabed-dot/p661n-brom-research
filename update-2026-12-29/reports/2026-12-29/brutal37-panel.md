# Brutal37 — Panel debat R1+R2+R3 atas expdb/pllk oracle + platform — 30 Des 2026

Offline/web publik, HP tidak disentuh, tanpa flash/kirim/beli/
login privat, tanpa payload/PoC. Bahan: `brutal37-expdb.md`,
`brutal37-platform.md`, `brutal36-panel.md`. Jangkar panel36:
A 0,05% [0,01–0,30], g 0,561 [0,36–0,73], p(sesi) 0,94
[0,88–0,98], p(QMU) 0,35 [0,20–0,52], B|DA1 25% [13–35]
(produk 25,1685 floor 25), B 14,03% [4,68–25,55],
K 14,07% [4,69–25,77 joint], S_pre 0,20 Q_pre 0,40
S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
L 0,13% [0,02–0,40], R 0,03% [0–0,15], U 0,62%
[mekanis 0,202–1,278; envelope 0,1–2,0]. Transkrip
`panel37-raw/` (prompt r1/r2/r3 + agent-team, keluaran+meta
ter-anonimkan, runner, manifest anggota). R1 fakta mentah
brutal37 tanpa vonis koordinator; semua turunan dihitung
ulang eksak dari komponen. Cap: DeepSeek R1 14k, Gemini 8k,
Groq-gptoss 2,5k, Groq-qwen 900, OpenRouter 6k, NVIDIA
cap16k reasoning max. 9Router+OmniRoute sudah jalan saat
mulai (terverifikasi), tidak dimatikan; OpenHands terbatas
lalu dimatikan, port 8000/18000 mati terverifikasi.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawaban — menunggu browser cloud
parent** (`panel37-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt brutal37 siap kirim di
dalamnya). Suara mereka tidak dikarang.

Peserta: DeepSeek API R1+R2+R3 keluar Δ0; Gemini R1+R2 429,
R3 keluar terima Δ0; Groq gpt-oss R1 dissent turun karangan
terpotong, R2 dissent inkonsisten, R3 terpotong; Groq qwen
R1+R2 keluar Δ0 terpotong, R3 swakoreksi terpotong;
OpenRouter ultra R1+R2+R3 keluar Δ0 (cacat karangan
sebagian). Tambahan: AI Horde nol isi bobot nol; NVIDIA
Ultra/SuperVL/Lightning Δ0; OpenHands+MiniMax Δ0 (harness
DeepSeek sama, bukan model independen). Bukti per anggota:
`panel37-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated): inti
R1 11.099 + R2 3.467 + R3 7.243 = 21.809; OpenHands (model
sama) 31.384; **tercatat panel ini 53.193**; kumulatif
7.169.957+53.193 = **7.223.150** + tak tercatat (MiniMax
token tidak terbaca; + tak tercatat lama). Lainnya: Gemini
R3 4.118; Groq-gptoss 9.225; Groq-qwen 6.177; OpenRouter
12.472; AI Horde 1.952; NVIDIA Ultra 6.907, Super-VL
9.611, Lightning 16.841.

Definisi dikunci sama panel36: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×p(kontrol|lolos)0,85×p(build)0,90,
titik judgment floor produk, rentang judgment skala jangkar;
B=g×B|DA1, rentang B endpoint g×endpoint B|DA1;
K=1-(1-A)(1-B) joint endpoint; E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R) mekanis R titik; envelope terpisah.
SLA berbayar di luar U. Anti-dobel: brutal27 sudah
menghargai oracle LK locked (getvar/lks/dump seccfg/
preloader/pllk "bocoran untung-untungan"), brutal18
bootctrl magic-saja, brutal28 recovery bukan pllk;
brutal37 mengoreksi kekayaan oracle (GPT 18/18 sampel
sehat, slot/retry/lock/cert/tool/fastboot-cmd rutin) +
asimetri negatif-lemah. Kontrol vs unbrick terpisah;
karangan gugur.

## Vonis

**Δ0 persis semua komponen. p(QMU) 0,35 [0,20–0,52] Δ0;
B|DA1 25% [13–35] Δ0; B 14,03% [4,68–25,55] Δ0; K 14,07%
[4,69–25,77 joint] Δ0,00pp; E 0,458% [0,152–0,852] Δ0;
U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0] Δ0,00pp.
A/g/p(sesi)/S/Q/L/R Δ0 persis.** Sebabnya: brutal37 menaikkan
nilai informasi diagnostik bersyarat LK tercapai, bukan
peluang unbrick. Oracle tak memberi identitas DA/signer
(g diam: nama tool/auth SLA/perintah DA tak tercatat),
tak menyentuh QMU HW (p(QMU) diam), bukan capture replay
(R diam), tak mengeksekusi slot/ota/unlock (L diam), tak
membuktikan sukses pasca-kontrol (S/Q diam), dan seluruhnya
bersyarat LK fastboot menjawab — belum terbukti unit brick,
sampel acuan sehat+unlocked. Platform nol material baru.
Δ0 = status epistemik tak ada massa probabilitas baru,
bukan bukti expdb tak bernilai. Angka judgment terstruktur,
bukan posterior terukur.

## R1

Delapan suara keluar Δ0 semua komponen, alasan bersama
anti-dobel di atas:

- DeepSeek: Δ0, tabel eksak bersih (K 14,0679875, E
  0,45841, U 0,6176377); "X6711 termurah" judgment tanpa
  basis biaya — gugur bagian itu.
- OpenRouter-ultra: Δ0; cacat "Gate 0 EDL/JTAG gratis, U
  overestimate, panel36 mati total" karangan (U tak
  mengasumsikan LK tercapai; EDL/JTAG di luar fakta) —
  gugur bagian itu, arah berdiri.
- Groq-qwen: Δ0 terpotong cap, tabel benar.
- NVIDIA Ultra: Δ0; biaya "5 menit nol risiko" karangan.
  Super-VL: Δ0; posisi expdb 2,5 judgment tanpa basis.
  Lightning: Δ0; riwayat p(QMU) salah label panel.
- OpenHands: Δ0 eksak. MiniMax: Δ0 eksak. Keduanya
  harness DeepSeek sama.
- Groq-gptoss dissent terpotong: g 56,1→48, p(sesi)
  94→88, rentang A menyempit — tanpa basis fakta baru,
  gugur. Gemini 429; Horde nol isi; web belum jawab.

Koreksi C1–C5: C1 Δ0 epistemik bukan bukti tak bernilai;
C2 cacat di atas gugur; C3 inferensi terlemah sehat+unlocked
18/18→brick locked (survivorship) + nilai-info=peluang;
C4 usul semua Δ0,00pp; C5 urutan penentu (capture g+R >
cek LK expdb sub-baca pertama > donor QMU > dokumen >
X6711).

## R2

- DeepSeek, Groq-qwen: terima C1–C5 semua, dissent nihil
  (qwen terpotong ekor). OpenRouter terima C1–C5 (C1
  parsial soal kata; rumus U ditulis E+L+R salah, Δ0
  berdiri). Gemini 429.
- Groq-gptoss dissent — **gugur**: tolak C1–C3, terima
  C4–C5 tapi pertahankan g 0,48/p(sesi) 0,88, tulis
  Δg=-0,101 (benar -0,081 dari 0,561), komponen lain
  diklaim Δ0 padahal B|DA1/B/K/E/U wajib ikut bergerak
  (produk jadi 23,562→floor 23, B 11,04). Inkonsisten
  internal + nol basis fakta baru.

## R3

Prompt R3 memuat S/Q + aturan E eksak. DeepSeek verifikasi
eksak penuh cocok (produk 25,1685→floor 25; B 14,025
[4,68–25,55]; K 14,0679875 [4,689532–25,77335]; E 0,45841
[0,152432–0,85182]; U 0,6176377 [0,2023498–1,2780382]),
terima sintesis Δ0 + C5, dissent gptoss gugur; catatannya
rentang U kondisional R titik adalah definisi terkunci
sejak awal, bukan mismatch. Gemini kembali dari 429:
terima Δ0+C5, dissent gugur (frasa C5/X6711 kacau).
OpenRouter terima Δ0, dissent gugur (klaim Monte Carlo +
"g/R termeterai expdb" karangan). Groq-qwen bingung lalu
swakoreksi B=g×B|DA1, terpotong. Groq-gptoss hitung eksak
benar lalu terpotong sebelum vonis. Aritmetika koordinator
dihitung ulang dari komponen (python): sama persis angka
DeepSeek R3 di atas. Sintesis berdiri dari konvergensi R1
Δ0 delapan suara + R2 tiga penerimaan C1–C5 + R3 verifikasi
eksak; dissent satu-satunya karangan + inkonsisten.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  p(sesi) 0,94 [0,88–0,98], **p(QMU) 0,35 [0,20–0,52]**,
  **B|DA1 25% [13–35]**, B 14,03% [4,68–25,55],
  **K 14,07% [4,69–25,77 joint]**, S_pre 0,20 Q_pre 0,40
  S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
  L 0,13% [0,02–0,40], R 0,03% [0–0,15],
  **U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0]**.
  Δ vs panel36: **semua 0,00pp**. Jangan kutip presisi;
  rentang K joint, U mekanis kondisional R titik,
  envelope beda status, bukan CI bersama. Beda tampilan
  14,025 vs 14,03 pembulatan, bukan Δ.
- Yang diam dan kenapa: expdb ring 16 tanpa integritas +
  pllk snapshot RAM membuktikan riwayat boot tercatat
  (slot/retry, lock, cert/auth, peta GPT, jejak tool,
  fastboot-cmd) jauh lebih kaya dari kesan brutal27, tapi
  positif hanya di domain boot tercatat dan negatif lemah
  (assert preloader/DA takeover tak berrecord, record
  terakhir ≠ boot terakhir, snapshot ≠ kini, BCB/bootctrl
  mentah/recovery/DA bernama tak terbukti). Nilai informasi
  naik, massa probabilitas tidak.
- Gerbang hidup tetap g (bit K2 unit), QMU discard-vs-stop,
  capture R, sisa sesi; gerbang diagnostik baru: LK
  fastboot menjawab atau tidak.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar yang sudah terjadi — tahap gagal +
  identitas DA + capture (bit g+R; DA 0x7024 ⇒ g=0,
  K≈0,05%, U≈0,16%); (2) cek LK/recovery — bila LK
  menjawab, expdb/pllk sub-baca diagnostik pertama sebelum
  command tulis apa pun (urutan brutal37 §5: dump_pllk,
  dump expdb utuh sebelum printk-ratelimit/set_active),
  bukan penentu probabilitas, tak mengubah nilai ex-ante
  capture/donor, hanya nilai informasi ex-post; bila LK
  diam expdb gugur untuk unit ini; (3) donor segenerasi
  diskriminator QISAR/RQEIR/BUSERR/RQCSR-ACTIVE; (4)
  dokumen/errata/driver QMU MT6833 publik; (5) retry
  X6711 preloader. Konfirmasi software/diagnostik atau
  sindikasi penulis sama tidak menggeser. Qwen/DeepSeek web
  menunggu browser parent — suara tambahan, jangan ubah
  angka tanpa fakta/basis baru.
- Pelajaran panel: oracle diagnostik sekaya apa pun tidak
  menggeser massa eksekusi; cacat berulang biaya/gerbang
  karangan (OpenRouter/Ultra R1), dissent tanpa basis +
  aritmetika salah (Groq-gptoss), rumus U E+L+R
  (OpenRouter R2), reasoning menelan cap hemat (Groq).
  Token DeepSeek tercatat 53.193, kumulatif 7.223.150 +
  tak tercatat.
