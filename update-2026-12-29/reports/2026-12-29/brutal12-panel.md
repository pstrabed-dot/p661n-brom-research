# Brutal12 — Panel debat R1+R2+R3 atas hasil brutal11 — 29 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli. Bahan:
`brutal11-panel.md` (jangkar: kontrol ±2,2–9,3% tengah ±5,1%,
unbrick gratis ±0,1–1,8% tengah ±0,5%), `brutal11-seclib.md`
(cert2 first-OID-wins storage-taint), `brutal11-gerbang-da1.md`
(g deterministik), `brutal11-lk-command.md` (31 command),
`brutal11-full-ota-hunt.md` (full OTA nol, 10 incremental).
Transkrip mentah panel dikecualikan dari repo. Materi publik anonim, tanpa token/
data pribadi, prompt hanya penilaian gerbang/probabilitas.

Peserta + setting: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router reasoning_effort=max (3/3 ronde; 9Router sempat mati,
dinyalakan ulang lokal); Gemini `gemini-3-flash-preview`
thinkingLevel=high; Groq `openai/gpt-oss-120b` +
`qwen/qwen3.8-27b` reasoning_effort=high; OpenRouter
`nvidia/nemotron-3.5-lightning:free` reasoning.effort=max.
Label nama disuntik runner semua ronde.

Token DeepSeek (kuota 100M sekali pakai): panel12 R1 22.983 +
R2 30.043 + R3 15.877 = **68.903**; kumulatif tercatat
169.207+68.903 = **238.110**. Lainnya panel12: Gemini 15.617;
GPT-OSS 12.825 (R1 saja; R2 429 TPD Groq dua kali, R3 tidak
dicoba); Qwen 36.067 (R1+R2 kosong cap reasoning 16.384,
R3 tidak dicoba); Lightning 43.794 (R1 kosong cap 16.000).

Definisi dikunci di prompt: A kontrol pra-DA; g = P(DA1
terbukti lolos D7+D5 di unit ini) epistemik deterministik;
B = g×B|DA1; K = 1-(1-A)(1-B); E = [A·S_pre·Q_pre +
B·S_DA·Q_DA]; L jalur sah; R replay; U = 1-(1-E)(1-L)(1-R).
Kontrol dan unbrick dinilai terpisah; karangan gugur.

## Vonis

**Brutal11 menggeser tengah unbrick turun tipis dan kontrol
naik tipis; tidak ada jalur baru.** Seclib cert2 nyata tapi
storage-taint — nol efek ke A/B/S/Q (host tak bisa mengumpan
pra-auth, assert hang sudah di dalam Q). Gerbang-g
deterministik membunuh g 5–20% panel11-DeepSeek dan g
0,15–0,30 lama, tapi campuran skenario yang jujur juga tidak
sampai 0,5–0,8 laporan gerbang: bobot skenario rotasi (S3)
besar karena build unit tak diketahui dan garis firmware
jalan sampai V660, sedangkan rotasi signer sendiri hanya
analog MT6789. LK 31 command = diskriminator + risiko tulis
persisten, bukan unbrick: set_active hanya bernilai bila slot
lain terbukti sehat, download tanpa konsumen, unlock butuh
frp+auth. Full-OTA-nol mematok L_ota publik = 0.
Koordinator: **kontrol ±2,5–9,3% (tengah ±5,3%), unbrick
gratis ±0,1–1,6% (tengah ±0,42%, penilaian)** — dari panel11
±2,2–9,3%/±5,1% dan ±0,1–1,8%/±0,5%. Final peserta terkuat
DeepSeek U 0,387% (K 5,71%); Gemini U 0,46% orde benar tapi
faktornya gugur sebagian; GPT-OSS/Qwen/Lightning tanpa final
sah.

## R1 — usul + serangan jangkar

- DeepSeek: terkuat. A1,8 g0,52 (S1 0,35×1+S2 0,25×0,5+
  S3 0,35×0,1+S4 0,05×0,20) B3,90 K5,63 E0,270 L0,15
  (slot0,12+unlock0,03+ota0) U0,45. Aritmetika benar.
  Seclib/LK/OTA dinilai tepat. Cacat: S4 dobel-diskon
  (bobot×0,20 padahal g|S4=1), Phoenix −1 poin arbitrer,
  L_slot tanpa dekomposisi, diskriminator kondisional
  ~30% tanpa P(slot sehat|LK).
