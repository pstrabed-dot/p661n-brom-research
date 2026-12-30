# Brutal52 — daun ROM-info DA2 `0x1778`: return 0 hanya bila marker+customer ketemu dalam urutan jendela yang benar (P661N MT6833)

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/kirim/beli/login, unit brick anonim.
Bahan `MT6833_2.bin` 771.152 B sha256 dihitung ulang run
ini `fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`
(DA2 file `0x553F4`, len 421.980, region sha256
`484627c1494f98398db156f990f79f83817ea41990aa60c3aa9d9552a753fbb0`)
dan `MT6833_1.bin` 765.552 B sha256
`3d3b463eba3a01d7e97d674c9c5ba25aeebc0331d0d5e65db2a42e4d9e23ad91`
(DA2 file `0x550D4`, len 417.180, region sha256
`aa6128969bde135ca7745e854cd5fcb63c76d3cf26e42b583bfb0cdbe04dbc18`).
Offset = offset region DA2 2024, VA `0x40000000+offset`,
kecuali disebut 2023. Disassembly Capstone Thumb sendiri
run ini. Acuan brutal51 (HACC digerbang return ROM ini),
brutal49 §5.1 (sketsa awal — dikoreksi/diperinci di sini).
Fakta = kode; inferensi ditandai.

**VONIS: ROM-info adalah gerbang keterjangkauan HACC
yang asimetris urutan-jendela, bukan sekadar "marker +
customer ada di partisi".** (1) Return 0 persis bila:
partisi `preloader` ketemu + tipe dikenal, semua baca
jendela sampai titik sukses berhasil, marker
`AND_ROMINFO_v` ketemu di salah satu dari maks 54
jendela `0x3000` B, **dan** customer `MMM\x01` tipe-8
ketemu di jendela marker itu sendiri atau jendela
sebelumnya. Customer yang hanya ada di jendela
**sesudah** marker tidak pernah dicari: marker ketemu
+ customer belum ketemu + absen di jendela marker =
return `0xC0020002` seketika, scan berhenti. (2)
`0xC0020001` = baca storage gagal di jendela mana pun
(seketika) **atau** 54 jendela habis tanpa marker —
termasuk bila customer sudah ketemu duluan. Error lain
diteruskan apa adanya dari search-offset (lookup gagal,
tipe tak dikenal `0xC0020003`). (3) Versi ROM tidak
menggerbang return: pola 13 B tidak memeriksa digit
versi, `u16+0x12==2` hanya menggerbang salinan ekstra
ke struct HACC `0x40072450` — return 0 non-v2 berarti
HACC jalan dengan input nol/stale. (4) sdl/sboot:
default asimetris (sdl 0, sboot `0x22`→efuse bit1
`0x11C10060`), di jalur init hanya di-log lalu dibuang;
fallback efuse sboot hidup pasca-init justru bila ROM
gagal. (5) Taint init: isi partisi `preloader` +
keadaan storage; host nol knop langsung. Varian RAM
`0x19E4` (isi preloader dari host, pasca-init) logika
marker sama, return beda — jangan dicampur. (6)
2023/2024 logika+konstanta sama (geser `−0x3C`);
generasi DA tidak mengubah gerbang ini, beda dengan
DA-version brutal49. Bukan jalur baru: ini label
keterjangkauan poll HACC brutal51.

## 1. Search-offset `0x171C` + jendela baca

Pemanggil `0x1778` tepat dua (scan BL linear run ini):
platform `0x11780` dan re-init `0x8C5C`. Platform:
return 0 → `cbz` `0x11784` → HACC `0x11792`; nonzero →
log pool `0x11868` → HACC dilewati, custom+DA-version
tetap jalan. Re-init `0x8C4C`: nonzero diteruskan,
HACC hanya bila 0 (brutal51 §1).

`0x171C(out_offset64, part_info)`:

- `0x1720` pool `0x176C` → `"preloader"` `0x4BAEA`,
  `0x1724` bl `0x1BD0` (lookup partisi via `0x74B4`,
  log nama/tipe/base `+0x48`/size `+0x50`); return
  nonzero diteruskan apa adanya (`0x1728`).
