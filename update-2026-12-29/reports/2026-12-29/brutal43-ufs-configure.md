# Brutal43 — configure_new_ufs DA1: syarat tulis config LU, isi descriptor, risiko sesi, jejak log (P661N MT6833)

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/kirim/beli/login, unit brick anonim,
tanpa token. Binary `MT6833_2.bin` 771.152 B, sha256
dihitung ulang run ini
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`.
DA1 file `0x39DC`, VA `0x200000`, len `0x51A18`. Acuan:
brutal42 (daun UFS/LU), brutal40 (provision/platform),
brutal31 (log channel/env). Semua offset VA DA1,
disassembly Capstone sendiri run ini. Fakta = dibaca
dari kode run ini; nama field UFS standar = inferensi
ditandai eksplisit.

**VONIS: masuk `configure_new_ufs` praktis tidak bisa
dicegah host, dan sesudah geometry descriptor terbaca
tidak ada gerbang validasi apa pun sebelum tulis.**
(1) Syarat masuk configure pada sesi DA1 biasa
(force provision mati = 0): `hba+0x56==0` (bBootEnable
device-desc `+8` = 0, atau device-desc belum pernah
terbaca sukses sesi ini) **ATAU** `check_lu_cfg==-19`
(active LU ≤2, atau boot LU di 2 entri pertama ≠2)
**ATAU** salinan boot-LU tidak memenuhi
`LU0.enable≠0, LU0.boot_id==1, LU1.enable≠0,
LU1.boot_id==2` (§2). (2) Syarat **tulis** persisnya
lebih sempit dan lebih longgar sekaligus: masuk
configure + baca geometry descriptor (id 7) sukses →
descriptor disusun tanpa cek kewarasan ukuran/offset
→ tulis configuration descriptor (id 1) diterbitkan
apa pun hasilnya hitungan, termasuk ukuran 0/huge
dan `ud0_base_offset/ud_config_len` sampah (§3–4).
(3) Isi default yang ditulis: header boot-enable=1,
LU0+LU1 boot memory-type 3 ukuran sama dari geometry,
LU2 mati (ukuran mode-3 = 0 dari provision default),
LU3 user memory-type 0 sisa kapasitas, LU4–7 mati;
active sesudahnya 3, boot 2 — lolos ceknya sendiri
bila write benar-benar diterapkan device (§4).
(4) Sukses tulis → set atribut 4 = 1 (inferensi:
bConfigDescrLock) → return −11 → reinit penuh, maks
4 probe = maks 4 tulis; tulis ke-4 yang sukses pun
tetap hang sesi itu karena tidak ada probe ke-5 (§5).
(5) Ini efek samping persisten pra-SLA di init biasa,
bukan read-only dan bukan primitif host: layout LU
lama bisa diganti total, lock bisa menutup perbaikan
berikutnya, dan pemicunya bisa kegagalan baca
transient, bukan hanya LU yang memang buruk (§6).
Jejak pastinya ada di log DA (hex dump config lama,
geometry, config baru) tetapi hanya terlihat host
bila log_channel bit1/framed atau UART2 aktif;
tanpa itu host hanya melihat notify SYNC terlambat/
tidak datang (§7).

## 1. Posisi di init dan state yang menentukan (fakta)

Jalur: `platform_init 0x209E44` → init UFS `0x20895C`
→ probe `0x206B90`. Sesudah link/NOP/fDeviceInit
(brutal42 §2): descriptor-length ×6 (flag sekali
`0x274228`, gagal ditoleransi default) → get-device-
info+quirk `0x208F6C` return diabaikan (`0x206F62`)
→ provision default (`0x206F6A–FF2`) →
**get-device-info kedua** `0x206684` (`0x206FFA`,
return diabaikan; koreksi rincian brutal42 §5.1 yang
tidak menyebut panggilan kedua ini) → `check_lu_cfg
0x205FCC` (`0x207000`) → cabang configure/copy
(`0x207004–58`) → LU-ready/power-mode, atau
configure → `0x207054` → return ke retry luar
`0x206D6E`.

State hba global `0x274248` yang menentukan:

| Field | Isi | Penulis di jalur ini |
|---|---|---|
| `+0x50` u16 | manufacturer ID, device-desc `+0x18/19` BE; `0x1CE`/`0x12C` = vendor khusus selector | `0x206712–18` |
| `+0x52` byte | active_num_lu hasil check terakhir | `0x20607C` |
| `+0x54` u16 | spec version, desc `+0x10/11` BE | `0x2066D2–DA` |
| `+0x56` byte | **bBootEnable dinormalisasi 0/1** dari desc `+8` (inferensi nama; fakta: byte `+8` ≠0 → 1) | `0x206706–0E`, hanya bila baca device-desc sukses |
| `+0xEF/+0xF0` byte | `ud0_base_offset` / `ud_config_len` (string log `0x23F7B0`), desc `+0x1A/+0x1B` | `0x2068FA–902` |
| `+0xF1` byte | HPB support: desc `+0x1F` signed <0 → 1 (string HPB `0x23F731`) | `0x2067E6–F4` |
| `+0xF4` byte | desc `+0x42`, hanya bila HPB | `0x206812` |
| `+0xF5` byte | TW (TurboWrite) support: desc `+0x51 & 1` (string TW `0x23F75C`) | `0x206838–44` |
| `+0xF8` u16 | TW version, desc `+0x55/56` atau `+0x4D/4E` tergantung vendor/spec | `0x206890–8A6` |
| `+0x108` u32 | provision flags + latch sign-bit sesudah default diproses | `0x206FD2–D6` |
| `+0x10C` u32 | force provision; default 0 | `0x206F72–78` |
| `+0x110/+0x114/+0x118` | TW size GB = −1, TW no-reduction = 1, HPB size GB = −1 (string log `0x23FA1A`; thunk `0x238D34/3A/3E`) | `0x206F7C–FAC` |
| `+0x120` u64 / `+0x128` u32 | LU3-enhanced size / type = 0/0 (string `lu3_size_mb/lu3_type` `0x23F112`) | `0x206FB0–C0` |
| `+0x12C/+0x12E` u16 | pasangan HPB = 0/0 | `0x206FC4–CE` |
| `+0x132` byte | cache salinan config 3 LU valid | `0x206B76–78`, dinolkan configure `0x20655E` |
| `+0x1C8` 3×16 B | salinan entri LU0–2 | `0x206B4E–78` |
| `+0x24` u32 | quirk vendor dari tabel `0x208F6C`; bit31 dipakai configure | `0x208FCA–CE` |

Dua hal state yang mengikat risiko (§6): **hba tidak
dibersihkan antar-probe** dalam satu sesi DA1 —
`0x206B90` hanya menyalin basis controller
`+0x0..0xC`, `+0x10/14/18/1C`, `+0x48`, `+0x130`
(`0x206BA2–BEA`). Jadi `+0x56`, `+0xEF/F0/F1/F5`,
`+0x52`, salinan `+0x1C8`, tabel descriptor-length
`0x238FEC`, dan latch provision `+0x108` (sign-bit)
bertahan lintas 4 probe; segar hanya BSS sesi DA
baru/power-cycle. Provision default hanya diproses
probe pertama (`+0x108<0` → lompat `0x206FF6`).

Force provision: `+0x10C` hanya bisa 1/2 bila
storage-ctrl setter `0x208E90` (ctrl_code 13,
brutal20) jalan sebelum init — di DA1 init tidak ada
caller host-nya, env `ufs_provision` tidak dikonsumsi
(brutal40 §4). Sesi biasa force = 0 selalu; cabang
force==2 (lewati semua cek, `0x207008–0A`) dan
force==1 (paksa configure, `0x207016–18`) mati di
jalur ini. Itu batas scan caller brutal20/40,
struct-escape belum tertutup formal.

Get-device-info kedua: bila panggilan pertama sukses
dan `+0x50≠0` serta `+0x56==1`, panggilan kedua
langsung return 0 tanpa baca ulang (`0x20668A–9A` →
`0x206ABA`). Bila pertama gagal/`+0x56==0`, kedua
adalah retry baca device-desc yang sesungguhnya.
Bila `+0x50==0` (manufacturer ID nol) tapi `+0x56==1`,
kedua membaca ulang; gagalnya tidak menolkan `+0x56`
lama. Di dalam `0x206684` semua kegagalan (device/
vendor/HPB/health descriptor, queue-cmd) hanya
mengosongkan field/return −1 yang diabaikan caller;
tidak ada yang menggagalkan init di tahap ini.

## 2. Syarat persis masuk configure (fakta)

Boolean caller `0x207004–58`, force=0:

```
masuk_configure =
    hba+0x56 == 0
 OR check_lu_cfg == -19
 OR salinan_boot_LU_tidak_cocok      (hanya dinilai
                                       bila dua di atas
                                       salah)
