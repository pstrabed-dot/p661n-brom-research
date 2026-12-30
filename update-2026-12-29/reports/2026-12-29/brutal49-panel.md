# Brutal49 — Panel debat R1+R2+R3 atas DA-version anti-rollback efuse — 30 Des 2026

Offline/web publik, HP tidak disentuh, tanpa flash/kirim/beli/
login privat, tanpa payload/PoC. Bahan: `brutal49-da-version.md`,
`brutal48-panel.md`, `brutal48-platform.md` (platform Δ0, nol
material baru). Jangkar panel43–48: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], p(sesi) 0,94 [0,88–0,98], p(QMU) 0,35
[0,20–0,52], B|DA1 25% [13–35] (produk 25,1685 floor 25),
B 14,03% [4,68–25,55], K 14,07% [4,69–25,77 joint],
S_pre 0,20 Q_pre 0,40 S_DA 0,09 Q_DA 0,36, E 0,458%
[0,152–0,852], L 0,13% [0,02–0,40], R 0,03% [0–0,15],
U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0], kondisional
platform/storage 0,98 [0,94–0,995] bukan penggerak. Transkrip
`panel49-raw/` (prompt r1/r2/r3 + agent-team, keluaran+meta
ter-anonimkan, runner, manifest anggota). R1 fakta mentah
brutal49 tanpa vonis koordinator; semua turunan dihitung ulang
eksak Decimal dari komponen. Cap: DeepSeek 14k semua ronde,
Gemini 8k, Groq-gptoss 2,5k, Groq-qwen 900, OpenRouter 6k,
NVIDIA cap16k reasoning max. 9Router+OmniRoute sudah jalan saat
mulai (terverifikasi /models), tidak dimatikan; OpenHands
terbatas max3 lalu dimatikan, port 8000 mati terverifikasi.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawaban — menunggu browser cloud
parent** (`panel49-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt brutal49 siap kirim
`qwen-web-prompt.txt`/`deepseek-web-prompt.txt`). Suara
mereka tidak dikarang.

Peserta: DeepSeek R1/R2/R3 Δ0 (R2 terima C1–C5, R3 verifikasi
eksak); Gemini 429 tiga ronde; Groq gpt-oss R1/R2 429, R3
terpotong cap nol vonis; Groq qwen R2 terima C1–C5 Δ0,
R1/R3 429; OpenRouter Ultra→Lightning 429 tiga ronde.
Tambahan: AI Horde sampah bobot nol; NVIDIA Ultra/SuperVL Δ0,
Lightning Δ kondisional karangan gugur; OpenHands Δ0,
MiniMax Δ0 eksak (harness DeepSeek sama, bukan model
independen). Bukti per anggota:
`panel49-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated): inti
R1 16.246 + R2 7.495 + R3 9.269 = 33.010; OpenHands
(model sama) 34.136; **tercatat panel ini 67.146**;
kumulatif 7.957.029 + 67.146 = **8.024.175** + tak tercatat
(MiniMax token tidak terbaca; + tak tercatat lama). Lainnya:
Gemini 0 (429); Groq-gptoss 3.408; Groq-qwen 2.094;
OpenRouter 0 (429); AI Horde 3.986; NVIDIA Ultra 9.445,
Super-VL 13.047, Lightning 12.133.

