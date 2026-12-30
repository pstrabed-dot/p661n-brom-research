# Brutal46 — Panel debat R1+R2+R3 atas RPMB pra-SLA DA1 — 30 Des 2026

Offline/web publik, HP tidak disentuh, tanpa flash/kirim/beli/
login privat, tanpa payload/PoC. Bahan: `brutal46-rpmb.md`,
`brutal45-panel.md`. Jangkar panel43/44/45: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], p(sesi) 0,94 [0,88–0,98], p(QMU) 0,35
[0,20–0,52], B|DA1 25% [13–35] (produk 25,1685 floor 25),
B 14,03% [4,68–25,55], K 14,07% [4,69–25,77 joint],
S_pre 0,20 Q_pre 0,40 S_DA 0,09 Q_DA 0,36, E 0,458%
[0,152–0,852], L 0,13% [0,02–0,40], R 0,03% [0–0,15],
U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0], kondisional
platform/storage 0,98 [0,94–0,995] bukan penggerak. Transkrip
`panel46-raw/` (prompt r1/r2/r3 + agent-team, keluaran+meta
ter-anonimkan, runner, manifest anggota). R1 fakta mentah
brutal46 tanpa vonis koordinator; semua turunan dihitung ulang
eksak Decimal dari komponen. Cap: DeepSeek 14k semua ronde,
Gemini 8k, Groq-gptoss 2,5k, Groq-qwen 900, OpenRouter 6k,
NVIDIA cap16k reasoning max. 9Router+OmniRoute sudah jalan saat
mulai (terverifikasi /models), tidak dimatikan; OpenHands
terbatas lalu dimatikan, port 8000 mati terverifikasi.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawaban — menunggu browser cloud
parent** (`panel46-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt brutal46 siap kirim
`qwen-web-prompt.txt`/`deepseek-web-prompt.txt`). Suara
mereka tidak dikarang.

Peserta: DeepSeek API R1+R2+R3 Δ0 terima C1–C5 verifikasi
eksak; Gemini R1/R2/R3 429 nol suara; Groq gpt-oss R1 429,
R2 Δ0 label Tolak C4 isi Δ0, R3+retry 429; Groq qwen R1 429,
R2 Δ0 terima C1–C5, R3+retry 429; OpenRouter ultra R1 kosong
cap + retry terpotong A/g Δ0, R2 terima C1–C5 Δ0, R3
verifikasi Δ0. Tambahan: AI Horde sampah bobot nol; NVIDIA
Ultra/SuperVL/Lightning Δ0; OpenHands+MiniMax Δ0 eksak
(harness DeepSeek sama, bukan model independen). Bukti per
anggota: `panel46-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated): inti
R1 12.449 + R2 11.475 + R3 7.232 = 31.156; OpenHands (model
sama) 35.581; **tercatat panel ini 66.737**; kumulatif
7.684.343 + 66.737 = **7.751.080** + tak tercatat (MiniMax
token tidak terbaca; + tak tercatat lama). Lainnya: Gemini 0;
Groq-gptoss 3.818; Groq-qwen 2.030; OpenRouter 29.606
(termasuk R1 kosong+retry); AI Horde 3.432; NVIDIA Ultra
11.332, Super-VL 12.910, Lightning 10.623.

Definisi dikunci sama panel43/44/45: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×p(kontrol|lolos)0,85×p(build)0,90,
titik judgment floor produk, rentang judgment skala
jangkar; B=g×B|DA1, rentang B endpoint g×endpoint B|DA1;
K=1-(1-A)(1-B) joint endpoint; E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R) mekanis R titik; envelope terpisah.
SLA berbayar di luar U. Anti-dobel: penahan p(sesi) panel31
+ panel40–45 (nol-toleransi pasca-WDT/rstmode/D-cache/USB
host/daun I2C-timer-EMI/RPMB-eMMC/log 14Des/boot-arg unit/
retry eventual/GPT beku; LU-configure maks4x + sesi tak
read-only panel43; reset-key PWRAP 9 poll panel44; sink log
tertutup protokol log_level>4/log_channel 0/1 panel45);
clear-WP RPMB persisten bernama brutal42, severity Q_DA
panel43/45; kondisional 0,98 sudah dihargai panel40, ditolak
sebagai penggerak/frekuensi clear, tidak dikalikan 0,94×0,98.
Kontrol vs unbrick terpisah; karangan gugur.

## Vonis

