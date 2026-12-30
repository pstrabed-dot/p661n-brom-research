# Brutal47 — Panel debat R1+R2+R3 atas field log +4/+8 pra-platform DA1 — 30 Des 2026

Offline/web publik, HP tidak disentuh, tanpa flash/kirim/beli/
login privat, tanpa payload/PoC. Bahan: `brutal47-logfield.md`,
`brutal46-panel.md`, `brutal46-platform.md` (platform Δ0, nol
material baru). Jangkar panel43/44/45/46: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], p(sesi) 0,94 [0,88–0,98], p(QMU) 0,35
[0,20–0,52], B|DA1 25% [13–35] (produk 25,1685 floor 25),
B 14,03% [4,68–25,55], K 14,07% [4,69–25,77 joint],
S_pre 0,20 Q_pre 0,40 S_DA 0,09 Q_DA 0,36, E 0,458%
[0,152–0,852], L 0,13% [0,02–0,40], R 0,03% [0–0,15],
U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0], kondisional
platform/storage 0,98 [0,94–0,995] bukan penggerak. Transkrip
`panel47-raw/` (prompt r1/r2/r3 + agent-team, keluaran+meta
ter-anonimkan, runner, manifest anggota). R1 fakta mentah
brutal47 tanpa vonis koordinator; semua turunan dihitung ulang
eksak Decimal dari komponen. Cap: DeepSeek 14k semua ronde,
Gemini 8k, Groq-gptoss 2,5k, Groq-qwen 900, OpenRouter 6k,
NVIDIA cap16k reasoning max. 9Router+OmniRoute sudah jalan saat
mulai (terverifikasi /models), tidak dimatikan; OpenHands
terbatas lalu dimatikan, port 8000 mati terverifikasi.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawaban — menunggu browser cloud
parent** (`panel47-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt brutal47 siap kirim
`qwen-web-prompt.txt`/`deepseek-web-prompt.txt`). Suara
mereka tidak dikarang.

Peserta: DeepSeek API R1 Δ0, R2 pertama kosong (usage est.
67.803, cap14k dilewati provider) + retry Δ0 label Tolak
C4/C5 isi Δ0, R3 verifikasi eksak Δ0; Gemini R1/R2/R3 429
nol suara; Groq gpt-oss R1 429, R2 sampah bobot nol, R3+retry
429; Groq qwen R1 429, R2 Δ0 terima C1–C5, R3+retry 429;
OpenRouter ultra R1 Δ0 terpotong penentu cap, R2 terima
C1–C4 Δ0, R3 pertama 20 char cap + retry Δ0. Tambahan: AI
Horde sampah bobot nol; NVIDIA Ultra/SuperVL/Lightning Δ0;
OpenHands+MiniMax Δ0 eksak (harness DeepSeek sama, bukan
model independen). Bukti per anggota:
`panel47-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated): inti
R1 10.669 + R2 kosong 67.803 + R2 retry 10.977 + R3 9.106
= 98.555; OpenHands (model sama) 35.296; **tercatat panel
ini 133.851**; kumulatif 7.751.080 + 133.851 = **7.884.931**
+ tak tercatat (MiniMax token tidak terbaca; + tak tercatat
lama). Lainnya: Gemini 0; Groq-gptoss 3.719; Groq-qwen
2.276; OpenRouter 26.899 (termasuk R3 kosong+retry); AI
Horde 3.737; NVIDIA Ultra 10.295, Super-VL 11.887,
Lightning 12.240.

