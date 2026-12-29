# Brutal16 — Antarmuka seclib DA2: `seclib_image_check` 0x469BC + cert-chain 0x46774 (offline peta)

Offline murni. HP tidak disentuh, tanpa PoC/payload/flash/pesan.
Bahan sama brutal15: region DA2 `MT6833_2.bin` off 349172
len 421980, sha256 region `484627c1…fbb0` (diverifikasi ulang
sesi ini), VA `0x40000000+off`; semua offset = offset region.
Metode: Capstone Thumb-2 sendiri sesi ini atas 0x46774–0x46DDA,
0x469BC utuh, dan seluruh sub-rantai di bawahnya (0x43A18–0x4478C
ASN.1/cert, 0x4478C parser header, 0x45DF0/0x45E90/0x45FAC/
0x46010/0x46074/0x460AC/0x460E4, 0x4635C, 0x48B1C/0x48938,
0x1C9C/0x1CB8, 0x4A85C/0x4A924), dump tabel mentah, scan BL
mentah seluruh region untuk caller. Keyakinan 99% untuk peta
antarmuka/gerbang/offset; pengecualian anonim §11. Ini peta
mitigasi/fakta pertahanan, bukan panduan melewati verifikasi.

## 0. Vonis + koreksi/penajaman brutal15 §4–§5

Rantai seclib DA2 adalah cert-chain dua tingkat MediaTek
klasik: **cert1** (GFH type `0x2000000/1`, membawa kunci
subjek RSA-2048, diikat ke root fuse/custom) → **cert2**
(GFH type `0x2000002`, ditandatangani kunci subjek cert1,
membawa dua hash SHA-256 image + versi + hash-list opsional).
Verifikasi kriptografinya nyata dan berlapis (§3–§6), tetapi
tiga fakta konfigurasi build ini melemahkan ikatannya:

1. **Ikatan nama partisi = `sw_id` yang semuanya 0.**
   `0x45FAC` bukan strcmp nama: ia membandingkan field OID.7
   cert1 (`ctx+0x22C`, integer 4 B) dengan `tabel_policy[idx]+0`
   lewat `0x4A85C`+`0x4A924`. Dump tabel 0x65FB0 sesi ini:
   **104/104 entri field+0 = 0**. Jadi syarat nama di build ini
   hanya "OID.7 cert = 0" untuk semua partisi — cert sah untuk
   satu partisi tidak dibedakan dari partisi lain oleh gerbang
   ini (hash image §6 tetap membedakan isi). Tidak ada penulis
   literal tabel selain pembaca 0x4A858/0x4A8A8/0x4A8BC/
   0x4A8F8/0x4A92C; penulis berpointer terhitung tak tertutup.
2. **Anti-rollback versi storage gagal = versi 0.**
   `0x460E4` selalu return 0; semua kegagalan baca/parse image
   storage menolkan versi storage (§8). Ditambah jalur ext-sig
   memanggil cek versi dengan storage_ver=0 eksplisit
   (0x46910–0x46912). Lapis yang tetap keras adalah cek versi
   terhadap OTP/rollback-index (§8.2), bukan perbandingan
   storage.
3. **Skip-list sub-image md1 tanpa cert.** Untuk
   md1img/modem (satu-satunya policy+0x14 terisi), sub-image
   bernama daftar `md1_filter*` dkk (§7.3) dilewati total dari
   cert-chain di dalam `seclib_image_check`.

Penajaman brutal15: cabang all-in-one **bukan pengganti**
hash-compare — sesudah all-in-one cocok, alur jatuh kembali
ke banding dua hash + cek versi (0x46DBC→0x46CCA). Gerbang
`0x1C9C` = "all-in-one terisi" (`*0x4006EDEC != 0`), gerbang
`0x1CB8` = flag .data `0x40064BE0` = 1 di binary (satu-satunya
literal xref 0x1CC8, pembaca saja). Caller tunggal terkonfirmasi
scan BL: 0x469BC hanya dari 0x3008, 0x46774 hanya dari 0x2DBE.

