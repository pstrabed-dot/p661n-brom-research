# Brutal11 — Panel debat R1+R2+R3 atas hasil brutal10 — 29 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli. Bahan:
`brutal10-panel.md`, `brutal10-storage-verify-peta.md`,
`brutal10-recovery-bedah.md`, `brutal10-platform.md`, DA2 pra-SLA
(`fuzz-da2-praauth.md`). Transkrip mentah panel dikecualikan dari repo. Materi teknis publik,
unit brick anonim, tanpa token/data pribadi. Prompt meminta penilaian
gerbang/probabilitas/diskriminator, tanpa langkah payload.

Peserta + setting: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router reasoning_effort=max (3/3 ronde); Gemini
`gemini-3-flash-preview` thinkingLevel=high; Groq
`openai/gpt-oss-120b` + `qwen/qwen3.8-27b` reasoning_effort=high;
OpenRouter `nvidia/nemotron-3.5-lightning:free` reasoning.effort=max.
Label nama disuntik runner semua ronde (pelajaran panel10).

Token DeepSeek (kuota 100M sekali pakai): panel11 R1 24.777 +
R2 15.167 + R3 14.919 = **54.863**; kumulatif tercatat
114.344+54.863 = **169.207**. Lainnya panel11: Gemini 12.480;
GPT-OSS 9.811 (R1 saja; R2 429 RPD Groq, retry sekali tetap 429,
R3 tidak dicoba); Qwen 18.107 (R1 kosong cap reasoning 16.384
sesudah 429 TPD; R2 429 TPD lalu OTPM, R3 tidak dicoba);
Lightning 27.487.

## Vonis

**Brutal10 menyempitkan unbrick, bukan membuka jalur.** Peta
storage/verify membuktikan rutin tulis resident di preloader tetapi
dispatcher tertutup rapat dan catatan desain (part_load tanpa cek
batas, muat-sebelum-hash, flag DA tak direset, sec-type 0, PMIC)
sirkular — butuh kontrol/tulis/DA sah dulu. Recovery hanya full
OTA resmi (incremental mati, nol paket terindeks, gerbang loan),
DA2 pra-SLA mati selain EMSG replay seunit bersyarat capture,
platform nol. Panel final sah (DeepSeek, Gemini) konvergen
unbrick ±0,26–0,30% walau kontrol berpisah (1,40% vs 4,4%) karena
g mereka berpisah (5–20% vs 0,40) dan S/Q/L kecil.
Koordinator merevisi g turun dari panel10 (0,5–0,8 → 0,25–0,65:
DA ekosistem ada, tapi Phoenix gagal tahap tak diketahui) dan
memecah S per jalur kontrol, sehingga **kontrol ±2,2–9,3%
(tengah ±5%), unbrick gratis ±0,1–1,8% (tengah ±0,5%,
penilaian)** — turun dari panel10 ±3,5–11% / ±0,3–2,8%.
GPT-OSS, Qwen, Lightning tanpa final sah.

## R1 — usul + serangan jangkar

- DeepSeek: terkuat. A=2,0% (0,20×0,50×0,20), g=0,22,
  B=1,54%, kontrol 3,5%, S=0,13 terpecah S_pre=0,18/S_DA=0,07,
  Q=0,40, E=0,18%, L=0,31%, R=0,15%, U=0,64%. Serangan g
  koordinator sah arahnya (P(lolos|cocok)≈1 ≠ P(cocok)); peta
  storage tak menaikkan S agregat; desain sirkular. Lemah:
  faktor L/R tanpa dasar terukur.
- Gemini: A=1,5%, B=g0,25×6%=1,5%, kontrol 2,98%, S=0,08,
  klaim U=0,22% — aritmetika salah (0,0298×0,08+0,02=2,24%;
  Q hilang), urutan SLA sebelum DA salah, 0x7024 Phoenix
  diklaim fakta padahal tahap tak diketahui, diskriminator
  snapshot-merging→rollback/WDT karangan, getvar di luar fakta.
  PMIC permukaan nyata: sah sebagian.
