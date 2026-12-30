# Brutal67 — Skor rubrik Q_DA G1–G5 atas inventaris image lokal + write-set W — 30 Des 2026

Offline saja, unit brick anonim, HP tidak disentuh, tanpa
PoC/flash/kirim/beli/login. Bahan: brutal66 (rubrik
G1–G6, skenario D1–D10, definisi Q_DA + ledger H),
brutal64 (produk B·S_DA·Q_DA), brutal65 + panel65
(jembatan S_DA = reachability pra-SLA), brutal12/18
(img_auth/AVB), brutal42/43/46 (configure-LU/clear-WP),
BEDAH-V612 (paket stok). Inventaris di bawah diverifikasi
run ini: hash dihitung ulang dari file lokal, isi arsip
didaftar + image kecil diekstrak ke scratch dan dihash,
header AVB/boot/vendor_boot dibaca, scatter diparse,
GPT dump acuan dibaca (`hasil-gpt-misc.txt`, CRC cocok).

## Vonis

**Q_DA tidak bisa diberi titik baru yang sah. Tetap
placeholder beku 0,36, ΔU = 0,00pp persis, U tetap
0,6176377227799%.** Bukan karena 0,36 benar — karena
yang berubah run ini adalah lapis q_i, bukan w_i:

1. **Inventaris ternyata jauh lebih kuat dari asumsi
   brutal66.** Di lokal ada paket scatter stok lengkap
   P661N V612 (slot A utuh + super + vbmeta trio),
   hash arsip terverifikasi, scatter-nya cocok offset
   demi offset dengan GPT dump acuan. D9 (salah image)
   tertutup **kondisional** untuk unit V612 varian
   Base — cabang biner yang brutal66 §5.4b sebut
   sebagai satu-satunya jalan titik bergerak.
2. **Tapi massa D9 tidak pernah dinyatakan**, generasi/
   varian unit anonim tidak diketahui (V612 Base vs
   Global vs di atas V612), dan w_i D1–D10 tetap nol
   informasi offline. Menggeser 0,36 sekarang =
   memindahkan karangan dari Q ke w, persis yang
   dilarang brutal66 §3. Syarat §5.4b tidak terpenuhi:
   cabang runtuh, massanya tidak ada.
3. Yang sah dihasilkan run ini: skor G1–G5 berjangkar
   bukti (§3), write-set minimal bertahap W* (§2),
   tabel q_i D1–D10 yang kini terikat inventaris nyata
   (§4), kelas H per sesi (§3 G4). Itu menaikkan kelas
   bukti Q_DA dari "judgment tanpa rubrik" menjadi
   "placeholder dengan q_i terukur, w_i terbuka" —
   labelnya wajib ditulis begitu.

Aritmetika (Decimal, komponen brutal64: B=0,14025,
S_DA=0,09, A=0,0005, S_pre/Q_pre=0,20/0,40,
L=0,0013, R=0,0003): E=0,0045841,
U=1−(1−E)(1−L)(1−R)=0,6176377227799%. Kemiringan
dU/dQ_DA = 1,2602308922775 pp per satuan Q — andaipun
Q digeser ±0,10 karangan, U hanya ±0,126pp; vonis 60%
tidak tersentuh (brutal64: Q=1 pun U=1,42418549384%).

Ambang hasil yang dipakai (brutal66 §1, dinyatakan
sebelum angka): **dapat diterima = kelas ≤S2** (boot
normal; data boleh hilang S1; identitas/kalibrasi
terdegradasi S2 masih dihitung). Bila ambang diperketat
ke ≤S1, q D6 runtuh ke ≈0 dan q D5 tetap (S1) — titik
populasi tetap tak teridentifikasi di kedua ambang.

## 1. Inventaris image lokal yang benar-benar ada

### 1.1 Paket scatter stok V612 — tulang punggung I

`R5-itel-Power-55-P661N-17.rar` (paket lokal)
5.634.235.518 B, sha256
`cad0e74d5bdb4662d22b76dce9f15561c0f6b25ba99c46f0daee03afb9acb984`
(dihitung ulang run ini, cocok catatan BEDAH-V612/
hash resmi yang tercatat di sana). Isi: 69 file,
7.262.055.105 B, tanggal 6 Jan 2025, paket
`P661N-H334IJKLN-T-GL-250106V612`, project scatter
`p661n_h334`, platform MT6833. System A13
(TP1A.220624.014, incremental 250106V1597) di atas
vendor A12 (SP1A.210812.016, 250106V571) — campur
generasi bawaan paket, bukan cacat inventaris.
Dua varian dalam satu arsip (version.csv): **Base**
(super 4.470.609.496 B) dan **Global** (super
2.180.883.376 B, vbmeta beda hash, tkv beda checksum;
image boot-chain lain sama checksum-nya di
Checksum.ini kedua varian).