```

### 2.1 `+0x56==0` — pemicu tanpa log khusus

Dua keadaan berbeda bermuara sama:

- Device-desc terbaca sukses (salah satu dari dua
  panggilan `0x206684`) dan byte `+8` (bBootEnable)
  = 0. Layout LU boleh sempurna; tetap configure.
- Device-desc **belum pernah** terbaca sukses sesi
  ini: `+0x56` BSS 0. Ini termasuk baca gagal dua
  kali karena timeout/query error, padahal config/
  geometry/write sesudahnya bisa saja sukses.

Tidak ada log "bootEnable=0" — pemicu ini senyap
sampai wrapper configure log (§7).

### 2.2 `check_lu_cfg==-19` — active/boot

`0x205FCC`: baca configuration descriptor id 1
(ops `+0x1AC=0x207410`, query 55 dtk inferensi
brutal42; selector 1 bila HPB dan vendor
`0x1CE/0x12C`, selain itu 0; panjang = tabel
`0x238FEC[1]`, dari length-probe atau default
`0x90`). Gagal baca → return error baca (−20 bila
type/length respons tidak cocok `0x207446–76`, selain
itu error query), **bukan** −19, dan `+0x52` tidak
diperbarui. Sukses → hex dump config lama
(`0x204E10`) lalu hitung 8 entri. Offset entri
kumulatif: entri 0 di `buf+ud0_base_offset`, tiap
entri berikutnya `+ud_config_len` (r3 tidak direset
dalam loop `0x20604A–78` — bukan bug stride).
Per entri hanya 2 byte dinilai:

- active: `entry[0]==1`, atau `entry[0]==2` bila
  HPB (`+0xF1≠0`). Ukuran/enable lain tidak dinilai.
- boot: hanya entri 0–1, `entry[1]≠0` (nilai berapa
  pun, bukan harus 1/2 di tahap ini).

`+0x52=active` selalu ditulis bila baca sukses.
Active ≤2 → −19 langsung (`0x20607A–96`), boot tidak
dinilai. Active >2 tapi boot ≠2 → −19 (`0x2060A8–92`).
Selain itu return 0. Ukuran LU nol/raksasa, memory
type, write-protect, provisioning: tidak dicek.

Buffer config global `0x271400` tidak dibersihkan
sebelum baca check/copy. Bila panjang baca terpotong
(tabel length default `0x90` saat length-probe gagal,
atau device mengembalikan pendek), byte ekor buffer
adalah sisa descriptor sebelumnya (device/health/
geometry) dan ikut dihitung sebagai entri LU.
Sebaliknya `ud0_base_offset/ud_config_len` sampah
(device-desc gagal → keduanya 0 probe pertama;
atau nilai abnormal dari device) membuat loop
membaca byte header/sisa buffer sebagai entri:
ef=f0=0 → 8× byte `buf[0]` (length) sebagai type,
`buf[1]=1` sebagai boot byte → active 0 → −19 →
configure dengan offset sampah yang sama (§4.4).

### 2.3 Salinan boot-LU tidak cocok

Hanya bila `+0x56≠0`, check ≠−19 (termasuk check
error baca selain −19), force≠1: log "LU
Configuration Check OK" lalu `0x206AEC` salin config:
baca ulang id 1 (kecuali cache `+0x132==1`), syarat
header `buf[0] ∈ {tabel_length, 0xD0, 0xE2}` dan
`buf[1]==1`, lalu salin 3 entri ×16 B dari
`buf+ef+i*f0` ke `hba+0x1C8+i*0x10`, set cache=1.
Return copy **diabaikan** caller; yang dinilai byte
salinan (baru atau basi):

```
lolos  <=>  salinan[0x00]≠0 AND salinan[0x01]==1
        AND salinan[0x10]≠0 AND salinan[0x11]==2
        (0x207038–52)
