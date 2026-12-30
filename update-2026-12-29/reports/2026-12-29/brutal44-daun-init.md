# Brutal44 — Daun PMIC/timer/EMI DA1: sisa p(sesi) brutal40–42 (P661N MT6833)

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/kirim/beli/login, unit brick anonim,
tanpa token. Binary `MT6833_2.bin` 771.152 B, sha256
dihitung ulang run ini
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`.
DA1 file `0x39DC`, VA `0x200000`, len `0x51A18`. Acuan:
brutal40 (init/platform), brutal41 (boot-arg `+8`=3),
brutal42 (daun UFS). Semua offset VA DA1, disassembly
Capstone sendiri run ini. Fakta = dibaca dari kode run
ini; inferensi ditandai eksplisit.

**VONIS: dari tiga daun sisa brutal40 §7, hanya satu
yang nyata di jalur preloader dan bisa hang permanen:
reset-key PMIC di `platform_init`, sesudah WDT mati.
Daunnya bukan I2C — PMIC-wrap (PWRAP) MMIO
`0x100268xx` dengan poll FSM tak berujung tanpa
timeout/counter/delay.** (1) Timer: init tanpa poll,
kalibrasi `delay(100)` loop-nya tak berujung hanya
bila GPT beku, dan itu di bawah WDT → reset, bukan
permanen; return kalibrasi hanya dilog (§1). (2) PMIC
init dan EMI release dilewati penuh di jalur `+8`=3
(brutal41); daun EMI yang dilewati itu pun ternyata
baca MMIO tunggal tanpa poll (§3), daun PMIC-init
punya assert-hang sendiri tapi di bawah WDT (§2.4).
(3) Reset-key arg default `0x68` = 3× read-modify-write
register PMIC `0xA12` bit12/13/14–15 lewat PWRAP;
tiap RMW = poll idle tak berujung + poll selesai-baca
tak berujung; return semua diabaikan, sebagian error
justru ditutupi jadi sukses (§2). (4) Tidak ada assert
di daun timer/PWRAP/reset-key/EMI-release (scan run
ini); hang permanen satu-satunya dari sudut ini =
FSM PWRAP macet di reset-key, gejalanya sama dengan
hang storage (notify SYNC tidak datang, USB diam),
pembeda hanya log `11-1` tanpa `11-2` / `[PWRAP] ERR`
bila log channel hidup (§4). Usulan panel: angka
brutal40/42 **tidak digeser** — p(platform/storage
lolos | sync/env/hw lolos) **0,98 [0,94–0,995]** per
sesi power-cycle; audit ini memindahkan sisa risiko
daun dari "tidak diketahui" menjadi satu gerbang
bernama (PWRAP FSM) yang mekanismenya tidak menyentuh
isi storage korup dan yang HW-nya sudah harus hidup
sejak preloader (inferensi §4).

## 1. Timer/GPT: tanpa poll, delay tak berujung hanya bila GPT beku

Ops timer `0x238ED8`: `[+0]=0x20A494` init,
`[+4]=0x20A498` baca-µs, `[+8]=0x20A4A6` delay-µs,
`[+0xC]=0x20A4AC` kalibrasi (tabel dibaca run ini).
Main memanggil init lalu kalibrasi di `0x2017FA–802`,
sebelum PMIC/EMI/platform_init, jadi masih di bawah
WDT warisan preloader (brutal40 §1).

1. Init `0x20A494→0x20A400`: tulis `[0x10008040]=0`,
   `=2`, `[0x10008044]=0`, `[0x10008040]=0x31`, lalu
   `0x20A3D4` setel global epoch `0x276280/84`. Nol
   baca status, nol poll, tidak bisa gagal di kode ini.
2. Baca tick `0x20A2B0`: tiga baca `[0x10008048]`
   diambil median, koreksi wrap epoch
   `0x276288/8C`. Literal `0x10008048` satu site di
   DA1 (scan run ini). Tanpa loop.
3. Delay-µs `0x20A38C`: tick = arg×13 (arg >
   `0x13B13B13` → tick `0xFFFFFFFF`), start =
   `0x20A2B0`, loop `0x20A3A4–AE` memanggil cek
   elapsed `0x20A300` sampai elapsed ≥ tick.
   **Tidak ada counter/timeout**: GPT tidak maju →
   loop tidak pernah selesai. Delay-ms `0x20A3B8`
   (konversi `0x20A358`, ±arg×13000 tick) loop yang
   sama — ini daun di balik semua timeout UFS
   brutal42, jadi GPT beku juga membekukan timeout
   itu; tapi kalibrasi di bawah menangkapnya lebih
   dulu, di bawah WDT.
4. Kalibrasi `0x20A4AC`: t0 = baca-µs, `delay(100)`,
   t1 = baca-µs, selisih > 99 → return 1, selain itu
   0 (`0x20A4C0–D8`). Main hanya membandingkan
   return dengan 1 untuk memilih string log
   `6.gpt_init pass/failed` (`0x201804–1E`); **gagal
   kalibrasi tidak menghentikan sesi**. Satu-satunya
   hang timer di jalur ini = GPT beku di `delay(100)`
   → WDT reset ±10 dtk (syarat rstmode brutal31),
   sesi bisa diulang; bukan hang permanen dan bukan
   gerbang yang bisa dipengaruhi host/env/hw_init.

## 2. PMIC: bukan I2C, PWRAP MMIO; reset-key = gerbang permanen satu-satunya

### 2.1 Reset-key di platform_init (fakta)

Sesudah WDT mati (`0x209E48–4E`) dan stub platform,
log `11-1.low_power init pass.` (`0x209E64–6E`), lalu
power-ops `0x238F44[+0x10]=0x2164F2→0x216450`
(`SAL_PMIC_HW_Reset_Enable`) arg runtime
`[0x2713C0+0x24]`, default `0x68` disetel runtime-init
`0x2037FC–3802`, tidak disentuh env/hw_init
(brutal40 §6); log `11-2.set the reset key pass.`
sesudahnya (`0x209E7A–84`) — string "pass" dicetak
tanpa syarat, return reset-key tidak dibaca
`0x209E72–78`.

Isi `0x216450` menurut arg: `0x50` = one-key
(`Configure pmic hw reset one key mode`), `0x68` =
two-key (default jalur ini), nilai lain = tanpa
tulis pertama. Tulisnya RMW `0x212550(reg, val, mask,
shift)` ke register PMIC yang sama `0xA12`:
`0x68` → `(0xA12,1,1,12)`, lalu selalu
`(0xA12,1,1,13)` dan `(0xA12,1,3,14)`
(`0x216490–B6`). Jadi bit12=1, bit13=1,
bit14–15=`01`; return ketiga RMW diabaikan.

### 2.2 RMW `0x212550` dan PWRAP `0x2133FC` (fakta)

`0x212550` = baca `0x213570` → bila return nonzero,
log `[PMIC]Reg[0x%x] pmic_wrap read data fail` dan
return error tanpa menulis; bila sukses, hitung
`(lama & ~(mask<<shift)) | (val<<shift)` lalu tulis
`0x21357E`, gagal → log `pmic_wrap write … fail`.
Keduanya tail ke inti PWRAP `0x2133FC(write?, addr,
data, out*)`, MMIO status `0x100268A8`, perintah
`0x10026880`, data-tulis `0x10026884`, data-baca
`0x10026894`, clear `0x100268A4`. Literal
`0x100268A8` tiga site di DA1 (scan run ini), semua
di keluarga PWRAP ini. Tidak ada bus I2C di jalur
ini — koreksi label "daun I2C/PMIC" brutal40 §2.3/§7.

Poll di inti, semuanya **tanpa batas**:

1. Cek awal: `[0x100268A8]` bit15 = 0 → return 7,
   log `[PWRAP] ERR init isn't finished`
   (`0x21341E–24`, `0x213494–96`). Ini satu-satunya
   error yang diteruskan apa adanya ke RMW.
