# Brutal49 — daun DA-version DA2 `0x48E48`: efuse anti-rollback, bukan storage/proinfo/host (P661N MT6833)

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/kirim/beli/login, unit brick anonim.
Bahan kontainer `MT6833_2.bin` 771.152 B sha256 dihitung
ulang run ini
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`
(DA2 file `0x553F4`, len 421.980, region sha256
`484627c1494f98398db156f990f79f83817ea41990aa60c3aa9d9552a753fbb0`)
dan `MT6833_1.bin` 765.552 B sha256
`3d3b463eba3a01d7e97d674c9c5ba25aeebc0331d0d5e65db2a42e4d9e23ad91`
(DA2 file `0x550D4`, len 417.180, region sha256
`aa6128969bde135ca7745e854cd5fcb63c76d3cf26e42b583bfb0cdbe04dbc18`).
Semua offset = offset region DA2, VA `0x40000000+offset`,
kecuali disebut 2023. Disassembly Capstone Thumb sendiri
run ini. Acuan brutal48 (gerbang keras `0x117FA`),
brutal29 (pasangan segenerasi), brutal4/5 (efuse handler
pasca-SLA, preloader self-blow — dikutip, tidak dibedah
ulang). Fakta = kode; inferensi ditandai.

**VONIS: gerbang keras brutal48 adalah anti-rollback
efuse murni, dan koreksi atas kesan brutal48: cabang
bypass-nya kode mati di kedua generasi.** (1) `0x48E48`
tidak membaca storage, proinfo, boot-arg, env, project,
atau state ROM/HACC/custom sama sekali; satu-satunya
input dunia nyata adalah **satu word efuse MMIO
`0x11C1082C`** (index 7), dan satu-satunya pembanding
adalah konstanta tertanam di image DA2 bertanda tangan:
2024 `{enable=1, index=7, da_ver=4}`, 2023
`{1, 7, 2}`. (2) Syarat lolos persis:
**popcount(word efuse) ≤ da_ver** — 2024 lolos pada
0–4 bit terbakar, gagal `0xC0020053` pada ≥5 bit;
2023 lolos 0–2, gagal ≥3. Posisi bit tidak penting,
hanya jumlahnya. (3) Karena itu generasi DA menentukan
nasib di jendela 3–4 bit: pasangan 2023 assert-hang
`0x1106A`, pasangan 2024 lewat; ≥5 bit keduanya mati,
≤2 keduanya lewat — dan pasangan tidak bisa dicampur
(hash DA2 tertanam di DA1, brutal29), jadi tidak ada
jalan "DA1 lama + DA2 baru". (4) Daun ROM/HACC/custom
sebelumnya memang gagal-ditelan di return, tetapi
HACC punya **poll MMIO tak berbatas** yang bisa hang
sebelum DA-version tercapai — tambahan peta hang
brutal48 §4. Custom init + custom public key selalu
return 0; log gagalnya kode mati. (5) Host tidak punya
knop apa pun atas verdict ini: taint host hanya log
level/channel warisan yang mengatur apakah baris log
`da_ver` tercetak (dan bisa hang di sink), bukan hasil
bandingnya. Ini label gerbang sesi, bukan jalur baru.

## 1. `0x48E48` baris demi baris (2024)

Pemanggil tunggal (scan BL linear run ini): platform
`0x117D6`. Return nonzero → log `"DA version is
invalid."` (pool `0x1187C` → string `0x52F25`, level
≤4) → assert `cmd_bootstrap2.c:0xA3` → self-loop
`0x117FA` (brutal48 §2.3, terverifikasi ulang).

1. Frame stack 0x10: `[sp]=0` (out word efuse),
   struct 12 B di `sp+4`.
2. `0x48E50` bl `0x4AA78(sp+4)` — getter versi.
   Isinya tiga instruksi efektif (`0x4AA78–86`):
   `stm r0,{1,7,4}; return 0`. Bukan baca HW/storage/
   global; konstanta compile-time. Return error
   `0xC0020039` hanya bila pointer null — di sini
   pointer stack, mustahil.
