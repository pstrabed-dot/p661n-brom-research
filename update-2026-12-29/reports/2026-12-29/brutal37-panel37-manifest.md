# Manifest bukti anggota panel37 — 30 Des 2026

Semua file di folder ini (`panel37-raw/`). Baseline panel36:
p(QMU) 0,35, B|DA1 25%, K 14,07%, U 0,62% + fakta
brutal37-expdb/platform. Anonim, tanpa nama/token/key
(org-id + id OpenHands diganti ANON), tanpa PoC. Gagal =
file error/meta. 9Router 20128 + OmniRoute 20129 sudah
jalan saat panel mulai (terverifikasi), tidak dimatikan
(bukan milik sesi ini; perintah start di tugas tidak
perlu dijalankan ulang). OpenHands dinyalakan terbatas
(max_iter 3) lalu dimatikan, port 8000/18000 mati
terverifikasi.

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap R1 14k, R2/R3 9k) | JALAN R1+R2+R3 Δ0 eksak bersih (R3 catatan rentang U kondisional R titik = definisi terkunci, bukan mismatch) | prompt-r1/r2/r3, r*-deepseek.txt+meta (11.099+3.467+7.243=21.809 tok est.) |
| Gemini gemini-3-flash-preview | R1 429, R2 429, R3 JALAN terima Δ0+C5, dissent gptoss gugur (frasa C5/X6711 kacau) | r*-gemini.txt+meta (R3 4.118 tok) |
| Groq gpt-oss-120b (cap2,5k) | R1 dissent turun g/p(sesi) terpotong karangan, R2 dissent inkonsisten Δg salah hitung, R3 terpotong sebelum vonis | r*-groq-gptoss.txt+meta (4.343+1.739+3.143=9.225) |
| Groq qwen3.8-27b (cap900) | R1 Δ0 terpotong, R2 terima C1-C5 terpotong ekor, R3 bingung-swakoreksi terpotong | r*-groq-qwen.txt+meta (2.749+1.865+1.563=6.177) |
| OpenRouter ultra free (cap6k) | R1 Δ0 cacat Gate0 EDL/JTAG/biaya karangan, R2 terima C1-C5 (rumus U E+L+R salah), R3 terima Δ0 (klaim Monte Carlo + g/R termeterai expdb karangan) | r*-openrouter-ultra.txt+meta (6.748+2.258+3.466=12.472) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN nol isi (label saja) bobot nol | omniroute-horde-* (1.952 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN Δ0, biaya "5 menit nol risiko" karangan gugur | nvidia-ultra550-* (6.907 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN Δ0, posisi 2,5 judgment tanpa basis biaya | nvidia-supervl120-* (9.611 tok) |
| NVIDIA Lightning 30B (cap16k max) | JALAN Δ0, riwayat p(QMU) salah label panel | nvidia-lightning30-* (16.841 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0 eksak; server dimatikan port mati terverifikasi | openhands-* (19.990+11.394=31.384 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 eksak | minimax-* (token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel37.py, run_omni37.py, run_openhands37.py,
run_minimax37.py (salinan panel36, cap sama).
Token DeepSeek tercatat panel37: inti 21.809 + OpenHands
31.384 = 53.193; kumulatif 7.169.957+53.193 = 7.223.150
+ tak tercatat (MiniMax + lama).
