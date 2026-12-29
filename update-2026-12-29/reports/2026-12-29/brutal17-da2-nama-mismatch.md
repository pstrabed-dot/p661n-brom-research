# Brutal17 — Mismatch nama partisi DA2: lookup policy vs GPT (offline peta)

Offline murni. HP tidak disentuh, tanpa PoC/payload/flash/pesan.
Bahan: `MT6833_2.bin` sha256 `fd05df0a…3d02`; region DA2 off file
349172 len 421980 sha256 `484627c1…fbb0`, VA `0x40000000+off`;
semua offset = offset region. Metode: Capstone Thumb-2 sendiri
sesi ini — `cmd_download` 0x494C, policy 0x11BEC/0x4A85C/0x4A75C,
`pir_get_partition_info` 0x74B4 + cabang 0x825C/0x8874/0x42FE8,
substring 0x115CC, strncasecmp 0x11540, enumerasi 0x7A48,
dump tabel policy 0x65FB0 mentah (104 entri) + cek silang
alias longgar/keras terprogram. Menutup sudut baru brutal16
§4.1. Keyakinan 99% untuk peta normalisasi/arah mismatch;
pengecualian anonim §8.

## 0. Vonis

**Mismatch normalisasi itu nyata dan besar — tiga lookup memakai
tiga aturan berbeda — tetapi arahnya satu: mengeraskan, bukan
melonggarkan.** Policy = strcmp persis case-sensitive; GPT/PMT =
strncasecmp case-insensitive panjang-persis; routing +
sintesis preloader/lk = substring case-sensitive. Setiap nama
varian yang lolos lookup GPT tetapi meleset dari alias policy
jatuh ke entri 0 `default` berbyte `02` — sama keras dengan
entri bernama keras (brutal15 §2) — dan tidak ada satu pun
alias policy longgar (byte 0) yang case-fold/substring/prefix-
nya menunjuk partisi keras: cek silang seluruh alias tabel
menemukan nol tabrakan case-fold longgar↔keras, nol alias
longgar mengandung `lk`/`preloader`. Jadi di build ini
mismatch nama **bukan** celah img_auth; ia justru membuat
beberapa nama sah jadi lebih keras dari maksud tabel (mis.
varian kapital partisi longgar, nama slot tanpa alias), dan
mitigasi penentunya adalah default `02` itu sendiri —
kebetulan konfigurasi tabel, bukan desain normalisasi bersama
(brutal15 §9.2, kini terbukti mekanismenya). Semua ini tetap
di belakang SLA (brutal14) dan img_auth hanya aktif pada
sboot=1 & lock≠3 (brutal15 §2); di state lain policy 0 untuk
semua nama dan mismatch tidak berarti apa-apa.

## 1. Satu buffer nama, tiga lookup, nol normalisasi bersama

`cmd_download` 0x494C: nama host diterima mentah 0x40 B ke
`sp+0x58` (memset 0 di 0x49B6, recv 0x49C0–0x49C6), lalu
buffer yang sama persis dipakai berurutan tanpa trim,
tolower, atau pemotongan suffix di antaranya:

1. `pir_get_partition_info` 0x74B4 (0x49E8) → part_info.
   Gagal → status error dikirim, handler berhenti
   (0x49EE–0x4A1A); policy tidak pernah dinilai untuk nama
   yang tidak ter-resolve.
2. Policy 0x11BEC (0x4AB4–0x4AB8) atas nama yang sama.
3. Routing substring preloader (0x4B50–0x4B6E, brutal15 §1).

Tidak ada kanonikalisasi dari hasil GPT: nama kanonik entri
PMT (`part_info+8`) tidak pernah dipakai ulang untuk policy
di jalur download bernama. Policy menilai ejaan host, GPT
menilai ejaan host dengan aturan lain — di situlah mismatch
hidup.

## 2. Aturan tiap lookup (bukti offset)

### 2.1 Policy: strcmp persis, miss = default keras

0x11BEC → pencari 0x4A85C: scan 0x68=104 entri stride 0x20
di tabel 0x65FB0, tiap entri 4 alias pointer +4..+0x10,
banding 0x4A75C di 0x4A868/0x4A872/0x4A87C/0x4A886.
0x4A75C adalah strcmp byte-per-byte murni (0x4A75E–0x4A774:
selisih byte, berhenti di NUL) — case-sensitive, panjang
persis, tanpa batas 0x40. Tak ketemu → indeks 0 `default`
(0x4A894–0x4A8A4), byte policy +0x16 = `02`. Alias kapital
hanya ada untuk segelintir entri: `SGPT/PGPT/EFUSE` (longgar),
`SPMFW/MCUPMFW/ODMDTBO/DTBO` (keras); sisanya huruf kecil
saja. Dump mentah sesi ini mengonfirmasi isi brutal15 §2
persis, termasuk duplikat product/tkv/cover dan entri 103
`NULL`×4 (byte 0 — nama host `NULL` persis akan cocok entri
103 longgar, tetapi GPT tidak punya partisi `NULL` pada
layout acuan, jadi mati di langkah 1 §1; lihat §8).