```

Tidak lolos → configure. Catatan basi: copy gagal
di probe lanjutan tidak menolkan salinan lama,
jadi salinan bagus dari probe sebelumnya bisa
meloloskan sesi walau baca config kini gagal;
sebaliknya probe pertama salinan BSS 0 → pasti
configure bila copy gagal. Copy juga tidak menilai
LU2/ukuran sama sekali.

## 3. Syarat persis tulis (fakta)

Wrapper `0x206620`: log "new UFS is found" → inner
`0x206100(hba)` → error: log fail, return error apa
adanya; sukses: log done, reset clock `0x204DD0`
arg `hba+4`, return −11 (`0x20665E`).

Inner, urutan persis:

1. Stack geometry struct `sp+0x40` 0x40 B dinolkan.
2. Baca geometry descriptor id 7 (ops `+0x1AC`,
   selector HPB+vendor sama seperti §2.2, panjang
   tabel `0x238FEC[7]`/default `0x44`). **Gagal →
   return error, tanpa tulis, tanpa retry** (caller
   `0x2071AA→206D6E`, error ≠−11 → return init →
   assert-hang platform). Ini satu-satunya gerbang
   sebelum tulis.
3. Parse geometry ke stack struct (§4.1), hitung
   3 ukuran `0x205C50` mode 0/2/3 (§4.2). Tidak ada
   validasi: pembagi nol menghasilkan 0 (`udiv`
   ARM), underflow u64 dibiarkan, ukuran 0 dibiarkan.
4. Buffer global `0x271400` memset 0 hanya `0x100` B,
   susun header + 8 entri (§4.3), hex dump config
   baru. Panjang tulis = `(ef + 8*f0) & 0xFF` disimpan
   ke `buf[0]` **dan** menimpa tabel length
   `0x238FEC[1]` (`0x206366–70`) — bertahan antar-probe.
   ef/f0 tidak dicek kewarasannya; panjang bisa 0,
   bisa >0x100 terpotong u8, entri bisa menimpa
   header/keluar buffer memset.
5. **Tulis configuration descriptor**: ops
   `+0x1B0=0x20748C` write_desc(hba, id=1, index=0,
   selector HPB+vendor, buf, len di atas), query
   opcode 2 (`0x2059EC`, 55 dtk inferensi). Gagal →
   return error tulis, tanpa lock, tanpa retry.
6. Set atribut: `0x205C34(hba,1)` → ops `+0x1A8`
   attr-query id 4, index 0, nilai 1. Inferensi
   standar UFS: bConfigDescrLock=1. **Gagal → return
   error walau config sudah tertulis**; sesi gagal,
   tidak ada −11/reinit. Power-cycle berikutnya
   config baru mungkin lolos cek.
7. Bila quirk `hba+0x24` bit31 set: attr-query
   tambahan id 4 index `0xB` nilai 1 (`0x2065E8–600`),
   return diabaikan.
8. Cache salinan dinolkan sebelum tulis
   (`+0x132=0`, `0x20655E`), jadi probe berikutnya
   copy membaca config segar — kecuali copy itu
   sendiri gagal dan salinan lama tetap dinilai (§2.3).

Tidak ada konfirmasi host, tidak ada cek SLA/auth
di jalur ini, tidak ada baca-balik verifikasi sesudah
tulis selain cek penuh di probe reinit berikutnya.
Host tidak mengendalikan isi: semua dari geometry +
provision default + field device-desc/quirk.

## 4. Isi descriptor yang dihitung

### 4.1 Parse geometry (fakta offset; nama inferensi)

Buffer geometry = buffer global yang sama; stack
struct `G=sp+0x40`:

| G | Sumber geometry | Inferensi |
|---|---|---|
| `+0x00` byte | `geo[0x11]` | bAllocationUnitSize |
| `+0x02..+0x0C` 6×u16 BE | `geo[0x24/25, 0x2A/2B, 0x30/31, 0x36/37, 0x3C/3D, 0x42/43]` | wAllocationUnits memory-type 0–5 |
| `+0x10` u32 BE | `geo[0x0D..0x10]` | dSegmentSize |
| `+0x18` u64 BE | `geo[0x04..0x0B]` | qTotalRawDeviceCapacity |
| `+0x20` u16 BE, `+0x28` u64 | HPB saja: `geo[0x4B/4C]`, `1<<geo[0x48]` | HPB max active regions / region size |
| `+0x30` u32 BE, `+0x38/39/3A` | TW saja: `geo[0x4F..0x52]`, `geo[0x54/55/56]` | TW max AU / adj / reduction / buffer type |
| `+0x22` u16, `+0x34` u32 | hasil samping hitungan §4.2, dipakai ulang antar-mode | HPB LU regions / TW AU |

### 4.2 Tiga ukuran `0x205C50(hba,G,mode)` (fakta)

`adj` = `G+0x02..0x0C` dipilih `hba+0x128` (1–6),
selain itu `0x100`; default `+0x128=0` → adj=0x100.
Semua pembagian integer truncating, `udiv`/div-helper
u64 `0x200CDC`:

```
size_boot (mode 0, untuk LU0 dan LU1 masing-masing)
  = (((G[+6]>>8) << 13) / dSegmentSize) / bAllocUnitSize
    G[+6] = wAllocUnits memory-type 3

