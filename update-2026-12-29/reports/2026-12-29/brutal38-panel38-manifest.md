# Manifest bukti anggota panel38 — 30 Des 2026

Semua file di folder ini (`panel38-raw/`). Baseline panel37:
K 14,07%, U 0,62% + fakta brutal38-seccfg/platform. Anonim,
tanpa nama/token/key (org-id + id OpenHands diganti ANON),
tanpa PoC. Gagal = file error/meta. 9Router 20128 +
OmniRoute 20129 sudah jalan saat panel mulai (terverifikasi
/models), tidak dimatikan. OpenHands dinyalakan terbatas
(max_iter 3) lalu dimatikan, port 8000/18000 mati
terverifikasi sesudahnya.

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap R1 14k, R2/R3 9k) | JALAN R1+R2+R3 Δ0 eksak (R3 keberatan rentang B\|DA1/U = definisi terkunci, bukan mismatch) | prompt-r1/r2/r3, r*-deepseek.txt+meta (9.897+5.142+8.021=23.060 tok est.) |
| Gemini gemini-3-flash-preview | R1+R2+R3 429 kuota, nol suara | r*-gemini.txt+meta |
| Groq gpt-oss-120b (cap2,5k) | R1 429 TPD, R2 Δ0 (label Tolak C1-C3, alasan sepakat), R3 kosong cap reasoning | r*-groq-gptoss.txt+meta (2.006+3.116=5.122) |
| Groq qwen3.8-27b (cap900) | R1 terpotong arah negatif/nol, R2 terima C1-C5, R3 terima Δ0 (slip digit) | r*-groq-qwen.txt+meta (2.808+1.817+1.401=6.026) |
| OpenRouter ultra free (cap6k) | R1 dissent L/R turun karangan, R2 cabut dissent terima C1-C5, R3 terima Δ0 (B tanpa floor salah) | r*-openrouter-ultra.txt+meta (5.453+3.815+1.608=10.876) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN gema fakta terpotong, nol vonis bobot nol | omniroute-horde-* (2.500 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN Δ0, usul dump raw pra-LK spekulasi gugur | nvidia-ultra550-* (10.788 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN Δ0, U salah digit, ekor terpotong | nvidia-supervl120-* (11.554 tok) |
| NVIDIA Lightning 30B (cap16k max) | JALAN dissent g naik/p(QMU) turun karangan, rentang tak dipropagasi | nvidia-lightning30-* (17.417 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0 eksak; server dimatikan port mati terverifikasi | openhands-* (20.084+11.760=31.844 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 eksak, urutan dump keliru sebagian | minimax-* (token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel38.py, run_omni38.py, run_openhands38.py,
run_minimax38.py (salinan panel37, cap sama).
Token DeepSeek tercatat panel38: inti 23.060 + OpenHands
31.844 = 54.904; kumulatif 7.223.150+54.904 = 7.278.054
+ tak tercatat (MiniMax + lama).
