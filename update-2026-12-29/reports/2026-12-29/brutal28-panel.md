# Brutal28 — Panel debat R1+R2+R3 atas 2 sudut brutal28 — 30 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli, tanpa
payload/PoC. Bahan: `brutal28-preloader-build.md`,
`brutal28-recovery-state.md`. Jangkar panel27: A 0,05%
[0,01–0,30], g 0,561 [0,36–0,73], p(sesi) 0,93 [0,85–0,99],
B|DA1 28% [14–39] (produk 28,458→judgment floor 28),
B 15,71% [5,04–28,47], K 15,75% [5,05–28,68 joint],
S_pre 0,20 Q_pre 0,40 S_DA 0,09 Q_DA 0,36,
E 0,513% [0,164–0,946], L 0,13% [0,02–0,40],
R 0,03% [0–0,15], U 0,67% [mekanis 0,214–1,372 bersyarat R
titik; envelope longgar 0,1–2,0]. Transkrip `panel28-raw/`
(prompt-r1/r2/r3, keluaran+meta ter-anonimkan org-id diganti
ANON, `run_panel28.py`). Materi ke panel hanya teknis anonim
unit brick, tanpa nama/token. Prompt hemat: fakta ringkas,
batas keluaran 450/350/300 kata, cap DeepSeek R1 12k
(≥12k sesuai pelajaran panel27; retry kosong 14k), R2/R3 9k,
Gemini 8k, Groq-gptoss 8k, Groq-qwen 6k→3k→1,8k-low,
OpenRouter 6k; DeepSeek/Gemini high, Groq medium (qwen low).

Peserta: DeepSeek `hms/deepseek-v4.1-flash-free` via 9Router
127.0.0.1:20128 high (R1 cap12k kosong usage kosong→retry
14k keluar, R2 keluar, R3 cap9k+retry14k dua-duanya kosong
usage kosong — tidak di-retry lagi demi hemat), Gemini
`gemini-3-flash-preview` thinkingLevel=high (429 kuota
R1+R2+R3), Groq `openai/gpt-oss-120b` medium 8k (R1+R2+R3
keluar), Groq `qwen/qwen3.8-27b` low (429 OTPM R1+R2+R3
meski cap diturunkan 6k→3k→1,8k; requested 1.589/1.184/
1.242 > limit 1.000), OpenRouter ultra→lightning 429
free-models-per-day semua ronde. Suara hidup: R1 dua,
R2 dua, R3 satu (gptoss).

Token DeepSeek (100M sekali pakai, usage estimated): R1
retry 8.224 + R2 5.283 = **13.507 tercatat panel ini**;
kumulatif 6.819.478+13.507 = **6.832.985** + tak tercatat
(R1 pertama kosong cap12k, R3 dua percobaan kosong cap9k/
14k, semua usage kosong; + tak tercatat lama
panel19/20/23/24/27). Tercatat hemat vs panel27 (36.611),
tapi total sebenarnya tak bisa diklaim hemat mutlak karena
tiga percobaan kosong tak tercatat usage-nya — cap12k R1
pun masih bisa kosong di kanal ini, retry 14k yang keluar.
Lainnya: Groq-gptoss R1 3.739 + R2 2.732 + R3 2.621 =
9.092; Gemini/Qwen/OpenRouter nol.

Definisi dikunci sama panel27: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer); B=g×B|DA1;
K=1-(1-A)(1-B); E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R). SLA berbayar di luar U. Ekor
recovery/OTG tak-terkuantifikasi di luar titik/rentang/
envelope, jangan dijumlah ke L. Kontrol vs unbrick
terpisah; karangan gugur.

## Vonis

