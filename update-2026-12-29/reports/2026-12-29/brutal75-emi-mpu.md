# Brutal75 — Audit EMI MPU: region carveout armed sebelum DA1? (sisa E4 brutal74) — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
langkah eksekusi/flash/kirim/beli/login. Bahan: brutal74
§3 (sisa EMI MPU/DEVAPC-default, kelas E4), brutal72
(E4 queue stop non-gap). Verifikasi run ini ke binary
lokal preloader acuan sha256 `44a9722d…17d9`
(VA = file + `0x1FFF10`) dan DA1 2024 lokal sha256
`fd05df0a…3d02` (DA1 VA `0x200000`, len `0x51A18`).
Metode: sapu string, xref PIC pasangan
`ldr [pc,#imm]` + `add reg,pc` (target =
`add_addr+4+pool_val`, dikalibrasi xref main
`0x22B27A→0x25539B`), sapu literal register EMI,
disassembly Capstone fungsi EMI/dram_init/DA1-twin,
rantai caller `bl`. Audit mekanisme, bukan panel:
tidak ada titik digeser.

## Vonis

**Pemicu E4 "SLVERR EMI MPU pada chunk carveout
LK/ATF" — TERTUTUP.** Bukan karena default reset
diketahui, tapi karena keadaan itu **ditulis ulang
preloader sendiri pra-handshake**: di dalam
`platform_init` (dipanggil main `0x22AF5A`, jauh
sebelum `bldr_handshake 0x22B216`), `dram_init
0x22D264` (caller tunggal `0x236F7C`) tanpa syarat
memanggil penol-region `0x225FE8` lalu penulis-CTRL
`0x22601C`. Penol itu menulis 0 ke empat bank
register region `0x10226100/6200/6300/6400`
(masing-masing `0x80` byte), dan penulis-CTRL
menulis `0xFFFFFFFE` ke `EMI_MPU_CTRL 0x10226000`
(bit0 = 0, bit lain 1) lalu mencetaknya
(`[EMI] EMI_MPU_CTRL 0x%x` `0x252E49`, xref
`0x22602E`). Jadi pada tahap sesi DA, bank region
EMI MPU berisi nol hasil tulisan preloader — bukan
warisan BootROM/reset, bukan konfigurasi carveout
LK/ATF (reserve/load pemiliknya pasca-handshake,
brutal74 §2) — dan tidak ada kode pra-DA1 lain yang
menulis bank itu (total hanya 8 referensi literal
`0x10226000–0x10226FFF` di seluruh preloader,
semuanya di klaster fungsi EMI `0x225xxx`; nol di
`sec_init 0x23C704`, `gz_pre_init 0x226E84`, maupun
`tz_init 0x23FD04`). DA1 tidak meng-arm apa pun:
satu-satunya referensi literal bank itu di DA1
adalah `EMI_MPU_CTRL` di fungsi kembaran EMI
`0x2333AC` (caller `0x22F1D6`), yang hanya
`orr #0x10` pada CTRL (`0x2333E6–0x2333EE`) — bit4,
yang sudah 1 dari tulisan `0xFFFFFFFE` preloader —
tanpa satu pun literal/tulisan bank region
`0x10226100–0x10226840` dan nol string
`emi_mpu/EMI_MPU/SLVERR`. Opsi DOE
`emi_mpu_slverr` hanya mengatur bit1 bank
`0x10226800–0x10226840` dan **default-nya tidak
menyentuh apa pun** bila parameter absen/nilai lain
(§2) — bit itu tidak relevan bila tidak ada region
terprogram yang cocok. **E4 sendiri tetap terbuka**
untuk pemicu non-gap lain (LEN/CS/ZLP/EP brutal72/
36, DEVAPC-default); yang tertutup hanya pemicu
EMI-MPU-carveout yang ditambahkan brutal74 §3–4.
**Koreksi brutal74 §3**: klaim "nol xref kode ke
string EMI-MPU" gugur — sapuan PIC run itu meleset
offset `add pc`; xref sebenarnya ada dan fungsi
pengaturnya teridentifikasi penuh (§1–2).
**Pengaruh ke p(QMU)/0,85: nol geser** — massa
pemicu ini tidak pernah dihargai terpisah, E4 tetap
terbuka lewat pemicu lain, dan menutup satu pemicu
menghapus alasan menurunkan, bukan menaikkan titik.
**ΔU eksak 0,00pp; U tetap 0,6176377227799%,
B tetap 0,14025.**

