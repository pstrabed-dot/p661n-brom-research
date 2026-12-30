# Brutal45 — Panel debat R1+R2+R3 atas peta platform_init DA1 — 30 Des 2026

Offline/web publik, HP tidak disentuh, tanpa flash/kirim/beli/
login privat, tanpa payload/PoC. Bahan:
`brutal45-platform-init.md`, `brutal45-platform.md`,
`brutal43-panel.md`, `brutal44-panel.md`. Jangkar panel43/44:
A 0,05% [0,01–0,30], g 0,561 [0,36–0,73], p(sesi) 0,94
[0,88–0,98], p(QMU) 0,35 [0,20–0,52], B|DA1 25% [13–35]
(produk 25,1685 floor 25), B 14,03% [4,68–25,55],
K 14,07% [4,69–25,77 joint], S_pre 0,20 Q_pre 0,40
S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852], L 0,13%
[0,02–0,40], R 0,03% [0–0,15], U 0,62% [mekanis
0,202–1,278; envelope 0,1–2,0], kondisional platform/storage
0,98 [0,94–0,995] bukan penggerak. Transkrip `panel45-raw/`
(prompt r1/r2/r3 + agent-team, keluaran+meta ter-anonimkan,
runner, manifest anggota). R1 fakta mentah brutal45 tanpa
vonis koordinator; semua turunan dihitung ulang eksak Decimal
dari komponen. Cap: DeepSeek 14k semua ronde, Gemini 8k,
Groq-gptoss 2,5k, Groq-qwen 900, OpenRouter 6k, NVIDIA
cap16k reasoning max. 9Router+OmniRoute sudah jalan saat mulai
(terverifikasi /models), tidak dimatikan; OpenHands terbatas
lalu dimatikan, port 8000/18000 mati terverifikasi.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawaban — menunggu browser cloud
parent** (`panel45-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt brutal45 siap kirim
`qwen-web-prompt.txt`/`deepseek-web-prompt.txt`). Suara
mereka tidak dikarang.

Peserta: DeepSeek API R1+R2+R3 Δ0 terima C1–C5 verifikasi
eksak; Gemini R1/R2 429, R3 Δ0 verifikasi; Groq gpt-oss R1
429, R2 Δ0 label Tolak C5 isi Δ0 terpotong cap, R3+retry 429;
Groq qwen R1/R2 429, R3 Δ0 verifikasi; OpenRouter ultra R1 Δ0
cacat C1, R2 terima C1–C5 Δ0, R3 verifikasi Δ0. Tambahan: AI
Horde sampah bobot nol; NVIDIA Ultra/SuperVL/Lightning Δ0;
OpenHands+MiniMax Δ0 eksak (harness DeepSeek sama, bukan
model independen). Bukti per anggota:
`panel45-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated): inti
R1 9.901 + R2 13.348 + R3 4.090 = 27.339; OpenHands (model
sama) 32.517; **tercatat panel ini 59.856**; kumulatif benar
7.624.487 (7.505.018 + panel43 55.013 + panel44 64.456;
panel44 belum menghitung panel43, koreksi) + 59.856 =
**7.684.343** + tak tercatat (MiniMax token tidak terbaca;
DeepSeek R1 pertama kosong usage tak terbaca; + tak tercatat
lama). Lainnya: Gemini 4.093; Groq-gptoss 4.137; Groq-qwen
1.151; OpenRouter 18.294; AI Horde 3.382; NVIDIA Ultra
12.079, Super-VL 9.911, Lightning 12.420.

