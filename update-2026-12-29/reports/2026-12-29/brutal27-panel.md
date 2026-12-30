# Brutal27 — Panel debat R1+R2+R3 atas 2 sudut brutal27 — 30 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli, tanpa
payload/PoC. Bahan: `brutal27-da1-dispatcher.md`,
`brutal27-lk-dump.md`. Jangkar panel26: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], B|DA1 27% [14–38] (=0,40×sesi0,90×
0,85×0,90=27,54→judgment floor 27), B 15,15% [5,04–27,74],
K 15,19% [5,05–27,96 joint], S_pre 0,20 Q_pre 0,40 S_DA 0,09
Q_DA 0,36, E 0,495% [0,164–0,923], L 0,13% [0,02–0,40],
R 0,03% [0–0,15], U 0,65% [mekanis 0,214–1,349 bersyarat R
titik; envelope longgar 0,1–2,0]. Transkrip `panel27-raw/`
(prompt-r1/r2/r3, keluaran+meta ter-anonimkan org-id diganti
ANON, `run_panel27.py`). Materi ke panel hanya teknis anonim
unit brick, tanpa nama/token. Prompt hemat: fakta ringkas,
batas keluaran 450/350/300 kata, cap DeepSeek 10k→12k,
Gemini 8k, Groq-gptoss 8k, Groq-qwen 4,5k/2,5k/6k-low,
OpenRouter 6k; DeepSeek/Gemini high, Groq medium (qwen
retry low).

Peserta: DeepSeek `hms/deepseek-v4.1-flash-free` via 9Router
127.0.0.1:20128 high (R1 kosong cap10k→retry cap14k keluar,
R2+R3 keluar), Gemini `gemini-3-flash-preview`
thinkingLevel=high (R1+R2 keluar, R3 429 kuota), Groq
`openai/gpt-oss-120b` medium 8k (R1 keluar, R2 429 TPD
habis 2x retry), Groq `qwen/qwen3.8-27b` (R1 429 OTPM →
cap2,5k kosong reasoning habis → 429 TPD; R2 429 OTPM),
OpenRouter ultra→lightning 429 free-models-per-day.
Suara hidup: R1 tiga, R2 dua, R3 DeepSeek.

Token DeepSeek (100M sekali pakai, usage estimated): R1
retry 23.654 + R2 5.995 + R3 6.962 = **36.611 tercatat
panel ini**; kumulatif 6.782.867+36.611 = **6.819.478**
+ tak tercatat (R1 pertama kosong cap10k usage kosong,
reasoning 49.203 char; + tak tercatat lama panel19/20/23/24).
TIDAK hemat vs panel26 (22.364): cap10k kekecilan untuk
reasoning high R1 → kosong + retry 14k usage estimated
meledak (completion 20.582). Pelajaran: cap DeepSeek R1
jangan di bawah 12k. Lainnya: Gemini R1 4.131 + R2 3.594;
Groq-gptoss R1 5.158; Qwen kosong 3.913; OpenRouter nol.

