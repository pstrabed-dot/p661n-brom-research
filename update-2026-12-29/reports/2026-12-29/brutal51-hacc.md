# Brutal51 — daun HACC DA2 `0x491C8`: poll tak berbatas = gerbang hang hang-atau-sukses, digerbang ROM-info (P661N MT6833)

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
run ini. Acuan brutal49 §5.2 (poll tak berbatas, titik
awal), brutal48 (urutan init/assert), brutal29 (pasangan
segenerasi). Fakta = kode; inferensi ditandai.

**VONIS: ya, ini gerbang hang terpisah dengan
p(sesi) sendiri — dan lebih tajam dari brutal49:
di jalur init, HACC tidak bisa return error sama
sekali; ia hang atau sukses.** (1) Koreksi brutal49
§5.2/§5.1: HACC hanya dipanggil bila ROM-info
`0x1778` return 0 (platform `0x11780` bl, `0x11784`
`cbz r0,0x11792`); ROM gagal → log pool `0x11868` →
HACC **dilewati**, lanjut custom. Jadi keterjangkauan
poll digerbang storage: partisi `preloader` terbaca,
marker ROM-info ketemu, customer `MMM` ketemu
(return `0xC0020002` di `0x1972` bila customer absen,
`0xC0020001` bila baca gagal — brutal49 §5.1).
(2) Di dalam, tepat **tiga poll MMIO tak berbatas**
di jalur init: satu bit31 `[0x1000A008]` dan dua
bit15 `[0x1000A008]` (satu per blok 16 B). Nol
counter, nol timeout, nol kick WDT di loopnya.
(3) Semua return error konstruksi-mati di jalur ini
(§3): log `"HACC init...fail"` platform (pool
`0x1186C` → string `0x52EDD`) dan cabang fail
`0x8C4C` adalah kode mati. HW tidak menjawab =
hang pra-dispatcher sebelum custom/DA-version/SYNC,
host hanya melihat SYNC absen. (4) Taint: isi yang
diolah = 16 B ROM-info ver-2 + efuse
`0x11C10140/44` (RID); host nol knop atas poll
maupun hasil, storage hanya gerbang keterjangkauan
+ bahan input. (5) 2023 vs 2024: blok HACC
byte-hampir-identik tergeser `−0x820`, poll persis
sama — generasi DA tidak mengubah p(hang HACC),
beda dengan jendela popcount brutal49. Ini label
gerbang sesi, bukan jalur baru.

## 1. Urutan penuh jalur init

Pemanggil `0x491C8` tepat dua (scan BL linear run
ini): platform `0x11792` dan re-init `0x8C70`
(fungsi `0x8C4C`, pemanggilnya `0x987E`, jalur
handler pasca-init; ROM+HACC diulang, error ROM
diteruskan, HACC-fail → `0xC0020007` di `0x8C9A` —
mati konstruksi, §3).

### 1.1 `0x491C8` — bungkus input 32 B

Stack struct `{len=0x20, data[32]}` di `sp+4`:
loop 16× (`0x491D4–EE`) membaca byte
`[0x40072450+0x68+i]` (struct ROM ver-2 global
`0x40072450`, pool `0x491FC`; nol BSS bila ROM
bukan ver-2 — tapi jalur ini hanya tercapai bila
ROM return 0, §vonis) ke `data[i]`, dan
`(byte+1)&0xFF` ke `data[31−i]` (tulis mundur dari
`sp+0x28`). Lalu `0x491F2` bl `0x49588(sp+4)`,
return diteruskan apa adanya.

### 1.2 `0x49588` — ctx, RID, tiga operasi HW

Ctx global `0x4006EC60`, ukuran `0xA8` (pool
`0x49618`):

1. Dummy volatile read `[0x1000A008]` tiga kali
   (`0x49592/94/98`, hasil dibuang), memset ctx
   `0xA8` nol (`blx 0x10D6C` = memset ARM, terbaca
   run ini).
2. Salin `len` (=0x20) byte input ke `ctx+0x24`
   (`0x4959E–B6`).
3. `ctx+0x64` di-nol 0x20 lalu `0x49344(ctx+0x64,
   0x20)` — derivasi RID (§2). Return nonzero →
   keluar (mati, §3).
4. Konstanta IV-like `ctx[0..0xF]` =
   `5A5A3257, 66975412, 66975412, 5A5A3257`
   (pool `0x4961C/20`, `0x495D0–DC`), lalu
   `0x493EC` = `memcpy(ctx,ctx,0x10)` no-op
   (`0x493EC mov r1,r0`, dst pool ctx, `blx
   0x10C5C` = memcpy ARM) — artefak compiler
   setter-IV, selalu return 0.
