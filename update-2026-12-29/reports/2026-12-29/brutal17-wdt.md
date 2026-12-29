# Brutal17 — Periode/state WDT preloader + DA1 P661N (29 Des 2026)

Offline murni, read-only. HP tidak disentuh, tidak flash, tidak
PoC/payload, unit brick anonim. Menutup sisa O2 brutal16
("periode WDT/pet preloader+DA1, sekarang penilaian") dan gerbang
WDT brutal9 §4. Bahan, hash dihitung ulang run ini:

- Preloader acuan `preloader_b_143_8ysh.img` 4.194.304 B,
  sha256 `44a9722d…717d9`, VA = file + `0x1FFF10`, Thumb-2.
- DA `MT6833_2.bin` 771.152 B, sha256 `fd05df0a…53d02`;
  DA1 file `0x39DC`, VA `0x200000`, len `0x51A18`.
- Dekode LENGTH: `mtk_wdt.ko` dari ramdisk `vendor_boot_141`
  acuan brutal13/14 (sha256 modul `59529f16…e078`), diekstrak
  offline run ini. Semua offset = VA kecuali disebut `.ko`.

Metode: sapu literal `0x10007000–0x100070FF` kedua binary,
sapu BL/B.W tiap 2 byte ke semua fungsi WDT, sapu word pointer
`target|1`, disassembly Capstone sendiri di semua situs.
Caller tidak langsung hanya yang teresolusi tabel (§5, §9).

## Vonis ringkas

**Periode WDT = 10 detik nominal, dan gerbang WDT untuk DA1
wrap GUGUR.** Preloader menyetel sendiri `LENGTH=0x5008`
(= key `8` | 10 << 11, dekode §3) dan mengaktifkan WDT secara
default sebelum handshake; pet terakhir sebelum jump DA di
`0x22AE3A`. DA1 lalu **mematikan WDT di init-nya sendiri**,
sebelum dispatcher: `main 0x20186E → 0x209E44 → ops+0x1C
(0x216428) → disable 0x2163F8` (MODE EN dibersihkan). Jadi
stream `cmd_boot_to` ±3 GiB brutal8/9 berjalan dengan WDT
**mati** — nol pet di loop recv (brutal9 §4) tidak lagi
menentukan apa pun, selama init DA1 tercapai. Sisa gerbang
wrap tetap decode DRAM/DMA/chunk penyeberang/isi dinamis;
WDT dicoret dari daftar itu. Untuk TXWIN: jendela
enum 8.000 ms + handshake 2.500 ms berjalan di loop yang
meng-pet tiap iterasi, jauh di bawah 10 detik — WDT bukan
gerbang TXWIN. Yang WDT tentukan hanya sesi preloader:
celah tanpa pet > ±10 detik di preloader (stall di tengah
perintah, assert/hang, load image tanpa pet) = reset SoC
kelas WDT, kembali ke preloader `0x2000` (ledger lama).
Keyakinan: kode/register/periode tinggi; state cmdline unit
brick dan perilaku counter HW persis = pengecualian §9.

## 1. Peta register (blok `0x10007000`, DTB `watchdog@10007000`)

| Offset | Nama (string dump PL) | Ditulis PL | Ditulis DA1 |
|---|---|---|---|
| `+0x00` | MODE, key `0x22000000` | mode_config `0x2457BC`, deglitch `0x245764`, disable `0x245940`, reset `0x245890` | deglitch `0x2161AC`, disable `0x2163F8`, reset `0x2162A8` |
| `+0x04` | LENGTH, key `8`, detik di bit ≥11 | `0x5008` di `0x245F10` + `0x2460AE` saja | **tidak pernah** (nol literal) |
| `+0x08` | RESTART = `0x1971` (pet) | `0x245970` | `0x216414` |
| `+0x0C` | STA/STATUS | dibaca `0x245718` | dibaca `0x2162BC` |
| `+0x10` | INTERVAL | hanya tabel dump `0x245E6C`, tidak ditulis | tidak disentuh |
| `+0x14` | SWSYSRST = `0x1209` | `0x2458F4` | `0x21637E` |
| `+0x18` | SWRST_STATUS (label inferensi) | OR `0x88001000` di `0x207E12` | — |
| `+0x20` | NONRST_REG | dibaca/digabung `0x245718` | — |
| `+0x24` | NONRST_REG2 / latch: bit13, field rst-from bit29–31, nibble reboot-mode | `0x2457BC` set bit13, `0x24592C`, `0x245990` baca | `0x216204/0x216294`, `set_reboot_mode 0x237EDE` |
| `+0x30/+0x34/+0x40/+0x44/+0x48` | LATCH_CTL dst (dump `0x245E58–0x245EAC`) | init `0x245F38` tulis `+0x78`, `0x245F90–0x245FC4` tulis `+0x80/+0x84/+0x40/+0xA0/+0xA8` | `+0x48` di reset `0x2162C4` |
| `+0x78…+0xA8` | REQ_MODE/REQ_IRQ_EN/DEBUG_CTL (string dump) | init1 saja | — |

