# Brutal35 — Panel debat R1+R2+R3 atas QMU publik + platform — 30 Des 2026

Offline/web publik, HP tidak disentuh, tanpa flash/kirim/beli/
login privat, tanpa payload/PoC. Bahan: `brutal35-qmu-publik.md`,
`brutal35-platform.md`, `brutal34-panel.md`. Jangkar panel34:
A 0,05% [0,01–0,30], g 0,561 [0,36–0,73], p(sesi) 0,94
[0,88–0,98], p(QMU) 0,40 [0,22–0,58], B|DA1 28% [14–39]
(produk 28,764 floor 28), B 15,71% [5,04–28,47],
K 15,75% [5,05–28,68 joint], S_pre 0,20 Q_pre 0,40
S_DA 0,09 Q_DA 0,36, E 0,513% [0,164–0,946],
L 0,13% [0,02–0,40], R 0,03% [0–0,15], U 0,67%
[mekanis 0,214–1,372 bersyarat R titik; envelope 0,1–2,0].
Transkrip `panel35-raw/` (prompt r1/r2/r3 + agent-team,
keluaran+meta ter-anonimkan, runner, manifest anggota).
R1 fakta mentah brutal35 tanpa vonis koordinator; semua
turunan dihitung ulang eksak dari komponen, bukan salinan
baseline. Cap: DeepSeek R1 14k, Gemini 8k, Groq-gptoss 2,5k,
Groq-qwen 900, OpenRouter 6k, NVIDIA cap16k reasoning max.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawaban — menunggu browser cloud
parent** (`panel35-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt brutal35 siap kirim di
dalamnya). Suara mereka tidak dikarang.

Peserta: DeepSeek API R1+R2+R3 keluar; Gemini 429 kuota
R1+R2+R3 nol suara; Groq gpt-oss R1 kosong (reasoning
menelan cap), R2 429 TPD, R3 keluar cacat; Groq qwen R1
keluar arah terbalik terpotong, R2 429, R3 cacat terpotong;
OpenRouter ultra R1 kosong (reasoning menelan cap), R2+R3
keluar. Tambahan: AI Horde nol isi bobot nol; NVIDIA Ultra
550B 0,30, Super-VL 120B 0,36, Lightning 30B 0,20 gugur;
OpenHands 0,35 + MiniMax Code 0,314 (harness DeepSeek sama,
bukan model independen; OpenHands dimatikan sesudah, port
8000/18000 mati terverifikasi). Bukti per anggota:
`panel35-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated): inti
R1 22.272 + R2 10.234 + R3 7.641 = 40.147; OpenHands
(model sama) 19.953+15.276 = 35.229; **tercatat panel ini
75.376**; kumulatif 7.048.107+75.376 = **7.123.483** +
tak tercatat (MiniMax token tidak terbaca; + tak tercatat
lama). Lainnya: Groq-gptoss 7.260; Groq-qwen 4.190;
OpenRouter 18.642; AI Horde 1.733; NVIDIA Ultra 9.097,
Super-VL 17.251, Lightning 17.853; Gemini nol (429).

Definisi dikunci sama panel34: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×p(kontrol|lolos)0,85×p(build)0,90,
titik judgment floor produk, rentang judgment skala jangkar;
B=g×B|DA1, rentang B endpoint g×endpoint B|DA1;
K=1-(1-A)(1-B) joint endpoint; E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R) mekanis R titik; envelope terpisah.
SLA berbayar di luar U. Riwayat p(QMU): panel24 0,30
[0,15–0,45] sudah menghargai DECERR+posted-write+nol
interrupt; panel25 0,40 [0,22–0,58] kredit parsial atas
discard 55–75/stop 20–40. Kontrol vs unbrick terpisah;
karangan gugur.

## Vonis

**TURUN moderat, hanya lewat p(QMU): p(QMU) 0,40 [0,22–0,58]
→ 0,35 [0,20–0,52]; B|DA1 28% [14–39] → 25% [13–35]
(produk 0,35×0,94×0,85×0,90=25,1685% floor 25);
B 15,71% → 14,03% [4,68–25,55]; K 15,75% → 14,07%
[4,69–25,77 joint] Δ−1,68pp; E 0,513% → 0,458%
[0,152–0,852]; U 0,67% → 0,62% [mekanis 0,202–1,278]
Δ−0,054pp; envelope 0,1–2,0 Δ0. A/g/p(sesi)/S/Q/L/R Δ0
persis.** Sebabnya satu: discard+done 55–75→40–60 dan stop
senyap 20–40→35–55 (datasheet MT7623N QMU register nol bit
bus-error + error non-ZLP stop; Mentor DMA BUSERR terminate
+interrupt) menarik sebagian kredit panel25, tapi tidak
seluruhnya — bukti yang sama menguatkan nol bit bus-error di
QMU USB2 se-base DA1 (bukan cuma driver MTU3), discard mid
50 tetap di atas basis panel24, dan kredit ROM/gap+hang
panel25 tidak dibalik. Angka judgment terstruktur, bukan
posterior terukur; kontrol bersih 15–30% tidak digeser.

## R1

- DeepSeek: 0,36 [0,18–0,50] metode kredit r=2/7
  (0,30+2/7×(0,50−0,30)=0,357), tabel eksak, B|DA1 25
  [13–35], K 14,07, U 0,618. Bersih.
- NVIDIA Super-VL: 0,36 [0,20–0,52], titik sama; cacat
  haircut +4/−8 tanpa basis, rentang B|DA1 atas 38 dari
  propagasi endpoint melanggar jangkar.
- OpenHands: 0,35 [0,20–0,52] debit setengah kredit
  panel25, tabel eksak sama sintesis.