## 1. Layout yang diverifikasi (satu sub-image)

```
[header image: ctx+4 byte][body image: ctx+0xC byte]
[verified-boot sig DER, hanya type ANDROID, dilewati §7.2]
[cert1: blok GFH 0x200 + payload ASN.1]   <- 0x43F8C
[cert2: blok GFH 0x200 + payload ASN.1]   <- 0x4436C
[sub-image berikutnya ...]
```

Ukuran tiap blok dari parser header 0x4478C (§2): `ctx+4` =
ukuran bagian pertama, `ctx+0xC` = ukuran bagian kedua
(ter-align), `ctx+0` = tipe, `ctx+8` = GFH type, `ctx+0x10` =
flag lanjut, `ctx+0x14` = nama 0x20 B. Dua hash cert2 mengikat
persis dua bagian pertama (§6); cert1/cert2 sendiri tidak
masuk hash image, mereka diikat tanda tangan (§4–§5).

Konteks global (di-reset `0x45E90` tiap panggilan kedua
antarmuka): image `0x40075034`, cert1 `0x40075068` (0x244 B),
cert2/hash `0x40076610` (0x60 B), blok GFH berjalan
`0x40075E3C`, kunci issuer `0x40075EB4`, kunci aktif verify
`0x4006C964`, kursor ASN.1 `0x4006C960/0x4006CA64/0x4006CA68`.
Preset kapasitas di 0x45E90: cert1 `+0x100=+0x204=0x100`,
`+0x228=0x20`, `+0x230=4`; cert2 `+0x20=+0x44=0x20`,
`+0x4C=+0x54=4`. Duplikat konteks untuk jalur storage
(0x400762C4/0x40076674/0x40075530) dipakai §8.1.

## 2. Parser header image/GFH 0x4478C + bounds 0x45DF0

`0x45DF0(off_u64, len_u32, total_u64)` = cek rentang 64-bit
`off+len <= total`, gagal `0xC002004B`. Dipakai sebelum setiap
blok (header 0x800 fallback 0x200, cert1, cert2, blok hash)
di kedua antarmuka — tidak ada blok yang dibaca tanpa cek
rentang terhadap panjang total chunk/file.

`0x4478C(buf, len, ctx)` mengenali tiga format, selain itu
tipe 0 nama `NULL`, `ctx+0x10=1`:

| Tipe | Kenali | ctx+4 | ctx+0xC | Nama |
|---|---|---|---|---|
| 1 GFH | `[0]=0x58881688` dan `[0x30]=0x58891789` | `[0x34]` | align(`[4]`, `[0x44]`) via uidiv 0x4ABA8 | `buf+8`, 0x20 B |
| 2 ANDROID | memcmp `ANDROID` 7 B | page_size LE `[0x24]` | Σ align(kernel`[8]`, ramdisk`[0x10]`, second`[0x18]`, dtbo`[0x660]`, dtb`[0x670]`)×page | `boot` |
| 3 DTBO | bswap(`[0]`)=`0xD7B7AB1E` | bswap(`[8]`) | align16(bswap(`[4]`)−bswap(`[8]`)) | `dtbo` |

Akhir parser: `ctx+4 > len` → `0xC002004B`
(`Invaild hdr size!` 0x633A2). Catatan permukaan parser
(fakta, untuk audit vendor): cabang ANDROID membaca field
sampai `buf+0x673` sebelum cek panjang akhir itu; pemanggil
menjamin blok 0x800/0x200 tercek rentang, tetapi field
+0x660/+0x670 berada di luar jaminan 0x200 pada fallback.
`ctx+8`/`ctx+0x10` tipe1 = `[0x3C]`/`[0x40]`; tipe2/3
keduanya 0. Nama hasil parser inilah yang dipakai skip-list
§7.3 dan pencarian versi storage §8.1 (`0x40075048` =
image ctx+0x14).