### 2.2 GPT/PMT: strncasecmp case-insensitive, panjang persis

`pir` 0x74B4: pertama 0x42FE8 menangani `PGPT`/`SGPT`
sintetis (§3), miss (`0xC0040006`) → pemilih 0xBB6C
(`*0x4006EE00==0` → 0x64, selain itu 0x65) memilih cabang
0x825C atau 0x8874 (`read_info_from_pmt`). Keduanya mencari
di cache tabel partisi yang sama (`0x400692FC`, entri stride
0x78, nama di +8 field 0x40; builder 0x814C/0x8454) dengan
strncasecmp 0x11540 batas 0x40: 0x8374 (cabang 0x825C,
argumen entri-vs-host) dan 0x892C (cabang 0x8874,
host-vs-entri). 0x11540 melipat A–Z ke a–z per byte
(tolower 0x11614, dipanggil 0x1155E/0x11568) dan berhenti
mismatch di NUL salah satu sisi (0x11556/0x11558) — jadi
case bebas, tetapi panjang harus persis sama: `lk` tidak
cocok `lk_a`, `boot_a` tidak cocok `boot`. Kecocokan
pertama menang (loop 0x835E–0x83E4 / 0x88F8–0x8952, salin
0x78 B utuh). Tidak ada pemotongan suffix slot, tidak ada
prefix match di lookup tabel ini.

### 2.3 Routing + sintesis: substring case-sensitive

Routing download: strstr 0x115CC (strlen + memcmp 0x114E0
tiap posisi, case-sensitive) untuk `PRELOADER` lalu
`preloader` (0x4B54/0x4B66) → `start_download` 0x8D18,
selain itu `write_storage` 0x35D4 (brutal15 §1). Di sisi
`pir` cabang 0x825C ada sintesis substring kedua sebelum
tabel GPT disentuh (0x826A–0x82DA): bila
`*0x4006EE00==0` dan runtime-params `0x400727D8+0x28==2`
(log `YOCTO, eMMC project, get lk info by hard code` di
0x4E6B6) nama mengandung `lk` (strstr 0x8284, needle di
0x4E6E6) → part_info lk sintetis (offset 0, ukuran dari
`0x40071EE4+8/+0xC`, section 1); selain itu nama mengandung
`preloader` (strstr 0x82A6) → part_info preloader sintetis
(offset 0, ukuran 0x42F94, section 0x42F38 — keduanya
strncasecmp persis-panjang terhadap `preloader` n=0xA /
`preloader_backup` n=0x11, jadi nama substring-varian
mendapat ukuran/section 0 dari helper itu). Cabang 0x8874
tidak punya sintesis substring; penggantinya nama persis
`flashinfo` case-insensitive (strncasecmp 0x40 di 0x897A)
bila tabel miss dan tipe storage ≠ 0x11. `PGPT`/`SGPT`
sintetis 0x42FE8 memakai strncasecmp n=4 (0x42FF2/0x43016):
prefix 4 huruf case-insensitive apa pun suffix-nya cocok
dan mensintesis region GPT primer/sekunder (ukuran
0x8000/0x4200, 0x43040/0x4306C).

## 3. Arah mismatch per kelas nama (inti audit)

| Kelas nama host | GPT/PMT resolve | Policy | Arah |
|---|---|---|---|
| Ejaan kanonik persis alias | partisi itu | sesuai tabel | — |
| Varian kapital partisi longgar (mis. `BOOT`, `Boot_A`) | partisi longgar itu (strncasecmp) | miss → default `02` keras | **lebih keras** dari tabel |
| Varian kapital partisi keras (mis. `LK`, `Tee1`) | partisi keras itu | miss → default `02` keras | sama keras |
| Alias kapital terdaftar (`SGPT`, `SPMFW`, `DTBO`…) | partisi itu | entri itu sendiri | — |
| Nama slot tanpa alias (`lk_a/lk_b`, `tee_a`, `logo_a`, `spmfw_a`, `mcupm_a`…) | partisi slot itu bila ada di PMT | miss → default `02` keras | sama/lebih keras |
| Nama slot beralias (`boot_a`, `md1img_a`, `dtbo_a`…) | partisi slot itu | entri slot itu | — |
| Mengandung `preloader` bukan persis (prefix/suffix apa pun) | sintetis preloader (cabang 0x825C) | miss → default `02`; routing `start_download` | keras + jalur preloader |
| `PRELOADER`/`Preloader` kapital-campur | strstr gagal; tabel PMT umumnya tanpa entri preloader → pir gagal, handler berhenti | tidak dinilai | mati, bukan longgar |
| Mengandung `lk` bukan persis, cabang YOCTO aktif | sintetis lk | miss → default `02`; routing generik `write_storage` | keras |
| Prefix `pgpt`/`sgpt` + suffix apa pun, case bebas | sintetis PGPT/SGPT (n=4) | hanya `pgpt/PGPT/sgpt/SGPT` persis yang longgar; suffix-varian → default `02` | lebih keras |
| `flashinfo` case bebas (cabang 0x8874) | sintetis flashinfo | miss → default `02` | keras |
| Spasi tepi / ejaan asing | miss tabel + miss sintesis → pir gagal | tidak dinilai | mati |
| NUL tertanam (`lk\0…`, `boot\0…`) | berhenti di NUL, sama seperti nama polosnya | strcmp berhenti di NUL yang sama | identik, tanpa mismatch |

