# Brutal25 — Panel debat R1+R2+R3 atas 2 sudut brutal25 — 30 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli, tanpa
payload/PoC. Bahan: `brutal25-qmu-decerr.md`,
`brutal25-atag-boot.md`. Jangkar panel24: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], B|DA1 20% [10–30] (p(QMU) 0,30
[0,15–0,45] × 0,90 × 0,85 × 0,90 = 20,7 → titik judgment 20),
K 11,26% [3,61–22,13 joint], L 0,13% [0,02–0,40],
U 0,53% [mekanis 0,167–1,160; envelope longgar 0,1–1,9].
Transkrip `panel25-raw/` (prompt-r1/r2/r3, keluaran+meta
ter-anonimkan, `run_panel25.py`). Materi ke panel hanya teknis
anonim unit brick, tanpa nama/token. Prompt hemat: fakta
ringkas, batas keluaran 500/400/300 kata, cap DeepSeek 14k,
Gemini/Groq-gptoss 8k, Qwen 10k, OpenRouter 6k, semua high.

Peserta: DeepSeek `hms/deepseek-v4.1-flash-free` via 9Router lokal
high (R1+R2+R3 keluar), Gemini
`gemini-3-flash-preview` thinkingLevel=high (R1 keluar,
R2 429 kuota), Groq `openai/gpt-oss-120b` high 8k R1 keluar
kosong (reasoning 7.998/8.000), Groq `qwen/qwen3.8-27b` high
10k R1 keluar kosong (reasoning 10.000/10.000), OpenRouter
ultra→lightning 429 free-models-per-day. Suara hidup:
DeepSeek penuh + Gemini R1 (sebagian gugur, lihat C1).

Token DeepSeek (100M sekali pakai, usage estimated): R1
11.382 + R2 7.454 + R3 4.865 = **23.701 tercatat panel ini**;
kumulatif 6.736.802+23.701 = **6.760.503** + tak tercatat lama
(panel19-R3/panel20-R2-kosong/panel23-R1-max/panel24-R2-pertama).
Lainnya: Gemini R1 total 4.515 (thoughts 1.845); Groq-gptoss
9.416 kosong; Qwen 11.448 kosong; OpenRouter nol. Hemat
tercatat vs panel24 (30.159).

Definisi dikunci sama panel24: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 2023/2024 lolos D7); B=g×B|DA1;
K=1-(1-A)(1-B); E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay EMSG capture seunit;
U=1-(1-E)(1-L)(1-R). SLA berbayar di luar U. Ekor recovery
tak-terkuantifikasi di luar titik/rentang/envelope, jangan
dijumlah ke L. Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**B|DA1/K/U NAIK moderat, L diam: B|DA1 20% [10–30] → 27%
[14–38]; K 11,26% → 15,19% [5,05–27,96 joint]; U 0,53% →
0,65% [mekanis 0,214–1,349; envelope longgar 0,1–2,0];
L 0,13% [0,02–0,40] Δ0. ΔB|DA1 +7pp, ΔK +3,93pp,
ΔU +0,12pp. A, g, R, S/Q Δ0; OTG Δ0 numerik.** Sebabnya
satu: p(QMU lolos) 0,30 [0,15–0,45] → 0,40 [0,22–0,58] —
kredit parsial, bukan adopsi cabang bedah utuh. Cabang bedah
(a) discard+done 55–75 + (b) parsial <5 (≈67,5 titik
ternormalisasi lawan (c2) stop 20–40 + (c1) hang <5) tidak
diadopsi penuh karena panel24 sudah menghargai DECERR
default-slave + posted-write dibuang + nol interrupt
bus-error, MTU3≠MUSB MT6833, filosofi stop-bukan-skip QMU,
dan bedah sendiri menolak menggeser kontrol bersih 15–30%
tanpa donor. Yang benar-benar baru dan dikreditkan: driver
`mtu3_qmu` dibaca utuh (taksonomi error hanya
checksum/length/ZLP, nol bit/register/handler BRESP, GPD
tanpa field bus-error), ROM=slave terpetakan
OKAY-discard/SLVERR vs gap=DECERR dipisah, DEVAPC
transaksi-selesai+interrupt, (c1) hang bus <5 dicoret
praktis — sisa fatal murni (c2) stop senyap. OTG recovery
mode2 terbukti kode (g_boot_mode=2 → atag,boot[2]=2 →
enable=1, overlay DTBO 59 fragment/106 fixup nol yatim,
a/b identik; fastboot boot mode0) hanya menguatkan ekor
kualitatif di luar L — enable≠kontrol, kesamaan unit +
probe runtime + rantai host belum bukti, ΔL/envelope dari
OTG = 0; envelope naik hanya karena ekor B. Angka baru
adalah judgment terstruktur berdekomposisi, bukan posterior
terukur; titik lama pun judgment panel.

