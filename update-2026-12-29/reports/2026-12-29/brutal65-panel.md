# Brutal65 — Panel jembatan S_DA reachability: Δ0 titik + bendera arah, U tetap 0,62% vs target ≥60% — 30 Des 2026

Offline, HP tidak disentuh, tanpa PoC/flash/kirim/beli/login.
Bahan fakta mentah: `brutal64-penentu60.md` (produk
B·S_DA·Q_DA, syarat perlu ketiganya >0,5993, plafon
S_DA=1 → U 5,20%) + `brutal65-jembatan-sda.md` (warisan
preloader mati struktural; DA1/DA2 bangun stack storage
sendiri terinit+tervtable sebelum dispatcher; reachability
host pra-SLA nol, handler tulis DA2 hanya registry
pasca-SLA; monitor bukan escape; emulasi dispatch saja)
+ `brutal63-platform.md` (nol material baru penggerak
vonis). Baseline U 0,62%, target user U ≥60%. R1 fakta
mentah tanpa vonis koordinator, dua arah diuji jujur
(naik init terbukti vs turun reachability nol vs tetap
dobel-hitung); R2 verifikasi klaim C1–C6 anonim; R3
retry anggota 429. Turunan dihitung ulang eksak Decimal
koordinator. Cap: DeepSeek 14k, Gemini 8k, Groq-gptoss
2,5k, Groq-qwen 900, OpenRouter 6k, NVIDIA cap katalog
teruji bergiliran 5 model (Ultra/laguna 2000, nano-omni
4000, SuperVL/lightning 8000), Horde 2000,
OpenHands/MiniMax max3. OpenHands dimatikan, port 8000
mati terverifikasi.

**CATATAN ANGGOTA WEB: Qwen web (Berpikir) + DeepSeek
web (Pikir Mendalam) BELUM ada jawaban — menunggu
browser cloud parent** (`panel65-raw/qwen-web-error.md`,
`deepseek-web-error.md`, prompt siap). Suara tak dikarang.
Gagal = file error di manifest, bukan suara.

Peserta R1: empat suara Δ0 titik (Groq-qwen, SuperVL,
nano-omni, OpenHands — OpenHands harness/model DeepSeek
sama, bukan independen), dissent DeepSeek S_DA→0,04
dicabut sendiri di R2, MiniMax arah turun tanpa titik
(konsisten vonis akhir), dissent lightning B→0 gugur,
laguna tak koheren gugur, Horde sampah bobot nol, Ultra
kosong cap reasoning, Gemini/Groq-gptoss/OpenRouter 429
(R1+R3). R2: DeepSeek terima C1–C6; laguna tak koheren
lagi; Groq-qwen 429. Bukti per anggota:
`panel65-raw/anggota-manifest.md`.

Token DeepSeek (100M sekali pakai, usage estimated):
R1 11.386 + R2 9.127 + OpenHands 30.688 = **tercatat
panel ini 51.201**. Baseline yang diberikan tugas
8.414.797 adalah posisi sesudah panel62; panel63 yang
selesai sesudahnya tercatat 50.613 (`brutal63-panel.md`)
sehingga kumulatif benar sebelum panel65 = 8.465.410;
8.465.410 + 51.201 = **8.516.611** + tak tercatat
(MiniMax panel63+65/lama). Lainnya: Groq-qwen R1 3.283;
Gemini/Groq-gptoss/OpenRouter 0 (429); Horde 2.629;
NVIDIA Ultra 4.621, SuperVL 9.351, laguna 3.742+1.997,
nano 5.852, lightning 10.177.

Definisi dikunci panel43–63: A kontrol pra-DA (TXWIN);
g=P(min. satu kandidat DA1 lolos signer);
B|DA1=p(QMU)×p(sesi)×0,85×0,90 titik floor produk
(0,85=p(kontrol|lolos) jalur boot_to/DA2, p(sesi)=0,94
keberhasilan sesi — dua gerbang beda);
B=g×B|DA1; K=1-(1-A)(1-B); S_DA=P(storage ditulis
berguna | kontrol B); Q_DA mutu/severity;
E=A·S_pre·Q_pre+B·S_DA·Q_DA; U=1-(1-E)(1-L)(1-R);
kondisional 0,98 bukan penggerak. Anti-dobel utuh;
mekanisme persis ≠ massa baru tanpa frekuensi
berdenominator; kontrol vs unbrick terpisah; karangan
gugur.

## Vonis