3. `0x48E56` `r4=[sp+4]` (=1); nol → log `"[%s]
   bypass da ver check."` (pool `0x48EB4` → `0x641DA`,
   r1=`"SBC"` pool `0x48EB0` → `0x63514`) → return 0.
   **Di build ini tidak pernah nol**: bypass kode mati,
   sama seperti cabang skip-security brutal48.
4. `0x48E6C` `r0=[sp+8]` (=7), `r1=sp`, bl `0x49628`
   — baca efuse by-index (§2). Return nonzero →
   diteruskan apa adanya ke platform (assert sama).
5. `0x48E76–82` popcount Kernighan atas `[sp]`
   (`r3 &= r3-1`, hitung iterasi) → `r4`.
6. Log level ≤2 (`0x48E84–94`): `"[SBC] da_ver =
   %d(%d)"` (pool `0x48EB8` → `0x641F5`), argumen
   `[sp+0xC]` (=4) dan popcount. Log ini **sebelum**
   banding: sink macet + level ≤2 = hang di dalam
   daun ini, verdict tidak pernah tercapai (kelas
   sink brutal48 §5).
7. `0x48E98–A2` banding unsigned: `[sp+0xC] < popcount`
   → return `0xC0020053` (pool `0x48EBC`); selain itu
   return 0. Persis `popcount ≤ 4` lolos.

Jalur error lain semuanya mati secara konstruksi:
getter null mustahil, index 7 ≤ 25 (§2), out-pointer
stack non-null. **Satu-satunya mode gagal hidup di
build 2024 adalah popcount ≥ 5** (selain hang sink
log / fault MMIO). Label "DA version Anti-Rollback
error" untuk `0xC0020053` dari log tool publik chip
lain (brutal-pl-exploit-web §2) — penamaan inferensi,
kode error-nya fakta.

## 2. `0x49628` — baca efuse by-index, read-only

`0x49628–48`: out-pointer null → `0xC0020039`;
`*out=0` dulu; index `>0x19` (25) → `0xC002004D`;
selain itu `r2 = tabel[index]` (pool `0x4964C` →
tabel VA `0x40065C60`, offset region `0x65C60`),
`*out = *r2` (satu `ldr [r2]` di `0x4963C`), return 0.
Tidak ada tulis MMIO, tidak ada blow, tidak ada
unlock/refresh sequence di daun ini — word dibaca apa
adanya dari register yang sudah ter-shadow HW
(inferensi semantik efuse; fakta = satu load).

Tabel 26 entri (dibaca run ini, identik 2023/2024):

| Index | Alamat |
|---|---|
| 0–7 | `0x11C10810,14,18,1C,20,24,28,2C` (langkah 4) |
| 8–17 | `0x11C10000` semua (dummy/placeholder) |
| 18–19 | `0x11C104C4, C8` |
| 20–25 | `0x11C10510,14,18,1C,20,24` |

Index 7 = `0x11C1082C`, word terakhir blok
`0x11C10810–2C`. Nama register resmi tidak ada di
binary (string `11c1082c` nol hit); "efuse DA-version/
anti-rollback" adalah inferensi dari popcount +
`da_ver` log + error anti-rollback di atas, keyakinan
tinggi tapi tetap inferensi nama.

Pemanggil kedua `0x49628` adalah `0x487D6` di fungsi
`0x48798`: jumlah popcount atas rentang index dari
tabel struct `0x40066ED0` (stride `0x1C`, field
`+8/+0xC`), digerbang global `0x4006EC1C` — pemakai
generik efuse-popcount pasca-init, bukan bagian
gerbang ini. Helper popcount terpisah `0x48788`
dipakai di sana; `0x48E48` meng-inline hitungannya
sendiri.

