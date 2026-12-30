# Katalog NVIDIA OmniRoute — teruji nyata (30 Des 2026)

Sumber katalog: `GET http://127.0.0.1:20129/v1/models` — total 415 model, provider `nvidia` tepat **28**. Server sudah hidup, tidak perlu start ulang. Key tidak dicatat/diungkap; tes anonim, tanpa data pribadi/perangkat.

## Metode
- Tes chat nyata satu-satu ke `POST /v1/chat/completions`, urutan model besar/reasoning dulu, lalu non-chat.
- Prompt sama untuk semua (teknis publik, unit anonim): brick MediaTek, USB hanya preloader PID 0x2000 bukan BROM 0x0003, bootloader locked, SLA tidak tersedia; minta (1) kenapa preloader != BROM untuk DA tanpa auth, (2) bukti log pembeda, (3) satu jalur riset software sah + syarat bukti, maks 180 kata, akhiri `KESIMPULAN:`.
- Cap awal `max_tokens=2000`, temperature 0.2, timeout 180 dtk (chat) / 60 dtk (non-chat). Gagal 429/5xx/timeout/content-kosong di-retry 1x.
- Dua model yang kepotong reasoning di cap 2000 di-retest `max_tokens=8000` (lightning, super-vl) — attempt tambahan tersimpan di file raw masing-masing.
- File per model: `nvidia-katalog-raw/<model dengan / diganti __>.json` (prompt, semua attempt, raw response/error, latency, usage). Ringkasan mesin: `nvidia-katalog-raw/_summary.json`.

## Hasil ringkas: 5/28 JALAN chat
- Chat/reasoning di katalog: 14 → **5 jalan**, 9 gagal (5 timeout, 4 end-of-life 410).
- Non-chat: 14 → 0 jalan chat (5 embed, 4 flux image, 1 rerank, 2 ASR, 2 TTS) — sesuai kategori, bukan kerusakan.

## Tabel semua 28 (urutan tes = prioritas besar/reasoning dulu)

