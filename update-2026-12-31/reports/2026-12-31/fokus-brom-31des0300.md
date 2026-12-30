# Fokus tunggal pintu BROM 0x0003 P661N — 31 Des 2026 03.00 WIB

Scope terkunci: hanya cara masuk BROM murni PID `0x0003`
(cmd-enabled bila bisa dibedakan) untuk Itel P55 5G P661N
MT6833, UBL off, unit matot mentok preloader PID `0x2000`.
Full software/offline. Tidak membahas DA/SLA sesudah BROM,
unbrick umum, Phoenix/Carlcare, donor, hardware/test point,
kontak orang, atau sentuh perangkat. TXWIN/EP0 hanya dinilai
sebagai mekanisme parkir BROM spesifik, tanpa PoC.

Bahan dibaca run ini: `~/memory/topics/aio-hardbrick.md`,
`~/memory/topics/aio-brom-research-ledger.md`,
`brutal92-gabungan.md`, `brutal92-platform.md`, enam laporan
`brutal93-*.md` yang tersedia, plus laporan pintu BROM lama
yang dirujuk ledger (`brutal5-bootrom.md`,
`brutal5-preloader-reset.md`, `brutal17-wdt.md`,
`alternatif-masuk-brom.md`, `brom-fallback-web.md`).
Sumber web primer dibuka/dicek ulang 31 Des 2026 WIB.
Label: **[FAKTA]** file/log/kode yang dibaca langsung,
**[EKSTRAP]** ekstrapolasi SoC saudara ke MT6833,
**[INFER]** inferensi, **[KLAIM]** vendor/panduan tanpa log
PID awal `0x0003` + model + hasil.

## Vonis

**Tidak ada cara baru masuk BROM `0x0003` yang terbukti,
dan tidak ada kandidat software baru yang bertahan.**
Satu-satunya mekanisme parkir yang nyata di kode BootROM
saudara tetap yang lama: header preloader di boot LU aktif
tidak terbaca / GFH tipe-8 tidak ditemukan, sehingga
`check_brom_cmd_disabled()` tidak mengunci dari GFH dan
keputusan USBDL (key/flag/auto) tercapai. Dari keadaan
unit sekarang — preloader hidup di `0x2000`, artinya header
terbaca dan preloader jalan — tidak ada pemicu software
terbukti yang membuat header itu tidak terbaca pada boot
berikutnya. Semua pemicu lain (download key, flag
BOOT_MISC0, auto-detect, UART, reset/WDT/assert, timing
enumerasi, slot fallback, magic state) berada **sesudah**
gerbang locked di urutan keputusan, atau bermuara loop
balik ke preloader.

Dua penajaman baru run ini, keduanya penyempitan, bukan
pintu baru:

1. **[FAKTA, cek offline run ini]** Image boot LU acuan
   `preloader_b_143_8ysh.img` (4.194.304 B, sha256
   `44a9722d…717d9`, cocok hash ledger) hanya memuat
   **satu** rantai GFH: magic `MMM\x01` tepat 5 record di
   `0x1000, 0x1038, 0x1044, 0x10a8, 0x10bc`
   (tipe 0,1,7,2,8), `UFS_BOOT` hanya di offset 0, dan
   byte nonzero terakhir di `0x6a994`. Jadi **tidak ada
   salinan kedua preloader di dalam boot LU yang sama** —
   unknown intra-LU dari `brom-fallback-web.md` tertutup
   untuk image ini. Fallback salinan kedua ala MT8163V
   eMMC tidak berlaku di sini.
2. **[FAKTA, baca GFH run ini]** GFH tipe-7 (GFH_BROM_CFG)
   di `0x1044`, size 100: `cfg_bits` (+8) = `0x90`
   (bit4 + bit7), byte `+0x52/+0x53/+0x54` = `0/0/0`
   (bukan `'R'`/`'U'`), field `+0x58` = `0x1388`.
   GFH tipe-8 di `0x10bc`, size 48: field `+0x2c`
   (file `0x10e8`) = `0xc975e033` persis
   `m_cmd_mode_permanent_dis`. Artinya: yang mengunci
   pintu BROM unit ini adalah permanent-disable tipe-8,
   **bukan** disable UART/USB tipe-7 — dan bit4 tipe-7
   (auto-detect disable menurut header publik U-Boot)
   berarti bila GFH8 saja yang hilang sedangkan GFH7
   tetap terbaca, mode keputusan menyempit ke key+flag
   tanpa auto. Parkir tanpa tombol hanya masuk akal pada
   skenario header hilang total (GFH7 ikut absen, mode
   default 7 = key+flag+auto di dump saudara).

