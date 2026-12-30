# Brutal22 — Panel debat R1+R2+R3 atas 4 sudut brutal22 — 30 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli, tanpa
payload. Bahan: `brutal22-k1k2-oracle.md`,
`brutal22-kernel-usb.md`, `brutal22-ep0-leak.md`,
`brutal22-agent-team.md`. Jangkar panel21: K 5,93%
[2,8–10,1 joint], U 0,44% [0,1–1,7 envelope longgar],
g 0,561 [0,36–0,73]. Transkrip `panel22-raw/`
(prompt-r1/r2/r3, keluaran+meta, `run_panel22.py`).
Materi ke panel hanya teknis anonim unit brick, tanpa
nama/token. Prompt dihemat (fakta ringkas, bukan 4 laporan
utuh; batas keluaran 900/600/450 kata).

Peserta+setting thinking max: DeepSeek
`hms/deepseek-v4.1-flash-free` via 9Router lokal
reasoning_effort=max (R1+R2+R3 keluar); Gemini
`gemini-3-flash-preview` thinkingLevel=high R1 **menolak**
(kebijakan, nol suara); Groq `openai/gpt-oss-120b` high
32768 R1 keluar, R2 429 TPD (limit 200k, sisa ±1j37m);
Groq `qwen/qwen3.8-27b` high: 32768 ditolak cap 16384,
16384 kena 429 OTPM, 900 keluar kosong (reasoning
900/900); OpenRouter ultra gagal, lightning 429
free-models-per-day. Suara hidup: DeepSeek penuh +
Groq-gptoss R1 (gugur di R2, lihat bawah).

Token DeepSeek (100M sekali pakai, usage estimated):
R1 16.969 (94,4 dtk, reasoning 51.069 char) + R2 11.530
(54,4 dtk, 32.361 char) + R3 28.223 (253,7 dtk, 100.930
char) = **56.722 tercatat panel ini**; kumulatif
6.611.028+56.722 = **6.667.750** + tak tercatat lama
(panel19-R3/panel20-R2-kosong). Lainnya: GPT-OSS R1
14.345; Qwen 2.414 kosong; Gemini total 2.600 (penolakan);
OpenRouter nol.

Definisi dikunci sama panel21: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 2023/2024 lolos D7);
B=g×B|DA1; K=1-(1-A)(1-B); E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay EMSG capture seunit;
U=1-(1-E)(1-L)(1-R). SLA berbayar di luar U. Ekor
tak-terkuantifikasi di luar titik/rentang/envelope, jangan
dijumlah. Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**Brutal22 tidak menggeser K/U/g sama sekali: K tetap
5,93% [2,8–10,1 joint], U tetap 0,44% [0,1–1,7 envelope
longgar], g tetap 0,561 [0,36–0,73]. Δ titik dan rentang
semua besaran = 0.** Yang berubah struktur bukti, bukan
massa peluang: (1) label SLA-vs-OEM terputus — modulus
SLA DA2 2023=2024 identik, yang berotasi OEM cert
(M23→K1); K2 eksklusif preloader P661N, K1 root lintas
chip, DA1 MT6768 lolos K2 (signer lintas chip) — tetapi
nol kandidat DA MT6833 baru dan nol DA pasca-2025 lokal,
jadi bit K2/rotasi pasca-Nov-2024 tetap tak terputus,
Δg/R=0; (2) composite wIndex mati di 5.10.209, USB-audio
53150 pola OOB-read terbukti binary tapi bersyarat host
belum terbukti — ekor recovery menyempit kualitatif
(menekan cabang atas, tanpa dekomposisi angka), ΔE/L=0;
(3) EP0 leak hanya fingerprint layout/kode bersyarat,
K2/seccfg/flag tak terbaca — Δ0, prior build saja;
(4) agent-team mengonfirmasi rantai TXWIN utuh + flag
tahap-2, korupsi perantara antar-paket + caller IRQ RX
pertanyaan terbuka yang sudah di dalam amplop
ketidakpastian HW A[1–3] — ΔA=0. Tidak ada rantai
free-unbrick terlewat yang lolos gerbang.

## R1

- DeepSeek: Δ semua fakta=0, tabel identik jangkar,
  aritmetika eksak benar (B4,2075/K5,931765/E0,280323/
  U0,439836). Serangan gabungan bersih: MT6768 inventaris
  oracle bukan kandidat load; SLA-sama tak buktikan
  replay; fingerprint prior saja; audio host OOB-read;
  korupsi perantara bukan penurunan terbukti.
- Groq-gptoss: A1,8→0,4%, g→0,605, B|DA1→3,38%,
  K2,43%, U0,259% + dugaan R+0,02/forge M23/EP0 locate
  seccfg/audio baca pointer K2. **Seluruhnya karangan**
  (koreksi C1–C5 di bawah), gugur sebagai suara angka;
  nilainya hanya menunjukkan jebakan baca fakta.
- Gemini menolak, Qwen kosong, OpenRouter 429: nol suara
  (bukan dukungan maupun penolakan).

Koreksi C1–C5 (diverifikasi balik ke 4 laporan):
C1 A turun karangan — flag forward-overflow mati bukan
klaim lama (target tahap-2 redirect/getter, dikonfirmasi
agent-team); EP0 tak ungkap flag sudah Δ0 panel21;
korupsi perantara di dalam amplop HW A, tanpa basis ukur.
C2 g naik MT6768 salah definisi — g kandidat MT6833,
MT6768 beda chip/load, prevalensi 20% karangan.
C3 B|DA1×0,45 karangan — K2 eksklusif preloader soal
sumber oracle, bukan probabilitas wrap/residensi.
C4 R naik SLA-sama gugur — R capture seunit ikatan HRID;
modulus sama hapus pembeda versi, tak cipta capture/
buktikan anti-replay. C5 forge M23 (modulus publik),
EP0 locate seccfg (nol kata BSS, di luar 255B), audio
baca K2 (parser descriptor) bertentangan fakta.