Definisi dikunci sama panel43/44/45/46: A kontrol pra-DA
(TXWIN); g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×p(kontrol|lolos)0,85×p(build)0,90,
titik judgment floor produk, rentang judgment skala
jangkar; B=g×B|DA1, rentang B endpoint g×endpoint B|DA1;
K=1-(1-A)(1-B) joint endpoint; E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R) mekanis R titik; envelope terpisah.
SLA berbayar di luar U. Anti-dobel: penahan p(sesi) panel31
+ panel40–46 (nol-toleransi pasca-WDT/rstmode/D-cache/USB
host/daun I2C-timer-EMI/RPMB-eMMC/log 14Des/boot-arg unit/
retry eventual/GPT beku; LU-configure maks4x + sesi tak
read-only panel43; reset-key PWRAP 9 poll panel44; sink log
tertutup protokol log_level>4/log_channel 0/1 panel45;
clear-WP RPMB counter maks3+3 severity Q_DA panel46);
kondisional 0,98 sudah dihargai panel40, ditolak sebagai
penggerak/frekuensi, tidak dikalikan 0,94×0,98. Kontrol vs
unbrick terpisah; karangan gugur.

## Vonis

**Δ0 persis semua komponen; yang berubah hanya label
protokol sesi diperketat + syarat p(sesi) dinyatakan
eksplisit bersyarat host patuh. Host bisa memastikan log
mati env penuh (penulis +4/+8 bersih: runtime-init default
level2/channel1 + env verbatim saja, hw_init hanya
+0x28/+0x2C, penulis +8 lain handler pasca-dispatcher) +
pra-env log hidup default bawah WDT hidup + short-read
ambang teknis ≥5B/protokol 0x14 + nol readback
status-sebelum-copy TIDAK menggeser p(sesi) 0,94
[0,88–0,98] Δ0, kondisional 0,98 [0,94–0,995] Δ0, Q_DA
0,36 Δ0, B|DA1 25% [13–35] Δ0, B 14,03% [4,68–25,55] Δ0,
K 14,07% [4,69–25,77 joint] Δ0,00pp, E 0,458%
[0,152–0,852] Δ0, U 0,62% [mekanis 0,202–1,278; envelope
0,1–2,0] Δ0,00pp. A/g/p(QMU)/S/Q/L/R Δ0 persis.**
Sebabnya: (a) naik ditolak — panel45 sudah menghargai sink
tertutup protokol sebagai syarat p(sesi), panel46 menamai
kepatuhan +4/+8 gate sisa; konfirmasi by-construction
menutup gate yang sudah dihargai, bukan massa sukses baru;
titik +0,01 terserap floor25 dan rentang bawah tak naik
karena sisa struct-escape/pointer/DMA + build beda +
WDT/UART2 unit belum tertutup dan rentang judgment tanpa
rubrik tak bisa digeser arbitrer; (b) turun ditolak —
label panel45 channel 0/1 memang salah longgar (assert tak
bergerbang bocor di channel=1), tapi p(sesi) adalah
judgment bersyarat host patuh protokol, dan protokolnya
kini diperketat: **env penuh 0x14 + log_level>4 unsigned +
log_channel=0 persis** (bukan 0/1; short-read ≥5B jaminan
teknis sink saja, bukan protokol karena system_os/ufs ikut
sampah <13B); short-read/channel pilihan host yang
mengendalikan payload penuh, bukan risiko unit; kepatuhan
host aktual tak terukur offline sehingga tak ada frekuensi
untuk menggeser titik dua arah — Δ0 berlaku bersyarat
definisi itu, dicatat eksplisit, bukan klaim host aktual
patuh; (c) pra-env log hidup macet = reset ke preloader
sesi ulang di bawah WDT hidup, kelas retry/nol-toleransi
yang sudah dihargai, bukan hang permanen pasca-WDT-mati
panel45, dan tak ada frekuensi UART macet/reset berulang
yang terukur; (d) nol readback + framing tanpa checksum =
batas evidensi (jaminan atas byte diterima DA1, status 0 =
magic+versi+recv bukan nilai field, keheningan ambigu,
bukti positif notify SYNC), bukan gerbang fisik baru.
Asimetri floor dicatat: ambang floor25 p(sesi)≥0,933707,
naik +0,01 terserap (produk 25,43625), turun −0,01
menembus floor24 (produk 24,90075) — Δ0 berdiri karena
nol gerbang/frekuensi baru, bukan karena floor menyerapnya.
Rentang diam: lantai tak naik (struct-escape/build/WDT
unit belum teruji), atap tak naik. Angka judgment
terstruktur, bukan posterior terukur.