**Δ0 persis semua titik; yang berubah justifikasi
S_DA dan bendera arahnya, bukan massa. U final 0,62%
[mekanis 0,202–1,278; envelope 0,1–2,0] eksak
0,6176377227799, gap ke target 60% =
59,3823622772201pp (target/U 97,14×). A 0,05%
[0,01–0,30], g 0,561 [0,36–0,73], p(sesi) 0,94,
p(QMU) 0,35, B|DA1 25% [13–35] produk 25,1685,
B 14,025%, K 14,0679875%, S_pre/Q_pre 0,20/0,40,
S_DA 0,09, Q_DA 0,36, E 0,45841%, L 0,13%, R 0,03%,
kondisional 0,98 — semua Δ0,00pp, rentang diam semua
kecuali status rentang S_DA di bawah.**

Tiga lapis alasan, dikunci panel:

1. **Justifikasi lama S_DA mati, rentangnya ikut mati.**
   Titik 0,09 rentang 0,04–0,15 panel11 beralasan state
   init tak diketahui + warisan vtable/BSS preloader tak
   terbukti. Brutal65 menutup keduanya berlawanan arah:
   warisan mati struktural (relokasi DA1 menimpa image/
   BSS preloader, crt0 menolkan 0x270000–0x2773D0) dan
   init terbukti dibangun ulang DA1/DA2 sebelum
   dispatcher (strap→probe UFS→blkdev type3 tervtable
   baca/tulis→register→clear-WP). Rentang 0,04–0,15
   tidak lagi punya dasar mekanisme; ia bukan CI dan
   tidak boleh dikutip sebagai rentang hidup. Justifikasi
   pengganti satu-satunya: **S_DA menghargai reachability
   host pra-SLA** — registry DA1 20 handler nol tepi ke
   jalur tulis (hanya ctrl-9 konstan), handler tulis DA2
   hanya registry besar pasca-SLA caller tunggal handler
   SLA, monitor DA2 loop charger bukan struct-escape.
2. **Arah cenderung turun di garpu (a), titik baru tak
   teridentifikasi.** Di bawah definisi berlaku
   (kontrol B = boot_to/DA2, dihargai 0,85), fakta
   reachability nol menekan S_DA ke bawah dan init
   terbukti tidak menaikkannya (init hanya berguna lewat
   tepi yang tak ada). Tapi memilih titik pengganti —
   termasuk 0,04 batas bawah rentang yang basisnya baru
   saja gugur — adalah judgment tanpa denominator,
   karangan menurut aturan ledger sendiri. Dissent
   DeepSeek R1 0,09→0,04 (U→0,3655915443244%) gugur di
   R2 C1 dan dicabut suaranya sendiri; MiniMax R1
   (arah turun wajib, titik tak sah dikarang, buku Δ0
   + bendera turun) adalah bentuk dissent yang sah dan
   diadopsi vonis ini. Menahan 0,09 dengan justifikasi
   baru **bukan** klaim 0,09 terkonfirmasi — wajib
   dicatat basis-swap + bendera, bukan validasi.
   Batas struktural untuk kalibrasi, bukan vonis:
   S_DA=0 → E 0,00004, U 0,16395460156%; S_DA=0,04 →
   U 0,3655915443244%; kemiringan eksak
   U(%)=0,16395460156+5,04092356911·S_DA.
3. **Dobel-hitung mengunci kedua arah.** Menaikkan
   S_DA dari init terbukti sambil menahan B/0,85 =
   menghitung tepi SLA/kontrol dua kali (init bersyarat
   kontrol yang definisinya boot_to). Menurunkan S_DA
   dari reachability nol sambil menahan B/0,85 =
   menghitung gerbang yang sama dari sisi lain, karena
   nol tepi pra-SLA adalah persis peristiwa yang
   dihargai 0,85 — bukan p(sesi)=0,94 (salah atribusi
   dissent R1, dikoreksi R2 C2). Menggerakkan titik ke
   arah mana pun secara sah menuntut B/0,85 dibuka dan
   diturunkan ulang bersama S_DA, bukan S_DA sendirian.

**Garpu definisi dikunci:** (a) kontrol=boot_to/DA2 =
satu-satunya garpu bermassa, S_DA 0,09 Δ0 + bendera
cenderung turun, rentang lama mati. (b) kontrol=PC
arbitrer di konteks DA1/DA2 = **label kondisional tanpa
massa** sampai primitif kontrol terbukti dan B/0,85
dibuka ulang; di garpu itu target panggil storage ada,
terinit, tervtable sebelum dispatcher (fakta brutal65)
sehingga S_DA kondisionalnya cenderung jauh di atas
0,09 — tapi memberi angka sekarang dengan B ditahan =
dobel-definisi, ditolak semua suara sah R1+R2.

