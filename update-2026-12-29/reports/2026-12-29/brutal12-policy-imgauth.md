# Brutal12 — Tabel kebijakan 18×0x1C + img_auth + sec struct (offline)

Offline murni, read-only. Unit anonim, tidak sentuh HP, tidak flash,
tidak PoC/payload/rantai eksploitasi. Binary acuan sama brutal10/11:
`preloader_b_143_8ysh.img` 4.194.304 B, sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(verifikasi ulang sesi ini), VA = file + `0x1FFF10`, Thumb-2.
Disassembly Capstone 5.0.7 sendiri sesi ini dari entry persis +
scan BL/ROPI mentah; brutal11 titik mulai, bukan bukti pengganti.
Semua offset VA kecuali disebut file.

**Vonis: tabel kebijakan itu statis di binary dan akhirnya terbaca
offline — koreksi brutal11 §7.11 yang bilang isi entri 0 tak
terbaca. Entri 0 `default` policy-nya sama persis dengan entri
bernama 1–14: byte `+0x14=0x01` (sboot 0), `+0x16=0x03`
(sboot 1). Jadi nama tak dikenal TIDAK permisif: di bawah
sboot=1 bit auth (bit1) = 1 untuk semua image, termasuk
sspm/mcupm/vendor_boot yang tidak punya entri sendiri dan jatuh
ke default. Auth mati hanya bila sboot=0, dan di binary ini
sboot ditentukan field basic-config yang diisi konstanta
compiled-in `0x11/0x11`, bukan field seccfg — jalur sec-type 0
brutal11 §7.10 tidak terjangkau dari storage di build ini
(§4, pengecualian penulis tak langsung §7). Satu-satunya entri
auth-mati di kedua keadaan adalah 15/16 (nama kosong) dan 17
(`NULL`), dan tidak ada pemanggil yang bisa mengumpankan nama
itu (§3.3). Lock state tidak ikut menentukan bit auth sama
sekali — hanya dicetak. Kelemahan nyata lapis ini bukan bit
auth, melainkan tidak adanya pemisahan kunci per image: field
`+0` (indeks kunci yang dicocokkan ke cert) = 0 untuk semua
18 entri.**

## 1. Tabel 18 entri: lokasi, layout, isi persis

GOT slot `0x269B90` berisi pointer tabel `0x2685E8`
(file `0x686D8`), dibaca di empat situs saja hasil scan ROPI:
`0x23CB3C` + `0x23CB50` (getter policy), `0x23CB8E` (lookup
nama), `0x23CC02` (getter field `+0`). Tidak ditemukan penulis
tabel/GOT via ROPI — tabel `.rodata` statis, bukan diisi
seccfg/runtime (pengecualian penulis berpointer terhitung §7).

Layout entri stride `0x1C` dari ketiga konsumen:

| Offset | Isi | Konsumen |
|---|---|---|
| `+0x00` u32 | indeks kunci cert (semua 0) | `0x23CC00` → cek `0x249C10` |
| `+0x04/+0x08/+0x0C/+0x10` | 4 pointer nama alias | lookup `0x23CB7C` (`0x23CB98–0x23CBCE`) |
| `+0x14` u8 | policy sboot=0 | `0x23CB48` |
| `+0x15` u8 | 0 di semua entri, tanpa konsumen | — |
| `+0x16` u8 | policy sboot=1 | `0x23CB5C` |
| `+0x17` u8 | 0 di semua entri, tanpa konsumen | — |
| `+0x18` ptr | string hash hex / NULL | tanpa konsumen di preloader ini |

Isi persis 18 entri (dump file sesi ini; `+8/+0xC/+0x10` NULL
kecuali entri 17, `+0`=0 semua, `+0x18`=NULL kecuali entri 1):

