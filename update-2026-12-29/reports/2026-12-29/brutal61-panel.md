# Brutal61 — Panel emulasi handler: Δ0, U tetap 0,62% vs target ≥60% — 30 Des 2026

Offline, HP tidak disentuh, tanpa PoC/flash/kirim/beli/login.
Bahan fakta mentah: `brutal61-emulasi-handler.md` (handler
`0x2445C8`+poll `0x24542C`+tty `0x245494`+poll-count
`0x2456A8` dieksekusi berurutan Unicorn, stub IRQ/CSR/count/
DMA/state dinyatakan, usb_init tak dieksekusi); baseline
`brutal52-panel.md` K 14,07% U 0,62%, target user U ≥60%.
R1 fakta mentah tanpa vonis koordinator, dua arah diuji
jujur (konfirmasi bisa memangkas massa keraguan urutan vs
A sudah harga residual HW); turunan dihitung ulang eksak
Decimal koordinator. Cap: DeepSeek 14k, Gemini 8k,
Groq-gptoss 2,5k, Groq-qwen 900, OpenRouter 6k, NVIDIA cap
katalog teruji bergiliran 5 model (Ultra/laguna 2000,
nano-omni 4000, SuperVL/lightning 8000), Horde 2000,
OpenHands/MiniMax max3. Prompt R1 pendek (±4,6k char)
membuat SuperVL+nano-omni yang kosong di panel52 kini
menjawab. OpenHands dimatikan, port 8000 mati terverifikasi.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek
web (Pikir Mendalam) BELUM ada jawaban — menunggu
browser cloud parent** (`panel61-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt siap). Suara tak dikarang.
Gagal = file error di manifest, bukan suara.

Peserta R1: tujuh suara Δ0 (DeepSeek, Ultra, SuperVL,
nano-omni, lightning, OpenHands, MiniMax — dua terakhir
harness/model DeepSeek sama, bukan independen), satu
dissent laguna A→0,12%/U→0,78% gugur, Horde sampah bobot
nol, Gemini/Groq×2/OpenRouter 429. R2: DeepSeek terima
C1–C6, laguna tak koheren. R3: Groq-qwen verifikasi
aritmetika cocok persis. Bukti per anggota:
`panel61-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated):
R1 6.782 + R2 3.979 + OpenHands 24.027 = **tercatat panel
ini 34.788**; kumulatif 8.338.090 + 34.788 = **8.372.878**
+ tak tercatat (MiniMax/lama). Lainnya: Groq-qwen R3 714;
Groq-gptoss/Gemini/OpenRouter 0 (429); Horde 2.175; NVIDIA
Ultra 3.427, SuperVL 6.501, laguna 2.917+1.640, nano
3.251, lightning 8.889.

Definisi dikunci panel43–52: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×0,85×0,90 titik floor produk;
B=g×B|DA1; K=1-(1-A)(1-B); E=A·S_pre·Q_pre+B·S_DA·Q_DA;
U=1-(1-E)(1-L)(1-R); kondisional 0,98 bukan penggerak.
Anti-dobel penahan p(sesi) panel31+40–52 utuh; mekanisme
persis ≠ massa baru tanpa frekuensi berdenominator;
kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**Δ0 persis semua komponen; konfirmasi eksekusi
level-handler menaikkan kelas bukti gerbang bootstrap
(disassembly brutal23 → eksekusi berurutan brutal61),
bukan massa probabilitas. U final 0,62% [mekanis
0,202–1,278; envelope 0,1–2,0] eksak 0,6176377227799,
gap ke target 60% = 59,3823622772201pp (97,14× titik
baseline). A 0,05% [0,01–0,30], g 0,561, p(sesi) 0,94,
p(QMU) 0,35, B|DA1 25% [13–35] produk 25,1685,
B 14,025%, K 14,0679875%, S/Q 0,20/0,40/0,09/0,36,
E 0,45841%, L 0,13%, R 0,03%, kondisional 0,98 — semua
Δ0,00pp, rentang diam semua.** Alasan dua lapis: (1) pada
semua state tercapai offset RX tak pernah bertahan
antar-putaran (tty/poll-count menolkan tiap putaran,
pra-configured find_ep tak menemukan bulk, SETUP EP0
reset) — akumulasi hanya pada kontrol yang melanggar
gerbangnya sendiri (D preset configured=0+dev_count=4
yang tak tercapai karena SET_CONFIGURATION menyetel
keduanya bersama; E2 count stub 128 > maxpacket 64),
dan residual penentu (count HW, FIFO/NAK, IRQ nyata,
salin DMA sejauh count, usb_init nyata) persis yang
di-stub emulasi, yaitu pengecualian yang sudah dihargai
di A=0,05% — konfirmasi kode tak menambah/mengurangi
likelihood pecahnya HW itu tanpa denominator baru;
(2) sensitivitas mengunci materialitas: dU/dA =
0,0798720312, A=0 pun U hanya 0,6136441212199%
(Δ −0,00399360156pp), A=100% pun U 8,6008472412199% —
arah geser A mana pun tak menggerakkan U material.
Cacat gugur bagian itu saja (R2 C1–C6): laguna dissent
arah terbalik + angka/rentang karangan + aritmetika salah
(A=0,12% ⇒ U=0,6232287649639% bukan 0,78%; R2-nya A 0,12
tapi U baseline = tak koheren); DeepSeek salah cabang
residual HW ke DA/B (itu pengecualian di dalam A);
Ultra klaim HW pasti NAK count>maxpacket tak terbukti +
E disebut suku pre-DA (suku A hanya 0,004pp); SuperVL
salah salin D configured=1; lightning salah label
B|DA1=14,025%; OpenHands arah (i) terbalik; Horde
seluruh angka karangan. Vonis Δ0 mereka yang lain berdiri.

