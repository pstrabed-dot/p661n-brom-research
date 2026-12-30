# Brutal19 — Panel debat R1+R2+R3 atas 4 sudut brutal19 — 29 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli, tanpa
payload. Bahan fakta mentah (bukan vonis koordinator):
`brutal19-seclib-asn1.md`, `brutal19-da1-da2-sisa.md`,
`brutal19-recovery-vendor.md`, `brutal19-lateral.md` + ledger
ledger aio-hardbrick. Jangkar panel18: kontrol
K 5,85% [2,8–10,1 joint], unbrick gratis U 0,44% [0,1–1,7 joint
envelope longgar]. Transkrip `panel19-raw/` (prompt-r1/r2/r3,
keluaran+meta per peserta, `run_panel19.py`). Materi ke panel
hanya teknis publik anonim unit brick, tanpa nama/token.

Peserta+setting: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router reasoning_effort=max (R1+R2+R3 keluar;
R3 terpotong tengah D4, usage kosong); Groq
`openai/gpt-oss-120b` reasoning_effort=high (R1 keluar, R2 429
TPD — tidak dipanggil lagi); Groq `qwen/qwen3.8-27b` high (R1
HTTP200 tapi kosong: 16.384 token reasoning habiskan budget;
R2 gagal setting koordinator max_tokens 32768 > cap model
16384, lalu Groq 429 — nol suara); Gemini
`gemini-3-flash-preview` thinkingLevel=high R1 429 kuota —
tidak dipanggil lagi; OpenRouter
`nvidia/nemotron-3-ultra-550b-a55b:free` reasoning.effort=max
R1 gagal lalu fallback lightning 429 free-models-per-day —
tidak dipanggil lagi. Suara final tipis: DeepSeek penuh,
GPT-OSS R1 diagnostik, tiga lainnya nol suara (bukan dukungan
maupun penolakan).

Token DeepSeek (100M sekali pakai, usage estimated): R1 85.054
(615 dtk, reasoning 312.828 char — jauh di atas panel18) + R2
13.134 + R3 usage kosong tak tercatat (reasoning 19.694 char)
= **98.188 tercatat**; kumulatif 684.103+98.188 = **782.291**
+ R3 tak tercatat. Lainnya: GPT-OSS R1 12.062; Qwen R1 18.844
tanpa keluaran; Gemini/OpenRouter nol keluaran (429).

Definisi dikunci: A kontrol pra-DA (TXWIN); g2024/g_eff gerbang
signer DA1; B=g_eff×B|DA1; K=1-(1-A)(1-B);
E=A·S_pre·Q_pre+B·S_DA·Q_DA; L=L_slot+L_ota+L_unlock;
R replay EMSG bila capture seunit ada (replay-nya gratis,
termasuk capture dari sesi berbayar yang sudah terlanjur jalan;
definisi ketat nol-riwayat-berbayar memberi U 0,407%);
U=1-(1-E)(1-L)(1-R). SLA berbayar di luar U. ΔE_rec≥0
tak-terkuantifikasi di luar titik/rumus/rentang. Baru panel19:
H_hwinit tak-terkuantifikasi (di bawah), juga di luar
titik/rumus/rentang, tumpang tindih B|DA1 tak diketahui —
jangan dijumlah ke mana pun. Kontrol vs unbrick terpisah;
karangan gugur.

## Vonis

**Brutal19 tidak menggeser titik/rentang kontrol maupun
unbrick; tidak ada rantai free-unbrick terlewat yang lolos
gerbang.** Empat sudut semuanya berhenti di gerbang yang sama:
(A) cacat ASN.1 nyata PL+DA2 (desync TBS/OID, DER-length tanpa
batas/wrap, GFH offset, OID memcmp) tapi taint storage/
pasca-SLA saja, host pra-auth hanya sig DA PSS ketat (e cert
tak dipakai) + OAEP bersih — nol titik; (B) DA1
environment/hw_init permukaan host-recv pra-registry yang
terbukti reachable, primitif+konsumen driver belum — masuk
sebagai ekor H_hwinit tak-terkuantifikasi sejajar ΔE_rec, nol
titik; `set_rsc_info` tembus img_auth 256B/panggilan tapi
pasca-SLA — nol titik U, nilai persistence saja bila SLA sudah
dibayar; (C) parser recovery sisa pasca-signature/state,
modul vendor 0/197 signed tapi loader ramdisk bertanda tangan
saja — nol titik; (D) lateral SCP/TEE/eSIM/RTC/OAEP-oracle
mati gerbang/target — nol titik. Koordinator: **kontrol
K 5,85% [2,8–10,1 joint], unbrick gratis U 0,44% [0,1–1,7
joint envelope longgar; komponen tertulis maks 1,525%]**,
persis panel18. Nilai brutal19 = peta tertutup (ASN.1 DA2 =
PL, tahap pra-registry DA1, isi handler pasca-SLA, parser
sisa recovery, lateral) + satu ekor baru H_hwinit + koreksi
transparansi envelope, bukan massa peluang.