2. Poll idle `0x213426–7A`: baca status berulang;
   state bit1–3 = 2 (`REQ`), 4 (`WFDLE`), 6
   (`VLDCLR`, sekalian tulis clear `0x100268A4=1`),
   atau nilai lain nonzero → log lalu **ulang tanpa
   counter/delay**; hanya state 0 yang lanjut.
   Bit15 jatuh di tengah poll → log
   `fsm_idle fail, ret=7` tapi return **0**
   (`0x2134DA–510`): error ditutupi, `*out` tidak
   ditulis, RMW lanjut dengan nilai stack awal 0.
3. Terbit perintah: tulis data (bila write) ke
   `0x10026884`, tulis `addr | write<<29` ke
   `0x10026880` (`0x21349A–AA`). **Write langsung
   return 0 tanpa poll selesai** (`0x2134AC` cbnz →
   `0x213510`); selesainya write baru terasa sebagai
   poll idle operasi berikutnya. Write terakhir
   reset-key (bit14–15) tidak pernah dicek selesai
   di fungsi ini.
4. Baca: poll `0x2134AE–D8` sampai state = 6
   (`VLDCLR`), tanpa batas; lalu ambil
   `[0x10026894]` ke `*out`, tulis clear. Bit15
   jatuh → log `fsm_vldclr fail, ret=8`, return
   **0**, `*out` tetap 0 dari inisialisasi stack
   pemanggil — RMW kemudian menulis register
   `0xA12` hasil hitung dari 0, menimpa bit lain
   register itu dengan 0. Efek samping itu nyata di
   kode, tapi sesi tetap lanjut; bukan hang.