Definisi dikunci sama panel43/44: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×p(kontrol|lolos)0,85×p(build)0,90,
titik judgment floor produk, rentang judgment skala
jangkar; B=g×B|DA1, rentang B endpoint g×endpoint B|DA1;
K=1-(1-A)(1-B) joint endpoint; E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R) mekanis R titik; envelope terpisah.
SLA berbayar di luar U. Anti-dobel: penahan p(sesi) panel31
+ panel40–44 (nol-toleransi pasca-WDT/rstmode/D-cache/USB
host/daun I2C-timer-EMI/RPMB-eMMC/log 14Des/boot-arg unit/
retry eventual/GPT beku; LU-configure maks4x + sesi tak
read-only panel43; reset-key PWRAP 9 poll panel44),
kondisional 0,98 sudah dihargai panel40, ditolak sebagai
penggerak, tidak dikalikan 0,94×0,98; protokol sesi minimal
brutal31 (log_level>4, log_channel 0/1) sudah syarat
p(sesi). Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**Δ0 persis semua komponen. Peta platform_init tuntas
(WDT-off → 5 stub low-power 11-1 → reset-key PWRAP 11-2 →
strap → init UFS 11-3 → get-info return diabaikan → dram
stub EMI tanpa HW → return; daun terakhir WDT-off/dram/
assert/getter terbukti bukan gerbang permanen) TIDAK
menaikkan p(sesi) 0,94 [0,88–0,98] Δ0 maupun kondisional
0,98 [0,94–0,995] Δ0; sink log poll tak berujung pasca-WDT
(UART2 bit0 / DMA USB framed bit1, koreksi asumsi brutal44
log tak hang) yang tertutup log_level>4/log_channel=0 TIDAK
menurunkan p(sesi) Δ0; clear write-protect RPMB persisten
pra-SLA return diabaikan TIDAK menggeser Q_DA 0,36/p(sesi)/U
Δ0; B|DA1 25% [13–35] Δ0; B 14,03% [4,68–25,55] Δ0;
K 14,07% [4,69–25,77 joint] Δ0,00pp; E 0,458%
[0,152–0,852] Δ0; U 0,62% [mekanis 0,202–1,278; envelope
0,1–2,0] Δ0,00pp. A/g/p(QMU)/S/Q/L/R Δ0 persis.**
Sebabnya tiga arah di dalam anggaran yang sama: (a)
penutupan audit tanpa frekuensi/outcome perangkat tidak
menaikkan titik/rentang — sisa eMMC tak terjangkau strap
UFS, vsnprintf, struct-escape/blx, build unit, strap unit
inferensi log 14Des tetap utuh; (b) sink log gerbang
permanen bernama baru, tapi tertutup dalam definisi
p(sesi) berprotokol brutal31 yang sudah jadi syarat
baseline (log_level>4 mematikan printf platform_init,
log_channel=0 mematikan sink; runtime packet platform_init
menimpa +0x10/+0x14/+0x1C, getter baca +4, sink baca +8 —
tak tertimpa di fungsi ini), di luar protokol tidak diberi
angka dan bukan massa tersembunyi di dalam 0,94; batas
bukti dicatat: peran field +4/+8 inferensi offset,
hw_init/pra-platform belum diaudit di materi ini, kepatuhan
host bukan fakta kode, keadaan UART2/DMA unit tak diketahui
— cukup menolak Δ turun tanpa basis, belum cukup klaim
"tertutup penuh" absolut; (c) clear-WP sudah bernama
brutal42, severity tanpa frekuensi sudah dihargai panel43,
paparan kondisional sesudah probe UFS sukses (bukan
frekuensi gagal tiap init), label Q_DA mutu/severity di
luar U, bukan L. Asimetri floor dicatat: ambang floor25
p(sesi)≥0,933707, naik +0,01 terserap (produk 25,43625),
turun −0,01 menembus floor24 (produk 24,90075) — Δ0 turun
berdiri karena sink tertutup definisi protokol + clear-WP
sudah dihargai, bukan karena floor menyerapnya. Rentang
diam: lantai tak naik (sink/pra-platform/build unit belum
teruji), atap tak naik. Platform nol material baru. Angka
judgment terstruktur, bukan posterior terukur.

## R1

Tujuh suara Δ0 semua komponen (DeepSeek, OpenRouter, Ultra,
SuperVL, Lightning, OpenHands eksak, MiniMax eksak), nol
dissent angka. Cacat gugur bagian itu saja: OpenRouter
penentu UART BROM/test-point/BOOT_STRAP/OTA-diff karangan +
offset getter/sink tertukar + "mustahil by construction/
env tak bisa ditimpa" terlalu kuat + sink hang "pasti";
DeepSeek/SuperVL slip B bulat 14,03 di K/E/U; SuperVL
cabang tak diambil "pada unit ini" karangan strap; Ultra
definisi R/p(QMU) karangan + kondisional seolah tak ada +
slip K/U + risiko tool-bug→envelope/rentang karangan +
penentu dump RAM/datasheet harapan; Lightning clear-WP→L
salah wadah + hitung E/K salah + penentu daftar komponen +
"tutup sepenuhnya" terlalu kuat; MiniMax paparan clear-WP=1
+ slip tampilan K. Horde sampah parafrase bobot nol.
Gemini+Groq 429; web belum jawab. Koreksi C1–C5 seperti
prompt R2.

## R2

- DeepSeek terima C1–C5 semua, Δ0.
- OpenRouter terima C1–C5 semua, Δ0, hitung eksak cocok.
- Groq-gptoss terima C1–C4, label Tolak C5 tapi isi Δ0
  (syarat Δ0 terpenuhi, terpotong cap2,5k) — beda label,
  bukan dissent substansi.
- Gemini + Groq-qwen 429.

## R3

