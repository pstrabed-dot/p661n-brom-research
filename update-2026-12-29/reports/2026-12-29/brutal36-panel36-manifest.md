# Manifest bukti anggota panel36 — 30 Des 2026

Semua file di folder ini (`panel36-raw/`). Baseline panel35:
p(QMU) 0,35, B|DA1 25%, K 14,07%, U 0,62% + fakta
brutal36 handler QMU/platform. Anonim, tanpa nama/token/key
(org-id diganti ANON), tanpa PoC. Gagal = file error/meta.
9Router 20128 + OmniRoute 20129 sudah jalan saat panel mulai
(terverifikasi /v1/models), tidak dimatikan (bukan milik sesi
ini). OpenHands dinyalakan terbatas lalu dimatikan, port
8000/18000 mati terverifikasi.

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap R1 14k, R2/R3 9k) | JALAN R1+R2+R3 Δ0, aritmetika eksak bersih R1/R3 (R2 E bulat) | prompt-r1/r2/r3, r*-deepseek.txt+meta (8.064+6.948+7.562=22.574 tok est.) |
| Gemini gemini-3-flash-preview | R1 429, R2 JALAN terima C1-C5 Δ0 (frasa jangkar sesi berbayar tak berdasar), R3 429 | r*-gemini.txt+meta (R2 3.746 tok) |
| Groq gpt-oss-120b (cap2,5k) | R1 kosong reasoning menelan cap, R2 429 TPD, R3 jalan terima Δ0 cacat K/C5-ambang terpotong | r*-groq-gptoss.txt+meta (4.167+0+3.199) |
| Groq qwen3.8-27b (cap900) | R1 Δ0 rentang propagasi cacat terpotong, R2 terima C1-C5 salah baca floor terpotong, R3 429 TPD | r*-groq-qwen.txt+meta (2.576+1.916+0) |
| OpenRouter ultra free (cap6k) | R1 Δ0 cacat B tak-floor+biaya Rp0, R2 terima C1-C5, R3 dissent TOLAK Δ0 gugur (menolak floor terkunci) | r*-openrouter-ultra.txt+meta (3.817+5.509+4.670) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN nol isi (penolakan generik) bobot nol | omniroute-horde-* (1.759 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN Δ0, penentu binary {0,1}+turunan karangan gugur | nvidia-ultra550-* (9.650 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN Δ0 bersih | nvidia-supervl120-* (15.106 tok) |
| NVIDIA Lightning 30B (cap16k max) | JALAN Δ0, riwayat panel25 salah+penentu tak nyambung gugur sebagian | nvidia-lightning30-* (16.068 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0 eksak; server dimatikan port mati terverifikasi | openhands-* (20.017+3.883=23.900 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 eksak | minimax-* (59 dtk, token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel36.py, run_omni36.py, run_openhands36.py,
run_minimax36.py (salinan panel35, cap sama).
Token DeepSeek tercatat panel36: inti 22.574 + OpenHands
23.900 = 46.474; kumulatif 7.123.483+46.474 = 7.169.957
+ tak tercatat (MiniMax + lama).