## R2

- DeepSeek: terima C1–C5 semua; C6 eksplisit — korupsi
  perantara/caller IRQ tidak melebarkan rentang A,
  fingerprint/SLA-sama/MT6768 tak geser prior g/R
  numerik, wIndex mati+EP0 menutup cabang ekor kualitatif
  tanpa ubah batas K/U. Cacat: penentu usulannya
  (uji load DA1 D7, wrap unit sama) adalah eksekusi
  terminal di unit brick, bukan penentu murah — dikoreksi
  R3. Rentang B/K mekanisnya (1,8–7,3 / 2,782–10,081)
  konsisten joint resmi, bukan pengganti.
- Groq-gptoss: 429 TPD, nol suara R2.

## R3

- DeepSeek: terima Δ0 + urutan penentu koordinator
  dengan syarat sah (capture sesi hanya murah bila sudah
  ada; 0x7024⇒g=0 hanya sesudah identitas DA
  terverifikasi; boot LK menyentuh unit, bukan
  non-invasif; donor bukan gate tunggal). Catatan sah:
  suara hidup sah hanya DeepSeek (bukan dukungan dua
  model; TXWIN dua agent = penguat kode, bukan vote);
  penyempitan ekor kualitatif menekan cabang atas tanpa
  angka. Cacat R3: klaim "identitas eksak K/U/E tidak
  ada" **salah** — ia membagi angka bulat; verifikasi
  koordinator: B=4,207500%, K=5,931765%, E=0,280323%,
  U=0,439836% eksak dari definisi terkunci. Klaim
  "nol kandidat = absen bukti" dijawab cakupan: scan
  11.912 berkas/1,98GB + 29 region DA unik dinyatakan
  eksplisit, dan g memang sudah menghargai rotasi tak
  terputus — Δg=0 bukan klaim semesta habis dicari.

## Sintesis koordinator

- Titik final tidak berubah dari panel21: A1,8% [1–3],
  g0,561 [0,36–0,73], B|DA1 7,5% [5–10], B4,2075%,
  **K5,93% [2,8–10,1 joint]**, S_pre0,20 S_DA0,09
  Q_pre0,40 Q_DA0,36, E0,280%, L0,13% [0,02–0,40],
  R0,03%, **U0,44% [0,1–1,7 envelope longgar]**.
  Jangan kutip presisi; rentang K joint dan envelope U
  beda status, bukan CI bersama.
- Rantai terlewat yang diserang dan gugur: SLA-sama+
  MT6768 (Δg/R0, chip load beda, HRID tetap); OEM M23
  (modulus publik, jalur D7 tak terbukti); fingerprint
  EP0 geser g (prior build, sirkular, K2 tak terbaca);
  USB-audio host (OOB-read, gerbang host, bukan tulis);
  korupsi perantara turunkan A (belum dinilai, di dalam
  amplop HW, bisa bahaya atau peluang); composite
  wIndex (mati dua lapis).
- Sisa gerbang hidup: TXWIN HW akumulasi + korupsi
  perantara/caller IRQ + residensi DA (target
  seccfg/flag tahap-2); bit K2 unit (wrap DA1 sesudahnya);
  hw_init sisa; ekor recovery union bukan jumlah
  (audio/UVC host > .map > exFAT > HID, wIndex keluar);
  permukaan pasca-SLA nol U.
- Penentu berikutnya urut nilai/biaya: (1) bukti lapangan
  sesi berbayar gagal — tahap + identitas DA + capture
  EMSG ada/tidak (bit K2+R termurah bila datanya sudah
  ada; DA teridentifikasi 0x7024 terverifikasi ⇒ g=0,
  K≈1,8%, U≈0,30%); (2) berkas DA Transsion pasca-2025/
  donor segenerasi untuk oracle K2 offline (uji DA2023
  dicoret, identik kriptografi 2024; MT6768 tak relevan
  load); (3) bedah offline korupsi perantara antar-paket
  + caller IRQ RX brutal22-D (A, tanpa sentuh unit —
  penentu offline baru putaran ini); (4) satu boot LK
  baca murni/observasi recovery (L_slot + tran_otg_enable;
  menyentuh unit, bukan non-invasif); (5) uji donor
  TXWIN gerbang HW+residensi, EP0 fingerprint hanya
  diagnostik pendamping. Bedah brutal22 empat sudut
  selesai, jangan diulang.
- Pelajaran panel: hemat konteks jalan (prompt ±1,5–3k
  token/peserta; DeepSeek 56.722 vs 88.596 panel21 walau
  R3 reasoning 100.930 char). Suara menyempit lagi:
  Gemini kini menolak topiknya, Groq-gptoss keluar tapi
  seluruh angkanya karangan faktor — peserta baru ≠
  suara sah tanpa koreksi C1–C5; Qwen OTPM/empty dan
  OpenRouter kuota harian tetap nol. Definisi terkunci +
  verifikasi aritmetika koordinator tetap wajib: R3
  DeepSeek pun salah vonis identitas eksak dari angka
  bulat. Token panel 56.722 tercatat, kumulatif
  6.667.750 + tak tercatat lama.
