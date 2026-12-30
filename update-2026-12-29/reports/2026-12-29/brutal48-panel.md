# Brutal48 — Panel debat R1+R2+R3 atas init DA2 pra-SLA — 30 Des 2026

Offline/web publik, HP tidak disentuh, tanpa flash/kirim/beli/
login privat, tanpa payload/PoC. Bahan: `brutal48-da2-init.md`,
`brutal47-panel.md`, `brutal47-platform.md` (platform Δ0, nol
material baru). Jangkar panel43–47: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], p(sesi) 0,94 [0,88–0,98], p(QMU) 0,35
[0,20–0,52], B|DA1 25% [13–35] (produk 25,1685 floor 25),
B 14,03% [4,68–25,55], K 14,07% [4,69–25,77 joint],
S_pre 0,20 Q_pre 0,40 S_DA 0,09 Q_DA 0,36, E 0,458%
[0,152–0,852], L 0,13% [0,02–0,40], R 0,03% [0–0,15],
U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0], kondisional
platform/storage 0,98 [0,94–0,995] bukan penggerak. Transkrip
`panel48-raw/` (prompt r1/r2/r3 + agent-team, keluaran+meta
ter-anonimkan, runner, manifest anggota). R1 fakta mentah
brutal48 tanpa vonis koordinator; semua turunan dihitung ulang
eksak Decimal dari komponen. Cap: DeepSeek 14k semua ronde,
Gemini 8k, Groq-gptoss 2,5k, Groq-qwen 900, OpenRouter 6k,
NVIDIA cap16k reasoning max. 9Router+OmniRoute sudah jalan saat
mulai (terverifikasi /models), tidak dimatikan; OpenHands
terbatas max3 lalu dimatikan, port 8000 mati terverifikasi.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawaban — menunggu browser cloud
parent** (`panel48-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt brutal48 siap kirim
`qwen-web-prompt.txt`/`deepseek-web-prompt.txt`). Suara
mereka tidak dikarang.

Peserta: DeepSeek R1/R2/R3 Δ0 (R3 verifikasi eksak, jawaban
terpotong reasoning tapi verifikasi utuh); Gemini R1 dissent
p(sesi)−0,01, R2/R3+retry 429; Groq gpt-oss R1/R2 429, R3 Δ0;
Groq qwen R1 429, R2 terima C1–C5 Δ0, R3+retry 429;
OpenRouter ultra R1 kosong cap 2x, R2 Δ0 titik rentang
karangan, R3 429. Tambahan: AI Horde sampah bobot nol;
NVIDIA Ultra/SuperVL/Lightning Δ0; OpenHands Δ0 eksak,
MiniMax dissent −0,01 (harness DeepSeek sama, bukan model
independen). Bukti per anggota:
`panel48-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated): inti
R1 13.055 + R2 9.336 + R3 12.829 = 35.220; OpenHands
(model sama) 36.878; **tercatat panel ini 72.098**;
kumulatif 7.884.931 + 72.098 = **7.957.029** + tak tercatat
(MiniMax token tidak terbaca; + tak tercatat lama). Lainnya:
Gemini 10.097; Groq-gptoss 3.641; Groq-qwen 2.231;
OpenRouter 26.485 (termasuk R1 kosong 2x); AI Horde 4.629;
NVIDIA Ultra 13.640, Super-VL 15.792, Lightning 16.231.