- MiniMax: 0,314 [0,22–0,40] kredit sebanding tepi
  discard−stop 35pp→5pp, B|DA1 22, K 12,39 — sah batas
  bawah metode, terlalu jauh sebagai titik (seluruh +10pp
  diperlakukan tepi).
- NVIDIA Ultra: 0,30 [0,20–0,40] cabut-penuh — **gugur
  sebagian**: B dari produk bukan floor, rentang propagasi
  p(sesi), envelope 1,8 skala karangan, penentu donor
  biaya karangan.
- NVIDIA Lightning: 0,20 metode 0,40×0,50 — **gugur**
  (hitung dobel terbalik), terpotong cap.
- Groq-qwen: 0,45 naik — **gugur** arah terbalik + diskon
  karangan, terpotong cap. Groq-gptoss + OpenRouter kosong
  reasoning; Gemini 429; AI Horde nol isi; web belum jawab.

Koreksi C1–C5: C1 arah turun, Qwen/Lightning gugur;
C2 cabut-penuh Ultra terlalu jauh + cacatnya; C3 tepi
MiniMax batas bawah, haircut SuperVL tanpa basis;
C4 usul p(QMU) 0,35 [0,20–0,52] B|DA1 25 [13–35] dst;
C5 urutan penentu (lapangan > donor diskriminator >
dokumen QMU MT6833 > retry X6711).

## R2

- DeepSeek terima C1–C3, C5, titik C4; dissent rentang
  (g titik untuk rentang B) — ditolak R3, melanggar
  definisi joint endpoint lama.
- OpenRouter-ultra sama: terima C1–C3, C5, titik C4,
  dissent rentang sama — gugur sama.
- Gemini + Groq dua-duanya 429 nol suara R2.

## R3

Prompt R3 memuat definisi rentang endpoint lengkap.
DeepSeek verifikasi aritmetika eksak (produk/floor/B/K/E/U
titik+rentang cocok), tolak dissent rentangnya sendiri,
terima sintesis + C5. OpenRouter terima sintesis + tolak
dissent, cacat persen-vs-fraksi di endpoint K/E gugur.
Groq gptoss+qwen terima arah, aritmetika persen/fraksi
cacat gugur. Gemini 429 nol suara. Aritmetika koordinator
dihitung ulang dari komponen: produk 25,1685→floor 25;
B=0,561×0,25=14,025 [0,36×13=4,68 – 0,73×35=25,55];
K=1−0,9995×0,85975=14,068 [4,69–25,77];
E=0,0005×0,08+0,14025×0,0324=0,458 [0,152–0,852];
U=1−0,995416×0,9987×0,9997=0,618 [0,202–1,278].
Sintesis berdiri dari konvergensi R1 0,35–0,36 tiga suara
(dua harness/model beda + DeepSeek inti) + R2 dua
penerimaan titik + R3 verifikasi eksak. Dissent substansi
tersisa: metode tepi 0,314 dan cabut-penuh 0,30 sebagai
batas bawah, bukan titik.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  p(sesi) 0,94 [0,88–0,98], **p(QMU) 0,35 [0,20–0,52]**,
  **B|DA1 25% [13–35]**, B 14,03% [4,68–25,55],
  **K 14,07% [4,69–25,77 joint]**, S_pre 0,20 Q_pre 0,40
  S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
  L 0,13% [0,02–0,40], R 0,03% [0–0,15],
  **U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0]**.
  Δ vs panel34: Δp(QMU) −5pp, ΔB|DA1 −3pp, ΔK −1,68pp,
  ΔU −0,054pp, sisanya 0,00pp. Jangan kutip presisi;
  rentang K joint, U mekanis, envelope beda status,
  bukan CI bersama.
- Yang bergerak: massa B menyusut karena gerbang QMU
  kini imbang discard-vs-stop, bukan condong discard.
  Diskriminator donor menajam: done bit8–11 = discard;
  bit25 RxQ_ERR/bit26 RxEP_ERR tanpa done = stop via QMU;
  nol bit baru = stop senyap murni/hang; DMA_CNTL BUSERR
  bit8 membedakan jalur Mentor.
- Yang diam: platform brutal35 nol material penggerak
  (UMT v4.2 tanpa koroborasi gugur); A/g/p(sesi)/L/R tidak
  tersentuh fakta QMU. Gerbang hidup tetap g (bit K2
  unit), QMU discard-vs-stop (kini penentu massa B
  terbesar sesudah g), capture R, sisa sesi.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar yang sudah terjadi — tahap gagal +
  identitas DA + capture (bit g+R; DA 0x7024 ⇒ g=0,
  K≈0,05%, U≈0,16%); (2) donor segenerasi satu paket
  diskriminator QISAR/DMA_CNTL (p(QMU)+p(sesi), donor
  bukan unit brick); (3) dokumen/errata/driver QMU
  MT6833 publik bila muncul; (4) retry X6711 preloader
  (kontinuitas K2 keluarga, bukan signer unit).
  Qwen/DeepSeek web menunggu browser parent — suara
  tambahan, jangan ubah angka tanpa fakta/basis baru.
- Pelajaran panel: tiga metode kredit independen
  (fraksi r, debit-setengah, haircut) konvergen 0,35–0,36
  dan floor B|DA1 sama 25 — titik kokoh walau metode
  judgment; metode tepi/cabut-penuh menandai batas bawah.
  Cacat berulang: persen-vs-fraksi endpoint (Groq/OR R3),
  rentang g-titik menghapus ketidakpastian g (R2),
  reasoning menelan cap hemat (Groq-gptoss/OpenRouter R1).
  Token DeepSeek tercatat 75.376, kumulatif 7.123.483 +
  tak tercatat.