Whitelist protokol PL `0x10007000` len `0x1000` (ledger lama)
mencakup seluruh blok ini; itu fakta peta, bukan prosedur
baru — vonis reset-via-whitelist brutal5 tidak berubah.

## 2. State preloader: aktif default, 10 detik, dua init

Main memanggil dua-duanya berurutan sebelum handshake
(`platform_init 0x235A50` lalu fungsi boot-reason
`0x236AE4`, urutan main ledger timing-assert §1a):

1. **Init1 `0x245BC0`** (caller `0x235ABC` + `0x24608A`;
   guard global inited, string `[RGU] WDT is already inited`):
   baca latch `+0x24`, set field rst-from, lalu
   `mode_config(0,0,0)` `0x245F08`, `LENGTH=0x5008`
   `0x245F0C–0x245F10` (fp = pool `0x245EA0` = `0x10007004`),
   tulis REQ/DEBUG, lalu cmdline `apwdt_en` (string
   `0x25F0DB`, getter `0x20802C`): **NULL (tidak ada) atau
   char pertama `'1'` → `mode_config(1,1,1)` + pet
   `0x245F74–0x245F7E`**; char lain → tetap mati dari
   `mode_config(0,0,0)`. Jadi default tanpa cmdline = aktif.
2. **Init2 `0x246080`** (caller tunggal `0x236C26`):
   bila belum inited, panggil init1 dulu (`0x24608A`);
   bila sudah, rearm penuh: `mode_config(0,0,0)` `0x246096`,
   simpan `0x5000` ke global, `LENGTH=0x5008` `0x2460A8–AE`,
   `mode_config(1,1,1)` `0x2460B2`, pet `0x2460B6` —
   **tanpa cek `apwdt_en`**. Sesudahnya cmdline `rstmode`
   (string `0x25F0E4`): char `'0'` → disable `0x245940`
   di `0x2460FA`; selain itu tetap aktif.

Konsekuensi urutan yang belum dinyatakan ledger: apa pun
nilai `apwdt_en`, init2 mengaktifkan ulang; satu-satunya
saklar mati yang bertahan sesudah kedua init adalah
`rstmode=0`. Keduanya tidak ada di bootargs DTB acuan
(`chosen/bootargs` vendor_boot: nol `apwdt_en`/`rstmode`),
tapi cmdline yang dibaca getter `0x20802C` adalah buffer
global preloader, bukan DTB — isi unit brick = §9.

`mode_config(a,b,c) 0x2457BC`: panggil deglitch dulu
(`0x245764`: MODE=`0x230001FF`, delay `0x28`, toggle bit5,
delay `0x46` — EN=1 sesaat dengan LENGTH lama), lalu
read-modify-write MODE key `0x22000000`: c=1 → EN bit0 +
bit4/5, c≠1 → EN dibersihkan + bit4/5; b=1 → bit2/3,
b≠1 → bit2 saja; a=1 → bit6. Dari sisa deglitch `0x1FF`,
hasil akhir `(1,1,1)` = MODE rendah `0x1FD`, `(0,0,0)` =
`0x1B4`, disable = `0x1FE` (EN=0). Nama bit selain EN tidak
diklaim (datasheet tidak di bahan); perilaku kode saja.
`mode_config` juga set bit13 latch `+0x24` (`0x24580A–10`).

## 3. Dekode periode: `0x5008` = 10 detik

Binary PL/DA1 sendiri tidak memuat rumus detik. Rumusnya
dari `mtk_wdt.ko` acuan (compatible DTB
`mediatek,mt6833-wdt`, reg `0x10007000` len `0x100`):

- `mtk_wdt_set_timeout` `.text+0xAC8`: `mov w8,#8;
  bfi w8,w1,#0xB,#0x15; str w8,[base+4]` lalu pet
  `0x1971` ke `base+8` — persis pola PL/DA1.
