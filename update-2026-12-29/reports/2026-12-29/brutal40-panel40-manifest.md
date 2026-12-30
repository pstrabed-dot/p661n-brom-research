# Manifest bukti anggota panel40 — 30 Des 2026

Semua file di folder ini (`panel40-raw/`). Baseline panel39:
K 14,07%, U 0,62%, p(sesi) 0,94 + fakta brutal40-da1-init
(usulan p(platform) 0,98 kondisional) + brutal40-platform
(nol material baru). Anonim, tanpa nama/token/key (org-id +
UUID OpenHands/OmniRoute diganti ANON, terverifikasi grep
bersih), tanpa PoC. Gagal = file error/meta. 9Router 20128 +
OmniRoute 20129 sudah jalan saat panel mulai (terverifikasi
/models), tidak dimatikan. OpenHands dinyalakan terbatas
(max_iter 3) lalu dimatikan, port 8000/18000 mati
terverifikasi sesudahnya. Groq R2-gptoss + R3-gptoss/qwen
di-retry sekali sesudah jendela TPD (meta 429 pertama
disimpan `*-first.meta.json`).

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap R1 14k, R2/R3 9k) | JALAN R1+R2+R3 Δ0 eksak (R3 catatan rentang mek U = definisi R titik) | prompt-r1/r2/r3, r*-deepseek.txt+meta (10.161+5.692+5.164=21.017 tok est.) |
| Gemini gemini-3-flash-preview | R1+R2+R3 429 kuota, nol suara | r*-gemini.txt+meta |
| Groq gpt-oss-120b (cap2,5k) | R1 429 TPD, R2 Δ0 substansi (label Tolak C1-C4 + dissent karangan gugur; retry), R3 terima Δ0 slip E (retry) | r*-groq-gptoss.txt+meta + first-meta (2.350+2.956=5.306) |
| Groq qwen3.8-27b (cap900) | R1 429 TPD, R2 terima C1-C5, R3 verifikasi terpotong cap slip persen/fraksi E (retry) | r*-groq-qwen.txt+meta + first-meta (2.264+1.691=3.955) |
| OpenRouter ultra free (cap6k) | R1 dissent p(sesi)0,95[0,89-0,99] dekomposisi karangan, R2 Δ0 (label Tolak C1, isi sepakat), R3 terima Δ0 eksak | r*-openrouter-ultra.txt+meta (8.009+2.979+1.694=12.682) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN menolak menjawab, nol vonis bobot nol | omniroute-horde-* (1.976 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN Δ0, dekomposisi 0,912 karangan + penentu JTAG gugur | nvidia-ultra550-* (4.366 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN Δ0 eksak | nvidia-supervl120-* (8.097 tok) |
| NVIDIA Lightning 30B (cap16k max) | KOSONG cap reasoning 16k habis, nol suara | nvidia-lightning30-* (18.094 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0 eksak; server dimatikan port mati terverifikasi | openhands-* (19.989+10.598=30.587 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 eksak | minimax-* (token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel40.py, run_omni40.py, run_openhands40.py,
run_minimax40.py (salinan panel39, cap sama).
Token DeepSeek tercatat panel40: inti 21.017 + OpenHands
30.587 = 51.604; kumulatif 7.333.118+51.604 = 7.384.722
+ tak tercatat (MiniMax + lama).