Definisi dikunci sama panel43–48: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×p(kontrol|lolos)0,85×p(build)0,90,
titik judgment floor produk, rentang judgment skala
jangkar; B=g×B|DA1, rentang B endpoint g×endpoint B|DA1;
K=1-(1-A)(1-B) joint endpoint; E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; U=1-(1-E)(1-L)(1-R) mekanis R titik;
envelope terpisah. Q_DA = label mutu/severity jalur DA di E
(bukan frekuensi sesi). Anti-dobel: penahan p(sesi) panel31
+ panel40–48 (nol-toleransi pasca-WDT/rstmode/D-cache/USB
host/daun I2C-timer-EMI/RPMB-eMMC/log beda tool/build/
boot-arg unit/retry eventual/GPT beku; LU-configure maks4x
+ sesi tak read-only panel43; reset-key PWRAP 9 poll
panel44; sink log tertutup protokol syarat p(sesi)
panel45; clear-WP RPMB counter maks3+3 severity Q_DA
panel46; protokol env penuh level>4+channel=0 persis
bersyarat host patuh panel47; DA2 configure total maks
8+8+6 + log pre-main luar kendali host + DA-version
gerbang keras mekanisme belum diaudit + HACC/custom daun
tak diaudit panel48); kondisional 0,98 sudah dihargai
panel40, ditolak sebagai penggerak/frekuensi, tidak
dikalikan 0,94×0,98. Kontrol vs unbrick terpisah;
karangan gugur.

## Vonis

**Δ0 persis semua komponen; yang berubah hanya label
gerbang + label pilihan pasangan DA bersyarat.
Anti-rollback efuse popcount≤4 pasangan 2024 vs ≤2
pasangan 2023 (≥5 mati keduanya, bypass kode mati,
taint host/storage/proinfo/ROM nol ke verdict), HACC
poll MMIO tak berbatas sebelum DA-version, ROM-info
taint berhenti di state ROM/HACC, custom selalu 0
TIDAK menggeser g 0,561 [0,36–0,73] Δ0, p(sesi) 0,94
[0,88–0,98] Δ0, kondisional 0,98 [0,94–0,995] Δ0,
Q_DA 0,36 Δ0, B|DA1 25% [13–35] Δ0, B 14,03%
[4,68–25,55] Δ0, K 14,07% [4,69–25,77 joint] Δ0,00pp,
E 0,458% [0,152–0,852] Δ0, U 0,62% [mekanis
0,202–1,278; envelope 0,1–2,0] Δ0,00pp. A/p(QMU)/S/Q/
L/R Δ0 persis. Label operasional baru: utamakan/wajib
pasangan 2024 BILA ada di himpunan kandidat
lolos-signer (himpunan hidup popcount≤4 memuat ≤2);
bila hanya 2023 lolos signer, g tidak dipotong dan
g_efektif bukan 0 (popcount 0–2 tetap lolos), efeknya
menyempitkan gerbang DA-version di dalam
p(sesi|hanya-2023), belum terkuantifikasi.** Dissent Δ
kondisional Lightning gugur di R2, bukan diabaikan:
(a) jendela popcount 3–4 + ≥5 adalah irisan gerbang
DA-version yang panel48 eksplisit sudah menghargai
sebagai gerbang keras mekanisme belum diaudit di
p(sesi) sesi penuh DA1+DA2 — membuka kotak hitamnya
(mekanisme/ambang per generasi) adalah resolusi
penahan, bukan gerbang independen kedua; tanpa
frekuensi popcount unit + komposisi generasi kandidat
lolos-signer, tak ada massa terukur yang bisa memilih
angka (Lightning p(sesi) 0,92–0,93 + g turun karangan
tanpa denominator; Ultra g_operasional=0 salah, 2023
tetap hidup di 0–2); (b) HACC poll bit31/bit15
[0x1000A008] tak berbatas memang mekanisme beda dari
sink log (HW tak menjawab, tak berkorelasi DA1) dan
PWRAP 9 poll, tapi kelasnya poll-HW-hang
pra-dispatcher WDT-mati + daun HACC tak diaudit sudah
di penahan panel44/45/48 — mekanisme baru ≠ massa
baru, tanpa frekuensi HACC tak-ready tak bisa pilih
−0,01 vs −0,005 (margin floor25 hanya 0,006293,
preseden panel48); (c) naik ditolak — ROM taint
berhenti + custom selalu 0 + bypass mati + taint nol
adalah konfirmasi peta tak-ada-knop-host yang sudah
dihargai, bukan penutup gate bermassa; posisi bit tak
penting fakta kode popcount. Asimetri floor dicatat:
ambang floor25 p(sesi)≥0,933707, floor26 ≥0,971055 —
Δ0 berdiri karena nol massa/frekuensi baru, bukan
karena floor menyerapnya. Rentang diam: lantai tak
naik (komposisi generasi kandidat, distribusi
popcount, kesiapan HACC, struct-escape/monitor thread/
build beda belum tertutup), atap tak naik. Angka
judgment terstruktur, bukan posterior terukur.