- `mtk_wdt_start` `.text+0x798`: LENGTH yang sama, pet,
  lalu MODE |= `0x22000001` (EN). `mtk_wdt_ping`
  `.text+0xA54`: `0x1971` ke `base+8`.
- String modul: `Watchdog enabled (timeout=%d sec, …)`,
  `parm=timeout:Watchdog heartbeat in seconds` — w1 detik.

Jadi `LENGTH = 8 | (detik << 11)`, `0x5008 >> 11 = 10`
detik nominal. INTERVAL `+0x10` tidak pernah ditulis PL
maupun DA1: bila HW punya IRQ pra-timeout dari INTERVAL,
nilainya warisan BROM/default dan tidak terputuskan
offline (§9); reset-nya sendiri di 10 detik dari pet
terakhir, toleransi clock HW tidak di bahan.

## 4. Situs pet preloader: 16 caller + mesin reset

Pet tunggal `0x245970` (`RESTART=0x1971`, pool `0x24597C`).
Sapu BL/B.W run ini, lengkap sejauh caller langsung:

| Jalur | Situs | Konteks |
|---|---|---|
| langsung | `0x207522` | fungsi baterai/power `0x2074DC`, cabang nilai negatif |
| langsung | `0x21F410` | loop init storage `0x21F3D8`, per entri |
| langsung | `0x245F7E`, `0x2460B6` | init1/init2 sesudah enable (§2) |
| wrapper `0x2358CC` | `0x2063A4`, `0x20667E` | loop delay 300 ms (`0x12C`) + pet, power/charger |
| wrapper `0x2358CC` | `0x227F6A` | **loop enum**, tiap iterasi |
| wrapper `0x2358CC` | `0x228092` | **loop handshake**, tiap iterasi |
| wrapper `0x2358CC` | `0x228136` | tunggu disconnect ≤1.000 ms, pet + delay |
| wrapper `0x2358CC` | `0x2369F2` | loop tunggu power, delay 300 ms + pet |
| wrapper `0x2358D0` | `0x2089FC` | **loop perintah protokol**, kepala iterasi |
| wrapper `0x2358D0` | `0x208D86` | loop cmd `0x80` tunggu charger lepas |
| wrapper `0x2358D0` | `0x227E96` | pra-enum (ledger timing-assert) |
| wrapper `0x2358D0` | `0x22AE3A` | **sebelum jump DA** `0x22AE30` |
| wrapper `0x2358D0` | `0x22AE9A` | sebelum jump LK `0x22AE90` |
| wrapper `0x2358D0` | `0x235E08` | fatal handler, pet + delay 5.000 ms ×3 |
| internal | `0x2458A2` | mesin reset `0x245890`, pet sebelum SWRST |

Nol word pointer ke `0x245970/0x2358CC/0x2358D0` di image:
tidak ada pet via tabel yang teresolusi. Koreksi
timing-assert §5: daftar caller-nya kurang dua pet
langsung (`0x207522`, `0x21F410`) karena hanya menyapu
wrapper; vonisnya tidak berubah.

Celah tanpa pet yang menentukan sesi PL (semua >10 dtk =
reset, bila `rstmode≠0`):

- **Di dalam satu perintah protokol**: pet hanya di kepala
  loop `0x2089FC`. Stall host di tengah recv perintah
  (mis. D7 send-DA sampai 4 MiB, recv16/32 beruntun)
  tidak di-pet di dalam handler mana pun yang terpetakan;
  batasnya ±10 detik dari pet kepala iterasi itu.
  Sebaliknya loop idle antar-perintah meng-pet tiap
  iterasi — apakah recv 1 byte yang blocking kembali
  berkala (arg timeout 300 ms di struct handshake
  `0x2280C2`) tidak dibuktikan run ini (§9); dua-duanya
  konsisten dengan sesi yang hidup selama host aktif.
- **Load image main** (SSPM/TEE/LK) sesudah handshake
  timeout: nol pet terpetakan di jalur load; pet terakhir
  dari loop enum/handshake. Load+verify >10 detik atau
  hang = reset di tengah, siklus assert ledger lama.
- **Assert/fatal**: assert handler nol pet; fatal
  `0x235DD4` pet di `0x235E08` lalu delay 5.000 ms,
  maks 3×, lalu hang `0x235E18` tanpa pet → reset
  ±10 detik sesudah pet fatal terakhir (bila cabang
  power `0x235E00` mengizinkan pet sama sekali).

