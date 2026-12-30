# Brutal18 — Panel debat R1+R2+R3 atas hasil brutal17 — 29 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli. Bahan:
`brutal17-panel.md` (jangkar kontrol K 5,85% [2,8–10,1 joint],
unbrick gratis U 0,44% [0,1–1,7 joint longgar]),
`brutal17-txwin-paket6-peta.md` (paket6–8 satu vtable picachu
init-time), `brutal17-wdt.md` (WDT 10 dtk, DA1 mati sendiri),
`brutal17-diff-slot.md` (diff slot ekor sig),
`brutal17-da2-nama-mismatch.md` (mismatch nama mengeraskan).
Transkrip `panel18-raw/` (prompt-r1/r2/r3, keluaran+meta per
peserta, `run_panel18.py`). Materi publik anonim, tanpa
token/data pribadi, prompt hanya gerbang/probabilitas.

Peserta+setting: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router reasoning_effort=max (3/3 keluar); Gemini
thinkingLevel=high (R1 `gemini-3-flash-preview` 429 dua jalur
lalu fallback `gemini-3.5-flash-lite` high keluar; R2/R3
`gemini-3-flash-preview` high keluar); Groq
`openai/gpt-oss-120b`+`qwen/qwen3.8-27b` reasoning_effort=high
R1 keduanya 429 TPD — sesudah 429 Groq tidak dipanggil lagi
R2/R3; OpenRouter `nvidia/nemotron-3.5-lightning:free`
reasoning.effort=max R1 429 free-models-per-day — tidak
dipanggil lagi R2/R3. Label nama disuntik runner (Gemini R1/R2
gagal menaruhnya di baris pertama, R3 benar).

Token DeepSeek (100M sekali pakai, usage estimated): R1 29.812 +
R2 16.397 + R3 3.997 = **50.206**; kumulatif tercatat
633.897+50.206 = **684.103**. Lainnya: Gemini 12.829; Groq +
Lightning nol keluaran (429).

Definisi dikunci: A kontrol pra-DA; g2024/g_eff gerbang signer
DA1; B=g_eff×B|DA1; K=1-(1-A)(1-B);
E=A·S_pre·Q_pre+B·S_DA·Q_DA; L=L_slot+L_ota+L_unlock;
R replay capture seunit; U=1-(1-E)(1-L)(1-R). SLA berbayar di
luar U. ΔE_rec≥0 tak-terkuantifikasi di luar titik/rumus dan
tidak diklaim tertampung rentang joint. Kontrol vs unbrick
terpisah; karangan gugur.

## Vonis

**Brutal17 tidak menggeser titik/rentang kontrol maupun
unbrick; dua sisa penilaian offline tertutup (O1/O2) dan dua
sudut kondisional dipersempit, tanpa massa peluang baru dua
arah.** Empat fakta: F1 paket6–8 tepat satu vtable picachu
ops paket8, setter+dispatch init-time sebelum sesi download,
nol callback USB/WDT/seclib ditemukan — membuang spekulasi
upside O1 yang magnitudonya karangan dan tak pernah masuk
titik/rentang A, bukti negatif sweep terbatas (5 global GOT
tanpa xref, base+offset/desync, timing graf statis, gerbang HW
akumulasi belum uji), bukan mustahil, nol titik; F2 WDT 10 dtk
aktif default kecuali rstmode=0, DA1 mematikan sendiri di init
sebelum dispatcher — gerbang WDT wrap DA1 dan TXWIN gugur,
tetapi gerbang itu penilaian tak terkuantifikasi di luar
B|DA1, sisa gerbang wrap decode DRAM/DMA/chunk/isi dinamis
dominan, batas sesi preloader >~10 dtk tanpa pet + hang DA1
tanpa reset = DoS/sesi di luar K/U, nol titik; F3 diff slot
A/B hanya ekor sig 248 B sesudah akhir body file_len GFH
(247 B beda, 1 B sama kebetulan), tak dimuat/dijalankan/
diparse preloader, perilaku A=B semua permukaan terbedah —
L_slot (jalur LK/recovery, bukan slot preloader) tak
tersentuh, ikatan slot ekor tak terputus offline, nol titik;
F4 mismatch nama DA2 tiga normalisasi, semua berarah
mengeraskan (default 02) atau mati di GPT, nol melonggarkan
build acuan — pasca-SLA di luar U, mengeraskan bukan titik
S_DA/Q_DA/E/U turun, hanya sudut longgar tak-pernah-masuk-
titik tertutup, pengecualian PMT/cabang/64B-tanpa-NUL/cert/
sboot-lock + kerapuhan default-0 build lain tetap. Net bukan
F1 negatif dan F2 positif saling membatalkan numerik:
keduanya di luar titik, membuangnya tak menggeser apa pun.
Koordinator: **kontrol K 5,85% [2,8–10,1 joint], unbrick
gratis U 0,437→0,44% [0,1–1,7 joint envelope longgar]**,
persis panel17. DeepSeek terkuat 3 ronde; Gemini angka benar
cacat label/frasa/tabel; Groq+Lightning nol suara 429.

