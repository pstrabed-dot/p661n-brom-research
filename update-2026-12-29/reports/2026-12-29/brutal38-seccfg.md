# Brutal38 — Oracle seccfg: struktur 8 MiB, state 1/2/3/4, divergensi parser LK vs preloader

Offline murni. Tidak sentuh HP, tidak flash/kirim/beli/login privat.
Tanpa PoC, tanpa token/isi data perangkat. Bahan: LK
`lk_b_135_88ez.img` 2.097.152 B sha256 dihitung ulang sesi ini
`a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a`
(offset = offset file, VA = `0x48200000 + offset - 0x200`, Thumb);
preloader `preloader_b_143_8ysh.img` 4.194.304 B sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(VA = file + `0x1FFF10`, acuan STATUS + brutal12);
`brutal27-lk-dump.md`, `brutal37-expdb.md`, `brutal11-lk-command.md`,
`brutal12-policy-imgauth.md` §4. Disassembly LK sesi ini sendiri
(Capstone, pytools) untuk fungsi seccfg `0x6e010–0x6e614`;
scan BL manual untuk pemanggil getter. Fakta = offset di bawah;
inferensi ditandai.

## Vonis ringkas

**Dump `seccfg` 8 MiB (brutal27: allowlist, utuh, locked) hanya
memuat 0x78 B yang diparse: struct major 0x3C di +0 dan struct bak
0x3C di +0x3C; sisa 8 MiB−0x78 tidak dikonsumsi parser terpetakan
LK (baca 0x3000) maupun preloader (baca 0x1000).** Field penentu:
`+0x0C` lock_state, `+0x10` dm-verity state; **sboot dan img_auth
BUKAN field seccfg** — di preloader keduanya dari basic-config
compiled-in `0x11/0x11` (brutal12 §4.1), jadi dump seccfg tidak
membuktikan apa pun soal sboot/img_auth unit. Koreksi dua kesan
lama: (1) **state 4 bukan "seccfg korup"** — korup di LK justru
di-self-heal (restore dari bak, atau default state 1 ditulis ke
partisi) sebelum host sempat dump; state 4 hanya dari wrapper
seclib belum init, atau hasil `flashing lock` dari state ≠1.
(2) **Oracle ini tidak pasif**: getter lock LK memanggil init yang
bisa menulis seccfg, dan pemanggilnya ada di jalur boot/AVB
sebelum fastboot — dump yang tercapai adalah state *sesudah*
heal, bukan bukti mentah keadaan sebelum LK jalan. Divergensi
inti: preloader hanya membaca major, invalid → default RAM
state 1 tanpa menulis dan tanpa bak; LK membaca major+bak,
invalid → restore/default **ditulis ke storage**. Positif dump
menentukan (state kini + jejak transaksi bak), negatif/korup
sudah terhapus oleh parsernya sendiri.

## 1. Struktur on-disk: 2×0x3C di kepala 8 MiB

Partisi 8 MiB (GPT sehat LBA 79872–81919, `hasil-gpt-misc.txt`;
ukuran unit brick sahnya dari `partition-size:seccfg`, brutal27).
Layout terpetakan dari pembaca LK `0x6e08c`: baca `seccfg`
offset 0 ukuran `0x3000` (wrapper read `0x235e8`→`0x55e44`,
nama `seccfg` `0xa7234`), salin `buf[0:0x3C]` → struct major RAM,
`buf[0x3C:0x78]` → struct bak RAM (`0x6e0e6–0x6e0f8`). Penulis
hanya menulis chunk `0x3C` di offset 0 (major) atau `0x3C` (bak)
via `0x6e130`→wrapper write `0x23600`→`0x55f90`. Preloader
membaca `0x1000` dan hanya memakai struct pertama (brutal12
§4.2, `0x23C5E8`/`0x23C7C0` VA preloader).

Struct 0x3C (kedua parser, default LK `0x6e3b8` + brutal12 §4.2):

| Offset | Isi | Bukti |
|---|---|---|
| `+0x00` | magic `0x4D4D4D4D` `MMMM` | cek LK `0x6e010`/`0x6e02c` (major/bak), preloader `0x24989C` |
| `+0x04` | versi (default LK menulis 4; preloader print `SEC CFG 'v%d'`) | `0x6e3e2–0x6e3e8`, brutal12 |
| `+0x08` | ukuran `0x3C` | `0x6e3fc` |
| `+0x0C` | **lock_state** | getter LK `0x6e49a`, setter `0x6e50e`; preloader `0x249918` |
| `+0x10` | **dm-verity state** | getter `0x6e558` (`[struct+0x10]` `0x6e56a`), setter `0x6e5b8` (`0x6e5de`); konsumen AVB `0x21b70/0x21bfc` |
| `+0x14` | 0 di default, tanpa konsumen terpetakan | `0x6e3fa` |
| `+0x18` | `0x45454545` `EEEE` di default | `0x6e3f0–0x6e3f8` |
| `+0x1C` | hash 0x20 B atas `+0..0x1B` | hitung `0x7495c` (LK `0x6e408`), transformasi `0x6e268`, banding `0x6e2dc` |