Definisi dikunci sama panel43–47: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×p(kontrol|lolos)0,85×p(build)0,90,
titik judgment floor produk, rentang judgment skala
jangkar; B=g×B|DA1, rentang B endpoint g×endpoint B|DA1;
K=1-(1-A)(1-B) joint endpoint; E=A·S_pre·Q_pre+B·S_DA·Q_DA;
L=L_slot+L_ota+L_unlock; R replay capture seunit;
U=1-(1-E)(1-L)(1-R) mekanis R titik; envelope terpisah.
SLA berbayar di luar U. Anti-dobel: penahan p(sesi) panel31
+ panel40–47 (nol-toleransi pasca-WDT/rstmode/D-cache/USB
host/daun I2C-timer-EMI/RPMB-eMMC/log 14Des/boot-arg unit/
retry eventual/GPT beku; LU-configure maks4x + sesi tak
read-only panel43; reset-key PWRAP 9 poll panel44; sink log
tertutup protokol syarat p(sesi) panel45; clear-WP RPMB
counter maks3+3 severity Q_DA panel46; protokol env penuh
level>4+channel=0 persis bersyarat host patuh panel47);
kondisional 0,98 sudah dihargai panel40, ditolak sebagai
penggerak/frekuensi, tidak dikalikan 0,94×0,98. Kontrol vs
unbrick terpisah; karangan gugur.

## Vonis

**Δ0 persis semua komponen; yang berubah hanya label
cakupan protokol + label total sesi diperketat. DA2
configure ulang total (maks 8 config + 8 lock + 6 RPMB
per sesi), log pre-main DA2 di luar kendali host,
DA-version gerbang keras satu-satunya security, dan WDT
mati warisan tanpa pet/enable ulang TIDAK menggeser
p(sesi) 0,94 [0,88–0,98] Δ0, kondisional 0,98
[0,94–0,995] Δ0, Q_DA 0,36 Δ0, B|DA1 25% [13–35] Δ0,
B 14,03% [4,68–25,55] Δ0, K 14,07% [4,69–25,77 joint]
Δ0,00pp, E 0,458% [0,152–0,852] Δ0, U 0,62%
[mekanis 0,202–1,278; envelope 0,1–2,0] Δ0,00pp.
A/g/p(QMU)/S/Q/L/R Δ0 persis.** Dissent p(sesi)−0,01
(Gemini+MiniMax R1) gugur di R2/R3, bukan diabaikan:
(a) configure DA2 4+4 adalah instans kelas yang sudah
dihargai — panel43 menghargai kelas configure+lock+sesi
tak read-only, panel46 eksplisit total sesi clear-WP 3+3
+ label minimalkan sesi, p(sesi) definisi sesi penuh
DA1+DA2 sekali; plafon maks 8 bukan frekuensi, pemicu
butuh transient descriptor sekelas, lock-reject masih
inferensi semantik, dan tak ada alasan tepat −0,01
(menembus floor24, produk 24,90075) dibanding −0,005
(tetap floor25, produk 25,034625) — massa tanpa ukuran
tak bisa memilih angka yang kebetulan menembus floor;
(b) log pre-main tak terkendali host mempersempit label
syarat panel47 (protokol hanya menutup sink pasca-copy
main DA2), bukan massa baru: kelas sink poll sudah di
penahan panel45/47, pemicu UART2 terkorelasi DA1 pra-env
(HW sama; konsekuensi beda — DA1 WDT hidup reset sesi
ulang, DA2 WDT mati hang permanen — dan beda konsekuensi
itu sendiri sudah label nol-toleransi pasca-WDT
panel31/40); (c) cacat dissent gugur bagian itu: Gemini
WDT-mati-sebagai-penahan arah terbalik, DA-version
dimasukkan ke g (g=signer DA1, DA-version gerbang
pasangan DA tanpa frekuensi), USB-DMA-race pre-main
salah channel (default channel=1 bit0 UART, DMA hanya
bit1 pasca-copy); MiniMax rentang bawah 0,88→0,86
arbitrer tanpa rubrik; (d) naik ditolak — hang-gate
bernama + return ditelan + mt6359 tanpa HW + ROM/HACC/
custom gagal ditelan adalah konfirmasi peta yang sudah
dihargai kondisional 0,98/p(sesi), bukan penutup gate
bermassa; DA-version gerbang keras tanpa frekuensi
mismatch pasangan DA yang sama. Asimetri floor dicatat:
ambang floor25 p(sesi)≥0,933707, floor26 ≥0,971055 —
Δ0 berdiri karena nol massa/frekuensi baru, bukan karena
floor menyerapnya. Rentang diam: lantai tak naik
(struct-escape/monitor thread/HACC-custom daun/build
beda/UART2 unit belum tertutup), atap tak naik. Angka
judgment terstruktur, bukan posterior terukur.