Gerbang blok cert sesudah parse:
- `0x46074` (cert1): tipe harus 1 (`0xC0020029`), GFH type
  `ctx+8 ∈ {0x2000000,0x2000001}` (`0xC002002A`),
  `ctx+4+ctx+0xC <= 0x2000` (`0xC0020005`).
- `0x460AC` (cert2): sama, GFH type harus persis `0x2000002`.

Jadi total blok cert1 dan cert2 masing-masing dibatasi
0x2000 B oleh gerbang ini, di luar cek rentang total.

## 3. Parser ASN.1 + OID kustom (0x43A18–0x43F04)

Payload cert = `buf + [0x34]`, panjang `len_arg − [0x34]`
(0x43FEC–0x43FF8 cert1, 0x443C6–0x443D4 cert2), dimasukkan
ke kursor global. Catatan permukaan: pengurangan `[0x34]`
ini tidak dicek `<= len_arg` di dalam fungsi cert; yang
tercek pemanggil adalah rentang blok menurut ctx parser
§2. Elemen dicari per OID kustom `1.2.840.113549.1.1.10.<n>`
(string 0x642FC, dibangun 0x43A18; tak ketemu `0xC002001F`,
duplikat/acak `0xC0020024`). Primitif: `0x436B0` baca elemen
(tag cocok `0xC0020021`, panjang cocok `0xC0020022`, di luar
kursor `0xC0020020`), `0x4378C` ekstrak octet-string
(kapasitas `0xC00200A2`), `0x437DC` ekstrak integer
(buang leading-zero tanda), `0x43654` panjang DER,
`0x4369C` reset kursor. Peta OID yang dipakai:

| OID .n | Di cert1 (0x43F8C) | Di cert2 (0x4436C) |
|---|---|---|
| .0 | — | tanda tangan (0x43CFC) |
| .1 | kunci issuer → 0x40075EB4 (0x43C18) | kunci issuer, harus = subjek cert1 |
| .2 | blob kunci issuer ter-embed → 0x400752E0, dibanding issuer | — |
| .3 | kunci subjek → ctx cert1 (0x43B58) | — |
| .5 | — | hash-2 → cert2 ctx+0 |
| .6 | versi cert1 → ctx+0x234/+0x238 (0x43C64) | versi image → ctx+0x48 |
| .7 | sw_id → ctx+0x22C (wajib) | — |
| .8 | nama string → ctx+0x208 (hanya type 0x2000001) | — |
| .9 | — | versi kedua → ctx+0x50 |
| .10 | — | hash-1 → cert2 ctx+0x24 |
| .11 | field opsional → ctx+0x23C/+0x240 | — |
| .12 | — | hash-list (offset/len → ctx+0x58/+0x5C, opsional) |

Kunci (0x43B58): SEQUENCE berisi dua INTEGER (n di ctx+0,
e di ctx+0x104), masing-masing kapasitas 0x100 dan panjang
hasil disimpan ctx+0x100/+0x204. Ukuran n wajib tepat 0x100
di kedua tingkat (`0xC0020026`, 0x441B8/0x44438) → RSA-2048
saja, tidak ada jalur kunci lebih kecil/besar.

## 4. Cert1 0x43F8C: ikatan root

Urutan persis (semua gagal = return kode, rantai berhenti):

1. Magic GFH pair, GFH type `0x2000000/1` disimpan global
   `0x40065C00` (magic `0xC0020015`, type `0xC0020013`).
2. OID.1 → kunci issuer 0x40075EB4; OID.2 → blob 0x400752E0;
   keduanya dibanding byte-per-byte termasuk varian
   UTF-16-ish bila halfword `[blob+8] != 0` (0x4406E–0x4415E,
   mismatch `0xC0020019`–`0xC002001C`). Ini konsistensi
   internal cert, belum ikatan root.