## 5. DA1: tidak mengonfigurasi, malah mematikan di init

Keluarga WDT DA1 lengkap (sapu literal + BL + pointer):

- Pet `0x216414`: caller BL tunggal `0x22EEF0`, loop
  training EMI/DDR (brutal9 §4 terkonfirmasi). Nol pointer.
- Deglitch `0x2161AC` (= PL `0x245764`): caller
  `0x216340/0x216382/0x21639A` (reset) + `0x2163FA`
  (disable). Menulis MODE=`0x230001FF` sesaat, toggle bit5.
- Disable `0x2163F8`: deglitch, lalu MODE bic EN +
  key `0x22000000` (`0x2163FE–0x21640A`). Caller: tail
  `b.w` dari wrapper `0x216428` saja.
- Wrapper `0x216428`: `bl 0x216204` (cetak rst-from dari
  latch `+0x24`), `0x216294` set field latch = 4,
  `b.w 0x2163F8` disable. Hanya via tabel ops power
  `0x238F44+0x1C` (word di `0x238F60` = `0x216429`);
  reset di `+0x18` (`0x216424 → b.w 0x2162A8`).
- Reset `0x2162A8`: bukan config (koreksi label brutal9
  §4) — mesin reset: MODE absolut `0x22000014/05/15`
  per arg, latch bit13, delay dari arg (float/15,6 di
  `0x216354–0x216376`), SWRST `0x1209` `0x21637E`, hang.
- **Nol literal LENGTH `0x10007004`, nol INTERVAL, nol
  mode_config di DA1.** DA1 tidak pernah menyalakan atau
  mengatur ulang WDT.

Rantai pemanggilan disable, teresolusi run ini:
`main 0x201700 → bl 0x209E44 @0x20186E` (tanpa syarat,
sebelum dispatcher `bl 0x2031FC @0x2018B2`) `→ ldr ops
0x238F44 @0x209E48, ldr [ops+0x1C] @0x209E4C, blx` →
wrapper di atas → EN=0. Sapu pool `0x238F44` seluruh DA1:
offset ops yang dipakai hanya `+0x10` (`0x2029FC`),
`+0x18` reset (`0x20263A`), `+0x1C` disable (`0x209E4C`),
`+0x20` early-init (`0x209E18`), `+0x28` (`0x20257E`) —
disable tepat satu situs, di init.

Akibatnya pet EMI `0x22EEF0` berjalan sesudah WDT mati:
redundan/legacy, bukan bukti WDT hidup di DA1. Dan
`cmd_boot_to` recv (closure brutal9 §4: nol pet, nol
tulis `0x10007xxx`) tidak dibatasi WDT sama sekali.

## 6. Warisan antar tahap

| Serah | State WDT yang dibawa | Bukti |
|---|---|---|
| BROM → PL | Tidak diketahui; **ditimpa** PL: LENGTH + MODE ditulis ulang di init1/init2 sebelum handshake. Satu-satunya jendela warisan: boot awal PL sebelum init1, dan sesaat deglitch EN=1 dengan LENGTH lama | §2; dump BROM MT6833 tidak ada |
| PL → DA1 | **Aktif, 10 detik**, pet tepat sebelum jump; DA1 punya ±10 detik untuk mencapai disable di init-nya — init normal jauh di bawah itu, hang init DA1 >10 dtk = reset ke PL | pet `0x22AE3A`, disable §5 |
| DA1 → DA2 | **Mati** (EN=0 sejak init DA1, DA1 tidak menyalakan lagi). Apakah DA2 menyalakan ulang: di luar cakupan run ini, tidak diklaim | §5 |
| PL → LK | Aktif, 10 detik, pet sebelum jump; state sesudahnya milik LK, tidak diaudit run ini | pet `0x22AE9A` |
| Reset apa pun → boot berikut | Latch `+0x24`: field rst-from bit29–31 + bit13 + nibble reboot-mode bertahan sebagai klasifikasi; LENGTH/MODE ditulis ulang PL tiap boot | `0x245BC0`, `0x216204`, DTB reboot-mode offset `0x24` mask `0x0F` |
| Assert/hang PL → reset | Siklus preloader yang sama, ±10 dtk dari pet terakhir; tidak ada akumulasi menuju BROM (brutal5) | §4 |

## 7. Koreksi ledger

