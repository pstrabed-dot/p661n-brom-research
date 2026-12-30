# Brutal22-A — Oracle K1/K2 semua bahan lokal + DA2 SLA vs OEM 2023/2024

Offline read-only, 30 Des 2026. Tidak ada unduhan binary,
PoC/payload/flash/pesan, HP tidak disentuh. Acuan
`brutal21-da-generasi.md`. Semua hash/offset/verify dihitung
ulang run ini dari berkas lokal. PSS manual MGF1-SHA256,
e=65537, salt 32 B, trailer `0xBC`; catatan implementasi:
DB[0] boleh `0x80` (emBits `0x800`, terbukti di DA2-2024
DB=`80 00…00 01‖salt`) — pemeriksa yang memaksa DB[0]=0
salah menolak DA2-2024.

**VONIS: (1) K2 hanya hidup di preloader P661N (salinan
slot A/B/body) — nol di image partisi, DA, auth, RS4, dan
bahan lain dalam cakupan scan; K1 sebaliknya adalah kunci
root image Transsion lintas chip (P661N + RS4/G99 +
MT6768 DA) dan muncul sebagai issuer+subject cert di
semua image bertanda tangan lokal. (2) DA2 punya DUA
modulus berbeda peran dan nasib generasinya berlawanan:
modulus SLA/EMSG 2023 = 2024 byte-identik
(sha256 `4f1ef5b4…23937`), sedangkan modulus OEM-custom
cert1-root BERBEDA — 2023 `e00814eb…1311` (M23, bukan K1),
2024 = K1 `0d14f0d6…c1f9`. Catatan brutal21 §2/§6
("modulus SLA DA2 berbeda antar generasi") dengan ini
terputus dan terkoreksi labelnya: yang berotasi
2023→2024 adalah kunci OEM cert, bukan kunci SLA.
(3) PSS oracle atas 29 region DA MT6833 unik lokal +
1 DA1 MT6768: yang lolos K2 hanya pasangan Transsion
2023, pasangan 2024, dan — temuan baru — DA1 MT6768
Sec-2024 patch (signer K2 = signer DA Transsion lintas
chip, bukan khusus P661N). Tidak ada DA pasca-2025 lokal:
kontainer termuda 2025/02/11 (build DA1 Nov-2024), nama
"2025" lain adalah build 2020–2023 vendor lain, semuanya
gagal K2 terukur.**

## 1. Cakupan scan (batas eksplisit)

K1/K2 diekstrak dari `preloader_b_143_8ysh.img`
(4.194.304 B, sha256 `44a9722d…717d9`) file `0x684D8`/
`0x685D8`; sha256 blob cocok brutal21: K1
`0d14f0d60adae669340b6d297295097d53aa89f9efe061f4dd370f3ed43ac1f9`,
K2 `896816173967ac2c2f86b4583562af58a1d95bf949f304d8f253d824ef76ee20`.
Scan byte-exact K1, K2, K1-terbalik, K2-terbalik atas
**11.912 berkas / 1.978.110.220 B** bahan firmware/DA/image
lokal: goal AIO (files+hidden+references), `rea-cases`
da-diablosat/da-auth-2/authzip-tools/da-gelombang5/
firmware-da-hunt/penumbra/mtkclient-Loader/mcupm-work,
riset-bootchain, bug-hunt-matot, stock/los/donor-parts,
rs4-g99, bahan riset preloader, plus berkas firmware-named
di folder berkas lokal (≤90 MB/berkas; md/txt/py/
json/log/png/jpg/mp4/apk dilewati). Ini bukan seluruh
workspace 95 GB (media/korpus modul di luar bahan) —
klaim "semua" berlaku untuk cakupan bahan di atas.
Hasil: K1 350 kemunculan, K2 15, terbalik **nol** keduanya.

## 2. Sebaran K2: eksklusif preloader P661N