## R1

Lima suara Δ0 semua komponen (DeepSeek, Ultra, SuperVL,
OpenHands, MiniMax eksak), satu dissent Δ kondisional
(Lightning: g/p(sesi) turun bila hanya 2023), nol
dissent komponen lain. Cacat gugur bagian itu saja:
Lightning p(sesi) 0,92–0,93 karangan + ambang floor26
0,9915 salah hitung + Q_DA kondisional + kaskade L/R;
Ultra slip B=0,561×0,251685 + g_operasional=0 + log
"level≤2 channel=0"; SuperVL/OpenHands slip E pakai
B bulat 0,1403; SuperVL posisi-bit disebut inferensi.
Horde sampah bobot nol. Gemini/Groq/OpenRouter 429;
web belum jawab. Koreksi C1–C5 seperti prompt R2.

## R2

- DeepSeek terima C1–C5, Δ0; label pasangan bersyarat
  persis vonis di atas.
- Groq-qwen terima C1–C5, Δ0; cacat label A/p(QMU)
  tertukar + latency/retry karangan + terpotong cap
  gugur bagian itu.
- Gemini + gpt-oss + OpenRouter 429 — dissent
  Lightning tak menjawab koreksi di R2 (429), dicatat
  apa adanya; gugurnya beralasan C1/C2, bukan suara.

## R3

Prompt R3 memuat angka verifikasi + ringkasan C1–C5.
DeepSeek verifikasi titik+rentang eksak cocok (produk
25,1685→floor25; ambang [0,933707;0,971055), margin
0,006293; 0,93→floor24 B 13,464 K 13,507268
E 0,4402336 U≈0,5995 sensitivitas saja; Δ0 B 14,025
K 14,0679875 E 0,45841 U 0,6176377), Δ0. Groq-gptoss
terpotong cap 195 char nol vonis; Gemini+qwen+
OpenRouter 429. Sintesis berdiri dari konvergensi R1
Δ0 lima suara + R2 substansi Δ0 dua suara + R3
verifikasi eksak DeepSeek, dissent kondisional gugur
beralasan C1/C2.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  p(sesi) 0,94 [0,88–0,98], **p(QMU) 0,35 [0,20–0,52]**,
  **B|DA1 25% [13–35]**, B 14,03% [4,68–25,55],
  **K 14,07% [4,69–25,77 joint]**, S_pre 0,20 Q_pre 0,40
  S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
  L 0,13% [0,02–0,40], R 0,03% [0–0,15],
  **U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0]**,
  kondisional 0,98 [0,94–0,995] Δ0 bukan penggerak.
  Δ vs panel43–48: **semua 0,00pp**. Jangan kutip
  presisi; rentang K joint, U mekanis kondisional R
  titik, envelope beda status, bukan CI bersama. Beda
  tampilan 14,025 vs 14,03 pembulatan, bukan Δ.
- Yang diam dan kenapa: daun DA-version/HACC/custom/
  ROM tertutup sebagai peta mekanisme build acuan
  (anti-rollback satu word, poll tak berbatas, custom
  selalu 0, taint berhenti) bukan unit; label
  non-numerik diperketat: **pasangan 2024 wajib bila
  ada di himpunan lolos-signer, campuran mustahil,
  hanya-2023 menyempitkan gerbang di p(sesi) bukan
  memotong g; SYNC-absen sesudah DA2 tiga nama
  (storage-assert/HACC-poll/DA-version) hanya
  terbedakan log hidup level≤2 — protokol panel47
  level>4+channel=0 mematikan pembeda da_ver=4(N),
  tradeoff label eksplisit**; p(sesi) eksplisit sesi
  penuh DA1+DA2 bersyarat host patuh protokol
  pasca-copy — komposisi generasi kandidat + popcount
  unit + kesiapan HACC gerbang evidensi terbuka, bukan
  massa angka.