size_LU2 (mode 3)
  = ((hba+0x120 << 11) * (adj>>8)) / dSegmentSize
    / bAllocUnitSize
    default +0x120=0  =>  0

size_LU3 (mode 2, sisa)
  = ( qTotalRaw
      - ((G[+6]>>8) << 14)              ; 2x boot
      - ((hba+0x120 << 11) * (adj>>8))  ; LU2
    ) / dSegmentSize / bAllocUnitSize
    u64: qTotal kecil => underflow raksasa, tidak dicek
```

Penyesuaian sesudahnya, urutan mode panggil 0,2,3
(struct G dipakai ulang, efek samping bertahan):

- TW (`+0xF5≠0`): hitung TW AU ke `G+0x34`. Default
  TW size −1: `G+0x34 = ((size*dSegment*bAlloc)>>21
  +15)>>4`, lalu dikonversi balik
  `(G+0x34<<21)/dSegment/bAlloc` (varian vendor
  `0x1CE` + TW version `0x101` membagi/mengali
  `geo[0x38]`), di-cap ke TW max AU `G+0x30` dengan
  log. Pengurangan ke ukuran hanya bila TW
  no-reduction `+0x114==0`; default 1 → **ukuran
  tidak dikurangi**, hanya log/field struct.
- HPB (`+0xF1≠0` dan `G+0x28≠0`): `G+0x22 =
  trunc16(ceil(size*dSegment*bAlloc / G+0x28))`,
  di-cap HPB max regions `G+0x20` dengan log; bila
  HPB size `+0x118≠−1` (bukan default) ditimpa
  `(HPB_GB<<21)/G+0x28`. **Ukuran return tidak
  diubah**; `G+0x22` jadi field LU2 §4.3.
- Return u32 ukuran; tidak ada clamp ke kapasitas
  device selain aritmetika di atas.

### 4.3 Header + entri (fakta byte; nama inferensi)

Header buffer (selainnya 0):

```
[0] = (ef + 8*f0) & 0xFF     bLength
[1] = 1                      bDescriptorType=config
[2] = 0                      bConfDescContinue
[3] = 1                      bBootEnable
[4] = 1                      bDescrAccessEn
[5] = 1                      bInitPowerMode
[6] = 0x7F                   bHighPriorityLUN
[0xB] = hba+0xF4             hanya HPB
[0x10] = byte hba+0x114 (=1) hanya TW; [0x11] =
         geo-TW-type, 2->0; bila [0x11]==1,
         [0x12..0x15] = BE32 G+0x34 (TW AU hasil
         hitungan mode terakhir) — semua sebelum
         entri, jadi tertimpa entri LU0 bila ef <= 0x15