Cacat gugur bagian itu saja: lightning B|DA1/B/E/U→0
(B bukan reachability handler tulis DA1; U→0 menghapus
suku A serta L,R — batas benar S_DA=0 adalah
U 0,16395460156%; satuan pp salah); laguna R1+R2 tak
koheren (S_DA turun tapi U baseline; lalu S_DA=0,04
sekaligus Δ0 dengan B=0); nano-omni gap aritmetika
salah (1,76pp, benar 59,38pp) vonis Δ0-nya berdiri;
Groq-qwen kontradiksi internal (S_DA efektif ~0 tapi
titik ditahan, terpotong cap) vonis Δ0-nya berdiri;
Horde seluruh isi sampah; Ultra kosong cap.

**Gerbang penentu menuju 60 tak berubah: produk bersama
B·S_DA·Q_DA** (brutal64: perlu ≥0,599319130859314,
kini 0,0045441, 131,89× di bawah; ketiganya wajib
>0,5993 sekaligus; S_DA=1 sendiri U hanya
5,20487817067%). Brutal63-platform nol kontribusi,
brutal64 audit nol suara, brutal65 nol massa baru —
ketiganya mengubah peta alasan, bukan angka.

## R1

Empat suara Δ0 titik (Groq-qwen, SuperVL, nano-omni,
OpenHands), dua dissent arah turun (DeepSeek bertitik
0,04, MiniMax tanpa titik), satu dissent B→0 gugur
(lightning), laguna tak koheren, Horde sampah, Ultra
kosong, Gemini/Groq-gptoss/OpenRouter 429, web belum
jawab. Kesepakatan lintas suara sah: justifikasi lama
gugur dua arah, rentang lama kehilangan dasar, garpu
(b) tanpa massa.

## R2

- DeepSeek terima C1–C6 seluruhnya: 0,04 karangan
  tanpa denominator, atribusi SLA ke 0,85 bukan
  p(sesi), B→0/U→0 salah, Δ0+bendera satu-satunya
  vonis tak mengarang, (b) label tanpa massa,
  aritmetika cocok. Dissent R1-nya dicabut.
- Laguna label terima/tolak garbled, vonis akhir
  S_DA=0,04 sekaligus Δ0 dengan B=0 — dissent gugur,
  bukan suara geser sah.
- Groq-qwen 429; R3 Gemini/Groq-gptoss/OpenRouter
  429 lagi. Sintesis dari konvergensi R1 empat suara
  Δ0 + MiniMax arah-tanpa-titik + R2 DeepSeek +
  hitung ulang koordinator.

## Sintesis koordinator

- Titik final = baseline panel63 persis: **K 14,07%
  [4,69–25,77 joint], U 0,62% [mekanis 0,202–1,278;
  envelope 0,1–2,0]**, Δ vs panel63 **semua 0,00pp**.
  Jangan kutip presisi; angka judgment terstruktur,
  bukan posterior terukur.
- Yang berubah hanya label/kelas bukti S_DA:
  ketidakpastian init panel11 tertutup, warisan
  preloader mati struktural, sisa S_DA murni harga
  reachability pra-SLA dengan bendera cenderung turun
  di garpu (a); rentang 0,04–0,15 mati sebagai rentang
  berdasar; garpu (b) PC arbitrer label kondisional
  tanpa massa. Panel berikutnya yang menurunkan ulang
  S_DA dari nol wajib membuka B/0,85 bersamaan dan
  menghargai reachability saja — menggeser S_DA
  sendirian dari 0,09 ke angka mana pun tanpa itu
  adalah dobel-hitung atau karangan.
- Penentu berikutnya urut nilai/biaya: (1) bukti
  lapangan sesi berbayar yang sudah terjadi —
  capture/error/identitas-generasi DA/log ROM/customer/
  da_ver; (2) tutup pengecualian formal brutal65
  offline: enumerasi blx register/indirect-call +
  penulis memori ke vtable/blkdev, bedah handler SLA
  0x69D0 sebagai gerbang tunggal; (3) peta offline
  kandidat lolos-signer vs generasi pasangan; (4) cek
  LK/recovery read-only satu boot; (5) hunt terarah DA
  pasca-Nov-2024 bernama + oracle signer
  pasca-Feb-2025; (6) donor segenerasi diskriminator
  QMU; (7) dump BootROM MT6833 persis bila muncul.
  Qwen/DeepSeek web menunggu browser parent.
- Pelajaran panel: dissent bertitik dari batas rentang
  mati gugur di R2 oleh suaranya sendiri; dissent arah
  tanpa titik (MiniMax) adalah bentuk sah menandai
  basis-swap; B→0 dari reachability adalah jebakan
  definisi baru — B tak pernah mensyaratkan handler
  tulis DA1. Token DeepSeek tercatat 51.201,
  kumulatif 8.516.611 + tak tercatat.