Scatter `MT6833_Android_scatter.txt` (56.013 B, seksi
EMMC+UFS identik layout): 58+ entri, offset/ukuran
**persis sama** dengan GPT dump acuan
(`gpt_sdc_1m_21_vixl.bin` 1.048.576 B sha256
`8d9ef3dc…a603`, header+entries CRC cocok, 58 partisi
bernama, misc BCB magic `0x42414342` cocok). Contoh
jangkar: vbmeta_a 0xA708000/8 MiB, lk_a
0x26600000/2 MiB, boot_a 0x27000000/40 MiB,
vendor_boot_a 0x29800000/64 MiB, tee_a 5 MiB vs
tee_b 8 MiB, super 0x4B000000/0x228870000,
userdata 0x286800000. Scatter download-set
(is_download=true): preloader (LU0/LU1), vbmeta trio
slot A, md1img/spmfw/pi_img/dpm/scp/sspm/mcupm/gz/
lk/logo/boot/vendor_boot/dtbo/tee slot A, logo_b,
super, tkv_a/b, tranfs, userdata. Slot B selain logo
= NONE (paket bawa slot A saja). Partisi identitas/
data (proinfo, misc, nvcfg, nvdata, metadata, persist,
protect1/2, seccfg, otp, nvram, frp) = NONE,
is_download=false — vendor sendiri tidak menimpanya.

Image inti hasil ekstrak+hash run ini (ukuran file ≤
ukuran partisi scatter di semua baris):

| Image | Byte | sha256 (16 awal) | Catatan |
|---|---|---|---|
| boot.img | 41.943.040 | `d5aec591b6feb410…` | = dump boot stok persis; fp V571 |
| vendor_boot.img | 67.108.864 | `ba0cd46f04269a4a…` | = dump vendor_boot persis; recovery di sini (v612) |
| dtbo.img | 8.388.608 | `501f6dfe8d55af77…` | = dump dtbo_a persis; fp V571 |
| lk.img | 1.271.264 | `c754ab431a3fb3ee…` | prefix persis dump lk_b (dump 2 MiB, nonzero s.d. 1.271.334) |
| tee.img | 982.368 | `e1a8670fbf4b5e8f…` | prefix persis dump tee_b |
| mcupm.img | 404.704 | `e65908148f540fac…` | prefix persis dump mcupm_a/b (identik satu sama lain) |
| sspm.img | 657.744 | `a9b8b654eb7f6023…` | prefix persis dump sspm_b |
| dpm.img | 148.320 | `ca1792b337e37945…` | prefix persis dump dpm_a |
| spmfw.img | 14.848 | `136dc96d3518c19a…` | prefix persis dump spmfw_a |
| gz.img | 2.704.944 | `ac5e7d719467f084…` | tak ada dump pembanding lokal |
| scp.img | 403.120 | `da0f4d4f4080d80…` | idem |
| pi_img.img | 5.840 | `dea99e49957c1f89…` | idem |
| md1img.img | 64.085.584 | (di arsip, CRC `5755D9E5`) | partisi 200 MiB |
| vbmeta.img | 12.288 | `1de522a2e400955c…` | AVB alg 1 SHA256_RSA2048, rollback 1, flags 0, avbtool 1.2.0 |
| vbmeta_system.img | 4.096 | `a57f55bc9598db1…` | alg 1, rollback 1, flags 0 |
| vbmeta_vendor.img | 4.096 | `1cceb61cce66634…` | alg 1, rollback 1, flags 0 |
| Global/vbmeta.img | 12.288 | `694a3c56e00d51db…` | beda dari Base — varian wajib dipilih sadar |
| super.img (Base) | 4.470.609.496 | (di arsip; Global 2.180.883.376 B CRC `82D35052`) | partisi 0x228870000; slot A saja di dalam |
| super_empty.img | 5.704 | `05ea489c46087d1…` | metadata dynamic kosong |
| tkv.img | 528.576 | `a7ff368b2881f7e…` | di luar W* (§2) |
| preloader_ufs.img | 436.380 | `b11e2edc36e0f34…` | beda 11 B dari dump preloader_b di header+0x218; **di luar W*** |
| preloader_p661n_h334.bin | 432.284 | `1272682d031309bc…` | file scatter preloader; di luar W* |
| userdata.img | 15.417.692 | (di arsip) | image format; di luar W* inti |
| tranfs.img | 94.356 | (di arsip) | di luar W* |

