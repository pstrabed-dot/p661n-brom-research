# Brutal20 — Panel debat R1+R2+R3 atas 4 sudut brutal20 — 29 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli, tanpa
payload. Bahan fakta mentah (bukan vonis koordinator):
`brutal20-hwinit-konsumen.md`, `brutal20-seclib-isi.md`,
`brutal20-txwin-endgame.md`, `brutal20-lk-sisa.md` + ledger
ledger aio-hardbrick. Jangkar panel19: kontrol
K 5,85% [2,8–10,1 joint], unbrick gratis U 0,44% [0,1–1,7 joint
envelope longgar]. Transkrip `panel20-raw/` (prompt-r1/r2/r3,
keluaran+meta per peserta, `run_panel20.py`). Materi ke panel
hanya teknis publik anonim unit brick, tanpa nama/token.

Peserta+setting: DeepSeek `hms/deepseek-v4.1-flash-free` via
9Router reasoning_effort=max (R1+R3 keluar;
R2 max HTTP200 kosong usage kosong, retry high keluar); Groq
`openai/gpt-oss-120b` reasoning_effort=high (R1 keluar, R2 429
TPD — tidak dipanggil lagi); Groq `qwen/qwen3.8-27b` high
max_tokens=16384 (R1 HTTP200 tapi kosong: 16.384 token
reasoning habiskan budget — nol suara); Gemini
`gemini-3-flash-preview` thinkingLevel=high R1 429 kuota
harian — tidak dipanggil lagi; OpenRouter ultra
`nvidia/nemotron-3-ultra-550b-a55b:free` reasoning.effort=max
gagal lalu fallback lightning 429 free-models-per-day —
tidak dipanggil lagi. Suara final tipis: DeepSeek penuh,
GPT-OSS R1 diagnostik, tiga lainnya nol suara (bukan dukungan
maupun penolakan).

Token DeepSeek (100M sekali pakai, usage estimated): R1 24.037
(180 dtk, reasoning 73.883 char) + R2 8.732 tercatat (percobaan
max pertama kosong, usage tak tercatat) + R3 3.800
= **36.569 tercatat**; kumulatif 782.291+36.569 = **818.860**
+ R3 panel19 tak tercatat + R2-max-kosong panel20 tak
tercatat. Lainnya: GPT-OSS R1 15.628; Qwen R1 19.031 tanpa
keluaran; Gemini/OpenRouter nol keluaran (429).

Definisi dikunci: A kontrol pra-DA (TXWIN); g2024/g_eff gerbang
signer DA1; B=g_eff×B|DA1; K=1-(1-A)(1-B);
E=A·S_pre·Q_pre+B·S_DA·Q_DA; L=L_slot+L_ota+L_unlock;
R replay EMSG bila capture seunit ada (replay-nya gratis,
termasuk capture dari sesi berbayar yang sudah terlanjur jalan;
definisi ketat nol-riwayat-berbayar memberi U 0,407%);
U=1-(1-E)(1-L)(1-R). SLA berbayar di luar U. ΔE_rec≥0 dan
H_hwinit≥0? tak-terkuantifikasi di luar titik/rumus/rentang/
envelope, tumpang tindih H dengan B tak diketahui — jangan
dijumlah ke mana pun, selisih envelope bukan penampung ekor.
Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**Brutal20 tidak menggeser titik/rentang kontrol maupun
unbrick; tidak ada rantai free-unbrick terlewat yang lolos
gerbang.** Empat sudut: (A) konsumen hw_init/environment
konfigurasi sah (log/channel/packet/skip-erase-boot2/Yocto)
atau tampak mati (ufs_provision/charger/dram/project-struct)
— H_hwinit melemah, belum nol (blx/struct-escape, DRAMC/PMIC
daun, BSS dugaan), nol titik; (B) seclib isi = HW engine
`0x10210000`, e=65537 tetap, modulus HW tanpa validasi SW
tapi tak terjangkau host pra-auth (modulus OEM/SLA tetap,
host hanya sig/ciphertext), PSS flag==1 + EM nol gerbang —
nol titik; (C) TXWIN endgame: vtable picachu mati fase
(setter timpa balik, dispatcher tak dispatch), seccfg
pointer `0x2769D0` + flag DA-verified `0x272158` rantai
teoritis DA-verify/boot-verify level kode bersyarat gerbang
HW + residensi DA, di dalam A yang sudah menghargai
ketidakpastian itu, SLA/storage nol target — nol titik;
(D) LK sisa + parser fastboot dalam berbatas/literal, env/
FDT/logo storage-taint bukan tuas, SSPM/MCUPM tanpa loader —
nol host-taint baru, nol titik. Koordinator: **kontrol
K 5,85% [2,8–10,1 joint], unbrick gratis U 0,44% [0,1–1,7
joint envelope longgar; komponen tertulis 0,100–1,525%]**,
persis panel19. Nilai brutal20 = peta tertutup (konsumen
hw_init, isi seclib HW, endgame TXWIN picachu-vs-seccfg,
parser LK dalam) + H_hwinit melemah, bukan massa peluang.