**Δ0 persis semua komponen; yang berubah hanya label
severity/protokol sesi. Clear-WP RPMB tiap sesi lolos init
UFS (wp_type 4 tanpa baca conf, counter terbakar maks 3 DA1
+ 3 DA2, gagal ditelan) + host pra-SLA nol baca/tulis RPMB
(2024 tak ada handler; 2023 `0x40010` konstanta/error nol
transaksi; DA2 pra-SLA tak ada) + WP terbuka persisten
pasca-sesi putus + kunci turunan seclib "RPMB KEY" TIDAK
menggeser p(sesi) 0,94 [0,88–0,98] Δ0, kondisional 0,98
[0,94–0,995] Δ0, Q_DA 0,36 Δ0, B|DA1 25% [13–35] Δ0,
B 14,03% [4,68–25,55] Δ0, K 14,07% [4,69–25,77 joint]
Δ0,00pp, E 0,458% [0,152–0,852] Δ0, U 0,62% [mekanis
0,202–1,278; envelope 0,1–2,0] Δ0,00pp. A/g/p(QMU)/S/Q/L/R
Δ0 persis.** Sebabnya: (a) paparan clear bersyarat probe
UFS sukses + kunci turunan cocok kunci terprogram — dua
syarat tak terukur offline (keadaan kunci/counter/conf/WP
unit anonim tak terbaca), jadi "tiap sesi tanpa baca conf"
adalah kuantifikasi mekanisme bersyarat, bukan frekuensi
sukses/gagal terukur yang bisa menggerakkan titik/rentang;
gagal clear ditelan, init tetap sukses, sesi lanjut — nol
gerbang sesi baru, nol penutup gerbang lama bernama;
(b) severity yang sama sudah di Q_DA sejak panel43/45
(clear-WP bernama brutal42), dan Q_DA tak punya rubrik/skala
terkalibrasi — naik ke angka berapa pun (mis. ≥0,50 serangan
Ultra) arbitrer tanpa jangkar, turun karena kunci-gagal juga
sama arbitrernya; configure-LU maks4x tulis persisten
berbeda, tidak dipakai menghargai counter 3+3; (c) WP
terbuka persisten tanpa handler tulis pra-SLA bukan
primitif, pasca-SLA flash penuh sudah tersedia tanpa ini,
severity tak masuk L (definisi terkunci) dan jalur RPMB
host yang terbukti mati tak pernah dikreditkan sehingga tak
ada kredit S_DA/Q_DA untuk ditarik; (d) serangan horizon/
otonom dicatat sebagai **batas definisi**, bukan massa
tersembunyi: clear otonom tiap init juga membakar counter
pada sesi gagal SLA/tak pernah kontrol, di luar gerbang
B·S_DA·Q_DA, dan deplesi counter ireversibel berhorison
kumulatif lintas sesi — E/U terkunci tanpa suku otonom,
menambah suku adalah Δ definisi koordinator di luar panel
ini, batas counter/frekuensi sesi tak terukur membuat suku
itu tak bisa diberi angka sekarang. Label sesi diperkuat
non-numerik: **tidak read-only, counter-burning maks 3+3,
silent-fail, WP-open-persistent — minimalkan sesi
percobaan**. Asimetri floor dicatat: ambang floor25
p(sesi)≥0,933707, naik +0,01 terserap (produk 25,43625),
turun −0,01 menembus floor24 (produk 24,90075) — Δ0 berdiri
karena nol gerbang/frekuensi baru, bukan karena floor
menyerapnya. Rentang diam: lantai tak naik (kunci/counter/
build unit/struct-escape belum teruji), atap tak naik.
Angka judgment terstruktur, bukan posterior terukur.

## R1

Enam suara Δ0 semua komponen (DeepSeek, Ultra, SuperVL,
Lightning, OpenHands eksak, MiniMax eksak), nol dissent
angka; OpenRouter terpotong cap sesudah A/g Δ0, bukan suara
penuh. Cacat gugur bagian itu saja: Ultra definisi p(sesi)=g
tertukar + kondisional 0,98 jadi gerbang clear + counter
3+3 turunan configure-LU salah + rentang Q_DA [0,30–0,45]
karangan + slip E B-bulat + penentu dump RPMB/cocokkan
kunci/batas counter 4,2M/ambang probe 10–50% karangan;
SuperVL slip E B-bulat + penentu uji donor sentuh HP;
Lightning definisi g/p(QMU)/R karangan + penentu daftar
komponen; DeepSeek/OpenHands R definisi karangan
(retry/replay-nonce; R=replay capture), OpenHands frekuensi
clear memakai kondisional 0,98 campur objek; MiniMax
sensitivitas Q_DA 0,40 bukan vonis + penentu provisioning
kunci tak terbukti. Serangan terkuat R1 (DeepSeek horizon
per-sesi vs kumulatif, MiniMax paparan otonom tak
digerbangi B·S_DA) diangkat ke C4 R2. Horde sampah
parafrase bobot nol. Gemini+Groq 429; web belum jawab.
Koreksi C1–C5 seperti prompt R2.

## R2

- DeepSeek terima C1–C5 semua (C4 sebagai batas definisi), Δ0.
- Groq-qwen terima C1–C5, Δ0 (A/g/B|DA1 tak disebut).
- Groq-gptoss terima C1–C3+C5, label Tolak C4 tapi isi Δ0
  tanpa suku otonom — beda label, bukan dissent substansi;
  tabel vonis daftar anggota + penentu counter 4,2M/dump
  RPMB karangan gugur.
- OpenRouter terima C1–C5, Δ0; tabel anggota, paparan=
  p(sesi) salah objek, WP pasca-SLA salah, penentu dump/
  cocokkan kunci karangan gugur.
- Gemini 429.

## R3

