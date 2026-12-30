# Manifest bukti anggota panel42 — 30 Des 2026

Semua file di folder ini (`panel42-raw/`). Baseline panel41:
K 14,07%, U 0,62%, p(sesi) 0,94 + fakta brutal42-ufs-init
(daun UFS terbatas, LU-configure maks4x, query 55dtk) +
brutal42-platform (nol material baru). Anonim, tanpa
nama/token/key (org-id + UUID + nilai api_key diganti ANON,
grep bersih), tanpa PoC. Gagal = file error/meta. 9Router
20128 + OmniRoute 20129 sudah jalan saat panel mulai
(terverifikasi /models), tidak dimatikan; OpenHands terbatas
(max_iter 3) lalu dimatikan, port 8000/18000 mati
terverifikasi. Groq R3 retry sekali tetap 429 (meta pertama
`*-first.meta.json`). DeepSeek R2 percobaan pertama kosong
cap9k (usage kosong, `r2-deepseek-first.err`), retry cap14k
keluar — token percobaan pertama tak tercatat.

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap R1 14k, R2/R3 9k+retry14k) | JALAN R1+R2+R3 Δ0 eksak, terima C1–C5 | prompt-r1/r2/r3, r*-deepseek.txt+meta (10.498+6.925+6.463=23.886 tok est. + R2-first tak tercatat) |
| Gemini gemini-3-flash-preview | R1+R2+R3 429 kuota, nol suara | r*-gemini.txt+meta |
| Groq gpt-oss-120b (cap2,5k) | R1 429, R2 Δ0 substansi (tolak label C1/C5, karangan Δ anggota gugur), R3 429+retry 429 | r*-groq-gptoss.txt+meta + first-meta (R2 3.564) |
| Groq qwen3.8-27b (cap900) | R1 429, R2 terima C1–C5 Δ0 slip B/K, R3 429+retry 429 | r*-groq-qwen.txt+meta + first-meta (R2 1.999) |
| OpenRouter ultra free (cap6k) | R1 Δ0, R2 tolak C1–C3 karangan Δ0 substansi, R3 tolak Δ0 salah hitung gugur (produk 0,250815, B tak-terfloor, persen/fraksi) | r*-openrouter-ultra.txt+meta (5.711+2.734+1.768=10.213) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN sampah persen/fraksi+delay karangan, bobot nol | omniroute-horde-* (2.847 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN Δ0, cacat gerbang-baru/probe-UFS/penentu gugur | nvidia-ultra550-* (6.291 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN Δ0, slip B bulat + penahan UFS basi gugur bagian itu | nvidia-supervl120-* (13.833 tok) |
| NVIDIA Lightning 30B (cap16k max) | JALAN Δ0, penentu=daftar komponen gugur | nvidia-lightning30-* (10.056 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0 eksak; server dimatikan port mati terverifikasi | openhands-* (22.955+7.638=30.593 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 eksak, urutan penentu dibalik gugur | minimax-* (token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel42.py, run_omni42.py, run_openhands42.py,
run_minimax42.py (salinan panel41, cap sama).
Token DeepSeek tercatat panel42: inti 23.886 + OpenHands
30.593 = 54.479; kumulatif 7.450.539+54.479 = 7.505.018
+ tak tercatat (R2-first kosong + MiniMax + lama).
