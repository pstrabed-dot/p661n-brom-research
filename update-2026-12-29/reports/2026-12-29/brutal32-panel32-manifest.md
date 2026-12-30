# Manifest bukti anggota panel32 — 30 Des 2026

Perintah pemilik riset: pakai semua AI sebanyak-banyaknya, wajib bukti file per
anggota baru, gagal = file error + alasan, jangan skip diam-diam.
Semua file di folder ini (`panel32-raw/`) kecuali disebut lain.
Baseline suara baru: p(sesi) 0,94, K 15,75%, U 0,67% (panel31;
brutal31 sudah tercermin) + fakta baru brutal32, kecuali suara
NVIDIA ultra/supervl + AI Horde yang memakai baseline lama p(sesi)
0,93 (prompt mereka dibuat sebelum panel31 final — Δ0 mereka tetap
dibaca terhadap baseline itu). Unit brick anonim, tanpa nama/token/
key di prompt, tanpa PoC/flash/sentuh HP/login baru/beli.

## Anggota baru

| Anggota | Status | Bukti file |
|---|---|---|
| Qwen web (Berpikir) | **GAGAL — belum jalan** | `qwen-web-error.md` (alasan + prompt siap kirim). Browser cloud login hanya sesi utama; pekerja latar tak punya browser cloud. Bukan suara panel. |
| DeepSeek web (Pikir Mendalam) | **GAGAL — belum jalan** | `deepseek-web-error.md` (alasan + prompt siap kirim). Sama: menunggu sesi browser utama. Bukan suara panel. |
| OmniRoute AI Horde Llama-3.2-3B | **JALAN, Δ0** (bobot rendah, model 3B) | `omniroute-prompt.txt`, `omniroute-answer.txt`, `omniroute-raw.json`, ringkas `omniroute-nvidia-ringkas.md`. Usage 652+234 token. Cacat di ringkas: rumus K ditulis dari B\|DA1 bukan B, "missing gap none" terlalu kuat. |
| NVIDIA Nemotron Ultra 550B | **JALAN, Δ0** | `nvidia-ultra550-prompt.txt`, `nvidia-ultra550-answer.txt`, `nvidia-ultra550-meta.json` (1616+1401 tok, 5,9 dtk), `nvidia-ultra550-raw.json`; verifikasi `nvidia-sweep.md` §4-5. Baseline prompt 0,93. |
| NVIDIA Nemotron Super-VL 120B | **JALAN, Δ0** | `nvidia-supervl120-prompt.txt`, `nvidia-supervl120-answer.txt`, `nvidia-supervl120-meta.json` (1616+7246 tok, reasoning 6650, 87 dtk), `nvidia-supervl120-raw.json`; verifikasi `nvidia-sweep.md` §4-5. Baseline prompt 0,93. |
| NVIDIA Nemotron Lightning 30B | **JALAN, Δ0** (dijalankan run ini; sebelumnya baru uji chat di sweep) | `nvidia-lightning30-prompt.txt`, `nvidia-lightning30-answer.txt`, `nvidia-lightning30-meta.json` (1303+8558 tok, reasoning 7289, 93,2 dtk), `nvidia-lightning30-raw.json`. Baseline 0,94. |
| NVIDIA Nemotron Nano-Omni 30B | **GAGAL — teks kosong 2x** | `nvidia-nanoomni30-error.md` + prompt/raw/meta dua percobaan (`nvidia-nanoomni30-{prompt,raw,meta}*`, `*-retry*`), answer 0 B. Cap 16k habis reasoning (max lalu low), ±34,6k token terbakar, tidak retry ketiga. |
| OpenHands Agent Canvas 1.60.0 | **JALAN, Δ0** (dijalankan run ini) | `openhands-prompt.txt` (= `prompt-agent-team.txt`), `openhands-answer.txt`, `openhands-meta.json`, `openhands-raw.json`, `openhands-server.log`. Profil default→9router-deepseek, model openai/hms/deepseek-v4.1-flash-free, max_iterations 3, prompt 15.187 + completion 2.338 tok (reasoning 1.560). Server dimatikan sesudah tugas (port 8000 mati terverifikasi). |
| MiniMax Code 0.9.3 | **JALAN, dissent Δ negatif — GUGUR premis** (dijalankan run ini) | `minimax-prompt.txt`, `minimax-answer.txt`, `minimax-meta.json`, `minimax-raw.log`. `mcode exec` lightweight, max-steps 3, 74 dtk, exit 0; token tidak terbaca dari output. Provider 9router, model terpilih hms/deepseek-v4.1-flash-free. |

Catatan independensi: OpenHands + MiniMax Code sama-sama bermodel
DeepSeek V4.1 Flash (via 9Router) — harness beda, model sama dengan
suara DeepSeek API panel inti. Hitung sebagai suara harness tambahan,
bukan model independen baru.

## Panel inti (API, dijalankan koordinator)