## R1

Lima suara Δ0 semua komponen (DeepSeek, Ultra, SuperVL,
Lightning, OpenHands eksak), dua dissent p(sesi) 0,93
(Gemini: log pre-main tak terkendali + storage-init
ulang; MiniMax: configure DA2 eksposur baru panel43
DA1-saja), nol dissent komponen lain. Cacat gugur bagian
itu saja: Gemini WDT-penahan terbalik + DA-version ke g
+ DMA pre-main salah channel; MiniMax rentang bawah
0,86 arbitrer; Lightning atribusi "panel46 caps 8
config" karangan (panel46 hanya 3+3 RPMB); Ultra label
reset-session-repeat salah tempel ke configure;
DeepSeek/OpenHands bersih hitungan, serangan arsip
0,94-DA1-saja mereka sendiri angkat ke C5. Horde sampah
bobot nol. Groq 429; OpenRouter kosong cap 2x; web belum
jawab. Koreksi C1–C5 seperti prompt R2.

## R2

- DeepSeek terima C1–C5, Δ0; putusan configure DA2 =
  instans kelas panel43/46, −0,01 arbitrer vs −0,005;
  slip K=B+A aproksimasi (14,075 vs joint 14,068) gugur
  bagian itu.
- Groq-qwen terima C1–C5, Δ0.
- OpenRouter terima C1/C3/C4/C5, Δ0 titik, tapi C2
  inkonsisten (massa baru vs kelas sudah termasuk) +
  rentang p(sesi) [0,9337–0,97] karangan tanpa rubrik
  gugur bagian itu.
- Gemini + gpt-oss 429 — dissent Gemini tak menjawab
  koreksi C1 di R2, dicatat apa adanya.

## R3

Prompt R3 memuat angka verifikasi + ringkasan C1–C5.
DeepSeek verifikasi titik+rentang eksak cocok (produk
25,1685→floor25; ambang [0,933707;0,971055); 0,93→
floor24 B 13,464 K 13,507268 E 0,4402336 U≈0,5995;
0,935 tetap floor25; Δ0 B 14,025 K 14,0679875
E 0,45841 U 0,6176377 bukan B+A/E+L+R), Δ0; catatan
rentang B|DA1 [13–35] batas jangkar terkunci bukan
envelope penuh p(QMU)×p(sesi) — definisi lama panel43,
bukan Δ. Groq-gptoss Δ0, dissent gugur; slip term E
0,0045401 (seharusnya 0,0045441) + label protokol
karangan gugur. Gemini+qwen+retry 429, OpenRouter 429.
Sintesis berdiri dari konvergensi R1 Δ0 lima suara +
R2 substansi Δ0 tiga suara + R3 verifikasi eksak
DeepSeek, dissent −0,01 gugur beralasan C1/C2.

## Sintesis koordinator

- Titik final: A 0,05% [0,01–0,30], g 0,561 [0,36–0,73],
  p(sesi) 0,94 [0,88–0,98], **p(QMU) 0,35 [0,20–0,52]**,
  **B|DA1 25% [13–35]**, B 14,03% [4,68–25,55],
  **K 14,07% [4,69–25,77 joint]**, S_pre 0,20 Q_pre 0,40
  S_DA 0,09 Q_DA 0,36, E 0,458% [0,152–0,852],
  L 0,13% [0,02–0,40], R 0,03% [0–0,15],
  **U 0,62% [mekanis 0,202–1,278; envelope 0,1–2,0]**,
  kondisional 0,98 [0,94–0,995] Δ0 bukan penggerak.
  Δ vs panel43–47: **semua 0,00pp**. Jangan kutip
  presisi; rentang K joint, U mekanis kondisional R
  titik, envelope beda status, bukan CI bersama. Beda
  tampilan 14,025 vs 14,03 pembulatan, bukan Δ.