- Byte tipe `[part_info+0]` (`0x172A`): `1` → offset
  `0x800`; `0x30` → `0x1000` (label UFS brutal49);
  `0x12–0x14` atau `0x16` → `[0x4006EE00+8]` (pool
  `0x1770`; nama field tidak ada di binary); `0x11` →
  `0x20000`; selain itu return `0xC0020003` (pool
  `0x1774`). Offset 64-bit di stack `sp+0x28`.
- Kegagalan di sini = return `0x1778` langsung
  (`0x179A–A2`), sebelum memset/flag disentuh.

Loop utama `0x1778`: memset global ROM `0x400724CC`
`0x2BC` B nol (`0x17A6–B8`), flag `0x40069194`
(rom_found) dan `0x40069199` (cust_found) = 0,
countdown `r5=0x36` (54). Per jendela: memset buffer
`0x4006EEE4` `0x3000` nol, baca `0x1C4C(offset64,
0x3000, buffer, part_info)` — `0x1C4C` menambah base
partisi `[part_info+0x48]` (64-bit) lalu `blx` ops
baca `[[0x40064D00]]` (`0x1C50–64`). Baca return
nonzero → return `0xC0020001` seketika (`0x1802–06`),
di jendela ke berapa pun, walau customer sudah
ketemu. Jendela berikutnya offset `+0x3000`
(`0x1948–56`), maks 54: rentang terbaca
`start .. start+0xA2000`, tanpa overlap — marker/
customer yang terbelah persis di batas `0x3000`
tidak ketemu di jendela mana pun (memmem per
jendela saja, fakta urutan). Panjang baca selalu
`0x3000` walau sisa partisi lebih kecil; ops baca
yang menentukan error (semantik ops tidak dibedah
run ini).

## 2. Marker `AND_ROMINFO_v` + struct

Memmem `0x14F0(buffer, 0x3000, "AND_ROMINFO_v", 13,
&found)` (`0x1808–16`; pola pool `0x19A4` → string
`0x4BB1D`, tepat 13 B, digit versi sesudah `v` tidak
masuk pola). `0x14F0` sendiri return `0xC0020001`
bila tak ketemu (pool `0x1524`) — di `0x1778` nilai
itu hanya berarti "lanjut jendela", bukan return
akhir kecuali jendela habis (§4).

Ketemu (`0x1820`): salin `0x2BC` B dari titik temu ke
`0x400724CC` **tanpa cek `found+0x2BC` masih di dalam
jendela** — marker di ekor jendela membaca melewati
buffer ke global sesudahnya (`0x40071EE4+`, fakta
urutan; isi di sana keadaan runtime, bukan storage).
Field diterbitkan: `+0xE4`→global sdl-raw
`0x40064BC0`, `+0xE8`→sboot-raw `0x40064BD0`, byte
`+0xF4`→`0x40064BB0` (`0x1836–50`). Bila `u16+0x12==2`
(`0x1852–56`): salin `0x78` B dari titik temu ke
struct ver-2 `0x40072450` dan timpa tiga global tadi
dari `+0x48/+0x4C/+0x50` (`0x1868–84`). Bila bukan 2:
`0x40072450` **tidak** di-nol di fungsi ini — nol BSS
pada boot pertama, stale ver-2 lama pada re-init
sesudah sukses ver-2 sebelumnya. HACC membaca
`0x40072450+0x68` (brutal51 §1.1), jadi return 0
non-v2 = HACC tetap jalan, inputnya nol/stale,
bukan 16 B ROM kini.

## 3. Customer `MMM\x01` — `0x1528(0)`

