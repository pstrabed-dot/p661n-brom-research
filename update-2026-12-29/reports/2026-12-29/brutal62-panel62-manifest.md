# Manifest anggota panel62 (brutal62 K2 Feb-2025, 30 Des 2026)
- DeepSeek 9Router hms/deepseek-v4.1-flash-free cap14k reasoning high: R1 200 2130ch 7109tok estimated (Δ0 eksak); R2 200 1123ch 7001tok terima C1-C5 (koreksi label rasio gap/U 96,14x vs target/U 97,14x).
- Gemini gemini-3-flash-preview thinking high cap8k: R1+R3 429 quota, meta error.
- Groq openai/gpt-oss-120b cap2,5k: R1 429 TPD, meta error.
- Groq qwen/qwen3.8-27b cap900: R1 429 TPD meta error; R3 verifikasi 200 778ch 666tok, K/E/U+rasio cocok, selip B 0,1405 (benar 0,14025), Δ≠0 tanpa denominator ditolak.
- OpenRouter Ultra->Lightning free cap6k: R1+R3 429 free-models-per-day (r*-openrouter-ultra.err + lightning meta).
- OmniRoute AI Horde aihorde/koboldcpp/Llama-3.2-3B-Instruct cap2000: 200 1590ch sampah bobot nol 2005tok.
- NVIDIA OmniRoute katalog teruji 5 model bergiliran, cap katalog (ultra/laguna2000, nano4000, supervl/lightning8000): Ultra550 200 2402ch 3249tok Δ0 (campur B produk/floor + K salah, C2); SuperVL120 200 2031ch 5710tok Δ0 eksak (label floor terbalik, C2); laguna-xs-2.1 R1 200 4062ch 3768tok dissent p(QMU)->0,30/U->0,603% GUGUR (C1), R2 200 895ch 1755tok tak koheren; nano-omni 200 kosong cap4000 reasoning4000 5749tok; lightning30 200 kosong cap8000 reasoning8000 9748tok. Kosong = file bukti, suara tak dikarang.
- OpenHands Agent Canvas max3 (model DeepSeek sama, bukan independen): finished 2057ch, prompt19430+completion8379=27809tok, Δ0 eksak + batas g=1, server dimatikan port8000 mati terverifikasi.
- MiniMax Code mcode exec max3 (harness DeepSeek sama): attempt1 exit7 step-limit 0ch (file attempt1 tersimpan), attempt2 exit0 2025ch Δ0 eksak, token tak terbaca.
- Qwen web (Berpikir) + DeepSeek web (Pikir Mendalam): file error, prompt siap parent browser cloud, suara tak dikarang.
Token DeepSeek tercatat: R1 7109 + R2 7001 + OpenHands 27809 = 41919; kumulatif 8372878+41919=8414797 + tak tercatat (MiniMax 2 attempt + tak tercatat lama). Lainnya: Groq-qwen R3 666; Groq-gptoss/Gemini/OpenRouter 0 (429); Horde 2005; NVIDIA Ultra 3249, SuperVL 5710, laguna 3768+1755, nano 5749, lightning 9748.
