# Brutal10 — Panel debat R1+R2+R3 atas hasil brutal9 — 29 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli. Bahan:
`brutal9-panel.md`, `brutal9-stack-peta.md`, `brutal9-da1-sisa.md`,
`brutal9-lk-recovery-oracle.md`, `brutal9-lateral2.md`.
Transkrip mentah panel dikecualikan dari repo. Materi teknis publik, unit brick anonim,
tanpa token/data pribadi. Prompt meminta penilaian gerbang/
probabilitas/mitigasi, tanpa langkah payload.

Peserta + setting: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router reasoning_effort=max (R3 percobaan max kosong HTTP 200,
retry high berhasil); Gemini `gemini-3-flash-preview`
thinkingLevel=high; Groq `openai/gpt-oss-120b` +
`qwen/qwen3.8-27b` reasoning_effort=high; OpenRouter
`nvidia/nemotron-3.5-lightning:free` reasoning.effort=max.

Token DeepSeek (kuota 100M sekali pakai): panel10 R1 13.055 +
R2 16.842 + R3 12.435 (retry; percobaan max kosong tanpa usage
tercatat) = **42.332**; kumulatif panel8+9+10 tercatat
72.012+42.332 = **114.344**. Lainnya panel10: Gemini 13.203;
GPT-OSS 14.604 (R3 kena 429 RPD Groq, tidak di-retry); Qwen
49.402 (R1 terpotong, R3 kosong cap reasoning 16.384); Lightning
37.200.

## Vonis

**Kontrol dan unbrick menyusut dari panel9, bukan naik oleh peta
stack.** Slot LR preloader kini deterministik persis (0x200A50)
tetapi overflow RX menjauhi stack — yang belum terbukti tetap
rantai pointer-redirect + akumulasi HW. Fetch cache-clean DA1
gugur oleh I-cache; kontrol B pindah saved-LR chunk #49971
sebelum derail #49972, bersyarat DA1 sudah jalan. Panel final
sah (DeepSeek, Gemini) konvergen kontrol ±2,8–2,9% karena gerbang
masuk DA1 mereka nilai rendah (g=0,15–0,30); koordinator menilai
g lebih tinggi (deterministik-epistemik, §Sintesis) sehingga
**kontrol ±3,5–11%, unbrick gratis ±0,3–2,8% (penilaian)** —
turun dari panel9 ±6–17% / ±0,6–3%. Lateral tetap nol, LK cek
termurah, recovery exact-source hidup bersyarat, oracle diagnosis
saja. Tiga peserta tanpa final sah (GPT-OSS 429 + karangan R2,
Qwen kosong R3, Lightning karangan R3).

## R1 — usul rantai/jalur terbaik

- DeepSeek: urutan LK read-only→A→B. A=1,2–6,3%
  (0,60–0,90×0,05–0,10×0,40–0,70), B=5,6–9,8%, kontrol union
  6,7–15,5%, unbrick 0,47–3,58% (L + E terpisah, union benar).
  Terkuat R1, tapi A1 optimistis, B memadatkan gerbang, faktor
  SHA salah tempat, "flash auth-free" tak ada di fakta.
- Gemini: hibrida B-C, A=2% B=8% tanpa produk faktor (jangkar
  salinan), kontrol 9,8%, unbrick 1,48%. Sirkular retry_count,
  "routine termodifikasi di RAM" bertentangan I-cache resident,
  diskriminator streaming dummy di unit brick bukan read-only.
- GPT-OSS: kontrol 67%, unbrick 5%. Gugur hampir seluruhnya:
  G1=0,85 diklaim fakta padahal HW belum uji, G2 callback
  karangan (konsumen nyata deref pointer data), G3=0,50
  memadatkan semua gerbang B + WDT diklaim tidak ada, retry=0
  "paksa fastboot" salah mekanisme, flash LK locked karangan,
  jarak RX→config2 salah (0xE3C bukan 0xF70), primitif
  GET_DESCRIPTOR karangan.
- Qwen: terpotong cap reasoning (919 char), tanpa angka;
  urutan gerbang B masuk akal, cek LK "tanpa reset" bertentangan
  eksklusivitas boot.