Jangan klaim bisa masuk BROM: nol log P661N/Transsion
MT6833 yang mulai di PID `0x0003` ditemukan, di ledger
maupun cek ulang run ini.

## Urutan keputusan BootROM — asumsi yang diserang

**[FAKTA dump saudara + EKSTRAP MT6833]** Sepuluh dump
BootROM publik segenerasi (MT6761/6765/6768/6771/6789,
MT6853/6855, MT6877, MT6893/6895; katalog Zenofex,
MT6833 absen) bentuknya identik, dibedah di
`brutal5-bootrom.md`:

1. Muat header BL dari boot LU aktif.
2. `check_brom_cmd_disabled()`: efuse bit8 → locked
   `0x8000`; GFH tipe-8 `+0x2c == 0xc975e033` → locked
   `0x4000`; GFH tipe-7 `'R'`/`'U'` → bit UART/USB mati.
   Locked → langsung muat+jump preloader. Keputusan
   UART/USBDL **tidak dicapai**; download key, flag
   BOOT_MISC0, auto-detect, dan handshake host tidak
   dibaca sama sekali.
3. Tidak locked → jendela handshake UART ±150 ms
   (bila `'R'` tidak setel), lalu keputusan USBDL:
   key tertekan → mode key; else BOOT_MISC0 valid
   (magic `0x444c`, bit0=1, bit1=0) → mode flag; else
   auto (stub `return 1` di dump saudara) → mode auto.
   Enumerasi USB sukses + handshake dalam timeout
   (default 40 dtk, lantai 3 dtk) → parkir cmd.
   Timeout/enumerasi gagal → muat preloader.
4. Muat preloader gagal sesudah locked → fatal:
   counter + trigger WDT reset + hang. Loop reset,
   **bukan** parkir BROM.