- GPT-OSS: gugur hampir seluruhnya — rantai sec-type0→flag→
  jump kode DRAM (stok 0x11 verify aktif, sec0 butuh seccfg
  tipe 0), overflow→BootROM pindah slot B sehat 0,95 (mekanisme
  karangan; retry hanya LK successful=0), kontrol hanya B
  2,5–8%, unbrick 1–3%, union kontrol+unbrick event salah,
  flag 0x271958 diklaim terbaca diagnostik (BSS di luar
  whitelist), part_load "signature sesudah muat" salah baca
  (cert sebelum, hash sesudah).
- Qwen: R1 429 TPD, retry kosong cap reasoning 16.384
  (completion 0 char) — pola panel9/10. Tanpa angka.
- Lightning: tanpa estimasi sendiri (salin DeepSeek panel10
  2,80%/1,60%), overflow "melewati stack" arah salah, type
  0x11 diklaim verify dilewati (terbalik), part_load diklaim
  menulis LU (membaca). Gugur.

Koreksi K1–K7 untuk R2: g=P(cocok+terakses)×P(jump), DA
ekosistem ada jadi "jarang bocor" bukan dasar g rendah; urutan
DA1→SLA DA2; dispatcher tertutup tak menurunkan S|kontrol,
S_pre vs S_DA dibedakan, Q wajib; desain sirkular; overflow≠
pindah slot; flag tak terbaca, snapshot≠rollback; aritmetika.

## R2 — saling serang

- DeepSeek: serangan ke Gemini/GPT-OSS/Lightning sah semua.
  Tapi revisi over-koreksi tanpa fakta baru: A 2,0→1,0%
  (exec 0,20→0,10 arbitrer), g=0,08 (0,20×0,40 tanpa dasar),
  B|DA1=5%, kontrol 1,40%, E=0,076%, L=0,18%, R=0,02%,
  U=0,28%. Diskriminator state init blkdev/GPT tak terobservasi
  host sah — hanya donor.
- Gemini: serangan sah; g naik 0,35 (DA ekosistem), tapi
  B|DA1 didefinisikan "lolos tanda tangan" (itu g, dobel),
  S_pre=0,05<S_DA=0,12 terbalik tanpa justifikasi (rutin
  resident di preloader, DA1 terpisah), L="glitch voltase",
  diskriminator glitch pin PMIC→BROM karangan + hardware di
  luar cakupan. Kontrol 2,93%, U=0,131% aritmetika benar.
- GPT-OSS: R2 429 RPD Groq (retry sekali tetap 429). Tanpa
  revisi; angka R1 gugur.
- Qwen: R2 429 TPD. Tanpa angka tiga panel berturut-turut.
- Lightning: E diklaim 2,7% dari 0,0075×0,06×0,60 (benar
  0,027%, salah 100×), A=0% campur event unbrick, g rentang
  tapi B pakai g lain, UART verbosity/edit seccflag karangan.
  Gugur sebagai estimasi.

Koreksi final M1–M6: g dua arah arbitrer, nyatakan rentang +
cabang Phoenix; B|DA1 bersyarat DA1 jalan (jangkar 5–10%);
S_pre>S_DA kecuali justifikasi khusus; A=kontrol bukan
unbrick, L jalur sah bukan glitch; diskriminator sah hanya
bukti Phoenix / boot LK getvar / donor / cari full OTA.

## R3 — revisi final

- DeepSeek: A=1,0%, g=5–20% (titik kerja 8%), B|DA1=5–10%,
  B=0,40%, kontrol 1,40% [0,6–3,0]; S_pre=0,20, S_DA=0,09,
  Q=0,32, E=0,076%; L=0,18%, R=0, U=0,26% [0,10–0,75].
  Aritmetika terverifikasi. Lemah: g 5–20% terlalu rendah
  terhadap fakta DA ekosistem + Phoenix alat model-spesifik
  (kegagalan bisa di SLA/flash, bukan signer); R=0 mutlak
  padahal capture belum diketahui, bukan terbukti tidak ada;
  A=1,0% dari faktor exec arbitrer. Final sah terkuat.
