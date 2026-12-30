# Manifest bukti anggota panel39 — 30 Des 2026

Semua file di folder ini (`panel39-raw/`). Baseline panel38:
K 14,07%, U 0,62% + fakta brutal39-ledger-audit/platform.
Anonim, tanpa nama/token/key (org-id + id OpenHands diganti
ANON, terverifikasi grep bersih), tanpa PoC. Gagal = file
error/meta. 9Router 20128 + OmniRoute 20129 sudah jalan saat
panel mulai (terverifikasi /models), tidak dimatikan.
OpenHands dinyalakan terbatas (max_iter 3) lalu dimatikan,
port 8000/18000 mati terverifikasi sesudahnya. Groq R2/R3
di-retry sekali sesudah jendela TPD (meta 429 pertama
disimpan `*-first.meta.json`).

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap R1 14k, R2/R3 9k) | JALAN R1+R2+R3 Δ0 eksak (R3 keberatan definisi 0,85/0,90 + rentang mek R titik = definisi terkunci) | prompt-r1/r2/r3, r*-deepseek.txt+meta (9.203+4.149+6.783=20.135 tok est.) |
| Gemini gemini-3-flash-preview | R1+R2+R3 429 kuota, nol suara | r*-gemini.txt+meta |
| Groq gpt-oss-120b (cap2,5k) | R1 429 TPD, R2 Δ0 (label Tolak C1, isi sepakat; retry), R3 verifikasi Δ0 terpotong cap (retry) | r*-groq-gptoss.txt+meta + first-meta (3.284+3.182=6.466) |
| Groq qwen3.8-27b (cap900) | R1 429 TPD, R2 terima C1-C5 slip digit terpotong, R3 verifikasi terpotong slip K sendiri (retry) | r*-groq-qwen.txt+meta + first-meta (2.107+1.606=3.713) |
| OpenRouter ultra free (cap6k) | R1 Δ0 (stok DA1 karangan), R2 terima C1-C5, R3 terima Δ0 (stok DA1 "fakta baru" karangan) | r*-openrouter-ultra.txt+meta (5.285+3.555+1.804=10.644) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN label saja 15 char, nol vonis bobot nol | omniroute-horde-* (2.051 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN Δ0, usul g/L tanpa basis + glitch karangan gugur | nvidia-ultra550-* (5.838 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN Δ0 eksak, U slip pembulatan | nvidia-supervl120-* (11.401 tok) |
| NVIDIA Lightning 30B (cap16k max) | KOSONG cap reasoning 16k habis, nol suara | nvidia-lightning30-* (18.183 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0 eksak; server dimatikan port mati terverifikasi | openhands-* (20.180+14.749=34.929 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 eksak, tekanan tanpa basis gugur | minimax-* (token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel39.py, run_omni39.py, run_openhands39.py,
run_minimax39.py (salinan panel38, cap sama).
Token DeepSeek tercatat panel39: inti 20.135 + OpenHands
34.929 = 55.064; kumulatif 7.278.054+55.064 = 7.333.118
+ tak tercatat (MiniMax + lama).