## R1

- DeepSeek: tidak ada rantai baru lolos fase+taint+SLA;
  kandidat terdekat seccfg→DA-verify→flag→jump mati di
  gerbang HW/residensi/SLA-DA2; picachu mati; modulus HW
  tak terjangkau pra-auth; LK bukan tuas; H_hwinit ekor
  melemah kualitatif; seccfg/flag masuk A bila hidup,
  sekarang Δsemua=0; aritmetika eksak terverifikasi
  koordinator (K 5,85075%, E 0,27765%, U 0,43717%, ketat
  0,40729%). Cacat: "jangkauan EP0 arbitrer" dibaca
  reachability command (sebenarnya tulis terkendali level
  layout bersyarat HW, koreksi C2); skip_erase disebut
  pasca-SLA (sebenarnya reachability bersyarat ledger);
  penentu donor TXWIN di atas bukti lapangan (koreksi C4).
- GPT-OSS: rantai DMA-ring→overwrite seccfg/project_type
  (img_auth=0, project_type=0 matikan SLA, SLA_token_valid=0)
  →modulus=0 cert diterima→DA2 flash EP0; K7,96/U0,69.
  Aritmetika dari inputnya benar (K7,963/E0,42985/U0,6887,
  terverifikasi koordinator), input karangan — gugur C1.
  Kontribusi sah: picachu mati + LK bukan tuas searah
  laporan; nol rantai.
- Qwen kosong, Gemini 429, OpenRouter 429; nol suara.

Koreksi C1–C5 (diverifikasi balik ke laporan brutal20):
C1 rantai GPT-OSS gugur: tak ada field SLA_token_valid/
img_auth yg ditulis begitu (`0x2769D0` pointer struct, +0
tipe sec tak sah=assert, img-auth turunan +4/+0x28 boot);
project_type≠2=Normal, konsumen Yocto saja, nol efek SLA;
PL tak punya gerbang SLA, SLA DA2 tak terhapus overwrite PL,
tak ada command vendor flash EP0; modulus=0 tak diterima
pra-auth (OEM root-bound, EM nol+PSS, return HW 0≠accept,
cert storage sirkular); ring RX korup memutus transport
sendiri, primitif EP0 TXWIN bersyarat HW sudah dihargai A —
A+1,7/B+0,5/L+0,10 dobel hitung. C2 TXWIN tulis terkendali
terbukti level layout (EP0 +0x424 terjangkau, TX +0x964 di
luar jangkauan terbukti), seccfg/flag rantai kode bersyarat
HW+residensi di dalam A, picachu mati menekan sisi lain A,
ΔA=0 tanpa dasar kuantitatif; skip_erase bersyarat ledger;
ufs_provision+0x34 mati ≠ mekanisme code13 pasca-SLA.
C3 H_hwinit ekor di luar titik/rentang, melemah belum nol,
bukan tercakup A (DA1 pra-registry beda fase TXWIN pra-DA).
C4 jump DA≠lewati SLA sudah terjawab; bukti lapangan
termurah di atas donor TXWIN; hw_init closure turun nilai.
C5 jangkar tak bergerak tanpa komponen kuantitatif baru.

## R2

- DeepSeek: terima C1–C5 semua; K/U final titik tetap,
  komponen tertulis + ketat disebut; penentu lapangan →
  donor TXWIN → hw_init. Cacat label: H disebut "masuk
  envelope U" dan E dilabeli E_rec (koreksi D1/D2);
  penentu audit-ulang/kalibrasi bukan penentu (D3).
