# Brutal40 — DA1 init platform/storage: hang-gates sisa p(sesi) (P661N MT6833)

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/kirim/beli/login, unit brick anonim.
Binary `MT6833_2.bin` 771.152 B sha256 dihitung ulang run ini
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`.
DA1 file `0x39DC`, VA `0x200000`, len `0x51A18`. Acuan dibaca:
brutal31 (transport/WDT), brutal27 (dispatcher/latch),
brutal20 (konsumen hw_init). Semua offset VA DA1, disassembly
Capstone sendiri run ini. Fakta = dibaca dari kode run ini;
inferensi ditandai eksplisit.

**VONIS: sisa p(sesi) dari init platform/storage kecil dan
hampir seluruhnya satu gerbang: init UFS di `platform_init`,
yang berjalan SESUDAH WDT dimatikan sehingga gagalnya hang
permanen per sesi (power-cycle = sesi baru).** (1) Urutan
persis main sesudah hw_init: timer init+kalibrasi → PMIC
init (hanya boot-arg `+8`==0) → EMI release (hanya bit1
`+8`=0) → `platform_init 0x209E44` → registry → notify SYNC
→ dispatcher; return semua tahap init diabaikan main, tidak
ada cabang error (§1). (2) Di platform_init, lima ops
platform adalah stub `bx lr` kosong, reset-key hanya tulis
PMIC return-diabaikan, deteksi storage satu baca strap
MMIO, dan satu-satunya kerja HW nyata adalah init
UFS/eMMC + get-info yang return-nya diabaikan (§2).
(3) Strap tak dikenal (`0x40000`/`0x60000`) dan init
storage gagal sama-sama jatuh ke assert-hang `0x209F86`
→ loop `0x209FA4` permanen; strap unit ini UFS dan log
sesi DA unit brick anonim 14 Des mencatat UFS 128 GB
terbaca sesudah DA1 sync, jadi deteksi+init storage di
keadaan brick bukan hipotesis murni (§3, inferensi
terbatas build/tool). (4) `ufs_provision` runtime `+0x34`
tidak punya konsumen di platform_init maupun DA1/DA2
(brutal20 terkonfirmasi ulang untuk jalur ini); nilai
env berapa pun tidak mengubah init storage, provision
nyata hanya storage-ctrl 13 pasca-SLA DA2 (§4).
(5) **Koreksi brutal27 §4**: dram_size bukan selalu 0 di
dispatcher — bila bit1 boot-arg `+8` set (arg preloader
`{…,1,3}`), platform_init sendiri mengisi dram_size stub
4 GiB dan flag `+0x18`=1 tanpa init_dram; init_dram tetap
bukan syarat dan tetap risiko latch (§5). Usulan panel:
p(platform/storage lolos | sync/env/hw lolos) **0,98
[0,94–0,995]** per sesi, sisa untuk link-init UFS daun
yang belum diaudit dan beda build; angka keseluruhan
tidak digeser laporan ini.

## 1. Urutan main sesudah hw_init (fakta)

Main `0x201700`, sesudah sync `0x203758` → env `0x203438`
→ hw_init `0x203560` (brutal31 §2), semua di bawah WDT
warisan preloader ±10 dtk sampai platform_init:

1. Timer ops `0x238ED8`: `[+0]=0x20A494` init GPT
   `0x10008040/44` (`0x20A400`), `[+0xC]=0x20A4AC`
   kalibrasi delay 100 (`0x2017FA–802`). Return kalibrasi
   hanya dilog (`cmp #1`). Tidak ada poll tak berujung di
   permukaan ini; daun delay `0x20A38C` tidak diaudit.
2. PMIC init ops `0x238EE8[0]=0x213368` **hanya bila
   boot-arg `[0x271310+8]==0`** (`0x201822–82A`). Isinya
   tulis `0x1020D00C` lalu cek `0x214264`; gagal →
   assert print + hang loop `0x21339A` (`0x213384–39A`).
   Di jalur preloader arg nonzero → dilewati. Hang ini
   masih di bawah WDT → reset ke preloader, bukan
   permanen (syarat rstmode brutal31 §2.3).
3. EMI release ops `0x238F70[+4]=0x233E44→0x230290`
   **hanya bila bit1 `+8`=0** (`0x201846–850`, `lsl #30;
   bmi` lewati). Isi: rangkaian cek EMI `0x22FD20/3C`,
   `0x22FB7C`, retry terbatas 3× `0x22FB8C`
   (`0x2302B0–C0`), return diabaikan main. Arg preloader
   bit1 set → dilewati; DRAM sudah di-init preloader
   (DA1 sendiri jalan di DRAM `0x200000`).
4. `platform_init 0x209E44` tanpa syarat (`0x20186E`),
   return diabaikan (memang void; gagal di dalamnya =
   hang §2, bukan return error).
