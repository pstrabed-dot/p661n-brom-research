# Brutal21 — Panel debat R1+R2+R3 atas 4 sudut brutal21 — 29–30 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli, tanpa
payload. Bahan fakta mentah: `brutal21-txwin-verifikasi.md`,
`brutal21-preloader-dispatcher.md`, `brutal21-da-generasi.md`,
`brutal21-kernel-modul.md`. Jangkar panel20: kontrol
K 5,85% [2,8–10,1 joint], unbrick gratis U 0,44% [0,1–1,7 joint
envelope longgar]. Transkrip `panel21-raw/` (prompt-r1/r2/r3,
keluaran+meta per peserta, `run_panel21.py`). Materi ke panel
hanya teknis publik anonim unit brick, tanpa nama/token.

Peserta+setting: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router reasoning_effort=max (R1+R2+R3 keluar;
9Router sempat mati kena restart runtime sebelum R1, dinyalakan
ulang); Gemini `gemini-3-flash-preview` thinkingLevel=high R1
429 kuota harian; Groq `openai/gpt-oss-120b` high max_tokens
16384 R1 HTTP200 kosong (reasoning 16.382/16.384), retry 32768
429 TPD; Groq `qwen/qwen3.8-27b` high 16384 R1 kosong
(reasoning 16.384/16.384), 32768 ditolak cap model; OpenRouter
ultra gagal lalu lightning 429 free-models-per-day. Suara final
tipis: DeepSeek penuh saja, empat lainnya nol suara (bukan
dukungan maupun penolakan).

Token DeepSeek (100M sekali pakai, usage estimated): R1 33.733
(245,5 dtk, reasoning 112.946 char) + R2 35.152 (246 dtk,
126.047 char) + R3 19.711 (132,3 dtk, 67.175 char)
= **88.596 tercatat**; kumulatif 818.860+88.596 = **907.456**
+ tak tercatat panel19-R3/panel20-R2-kosong. Lainnya: GPT-OSS
R1 18.465 tanpa keluaran; Qwen R1 18.550 tanpa keluaran;
Gemini/OpenRouter nol keluaran (429).

Definisi dikunci: A kontrol pra-DA (TXWIN); g2024/g_eff gerbang
signer DA1 (g_eff = P(min. satu kandidat 2024/2023 lolos D7));
B=g_eff×B|DA1; K=1-(1-A)(1-B);
E=A·S_pre·Q_pre+B·S_DA·Q_DA; L=L_slot+L_ota+L_unlock;
R replay EMSG bila capture seunit ada; U=1-(1-E)(1-L)(1-R).
SLA berbayar di luar U. Ekor tak-terkuantifikasi di luar
titik/rentang/envelope, jangan dijumlah. Kontrol vs unbrick
terpisah; karangan gugur.

## Vonis

**Brutal21 praktis tidak menggeser K/U: K 5,85→5,93%
[2,8–10,1 joint], U 0,44→0,44% [0,1–1,7 envelope longgar],
dan kenaikan K +0,08pp itu artefak koreksi aritmetika jangkar,
bukan massa peluang baru.** Yang benar-benar berubah struktur:
(1) signer DA2023=DA2024 (K2 compiled-in) membunuh skenario
S2b rotasi-di-antara dan kandidat kedua — **g2024 menyatu naik
ke g_eff: g2024=g_eff≈0,56 [0,36–0,73]**, satu bit tersisa
K2 unit vs K2 acuan/rotasi pasca-Nov-2024; (2) TXWIN endgame
terverifikasi kode menyempit ke satu pointer seccfg `0x2769D0`
+ satu flag byte `0x272158`, D4/lock_state keluar target,
DA unsigned bersyarat field +0=0, SLA DA2 rantai asli tetap —
di dalam A yang sudah menghargainya, ΔA=0; (3) GET_DESCRIPTOR
string idx tak dicek = OOB read leak/DoS pra-auth tanpa TXWIN,
bukan tulis/auth/storage, ΔK/U=0; (4) 189 modul kernel nol CVE
hidup, USB-audio bersyarat host sekelas UVC — ekor recovery
menyempit, ΔE/L=0. Tidak ada rantai free-unbrick terlewat yang
lolos gerbang.

## R1

- DeepSeek: g_eff 0,527 (renormalisasi proporsional S2b),
  A naik 1,8→2,2%, K 6,07%, U 0,464%; leak Δ0, modul Δ0,
  SLA tetap. Kontribusi sah: tangkap aritmetika panel13
  g_eff pra campuran = 0,60045 bukan 0,581 (posterior campuran
  ≈0,573 bukan jangkar 0,55). Cacat: renormalisasi S2b salah
  struktur (C1), A +0,4pp tanpa dekomposisi HW (C3), penentu
  bit-K2 di atas bukti lapangan (C5).
- Gemini/GPT-OSS/Qwen/OpenRouter: nol suara (429/kosong di atas).

Koreksi C1–C5 (diverifikasi balik ke laporan brutal21 +
campuran panel13): C1 S2a/S2b era unit sama beda hipotesis
jadwal signer; bukti signer-sama membunuh jadwal, bukan era —
massa era 0,178 tetap dan kini seluruhnya g=1, tidak pindah ke
S3 unit-lebih-baru. C2 jangkar g_eff 0,55 konservatif/tak
konsisten campuran (0,573); ΔK vs 5,85 bukan temuan brutal21.
C3 verifikasi kode TXWIN ≠ gerbang HW lolos; rantai seccfg/flag
sudah dihargai A panel20, ΔA titik 0. C4 field +4 LK unsigned
mati untuk unbrick: part_load baca LK dari partisi storage,
LK unsigned harus sudah tertulis, nol tulis pra-DA, nol jalur
muat DRAM di fakta; kode arbitrer DA1 = jump saja. C5 oracle
K2 tanpa berkas DA baru tak bisa jalan; bukti lapangan tahap+
ID-DA termurah tetap penentu pertama.