**Δ0 titik+rentang semua: K 15,75% [5,05–28,68 joint] Δ0,
L 0,13% [0,02–0,40] Δ0, U 0,67% [mekanis 0,214–1,372
bersyarat R titik; envelope longgar 0,1–2,0] Δ0;
A/g/sesi/B|DA1/B/E/R Δ0.** Alasan: (1) Brutal28-A menutup
inventaris, bukan membuka tuas: tak ada build Transsion
MT6833 kedua lokal, TXWIN Samsung 2023→2026 stabil tanpa
clamp baru terlihat = konfirmasi lineage, bukan bukti
kontrol pra-DA — A sudah 0,05% justru karena gerbang
akumulasi/bootstrap tertutup di kode acuan, dan metode
region/cmp/imm bisa melewatkan clamp register 1–2
instruksi sehingga rentang A [0,01–0,30] tidak dipersempit.
Dispatcher Samsung 2026 terpangkas ±8 cmd tak transferable
ke unit build acuan 2025 (vendor/build beda, arah
penyempitan permukaan vendor lain bukan bukti unit).
K2 eksklusif + nol build kedua = konfirmasi g, nol
kandidat DA1 baru; blob RS4 sesudah-K1 bukan K2, belum uji
PSS, DA MT6789 lokal nol. (2) Brutal28-B tak ada rantai
tulis partisi bebas/bypass signature: menu-adb hanya
cabang orange/debuggable (acuan ro.debuggable=0, P(state
unit) tak diketahui — tanpa itu tak bisa dihargai ke L),
menyempitnya jendela menu-diam `none` hanya memangkas ekor
OTG tak-terkuantifikasi yang memang di luar L dan di luar
envelope U, jadi envelope pun tak menyusut. Rescue-wipe
destruktif bukan tuas unbrick, rescue-getprop oracle
diagnosis sekelas dump LK panel27 (L Δ0), socket lokal
1-byte bukan permukaan USB host, minadbd allowlist +
signature paket tetap gerbang. Angka tetap judgment
terstruktur panel-panel lama, bukan posterior terukur.

## R1

- DeepSeek: Δ0 semua, aritmetika eksak (B 15,708,
  K 15,750146, E 0,512939, U 0,672080). Penentu arsip
  >30MB dinilai terlalu tinggi, signer Samsung/PSS RS4
  terlalu optimistis — dikoreksi C2.
- Groq-gptoss: Δ0 semua titik+rentang. Tiga cacatnya
  **gugur** (C1): micro-patch flag bootstrap tanpa ubah
  hash karangan (byte-ident region 0,947 bukan klaim
  identitas hash); "exploit K1-variant RS4 menaikkan g"
  karangan (K1 blob kunci signer, bukan exploit; nol
  kandidat baru); "debuggable=1 membuka host-ADB, L naik
  signifikan" karangan (acuan debuggable=0, P(state) tak
  diketahui, menu-adb gadget bukan host, ekor di luar L).
  Tabel penentu berisi biaya USD karangan — gugur.
- Gemini 429 kuota, Groq-qwen 429 OTPM, OpenRouter 429:
  nol suara.

Koreksi C1–C4 (diverifikasi balik ke 2 laporan):
C1 cacat+biaya gptoss di atas.
C2 penentu DeepSeek dinilai ulang: ekstrak arsip lokal
>30MB = penutup inventaris murah nilai rendah-sedang
(kandidat build kedua yang dikenal memang belum terunduh);
ekstrak signer Samsung nilai rendah (signer vendor lain,
tak menjawab g unit); uji PSS RS4 nilai rendah (chip
beda); runtime musb butuh donor segenerasi state diketahui.
C3 usul koordinator Δ0 titik+rentang, rentang A tak
dipersempit, envelope U tak menyusut (alasan vonis).
C4 satu celah sah brutal28-B: permukaan service adbd
ramdisk cabang menu-adb (orange/debuggable) tidak dibedah
— yang tuntas minadbd. Penentu offline murah, nol gerak
probabilitas sebelum permukaan terbukti + P(orange unit)
diketahui.

## R2

- DeepSeek terima C1–C4 penuh (C2 dengan kualifikasi),
  Δ0 semua, penentu adbd-offline urutan pertama.
- Groq-gptoss Δ0 semua, terima C2–C4; label C1 ditulis
  "tolak" tapi isinya setuju tiga cacatnya fiktif —
  kekeliruan label, bukan dissent substansi. Biaya USD
  muncul lagi + penentu "kalibrasi OTG load-cell"
  karangan — gugur, tak mengubah angka.
