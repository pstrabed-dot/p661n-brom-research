# Manifest bukti anggota panel33 — 30 Des 2026

Semua file di folder ini (`panel33-raw/`). Baseline panel32:
g 0,561, p(sesi) 0,94, K 15,75%, U 0,67% + fakta brutal33.
Anonim, tanpa nama/token/key (org-id diganti ANON), tanpa PoC.

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap R1 14k) | JALAN R1+R2+R3 Δ0 | prompt-r1/r2/r3, r*-deepseek.txt+meta (7.230+4.335+7.270 tok est.) |
| Gemini gemini-3-flash-preview | GAGAL 429 kuota 3 ronde | r*-gemini.txt 0B + meta 429. Nol suara. |
| Groq gpt-oss-120b | JALAN R1 dissent gugur, R2/R3 cacat | r*-groq-gptoss.txt+meta (4.381+2.135+1.679); 429 TPD + tunggu, meta-first tersimpan |
| Groq qwen3.8-27b | JALAN R1+R2 Δ0, R3 cacat | r*-groq-qwen.txt+meta (2.821+2.078+1.515); cap diturunkan 900 (OTPM) |
| OpenRouter ultra/lightning free | R1 429, R2+R3 ultra JALAN | r1-openrouter-*.err/meta; r2/r3-openrouter-ultra.txt+meta (3.561+5.142) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN, karangan gugur bobot nol | omniroute-horde-{prompt,answer,raw,meta}* + retry ringkas (1.976+873 tok; pertama 19 char) |
| NVIDIA Ultra 550B (OmniRoute, cap16k reasoning max) | JALAN titik Δ0, rentang/p(sesi) gugur | nvidia-ultra550-{prompt,answer,raw,meta} (8.145 tok) |
| NVIDIA Super-VL 120B | JALAN Δ0 | nvidia-supervl120-* (9.039 tok) |
| NVIDIA Lightning 30B | JALAN Δ0, penentu gugur | nvidia-lightning30-* (10.085 tok) |
| NVIDIA Nano-Omni 30B | TIDAK DIJALANKAN (gagal lama panel32) | nvidia-nanoomni30-error.md, nol token |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN Δ0, server dimatikan (port 8000 mati) | openhands-{prompt,answer,raw,meta,server.log} (22.225+7.865=30.090 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN Δ0 | minimax-{prompt,answer,raw.log,meta} (77 dtk, token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt brutal33 siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt brutal33 siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel inti —
suara harness, bukan model independen. Runner: run_panel33.py,
run_omni33.py.