Prefix-match boot-chain paket↔dump unit acuan adalah
bukti generasi/signer konsisten untuk kelas V612 —
bukan bukti unit brick anonim segenerasi itu.

### 1.2 Dump partisi lokal (pembanding, bukan I utama)

Di folder dump partisi lokal (+ salinan identik): preloader_a
`0a8b7957…` / preloader_b
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(4.194.304 B, acuan bedah brutal10–65), lk_b
`a487d88c…`, boot_b `b5f2c6a7…` (kernel 12.579.723 B,
fp V571 — kernel beda dari stok paket 19.612.717 B,
jadi boot_b dump **bukan** stok murni), dtbo_b
`be529bf5…` fp **250106V612 A13** (beda generasi dari
dtbo_a/paket V571 — slot B unit acuan lebih baru dari
paket), Tvendor_boot `7124df87…` fp 250723V610,
vbmeta sampel 4.096 B `f6da5489…` alg 2
SHA256_RSA2048 rollback 0 **flags 2**
verification-disabled, provenance tak terverifikasi
(brutal18) — **dikeluarkan dari I**. LK editan
(`lk_no_orange_state.img d6ad0ff9…`, kandidat
voldown `871dbc6e…`) dikeluarkan dari I (G2).
Tidak ada lokal: super di luar arsip, init_boot,
vbmeta_system/vendor di luar arsip, nvram/nvdata/
nvcfg/proinfo/seccfg/metadata/persist/frp dump,
scatter P661N di luar arsip (yang ada fixture dummy
MT6789 6–9 B, bukan image). DA lokal
`MT6833_2.bin fd05df0a…3d02` (771.152 B) adalah alat
sesi, bukan image restore — tidak masuk I.

**Image-set I paling defensible** = download-set
slot A paket V612 **Base** (boot-chain + vbmeta trio
Base + super Base), dengan Global sebagai alternatif
berlabel bila varian unit terbukti Global. Dump lokal
hanya pembanding hash; image editan/sampel flags-2/
kernel non-stok dikeluarkan.

## 2. Write-set minimal W* (bertahap, kondisional B+S_DA)

W di bawah adalah rencana **bila** kontrol+storage
tercapai (garpu brutal65/66); ia tidak mengklaim
pintu host pra-SLA ada. Prinsip: slot A saja (slot B
tak disentuh = jalan balik), vbmeta+misc sebagai
commit terakhir, readback hash tiap partisi sebelum
tahap berikut, berhenti (S4, bisa coba lagi) bila
W0 tidak cocok — jangan menulis di atas layout yang
tidak terverifikasi.

- **W0 (nol tulis):** baca GPT vs scatter (58 partisi,
  offset/ukuran), misc BCB slot metadata, hash
  partisi slot A/B, identitas generasi dari
  vbmeta/super props bila terbaca. Ketidakcocokan
  layout/generasi ⇒ abort sebelum tulis apa pun
  (menutup D7/D9 menjadi S4, bukan S5).
- **W1 (D1 saja):** misc BCB saja (partisi 512 KiB;
  metadata AB di offset 0x800, 32 B). Nol image.
- **W2 (inti boot-chain slot A, D2/D3):** lk_a, tee_a,
  mcupm_a, sspm_a, gz_a, boot_a, vendor_boot_a,
  dtbo_a, lalu vbmeta_system_a + vbmeta_vendor_a +
  vbmeta_a terakhir. Byte image total **123.482.016**
  (partisi total 185.597.952). Urutan: firmware
  kecil dulu, boot/vendor_boot/dtbo, vbmeta trio
  penutup; misc slot-active (W1) paling akhir.
- **W2+ (firmware pendamping, bila hash W0 mismatch):**
  + md1img_a, spmfw_a, pi_img_a, dpm_a, scp_a
  (+64.657.712 B; total 188.139.728 B).
- **W3 (D4 / restore penuh slot A):** W2+ + super
  Base 4.470.609.496 B (total 4.658.749.224 B).
  super_empty hanya bila metadata dynamic terbukti
  rusak dan format diterima (S1).
- **Tidak pernah di W*:** preloader LU0/LU1, pgpt/
  sgpt, seccfg, nvram/nvdata/nvcfg/proinfo/protect/
  persist/frp/otp, metadata, userdata, tranfs, tkv,
  logo (kosmetik), seluruh slot B. userdata.img
  paket hanya sebagai format sadar S1 di luar W*
  inti, sesudah W3 terbukti boot-ke-recovery.

