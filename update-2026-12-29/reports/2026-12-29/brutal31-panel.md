# Brutal31 — Panel debat R1+R2+R3 atas transport DA1 — 30 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim/beli, tanpa
payload/PoC. Bahan: `brutal31-da1-transport.md`,
`brutal30-panel.md`, `brutal30-platform.md` (nol material
baru). Jangkar panel30: A 0,05% [0,01–0,30], g 0,561
[0,36–0,73], p(sesi) 0,93 [0,85–0,99], B|DA1 28% [14–39]
(produk 28,458→floor 28), B 15,71% [5,04–28,47],
K 15,75% [5,05–28,68 joint], S_pre 0,20 Q_pre 0,40
S_DA 0,09 Q_DA 0,36, E 0,513% [0,164–0,946],
L 0,13% [0,02–0,40], R 0,03% [0–0,15],
U 0,67% [mekanis 0,214–1,372 bersyarat R titik;
envelope longgar 0,1–2,0]. Transkrip `panel31-raw/`
(prompt-r1/r2/r3, keluaran+meta ter-anonimkan org-id
diganti ANON, `run_panel31.py`). Materi ke panel hanya
teknis anonim unit brick, tanpa nama/token; R1 fakta
mentah brutal31 tanpa vonis koordinator. Prompt hemat:
batas 450/350/300 kata; cap DeepSeek R1 14k (≥12k),
R2 9k, R3 9k→retry 14k, Gemini 8k, Groq-gptoss 8k
R1 / 2,5k R3 (kosong reasoning) → retry 4k,
Groq-qwen 1,8k→1,1k→900 reasoning_effort=none (TPD/
OTPM), OpenRouter 6k; DeepSeek/Gemini high,
Groq-gptoss medium.

**CATATAN ANGGOTA BARU: Qwen web + DeepSeek web lewat
browser cloud parent BELUM ada jawabannya — menunggu
browser task parent. Suara mereka tidak dikarang di
laporan ini; panel31 di bawah hanya suara API.**

Peserta API: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router 127.0.0.1:20128 high (R1 terpotong 899 char di
tengah tabel → retry format ringkas keluar; R2 keluar;
R3 pertama kosong usage kosong → retry keluar), Gemini
`gemini-3-flash-preview` thinkingLevel=high (R1+R2 429
kuota, R3 keluar), Groq `openai/gpt-oss-120b` medium
(R1 keluar sesudah dua 429 TPD + tunggu; R2 429 TPD;
R3 cap2,5k kosong reasoning 2.498 token → retry cap4k
sesudah 429 keluar), Groq `qwen/qwen3.8-27b` none
(R1 keluar sesudah 429+tunggu, terpotong di U; R2
keluar sesudah tiga 429 cap diturunkan; R3 keluar
sesudah 429 OTPM/TPD cap900, terpotong), OpenRouter
ultra→lightning 429 free-models-per-day semua ronde.
Suara hidup: R1 tiga, R2 dua, R3 empat.

Token DeepSeek (100M sekali pakai, usage estimated):
R1 terpotong 15.185 + R1 retry 9.490 + R2 13.141 +
R3 retry 7.590 = **45.406 tercatat panel ini**;
kumulatif 6.877.316+45.406 = **6.922.722** + tak
tercatat (R3 pertama kosong usage kosong; + tak
tercatat lama panel19/20/23/24/27/28/29/30). Lainnya:
Gemini R3 4.110; Groq-gptoss 4.407+3.222+3.302 =
10.931; Groq-qwen 4.002+1.955+1.621 = 7.578;
OpenRouter nol.

