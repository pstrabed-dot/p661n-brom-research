# Manifest anggota panel61 (brutal61 emulasi handler, 30 Des 2026)
- DeepSeek 9Router hms/deepseek-v4.1-flash-free cap14k reasoning high: R1 200 2765ch 6782tok estimated (Δ0, salah cabang residual HW→DA/B, dikoreksi C2); R2 200 1020ch 3979tok terima C1-C6.
- Gemini gemini-3-flash-preview thinking high cap8k: R1+R3 429 quota, meta error.
- Groq openai/gpt-oss-120b cap2,5k: R1 429 TPD, meta error.
- Groq qwen/qwen3.8-27b cap900: R1 429 TPD 3 attempt (attempt1/2 meta tersimpan); R3 verifikasi 200 1016ch 714tok, aritmetika koordinator cocok persis, Δ≠0 tanpa denominator ditolak.
- OpenRouter Ultra->Lightning free cap6k: R1+R3 429 free-models-per-day (r*-openrouter-ultra.err + lightning meta).
- OmniRoute AI Horde aihorde/koboldcpp/Llama-3.2-3B-Instruct cap2000: 200 1214ch sampah bobot nol 2175tok.
- NVIDIA OmniRoute katalog teruji 5 model bergiliran, cap katalog (ultra/laguna2000, nano4000, supervl/lightning8000): Ultra550 200 2720ch 3427tok Δ0 (klaim NAK HW tak terbukti, C3); SuperVL120 200 2487ch 6501tok Δ0 eksak (salah salin D, C4) — prompt pendek panel61 membuat supervl/nano yang di panel52 kosong kini menjawab; laguna-xs-2.1 R1 200 2183ch 2917tok dissent A→0,12/U→0,78 GUGUR (C1), R2 200 1201ch 1640tok tak koheren (A 0,12 tapi U baseline); nano-omni 200 498ch 3251tok Δ0 eksak; lightning30 200 3540ch 8889tok Δ0 (salah label B|DA1, C4).
- OpenHands Agent Canvas max3 (model DeepSeek sama, bukan independen): finished 2236ch, prompt19669+completion4358=24027tok, server dimatikan port8000 mati terverifikasi.
- MiniMax Code mcode exec max3 (harness DeepSeek sama): exit0 2458ch Δ0 eksak, token tak terbaca.
- Qwen web (Berpikir) + DeepSeek web (Pikir Mendalam): file error, prompt siap parent browser cloud, suara tak dikarang.
Token DeepSeek tercatat: R1 6782 + R2 3979 + OpenHands 24027 = 34788; kumulatif 8338090+34788=8372878 + tak tercatat (MiniMax + tak tercatat lama). Lainnya: Groq-qwen R3 714; Groq-gptoss/Gemini/OpenRouter 0 (429); Horde 2175; NVIDIA Ultra 3427, SuperVL 6501, laguna 2917+1640, nano 3251, lightning 8889.