- **brutal3 §4.3 gugur**: "WDT_LENGTH tidak pernah
  ditulis, mode_config tidak punya caller, timeout
  warisan BROM" — salah; LENGTH ditulis via register fp
  (`0x245F10`) dan pool (`0x2460AE`), mode_config punya
  4 caller init. Sudah dikoreksi arahnya oleh brutal5,
  di sini ditutup angkanya: 10 detik.
- **brutal5 §1.2 dilengkapi**: "enable bersyarat string
  cmdline, detik tidak didekode" → default aktif,
  `apwdt_en` ditimpa init2, saklar bertahan hanya
  `rstmode=0`, periode 10 detik.
- **brutal9 §4 ditutup**: "apakah WDT aktif dari
  preloader dan periodenya tidak terbukti; bila aktif
  < durasi stream wrap mati" → aktif 10 detik dari PL,
  **dimatikan DA1 sendiri di init**, jadi syarat itu
  tidak pernah mengikat stream. Label "config/reset
  0x2162A8" → mesin reset saja.
- **timing-assert §5 dilengkapi**: dua pet langsung di
  luar wrapper (§4); "timeout runtime tidak terbukti"
  → 10 detik, pola fatal 3×5 dtk kini terukur terhadapnya.
- **brutal16 O2 tertutup** sebagai peta; tidak ada
  permukaan hidup baru. Angka panel tidak digeser run
  ini — yang berubah hanya daftar gerbang wrap
  (satu gerbang gugur, sisanya tetap donor).

## 8. Dampak ke dua primitif + sesi

- **TXWIN/EP0**: WDT bukan gerbang. Enum/handshake
  meng-pet tiap iterasi dan jendelanya 8,0/2,5 detik
  < 10 detik; bahkan tanpa pet pun satu jendela penuh
  tidak mencapai timeout dari pet init2/enum.
- **DA1 wrap**: WDT bukan gerbang (mati di init DA1).
  Durasi stream ±3 GiB (brutal8: ±1,3–1,8 menit HS)
  tidak relevan lagi untuk WDT; yang tersisa persis
  gerbang brutal9 §8 butir (1)(3)(4)(5).
- **Sesi PL**: batas nyata ±10 detik tanpa pet di
  dalam satu perintah/load/hang. Host yang aktif
  mengirim perintah meng-pet lewat kepala loop tiap
  perintah; stall >10 detik di tengah perintah =
  reset ke `0x2000`, sesi hilang, state boot sama.
- **Sesi DA1**: tanpa batas WDT sesudah init; hang
  DA1 tidak di-reset WDT (kelas DoS lama brutal8/9
  justru diperkuat: poll tanpa timeout + WDT mati).

## 9. Pengecualian eksplisit (1% + di luar cakupan)

Berlaku untuk binary acuan di kepala laporan. Di luarnya:
build/state unit brick (cmdline `apwdt_en`/`rstmode`
persis, slot/misc/efuse — nol data unit); state WDT
BROM sebelum init1 dan LENGTH warisan saat
deglitch sesaat; nilai INTERVAL `+0x10` dan ada/tidaknya
IRQ pra-timeout; toleransi clock counter HW terhadap
10 detik nominal; apakah recv blocking PL kembali
berkala saat idle (§4); caller tidak langsung di luar
tabel yang teresolusi (sapu BL tiap-2-byte bisa
melewatkan blx register runtime lain, dan bisa
mengandung false-positive yang tidak lolos cek konteks
di sini); DA2/LK/kernel menyalakan ulang WDT sesudah
serah (kernel jelas punya drivernya, §3 — di luar
tahap PL+DA1); `mtk_wdt.ko` berasal dari vendor_boot
acuan V571 sedangkan PL acuan build lain — dekode
diterima karena key/RESTART/offset register persis
sama di ketiga binary, bukan karena build-nya sama.
Tidak ada eksekusi/flash/sentuh HP/kirim pesan/beli
dalam run ini.

**Vonis akhir brutal17: periode WDT preloader = 10 detik
(`LENGTH 0x5008`), aktif default sesudah kedua init
kecuali `rstmode=0`, pet terpetakan 16 situs + mesin
reset, dan DA1 mematikannya sendiri di init sebelum
dispatcher — gerbang WDT untuk DA1 wrap dan TXWIN
gugur dua-duanya; WDT hanya membatasi celah tanpa pet
>±10 detik di dalam sesi/load/hang preloader. Sisa
penentu wrap tidak berubah: donor untuk decode
DRAM/DMA/chunk penyeberang, bukan WDT.**