Dua fakta penutup arah longgar, terprogram atas dump tabel
sesi ini: (a) nol tabrakan case-fold antara himpunan alias
longgar dan himpunan alias keras — tidak ada ejaan yang
policy baca sebagai entri longgar tetapi GPT baca sebagai
partisi keras hanya karena kapitalisasi; (b) nol alias
longgar mengandung substring `lk` atau `preloader` — tidak
ada ejaan longgar yang memicu sintesis/routing substring ke
partisi keras. Prefix n=4 PGPT/SGPT juga tidak menolong
arah longgar: satu-satunya alias longgar berprefix itu
adalah `pgpt/sgpt` itu sendiri, dan region yang disintesis
memang region GPT yang policy-nya longgar.

## 4. Suffix slot: asimetri tabel, bukan normalisasi

Tidak ada kode pemotong/penambah `_a`/`_b` di lookup mana
pun (§2). Asimetri murni isi tabel: slot beralias eksplisit
untuk boot/vendor_boot/init_boot/system/vendor/odm/vbmeta*/
super/product/persistent/tkv (longgar) dan
md1img/modem/odmdtbo/dtbo (keras); slot lk/tee/logo/spmfw/
mcupmfw/cam_vpu*/keystore/oemkeystore/md1dsp/md1arm7/md3img
tidak beralias dan bergantung penuh pada default `02`.
Konsekuensi peta: keamanan img_auth nama slot keras di
build ini bukan karena tabel mengenalnya, melainkan karena
default kebetulan sama keras. Bila suatu build mengubah
byte default jadi 0, seluruh kelas slot-tanpa-alias +
varian kapital + substring-varian di §3 berbalik longgar
sekaligus — itu kerapuhan konfigurasi yang dicatat sebagai
mitigasi §7, bukan keadaan build acuan ini.

## 5. Panjang, NUL, whitespace

- Buffer host 0x40 B di-memset 0 sebelum recv (§1), jadi
  nama <0x40 selalu ber-NUL dan ketiga lookup melihat
  string yang sama. Nama tepat 0x40 B tanpa NUL: GPT
  strncasecmp berbatas 0x40 bisa cocok entri 0x40-penuh,
  sedangkan strcmp policy dan strstr routing membaca
  melewati buffer ke field stack berikutnya (`part_info`
  di `sp+0x98`, sudah terisi pir saat policy/routing jalan)
  sampai NUL pertama — hasil policy untuk kelas ini
  bergantung isi runtime part_info dan tidak divonis
  offline (§8); arahnya tetap miss→default kecuali byte
  lanjutan kebetulan membentuk alias persis, yang mustahil
  untuk alias <0x40 karena 0x40 byte pertama sudah bukan
  alias mana pun (alias terpanjang tabel 15 huruf).
- NUL tertanam: identik di semua lookup (§3 baris terakhir).
- Whitespace: tidak ada trim di mana pun; spasi membuat
  GPT miss dan handler berhenti sebelum policy.

## 6. Jalur lain yang menilai nama (konsistensi)

- **Tulis/format rentang mentah** (0x4CFC/0x5050): policy
  dinilai atas nama kanonik PMT hasil enumerasi 0x7A48
  (salin nama entri +8 selebar 0x40 di 0x7C08–0x7C24;
  region boot disintesis bernama `preloader` di
  0x7C70–0x7C76), bukan nama host — mismatch ejaan host
  tidak masuk jalur ini sama sekali. Nama kanonik kapital
  di PMT (bila layout begitu) akan miss policy → default
  keras di enumerasi juga; arahnya tetap mengeraskan.
  Enumerasi mengasumsikan entri tumpang-tindih berurutan
  (pertama+hitungan, 0x7BC6–0x7C2A) — entri tak tumpang-
  tindih di antara dua yang tumpang-tindih ikut ternilai,
  lagi-lagi arah mengeraskan.