5. Dummy read `[0x1000A004]` dua kali, lalu
   `0x49400(1,0x10)` — arm+poll bit31 (§3.1).
6. `0x494F4(1, ctx+0x24, ctx+0x44, 0x20)` — proses
   2 blok 16 B, poll bit15 per blok (§3.2).
7. Tail-call `0x49400(2,0x20)` — muat hasil
   `ctx+0x44` sebagai key ke HW (§3.3), return-nya
   return `0x49588`.

Hasil akhir yang ditinggalkan: key 32 B di register
`0x1000A020–A03C` + ctx berisi input/output/RID.
Konsumen pasca-init memakai key itu via wrapper
`SEC_HACC` `0x49160` (string pool `0x491C0` →
`0x642B5`; `[%s] SW ENC` `0x642A8` vs `[%s] HW ENC`
`0x642BE`): flag `r2≠0` → `0x49200(1)` + `0x49284`
(HW, poll bit15 per blok `0x492A6–AA`) + `0x492E8`
(nol key); flag 0 → `0x49400(0,0x20)` + tail
`0x494F4` in-place. Pemanggil wrapper `0x90FE–911A`
dan `0x45C86–9A` (scan run ini) — permukaan
enkripsi pasca-dispatcher, bukan gerbang pra-SLA;
tidak diaudit lebih jauh.

### 1.3 `0x49344` — RID dari efuse

`sp[0..0xF]` = `{[0x11C10140], [0x11C10144],
[0x11C10140], [0x11C10144]}` (pool `0x493D4/D8`,
tiap register dibaca dua kali, `0x49358–70`);
`0x48E44(sp,0x10,sp+0x10)` — thunk `b.w 0x49814`,
hash satu-arah input 16 B output 32 B (nama
algoritma tidak diklaim; pola init/update/final
`0x49728/49758/497F0`); 16 B pertama hasil disalin
ke out, sisa out nol. Log level ≤1: `"[%s] dump
RID :\n"` (pool `0x493DC` → `0x642CB`, r1=`HACC_SK`
`0x642DC`) + dump hex `%x ` per byte — sink log
macet + level ≤1 = hang tambahan kelas brutal48
§5, sebelum poll pertama. Return selalu 0
(`0x493CC`).

## 2. Register `0x1000Axxx` — peta lengkap blok

Scan literal u32 `0x1000A000–AFFF` seluruh region
run ini: tepat 25 pool, semuanya di blok
`0x49120–49628`. Nol akses HACC di luar klaster
ini (scan literal; akses via base+offset di dalam
blok tercantum). Nama resmi tidak ada di binary;
label fungsi inferensi dari pola akses.

| Reg | Akses di blok | Peran terbaca |
|---|---|---|
| `A004` | dummy read ×6 (`49424/28,49528,495EA/EC`); tulis `2/3` hanya `0x49260` (HW-ENC init) | ctrl/mode (inferensi); di jalur init tidak pernah ditulis |
| `A008` | poll bit31 `4946E`, poll bit15 `49548`+`492A6`; RMW `\|=0x40000000` `49468`+`4924A`; tulis `2` `492EC`; dummy read `49592–98` | status+trigger: bit30 = mulai (inferensi), bit31/bit15 = selesai dua kelas operasi |
| `A00C` | RMW `\|=0x10` `4947E–84`; tulis `0x10` `4925E`; dummy read `49498` | config, bit4 diset sesudah poll bit31 |
| `A010–A01C` | tulis blok 16 B `4953A–46`, `49292–A4` | data-in |
| `A020–A03C` | tulis key 32 B big-endian per word `49492–BE`; nol `4920E–1E,492E8–300,4942C–48` | key |
| `A040–A04C` | tulis IV ctx `4951A–26`; konstanta `9ED40400/00E884A1/E3F083BD/2F4E6D8A` `49224–3C` | IV |
| `A050–A05C` | baca hasil 16 B `49552–5E`, `492AC–CC` | data-out |
| `A060–A07C` | tulis 32 B `4930C–1E` (dari customer `MMM+0xC` via `49132`, atau tertanam `0x646A0` via `49148`); nol `49328–3A` (via `49154`) | key-material kedua (inferensi) |
| `A0BC` | RMW `\|=2` lalu `&=~1` `4945A–7A`, `4923C–58` | ctrl kelas-pertama (inferensi) |