Validasi kedua parser hanya **magic + hash**: versi, ukuran,
`EEEE`, dan rentang lock_state tidak dicek di jalur terpetakan
(LK `0x6e010` magic, `0x6e2a0`/`0x6e2f4` hash major/bak;
preloader brutal12 §4.2). Hash bukan SHA-256 polos yang bisa
diverifikasi offline begitu saja: ada transformasi `0x6e268`
atas hash (cabang flag global `==1` → `0x81e88/0x81ebc`, selain
itu jalur byte `0x81ebc`) sebelum banding/simpan — identitas
transformasi tidak ditutup sesi ini, jadi keabsahan hash dinilai
dari perilaku/log parser, bukan hitung ulang host. Sisa partisi
di luar `+0x78`: nol konsumen terpetakan; nonzero di sana pada
dump membuktikan tertimpa/asing, tapi tidak mengubah vonis
parser mana pun (inferensi dari ketiadaan konsumen, pengecualian
§6a). Keluarga string kedua di LK (`Initializing seccfg major
NV` `0xca292`, `Major SECCFG_VALID` `0xca406`, `[sec update]`
`0xca42a`) tidak terpetakan ke fungsi sesi ini — kemungkinan
salinan lib kedua/NV; tidak dipakai untuk vonis.

## 2. State 1/2/3/4: semantik dari transisi, bukan label

Tidak ada tabel nama state di binary terpetakan; semantik di
bawah murni dari transisi setter `0x6f358` + konsumen:

- **3 = unlocked.** Satu-satunya state yang membuka dispatcher
  need-unlock (`is_unlocked` `0x70acc`, state `==3` via getter
  `0x23618`, brutal11) dan `oem lks=0` (`0x6f2fc`: `*out =
  state!=3`). Ditulis hanya jalur unlock sukses
  (`0x6f358(0)` → set 3, `0x6f3ac`).
- **1 = locked awal/default.** Nilai default struct LK
  (`0x6e3ec–0x6e3f4`) dan default RAM preloader; `0x6f318`
  menguji persis `state==1`. Dump state 1 tidak membedakan
  "tidak pernah di-unlock" vs "baru di-heal LK dari korup" (§3)
  vs "default ditulis tool lain" — tiga riwayat, satu bacaan.
- **2 = locked hasil `flashing lock` dari state 1**
  (`0x6f358(1)`: current `==1` → set 2, `0x6f372–0x6f3e4`).
  Konsumen memperlakukan 1/2 sama-sama locked (`0x6f338`:
  `state-1<=1`; lks=1; dispatcher tertutup). Inferensi: 2
  menandai pernah ada transisi lock eksplisit dari 1; apakah
  itu berarti pernah unlocked sebelumnya tidak terbukti dari
  kode ini — transisinya justru dari 1, bukan dari 3.
- **4 = bukan kode korup.** Dua sumber terpetakan: (a) wrapper
  getter `0x23618` bila pointer global seclib NULL → `*out=4`
  (`0x23620–0x23624`) — keadaan RAM LK, tidak pernah harus ada
  di disk; (b) `flashing lock` dari current ≠1 (termasuk dari
  unlocked 3) → set 4 ditulis ke seccfg (`0x6f378`). Jadi dump
  berisi 4 yang magic+hash sah = jejak lock dari state non-1
  (atau penulis lain); lks tetap 1, dispatcher tetap tertutup.
  Koreksi brutal11 §3.4/brutal27 §3: "seccfg tak terbaca →
  state 4" tidak berlaku untuk jalur getter LK ini — baca gagal
  di init → getter `*out=1`, return 2 (`0x6e4a0–0x6e4be`), dan
  `oem lks` mengabaikan return itu. State 4 di *log preloader*
  juga bukan bacaan disk: normalisasi print `1,2→4` di
  `img_auth` preloader (brutal12 §2) — angka 4 di log tidak
  sama dengan 4 di partisi.
- Nilai lain (0, 5, 99…) dengan magic+hash sah akan diteruskan
  getter apa adanya (tidak ada clamp terpetakan) dan dibaca
  semua konsumen sebagai locked (≠3). Dump seperti itu
  membuktikan penulis non-standar/tool, bukan state resmi.