- **Format partisi bernama** 0x5304: pengecualian policy
  hanya prefix persis-case `sgpt`/`SGPT` n=4 (strncmp
  0x1158E di 0x5386/0x5392) — konsisten dengan sintesis
  SGPT §2.3 dan tidak berarti apa-apa selama
  `dl_forbidden` tidak pernah 1 (brutal15 §2).
- **Nama cert** 0x45FAC (dipanggil 0x4684A/0x46C12):
  indeks policy dari nama host dicari exact-strcmp yang
  sama (0x4A85C) lalu field +0 entri itu dibandingkan
  dengan field cert `ctx+0x22C`. Field +0 nol di seluruh
  tabel binary dan tidak ada literal penulis 0x40065FB0
  selain pembaca policy (scan literal sesi ini: 5 xref,
  semua baca) — semantik runtime-nya tidak divonis (§8),
  tetapi kuncinya ejaan host persis, jadi varian kapital/
  slot nama keras jatuh indeks default yang sama dengan
  nama tak dikenal mana pun; tidak ada kelas nama yang
  policy-nya longgar tetapi kunci cert-nya entri keras.

## 7. Mitigasi (fakta peta)

1. SLA gerbang tunggal masuk permukaan ini (brutal14);
   mismatch nama hanya hidup pasca-SLA, dan img_auth
   hanya pada sboot=1 & lock≠3 (brutal15 §2).
2. Default tak dikenal `02` adalah mitigasi penentu
   mismatch ini: seluruh kelas varian di §3 mendarat keras
   karenanya. Ia konfigurasi tabel, bukan normalisasi —
   kerapuhan §4 dicatat apa adanya.
3. GPT miss menghentikan handler sebelum policy/tulis
   (§1), jadi ejaan asing tidak bisa mencapai jalur tulis
   dengan policy apa pun.
4. Jalur rentang mentah menilai nama kanonik PMT (§6),
   menutup mismatch ejaan host untuk tulis mentah;
   img_auth di sana menolak rentang (brutal15 §1).
5. Routing substring preloader tidak melonggarkan apa pun:
   nama substring-varian tetap policy default keras dan
   verifikasi legacy RSA `start_download` (brutal15 §6).

## 8. Pengecualian anonim / tidak diketahui

- Isi PMT/GPT unit anonim (nama kanonik persis, kapitalisasi
  entri, duplikat nama, ada-tidaknya entri `preloader`/
  `NULL`/`flashinfo` di tabel, urutan entri untuk
  first-match §2.2) — vonis §3 berlaku untuk layout acuan
  wajar; PMT korup/bernama menyesatkan adalah taint storage,
  di luar mismatch host ini. Duplikat nama PMT: entri
  pertama menang di GPT, policy tidak berubah.
- Cabang pir aktif unit anonim: nilai `*0x4006EE00`,
  runtime-params +0x28 (syarat YOCTO/lk-substring), tipe
  storage 0x11 (syarat flashinfo) tidak diketahui offline;
  peta mencakup kedua cabang.
- Nama host tepat 0x40 B tanpa NUL: bacaan policy/routing
  melewati buffer bergantung isi runtime stack/part_info
  (§5); tidak diuji perangkat, arah longgar tidak ditemukan
  dari analisis alias.
- Field +0 tabel policy dan field cert `ctx+0x22C`:
  semantik runtime tidak terpetakan (penulis berpointer
  terhitung tidak tertutup scan literal); hanya fakta
  kunci exact-strcmp yang divonis §6.
- sboot/lock runtime unit anonim (kolom policy aktif,
  brutal15 §10) dan seluruh pengecualian brutal15 §10
  tetap berlaku. Tidak ada eksekusi/flash/sentuh HP dalam
  putaran ini.

**Vonis akhir brutal17: sudut mismatch nama DA2 tertutup
sebagai peta — tiga normalisasi berbeda terbukti per offset
(policy strcmp persis, GPT strncasecmp case-insensitive
panjang-persis, routing/sintesis substring case-sensitive,
plus prefix n=4 PGPT/SGPT), dan di build acuan ini seluruh
mismatch berarah mengeraskan atau mati di pir, nol berarah
melonggarkan, karena default `02` dan ketiadaan tabrakan
alias longgar↔keras. Ini menutup satu-satunya sudut baru
ber-taint host brutal16 §4.1 tanpa membuka jalur apa pun;
penentu tetap SLA di depan dan state sboot/lock di dalam.**
