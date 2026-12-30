# Brutal41 — Panel debat R1+R2+R3 atas boot-arg preloader→DA1 — 30 Des 2026

Offline/web publik, HP tidak disentuh, tanpa flash/kirim/beli/
login privat, tanpa payload/PoC. Bahan:
`brutal41-bootarg.md`, `brutal41-platform.md`,
`brutal40-panel.md`. Jangkar panel40: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], p(sesi) 0,94 [0,88–0,98], p(QMU) 0,35
[0,20–0,52], B|DA1 25% [13–35] (produk 25,1685 floor 25),
B 14,03% [4,68–25,55], K 14,07% [4,69–25,77 joint],
S_pre 0,20 Q_pre 0,40 S_DA 0,09 Q_DA 0,36,
E 0,458% [0,152–0,852], L 0,13% [0,02–0,40], R 0,03%
[0–0,15], U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0].
Transkrip `panel41-raw/` (prompt r1/r2/r3 + agent-team,
keluaran+meta ter-anonimkan, runner, manifest anggota).
R1 fakta mentah brutal41 tanpa vonis koordinator; semua
turunan dihitung ulang eksak dari komponen. Cap: DeepSeek
R1 14k, Gemini 8k, Groq-gptoss 2,5k, Groq-qwen 900,
OpenRouter 6k, NVIDIA cap16k reasoning max. 9Router+
OmniRoute sudah jalan saat mulai (terverifikasi), tidak
dimatikan; OpenHands terbatas lalu dimatikan, port
8000/18000 mati terverifikasi.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawaban — menunggu browser cloud
parent** (`panel41-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt brutal41 siap kirim di
dalamnya). Suara mereka tidak dikarang.

Peserta: DeepSeek API R1+R2+R3 Δ0; Gemini 429 tiga ronde;
Groq gpt-oss R1 429, R2 Δ0 substansi label Tolak C1/C4/C5,
R3 429+retry 429; Groq qwen R1 429, R2 karangan DQMA
gugur, R3 terima Δ0 slip A; OpenRouter ultra R1+R2 Δ0,
R3 tolak Δ0 salah hitung gugur. Tambahan: AI Horde menolak
menjawab bobot nol; NVIDIA Ultra/SuperVL Δ0, Lightning
kosong cap16k; OpenHands+MiniMax Δ0 (harness DeepSeek
sama, bukan model independen). Bukti per anggota:
`panel41-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated): inti
R1 8.355 + R2 21.134 + R3 4.770 = 34.259; OpenHands (model
sama) 31.558; **tercatat panel ini 65.817**; kumulatif
7.384.722+65.817 = **7.450.539** + tak tercatat (MiniMax
token tidak terbaca; + tak tercatat lama). Lainnya: Gemini
0 (429); Groq-gptoss 3.131; Groq-qwen 2.612; OpenRouter
9.870; AI Horde 1.782; NVIDIA Ultra 4.869, Super-VL 9.957,
Lightning 17.891.