```

Entri i di `buf+ef+i*f0` (kumulatif), byte selain
yang disebut = 0 dari memset `0x100`:

| LU | [0] enable/type | [1] boot_id | [3] mem-type | [4..7] dNumAllocUnits BE32 | Lain |
|---|---|---|---|---|---|
| 0 | 1 | 1 | 3 | size_boot | [8]=1, [9]=12, [10]=2 |
| 1 | 1 | 2 | 3 | size_boot | [8]=1, [9]=12, [10]=2 |
| 2 | 2 bila HPB dan `G+0x22≠0`, selain itu 1; **0 bila size_LU2==0** | 0 | `hba+0x128` (=0) bila size_LU2≠0 | size_LU2 | [9]=12,[10]=2; bila size_LU2==0 [9]=[10]=0 kecuali quirk bit31 [9]=12; HPB: [0x10/11]=BE16 `G+0x22`, [0x12..0x15]=BE16 `+0x12C`,BE16 `+0x12E` (=0); TW+type0: [0x16..0x19]=BE32 G+0x34 |
| 3 | 1 | 0 | 0 | size_LU3 sisa | [9]=12, [10]=2 |
| 4–7 | 0 | 0 | 0 | 0 | [9]=12 hanya bila quirk bit31, selain itu 0 |

Nama inferensi: [8] bDataReliability, [9]
bLogicalBlockSize (12 = 4096), [10]
bProvisioningType. [2] bLUWriteProtect = 0 semua.

Hasil default persis: **LU0/LU1 boot mem-type 3
sebesar size_boot, LU2 mati, LU3 user mem-type 0
sisa kapasitas, LU4–7 mati, bootEnable header 1.**
Cek probe berikutnya menghitung active=3 (LU0,1,3
type 1; LU2 type 0/2 tidak ikut kecuali HPB type 2
tetapi default size 0 → type 0), boot=2, copy
LU0/LU1 cocok, `+0x56` dari device-desc — lolos
**asal** device menerapkan write apa adanya dan
melaporkan bBootEnable≠0. Cek tidak menilai ukuran,
jadi size_boot=0/size_LU3 underflow yang diterima
device pun lolos cek dan sesi lanjut ke blkdev +
clear write-protect (brutal42 §5.4) dengan layout
rusak.

### 4.4 Keadaan sampah yang tetap diterbitkan

- ef=f0=0 (device-desc gagal): panjang tulis 0,
  semua entri menimpa offset 0 yang sama, header
  tertimpa entri terakhir; write query tetap
  diterbitkan len 0. Hasil device tidak diketahui
  offline; error tulis = sesi gagal tanpa retry.
- ef/f0 kecil/besar abnormal: entri menimpa header,
  panjang u8 terpotong, entri di luar memset `0x100`
  membawa byte buffer lama; tetap diterbitkan.
- dSegmentSize/bAllocUnitSize = 0: ukuran 0 semua;
  tetap diterbitkan. qTotalRaw lebih kecil dari
  potongan boot+LU2: size_LU3 underflow u64→u32;
  tetap diterbitkan, device yang menolak/menerima.
- Geometry pendek/terpotong (tabel length default
  `0x44`): field ekor dari buffer lama/0; tetap
  dihitung dan diterbitkan.

## 5. Retry/reinit dan akhir sesi (fakta)

Sukses configure = return −11 satu-satunya jalan
retry luar (`0x206D6E`: `cmn r4,#11`). Counter
`r6=4` di awal probe: tiap −11 `r6--`, nonzero →
host-enable ulang `0x206BEC` (link, NOP,
fDeviceInit, cek LU penuh; descriptor-length dan
provision tidak diulang karena latch, §1). `r6`
habis pada −11 ke-4 → log "retry number exceeded
(reinit host)", return −11 → init UFS gagal
`0xC0040060` → assert-hang platform `0x209FA4`,
WDT sudah mati, host hanya melihat notify SYNC
tidak datang. Jadi:

- Maks **4 tulis config + 4 set lock** per sesi DA1.
- Tulis ke-4 sukses pun sesi hang; config mungkin
  sudah benar untuk power-cycle berikutnya.
- Error configure apa pun selain −11 (geometry/
  write/lock) = gagal sesi seketika, tanpa retry,
  walau tulisnya sendiri sudah terlanjur sukses
  pada kasus lock gagal.
- Error yang kebetulan bernilai −11 dari query
  akan diperlakukan sebagai reinit; kode error
  query yang terpetakan brutal42 (−15/−16/−17/15,
  read-desc −20) membuat ini improbable, bukan
  mustahil formal.
- Waktu patologis: per probe geometry+write+lock
  masing-masing query timeout ±55 dtk (inferensi
  brutal42) + reinit link/fDeviceInit; 4 probe bisa
  belasan menit sebelum hang/sukses, melewati
  timeout host biasa. Host memutus daya di tengah
  write/lock: atomisitas device tidak diketahui
  offline.

## 6. Risiko sesi pemicu (fakta + inferensi terpisah)

Fakta kode:

1. **Tidak read-only, pra-SLA, tanpa persetujuan.**
   Sesi DA1 biasa yang mencapai platform_init bisa
   menulis configuration descriptor + set lock
   sebelum notify SYNC/dispatcher, sebelum auth
   apa pun di DA2. Host tidak punya kanal abort di
   kode ini; satu-satunya pencegahan adalah tidak
   menjalankan DA1 sampai titik itu.
