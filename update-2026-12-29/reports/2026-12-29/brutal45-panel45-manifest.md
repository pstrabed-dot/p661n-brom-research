# Manifest bukti anggota panel45 — 30 Des 2026

Semua file di folder ini (`panel45-raw/`). Baseline panel43=panel44:
K 14,07%, U 0,62%, p(sesi) 0,94 + fakta brutal45-platform-init
(peta platform_init tuntas, sink log poll tak berujung tertutup
log mati, clear-WP RPMB persisten) + brutal45-platform (nol
material baru). Anonim, tanpa nama/token/key (org-id + UUID +
nilai api_key diganti ANON, grep bersih di luar runner), tanpa
PoC. Gagal = file error/meta. 9Router 20128 + OmniRoute 20129
sudah jalan saat mulai (terverifikasi /models), tidak dimatikan;
OpenHands terbatas (max_iter 3) lalu dimatikan, port 8000/18000
mati terverifikasi. DeepSeek R1 pertama kosong cap14k
(`r1-deepseek-first.err`, usage tak terbaca), retry keluar.
Groq gpt-oss R3 retry tetap 429 (meta pertama `*-first`).

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap14k semua ronde) | JALAN R1+R2+R3 Δ0, terima C1–C5, verifikasi eksak R3 | prompt-r1/r2/r3, r*-deepseek.txt+meta (9.901+13.348+4.090=27.339 tok est.; R1 pertama kosong tak tercatat) |
| Gemini gemini-3-flash-preview | R1/R2 429, R3 Δ0 verifikasi | r*-gemini.txt+meta (R3 4.093 tok) |
| Groq gpt-oss-120b (cap2,5k) | R1 429, R2 Δ0 label Tolak C5 isi Δ0 terpotong cap, R3+retry 429 | r*-groq-gptoss.txt+meta + first-meta (R2 4.137 tok) |
| Groq qwen3.8-27b (cap900) | R1/R2 429, R3 Δ0 verifikasi | r*-groq-qwen.txt+meta (R3 1.151 tok) |
| OpenRouter ultra free (cap6k) | R1 Δ0 cacat C1, R2 terima C1–C5 Δ0, R3 verifikasi Δ0 | r*-openrouter-ultra.txt+meta (8.774+5.965+3.555=18.294) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN sampah parafrase, bobot nol | omniroute-horde-* (3.382 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN Δ0, definisi R/p(QMU) + envelope-host + slip K/U gugur | nvidia-ultra550-* (12.079 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN Δ0, strap-unit karangan + slip B bulat gugur | nvidia-supervl120-* (9.911 tok) |
| NVIDIA Lightning 30B (cap16k max) | JALAN Δ0, clear-WP→L salah wadah + hitung E/K salah gugur | nvidia-lightning30-* (12.420 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0 eksak; server dimatikan port mati terverifikasi | openhands-* (21.790+10.727=32.517 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 eksak, paparan clear-WP=1 gugur | minimax-* (token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel45.py, run_omni45.py, run_openhands45.py,
run_minimax45.py (salinan panel44, DeepSeek cap14k semua ronde).
Token DeepSeek tercatat panel45: inti 27.339 + OpenHands
32.517 = 59.856; kumulatif benar 7.624.487 (7.505.018 +
panel43 55.013 + panel44 64.456; panel44 belum menghitung
panel43, koreksi) + 59.856 = 7.684.343 + tak tercatat
(MiniMax + DeepSeek R1 pertama kosong + lama).
