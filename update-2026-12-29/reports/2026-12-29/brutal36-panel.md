# Brutal36 — Panel debat R1+R2+R3 atas handler QMU + platform — 30 Des 2026

Offline/web publik, HP tidak disentuh, tanpa flash/kirim/beli/
login privat, tanpa payload/PoC. Bahan: `brutal36-qmu-handler.md`,
`brutal36-platform.md`, `brutal35-panel.md`. Jangkar panel35:
A 0,05% [0,01–0,30], g 0,561 [0,36–0,73], p(sesi) 0,94
[0,88–0,98], p(QMU) 0,35 [0,20–0,52], B|DA1 25% [13–35]
(produk 25,1685 floor 25), B 14,03% [4,68–25,55],
K 14,07% [4,69–25,77 joint], S_pre 0,20 Q_pre 0,40
S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
L 0,13% [0,02–0,40], R 0,03% [0–0,15], U 0,62%
[mekanis 0,202–1,278; envelope 0,1–2,0]. Transkrip
`panel36-raw/` (prompt r1/r2/r3 + agent-team, keluaran+meta
ter-anonimkan, runner, manifest anggota). R1 fakta mentah
brutal36 tanpa vonis koordinator; semua turunan dihitung
ulang eksak dari komponen. Cap: DeepSeek R1 14k, Gemini 8k,
Groq-gptoss 2,5k, Groq-qwen 900, OpenRouter 6k, NVIDIA
cap16k reasoning max. 9Router+OmniRoute sudah jalan saat
mulai (terverifikasi), tidak dimatikan; OpenHands terbatas
lalu dimatikan, port 8000/18000 mati terverifikasi.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawaban — menunggu browser cloud
parent** (`panel36-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt brutal36 siap kirim di
dalamnya). Suara mereka tidak dikarang.

Peserta: DeepSeek API R1+R2+R3 keluar Δ0; Gemini R1 429,
R2 keluar terima C1–C5, R3 429; Groq gpt-oss R1 kosong
(reasoning menelan cap), R2 429 TPD, R3 keluar cacat;
Groq qwen R1+R2 keluar cacat terpotong, R3 429; OpenRouter
ultra R1+R2+R3 keluar (R3 dissent gugur). Tambahan: AI Horde
nol isi bobot nol; NVIDIA Ultra/SuperVL/Lightning Δ0;
OpenHands+MiniMax Δ0 (harness DeepSeek sama, bukan model
independen). Bukti per anggota: `panel36-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated): inti
R1 8.064 + R2 6.948 + R3 7.562 = 22.574; OpenHands (model
sama) 23.900; **tercatat panel ini 46.474**; kumulatif
7.123.483+46.474 = **7.169.957** + tak tercatat (MiniMax
token tidak terbaca; + tak tercatat lama). Lainnya: Gemini
R2 3.746; Groq-gptoss 7.366; Groq-qwen 4.492; OpenRouter
13.996; AI Horde 1.759; NVIDIA Ultra 9.650, Super-VL
15.106, Lightning 16.068.

Definisi dikunci sama panel35: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×p(kontrol|lolos)0,85×p(build)0,90,
titik judgment floor produk, rentang judgment skala jangkar;
B=g×B|DA1, rentang B endpoint g×endpoint B|DA1;
K=1-(1-A)(1-B) joint endpoint; E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R) mekanis R titik; envelope terpisah.
SLA berbayar di luar U. Riwayat p(QMU): panel24 0,30 sudah
menghargai DECERR+posted-write+nol interrupt; panel25 0,40
kredit parsial discard; panel35 0,35 sudah menghargai
handler telan+spin nol timeout/resume + BUSERR terminate
Mentor. Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**Δ0 persis semua komponen. p(QMU) 0,35 [0,20–0,52] Δ0;
B|DA1 25% [13–35] Δ0; B 14,03% [4,68–25,55] Δ0; K 14,07%
[4,69–25,77 joint] Δ0,00pp; E 0,458% [0,152–0,852] Δ0;
U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0] Δ0,00pp.
A/g/p(sesi)/S/Q/L/R Δ0 persis.** Sebabnya: brutal36 menutup
sisi software sampai instruksi (telan error 3 titik: W1C
QISAR tanpa syarat, writeback indication tanpa flag/resume
selain flag ZLP-spesifik bit25, gerbang keluar done-saja;
BUSERR tak pernah dibaca jalur mana pun; resume recv besar
hanya sesudah done) tapi itu konfirmasi mekanisme yang
panel35 sudah hargai, nol bukti HW baru; platform nol
material baru. Argumen naik (unmask sengaja = error
diharapkan non-fatal) dan turun (nol jalan pulih bila stop)
simetris ex silentio dan sudah termuat rentang [0,20–0,52].
Δ0 = status epistemik tak ada massa baru, bukan bukti
handler tak berpengaruh. Angka judgment terstruktur, bukan
posterior terukur.

## R1

Semua suara keluar Δ0 p(QMU) 0,35, alasan bersama anti-dobel
di atas:

- DeepSeek: Δ0, tabel eksak bersih (K 14,0679875, E
  0,45841, U 0,6176377). Bersih.
- OpenRouter-ultra: Δ0; cacat B=g×produk-tak-floor 14,12%
  (benar 14,025), biaya penentu Rp0 karangan — gugur bagian
  itu, arah berdiri.
- Groq-qwen: Δ0; cacat rentang B|DA1 propagasi
  [13,54–37,79] melanggar jangkar, terpotong cap.