## 1. String & xref PIC (fakta; koreksi brutal74)

String preloader (VA): `emi_mpu_slverr 0x252C55`,
`EMI SLVERR ENABLED 0x252C64`, `EMI SLVERR DISABLED
0x252C78`, `emi_isu 0x252C8D`, `emi_dcm 0x252CAB`,
`[EMI] EMI_MPU_CTRL 0x%x 0x252E49`, path sumber
`…/platform/mt6833/src/drivers/emi.c 0x252CC9`.
Hit `mpu/MPU` lain di preloader adalah PWRAP
(`pwrap mpu 0x258797`, `PMIF_SPI_PMIF_MPU_CTRL
0x25959E`), bukan EMI. DA1: nol string EMI-MPU/
SLVERR; hit `MPU/mpu` DA1 juga PWRAP
(`0x244E17/0x245575`).

Xref PIC terverifikasi (ldr→add, pool, target):

| String | ldr | add | pool val |
|---|---|---|---|
| `emi_mpu_slverr` | `0x2255F6` | `0x2255F8` | `0x2D659` (pool `0x2256E0`) |
| `EMI SLVERR ENABLED` | `0x225608` | `0x225612` | `0x2D64E` |
| `EMI SLVERR DISABLED` | `0x225630` | `0x225636` | `0x2D63E` |
| `emi_isu`/`emi_dcm` | `0x2259E2`/`0x225AAC` | `0x2259E4`/`0x225AB0` | — |
| `[EMI] EMI_MPU_CTRL` | `0x22602E` | `0x226032` | `0x2CE13` (pool `0x22603C`) |

Nol pointer absolut/relatif-ke-diri ke string itu
di seluruh file — memang murni PIC, dan rumus
target yang benar memakai alamat instruksi `add`,
bukan `ldr` (selisih 4–8 byte; di situlah sapuan
brutal74 meleset). Total pasangan PIC preloader
run ini 4747, kalibrasi cocok di main/tz/EMI.

## 2. Fungsi pengatur & caller (fakta disassembly)

**Setter SLVERR** — ekor fungsi init EMI besar
`0x22481C` (push `0x224820`, caller tunggal
`0x21F9A4` di wrapper `0x21F9A0`, caller wrapper
`0x21F77A`): sesudah pemrograman register EMI,
`0x2255F6` memuat nama `emi_mpu_slverr`, `bl
0x20802C` (lookup parameter DOE by-name; pola sama
untuk `emi_isu/emi_dcm`), `cbz r0,#0x22564C` —
**parameter absen = keluar tanpa menulis apa pun**.
Bila ada, `bl 0x23DD70` mengambil nilainya:
nilai `1` → loop `0x225614–0x225626` `orr #2` pada
tiap kata `0x10226800` s.d. sebelum `0x10226840`
(16 kata, pool `0x2256D8/0x2256DC`) + cetak
ENABLED; nilai `2` → loop `0x225638–0x22564A`
`bic #2` kata yang sama + cetak DISABLED; nilai
lain → keluar tanpa tulisan. Jadi yang diatur DOE
hanyalah bit1 bank `0x10226800–0x1022683C`;
default (absen/lain) = bit warisan apa adanya,
tidak dipaksa enable. Fungsi kembaran EMI
`0x2256EC` (caller `0x21F81A` dan `0x22D2D2`) juga
`orr #0x10` pada `0x10226804` dan `0x1022681C`
(`0x225976–0x22598A`, pool `0x225A60`) — bit4 dua
kata bank yang sama, bukan pemrograman region.