Koroborasi publik independen untuk langkah 2:
dekompilasi `check_brom_cmd_disabled()` MT6761 di blog
shomy (efuse bit8, GFH8 `0xc975e033` → locked kode
`0x4000`, GFH7 `'R'`/`'U'`, lalu "later on the BootROM
checks whether USBDL is allowed"), dan diff preloader
lama/baru di perangkat itu membuktikan flag GFH inilah
yang mengunci BROM USBDL sesudah update firmware:
https://itssho.my/blog/article/unlocking-kyocera-ky42c
Katalog dump (nol entri mt6833, dicek ulang brutal92):
https://github.com/Zenofex/SoC-BootROMs/tree/main/mediatek

Sisa ketidakpastian urutan ini hanya satu dan sudah
dinyatakan ledger: dump BootROM MT6833 persis tidak ada
publik, jadi langkah 2–4 untuk MT6833 adalah
ekstrapolasi 10/10 SoC saudara tanpa pengecualian.
Keyakinan urutan berlaku di MT6833: **±95%**.
Uji falsifikasi offline yang membedakannya: dump
BootROM MT6833 asli (atau MT6835/6878 segenerasi yang
belum ada) yang menunjukkan pemanggil
`check_brom_cmd_disabled` sesudah keputusan USBDL,
atau cabang locked yang tetap membaca flag/key.
Selama dump itu tidak ada, kandidat yang mensyaratkan
urutan berbeda tidak punya massa.

## Per kandidat: vonis, keyakinan, falsifikasi offline

### 1. Header tidak terbaca / GFH8 absen — mekanisme HIDUP, pemicu software MATI

- Mekanisme **[FAKTA saudara]**: header NULL →
  `get_bl_gfh(8)` NULL → locked hanya bila efuse bit8
  setel; mode default 7, auto selalu terpilih, host
  enumerasi+handshake → parkir cmd-enabled. GFH8
  absen tapi GFH7 ada (mis. versi `half[0xe]!=0`
  sehingga tipe 8 tidak dikembalikan) → tidak locked,
  tapi mode = `byte[0x52]|3`; di P661N byte itu 0 dan
  bit4 cfg `0x90` setel, jadi key+flag saja, auto mati.
- Kenapa tidak terjangkau dari `0x2000`: unit sekarang
  membuktikan header terbaca + GFH8 ada (preloader
  jalan; image stok `0x10e8 = 0xc975e033`). Mengubah
  keadaan itu butuh penulis header/boot-LU dari host
  pra-auth — tidak ada di permukaan preloader yang
  sudah disisir (whitelist memori hanya WDT +
  BOOT_MISC0 4 B + SRAM baca; protokol whitelist
  sempit). Force-BROM pola tombol adalah penulis
  desainnya, tapi tulis `0x800` gagal lookup karena
  GPT user LU tidak punya entri preloader (ledger,
  mati bersyarat — tidak dibuka ulang).
- Syarat tambahan yang sering dilupakan: kalaupun
  header hilang, efuse bit8 unit ini **belum diketahui**
  (tidak terjangkau whitelist baca preloader). Efuse
  setel → tetap locked → load gagal → fatal loop,
  bukan parkir cmd-enabled. Jadi "header hilang =
  BROM cmd-enabled" belum terbukti bahkan sebagai
  mekanisme untuk unit ini; yang terbukti hanya
  "header hilang = gerbang GFH gugur".
- Keyakinan: mekanisme di saudara **tinggi (±95%)**;
  pemicu software dari keadaan sekarang **tidak ada
  yang terbukti (rendah, <5% ada yang belum ketemu
  di permukaan yang sudah disisir)**.
- Falsifikasi offline: (a) dump BootROM MT6833
  menunjukkan header NULL tetap locked / tidak ada
  auto; (b) sebaliknya, penulis header pra-auth di
  binary preloader acuan yang belum terpetakan
  (caller `partition_write` ke region boot dari
  handler host) — scan caller itu sudah jadi bahan
  ledger dan hasilnya nol; temuan satu caller saja
  menghidupkan kandidat ini.

### 2. Download key / combo — MATI (di belakang locked)

Key hanya dibaca di keputusan USBDL langkah 3, yang
tidak dicapai saat locked. Konsisten dengan log:
combo di P661N dan X6711 (MT6833 se-vendor) selalu
`0x2000`, bukan `0x0003` (ledger `alternatif-masuk-brom`).
String "download keys are pressed" di preloader P661N
dead string tanpa xref. Keyakinan **tinggi**.
Falsifikasi: log sesi Transsion MT6833 mulai
`pid_0003` hanya dengan combo, atau dump MT6833
menunjukkan cek key sebelum locked-check.

### 3. Flag BOOT_MISC0/USBDL — MATI (di belakang locked + retention)

Flag hanya dibaca langkah 3; locked melompatinya.
Dua gerbang independen sudah di ledger (RST_CON
retention tidak terbukti setel dari host; permanent-
disable mendahului pembacaan flag). Tidak dibuka
ulang. Keyakinan **tinggi (±90–95%)**.
Falsifikasi: dump MT6833 menunjukkan flag dibaca
sebelum/selain locked-check.

### 4. Auto-detect / timing enumerasi USB — MATI sebagai pemicu

Auto adalah mode di dalam keputusan USBDL, bukan
jendela sebelum preloader. Saat locked, BootROM tidak
pernah enumerasi `0x0003` untuk "ditangkap" host:
enumerasi yang terlihat selalu preloader `0x2000`
(jendela handshake preloader ±2,5 dtk, bukan BROM).
Host yang menunggu lebih awal/cepat tidak mengubah
keputusan; timing hanya menentukan sukses handshake
**sesudah** parkir tercapai (timeout default 40 dtk
di saudara). Klaim panduan "tangkap jendela 1–2 detik
BROM" adalah **[KLAIM]** generik model lain, gugur
untuk konfigurasi locked ini. Keyakinan **tinggi**.
Falsifikasi: capture enumerasi P661N yang menunjukkan
`0e8d:0003` sesaat sebelum `2000` pada boot normal.

### 5. UART BROM — MATI (di belakang locked; tipe-7 bukan penghalangnya)

Jendela UART ±150 ms ada di saudara dan GFH7 P661N
tidak memasang `'R'` (byte `+0x53`=0, cek run ini),
jadi secara konfigurasi UART tidak dimatikan GFH7.
Tetap mati: locked-check mendahului keputusan UART
persis seperti USB. Ini menutup varian "lewat UART
saja" tanpa perlu membahas akses fisik UART.
Keyakinan **tinggi (±95%, ekstrapolasi urutan)**.
Falsifikasi: dump MT6833 dengan keputusan UART
sebelum locked-check.

### 6. Reset/WDT/assert/fatal — MATI (loop ke 0x2000)

Semua jalur reset preloader terpetakan
(`brutal5-preloader-reset.md`, `brutal17-wdt.md`):
SWRST cmd `0x95`/whitelist, WDT timeout 10 dtk,
assert→fatal→hang→WDT reset, PMIC power-off. Hasilnya
satu dari: boot ulang header terbaca → locked →
`0x2000`; power-off → bangun charger/pwrkey → sama;
hang ter-kick → tidak reset. BootROM tidak menghitung
crash preloader; tidak ada cabang "WDT expire →
parkir cmd" di main/keputusan saudara; load-gagal
sesudah locked = fatal reset loop. Reset reason
(WDT latch bit13, boot-reason PMIC/RTC) hanya
klasifikasi untuk preloader/LK, tidak dibaca keputusan
USBDL. Keyakinan **tinggi**.
Falsifikasi offline: cabang di dump saudara/MT6833
yang memetakan reset-reason tertentu ke parkir cmd,
atau penulis state reset di preloader yang dibaca
BootROM selain BOOT_MISC0.

### 7. Slot / boot LU fallback — MATI sebagai pintu BROM

- Antar-LU: UFS hanya menyajikan satu Boot LU aktif
  (`bBootLunEn`, ditulis bootctrl Android, bukan
  BootROM); nol kasus publik fallback otomatis antar
  boot LU MTK (`brom-fallback-web.md`, ±85% parkir
  bila header LU aktif rusak — tapi itu skenario
  header rusak kandidat 1, bukan pemicu).
- Intra-LU: **tertutup run ini** — satu rantai GFH,
  satu `UFS_BOOT`, nol salinan kedua di image 4 MiB.
- Retry-slot preloader (successful=0, retry habis →
  slot sebelah) adalah fallback **preloader/LK antar
  power-cycle**, hasilnya boot slot sebelah atau tetap
  `0x2000`, bukan parkir `0x0003`. Di luar pintu BROM.
Keyakinan **tinggi** untuk image acuan; sisa: image
unit matot diasumsikan layout stok sama.
Falsifikasi offline: image boot LU P661N varian lain
dengan rantai GFH kedua / `UFS_BOOT` kedua.

### 8. Magic state MT6855/MT6789 — MATI di unit, kemungkinan tidak ada di MT6833

Cabang state keamanan SRAM ter-encode yang langsung
ke handler cmd hanya ada di 2 dari 10 dump, tetap
**sesudah** locked-check, penulis state tidak
ditemukan sebagai store langsung. Bukan penembus
permanent-disable di SoC mana pun yang dibedah.
Keyakinan **tinggi** gugur untuk unit locked.
Falsifikasi: dump MT6833 memuat cabang ini **sebelum**
locked-check (dua syarat sekaligus).

### 9. TXWIN/EP0 sebagai pemarkir BROM — TIDAK ADA mekanisme spesifik

Dinilai hanya tiga bentuk parkir yang mungkin, tanpa
PoC: (a) tulis BOOT_MISC0 + reset — flag tidak dibaca
saat locked (kandidat 3), jadi primitif tulis RAM
tidak mengubah hasil; (b) rusak header di storage —
butuh rantai kontrol-aliran + penulis storage pra-auth
yang belum terbukti (ledger: primitif kode saja,
rantai belum), jadi ini kandidat 1 dengan pemicu
belum terbukti, bukan mekanisme parkir tersendiri;
(c) lompat langsung ke handler cmd BootROM dari
preloader — nol bukti alamat entry/state BootROM yang
bisa dimasuki ulang sesudah preloader jalan di bahan
lokal maupun dump saudara (handler cmd dipanggil dari
main BootROM dengan state keputusan yang sudah
dibangun; tidak ada jalur re-entry terpetakan).
Keyakinan **tinggi** bahwa TXWIN saat ini bukan
jawaban pintu BROM; ia tetap lead kelas lain di
ledger, di luar scope laporan ini.
Falsifikasi offline: peta re-entry BootROM dari dump
saudara (entry + state yang harus valid) yang bisa
dipenuhi dari konteks preloader, atau rantai
storage-write pra-auth yang terbukti di emulasi.

### 10. Log publik Transsion MT6833 mulai 0x0003 — NOL

Cek ulang run ini + brutal92-platform (30 Des
±19:45 WIB): nol log `pid_0003` itel/Infinix/Tecno
MT6833. Yang ada: **[LOG bukan Transsion]** Xiaomi
evergo/Redmi Note 10 5G MT6833 `vid_0e8d&pid_0003`
config SBA/SLA/DAA True (31 Jan 2024) —
https://forum.gsmhosting.com/vbb/f970/28-01-24-umtv2-umtpro-ultimatemtk2-v1-1-infinix-tecno-itel-preloader-mode-3259702/index2.html
— membuktikan MT6833 sebagai silikon bisa parkir
BROM pada konfigurasi vendor lain, tidak membuktikan
pintu di konfigurasi Transsion locked. **[KLAIM]**
UMT v3.2 "BROM exploit MT6833" mensyaratkan test
point + dongle, model teruji Oppo saja, nol log
Transsion:
https://gsmmeta.com/news/umt-mtk-v32-released-03-03-2026-download-link
Klaim vendor lain (Cheetah/TSM/MDMFixTool/UnlockTool)
tetap **[KLAIM]** tanpa log PID awal `0x0003` + model
P661N + hasil. Keyakinan **tinggi** untuk material
publik terindeks; celah grup privat/tak terindeks
dinyatakan apa adanya.
Falsifikasi: satu log sesi saja yang memenuhi
`pid_0003` awal + model Transsion MT6833 + hasil,
tanpa test point.

## Ringkasan tabel

| Kandidat pintu | Vonis | Keyakinan |
|---|---|---|
| Header tak terbaca/GFH8 absen | Mekanisme nyata, pemicu software dari 0x2000 tidak terbukti; efuse unit tak diketahui | Mekanisme ±95%, pemicu <5% |
| Download key/combo | Mati, di belakang locked | Tinggi |
| Flag BOOT_MISC0 | Mati, dua gerbang | ±90–95% |
| Auto/timing enumerasi | Mati sebagai pemicu | Tinggi |
| UART | Mati, di belakang locked | ±95% |
| Reset/WDT/assert | Loop ke 0x2000 | Tinggi |
| Slot/boot LU fallback | Bukan pintu; intra-LU tertutup run ini | Tinggi |
| Magic state 6855/6789 | Mati di unit locked | Tinggi |
| TXWIN parkir BROM | Nol mekanisme spesifik | Tinggi |
| Log publik Transsion 0003 | Nol; vendor = klaim | Tinggi (terindeks) |

## Vonis jujur akhir

Fokus di pintu BROM saja, jawabannya tetap: **belum
ada cara software terbukti masuk BROM murni `0x0003`
di P661N dari keadaan preloader `0x2000`.** Pintu itu
dikunci satu field GFH (`0xc975e033`) yang dibaca
BootROM sebelum semua keputusan download, dan
satu-satunya celah mekanismenya — header tidak
terbaca — tidak punya pemicu software yang terbukti
dari sesi preloader, ditambah efuse unit yang belum
diketahui kalaupun header hilang. Yang bisa mengubah
vonis ini hanya bukti kelas baru: dump BootROM
MT6833 asli dengan urutan keputusan berbeda, log
sesi Transsion MT6833 mulai `pid_0003` tanpa test
point, atau penulis header pra-auth yang terpetakan
di binary acuan. Di luar itu, mengulang combo/flag/
reset/timing adalah mengulang lead mati.
