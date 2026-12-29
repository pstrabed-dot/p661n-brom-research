# Brutal17 — Panel debat R1+R2+R3 atas hasil brutal16 — 29 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli. Bahan:
`brutal16-panel.md` (jangkar kontrol K 5,85% [2,8–10,1 joint],
unbrick gratis U 0,44% [0,1–1,7 joint longgar]),
`brutal16-gpt-cve.md` (GPT rentan terbukti, same-disk),
`brutal16-hid-uvc.md` (HID/UVC bersyarat host),
`brutal16-da2-seclib.md` (seclib sw_id 0), `brutal16-cakupan-sisa.md`
(audit sisa). Transkrip `panel17-raw/` (prompt-r1/r2/r3,
keluaran+meta per peserta, `run_panel17.py`). Materi publik
anonim, tanpa token/data pribadi, prompt hanya
gerbang/probabilitas.

Peserta+setting: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router reasoning_effort=max (3/3 keluar); Gemini
`gemini-3-flash-preview` thinkingLevel=high (3/3); Groq
`openai/gpt-oss-120b`+`qwen/qwen3.8-27b` reasoning_effort=high
(R1 GPT-OSS keluar, Qwen kosong cap reasoning 16.384; R2
keduanya 429 TPD — sesudah 429 Groq tidak dipanggil lagi R3);
OpenRouter `nvidia/nemotron-3.5-lightning:free`
reasoning.effort=max (R1 kosong cap 16.000 completion tanpa
keluaran; R2 429 free-models-per-day — tidak dipanggil lagi
R3). Label nama disuntik runner.

Token DeepSeek (100M sekali pakai, usage estimated): R1 47.344 +
R2 10.634 + R3 13.587 = **71.565**; kumulatif tercatat
562.332+71.565 = **633.897**. Lainnya: Gemini 17.720; Groq
GPT-OSS 17.251, Qwen 20.172 tanpa keluaran; Lightning 20.242
tanpa keluaran.

Definisi dikunci: A kontrol pra-DA; g2024/g_eff gerbang signer
DA1; B=g_eff×B|DA1; K=1-(1-A)(1-B);
E=A·S_pre·Q_pre+B·S_DA·Q_DA; L=L_slot+L_ota+L_unlock;
R replay capture seunit; U=1-(1-E)(1-L)(1-R). SLA berbayar di
luar U. ΔE_rec≥0 tak-terkuantifikasi di luar titik/rumus dan
tidak diklaim tertampung rentang joint. Kontrol vs unbrick
terpisah; karangan gugur.

## Vonis

**Brutal16 tidak menggeser titik kontrol maupun unbrick;
komposisi ekor recovery berubah dua arah.** Empat fakta: F1 GPT
CVE-2026-143295 rentan terbukti disassembly Image acuan
(cek starting-vs-ending absen, underflow) dan pemicu SD
deterministik, tetapi dampak same-disk kartu penyerang sendiri,
nol jalur storage internal/signature — kandidat keluar total
dari ΔE_rec untuk unbrick (mount/picker GPT bogus tak teruji
hanya manifestasi SD), nol titik, titik/rentang U tidak boleh
turun karena ekor tak pernah masuk titik/rentang; F2 UVC
CVE-2024-53104 OOB-write probe plug-and-parse tanpa
menu/signature masuk puncak ekor kualitatif BERSYARAT recovery
tercapai + host menyala (`tran_otg_enable` default 0, hanya
probe bootmode≠0, init recovery tak menulis sysfs, bootmode
recovery tak diketahui), HID CVE-2024-50302 leak lemah di bawah
.map karena `INIT_ON_ALLOC_DEFAULT_ON=y`, keduanya rentan
versi/SPL/config saja (backport per-fungsi tak terbantah, beda
GPT/exFAT), offset nol — nol titik tanpa
P(recovery)/P(host)/P(backport-absen)/P(primer→kontrol)/
P(kontrol→tulis); F3 seclib DA2 sw_id 104/104=0, versi storage
gagal=0, skip-list md1 hanya kondisional pasca-SLA berbayar:
policy-0 mayoritas sudah unsigned jadi nilai tambah nol,
daftar 02 lintas-partisi hanya menulis image sah partisi lain
(hash mengikat isi) = salah-partisi/DoS bukan unbrick, versi
lunak vs OTP keras — bukan S_DA/Q_DA gratis, DA1 lolos tanpa
SLA tidak membuka DA2; F4 audit cakupan menutup peta, sisa
offline O1 TXWIN function-pointer satu-satunya menyentuh titik
A (magnitudo sebelum bedah karangan), O2 WDT gerbang sesi A/B,
kanal administratif bukti unit nol jadi L_unlock tetap.
Koordinator: **kontrol K 5,85% [2,8–10,1 joint], unbrick
gratis U 0,437→0,44% [0,1–1,7 joint envelope longgar]**,
persis panel16. DeepSeek terkuat 3 ronde; Gemini angka benar
cacat label/mekanisme/penentu; GPT-OSS R1 cacat urutan ekor/
komponen/penentu lalu 429; Qwen+Lightning nol keluaran.

## R1

- DeepSeek: semua nol titik, GPT keluar ekor, UVC naik
  bersyarat/HID turun, union bukan jumlah, sw_id persis,
  penentu Phoenix>donor>LK>D5 naik. Cacat kecil: O8/O9 tertukar
  label, exFAT "pemicu nyata" longgar (free pertama nyata,
  double-free ENOMEM).