Total per reset-key default: 3 RMW × (poll idle baca
+ poll selesai baca + poll idle tulis) = 9 eksekusi
poll tak berujung, semua sesudah WDT mati, sebelum
deteksi storage. FSM macet di state nonzero atau
baca tidak pernah `VLDCLR` = hang permanen per sesi,
tanpa status ke host; pemulihan power-cycle saja.
Sebaliknya semua kegagalan "lunak" (init belum
selesai di cek awal, bit15 jatuh, write gagal)
ditutupi/diabaikan dan sesi lanjut ke storage.

Fungsi PWRAP mentah tetangga `0x21358C` (baca) /
`0x2135D0` (tulis) poll-nya sama tak berujung
(`0x213592–5A8`, `0x2135DC–E6`), tapi tidak dipanggil
reset-key; dipakai jalur PMIC-init §2.4.

### 2.3 Assert daun PMIC (fakta)

Scan linear run ini rentang reset-key
`0x216450–64CE`, RMW `0x21250C–25B4`, PWRAP
`0x2133FC–3600`: nol call assert `0x2095E4`, nol
self-loop. Hang hanya lewat poll §2.2.

### 2.4 PMIC init yang dilewati `+8`=3 (fakta, kelengkapan)

Ops `0x238EE8[0]=0x213368` hanya jalan bila boot-arg
`+8`==0 (`0x201822–2A`); jalur preloader `+8`=3
melewatinya, log `7.Skip pmic_init In Preloader
Mode.` Isinya: tulis `[0x1020D00C]=0x06C4E4F3`
(SRAM_DELSEL), cek `0x214264` — `[0x10026000]` bit0
set → return 0; selain itu `0x213A90` retry 3×,
habis → assert-hang `0x2142C0` baris `0x63B` — lalu
`0x212BE0` (baca/tulis PMIC lanjutan), gagal →
assert-hang `0x2133B2` baris `0x1F`; `0x214264`
nonzero → assert-hang `0x21339A` baris `0x1A`.
Semua itu pra-platform di bawah WDT: hang-nya reset,
bukan permanen, dan di jalur acuan tidak dieksekusi
sama sekali. Daun di bawah `0x212BE0/0x213A90` tidak
diaudit baris demi baris karena tidak terjangkau di
jalur ini (pengecualian §5).

## 3. EMI release yang dilewati: DDR-reserve, baca MMIO tunggal

Ops EMI `0x238F70[+4]=0x233E44→0x230290` hanya jalan
bila bit1 boot-arg `+8`=0 (`0x201846–50`); jalur
preloader bit1 set → dilewati, log main sesudahnya
tetap `8.release_dram pass.` tanpa syarat. String
daunnya `[DDR Reserve] …`: ini cek mode DDR-reserve,
bukan init DRAM. Isi `0x230290` (fakta):

1. `0x22FD20`: baca cache EMI `0x22FAF0` (sekali baca
   `[0x1000D030]` ke global `0x277190` bila nol),
   ambil bit22 (`DVFSRC_SUCCESS`).
2. `0x22FD3C`: `[0x1000D034]` bit9.
3. `0x22FB7C`: `[0x1000D000]` bit0; = 0 → log
   `ddr reserve mode not be enabled yet`, nolkan
   global `0x277214`, return (`0x230316–28`).
4. Bit0 = 1 → `0x22FCAC` cek bit20 cache; set →
   retry maks 3× `0x22FB8C` (baca `[0x1000D030]`
   bit21, `DDR is in self-refresh`); habis retry →
   log `ddr reserve mode success but DRAM not in
   self-refresh!`. Jalur sukses/gagal sama-sama
   bermuara `0x22FB08(0)` RMW tunggal
   `[0x1000D000]` bit0 (dengan bit `0x22000000`)
   atau log DVFSRC, lalu return; return diabaikan
   main.

Tidak ada poll, delay, assert, atau self-loop di
`0x230290–3038` maupun daun `0x22FAF0–22FD48` (scan
run ini). Helper poll EMI `0x22FBB8` (batas ±5×1 ms
delay timer + cek modulo) dan RMW-nya `0x22FC14`
ada di rentang itu tapi **tidak dipanggil** jalur
release. Jadi bahkan bila bit1 boot-arg unit berbeda
dari acuan, gerbang EMI ini terbatas dan di bawah
WDT; vonis brutal40 §5 tidak berubah, hanya
mekanismenya kini terbukti baca-tunggal.

## 4. Peta hang-gates sudut ini dan p(sesi)