Siapa membakar bit index 7 tidak dijawab daun ini:
tidak ada penulis di jalur init DA2. Acuan lama:
preloader punya `EFUSE Self Blow` + `[ANTI_ROLLBACK]
set da otp ver` + `tran_get_efuse_da_ver` internal
(brutal4 N3, tidak dibedah ulang run ini), dan
`cmd_write_efuse` DA2 ada di balik SLA (brutal4/5).
Jadi bit terbakar adalah state OTP persisten dari
riwayat firmware/servis unit — bukan sesuatu yang
sesi DA pra-SLA ini bisa tambah atau kurangi.

## 3. 2023 vs 2024 — satu angka berubah

Padanan 2023 terverifikasi instruksi-per-instruksi
sama bentuknya: fungsi `0x48628` (pemanggil platform
`0x11046`, assert self-loop `0x1106A`, baris assert
sama `0xA3`), getter `0x4A258` = `stm {1,7,2}`,
pembaca efuse `0x48E08` dengan tabel `0x64F40` yang
**byte-identik isinya** dengan tabel 2024 (26 entri
dibandingkan run ini), error sama `0xC0020053`,
string sama (`0x634CE/634E9/5229D`).

| Popcount `0x11C1082C` | Pasangan 2023 (ver 2) | Pasangan 2024 (ver 4) |
|---|---|---|
| 0–2 | lolos | lolos |
| **3–4** | **assert-hang `0x1106A`** | **lolos** |
| ≥5 | assert-hang | assert-hang `0x117FA` |

Konsekuensi sesi: (a) DA lebih baru toleran terhadap
lebih banyak bit — arah anti-rollback klasik, yang
ditolak adalah DA *lama* di unit yang OTP-nya sudah
naik. (b) Kegagalan ini terjadi **sesudah** storage
init penuh + clear-WP + configure-UFS-mungkin
(brutal48 §3) dan sebelum notify SYNC: host melihat
DA1 sukses, DA2 terkirim, lalu SYNC tidak pernah
datang — pola yang sama dengan storage-assert, tidak
bisa dibedakan host tanpa log UART/framed level ≤2
(baris `da_ver = 4(N)` adalah pembedanya). (c) Campur
generasi bukan jalan keluar: hash DA2 tertanam memaku
pasangan segenerasi (brutal29 §4). (d) Nilai word unit
anonim tidak diketahui offline; tidak diklaim unit
mana pun berada di jendela mana.

## 4. Taint: host/storage/proinfo = nol ke verdict

| Sumber | Masuk ke `0x48E48`? | Bukti |
|---|---|---|
| Host env/boot-arg/runtime/project | **Tidak** | nol baca global/boot-arg di `0x48E48/4AA78/49628`; struct konstanta `.text`, input tunggal MMIO |
| Log level/channel warisan host | Hanya log | getter `0x3D5C` di `0x48E84`; level >2 melewati log, banding `0x48E9C` tetap jalan; sink macet bisa hang sebelum return (brutal48 §5) |
| Storage (UFS/GPT/partisi) | **Tidak langsung** | nol ops storage di daun; tapi keterjangkauan digerbang storage-init sukses (assert `0x11778` lebih dulu, brutal48 §2.2) |
| Proinfo | **Tidak** | string `proinfo` satu-satunya di region `0x4F6F2`, pool-ref hanya `0xBCDC/66414` (tabel nama partisi handler), nol ref di blok security/daun ini (scan run ini) |
| ROM-info/HACC/custom state | **Tidak** | global mereka (`0x400724CC/72450/6EC18/6CAA0`) tidak dibaca daun ini; urutan saja yang mendahului |
| Image DA2 sendiri | Konstanta `{1,7,4}` | di dalam image yang hash-nya dipaku DA1 + signer K2 (brutal29/21); patch konstanta = hash/signer gugur, bukan knop host pasangan sah |
| Efuse `0x11C1082C` | **Ya, satu-satunya** | `0x4963C` satu load, popcount, banding |

## 5. Daun sebelum gerbang: ROM/HACC/custom persisnya