- Lightning: kontrol A∧B=0,15% (event salah; A/B alternatif,
  union 9,35% dihitung lalu dibuang), overflow diklaim melewati
  canary (arah salah), flag chunk salah nomor, unbrick pindah
  slot + 50% successful=0 tanpa dasar.

Koreksi koordinator K1–K6 untuk R2: gugurkan karangan di atas +
temuan yang dilewatkan semua peserta — gerbang masuk B (DA1
lolos signer preloader + jump sebelum boot_to; DA beda generasi
0x7024+assert) dan P(storage|kontrol) 0,10–0,20 hanya penilaian.

## R2 — saling serang

Identitas masih kacau walau ringkasan berlabel: Gemini mengaku
[DeepSeek], GPT-OSS + Lightning label karangan; hanya DeepSeek
dan Qwen benar. Pelajaran panel9 terulang — peserta tidak tahu
namanya sendiri; R3 runner menyuntikkan nama peserta ke prompt.

- DeepSeek: serang GPT-OSS (67%→0 sebagai klaim berbukti) +
  Lightning (A∧B→union, 0,15% naik ≥13×) — sah, kecuali selip
  aritmetika serangan unbrick (0,67×0,30×0,25=5,0% memang benar,
  bukan 7,5%). Akui K4/K5, tarik angka lama, hanya plafon
  ilustratif kontrol 3,97–10,12% (contoh g=0,25), unbrick
  "terbukti 0 / tak terestimasi" — jujur tapi menolak komit.
- Gemini (mengaku DeepSeek): serangan ke Lightning+GPT-OSS sah
  arahnya; revisi A=0,6%, B=0,5% (g=0,15 tanpa justifikasi),
  kontrol 1,1%, unbrick 0,0055% dari faktor storage/repair
  karangan 0,05×0,10.
- GPT-OSS: mengarang angka R1 sendiri (2%/1,5% itu angka
  Gemini), "log boot/log crash" tak ada di fakta, faktor
  sekuensial tak koheren, unbrick 0,011% > kontrol 0,008%.
  Gugur sebagai estimasi.
- Qwen: serangan sah; revisi kontrol 0,32% tapi gerbang DA1
  diterapkan juga ke A (salah, A pra-handshake tak lewat DA1),
  penyusutan Gemini 10× arbitrer, faktor storage/repair/exact
  0,03×0,30×0,50 tanpa dasar, definisi unbrick wajib slot sama
  salah (recovery menulis slot nonaktif by design).
- Lightning: nol-isme — belum terverifikasi disamakan
  probabilitas 0, gerbang DA1 diterapkan ke A, jalur sah
  LK/recovery diabaikan. Gugur sebagai estimasi.

Koreksi final M1–M6 untuk R3: gerbang DA1 hanya B; g
deterministik-epistemik (DA cocok lolos, DA salah ditolak;
ketidakpastian = DA mana cocok + tahap Phoenix tak diketahui),
bukan acak 15–25%; belum terbukti ≠ 0; definisi unbrick =
boot fungsional gratis (set_active slot terbukti sehat +
OTA exact-source + eksploit-tulis termasuk; pindah slot buta/
flash locked tidak), dekomposisi U=E∪L, E⊆kontrol; jangkar
A ±1–3%, B bersyarat DA1 jalan ±5–10%.

## R3 — revisi final

- DeepSeek (label benar sesudah suntikan runner): A=1,20%
  [1,0–2,5], g=0,30 [0,20–0,35] (0,60 DA cocok × 0,50 Phoenix
  mencapai DA1 — faktor kedua epistemik-evidence, bukan gerbang
  itu sendiri), B bersyarat 5,4% (label gerbangnya kabur:
  "boot fungsional" tercampur ke kontrol), B tak-bersyarat
  1,62%, kontrol 2,80% [2,0–5,9], E=0,105%, L=1,50% [0,8–3,0]
  (l1 capai LK/recovery 0,30 optimistis tak terukur), unbrick
  1,60% [0,8–3,35]. Aritmetika terverifikasi. Final sah
  terkuat.