| # | VA entri | Nama `+4` | `+0x14` sboot0 | `+0x16` sboot1 | bit1 auth sboot0/1 |
|---|---|---|---|---|---|
| 0 | `0x2685E8` | `default` (`0x25B25A`) | `0x01` | `0x03` | 0 / **1** |
| 1 | `0x268604` | `preloader` | `0x01` | `0x03` | 0 / **1** |
| 2 | `0x268620` | `lk` | `0x01` | `0x03` | 0 / **1** |
| 3 | `0x26863C` | `logo` | `0x01` | `0x03` | 0 / **1** |
| 4 | `0x268658` | `boot` | `0x01` | `0x03` | 0 / **1** |
| 5 | `0x268674` | `system` | `0x01` | `0x03` | 0 / **1** |
| 6 | `0x268690` | `tee1` | `0x01` | `0x03` | 0 / **1** |
| 7 | `0x2686AC` | `tee2` | `0x01` | `0x03` | 0 / **1** |
| 8 | `0x2686C8` | `oemkeystore` | `0x01` | `0x03` | 0 / **1** |
| 9 | `0x2686E4` | `keystore` | `0x01` | `0x03` | 0 / **1** |
| 10 | `0x268700` | `userdata` | `0x01` | `0x03` | 0 / **1** |
| 11 | `0x26871C` | `md1img` | `0x01` | `0x03` | 0 / **1** |
| 12 | `0x268738` | `md1dsp` | `0x01` | `0x03` | 0 / **1** |
| 13 | `0x268754` | `md1arm7` | `0x01` | `0x03` | 0 / **1** |
| 14 | `0x268770` | `md3img` | `0x01` | `0x03` | 0 / **1** |
| 15 | `0x26878C` | `""` (`0x250C65`) | `0x00` | `0x00` | 0 / 0 |
| 16 | `0x2687A8` | `""` (`0x250C65`) | `0x00` | `0x00` | 0 / 0 |
| 17 | `0x2687C4` | `NULL` ×4 alias (`0x25787B`) | `0x00` | `0x00` | 0 / 0 |

Catatan isi:

- Entri 1 `preloader` satu-satunya dengan `+0x18` ≠ NULL:
  pointer `0x25B26C` ke string hex 64 char
  `fdd62730…268d96` (bentuk SHA-256 hex). Tidak ada konsumen
  `+0x18` di preloader ini (empat situs GOT di atas hanya
  membaca `+0`, nama, byte policy) — kemungkinan konsumen
  tahap lain (BROM/LK) atau sisa template vendor; tidak
  diaudit di sini (§7).
- Bit0 policy = 1 pada kedua byte entri 0–14, tetapi
  satu-satunya konsumen byte policy adalah
  `img_auth_required 0x23CBF4` yang mengambil bit1 saja
  (`ubfx #1,#1`, `0x23CBFA`); `0x23CAE0` hanya dipanggil dari
  sana (scan BL: satu pemanggil `0x23CBF6`). Bit0 mati di
  preloader ini — makna aslinya (mis. enkripsi/anti-rollback
  di tahap lain) tidak terbukti dari binary ini.
- Tabel berakhir tepat sebelum tabel whitelist memori
  dispatcher di `0x2687E0` (`0x10007000/0x1000`,
  `0x1001A080/4` — cocok brutal10 §4.1), menguatkan batas
  18 entri bukan 20.

## 2. Mekanisme img_auth 0x23CBF4 → 0x23CAE0(indeks)

Persis brutal11 §5.2, ditambah isi tabel §1:

1. `sboot` dari getter `0x249704(&out)` (`0x23CAEC`): menulis
   0/1 ke out-param, return selalu 0 (cbz sesudahnya tidak
   pernah mengambil cabang set-1; nilai efektif = yang
   ditulis getter). `lock` dari `0x24971C(&out)`
   (`0x23CAF8`), dinormalisasi 1,2→4; 3,4 tetap; lain→4
   (`0x23CB02–0x23CB1A`) — **hanya untuk print**
   `[SEC_POLICY] lock_state = 0x%x` (`0x25B1AB`) /
   `lock_state(default)` (`0x25B1CB`); nilai lock tidak
   masuk pemilihan byte policy sama sekali.
2. sboot=0 → byte `[tabel + indeks×0x1C + 0x14]`
   (`0x23CB3C–0x23CB48`); sboot=1 → `+0x16`
   (`0x23CB50–0x23CB5C`); sboot lain → 0 (`0x23CB60`,
   tak terjangkau karena getter hanya menulis 0/1).
