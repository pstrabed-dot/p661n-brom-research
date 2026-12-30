# Brutal34 — Panel debat R1+R2+R3 atas IPC avtab + X6711 — 30 Des 2026

Offline/web publik, HP tidak disentuh, tanpa flash/kirim/beli/login
privat, tanpa payload/PoC. Bahan: `brutal34-ipc-x6711.md`,
`brutal33-panel.md`. Jangkar panel33: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], p(sesi) 0,94 [0,88–0,98],
B|DA1 28% [14–39] (produk 28,764→floor 28),
B 15,71% [5,04–28,47], K 15,75% [5,05–28,68 joint],
S_pre 0,20 Q_pre 0,40 S_DA 0,09 Q_DA 0,36,
E 0,513% [0,164–0,946], L 0,13% [0,02–0,40],
R 0,03% [0–0,15], U 0,67% [mekanis 0,214–1,372 bersyarat
R titik; envelope longgar 0,1–2,0]. Transkrip `panel34-raw/`
(prompt r1/r2/r3 + agent-team, keluaran+meta ter-anonimkan,
runner, manifest anggota). R1 fakta mentah brutal34 tanpa vonis
koordinator. Cap: DeepSeek R1 14k (≥12k) R2/R3 9k, Gemini 8k,
Groq-gptoss 2,5k, Groq-qwen 900, OpenRouter 6k, NVIDIA cap16k
reasoning max.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawaban — menunggu browser cloud
parent** (`panel34-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt brutal34 siap kirim di
dalamnya). Suara mereka tidak dikarang.

Peserta: DeepSeek API R1+R2+R3 keluar; Gemini R1 keluar
(pulih dari 429 panel33), R2+R3 429 kuota; Groq gpt-oss+qwen
R1 429 TPD dua kali nol suara, R2 keluar, R3 429; OpenRouter
ultra R1+R2+R3 keluar. Tambahan: AI Horde Llama-3.2-3B nol
isi bobot nol; NVIDIA Ultra 550B Δ0, Super-VL 120B Δ0,
Lightning 30B dissent ε gugur (percobaan pertama 0 char cap
reasoning habis, retry keluar); OpenHands Δ0 + MiniMax Code
Δ0 (harness DeepSeek sama, bukan model independen; OpenHands
dimatikan sesudah, port 8000/18000 mati terverifikasi). Bukti
per anggota: `panel34-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated): inti
R1 8.196 + R2 6.425 = 14.621 tercatat, R3 usage kosong tak
tercatat; OpenHands (model sama) 21.002+3.965 = 24.967;
**tercatat panel ini 39.588**; kumulatif
7.008.519+39.588 = **7.048.107** + tak tercatat (R3 inti,
MiniMax token tidak terbaca; + tak tercatat lama).
Lainnya: Gemini 4.613; Groq-gptoss 1.876; Groq-qwen 2.075;
OpenRouter 9.053; AI Horde 2.728; NVIDIA Ultra 5.968,
Super-VL 5.281, Lightning 18.548+17.056 (dua percobaan).

Definisi dikunci sama panel33: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)0,40×p(sesi)×p(kontrol|lolos)0,85×p(build)0,90
(g bukan faktor B|DA1), titik judgment floor produk, rentang
judgment skala jangkar; B=g×B|DA1; K=1-(1-A)(1-B);
E=A·S_pre·Q_pre+B·S_DA·Q_DA; L=L_slot+L_ota+L_unlock;
R replay capture seunit; U=1-(1-E)(1-L)(1-R). SLA berbayar
di luar U. p(sesi)=sesi DA sesudah DA1 lolos, bukan
ketersediaan bahan, bukan socket recovery/adbd. Ekor
recovery/OTG+adbd tak bermassa. Kontrol vs unbrick terpisah;
karangan gugur.

## Vonis

**Δ0,00pp semua komponen vs panel33: A 0,05%, g 0,561
[0,36–0,73], p(sesi) 0,94 [0,88–0,98], B|DA1 28% [14–39]
(produk 28,764), B 15,71%, K 15,75% [5,05–28,68 joint],
E 0,513%, L 0,13%, R 0,03%, U 0,67% [mekanis
0,214–1,372; envelope 0,1–2,0] — titik, rentang, envelope
tidak bergerak.** Alasan: fakta brutal34 (IPC shell tertutup
avtab, adbd→recovery socket 1-byte aksi menu di belakang
gadget+auth mati, binder/service find-list nol lawan; X6711
MT6833 terkonfirmasi tanpa DA, preloader belum terambil kuota
Drive, efuse K1) menyentuh ekor tak-bermassa dan tidak
memutus bit K2 — persis keadaan panel33. Angka tetap judgment
terstruktur panel lama, bukan posterior terukur.

## R1

- DeepSeek: Δ0 semua tabel eksak, turunan bersih. Penentu
  retry X6711 sah, dibedakan kontinuitas K2 ≠ signer unit.
