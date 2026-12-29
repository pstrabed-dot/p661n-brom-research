# Brutal16 — Panel debat R1+R2+R3 atas hasil brutal15 — 29 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli. Bahan:
`brutal15-panel.md` (jangkar kontrol K 5,85% [2,8–10,1 joint],
unbrick gratis U 0,44% [0,1–1,7 joint]), `brutal15-exfat-cve.md`
(exFAT rentan terbukti, reachability turun), `brutal15-map-parser.md`
(overflow .map gugur), `brutal15-da2-verify-chain.md` (DA2 policy-0
tanpa verifikasi, pasca-SLA). Transkrip `panel16-raw/`
(prompt-r1/r2/r3, keluaran+meta per peserta, `run_panel16.py`).
Materi publik anonim, tanpa token/data pribadi, prompt hanya
gerbang/probabilitas.

Peserta+setting: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router reasoning_effort=max (R1 dua kali kosong HTTP 200 tanpa
usage, retry ketiga keluar; R2/R3 keluar); Gemini
`gemini-3-flash-preview` thinkingLevel=high (3/3); Groq
`openai/gpt-oss-120b`+`qwen/qwen3.8-27b` reasoning_effort=high
(R1 GPT-OSS keluar, Qwen kosong cap reasoning 16.384; R2 keduanya
429 TPD — sesudah 429 Groq tidak dipanggil lagi R3); OpenRouter
`nvidia/nemotron-3.5-lightning:free` reasoning.effort=max (3/3).
Label nama disuntik runner.

Token DeepSeek (100M sekali pakai, usage estimated): R1 38.753 +
R2 25.217 + R3 9.467 = **73.437**; kumulatif tercatat
488.895+73.437 = **562.332** (dua percobaan kosong R1 tanpa usage
tidak terhitung, konsumsi nyatanya tak diketahui). Lainnya:
Gemini 16.100; Groq GPT-OSS 15.348, Qwen 19.744 tanpa keluaran;
Lightning 38.241.

Definisi dikunci: A kontrol pra-DA; g2024/g_eff gerbang signer
DA1; B=g_eff×B|DA1; K=1-(1-A)(1-B);
E=A·S_pre·Q_pre+B·S_DA·Q_DA; L=L_slot+L_ota+L_unlock;
R replay capture seunit; U=1-(1-E)(1-L)(1-R). SLA berbayar di
luar U. ΔE_rec≥0 tak-terkuantifikasi di luar titik/rumus.
Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**Brutal15 tidak menggeser titik kontrol maupun unbrick, dan
melemahkan ekor recovery.** Tiga fakta: F1 exFAT CVE-2025-38206
rentan terbukti disassembly Image acuan (free tanpa NULL,
backport terbantah) tapi double-free menuntut load_default gagal
≈ENOMEM 128 KiB di luar kendali kartu SD, free kedua
kill_sb/delayed_free belum terpetakan, dampak publik DoS —
subkomponen keberadaan bug naik, reachability turun, massa tak
terkuantifikasi, nol titik, titik/rentang U tidak boleh turun
karena ekor tak pernah masuk titik dan 1,7% tak diklaim memuat
ekor; F2 overflow parser .map gugur total (aritmetika terikat,
block_size pembagi 65536, file_size≤16 GiB, wrap alias nol
jangkauan baru), sisa ΔE_rec = baca-arbitrer O_RDONLY ke verifier
+ DoS kecil, satu keluarga ekor union≤jumlah dengan F1 di gerbang
recovery sama, nol titik; F3 DA2 policy-0 tanpa verifikasi image
mayoritas partisi (boot/vendor_boot/vbmeta/super/dll, img_auth=1
hanya daftar 02 pada sboot=1 & lock≠3, hash_binding/dl_forbidden
tak pernah 1, chunk parsial tanpa rollback, cert_file tulis
storage tanpa verifikasi setter) hanya terdaftar sesudah
sla_verify berbayar = nilai kondisional pasca-SLA di luar U,
bukan S_DA/Q_DA gratis (Q_DA kondisional kontrol B, DA1 lolos
tanpa SLA memberi B tapi policy-0 tetap tak bisa dipakai), nol
titik. Koordinator: **kontrol K 5,85% [2,8–10,1 joint], unbrick
gratis U 0,437→0,44% [0,1–1,7 joint envelope longgar]**,
persis panel15. DeepSeek terkuat 3 ronde; Gemini bersih angka,
cacat label/komponen penentu; GPT-OSS R1 cacat ekor/endpoint/
E_min lalu 429; Lightning salah definisi S/Q, label terbalik,
salinan; Qwen nol keluaran.

## R1

- DeepSeek (retry ketiga): semua nol titik, F1 dua subkomponen
  persis, F2 kandidat hilang, F3 kondisional, union ekor,
  aritmetika eksak, catatan U atas 1,7% envelope longgar
  (union endpoint 1,643%). Cacat: envelope B[1,8–7,3] produk
  endpoint dilabeli joint.
- Gemini: nol titik semua, tabel benar; cacat B[2,8–7,3] salah
  batas, cert_file "buffer RAM", penentu uji SD panik/audit
  proinfo tak tersedia + securitycom salah tempat L_unlock.