Sela `A080–A0B8` tidak disentuh blok ini.

## 3. Poll persisnya + syarat HW menjawab/gagal

### 3.1 Poll bit31 — `0x49400` mode 1

`0x49400(mode,len)`: len sah hanya 16/24/32
(`0x49400–1A`: `(len−16)&0xFF ∈ {0,8,16}` via
mask `0x01010101`), selain itu return
`0xC0020032`. `ctx+0x20=len`; dummy read `A004`;
nol key `A020–A03C`. Mode 1 (`0x4945A–86`):
`[A0BC]|=2`; `[A008]|=0x40000000`; **poll
`0x4946E–72`: `ldr [A008]; cmp #0; bge` ulang —
keluar hanya bila bit31=1**; `[A0BC]&=~1`;
`[A00C]|=0x10`; return 0. Mode 2/3/4/lain memuat
32 B big-endian dari `ctx+0x44/+0x64/+0x84/+0x24`
ke key (tabel `tbb 0x4944E`), tanpa poll.

### 3.2 Poll bit15 — `0x494F4` per blok

Syarat awal `(ctx_len−1|0xF) & len == 0`, gagal →
`0xC0020033` (`0x494F8–502,568`). IV: flag
`ctx+0xA4` (nol sesudah memset) → sumber `ctx+0`,
salin 16 B ke `A040–A04C` (`0x49504–26`); dummy
read `A008`+`A004`. Per blok 16 B (`0x4952E–64`):
tulis in → `A010–A01C`; **poll `0x49548–4E`:
`ldr [A008]` dua kali, `lsl #0x10`, `bpl` ulang —
keluar hanya bila bit15=1**; baca `A050–A05C` →
out. Jalur init len 0x20 = tepat 2 blok = 2 poll.
Tidak ada tulis trigger eksplisit per blok:
pemicu implisit tulis word terakhir `A01C` dan/atau
state arm mode-1 (inferensi; fakta = urutan tulis
lalu poll).

### 3.3 Kenapa error-return mati di jalur init

`0x49344` selalu 0; `0x493EC` selalu 0;
`0x49400(1,0x10)` len sah; `0x494F4` syarat
`(0x10−1|0xF)&0x20=0` benar konstruksi;
tail `0x49400(2,0x20)` len sah. Jadi `0x491C8`
return 0 bila return sama sekali. Satu-satunya
keluar non-sukses: poll tak pernah terpenuhi
(hang), fault MMIO (akses `A004/A008` pertama
sudah di `0x49592`, sebelum poll — kelas fault,
bukan poll), atau hang sink log RID level ≤1.

Syarat HW menjawab, persis dari kode: sesudah
`[A0BC]|=2` + `[A008]|=bit30`, bit31 `A008` harus
naik; sesudah tiap blok `A010–A01C` ditulis (IV
`A040` + key nol saat itu — key hasil baru dimuat
sesudahnya), bit15 harus naik. Kode tidak
menyiapkan clock/reset/power apa pun untuk blok
ini: nol tulis di luar tabel §2, jadi kesiapan HW
sepenuhnya warisan keadaan sebelum DA2 (preloader/
DA1 — inferensi lapisan, tidak dibedah run ini).
Bila blok ter-gate/mati/reset-tertahan, bit tidak
naik dan loop 3-instruksi berputar selamanya;
WDT mati warisan (brutal48) berarti tidak ada
penyelamat. Nilai bit saat masuk tidak diperiksa
sebelum trigger: bit31 yang sudah 1 dari operasi
sebelumnya membuat poll pertama lolos seketika —
kode tidak membedakan (fakta urutan; apakah HW
membersihkan bit saat trigger = semantik HW, tidak
diketahui offline).

## 4. Taint host/storage

| Sumber | Masuk? | Bukti |
|---|---|---|
| Host env/boot-arg/runtime/project | **Tidak** | nol baca global host di `491C8/49588/49344/49400/494F4`; argumen nol (platform) / struct stack |
| Log level warisan host | Hanya log RID | getter `0x3D5C` di `49396/A8/BE`, level ≤1; sink macet bisa hang sebelum poll, hasil/poll tak berubah |
| Storage | **Gerbang + bahan** | HACC hanya bila ROM `0x1778` return 0 (baca partisi `preloader`, marker + customer ketemu); 16 B input dari ROM ver-2 `+0x68`. Storage rusak/absen → HACC dilewati, bukan hang |
| Efuse `0x11C10140/44` | **Ya, bahan RID** | `49358–70` empat load; mengubah IV/key turunan, bukan syarat poll |
| Konstanta image | IV + struct | `5A5A3257/66975412` di image bertanda tangan; patch = hash/signer gugur (brutal29) |
| Keadaan HW `A008` warisan | **Ya, penentu hang** | bit31/bit15 harus naik; nol penyiapan clock/reset di DA2 |