3. **Ikatan root `0x43848`**: bila fuse sbc_en nyala
   (`0x49658`: bit1 register `0x11C10060`) → SHA-256 blob
   OID.2 harus sama hash fuse `0x49668` (baca `0x11C10090`,
   0x20 B), mismatch `0xC002001D`. Bila sbc_en mati →
   modulus issuer dibanding kunci OEM kustom terkompilasi
   `0x4006CAA0` (diisi `0x45F88` len 0x100 dari `0x4A930`,
   log `Transsion Customized.2025-01-16` 0x64AE7),
   mismatch `0xC002001B`.
4. Tanda tangan cert1 diverifikasi `0x43CFC` dengan kunci
   issuer (dipasang ke `0x4006C964` 0x441C8): parse TBS,
   SHA-256 `0x48E44`→`0x49814`, operasi publik RSA
   `0x43650`/`0x43274` (bignum, padding), sig len wajib
   0x100 (`0xC0020016`), hash/padding mismatch
   `0xC0020017/0xC0020018`, SHA gagal `0xC0020008`.
5. OID.3 kunci subjek → ctx cert1; OID.11 opsional →
   +0x23C (nilai, −1 bila absen) / +0x240 (penanda);
   OID.6 → +0x234/+0x238; OID.7 sw_id wajib → +0x22C;
   type `0x2000001` → OID.8 nama → +0x208.

## 5. Cert2 0x4436C: ikatan ke cert1 + muatan hash

1. Magic GFH, type wajib `0x2000002` (`0xC0020014`).
2. OID.1 kunci issuer cert2 harus **persis sama** kunci
   subjek cert1 (n dan e, 0x443E8–0x44438,
   `0xC0020019`–`0xC002001C`), n wajib 0x100.
3. Tanda tangan cert2 diverifikasi `0x43CFC` dengan kunci
   itu (SHA-256 + RSA-2048, kode sama §4.4).
4. Muatan sesudah sig sah: OID.10 hash-1 → ctx+0x24,
   OID.5 hash-2 → ctx+0 (masing-masing kapasitas 0x20,
   wajib ada — absen `0xC002001E`); OID.12 opsional
   hash-list: offset relatif `ctx+0x58`, panjang
   `ctx+0x5C` (absen → keduanya 0, log `hash list does
   not exist`); OID.6 versi → ctx+0x48; OID.9 → ctx+0x50.

Hash-list menunjuk **ke dalam buffer yang sama** (ext-sig
atau image), bukan salinan: pemanggil menghitung pointer
dari offset ini (§9). Isi hash-list tidak di-hash ulang di
sini; ikatannya adalah ia berada di dalam cert2 bertanda
tangan dan offset/panjangnya berasal dari elemen OID.12.

## 6. Hash image: dua wilayah, urutan tetap

Di `seclib_image_check`, sebelum cert dibaca, dua wilayah
sub-image di-hash SHA-256 `0x46010` (out wajib >0x1F B
else `0xC0020028`; memset + `0x48E44`):
wilayah-1 `ctx+4` B dari awal sub-image → stack+0x58
(0x46A88–0x46A90), wilayah-2 `ctx+0xC` B berikutnya →
stack+0x38 (0x46ABE–0x46AC6). Sesudah cert1+cert2 sah dan
all-in-one (bila aktif) cocok: `0x446DC` (memcmp byte)
cert2 ctx+0x24 (literal 0x40076634) vs
hash wilayah-1 0x20 B, mismatch `0xC002002B` (0x46CCA);
lalu cert2 ctx+0x10 (0x40076610, hash-2) vs wilayah-2,
mismatch `0xC002002C` (0x46CD8). Perbandingan byte-per-byte
awal-berhenti (bukan constant-time) — fakta implementasi,
relevan hanya untuk audit timing vendor.
Catatan offset: literal banding pertama 0x40076634 adalah
ctx cert2+0x24, konsisten OID.10→+0x24 di §5.4.

Yang **tidak** masuk hash: verified-boot sig §7.2, blok
cert1/cert2, dan sisa chunk sesudah sub-image terakhir
yang dinyatakan selesai §7.4. Ukuran wilayah sepenuhnya
dari field header §2, jadi header adalah bagian wilayah-1
yang ter-hash untuk tipe GFH/ANDROID/DTBO.