| Gerbang | Fase/WDT | Gagal = | Pemulihan |
|---|---|---|---|
| Timer init `0x20A400` | pra-platform, WDT hidup | tidak bisa gagal (tulis saja) | — |
| Kalibrasi delay(100) | pra-platform, WDT hidup | GPT beku → loop tak berujung; return gagal hanya dilog | reset WDT, sesi ulang |
| PMIC init `0x213368` | hanya `+8`==0, WDT hidup | assert-hang `0x21339A/33B2`, `0x2142C0` | reset WDT; di jalur `+8`=3 tidak jalan |
| EMI/DDR-reserve `0x230290` | hanya bit1=0, WDT hidup | baca MMIO tunggal, return diabaikan | tidak jalan di jalur acuan |
| **Reset-key PWRAP `0x216450`** | **platform, WDT mati** | **poll FSM tak berujung = hang permanen, tanpa status** | **power-cycle + sesi baru** |
| Error lunak PWRAP (cek awal/bit15 jatuh/write) | platform, WDT mati | ditutupi/diabaikan, sesi lanjut; RMW bisa menulis dari nilai 0 | — |

Pembeda diagnostik di log yang sudah ada (bukan uji
baru): hang reset-key = `11-1.low_power init pass.`
tanpa `11-2.set the reset key pass.`, kemungkinan
disertai `[PWRAP] ERR …` berulang; hang storage =
`11-2` sudah lewat, `all storage init fail`
(brutal40 §2.7). Tanpa log channel keduanya sama:
notify SYNC tidak datang dan tidak ada reset WDT.

Penilaian p(sesi): tidak digeser dari brutal40/42,
**0,98 [0,94–0,995]** untuk p(platform/storage lolos
| sync/env/hw lolos, sesi power-cycle). Alasan tidak
turun: timer/EMI/PMIC-init terbukti bukan gerbang
permanen di jalur acuan, dan reset-key hanya macet
bila FSM PWRAP macet — HW yang sama harus sudah
hidup sejak preloader agar unit bisa sampai D5
(inferensi; preloader acuan tidak dibedah untuk
PWRAP run ini), serta mekanismenya tidak membaca isi
storage yang korup. Alasan tidak naik: poll PWRAP
benar-benar tak berujung sesudah WDT mati dan belum
teruji di unit brick dengan build ini; itu sekarang
sisa daun bernama di dalam 2% yang sama, berdampingan
dengan link UFS brutal42, bukan tambahan di luarnya.
Syarat sesi tambahan dari laporan ini: tidak ada;
host tidak bisa memengaruhi arg reset-key, FSM PWRAP,
GPT, maupun bit EMI sebelum platform_init.

## 5. Pengecualian eksplisit (99%)

- Nol uji perangkat run ini; keadaan FSM PWRAP,
  GPT, dan register PMIC `0xA12` unit brick tidak
  dibaca offline. Inferensi "PWRAP sudah hidup sejak
  preloader" tidak dibuktikan dari binary preloader
  run ini.
- Nama state FSM (`REQ/WFDLE/VLDCLR`), bit status,
  dan arti bit register `0xA12` dari string log +
  cabang kode; datasheet PMIC/PWRAP tidak dibaca.
  Yang fakta: offset MMIO, bit yang dites, urutan
  poll, dan tidak adanya batas.
- Daun PMIC-init di bawah `0x212BE0/0x213A90/
  0x2172FC/0x2131C8` tidak diaudit baris demi baris;
  tidak terjangkau di jalur `+8`=3, dan hang-nya di
  bawah WDT bila terjangkau. Log `0x209594/0x209870`
  diasumsikan tidak hang (sudah dipakai di semua
  jalur brutal40–42).
- Scan assert/self-loop linear skipdata bisa salah
  tafsir byte literal; rentang yang dilaporkan
  dibaca manual konteksnya, ketiadaan assert
  keyakinan sedang-tinggi, bukan formal.
  Struct-escape/`blx` ops belum tertutup formal
  (brutal20/40).
- Build DA1 unit bisa beda dari acuan `fd05df0a…`;
  offset/nilai milik build ini. Nilai boot-arg
  mengikuti brutal41 untuk preloader acuan.

**Vonis akhir brutal44: sudut daun PMIC/timer/EMI
tertutup. Timer hanya bisa hang di bawah WDT bila
GPT beku dan return kalibrasinya tidak menggerbang;
EMI release dan PMIC init dilewati di jalur preloader
`+8`=3, dan daun EMI-nya pun baca MMIO tunggal tanpa
poll. Satu gerbang permanen tersisa dari sudut ini:
reset-key PMIC di platform_init sesudah WDT mati —
bukan I2C, melainkan 3× RMW register `0xA12` lewat
PWRAP MMIO `0x100268xx` dengan poll FSM tak berujung,
return diabaikan dan error lunak ditutupi. Itu sisa
daun bernama di dalam p(sesi) brutal40/42 yang tidak
digeser; penentu jalur tetap QMU dan g.**