Definisi dikunci sama panel40: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×p(kontrol|lolos)0,85×p(build)0,90,
titik judgment floor produk, rentang judgment skala
jangkar; B=g×B|DA1, rentang B endpoint g×endpoint B|DA1;
K=1-(1-A)(1-B) joint endpoint; E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R) mekanis R titik; envelope terpisah.
SLA berbayar di luar U. Anti-dobel: penahan p(sesi) panel31
+ panel40 (nol-toleransi pasca-WDT/rstmode/D-cache/USB host/
daun UFS-I2C-timer-EMI/log 14Des/boot-arg unit/retry
eventual), panel32–40 Δ0 kecuali panel35 p(QMU) 0,40→0,35.
Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**Δ0 persis semua komponen. Tertutupnya boot-arg acuan
(bit1=1 deterministik {magic,1,3}, PMIC/EMI/timer-awal
pasti dilewati, dram stub 4 GiB, env/hw tak bisa menimpa)
TIDAK menggerakkan p(sesi) 0,94 [0,88–0,98] Δ0; B|DA1 25%
[13–35] Δ0; B 14,03% [4,68–25,55] Δ0; K 14,07%
[4,69–25,77 joint] Δ0,00pp; E 0,458% [0,152–0,852] Δ0;
U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0] Δ0,00pp.
A/g/p(QMU)/S/Q/L/R Δ0 persis.** Sebabnya: panel40 sudah
menghargai kondisional bit1-set persis (PMIC/EMI skip +
dram stub); brutal41 menaikkan kondisional itu jadi pasti
hanya di preloader/DA1 acuan, sedangkan p(sesi) adalah
peluang sesi utuh di unit brick — build unit bisa beda
generasi (g tetap penentu), D7→D5 unit belum terbukti,
alias indirect tak tertutup formal, nol uji perangkat.
Penahan tersisa utuh: nol-toleransi pasca-WDT-mati,
rstmode, D-cache, USB host, daun link-init
UFS/I2C/timer/EMI, log 14 Des beda tool/build, boot-arg
unit sendiri belum terbaca (hanya terbaca sesudah DA1
jalan/capture), retry eventual bukan per-sesi. Gerak +0,01
ke 0,95 pun tanpa basis pembeda dan diserap floor (produk
25,43625 floor 25; ambang floor 25 p(sesi)
[0,933707;0,971055), floor 26 baru di p≥0,971055).
Rentang diam: lantai tak naik (daun/log/build unit), atap
tak naik. Platform nol material baru. Angka judgment
terstruktur, bukan posterior terukur.

## R1

Enam suara Δ0 semua komponen (DeepSeek eksak, OpenRouter,
Ultra, SuperVL, OpenHands eksak, MiniMax eksak), nol
dissent angka. Cacat gugur bagian itu saja: DeepSeek
penentu#1 "baca boot-arg unit" tanpa metode mandiri;
OpenRouter p(QMU)="kualitas payload", dokumen QMU menutup
D-cache/USB/link-init, "floor 0,88", K2 lolos naikkan A+B
karangan; Ultra p(sesi) composite termasuk g (dobel),
QMU biner valid/corrupt, rentang mekanis U bebas-R
melanggar definisi R titik, dram-stub≠stabil strawman;
MiniMax urutan penentu dibalik biaya ordinal karangan
(LK "offline", dokumen QMU kunci kontrol/build, X6711
hanya ekor A). Gemini+Groq 429; Horde menolak; Lightning
kosong cap; web belum jawab. Koreksi C1–C5 seperti prompt
R2.

## R2

- DeepSeek + OpenRouter terima C1–C5 semua, Δ0.
- Groq-gptoss tulis Tolak C1/C4/C5 terima C2/C3, isi Δ0
  dan alasannya justru menyetujui substansi C1/C4/C5 —
  beda label, bukan dissent substansi.
- Groq-qwen terima label C1–C5 tapi isi karangan DQMA/
  β/D_QMU + C2 terbalik (QMU mencakup D-cache/USB) —
  gugur seluruhnya, nol suara sah.
- Gemini 429.

## R3