Pola 4 B persis `4D 4D 4D 01` (`"MMM\x01"`, pool
`0x15A8` → `0x4BA89`), disalin ke stack, dicari di
buffer jendela kini saja (`0x4006EEE4..0x40071EE4`):
memmem berulang, tiap kandidat wajib `u16+6==8`
(`0x155C–60`), kandidat salah tipe dilewati `+4` B
(`0x158E–92`). Ketemu tipe-8 + arg 0: salin `0x30` B
ke `0x40072788` tanpa cek ekor jendela, return 0;
nama customer di-log dari `0x40072794` (`+0xC`,
`[%s][ROM] customer name = %s` `0x4BB40`). Tak
ketemu: return `0xC0020001` dari memmem (atau
`0xC0020036` pool `0x15A0` bila cursor sudah di luar
buffer saat masuk — tidak terjadi dari `0x1778`);
arg selain 0/1 → `0xC0020037`. Konsumen customer
pasca-init membaca `0x40072788` (pool `0x4913C` di
blok HACC, brutal51 §2 `A060`).

Urutan pencarian per jendela adalah inti gerbang
(state `r4`=cust_found lokal, `sb`=marker-di-jendela-ini):

| Jendela | Marker | Customer | Akibat |
|---|---|---|---|
| cust belum | tidak | dicari, ketemu | `r4=1`, flag `69199=1`, lanjut jendela berikut |
| cust belum | tidak | dicari, absen | lanjut jendela berikut |
| cust belum | **ya** | dicari di jendela ini: ketemu | sukses → §5, return 0 |
| cust belum | **ya** | dicari di jendela ini: absen | **return `0xC0020002` seketika** (`0x18E4–E6`→`0x1972`), jendela berikut tidak dibaca |
| cust sudah | tidak | tidak dicari lagi | lanjut jendela berikut |
| cust sudah | ya | tidak dicari lagi | sukses → §5, return 0 |

Jadi syarat return 0 persis: marker ketemu di
jendela `k≤54`, customer tipe-8 ketemu di jendela
`≤k`, semua baca jendela `1..k` sukses. Customer di
jendela `>k` = `0xC0020002` walau fisiknya ada di
partisi dalam rentang scan. Koreksi kesan brutal49
§5.1/51: "`0xC0020002` bila customer absen" hanya
benar dengan urutan ini; customer absen total +
marker absen total = `0xC0020001`, bukan 02.

Efek samping per return: `0xC0020002` meninggalkan
`0x400724CC`+global sdl/sboot terisi tapi flag
rom_found `69194` tetap 0 (hanya diset di jalur
sukses `0x18B6–BA`); `0xC0020001` kehabisan jendela
bisa meninggalkan flag cust_found `69199=1` +
customer global terisi. Getter §5 membaca flag,
bukan isi struct — state setengah ini tidak
menghidupkan sdl/sboot ROM.

## 4. Matriks return persis

| Return | Syarat persis | Offset bukti |
|---|---|---|
| lookup error (apa adanya) | partisi `preloader` tak ketemu di tabel partisi | `0x1724–28`, `0x179A–A2` |
| `0xC0020003` | byte tipe ∉ {1, 0x11, 0x12–14, 0x16, 0x30} | `0x1758–68` |
| `0xC0020001` | baca `0x3000` gagal di jendela mana pun sebelum sukses | `0x17FE–1806` |
| `0xC0020001` | 54 jendela habis, marker tak pernah ketemu (customer ketemu/tidak) | `0x1954–5E`→`0x18E0–E2`→`0x1804` |
| `0xC0020002` | marker ketemu, customer belum+absen di jendela marker | `0x1972` |
| `0` | marker jendela k + customer jendela ≤k + baca 1..k sukses; lalu getter §5 (selalu 0) | `0x18E8–193C` |

Tidak ada return lain dari jalur ini: getter
sdl/sboot selalu 0 (§5), log tidak mengubah return
(sink macet + level ≤1/≤2 = hang kelas brutal48 §5,
di banyak titik `0x17BE–196C`). Platform menelan
semua nonzero sama rata (HACC lewat); pembeda
01/02/03 hanya log: `search_offset`/`read_len`
level ≤1, `rom_info_found/cust_name_found` level
≤1, `customer name` level ≤2, `rom_info_ver`
level ≤2.

## 5. sdl/sboot + fallback efuse

