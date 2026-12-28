# Bedah offline DA2 P661N: da peek/poke (24 Des 2026)

Offline murni. Tidak ada HP disentuh, tidak ada patch dibuat.
Pertanyaan: apakah handler peek/poke (baca/tulis RAM) ada di DA2 stok
P661N, opcode-nya apa, digerbang SLA atau tidak, base RAM DA2 berapa,
dan apakah poke ke `sla_verify`/flag realistis.

## Bahan dan identitas binary

- File DA utuh: `MT6833_2.bin`, 771152 byte,
  sha256 `fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`
  (identik dengan `MT6833_2-DA-TERBUKTI-P661N.bin`).
- Region DA2 di dalam file itu mulai offset `0x553F4`, panjang 421980
  byte (`0x6705C`), sha256 region
  `484627c1494f98398db156f990f79f83817ea41990aa60c3aa9d9552a753fbb0`.
  Verifikasi byte-per-byte: region di file utuh identik dengan
  `da2_region.bin` yang dibedah di Ghidra
  (`~/workspace/rea-cases/da2-sla-re/`).
- Base address RAM DA2 = **`0x40000000`**. Bukti: alamat muat region
  DA2 pada kontainer DA adalah `0x40000000` (DA1 di `0x200000`), dan
  `cmd_boot_to` DA1 meng-hardcode tujuan unduh `0x40000000`. Semua VA
  Ghidra DA2 = `0x40000000` + offset region.
  - `sla_verify` offset `0x10A4C` → RAM `0x40010A4C`
  - modulus SLA offset `0x4FF38` → RAM `0x4004FF38`
  - handler `devc_set_remote_sec_policy` offset `0x6950` → `0x40006950`

## Fakta kode

### 1. Tidak ada handler peek/poke generik; yang ada register read/write

Daftar string handler DA2 (`cmd_*`/`devc_*`, offset region
`0x4FB59`–`0x4FE87` dan `0x615F3`–`0x61657`) tidak memuat
peek/poke/mem_read/mem_write. String "peek" yang ada
(`0x60801` dst., `peek_large`/`peek_small`) adalah internal driver
UFS, bukan perintah host.

Padanan terdekat peek/poke adalah dua devctrl register:

| Handler | VA | Kode devctrl | String |
|---|---|---|---|
| `devc_ctrl_read_register` | `0x400065C8` | `0xE0003` | offset `0x4FE87`, xref dari `0x400065E4`/`0x40006628` |
| `devc_set_register_value` | `0x4000664C` | `0x20009` | offset `0x4FD09`, xref dari `0x40006666`/`0x40006682`/`0x400066B8` |

Semantik keduanya sempit: host mengirim 8 byte `{addr u32, value u32}`,
handler membaca/menulis **satu word 32-bit** di `addr`
(`ldr r3,[r3]` di `0x40006612`; `str r2,[r3]` di `0x400066AA`).
Bukan baca/tulis RAM sepanjang N byte seperti `mtk da peek/poke`.

### 2. Kedua handler tidak pernah terdaftar — tiga lapis gerbang

Registrasi perintah DA2 memakai linked-list registry. Dispatcher
major `FUN_40007160` dan dispatcher devctrl `FUN_400070B8` hanya
melayani kode yang ada di registry; kode tak terdaftar jatuh ke
sentinel (`0x10000`/`0xE0000`) dan dibalas `0xC0010003`
UNSUPPORTED_COMMAND. Ini cocok dengan bukti perangkat: pra-auth
UPLOAD/READ_DATA membalas `0xC0010003`.

- **Pra-auth** (`FUN_40011B68`, dipanggil dari init `0x40001CD0`):
  hanya terdaftar `0x10000` (handler `0x40004920`), `0x10009`
  (dispatcher devctrl `0x400070B8`), dan 4 devctrl:
  `0x40013`→`0x40006890`, `0x2000B`→`0x40006950`
  (SET_REMOTE_SEC_POLICY), `0x2000C`→`0x400067F0`,
  `0x40016`→`0x40006F54` (mengembalikan predikat SLA; inilah
  SLA_ENABLED_STATUS=1). Tidak ada register read/write.
- **Pasca-auth** (`FUN_40011888`): mendaftarkan 12 perintah major
  `0x10001`–`0x1000F` dan ±30 devctrl. Fungsi ini hanya dipanggil
  dari dua tempat (xref lengkap): `0x400069D0` di dalam
  `devc_set_remote_sec_policy` sesudah `sla_verify` mengembalikan 0,
  dan `0x40011BB0` pada cabang predikat `FUN_4004A974()==0` —
  cabang mati, karena predikat itu konstanta 1
  (`movs r0,#1; bx lr` di `0x4004A974`).