- Gerbang hidup tetap g (bit K2 unit + kini komposisi
  generasi kandidatnya), QMU discard-vs-stop, capture
  R, sisa sesi termasuk FSM PWRAP + kepatuhan host env
  log aktual + struct-escape +4/+8 + monitor thread
  DA2 belum diaudit; gerbang diagnostik: LK fastboot
  menjawab atau tidak.
- Penentu berikutnya urut nilai/biaya (panel43–48
  dipertahankan + audit DA-version baru): (1) bukti
  lapangan sesi berbayar yang sudah terjadi — tahap
  gagal + identitas/generasi DA + capture + log
  da_ver=4(N)/level/channel bila ada (bit g+R+popcount;
  DA 0x7024 ⇒ g=0, K≈0,05%, U≈0,16%); (2) peta offline
  kandidat lolos-signer vs generasi pasangan
  (2024 ada atau hanya 2023, hash DA2 tertanam cocok)
  — menentukan gerbang efektif ≤4 vs ≤2, murah;
  (3) cek LK/recovery — bila LK menjawab, log pra-heal
  dulu (dump_pllk, expdb utuh), lalu lks/getvar, lalu
  dump seccfg pasca-heal, jangan probe flashing
  lock/unlock; bukan penentu probabilitas; bila LK
  diam oracle LK/expdb/seccfg gugur untuk unit ini;
  (4) audit offline monitor thread DA2 0x430A0
  call-graph power-ops/WDT + registry/struct-escape
  formal DA (blx/pointer/DMA) + audit LK/Android siapa
  menyetel ulang WP RPMB di boot normal (panel46) +
  provenance bakar bit index7 dokumen publik;
  (5) dokumen publik batas counter RPMB + semantik
  lock configuration descriptor + kesiapan/timeout
  HACC; (6) donor segenerasi diskriminator
  QISAR/RQEIR/BUSERR/RQCSR-ACTIVE; (7) dokumen/errata/
  driver QMU + PWRAP/PMIC MT6833 publik; (8) retry
  X6711 preloader uji K2 saja — hunt DA scatter
  berhenti. Qwen/DeepSeek web menunggu browser parent
  — suara tambahan, jangan ubah angka tanpa
  fakta/basis baru.
- Pelajaran panel: membuka kotak hitam gerbang yang
  sudah dihargai (ambang popcount per generasi) adalah
  resolusi penahan + label pilihan pasangan, bukan
  massa baru — Δ hanya sah dengan frekuensi popcount
  berdenominator + komposisi generasi kandidat;
  dominansi himpunan 2024 bersyarat ketersediaan di
  himpunan lolos-signer, hanya-2023 tak memotong g
  (definisi signer) dan tak membuat g=0 (0–2 hidup);
  mekanisme poll baru beda kelas korelasi tetap tak
  bermassa tanpa frekuensi; protokol log yang menutup
  sink sekaligus mematikan pembeda diagnostik —
  tradeoff wajib dinyatakan. Cacat berulang: angka
  kondisional karangan (Lightning), slip produk/E
  bulat (Ultra/SuperVL/OpenHands), label tertukar
  (Groq-qwen), sampah parafrase (Horde), 429 kuota
  Gemini + TPD Groq + free-models OpenRouter, cap
  reasoning menelan jawaban (gpt-oss R3). Token
  DeepSeek tercatat 67.146, kumulatif 8.024.175 +
  tak tercatat.