**Penol region + CTRL** — dua fungsi kecil:

- `0x225FE8`: `r2=0x10226100` (pool `0x226014`),
  `r1=0x10226180` (pool `0x226018`); loop menulis
  0 ke `[r2]`, `[r2+0x100]`, `[r2+0x300]`,
  `[r2+0x200]`, `r2+=4` sampai `r1`. Hasil: bank
  `0x10226100–0x1022617C`, `…6200–…627C`,
  `…6300–…637C`, `…6400–…647C` seluruhnya nol
  (4 bank × 32 kata; tata letak start/end/izin per
  region tidak terdecode, tidak perlu: semua nol).
- `0x22601C`: `r3=0x10226000` (pool `0x226038`),
  `mvn r2,#1` → `str 0xFFFFFFFE,[r3]`, lalu
  `ldr r1,[r3]` dan cetak `[EMI] EMI_MPU_CTRL 0x%x`
  via `0x23A48C`. Makna bit0 tidak bernama di
  binary; fakta yang dipakai hanya nilai tulisnya.
- `0x225722` di `0x2256EC`: `EMI_MPU_CTRL orr #0x10`
  (pool `0x225A04`) — bit4, sudah 1 sesudah
  `0xFFFFFFFE`.

**Caller & tahap boot**: `dram_init 0x22D264`
memanggil `bl 0x225FE8` (`0x22D2A0`) lalu
`bl 0x22601C` (`0x22D2A4`) pada titik konvergen
kedua cabangnya (`0x22D296 b 0x22D2A0` dan
fallthrough `0x22D29E`) — tanpa syarat di dalam
fungsi itu. Caller tunggal dram_init `0x236F7C`
berada di rantai `platform_init 0x235A50`, yang
dipanggil main `0x22AF5A` pra-handshake
(`bldr_handshake` baru `0x22B216`; sesi DA noreturn
di dalamnya, brutal74 §2). Sesudah penol/CTRL,
dram_init bercabang: jalur flag==1 memanggil
`0x2256EC` (`0x22D2D2`), jalur lain `0x233E58`
dst. — kedua jalur sesudah region dinolkan, dan
tidak satu pun menulis bank region (sapu literal
§3). Urutan terhadap DA1 tegas: **penolan region +
tulisan CTRL terjadi sebelum handshake, jadi
sebelum DA1 jalan**; reserve/load LK/ATF/TEE/SSPM
yang bisa meng-arm proteksi untuk pemiliknya ada
pasca-handshake normal-boot (`0x22B270` dst.) dan
tidak tercapai dalam sesi DA.

**DA1**: sapu kata DA1 untuk `0x10226000–
0x10226FFF` menghasilkan tepat satu literal,
`0x10226000` pool `0x233694`, dimuat `0x2333E6`
di fungsi kembaran EMI `0x2333AC` (caller tunggal
`0x22F1D6`): `orr #0x10` pada CTRL lalu dsb.
Fungsi yang sama meniru `orr #0x10` bank
`0x10226804/…81C` lewat aritmetika turunan
(`0x233632–0x233646`). Nol literal bank region,
nol penol/penulis region, nol string proteksi.
DA1 mewarisi region-nol preloader dan tidak
mengubahnya.

## 3. Kelengkapan sapu & batasnya (fakta vs inferensi)

- **Fakta**: referensi literal `0x10226000–
  0x10226FFF` di preloader tepat 8 instruksi
  `ldr [pc]`: `0x22560E/0x225632` (`0x10226800`),
  `0x225634` (`0x10226840`), `0x225722`
  (`0x10226000`), `0x225976` (`0x10226804`),
  `0x225FE8` (`0x10226100`), `0x225FEC`
  (`0x10226180`), `0x22601C` (`0x10226000`).
  Kata `0x10226800/40/26000/26100/26180` di file
  hanya muncul di pool-pool itu. Nol di
  `sec_init/gz_pre_init/tz_init` — celah brutal74
  §3 soal dua fungsi pra-handshake itu tertutup
  untuk jalur literal.