3. `0x23CBF4` = bit1 byte itu. Indeks tidak dibatasi di
   dalam kedua fungsi (brutal11), tetapi kedua pemanggil
   mengisinya dari lookup `0x23CB7C` yang hanya
   mengembalikan 0–17 atau 0 (§3).

Akibat langsung dengan isi §1: **img_auth = sboot** untuk
semua indeks 0–14, dan 0 untuk indeks 15–17 di kedua
keadaan. Tidak ada diferensiasi per image di build ini.

## 3. Nama image → indeks: siapa benar-benar cocok

### 3.1 Lookup 0x23CB7C

NULL → print `part_name invalid, use default policy`
(`0x25B1F4`, `0x23CB82–0x23CB8C`) return 0. Selain itu
linear scan 18 entri (`cmp r4,#0x12`, `0x23CBD2`), cocok
persis `strcmp 0x23DF6C` (byte-per-byte sampai NUL,
`0x23DF6C–0x23DF84` — bukan prefix) terhadap 4 alias
`+4/+8/+0xC/+0x10` yang non-NULL (`0x23CB98–0x23CBCE`);
tidak cocok → print `reached the end, use default policy`
(`0x25B228`) return 0 (`0x23CBD6–0x23CBE0`).

Nama yang diumpankan pemanggil:

- `part_load 0x234B54`: buffer nama global `0x2733A4`
  via getter `0x234908`, diisi lookup GPT `0x2347A8`
  dengan `memcpy(buf, nama_diminta, 0x20)`
  (`0x2347AC–0x2347B4`) — nama persis yang diminta
  pemanggil, termasuk suffix slot. Lalu
  `0x234BAA lookup → 0x234BB0 img_auth`.
- Env `0x207E9E`: nama tetap `boot_para` (`0x250485`,
  ROPI `0x207E4C`) → `0x207EA0 lookup → 0x207EA4
  img_auth`; image cert-nya `dconfig` (`0x2504A9`).
- Cek kunci cert `0x249C10`: nama partisi yang sama →
  `0x249C16 lookup → 0x23CC00 field +0`.

### 3.2 Peta image yang diminta tugas

Nama partisi nyata di main preloader (xref ROPI sesi ini):
`sspm_a/b` (`0x22B370/0x22B376`), `lk_a` (`0x22B5B2`),
`lk_b` (`0x22B6F8`), `tee_a/b` (`0x22B726/0x22B72C`),
`mcupm_a/b` (`0x22B7F0/0x22B7F6`), `boot_para` (env).
String `logo`/`boot` di tabel tidak punya xref ROPI di
kode preloader — preloader tidak memuat logo/boot/
vendor_boot (itu wilayah LK/AVB, di luar binary ini).

| Image | Nama diminta | Indeks | Auth sboot=1 | Auth sboot=0 |
|---|---|---|---|---|
| lk | `lk_a`/`lk_b` ≠ `lk` | **0 default** | **1** | 0 |
| sspm | `sspm_a/b`, tak ada entri | **0 default** | **1** | 0 |
| mcupm | `mcupm_a/b`, tak ada entri | **0 default** | **1** | 0 |
| tee (ATF+TEE komposit) | `tee_a/b` ≠ `tee1/tee2` | **0 default** | **1** | 0 |
| logo | tak dimuat preloader; entri 3 ada | 3 bila nama `logo` | **1** | 0 |
| boot | tak dimuat preloader; entri 4 ada | 4 bila nama `boot` | **1** | 0 |
| vendor_boot | tak ada entri, tak dimuat preloader | 0 bila ditanya | **1** | 0 |
| dconfig/env | `boot_para` | **0 default** | **1** | 0 |
| DA (host) | bukan tabel ini | — | sec-type §4 | sec-type §4 |

