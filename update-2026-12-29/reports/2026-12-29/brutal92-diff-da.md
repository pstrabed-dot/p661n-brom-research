# Brutal92-2 — Diff DA varian MT6833/MT6877: registry pra-SLA, sla_verify, bounds, dispatcher

Offline bahan lokal + sisir web publik anonim, 30 Des 2026.
Tanpa perangkat/PoC/login/beli/kirim. Basis: brutal91-panel
(ΔU 0,00pp, U titik 0,6176377227799%, plafon S_b=1
5,2048781706700%), brutal89/71 ledger, brutal29 diff
2023↔2024, brutal55 hunt DA varian, brutal21/49 signer/da_ver.
Semua hash/offset di bawah dihitung ulang run ini dari berkas
lokal (parser kontainer DA: count@0x68, entri stride 0xDC,
region {off,size,VA,sig_off} stride 0x14 mulai entri+0x28).

**VONIS: ΔU jujur 0,00pp. Nol varian DA publik baru yang
gratis-terambil; nol varian lokal yang lebih longgar di
gerbang yang mengikat. Taksonomi lokal kini terukur utuh
dalam tiga kelas: (A) DA2 ber-SLA registry-terpisah —
Transsion 2023, Transsion 2025-02, Transsion MT6768,
split_2025 (label brutal55: Vivo) — pool pra-SLA kontigu
{0x10009,0x40013,0x2000B,0x2000C,0x40016} stride 8,
registry besar di pool terpisah ±0xD0 sebelumnya;
(B) DA2 tanpa SLA registry-tunggal — AllInOne2021
MT6833+MT6853 dan split 15_2025/plain/Preloader — nol
0x40016, nol string SLA, kode besar (0x20006/0x40010/
0xE0003/0x20009) sepool dengan kode pra, jadi di dalam
DA2-nya sendiri semua handler terbuka pra-auth, TETAPI
DA1-nya gagal PSS K2 (brutal55) dan hash DA2 terpaku
DA1 segenerasi (brutal29 §4) sehingga kelas B tidak
pernah terjangkau di preloader Transsion; (C) DA_BR v6
MT6789 2025 format lain (XML SLA, nol konstanta
dispatcher v3.3001). Temuan identitas baru run ini:
kontainer "Hovatek MT6833 Sec 2024 patch" BUKAN build
2024 — DA1-nya byte-identik DA1-2023 (sha256 e3b53693…,
333.560 B) dan DA2-nya persis code-portion DA2-2023
(416.924 B = 417.180−256, sha256 b835e126… = hash yang
tertanam di DA1-2023), hanya header kontainer diganti
string 2021/03/10 dan field sig DA2 dinolkan. Jadi
"patch" itu repack 2023 tanpa tanda tangan DA2, bukan
generasi baru; registry/bounds/dispatcher-nya = 2023
persis. Paket-b-fw (Samsung A146P) tidak memuat DA sama
sekali dan K1/K2 Transsion tidak ada di preloader-nya.
MT6877: nol berkas DA lokal; web hanya daftar chip
v2310/v2312 di box berbayar + thread lama Nord CE2.**

## 1. Inventaris terukur (kontainer + split lokal)

| Varian | Kontainer/berkas | sha256 (16) | DA1 | DA2 |
|---|---|---|---|---|
| Transsion 2025-02-11 (`MT6833_2.bin`, 771.152 B) | `MTK_AllInOne_DA_v3.3001.2025/02/11.11:10_654171` | `fd05df0a1b8f96b1` | @0x39DC 334.360 B `df464021…` | @0x553F4 421.980 B `484627c1…` |
| Hovatek "Sec 2024 patch" MT6833 (765.296 B) | string `…v3.3001.2021/03/10.20:45_548178` | `10c86d3d9409b7f6` | @0x39DC 333.560 B `e3b53693…` = DA1-2023 | @0x550D4 416.924 B `b835e126…`, sig_off=0 |
| Hovatek MT6768 patch (635.520 B) | `…v3.3001.2020/12/09.10:12_536568` | `d4064ad24d9a1fe4` | 258.568 B `6df2a303…` | 362.140 B `feee888e…`, sig_off=0 |
| AllInOne 2021 (1.530.180 B, 2 entri) | `…v3.3001.2021/02/04.13:36_536568` | `c59b5d096ffc5465` | MT6833 330.088 B `49d79d5e…`; MT6853 349.736 B `b100fdcf…` | MT6833 407.964 B `c9e5633a…`; MT6853 426.956 B `bfdb6beb…` |
| DA_BR MT6789 v6 (768.496 B) | `MTK_DA_v6_2025-06-13 13:39:37` | `1a9c21f271ca6f0e` | 408.536 B `f0ecd8fd…` | 359.772 B `d02f8fd2…` |
| split_15_2025 (label brutal55 Oppo/Realme) | — | DA1 `722bc214…` / DA2 `c1591cde…` | 337.208 B | 410.108 B |
| split_2025 (label brutal55 Vivo) | — | DA1 `0f9bda3b…` / DA2 `a218b7fd…` | 335.824 B | 419.964 B |
| split_plain | — | DA1 `8a276ace…` / DA2 `9a3a1588…` | 330.088 B | 411.004 B |
| split_Preloader | — | DA1 `3b495557…` / DA2 `c1591cde…` (=15_2025 DA2) | 333.080 B | 410.108 B |
| split DA1 (1)/(2), DA2 (1) | — | `dc4460e4…`/`dd1c2908…`/`c3a3eb7c…` | 335.944/338.104 B | 410.108 B |