Getter mentah: `0x15F0` sdl — flag `69194==0` →
`*out=0`; flag 1 → `*out=[0x40064BC0]`. `0x1644`
sboot — flag 0 → `*out=0x22`; flag 1 →
`*out=[0x40064BD0]`. Keduanya selalu return 0.
Asimetri ini fakta: ROM gagal = sdl 0, sboot
`0x22`. (Koreksi brutal49 §5.1 yang menyatukan
"default `0x22`".)

Pemeta `0x1608` (sdl) / `0x1660` (sboot), bentuk
sama: nilai `0x11`→1, `0x22`→`0x49658()`, `0`→0,
nilai lain nonzero → `*out` **tidak ditulis**
(return tetap 0; di `0x1778` out stack ter-nol
`0x1798`, jadi terbaca 0; pemanggil lain wajib
menyiapkan out-nya — `0x4A7BC` melakukannya).
`0x49658`: satu load `[0x11C10060]`, `ubfx` bit1
(`0x49658–60`, pool `0x49664`), return 0/1, nol
error. Nama register resmi tidak ada di binary;
"efuse" inferensi keluarga `0x11C10xxx` brutal49/51.

Di `0x1778` jalur sukses: keempat getter dipanggil
berurutan (`0x18EA/1904/191E/1936`), hasil hanya
di-log (`sdl(ROM_INFO)/sboot(ROM_INFO)/sdl/sboot`
`0x4BB9C/BB2/CA/D6`) lalu dibuang — flag sudah 1,
jadi fallback default tidak terpakai di sini.
Konsumen hidup sesudahnya (scan BL + pool run ini):
sboot-peta `0x1660` dipanggil `0x4A7C8` di fungsi
`0x4A7BC` pasca-init — di sanalah ROM-gagal →
`0x22` → bit1 efuse menentukan nilai; sdl-peta
`0x1608` nol pemanggil di luar `0x1778`, global
sdl-raw `0x40064BC0` nol pool-ref di luar blok ini.
Byte `+0xF4/+0x50`→`0x40064BB0` punya satu
pool-ref luar `0x45CA4` (tidak diaudit run ini).

## 6. Taint storage/host + varian RAM

| Sumber | Masuk ke `0x1778` init? | Bukti |
|---|---|---|
| Isi partisi `preloader` (marker/customer/field) | **Ya, penentu** | baca `0x1C4C` per jendela, §1–3 |
| Tabel partisi + tipe + base `+0x48` | **Ya** | lookup `0x1BD0`, tipe memilih start offset |
| Keadaan storage-init/ops baca | **Ya** | baca gagal = `0xC0020001`; keterjangkauan sesudah storage-init (brutal48) |
| Host env/boot-arg/runtime/project | **Tidak langsung** | nol baca global host di `0x1778/171C/1528/14F0`; argumen nol |
| Log level warisan host | Hanya log | getter `0x3D5C`; sink macet bisa hang, return tak berubah |
| Efuse `0x11C10060` bit1 | Hanya nilai sboot/sdl terpetakan | `0x49658`; tidak menggerbang return 0/01/02 |
| Isi lama global (re-init) | **Ya, struct ver-2/customer** | `0x40072450/72788` tidak di-nol; flag+`724CC` di-nol tiap panggilan |

Host yang pernah menulis partisi `preloader` di sesi
lain tentu menentukan isi itu (inferensi lapisan,
bukan knop sesi pra-SLA ini). Varian RAM `0x19E4`
beda kelas: pemanggil tunggal `0x8F34`, argumen
pointer+panjang isi preloader di RAM (handler
pasca-init, log `[RAM] customer name`), scan
`0x3000`×54 dari buffer host, tiga varian customer
(`u16+6` 0→salin `0x38` ke `0x4006EDA8`, 2→`0x14`
ke `0x40072340`, 8 via `0x1528(1)`→`0x40072394`),
return `0xC0020002` bila customer-8 absen apa pun
markernya, selain itu status marker (`0`/
`0xC0020001`) — taint host penuh, tetapi permukaan
pasca-dispatcher, bukan gerbang init/HACC.

