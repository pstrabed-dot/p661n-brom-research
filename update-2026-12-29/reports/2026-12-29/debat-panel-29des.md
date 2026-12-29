# Debat Semua AI — Unbrick Free / Masuk BROM P661N (29 Des 2026)

Format: 3 putaran saling serang. R1 usul mekanisme, R2 serang usul
terlemah + bela usul sendiri, R3 revisi probabilitas. Fakta mentah
ledger brutal5+brutal6, tanpa kesimpulan pengirim di R1. Klaim konkret
diverifikasi investigator ke ledger binary di antara putaran.
Transkrip mentah: panel-debat-raw/ (prompt + r1/r2/r3 per AI + meta).
Unit brick dianonimkan, materi teknis publik saja.

## Peserta dan status kanal (ping 29 Des 2026)
- DeepSeek V4.1 Flash via 9Router hms: ping OK (669 token).
  R1 gagal 503 upstream + 429 pause; masuk mulai R2.
  Token tercatat: ping 669 + R2 9.660 + R3 10.181 = 20.510.
- Gemini: ping OK; R1 gemini-3-flash-preview, R2/R3 kuota model itu
  habis (429), diganti gemini-3.5-flash.
- Groq GPT-OSS 120B + Qwen qwen3.8-27b: ping OK, 3 putaran penuh.
- OpenRouter: ultra 404, lightning kosong (reasoning menghabiskan
  output), dipakai nemotron-3-nano-omni-30b-a3b-reasoning:free.

## R1 — usul dan probabilitas awal
- Gemini 15%: I2C-PMIC glitching CMD 0xC4, stack-smashing WRITE32
  ke SRAM, UART fallback EP0.
- GPT-OSS 46%: auto-mode stub injection, PMIC EXRST cycle,
  GFH corruption via bulk overflow. Fondasi 4 repo/dokumen +
  angka 12/11/9 unit uji.
- Qwen: interrupt/DMA desync 15%, efuse soft-read side-channel
  10%, I2C console redirection.
- OpenRouter 45%: SWRST+rail UFS (ledger lama), JTAG efuse +
  DA2 DMA write, UART-ROM download-only.
- DeepSeek: tidak ada usul R1 (kanal gagal), masuk R2 sebagai
  penyerang.

## R2 — serangan silang
- DeepSeek, Qwen, Gemini, OpenRouter kompak menyerang GPT-OSS
  sebagai terlemah: repo karangan, efuse OTP tidak bisa ditulis 0,
  auto-mode stub bukan bypass, TXWIN overflow di RAM preloader
  bukan register hardware, angka unit tanpa log.
- GPT-OSS menyerang Gemini (tiga vektornya dibantah ledger) dan
  membela usulnya sendiri; pembelaannya tidak menjawab soal
  repo karangan dan OTP.
- Gemini mengakui vektor 2-3 gugur oleh kriteria gugurnya sendiri,
  mempertahankan I2C-PMIC sebagai hipotesis tersisa.
- Qwen membela interrupt desync; DeepSeek (mengaku pemilik usul
  diagnostik Qwen bagian B) mencabut mekanisme A/C Qwen sendiri.
- OpenRouter salah atribusi usul (menyebut mekanisme GPT-OSS
  sebagai Gemini) dan membela dengan usulan pengerasan keamanan,
  bukan pembelaan mekanisme.

## R3 — probabilitas akhir tiap AI
- DeepSeek: 1% (0-3%). Tidak ada usul unbrick bertahan.
  Langkah termurah: cek LK fastboot read-only.
- Gemini: 0,5% (0-1%). Tidak ada usul bertahan.
  Langkah termurah: cek enumerasi LK fastboot.
- GPT-OSS: ≤3% (0-3%), nilai praktis dekat 0%.
  Mengakui tiga mekanismenya sendiri gugur.
- Qwen: 4% (1-5%). Tidak ada usul unbrick bertahan; sisa
  diagnostik READ32 efuse sebagai kill-criterion.
- OpenRouter: 2% (0-5%). Satu-satunya yang masih mengklaim
  auto-mode stub bertahan — klaim ini gugur oleh ledger
  (stub return 1 = keputusan USBDL tidak dicapai bila
  permanent-disable; bukan bypass).

## Klaim gugur per AI (verifikasi investigator)
- GPT-OSS gugur total: 4 sumber karangan/tak terverifikasi
  (MediaTek-Open-Source/preloader, phoenix,
  Android-Security-Lab/kamakiri2, docs.mediatek.com/mt6359),
  angka 12/11/9 unit tanpa log, efuse ditulis 0 mustahil OTP,
  register 0x1080/0x1084/0x2004 dan EXRST_EN 0x0C tanpa bukti,
  46% perkalian angka tanpa bukti.
- Gemini gugur: CMD_I2C_WRITE 0xC4 + VCORE_CON/VMODEM_CON
  tanpa bukti whitelist, ChaosMaster tak terverifikasi,
  UART EP0 ditolak eksplisit string vendor request,
  WRITE32 range-check menutup SRAM, CMD_RESERVED 0x9B karangan.
- Qwen gugur: interrupt/DMA corruption (polling murni, nol IRQ
  terbedah), side-channel UFS PHY spekulasi dicabut sendiri,
  crash-ke-BROM teruji tidak stabil.
- OpenRouter gugur: JTAG di luar batas kasus, DA2 DMA storage
  write pra-SLA tidak ada (registry 4 handler), UART-ROM
  bertabrakan penolakan EP0, rail UFS pengulangan ledger.
- DeepSeek: bersih dari karangan; satu cacat atribusi
  (mengaku usul Qwen sebagai usulnya), dicatat apa adanya.

## Konsensus akhir
Tidak ada usul unbrick gratis baru yang bertahan sesudah
3 putaran saling serang. Probabilitas akhir panel 0,5-4%,
median ±1-2%, konsisten konsensus lama ±1%. Yang tersisa
bukan usul panel melainkan ledger lama: TXWIN primitif hidup
rantai belum jadi, cek LK fastboot read-only sebagai langkah
lapangan termurah bernilai informasi, capture Phoenix belum
diketahui, rail UFS donor-only.

## Pengecualian 99% eksplisit
- DeepSeek tanpa usul R1 (kanal 503/429), perannya penyerang
  R2 + revisi R3.
- Gemini ganti model di tengah debat karena kuota.
- OpenRouter model cadangan ketiga, jawaban R3 sangat pendek
  dan satu klaim bertahannya gugur ledger.
- Probabilitas panel adalah penilaian, bukan pengukuran;
  build/data unit brick tetap nol, LK/capture/efuse bit8
  belum terukur perangkat.