- Gemini/Qwen/OpenRouter 429: nol suara R2.

## R3

- Groq-gptoss verifikasi aritmetika eksak (B 15,708,
  K 15,750146, E 0,512939, U 0,672080), terima sintesis
  Δ0, nol cacat sah. Daftar "penentu"-nya hanya mengulang
  nilai B/K/E/U — bukan penentu, diabaikan.
- DeepSeek kosong dua percobaan (cap9k+retry14k, usage
  kosong), tidak di-retry ketiga demi hemat; Gemini/
  Qwen/OpenRouter 429. Sintesis berdiri dari R1+R2 dua
  suara Δ0 + verifikasi aritmetika R3, dissent nol.

## Sintesis koordinator

- Titik final = jangkar panel27 persis: A 0,05%
  [0,01–0,30], g 0,561 [0,36–0,73], p(sesi) 0,93
  [0,85–0,99], B|DA1 28% [14–39] (produk 28,458),
  B 15,71% [5,04–28,47], **K 15,75% [5,05–28,68 joint]**,
  S_pre 0,20 S_DA 0,09 Q_pre 0,40 Q_DA 0,36,
  E 0,513% [0,164–0,946], **L 0,13% [0,02–0,40]**,
  R 0,03% [0–0,15], **U 0,67% [mekanis 0,214–1,372
  bersyarat R titik; envelope longgar 0,1–2,0]**.
  ΔK 0,00pp, ΔL 0,00pp, ΔU 0,00pp vs panel27. Jangan
  kutip presisi; rentang K joint, U mekanis, envelope U
  beda status, bukan CI bersama. Dissent: nol.
- Yang tertutup offline run ini: inventaris build
  preloader lokal (tak ada Transsion MT6833 kedua dalam
  cakupan scan), TXWIN antar-build Samsung stabil tanpa
  clamp baru terlihat, dispatcher per-build bukan
  konstanta platform, K2 eksklusif acuan; peta menu/
  state/USB recovery + transport minadbd (allowlist,
  auth global 0, handler 8/9 hanya rescue, socket lokal
  f/r, menu-adb cabang orange/debuggable). Keduanya
  jangan dibedah ulang tanpa bahan baru.
- Yang bergerak: tidak ada. Yang diam: semua. Gerbang
  hidup tetap g (signer DA1), QMU discard-vs-stop,
  capture R, transport/init-brick sisa sesi, ekor
  recovery/OTG di luar L — ditambah celah adbd menu-adb
  belum dibedah sebagai ekor, bukan komponen L.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar yang sudah terjadi — tahap gagal +
  identitas DA + capture ada/tidak (bit g+R termurah;
  DA teridentifikasi 0x7024 ⇒ g=0, K≈A≈0,05%, U≈0,16%;
  capture utuh+SLA PASS seunit ⇒ R hidup biner);
  (2) bedah offline permukaan service adbd ramdisk cabang
  menu-adb (murah; hanya berarti bila digabung P(orange
  unit) dari observasi state); (3) uji donor segenerasi
  satu paket: QMU tulis gap/ROM done vs stop + urutan
  sesi ram_test 0/0→boot_to + runtime musb cabang
  adb-vs-OTG state diketahui (donor, bukan unit brick);
  (4) ekstrak arsip lokal >30MB penutup inventaris build
  kedua (murah, nilai rendah-sedang) dan/atau observasi
  recovery nyata verifiedbootstate/log boot mode 2/otg
  enabled (P(state)+ekor OTG saja).
- Pelajaran panel: dua suara hidup sepakat Δ0 R1+R2,
  karangan yang gugur konsisten kelasnya (biaya USD,
  exploit kunci signer, host-ADB dari debuggable) —
  koreksi definisi/basis yang memutus, bukan rata-rata.
  Gemini/OpenRouter kuota + Qwen OTPM tetap pengikat
  meski cap Qwen diturunkan; DeepSeek cap12k R1 masih
  bisa kosong (retry 14k keluar), R3 kosong dua kali.
  Token DeepSeek tercatat 13.507, kumulatif 6.832.985 +
  tak tercatat.
