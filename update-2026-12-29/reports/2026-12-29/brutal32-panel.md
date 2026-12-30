# Brutal32 — Panel debat R1+R2+R3 atas avtab SELinux — 30 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim/beli/login privat,
tanpa payload/PoC. Bahan: `brutal32-selinux-avtab.md`,
`brutal31-panel.md`. Jangkar panel31: A 0,05% [0,01–0,30],
g 0,561 [0,36–0,73], p(sesi) 0,94 [0,88–0,98],
B|DA1 28% [14–39] (produk 28,764→floor 28),
B 15,71% [5,04–28,47], K 15,75% [5,05–28,68 joint],
S_pre 0,20 Q_pre 0,40 S_DA 0,09 Q_DA 0,36,
E 0,513% [0,164–0,946], L 0,13% [0,02–0,40],
R 0,03% [0–0,15], U 0,67% [mekanis 0,214–1,372 bersyarat
R titik; envelope longgar 0,1–2,0]. Transkrip `panel32-raw/`
(prompt-r1/r2/r3, keluaran+meta ter-anonimkan org-id diganti
ANON, `run_panel32.py`, plus file anggota baru di bawah —
tidak ditimpa). Materi ke panel hanya teknis anonim unit
brick, tanpa nama/token/key; R1 fakta mentah brutal32 tanpa
vonis koordinator. Prompt hemat: batas 450/350/300 kata;
cap DeepSeek R1 14k (≥12k), R2/R3 9k, Gemini 8k,
Groq-gptoss 5k, Groq-qwen 1,8k reasoning_effort=none,
OpenRouter 6k; DeepSeek/Gemini high, Groq-gptoss medium.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek web
(Pikir Mendalam) BELUM ada jawabannya — menunggu browser
cloud parent** (`panel32-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt siap kirim baseline p0,94 di
dalamnya). Suara mereka tidak dikarang; panel32 di bawah
hanya suara API/harness yang benar-benar jalan.

Peserta API inti: DeepSeek `hms/deepseek-v4.1-flash-free`
via 9Router 127.0.0.1:20128 high (R1 pertama kosong →
retry keluar; R2+R3 keluar), Gemini
`gemini-3-flash-preview` thinkingLevel=high (R1 429 kuota,
R2+R3 keluar), Groq `openai/gpt-oss-120b` medium (R1 keluar
sesudah 429 TPD+tunggu; R2 keluar sesudah 429+tunggu;
R3 keluar sesudah dua 429+tunggu), Groq `qwen/qwen3.8-27b`
none (R1 keluar sesudah 429+tunggu, terpotong cap 1,8k di
penentu; R2+R3 keluar sesudah 429+tunggu), OpenRouter
ultra→lightning 429 free-models-per-day semua ronde.
Suara hidup inti: R1 tiga, R2 empat, R3 empat.

Anggota tambahan (bukti `panel32-raw/anggota-baru-manifest.md`
+ file per anggota): OmniRoute AI Horde
Llama-3.2-3B Δ0 bobot rendah; NVIDIA via OmniRoute
127.0.0.1:20129 reasoning max cap 16k: Nemotron Ultra 550B
Δ0, Super-VL 120B Δ0, Lightning 30B Δ0, Nano-Omni 30B
gagal teks kosong 2x (±34,6k token terbakar reasoning,
bukan suara); OpenHands 1.60.0 Δ0 dan MiniMax Code 0.9.3
dissent Δ negatif gugur premis — keduanya harness bermodel
DeepSeek V4.1 Flash yang sama dengan panel inti, bukan
model independen baru. NVIDIA Ultra debat tambahan tidak
diperlukan (dissent substansi nol sesudah R2).

Token DeepSeek (100M sekali pakai, usage estimated):
inti R1 retry 7.882 + R2 5.589 + R3 5.876 = 19.347;
OpenHands (model sama) 15.187+2.338 = 17.525;
**tercatat panel ini 36.872**; kumulatif
6.922.722+36.872 = **6.959.594** + tak tercatat
(R1 pertama kosong usage kosong, MiniMax token tidak
terbaca; + tak tercatat lama panel19/20/23/24/27/28/29/30).
Lainnya: Gemini 3.357+3.721 = 7.078; Groq-gptoss
5.510+4.774+2.903 = 13.187; Groq-qwen 3.513+2.518+1.673 =
7.704; OpenRouter nol; AI Horde 886; NVIDIA Ultra 3.017,
Super-VL 8.862, Lightning 9.861, Nano-Omni ±34,6k kosong.

Definisi dikunci sama panel31: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)0,40×p(sesi)×p(kontrol|lolos)0,85×
p(build)0,90, titik judgment floor produk, rentang
judgment skala jangkar; B=g×B|DA1; K=1-(1-A)(1-B);
E=A·S_pre·Q_pre+B·S_DA·Q_DA; L=L_slot+L_ota+L_unlock;
R replay capture seunit; U=1-(1-E)(1-L)(1-R). SLA
berbayar di luar U. Ekor recovery/OTG + sisa kondisional
adbd-recovery tak-terkuantifikasi di luar
titik/rentang/envelope. Kontrol vs unbrick terpisah;
karangan gugur.

## Vonis

**Δ0,00pp semua komponen vs panel31: A 0,05%, g 0,561,
p(sesi) 0,94 [0,88–0,98], B|DA1 28% [14–39] (produk
28,764), B 15,71%, K 15,75% [5,05–28,68 joint],
E 0,513%, L 0,13%, R 0,03%, U 0,67% [mekanis
0,214–1,372; envelope 0,1–2,0] — titik, rentang, dan
envelope tidak bergerak.** Alasan: avtab tertutup
(shell hanya `getattr` blk_file, adbd/su nol allow,
nol transisi ke su/recovery/fastbootd, xperm mati tanpa
allow ioctl, DAC lapis kedua) menutup satu-satunya
inferensi tersisa rantai adbd-recovery brutal30, tetapi
cabang itu tidak pernah diberi massa di L/envelope —
menutup inferensi tak bermassa hanya memotong ekor
kualitatif, tidak bisa memotong angka yang tidak
memuatnya. Ini persis ekspektasi penentu (3) panel31.
Angka tetap judgment terstruktur panel-panel lama, bukan
posterior terukur.

## Suara lama dinilai ulang terhadap baseline p0,94

- AI Horde Llama-3.2-3B: Δ0 memakai p0,93; terhadap
  p0,94 tetap Δ0 (floor 28, K/U sama). Rumus K-nya
  **gugur** (memakai B|DA1 28% menggantikan B 15,71%,
  menghasilkan ≈28% bukan 15,75% yang ditulis);
  penentu ukur 0xC0/framing/probing **gugur** (mengulang
  fakta kode brutal31); "missing gap none" bobot nol.
  Satu suara Δ0 bobot rendah, tidak mempersempit rentang.
- NVIDIA Ultra 550B + Super-VL 120B: Δ0 memakai p0,93;
  terhadap p0,94 tetap Δ0, aritmetika produk dikutip
  benar. Penentu keduanya **gugur** sebagai penentu
  termurah: donor WDT ultra tidak menyentuh g/QMU/R dan
  rstmode donor≠unit; identitas build supervl tidak
  menggerakkan K/U. "Only remaining quantitative
  uncertainty" ultra salah (g/QMU/R gerbang hidup).
  Bobot cek Δ0 kelas menengah, sebagian bersandar
  kalimat vonis laporan, bukan derivasi independen penuh.
- NVIDIA Lightning 30B (baseline p0,94): Δ0 sah tabel+
  alasan massa. **Gugur**: klaim enforcing/hash beda ⇒
  "U naik ke envelope 2,0% atau lebih" (ekor tak
  bermassa tidak jadi bermassa; envelope bukan massa
  ekor); penentu hash file_contexts donor tidak
  memutuskan keadaan unit.
- OpenHands (DeepSeek, baseline p0,94): Δ0 sah, alasan
  massa benar. **Gugur**: (b) "ekor recovery patut
  bermassa" tanpa basis angka (definisi terkunci ekor
  tak bermassa); fd warisan/kelas non-blk spekulasi;
  penentu cocokkan build/enforcing tidak memutuskan
  faktor 0,85/E.
- MiniMax Code (DeepSeek): dissent p(kontrol|lolos)
  0,85→0,60, B|DA1 20%, K 11,26%, U 0,527% — **gugur
  premis, bukan dissent substansi** (kelas salah sama
  gptoss R1): 0,85 kontrol DA1 pasca-signer jalur DA
  pra-Android tanpa SELinux shell; tidak ada dekomposisi
  0,85 memuat jalur shell, ia sendiri mengakui
  spekulatif. Aritmetika internal dari 0,60 benar,
  masukan karangan. Penentu log AVC donor tidak
  memutuskan p(kontrol|lolos). Celah domain terjangkau/
  fd/daemon sebagian tertutup brutal32 §6, sisanya
  spekulasi nol massa.

## R1

- DeepSeek: Δ0 semua, tabel eksak — turunan bersih
  satu-satunya. Kontribusi residual sah: (i) enforcing
  tetap asumsi, pasangan permissive∧DAC-terbuka residual
  kualitatif; (ii) IPC/confused-deputy shell/adbd ke
  domain berizin tulis belum diperiksa avtab (report
  tidak mengquery socket/binder) — "belum diperiksa"
  bukan bukti ada, nol massa. Penentu bukti lapangan
  sesi berbayar benar urutannya.
- Groq-qwen: A/g/p/B/K/E/R Δ0 tapi L 0,13→~0,
  U→0,543 — **gugur tahap** (C2): L=L_slot+L_ota+L_unlock
  bukan sisa adbd; mengarang massa L adalah adbd.
  Serangan DAC/build sah kualitatif; "build lama L
  0,05–0,10" tanpa basis. Terpotong cap di penentu.
- Groq-gptoss: p(kontrol|lolos) 0,85→~0,20, B|DA1→6%,
  K→3,42%, U→0,27% — **gugur tahap fatal** (C3): 0,85
  kontrol DA1 pasca-signer, bukan shell SELinux; 0,20
  karangan. Celah kernel-exploit/bootloader-fastbootd/
  setuid jalur lain tak berfakta; label beda sudah
  dijawab query generik/unlabeled. Penentu log write
  shell menguji gerbang salah.
- Gemini 429 kuota, OpenRouter 429: nol suara R1.
  Qwen web + DeepSeek web: belum ada jawaban, menunggu
  browser task parent.

Koreksi C1–C5 (diverifikasi balik ke brutal32 +
aritmetika): C1 sintesis Δ0; C2 qwen; C3 gptoss;
C4 residual IPC deepseek (ramdisk hanya ueventd/
charger/recovery/adbd/fastbootd, tanpa servicemanager/
system_server — penutup offline murah query avtab
socket/binder + inventaris socket ramdisk, Δ0
diharapkan); C5 suara lama Δ0 thd p0,94.

## R2

- DeepSeek terima C1–C5 penuh, tabel final persis
  sintesis. Cacat penentu: urutan dibalik (offline
  avtab socket didahulukan atas bukti lapangan) dan
  bukti lapangan dirumuskan "log write shell" — gerbang
  salah yang baru ia terima gugur di C3. Angka Δ0 sah.
- Gemini (kuota pulih) terima C1–C5, tabel titik Δ0
  benar (baris p(sesi) hilang). Cacat label: L
  "mekanisme resmi/semi-resmi" longgar; kalimat WDT/SLA
  C5 kacau; penentu donor identitas build tidak
  memutuskan floor (judgment); bukti lapangan kabur
  vs rumusan panel31 (tahap gagal+identitas DA+capture).
- Groq-qwen terima C1/C3/C4/C5, "tolak sebagian C2"
  tapi isinya menarik L→0/U0,543 — label bertentangan
  isi, substansi menerima. Tabel Δ0 (B|DA1 ditulis
  produk 28,764% sebagai nilai, label E/U kacau).
  Penentu ketiganya gugur (log AVC unit uji, logcat
  20–50 sesi flash karangan, sesi berbayar write-shell).
- Groq-gptoss terima C1–C5 penuh, tabel final eksak
  Δ0. Penentu kacau (donor "patch kernel menurunkan
  g", offline disebut biaya tertinggi, field write-
  shell) — gugur, angka sah.
- OpenRouter 429: nol suara.

## R3

- DeepSeek verifikasi aritmetika titik+rentang eksak
  penuh, **terima sintesis apa adanya**. Penentu
  termurahnya offline socket/binder (biaya terendah,
  Δ0) — benar soal biaya, tapi bukan penentu gerbang
  angka; urutan nilai koordinator tetap (1) bukti
  lapangan yang sudah terjadi.
- Gemini verifikasi titik eksak, **terima**. Penentu
  offline socket/binder, catatan sama.
- Groq-qwen verifikasi titik eksak, **terima**.
  Label L "efektivitas lapisan offline" kacau, angka
  benar. Penentu offline, catatan sama.
- Groq-gptoss **terima**, tapi verifikasinya memakai
  produk 28,764 bukan floor 28 untuk B/K/E/U
  (16,137/16,179/0,527/0,685) lalu berlindung "dalam
  rentang" — kelas salah floor yang sama berulang,
  bukan dissent substansi.
- OpenRouter 429: nol suara. Sintesis berdiri dari
  R1 satu turunan bersih + dua gugur tahap ditarik R2,
  R2 empat penerimaan, R3 empat terima (satu cacat
  floor), plus anggota tambahan Δ0 lima suara
  (AI Horde/NVIDIA×3/OpenHands) dan satu dissent
  MiniMax gugur premis. Dissent substansi: nol.

## Sintesis koordinator

- Titik final = panel31 persis: A 0,05% [0,01–0,30],
  g 0,561 [0,36–0,73], **p(sesi) 0,94 [0,88–0,98]**,
  B|DA1 28% [14–39] (produk 28,764), B 15,71%
  [5,04–28,47], **K 15,75% [5,05–28,68 joint]**,
  S_pre 0,20 S_DA 0,09 Q_pre 0,40 Q_DA 0,36,
  E 0,513% [0,164–0,946], **L 0,13% [0,02–0,40]**,
  R 0,03% [0–0,15], **U 0,67% [mekanis 0,214–1,372
  bersyarat R titik; envelope longgar 0,1–2,0]**.
  ΔK/ΔL/ΔU 0,00pp vs panel31. Jangan kutip presisi;
  rentang K joint-aritmetika, U mekanis, envelope U
  beda status, bukan CI bersama. Dissent substansi nol.
- Yang tertutup offline run ini: gerbang SELinux
  adbd-recovery (brutal32) — shell/adbd/su nol tulis
  block, nol transisi memutar, xperm mati. Ekor adbd
  terpotong kualitatif; sisa ekor recovery/OTG tetap
  tak bermassa di luar envelope. Jangan dibedah ulang
  tanpa bahan build/perangkat baru.
- Residual kualitatif nol massa tersisa: IPC
  socket/binder shell/adbd→recovery/fastbootd belum
  diquery (ramdisk tanpa servicemanager/system_server
  melemahkannya), pasangan permissive∧DAC-terbuka,
  kesamaan build/state unit vs acuan. Tidak satu pun
  patut bermassa tanpa fakta baru.
- Gerbang hidup tetap g (signer DA1), QMU
  discard-vs-stop, capture R, sisa sesi
  init-brick/rstmode/USB-host.
- Penentu berikutnya urut nilai/biaya: (1) bukti
  lapangan sesi berbayar yang sudah terjadi — tahap
  gagal + identitas DA + capture ada/tidak (bit g+R
  termurah; DA teridentifikasi 0x7024 ⇒ g=0, K≈A≈0,05%,
  U≈0,16%; capture utuh+SLA PASS seunit ⇒ R hidup
  biner); (2) uji donor segenerasi satu paket QMU +
  urutan sesi brutal31 §8 + observasi recovery;
  (3) offline murah query avtab socket/binder shell/
  adbd→recovery/fastbootd + inventaris socket ramdisk
  (menutup residual IPC, Δ0 diharapkan — termurah
  biaya, bukan penentu gerbang angka). Qwen web +
  DeepSeek web menunggu sesi browser utama — bila
  jawaban masuk, nilai sebagai suara tambahan terhadap
  sintesis ini, jangan ubah angka tanpa fakta/basis baru.
- Pelajaran panel: kelas salah tahap berulang tiga
  kali run ini (qwen L=adbd; gptoss+MiniMax
  p(kontrol|lolos)=shell) — definisi L dan 0,85 wajib
  dieksplisitkan tiap prompt, termasuk ke harness
  agent-team. DeepSeek satu-satunya turunan bersih
  R1; Gemini bersih R2/R3; Groq TPD makin mengikat
  (tiga ronde semua kena 429+tunggu); OpenRouter tetap
  429 harian. Token DeepSeek tercatat 36.872 (inti+
  OpenHands), kumulatif 6.959.594 + tak tercatat.