Definisi dikunci sama panel26: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer); B=g×B|DA1;
B|DA1=p(QMU)×p(sesi)×p(kontrol|lolos)×p(build), titik =
judgment floor produk, rentang judgment skala jangkar;
K=1-(1-A)(1-B); E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R). SLA berbayar di luar U. Ekor recovery
tak-terkuantifikasi di luar titik/rentang/envelope, jangan
dijumlah ke L. Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**p(sesi) 0,90 → 0,93 [0,85–0,99] (adopsi sebagian usul
bedah 0,95); B|DA1 27% → 28% [14–39]; B 15,71%
[5,04–28,47]; K 15,19% → 15,75% [5,05–28,68 joint]
Δ+0,56pp; E 0,513% [0,164–0,946]; L 0,13% [0,02–0,40]
Δ0; U 0,65% → 0,67% [mekanis 0,214–1,372 bersyarat R
titik; envelope longgar 0,1–2,0] Δ+0,02pp; A/g/R/S/Q Δ0.**
Alasan: (1) Dispatcher/devctrl DA1 tuntas + init_dram bukan
syarat + ram_test 0/0 anti-latch menutup penentu sisa
panel24 (audit dispatcher) — naik nyata. Tapi sesi 0,90
lama sudah mengkredit nol-gerbang-auth/state + size0 lolos
+ cache-on nol caller (panel24), jadi 0,95 penuh =
hitung dobel konfirmasi; brutal27 juga menambah kabar
buruk baru: latch permanen pasca-error, hang pra-registry,
short-read stack tak dinolkan. Latch terhindar urutan sah
dari kode (0/0 return 0, lewati init_dram/sram/life_cycle),
jadi bukan penalti titik besar, tapi sisa transport/
init-platform-brick/D-cache warisan belum uji perangkat —
mengklaim sisa itu hanya 5% (0,95) tak berdasar. 0,93 =
kredit penutupan sebagian. Build sudah faktor sendiri
0,90, tak dihitung dobel di sesi. (2) LK dump oracle
(seccfg/preloader/expdb utuh) = diagnosis, bukan tuas:
misc/GPT mentah tertutup, nol bypass argumen, nol tulis
locked — L_slot/ota/unlock tak disentuh, L Δ0 sepakat
semua suara R1. Nilai dump = penentu diagnosis bila LK
fastboot tercapai, bukan probabilitas. Angka tetap
judgment terstruktur panel-panel lama, bukan posterior
terukur.

## R1

- DeepSeek: sesi 0,93 [0,85–0,99], produk 28,458 judgment
  28 tapi B/K dari produk (B 15,965 K 16,007 U 0,680),
  L Δ0. **Campur judgment+produk gugur** (C2), sesi diterima.
- Gemini: sesi 0,93 [0,80–0,98], judgment 28 konsisten
  (B 15,71 K 15,75 E 0,513 U 0,672), L Δ0. Rentang
  B|DA1 [13,46–43,48] + envelope 2,2 **gugur** (C3).
- Groq-gptoss: sesi 0,95 penuh, B|DA1 29,07 B 16,31
  K 16,35 U 0,69, L Δ0. **Salah baca latch gugur** (C1):
  latch hanya sesudah handler return status error
  0xCxxxxxxx, bukan sesudah handler pertama; ram_test 0/0
  return 0 tak melatch. Penentu daftar-nilai-maks +
  label terbukti/dugaan-nya karangan.
- Groq-qwen 429/kosong, OpenRouter 429: nol suara.

Koreksi C1–C4 (diverifikasi balik ke 2 laporan + panel24):
C1 latch gptoss di atas; koreksi ini melemahkan alasan
menahan sesi, tapi fakta latch-hanya-error sudah di bahan
R1 — bukan basis baru untuk naik sesudah R1.
C2 titik judgment floor konsisten gaya lama: sesi 0,93 →
produk 28,458 → B|DA1 28, B 15,708, K 15,750, E 0,513,
U 0,672. Sesi 0,95 → produk 29,07 → judgment 29,
B 16,269, K 16,311, E 0,531, U 0,690.
C3 rentang judgment skala jangkar [14–38]×sesi/0,90,
bukan propagasi ekstrem p(QMU)×sesi: sesi 0,93 →
[14,47–39,27] → [14–39]; B = g-rentang×itu [5,04–28,47],
K joint [5,05–28,68], E [0,164–0,946], U mekanis
[0,214–1,372], envelope tetap [0,1–2,0].
C4 usul koordinator sesi 0,93 (alasan vonis di atas).

## R2

- DeepSeek terima C1–C4 penuh, sesi 0,93, angka final =
  usul koordinator.
- Gemini terima C1–C3 tapi pindah sesi 0,95 (B|DA1 29,
  K 16,311, U 0,690). **Ditolak koordinator**: alasan C1
  bukan basis baru (sudah di bahan R1 saat ia memilih
  0,93); rentang B/K/E-nya memakai g titik bukan rentang
  joint ([8,41–22,44] dst gugur), penentu latensi
  pra-handshake karangan. Dissent dicatat: bila sisa
  transport/init/D-cache ternyata ≤5%, titik sesi 0,95
  dengan K 16,31/U 0,69 adalah cabang sahnya.