Prompt R3 memuat angka verifikasi + label Groq-gptoss.
DeepSeek verifikasi titik+rentang eksak cocok (produk
25,1685→floor 25; ambang [0,933707;0,971055); B 14,025
[4,68–25,55]; K 14,0679875 [4,689532–25,77335]; E 0,45841
[0,152432–0,85182]; U 0,6176377), terima Δ0+label.
OpenRouter cocok sempurna Δ0 terima label. Gemini + Groq-
qwen verifikasi cocok Δ0 terima label (kalimat penahan
keduanya longgar, gugur bagian itu). Groq-gptoss retry 429.
Sintesis berdiri dari konvergensi R1 Δ0 tujuh suara + R2
penerimaan/substansi Δ0 + R3 verifikasi eksak empat suara.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  p(sesi) 0,94 [0,88–0,98], **p(QMU) 0,35 [0,20–0,52]**,
  **B|DA1 25% [13–35]**, B 14,03% [4,68–25,55],
  **K 14,07% [4,69–25,77 joint]**, S_pre 0,20 Q_pre 0,40
  S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
  L 0,13% [0,02–0,40], R 0,03% [0–0,15],
  **U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0]**,
  kondisional 0,98 [0,94–0,995] Δ0 bukan penggerak.
  Δ vs panel43/44: **semua 0,00pp**. Jangan kutip presisi;
  rentang K joint, U mekanis kondisional R titik,
  envelope beda status, bukan CI bersama. Beda tampilan
  14,025 vs 14,03 pembulatan, bukan Δ.
- Yang diam dan kenapa: platform_init tertutup sebagai
  peta call langsung jalur +8=3/strap UFS hanya untuk
  acuan, bukan unit; sink log masuk ledger sebagai gerbang
  permanen bernama yang tertutup syarat env protokol
  (log_level>4/log_channel=0 bukan sekadar anti-desync,
  melainkan penutup hang pasca-WDT — syarat sesi ditegaskan,
  tanpa massa baru); clear-WP tetap severity Q_DA di luar
  U. Catatan diagnostik tanpa massa: hang tanpa 11-1 =
  WDT-off/stub/log mati, 11-1 tanpa 11-2 = reset-key atau
  sink, 11-2 tanpa 11-3 = storage/configure atau sink,
  INFO tanpa dram praktis hanya sink; tanpa log channel
  semuanya sama (SYNC tak datang, tanpa reset WDT).
- Gerbang hidup tetap g (bit K2 unit), QMU
  discard-vs-stop, capture R, sisa sesi termasuk FSM PWRAP
  + kepatuhan env log/pra-platform +4/+8; gerbang
  diagnostik: LK fastboot menjawab atau tidak.
- Penentu berikutnya urut nilai/biaya (panel43/44
  dipertahankan, penentu karangan UART/test-point/strap
  gugur): (1) bukti lapangan sesi berbayar yang sudah
  terjadi — tahap gagal + identitas DA + capture + log
  11-1/11-2/11-3/env log_level/channel bila ada (bit g+R;
  DA 0x7024 ⇒ g=0, K≈0,05%, U≈0,16%); (2) cek LK/recovery
  — bila LK menjawab, log pra-heal dulu (dump_pllk, expdb
  utuh), lalu lks/getvar, lalu dump seccfg pasca-heal,
  jangan probe flashing lock/unlock; bukan penentu
  probabilitas; bila LK diam oracle LK/expdb/seccfg gugur
  untuk unit ini; (3) audit binary offline +4/+8
  pra-platform (hw_init sebelum platform_init menimpa field
  log atau tidak) — murah, langsung menguji "tertutup by
  construction"; (4) donor segenerasi diskriminator
  QISAR/RQEIR/BUSERR/RQCSR-ACTIVE; (5) dokumen/errata/
  driver QMU + PWRAP/PMIC MT6833 publik; (6) retry X6711
  preloader uji K2 saja — hunt DA scatter berhenti.
  Qwen/DeepSeek web menunggu browser parent — suara
  tambahan, jangan ubah angka tanpa fakta/basis baru.
- Pelajaran panel: gerbang baru yang tertutup syarat
  definisi yang sudah ada tidak menggeser titik, dan
  menutup peta audit tidak menaikkannya tanpa frekuensi;
  cacat berulang penentu metode karangan (OpenRouter),
  klaim tertutup-penuh melebihi bukti pra-platform
  (OpenRouter/Lightning), definisi komponen karangan
  (Ultra), strap unit dijadikan fakta (SuperVL), risiko
  salah wadah envelope/L (Ultra/Lightning), slip B bulat/
  hitung E/K, label Tolak tanpa dissent substansi
  (Groq-gptoss R2), sampah parafrase (Horde), 429 TPD Groq
  + kuota Gemini, reasoning menelan cap (DeepSeek R1
  pertama kosong). Token DeepSeek tercatat 59.856,
  kumulatif benar 7.684.343 + tak tercatat.