## R1

- DeepSeek: semua nol titik, F1–F4 persis, aritmetika eksak,
  penentu decode wrap naik #4. Bersih.
- Gemini: nol titik; cacat label nama hilang, F1 "definitif",
  F3 "ekor GFH" longgar, net "saling menyeimbangkan" salah
  frasa, penentu bahan-baru/UART di atas decode wrap.
- Groq GPT-OSS+Qwen 429 TPD, Lightning 429 free-daily; nol
  suara, ketiganya tidak dipanggil lagi R2/R3.

Koreksi C1–C6: titik tetap bukan saling membatalkan; F1 bukti
negatif terbatas; F2 sisa gerbang dominan, DoS di luar K/U;
F3 ekor pasca-body bukan ekor GFH, L_slot tak tersentuh; F4
pasca-SLA nol titik turun, bukan mustahil; penentu titik di
atas ekor/kondisional, decode wrap #4, tumpang tindih donor
nilai marjinal bersyarat.

## R2

- DeepSeek: terima C1–C6 (C6 kualifikasi marjinal donor),
  tabel+aritmetika benar (U ditulis jumlah pendekatan 0,438%,
  union titik 0,437% tetap; envelope atas 1,7 vs jumlah ujung
  komponen 1,53 dicatat longgar), penentu persis.
- Gemini: terima C1–C6, penentu persis; tabel ngawur
  (B+E+U+L+R+"Lain-lain 0,847"=K, label Base/Exploit/Slot/
  Root salah), label nama hilang lagi. Sah angka K/U, bukan
  mekanisme.

## R3

- DeepSeek final bersih: terima D1–D4, tabel benar, penentu
  persis, vonis titik tetap.
- Gemini: terima D1–D4, angka+penentu benar; label K/U masih
  karangan ("Ketersediaan Gerbang"/"Utilitas"), vonis longgar.
  Sah sebagai angka, bukan label/mekanisme.

## Sintesis koordinator

- Titik tetap panel17: A1,8% [1–3], g2024 0,46, g_eff 0,55,
  B|DA1 7,5%, B4,125% (titik saja), **K5,85% [2,8–10,1 joint]**,
  S_pre0,20 S_DA0,09 Q_pre0,40 Q_DA0,36, E0,278%
  [0,05–1,1 joint envelope] + ΔE_rec≥0 tak-terkuantifikasi di
  luar titik/rumus/rentang, L0,13% [0,02–0,40] (slot0,10 ota0
  unlock0,03), R0,03%, **U0,44% [0,1–1,7 joint envelope
  longgar; jangan kutip presisi]**. Brutal17 = O1 tertutup
  sebagai peta (satu vtable init-time), O2 tertutup (WDT
  gugur wrap/TXWIN), diff slot nol dampak, mismatch
  mengeraskan pasca-SLA — nilainya keyakinan + daftar gerbang
  menyempit, bukan massa peluang.
- Sisa gerbang hidup persis: TXWIN gerbang HW akumulasi paket
  donor (bukan WDT, bukan callback paket6–8 yang ditemukan);
  wrap DA1 gerbang decode DRAM/DMA/chunk/isi dinamis donor
  (bukan WDT); ekor recovery urut bersyarat UVC host >
  .map > exFAT > HID > GPT gugur, union bukan jumlah;
  permukaan kondisional pasca-SLA policy-0 mayoritas + sw_id
  0/versi lunak/skip md1 + mismatch mengeraskan, cert
  root+hash+OTP+default-02 keras; ikatan slot ekor sig
  pertanyaan donor/BROM saja.
- Penentu berikutnya urut nilai (decode wrap naik, O1/O2
  keluar): (1) bukti tahap+identitas DA Phoenix (g→B→K/U,
  termurah lapangan); (2) donor segenerasi/uji DA2023
  (transportabilitas g_eff; bisa sekaligus uji #4/#5/#7,
  nilai marjinalnya bersyarat bukan aditif); (3) satu boot
  LK baca murni/observasi recovery (L_slot + gerbang ekor;
  termurah); (4) decode DRAM/DMA/chunk wrap donor (sisa
  gerbang wrap sesudah WDT gugur, sentuh B|DA1); (5) D5 uji
  host donor (gerbang UVC/HID, ekor saja); (6) state
  cmdline/sboot/lock/PMT unit; (7) verifikasi ekor slot
  donor/BROM; (8) bedah offline bahan BARU system/vendor sah
  + log UART. Penentu offline O1/O2/diff-slot/mismatch
  selesai, jangan diulang.
- Pelajaran panel: menutup gerbang penilaian (WDT) dan
  membuang upside karangan (O1) sama-sama bukan Δ numerik —
  titik hanya bergerak oleh bukti yang masuk komponennya;
  "berlawanan arah" di luar titik tidak saling membatalkan,
  keduanya nol. Groq 429 TPD + Lightning 429 harian lagi —
  jangan andalkan. DeepSeek max konsisten terkuat, token
  panel ini 50.206 tercatat, kumulatif 684.103.