## R1

Tujuh suara Δ0 semua komponen (DeepSeek, OpenRouter vonis
penuh penentu terpotong cap, Ultra, SuperVL, Lightning,
OpenHands eksak, MiniMax eksak), nol dissent angka. Cacat
gugur bagian itu saja: OpenRouter rentang B|DA1 endpoint
karangan + slip K/E/U≈E+L+R + Q_DA assert panel46 salah +
gate-sisa=channel0 + penentu dump armada/EDL karangan;
Ultra WDT diperluas hw_init + checksum/readback sudah
dihargai + MPU/ELF/OOB Δ−0,01..−0,03 karangan; SuperVL
slip E B-bulat + floor ±0,01 arah turun salah + label
"nada"; Lightning slip K 18,32%/E 0,854% persen-fraksi +
fakta sudah diverifikasi panel40–46 karangan + penentu uji
unit; DeepSeek/OpenHands/MiniMax bersih hitungan, penentu
host/SYNC hanya sah audit log yang sudah ada. Serangan
terkuat R1 (channel=1 overcredit panel45, gate tertutup
naik, pra-env/short-read/readback turun) diangkat ke
C4/C5 R2. Horde sampah bobot nol. Gemini+Groq 429; web
belum jawab. Koreksi C1–C5 seperti prompt R2.

## R2

- DeepSeek terima C1–C3, label Tolak C4/C5 tapi isi Δ0
  bersyarat host patuh protokol baru — beda label, bukan
  dissent substansi; cacat restate WDT hw_init + U jumlah
  0,61841 bukan rumus terkunci gugur.
- Groq-qwen terima C1–C5, Δ0; vonis per anggota +
  mean/variance + rentang bawah host parsial karangan
  gugur bagian itu.
- OpenRouter terima C1–C4, tolak C5, Δ0; Q_DA 0,35 dua
  kali + U=E+L+R + vonis per anggota gugur.
- Groq-gptoss sampah bobot nol: tolak C1/C2 tanpa alasan,
  tabel anggota, "total panel −0,0311" selisih ambang
  floor26 karangan.
- Gemini 429.

## R3

Prompt R3 memuat angka verifikasi + label C4. DeepSeek
verifikasi titik+rentang eksak cocok (produk 25,1685→floor
25; ambang [0,933707;0,971055); B 14,025 [4,68–25,55];
K 14,0679875 [4,689532–25,77335]; E 0,45841
[0,152432–0,85182]; U 0,6176377 bukan E+L+R), Δ0
bersyarat host patuh, terima beda label C4 + gptoss bobot
nol. OpenRouter pertama kosong cap, retry Δ0 tapi cacat
0,85/0,90 tak terdefinisi + rentang B g×0,25 salah objek
+ L label replay gugur. Gemini + Groq gptoss/qwen 429
termasuk retry. Sintesis berdiri dari konvergensi R1 Δ0
tujuh suara + R2 substansi Δ0 tiga suara (gptoss nol) +
R3 verifikasi eksak DeepSeek.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  p(sesi) 0,94 [0,88–0,98], **p(QMU) 0,35 [0,20–0,52]**,
  **B|DA1 25% [13–35]**, B 14,03% [4,68–25,55],
  **K 14,07% [4,69–25,77 joint]**, S_pre 0,20 Q_pre 0,40
  S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
  L 0,13% [0,02–0,40], R 0,03% [0–0,15],
  **U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0]**,
  kondisional 0,98 [0,94–0,995] Δ0 bukan penggerak.
  Δ vs panel43/44/45/46: **semua 0,00pp**. Jangan kutip
  presisi; rentang K joint, U mekanis kondisional R
  titik, envelope beda status, bukan CI bersama. Beda
  tampilan 14,025 vs 14,03 pembulatan, bukan Δ.