| Anggota | Status | Bukti file |
|---|---|---|
| DeepSeek API (hms/deepseek-v4.1-flash-free) | **JALAN R1+R2** | `prompt-r1.txt`, `r1-deepseek.txt` + `r1-deepseek.meta.json` (7882 tok est., retry; percobaan pertama kosong `r1-deepseek-first.err`), `prompt-r2.txt`, `r2-deepseek.txt` + `r2-deepseek.meta.json` (5589 tok est.). |
| Gemini (gemini-3-flash-preview) | **R1 GAGAL 429 kuota, R2 JALAN** | `r1-gemini.txt` (0 B) + `r1-gemini.meta.json` (429 RESOURCE_EXHAUSTED), `r2-gemini.txt` + `r2-gemini.meta.json` (3357 tok). |
| Groq gpt-oss-120b | **R1 JALAN, R2 GAGAL 429** | `r1-groq-gptoss.txt` + meta (5510 tok), `r2-groq-gptoss.txt` (0 B) + meta (429 TPD). |
| Groq qwen3.8-27b | **R1 JALAN, R2 GAGAL 429** | `r1-groq-qwen.txt` + meta (3513 tok), `r2-groq-qwen.txt` (0 B) + meta (429). |
| OpenRouter (ultra/lightning free) | **GAGAL 429 dua ronde** | `r1-openrouter-ultra.err`, `r1-openrouter-lightning.txt` (0 B) + meta, `r2-openrouter-lightning.txt` (0 B) + meta, `r2-openrouter-ultra.err` — free-models-per-day habis. Nol suara. |

Runner panel inti: `run_panel32.py`. Status NVIDIA awal:
`nvidia-status.md` (sebelum provider nvidia terpasang di OmniRoute;
sesudahnya sweep jalan, lihat `nvidia-sweep.md`).

## Verifikasi suara baru run ini (OpenHands, MiniMax, Lightning)

- **OpenHands Δ0: SAH.** Tabel lengkap A/g/p(sesi)/B|DA1/B/K/E/L/R/U
  Δ0, alasan massa benar (inferensi tak bermassa ditutup ≠ transfer
  massa; brutal31 sudah di baseline). Yang gugur: (b) "ekor recovery
  bisa lebih besar, patut bermassa" — recovery boleh tulis dev_type
  sudah lama diketahui, definisi terkunci ekor tak bermassa, tanpa
  basis angka baru; fd warisan/kelas non-blk_file spekulasi tanpa
  massa. (c) penentu cocokkan build/enforcing tidak memutuskan
  faktor 0,85/E (0,85 = kontrol pasca-DA1-lolos, bukan gerbang
  SELinux) — kelas gugur sama dengan penentu supervl di sweep.
- **MiniMax Code dissent: GUGUR premis, bukan dissent substansi.**
  Ia menurunkan p(kontrol|lolos) 0,85→0,60 karena shell/adbd tertutup
  avtab, menghasilkan B|DA1 20%, K 11,26%, U 0,527%. Premis salah:
  p(kontrol|lolos) adalah kontrol sesudah kandidat DA1 lolos signer
  (jalur DA pra-Android, tanpa SELinux shell); cabang adbd-recovery
  yang ditutup brutal32 tidak pernah bermassa di komponen mana pun,
  dan tidak ada dekomposisi 0,85 yang memuat jalur shell — ia sendiri
  mengakui "tanpa dekomposisi, Δ ini spekulatif". Aritmetika internal
  dari 0,60 benar (produk 20,304→floor 20, B 11,22, K 11,26,
  E 0,368, U 0,527) tapi masukan 0,60 karangan. Celah (b)-nya
  (domain terjangkau shell, fd warisan, daemon ioctl) sebagian sudah
  tertutup fakta brutal32 §6 (8 transisi shell nol block + binary
  absen di ramdisk) atau spekulasi tanpa massa. Penentu (c) log
  AVC donor tidak memutuskan p(kontrol|lolos).
- **Lightning 30B Δ0: SAH** tabel + alasan massa. Yang gugur:
  klaim (c) enforcing=0/hash beda ⇒ "U naik ke envelope 2,0% atau
  lebih" — ekor tak bermassa tidak jadi bermassa karena asumsi
  acuan gugur, envelope bukan massa ekor; penentu hash file_contexts
  donor tidak memutuskan keadaan unit. Celah build-beda (b) sudah
  faktor/pengecualian tercatat, bukan massa baru.

## Ringkas

Suara hidup anggota baru: AI Horde 3B Δ0 (bobot rendah), NVIDIA
Ultra/Super-VL/Lightning Δ0, OpenHands Δ0, MiniMax dissent gugur
premis. Gagal dengan file error: Qwen web + DeepSeek web (menunggu
sesi browser utama), Nano-Omni 30B (teks kosong 2x). Panel inti: DeepSeek
R1+R2, Gemini R2, Groq dua model R1; OpenRouter nol suara (429).
Tidak ada suara baru yang menggeser p(sesi) 0,94 / K 15,75% / U 0,67%
dengan basis sah.
