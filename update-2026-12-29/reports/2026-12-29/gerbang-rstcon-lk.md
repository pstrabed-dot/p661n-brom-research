# Gerbang (a) BOOT_MISC0 — RST_CON retention, audit offline 29 Des 2026

Pertanyaan: apakah RST_CON `0x1001a108` bit0 (retention BOOT_MISC0 `0x1001a080`)
disetel pada jalur boot normal preloader/LK P661N, atau hanya saat
`mtk_set_boot_mode`? Kalau bit0 sudah 1 sebelum sesi host, tulis USBDL_FLAG
dari host (whitelist usbdl) bertahan sesudah reset. Kalau tidak, lead mati
dari host di unit brick.

## Bahan (terverifikasi hash)

- Preloader P661N build `20250106-150845`:
  `preloader_b_143_8ysh.img`, 4.194.304 byte,
  sha256 `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`.
- LK P661N: `lk_b_135_88ez.img`, 2.097.152 byte,
  sha256 `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a`.

## LK: struktur terbongkar, bukan terenkripsi

Header MTK berantai (magic `0x58881688`):

| offset file | nama | ukuran payload |
|---|---|---|
| `0x0` | `lk` | `0x1058b4` |
| `0x105ac0` | `cert1` | `0x6c5` |
| `0x106390` | `cert2` | `0x3d6` |
| `0x106970` | `lk_main_dtb` | `0x2ebbf` |
| `0x135730` | `cert1` | `0x6c5` |
| `0x136000` | `cert2` | `0x3d6` |

Payload `lk` di file `0x200`, kode polos tidak terkompresi: stub ARM32 di
awal (vector `b` di `0x200..`, load addr `0x48200000` dari literal pool file
`0x270..0x27c`), lalu Thumb-2. Scan cepat sebelumnya gagal karena mencari
literal/movz AArch64; LK ini ARM32/Thumb-2 dan alamat MMIO dibangun
`movw`+`movt`.

### Penulis register target di LK: nol

- Literal 4-byte (aligned maupun tidak) dalam rentang
  `0x1001a000..0x1001a1ff`: **nol** di seluruh file LK.
- `movw`/`movt` Thumb dengan imm `#0xa080/#0xa100/#0xa108/#0xa000/#0x444c`:
  **nol**.
- Semua situs `movt #0x1001` (16 situs, enumerasi linear Thumb) terdaftar
  dan terperiksa konteksnya. Isinya hanya:
  - `0x1001a088` (BOOT_MISC0+8): baca bit0 di file `0x21b86`, dan
    `bic #1` + tulis balik di file `0x21baa` dan `0x21cda`. Ini register
    tetangga, bukan BOOT_MISC0/RST_CON.
  - `0x10017078/0x1001707c/0x10017008`: WDT (file `0x5a330..0x5a652`).
  - `0x10012ae8/0x10012bf0/0x10012cf0`: tabel/dump (file `0x194de..`).
  - Satu situs tabel halfword terindeks (file `0x4834`).
- String `SEC_USBDL`, `sec_usbdl_enabled`, `susbdl config in preloader`
  ada (file `0xc9d18..0xcaef8`), tapi tidak ada penulis
  `0x1001a080/0x1001a100/0x1001a108` di LK.

**Terbukti (keyakinan tinggi): LK P661N tidak pernah menulis RST_CON,
MISC_LOCK, maupun BOOT_MISC0.** Jadi LK tidak bisa menyelamatkan gerbang
(a); dan di unit brick LK toh tidak tercapai.

## Preloader: satu-satunya penulis adalah mtk_set_boot_mode

Literal dalam rentang `0x1001a000..0x1001a1ff` di seluruh preloader hanya:

- file `0x35a0c` = `0x1001a100` (MISC_LOCK)
- file `0x35a10` = `0x1001a108` (RST_CON)
- file `0x35a14` = `0x1001a080` (BOOT_MISC0)
- file `0x688d8`, `0x688e8` = `0x1001a080` (tabel whitelist usbdl host)
- Register tetangga `0x1001a010..0x1001a058`, `0x1001a110`, `0x1001a114`
  di pool file `0x401ac..0x40394`; konteksnya fungsi dump/print
  (file `0x401e0..`, baca `0x1001a110/0x1001a114` lalu print), bukan tulis
  RST_CON.

`movw/movt` Thumb `#0xa080/#0xa088/#0xa100/#0xa108/#0xa000/#0x444c` di
preloader: nol, kecuali `movw r2,#0xad98` di dalam fungsi itu sendiri
(file `0x359e4`).

Fungsi `mtk_set_boot_mode(mode=r0, timeout=r1)`, file `0x359c4`
(pool literal `0x35a0c/0x35a10/0x35a14`), disassembly inti:

