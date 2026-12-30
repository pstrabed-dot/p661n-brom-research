# Brutal45 — Peta tuntas platform_init DA1: semua call langsung, daun sisa, hang-gate/side-effect pra-SLA (P661N MT6833)

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/kirim/beli/login, unit brick anonim,
tanpa token. Binary `MT6833_2.bin` 771.152 B, sha256
dihitung ulang run ini
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`.
DA1 file `0x39DC`, VA `0x200000`, len `0x51A18`. Acuan
dibaca: brutal40 (init/platform), brutal43
(configure UFS), brutal44 (daun PMIC/timer/EMI);
brutal41 (`+8`=3) dan brutal42 (daun UFS) untuk status
audit daun. Semua offset VA DA1, disassembly Capstone
sendiri run ini, termasuk `platform_init`
`0x209E44–0x209FA8` utuh dan literal pool
`0x209FAC–0x20A014`. Fakta = dibaca dari kode run ini;
inferensi ditandai eksplisit.

**VONIS: peta call langsung `platform_init` tuntas
untuk jalur boot-arg `+8`=3 + strap UFS, dan tidak ada
gerbang hang permanen tak bernama baru di jalur itu
bila log dimatikan host (`log_level>4`, protokol sesi
minimal brutal31).** (1) Urutan call langsung persis
ada di §1: WDT-off → 5 stub platform ("low_power init"
11-1) → reset-key PWRAP (11-2) → strap → init UFS
(11-3) → get-info UFS → dram stub EMI → return; di
sela-selanya hanya pasangan getter-log/printf-log
bergerbang level. (2) Daun yang sebelum run ini belum
diaudit di permukaan ini — WDT-off `0x216428`, log
`0x201D68/0x209594` + sink `0x201D74`, dram-size EMI
`0x233E64`, assert `0x2095E4` — diaudit run ini (§2):
WDT-off tanpa poll (delay GPT-nya masih di bawah WDT
hidup), dram-size konstanta tanpa HW, assert hanya
printf lalu loop pemanggil; **satu-satunya temuan
baru adalah sink log: poll tak berujung di UART2
(bit0) dan di DMA USB framed (bit1), sesudah WDT
mati — tapi sepenuhnya dikendalikan env host dan
tertutup `log_level>4` atau `log_channel=0`** (§2.2).
(3) Side-effect pra-SLA di luar reset-key PWRAP dan
storage/UFS-configure terinventaris §3: WDT/rstmode
RGU, timpa runtime packet, registrasi blkdev +
`hba+0x134=-1`, clear write-protect RPMB, get-info
struct, dram flag/size stub, dan byte log bila
diaktifkan; tidak ada tulis persisten lain di call
langsung ini. (4) Sisa tak diaudit bernama semua:
cabang eMMC (tidak terjangkau strap UFS), isi
vsnprintf `0x209884`, dan struct-escape/`blx` ops
formal (§4). Usulan panel tidak digeser:
p(platform/storage lolos | sync/env/hw lolos, sesi
power-cycle, log mati) **0,98 [0,94–0,995]**; audit
ini tidak menambah risiko, ia menamai daun terakhir
(log sink) dan mengeluarkannya dari p(sesi) lewat
syarat env yang sudah ada.

## 1. Semua call langsung platform_init, urut eksekusi (+8=3, strap UFS)

`platform_init 0x209E44`: push, `r5=lr` (dipakai arg
assert), `r6=0x238F44` power-ops, `r4=0x238EB0`
platform-ops (literal `0x209FAC/0x209FB0`). Tabel ops
dibaca run ini; alamat Thumb ganjil di bawah adalah
nilai tabel persis (brutal40 menulis genapnya).

| # | Site | Target (ops) | Syarat/arg | Return | Status audit |
|---|---|---|---|---|---|
| 1 | `0x209E4E` blx | power `+0x1C=0x216429` WDT-off | tanpa syarat, langkah pertama | diabaikan | **run ini §2.1** |
| 2 | `0x209E52` blx | platform `+4=0x216445`→`b.w 0x21643E` `bx lr` | tanpa syarat | — | stub, brutal40 + verifikasi run ini |
| 3 | `0x209E56` blx | platform `+8=0x216441`→`b.w 0x21643C` `bx lr` | tanpa syarat | — | stub, idem |
| 4 | `0x209E5A` blx | platform `+0xC=0x216449` `bx lr` | tanpa syarat | — | stub, idem |
| 5 | `0x209E5E` blx | platform `+0x10=0x21644B` `bx lr` | tanpa syarat | — | stub, idem |
| 6 | `0x209E62` blx | platform `+0x18=0x21644D` `bx lr` | tanpa syarat | — | stub, idem |
| 7 | `0x209E64` bl | `0x201D68` log_level getter; `0x209E6E` bl `0x209594` log `"\n11-1.low_power init pass.\n"` (`0x240F37`) | printf hanya level ≤2 | diabaikan | **run ini §2.2** |
| 8 | `0x209E78` blx | power `+0x10=0x2164F3`→`0x216450` reset-key, arg runtime `[0x2713C0+0x24]=0x68` default | tanpa syarat | diabaikan | brutal44 (PWRAP poll tak berujung) |
| 9 | `0x209E7A/84` | getter + log `"\n11-2.set the reset key pass.\n"` (`0x240F53`) | level ≤2 | diabaikan | §2.2 |
| — | `0x209E88–96` | bukan call: runtime `+0x10=+0x14=0x8000`, `+0x1C=0`; baca strap `r4=[0x100056F0]` | tanpa syarat | — | brutal40 |
| 10 | `0x209E98/A6` | getter + log `"strap1: 0x%x=0x%x\n"` (`0x240F72`, arg `0x100056F0`, nilai strap) | level ≤2 | diabaikan | §2.2 |
| 11 | `0x209EB4` blx | UFS ops `0x238FAC[0]=0x20895D` init UFS | strap `&0x60000==0` | **dicek**: nonzero → cabang gagal §1.1 | brutal42/43 (link, LU, configure, clear-WP) |
| 12 | `0x209EB8/C2` | getter + log `"11-3 Device UFS init pass.\n"` (`0x240F85`) | init sukses, level ≤2 | diabaikan | §2.2 |
| 13 | `0x209ECC` blx | UFS ops `[+4]=0x208C61` get-info, arg `0x2711E0`; sesudahnya `[0x2711E0]=0x30` ditimpa (`0x209ECE–D0`) | init sukses | diabaikan | brutal42 §5.5 + verifikasi §2.3 |
| 14 | `0x209ED2/1C` | getter + log `"UFS INFO Type=0x%x\n"` (`0x240FA1`, arg `[0x2711E0]` yang baru ditimpa `0x30`) | level ≤2 | diabaikan | §2.2 |
| 15 | `0x209F3A/44` | getter + log `"detect dram size.\n"` (`0x241035`) | bit1 `+8` set (=3), level ≤1 | diabaikan | §2.2 |
| — | `0x209F48–4C` | bukan call: `[0x271140+0x18]=1` flag dram | bit1 set | — | brutal40/41 |
| 16 | `0x209F58` blx | EMI ops `0x238F70[+8]=0x233E65` dram-size, arg (`[0x271140+0x20]` base, `0x271140+0x28` &size) | bit1 set | diabaikan (size ditulis leaf) | **run ini §2.4** |
| 17 | `0x209F5A/66` | getter + log `"dram_type: %d\n"` (`0x23C6E9`, arg flag `+0x18`) | level ≤2 | diabaikan | §2.2 |
| 18 | `0x209F6A/80` | getter + log `"dram_baseaddress: 0x%llx, dram_size: 0x%llx\n"` (`0x241048`) | level ≤2 | diabaikan | §2.2 |
| — | `0x209FA6–A8` | `add sp,#8; pop {r4,r5,r6,pc}` return ke main | — | void | — |