- Gemini: A1,8 g0,50 K5,48 E0,265 L0,15 U0,44, aritmetika
  titik benar, tapi campuran g cacat tiga: S5 vendor-lain
  0,30 masuk campuran unit (g didefinisikan untuk DA
  terbukti), S4 0,10×1 melawan stok 0x11+nol bukti,
  S2 0,25×1 mengandaikan DA baru pasti lolos signer lama.
  Phoenix 0x7024 diklaim fakta lagi (ketiga kalinya antar
  panel), "DA1 read-only/permission write seclib", dump
  seccfg, getvar slot-retry karangan; serangan
  "koordinator S_DA>S_pre" terbalik dari fakta panel11.
- GPT-OSS: A dipotong 1,8→0,9, S_pre→0,14, Q→0,30 oleh
  seclib — tanpa mekanisme (storage-taint tak menyentuh
  TXWIN pra-DA; host tak bisa kirim cert pra-auth), E0,13
  U0,24 hasil reduksi ilegal. Campuran g degenerat
  (S1 0,45×1+S2 0,55×0, S3/S4 nol) rekayasa mundur ke
  0,45. Diskriminator kondisional salah orde (donor cocok
  g→0,55, full OTA ditemukan L_ota 0,10%).
- Qwen: kosong cap reasoning. Lightning: kosong cap.

Koreksi C1–C5: S5 keluar campuran, S4 bobot=P(sec0) dan
g|S4=1; Phoenix via likelihood ratio eksplisit; seclib nol
mekanisme turun A/S/Q; diskriminator kondisional konsisten
(donor cocok g→1, unlocked tak menaikkan L_slot, L_slot
butuh P(sehat|LK)); Q dipecah Q_pre/Q_DA.

## R2 — saling serang

- DeepSeek: serangan ke Gemini (renormalisasi tanpa S5
  g=0,714 bukan 0,50) dan GPT-OSS (E terkoreksi 0,253
  bukan 0,13) sah. Revisi g0,531 (mix 0,560, Phoenix
  LR 0,40/0,45), K5,71, Q_pre0,40/Q_DA0,36, E0,273,
  L0,15 — tapi U ditulis 0,401% dari rumus satuan-campur
  1−0,727×0,85×0,97; benar 0,452%. L_slot 0,40×0,30
  sambil klaim P(sehat|LK)=0,70 tak konsisten satuan.
- Gemini: mencabut S5 + klaim seclib, tapi g naik 0,61
  (S4 tetap 0,10) tanpa B ikut naik (tetap 3,75, harus
  4,58), U0,39 harus 0,439 dari E/L/R-nya sendiri,
  Phoenix 0x7024 disebut lagi, diskriminator karangan
  (probabilitas tanpa definisi event). Serangan seclib
  ke GPT-OSS sah; serangan double-discount ke DeepSeek
  sah tapi sudah dikoreksi C1.
- GPT-OSS: 429 TPD dua percobaan. Qwen: 429 lalu kosong
  cap lagi. Lightning: K=−1,32 (persen sebagai fraksi),
  B salinan DeepSeek tak ikut g-nya, L_ota0,05 melawan
  fakta nol, serangan salah atribusi (DeepSeek dituduh
  klaim seclib menurunkan A, kebalikannya). Gugur.

Koreksi M1–M5: satuan persen/fraksi, B wajib ikut g,
bobot S4 kecil, dekomposisi L_slot tiga faktor, LR
Phoenix dari identitas DA, seclib nol efek, LK
diskriminator bukan unbrick.

## R3 — revisi final

- DeepSeek: A1,8 g0,55 (mix 0,560, LR Phoenix 0,96),
  B4,13 K5,71, E0,273, L0,084 (slot0,084+ota0+unlock0),
  R0,03, U0,387 — aritmetika terverifikasi. Lemah:
  rentang g 0,53–0,56 dan B|DA1 7–8% sempit tak jujur
  terhadap bobot skenario subjektif; S4 0,05 masih
  plafon tanpa bukti; L_slot 0,40%×0,70×0,30 menyiratkan
  P(LK tercapai)=0,4% yang tak dipertahankan eksplisit;
  LR 0,96 mengandaikan Phoenix hampir pasti DA sendiri.
  Final sah terkuat.