- Gemini: nol titik; cacat urutan ekor tanpa UVC dan GPT masih
  di ekor, GPT diklaim di dalam amplop joint ΔE_rec, lintas-
  partisi "gagal hash" salah mekanisme, mismatch nama DA2
  disamakan OID.7, serangan korelasi g_eff×B|DA1 (B|DA1
  kondisional definisi), penentu "Phoenix TXWIN fptr" campur +
  donor hilang, g/S/Q ditulis %.
- GPT-OSS: nol titik; cacat urutan UVC>HID>exFAT>.map, WDT ke
  L_slot/L_unlock salah komponen, penentu tanpa Phoenix/donor/
  LK, O1 "naik signifikan" karangan, S/Q pasca-SLA salah label,
  "union≤1,643%" salah label envelope.
- Qwen kosong cap 16.384; Lightning kosong cap 16.000.

Koreksi C1–C6: titik/rentang tetap, ekor di luar keduanya;
urutan ekor bersyarat UVC(host)>.map>exFAT>HID>GPT gugur, host
mati ekor lebih lemah panel16; F3 kondisional pasca-SLA saja;
O1→A magnitudo karangan, O2 gerbang sesi, L_unlock tetap,
mismatch≠OID.7; penentu Phoenix>donor>LK>D5>O1>sistem/UART;
label/satuan, kosong=nol suara.

## R2

- DeepSeek: terima C1–C6 persis, tabel+aritmetika eksak,
  urutan ekor+penentu persis.
- Gemini: terima C1–C6, angka benar; label sisa E "Eksploit",
  L "Celah", O1 "primitif hardware".
- Groq GPT-OSS+Qwen 429 TPD, Lightning 429 free-daily; nol
  suara, ketiganya tidak dipanggil lagi R3.

## R3

- DeepSeek final bersih: konfirmasi, tabel benar (U ditulis
  pendekatan jumlah E+L+R dengan catatan pembulatan; rumus
  union titik 0,437% tetap), ekor+penentu persis.
- Gemini: angka titik/rentang benar tapi label/formula ngawur
  (A "Auth", B "BROM/DA1", E memuat +ΔE_rec, U=(K·E)+L−R,
  klaim O1 "bypass autentikasi", penentu O1/D5 tertukar dari
  C5). Sah sebagai angka, bukan mekanisme.
- Groq+Lightning tidak dipanggil (429 R2), nol suara R3.

## Sintesis koordinator

- Titik tetap panel16: A1,8% [1–3], g2024 0,46, g_eff 0,55,
  B|DA1 7,5%, B4,125% (titik saja), **K5,85% [2,8–10,1 joint]**,
  S_pre0,20 S_DA0,09 Q_pre0,40 Q_DA0,36, E0,278%
  [0,05–1,1 joint envelope] + ΔE_rec≥0 tak-terkuantifikasi di
  luar titik/rumus/rentang, L0,13% [0,02–0,40] (slot0,10 ota0
  unlock0,03), R0,03%, **U0,44% [0,1–1,7 joint envelope
  longgar; jangan kutip presisi]**. Brutal16 = satu kandidat
  ekor ditutup total (GPT same-disk), satu primer tulis
  bersyarat host masuk puncak ekor (UVC), peta seclib DA2
  tuntas kondisional, audit cakupan — nilainya komposisi ekor
  dan keyakinan, bukan massa peluang baru dua arah.
- Ekor hidup tersisa urut bersyarat: **UVC bila host menyala >
  baca-arbitrer .map ke verifier > exFAT ENOMEM/DoS > HID leak
  lemah > GPT gugur**, semua belakang gerbang recovery sama
  (host vs menu SD sub-gerbang beda), union bukan jumlah. Bila
  host mati ekor lebih lemah dari panel16; bila host hidup
  puncak ekor lebih kuat kualitatif dari panel16. Net tak
  terkuantifikasi. Permukaan kondisional pasca-SLA kini persis:
  policy-0 unsigned mayoritas + sw_id 0/versi lunak/skip md1 di
  daftar 02 dan modem, cert root+hash+OTP tetap keras.
- Penentu berikutnya urut nilai (D5/O1 masuk, berubah dari
  panel16): (1) bukti tahap+identitas DA Phoenix (g→B→K/U,
  termurah lapangan); (2) donor segenerasi/uji DA2023
  (transportabilitas g_eff); (3) satu boot LK baca murni/
  observasi recovery (L_slot + gerbang ekor; termurah);
  (4) D5 uji host donor (gerbang UVC/HID; naik karena F2 tapi
  ekor saja, di bawah penentu titik); (5) O1 bedah offline
  TXWIN function-pointer (sentuh A, magnitudo karangan, tak
  memutuskan primitif HW); (6) bedah offline bahan BARU
  system/vendor sah + log UART. Penentu offline GPT/HID/UVC
  versi/seclib antarmuka selesai, jangan diulang; FUSE/VFAT
  per-CVE dan bignum seclib internal sisa peta saja.
- Pelajaran panel: "rentan terbukti deterministik" (GPT) dan
  "primer tulis plug-and-parse" (UVC) sama-sama bukan massa
  gratis — yang satu mentok batas dampak same-disk, yang lain
  mentok gerbang host+recovery dan offset; ekor berubah dua
  arah tidak menggeser titik yang tak pernah memuat ekor.
  Groq 429 TPD lagi, Lightning kosong cap lalu 429 harian —
  jangan andalkan. DeepSeek max konsisten terkuat, token panel
  ini 71.565 tercatat, kumulatif 633.897.
