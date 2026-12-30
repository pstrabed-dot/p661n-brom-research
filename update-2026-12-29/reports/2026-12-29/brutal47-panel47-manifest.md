# Manifest bukti anggota panel47 — 30 Des 2026

Semua file di folder ini (`panel47-raw/`). Baseline panel43=44=45=46:
K 14,07%, U 0,62%, p(sesi) 0,94, Q_DA 0,36 + fakta brutal47-logfield
(host pastikan log mati env penuh level>4+channel=0, pra-env hidup
bawah WDT, short-read ambang ≥5B teknis/0x14 protokol). Anonim,
tanpa nama/token/key (org-id + UUID + nilai api_key diganti ANON,
grep bersih di luar runner), tanpa PoC. Gagal = file error/meta.
9Router 20128 + OmniRoute 20129 sudah jalan saat mulai
(terverifikasi /models 200), tidak dimatikan; OpenHands terbatas
(max_iter 3) lalu dimatikan, port 8000 mati terverifikasi.
DeepSeek R2 pertama kosong: usage estimated 67.803 tok
(completion 64.323, reasoning_chars 257.294) walau cap14k
dipasang runner — provider melewati cap, dicatat apa adanya
(`r2-deepseek-first.err`), retry keluar. OpenRouter R1 terpotong
cap6k di penentu (vonis penuh), R3 pertama 20 char cap
(`r3-openrouter-ultra-first.*`), retry keluar. Groq R3+retry
tetap 429 (meta pertama `*-first`).

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap14k semua ronde) | JALAN R1+R2(retry)+R3 Δ0 bersyarat host patuh, verifikasi eksak R3 | prompt-r1/r2/r3, r*-deepseek.txt+meta + r2-first.err (10.669+67.803+10.977+9.106=98.555 tok est.) |
| Gemini gemini-3-flash-preview | R1/R2/R3 429, nol suara | r*-gemini.txt+meta (0 tok) |
| Groq gpt-oss-120b (cap2,5k) | R1 429, R2 sampah bobot nol (total panel −0,0311 karangan), R3+retry 429 | r*-groq-gptoss.txt+meta + first-meta (R2 3.719 tok) |
| Groq qwen3.8-27b (cap900) | R1 429, R2 Δ0 terima C1–C5 cacat mean/variance, R3+retry 429 | r*-groq-qwen.txt+meta + first-meta (R2 2.276 tok) |
| OpenRouter ultra free (cap6k) | R1 Δ0 terpotong penentu, R2 terima C1–C4 Δ0 cacat Q_DA 0,35, R3 pertama kosong cap + retry Δ0 cacat definisi/rentang | r*-openrouter-ultra.txt+meta + r3-first (9.388+4.283+7.348+5.880=26.899) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN sampah, bobot nol | omniroute-horde-* (3.737 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN Δ0, MPU/OOB/Δ−0,01..−0,03 karangan gugur | nvidia-ultra550-* (10.295 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN Δ0, slip E B-bulat + floor ±0,01 gugur | nvidia-supervl120-* (11.887 tok) |
| NVIDIA Lightning 30B (cap16k max) | JALAN Δ0, slip K/E persen-fraksi gugur | nvidia-lightning30-* (12.240 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0 eksak; server dimatikan port mati terverifikasi | openhands-* (22.467+12.829=35.296 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 eksak | minimax-* (token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel47.py, run_omni47.py, run_openhands47.py,
run_minimax47.py (salinan panel46, DeepSeek cap14k semua ronde).
Token DeepSeek tercatat panel47: inti 98.555 + OpenHands
35.296 = 133.851; kumulatif 7.751.080 + 133.851 = 7.884.931
+ tak tercatat (MiniMax + lama).