Urutan platform `0x11780/92/AA/C2` sebelum `0x117D6`
(brutal48 §2.3). Return ketiganya ditelan; isi daun
run ini:

### 5.1 ROM-info `0x1778` — baca partisi `preloader`, bukan proinfo

- `0x171C` search-offset: lookup partisi `"preloader"`
  (pool `0x176C` → string `0x4BAEA`) via `0x1BD0` ke
  part_info stack; byte tipe `[part+0]`: `0x30` (UFS)
  → offset `0x1000`, `1` → `0x800`, `0x11` →
  `0x20000`, `0x12–14/16` → `[0x4006EE00+8]`, selain
  itu `0xC0020003`.
- Loop maks `0x36` (54) jendela `0x3000` B: baca via
  `0x1C4C` (offset64 + `part_info+0x48` base, ops
  baca `[0x40064D00]`) ke buffer `0x4006EEE4`; cari
  `"AND_ROMINFO_v"` 13 B (pool `0x19A4` → `0x4BB1D`)
  via memmem `0x14F0`. Baca gagal → return
  `0xC0020001` langsung (ditelan platform).
- Ketemu: salin `0x2BC` B dari titik temu ke global
  `0x400724CC`; field `+0xE4/+0xE8/+0xF4` ke global
  `0x40064BC0/64BD0/64BB0`; versi u16 `+0x12` == 2 →
  salin `0x78` B ke `0x40072450` dan field
  `+0x48/+0x4C/+0x50` menimpa tiga global tadi.
- Customer: `0x1528(0)` cari `"MMM"` (pool `0x15A8`
  → `0x4BA89`) di buffer yang sama, u16 `+6` harus 8,
  salin `0x30` B ke `0x40072788`; flag found
  `0x40069194/69199`.
- `0x15F0/1644` ambil sdl/sboot dari global
  `0x64BC0/64BD0` (default `0x22` bila ROM tak
  ketemu); `0x1608/1660` petakan `0x11→1`, `0x22→`
  baca bit1 efuse `0x11C10060` via `0x49658`, `0→0`.
  Getter ini selalu return 0.
- Semua kegagalan (partisi tak ada, baca gagal,
  marker tak ketemu 54 jendela, customer tak ketemu)
  hanya mengosongkan/menandai state; platform lanjut.
  Taint storage nyata tapi berhenti di state
  ROM/HACC — tidak mengalir ke DA-version (§4).

### 5.2 HACC `0x491C8` — return ditelan, poll tidak

- Input 16 B di `0x40072450+0x68` (struct ROM ver-2;
  nol BSS bila ROM gagal/bukan ver-2): dibangun
  buffer 32 B = byte apa adanya + byte+1 urutan
  terbalik, `[sp+4]=0x20` panjang, lalu `0x49588`.
- `0x49588`: salin ke ctx `0x4006EC60+0x24`; turunkan
  32 B di `+0x64` via `0x49344` yang membaca efuse
  `0x11C10140/10144` (masing-masing dua kali) +
  hash-like `0x48E44`; konstanta ctx
  `0x5A5A3257/66975412`; lalu operasi HACC MMIO
  `0x1000A004–A0BC` via `0x49400(1,0x10)`,
  `0x494F4`, `0x49400(2,0x20)`.
- **Poll tak berbatas**: cabang mode-1 `0x49400`
  menunggu bit31 `[0x1000A008]` (`0x4946E–72`,
  `bge` loop) dan `0x494F4` menunggu bit15
  `[0x1000A008]` (`0x49548–4E`, `bpl` loop). HACC
  tidak pernah ready = hang pra-dispatcher sebelum
  DA-version, walau return error-nya sendiri ditelan
  platform. Ini gerbang hang tambahan di luar tabel
  brutal48 §4 — kelasnya sama dengan sink log:
  HW tidak menjawab, WDT mati warisan, host hanya
  melihat SYNC absen.