- Gemini (label benar): A=2,0% tanpa produk faktor, g=0,15
  tetap arbitrer (0,30×0,50 tanpa dasar), B=0,9%, kontrol
  2,9%, E=0,108%, L=0,20% (tanpa faktor capai LK), unbrick
  0,308%. Diskriminator UART log dengan string karangan
  (`[ASSERT] (dl_alloc.c)`, `Clean jump to DA`) gugur; klaim
  g=1→unbrick ±1,5% tak konsisten angkanya sendiri (±0,5%).
  Final sah sebagian: arah + orde, bukan faktor.
- GPT-OSS: R3 HTTP 429 rate-limit harian Groq, tidak di-retry.
  Tanpa final; angka R2 gugur.
- Qwen: R3 kosong (reasoning menghabiskan cap 16.384 Groq,
  completion 0 char) — pola sama panel9. Tanpa final; angka
  R2 tidak sah (gerbang DA1 ke A).
- Lightning: karangan total — P(A)=0,86 "empirical pool n≈120",
  P(kontrol-eksploit)=0,68, L=0,18 "literature", union kontrol
  memasukkan E+L, Fréchet disalahgunakan; kontrol 85%,
  unbrick 22,6% gugur seluruhnya. Satu-satunya yang searah:
  g=0,70 dengan justifikasi deterministik-epistemik M2.

## Sintesis koordinator

- Yang bertahan mekanis sesudah brutal9+panel10: A (slot LR
  0x200A50 deterministik, konsumen pop-pc pasti bila return
  normal; belum: akumulasi HW pra-handshake, konsumen
  pointer-redirect ke stack, payload executable, storage) dan
  B (urutan timpa + jendela #49971/#49972 persis, I-cache
  menolong loop bertahan; belum: gerbang masuk DA1 untuk unit
  ini, decode DRAM ≥3GiB, DMA BootROM/gap, chunk penyeberang,
  WDT, nilai dinamis flag, storage). C sah: LK dump/getvar →
  set_active slot terbukti sehat / recovery OTA exact-source;
  peluang unit belum terukur, paket OTA nol terindeks. D/E
  lateral + daftar mati panel9 tidak berubah.
- Estimasi koordinator (penilaian, bukan ukur): A ±1–3%;
  g ±0,5–0,8 (DA bertanda tangan yang benar untuk model ini
  ada di ekosistem scatter/Phoenix dan lolos stage secara
  deterministik bila cocok; yang tak diketahui signer generasi
  unit + tahap gagal Phoenix — peserta 0,15–0,30 terlalu
  rendah, Lightning 0,70 di dalam rentang ini); B tak-bersyarat
  = g×(5–10%) = ±2,5–8%; kontrol union A/B ±3,5–11%
  (1−(1−A)(1−B), independensi diasumsikan; Fréchet ±2,5–11%).
  E = kontrol×storage 0,10–0,20×repair 0,25–0,60 = ±0,09–1,3%;
  L ±0,2–1,5%; unbrick union E/L ±0,3–2,8%, tengah ±1%.
  Panel sah (DeepSeek 2,80%/1,60%, Gemini 2,9%/0,31%) di bawah
  rentang kontrol koordinator semata karena g mereka; unbrick
  mereka di dalam rentang koordinator.
- Penentu termurah berikutnya: (1) bukti Phoenix persis —
  tahap gagal (signer 0x7024 vs SLA vs flash) langsung
  memutuskan g tanpa boot baru; (2) satu boot LK terencana
  brutal9-oracle §6 (getvar sah/tidak memutuskan L; dump
  memutuskan set_active) — keputusan pemilik unit, anggaran
  retry dicatat; (3) donor: akumulasi paket pra-handshake +
  konsumen pointer (memutuskan A), len sedikit di atas DRAM
  fisik + WDT (memutuskan gerbang B bersyarat). Oracle/DA-
  signer hanya cadangan sesudah LK gagal.
- Pelajaran panel: label ringkasan tidak cukup — peserta tidak
  tahu identitasnya; suntikan nama oleh runner di R3 memperbaiki
  DeepSeek/Gemini. Qwen reasoning cap Groq 16.384 membunuh
  final dua panel berturut-turut; GPT-OSS RPD Groq habis di R3.
  Angka peserta yang menyalin jangkar koordinator (Gemini A/B,
  Lightning g) bukan konfirmasi independen.