Catatan identitas: DA1 AllInOne-MT6833 dan split_plain DA1
sama ukuran 330.088 B, beda hash (`49d79d5e…` vs
`8a276ace…`) — beda di wilayah sig/ekor, bukan kode
registry (pool kode identik, §2). DA2 split_Preloader =
DA2 split_15_2025 byte-identik. Nol entri MT6877 di
kontainer mana pun lokal (entri terparse: 6833, 6768,
6853, dan v6 hw-field 0x1208 bukan format v3.3001).

## 2. Registry pra-SLA: dua arsitektur terukur dari pool kode

Metode: scan word pool (<0x20000) untuk kode
{0x10000,0x10009,0x40013,0x2000B,0x2000C,0x40016,0x40010,
0xE0003,0x20006,0x20009}; movw/movt r0 tidak dipakai
registry ini (nol hit semua varian — kode dimuat dari pool).

Kelas A (ber-SLA, registry terpisah) — pool pra kontigu
stride 8, pool besar terpisah sebelumnya:

| DA2 | Pool pra (0x10009→0x40016) | Pool besar (contoh) |
|---|---|---|
| Transsion 2025 | 0x11BBC,0x11BC4,0x11BCC,0x11BD4,0x11BDC | 0xE0003@0x11AF4, 0x20009@0x11AFC (mati, brutal29) |
| Hovatek=2023 | 0x11440…0x11460 stride 8 | 0x20006@0x11368, 0x40010@0x11370, 0xE0003@0x11378, 0x20009@0x11380 |
| MT6768 | 0xC930…0xC950 stride 8 | 0x20006@0xC868, 0x40010@0xC870, 0xE0003@0xC878, 0x20009@0xC880 |
| split_2025 | 0x11508…0x11528 stride 8 | 0x20006@0x11438, 0x40010@0x11440, 0xE0003@0x11448; **nol 0x20009** |

Kelas B (tanpa SLA, registry tunggal) — nol 0x40016,
kode besar sepool ±0x100 sebelum/sekeliling kode pra:
AllInOne-MT6833 DA2 pool 0x10834(0x20006),0x1083C(0x40010),
0x10844(0xE0003),0x1084C(0x20009),0x1086C(0x2000C),
0x10894(0x40013),0x1089C(0x2000B); pola sama MT6853
(0x1086C…0x108DC), split_15_2025/Preloader/DA2(1)
(0x10D88…0x10DF8), split_plain (0x1092C…0x10994).
Artinya permukaan pra-auth DA2 kelas B = seluruh
registry-nya — tetapi hanya bila DA2 itu bisa di-boot,
yang mensyaratkan DA1 segenerasi lolos signer preloader
Transsion; semua DA1 kelas B gagal PSS K2+K1 terukur
(brutal55 §3) dan pasangan silang gagal hash DA2
(brutal29 §4). Kelas B longgar di lapis yang tidak
terjangkau, persis pola pasca-SLA 2023.

DA1 semua varian v3.3001: pool 0x10009 tunggal
(0x8F54–0xA154 tergantung build) + 0x40010 ada di semua
kecuali Transsion 2025 (dihapus, brutal29 §2.1) — tidak
ada DA1 lokal dengan handler pra ekstra di luar
check_rpmb_key_status baca-status itu.

## 3. sla_verify: tiga keadaan

- **Transsion 2025**: string `sla_verify():Transsion
  Customized. 2025-01-16.` + `SLA random data invalid.`
  (ekstra vs 2023) + EMSG/Mismatch/PASS/signature invalid;
  modulus SLA `4f1ef5b4…` di DA2 region 0x4FF38
  (sha256 modulus `4f1ef5b4d4009da1…` atas 256 B).
- **2023 (=Hovatek) & MT6768 & split_2025**: `sla_verify.`
  + EMSG/Mismatch/PASS/signature invalid, tanpa
  random-data. Modulus Transsion yang sama ada di
  DA2-2023 @0x4F4A4 (324.556) dan DA2-MT6768 @0x440DC
  (278.764) — modulus SLA lintas chip Transsion, bukan
  per-chip. split_2025: nol modulus itu (auth vendor
  sendiri), dan nol handler set_register (0x20009 absen
  pool + string) — SLA vendor lain, bukan celah.
