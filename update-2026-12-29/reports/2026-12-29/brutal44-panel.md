# Brutal44 — Panel debat R1+R2+R3 atas daun PMIC/timer/EMI DA1 — 30 Des 2026

Offline/web publik, HP tidak disentuh, tanpa flash/kirim/beli/
login privat, tanpa payload/PoC. Bahan:
`brutal44-daun-init.md`, `brutal44-platform.md`,
`brutal42-panel.md` (panel43 belum final, raw ada, tidak
dipakai). Jangkar panel42: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], p(sesi) 0,94 [0,88–0,98], p(QMU) 0,35
[0,20–0,52], B|DA1 25% [13–35] (produk 25,1685 floor 25),
B 14,03% [4,68–25,55], K 14,07% [4,69–25,77 joint],
S_pre 0,20 Q_pre 0,40 S_DA 0,09 Q_DA 0,36,
E 0,458% [0,152–0,852], L 0,13% [0,02–0,40], R 0,03%
[0–0,15], U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0].
Transkrip `panel44-raw/` (prompt r1/r2/r3 + agent-team,
keluaran+meta ter-anonimkan, runner, manifest anggota).
R1 fakta mentah brutal44 tanpa vonis koordinator; semua
turunan dihitung ulang eksak Decimal dari komponen. Cap:
DeepSeek 14k semua ronde, Gemini 8k, Groq-gptoss 2,5k,
Groq-qwen 900, OpenRouter 6k, NVIDIA cap16k reasoning max.
Layanan restart di tengah R1 sesudah DeepSeek keluar;
9Router+OmniRoute dinyalakan ulang resep TOOLS.md, tidak
dimatikan; OpenHands terbatas lalu dimatikan, port
8000/18000 mati terverifikasi.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawaban — menunggu browser cloud
parent** (`panel44-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt brutal44 siap kirim di
dalamnya). Suara mereka tidak dikarang.

Peserta: DeepSeek API R1+R2+R3 Δ0 terima C1–C5 verifikasi
eksak; Gemini R1/R3 429, R2 Δ0 alasan mekanisme+rumus gugur;
Groq gpt-oss 429 semua+retry nol suara; Groq qwen 429
R1/R2, R3 retry Δ0 verifikasi; OpenRouter ultra R1 Δ0 cacat
C1, R2 terima C1–C5 Δ0, R3 verifikasi Δ0. Tambahan: AI
Horde sampah bobot nol; NVIDIA Ultra/SuperVL/Lightning Δ0;
OpenHands+MiniMax Δ0 eksak (harness DeepSeek sama, bukan
model independen). Bukti per anggota:
`panel44-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated): inti
R1 12.363 + R2 13.160 + R3 4.333 = 29.856; OpenHands (model
sama) 34.600; **tercatat panel ini 64.456**; kumulatif
7.505.018+64.456 = **7.569.474** + tak tercatat (MiniMax
token tidak terbaca; + tak tercatat lama; panel43 belum
final tidak dihitung). Lainnya: Gemini 3.605; Groq-gptoss 0;
Groq-qwen 1.124; OpenRouter 27.020 (termasuk R1 pertama
kosong 8.772); AI Horde 3.166; NVIDIA Ultra 7.988,
Super-VL 12.190, Lightning 15.382.

Definisi dikunci sama panel42: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×p(kontrol|lolos)0,85×p(build)0,90,
titik judgment floor produk, rentang judgment skala
jangkar; B=g×B|DA1, rentang B endpoint g×endpoint B|DA1;
K=1-(1-A)(1-B) joint endpoint; E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R) mekanis R titik; envelope terpisah.
SLA berbayar di luar U. Anti-dobel: penahan p(sesi) panel31
+ panel40/41/42 (nol-toleransi pasca-WDT/rstmode/D-cache/USB
host/daun I2C-timer-EMI/log 14Des/boot-arg unit/retry
eventual/GPT beku), kondisional platform/storage 0,98
[0,94–0,995] sudah dihargai panel40, ditolak sebagai
penggerak, tidak dikalikan 0,94×0,98. Kontrol vs unbrick
terpisah; karangan gugur.

## Vonis

