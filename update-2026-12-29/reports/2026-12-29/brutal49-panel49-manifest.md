# Manifest anggota panel49 — bukti per anggota (gagal = file error/meta)

Cap: DeepSeek 14k semua ronde, Gemini 8k, Groq-gptoss 2,5k, Groq-qwen 900,
OpenRouter 6k, NVIDIA cap16k reasoning max, Horde 2k, OpenHands/MiniMax max3.
Key tidak dicatat; org id dianonimkan (grep org_ = 0 sesudah scrub).

| Anggota | Bukti | Hasil |
|---|---|---|
| DeepSeek 9Router hms | r1/r2/r3-deepseek.txt+meta | R1 Δ0, R2 terima C1–C5 Δ0, R3 verifikasi eksak Δ0 |
| Gemini | r1/r2/r3-gemini.meta (429) | kuota 429 tiga ronde, nol suara |
| Groq GPT-OSS | r1/r2-groq-gptoss.meta 429; r3-groq-gptoss.txt | R1/R2 429 TPD; R3 terpotong cap 195 char, nol vonis |
| Groq Qwen | r1 429 meta; r2-groq-qwen.txt; r3 429 meta | R2 terima C1–C5 Δ0 (label A/p(QMU) tertukar + latency/retry karangan gugur, terpotong cap); R1/R3 429 |
| OpenRouter Ultra→Lightning | r1/r2/r3-openrouter-ultra.err + lightning meta 429 | free-models-per-day 429 tiga ronde, nol suara |
| OmniRoute AI Horde | omniroute-horde-answer/meta/raw | sampah parafrase bobot nol |
| NVIDIA Ultra 550 | nvidia-ultra550-answer/meta/raw | Δ0 (slip B produk, g=0 + log channel=0 karangan gugur) |
| NVIDIA Super-VL 120 | nvidia-supervl120-answer/meta/raw | Δ0 (slip E B-bulat, label pasangan muddled gugur) |
| NVIDIA Lightning 30 | nvidia-lightning30-answer/meta/raw | Δ kondisional karangan (g turun, p(sesi) 0,92–0,93, floor26 0,9915) gugur C1/C2 |
| OpenHands max3 | openhands-answer/meta/events/raw/server.log | Δ0 (slip E B-bulat; harness DeepSeek sama, bukan independen); server dimatikan, port 8000 mati terverifikasi |
| MiniMax Code max3 | minimax-answer/meta/raw.log | Δ0 eksak (harness DeepSeek sama) |
| Qwen web Berpikir | qwen-web-error.md + qwen-web-prompt.txt | BELUM jawab, menunggu browser cloud parent |
| DeepSeek web Pikir Mendalam | deepseek-web-error.md + deepseek-web-prompt.txt | BELUM jawab, menunggu browser cloud parent |

Token DeepSeek tercatat panel ini 67.146 (inti 33.010 + OpenHands 34.136),
kumulatif 8.024.175 + tak tercatat (MiniMax token tidak terbaca).
