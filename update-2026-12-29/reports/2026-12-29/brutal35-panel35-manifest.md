# Manifest bukti anggota panel35 — 30 Des 2026

Semua file di folder ini (`panel35-raw/`). Baseline panel34:
K 15,75%, U 0,67%, p(QMU) 0,40, g 0,561, p(sesi) 0,94 +
fakta brutal35 QMU/platform. Anonim, tanpa nama/token/key
(org-id diganti ANON), tanpa PoC. Gagal = file error/meta.

| Anggota | Status | Bukti |
|---|---|---|
| DeepSeek API hms via 9Router (cap R1 14k, R2/R3 9k di runner; usage estimated R1 completion 19.091 di atas cap) | JALAN R1+R2+R3; R1 0,36 r-method, R2 terima C1-C3/C5 dissent rentang, R3 verifikasi eksak terima sintesis | prompt-r1/r2/r3, r*-deepseek.txt+meta (22.272+10.234+7.641=40.147 tok est.) |
| Gemini gemini-3-flash-preview | GAGAL 429 kuota R1+R2+R3 nol suara | r*-gemini.txt 0B + meta 429 |
| Groq gpt-oss-120b (cap2,5k) | R1 kosong reasoning menelan cap; R2 429 TPD; R3 jalan cacat persen/fraksi | r*-groq-gptoss.txt+meta (4.156+0+3.104) |
| Groq qwen3.8-27b (cap900) | R1 jalan arah terbalik 0,45 terpotong; R2 429 TPD; R3 jalan cacat persen/fraksi terpotong | r*-groq-qwen.txt+meta (2.592+0+1.598) |
| OpenRouter ultra free (cap6k) | R1 kosong reasoning menelan cap; R2 terima C1-C3/C5 dissent rentang; R3 terima sintesis cacat endpoint persen | r*-openrouter-ultra.txt+meta (7.852+7.023+3.767) |
| OmniRoute AI Horde Llama-3.2-3B | JALAN nol isi (penolakan generik) bobot nol | omniroute-horde-{prompt,answer,raw,meta} (1.733 tok) |
| NVIDIA Ultra 550B (OmniRoute cap16k reasoning max) | JALAN 0,30 cabut-penuh, cacat floor/rentang/envelope/penentu | nvidia-ultra550-* (9.097 tok) |
| NVIDIA Super-VL 120B (cap16k max) | JALAN 0,36 haircut tanpa basis, rentang atas propagasi | nvidia-supervl120-* (17.251 tok) |
| NVIDIA Lightning 30B (cap16k max) | JALAN 0,20 metode kali gugur, terpotong cap | nvidia-lightning30-* (17.853 tok) |
| OpenHands 1.60.0 (DeepSeek, max_iter 3) | JALAN 0,35 debit-setengah; percobaan pertama 422 workspace, retry 201 finished; server dimatikan port 8000/18000 mati terverifikasi | openhands-{prompt,answer,raw,events,meta,server.log,first-422,meta-first} (19.953+15.276=35.229 tok) |
| MiniMax Code 0.9.3 (DeepSeek, max-steps 3) | JALAN 0,314 metode tepi | minimax-{prompt,answer,raw.log,meta} (84 dtk, token tak terbaca) |
| Qwen web Berpikir | GAGAL belum jalan, tunggu browser parent | qwen-web-error.md + prompt brutal35 siap kirim |
| DeepSeek web Pikir Mendalam | GAGAL belum jalan, tunggu browser parent | deepseek-web-error.md + prompt brutal35 siap kirim |

Independensi: OpenHands+MiniMax bermodel DeepSeek sama panel
inti — suara harness, bukan model independen. Runner:
run_panel35.py, run_omni35.py, run_openhands35.py,
run_minimax35.py. 9Router (20128) + OmniRoute (20129) sudah
jalan saat panel mulai; tidak dimatikan (bukan milik sesi
ini). OpenHands dinyalakan terbatas lalu dimatikan.