## R2

- DeepSeek: terima C1–C5 semua; g=0,565 (r diam-diam dinaikkan
  0,75→0,90), A kembali 1,8%. Cacat fatal tabel final:
  mendefinisi ulang B=7,36/E=1,00/L=0/R=0,40 dan
  U=A×g×R=0,407% — melanggar definisi dikunci, gugur walau
  K 5,96 kebetulan dekat angka benar.

## R3

- DeepSeek: tarik definisi R2, verifikasi aritmetika koordinator
  eksak (B 4,2375/K 5,961/E 0,281/U 0,441 pada g=0,565),
  rentang g 56–57% diakui terlalu sempit, envelope jangkar
  [0,36–0,73] dipertahankan. Cacat sisa: atribusi ΔK ke
  "efek fakta g 0,55→0,565" mengabaikan C2 (campuran konsisten
  0,573) dan r=0,90 tak berdasar; koordinator pakai r terkunci
  0,75 → g=0,561.

## Sintesis koordinator

- g struktural: massa g=1 pasti S1+S2a+S2b+S4=0,538; parsial
  S2c 0,025×r(0,75)=0,01875, S3 0,437×0,1=0,0437; pra
  g=0,60045; LR Phoenix odds 0,85 → **g2024=g_eff=0,561
  [0,36–0,73]** (r 0,6–0,9 memberi 0,557–0,565; rentang lebar
  dari bobot skenario subjektif S1/S3, bukan r). Stabilitas
  signer Dec-2023–Jan-2025 tidak cukup menggeser g|S3=0,1 atau
  r secara kuantitatif — dicatat kualitatif saja.
- Titik final: A1,8% [1–3], g2024=g_eff 0,561, B|DA1 7,5%
  [5–10], B4,21%, **K5,93% [2,8–10,1 joint]** (eksak 5,932%),
  S_pre0,20 S_DA0,09 Q_pre0,40 Q_DA0,36, E0,280%, L0,13%
  [0,02–0,40] (slot0,10 ota0 unlock0,03), R0,03%,
  **U0,44% [0,1–1,7 joint envelope longgar; eksak 0,440%]**.
  Δ vs jangkar: K +0,08pp, U +0,00pp — dan terhadap campuran
  konsisten panel13 (g_eff 0,573) g justru −1,2pp: brutal21
  menyederhanakan struktur ketidakpastian (satu bit K2,
  satu pointer+flag, leak terpetakan, modul tertutup), bukan
  menambah massa. Jangan kutip presisi.
- Rantai terlewat yang diserang dan gugur: leak GET_DESCRIPTOR
  + TXWIN (read-only, target sudah diketahui, risiko hang,
  nol verifikasi tulis); field +4 LK unsigned (nol tulis
  storage pra-DA); field +0 DA unsigned → jump (di dalam A,
  SLA DA2 asli tetap, kode arbitrer fungsi tak terbukti);
  oracle K2 (alat vonis, nol kandidat baru); USB-audio/PD
  (butuh boot kernel+host, nol CVE PD cocok, nol rantai tulis).
- Sisa gerbang hidup: TXWIN HW akumulasi paket donor +
  residensi DA (target seccfg/flag, bukan D4/picachu/SLA);
  bit K2 unit (wrap DA1 B|DA1 sesudahnya); hw_init sisa;
  ekor recovery ΔE_rec (UVC/audio host > .map > exFAT > HID)
  union bukan jumlah; permukaan pasca-SLA nol U.
- Penentu berikutnya urut nilai/biaya: (1) bukti tahap+
  identitas DA sesi berbayar gagal + capture EMSG ada/tidak
  (bit K2 + R, termurah lapangan; 0x7024 DA teridentifikasi
  ⇒ g=0, K≈1,8%, U≈0,30%); (2) donor segenerasi/berkas DA
  Transsion pasca-2025 untuk oracle K2 offline (uji DA2023
  dicoret — hasil D7-nya identik 2024 secara kriptografi);
  (3) satu boot LK baca murni/observasi recovery (L_slot +
  ΔE_rec); (4) decode DRAM/DMA/chunk wrap donor (B|DA1);
  (5) uji host donor TXWIN gerbang HW+residensi DA + leak
  GET_DESCRIPTOR sebagai diagnostik state (A); (6) bedah
  offline bahan BARU + log UART. Bedah brutal21 empat sudut
  selesai, jangan diulang.
- Pelajaran panel: suara menyempit ke DeepSeek lagi (Gemini/
  OpenRouter kuota, Groq reasoning-budget+TPD); DeepSeek max
  menangkap inkonsistensi aritmetika jangkar panel13 yang
  lolos 7 panel, tapi R1 salah realokasi + A menggelembung dan
  R2 mendefinisi ulang variabel — definisi dikunci + verifikasi
  koordinator tetap wajib tiap ronde. Token panel ini 88.596
  tercatat, kumulatif 907.456 + tak tercatat lama.