- Yang diam dan kenapa: field log +4/+8 tertutup sebagai
  peta penulis/pembaca build acuan (nol penimpa
  pra-platform, host pastikan log mati env penuh) bukan
  unit; label protokol sesi diperketat non-numerik:
  **env 0x14 penuh + level>4 + channel=0 persis (0/1
  panel45 gugur), ≥5B teknis bukan protokol, pra-env
  hidup kelas reset-sesi-ulang, status 0 ≠ bukti field,
  bukti SYNC**; p(sesi) eksplisit bersyarat host patuh
  protokol baru — kepatuhan host aktual gerbang evidensi
  terbuka, bukan massa angka. Catatan diagnostik tanpa
  massa: keheningan log sesudah env ambigu log-mati vs
  hang.
- Gerbang hidup tetap g (bit K2 unit), QMU
  discard-vs-stop, capture R, sisa sesi termasuk FSM
  PWRAP + kepatuhan host env log aktual + struct-escape
  +4/+8; gerbang diagnostik: LK fastboot menjawab atau
  tidak.
- Penentu berikutnya urut nilai/biaya (panel43–46
  dipertahankan, penentu karangan dump-armada/MPU/uji-unit
  gugur): (1) bukti lapangan sesi berbayar yang sudah
  terjadi — tahap gagal + identitas DA + capture + log
  11-1/11-2/11-3/env log_level/channel bila ada (bit
  g+R; DA 0x7024 ⇒ g=0, K≈0,05%, U≈0,16%; env channel
  aktual menguji syarat host patuh); (2) cek LK/recovery
  — bila LK menjawab, log pra-heal dulu (dump_pllk, expdb
  utuh), lalu lks/getvar, lalu dump seccfg pasca-heal,
  jangan probe flashing lock/unlock; bukan penentu
  probabilitas; bila LK diam oracle LK/expdb/seccfg gugur
  untuk unit ini; (3) audit registry/struct-escape formal
  DA offline (blx/pointer/DMA +4/+8) + audit LK/Android
  siapa menyetel ulang WP RPMB di boot normal (panel46);
  (4) dokumen publik batas counter RPMB; (5) donor
  segenerasi diskriminator QISAR/RQEIR/BUSERR/
  RQCSR-ACTIVE; (6) dokumen/errata/driver QMU + PWRAP/PMIC
  MT6833 publik; (7) retry X6711 preloader uji K2 saja —
  hunt DA scatter berhenti. Qwen/DeepSeek web menunggu
  browser parent — suara tambahan, jangan ubah angka tanpa
  fakta/basis baru.
- Pelajaran panel: konfirmasi by-construction gate yang
  sudah dihargai bukan massa naik; label syarat yang salah
  longgar diperketat tanpa Δ bila angka bersyarat
  kepatuhan host yang mengendalikan syaratnya, tapi syarat
  kondisionalnya wajib dinyatakan eksplisit; cacat berulang
  definisi/rentang karangan (OpenRouter/Lightning),
  slip B-bulat/persen-fraksi/U=E+L+R, floor ±0,01 arah
  turun salah, tabel anggota bukan komponen (Groq/
  OpenRouter R2), label Tolak/Terima tanpa dissent
  substansi (DeepSeek/OpenRouter C4), sampah parafrase
  (Horde) + sampah total-panel (Groq-gptoss R2), 429 TPD
  Groq + kuota Gemini, reasoning menelan cap (OpenRouter
  R1/R3, DeepSeek R2 kosong 67.803 tok est. melewati
  cap14k provider). Token DeepSeek tercatat 133.851,
  kumulatif 7.884.931 + tak tercatat.