**Δ0 persis semua komponen. Poll FSM PWRAP reset-key tanpa
timeout sesudah WDT mati (9 poll tak berujung, hang permanen
per sesi, return diabaikan, error lunak ditutupi) TIDAK
menggerakkan p(sesi) 0,94 [0,88–0,98] Δ0; kondisional
0,98 [0,94–0,995] Δ0 bukan penggerak; B|DA1 25% [13–35]
Δ0; B 14,03% [4,68–25,55] Δ0; K 14,07% [4,69–25,77 joint]
Δ0,00pp; E 0,458% [0,152–0,852] Δ0; U 0,62% [mekanis
0,202–1,278; envelope 0,1–2,0] Δ0,00pp. A/g/p(QMU)/S/Q/L/R
Δ0 persis.** Sebabnya dua arah saling meniadakan di dalam
anggaran yang sama: (a) timer terbukti hanya hang di bawah
WDT (kalibrasi, return hanya log), PMIC-init+EMI-release
dilewati jalur +8=3 dan daun EMI baca MMIO tunggal — penahan
"daun timer/EMI/PMIC-init belum diaudit" menyempit; (b)
reset-key adalah instansiasi bernama kelas nol-toleransi
pasca-WDT-mati + daun PMIC belum diaudit yang sudah dihargai
di titik 0,94/rentang/sisa 2% kondisional, bukan massa di
luarnya — tanpa frekuensi FSM macet terukur, Δ turun berapa
pun karangan, dan Δ naik dari penyempitan daun juga tanpa
frekuensi. Asimetri floor dicatat: ambang floor25
p(sesi)≥0,933707, naik +0,01 terserap (produk 25,43625),
turun −0,01 menembus floor24 (produk 24,90075) — Δ0 turun
berdiri karena kondisional tak turun dan penahan lama sudah
menghargai kelasnya, bukan karena floor menyerapnya.
Rentang diam: lantai tak naik (gerbang PWRAP nyata belum
teruji unit/build ini), atap tak naik (sisa penahan utuh).
Platform nol material baru. Angka judgment terstruktur,
bukan posterior terukur.

## R1

Tujuh suara Δ0 semua komponen (DeepSeek, OpenRouter, Ultra,
SuperVL, Lightning, OpenHands eksak, MiniMax eksak), nol
dissent angka. Cacat gugur bagian itu saja: DeepSeek slip B
bulat 14,03 di K/E/U + label inferensi reset-key; OpenRouter
timer "dilewati total", semua gagal "ditelan", definisi
p(sesi) karangan, penentu EDL/JTAG/UART karangan, klaim
akhir Δ turun 0,88–0,90 salah hitung bertentangan vonisnya;
Ultra label bucket EMI + penentu EDL/JTAG; SuperVL penentu
JTAG/UART + frekuensi "sebagian besar lolos" karangan;
Lightning R titik 0, persen/fraksi, penentu daftar komponen;
MiniMax/OpenHands label inferensi reset-key. Horde sampah
parafrase bobot nol. Gemini+Groq 429; web belum jawab.
Koreksi C1–C5 seperti prompt R2.

## R2

- DeepSeek terima C1–C5 semua, Δ0 (slip frasa L saja).
- OpenRouter terima C1–C5 semua, Δ0, hitung eksak cocok.
- Gemini Δ0 tapi tolak C5: alasan "return diabaikan
  menjamin lanjut ke DA2, bukan hang permanen" salah
  mekanisme (poll tak berujung tak pernah kembali) + rumus
  B/K/E/U karangan — alasan gugur, vonis Δ0 tercatat.
- Groq dua-duanya 429.

## R3