## 3. Parser LK: self-heal menulis — oracle tidak pasif

Init `0x6e44c`, dipanggil **setiap** getter/setter lock dan
dm-verity (`0x6e48e`, `0x6e4ec`, `0x6e55e`, `0x6e5bc`), dan
getter dipanggil jalur boot sebelum fastboot (scan BL sesi ini:
pemanggil `0x23618` di `0x186dc`, AVB `0x5bfc2`, `0x62e82`,
`is_unlocked` `0x70aa0/0x70ad8`, fastboot `0x6f304` dst):

1. Baca `0x3000`; baca gagal → return error, getter memaksa
   state 1 di RAM, tidak ada tulis.
2. Major magic+hash sah → selesai, kecuali bak magic salah →
   bak **dihapus** (tulis nol `0x3C` di `+0x3C`, `0x6e074`→
   `0x6e048`). Bak sah dibiarkan.
3. Major invalid, bak magic+hash sah → **restore**: major :=
   bak, ditulis ke offset 0 (`0x6e220`), lalu cek bak lagi.
4. Keduanya invalid → **default ditulis**: struct state 1
   (§1) ke offset 0 (`0x6e3b8`), bak tidak disentuh jalur ini
   selain cek berikutnya.

Setter (lock `0x6e4e8`, dm-verity `0x6e5b8`) adalah transaksi:
backup major→bak di disk (`0x6e1d8`: salin + tulis `+0x3C`),
ubah field, hitung ulang hash + tulis major (`0x6e350`), lalu
**hapus bak** (nol di `+0x3C`, `0x6e048`). Akibat forensik:

- Keadaan normal dump: major sah + bak nol. Bak sah berisi
  struct lama = transaksi setter terputus (daya/reset di
  tengah) atau heal belum jalan; bak sah + major invalid =
  restore akan terjadi pada getter berikutnya — dump *sebelum*
  getter pertama membuktikan itu, dump sesudahnya tidak.
- Karena getter boot/AVB mendahului fastboot, dump via
  `oem dump seccfg` hampir selalu pasca-heal: major korup
  asli sudah tertimpa restore/default. Yang masih bisa
  dibuktikan dump pasca-heal: state kini sah, bak nol/sah,
  sisa partisi asing. Yang hilang: apakah major sebelum boot
  ini korup, dan state sebelum restore bila bak ikut terhapus
  sesudahnya. Pembandingnya log: baris `[SEC] SEC CFG is
  valid. Lock state is N` preloader (brutal37 §3) adalah
  bacaan *sebelum* heal LK boot yang sama — selisih log vs
  dump = bukti heal/restore antar tahap.
- Jangan jadikan `flashing lock/unlock` probe: keduanya
  menjalankan transaksi di atas + erase bersyarat (brutal11
  §6) dan menghancurkan bak/bukti.

## 4. Parser preloader: baca-saja, major saja, lock tak menggerbangi auth

- Baca `0x1000`, validasi magic+hash struct major saja
  (brutal12 §4.2 `0x24983C`); bak di `+0x3C` tidak dibaca —
  major korup + bak sah tetap dibaca preloader sebagai
  invalid, lalu LK boot yang sama me-restore-nya. Divergensi
  nyata antar tahap pada byte yang sama.
- Invalid → filler default RAM lock 1, flag seccfg-valid
  `0x2745A4` tetap 0, getter lock mengembalikan 1; **tidak ada
  tulis storage** di jalur ini. Preloader tidak mengubah bukti;
  LK yang mengubahnya.
- Lock state hasil parse hanya dicetak di jalur img_auth
  (`[SEC_POLICY] lock_state`, brutal12 §2); bit auth ditentukan
  sboot dari basic-config compiled-in `+4=0x11` → sboot selalu
  1 → policy byte `+0x16=0x03` → img_auth=1 untuk indeks 0–14
  termasuk default (lk/sspm/mcupm/tee_a/b jatuh default).
  Sec-type DA dari field `+0=0x11` yang sama. Jadi:
  **seccfg state berapa pun — 1/2/3/4/korup — tidak mengubah
  sboot, img_auth, atau verify DA preloader build acuan.**
  Dump seccfg tidak bisa membuktikan unit "sboot mati/auth
  longgar"; klaim itu harus dari binary preloader/efuse,
  bukan partisi ini. (Pengecualian penulis tak langsung
  brutal12 §7 tetap.)