## R1

- DeepSeek: tidak ada rantai free end-to-end baru; tabel
  gerbang per kandidat persis laporan (ASN.1 pasca-SLA/storage,
  set_rsc_info pasca-SLA, modul tanpa jalur muat, recovery
  crash≠tulis, OAEP tanpa target, lateral mati); aritmetika
  eksak terverifikasi koordinator (K 5,85075%, E 0,27765%,
  U 0,43717%); kontribusi sah: (i) Umax komponen tertulis
  1,525% ≠ envelope 1,7% — selisih tidak boleh diklaim
  menampung ΔE_rec; (ii) envelope K/E bukan turunan A[1–3]
  saja (A saja K 5,08–7,00%); (iii) hw_init kandidat
  undercount; (iv) R definisi. Cacat: mempertanyakan
  reachability hw_init (sebenarnya terbukti host-recv, koreksi
  C3); penentu donor TXWIN di atas bukti lapangan murah
  (koreksi C6).
- GPT-OSS: 7 rantai spekulatif, titik K≈5,9/U 0,44 searah
  jangkar, tapi rantai + aritmetika cacat — gugur eksplisit
  di R2 C1/C2 (di bawah). Kontribusi sah: nol rantai; hanya
  konfirmasi arah titik.
- Qwen kosong, Gemini 429, OpenRouter 429; nol suara.

Koreksi C1–C6 (diverifikasi balik ke laporan brutal19):
C1 rantai GPT-OSS 1/3/6/7 gugur taint (ASN.1 DA2 bukan
pra-SLA — seclib §1/§9.5; set_rsc_info di belakang registry
SLA — da1-da2-sisa handler pasca-SLA; modul tanpa jalur mount
host — recovery-vendor §7; out_len=0xFFFFFFFF gagal cap,
pemanggil cek error, bukan memcpy flag — seclib §4.3);
rantai 4 fallback/scratch-partition, rantai 2 flag
require-SLA hw_init + len_byte=0 write-overflow = karangan
(terbukti hanya baca [alloc+8] — da1-da2-sisa hw_init);
rantai 5 OAEP oracle≠forge, tanpa target nol hasil, latch
1/sesi (lateral §10). C2 aritmetika GPT-OSS: Umax 1,71%
salah (0,9889 keliru; benar 1,525%), baris A K 4,3–6,9 salah
label (A+g_eff bergerak; A saja 5,08–7,00%), label S/Q + L
slot0 karangan. C3 hw_init/environment terbukti host-recv
pra-registry DA1 (magic+recv field; SLA gerbang DA2) — belum
terbukti primitif+konsumen, jadi ekor H_hwinit. C4 envelope
joint panel lama, kritik transparansi sah, titik tak batal;
1,7 tak tercapai komponen tertulis, selisih bukan penampung
ekor. C5 R definisi panel lama dipertahankan (U 0,44; ketat
0,407). C6 set_rsc_info pasca-SLA nol titik; bukti lapangan
panel18 termurah di atas donor TXWIN.

## R2

- DeepSeek: terima C1–C6 semua; klasifikasi H_hwinit ekor
  tak-terkuantifikasi sejajar ΔE_rec, jangan jumlah ke
  E/K/U/Umax; tidak ada rantai free tersisa (sisa kandidat
  A/B terhitung + permukaan DA1 pra-SLA); K/U final titik
  tetap, definisi R lama; penentu lapangan → TXWIN donor →
  hw_init. Cacat label: "komponen bergerak brutal19 A/E/L"
  (rentang warisan, koreksi D2).