Prompt R3 memuat angka verifikasi + koreksi mekanisme
Gemini. DeepSeek verifikasi titik+rentang eksak cocok
(produk 25,1685→floor 25; ambang [0,933707;0,971055);
B 14,025 [4,68–25,55]; K 14,0679875 [4,689532–25,77335];
E 0,45841 [0,152432–0,85182]; U 0,6176377), terima Δ0+
koreksi Gemini. OpenRouter cocok sempurna Δ0 terima koreksi.
Groq-qwen retry cocok Δ0 terima koreksi; Groq-gptoss retry
429, Gemini 429. Sintesis berdiri dari konvergensi R1 Δ0
tujuh suara + R2 penerimaan + R3 verifikasi eksak tiga suara.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  p(sesi) 0,94 [0,88–0,98], **p(QMU) 0,35 [0,20–0,52]**,
  **B|DA1 25% [13–35]**, B 14,03% [4,68–25,55],
  **K 14,07% [4,69–25,77 joint]**, S_pre 0,20 Q_pre 0,40
  S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
  L 0,13% [0,02–0,40], R 0,03% [0–0,15],
  **U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0]**.
  Δ vs panel42: **semua 0,00pp**. Jangan kutip presisi;
  rentang K joint, U mekanis kondisional R titik,
  envelope beda status, bukan CI bersama. Beda tampilan
  14,025 vs 14,03 pembulatan, bukan Δ.
- Yang diam dan kenapa: daun timer/EMI/PMIC-init tertutup
  sebagai bukan gerbang permanen jalur acuan; reset-key
  PWRAP gerbang permanen bernama di dalam kelas pasca-WDT
  yang sudah dihargai, sisa sesi (nol-toleransi/rstmode/
  D-cache/USB host/daun I2C/RPMB/build unit/boot-arg unit/
  GPT beku/retry eventual) tetap penahan. Catatan
  diagnostik masuk ledger tanpa massa: hang reset-key =
  log `11-1` tanpa `11-2` ± `[PWRAP] ERR` berulang, hang
  storage = `11-2` lewat + `all storage init fail`; tanpa
  log channel keduanya sama (SYNC tak datang, tanpa reset
  WDT); error lunak PWRAP ditutupi dan RMW bisa menulis
  register 0xA12 dari nilai 0 — sesi lanjut, jangan baca
  `11-2 pass` sebagai bukti reset-key sehat.
- Gerbang hidup tetap g (bit K2 unit), QMU
  discard-vs-stop, capture R, sisa sesi termasuk FSM PWRAP;
  gerbang diagnostik: LK fastboot menjawab atau tidak.
- Penentu berikutnya urut nilai/biaya (panel42
  dipertahankan, penentu karangan EDL/JTAG/UART gugur):
  (1) bukti lapangan sesi berbayar yang sudah terjadi —
  tahap gagal + identitas DA + capture, termasuk log
  `11-1`/`11-2`/`[PWRAP] ERR` bila ada (bit g+R; DA 0x7024
  ⇒ g=0, K≈0,05%, U≈0,16%); (2) cek LK/recovery — bila LK
  menjawab, log pra-heal dulu (dump_pllk, expdb utuh), lalu
  lks/getvar, lalu dump seccfg pasca-heal, jangan probe
  flashing lock/unlock; bukan penentu probabilitas; bila LK
  diam oracle LK/expdb/seccfg gugur untuk unit ini;
  (3) donor segenerasi diskriminator
  QISAR/RQEIR/BUSERR/RQCSR-ACTIVE; (4) dokumen/errata/
  driver QMU + PWRAP/PMIC MT6833 publik; (5) retry X6711
  preloader uji K2 saja — hunt DA scatter berhenti.
  Qwen/DeepSeek web menunggu browser parent — suara
  tambahan, jangan ubah angka tanpa fakta/basis baru.
- Pelajaran panel: menamai gerbang di dalam kelas yang
  sudah dihargai tidak menggeser titik, dan menutup daun
  lain tidak menaikkannya tanpa frekuensi; cacat berulang
  penentu metode karangan (OpenRouter/Ultra/SuperVL),
  mekanisme return-ditelan disalahbaca jadi anti-hang
  (Gemini R2, OpenRouter R1), label inferensi untuk fakta
  kode, slip B bulat/persen-fraksi/R=0, klaim Δ turun tanpa
  basis bertentangan vonis sendiri (OpenRouter R1), sampah
  parafrase (Horde), 429 TPD Groq + kuota Gemini, reasoning
  menelan cap (OpenRouter R1 pertama kosong). Token DeepSeek
  tercatat 64.456, kumulatif 7.569.474 + tak tercatat.