## 7. `seclib_image_check` 0x469BC utuh

Argumen `(nama_partisi, img, len_u64, stack policy+0x14)`;
caller tunggal 0x3008 (brutal15 §3.4). Loop sub-image
offset u64 `r4:r5` mulai 0 (0x469E0): offset >= len →
sukses `Verification ok` (len 0 pun sukses di antarmuka
ini; gerbang ukuran ada di pemanggil brutal15 §2–§3).

### 7.1 Per sub-image
Reset konteks 0x45E90 → cek rentang header 0x800, gagal
coba 0x200 (0x46A24/0x46A3A) → parse header 0x4478C;
`ctx+0 == 0` (format tak dikenal) → `0xC002002A` (0x46A66).
Cek rentang+hash wilayah-1/wilayah-2 (§6), offset maju
`ctx+4` lalu `ctx+0xC`, semua dengan cek 0x45DF0 sebelum
hash.

### 7.2 Verified-boot signature (hanya tipe 2 ANDROID)
Byte pertama sesudah wilayah-2 = `0x30` (DER SEQUENCE) →
panjang DER dihitung (bentuk pendek/panjang, 0x46AF8–
0x46B26), dibulatkan align16 (+0x10, &~0xF), disimpan
stack+0x1C dan **dilewati tanpa verifikasi apa pun di
seclib ini**; bukan 0x30 → log `verified boot signature: 0`,
skip 0. Cek rentang skip tetap jalan 0x46B48. Ini slot
AVB vbmeta-style; keasliannya urusan LK/AVB, bukan DA2.

### 7.3 Skip-list md1 (policy+0x14)
Bila argumen stack non-NULL dan byte pertamanya ≠0: daftar
nama stride 0x20 di 0x65CD0 — 22 entri `md1_filter`,
`md1_filter__Default`, `md1_filter_FullLog`, `md1_filter_meta`,
`md1_filter_SlimLog_DspAllOff`, `md1_filter_PLS_PS_ONLY`,
`md1_emfilter`, `md1_dbginfodsp`, `md1_dbginfo`,
`md1_mddbmeta`, `md1_mddbmetaodb`, `md1_mddb`,
`md1_mdmlayout`, `md1_file_map`, `md1_filter_default_USIR`,
`md1_filter_LowPowerMonitor`, `md1_filter_end_user`,
`md1_filter_beta_user`, `md1_filter_1_Moderate`,
`md1_filter_2_Standard`, `md1_filter_3_Slim`,
`md1_filter_4_UltraSlim`, diakhiri entri kosong 0x65F90.
Nama sub-image (ctx+0x14) strcmp `0x10494` lawan daftar;
cocok → langsung sub-image berikutnya (0x46B74→0x469E0),
**tanpa cert1/cert2/hash-compare/versi untuk sub-image
itu**. Hanya md1img/modem yang membawa daftar ini
(brutal15 §2); partisi lain argumennya NULL.

### 7.4 Cert + all-in-one + hash + versi + lanjut
Parse cert1 blok (cek rentang 0x200, 0x4478C, 0x46074),
cert2 di `+ctx+0xC+0x200` (0x43F8C §4), cek sw_id
0x45FAC (§0.1), blok cert2-hash di `+(ctx+4+ctx+0xC)`
(0x4478C, 0x460AC, 0x4436C §5) — tiap langkah cek rentang
0x45DF0 lebih dulu. Lalu gerbang all-in-one (§10), banding
hash (§6), versi storage 0x460E4 + cek 0x48B1C (§8).
Offset berikutnya = awal cert1 + `ctx_cert1+0xC+0x200`;
bila `ctx_cert1+0x10 == 0` loop sub-image berikutnya,
selain itu selesai sukses (0x46D04–0x46D1A) — sisa byte
chunk sesudah titik itu tidak diperiksa antarmuka ini.