- Gemini: A=1,2%, g=0,40, B|DA1=8%, B=3,2%, kontrol 4,4%
  [2,0–7,0]; S_pre=0,08, S_DA=0,18, Q=0,30, E=0,20%;
  L=0,08%, R=0,02%, U=0,30% [0,15–0,90]. Aritmetika benar.
  Cacat: 0x7024 Phoenix lagi diklaim fakta, DA1 SRAM/DA2 DRAM
  tanpa dasar di fakta, S terbalik dengan dalih "DA punya
  driver storage sendiri" — kontrol B adalah DA1 pra-SLA,
  driver storage DA2 pasca-SLA tak relevan dan tak terbukti
  di DA1. Final sah sebagian: orde U, bukan faktor S.
- GPT-OSS/Qwen: tanpa final (429/cap). Lightning: rentang
  tak koheren (g 0,1–0,9 × B|DA1 5–10% tapi B 0,1–0,5%;
  A 0–0,2%; S_DA>S_pre; E basi 0,027%) gugur.

## Sintesis koordinator

- Yang bertahan mekanis: A (slot LR deterministik, overflow
  menjauhi stack, konsumen pointer + akumulasi HW belum
  terbukti), B (saved-LR #49971/jendela #49972, gerbang
  DRAM/DMA/WDT/flag; masuk lewat g), C sah menyempit (LK
  getvar→set_active slot terbukti sehat; recovery hanya full
  OTA resmi + tidak loan; snapshot-cancel bersyarat bukti
  getvar), R replay bersyarat capture. Peta storage mengubah
  S dari satu angka jadi dua: kontrol-di-preloader mewarisi
  rutin partition_write/blkdev resident (state init tak
  diketahui), kontrol-di-DA1 tidak mewarisi vtable/BSS
  preloader terbukti. Catatan desain brutal10 §7 tetap
  mitigasi vendor, bukan permukaan unbrick.
- Estimasi koordinator (penilaian, bukan ukur): A ±1–3%
  (tengah 1,8%; brutal10 tak memberi fakta A baru, penurunan
  peserta arbitrer); g ±0,25–0,65 (tengah 0,45; turun dari
  0,5–0,8 karena Phoenix gagal tak diketahui tahapnya, di atas
  DeepSeek 5–20% karena DA model ini ada di ekosistem);
  B|DA1 ±5–10% (7,5%); B ±1,25–6,5% (3,4%); kontrol union
  ±2,2–9,3% (tengah ±5,1%). S_pre ±0,12–0,30 (0,20),
  S_DA ±0,04–0,15 (0,09), S agregat tertimbang tengah 0,13 —
  di dalam rentang lama 0,10–0,20 tapi jalur B lebih lemah;
  Q ±0,25–0,55 (0,38); E ±0,04–1,03% (tengah 0,25%);
  L ±0,05–0,6% (0,2%; full-OTA-saja + loan + nol paket
  menurunkan dari panel10 0,2–1,5%); R ±0–0,15% (0,03%);
  unbrick union ±0,1–1,8% (tengah ±0,5%). Panel sah
  U 0,26–0,30% di dalam rentang, di bawah tengah koordinator
  terutama karena g/L mereka.
- Penentu termurah berikutnya tak berubah urutan, makin
  tajam: (1) bukti Phoenix persis — 0x7024 signer memangkas
  g ke ≲0,1, lolos DA1 lalu gagal SLA menaikkan g≈1 untuk
  DA itu, capture EMSG menghidupkan R; satu bukti ini
  menggerakkan kontrol ±2× tanpa boot baru; (2) satu boot LK
  terencana (getvar sah memutuskan L, dump memutuskan
  set_active; catat fingerprint/SPL/snapshot/loan bila
  recovery/fastbootd tercapai, cari full OTA bukan
  incremental); (3) donor A/B. PMIC/part_load/flag/sec-type
  bukan langkah lapangan.
- Pelajaran panel: suntikan nama bekerja (label benar semua
  ronde yang terisi); Groq dua model sama-sama habis kuota
  harian di R2 (GPT-OSS RPD 100, Qwen TPD + cap reasoning
  membunuh final tiga panel berturut-turut) — panel berikut
  Groq hanya layak satu ronde awal atau sesudah reset kuota;
  Lightning tetap karangan/aritmetika 100×; Gemini berulang
  mengklaim 0x7024 Phoenix sebagai fakta walau dikoreksi
  dua kali — klaim tahap Phoenix dari peserta mana pun wajib
  diverifikasi ke log, bukan diterima.
