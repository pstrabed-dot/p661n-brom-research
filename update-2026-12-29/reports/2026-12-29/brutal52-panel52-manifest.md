# Manifest anggota panel52 (brutal52-59, 30 Des 2026)
- DeepSeek 9Router hms/deepseek-v4.1-flash-free cap14k reasoning high: first kosong reasoning130056ch usage kosong (r1-deepseek-first.err), retry terputus runtime restart token tak tercatat (restart-recovery.md), rerun R1 200 4061ch 51575tok estimated (cap14k tak menahan reasoning stream); R2 200 1635ch 9277tok. R3 tidak dijalankan DeepSeek (hemat; verifikasi Groq-qwen+Decimal koordinator).
- Gemini gemini-3-flash-preview thinking high cap8k: R1/R2/R3 429 quota, file meta error.
- Groq openai/gpt-oss-120b cap2,5k: R1 429 TPD; R2 200 981ch 3424tok (label terima/tolak terbalik + menerapkan B-kebutuhan sebagai capaian = cacat gugur); R3 200 kosong cap 2936tok.
- Groq qwen/qwen3.8-27b cap900: R1 200 2505ch kepotong cap 4670tok; R2 200 155ch terima C1-C6 1032tok; R3 200 1420ch kepotong cap 1404tok (selip aritmetika K sendiri, Decimal koordinator yang berdiri).
- OpenRouter Ultra->Lightning free cap6k reasoning max: 429 free-models-per-day R1/R2/R3 (r*-openrouter-ultra.err + lightning meta).
- OmniRoute AI Horde aihorde/koboldcpp/Llama-3.2-3B-Instruct cap2000: 200 1586ch sampah bobot nol 4281tok.
- NVIDIA OmniRoute katalog teruji 5 model jalan, cap sesuai nvidia-katalog-teruji.md (ultra/laguna2000, nano4000, supervl/lightning8000): Ultra550 200 3886ch kepotong cap2000 6169tok; SuperVL120 kosong 2x cap8000 reasoning8000 (attempt1 reasoning max + rerun tanpa effort, meta/raw tersimpan); laguna-xs-2.1 200 4393ch 6162tok; nano-omni kosong cap4000 reasoning4000; lightning30 kosong cap8000 reasoning8000. Kosong = file error bukti, suara tak dikarang.
- OpenHands Agent Canvas max3 (model DeepSeek sama, bukan independen): finished 5254ch, prompt26408+completion26059=52467tok, server dimatikan port8000 mati terverifikasi.
- MiniMax Code mcode exec max3 (harness DeepSeek sama): exit0 5608ch token tak terbaca.
- Qwen web (Berpikir) + DeepSeek web (Pikir Mendalam): file error, prompt siap parent browser cloud, suara tak dikarang.
- Runtime restart di tengah R1/omni: checkpoint restart-recovery.md; 9Router+OmniRoute dinyalakan ulang localhost, anggota selesai tidak diulang.
Token DeepSeek tercatat: R1 51575 + R2 9277 + OpenHands 52467 = 113319; kumulatif 8224771+113319=8338090 + tak tercatat (first kosong, retry terputus restart, MiniMax, + tak tercatat lama). Lainnya: Groq-gptoss 6360; Groq-qwen 7106; Gemini/OpenRouter 0 (429); Horde 4281; NVIDIA Ultra 6169, SuperVL 24338 (2 attempt), laguna 6162, nano 8168, lightning 12167.