5. Registry `0x20A018` (`0x201880`): alloc node gagal →
   assert hang (brutal27 §2), WDT sudah mati → permanen.
   Heap `0xF000` B; hw_init charger leak bisa mengurasnya
   (brutal20) — itu satu-satunya jalan host meracuni
   registry, dihindari count/param wajar.
6. Notify SYNC framed `0x2037BC` (`0x2018A0`) lalu
   dispatcher `0x2031FC` (`0x2018B2`). Notify ini bukti
   host-visible bahwa platform/storage+registry lolos;
   tidak datangnya notify + tidak ada reset WDT =
   hang platform_init/storage persis.

Tidak ada tahap "dram init" terpisah di main: `0x209DD4`
pra-sync hanya probe charger (`0x214860`, `0x2352C0`,
`0x210AF8`, `0x234DBC`, power ops `+0x20=0x2164FC`, semua
return diabaikan) + set dram base `[0x271140+0x20]=
0x40000000`, size dinolkan (`0x209E1E–26`).

## 2. platform_init `0x209E44` baris demi baris (fakta)

1. **WDT mati langkah pertama**: power ops
   `0x238F44[+0x1C]=0x216428` (`0x209E48–4E`, brutal17).
   Semua sesudah ini tanpa penyelamatan WDT.
2. Ops platform `0x238EB0` `+4/+8/+0xC/+0x10/+0x18`
   (`0x209E50–62`) = `0x216444/48/4A/4C/4C`, kelimanya
   stub `bx lr`. Nol kerja HW, nol hang.
3. Reset-key: power ops `+0x10=0x216450` arg runtime
   `+0x24` (default `0x68`) (`0x209E72–78`): tulis PMIC
   `0x212550` sampai 3 register, return diabaikan.
   Daun I2C/PMIC tidak diaudit; PMIC yang sama sudah
   hidup sejak preloader (inferensi).
4. Runtime packet ditimpa: `+0x10=+0x14=0x8000`,
   `+0x1C=0` (`0x209E8A–94`), apa pun isi env.
5. **Deteksi storage satu baca strap**: `r4=[0x100056F0]`
   (`0x209E88–96`, literal tunggal `0x209FC0` di DA1,
   scan run ini), `r0=r4 & 0x60000` (`0x209EAA`):
   - `0` → **UFS**: ops `0x238FAC`, init `[+0]=0x20895C`
     (`0x209EB0–B4`).
   - `0x20000` → **eMMC**: ops `0x238FCC`, init
     `[+0]=0x20A758` arg 0 (`0x209EEA–F6`).
   - `0x40000`/`0x60000` → langsung assert-hang §2.7.
   Tidak ada fallback coba-jenis-lain, tidak ada baca
   GPT/partisi/isi storage di deteksi ini.
6. Init sukses (return 0) → get-info ops `[+4]`
   (UFS `0x208C60` ke `0x2711E0`, lalu `[0x2711E0]=0x30`
   ditimpa `0x209EC6–D0`; eMMC `0x20A9E8` ke `0x271174`),
   **return get-info diabaikan** kedua cabang. Init
   gagal (return nonzero) → assert-hang §2.7, tanpa
   retry, tanpa status ke host.
7. Assert-hang `0x209F86`: log `"all storage init fail"`
   (`0x24100C`), assert `0x2095E4` file `cmd_bootstrap1.c`
   (`0x241024`) baris `0x88`, lalu `b 0x209FA4` loop diri
   permanen. Host hanya melihat notify SYNC tidak datang
   dan USB diam; pemulihan power-cycle/reset eksternal.
8. Dram stub §5, lalu return (`0x209FA6–A8`).

Isi init UFS `0x20895C`: `0x207940` + `0x206B90`
(link/controller init; gagal → return `0xC0040060`
`0x208984–98`), registrasi blkdev `0x209104` (type 3,
blksz `0x1000`; return praktis selalu 0, list-walk
`0x20910A–14` bisa loop hanya bila list korup — list
BSS segar crt0, inferensi aman), lalu `0x2088B8`
(cek LU 1–3 via `0x20879C`) yang **return-nya hanya
dilog, tidak menggagalkan init** (`0x2089E2–F6`).
Isi init eMMC `0x20A758`: `0x20B114` → `0x20D898` →
registrasi type 1 blksz `0x200` → tail `0x20ACA0`;
gagal tahap mana pun return nonzero → hang §2.7.
Daun driver (timeout poll UFS `0x206B90` ke bawah,
tuning eMMC) tidak diaudit run ini — pengecualian §7.

## 3. Storage detect/init di keadaan brick