- **Bahkan pasca-auth, register handler tetap tidak didaftarkan.**
  Di dalam `FUN_40011888`:
  - `0xE0003` (read_register) hanya didaftarkan bila
    `FUN_4000BC5C() != 0` (call di `0x40011978`);
  - `0x20009` (set_register_value) hanya didaftarkan bila
    `FUN_4000BC58() != 0` (call di `0x40011986`).
  Kedua fungsi itu konstanta 0 di binary ini
  (`movs r0,#0; bx lr` di `0x4000BC54`/`0x4000BC58`/`0x4000BC5C`).
  Jadi kedua handler adalah kode mati dari sisi protokol:
  tidak terjangkau pra-auth maupun pasca-auth.

### 3. Andaipun terdaftar, alamat DA2 sendiri diblokir validator

Kedua handler memvalidasi alamat host sebelum akses:
read lewat `FUN_40011F60` (call `0x400065F8`), write lewat
`FUN_40011EFC` (call `0x4000668E`). Keduanya:

- hanya menerima alamat yang persis ada di tabel whitelist
  16 entri (pointer tabel write `0x40066CB0`, read `0x40066CF0`,
  dari `FUN_4004A980`/`FUN_4004A988`); di binary kedua tabel
  kosong — entri pertama `0xFFFFFFFF` (terminator), sisanya nol;
- secara eksplisit menolak entri `>= 0x40000000`
  (`cmp.w r3,#0x40000000; bcc` di `0x40011F9C`/`0x40011F38`),
  yaitu seluruh wilayah RAM DA2 sendiri termasuk `sla_verify`
  di `0x40010A4C` dan modulus di `0x4004FF38`.

Catatan jujur: tabel whitelist berada di wilayah yang mungkin
diisi runtime (mis. dari parameter hw-init). Isi runtime-nya tidak
terbukti dari bedah statis. Tetapi penolakan `>= 0x40000000` adalah
kode, bukan data — itu berlaku apa pun isi tabelnya.

### 4. Tidak ada flag SLA yang bisa dibalik sesudahnya

Gerbang SLA di DA2 ini berbentuk **peristiwa registrasi**, bukan
flag yang dicek per perintah. Dispatcher hanya memeriksa registry
(plus latch error sesi). Konsekuensinya: andaipun ada primitif
tulis RAM, membalik flag "SLA enabled" sesudah auth gagal tidak
mendaftarkan perintah apa pun. Yang harus terjadi adalah
`FUN_40011888` terpanggil, dan satu-satunya pemanggil hidupnya
adalah cabang sukses `sla_verify`. NOP cabang `sla_verify` di RAM
juga menuntut primitif tulis ke `0x40010A4C` sebelum auth — primitif
yang menurut butir 1–3 tidak disediakan protokol DA2 ini.

## Inferensi (dipisahkan dari fakta)

- `mtk da peek/poke` mtkclient pada DA xflash diduga memetakan ke
  devctrl register di atas (satu-satunya primitif alamat host di
  DA2 ini). Pemetaan persis sisi host tidak diverifikasi dari
  sumber mtkclient dalam bedah ini. Apa pun pemetaannya, di DA2
  P661N perintah itu akan dibalas `0xC0010003` karena handler-nya
  tidak terdaftar. Keyakinan: tinggi.
- Tabel whitelist kosong + predikat registrasi konstanta 0
  menunjukkan build Transsion ini memang sengaja mematikan
  register access. Keyakinan: tinggi untuk perilakunya, sedang
  untuk niatnya.

## Vonis

Hipotesis `da poke` **gugur untuk DA2 ini**, keyakinan tinggi.
Bukan karena SLA menggerbang tulis RAM secara khusus, melainkan
lebih mendasar: primitif baca/tulis RAM-nya tidak pernah
didaftarkan ke dispatcher — pra-auth tidak ada, pasca-auth pun
dimatikan predikat konstanta 0 — dan validatornya secara eksplisit
menolak wilayah RAM DA2 (`>= 0x40000000`) tempat `sla_verify`
berada. Uji perangkat `da peek` tidak perlu dijalankan; hasil
yang diramalkan kode adalah `0xC0010003`.

Yang tidak ditutup bedah ini: primitif tulis RAM lewat jalur lain
di luar registry DA2 (bug parser DA1/DA2, exploit BROM/preloader)
— itu wilayah riset CVE/bug yang sudah berjalan terpisah, bukan
`da poke`.