Bandingkan download-set vendor mentah: ±4.679.065.652 B
termasuk preloader+userdata+tranfs+tkv+logo_b — W*
membuang persis bagian yang bisa mengeskalasi brick
(S5) atau menghapus data/identitas tanpa kebutuhan.

## 3. Skor gerbang G1–G5 (atas I + W*)

| Gerbang | Skor | Bukti |
|---|---|---|
| G1 Image persis | **Lolos kondisional** (V612 Base); tak diketahui untuk unit anonim | Paket lengkap slot A+super+vbmeta trio, hash arsip cocok, ukuran ≤ partisi, scatter = GPT acuan offset demi offset, boot-chain prefix-match dump acuan. Lubang: generasi/varian unit brick tak diketahui (Base vs Global super/vbmeta beda; unit di atas V612 akan mismatch super/vendor); slot B paket kosong (dimitigasi W* slot A saja); gz/scp/pi_img/md1img tanpa dump pembanding. |
| G2 Verify/ARB/policy | **Lolos untuk image I; plafon tak diketahui** (ARB unit) | vbmeta trio alg 1 SHA256_RSA2048 rollback 1 flags 0 berantai (brutal18/BEDAH-V612); img_auth hidup lk/tee/mcupm/sspm (brutal12 tabel policy, indeks kunci 0); image editan + vbmeta flags-2 dikeluarkan dari I. Tak terbaca offline: indeks ARB OTP/proinfo unit vs rollback 1, state lock/seccfg unit. Gagal keras hanya bila image editan dipaksa masuk — W* tidak. |
| G3 Write-set minimal+urutan | **Lolos** | W* bertahap W0→W3 di atas, byte terhitung, preloader/GPT nol, slot B nol, vbmeta+misc commit terakhir, readback per partisi, abort W0 = S4 bukan S5. |
| G4 Layout/LU/RPMB/seccfg | **Lolos untuk W*; H tetap tercatat** | W* nol tulis config LU/RPMB/seccfg/WP. Paparan otonom sesi (di luar Q, masuk H brutal66): clear-WP RPMB maks 3+3 counter tiap init DA1/DA2 lolos (brutal46), configure-LU maks 4× tulis persisten bila pemicu config terpenuhi (brutal42/43) — terjadi juga pada sesi gagal, jadi tidak boleh didiskonkan ke Q_DA. Kelas H per sesi: counter-burning + WP terbuka persisten + risiko layout; bukan nol walau W* disiplin. |
| G5 Data+identitas | **Lolos untuk W* inti; gagal keras untuk S0 pada D5/D6** | W* nol sentuh userdata/metadata/nvram/nvdata/proinfo/seccfg; tak ada backup identitas unit lokal (dan image identitas unit lain tidak boleh dipakai). Konsekuensi jujur: D5 ⇒ S1 pasti bila format; D6 ⇒ S2 terbaik, S0 tak terjangkau dari I. Di ambang ≤S2 keduanya masih bisa dihitung; di ambang S0 keduanya q≈0. |

G6 plafon HW (brutal66): selalu tak diketahui offline,
memasang q_i < 1 di semua skenario. Tidak ada gagal
keras G1–G5 untuk W* pada unit V612 Base; satu-satunya
"gagal" adalah kondisional generasi/varian unit (G1)
dan S0-D5/D6 (G5) — keduanya plafon, bukan diskon
persen karangan.

## 4. q_i per skenario D1–D10 (pita jangkar brutal66, terikat bukti run ini)

q_i = P(hasil ≤S2 | B, S_DA, W*, I, skenario D_i).
Pita tidak dipersempit tanpa denominator; yang berubah
run ini adalah jangkar buktinya, bukan lebarnya —
kecuali D7 yang memang dipersempit oleh disiplin W*.

