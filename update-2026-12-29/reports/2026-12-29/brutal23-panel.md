# Brutal23 — Panel debat R1+R2+R3 atas 2 sudut brutal23 — 30 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli, tanpa
payload. Bahan: `brutal23-txwin-perantara.md`,
`brutal23-rs4-mt6768.md`. Jangkar panel22: A 1,8% [1–3],
K 5,93% [2,8–10,1 joint], U 0,44% [0,1–1,7 envelope longgar],
g 0,561 [0,36–0,73]. Transkrip `panel23-raw/` (prompt-r1/r2/r3,
keluaran+meta ter-anonimkan, `run_panel23.py`). Materi ke panel
hanya teknis anonim unit brick, tanpa nama/token. Prompt hemat:
fakta ringkas, batas keluaran 700/550/400 kata, cap token
diturunkan (DeepSeek 20–24k, Groq-gptoss 12k, Gemini 12k,
OpenRouter 8k, Qwen 900).

Peserta: DeepSeek `hms/deepseek-v4.1-flash-free` via 9Router lokal
(R1 max kosong di cap → retry high keluar;
R2+R3 high langsung), Groq `openai/gpt-oss-120b` high (R1 keluar
sesudah 429 sesaat, R2 429 TPD dua kali), Gemini
`gemini-3-flash-preview` thinkingLevel=high R1 429 kuota harian
(retry ±13j24m), Groq `qwen/qwen3.8-27b` high 900 R1 keluar
kosong (reasoning 900/900), OpenRouter ultra→lightning 429
free-models-per-day. Suara hidup: DeepSeek penuh + Groq-gptoss
R1 (gugur basis, lihat C1–C2).

Token DeepSeek (100M sekali pakai, usage estimated): R1 retry
16.888 + R2 15.898 + R3 6.107 = **38.893 tercatat panel ini**;
kumulatif 6.667.750+38.893 = **6.706.643** + tak tercatat
(R1 percobaan max pertama kosong, usage `{}`, reasoning
17.213 char; tak tercatat lama panel19-R3/panel20-R2-kosong).
Lainnya: Groq-gptoss R1 9.883; Qwen 2.436 kosong; Gemini/
OpenRouter nol. Hemat tercatat vs panel22 (56.722), tapi cap
20k pada reasoning max justru membakar percobaan kosong tak
tercatat — pelajaran: cap jangan di bawah kebutuhan reasoning,
high langsung lebih hemat daripada max+retry.

Definisi dikunci sama panel22: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 2023/2024 lolos D7); B=g×B|DA1;
K=1-(1-A)(1-B); E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay EMSG capture seunit;
U=1-(1-E)(1-L)(1-R). SLA berbayar di luar U. Ekor
tak-terkuantifikasi di luar titik/rentang/envelope, jangan
dijumlah. Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**A TURUN besar, sisanya diam: A 1,8% [1–3] → 0,05%
[0,01–0,30]; K 5,93% → 4,26% [1,81–7,58 joint];
U 0,44% → 0,30% [mekanis 0,109–0,689; envelope longgar
0,1–1,5]. ΔA −1,75pp, ΔK −1,68pp, ΔU −0,14pp. g, B|DA1, L, R
Δ0.** Sebabnya satu: akumulasi TXWIN tidak bertahan antar-paket
di kode acuan (konsumen reset offset tiap paket, bootstrap
perantara tertutup, EP0 tertutup, nol jalur IRQ vektor), jadi
massa A lama yang bertumpu pada gerbang akumulasi kode/HW
runtuh; sisa A hanya mekanisme HW di luar kode terbaca,
didominasi count paket oversized host-custom yang belum uji
perangkat. Nilai perantara sendiri bukan tembok — yang mati
akumulasinya. RS4 blob 0 hit sebab DA MT6789 nol lokal (peran
signer belum terputus, bukan negatif) dan wrap MT6768 sama
kelas: nol geseran g/B|DA1. A baru adalah judgment
orde-besaran berdekomposisi, bukan posterior terukur — titik
lama pun judgment panel.

## R1