## R1

- DeepSeek: normalisasi cabang titik (a)65+(b)2,5 lolos
  67,5 lawan (c2)30+(c1)2,5; kredit 20–40% (titik 30%)
  atas gap 37,5pp dari 0,30 → p(QMU) 0,4125 [0,375–0,45],
  B|DA1 28,40% [25,82–30,98], K 15,97% [9,30–22,85],
  U 0,68%, OTG/S/Q Δ0. **Rentang terlalu sempit** (C2).
- Gemini: p(QMU) 0,38 [0,25–0,50], B|DA1 25,4% [15–33],
  K 14,29%, U 0,63%, ΔL 0. **Sebagian gugur** (C1):
  "DECERR⇒halt permanen" mengarang cabang (c2) jadi fakta,
  OTG disalahpahami tahap preloader, aritmetika/rentang/
  envelope cacat, penentu fuzzing/injeksi ditolak.
- Groq gptoss+qwen kosong (reasoning menelan cap hemat),
  OpenRouter 429: nol suara.

Koreksi C1–C5 (diverifikasi balik ke 2 laporan):
C1 Gemini — DECERR⇒halt bukan fakta, itu (c2) 20–40%;
nol-bit BRESP justru mendukung discard. OTG =
`tran_otg_probe` kernel recovery, bukan preloader/vbus PL.
0,38×0,6885=26,16 bukan 25,4 (diskon normalisasi dobel,
cabang sudah di pQMU); rentang K [5,2–25,1] tak cocok
endpoint; envelope 2,3 karangan.
C2 DeepSeek — rentang [25,82–30,98] hanya propagasi kredit
pQMU, faktor sesi/kontrol/build ditahan titik padahal
panel24 [10–30] memuat ketidakpastiannya; joint K bawah
9,30 menghapus ekor g-rendah×faktor-rendah tanpa bukti;
envelope diskala rasio = metode karangan.
C3 Kredit parsial sah, novelty lebih besar dari kata
DeepSeek R1 (driver utuh, ROM/gap dipisah, DEVAPC, c1
gugur), tapi dibatasi MTU3≠MUSB + stop-filosofi + penolakan
bedah menggeser 15–30. Kredit 20–40% DeepSeek dan titik
0,38 Gemini mengapit usul koordinator 0,40.
C4 Usul koordinator: p(QMU) 0,40 [0,22–0,58] × 0,90 × 0,85
× 0,90 = 27,54 → titik judgment B|DA1 27% [14–38] (diskon
gaya panel24 20,7→20; rentang judgment menyempit di dalam
produk ekstrem, bukan propagasi interval/CI).
C5 OTG ΔL/envelope numerik = 0, S/Q Δ0 (fetch bersih
sudah di kontrol bersih), A/g/R Δ0.

## R2

- DeepSeek terima C1–C5 (C3 sebagian: novelty dibatasi,
  kredit jangan penuh), angka final = usul koordinator.
  Cacat kecil: tulis "0,5625×27" (g=0,561; hasil tabelnya
  tetap benar), bingung kebetulan numerik B 15,15% =
  batas bawah raw B|DA1 0,22×0,6885 (definisi B tetap
  g×B|DA1), penentu hanya OTG mengabaikan gerbang dominan
  — dikoreksi R3.