- NVIDIA Ultra: Δ0 tabel bersih; penentu binary p(QMU){0,1}
  + turunan 71/40,3/1,8 karangan dan baca stop 35–55%
  sebagai laju per-chunk (massa cabang, bukan per chunk) —
  gugur. Super-VL: Δ0 bersih. Lightning: Δ0, riwayat
  panel25 salah + penentu tak nyambung — gugur sebagian.
- OpenHands: Δ0 eksak, dua arah seimbang. MiniMax: Δ0
  eksak. Keduanya harness DeepSeek sama.
- Gemini 429; Groq-gptoss kosong reasoning; Horde nol isi;
  web belum jawab.

Koreksi C1–C5: C1 Δ0 epistemik bukan bukti tak berpengaruh;
C2 cacat di atas gugur; C3 inferensi terlemah simetris
"unmask⇒nonfatal" = "BUSERR tak dibaca⇒pasti stop"; C4 usul
semua Δ0,00pp; C5 urutan penentu (lapangan g+R > donor
diskriminator > dokumen QMU MT6833 > retry X6711).

## R2

- DeepSeek, Gemini (kembali dari 429), OpenRouter, Groq-qwen:
  terima C1–C5 semua, dissent nihil. Groq-gptoss 429 TPD.
- Cacat R2: DeepSeek/Gemini/OpenRouter memakai E bulat
  0,458% → U 0,6172/0,616% (eksak 0,61764 dari E 0,45841);
  OpenRouter K 14,070 (eksak 14,068); Groq-qwen salah baca
  floor sebagai pengurang, terpotong; Gemini frasa jangkar
  "data sesi berbayar" tak berdasar. Semua koreksi teknis,
  bukan basis dissent.

## R3

Prompt R3 memuat S/Q + aturan E eksak. DeepSeek verifikasi
eksak penuh cocok (produk 25,1685→floor 25; B 14,025
[4,68–25,55]; K 14,0679875 [4,689532–25,77335]; E 0,45841
[0,152432–0,85182]; U 0,6176377 [0,2023498–1,2780382]),
terima sintesis Δ0 + C5, dissent nol. Groq-gptoss terima
arah, cacat K 14,073 + C5 dibaca ambang karangan, terpotong.
OpenRouter dissent TOLAK Δ0 — **gugur**: menolak floor
terkunci (mau B|DA1 titik 25,17 propagasi, E 0,4615 dari B
tak-floor), definisi panel sejak awal floor+jangkar, bukan
basis baru. Gemini 429, Groq-qwen 429 TPD. Aritmetika
koordinator dihitung ulang dari komponen (python): sama
persis angka DeepSeek R3 di atas. Sintesis berdiri dari
konvergensi R1 Δ0 delapan suara (tiga model NVIDIA +
DeepSeek inti + OpenRouter + Groq-qwen + dua harness) +
R2 empat penerimaan C1–C5 + R3 verifikasi eksak; dissent
satu-satunya melanggar definisi terkunci.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  p(sesi) 0,94 [0,88–0,98], **p(QMU) 0,35 [0,20–0,52]**,
  **B|DA1 25% [13–35]**, B 14,03% [4,68–25,55],
  **K 14,07% [4,69–25,77 joint]**, S_pre 0,20 Q_pre 0,40
  S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
  L 0,13% [0,02–0,40], R 0,03% [0–0,15],
  **U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0]**.
  Δ vs panel35: **semua 0,00pp**. Jangan kutip presisi;
  rentang K joint, U mekanis, envelope beda status,
  bukan CI bersama. Beda tampilan 14,025 vs 14,03
  pembulatan, bukan Δ.
- Yang diam dan kenapa: handler telan 3 titik + BUSERR tak
  dibaca + resume ZLP sesudah done mengkonfirmasi persis
  asumsi software panel35; yang belum diketahui tetap satu
  perilaku HW (discard+done vs stop senyap) yang tak ada di
  binary. Diskriminator donor menajam tanpa menggeser massa:
  RQEIR field LEN/CS vs ZLP, bit26/27/28 tanpa done,
  BUSERR DMA_CNTL, RQCSR ACTIVE.
- Gerbang hidup tetap g (bit K2 unit), QMU discard-vs-stop
  (penentu massa B terbesar sesudah g), capture R, sisa sesi.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar yang sudah terjadi — tahap gagal + identitas
  DA + capture (bit g+R; DA 0x7024 ⇒ g=0, K≈0,05%,
  U≈0,16%); (2) donor segenerasi satu paket diskriminator
  QISAR/RQEIR/BUSERR/RQCSR-ACTIVE (p(QMU)+p(sesi), donor
  bukan unit brick); (3) dokumen/errata/driver QMU MT6833
  publik bila muncul; (4) retry X6711 preloader (kontinuitas
  K2 keluarga, bukan signer unit). Konfirmasi software atau
  sindikasi penulis sama tidak menggeser. Qwen/DeepSeek web
  menunggu browser parent — suara tambahan, jangan ubah
  angka tanpa fakta/basis baru.
- Pelajaran panel: konfirmasi software sedetail apa pun
  tidak menggeser massa HW; cacat berulang floor-vs-propagasi
  (OpenRouter R1+R3, Groq-qwen), E bulat masuk U (R2),
  penentu binary/biaya karangan (Ultra/OpenRouter R1),
  reasoning menelan cap hemat (Groq-gptoss R1). Token
  DeepSeek tercatat 46.474, kumulatif 7.169.957 + tak
  tercatat.
