# Brutal40 — Panel debat R1+R2+R3 atas DA1 init platform/storage — 30 Des 2026

Offline/web publik, HP tidak disentuh, tanpa flash/kirim/beli/
login privat, tanpa payload/PoC. Bahan:
`brutal40-da1-init.md`, `brutal40-platform.md`,
`brutal39-panel.md`. Jangkar panel39: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], p(sesi) 0,94 [0,88–0,98], p(QMU) 0,35
[0,20–0,52], B|DA1 25% [13–35] (produk 25,1685 floor 25),
B 14,03% [4,68–25,55], K 14,07% [4,69–25,77 joint],
S_pre 0,20 Q_pre 0,40 S_DA 0,09 Q_DA 0,36,
E 0,458% [0,152–0,852], L 0,13% [0,02–0,40], R 0,03%
[0–0,15], U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0].
Transkrip `panel40-raw/` (prompt r1/r2/r3 + agent-team,
keluaran+meta ter-anonimkan, runner, manifest anggota).
R1 fakta mentah brutal40 tanpa vonis koordinator; semua
turunan dihitung ulang eksak dari komponen. Cap: DeepSeek
R1 14k, Gemini 8k, Groq-gptoss 2,5k, Groq-qwen 900,
OpenRouter 6k, NVIDIA cap16k reasoning max. 9Router+
OmniRoute sudah jalan saat mulai (terverifikasi), tidak
dimatikan; OpenHands terbatas lalu dimatikan, port
8000/18000 mati terverifikasi.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawaban — menunggu browser cloud
parent** (`panel40-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt brutal40 siap kirim di
dalamnya). Suara mereka tidak dikarang.

Peserta: DeepSeek API R1+R2+R3 Δ0; Gemini 429 tiga ronde;
Groq gpt-oss R1 429, R2 Δ0 substansi label Tolak C1–C4,
R3 terima Δ0 slip E (retry jendela TPD); Groq qwen R1 429,
R2 terima C1–C5, R3 verifikasi terpotong slip E (retry);
OpenRouter ultra R1 dissent p(sesi) 0,95, R2 Δ0 label Tolak
C1, R3 Δ0. Tambahan: AI Horde menolak menjawab bobot nol;
NVIDIA Ultra/SuperVL Δ0, Lightning kosong cap16k;
OpenHands+MiniMax Δ0 (harness DeepSeek sama, bukan model
independen). Bukti per anggota:
`panel40-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated): inti
R1 10.161 + R2 5.692 + R3 5.164 = 21.017; OpenHands (model
sama) 30.587; **tercatat panel ini 51.604**; kumulatif
7.333.118+51.604 = **7.384.722** + tak tercatat (MiniMax
token tidak terbaca; + tak tercatat lama). Lainnya: Gemini
0 (429); Groq-gptoss 5.306; Groq-qwen 3.955; OpenRouter
12.682; AI Horde 1.976; NVIDIA Ultra 4.366, Super-VL
8.097, Lightning 18.094.

Definisi dikunci sama panel39: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×p(kontrol|lolos)0,85×p(build)0,90,
titik judgment floor produk, rentang judgment skala
jangkar; B=g×B|DA1, rentang B endpoint g×endpoint B|DA1;
K=1-(1-A)(1-B) joint endpoint; E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R) mekanis R titik; envelope terpisah.
SLA berbayar di luar U. Anti-dobel: penahan p(sesi) panel31
(init platform/storage belum diaudit + nol-toleransi
pasca-WDT/rstmode/D-cache/USB host), panel32–39 Δ0 kecuali
panel35 p(QMU) 0,40→0,35. Kontrol vs unbrick terpisah;
karangan gugur.

## Vonis