Fakta kode: deteksi hanya strap HW, init hanya
controller/link + registrasi + get-info; tidak ada
validasi isi (GPT, preloader, MCUPM, vbmeta) di jalur
platform_init. Brick software (partisi korup, boot
gagal) tidak mengubah strap dan tidak dibaca tahap ini.
Yang bisa menggagalkan hanya keadaan HW/link: storage
mati, rail/clock, link UFS tidak naik, atau sisa state
sesi sebelumnya yang tidak ter-reset power-cycle.

Bukti perangkat yang sudah ada (bukan run ini): log PC
14 Des sesi DA unit brick anonim via preloader `0x2000`
mencatat DA1 sync lalu UFS 128 GB terbaca dan tahap
storage lolos; sesi HP sehat pola sama. Inferensi:
strap unit = jalur UFS (`&0x60000==0`) dan init UFS
pernah lolos di keadaan brick unit itu. Batas inferensi:
tool/build DA sesi itu tidak terbukti identik
`fd05df0a…`, dan "UFS terbaca" bisa berasal dari
get-info sesudah init maupun tahap tool sendiri;
tetap, tidak ada bukti init storage pernah hang di unit
brick, dan mekanismenya tidak menyentuh isi korup.

Konsekuensi sesi: kegagalan storage = hang permanen
per sesi tapi **bisa diulang sesi baru sesudah
power-cycle**; tidak melatch apa pun lintas sesi (BSS
crt0 segar). Jadi p(storage) per percobaan dan
p(storage) eventual beda: transient link-fail tertutup
retry power-cycle, HW mati tidak.

## 4. ufs_provision: konsumen tidak ada (fakta + batas)

Writer: env `0x203438` byte host `&3` → runtime `+0x34`
(`0x2713C0+0x34`), sesudah status 0 dikirim (brutal31
§2.2). Run ini: platform_init membaca runtime hanya
`+0x24` (reset-key) dan menulis `+0x10/+0x14/+0x1C`;
literal `0x2713C0` di DA1 23 site (scan run ini) —
brutal20 sudah memeriksa akses offset semua site itu:
pembaca `+0x34` nol di DA1 dan DA2, selain log env dan
copy boot-arg `0x38` ke DA2. Provision nyata = hba
`+0x10C` force + flag `+0x108`, hanya disetel
storage-ctrl kode 13 (`0x208E90`), yang di DA1 tidak
punya caller host terdaftar dan di DA2 hanya handler
pasca-SLA `set_ufs_config` (brutal20). Flag `+0x108`
BSS nol sesi segar → force DA1 = 0 apa pun env.

Vonis: nilai ufs_provision env (0–3, termasuk sampah
short-read) **tidak memengaruhi** deteksi/init storage,
tidak memaksa provision, bukan hang-gate, bukan
primitif. Sesi minimal tetap kirim 0 (brutal31 §8)
karena tidak ada gunanya nilai lain. Batas: struct-
escape/`blx` ops belum tertutup formal (brutal20
pengecualian 1); keyakinan sedang-tinggi, bukan mutlak.

## 5. Dram: tiga hal berbeda, koreksi brutal27

1. **Base** `0x40000000` disetel `0x209DD4` pra-sync,
   size 0. Bukan init HW.
2. **EMI release** `0x230290` hanya bit1 boot-arg `+8`=0
   (§1.3), return diabaikan, retry internal terbatas.
   Jalur preloader bit1 set → dilewati karena preloader
   sudah init DRAM (DA1 jalan di DRAM).
3. **dram_size stub di platform_init**: bila bit1 `+8`
   set (`0x209F32–38` `lsl #30; bmi`), struct
   `[0x271140+0x18]=1`, EMI ops `+8=0x233E64` arg
   (base, `&size`) menulis u64 `{0,1}` = **size 4 GiB**
   (`0x209F48–58` → `0x233E48–6C`), berapa pun RAM fisik.
   Bila bit1 mati, size tetap 0 dan `+0x18` tetap 0.

**KOREKSI brutal27 §4 / brutal31 §8.6**: "dram_size=0
sejak dispatcher, satu-satunya penulis init_dram" hanya
benar bila bit1 boot-arg mati. Pada arg preloader
`{…,1,3}` yang ledger pakai, dram_size sudah 4 GiB dan
flag dram `+0x18`=1 sebelum dispatcher, tanpa
init_dram. Akibat: (a) ram_test 0/0 tetap lolos dua
keadaan; (b) validasi ram_test nonzero memakai 4 GiB,
bukan 0 — range kecil nonzero tidak lagi ditolak
`0xC004000B` di jalur preloader, pattern destruktifnya
nyata (tetap jangan); (c) get_ram_info `0x4000C`
membaca size 4 GiB vs 0 = pembeda diagnostik bit1
boot-arg di donor; (d) boot-arg DA2 `+8` menyalin
struct dram termasuk size ini (brutal20). cmd_init_dram
host-blob tetap bukan syarat, gagalnya tetap melatch
(brutal27 §4) — jangan sisipkan.