Catatan urutan: hang HACC terjadi **sesudah**
storage-init + ROM-info sukses, **sebelum** custom,
DA-version anti-rollback (brutal49), dan SYNC.
Host membedakannya dari storage-assert/DA-version
hanya lewat log: baris ROM/customer sukses tanpa
`da_ver` sesudahnya + (level ≤1) dump RID
tercetak = macet di poll/sink HACC.

## 5. 2023 vs 2024

Blok `0x49120–49628` 2024 vs padanan 2023
`0x48900–48E08` (geser `−0x820`): 1.288 B, beda
tepat 56 B, semuanya offset BL/pool/string
(termasuk pool ctx `494C9`, string RID `493DC–E9`).
Entry `0x489A8`, pemanggil platform `0x11002` +
re-init `0x8924`, string `HACC init:fail/ok`
`0x4E024/34`, `SEC_HACC` `0x635A9`, dump RID
`0x635BF`. Byte poll identik persis: bit31
`4946E`↔`48C4E`, bit15 `49548`↔`48D28`, HW-ENC
`492A6`↔`48A86` (dibandingkan run ini). Register,
konstanta IV, efuse RID, syarat len/error sama.
**Generasi DA tidak mengubah gerbang ini** — beda
dengan DA-version (popcount 3–4, brutal49 §3) dan
pasangan tetap tidak bisa dicampur (brutal29).

## 6. Inventaris + pengecualian (99%)

Fakta run ini: pemanggil tepat dua, gerbang ROM
return-0, urutan §1, peta register §2 (scan literal
seluruh region), tiga poll + syarat bit §3,
error-return mati konstruksi, taint §4, diff
2023/2024 56 B.

Pengecualian eksplisit:

- Nol uji perangkat: nilai `A008`, isi ROM-info,
  efuse RID unit anonim tidak dibaca offline.
  Hang/tidak di unit nyata tidak diklaim; vonis
  bersyarat bit HW.
- Nama/semantik resmi blok `0x1000Axxx`, bit
  15/30/31, `A0BC/A00C/A004`, efuse
  `0x11C10140/44` inferensi pola akses + string
  `SEC_HACC/HACC_SK`; fakta = alamat, bit, urutan.
  Algoritma hash `0x49814` dan mode cipher HW
  tidak dinamai pasti (pola key/IV/blok-16 =
  inferensi AES-like, tidak dipakai vonis).
- Siapa menyiapkan clock/reset HACC sebelum DA2
  (preloader/DA1/bootrom) tidak dibedah run ini;
  klaim hanya nol penyiapan di blok DA2 ini.
  Konsumen `0x49160` pasca-init dipetakan
  permukaan saja.
- Scan BL/literal linear Capstone skipdata;
  struct-ops `blx` formal pengecualian sama
  brutal48/49. Klaim pemanggil tepat dua = scan
  itu + platform/re-init dibaca utuh.
- Build DA unit bisa beda dari acuan `fd05df0a…` /
  `3d3b463e…`; offset milik dua build ini.

**Vonis akhir brutal51: daun HACC `0x491C8`
adalah gerbang hang terpisah p(sesi) sendiri —
tercapai hanya bila storage-init + ROM-info +
customer sukses (ROM gagal = HACC dilewati, koreksi
brutal49), lalu hang-atau-sukses: tepat tiga poll
tak berbatas (bit31 sekali sesudah trigger
`A0BC|=2`+`A008|=bit30`, bit15 dua kali sesudah
blok `A010` ditulis), nol timeout/counter/kick,
semua error-return mati konstruksi sehingga log
`HACC init...fail` kode mati. Host nol knop,
storage gerbang+bahan input, efuse `0x11C10140/44`
bahan RID, penentu tunggal bit status HW warisan
yang tidak disiapkan DA2. 2023/2024 identik di
blok ini (geser `−0x820`, poll byte-sama).
Peta SYNC-absen sesudah DA2 terkirim kini berurutan
persis: storage-assert → (ROM gagal: HACC lewat) →
HACC-poll → DA-version anti-rollback; pembeda
hanya log.**