**Gerbang penentu menuju 60 tak berubah: produk bersama
B·S_DA·Q_DA di dalam E** (panel52 dipertahankan utuh:
E_min 59,93591308593139%, perlu B·S_DA·Q_DA ≥
0,599319130859314 vs kini 0,0045441 = 131,89×; A sempurna
pun U hanya 8,60%). Brutal61 nol kontribusi ke B, S_DA,
Q_DA sekaligus — lingkupnya murni gerbang A yang suku
maksimumnya di E hanya 0,004pp pada titik baseline.

## R1

Tujuh suara Δ0 semua komponen. DeepSeek/MiniMax/OpenHands/
SuperVL/nano-omni aljabar eksak cocok Decimal koordinator;
Ultra/lightning Δ0 dengan cacat label (C3/C4). Laguna
dissent satu-satunya, gugur C1. Horde sampah.
Gemini/Groq-gptoss/Groq-qwen/OpenRouter 429; web belum jawab.

## R2

- DeepSeek terima C1–C6 seluruhnya, Δ0 eksak,
  U 0,6176377227799%.
- Laguna label terima/tolak garbled, mempertahankan
  A=0,12% tanpa denominator sambil mengutip U baseline
  eksak (inkonsisten: A 0,12% ⇒ U 0,6232287649639%) —
  dissent gugur, bukan suara geser sah.

## R3

Groq-qwen verifikasi K/E/U + sensitivitas A=0/0,12%/100%
+ gap cocok persis Decimal koordinator; Δ≠0 tanpa
denominator ditolak. Gemini+OpenRouter 429 lagi.
Sintesis dari konvergensi R1 tujuh suara Δ0 + R2 DeepSeek
+ R3 Groq-qwen + hitung ulang koordinator.

## Sintesis koordinator

- Titik final = baseline panel52 persis: **K 14,07%
  [4,69–25,77 joint], U 0,62% [mekanis 0,202–1,278;
  envelope 0,1–2,0]**, Δ vs panel52 **semua 0,00pp**.
  Jangan kutip presisi; angka judgment terstruktur,
  bukan posterior terukur.
- Yang berubah hanya label/kelas bukti: gerbang akumulasi
  TXWIN tertutup kini dua lapis (disassembly brutal23 +
  eksekusi handler berurutan brutal61), koreksi alamat
  state EP0 `0x2759E4` (bukan `0x2694F0`, di luar jalur
  overflow maju), dan peta persis asumsi yang harus patah
  (kopling configured/dev_count, atau count HW >
  maxpacket) — keduanya di luar kode terbaca. Emulasi
  TXWIN berikutnya tak menambah bukti tanpa model HW MUSB
  sesungguhnya; jangan ulang emulasi handler/fungsi.
- Penentu berikutnya urut nilai/biaya (panel52
  dipertahankan, brutal61 tak mengubah urutan, butir
  emulasi handler panel52 selesai/dicoret): (1) bukti
  lapangan sesi berbayar yang sudah terjadi — capture/
  error/identitas-generasi DA/log ROM/customer/da_ver;
  (2) peta offline kandidat lolos-signer vs generasi
  pasangan; (3) cek LK/recovery read-only satu boot
  paket59; (4) audit monitor thread/struct-escape DA2 +
  siapa siapkan clock/reset HACC; (5) hunt terarah DA
  pasca-Nov2024 bernama + preloader oracle K2 + build
  pasca-patch pertama; (6) donor segenerasi diskriminator
  QMU; (7) dump BootROM MT6833 persis bila muncul.
  Qwen/DeepSeek web menunggu browser parent.
- Pelajaran panel: prompt R1 pendek menghidupkan dua
  suara NVIDIA yang mati cap di panel52 (SuperVL/nano)
  dengan token jauh lebih hemat (DeepSeek R1 6.782 vs
  51.575 panel52); dissent tunggal tanpa denominator +
  aritmetika salah gugur di R2 tanpa perlu suara tambahan.
  Token DeepSeek tercatat 34.788, kumulatif 8.372.878 +
  tak tercatat.
