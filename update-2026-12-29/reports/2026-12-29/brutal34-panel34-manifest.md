# Manifest bukti anggota panel34 — 30 Des 2026

Semua file di folder ini (`panel34-raw/`). Baseline panel33:
g 0,561, p(sesi) 0,94, K 15,75%, U 0,67% + fakta brutal34.
Anonim, tanpa nama/token/key (org-id diganti ANON), tanpa PoC.

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap R1 14k) | JALAN R1+R2+R3 Δ0 | prompt-r1/r2/r3, r*-deepseek.txt+meta (8.196+6.425 tok est.; R3 usage kosong tak tercatat) |
| Gemini gemini-3-flash-preview | JALAN R1 Δ0; R2+R3 429 kuota | r1-gemini.txt+meta (4.613 tok); r2/r3-gemini 0B + meta 429 |
| Groq gpt-oss-120b | R1 429 TPD dua kali nol suara; R2 jalan cacat; R3 429 | r1-groq-gptoss{,-first}.meta 429; r2-groq-gptoss.txt+meta (1.876); r3 meta 429 |
| Groq qwen3.8-27b | R1 429 TPD dua kali nol suara; R2 jalan terima; R3 429 | r1-groq-qwen{,-first}.meta 429; r2-groq-qwen.txt+meta (2.075, cap 900); r3 meta 429 |
| OpenRouter ultra free | JALAN R1+R2+R3 Δ0 (penentu R3 gugur) | r*-openrouter-ultra.txt+meta (4.530+3.066+1.457) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN, nol isi/karangan bobot nol | omniroute-horde-{prompt,answer,raw,meta}* + retry ringkas (2.394+334 tok; pertama 38 char, retry tak menjawab) |
| NVIDIA Ultra 550B (OmniRoute, cap16k reasoning max) | JALAN Δ0 | nvidia-ultra550-{prompt,answer,raw,meta} (5.968 tok) |
| NVIDIA Super-VL 120B | JALAN Δ0 | nvidia-supervl120-* (5.281 tok) |
| NVIDIA Lightning 30B | JALAN dissent ε gugur; percobaan pertama 0 char (16.000 reasoning habis cap, 18.548 tok), retry keluar | nvidia-lightning30-* (retry 17.056 tok; meta percobaan pertama tertimpa retry, angka dari log runner) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0, server dimatikan (port 8000/18000 mati terverifikasi) | openhands-{prompt,answer,raw,events,meta,server.log} (21.002+3.965=24.967 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 | minimax-{prompt,answer,raw.log,meta} (49 dtk, token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt brutal34 siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt brutal34 siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel inti —
suara harness, bukan model independen. NVIDIA Nano-Omni tidak di
roster panel34 (tidak dijalankan). Runner: run_panel34.py,
run_omni34.py. 9Router+OmniRoute sudah jalan saat panel mulai
(port 20128/20129); tidak dimatikan (bukan milik sesi ini).