**Δ0 persis semua komponen. Usulan p(platform/storage
lolos | sync/env/hw lolos) 0,98 [0,94–0,995] TIDAK
menggerakkan p(sesi) 0,94 [0,88–0,98] Δ0; B|DA1 25%
[13–35] Δ0; B 14,03% [4,68–25,55] Δ0; K 14,07%
[4,69–25,77 joint] Δ0,00pp; E 0,458% [0,152–0,852] Δ0;
U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0] Δ0,00pp.
A/g/p(QMU)/S/Q/L/R Δ0 persis.** Sebabnya: 0,98 adalah
judgment kondisional satu tahap, konsisten dengan p(sesi)
seluruh sesi 0,94 (sisa tahap tersirat 0,94/0,98=0,9592,
tak teridentifikasi); dekomposisi lama p(sesi) tidak ada
di fakta, mengali 0,94×0,98=0,9212 dobel-hitung dan
mensubstitusi 0,98 jadi p(sesi) campur objek. Penahan
panel31 "init platform/storage belum diaudit" tertutup
sebagian (stub/return-diabaikan/strap deterministik/isi
korup tak dibaca/log UFS unit brick), tapi sisa penahan
utuh: nol-toleransi pasca-WDT-mati, rstmode, D-cache, USB
host, daun link-init UFS/I2C/timer/EMI tak diaudit, log
14 Des beda tool/build, boot-arg unit tak dibaca, retry
power-cycle eventual bukan per-sesi. Gerak +0,01 ke 0,95
pun tanpa basis pembeda dari Δ0 dan diserap floor
(produk 25,43625 floor 25; ambang floor 25 p(sesi)
[0,933707;0,971055), floor 26 baru di p≥0,971055, mis.
0,98→26,2395 bukan usulan). Rentang p(sesi) diam: lantai
tak naik (daun/log/build), atap tak naik (0,99 melampaui
kondisional platform + campur eventual). Platform nol
material baru. Angka judgment terstruktur, bukan posterior
terukur.

## R1

Lima suara Δ0 semua komponen (DeepSeek eksak, Ultra,
SuperVL, OpenHands eksak, MiniMax eksak), satu dissent
OpenRouter p(sesi) 0,95 [0,89–0,99] titik B/K/E/U Δ0 via
floor. Cacat gugur bagian itu saja: OpenRouter
dekomposisi 0,98×0,97×0,99×0,99 faktor karangan,
"nol-toleransi tertutup karena WDT dimatikan" terbalik
(WDT mati = hang permanen), rentang B|DA1 [13–39] +
B/K/E/U melebar propagasi melanggar definisi jangkar,
penentu JTAG/EDL/capture unit target karangan + capture
g+R/LK hilang; Ultra dekomposisi transport/scatter/auth/
DL/exec =0,912 karangan bertentangan vonisnya 0,94, ambang
floor "<0,005" salah (perlu +0,031055), penentu
JTAG/SPI/EDL/beli donor karangan; DeepSeek/OpenHands/
MiniMax identitas build/boot-arg/audit daun di atas
capture+LK tanpa basis nilai; SuperVL hanya ambang bawah
floor. Gemini+Groq 429; Horde menolak; Lightning kosong
cap; web belum jawab. Koreksi C1–C5 seperti prompt R2.

## R2

- DeepSeek + Groq-qwen terima C1–C5 semua. Gemini 429.
- OpenRouter tulis "Tolak C1" tapi isinya p(sesi) 0,94 Δ0
  semua komponen, terima C2–C5, dissent 0,95 tidak
  dipertahankan — beda label, bukan dissent substansi.
- Groq-gptoss (retry) tulis Tolak C1–C4 terima C5, isi
  Δ0; dissentnya karangan gugur (timestamp watchdog,
  capture p(sesi) 0,943±0,002, checksum boot-arg — nol di
  fakta), tabel salah label anggota=komponen.

## R3