Jadi ketidakcocokan nama (`lk_a` vs `lk`, `tee_a` vs
`tee1`) dan ketiadaan entri (sspm/mcupm/vendor_boot)
**tidak melemahkan auth** di build ini, semata karena
default sama kerasnya. Ini keberuntungan konfigurasi,
bukan desain yang terbukti disengaja: bila vendor
menurunkan policy entri 0 di build lain, semua image
slot A/B ikut turun tanpa ada yang cocok ke entri
bernamanya.

### 3.3 Entri 15/16/17 auth-mati: tak terjangkau pemanggil

Indeks 15/16 hanya cocok nama `""`, 17 hanya `NULL`.
Pemanggil lookup hanya tiga (§3.1): nama partisi tetap
dari string literal main/env dan nama yang sama untuk
cek kunci. Tidak ada jalur nama dari host/storage yang
masuk lookup di preloader ini — nama header image
storage dipakai cert-chain sebagai nama image, bukan
sebagai kunci lookup policy. NULL (pointer) pun
return 0, bukan 15. Vonis: entri 15–17 sisa slot
template, bukan celah terjangkau; tetap catatan
desain karena policy 0/0 adalah default paling lemah
yang mungkin bila suatu hari ada pemanggil baru.

## 4. Sec struct: dua struct, bukan satu

### 4.1 Basic config 0x38 B (penentu sboot + DA)

Pointer global `0x2769D0` (GOT `0x269C38`), diisi
`0x2497B4`: `*ptr = arena_seclib(0x23CD38) + 0x3C`
(`0x2497D0–0x2497D8`), lalu salin struct stack `0x38` B
(`0x249758`, memcpy `0x249784–0x249786`, print
`[%s] Config = 0x%x, 0x%x` dari field `+0/+4`).

Isi stack dibangun `sec_init 0x23C704` (pemanggil tunggal
`0x22AF74`): nol `0x38` B (`0x23C756–0x23C75C`),
`[sp+0]=0x11`, `[sp+4]=0x11` (`0x23C768–0x23C76C`),
`[sp+0x28..0x37]` = 16 char `1A52A367CB12C458`
(`0x25AFA7`, `0x23C760–0x23C76E`). Sesudah salin,
`0x249744` mengolah field `+0x28` 16 B (`0x2493A0`,
transformasi byte + print; bukan baca storage).
**Tidak ada baca seccfg/storage yang mengisi field
`+0/+4` di jalur ini** — keduanya konstanta compiled-in
`0x11`.

Konsumen:

- `sec_type 0x249620` field `+0` (DA): `0x11`→1,
  `0x22`→efuse `0x24DA94 ≥1`, `0`→0, lain assert
  (brutal11 §5.1). Dengan `+0=0x11` tetap, verify DA
  selalu aktif di build ini; cabang `0`/`0x22` mati
  kecuali ada penulis lain (§7).
- `0x249678(1)` field `+4` via `0x249704` = sboot:
  `0x11`→1; `0x22`→1 iff efuse `0x24DA94 == 1`
  (`0x2496AC–0x2496D6`, argumen print membedakan);
  `0`→0; lain assert baris `0x63`. Dengan `+4=0x11`,
  **sboot selalu 1** → byte policy yang dipakai selalu
  `+0x16=0x03` → img_auth=1 untuk indeks 0–14.
- Gerbang gabungan `0x23C6C4`: `sec_type()==1` dan
  getter `0x249530` mengembalikan nilai non-nol
  (`0x23C6CC–0x23C6F6`); dipakai `0x2497B4`/`0x24983C`
  untuk memutuskan return sukses init.

Koreksi atas brutal11 §5.1/§7.10: risiko "sec-type 0
dari seccfg korup mematikan verify" tidak berlaku di
build acuan ini — seccfg tidak memberi makan field
itu. Yang tersisa murni risiko desain template vendor
bila build lain mengisi basic config dari storage.

### 4.2 Lock/seccfg struct 0x3C B (lock state saja)

Pointer global `0x2769D4` (GOT `0x269C3C`), diisi
`0x24983C` (`seclib_img_auth_load_sig`, string
`0x261602`): salin `0x3C` B dari buffer seccfg yang
dibaca `0x23C5E8` dari partisi `seccfg`
(`0x23C7C0–0x23C7CE`, ukuran baca `0x1000`, byte
`[ctx+0x50]` sebagai argumen hash), validasi:

| Offset | Isi | Bukti |
|---|---|---|
| `+0x00` | magic `0x4D4D4D4D` `MMMM` | `0x24989C` |
| `+0x04` | versi (print `SEC CFG 'v%d'`) | `0x2498D2` |
| `+0x08` | ukuran `0x3C` | default `0x249822` |
| `+0x0C` | **lock_state** (print `Lock state is %d`) | `0x249918` |
| `+0x10/+0x14` | 0 di default | `0x24982A–0x24982C` |
| `+0x18` | `0x45454545` `EEEE` di default | `0x24982E–0x249832` |
| `+0x1C` | SHA-256 0x20 B atas `+0..0x1B` | hash `0x24B99A` `0x2498F6`, banding `0x249906` |

Magic salah / hash salah → filler default `0x24980C`:
lock_state=1 (`0x249826`), magic/versi/ukuran/EEEE
seperti tabel. Flag seccfg-valid global `0x2745A4`
(GOT `0x269B84`): dibersihkan di awal `sec_init`
(`0x23C720`), disetel 1 hanya bila `0x24983C` return 0
(`0x23C7D6–0x23C7D8`). Getter lock `0x24971C`: flag=0 →
lock default 1 (`0x249732`); flag≠0 → `[struct+0xC]`
(`0x24972E`). Karena lock hanya dicetak di
`0x23CAE0` (§2), seluruh struct ini **tidak
mempengaruhi bit auth preloader** — pengaruhnya, bila
ada, di tahap lain (LK fastboot lock dsb, di luar
binary ini).

Hash seccfg di atas tanpa kunci (SHA-256 polos atas
`0x1C` B pertama, sesudah transformasi `0x249324`
atas salinan hash tersimpan) — integritas korup,
bukan autentikasi terhadap penulis storage. Tetapi
karena isinya tidak menggerbangi auth preloader,
dampaknya di lapis ini nol; dicatat agar tidak
disangka gerbang.

### 4.3 Field +0 tabel vs cert: indeks kunci tunggal

Cek `0x249C10([ctx+0x22C], nama_partisi)`: lookup nama
→ `0x23CC00` ambil `[entri+0]` → banding dengan
`[ctx+0x22C]` (`0x249C14–0x249C26`, mismatch
`0x101000`). `[ctx+0x22C]` diekstrak cert1 OID type 7,
4 B (`0x24ACC8–0x24ACD4`, ekstraktor brutal11 §2.3).
Semua entri `+0`=0, jadi cert yang lolos harus membawa
type-7 = 0 untuk image apa pun — tidak ada pemisahan
kunci per image (lk/sspm/mcupm/tee/default satu indeks
kunci). Ini pelemahan desain nyata satu-satunya di
lapis policy: kompromi satu kunci cert berlaku
semua image, dan policy tidak bisa membedakan.

## 5. Vonis per image (build acuan, sboot compiled-in = 1)

| Image | Auth | Bukti rantai |
|---|---|---|
| lk_a/b | **hidup** (cert+hash) | default idx0 `+0x16=0x03` bit1=1; gerbang `0x234C08/0x234E04` |
| sspm_a/b | **hidup** | sama, tak ada entri → default |
| mcupm_a/b | **hidup** | sama, tak ada entri → default |
| tee_a/b (ATF+TEE) | **hidup** | `tee_a`≠`tee1/2` → default |
| logo | tak dimuat preloader; entri 3 auth hidup bila ditanya | xref logo hanya tabel |
| boot | tak dimuat preloader; entri 4 auth hidup bila ditanya | xref boot hanya tabel |
| vendor_boot | tak dimuat preloader; tak ada entri → default auth hidup bila ditanya | — |
| boot_para/dconfig | **hidup** | default idx0; gerbang `0x207EA8` |
| DA host | **hidup** | `+0=0x11` → `sec_type=1`, sig `0x100` brutal11 §4 |
| nama `""`/`NULL` | mati, **tak terjangkau** | entri 15–17; pemanggil §3.1 |