- **Inferensi (keyakinan sedang-tinggi)**: bank
  `0x10226100–0x1022647C` adalah register region
  EMI MPU (posisi tepat sesudah CTRL `0x10226000`,
  4 bank sejajar, dinolkan bersamaan CTRL ditulis
  dan dicetak) dan region serba-nol tidak cocok
  dengan alamat DRAM carveout mana pun
  (`0x48200000–0x49100000`), sehingga tidak ada
  SLVERR dari region terprogram pada chunk
  carveout. Nama register per bank dan semantik
  bit0 CTRL/bit1 bank `0x10226800`/bit4 tidak
  terbukti dari binary; vonis tidak bergantung
  pada nama itu, hanya pada "semua bank region
  ditulis nol pra-DA1 dan tidak ditulis lagi".
- **Sisa formal**: tulisan bank region lewat basis
  terhitung (register basis + offset, tanpa literal
  `0x10226xxx`) tidak bisa disingkirkan mutlak oleh
  sapu literal; tidak ada bukti ke arah itu, dan
  satu-satunya tulisan turunan yang ditemukan
  (DA1/preloader `orr #0x10`) menyentuh bank
  `0x102268xx`, bukan bank region. Kelas E18,
  bukan alasan menghidupkan kembali pemicu ini.
- **Default reset/BootROM**: tidak diketahui dan
  tidak lagi menentukan — region + CTRL ditimpa
  dram_init tiap boot pra-handshake, termasuk warm
  reboot. Yang tetap warisan-default adalah
  DEVAPC (init-nya pasca-handshake, brutal74 §2)
  dan bit1 SLVERR bila DOE absen; keduanya di luar
  vonis EMI-MPU ini.

## 4. Vonis event & pengaruh ke faktor

| Event | Status sesudah audit ini | Alasan ringkas |
|---|---|---|
| E4 pemicu SLVERR EMI MPU chunk carveout (brutal74 §3–4) | **tertutup** | region `0x10226100–0x1022647C` dinolkan `0x225FE8` + CTRL `0x10226000=0xFFFFFFFE` ditulis `0x22601C`, keduanya tanpa syarat di `dram_init 0x22D264` ← `platform_init` pra-handshake `0x22B216`; DOE `emi_mpu_slverr` default tidak menulis (`cbz 0x2255FE`), hanya bit1 `0x10226800–3C`; DA1 hanya `orr #0x10` CTRL `0x2333E6`, nol tulisan region |
| E4 queue stop non-gap (pemicu lain) | terbuka (tidak berubah) | LEN/CS/ZLP/EP + handler tanpa resume (brutal72/36) tidak tersentuh audit ini |
| E1 crash prosesor lain via carveout | tertutup (tidak berubah) | brutal74 §2; audit ini menambah: proteksi region-nya pun belum terprogram pada tahap DA |
| DEVAPC-default tahap DA | terbuka (tidak berubah) | init pasca-handshake; bukan EMI MPU, tidak diaudit ulang di sini |
| E18 mode tak terenumerasi | terbuka, satu butir gugur | butir "default EMI MPU tahap DA" brutal74 §5 gugur (keadaan ditulis preloader, bukan default); sisa: basis-terhitung formal, semantik bit, DEVAPC-default |

Diskriminator donor brutal74 (berhenti tepat di
batas carveout `0x48200000/0x48C00000` ⇒ proteksi
region) kini **tidak lagi menunjuk EMI MPU**; bila
teramati, kandidatnya menyempit ke DEVAPC-default/
E18. Interpretasi keadaan, bukan prosedur.