2. **Layout lama diganti total, bukan ditambal.**
   LU2–7 dimatikan (default), LU3 diberi sisa,
   boot LU dibuat ulang mem-type 3. Unit yang
   layout aslinya beda (LU user di LU2, banyak LU,
   ukuran boot khusus, provisioning khusus) bisa
   kehilangan akses data/partisi walau byte data
   fisik belum tentu terhapus — pemetaan LU berubah.
3. **Pemicu transient cukup.** Device-desc gagal
   baca dua kali, config terpotong/stale, copy
   gagal probe pertama, atau bBootEnable=0 saja
   memicu rewrite layout yang sebenarnya sehat.
   Sebaliknya state basi antar-probe bisa menutupi
   pemicu (§1, §2.3) — perilaku antar-probe tidak
   murni fungsi keadaan device saat itu.
4. **Lock sesudah tulis.** Atribut 4=1 diset tiap
   configure sukses. Inferensi standar UFS:
   bConfigDescrLock mengunci configuration
   descriptor; bila benar dan persisten, configure
   berikutnya (probe berikut/power-cycle) bisa
   ditolak device → error tulis → hang sesi, dan
   jalan undo lewat DA ini tertutup. Kode sendiri
   tidak pernah menolkan atribut itu. Kepastian
   semantik/persistensi lock = di luar bukti offline.
5. **Sukses tulis ≠ sesi selamat.** Lock gagal,
   cek probe berikutnya tetap gagal (bootEnable
   readback 0, copy mismatch, ef/f0 sampah), atau
   sukses baru di tulis ke-4: semuanya hang sesi
   itu sesudah config berubah. Power-cycle bisa
   lolos, bisa mengulang configure sampai lock/
   error menghentikan.
6. **Tidak ada validasi ukuran/offset** (§4.4):
   descriptor sampah tetap diterbitkan; device
   adalah satu-satunya penolak. Diterima device =
   layout sampah persisten + lock.
7. **Jejak host minim tanpa log** (§7): sesi yang
   configure sekali lalu lolos probe kedua terlihat
   dari host seperti sesi normal yang lambat.
   Keberhasilan sesi lampau (notify SYNC + storage
   terbaca) **tidak membuktikan** configure tidak
   pernah terpicu di sesi itu; hanya log DA atau
   baca config sebelum/sesudah yang membuktikan.
   Ini mengoreksi inferensi brutal42 §5.2 bahwa
   UFS terbaca ⇒ LU-cfg sudah OK ⇒ jalur tidak
   terpicu: yang terbukti hanya sesi itu akhirnya
   lolos, dengan 0–3 tulis di tengahnya tidak
   teramati host.

Inferensi unit brick anonim: isi LU config,
bBootEnable, ef/f0, HPB/TW, quirk, dan keadaan lock
unit tidak dibaca offline run ini. Risiko di atas
adalah risiko *bila* pemicu §2 terpenuhi di unit
itu; probabilitas pemicu tidak bisa dihitung dari
bukti offline yang ada. Sesi yang direncanakan
sebagai "read-only" harus memperlakukan DA1 init
ini sebagai berpotensi menulis sampai log/config
unit membuktikan sebaliknya.

## 7. Jejak log (fakta string/gating; sink brutal31)

Semua log di bawah lewat `0x209594` dengan gerbang
`log_level ≤4` di call site (`0x201D68` + `cmp #4;
bhi` skip). Sink `0x201D74`: log_channel bit1 =
framed type-2 di kanal data (harus didemux host,
sumber desync klasik brutal31 §2.2), bit0 = raw
UART2; channel 0 = log mati dari sisi host. Env
host menetapkan log_level/log_channel sebelum
platform_init, jadi jejak ini hanya ada bila sesi
memang mengaktifkannya. Hex dump format `"%x "` per
byte (`0x23B78D`), newline per grup (`0x24CAF8`).

Urutan jejak per skenario:

- **Selalu di jalur ini** (bila level ≤4): device
  descriptor hex + "UFS version %x.%x" +
  "ud0_base_offset = %d, ud_config_len = %d"
  (`0x23F7B0`), descriptor lengths, "Custom force
  provison=%d, TW size=%dGB, TW no red=%d, HPB
  size=%dGB" (`0x23FA1A`, ejaan apa adanya).