- **Kelas B**: nol string `SLA …`/`sla_verify` sama
  sekali di DA2 (hanya `sla_en` efuse + cabang log
  `DA SLA Customer Disabled.` di sebagian). Bukan
  "SLA dimatikan" yang bisa dipinjam: signer DA1-nya
  yang gagal duluan.
- **DA_BR v6**: `SLA EMSG Received.` + `SLA signature
  invalid.` + XML `<sla version="3.0">`, modulus
  Transsion ada @DA2 0x55130 (348.496), nol PASS/Mismatch
  string — format generasi lain, signer `fce5968b…`
  gagal K2 (brutal55).

da_ver getter `{1,7,N}` hanya kelas Transsion: 2023
N=2 (DA1@0x38C9E, DA2@0x4A25A), 2025 N=4 (DA1@0x38D56,
DA2@0x4AA7A), MT6768 N=2 (DA1@0x2CF02, DA2@0x3F096);
kelas B + split_2025 + v6 nol getter bentuk itu.

## 4. Bounds-check

String bounds partisi hanya di Transsion 2025:
`Input offset[0x%x] exceed partition max size…`
(write_otp, DA1+DA2) dan `offset[0x%llx] is not less
than the partition…` (set_rsc_info) — persis dua gate
baru 2024 brutal29 §5.2. Semua varian lain (2023,
MT6768, AllInOne, split semua) nol kedua string;
DA_BR v6 hanya rsc-string. Bounds longgar kelas
B/2023 seluruhnya pasca-SLA atau di DA yang tidak
ter-boot — tidak menyentuh gerbang pra-auth.

## 5. Dispatcher/latch sidik jari

Konstanta pool 0xC0010001 (latch-reject) / 0xC0010003
(sentinel): DA2 kelas A = 13/2, DA2 kelas B = 8/2,
DA1 Transsion/split_2025 = 5/2, DA1 kelas B = 2–3/2,
DA_BR v6 = 0/0. Selisih 13 vs 8 konsisten registry
besar terpisah kelas A (dispatcher yang sama dipakai
dua registry); latch semantik identik sudah tuntas
brutal29 §3 untuk 2023/2024 dan tidak ada varian lokal
dengan konstanta sentinel berbeda. Nol dispatcher
alternatif yang lebih pemaaf di bahan lokal.

## 6. Paket-b-fw + hunt publik baru

- `paket-b-fw/preloader_a146p_ezk1.img` 4.194.304 B
  sha256 `b53cfdc4f86a9364…`, build stamp
  `20261117-103315`, platform mt6833 — preloader Samsung
  saja, nol DA di paket-b-fw (hanya BL tar.md5 + lz4 +
  img ini). Modulus K1 (`0d14f0d6…`, dari LI9 @0x65C78)
  dan K2 (`89681617…`, LI9 @0x65D78) keduanya TIDAK
  ditemukan di preloader Samsung — signer per-vendor,
  bukan oracle rotasi Transsion. Nilai paket-b tetap
  diff preloader CVE (paket-b-bahan-diff-preloader.md),
  nol untuk DA.
- Web sesi ini: nol berkas DA MT6833/MT6877 gratis baru.
  Yang terindeks hanya (a) log Infinity CM2: 
  `MTK_AllInOne_DA_v2310/v2312.bf41` daftar chip memuat
  MT6833+MT6877 dan `DA_BR_MT6833.c8d9` — berkas di box
  berbayar, sama brutal55; (b) thread XDA 9 Des 2026
  Nord CE2 MT6877 (DAA 0x7024, Carbonara DA 2022) —
  chip/vendor lain, sudah di ledger platform;
  (c) klaim tool berbayar/encyclopedia 2026 tanpa berkas
  atau hash yang bisa dibuka. Nol unduhan dilakukan.

## 7. ΔU + sisa

ΔU = **0,00pp eksak**: tidak ada massa berdenominator
baru; g (signer), S_DA (SLA), Q_DA tidak tersentuh —
kelas B longgarnya di balik signer yang gagal terukur,
Hovatek ternyata 2023 repack, Samsung/MT6877 nol berkas.
Target ≥60% belum tercapai (jarak 59,382pp titik
kontinuitas brutal91). Sisa hunt DA yang masih bernilai
tidak berubah dari brutal55 §4: berkas
`MTK_AllInOne_DA_v2312.bf41…`/`DA_BR_MT6833.c8d9` bila
pernah bocor gratis, atau preloader Transsion
pasca-Feb-2025 sebagai oracle K2 — bukan DA vendor
lain, bukan repack Hovatek, bukan paket scatter.

Pengecualian eksplisit (99%): registry kelas B dinilai
dari pool kode + string, bukan simulasi registrasi
penuh per varian (cukup: vonisnya digantung signer
DA1 yang sudah terukur gagal); isi sla_verify tidak
di-diff instruksi-per-instruksi antar kelas A (string+
modulus+pool identik kelasnya); label vendor split
diwarisi brutal55; nol eksekusi perangkat/PoC.