Hang-gate dram: tidak ada di jalur preloader (stub
tanpa HW). Di jalur bit1 mati, EMI release daun
`0x22FBxx` tidak diaudit; hang di sana masih di bawah
WDT (sebelum platform_init) → reset, bukan permanen.

## 6. Peta hang-gates sisa p(sesi)

| Gerbang | Fase/WDT | Gagal = | Pemulihan |
|---|---|---|---|
| Timer init/kalibrasi | pra-platform, WDT hidup | daun delay tak diaudit | reset WDT (rstmode) |
| PMIC init (arg `+8`==0 saja) | pra-platform, WDT hidup | assert hang `0x21339A` | reset WDT |
| EMI release (bit1=0 saja) | pra-platform, WDT hidup | daun tak diaudit | reset WDT |
| Ops platform stub ×5 | platform, WDT mati | tidak bisa gagal (bx lr) | — |
| Reset-key PMIC tulis | platform, WDT mati | return diabaikan; daun I2C tak diaudit | power-cycle bila hang daun |
| Strap storage tak dikenal | platform, WDT mati | assert hang `0x209FA4` | power-cycle; strap tetap → selalu gagal |
| Init UFS/eMMC return nonzero | platform, WDT mati | assert hang `0x209FA4`, tanpa status | power-cycle + sesi baru |
| Get-info storage | platform, WDT mati | return diabaikan, tidak menggagalkan | — |
| Dram size stub | platform, WDT mati | tanpa HW, tidak bisa gagal | — |
| Registry alloc | pasca-platform, WDT mati | assert hang; hanya via heap terkuras hw_init | power-cycle; param wajar menutupnya |
| ufs_provision env | env | tidak dikonsumsi | — |

Syarat sesi tambahan dari laporan ini: tidak ada.
Host tidak bisa memengaruhi gerbang mana pun di tabel
selain heap registry (param charger leak) dan
reset-key runtime `+0x24` tidak disentuh env/hw_init
(default `0x68` tetap; setter `0x20004` baru ada di
dispatcher, sesudah platform_init). Notify SYNC
datang = semua gerbang tabel lolos; tidak datang +
reset ±10 dtk = gerbang pra-platform/host; tidak
datang + diam permanen = storage/registry.

Usulan masukan panel (penilaian, bukan ukur):
p(platform/storage lolos | sync/env/hw lolos, sesi
baru power-cycle) **0,98 [0,94–0,995]** — dasar: stub/
diabaikan/stub-dram mayoritas gerbang, strap+init UFS
pernah lolos di unit brick anonim, isi korup tidak
dibaca; sisa 2% untuk daun link-init UFS, reset-key
I2C, beda build. Retry power-cycle menaikkan eventual
di atas per-sesi bila gagalnya transient. Ini menutup
sisa "init platform/storage keadaan brick" brutal31
§9 sebagai kecil-terukur, bukan nol; penentu jalur B
tetap QMU gap/ROM dan g.

## 7. Pengecualian eksplisit (99%)

- Nol uji perangkat run ini; bukti UFS unit brick dari
  log 14 Des tool lain, build DA-nya tidak terverifikasi
  identik `fd05df0a…`.
- Daun tidak diaudit: UFS link init `0x206B90` ke bawah
  (timeout/poll), eMMC tuning, PMIC/I2C `0x212550`,
  timer delay `0x20A38C`, EMI release `0x22FBxx`.
  Klaim "tidak bisa gagal" hanya untuk stub/return-
  diabaikan di permukaan platform_init/main.
- Nilai boot-arg `+8` unit brick tidak dibaca offline;
  `{…,1,3}` dari ledger preloader. Bila beda, cabang
  PMIC/EMI/dram_size ikut beda persis §1/§5.
- ufs_provision mati = tidak ada pembaca langsung;
  struct-escape/`blx` belum tertutup formal.
- Scan literal linear; pemanggilan ops diresolusi dari
  tabel `0x238EB0/0x238F44/0x238FAC/0x238FCC/0x238F70`
  run ini, ops lain tidak.
- Build DA1 unit bisa beda dari acuan; offset/nilai
  milik build ini.

**Vonis akhir brutal40: init platform/storage DA1
bukan tembok sesi. Mayoritas gerbangnya stub, return-
diabaikan, atau stub tanpa HW; ufs_provision tidak
dikonsumsi; dram_size di jalur preloader sudah 4 GiB
dari platform_init sendiri (koreksi brutal27) sehingga
init_dram makin tidak perlu. Satu gerbang HW nyata
tersisa — init UFS sesudah WDT mati, gagalnya hang
permanen per sesi tanpa status — dan gerbang itu
pernah lolos di unit brick anonim serta tidak membaca
isi storage yang korup. Sisa p(sesi) sesudah laporan
ini praktis tinggal QMU dan g.**