Tidak ada image auth-mati/lemah yang terjangkau di
build ini. Kelemahan yang terbukti: (a) semua image
bergantung policy default karena nama slot tak cocok
entri bernama — rapuh terhadap perubahan tabel vendor;
(b) indeks kunci tunggal 0; (c) bit0 + `+0x18` hash +
lock struct tidak dipakai preloader, jadi jangan
disangka lapisan tambahan di tahap ini; (d) auth
seluruhnya bertumpu satu konstanta compiled-in
`+4=0x11` — tidak ada gerbang efuse kedua di jalur
sboot bila konstanta itu berubah di build lain
(cabang `0x22`+efuse ada tetapi mati).

## 6. Koreksi eksplisit atas brutal11

1. §5.2/§7.11 "policy entri 0 tidak terbaca offline":
   **terbaca** — tabel statis `0x2685E8`, entri 0
   `0x01/0x03`, sama keras dengan entri bernama.
   Pertanyaan terbuka itu tertutup untuk build acuan.
2. §5.1/§7.10 "sec-type 0 dari seccfg": field `+0/+4`
   basic config diisi konstanta `0x11/0x11` di
   `sec_init`, bukan dari seccfg. Risiko tinggal
   template, bukan build ini.
3. §5.1 lock state: bukan sekadar "pointer 0 → 1";
   gerbangnya flag seccfg-valid `0x2745A4`, dan lock
   tidak mempengaruhi img_auth sama sekali.

## 7. Pengecualian eksplisit (sisir 99% sudut ini)

- Penulis tabel/sec-struct via pointer terhitung,
  vtable, atau salinan tabel di tahap lain (BROM/LK/
  DA) tidak tertutup scan BL/ROPI sesi ini; vonis
  "statis/compiled-in" = tidak ditemukan penulis di
  preloader acuan, bukan terbukti mutlak.
- Makna bit0, byte `+0x15/+0x17`, hash `+0x18` entri
  preloader, field basic-config `+8..+0x27`, dan
  transformasi `0x249324/0x2493A0` tidak diaudit
  tuntas; tidak ada konsumennya di jalur auth
  preloader yang terpetakan.
- Nilai runtime unit mana pun (isi seccfg/lock,
  efuse) tidak diketahui offline dan tidak relevan
  ke bit auth build ini; build lain bisa beda tabel/
  konstanta — jangan generalisasi tanpa dump build itu.
- Auth logo/boot/vendor_boot di LK/AVB tidak diaudit
  di sini; vonis §5 hanya preloader.
- Penerimaan perangkat tidak diuji; tidak ada PoC.

## 8. Rekomendasi mitigasi vendor (pertahanan, bukan PoC)

1. Cocokkan nama policy dengan nama slot nyata
   (`lk_a/lk_b`, `tee_a/tee_b`) atau potong suffix
   sebelum lookup, dan beri entri eksplisit
   sspm/mcupm/vendor_boot — jangan bergantung default.
2. Indeks kunci `+0` per image, bukan 0 semua.
3. Hapus/isi entri kosong 15–17 dengan policy
   terketat; nama tak dikenal harus paling ketat
   secara desain, bukan kebetulan sama.
4. Sboot/sec-type gerbang efuse permanen (cabang
   `0x22` yang sudah ada) agar konstanta compiled-in
   bukan satu-satunya penentu.
5. Batas indeks di dalam `0x23CAE0` (defense in
   depth, sama brutal11 §9.5).

## 9. Keyakinan

- Isi tabel + layout + nama→indeks: **tinggi (±95%)**,
  dump file langsung + tiga konsumen disassembly.
- sboot/sec-type compiled-in `0x11`: **tinggi (±90%)**
  untuk jalur terpetakan; penulis tak langsung §7.
- Lock tak berpengaruh ke img_auth: **tinggi**,
  aliran data `0x23CAE0` tuntas.
- Dampak: sudut policy tidak memberi permukaan baru;
  ia menutup pertanyaan terbuka brutal11 dengan
  jawaban "default sama keras, auth hidup semua",
  menyisakan kerapuhan nama-slot + kunci tunggal
  sebagai catatan desain.