- GPT-OSS 429 TPD, Qwen gagal setting lalu Groq 429; nol
  suara R2, tidak dipanggil lagi.

## R3

- DeepSeek: terima D1 (titik tetap, dua ekor terpisah di luar,
  H_hwinit jangan jumlah ke B|DA1), D2 (label R2 ditarik),
  D3 (suara final tipis, nol suara bukan dukungan/penolakan),
  D4 sebagian (terpotong tengah kalimat urutan penentu —
  diterima sejauh terbaca, sisanya vonis koordinator).

## Sintesis koordinator

- Titik tetap panel18: A1,8% [1–3], g2024 0,46, g_eff 0,55,
  B|DA1 7,5%, B4,125% (titik saja), **K5,85% [2,8–10,1
  joint]**, S_pre0,20 S_DA0,09 Q_pre0,40 Q_DA0,36, E0,278%
  [0,05–1,1 joint envelope] + ΔE_rec≥0 + H_hwinit≥0?
  (magnitudo/tumpang-tindih B tak diketahui) keduanya
  tak-terkuantifikasi di luar titik/rumus/rentang,
  L0,13% [0,02–0,40] (slot0,10 ota0 unlock0,03), R0,03%,
  **U0,44% [0,1–1,7 joint envelope longgar; komponen
  tertulis 0,100–1,525%; jangan kutip presisi]**. Brutal19 =
  ASN.1 PL+DA2 peta tuntas storage/pasca-SLA, DA1 pra-registry
  permukaan terbukti primitif belum, set_rsc_info pelemah
  policy pasca-SLA, recovery parser sisa + modul/DTB peta
  tertutup, lateral nol baru — nilainya keyakinan + ekor
  H_hwinit terdaftar, bukan massa peluang dua arah.
- Sisa gerbang hidup persis panel18 + H_hwinit: TXWIN gerbang
  HW akumulasi paket donor; wrap DA1 gerbang decode
  DRAM/DMA/chunk/isi dinamis donor; hw_init gerbang
  primitif+konsumen driver (ufs_provision/skip_erase/
  dram-addr/charger/malloc(0) belum tuntas offline); ekor
  recovery ΔE_rec urut UVC host > .map > exFAT > HID > GPT
  gugur, union bukan jumlah; permukaan kondisional pasca-SLA
  policy-0 mayoritas + sw_id 0/versi lunak/skip md1 +
  mismatch mengeraskan + set_rsc_info tanpa policy (semua
  pasca-SLA, nol U), cert root+hash+OTP+default-02 keras,
  ASN.1 desync pasca-SLA/storage; ikatan slot ekor sig
  pertanyaan donor/BROM saja.
- Penentu berikutnya urut nilai/biaya (H_hwinit offline naik,
  set_rsc_info turun keluar daftar free): (1) bukti
  tahap+identitas DA sesi berbayar gagal + capture EMSG
  ada/tidak (g→B→K/U + R, termurah lapangan); (2) donor
  segenerasi/uji DA2023 (transportabilitas g_eff); (3) satu
  boot LK baca murni/observasi recovery (L_slot + ΔE_rec,
  termurah); (4) decode DRAM/DMA/chunk wrap donor (B|DA1);
  (5) tuntas konsumen hw_init/environment offline
  (H_hwinit, murah); (6) uji host donor TXWIN + UVC/HID
  (A + ekor); (7) state cmdline/sboot/lock/PMT unit;
  (8) bedah offline bahan BARU + log UART. set_rsc_info/pir
  hanya bila SLA sudah dibayar. Bedah ASN.1/recovery-sisa/
  lateral brutal19 selesai, jangan diulang.
- Pelajaran panel: fakta mentah tanpa vonis memancing rantai
  karangan dari model lemah (GPT-OSS 7 rantai, semua gugur
  taint/aritmetika) — verifikasi balik ke laporan wajib;
  DeepSeek max tetap terkuat tapi R1 85rb token (prompt fakta
  panjang) — R2/R3 padat menekan ke 13rb/tak tercatat;
  Groq TPD + Gemini kuota + OpenRouter free-daily habis
  bersamaan — suara panel menyempit ke DeepSeek, labeli
  tipis. Token panel ini 98.188 tercatat + R3 kosong,
  kumulatif 782.291 + R3.
