# Manifest bukti anggota panel41 — 30 Des 2026

Semua file di folder ini (`panel41-raw/`). Baseline panel40:
K 14,07%, U 0,62%, p(sesi) 0,94 + fakta brutal41-bootarg
(boot-arg acuan {magic,1,3} bit1=1) + brutal41-platform
(nol material baru). Anonim, tanpa nama/token/key (org-id +
UUID + nilai api_key diganti ANON, grep bersih), tanpa PoC.
Gagal = file error/meta. 9Router 20128 + OmniRoute 20129
sudah jalan saat panel mulai (terverifikasi /models), tidak
dimatikan; OpenHands terbatas (max_iter 3) lalu dimatikan,
port 8000/18000 mati terverifikasi. Groq R3-gptoss retry
sekali tetap 429 (meta pertama `*-first.meta.json`).

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap R1 14k, R2/R3 9k) | JALAN R1+R2+R3 Δ0 eksak, terima C1–C5 | prompt-r1/r2/r3, r*-deepseek.txt+meta (8.355+21.134+4.770=34.259 tok est.) |
| Gemini gemini-3-flash-preview | R1+R2+R3 429 kuota, nol suara | r*-gemini.txt+meta |
| Groq gpt-oss-120b (cap2,5k) | R1 429 TPD, R2 Δ0 substansi (label Tolak C1/C4/C5 isi sepakat), R3 429 + retry 429 | r*-groq-gptoss.txt+meta + first-meta (R2 3.131) |
| Groq qwen3.8-27b (cap900) | R1 429 TPD, R2 karangan DQMA gugur, R3 terima Δ0 slip A | r*-groq-qwen.txt+meta (1.773+839=2.612) |
| OpenRouter ultra free (cap6k) | R1+R2 Δ0 terima C1–C5, R3 tolak Δ0 salah hitung gugur (B tak-terfloor, E tanpa Q, persen/fraksi) | r*-openrouter-ultra.txt+meta (3.930+4.404+1.536=9.870) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN menolak menjawab, nol vonis bobot nol | omniroute-horde-* (1.782 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN Δ0, cacat g-di-p(sesi)/QMU biner/U bebas-R gugur | nvidia-ultra550-* (4.869 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN Δ0 eksak | nvidia-supervl120-* (9.957 tok) |
| NVIDIA Lightning 30B (cap16k max) | KOSONG cap reasoning 16k habis, nol suara | nvidia-lightning30-* (17.891 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0 eksak; server dimatikan port mati terverifikasi | openhands-* (19.948+11.610=31.558 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 eksak, urutan penentu biaya ordinal gugur | minimax-* (token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel41.py, run_omni41.py, run_openhands41.py,
run_minimax41.py (salinan panel40, cap sama).
Token DeepSeek tercatat panel41: inti 34.259 + OpenHands
31.558 = 65.817; kumulatif 7.384.722+65.817 = 7.450.539
+ tak tercatat (MiniMax + lama).