- Yang diam dan kenapa: init DA2 tertutup sebagai peta
  urutan/hang-gate/side-effect build acuan (kernel
  pre-main, storage-init ulang, security wajib) bukan
  unit; label non-numerik diperketat: **protokol
  panel47 hanya menutup sink pasca-copy main DA2,
  ±10 baris log pre-main DA2 default level2/channel1
  di luar saklar host; total sesi maks 8 tulis config
  + 8 lock + 6 tulis RPMB, minimalkan sesi; DA-version
  gerbang keras pasangan DA; WDT mati warisan, hang
  DA2 permanen per sesi**; p(sesi) eksplisit sesi penuh
  DA1+DA2 bersyarat host patuh protokol pasca-copy —
  kepatuhan host aktual + UART2 unit gerbang evidensi
  terbuka, bukan massa angka. Catatan diagnostik tanpa
  massa: SYNC tak datang sesudah DA2 ambigu
  pre-main/storage/DA-version.
- Gerbang hidup tetap g (bit K2 unit), QMU
  discard-vs-stop, capture R, sisa sesi termasuk FSM
  PWRAP + kepatuhan host env log aktual + struct-escape
  +4/+8 + monitor thread DA2 belum diaudit; gerbang
  diagnostik: LK fastboot menjawab atau tidak.
- Penentu berikutnya urut nilai/biaya (panel43–47
  dipertahankan + audit DA2 baru): (1) bukti lapangan
  sesi berbayar yang sudah terjadi — tahap gagal +
  identitas DA + capture + log 11-1/11-2/11-3/env
  log_level/channel bila ada (bit g+R; DA 0x7024 ⇒ g=0,
  K≈0,05%, U≈0,16%); (2) cek LK/recovery — bila LK
  menjawab, log pra-heal dulu (dump_pllk, expdb utuh),
  lalu lks/getvar, lalu dump seccfg pasca-heal, jangan
  probe flashing lock/unlock; bukan penentu
  probabilitas; bila LK diam oracle LK/expdb/seccfg
  gugur untuk unit ini; (3) audit offline monitor
  thread DA2 0x430A0 call-graph power-ops/WDT +
  HACC/custom/DA-version daun + registry/struct-escape
  formal DA (blx/pointer/DMA) + audit LK/Android siapa
  menyetel ulang WP RPMB di boot normal (panel46);
  (4) dokumen publik batas counter RPMB + semantik lock
  configuration descriptor; (5) donor segenerasi
  diskriminator QISAR/RQEIR/BUSERR/RQCSR-ACTIVE;
  (6) dokumen/errata/driver QMU + PWRAP/PMIC MT6833
  publik; (7) retry X6711 preloader uji K2 saja — hunt
  DA scatter berhenti. Qwen/DeepSeek web menunggu
  browser parent — suara tambahan, jangan ubah angka
  tanpa fakta/basis baru.
- Pelajaran panel: plafon maks tulis sesi bukan
  frekuensi — instans kelas configure yang sudah
  dihargai tak jadi massa baru hanya karena totalnya
  kini eksplisit 8; label syarat yang terbukti lebih
  sempit dari klaimnya (protokol sink pasca-copy saja)
  diperketat tanpa Δ bila kelas risikonya sudah di
  penahan dan pemicunya terkorelasi, tapi cakupannya
  wajib dinyatakan eksplisit; dissent −0,01 yang
  kebetulan menembus floor wajib alasan kenapa tepat
  0,01 bukan 0,005; cacat berulang atribusi panel lama
  karangan (Lightning/Ultra/gpt-oss), WDT arah terbalik
  + DA-version ke g + DMA salah channel (Gemini),
  rentang karangan (MiniMax/OpenRouter), slip
  K=B+A/E-term, sampah parafrase (Horde), 429 TPD Groq
  + kuota Gemini + free-models OpenRouter, reasoning
  menelan cap (OpenRouter R1 kosong 2x, DeepSeek R3
  terpotong). Token DeepSeek tercatat 72.098,
  kumulatif 7.957.029 + tak tercatat.