Jadi "low_power init 11-1" bukan fungsi tersendiri:
string 11-1 dicetak **sesudah** kelima stub platform
(#2–6) dan sebelum reset-key; tidak ada call
low-power lain yang tersembunyi di antara WDT-off dan
11-2. Urutan nomor log persis 11-1 (stub platform) →
11-2 (reset-key) → strap → 11-3 (storage init) →
INFO → dram. Pembeda hang dari log yang sudah ada
(brutal44 §4) dilengkapi: tanpa 11-1 = WDT-off/stub
(atau log mati), 11-1 tanpa 11-2 = reset-key PWRAP,
11-2 tanpa 11-3 = init storage/configure, 11-3 tanpa
INFO = get-info, INFO tanpa dram = dram stub (tanpa
HW, §2.4 — praktis hanya log sink).

### 1.1 Cabang tidak diambil di jalur acuan (tetap call langsung)

- **Init UFS gagal** (`0x209EB6 cbnz 0x209EDE`):
  getter `0x209EDE` cmp 4, log `"UFS init failed.\n"`
  (`0x240FB5`) `0x209F2C` bila level ≤4, lalu blok
  assert `0x209F86`: getter, log
  `"all storage init fail \n"` (`0x24100C`) level ≤4,
  assert `0x209FA0` bl `0x2095E4` (format
  `0x23B7A0`, file `cmd_bootstrap1.c` `0x241024`,
  baris `0x88`, expr `"0"` `0x24F606`), self-loop
  `0x209FA4`. Hang permanen per sesi, WDT sudah mati
  (brutal40). Scan run ini: satu-satunya self-loop di
  `0x209E44–0x209FAA` adalah `0x209FA4` ini.
- **Strap eMMC** (`&0x60000==0x20000`, `0x209EEA–F6`):
  eMMC ops `0x238FCC[0]=0x20A759` init arg 0, log
  11-3 EMMC (`0x240FC7`), get-info `[+4]=0x20A9E9` arg
  `0x271174`, log `"EMMC INFO Type=0x%x\n"`
  (`0x240FE4`); gagal → log `"EMMC init failed.\n"`
  (`0x240FF9`) → assert yang sama. Daun eMMC tidak
  diaudit (§4) — tidak terjangkau bila strap UFS.
- **Strap `0x40000/0x60000`**: langsung blok assert
  `0x209F86` tanpa call storage.
- **Bit1 `+8`=0**: lompat `0x209F38 bpl 0x209FA6`,
  dram stub + dua log dram dilewati; bukan jalur
  preloader `+8`=3 (brutal41).

## 2. Daun yang baru diaudit run ini

### 2.1 WDT-off `0x216428` — tanpa poll; delay-nya masih di bawah WDT

Isi persis: `0x216204` (baca `[0x10007024]` RGU
rstmode, log `"[RGU] rst from: "` + pl/lk/kernel/DA/?
dari `val>>29`, tulis balik field bit26–28 =
`(val>>29)<<26`) → `0x216294(4)` (tulis
`[0x10007024]` bit29–31 = 4) → tail `0x2163F8`:
`0x2161AC` (tulis key `0x230001FF` ke `[0x10007000]`,
delay-µs `0x20A490→0x20A38C` 40, RMW bit5
`[0x10007000]` dengan key `0x22000000`, delay 70,
RMW akhir) lalu RMW `[0x10007000]` clear bit0 +
key `0x22000000` (`0x2163FE–40A`). Nol poll status,
nol assert, nol self-loop (scan run ini rentang
`0x2161AC–0x2162A8` + `0x2163F8–0x216450`).

Dua nuansa hang: (a) delay 40+70 µs adalah daun GPT
yang sama dengan brutal44 §1 — GPT beku = loop tak
berujung **di dalam WDT-off, sebelum bit0 dibersihkan,
jadi WDT warisan masih hidup dan me-reset**; bukan
hang permanen, dan kalibrasi timer main sudah
menangkap keadaan yang sama lebih dulu. (b) Sebaliknya
bila tulis clear-bit0 tidak diterima HW (tidak bisa
dibuktikan offline), semua hang sesudahnya justru
terselamatkan WDT reset — risiko arah berlawanan,
bukan gerbang sesi. Side-effect: rstmode RGU ditulis
dua kali (field digeser lalu =4) sebelum WDT mati;
ini keadaan persisten lintas reset yang disengaja
kode, bukan primitif host (arg tetap).

### 2.2 Log getter/printf/sink — gerbang kondisional host, poll tak berujung

Getter `0x201D68`: `return [0x2713C0+4]` log_level,
tiga instruksi, tidak bisa hang. Printf `0x209594`:
vsnprintf `0x209884` ke buffer stack `0x200` B lalu
sink `0x201D74(buf)`; return sink diabaikan. Sink:
baca runtime `+8` log_channel —

- **bit1 set** (framed): `strlen 0x209C6C` lalu
  channel-ops `0x238E88[+8]=0x2033ED`: header 16 B
  `{magic,2,len+4,1}` + payload lewat
  `[0x238E98+0x10]` raw-send channel. Di cabang USB
  itu `0x237AD0` → bulk `0x23721C` → `0x2365F8` yang
  memoll bit0 status DMA `0x236624–28`
  (`ldrh; lsl #31; bmi` ulang) **tanpa batas**, plus
  `0x236750/0x236794` sesudahnya.
- **bit1 mati, bit0 set** (UART2): channel-ops
  `[+0xC]=0x203425` → `[0x238E98+0x14]` yang diisi
  channel-init `0x203030` dengan UART2-send
  `0x20A6F0` → `0x20A5CC` per byte → `0x20A5C0`:
  poll `ldrb [uart+0x14]` bit5 (`lsl #26; bpl` ulang
  `0x20A5C2–C6`) **tanpa batas/counter** sebelum
  tulis THR.
- **channel 0**: sink langsung return 0, nol kirim.

Ini mengoreksi asumsi brutal44 §5 ("log diasumsikan
tidak hang"): daun log memang punya dua poll tak
berujung, dan di `platform_init` semua printf-nya
berada **sesudah WDT mati**, jadi macetnya permanen
per sesi dan gejalanya meniru hang storage/reset-key
(notify SYNC tidak datang). Tetapi gerbang ini
sepenuhnya pilihan host lewat env yang mendahului
platform_init: `log_level>4` mematikan semua printf
di §1 (getter tetap jalan, trivial), `log_channel=0`
mematikan sink walau level rendah. Protokol sesi
minimal brutal31 sudah mensyaratkan keduanya
(`log_channel` 0/1, `log_level>4`), jadi dalam
p(sesi) protokol ini gerbangnya tertutup by
construction, bukan probabilitas HW. Di luar protokol
(log level ≤2 + channel bit0/bit1) ini gerbang
permanen bernama tambahan yang tidak diberi angka
run ini — tidak ada bukti offline soal keadaan
UART2/DMA unit. Catatan desync brutal31 tetap:
framed log bit1 juga mengotori kanal data host.

Assert `0x2095E4` adalah printf yang sama dengan
buffer `0x400` (`0x2095C0`) lalu return; hang-nya
milik self-loop pemanggil `0x209FA4`, bukan assert.
Dengan log mati, assert tetap jalan (tidak bergerbang
level) tapi sink-nya diam bila channel 0; bila
channel aktif, assert bisa macet di poll sink sebelum
loop — hasil akhir sama-sama hang permanen.

### 2.3 Init UFS wrapper + get-info + blkdev (verifikasi ulang)

Wrapper `0x20895C` persis brutal42 §1, terverifikasi
run ini: log, `0x207940(0,0)` return diabaikan,
`0x206B90` probe, `[hba+0x134]=-1` ditulis apa pun
hasil probe (`0x208978–80`), gagal → return
`0xC0040060`; sukses → memset struct blkdev
`0x276244` 0x24 B, type 3, blksz `0x1000`, registrasi
`0x209104`, lalu clear-WP `0x2088B8` return hanya
dilog. Registrasi `0x209104`: list head `0x276268`
BSS 0 sesi segar → langsung pasang, return 0 selalu;
loop list-walk hanya bila list korup (brutal40).
Get-info `0x208C60` persis brutal42 §5.5: memset
`0x2711E0` 0xD0, `[+0]=0x30`, copy config
`0x206AEC` (cache atau baca 55 dtk inferensi),
ukuran LU0–2 `0x207240` (exec 5 dtk/LU aktif),
field id/fw/serial dari hba; gagal copy → return
error yang diabaikan platform. Nol self-loop/assert
di wrapper, get-info, blkdev (scan run ini); waktu
patologisnya sudah dihitung brutal42 §6, bukan hang
baru.

### 2.4 Dram-size EMI `0x233E64` — konstanta, nol HW

`0x233E64` simpan `&size`, panggil `0x233E48`: log
bergerbang level ≤2, return u64 `{0,1}`; wrapper
`strd` ke `&size` = size 4 GiB (`0x233E68–6C`).
Tidak ada baca EMI/MMIO, poll, atau assert di
`0x233E48–0x233E72` (scan run ini). Arg base
`[0x271140+0x20]` bahkan tidak dibaca leaf. Jadi
dram stub jalur `+8`=3 benar-benar tidak bisa gagal
selain lewat log sink §2.2; koreksi brutal40/41 soal
dram_size 4 GiB tanpa init_dram berdiri.

## 3. Inventaris side-effect pra-SLA call langsung ini

Semua terjadi sebelum notify SYNC/dispatcher dan
sebelum auth DA2 apa pun; host tidak mengendalikan
isinya kecuali log env:

1. **WDT mati + rstmode RGU** (§2.1): `[0x10007024]`
   ditulis, `[0x10007000]` bit0 dibersihkan. Sesudah
   ini tidak ada penyelamatan WDT untuk gerbang mana
   pun di bawah.
2. **Reset-key PMIC** (brutal44): 3× RMW register
   `0xA12` bit12/13/14–15 lewat PWRAP; error lunak
   bisa menulis dari nilai 0.
3. **Runtime packet ditimpa**: `+0x10/+0x14=0x8000`,
   `+0x1C=0`, apa pun env/hw_init sebelumnya.
4. **Storage init UFS** (brutal42/43): reset/link
   host UFS, fDeviceInit, power-mode, dan yang
   persisten: `configure_new_ufs` menulis
   configuration descriptor + set atribut lock bila
   pemicu LU terpenuhi (maks 4×), serta **clear
   write-protect BOOT1/BOOT2/USER** lewat RPMB
   secure-WP conf-block write (`0x2088B8`, return
   diabaikan) — tulis persisten kedua di init biasa,
   sudah bernama di brutal42 §5.4, ditegaskan di sini
   sebagai bagian peta platform_init.
5. **State RAM sesi**: registrasi blkdev type 3,
   `hba+0x134=-1`, struct get-info `0x2711E0`
   (type ditimpa `0x30`), flag dram `+0x18=1` +
   size stub 4 GiB. Semua BSS/struct sesi, hilang
   power-cycle; dram stub memengaruhi validasi
   ram_test/get_ram_info sesudahnya (brutal40 §5).
6. **Byte log** bila diaktifkan host: framed type-2
   di kanal data (bit1, sumber desync) atau raw
   UART2 921600 (bit0); dengan log mati nol byte.

Tidak ada side-effect lain: kelima stub platform nol
tulis, strap satu baca MMIO, getter log satu baca
RAM, dram-size nol HW. Khususnya tidak ada tulis
partisi/GPT/vbmeta/MCUPM, tidak ada baca isi storage,
dan `ufs_provision` env tetap tidak dikonsumsi di
jalur ini (brutal40 §4).

## 4. Sisa tak diaudit — bernama semua

- **Cabang eMMC** init `0x20A758`/get-info
  `0x20A9E8` dan daunnya: tidak diaudit run ini
  maupun brutal40–44. Tidak terjangkau pada strap
  UFS; bila strap unit ternyata `0x20000`, peta ini
  tidak berlaku untuk gerbang storage-nya dan audit
  eMMC menjadi syarat. Bukti strap UFS unit brick
  anonim tetap inferensi log 14 Des (brutal40 §3),
  bukan bacaan offline run ini.
- **vsnprintf `0x209884`** tidak diaudit baris demi
  baris; yang fakta: buffer terbatas `0x200/0x400`,
  format string literal tetap di semua site §1,
  argumen int/pointer string literal. Risiko hang
  dari format tidak ditemukan di permukaan ini, tapi
  tidak diklaim formal.
- **Struct-escape/`blx` ops**: target blx diresolusi
  dari tabel ops `.data` build ini
  (`0x238EB0/0x238F44/0x238FAC/0x238FCC/0x238F70/
  0x238E88/0x238E98`); penimpaan tabel oleh jalur
  lain sebelum platform_init tidak ditutup formal
  (pengecualian yang sama brutal20/40/44).
- Daun di bawah init UFS (link/query/configure/
  clear-WP) dan reset-key PWRAP tidak diaudit ulang
  run ini; statusnya brutal42/43/44 apa adanya,
  termasuk timeout 55 dtk inferensi timer dan
  semantik lock UFS inferensi standar.

## 5. Peta hang-gates akhir + p(sesi)

| Gerbang | Fase/WDT | Gagal = | Tertutup oleh |
|---|---|---|---|
| WDT-off delay GPT | awal platform, WDT **hidup** | loop delay → reset WDT | sesi ulang; kalibrasi timer menangkap dulu |
| 5 stub platform (11-1) | WDT mati | tidak bisa gagal (`bx lr`) | — |
| Reset-key PWRAP (11-2) | WDT mati | poll FSM tak berujung, permanen | power-cycle (brutal44) |
| Strap tak dikenal | WDT mati | assert-hang `0x209FA4` | strap tetap → selalu gagal |
| Init UFS + configure LU (11-3) | WDT mati | return nonzero → assert-hang; configure maks 4 tulis | power-cycle (brutal42/43) |
| Get-info UFS | WDT mati | return diabaikan; waktu query terbatas | — |
| Dram stub EMI | WDT mati | tanpa HW, tidak bisa gagal | — |
| **Log sink UART2/USB** | WDT mati, hanya bila log aktif | **poll tak berujung, permanen** | **`log_level>4` atau `log_channel=0` (env host)** |
| Cabang eMMC | WDT mati | tak diaudit | tidak terjangkau strap UFS |

Usulan panel: **tidak digeser** dari brutal40/42/44 —
p(platform/storage lolos | sync/env/hw lolos, sesi
power-cycle, log mati sesuai protokol) **0,98
[0,94–0,995]**. Alasan tidak turun: semua call
langsung kini bernama, daun baru yang diaudit
(WDT-off, dram stub, assert, getter) terbukti bukan
gerbang permanen, dan satu-satunya poll baru (log
sink) tertutup syarat env yang sudah menjadi protokol
sesi. Alasan tidak naik: sisa 2% yang sama tetap
memuat PWRAP FSM, link/LU UFS, dan beda build; audit
peta tidak menguji HW unit. Syarat sesi dari laporan
ini hanya penegasan yang sudah ada: env
`log_level>4` (dan `log_channel` 0/1) bukan sekadar
anti-desync, melainkan penutup gerbang hang permanen
log sink sesudah WDT mati.

## 6. Pengecualian eksplisit (99%)

- Nol uji perangkat run ini; strap, FSM PWRAP, link
  UFS, UART2, DMA USB, dan register RGU/PMIC unit
  brick anonim tidak dibaca offline. Nilai `+8`=3
  dari brutal41 (preloader acuan), strap UFS dari
  inferensi brutal40.
- Nama RGU/rstmode, state PWRAP, field UFS/LU, dan
  bit UART dari string log + cabang kode; datasheet
  tidak dibaca. Yang fakta: offset, bit yang dites,
  urutan call, dan ada/tidaknya batas poll.
- Scan self-loop/assert linear Capstone skipdata
  pada rentang yang disebut; literal pool bisa salah
  tafsir di luar rentang yang dibaca manual konteksnya.
  Ketiadaan assert keyakinan sedang-tinggi, bukan
  formal. vsnprintf dan cabang eMMC §4.
- Build DA1 unit bisa beda dari acuan `fd05df0a…`;
  offset/nilai/tabel ops milik build ini.

**Vonis akhir brutal45: peta `platform_init` tuntas
di jalur `+8`=3/strap UFS — WDT-off, lima stub
low-power (11-1), reset-key PWRAP (11-2), strap,
init UFS (11-3, termasuk configure-LU dan clear-WP
persisten), get-info yang return-nya diabaikan, dram
stub EMI tanpa HW, return; disela hanya log
bergerbang level. Tidak ada gerbang hang permanen
tak bernama baru: daun terakhir yang belum diaudit
(WDT-off, log, dram-size, assert) kini bernama, dan
satu-satunya poll baru — sink log UART2/USB sesudah
WDT mati — tertutup penuh oleh `log_level>4`/
`log_channel=0` pilihan host. Sisa tak diaudit hanya
cabang eMMC yang tak terjangkau strap UFS,
vsnprintf, dan struct-escape formal. p(sesi) usulan
tetap 0,98 [0,94–0,995] dengan log mati; penentu
jalur tetap QMU dan g.**