Prompt R3 memuat angka verifikasi + label Groq-gptoss.
DeepSeek verifikasi titik+rentang eksak cocok (produk
25,1685→floor 25; ambang [0,933707;0,971055); B 14,025
[4,68–25,55]; K 14,0679875 [4,689532–25,77335]; E 0,45841
[0,152432–0,85182]; U 0,6176377), terima Δ0+label.
OpenRouter cocok sempurna Δ0 terima label. Gemini + Groq
gptoss/qwen 429 termasuk retry. Sintesis berdiri dari
konvergensi R1 Δ0 enam suara + R2 penerimaan/substansi Δ0
empat suara + R3 verifikasi eksak dua suara.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  p(sesi) 0,94 [0,88–0,98], **p(QMU) 0,35 [0,20–0,52]**,
  **B|DA1 25% [13–35]**, B 14,03% [4,68–25,55],
  **K 14,07% [4,69–25,77 joint]**, S_pre 0,20 Q_pre 0,40
  S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
  L 0,13% [0,02–0,40], R 0,03% [0–0,15],
  **U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0]**,
  kondisional 0,98 [0,94–0,995] Δ0 bukan penggerak.
  Δ vs panel43/44/45: **semua 0,00pp**. Jangan kutip presisi;
  rentang K joint, U mekanis kondisional R titik,
  envelope beda status, bukan CI bersama. Beda tampilan
  14,025 vs 14,03 pembulatan, bukan Δ.
- Yang diam dan kenapa: RPMB tertutup sebagai peta handler/
  fungsi acuan (nol host pra-SLA, kunci seclib, program-key/
  data tak terjangkau) bukan unit; severity tetap Q_DA di
  luar frekuensi, label protokol sesi diperkuat (counter
  maks3+3 tiap init lolos, WP terbuka persisten, gagal
  ditelan — alasan meminimalkan sesi percobaan, bukan
  menambah sesi); batas definisi E/U tanpa suku otonom/
  horizon kumulatif dicatat eksplisit untuk keputusan
  definisi koordinator berikutnya, bukan diselundupkan ke
  Q_DA/L/envelope. Catatan diagnostik tanpa massa: "DA1
  lolos" tak membuktikan WP bersih dan WP bersih tak bisa
  jadi sinyal host (tak ada handler baca-status bekerja).
- Gerbang hidup tetap g (bit K2 unit), QMU
  discard-vs-stop, capture R, sisa sesi termasuk FSM PWRAP
  + kepatuhan env log/pra-platform +4/+8; gerbang
  diagnostik: LK fastboot menjawab atau tidak.
- Penentu berikutnya urut nilai/biaya (panel43/44/45
  dipertahankan, penentu karangan dump-RPMB/cocokkan-kunci/
  uji-donor gugur): (1) bukti lapangan sesi berbayar yang
  sudah terjadi — tahap gagal + identitas DA + capture +
  log 11-1/11-2/11-3/env log_level/channel bila ada (bit
  g+R; DA 0x7024 ⇒ g=0, K≈0,05%, U≈0,16%); (2) cek LK/
  recovery — bila LK menjawab, log pra-heal dulu (dump_pllk,
  expdb utuh), lalu lks/getvar, lalu dump seccfg pasca-heal,
  jangan probe flashing lock/unlock; bukan penentu
  probabilitas; bila LK diam oracle LK/expdb/seccfg gugur
  untuk unit ini; (3) audit binary offline LK/Android siapa
  menyetel ulang WP di boot normal + +4/+8 pra-platform
  (murah, langsung menguji jendela WP-terbuka dan "tertutup
  by construction"); (4) audit registry formal DA
  (struct-escape/blx) + dokumen publik batas counter RPMB;
  (5) donor segenerasi diskriminator QISAR/RQEIR/BUSERR/
  RQCSR-ACTIVE; (6) dokumen/errata/driver QMU + PWRAP/PMIC
  MT6833 publik; (7) retry X6711 preloader uji K2 saja —
  hunt DA scatter berhenti. Qwen/DeepSeek web menunggu
  browser parent — suara tambahan, jangan ubah angka tanpa
  fakta/basis baru.
- Pelajaran panel: kuantifikasi mekanisme bersyarat tanpa
  frekuensi terukur tidak menggeser titik; severity tanpa
  rubrik tidak bisa di-reprice dua arah; penutupan jalur
  yang tak pernah dikreditkan tidak menarik kredit; suku
  otonom/horizon adalah soal definisi yang harus dinyatakan,
  bukan massa tersembunyi; cacat berulang definisi komponen
  karangan (Ultra/Lightning/DeepSeek/OpenHands), kondisional
  0,98 dipakai frekuensi (Ultra/OpenHands), penentu metode
  karangan dump/cocokkan kunci (Ultra/OpenRouter/Groq),
  slip B bulat, tabel anggota bukan komponen (Groq/
  OpenRouter R2), label Tolak tanpa dissent substansi
  (Groq-gptoss R2), sampah parafrase (Horde), 429 TPD Groq
  + kuota Gemini, reasoning menelan cap (OpenRouter R1).
  Token DeepSeek tercatat 66.737, kumulatif 7.751.080 +
  tak tercatat.