- Gemini: 429 kuota, nol suara R2.

## R3

- DeepSeek verifikasi B/K/Δ titik benar, terima sintesis +
  urutan penentu koordinator. Cacat sah yang dicatat:
  rentang [14–38] judgment bukan CI; union K/U definisi
  terkunci panel-panel lama, bukan probabilitas eksak tanpa
  asumsi independensi; kredit p(QMU) 0,40 judgment tanpa
  bukti langsung MT6833. Cacat R3 yang ditolak koordinator:
  ΔK +3,93pp benar eksak (15,1894−11,2644; klaim +3,885
  dari B=20% salah basis); U mekanis atas 1,349 adalah
  persen, bukan probabilitas >1; rentang K/E memang
  turunan endpoint g×B|DA1 dan A/L; g=0 ⇒ K=A≈0,05%,
  bukan K=0.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  p(QMU) 0,40 [0,22–0,58], **B|DA1 27% [14–38]**,
  B 15,15% [5,04–27,74], **K 15,19% [5,05–27,96 joint]**,
  S_pre 0,20 S_DA 0,09 Q_pre 0,40 Q_DA 0,36 (titik tetap),
  E 0,495% [0,164–0,923], **L 0,13% [0,02–0,40] Δ0**,
  R 0,03%, **U 0,65% [mekanis 0,214–1,349; envelope
  longgar 0,1–2,0]**. Jangan kutip presisi; rentang K
  joint, U mekanis, dan envelope U beda status, bukan CI
  bersama. Dekomposisi B|DA1: p(QMU) 0,40 × p(sesi) 0,90 ×
  p(kontrol|lolos) 0,85 × p(build) 0,90 = 27,54% → titik
  judgment 27%.
- Yang naik: massa B makin dominan K/U. Gerbang tertutup
  offline run ini: (c1) hang bus praktis gugur; pengecualian
  atag,boot LK + keutuhan overlay DTBO tertutup di acuan.
  Sisa B: (c2) QMU stop senyap pada DECERR (dominan,
  donor-only), lalu ekor sesi ram_test/build/kontrol dinamis.
- Yang diam: OTG host recovery kini terbukti kode bersyarat
  (mode2 + DTBO tuntas), bukan lagi dugaan enum — tapi
  tanpa kesamaan unit, bukti runtime, dan rantai kontrol
  host, ΔL/envelope-numerik dari OTG tetap 0, hanya ekor
  kualitatif menguat. g/A/R tak tersentuh dua bedah ini.
- Sisa gerbang hidup: bit K2/g + capture R (mengali seluruh
  B yang kini besar); QMU discard-vs-stop (sisa B|DA1);
  sesi ram_test; hw_init sisa; ekor recovery union bukan
  jumlah; permukaan pasca-SLA nol U.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar gagal — tahap + identitas DA + capture
  EMSG ada/tidak (bit g+R termurah bila datanya sudah ada;
  DA teridentifikasi 0x7024 terverifikasi ⇒ g=0, K≈A≈0,05%,
  U≈0,16%); (2) uji donor segenerasi satu paket: QMU tulis
  gap/ROM done vs stop + urutan sesi ram_test→boot_to
  (p(QMU)+p(sesi), donor bukan unit brick); (3) observasi
  recovery nyata log `chg_commn boot mode = 2` /
  `otg enabled` + kesamaan LK/DTBO/BCB unit (ekor OTG
  saja). Bedah brutal25 dua sudut selesai, jangan diulang.
- Pelajaran panel: dua suara R1 sepakat arah+besaran kasar
  (pQMU 0,38–0,41) tapi cacat berlawanan — DeepSeek rentang
  sempit palsu, Gemini mekanisme karangan + aritmetika
  longgar; koreksi definisi yang memutus, bukan rata-rata.
  Cap hemat 8–10k membunuh Groq high dua-duanya (reasoning
  menelan cap) — panel berikut Groq perlu cap lebih besar
  atau effort lebih rendah. Token DeepSeek tercatat
  23.701, kumulatif 6.760.503 + tak tercatat.
