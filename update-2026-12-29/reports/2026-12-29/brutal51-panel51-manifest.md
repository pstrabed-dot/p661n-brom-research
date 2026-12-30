# Manifest anggota panel51
- DeepSeek 9Router hms/deepseek-v4.1-flash-free cap14k reasoning high: R1 200 3277ch 13736tok; R2 200 2255ch 8204tok; R3 kosong 2x (first 62999tok r3-deepseek-first.err + retry 58348tok, reasoning menelan jawaban) = gagal R3 file error.
- Gemini gemini-3-flash-preview thinking high cap8k: R1 429, R2 200 1444ch 3463tok, R3 429.
- Groq openai/gpt-oss-120b cap2,5k: R1 429 TPD, R2 200 1946ch 2534tok, R3 200 kosong cap 3293tok.
- Groq qwen/qwen3.8-27b cap900: R1 429 TPD, R2 200 184ch 1103tok, R3 200 252ch 944tok.
- OpenRouter Ultra->Lightning free cap6k reasoning max: 429 free-models-per-day 3 ronde (r*-openrouter-ultra.err + lightning meta).
- OmniRoute AI Horde aihorde/koboldcpp/Llama-3.2-3B-Instruct: 200 195ch sampah bobot nol 3831tok.
- NVIDIA OmniRoute cap16k reasoning max, katalog-teruji BELUM ada (hanya nvidia-katalog-raw/ parsial) jadi tiga model lama: Ultra550 200 4677ch 6440tok; SuperVL120 200 4419ch 14244tok; Lightning30 200 3680ch 16883tok.
- OpenHands Agent Canvas max3 (model DeepSeek sama, bukan independen): finished 4204ch, prompt45648+completion11661=57309tok, server dimatikan port8000 mati.
- MiniMax Code mcode exec max3 (harness DeepSeek sama): attempt1 exit4 upstream lost 0ch (minimax-*-attempt1.*), retry exit0 4111ch token tak terbaca.
- Qwen web + DeepSeek web: file error, prompt siap parent browser cloud, suara tak dikarang.
Token DeepSeek tercatat: R1 13736+R2 8204+R3 121347+OpenHands 57309=200596; kumulatif 8024175+200596=8224771 + tak tercatat (MiniMax + lama).
