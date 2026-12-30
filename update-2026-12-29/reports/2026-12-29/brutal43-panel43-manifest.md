# Manifest bukti anggota panel43 — 30 Des 2026

Semua file di folder ini (`panel43-raw/`). Baseline panel42:
K 14,07%, U 0,62%, p(sesi) 0,94 + fakta brutal43-ufs-configure
(configure LU pra-SLA tanpa validasi, pemicu transient, lock
atribut4, maks4 tulis, koreksi inferensi sesi lampau) +
brutal43-platform (nol material baru). Anonim, tanpa
nama/token/key (org-id + UUID + nilai api_key diganti ANON,
grep bersih), tanpa PoC. Gagal = file error/meta. 9Router
20128 + OmniRoute 20129 sudah jalan saat panel mulai
(terverifikasi /models), tidak dimatikan (runtime restart di
tengah panel mematikan keduanya sesaat; keduanya hidup lagi
terverifikasi /models sebelum MiniMax/OpenHands/R2/R3);
OpenHands terbatas (max_iter 3) lalu dimatikan, port
8000/18000 mati terverifikasi. Groq R3 retry sekali tetap 429
(meta pertama `*-first.meta.json`). MiniMax percobaan pertama
terputus restart runtime tanpa jawaban (token tak tercatat),
diulang sesudah router hidup.

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap R1 14k, R2/R3 9k) | JALAN R1+R2+R3 Δ0 eksak, terima C1–C5 | prompt-r1/r2/r3, r*-deepseek.txt+meta (11.442+6.289+5.611=23.342 tok est.) |
| Gemini gemini-3-flash-preview | R1+R2+R3 429 kuota, nol suara | r*-gemini.txt+meta |
| Groq gpt-oss-120b (cap2,5k) | R1 429, R2 Δ0 substansi (tolak label C2/C3, tabel per anggota karangan gugur), R3 429+retry 429 | r*-groq-gptoss.txt+meta + first-meta (R2 3.276) |
| Groq qwen3.8-27b (cap900) | R1 429, R2 terima C1–C5 Δ0 slip floor/U, R3 429+retry 429 | r*-groq-qwen.txt+meta + first-meta (R2 2.113) |
| OpenRouter ultra free (cap6k) | R1 Δ0 (L-split + lock→L karangan), R2 terima Δ0 slip B/K digit hilang, R3 tolak Δ0 salah hitung persen/fraksi gugur (produk 0,250545, B tak-terfloor) | r*-openrouter-ultra.txt+meta (6.697+4.080+2.060=12.837) |
| OmniRoute AI Horde Llama-3.2-3B | GAGAL 503, nol suara | omniroute-horde-* (0 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN Δ0, cacat penentu live/boot-arg/log + lock→Q_DA gugur | nvidia-ultra550-* (9.390 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN Δ0, pemetaan layout luar-S/Q + undo=gagal sesi campur | nvidia-supervl120-* (11.773 tok) |
| NVIDIA Lightning 30B (cap16k max) | JALAN Δ0, pemetaan sesi→L/R layout→E undo→B sampah gugur | nvidia-lightning30-* (10.051 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0 eksak, urutan penentu dibalik gugur; server dimatikan port mati terverifikasi | openhands-* (21.614+10.057=31.671 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 eksak (percobaan pertama terputus restart, diulang) | minimax-* (token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + qwen-web-prompt.txt |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + deepseek-web-prompt.txt |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel43.py, run_omni43.py, run_openhands43.py,
run_minimax43.py (salinan panel42, cap sama).
Token DeepSeek tercatat panel43: inti 23.342 + OpenHands
31.671 = 55.013; kumulatif 7.505.018+55.013 = 7.560.031
+ tak tercatat (MiniMax dua percobaan + lama).