- GPT-OSS 429 TPD; nol suara R2, tidak dipanggil lagi.

## R3

- DeepSeek: terima D1 (H di luar envelope juga, selisih
  1,7 vs 1,525 bukan penampung ekor), D2 (0,27765% = E),
  D3 (enam penentu koordinator); vonis final titik/rentang
  tetap, dua ekor di luar, suara tipis diakui.

## Sintesis koordinator

- Titik tetap panel19: A1,8% [1–3], g2024 0,46, g_eff 0,55,
  B|DA1 7,5%, B4,125% (titik saja), **K5,85% [2,8–10,1
  joint]**, S_pre0,20 S_DA0,09 Q_pre0,40 Q_DA0,36, E0,278%
  [0,05–1,1 joint envelope] + ΔE_rec≥0 + H_hwinit≥0?
  (melemah brutal20-A; magnitudo/tumpang-tindih B tak
  diketahui) keduanya tak-terkuantifikasi di luar
  titik/rumus/rentang/envelope, L0,13% [0,02–0,40]
  (slot0,10 ota0 unlock0,03), R0,03%, **U0,44% [0,1–1,7
  joint envelope longgar; komponen tertulis 0,100–1,525%;
  jangan kutip presisi]**. Brutal20 = hw_init konsumen
  sah/mati, seclib HW e=65537 modulus-tak-validasi tak
  terjangkau pra-auth, TXWIN picachu mati + seccfg/flag
  target teoritis dalam A SLA/storage nol, LK parser dalam
  nol host-taint — nilainya keyakinan + H melemah, bukan
  massa peluang dua arah.
- Sisa gerbang hidup persis panel19, H_hwinit melemah:
  TXWIN gerbang HW akumulasi paket donor + residensi DA
  (target endgame seccfg `0x2769D0`/flag `0x272158`, bukan
  picachu, bukan SLA/storage); wrap DA1 gerbang decode
  DRAM/DMA/chunk/isi dinamis donor; hw_init sisa
  blx/struct-escape + DRAMC/PMIC daun (konsumen terbukti
  sah/mati); ekor recovery ΔE_rec urut UVC host > .map >
  exFAT > HID > GPT gugur, union bukan jumlah; permukaan
  kondisional pasca-SLA + ASN.1 desync storage/pasca-SLA
  + modulus HW storage/pasca-SLA (semua nol U); ikatan slot
  ekor sig pertanyaan donor/BROM saja.
- Penentu berikutnya urut nilai/biaya (hw_init turun,
  seccfg/flag tak naik di atas lapangan): (1) bukti
  tahap+identitas DA sesi berbayar gagal + capture EMSG
  ada/tidak (g→B→K/U + R, termurah lapangan); (2) donor
  segenerasi/uji DA2023 (transportabilitas g_eff); (3) satu
  boot LK baca murni/observasi recovery (L_slot + ΔE_rec,
  termurah); (4) decode DRAM/DMA/chunk wrap donor (B|DA1);
  (5) uji host donor TXWIN gerbang HW+residensi DA +
  UVC/HID (A + ekor); (6) tutup sisa hw_init
  blx/DRAMC/PMIC, state cmdline/sboot/lock/PMT unit,
  bedah offline bahan BARU + log UART. Bedah konsumen
  hw_init/isi seclib/endgame TXWIN/parser LK brutal20
  selesai, jangan diulang.
- Pelajaran panel: pola panel19 berulang persis — fakta
  mentah memancing rantai karangan GPT-OSS (field SLA
  karangan, modulus=0, flash EP0), aritmetika benar tak
  menyelamatkan input karangan; DeepSeek max terkuat,
  prompt padat menekan R1 ke 24rb token (panel19 85rb),
  R2 max kosong sekali lalu high keluar; Groq TPD + Qwen
  reasoning-budget + Gemini kuota + OpenRouter free-daily
  habis bersamaan — suara menyempit ke DeepSeek, labeli
  tipis. Token panel ini 36.569 tercatat + R2-max kosong,
  kumulatif 818.860 + tak tercatat panel19-R3/panel20-R2.