Definisi dikunci sama panel30: A kontrol pra-DA
(TXWIN); g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)0,40×p(sesi)×p(kontrol|lolos)0,85×
p(build)0,90, titik judgment floor produk, rentang
judgment skala jangkar; B=g×B|DA1; K=1-(1-A)(1-B);
E=A·S_pre·Q_pre+B·S_DA·Q_DA; L=L_slot+L_ota+L_unlock;
R replay capture seunit; U=1-(1-E)(1-L)(1-R). SLA
berbayar di luar U. Ekor recovery/OTG
tak-terkuantifikasi di luar titik/rentang/envelope.
Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**p(sesi) 0,93 [0,85–0,99] → 0,94 [0,88–0,98]
(+0,01, rentang menyempit); produk B|DA1
28,458→28,764% (+0,306pp) tapi floor B|DA1 tetap
28% [14–39] Δ0, sehingga B 15,71% Δ0, K 15,75%
[5,05–28,68 joint] Δ0, E 0,513% Δ0, L 0,13% Δ0,
U 0,67% [mekanis 0,214–1,372; envelope 0,1–2,0] Δ0;
A/g/R/S/Q Δ0.** Alasan: (1) sisa transport memang
penahan eksplisit panel27 (0,93 ditahan dari 0,95
sebagian karena transport/init/D-cache belum tuntas)
dan kini transport tertutup deterministik
host-kendali — byte raw `0xC0` pra-sync diketahui,
framing 12B/ack-status per kelas/log type-2/
short-read/probing persis, semua jebakan bisa
dihindari payload penuh + baca paket persis — jadi
melepas +0,01 bukan hitung-dobel konfirmasi.
(2) WDT ±10 detik pra-platform_init mengoreksi
"hang pra-registry mati total": hang/host-lambat/
alloc-gagal pra-registry berakhir reset ke preloader
dan sesi bisa diulang, bukan permanen. Tapi rescue
kondisional rstmode unit tak diketahui dan sesi
ulang butuh jump ulang — bukan sukses per percobaan
otomatis (argumen qwen R1 sebagian sah). (3) Ditahan
dari 0,95: nol-toleransi pasca-WDT-mati (desync/
retry/disconnect permanen sampai power-cycle),
rstmode, dan sisa yang tak disentuh audit —
init platform/storage di keadaan unit brick,
D-cache warisan, perilaku USB host. Rentang p
menyempit dua sisi: lantai 0,85→0,88 transport
tertutup+WDT, atap 0,99→0,98 nol-toleransi/rstmode/
init. Rentang B|DA1 skala [14–39]×0,94/0,93 =
[14,15–39,42] → [14–39] Δ0; floor menyerap seluruh
gerak titik. Angka tetap judgment terstruktur
panel-panel lama, bukan posterior terukur. Platform
publik brutal30 nol material: A/g/L/R tak disentuh
fakta transport.

## R1

- DeepSeek: p(sesi) 0,94, produk 28,764 floor 28,
  B/K/E/U Δ0 — turunan titik eksak satu-satunya.
  Kontribusi: (a)–(d) paling bersih (transport
  host-kendali positif, WDT terbatas rstmode, sisa
  transport belum terkredit panel27, cap init/
  D-cache). Cacat: jawaban pertama terpotong;
  rentang p berubah antar-jawaban ([0,88–0,97] lalu
  [0,86–0,99]), rentang produk dari rentang p saja
  bukan rentang judgment; "≤0,95" judgment.
- Groq-qwen: p(sesi) 0,94 [0,88–0,97] — arah sama.
  Aritmetika **gugur** (C2): produk 28,656 (benar
  28,764), floor 29 (benar 28), B/K/E dari produk
  bukan floor, rentang abaikan rentang g, U
  terpotong; "init_dram di brick" salah label
  (init_dram bukan syarat sesi; tak teruji =
  init platform/storage). Kontribusi sah: WDT
  rescue ≠ naik sukses per percobaan tunggal.