- **p(QMU)**: tidak berubah. Chunk gap/BootROM
  tidak melewati region EMI MPU terprogram mana
  pun menurut audit ini, tapi itu sudah premis
  p(QMU); tidak ada cabang HW baru yang gugur/
  lahir di wilayah gap.
- **0,85**: tidak digeser. Pemicu yang tertutup
  lahir sebagai pemindahan kelas dari E1 di
  brutal74 tanpa massa terpisah; E4 tetap terbuka
  dan plateau floor `[0,844309, 0,878082)` tetap
  bukan titik tetap (brutal72 §5).
- **S_b**: tidak berubah.
- **ΔU eksak 0,00pp; U = 0,6176377227799%,
  B = 0,14025 (tetap).**

## 5. Pengecualian eksplisit

- Semantik bit (CTRL bit0/bit4, bit1 bank
  `0x10226800`, `orr #0x10` kata `…6804/…681C`) dan
  tata letak per-region bank `0x10226100–…647C`
  tidak bernama di binary; identifikasi bank-region
  adalah inferensi posisi/pola, keyakinan
  sedang-tinggi, bukan datasheet MT6833.
- Sapu literal tidak menyingkirkan mutlak tulisan
  basis-terhitung ke bank region; nol bukti ke
  arah itu di kedua binary (E18 formal).
- Nilai DOE `emi_mpu_slverr` pada unit anonim
  tidak diketahui; vonis tidak bergantung padanya
  karena bit1 tanpa region terprogram tidak
  menghasilkan SLVERR carveout (inferensi §3).
- Semua offset milik build acuan preloader
  `44a9722d…` dan DA1 `fd05df0a…`; build unit bisa
  beda (0,90). Nol uji perangkat.

**Vonis akhir brutal75: pemicu E4 SLVERR EMI MPU
pada chunk carveout tertutup. Xref PIC yang
dikalibrasi ulang (target = alamat `add`+4+pool)
menemukan pengatur yang brutal74 nyatakan tidak
teridentifikasi: `emi_mpu_slverr 0x252C55` diakses
`0x2255F6` di ekor init EMI `0x22481C`, lookup DOE
`0x20802C` dengan `cbz 0x2255FE` — parameter absen
atau nilai selain 1/2 tidak menulis apa pun; nilai
1/2 hanya set/clear bit1 bank `0x10226800–
0x1022683C` (`orr/bic #2`, loop `0x225614/0x225638`).
Yang menentukan keadaan tahap DA adalah
`dram_init 0x22D264` di rantai `platform_init`
pra-handshake: tanpa syarat menolkan empat bank
region `0x10226100/6200/6300/6400` (`0x225FE8`) dan
menulis `EMI_MPU_CTRL 0x10226000 = 0xFFFFFFFE`
(`0x22601C`, cetak xref `0x22602E→0x252E49`),
sebelum `bldr_handshake 0x22B216` dan jauh sebelum
reserve/load LK/ATF pasca-handshake. Total hanya
8 referensi literal bank `0x10226xxx` di preloader
(nol di sec_init/gz_pre_init/tz_init) dan tepat 1
di DA1 (`orr #0x10` CTRL `0x2333E6`, nol tulisan
region, nol string proteksi). Jadi region carveout
LK/ATF tidak armed pada tahap DA1 — bukan warisan
default reset, melainkan sengaja dinolkan
preloader tiap boot — dan default DOE tidak
menghidupkannya. E4 tetap terbuka untuk pemicu
non-gap lain, DEVAPC-default tetap terbuka, butir
E18 "default EMI MPU" gugur. Pengaruh ke
p(QMU)/0,85/S_b nol geser; ΔU eksak 0,00pp, U tetap
0,6176377227799%, B tetap 0,14025. Keyakinan tinggi
pada xref/urutan boot/tulisan register
(disassembly + sapu literal run ini); keyakinan
sedang-tinggi pada identifikasi bank-region dan
ketiadaan SLVERR dari region serba-nol (inferensi
posisi/pola, bukan ukur MT6833).**