- Di LK, lock state memang menggerbangi dispatcher fastboot
  dan AVB unlocked (`0x5bfb0` dugaan brutal18, pemanggil getter
  `0x5bfc2` terkonfirmasi scan sesi ini) — pengaruh lock ada
  di LK, bukan preloader. dm-verity `+0x10` dikonsumsi jalur
  AVB LK (`0x21b70` get, `0x21bfc` set, pemanggil `0x62874`
  dst), bukan preloader terpetakan.

## 5. Apa yang dump tercapai bisa / tidak bisa buktikan

| Bacaan dump (+oracle pendamping) | Membuktikan | Tidak membuktikan |
|---|---|---|
| Major sah, state 3, bak nol | LK akan membaca unlocked; dispatcher need-unlock terbuka sesi ini; konsisten `lks=0` | Cara unlock (auth resmi/tool/DA), sboot/img_auth, isi slot lain |
| Major sah, state 1 | Locked kini menurut LK | Pernah/tidak pernah unlocked; asli vs hasil heal/default (§3) tanpa log pembanding |
| Major sah, state 2 | Transisi `flashing lock` dari 1 pernah menulis (atau penulis setara) | Pernah unlocked; siapa yang menjalankan |
| Major sah, state 4 | Lock dari state ≠1 pernah menulis / penulis non-standar | Korup — justru struct sah; bukan vonis kerusakan |
| Major invalid, bak sah | Restore tertunda; preloader membaca locked-default, LK akan me-restore state bak | State "sekarang" tunggal — dua parser beda jawaban sampai getter LK jalan |
| Keduanya invalid/nol | Getter LK berikutnya menulis default state 1; preloader locked | Penyebab (erase/format/tertulis nol/korup) — semua menyatu sesudah heal |
| Bak sah + major sah beda state | Transaksi setter terputus atau bak sisa; major yang menang di LK | Urutan waktu pasti tanpa log |
| Nonzero di luar `+0x78` | Ada penulis di luar parser terpetakan / sisa image asing | Efek ke lock/auth — nol konsumen terpetakan |
| `+0x10` dm-verity ≠0 | Field yang dibaca AVB LK bernilai itu | Verity benar-benar ditegakkan kernel/userspace (di luar bahan) |
| Selisih log preloader (brutal37) vs dump | Heal/restore/perubahan antar boot/tahap | Pelaku perubahan (DA/tool/sesi lain tak tercatat, brutal37 §4) |

Urutan baca aman tetap brutal27 §7 + brutal37 §5: log dulu
(`dump_pllk_log`, expdb) sebagai bacaan pra-heal, lalu
`oem lks`/getvar, lalu dump seccfg; sadari lks/getvar sendiri
memicu init-heal, jadi dump sesudahnya adalah pasca-heal —
urutan itu tidak bisa dibalik dari fastboot karena getter boot
sudah jalan lebih dulu. Dump lokal saja, jangan sebar isi;
hash + field §1 cukup untuk vonis.

## 6. Pengecualian eksplisit

(a) Konsumen seccfg di luar `+0x78`/keluarga string NV
`0xca292` dst tidak dipetakan sesi ini; vonis "sisa tak
dikonsumsi" = parser LK `0x6e010–0x6e614` + preloader brutal12.
(b) Identitas transformasi hash `0x6e268` dan flag pengendalinya
tidak ditutup; hash sah dinilai via parser/log.
(c) Semantik nama resmi state 2/4 di luar transisi kode tidak
ada di bahan; jangan labeli "relocked permanen" dsb.
(d) LK/preloader slot/build lain bisa beda layout/transisi;
ini slot B acuan. (e) Isi seccfg unit brick dan apakah LK-nya
tercapai tidak diketahui offline. (f) Sboot/img_auth LK sendiri
(tabel policy LK string `0x8e965` dst) tidak dibedah sesi ini;
vonis sboot §4 adalah preloader acuan brutal12.

**Vonis akhir brutal38: seccfg 8 MiB adalah dua struct 0x3C
(major +0, bak +0x3C; lock `+0x0C`, dm-verity `+0x10`, magic+
hash saja yang divalidasi) dan sisanya tak diparse; sboot/
img_auth tidak tinggal di sini (compiled-in preloader, auth
tetap hidup di semua state). State 3 unlocked, 1 locked/default,
2 lock-dari-1, 4 lock-dari-non-1 atau wrapper belum init —
bukan kode korup. Preloader membaca major saja tanpa menulis;
LK me-restore dari bak atau menulis default state 1 pada getter
pertama, yang jalan sebelum fastboot — jadi dump seccfg
membuktikan state pasca-heal + jejak transaksi bak, dan hanya
selisihnya terhadap log preloader/expdb (brutal37) yang bisa
membuktikan korup/restore yang sudah terhapus parsernya.**