Prompt R3 memuat ambang floor + angka verifikasi. DeepSeek
verifikasi titik+rentang eksak cocok (produk 25,1685→floor
25; ambang [0,933707;0,971055); B 14,025 [4,68–25,55]; K
14,0679875 [4,689532–25,77335]; E 0,45841
[0,152432–0,85182]; U 0,6176377 [0,202350–1,278038]),
terima Δ0+C1–C5. OpenRouter tolak Δ0 tapi salah hitung
gugur: B memakai produk tak-terfloor 25,1685 (14,12%
bukan definisi floor), E tanpa faktor Q (0,012807) lalu
dibaca persen/fraksi campur (0,45841 dikira 45,8%) —
aritmetika koordinator dihitung ulang Decimal cocok
persis DeepSeek R3, dissent tanpa basis. Groq-qwen terima
Δ0+C1–C5 slip A/produk; Groq-gptoss 429 + retry 429;
Gemini 429. Sintesis berdiri dari konvergensi R1 Δ0 enam
suara + R2 penerimaan C1–C5/Δ0 substansi + R3 verifikasi
eksak.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  p(sesi) 0,94 [0,88–0,98], **p(QMU) 0,35 [0,20–0,52]**,
  **B|DA1 25% [13–35]**, B 14,03% [4,68–25,55],
  **K 14,07% [4,69–25,77 joint]**, S_pre 0,20 Q_pre 0,40
  S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
  L 0,13% [0,02–0,40], R 0,03% [0–0,15],
  **U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0]**.
  Δ vs panel40: **semua 0,00pp**. Jangan kutip presisi;
  rentang K joint, U mekanis kondisional R titik,
  envelope beda status, bukan CI bersama. Beda tampilan
  14,025 vs 14,03 pembulatan, bukan Δ.
- Yang diam dan kenapa: kepastian boot-arg acuan menutup
  penahan "boot-arg tak dibaca" hanya untuk acuan, bukan
  unit; kondisionalnya sudah dihargai panel40, sisa sesi
  (nol-toleransi/rstmode/D-cache/USB host/daun UFS/build
  unit) tetap penahan. Catatan operasional masuk ledger
  tanpa massa: get_ram_info flag1/4 GiB = normal jalur D5,
  terbaca 0 = bit1 mati/entry bukan D5 acuan (pembeda
  donor, tak melatch); ram_test range kecil destruktif
  jangan probe; init_dram jangan disisipkan (stub sama
  4 GiB, risiko latch); notify SYNC/diam/reset tetap
  pembeda tahap panel40.
- Gerbang hidup tetap g (bit K2 unit), QMU
  discard-vs-stop, capture R, sisa sesi; gerbang
  diagnostik: LK fastboot menjawab atau tidak.
- Penentu berikutnya urut nilai/biaya (panel40 dipertahankan):
  (1) bukti lapangan sesi berbayar yang sudah terjadi —
  tahap gagal + identitas DA + capture (bit g+R; DA
  0x7024 ⇒ g=0, K≈0,05%, U≈0,16%; get_ram_info di capture
  sekaligus membaca boot-arg unit); (2) cek LK/recovery —
  bila LK menjawab, log pra-heal dulu (dump_pllk, expdb
  utuh), lalu lks/getvar, lalu dump seccfg pasca-heal,
  jangan probe flashing lock/unlock; bukan penentu
  probabilitas; bila LK diam oracle LK/expdb/seccfg gugur
  untuk unit ini; (3) donor segenerasi diskriminator
  QISAR/RQEIR/BUSERR/RQCSR-ACTIVE (termasuk get_ram_info
  dram_size); (4) dokumen/errata/driver QMU MT6833 publik;
  (5) retry X6711 preloader uji K2 saja — hunt DA scatter
  berhenti. Qwen/DeepSeek web menunggu browser parent —
  suara tambahan, jangan ubah angka tanpa fakta/basis baru.
- Pelajaran panel: konfirmasi kondisional yang sudah
  dihargai tidak menggeser titik; cacat berulang penentu
  tanpa metode (DeepSeek R1), definisi QMU karangan
  (OpenRouter/Ultra), g dobel di p(sesi) (Ultra), urutan
  biaya ordinal karangan (MiniMax), label Tolak tanpa
  dissent substansi (Groq-gptoss R2), karangan DQMA
  (Groq-qwen R2), salah hitung floor/Q/persen-fraksi
  (OpenRouter R3), reasoning menelan cap (Lightning
  kosong, Gemini 429 penuh). Token DeepSeek tercatat
  65.817, kumulatif 7.450.539 + tak tercatat.