- Groq-gptoss: p(sesi) 0,94 [0,88–0,98] — arah sama.
  Turunan **gugur** (C3): B16,2/K16,2/E0,53/U0,69
  dari produk ±28,8 bukan floor 28; ΔB|DA1 "+0,8"
  salah (produk +0,306pp, floor Δ0); rentang
  produk-saja abaikan g/A/L/R; "rstmode Δ≈−0,02"
  tanpa basis; "init tak teruji ⇒ batas bawah tak
  bisa turun" logika terbalik (menahan atap);
  (c) "0,93 asumsi host ideal" lalu naik karena
  0xC0 diketahui kontradiktif.
- Gemini 429 kuota, OpenRouter 429: nol suara R1.
  Qwen web + DeepSeek web: belum ada jawaban,
  menunggu sesi browser utama.

Koreksi C1–C4 (diverifikasi balik ke brutal31 +
aritmetika): C1 usul koordinator p0,94 [0,88–0,98],
floor/B/K/E/U Δ0, alasan vonis di atas. C2 qwen,
C3 gptoss, C4 DeepSeek rentang — persis butir R1.

## R2

- DeepSeek terima C1–C4 penuh, tabel final persis
  sintesis. Penentunya dirumuskan ulang koordinator
  di sintesis (nol-toleransi/rstmode bukan penentu
  terpisah dari uji donor).
- Groq-qwen terima C1, tolak C2/C3 (kesalahannya
  sendiri diakui), terima C4; tabel final cocok
  titik. Cacat label sisa: rentang produk
  [14,15–39,42] ditempel baris produk (itu skala
  rentang B|DA1), U disebut "serangan", envelope
  saja tanpa mekanis; penentu "verifikasi WDT
  rstmode unit" tak bisa diuji di unit brick tanpa
  sesi — donor yang benar.
- Gemini 429, Groq-gptoss 429 TPD, OpenRouter 429:
  nol suara R2 selain dua di atas.

## R3

- Gemini (kuota pulih) verifikasi aritmetika titik
  eksak penuh, **terima sintesis**, cacat angka
  nihil. Catatan epistemik rstmode sah. Penentu
  donornya sah; "avtab hambatan storage pasca-DA"
  **gugur** (avtab = sisa kondisional shell adbd
  panel30, bukan gerbang DA/storage).
- DeepSeek verifikasi titik eksak cocok, **tolak
  sintesis apa adanya** atas "cacat aritmetika
  rentang" — premisnya **gugur**: rentang B|DA1
  [14–39] adalah rentang judgment skala jangkar
  (memuat ketidakpastian QMU/kontrol/build/g),
  bukan propagasi rentang p saja (definisi terkunci
  R1/R2, panel27 C3); E [0,164–0,946] eksak dari
  rentang A+B (0,01%·0,08+5,04·0,0324=0,164;
  0,30%·0,08+28,47·0,0324=0,946 — ia memakai A
  titik); U mekanis [0,214–1,372] eksak dari
  E+L-rentang+R titik (ia memakai L titik).
  Penentu avtab-nya **gugur** ("menguji
  nol-toleransi/ack" — avtab tak menyentuh
  transport DA1); tunda sesi berbayar bertentangan
  urutan nilai panel30 (bit g+R termurah dari
  bukti yang sudah terjadi, bukan beli baru).
  Bukan dissent substansi: titik+Δ0 ia terima.
- Groq-qwen **menolak** atas inkonsistensi —
  gugur premis+aritmetika: 0,40×0,94×0,85×0,90
  ditulis 0,36054 (benar 0,28764), floor dibaca
  max(produk,28%) bukan floor produk persen,
  jawaban terpotong. Bukan dissent substansi.
- Groq-gptoss **menolak** — gugur premis yang sama
  R1: B/K/E/U dihitung dari produk 28,458/28,764
  bukan floor 28 (B15,965/K16,007/E0,521/U0,680
  adalah angka produk, bukan sintesis), rentang
  p-saja; "transport deskriptif tanpa verifikasi"
  mengabaikan bahan R1 audit statis. Penentu
  lapangan+donornya sejalan sintesis. Bukan
  dissent substansi.