Kaitan gerbang: ROM 0 → HACC poll brutal51 (hang-
atau-sukses) → custom → DA-version brutal49
(popcount efuse `0x11C1082C`, nol baca state ROM).
ROM nonzero → HACC lewat, DA-version tetap gerbang
keras. Jadi partisi preloader rusak/absen-marker
justru menghilangkan risiko hang HACC, tanpa
melonggarkan anti-rollback sama sekali.

## 7. 2023 vs 2024

Padanan 2023: ROM `0x173C` (geser `−0x3C`),
search-offset `0x16E0`, customer `0x14EC`, memmem
`0x14B4`, getter/pemeta `0x1584/15B4/15CC/1608/1624`
(bentuk sama), efuse-bit `0x48E38` alamat+bit sama
`0x11C10060` bit1. Konstanta terbaca sama persis:
54 jendela, `0x3000`, `0x2BC`, start
`0x800/0x1000/0x20000`, tipe sama, error
`0xC0020001/02/03`, pola+string sama (string geser
`0x4B2E9/4B255`). **Generasi DA tidak mengubah
gerbang ROM-info** — sama seperti HACC brutal51,
beda dengan DA-version (popcount 2 vs 4 brutal49).
Pasangan tetap tidak bisa dicampur (brutal29).

## 8. Inventaris + pengecualian (99%)

Fakta run ini: pemanggil tepat dua, search-offset+
tipe+start, 54×`0x3000` tanpa overlap, pola marker
13 B tanpa digit versi, salinan `0x2BC/0x78/0x30`
tanpa cek ekor, urutan customer-vs-marker + matriks
return §4, flag/efek samping, getter+fallback
asimetris+efuse bit1, taint §6, varian RAM beda
kelas, diff generasi §7.

Pengecualian eksplisit:

- Nol uji perangkat: isi partisi `preloader`, tipe/
  base partisi, nilai efuse unit anonim tidak dibaca
  offline. Return di unit nyata tidak diklaim;
  matriks §4 bersyarat isi itu.
- Nama resmi field struct ROM (`+0xE4/E8/F4`,
  `+0x48/4C/50`), byte tipe partisi, global
  `0x4006EE00+8`, register `0x11C10060` inferensi
  dari string `sdl/sboot` + pola akses; fakta =
  offset, nilai, urutan. Semantik ops baca storage
  `[[0x40064D00]]` dan lookup `0x74B4` tidak dibedah
  run ini (return-nya diteruskan apa adanya).
- Konsumen `0x40064BB0` (`0x45CA4`), fungsi
  `0x4A7BC` sboot, dan handler RAM `0x8F34`
  dipetakan permukaan saja.
- Scan BL/pool linear Capstone skipdata; struct-ops
  `blx` formal pengecualian sama brutal48/49/51.
  Klaim pemanggil tepat dua = scan itu + platform/
  re-init dibaca utuh.
- Build DA unit bisa beda dari acuan `fd05df0a…` /
  `3d3b463e…`; offset milik dua build ini.

**Vonis akhir brutal52: daun ROM-info `0x1778`
return 0 persis bila partisi `preloader`+tipe sah,
baca jendela `1..k` (maks 54×`0x3000` dari start
tipe: UFS `0x1000`) sukses, marker `AND_ROMINFO_v`
ketemu di jendela k, dan customer `MMM\x01` tipe-8
ketemu di jendela ≤k. Baca gagal/marker absen 54
jendela = `0xC0020001`; marker ketemu tapi customer
absen di jendelanya (walau ada sesudahnya) =
`0xC0020002` seketika; lookup/tipe gagal diteruskan
(`0xC0020003` tipe). Versi non-2 tetap return 0
dengan input HACC nol/stale. sdl default 0, sboot
default `0x22`→efuse bit1 `0x11C10060`, di init
hanya log. Taint = isi partisi+storage, host nol
langsung (varian RAM host-tainted itu pasca-init).
ROM nonzero menghilangkan hang HACC brutal51 tapi
tidak menyentuh DA-version brutal49; 2023/2024
identik di gerbang ini.**