## 8. Anti-rollback / versi

### 8.1 Versi storage 0x460E4
`(nama_partisi, nama_subimage, &ver)`, selalu return 0.
Baca partisi storage per blok (`0x1BD0` buka, `0x1C4C` baca
0x800/0x200) memakai konteks duplikat §1, jalan layout
sama §1 termasuk skip verified-boot sig, cari sub-image
nama cocok (tipe1: nama ctx+0x14; tipe lain dianggap
cocok), parse cert1+cert2 dari storage (0x43F8C/0x4436C
penuh, termasuk ikatan root). Versi = cert2 ctx+0x48;
bila cert1 +0x238 ≠ −1 dan +0x234 ≠ versi cert2 → versi
dinolkan (0x462E2–0x462FA). Kegagalan apa pun (partisi
kosong, parse gagal, nama tak ketemu) → `*ver = 0`,
return 0 (0x46314). Jadi storage rusak/kosong tidak
menghalangi download dari sisi perbandingan storage.

### 8.2 Cek versi 0x48B1C `(nama, storage_ver)`
1. `ver_check` global 0x40065C50 = 1 di binary (getter
   0x48B0C, satu literal xref 0x48B18). Nol → lolos total.
2. Konsistensi cert: cert1 +0x238 ≠ −1 → +0x234 harus =
   versi cert2 (ctx+0x48), else `0xC002004C`.
3. Storage: `versi_cert2 + toleransi *0x4006EC18 >=
   storage_ver`, else `0xC002002D`. Toleransi di BSS,
   penulis/nilai runtime anonim (§11).
4. OTP/rollback-index: dilewati bila cert1 +0x240 = −1
   (OID.11 absen) **atau** partisi masuk daftar pengecualian
   0x4AA14 — tabel 0x66D50 tiga entri: `logo`,
   `odmdtbo(+_a/_b)`, `dtbo(+_a/_b)`. Selain itu:
   `0x48840` bangun tabel rollback 0x66ED0 (5 entri awal
   id 0–4, stride 0x1C, diisi dari fuse `0x49628` per
   lokasi), `0x48744` cari indeks dari nilai OID.11
   cert1+0x23C (tak ketemu `0xC002004F`), lalu versi cert2
   harus dalam jendela entri: di bawah batas atas
   `entri+0x14` → `0xC0020050`, di bawah batas bawah
   `entri+0x10` → `0xC002002D`, di antaranya log
   `hw ver check pass`.
Jalur preloader memakai varian rom-info 0x48938 (brutal15
§6.4) dengan tabel OTP yang sama; di luar cakupan rinci
laporan ini selain gerbang ver_check yang sama.

## 9. Cert-chain ext-sig 0x46774 utuh

Argumen `(nama, buf, len, &hash_list_ptr, stack
&hash_list_len)`; caller tunggal 0x2DBE. NULL/len0 →
`0xC0030007`; out di-nolkan lebih dulu. Isi file = tepat
satu pasangan cert1+cert2 tanpa image di depan:
parse blok cert1 (0x4478C len 0x200, 0x46074), cert2
0x43F8C di `+ctx+0xC+0x200`, cek sw_id 0x45FAC, blok
hash 0x4478C+0x460AC+0x4436C — urutan dan gerbang sama
§7.4, termasuk ikatan root §4. Bedanya: tidak ada hash
image yang dibanding di sini. Bila cert2 membawa OID.12,
out hash-list diisi pointer ke dalam buf ext-sig
(`buf + ctx+4 + offset_OID12`, 0x468DC–0x468F0) + panjang;
konsumennya per-chunk brutal15 §3.4. Lalu all-in-one
(§10) dan cek versi `0x48B1C(nama, 0)` — storage_ver
selalu 0 di jalur ini, jadi hanya konsistensi cert +
OTP §8.2 yang mengikat, bukan versi storage.
Sukses log `external sig vfy ok`; gagal kode tahap
diteruskan apa adanya.

