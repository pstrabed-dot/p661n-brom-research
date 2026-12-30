# Manifest anggota panel48 — bukti per anggota (gagal = file error/meta)

Cap: DeepSeek 14k semua ronde, Gemini 8k, Groq-gptoss 2,5k, Groq-qwen 900,
OpenRouter 6k, NVIDIA cap16k reasoning max, Horde 2k, OpenHands/MiniMax max3.
Key tidak dicatat; org id dianonimkan (grep org_01 = 0 sesudah scrub).

| Anggota | Bukti | Hasil |
|---|---|---|
| DeepSeek 9Router hms | r1/r2/r3-deepseek.txt+meta | R1 Δ0, R2 terima C1–C5 Δ0, R3 verifikasi eksak Δ0 (jawaban terpotong 916 char, verifikasi utuh) |
| Gemini | r1-gemini.txt; r2/r3-gemini.meta (429) + r3-gemini-first.meta + retry log | R1 dissent p(sesi)−0,01; R2/R3+retry 429 kuota nol suara |
| Groq GPT-OSS | r1/r2-groq-gptoss.meta 429; r3-groq-gptoss.txt | R1/R2 429 TPD; R3 Δ0 (slip E term + label karangan gugur) |
| Groq Qwen | r1-groq-qwen.meta 429; r2-groq-qwen.txt; r3+first meta 429 | R2 terima C1–C5 Δ0; R1/R3+retry 429 |
| OpenRouter Ultra | r1-openrouter-ultra-first.txt/meta + r1 meta (kosong 2x); r2-openrouter-ultra.txt; r3-openrouter-ultra.err + r3-openrouter-lightning.meta 429 | R1 kosong cap 2x; R2 Δ0 titik, rentang karangan gugur; R3 429 |
| OmniRoute AI Horde | omniroute-horde-answer/meta/raw | sampah parafrase bobot nol |
| NVIDIA Ultra 550 | nvidia-ultra550-answer/meta/raw | Δ0 (label panel47 salah tempel gugur) |
| NVIDIA Super-VL 120 | nvidia-supervl120-answer/meta/raw | Δ0 |
| NVIDIA Lightning 30 | nvidia-lightning30-answer/meta/raw | Δ0 (atribusi panel46 8-config karangan gugur) |
| OpenHands max3 | openhands-answer/meta/events/raw/server.log | Δ0 eksak (harness DeepSeek sama, bukan independen); server dimatikan, port 8000 mati terverifikasi |
| MiniMax Code max3 | minimax-answer/meta/raw.log | dissent p(sesi)−0,01 + rentang bawah arbitrer (harness DeepSeek sama) |
| Qwen web Berpikir | qwen-web-error.md + qwen-web-prompt.txt | BELUM jawab, menunggu browser cloud parent |
| DeepSeek web Pikir Mendalam | deepseek-web-error.md + deepseek-web-prompt.txt | BELUM jawab, menunggu browser cloud parent |

Token DeepSeek tercatat panel ini 72.098 (inti 35.220 + OpenHands 36.878),
kumulatif 7.957.029 + tak tercatat (MiniMax token tidak terbaca).
