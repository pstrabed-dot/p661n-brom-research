# Manifest bukti anggota panel46 — 30 Des 2026

Semua file di folder ini (`panel46-raw/`). Baseline panel43=44=45:
K 14,07%, U 0,62%, p(sesi) 0,94, Q_DA 0,36 + fakta brutal46-rpmb
(clear-WP RPMB tiap sesi counter terbakar maks3+3, host pra-SLA
nol RPMB, WP terbuka persisten). Anonim, tanpa nama/token/key
(org-id + UUID + nilai api_key diganti ANON, grep bersih di luar
runner), tanpa PoC. Gagal = file error/meta. 9Router 20128 +
OmniRoute 20129 sudah jalan saat mulai (terverifikasi /models),
tidak dimatikan; OpenHands terbatas (max_iter 3) lalu dimatikan,
port 8000 mati terverifikasi. OpenRouter R1 pertama kosong cap6k
(reasoning 6000, `r1-openrouter-ultra-first.*`), retry terpotong
357 char sesudah A/g Δ0 — bukan suara penuh. Groq R3+retry tetap
429 (meta pertama `*-first`).

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap14k semua ronde) | JALAN R1+R2+R3 Δ0, terima C1–C5, verifikasi eksak R3 | prompt-r1/r2/r3, r*-deepseek.txt+meta (12.449+11.475+7.232=31.156 tok est.) |
| Gemini gemini-3-flash-preview | R1/R2/R3 429, nol suara | r*-gemini.txt+meta (0 tok) |
| Groq gpt-oss-120b (cap2,5k) | R1 429, R2 Δ0 label Tolak C4 isi Δ0, R3+retry 429 | r*-groq-gptoss.txt+meta + first-meta (R2 3.818 tok) |
| Groq qwen3.8-27b (cap900) | R1 429, R2 Δ0 terima C1–C5, R3+retry 429 | r*-groq-qwen.txt+meta + first-meta (R2 2.030 tok) |
| OpenRouter ultra free (cap6k) | R1 kosong+retry terpotong A/g Δ0, R2 terima C1–C5 Δ0, R3 verifikasi Δ0 | r*-openrouter-ultra.txt+meta + first (9.059+9.059+7.270+4.218=29.606) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN sampah parafrase prompt, bobot nol | omniroute-horde-* (3.432 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN Δ0, definisi p(sesi)/kondisional/counter-configure + rentang Q_DA + penentu karangan gugur | nvidia-ultra550-* (11.332 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN Δ0, slip E B-bulat + penentu donor gugur | nvidia-supervl120-* (12.910 tok) |
| NVIDIA Lightning 30B (cap16k max) | JALAN Δ0, definisi g/p(QMU)/R + penentu daftar gugur | nvidia-lightning30-* (10.623 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0 eksak; server dimatikan port mati terverifikasi | openhands-* (24.323+11.258=35.581 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 eksak, sensitivitas Q_DA 0,40 bukan vonis | minimax-* (token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel46.py, run_omni46.py, run_openhands46.py,
run_minimax46.py (salinan panel45, DeepSeek cap14k semua ronde).
Token DeepSeek tercatat panel46: inti 31.156 + OpenHands
35.581 = 66.737; kumulatif 7.684.343 + 66.737 = 7.751.080
+ tak tercatat (MiniMax + lama).
