# Manifest bukti anggota panel44 — 30 Des 2026

Semua file di folder ini (`panel44-raw/`). Baseline panel42:
K 14,07%, U 0,62%, p(sesi) 0,94 + fakta brutal44-daun-init
(reset-key PWRAP 9 poll tak berujung pasca-WDT, timer di bawah
WDT, PMIC-init/EMI dilewati +8=3) + brutal44-platform (nol
material baru). Panel43 belum final (raw ada, tidak dipakai;
token panel43 tidak dihitung di sini). Anonim, tanpa
nama/token/key (org-id + UUID + nilai api_key diganti ANON,
grep bersih di luar runner), tanpa PoC. Gagal = file error/meta.
Layanan restart di tengah R1 sesudah DeepSeek keluar;
9Router 20128 + OmniRoute 20129 dinyalakan ulang resep
TOOLS.md, tidak dimatikan sesudahnya; OpenHands terbatas
(max_iter 3) lalu dimatikan, port 8000/18000 mati
terverifikasi. OpenRouter R1 pertama kosong cap6k
(`r1-openrouter-ultra-first.meta.json`), retry keluar.
Groq qwen R1 retry + R3 retry (meta pertama `*-first`);
Groq gpt-oss R3 retry tetap 429.

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap14k semua ronde) | JALAN R1+R2+R3 Δ0, terima C1–C5, verifikasi eksak R3 | prompt-r1/r2/r3, r*-deepseek.txt+meta (12.363+13.160+4.333=29.856 tok est.) |
| Gemini gemini-3-flash-preview | R1 429, R2 Δ0 alasan mekanisme+rumus gugur, R3 429 | r*-gemini.txt+meta (R2 3.605 tok) |
| Groq gpt-oss-120b (cap2,5k) | R1+R2+R3+retry 429 TPD, nol suara | r*-groq-gptoss.txt+meta + first-meta |
| Groq qwen3.8-27b (cap900) | R1+retry 429, R2 429, R3 429 lalu retry Δ0 verifikasi | r*-groq-qwen.txt+meta + first-meta (R3 1.124 tok) |
| OpenRouter ultra free (cap6k) | R1 Δ0 cacat C1, R2 terima C1–C5 Δ0, R3 verifikasi Δ0 | r*-openrouter-ultra.txt+meta + first-meta (8.772+8.682+6.598+2.968=27.020) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN sampah parafrase, bobot nol | omniroute-horde-* (3.166 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN Δ0, penentu EDL/JTAG + label bucket gugur | nvidia-ultra550-* (7.988 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN Δ0, penentu JTAG/UART + frekuensi karangan gugur | nvidia-supervl120-* (12.190 tok) |
| NVIDIA Lightning 30B (cap16k max) | JALAN Δ0, R=0 + persen/fraksi + penentu komponen gugur | nvidia-lightning30-* (15.382 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0 eksak; server dimatikan port mati terverifikasi | openhands-* (21.575+13.025=34.600 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 eksak | minimax-* (token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel44.py, run_omni44.py, run_openhands44.py,
run_minimax44.py (salinan panel42, DeepSeek cap14k semua ronde).
Token DeepSeek tercatat panel44: inti 29.856 + OpenHands
34.600 = 64.456; kumulatif 7.505.018+64.456 = 7.569.474
+ tak tercatat (MiniMax + lama; panel43 belum final tak dihitung).