- DeepSeek: A0,045% [0,004–0,280] (H total p0,30% × q0,15;
  build0,10 FIFO/NAK0,07 IRQ0,04 count0,02 DMA0,02
  double0,05), g/B|DA1/L/R Δ0, K4,251%, U0,300%, aritmetika
  eksak benar. Rentang lama A [1–3] dinyatakan tidak sah.
- Groq-gptoss: A0,75% [0,4–1,2], g naik 0,63, B|DA1 turun
  6,0%, K4,6%, U0,34%. **Basisnya karangan** (C1–C2), gugur
  sebagai suara angka; arah A turunnya saja yang sejalan.
- Gemini/OpenRouter 429 kuota harian, Qwen kosong: nol suara.

Koreksi C1–C6 (diverifikasi balik ke 2 laporan):
C1 basis Groq karangan — "board-test 1/250", dokumentasi DMA
tak cek count, log USB overrun/interrupt, handler luar poll
2/5 unit: tak ada di fakta; kontribusi count+IRQ ditulis
≥0,45 masing-masing padahal 0,25+0,20.
C2 g naik/B|DA1 turun Groq salah — 5 hit K2 + DA1 MT6768
lolos K2 sudah fakta panel22 (Δg=0 waktu itu); blob RS4
0/485 sebab DA MT6789 absen, bukan noise kandidat; wrap
MT6768 sama kelas ΔB|DA1=0; RS4/MT6768 bukan load D7.
C3 p count DeepSeek 0,02% terlalu kecil tanpa basis — paket
oversized host-custom bukan fault acak: count = panjang paket
diterima; belum uji MUSB terima bulk >512B/EP0 >64B dan DMA
mengikuti count; satu-satunya sisa host-controlled yang bisa
melompati bootstrap satu paket (perlu >~0x414B sentuh EP0-URB
atau >0x84C ep-array; batas FIFO fisik belum terverifikasi).
C4 p lain DeepSeek terlalu besar — timing FIFO/NAK tak bisa
menjalankan handler ekstra (poll→konsumen→reset deterministik,
paket berikut menunggu NAK/FIFO); FIFO double 2×512=0x400
<0x84C sendiri nol (q kombinasi = hitung dobel); IRQ luar poll
tanpa vektor/registrasi handler; build-lain untuk unit
spesifik beracuan slot B kecil.
C5 q=0,15 tanpa basis empiris (seccfg/flag tahap-2/residensi/
D7); rasio A-baru/A-lama harus dinyatakan judgment.
C6 rentang mekanis bukan pengganti diam-diam K joint +
U envelope (status beda); turunkan rentang berstatus sama.

## R2

- DeepSeek terima C1–C6 semua: basis Groq karangan, Δg/
  ΔB|DA1=0, p count tak berdasar dan count/DMA ekor terbuka,
  FIFO/NAK+double+IRQ → 0, build-lain diabaikan, q tak
  berdasar, A0,045% bukan posterior. Cacat: penentu usulannya
  (DA MT6789 menguji B|DA1; residensi q diuji sebelum
  akumulasi terbukti) salah sasaran — dikoreksi R3. Klaim
  envelope U tetap 0,1–1,7 juga dikoreksi R3 (komponen A di
  dalamnya turun).
- Groq-gptoss: 429 TPD dua kali (sisa ±9m52 lalu ±5m44),
  nol suara R2.

## R3

- DeepSeek verifikasi aritmetika sintesis koordinator eksak
  benar (K4,255396%, E0,140323%, U0,300060%, batas kotak
  K1,8098–7,5781, mekanis U0,1091–0,6893), terima
  A0,05% [0,01–0,30] + K/U + envelope 0,1–1,5 sebagai
  judgment bukan CI/posterior, terima urutan penentu
  koordinator bersyarat. Cacat sah yang dicatat: hasil kali
  interval p(H)[0,05–1,5%]×q[0,05–0,25] = 0,0025–0,375%,
  bukan persis rentang A [0,01–0,30] — rentang A judgment
  menyempit, bukan propagasi interval; envelope 1,5 batas
  longgar judgment, bukan konsekuensi aritmetika murni
  (komponen A di E atas: lama 3%×0,08=0,24pp → baru
  0,30%×0,08=0,024pp, selisih 0,216pp). Klaim ΔK-nya
  (−1,67 dari 5,93 bulat) kalah eksak: 5,931765−4,255396
  =1,676369 ≈ −1,68pp. Ambang 0x414/0x84C + batas FIFO
  belum terverifikasi datasheet/uji — jangan jadikan basis
  empiris.

