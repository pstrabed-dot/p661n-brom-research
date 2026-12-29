# Brutal15 — Panel debat R1+R2+R3 atas hasil brutal14 — 29 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli. Bahan:
`brutal14-panel.md` (jangkar kontrol K ±5,85% [2,8–10,1 joint],
unbrick gratis U ±0,44% [0,1–1,7 joint]), `brutal14-kernel-parser.md`
(parser SD kernel + CVE kandidat), `brutal14-anticrack-loan.md`
(koreksi securitycom/PayJoy/anti-crack), `brutal14-da2-pasca-sla-peta.md`
(peta DA2 pasca-SLA), `brutal14-platform.md` (nol). Transkrip
`panel15-raw/` (prompt-r1/r2/r3, keluaran+meta per peserta,
`run_panel15.py`). Materi publik anonim, tanpa token/data pribadi,
prompt hanya gerbang/probabilitas.

Peserta+setting: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router reasoning_effort=max (3/3; R3 sempat connection-refused,
9Router dinyalakan ulang lalu keluar); Gemini
`gemini-3-flash-preview` thinkingLevel=high (3/3); Groq
`openai/gpt-oss-120b`+`qwen/qwen3.8-27b` reasoning_effort=high
(R1: GPT-OSS keluar pertama kalinya, Qwen kosong cap reasoning
16.384; R2 keduanya 429 — GPT-OSS TPD, Qwen OTPM — sesudah 429
Groq tidak dipanggil lagi R3); OpenRouter
`nvidia/nemotron-3.5-lightning:free` reasoning.effort=max
(R1 terpotong cap 428 char, R2 502 lalu retry keluar, R3 keluar).
Label nama disuntik runner.

Token DeepSeek (100M sekali pakai): R1 27.589 + R2 15.938 +
R3 11.610 = **55.137**; kumulatif 433.758+55.137 = **488.895**.
Lainnya: Gemini 15.249; Groq GPT-OSS 19.762, Qwen 19.751 tanpa
keluaran; Lightning 40.655.

Definisi dikunci: A kontrol pra-DA; g2024/g_eff gerbang signer
DA1; B=g_eff×B|DA1; K=1-(1-A)(1-B);
E=A·S_pre·Q_pre+B·S_DA·Q_DA; L=L_slot+L_ota+L_unlock;
R replay capture seunit; U=1-(1-E)(1-L)(1-R). SLA berbayar di
luar U. Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**Brutal14 tidak menggeser titik kontrol maupun unbrick.**
Empat fakta: F1 kernel parser menamai ekor ΔE_rec/ΔU_rec≥0
tak-terkuantifikasi yang panel14 sudah akui (permukaan pra-auth
terbesar tersisa, exFAT double-free CVE-2025-38206 kandidat
terkuat, tapi crash≠kontrol≠tulis, gerbang recovery yang sama,
massa tak bisa diturunkan tanpa P(recovery)/P(trigger)/
P(crash→kontrol)/P(kontrol→tulis benar) — nol titik, tak
dijumlah ke E/U, tak diklaim tertampung rentang joint 1,7%);
F2 anti-crack/loan mengoreksi mekanisme (SD/ADB/wipe diblokir
securitycom `proinfo[0x2a0000]==0x3a`, PayJoy memblokir
fastboot/fastbootd, anti-crack kunci menu satu-kali-pakai,
fail-open tak terpicu luar) — nol titik, syarat jalur sah
terpetakan, L_ota=0 karena tak ada full OTA resmi yang
menelan semuanya; F3 peta DA2 pasca-SLA = nilai kondisional
berbayar di luar U (gerbang tunggal sla_verify, dl_forbidden
tak pernah 1, tapi verifikasi image belum tuntas,
unsigned-flash tak terbukti) — bukan B, bukan S_DA/Q_DA
gratis, nol titik; F4 platform nol titik+ekor, R tak tersentuh.
Koordinator: **kontrol K 5,85% [2,8–10,1 joint], unbrick
gratis U 0,437→0,44% [0,1–1,7 joint]**, persis panel14.
DeepSeek terkuat 3 ronde; Gemini bersih angka, cacat label;
GPT-OSS R1 salah tempat definisi+rentang endpoint lalu 429;
Lightning terpotong/salinan; Qwen nol keluaran.

## R1

- DeepSeek: semua nol titik, F1=ΔE_rec luar rumus menumpang
  gerbang recovery, klasifikasi CVE persis (primer/
  aggregator/reachability rendah/host-belum-terbukti), F2
  koreksi label panel14, F3 kondisional luar U, aritmetika
  eksak. Cacat: penentu "baca-murni state BCB/proinfo/frp"
  tak ada jalur luar recovery.
- Gemini: nol titik semua, tabel benar; cacat B[1,8–7,3]
  endpoint, "memperluas massa ekor"/"diakomodasi rentang
  1,7%", S_DA/Q_DA "tinggi" pasca-SLA, P(error baca)
  "diabaikan" tanpa fraksi, penentu xref penulis reason
  (sudah nol di bahan) + spekulasi check-in server.