```
0x359dc cbz  r0, 0x359e2        ; mode=0 -> bit download tidak disetel
0x359de orr  r3, r3, #1
0x359e2 ldr  r1, [pc,#0x28]     ; 0x1001a100 MISC_LOCK
0x359e4 movw r2, #0xad98
0x359e8 ldr  r0, [pc,#0x24]     ; 0x1001a108 RST_CON
0x359ea orr  r3, r3, #0x44000000
0x359ee orr  r3, r3, #0x4c0000  ; r3 |= 0x444c0000
0x359f2 str  r2, [r1]           ; MISC_LOCK = 0xAD98 (unlock)
0x359f4 ldr  r2, [r0]
0x359f6 orr  r2, r2, #1
0x359fa str  r2, [r0]           ; RST_CON |= 1
0x359fc movs r2, #0
0x359fe str  r2, [r1]           ; MISC_LOCK = 0 (relock)
0x35a00 ldr  r2, [pc,#0x10]     ; 0x1001a080 BOOT_MISC0
0x35a02 str  r3, [r2]
0x35a04 bx   lr
```

Dua entry wrapper: file `0x359bc` = `bl 0x45a60` (tulis `0x1971` ke
`0x10007008`, WDT restart) lalu jatuh ke `0x359c4`; file `0x359c0` =
`bl 0x45a5c` (`bx lr`) lalu jatuh ke `0x359c4`.

### Semua pemanggil (enumerasi BL linear)

| situs BL | entry | argumen/konteks |
|---|---|---|
| file `0x2af38` | `0x359c4` | `r0=0, r1=0`; fungsi file `0x2af20`, dipanggil file `0x8e54` sesudah `blx` tabel — jalur jump DA |
| file `0x2af9a` | `0x359c4` | `r0=0, r1=0`; fungsi file `0x2af80`, dipanggil file `0x2ba8e` lalu `bl 0x35ec4` — jalur jump LK |
| file `0x3ca8a` | `0x359c4` | `r1=r0` (mode=timeout=input), lalu print + assert-style `0xa0a` |
| file `0x6494`, `0x676e`, `0x36ae2` | `0x359bc` | loop delay `0x12c` + cek `bl 0x7534` — jalur tunggu/reset |
| file `0x2805a`, `0x28182`, `0x28226` | `0x359bc` | konteks dump I2C (`Trans_len=...` string pool file `0x28288..`) — jalur error |

Tidak ada pemanggil di jalur init awal preloader sebelum download loop
yang teridentifikasi. Dua pemanggil mode-0 yang jelas adalah jump DA dan
jump LK: `mtk_set_boot_mode(0,0)` menulis BOOT_MISC0 `0x444cFFFC`
(bit download dibersihkan) tepat sebelum serah kendali. Di unit brick yang
parkir menunggu DA, jump itu belum terjadi.

## Nilai default RST_CON: tidak ketemu di source publik

Source publik yang ditemukan (kaeru, board Huawei/Motorola) selalu
melakukan urutan eksplisit yang sama — unlock `0xAD98`, `RST_CON |= 1`,
relock, tulis BOOT_MISC0 — dan tidak pernah mengasumsikan bit0 sudah 1.
Tidak ada datasheet/source MediaTek publik yang menyatakan nilai reset
RST_CON MT6833. Urutan unlock-set-relock yang wajib di semua implementasi
adalah inferensi lemah bahwa bit0 tidak boleh diasumsikan sudah ter-setel.

## Vonis gerbang (a)

**Tetap terbuka secara bukti, condong gagal secara inferensi.**

Terbukti (keyakinan tinggi):
- LK tidak menulis RST_CON/MISC_LOCK/BOOT_MISC0 sama sekali.
- Di preloader, satu-satunya penulis RST_CON adalah `mtk_set_boot_mode`;
  pemanggil teridentifikasinya jalur jump DA, jump LK, tunggu/reset, dan
  error — bukan init boot normal sebelum download loop.
- Di unit brick yang menunggu DA, tidak ada bukti `mtk_set_boot_mode`
  sudah berjalan sebelum sesi host, jadi tidak ada bukti bit0 sudah 1.

Inferensi (keyakinan sedang):
- Nilai reset RST_CON bit0 kemungkinan 0; semua implementasi publik
  menyetelnya eksplisit dengan lock key, yang tidak perlu bila default-nya
  1 dan bertahan.
- Karena itu tulis BOOT_MISC0 dari host lalu reset WDT kemungkinan besar
  **tidak** bertahan: gerbang (a) gagal dari host.

Yang masih bisa membalikkan vonis ini hanya bukti perangkat: baca nilai
awal BOOT_MISC0 via usbdl read32 (read-only, whitelist) memberi baseline,
tetapi RST_CON sendiri di luar whitelist host sehingga bit0 tidak bisa
dibaca langsung dari host. Penutup definitif tetap uji tulis, yang
ditahan sampai sesudah capture Phoenix.