| # | q_i | Jangkar run ini |
|---|---|---|
| D1 slot/misc salah | 0,8–0,95 | W1 misc saja; misc acuan terbaca formatnya; plafon = kesehatan slot tujuan tak diketahui |
| D2 boot/vendor_boot/vbmeta korup | 0,7–0,9 | W2 lengkap + vbmeta trio bertanda; plafon = super unit segenerasi V571-vendor atau tidak |
| D3 LK/TEE/ATF korup | 0,6–0,85 | lk/tee/mcupm/sspm paket prefix-match dump, img_auth hidup; plafon = ARB unit vs rollback 1 |
| D4 super/dynamic rusak | 0,5–0,8 | super Base+Global ada di arsip; plafon = varian unit + metadata dynamic tak disentuh |
| D5 userdata/metadata rusak | boot 0,5–0,8; S0 ≈ 0 | W* tak menyentuh metadata; format = S1 (masuk ambang ≤S2) |
| D6 nvram/proinfo/seccfg rusak | S2 0,4–0,7; S0 rendah | nol image/backup identitas di I (memang tidak boleh ada); hasil terbaik terdegradasi |
| D7 GPT/layout/LU berubah | **0–0,2 di dalam W*** (jangkar brutal66 0,2–0,5 mengasumsikan rekonstruksi layout diizinkan) | W* menolak menulis GPT/LU; W0 abort mengubah D7 menjadi S4 aman, bukan boot. Layout acuan sendiri diketahui persis (scatter=GPT), jadi cabang rekonstruksi di luar W* tetap mungkin secara informasi — tapi itu W lain dengan risiko S5, bukan W* |
| D8 RPMB kunci/counter/WP | 0,1–0,4 | keadaan unit tak terbaca offline; clear-WP sesi masuk H, bukan q |
| D9 image salah generasi | ≈0 untuk image itu; **massa D9 tertutup kondisional** | I lengkap V612 Base + W0 cek generasi ⇒ D9 terdeteksi sebelum tulis (S4). Sisa D9 populasi = P(unit bukan V612 Base) — itu w, bukan q |
| D10 HW | ≈0 | tak terukur offline; readback bisa cocok di media sekarat (milik Q, brutal66) |

**w_i: seluruhnya tak terukur offline.** Tidak ada
denominator distribusi penyebab brick, generasi unit,
varian Base/Global, keadaan RPMB/seccfg/layout unit.
Satu unit anonim tanpa log tahap = nol informasi w.
Maka Q_DA = Σ w_i·q_i tidak teridentifikasi: pita q_i
di atas konsisten dengan Q populasi dari ≈0,1
(massa D7–D10 dominan) sampai ≈0,85 (massa D1–D4
dominan), dan 0,36 berada di dalam rentang konsisten
itu tanpa dibuktikan olehnya.

## 5. Akibat ledger

1. **Titik Q_DA tetap 0,36 placeholder beku, ΔU
   0,00pp, U 0,6176377227799%.** Label wajib:
   "placeholder judgment warisan panel12; q_i kini
   terukur rubrik G1–G5 atas I/W* V612 Base (brutal67),
   w_i terbuka; bukan posterior, bukan severity."
2. Severity otonom (clear-WP 3+3, configure-LU maks4,
   WP persisten) tetap di ledger H, tidak di Q
   (brutal66 §1) — skor G4 run ini mengonfirmasi
   pemisahan itu dengan W* konkret.
3. Jalan titik bergerak yang sah tetap dua (brutal66
   §5.4): (a) denominator lapangan distribusi
   skenario/generasi/hasil; (b) massa D9 dinyatakan
   dulu lalu ditutup oleh inventaris — run ini
   menyelesaikan separuh (b) (inventaris terbukti
   lengkap kondisional), massanya tetap belum ada.
   Fakta lapangan termurah yang membuka w: generasi/
   varian unit + tahap gagal persis + isi misc/GPT/
   seccfg/RPMB terbaca — semuanya di luar offline.
4. Sensitivitas untuk panel: U(Q) =
   0,16395460156% + 1,2602308922775·Q_DA (pp).
   Q=0,25→0,479012324629375%; Q=0,55→0,857081592312625%;
   Q=1→1,4241854938375%. Tidak ada Q yang sah
   menggerakkan vonis 60%.

**Vonis akhir brutal67: rubrik G1–G5 lolos kondisional
atas inventaris nyata — paket scatter V612 lengkap
terverifikasi hash, scatter=GPT acuan, boot-chain
prefix-match dump, vbmeta trio RSA2048 rollback 1
flags 0, write-set bertahap W* 123 MB inti / 4,66 GB
penuh tanpa preloader/GPT/LU/RPMB/identitas/data —
sehingga q_i D1–D10 kini berjangkar bukti dan D9
tertutup kondisional untuk unit V612 Base. Tetapi
w_i tetap tak terukur offline dan massa D9 tak pernah
dinyatakan, jadi Q_DA tidak memperoleh titik baru yang
sah: tetap placeholder 0,36, ΔU eksak 0,00pp, U tetap
0,6176377227799%. Keyakinan tinggi pada inventaris/
skor gerbang (hash+header+scatter run ini); keyakinan
sedang pada pita q_i (jangkar judgment brutal66,
tidak dipersempit tanpa denominator).**