- OpenRouter 429: nol suara. Sintesis berdiri dari
  R1 tiga suara searah 0,94 (turunan dua gugur,
  arah dinilai terpisah) + R2 dua penerimaan +
  R3 satu terima eksak, tiga tolak gugur premis
  floor/rentang. Dissent substansi: nol.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561
  [0,36–0,73], **p(sesi) 0,94 [0,88–0,98]**,
  B|DA1 28% [14–39] (produk 28,764),
  B 15,71% [5,04–28,47], **K 15,75% [5,05–28,68
  joint]**, S_pre 0,20 S_DA 0,09 Q_pre 0,40
  Q_DA 0,36, E 0,513% [0,164–0,946],
  **L 0,13% [0,02–0,40]**, R 0,03% [0–0,15],
  **U 0,67% [mekanis 0,214–1,372 bersyarat R titik;
  envelope longgar 0,1–2,0]**. Δp(sesi) +0,01,
  Δproduk +0,306pp, ΔK/ΔL/ΔU 0,00pp vs panel30.
  Jangan kutip presisi; rentang K joint-aritmetika,
  U mekanis, envelope U beda status, bukan CI
  bersama. Dissent substansi nol.
- Yang tertutup offline run ini: transport/sesi
  DA1 pra-registry + framing + short-read + probing
  (brutal31) — syarat sesi persis, short-read/
  probing bukan primitif, kegagalan pra-platform_
  init pulih WDT, pasca-nya permanen. Jangan
  dibedah ulang tanpa bahan build/perangkat baru.
- Yang bergerak: hanya p(sesi)+produk; floor
  menyerap. Gerbang hidup tetap g (signer DA1),
  QMU discard-vs-stop, capture R, sisa sesi
  init-brick/rstmode/USB-host, ekor OTG + sisa
  kondisional adbd di luar L.
- Penentu berikutnya urut nilai/biaya: (1) bukti
  lapangan sesi berbayar yang sudah terjadi — tahap
  gagal + identitas DA + capture ada/tidak (bit
  g+R termurah; DA teridentifikasi 0x7024 ⇒ g=0,
  K≈A≈0,05%, U≈0,16%; capture utuh+SLA PASS seunit
  ⇒ R hidup biner); (2) uji donor segenerasi satu
  paket: QMU tulis gap/ROM done vs stop + urutan
  sesi persis brutal31 §8 (konsumsi 0xC0, jendela
  WDT ±10dtk teramati reset/tidak, ram_test 0/0)
  + observasi recovery donor — ini satu-satunya
  yang bisa menggerakkan p(sesi) ke 0,95+ atau
  membantahnya, rstmode donor ≠ rstmode unit
  dicatat; (3) parse avtab SELinux acuan offline
  (murah; sisa kondisional adbd saja, nol gerak
  angka diharapkan). Qwen web + DeepSeek web
  menunggu sesi browser utama — bila jawaban
  mereka masuk, nilai sebagai suara tambahan
  terhadap sintesis ini, jangan ubah angka tanpa
  fakta/basis baru.
- Pelajaran panel: tiga suara R1 searah 0,94 tapi
  hanya DeepSeek yang turunan floor-nya benar;
  qwen+gptoss konsisten kelas salahnya (produk
  bukan floor, rentang p-saja, label tahap) —
  definisi floor+rentang judgment wajib diulang
  tiap ronde termasuk R3 ringkas (R3 tanpa definisi
  penuh memicu tiga tolak premis). DeepSeek R1
  cap14k bisa terpotong tabel panjang, format
  ringkas yang keluar; R3 pertama kosong. Groq
  TPD/OTPM makin mengikat (cap qwen turun
  1,8k→900, gptoss R3 2,5k habis reasoning).
  Gemini kuota pulih R3. OpenRouter tetap 429
  harian. Token DeepSeek tercatat 45.406,
  kumulatif 6.922.722 + tak tercatat.