- Groq gptoss+qwen 429 TPD/OTPM, OpenRouter 429: nol
  suara R2 (gptoss tak sempat membela 0,95; koreksi latch
  berdiri dari teks laporan).

## R3

- DeepSeek terima sintesis sesi 0,93, tolak 0,95 alasan
  sama koordinator. Tiga cacat aritmetika yang diajukan
  **ditolak koordinator**: rentang B [5,04–28,47] =
  g-rentang [0,36–0,73]×[14–39] (bukan g titik 0,561);
  K melebihi B karena komponen A; U 0,672 = rumus
  1-(1-E)(1-L)(1-R) eksak, bukan jumlah E+L+R=0,673.
  Satu koreksi sah dari cek ulang: U mekanis atas
  1,372 (bukan 1,373 pembulatan E) — dipakai di sintesis.
- Gemini 429 kuota R3: dissent 0,95 tak teruji R3,
  tercatat apa adanya.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  **p(sesi) 0,93 [0,85–0,99]**, **B|DA1 28% [14–39]**
  (produk 28,458), B 15,71% [5,04–28,47],
  **K 15,75% [5,05–28,68 joint]**, S_pre 0,20 S_DA 0,09
  Q_pre 0,40 Q_DA 0,36, E 0,513% [0,164–0,946],
  **L 0,13% [0,02–0,40]**, **R 0,03% [0–0,15]**,
  **U 0,67% [mekanis 0,214–1,372 bersyarat R titik;
  envelope longgar 0,1–2,0]**. Jangan kutip presisi;
  rentang K joint, U mekanis, envelope U beda status,
  bukan CI bersama. Cabang dissent Gemini/gptoss/bedah:
  sesi 0,95 → K 16,31%, U 0,69%.
- Yang tertutup offline run ini: dispatcher/devctrl DA1
  tuntas (registry, latch, syarat sesi persis, init_dram
  bukan syarat, cache/MMU permanen) dan peta oracle LK
  dump (seccfg bisa, misc/GPT mentah tidak, nol bypass).
  Keduanya jangan dibedah ulang tanpa bahan baru.
- Yang bergerak: hanya p(sesi) +0,03 dan turunannya
  (ΔK +0,56pp, ΔU +0,02pp). Yang diam: A/g/QMU/kontrol/
  build/S/Q/L/R. Gerbang hidup tetap g (signer DA1),
  QMU discard-vs-stop, capture R, transport/init-brick
  sisa sesi, ekor recovery/OTG di luar L.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar yang sudah terjadi — tahap gagal +
  identitas DA + capture ada/tidak (bit g+R termurah;
  DA teridentifikasi 0x7024 ⇒ g=0, K≈A≈0,05%, U≈0,16%;
  capture utuh+SLA PASS seunit ⇒ R hidup biner);
  (2) uji donor segenerasi satu paket: QMU tulis gap/ROM
  done vs stop + urutan sesi ram_test 0/0→boot_to
  (p(QMU)+sisa p(sesi) transport/init/D-cache, donor
  bukan unit brick); (3) bila LK fastboot unit tercapai:
  getvar snapshot + dump seccfg/preloader/expdb sebagai
  oracle diagnosis (state lock/slot/hash), baca murni
  dulu jangan probe tulis; (4) observasi recovery nyata
  log boot mode 2/otg enabled (ekor OTG saja).
- Pelajaran panel: 2 dari 3 suara R1 sesi 0,93; dissenter
  0,95 cacat baca latch (gptoss) dan pindah tanpa basis
  baru (Gemini R2) — koreksi definisi/basis yang memutus,
  bukan rata-rata. Groq TPD/OTPM + Gemini/OpenRouter
  kuota tetap pengikat; cap DeepSeek R1 <12k = kosong+
  retry mahal. Token DeepSeek tercatat 36.611,
  kumulatif 6.819.478 + tak tercatat.