- GPT-OSS: arah nol titik benar tapi F2 ΔE_rec "menambah bug
  nyata" terbalik, R orde 10⁻⁴% karangan, B[1,8–7,3] endpoint,
  serangan E_min 0,138% (S/Q titik dianggap hard bound, B_min
  endpoint, U_min aritmetika salah), penentu TXWIN uji perangkat
  + klaim A≈0⇒U orde 10⁻³% salah.
- Lightning: nol titik tapi S_DA/Q_DA "nol tanpa SLA, E dari A
  saja" salah definisi, B dikaitkan SLA, penentu masih memuat
  rantai DA2 yang selesai. Qwen kosong cap.

Koreksi C1–C6: rentang B endpoint gugur (B titik saja); F2
kandidat hilang bukan menambah, R karangan + E_min gugur;
definisi S/Q/B vs SLA diluruskan; cert_file storage + penentu
karangan Gemini gugur; TXWIN bukan penentu tersedia; 1,7%
envelope longgar catatan presisi saja.

## R2

- DeepSeek: terima C1–C6 persis, tabel joint benar, urutan
  nilai baru (1)>(3)>(2)>(4)>(5). Cacat kecil: penentu (4)
  bahan baru dilabeli penutup F3 (sebenarnya penulis reason
  anti-crack, tail).
- Gemini: terima C1–C6, angka benar; label cacat (R "crash
  recovery", g identitas perangkat), penentu donor→S/Q dan
  bahan baru→sboot/lock salah komponen.
- Lightning: terima C1–C6 isi, tabel benar; C3 isi membalik
  diri, penentu (3)/(4) salah komponen.
- GPT-OSS+Qwen 429 TPD, nol suara.

Koreksi M1–M4: label/komponen penentu diluruskan; urutan nilai
penentu berubah karena ekor recovery melemah — donor/DA2023
(lever g/B/K/U) naik di atas boot LK (L_slot+gerbang ekor,
termurah); kosong/429=nol suara.

## R3

- DeepSeek final bersih: terima M1–M4, A1,8 B4,125 K5,85
  E0,278 L0,13 R0,03 U0,437→0,44, status F1–F3 + urutan M3
  persis.
- Gemini: terima M1–M4, angka benar; label sisa (S/Q "skill &
  quality", vonis U "didominasi L" padahal E0,278>L0,13).
- Lightning: salinan tabel benar; label M2/M4 "tolak" isi
  terima (terbalik), vonis paragraf ngawur (F1/F2 "gugur dari
  union", U "kondisional pasca-SLA"). Sah sebagai angka,
  bukan temuan.
- Groq tidak dipanggil (429 R2), nol suara R3.

## Sintesis koordinator

- Titik tetap panel15: A1,8% [1–3], g2024 0,46, g_eff 0,55,
  B|DA1 7,5%, B4,125% (titik saja), **K5,85% [2,8–10,1 joint]**,
  S_pre0,20 S_DA0,09 Q_pre0,40 Q_DA0,36, E0,278%
  [0,05–1,1 joint envelope] + ΔE_rec≥0 tak-terkuantifikasi di
  luar titik/rumus, L0,13% [0,02–0,40] (slot0,10 ota0
  unlock0,03), R0,03%, **U0,44% [0,1–1,7 joint envelope
  longgar; union endpoint atas 1,643%, jangan kutip presisi]**.
  Brutal15 = dua kandidat ekor recovery ditutup/dilemahkan
  (overflow .map gugur, exFAT reachability turun) + peta
  verifikasi DA2 tuntas; nilainya keyakinan dan ekor yang
  menyempit kualitatif — bukan massa peluang baru, dan bukan
  alasan menurunkan titik/rentang angka.
- Ekor hidup tersisa: keluarga recovery saja, lebih lemah dari
  panel15 — baca-arbitrer .map ke verifier + bug exFAT nyata
  berpemicu ENOMEM + DoS kecil, semua belakang gerbang
  recovery/menu SD/loan/anti-crack yang sama, union bukan
  jumlah. Permukaan kondisional pasca-SLA kini persis:
  policy-0 unsigned-flash mayoritas partisi di level DA2
  (AVB boot urusan lain), img_auth daftar 02 bersyarat state.
- Penentu berikutnya urut nilai (BERUBAH dari panel15):
  (1) bukti tahap+identitas DA Phoenix (g→B→K/U);
  (2) donor segenerasi/uji DA2023 (transportabilitas g_eff);
  (3) satu boot LK 6 command baca murni/observasi recovery
  (L_slot kondisional + gerbang ekor; termurah);
  (4) bedah offline bahan BARU system/vendor sah (penulis
  reason anti-crack) — tail saja; (5) log UART diagnosis.
  Penentu offline .map/exFAT/verifikasi DA2 selesai, jangan
  diulang.
- Pelajaran panel: "rentan terbukti" dan "policy-0 tanpa
  verifikasi" adalah dua frasa yang paling mudah dibaca sebagai
  massa gratis padahal gerbangnya (ENOMEM di luar kartu, SLA
  berbayar) menelan semuanya; ekor melemah tidak menurunkan
  titik yang tak pernah memuat ekor. Groq: GPT-OSS beroutput
  sekali lalu 429 TPD, Qwen kosong cap lalu 429 — jangan
  andalkan. Lightning salah definisi/label terbalik/salinan.
  DeepSeek max konsisten terkuat, token panel ini 73.437
  tercatat, kumulatif 562.332 (+kosong R1 tak terhitung).