| # | Model | Kategori | Status | HTTP | Latency attempt terakhir | Content | Completion/reasoning token | Alasan gagal / catatan |
|---|---|---|---|---|---|---|---|---|
| 1 | `nvidia/nvidia/nemotron-3-ultra-550b-a55b` | chat | **JALAN** | 200 | 3.3 dtk (attempt 1) | 1802 char | 679/91 | Tercepat+terlengkap; tapi ada klaim ngawur (preloader dummy, ekstrak auth file) — audit wajib |
| 2 | `nvidia/moonshotai/kimi-k3.1-pro-max` | chat | **GAGAL** | None | 180.1 dtk (attempt 2) | 0 char | -/- | Timeout 180 dtk x2 attempt — tidak ada respons; gagal praktis untuk panel (belum bukti mati permanen) |
| 3 | `nvidia/moonshotai/kimi-k3.1-pro-high` | chat | **GAGAL** | None | 180.1 dtk (attempt 2) | 0 char | -/- | Timeout 180 dtk x2 attempt — tidak ada respons; gagal praktis untuk panel (belum bukti mati permanen) |
| 4 | `nvidia/moonshotai/kimi-k3.1-pro` | chat | **GAGAL** | None | 180.1 dtk (attempt 2) | 0 char | -/- | Timeout 180 dtk x2 attempt — tidak ada respons; gagal praktis untuk panel (belum bukti mati permanen) |
| 5 | `nvidia/moonshotai/kimi-k3.1-pro-low` | chat | **GAGAL** | None | 180.1 dtk (attempt 2) | 0 char | -/- | Timeout 180 dtk x2 attempt — tidak ada respons; gagal praktis untuk panel (belum bukti mati permanen) |
| 6 | `nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b` | chat | **JALAN** | 200 | 35.1 dtk (attempt 2) | 1172 char | 2288/1949 | Cap 2000 kepotong (finish=length); retest 8000 tuntas 35,1 dtk, jawaban paling rapi/aman |
| 7 | `nvidia/stepfun-ai/step-5-preview` | chat | **GAGAL** | None | 180.1 dtk (attempt 2) | 0 char | -/- | Timeout 180 dtk x2 attempt — tidak ada respons; gagal praktis untuk panel (belum bukti mati permanen) |
| 8 | `nvidia/google/gemma-4-31b-it` | chat | **GAGAL** | 410 | 0.3 dtk (attempt 1) | 0 char | -/- | HTTP 410 end-of-life 2026-11-24T09:00:00Z — model sudah dimatikan upstream, bukan soal cap/prompt |
| 9 | `nvidia/meta/muse-glimmer-30b` | chat | **GAGAL** | 410 | 0.3 dtk (attempt 1) | 0 char | -/- | HTTP 410 end-of-life 2026-11-24T09:00:00Z — model sudah dimatikan upstream, bukan soal cap/prompt |
| 10 | `nvidia/nvidia/nemotron-3.5-lightning-30b-a3b` | chat | **JALAN** | 200 | 122.0 dtk (attempt 3) | 1470 char | 5757/5393 | Cap 2000 content kosong (reasoning habis); retest 8000 jalan 122 dtk, 5393 reasoning token, isi banyak salah arah boot — mahal+lambat |
| 11 | `nvidia/nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` | chat | **JALAN** | 200 | 38.6 dtk (attempt 1) | 1063 char | 1978/1670 | Tuntas cap 2000 tapi ngarang baris log + saran SP generik |
| 12 | `nvidia/google/diffusiongemma-26b-a4b-it` | chat | **GAGAL** | 410 | 0.4 dtk (attempt 1) | 0 char | -/- | HTTP 410 end-of-life 2026-11-12T09:00:00Z — model sudah dimatikan upstream, bukan soal cap/prompt |
| 13 | `nvidia/openai/gpt-oss-20b` | chat | **GAGAL** | 410 | 0.2 dtk (attempt 1) | 0 char | -/- | HTTP 410 end-of-life 2026-11-18T08:00:00Z — model sudah dimatikan upstream, bukan soal cap/prompt |
| 14 | `nvidia/poolside/laguna-xs-2.1` | chat | **JALAN** | 200 | 10.8 dtk (attempt 1) | 1112 char | 371/0 | Tanpa reasoning token, 10,8 dtk, generik tapi struktur lengkap |
| 15 | `nvidia/nv-embedqa-e5-v5` | non-chat | **GAGAL** | 404 | 0.3 dtk (attempt 1) | 0 char | -/- | HTTP 404 di /v1/chat/completions — model non-chat (embed/rerank/ASR/TTS), tidak melayani chat |
| 16 | `nvidia/nemotron-3.5-embed-8b` | non-chat | **GAGAL** | 404 | 0.2 dtk (attempt 1) | 0 char | -/- | HTTP 404 di /v1/chat/completions — model non-chat (embed/rerank/ASR/TTS), tidak melayani chat |
| 17 | `nvidia/nemotron-3.5-embed-1b` | non-chat | **GAGAL** | 404 | 0.4 dtk (attempt 1) | 0 char | -/- | HTTP 404 di /v1/chat/completions — model non-chat (embed/rerank/ASR/TTS), tidak melayani chat |
| 18 | `nvidia/nemotron-3-embed-1b` | non-chat | **GAGAL** | 404 | 0.5 dtk (attempt 1) | 0 char | -/- | HTTP 404 di /v1/chat/completions — model non-chat (embed/rerank/ASR/TTS), tidak melayani chat |
| 19 | `nvidia/llama-nemotron-embed-1b-v2` | non-chat | **GAGAL** | 404 | 0.2 dtk (attempt 1) | 0 char | -/- | HTTP 404 di /v1/chat/completions — model non-chat (embed/rerank/ASR/TTS), tidak melayani chat |
| 20 | `nvidia/black-forest-labs/flux.1-dev` | non-chat | **GAGAL** | 400 | 0.0 dtk (attempt 1) | 0 char | -/- | HTTP 400 image-generation — bukan model chat, endpoint /v1/images/generations |
| 21 | `nvidia/black-forest-labs/flux.1-schnell` | non-chat | **GAGAL** | 400 | 0.0 dtk (attempt 1) | 0 char | -/- | HTTP 400 image-generation — bukan model chat, endpoint /v1/images/generations |
| 22 | `nvidia/black-forest-labs/flux.1-kontext-dev` | non-chat | **GAGAL** | 400 | 0.0 dtk (attempt 1) | 0 char | -/- | HTTP 400 image-generation — bukan model chat, endpoint /v1/images/generations |
| 23 | `nvidia/black-forest-labs/flux.2-klein-4b` | non-chat | **GAGAL** | 400 | 0.0 dtk (attempt 1) | 0 char | -/- | HTTP 400 image-generation — bukan model chat, endpoint /v1/images/generations |
| 24 | `nvidia/nv-rerankqa-mistral-4b-v3` | non-chat | **GAGAL** | 404 | 0.2 dtk (attempt 1) | 0 char | -/- | HTTP 404 di /v1/chat/completions — model non-chat (embed/rerank/ASR/TTS), tidak melayani chat |
| 25 | `nvidia/parakeet-ctc-1.1b-asr` | non-chat | **GAGAL** | 404 | 0.3 dtk (attempt 1) | 0 char | -/- | HTTP 404 di /v1/chat/completions — model non-chat (embed/rerank/ASR/TTS), tidak melayani chat |
| 26 | `nvidia/openai/whisper-large-v3` | non-chat | **GAGAL** | 404 | 0.4 dtk (attempt 1) | 0 char | -/- | HTTP 404 di /v1/chat/completions — model non-chat (embed/rerank/ASR/TTS), tidak melayani chat |
| 27 | `nvidia/fastpitch` | non-chat | **GAGAL** | 404 | 0.3 dtk (attempt 1) | 0 char | -/- | HTTP 404 di /v1/chat/completions — model non-chat (embed/rerank/ASR/TTS), tidak melayani chat |
| 28 | `nvidia/tacotron2` | non-chat | **GAGAL** | 404 | 0.3 dtk (attempt 1) | 0 char | -/- | HTTP 404 di /v1/chat/completions — model non-chat (embed/rerank/ASR/TTS), tidak melayani chat |