- Gemini: g0,55 B4,13 K5,48 U0,46 meniru DeepSeek;
  S_pre/S_DA tertukar jadi 0,30/0,45 sehingga E0,28
  tak terderivasi (dari faktornya sendiri E≈0,89%);
  komponen g memuat suku "Phx 0,035" karangan, S4
  kontribusi 0,005≠bobot 0,05 yang diklaim, P(boot|sehat)
  =1,0, diskriminator bit-0x1/U=0,95 karangan, keyakinan
  92% tak berdasar. Orde U saja yang sah.
- Lightning: salinan angka DeepSeek, B|DA1 tertukar B,
  tanpa campuran sendiri. Gugur. GPT-OSS/Qwen tanpa final.

## Sintesis koordinator

- Campuran g koordinator: S1 0,35×1 + S2 0,20×0,5 +
  S3 0,43×0,1 + S4 0,02×1 = 0,513; Phoenix gagal
  tahap+ID-DA tak diketahui LR≈0,85 (di antara DeepSeek
  R2 0,889 dan R3 0,96; sebagian peluang Phoenix memakai
  DA kelas terbukti dan mati di signer, tapi banyak mode
  gagal lain di bawah g=1) → **g≈0,47 [0,30–0,65]**.
  Di atas panel11 0,45 karena determinisme membunuh ekor
  rendah, di bawah laporan gerbang 0,5–0,8 karena S3
  berbobot besar dan Phoenix bukan nol informasi.
- A 1–3% (1,8; seclib tak menggerakkan), B|DA1 5–10%
  (7,5), B 1,5–6,5% (3,5), **K 2,5–9,3% (5,3)**.
  S_pre 0,20, S_DA 0,09 (rutin resident preloader vs DA1
  tanpa warisan terbukti), Q_pre 0,40, Q_DA 0,36,
  E 0,05–1,03% (0,26). L_slot 0,10% dengan dekomposisi
  jujur P(LK tercapai)≈0,02 × P(slot lain sehat|LK)≈0,10
  × P(boot|set_active sehat)≈0,50 — angka peserta
  0,40×0,30 adalah 12%, bukan 0,12%, kekeliruan satuan
  yang panel ini tangkap; L_ota 0, L_unlock 0,03,
  L 0,02–0,40% (0,13). R 0–0,15% (0,03).
  **U 0,1–1,6% (0,42)**. Carlcare jasa berbayar di luar
  unbrick gratis, tidak dihitung.
- Penentu termurah tak berubah urutan, nilai kondisional
  kini eksplisit: (1) bukti Phoenix tahap+identitas DA —
  D7 0x7024 dengan DA=pasangan terbukti ⇒ g=0, B=0,
  K=1,8%, U≈0,30%; sampai SLA/flash ⇒ g=1, B=7,5%,
  K=9,2%, U≈0,55%; satu bukti menggerakkan kontrol
  ±5× tanpa boot baru. (2) Satu boot LK terencana hanya
  6 command baca murni (getvar/dump/dump_pllk_log/lks/
  get_unlock_ability/get_socid) — LK hidup+slot lain
  terbukti sehat menaikkan L_slot kondisional ke orde
  P(boot|sehat) puluhan persen, LK tak tercapai
  mematok L≈0,03%; flag "ringan" jangan disentuh
  (tulis para/expdb, usb2jtag reboot). (3) Donor
  segenerasi signer. Cari full OTA publik ditutup
  brutal11, bukan langkah lagi.
- Pelajaran panel: determinisme g adalah koreksi nyata
  brutal11 (ekor 5–20% mati), tapi bobot skenario tetap
  penilaian — rentang sempit peserta (g 0,53–0,56)
  ditolak. Kekeliruan satuan persen/fraksi muncul di
  tiga peserta (U DeepSeek, K Lightning, L_slot semua)
  — aritmetika wajib diverifikasi koordinator, bukan
  diterima. Gemini mengklaim 0x7024 Phoenix tiga panel
  berturut-turut walau dikoreksi; klaim tahap Phoenix
  dari peserta mana pun = karangan sampai log. Groq
  habis TPD di R2 lagi dan Qwen kosong cap empat panel
  berturut-turut — panel berikut Groq satu ronde awal
  saja; Lightning tetap salinan/karangan.