- **Check**: "original Configuration Desc:" + hex
  dump sepanjang tabel length, lalu salah satu
  "number of active LU: %d, check OK" / "error: LU
  cfg error! incorrect number of active LUs: %d,
  need re-configuration", dan bila active lolos
  "number of Boot LU: %d, check OK" / "error: LU
  cfg error! shall have 2 Boot LUs in the first 2
  LUs, need re-configuration". Baca config gagal:
  "err: ufs_aio_check_lu_cfg: read config descr
  error: %d".
- **Lolos tanpa configure**: "LU Configuration
  Check OK. Bootable UFS" lalu "Boot LU
  Configuration Check OK. Active Boot LU: LU0".
  Ketiadaan baris kedua sesudah baris pertama =
  copy mismatch → configure.
- **Pemicu `+0x56==0`**: tidak ada baris khusus;
  check bisa log OK semua, lalu langsung wrapper.
  Inilah satu-satunya pemicu yang hanya terlihat
  dari lompatan ke baris berikut.
- **Configure**: "[UFS] info: new UFS is found,
  configuring it ..." (`0x23F566`) → "Geometry
  Desc:" + hex dump → HPB/TW lines bila flag →
  per mode 0/2/3 "ufs_aio_get_lu_cfg_size: lun %d",
  d_segment_size, b_allocation_units_size,
  q_total_raw_device_capacity, d_num_alloc_units
  (plus log TW/HPB adjustment §4.2) → "new
  Configuration Desc:" + hex dump sepanjang
  ef+8*f0 → "new UFS configuration done" atau
  "err: ufs_aio_configure_new_ufs fail" dengan
  sebelumnya "read geometry desc error: %d" /
  "write conf desc error: %d (0x%x)" bila itu
  penyebabnya. Lock gagal: hanya "fail" generik,
  tanpa baris lock khusus.
- **Retry**: seluruh urutan probe berulang (tanpa
  descriptor-length/provision ulang); akhir
  "err: retry number exceeded (reinit host)".
- **Tanpa log host**: hanya durasi sampai notify
  SYNC (configure+reinit menambah detik–menit),
  SYNC tidak datang + diam permanen pada hang,
  dan sesudah sukses info storage/LU yang mungkin
  berubah. Tidak ada status error khusus configure
  ke host di kode ini.

## 8. Pengecualian eksplisit (99%)

- Nol uji perangkat run ini; tidak ada config/
  geometry/log unit brick yang dibaca. Semua vonis
  pemicu adalah syarat kode, bukan klaim unit
  memenuhinya.
- Nama field descriptor/atribut (bBootEnable,
  bConfigDescrLock, memory-type, provisioning,
  HPB/TW) inferensi UFS standar + string log;
  yang fakta adalah offset, byte, dan cabangnya.
  Semantik/persistensi lock dan atomisitas write
  device tidak dibuktikan offline.
- Satuan timeout 55 dtk inferensi timer brutal42;
  hitungan retry 4 dan urutan cabang fakta kode.
- Force provision mati di jalur init berdasar
  brutal20/40 (caller storage-ctrl tidak ada di
  DA1 init); struct-escape/`blx` ops belum tertutup
  formal. Bila force bisa disetel sebelum init,
  force==1 memaksa configure dan force==2
  melewatinya — di luar sesi biasa.
- Tabel quirk vendor `0x208F6C` tidak diaudit
  isinya; bit31 `hba+0x24` diperlakukan apa adanya.
  RPMB/clear-WP sesudah init tidak diaudit ulang
  (brutal42 §5.4).
- Build DA1 unit bisa beda dari acuan
  `fd05df0a…`; offset/nilai milik build ini.

**Vonis akhir brutal43: configure_new_ufs adalah
tulis persisten pra-SLA yang terpicu oleh tiga
syarat sederhana — bBootEnable/device-desc gagal,
active/boot LU tidak memenuhi hitungan, atau
salinan boot-LU tidak cocok — dan sesudah geometry
terbaca tidak ada validasi sebelum configuration
descriptor hasil hitungan (LU0/LU1 boot mem-type 3,
LU2 mati, LU3 sisa, LU4–7 mati) ditulis lalu
dikunci atribut 4=1, maks 4× per sesi dengan hang
bila baru sukses di kali ke-4. Risiko sesi pemicu
nyata: layout lama bisa diganti karena pemicu
transient, lock bisa menutup undo, dan tanpa log
framed/UART2 host tidak bisa membedakan sesi
read-only dari sesi yang sudah menulis. Bukti
offline tidak menentukan apakah unit brick anonim
memenuhi pemicunya.**