## Urutan pakai panel bergiliran putaran berikutnya
Hanya 5 yang terbukti jalan chat. Rotasi disarankan (besar dulu, selingi cepat, yang mahal terakhir):
1. `nvidia/nvidia/nemotron-3-ultra-550b-a55b` — 550B, 3,3 dtk, cap 2000 cukup. Pemimpin panel; tetap audit klaim teknisnya.
2. `nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b` — 120B, wajib cap >=8000 (reasoning +-1950 token), 35 dtk. Jawaban tes paling bersih.
3. `nvidia/poolside/laguna-xs-2.1` — cepat 10,8 dtk tanpa reasoning token, cap 2000 cukup; cocok suara pembanding murah.
4. `nvidia/nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` — 38,6 dtk cap 2000 nyaris habis (1978/2000), pakai cap 4000+; waspada log karangan.
5. `nvidia/nvidia/nemotron-3.5-lightning-30b-a3b` — cadangan terakhir: wajib cap 8000, 122 dtk, reasoning boros, kualitas tes terlemah.

Jangan masukkan ke rotasi chat: kimi-k3.1-pro (base/low/high/max) + step-5-preview (timeout 180 dtk x2 semua — coba lagi hanya bila ada bukti upstream pulih, tes 1 model dulu jangan 5 sekaligus); gemma-4-31b-it, muse-glimmer-30b, diffusiongemma-26b-a4b-it, gpt-oss-20b (410 end-of-life Nov 2026, mati permanen); 14 non-chat (embed/flux/rerank/ASR/TTS — hanya untuk endpoint masing-masing, belum dites di luar chat).

## Catatan kualitas (bukti reasoning != benar)
- Semua 5 yang jalan menjawab 3 poin + KESIMPULAN kecuali super-vl cap-2000 yang kepotong (tuntas di retest).
- Ultra & lightning & nano menyelipkan mekanisme/log yang tidak terbukti (preloader dummy, urutan handover terbalik, baris log karangan). Panel NVIDIA = suara tambahan untuk diaudit terhadap bedah kode/log nyata, bukan vonis.
- Cap adalah penentu: model reasoning NVIDIA bisa menghabiskan 2000 token sebelum content keluar (lightning kosong total, super-vl kepotong, nano 1978/2000). Standar panel: ultra/laguna 2000, nano 4000, super-vl/lightning 8000.

## Batas
- Satu prompt, satu hari: timeout kimi/step bisa jadi gangguan upstream sesaat; statusnya 'gagal pada tes ini', bukan vonis permanen. 410 end-of-life sebaliknya permanen menurut pesan upstream.
- Non-chat hanya dites lewat chat (sesuai tugas); kemampuan embed/image/ASR/TTS di endpoint aslinya tidak dinilai.