Prompt R3 memuat ambang floor + aturan E eksak. DeepSeek
verifikasi titik+ambang eksak cocok (produk 25,1685→floor
25; ambang [0,933707;0,971055); 0,95→25,43625 floor 25;
0,98→26,2395 floor 26; B 14,025 [4,68–25,55]; K
14,0679875 [4,689532–25,77335]; E 0,45841
[0,152432–0,85182]; U 0,6176377), terima Δ0+C5; keberatan
rentang mekanis U bebas-R adalah definisi terkunci sejak
awal (mekanis kondisional R titik), bukan mismatch — sama
panel37–39. OpenRouter terima Δ0+C5 verifikasi cocok,
usulnya sendiri 0,95 dinyatakan gugur. Groq-qwen (retry)
verifikasi terpotong cap900 slip persen/fraksi E
(0,495/0,855) + rumus K; Groq-gptoss (retry) terima Δ0+C5
slip E 0,4585 + rekomendasi "0,95 dipertahankan/Ultra
0,912 diakui" karangan gugur. Gemini 429. Aritmetika
koordinator dihitung ulang dari komponen (python
Decimal): sama persis angka DeepSeek R3 di atas. Sintesis
berdiri dari konvergensi R1 Δ0 lima suara + R2 penerimaan
C1–C5/Δ0 substansi + R3 verifikasi eksak; dissent
OpenRouter R1 tanpa basis fakta.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  p(sesi) 0,94 [0,88–0,98], **p(QMU) 0,35 [0,20–0,52]**,
  **B|DA1 25% [13–35]**, B 14,03% [4,68–25,55],
  **K 14,07% [4,69–25,77 joint]**, S_pre 0,20 Q_pre 0,40
  S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
  L 0,13% [0,02–0,40], R 0,03% [0–0,15],
  **U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0]**.
  Δ vs panel39: **semua 0,00pp**. Jangan kutip presisi;
  rentang K joint, U mekanis kondisional R titik,
  envelope beda status, bukan CI bersama. Beda tampilan
  14,025 vs 14,03 pembulatan, bukan Δ.
- Yang diam dan kenapa: p(platform) 0,98 kondisional
  menutup sebagian satu penahan panel31 tapi tidak
  terpetakan ke p(sesi) tanpa dekomposisi terukur; sisa
  sesi (nol-toleransi/rstmode/D-cache/USB host/daun UFS)
  tetap penahan. Catatan operasional masuk ledger tanpa
  massa: notify SYNC datang = platform/storage+registry
  lolos, diam permanen = storage/registry, reset ±10 dtk
  = pra-platform/host; init_dram jangan disisipkan
  (dram_size stub 4 GiB jalur preloader, koreksi
  brutal27; get_ram_info pembeda bit1 boot-arg di donor);
  ufs_provision env tak dikonsumsi, kirim 0.
- Gerbang hidup tetap g (bit K2 unit), QMU
  discard-vs-stop, capture R, sisa sesi; gerbang
  diagnostik: LK fastboot menjawab atau tidak.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar yang sudah terjadi — tahap gagal +
  identitas DA + capture (bit g+R; DA 0x7024 ⇒ g=0,
  K≈0,05%, U≈0,16%); (2) cek LK/recovery — bila LK
  menjawab, log pra-heal dulu (dump_pllk, expdb utuh),
  lalu lks/getvar, lalu dump seccfg pasca-heal, jangan
  probe flashing lock/unlock; bukan penentu probabilitas,
  tak mengubah nilai ex-ante capture/donor; bila LK diam
  oracle LK/expdb/seccfg gugur untuk unit ini; (3) donor
  segenerasi diskriminator QISAR/RQEIR/BUSERR/RQCSR-ACTIVE
  (termasuk get_ram_info dram_size); (4) dokumen/errata/
  driver QMU MT6833 publik; (5) retry X6711 preloader uji
  K2 saja — hunt DA scatter berhenti. Audit daun UFS/
  identitas build log 14 Des nilai informasinya sisa 2%
  kondisional, di bawah penentu di atas. Qwen/DeepSeek
  web menunggu browser parent — suara tambahan, jangan
  ubah angka tanpa fakta/basis baru.
- Pelajaran panel: angka kondisional satu tahap yang
  konsisten dengan titik lama tidak menggeser titik tanpa
  dekomposisi; cacat berulang dekomposisi karangan
  (OpenRouter/Ultra), WDT terbalik, rentang propagasi
  melanggar jangkar, penentu JTAG/EDL karangan, label
  Tolak tanpa dissent substansi (OpenRouter/Groq-gptoss),
  dissent fakta karangan (Groq-gptoss R2), slip
  persen/fraksi cap kecil (Groq-qwen R3), reasoning
  menelan cap (Lightning kosong, Gemini 429 penuh).
  Token DeepSeek tercatat 51.604, kumulatif 7.384.722 +
  tak tercatat.