- Pemanggil kedua ROM+HACC adalah `0x8C4C`
  (`0x8C5C/8C70`, return error diteruskan
  `0xC0020007` bila HACC gagal sesudah ROM sukses) —
  jalur re-init pasca-init, bukan gerbang pra-SLA
  kedua; DA-version tidak dipanggil di sana.

### 5.3 Custom `0x4A968` + public key `0x4A930` — selalu 0

- `0x4A968`: `0x48C68(100)` menyimpan 100 ke global
  `0x4006EC18` + log, return diabaikan, lalu
  `return 0` tanpa syarat (`0x4A970`). Nol HW,
  nol storage.
- `0x4A930`: salin 256 B tertanam di file `0x646C4`
  (OEM root K1, brutal22/29) ke stack, `0x45F88`
  menyalinnya ke global `0x4006CAA0` (len harus
  `0x100`, selalu benar), return `0x45F88` diabaikan,
  `return 0` tanpa syarat (`0x4A958`).
- Jadi log `"custom init fail"` / `"custom public
  key init fail."` di platform adalah kode mati di
  build ini; keduanya murni penyiapan state
  verify/SLA pasca-dispatcher.

## 6. Inventaris + pengecualian (99%)

Fakta run ini: konstanta `{1,7,4}`/`{1,7,2}`, tabel
efuse 26 entri identik antar generasi, index 7 =
`0x11C1082C`, rumus popcount ≤ ver, error
`0xC0020053`, pemanggil tunggal tiap daun security
(scan BL), isi ROM/HACC/custom di atas, nol ref
proinfo di blok ini.

Pengecualian eksplisit:

- Nol uji perangkat: word `0x11C1082C` unit anonim,
  isi ROM-info unit, kesiapan HACC unit tidak dibaca
  offline. Lolos/gagal gerbang di unit nyata tidak
  diklaim; matriks §3 bersyarat popcount.
- Nama/semantik resmi register `0x11C1082C`,
  `0x11C10140/44`, `0x11C10060`, blok HACC
  `0x1000Axxx` inferensi dari pola akses + string;
  fakta adalah alamat, bit, urutan, return.
- Siapa/kapan membakar bit index 7 (preloader
  self-blow brutal4, servis, pabrik) tidak dibedah
  ulang; `cmd_write_efuse` pasca-SLA dikutip dari
  brutal4/5. Hash-like `0x48E44` dan field struct
  ROM-info tidak dinamai pasti.
- Scan BL/pool linear Capstone skipdata; struct-ops
  `blx` formal pengecualian sama brutal48. Klaim
  pemanggil tunggal = scan itu + permukaan platform
  dibaca utuh.
- String env `"DA verision is invalid!"` (`0x4DEE7`)
  dan `devc_get_version` `"***DA version is %s."`
  (`0x4D582`) adalah permukaan handler/env lain,
  bukan gerbang init ini; tidak diaudit run ini.
- Build DA unit bisa beda dari acuan `fd05df0a…` /
  `3d3b463e…`; offset milik dua build ini.

**Vonis akhir brutal49: gerbang keras DA2
`0x48E48` = anti-rollback efuse satu word
`0x11C1082C`, popcount ≤ 4 lolos (2024) / ≤ 2
(2023), ≥ ambang+1 return `0xC0020053` → assert
`0x117FA` hang permanen sesudah storage-init penuh,
sebelum SYNC. Bypass kode mati, error lain mati
konstruksi, host/storage/proinfo/ROM/HACC/custom
nol taint ke verdict (host hanya mengendalikan log
`da_ver`-nya), ROM membaca partisi preloader bukan
proinfo, custom selalu sukses, HACC return-nya
ditelan tapi poll MMIO-nya gerbang hang tambahan.
Jendela penentu generasi adalah popcount 3–4:
2023 mati, 2024 hidup, campuran pasangan mustahil.
Bukan jalur host baru; yang berubah label sesi:
kegagalan SYNC-absen sesudah DA2 terkirim kini punya
tiga nama yang bisa dibedakan hanya lewat log —
storage-assert, HACC-poll, dan DA-version
anti-rollback.**