- Gemini: Δ0 semua sah. Cacat: penentu diklaim memutus bit g,
  g jatuh mendekati 0 bila rotasi, "server-side auth" —
  **gugur** (keluarga Feb-2025 ≠ unit; karangan).
- OpenRouter-ultra: Δ0 semua sah. Cacat penentu: g naik
  mendekati 1,0 bila preloader K2, "satu-satunya jalur" —
  **gugur** basis.
- NVIDIA Ultra Δ0 bersih. Super-VL Δ0 sah (penentu
  "menyempitkan rentang g" longgar, angka sah).
- NVIDIA Lightning: dissent p(sesi) turun ε tak-terkuantifikasi
  karena socket recovery tertutup — **gugur** kelas (sesi DA
  pra-Android ≠ socket pasca-boot; ε bukan Δ), penentu
  donor/EDL karangan.
- OpenHands Δ0 bersih + cek aritmetika benar. MiniMax Δ0
  bersih. AI Horde nol isi, bobot nol.
- Groq dua-duanya 429 TPD nol suara R1. Web: belum jawaban.

Koreksi C1–C5 (diverifikasi balik brutal34+aritmetika):
C1 sintesis Δ0; C2 lightning gugur; C3 gemini/openrouter
penentu gugur sebagian; C4 horde; C5 urutan penentu (lapangan
> retry X6711 > donor > avtab lanjutan).

## R2

- DeepSeek terima C1–C5 (C3 sebagian, substansi penuh), tabel
  final eksak Δ0.
- OpenRouter-ultra terima C1–C5, tabel Δ0 benar. Penentu
  termurah (2) retry X6711 — benar biaya, bukan penentu
  gerbang angka.
- Groq-qwen terima C1–C5, tabel Δ0 benar (label komponen
  cacat, angka sah).
- Groq-gptoss label tolak C1/C2/C4 bertentangan substansi
  alasannya sendiri, tabel final hilang, penentu donor
  "sudah terbukti tersedia" karangan — **gugur**.
- Gemini 429 nol suara R2.

## R3

Prompt R3 memuat rumus E/U lengkap (perbaikan cacat panel33).
DeepSeek verifikasi aritmetika eksak, terima sintesis.
OpenRouter-ultra verifikasi eksak, terima sintesis, penentu
gugur (gerbang p(sesi) + offset karangan). Gemini+Groq
dua-duanya 429 nol suara R3. Aritmetika koordinator:
B=0,561×0,28=15,708→15,71; K=1−0,9995×0,84292=15,750→15,75;
E=0,0005×0,08+0,15708×0,0324=0,513; U=1−0,99487×0,9987×
0,9997=0,672→0,67. Sintesis berdiri dari R1 tujuh turunan
Δ0 bersih + satu dissent gugur, R2 tiga penerimaan + satu
gugur. Dissent substansi: nol.

## Sintesis koordinator

- Titik final = panel33 persis (vonis di atas). ΔK/ΔL/ΔU
  0,00pp. Jangan kutip presisi; rentang K joint, U mekanis,
  envelope beda status, bukan CI bersama.
- Yang tertutup run ini: residual IPC shell/adbd (avtab +
  inventaris ramdisk + protokol socket 1-byte) dan status
  X6711 (MT6833 terkonfirmasi, tanpa DA struktural); jangan
  labeli keduanya terbuka lagi. Ekor adbd-recovery tetap tak
  bermassa — penutupannya tidak menggeser L/U karena memang
  tidak pernah diberi massa.
- Gerbang hidup tetap g (bit K2 unit), QMU discard-vs-stop,
  capture R, sisa sesi init-brick/rstmode/USB-host.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar yang sudah terjadi — tahap gagal + identitas
  DA + capture (bit g+R; DA 0x7024 ⇒ g=0, K≈0,05%, U≈0,16%);
  (2) retry 2 range kecil X6711 scatter+preloader sesudah
  kuota Drive pulih — kontinuitas K2 keluarga Feb-2025,
  bukan signer unit persis, hasil apa pun tidak menggerakkan
  g ke 0/1 tanpa basis; DA hunt dari paket scatter model ini
  mati struktural; (3) donor segenerasi satu paket;
  (4) offline avtab lanjutan (Δ0, residual sudah tutup).
  Qwen/DeepSeek web menunggu browser parent — nilai sebagai
  suara tambahan, jangan ubah angka tanpa fakta/basis baru.
- Pelajaran panel: kelas salah p(sesi) muncul lagi bentuk baru
  (lightning: socket recovery; panel33: ketersediaan bahan);
  definisi p(sesi) wajib eksplisit tiap prompt. Penentu
  preloader keluarga ≠ bit g digugurkan tiga kali
  (gemini/openrouter/supervl longgar). Gemini pulih R1 lalu
  429 lagi; Groq TPD mengikat R1/R3. Token DeepSeek tercatat
  39.588 (inti R1+R2+OpenHands), kumulatif 7.048.107 + tak
  tercatat.