K2 hanya di 3 hash unik, semuanya preloader P661N yang
sama: slot B `44a9722d…` file `0x685D8`, slot A/dump UFS
`0a8b7957…` file `0x685D8`, body terpotong `1272682d…`
file `0x675D8` (15 kemunculan = salinan path). Nol K2 di:
lk/tee/mcupm/dtbo/sspm/dpm/spmfw/logo/boot/vendor_boot/
vbmeta/expdb, semua DA/kontainer/auth lokal, preloader
RS4, dan `AIO-BROM-PC.exe`. Konsekuensi: oracle K2 tidak
bisa dipanen dari image lain; satu-satunya sumber lokal
adalah dump preloader P661N itu sendiri. Di preloader RS4
(G99), posisi sesudah K1 compiled-in (`0x59770`) ditempati
blob 256 B ganjil lain sha256 `fce5968b598ee65e…`
(head `bc205d71…`, tail `…1c52515`) — kandidat modulus
signer-DA RS4 by-analogi layout, **belum terverifikasi**
(tidak ada DA RS4 lokal untuk uji PSS); jangan labeli K2.

## 3. Sebaran K1 + cert issuer

K1 di 34 hash unik. Pola per image bertanda tangan:
4 kemunculan per sub-image (lk 9 = 1 compiled-in
`0xDCAEC` + 2×4 cert; tee 8 = 2×4; dtbo/mcupm/sspm/
spmfw/logo/dpm 4 atau kelipatannya), konteks ASN.1
persis `30 82 01 0A 02 82 01 01 00 ‖ K1 ‖ 02 03 01 00 01`
(RSAPublicKey, e=65537) didahului OID `06 07 60 86 76 93
16 …`, plus satu salinan blob zero-padded (OID.2
brutal16). Artinya K1 = issuer **dan** subject cert1
(root self-signed kelas Transsion) sekaligus issuer
cert2 — bukan sekadar "kunci image" generik. Preloader
P661N membawa K1 3×: compiled-in `0x684D8` (sebelum K2)
+ 2 salinan cert `0x6A350`/`0x6A55C`. `tecno.auth`
(2256 B, `29ecf8e1…`) K1 3× di `0x2B8`/`0x4C4`/`0x6D0`;
`auth_sv5.auth` (`4e5a6ff5…`, GFH `MMM\x01` sama) nol
K1/K2 — modulus auth generik lain. K1 juga di: DA2-2024
(§4), DA2 MT6768 Sec-2024 patch `0x99034`, `AIO-BROM-PC.exe`
2× (DA2-2024 tertanam), arsip ZIP AIO 1× (stored).
Image tanpa K1/K2 dalam scan: boot, vendor_boot, vbmeta
(AVB, bukan cert MTK), expdb, gpt/misc. RS4 lk/mcupm/
preloader semua K1 — root image yang sama lintas
MT6833/MT6789-class Transsion; yang beda antar perangkat
adalah K2 (signer DA) dan penegakan verifikasi
(brutal21/RS4), bukan K1.

## 4. DA2 2023 vs 2024: SLA sama, OEM berotasi

Dua modulus 256 B di DA2, dibedakan anchor+xref literal:

| Peran | DA2-2023 (`aa612896…`) | DA2-2024 (`484627c1…`) |
|---|---|---|
| SLA/EMSG (`sla_verify`, pool xref) | file `0x4F3CC`, pool `0x104C4`, sha256 `4f1ef5b4d4009da107db9dff7f87f7aea4c582945e33dcf3ed29919781d23937`, head `b4a6f836…`, tail `…f8b7967`, sesudahnya `01 00 01` + `ufs_aio_check_lu_cfg` | file `0x4FF38`, pool `0x10C14`, **byte-identik** (sha sama), sesudahnya `01 00 01` + `Controller enable failed` |
| OEM-custom cert1-root (fallback sbc_en mati, brutal16 §4.3; 256 B tepat sebelum `[SEC_POLICY] sboot_state`, 64 B template sebelum modulus byte-identik dua generasi) | file `0x639B8`, pool `0x4A140`, sha256 `e00814eb30149ca9ce7ada06dd0a9199772903441b3e723c85fde8cb968e1311`, head `c8d96b8a…`, tail `…11d09c3` | file `0x646C4`, pool `0x4A960`, = **K1** `0d14f0d6…` |