- GPT-OSS (keluaran pertama): arah nol titik benar tapi F2/F3
  "tak terkuantifikasi" di S_DA/Q_DA/L_slot salah tempat
  definisi, P(recovery)=L_slot salah, FUSE disebut
  bersyarat host, rentang E[0,14–0,48]/U[0,16–1,02] endpoint
  karangan, kritik terpotong cap.
- Qwen kosong cap; Lightning terpotong 428 char cap.

Koreksi C1–C7: rentang endpoint gugur, rentang joint tetap;
ΔE_rec luar rumus tak tertampung angka; salah tempat
definisi F2/F3; P(recovery)≠L_slot, FUSE server tepercaya;
klaim kondisional berlebihan gugur; penentu karangan
(baca state luar recovery, xref bahan sama, check-in);
kosong/terpotong=nol suara.

## R2

- DeepSeek: terima C1–C7, status F1–F4 persis, tabel joint
  benar. Cacat urutan penentu: bedah bahan-baru di #1 tanpa
  bahan di tangan, Phoenix diklaim mengunci B|DA1/DA2/
  img_auth, donor terendah.
- Gemini: terima C1–C7, tabel benar; cacat F2 "L_ota
  terkunci securitycom", penentu donor HW-ID fastboot
  fetch/read + `oppo_custom` karangan, Phoenix "bypass
  img_auth tanpa SLA" di urutan terakhir.
- GPT-OSS+Qwen 429 (TPD/OTPM), nol suara; Lightning 502
  lalu keluar: isi menerima koreksi tapi label C1 "Tolak"
  terbalik, F2 dilabeli ekor/kondisional, penentu diurut
  menurut besar persen komponen (ngawur).

Koreksi M1–M4: label accept/reject konsisten isi, F2/F4
status persis; L_ota=0 sebab tak ada full OTA, bukan
securitycom; urutan penentu panel14 tetap (Phoenix
menggerakkan g→B→K/U), diskriminator karangan gugur;
kosong/429=nol suara bukan konsensus.

## R3

- DeepSeek final bersih: terima M1–M4, A1,8 B4,125 K5,85
  E0,278 L0,13 R0,03 U0,437→0,44, status F1–F4 + urutan
  penentu M3 persis.
- Gemini: terima M1–M4, angka benar; label cacat (A
  disebut DA1 success rate, ΔE_rec ditulis di dalam rumus
  E, L_unlock jadi L_diag, R "residu platform").
- Lightning: salinan benar, terima M1–M4, tabel+status+
  penentu M3. Sah sebagai angka, bukan temuan.
- Groq tidak dipanggil (429 R2), nol suara R3.

## Sintesis koordinator

- Titik tetap panel14: A1,8% [1–3], g2024 0,46, g_eff 0,55,
  B|DA1 7,5%, B4,125%, **K5,85% [2,8–10,1 joint]**,
  S_pre0,20 S_DA0,09 Q_pre0,40 Q_DA0,36, E0,278%
  [0,05–1,1 joint] + ΔE_rec≥0 tak-terkuantifikasi di luar
  titik/rumus, L0,13% [0,02–0,40] (slot0,10 ota0
  unlock0,03), R0,03%, **U0,44% [0,1–1,7 joint]**.
  Brutal14 = penutup lubang peta terbesar (kernel parser)
  + koreksi mekanisme loan/anti-crack + peta pasca-SLA +
  platform nol; nilainya keyakinan, ekor bernama, dan
  syarat jalur sah yang persis — bukan massa peluang baru.
  Satu-satunya permukaan hidup di ekor tetap keluarga
  recovery: parser kernel SD pra-signature (exFAT di
  depan) + .map userspace, dua-duanya di belakang gerbang
  recovery-terjangkau yang sama dan tak terkuantifikasi.
- Koreksi mekanisme yang masuk ledger: label panel14
  "anti-crack memotong sub-jalur SD-update" salah — yang
  memblokir SD/ADB/wipe adalah securitycom, anti-crack
  hanya kunci menu satu-kali-pakai, PayJoy memblokir
  fastboot/fastbootd. L tak berubah karena L_ota=0.
- Penentu berikutnya urut nilai (tetap panel14): (1) bukti
  tahap+identitas DA Phoenix (menggerakkan g/K/U);
  (2) satu boot LK 6 command baca murni / observasi
  menu-log recovery bila boot (L_slot kondisional +
  gerbang F1/F2); (3) donor segenerasi/uji DA2023;
  (4) bedah offline bahan BARU system/vendor bila diperoleh
  sah (penulis reason) + rantai verifikasi image F3 —
  hanya tail/kondisional; (5) log UART diagnosis.
- Pelajaran panel: salah tempat definisi (GPT-OSS R1:
  flag menu→S_DA/Q_DA/L_slot, SLA→S/Q gratis) dan rentang
  endpoint adalah dua karangan yang paling sering lolos
  sebagai "tak terkuantifikasi"/"joint"; dua-duanya gugur
  di C1/C3. Groq: GPT-OSS akhirnya beroutput sekali lalu
  429 TPD, Qwen kosong cap lalu 429 — jangan andalkan.
  Lightning cap/502/salinan. DeepSeek max konsisten
  terkuat, token panel ini 55.137, kumulatif 488.895.