## 10. All-in-one di dalam seclib (0x4635C)

Aktif hanya bila all-in-one terisi (`0x1C9C`, §0) **dan**
flag 0x40064BE0 = 1 (`0x1CB8`). `0x4635C(nama_subimage,
&off, &len)` memindai buffer all-in-one `*0x4006ED4C`
panjang `*0x4006EDEC` sebagai rangkaian sub-image §1
(cek rentang 0x45DF0 tiap blok, nama `cert1`/`cert1md`
dan `cert2` wajib untuk blok cert, maks 3 entri cert2
tersimpan di tabel 0x40075500 stride 0x10, hitungan
`*0x4006CA9C`, lebih → `0xC0020046`; nama `boot`/
`recovery` diperlakukan khusus flag sb, `preloader`
mengembalikan offset langsung). Hasilnya dibandingkan
byte-per-byte dengan potongan image/ext-sig berjalan
(memcmp 0x114E0, panjang harus sama persis), mismatch/
tak ketemu `0xC0020041`. Di `seclib_image_check`, bila
0x4635C return `0xC0020048` (all-in-one ada tetapi nama
tak ketemu sebagai entri tunggal), dicari di tabel entri
cert2 0x40075508 dan dibandingkan per entri (0x46D56–
0x46D9C). Sesudah cocok, **tetap** banding hash §6 +
versi §8. Di ext-sig, sesudah cocok tetap cek versi §9.
All-in-one sendiri tidak diverifikasi cert-chain di
antarmuka ini; ikatannya adalah perbandingan byte
terhadap image yang cert-chain-nya sudah sah, dan setter
sekali-isi brutal15 §7.

## 11. Mitigasi (fakta peta) + pengecualian anonim

Mitigasi nyata lapis ini, urut kekuatan:
1. Ikatan root fuse (sbc_en) atau kunci OEM terkompilasi
   → cert1 → cert2, RSA-2048 + SHA-256 dua tingkat,
   ukuran kunci dipaksa tepat 0x100, OID kustom wajib
   (.7/.10/.5/.6), blok cert dibatasi 0x2000, cek rentang
   64-bit sebelum tiap blok.
2. Dua hash SHA-256 mengikat header+body persis seperti
   di-parse; hash-list ext-sig terikat tanda tangan cert2
   dan dibersihkan per partisi (brutal15 §3.5).
3. Anti-rollback OTP/rollback-index untuk partisi di luar
   logo/odmdtbo/dtbo, bila OID.11 hadir.
4. Kelemahan konfigurasi build ini: sw_id semua 0 (§0.1),
   versi storage gagal = 0 dan ext-sig storage_ver=0
   (§8), skip-list md1 (§7.3), verified-boot sig dilewati
   (§7.2), sisa chunk sesudah sub-image terakhir tak
   diperiksa (§7.4), all-in-one tanpa cert-chain sendiri
   (§10). Semuanya fakta kode/tabel, bukan klaim bisa
   dilewati tanpa cert sah — hash+sig tetap gerbang utama.

Pengecualian anonim / tidak diketahui:
- Nilai runtime: sbc_en fuse + hash fuse unit, toleransi
  `*0x4006EC18`, isi tabel rollback sesudah baca fuse,
  penulis berpointer untuk tabel policy/ver_check/flag
  0x40064BE0. Peta mencakup semua cabang.
- Inti bignum RSA `0x43274`/`0x43650`, SHA-256 `0x49814`,
  dan padding persis di dalam 0x43CFC dipetakan
  antarmuka+gerbang, bukan audit baris-per-baris;
  semantik field GFH di luar yang dipakai gerbang
  (mis. `[0x40]` selain penanda lanjut) tak dinamai.
- Baca storage 0x1BD0/0x1C4C dan fuse 0x49628/0x49658/
  0x49668: antarmuka saja. Perilaku unit anonim terhadap
  cert/image nyata tidak diuji (offline, tanpa HP).