Koreksi label brutal16: "dari `0x4A930`" adalah wilayah
literal-pool; pool persisnya `0x4A960` (2024) berisi VA
`0x400646C4`. Implikasi: (a) EMSG/SLA server yang sah
untuk DA2-2023 sah juga secara kriptografi untuk
DA2-2024 (modulus+e sama; ikatan HRID/hex64 tetap per
unit, brutal2 C5) — rotasi SLA bukan penghalang antar
generasi ini. (b) Sebaliknya image-cert root yang
diterima DA2-2023 jalur OEM-custom (M23) berbeda dari
2024 (K1): DA2-2023 tidak mengenal K1 sama sekali
(nol kemunculan di kontainer 2023), konsisten M23 hanya
muncul di kontainer 2023 + salinan patch LH8N/X6711
(scan M23: 3 kemunculan, semua itu). (c) Modulus OEM
DA2 lain lokal (anchor sama): Honor/2021-02 `feb9ea76…`,
Oppo/Vivo/Common/said `9af8a28b…`, Vivo-2025-nama
`8fe63ad2…` — tiap vendor/generasi kunci OEM sendiri;
hanya DA2 Transsion 2024 (+MT6768 patch) yang OEM-nya K1.
Modulus SLA DA2 vendor lain yang ter-anchor eksponen:
`e4f883a5…` (Honor/Common/Vivo-nama-2025); sisanya
eksponen tak berdampingan, tidak dipaksa vonis.

## 5. PSS oracle: semua kandidat DA lokal

61 berkas DA → 68 region MT6833 (kontainer diparse entri
stride `0xDC`, chip di `0x6C+e·0xDC`, region +`0x28`/
+`0x3C`; termasuk region MT6833 di dalam kontainer besar
SPFT/DA_PL/V5) → **29 region unik** (dedupe sha256).
Lolos K2: tepat 4 — DA1-2023 `e3b53693…` salt
`8ee88686…`, DA2-2023 `aa612896…` salt `d3310bf4…`,
DA1-2024 `df464021…` salt `18fb3a86…`, DA2-2024
`484627c1…` salt `f4c99883…` (salt cocok brutal21).
25 lain gagal K2 dan K1 (trailer salah / sig≥n), kecuali:
DA1-spliced `2e6406aa…` H-mismatch (kontrol), DA2
patch LH8N/X6711 = code-only tanpa sig (sha code
`b835e126…` = DA2-2023 tanpa tail; DA1-nya = DA1-2023
lolos), DA2-patched-nosig/kamakiri DA2 gagal (code
diubah). Di luar MT6833: DA1 MT6768 Sec-2024 patch
(region `6df2a303…`, 258.568 B) **lolos K2** salt
`3195ebc7a817dd7a11a94a752820292cb63a4f306e802be243b311fba3ff96df`,
DA2-nya code-only nosig — signer DA Transsion satu
untuk MT6833+MT6768 setidaknya; DA chip lain tetap
tidak relevan gerbang D7 P661N (load/chip beda), nilai
buktinya hanya soal sebaran signer.

DA pasca-2025 lokal: **tidak ada**. Versi kontainer
terbaru `2025/02/11` (pasangan terbukti; DA1 build
Nov-2024, SLA string 2025-01-16) lalu Honor `2025/01/01`
(gagal K2); berkas bernama `*_2025_*`/`15_2025` adalah
build DA1 2021-05-09/2023-12-19 vendor lain, gagal K2.
Tidak ada kandidat lokal yang bisa memvonis rotasi K2
sesudah Nov-2024 — oracle siap, bahannya yang belum ada
(brutal21 §3.3 tetap).

## 6. Pengecualian eksplisit (99%)

- Scan byte-exact: modulus terkompresi/terenkripsi di
  dalam ZIP/7z/arsip ROM besar tidak terlihat kecuali
  stored (satu hit arsip AIO); cakupan berkas §1, bukan
  seluruh workspace. K2 dalam bentuk non-byte-exact
  (mis. terbagi/terenkripsi) tidak tertutup scan ini.
- Peran blob RS4 `fce5968b…` inferensi layout, belum
  uji PSS. Peran M23 = OEM-custom dari anchor+xref+
  template sama dengan K1-2024 (keyakinan tinggi), rantai
  kode DA2-2023 tidak di-disassembly ulang run ini.
- K2 unit brick vs K2 acuan tetap satu bit tak terputus
  (brutal21 §6); laporan ini tidak menggeser g, wrap,
  atau SLA — hanya memetakan oracle + memutus label
  SLA-vs-OEM dan sebaran K1/K2.