## Sintesis koordinator

- Titik final: **A0,05% [0,01–0,30]**, g0,561 [0,36–0,73],
  B|DA1 7,5% [5–10], B4,2075%, **K4,26% [1,81–7,58 joint]**,
  S_pre0,20 S_DA0,09 Q_pre0,40 Q_DA0,36 (titik tetap; dampak
  suku A maks 0,024pp E), E0,140%, L0,13% [0,02–0,40],
  R0,03%, **U0,30% [mekanis 0,109–0,689; envelope longgar
  0,1–1,5]**. Jangan kutip presisi; rentang K joint, U
  mekanis, dan envelope U beda status, bukan CI bersama.
  Dekomposisi A: p(H) orde 0,3% [0,05–1,5%] × q orde 0,15
  [0,05–0,25] ≈ 0,045% → 0,05%; rentang A judgment
  [0,01–0,30] di dalam hasil kali intervalnya.
- Yang runtuh: akumulasi bulk/EP0 antar-paket + bootstrap
  perantara + caller IRQ di kode acuan. Yang tersisa dari A:
  count paket oversized host-custom (dominan, host-controlled,
  belum uji), lalu ekor kecil DMA-overrun/IRQ-luar-poll/
  build-lain mendekati nol. Rantai kode TXWIN→seccfg/flag
  tetap utuh bersyarat akumulasi HW itu.
- Yang diam: blob RS4 kandidat modulus signer-DA belum
  terputus (0/485, DA MT6789 nol lokal, kontrol K2 5 hit);
  wrap MT6768 generik sekelas MT6833 (chunk stack #49971,
  flag #49972 sama; recv tertimpa #49965 vs #49968 tak
  material). Keduanya Δg=ΔB|DA1=0, bukan jalur P661N.
- Sisa gerbang hidup: bit K2/g + capture R (sekarang massa
  dominan K/U sesudah A runtuh); count oversized MUSB (sisa
  A); hw_init sisa; ekor recovery union bukan jumlah;
  permukaan pasca-SLA nol U.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar gagal — tahap + identitas DA + capture EMSG
  ada/tidak (bit K2+R termurah bila datanya sudah ada; DA
  teridentifikasi 0x7024 terverifikasi ⇒ g=0, K≈A≈0,05%,
  U≈0,16%); (2) berkas DA Transsion pasca-2025/donor
  segenerasi untuk oracle K2 offline (g; MT6768/RS4 tak
  relevan load); (3) uji donor sejenis MUSB paket oversized
  bulk>512/EP0>64: count/DMA mengikuti atau ditolak (sisa A,
  donor bukan unit); (4) audit slot/build lain + vektor IRQ
  offline (ekor A); (5) DA MT6789 untuk oracle blob RS4
  (struktur signer saja, bukan g unit). Bedah brutal23 dua
  sudut selesai, jangan diulang.
- Pelajaran panel: hemat prompt jalan, tapi cap token di
  bawah kebutuhan reasoning membakar percobaan kosong tak
  tercatat (DeepSeek max R1) — high langsung + cap longgar
  lebih hemat total. Suara hidup tetap DeepSeek saja yang
  sah; Groq-gptoss R1 lagi-lagi karangan basis empiris +
  salah definisi g/B|DA1, Gemini/OpenRouter kuota harian
  habis, Qwen reasoning menelan cap 900. Definisi terkunci +
  koreksi C1–C6 + verifikasi aritmetika koordinator tetap
  wajib. Token DeepSeek tercatat 38.893, kumulatif
  6.706.643 + tak tercatat.
