# Brutal48 — DA2 init pra-SLA: urutan main/platform, hang-gate & side-effect persisten selain clear-WP (P661N MT6833)

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/kirim/beli/login, unit brick anonim.
Bahan `MT6833_2.bin` 771.152 B sha256 dihitung ulang run ini
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`;
DA2 file offset 349172 (`0x553F4`) len 421980 (`0x6705C`),
sha256 region `484627c1494f98398db156f990f79f83817ea41990aa60c3aa9d9552a753fbb0`,
VA `0x40000000+offset`. Semua offset di bawah = offset region
DA2 kecuali disebut VA DA1. Disassembly Capstone Thumb/ARM
sendiri run ini. Acuan brutal45/46 (platform/RPMB DA1),
brutal40–44, brutal20 (boot-arg), brutal26 (handler DA2,
tidak dibedah ulang). Fakta = kode; inferensi ditandai.

**VONIS: init DA2 bukan pengulangan `platform_init` DA1 dan
bukan read-only; ia kernel mini + storage-init ulang penuh +
blok security wajib, semuanya sebelum registry pra-SLA/
dispatcher, dengan WDT tetap mati warisan DA1.** (1) Urutan
persis §1: crt0 → pre-main `0xC18` (copy boot-arg, runtime
default, channel select/init, thread/timer/arch, thread
monitor+bootstrap2, scheduler) → main `0x1CD0` (magic,
copy dram/runtime warisan, cap) → `platform_init 0x11664`
(packet, mt6359 registry, strap, storage-init ulang,
security) → registry pra `0x11B68` → notify SYNC `0x73C8`
→ dispatcher `0x7160`. Tidak ada WDT-off, reset-key,
stub low-power, EMI release, PMIC-init, sync/env/hw_init
baru di DA2. (2) Side-effect persisten terbesar selain
clear-WP brutal46 adalah **configure_new_ufs yang bisa
jalan lagi di DA2**: BSS/hba segar, force=0, pemicu yang
sama (brutal43), maks 4 tulis config + lock lagi — total
sesi DA1+DA2 maks 8 tulis config dan 6 tulis RPMB
clear-WP, dan kegagalan baca descriptor transient di DA2
saja cukup memicunya walau DA1 lolos bersih (§3).
(3) Hang permanen pra-dispatcher bernama semua di §4:
magic salah, channel-init assert, alloc thread/registry
assert, storage assert, DA-version assert, dan sink log
UART/USB poll tak berujung — yang terakhir **sebagian
tidak bisa dimatikan host**, karena log pre-main jalan
dengan runtime default level 2/channel UART sebelum
boot-arg host disalin (§5). (4) WDT driver DA2 ada lengkap
tapi tidak dipanggil init; keadaan mati dari DA1 diteruskan
apa adanya, tidak ada penyelamatan dan tidak ada
penyalaan ulang (§6). (5) ROM-info/HACC/custom/mt6359/
get-info/clear-WP gagal semuanya ditelan; satu-satunya
gerbang security keras adalah DA-version (§2.3). Ini
peta severity/gerbang sesi, bukan jalur baru: tidak ada
primitif host pra-SLA baru di init ini.

## 1. Urutan persis entry → dispatcher (fakta)

### 1.1 crt0 `0x0` (ARM)

Vektor `b 0x24`; simpan `r0` (pointer boot-arg dari DA1)
ke `[0x40000020]` (`0x24–28`, pool `0xFC`); relokasi image
bila PC ≠ `0x40000000` (`0x2C–58`); stack per mode
(`0x5C–AC`); copy `.data` dan nol-kan BSS
`0x40066F60–0x400769C0` (`0xB0–E8`, pool `0x100–124`) —
hba UFS `0x40069788`, runtime `0x400727D8`, boot-arg
salinan `0x4006ED50` semua di BSS ini, jadi **semua state
DA1 di RAM dibuang**; FPU enable; `blx 0xC18`; return =
self-loop `0xF8`.

### 1.2 Pre-main `0xC18` (kernel mini, sebelum main)

| # | Site | Target | Isi/return |
|---|---|---|---|
| 1 | `0xC1E–22` | memcpy `0x10C5C` | boot-arg `0x58` B dari `*[0x40000020]` → `0x4006ED50`; tanpa validasi di sini |
| 2 | `0xC26` | `0x73E8` runtime default | level `+4=2`, channel `+8=1` (UART), packet `0x1000`, cap `0x2000000`, reset-key `+0x24=0x68`, dram struct default; **menimpa apa pun, sebelum warisan host dibaca** |
| 3 | `0xC2A` | `0x11024` | init heap/list (global + `0xBB2C`, tail `0x10E94`); return diabaikan |
| 4 | `0xC2E` | `0x11620` | stub `bx lr` |
| 5 | `0xC32–36` | ops `0x64C00[0]=0x6F94` channel select | cek USB `0x42CD4`: ada → raw=USB send/recv, UART2 tetap di-init `0x12998`, USB init `0x42C18(2)`; tidak ada → raw=UART ops `0x64C20` (atau 0 bila `0x11CE8()==0`, UART2 send tetap dipasang di `+0x14`); return selalu 0 |
| 6 | `0xC40–42` | log `"***0.Enter DA_loop.***"` | level ≤2: **selalu tercetak** (default §5) |
| 7 | `0xC46` | `0x11624` channel init | runtime default lagi, USB ops `0x64CA0[+4]=0x42C5C(4,0)`; **gagal → assert `cmd_bootstrap2.c:0x39` + self-loop `0x11648`** |
| 8 | `0xC58` | `0x1054` thread-init-early | list thread 32 entri + struct thread awal; tanpa HW |
| 9 | `0xC6A` | `0x714` arch-early | `blx 0x4A8`, VBAR `mcr p15`, `0x122F2`, `blx 0x504`, tail `0x12300`; return diabaikan |
| 10 | `0xC7C/80/84` | `0x10C4` stub, `0xB70`, `0x14DC` timer | `0xB70`: `0x12B8` + region heap 1 MiB `0xE90`; `0x14DC→0x1236C`: **GPT/timer di-init ulang** (MMIO `0x10008000/08/50/54`, clock `0x10003010` bit13 dibersihkan), tanpa poll |
| 11 | `0xC96–A8` | thread create+resume | `"monitor"` entry `0x430A0`, stack `0x2000`, prio `0x10`; alloc gagal → assert self-loop `0xBCA` di `0xE90` |
| 12 | `0xCBA–CC` | thread create+resume | `"bootstrap2"` entry main `0x1CD0`, arg boot-arg ptr, stack `0x100000`, prio `0x10` |
| 13 | `0xCDE–E8` | critical counter `0x64BA0` −1 | nol → `blx 0x3D4` (enable IRQ, inferensi dari pasangan `0x3E4` di sink log) |
| 14 | `0xCFA` | `0x10F8` scheduler | tidak pernah return normal (loop `0x110E`); main jalan sebagai thread bootstrap2 |

Log bernomor pre-main (`0.Enter DA_loop` s.d.
`10.exit_critical_section`, pool `0xD0C–D3C`) semuanya
bergerbang level ≤2 = selalu jalan pada default.

### 1.3 Main `0x1CD0` (thread bootstrap2)

1. Log `"***8.Enter bootstrap2***"` (level ≤2, runtime
   masih default — warisan host belum disalin).
2. **Magic**: `[0x4006ED50] == 0xFE4A4D42` (`0x1CE2–EA`,
   pool `0x1E00/04`); salah → log
   `"bootstrap2 argument magic error. halt."` (level ≤4)
   → **self-loop `0x1CFA` permanen**, tanpa status host.
3. Copy warisan (`0x1D36–6A`): boot-arg `+8`/`0x18` →
   dram struct `0x4006EEB0+0x18` (flag/base/size);
   boot-arg `+0x20`/`0x38` → runtime `0x400727D8`
   (menimpa default #2 di atas, termasuk log level/
   channel host); runtime `+0x28` project →
   `[0x4006ED30+0x14]`. Field boot-arg `+4` (bit1 flag
   DA1) tidak dibaca main/platform; literal
   `0x4006ED54` nol site di DA2 (scan run ini).
4. Cap img-auth dari dram size (`0x1D66–AC`): size
   ≥64 MiB → `+0x18=0x1000000`; ≥128 MiB → `0x2000000`;
   selain itu `0x4000000/0x8000000` menurut ambang
   `0x12C00000`. Pada dram stub DA1 4 GiB (brutal41)
   hasilnya cap terkecil `0x1000000`.
5. `platform_init 0x11664` (`0x1DBC`), return void.
6. Registry pra-SLA `0x11B68` (`0x1DDC`, brutal26:
   7 entri; alloc node gagal → assert hang).
7. Notify `0x73C8` (`0x1DEE`): kirim framed type-1
   payload `0x434E5953` ("SYNC", pool `0x73E0`) lewat
   channel ops `0x64BF0[+4]=0xC030→0x732C`; return
   diabaikan main. Ini bukti host-visible init lolos.
8. Dispatcher major `0x7160` (`0x1DF2`, brutal26).
   Dispatcher return → main return 0 → thread selesai;
   tidak ada notify/registry ulang.

## 2. platform_init `0x11664` baris demi baris

Pool `0x1181C–11884` dibaca run ini; `r5=lr` untuk assert.

1. **Packet**: runtime `+0x10=0x200000`; `+0x14=0x10000`
   bila system_os `+0xC==1`, selain itu `0x200000`
   (`0x11670–80`). Menimpa packet DA1 `0x8000`.
2. **`0x195C8` mt6359_probe** (`0x11682`), return
   diabaikan, log `"mt6359_probe() pass in bootstrap2"`
   tanpa syarat. Isi sebenarnya: loop 12 entri tabel,
   tiap entri `0x1A968` = memcpy 12 B ke registry
   `0x4006C55C` (`0x195CE–1960C`). **Nol akses PMIC/
   PWRAP/HW** — label probe menyesatkan; tidak bisa
   hang selain memcpy. Beda total dari reset-key PWRAP
   DA1 brutal44: DA2 tidak menyentuh register PMIC
   `0xA12` di init.
3. Runtime `+0x1C |= 3` (`0x11694–9C`).
4. **Security-status stub `0x11BE4`** (`0x1169E`):
   `*arg=1; return 0` — tiga instruksi. Jadi flag
   `sp+0xC` selalu 1 dan blok security §2.3 **selalu
   jalan** di build ini; cabang `"skip security"`
   (`0x11808`) kode mati. Log `"fail to get security
   status"` tidak pernah tercetak.
5. **Strap storage**: `r4=[0x100056F0]` (`0x116BA–D0`,
   pool `0x11828`; satu-satunya literal strap di DA2,
   scan run ini), log `"strap2: 0x%x=0x%x"`;
   `&0x60000==0` → UFS, `==0x20000` → eMMC, selain itu
   assert §2.2. Dibaca ulang dari HW, tidak diwarisi
   dari DA1.
6. **Storage init ulang** §3; sukses → get-info
   (return diabaikan), type ditimpa `0x30` UFS.
7. **Blok security** §2.3 (hanya sesudah storage
   sukses; storage gagal assert lebih dulu).

### 2.2 Assert storage

Init UFS/eMMC return nonzero atau strap tak dikenal →
log `"all storage init fail"` → assert `0x10E50`
(`cmd_bootstrap2.c:0x88`, expr `"0"` pool `0x1185C`)
→ **self-loop `0x11778` permanen**. Sama persis kelas
DA1 brutal45, WDT sama-sama mati (§6).

### 2.3 Blok security (wajib, sesudah storage)

| Site | Target | Gagal = |
|---|---|---|
| `0x11780` | `0x1778` ROM-info: baca storage `0x3000` B di search-offset (`0x1C4C` read-labor), cari `"AND_ROMINFO_v"` (`0x1812–16`), customer name, sdl (`0x1528/15F0`); tulis global `0x400724CC/50`, flag `0x40069194/99` | log `"ROM INFO NOT FOUND..."`, **lanjut** |
| `0x11792` | `0x491C8` HACC init | log `"HACC init...fail"`, lanjut |
| `0x117AA` | `0x4A968` custom init (pool `0x11870` alamat Thumb nonzero selalu, `cbz` tidak pernah) | log `"custom init fail. 0x%x"`, lanjut |
| `0x117C2` | `0x4A930` custom public key | log `"custom public key init fail."`, lanjut |
| `0x117D6` | `0x48E48` DA-version: `0x4AA78` ambil versi, bypass bila 0 (`"bypass da ver check"`), selain itu banding `0x49628` + hitung bit | **assert `cmd_bootstrap2.c:0xA3` + self-loop `0x117FA`** |

Jadi satu-satunya gerbang keras security pra-dispatcher
adalah DA-version; ROM/HACC/custom hanya menyiapkan
state untuk verify/SLA pasca-dispatcher dan kegagalannya
ditelan. Isi daun HACC/custom (crypto engine) tidak
diaudit baris demi baris run ini (§8); yang fakta urutan,
return, dan tidak adanya assert di pemanggilnya selain
DA-version. ROM-info adalah **baca storage internal
pra-SLA** (bukan handler host): isi partisi yang korup
bisa membuatnya gagal, tapi gagalnya tidak menghang.

## 3. Storage init ulang + configure UFS di DA2

Wrapper UFS ops `0x64D30[0]=0xFD38` (pool `0x11830`),
persis pola DA1 brutal42/45 dengan offset DA2:

1. `0xED28(0,0)` pasang ops hba, return diabaikan
   (`0xFD48–4C`).
2. **Probe `0xDF78`** (`0xFD50`): basis controller
   disalin ke hba segar `0x40069788`, retry luar
   `r6=4` (`0xDF84`), host-enable `0xC220`, link
   startup, NOP, fDeviceInit, descriptor-length,
   device-info, provision default, check LU,
   configure/copy, LU-ready, power-mode — struktur
   dan timeout daun yang sama kelasnya dengan DA1
   brutal42 (query 55 dtk inferensi, exec 5 dtk),
   tidak diaudit ulang per daun. `[hba+0x134]=-1`
   ditulis apa pun hasil probe (`0xFD54–5C`).
3. Gagal → return `0xC0040060` → assert §2.2.
4. Sukses → blkdev struct `0x4006B7C4` memset `0x24`,
   type 3, blksz `0x1000`, registrasi `0x104E0`
   (`0xFD76–9C`); registrasi gagal pun return
   `0xC0040060` yang sama (`0xFDA0–AE`) — beda kecil
   dari DA1 yang return-nya praktis selalu 0.
5. **Clear-WP `0xFC94`** (`0xFDBE`, brutal46:
   `0xFC94→0xFB78→0xFAF0`), return hanya dilog
   (`0xFDC2–CE`). Maks 3 tulis RPMB lagi.
6. Get-info ops `[+4]=0x1003C` ke `0x40071F50`
   (`0x116EC–F6`): copy config 3 LU `0xDED4`, ukuran
   LU `0xE628`/LU aktif, id/fw/serial/vendor dari hba;
   return diabaikan platform.

**Configure ulang adalah konsekuensi BSS segar.**
Flag descriptor-length, latch provision `hba+0x108`,
`bBootEnable hba+0x56`, salinan boot-LU, tabel length:
semuanya nol lagi di DA2, force provision `+0x10C=0`
(setter ctrl-13 hanya pasca-SLA, brutal20). Syarat
masuk configure persis brutal43 §2, string dan pool
DA2 terverifikasi run ini: `"new UFS is found,
configuring it ..."` pool `0xDA50`, geometry/write
error `0xD838/DA04`, `"LU Configuration Check OK"`
`0xE548`, `"retry number exceeded (reinit host)"`
`0xE22C`. Akibat sesi:

- DA1 lolos tanpa configure **tidak** menjamin DA2
  lolos tanpa configure: baca device-desc/config yang
  gagal transient di DA2 saja (dua kali) memicu
  rewrite layout + lock di DA2, sebelum notify SYNC.
- DA1 yang sempat configure+lock: DA2 normalnya lolos
  cek atas config baru; tapi pemicu transient di DA2
  mencoba configure kedua yang bisa ditolak lock
  (inferensi semantik lock brutal43 §6.4) → error
  tulis → assert §2.2, sesi mati sesudah DA1 sukses.
- Total maks per sesi penuh: **8 tulis configuration
  descriptor + 8 set lock** (4 DA1 + 4 DA2) dan
  **6 tulis RPMB clear-WP** (3+3), counter RPMB naik
  per tulis sukses (brutal46). Waktu patologis query
  55 dtk juga berlipat dua tahap.
- Host tidak mengendalikan pemicu/isi; `ufs_provision`
  warisan tetap tidak dibaca (brutal20, terkonfirmasi
  tidak ada pembaca di jalur init run ini).

Cabang eMMC ops `0x64D50[0]=0x129E8`: `0x133D8` boot-
channel check, blkdev type 1 blksz `0x200`, tail
`0x12F64`; gagal → assert §2.2. Daun eMMC tidak diaudit
(tidak terjangkau strap UFS, pengecualian sama
brutal45). Get-info eMMC `0x12C78` ke `0x40071EE4`,
return diabaikan.

## 4. Peta hang-gate permanen pra-dispatcher

Semua sesudah WDT mati warisan (§6); pemulihan hanya
power-cycle/sesi baru, host hanya melihat SYNC tidak
datang (kecuali log aktif).

| Gerbang | Site | Tertutup oleh |
|---|---|---|
| Sink log UART pre-main (§5) | poll `0x12850` | **tidak bisa host** (default level2/channel1) |
| Channel/USB init assert | `0x11648` | HW USB; return `0x42C5C` selalu 0 di daun yang dibaca, gerbang praktis mati |
| Alloc thread monitor/bootstrap2 | assert `0xBCA` | heap segar, stack tetap; praktis mati |
| Magic boot-arg salah | self-loop `0x1CFA` | builder DA1 selalu benar; hanya jump langsung/salah DA |
| Strap tak dikenal / storage init gagal (termasuk configure error/lock) | assert `0x11778` | strap UFS + link/LU lolos; gerbang HW nyata utama |
| DA-version invalid | assert `0x117FA` | versi DA pasangan; ROM/HACC/custom gagal ditelan |
| Sink log sesudah main copy (§5) | poll `0x12850`/`0x417E8` | `log_level>4` atau `log_channel=0` warisan env |
| Registry pra alloc | assert di `0x700C/7064` (brutal26) | heap segar; praktis mati |
| GPT tidak maju | delay daun berbasis GPT (kelas brutal44) | timer di-init ulang `0x1236C`; GPT beku = timeout UFS ikut beku |

Tidak ada assert/self-loop lain di main/platform/
pre-main permukaan ini (scan self-loop run ini:
`0xBCA, 0x1CFA, 0x11648, 0x11778, 0x117FA` yang
terjangkau jalur init; sisanya handler/daun lain).
Return yang ditelan: heap/arch/timer init, mt6359,
get-info, clear-WP, ROM/HACC/custom, notify SYNC.

## 5. Log sink DA2 — sebagian di luar kendali host

Getter `0x3D5C` = runtime `+4`; printf `0x10E00`
vsnprintf `0x11120` buffer `0x200` → sink `0x3D68`;
assert `0x10E50` buffer `0x400` → sink yang sama.
Sink: critical-section counter `0x64BA0` (IRQ off
`blx 0x3E4` di masuk, on `blx 0x3D4` di keluar),
lalu runtime `+8`:

- **bit1 framed**: header 16 B `{0xFEEEEEEF,2,len+4,1}`
  + payload lewat raw-send `[0x64C00+0x10]`
  (`0x737C–A4`); di USB itu bulk DMA `0x423E0→0x417BC`
  dengan **poll bit0 status DMA `0x417E8–EC` tanpa
  batas**. Juga mengotori kanal data host (desync,
  kelas brutal31/45).
- **bit1 mati, bit0 UART**: `[0x64C00+0x14]` UART2
  send `0x129D0→0x1285C→0x12850`: **poll
  `[uart+0x14]` bit5 (`0x12852–56`) tanpa batas**
  sebelum tulis THR. UART2 di-init `0x12998`
  (baud `0xE1000` inferensi 921600) di kedua cabang
  channel select.
- **channel 0**: sink return 0, nol kirim.

Beda menentukan dari DA1 brutal45: **log pre-main dan
log pembuka main jalan sebelum runtime warisan host
disalin**, dengan default level 2/channel 1, jadi
`log_level>4`/`log_channel=0` dari env DA1 **tidak**
mematikan ±10 baris log UART pre-main. Bila UART2
macet, DA2 hang di log pertama sesudah channel select,
sebelum magic/platform, dan host tidak punya saklar
untuk mencegahnya dari env. Sesudah copy main §1.3,
gerbangnya sama seperti DA1: tertutup penuh oleh
level>4 atau channel 0. Assert platform/security
tetap lewat sink: channel aktif + sink macet = hang
di assert sebelum self-loop, hasil akhir sama.

## 6. WDT DA2 — driver ada, init tidak menyentuhnya

Keluarga WDT DA2 lengkap (literal `0x10007000` tiga
site `0x1DDE0/1DFC4/1DFF0`, scan run ini): deglitch
`0x1DD8C` (MODE `0x230001FF`, delay 40/70), rst-from
`0x1DDE4`, set rstmode `0x1DE74`, reset `0x1DE88`,
disable `0x1DFD8` (deglitch + clear EN bit0 key
`0x22000000`), pet `0x1DFF4` (`0x1971` ke
`0x10007008`), wrapper disable `0x1E008`
(rst-from + rstmode 4 + disable), reset-key PMIC
`0x1E01C` (register `0xA12` via RMW `0x1AA00`→PWRAP
`0x1BA50`). Semuanya hanya terjangkau lewat power ops
`0x64CB0` (`+0x10` reset-key, `+0x18` reset, `+0x1C`
disable) atau caller handler/shutdown.

Di urutan init §1–2 **tidak ada call power ops sama
sekali**: tidak ada WDT-off ulang, tidak ada pet,
tidak ada enable, LENGTH `0x10007004` nol literal di
DA2. Keadaan yang berlaku adalah warisan DA1:
WDT mati sejak `platform_init` DA1 (brutal17/45),
rstmode=4. Konsekuensi dua arah: hang init DA2 tidak
pernah di-reset WDT (permanen per sesi), dan stream/
dispatcher pra-SLA tidak dibatasi WDT. Reset-key
PMIC juga tidak diterapkan ulang; nilai runtime
`+0x24` warisan tidak dibaca init DA2.

## 7. Boot-arg warisan DA1 → konsumen DA2

Builder DA1 VA `0x20245A–49C` (disassembly run ini):
magic `0xFE4A4D42`, `+4` = bit1 boot-flag preloader,
`+8`/`0x18` = struct dram DA1 `0x271158` (flag/base/
size stub 4 GiB jalur D5, brutal41), `+0x20`/`0x38` =
runtime DA1, jump `0x40000000` r0=`0x271020`.
Konsumen init DA2 persis §1.3–2: magic (gerbang),
dram flag/base/size (cap + get_ram_info kelak),
runtime log level/channel (sink §5), system_os
(packet), project `+0x28` (pir pasca), img-auth cap
dihitung ulang lalu `+0x1C|=3`. Tidak dikonsumsi
init: flag `+4`, reset-key `+0x24`, ufs_provision
`+0x34` (mati, brutal20), charger/dram-bugfix (tidak
disalin builder). Skip-erase `+0x2C`/project hanya
berdampak pasca-SLA (brutal20/26). Jadi warisan host
yang menentukan gerbang init DA2 hanya dua:
log level/channel (sesudah pre-main) dan system_os
(packet); sisanya tetap/argumen DA1.

## 8. Inventaris side-effect + pengecualian (99%)

Side-effect pra-dispatcher, urut: BSS/data DA2
ditimpa; boot-arg disalin; channel USB/UART di-init
ulang (register USB `0x1120000E/0x11CC00xx` inferensi,
UART2 baud); GPT/timer di-init ulang; thread/scheduler
hidup (monitor thread jalan bersamaan, isinya tidak
diaudit); runtime packet/cap/`+0x1C` ditimpa; mt6359
registry RAM; **storage: link/host UFS di-reset ulang,
fDeviceInit ulang, configure LU maks 4× + lock,
blkdev baru, clear-WP RPMB maks 3×, get-info**;
ROM-info dibaca dari storage; HACC/custom state
di-init; byte log UART/framed; notify SYNC. Tidak ada
tulis partisi/GPT/vbmeta/MCUPM, tidak ada handler
host yang jalan sebelum dispatcher, tidak ada
WDT/reset-key/charger disentuh init.

Pengecualian eksplisit:

- Nol uji perangkat; strap, link UFS, UART2, DMA USB,
  GPT, ROM-info, DA-version unit anonim tidak dibaca
  offline. Sukses/gagal gerbang mana pun di unit
  nyata tidak diklaim.
- Daun tidak diaudit baris demi baris: isi HACC
  `0x491C8`/custom `0x4A930/4A968`/DA-version
  `0x4AA78/49628` di bawah antarmuka return, monitor
  thread `0x430A0`, arch `0x714` daun ARM, USB init
  `0x42C5C` daun, eMMC, vsnprintf `0x11120`, daun
  UFS di bawah probe (status brutal42/43 apa adanya,
  offset DA2 dipetakan di permukaan wrapper/probe).
- Nama register USB/UART/GPT/HACC dan semantik lock
  UFS inferensi standar + string; fakta adalah offset,
  bit, urutan, return.
- Scan literal/self-loop/BL linear Capstone skipdata;
  struct-escape/`blx` ops formal pengecualian yang
  sama (brutal20/40/45). Klaim "tidak ada call power
  ops di init" = permukaan §1–2 yang dibaca utuh +
  caller scan keluarga WDT.
- Build DA unit bisa beda dari acuan `fd05df0a…`;
  offset milik build ini. Handler DA2 brutal26 tidak
  dibedah ulang sesuai tugas.

**Vonis akhir brutal48: DA2 init pra-SLA = crt0/BSS
segar → kernel pre-main (channel/timer/thread, log
UART default tak terkendali host) → main magic+copy
warisan → platform (packet, mt6359 registry tanpa HW,
strap ulang, storage-init ulang penuh termasuk
configure_new_ufs maks 4× lagi dan clear-WP 3× lagi,
security wajib dengan DA-version satu-satunya gerbang
keras) → registry pra → notify SYNC → dispatcher.
Hang permanen bernama: magic, storage/configure,
DA-version, sink log (pre-main di luar saklar host),
alloc/channel assert praktis mati. WDT tetap mati
warisan DA1, driver DA2 tidak dipanggil init.
Side-effect persisten selain clear-WP brutal46 yang
menentukan adalah configure LU ulang DA2 — total sesi
maks 8 tulis config + 6 tulis RPMB — bukan jalur
host baru; g/p(sesi)/B tidak digeser oleh peta ini,
yang berubah label sesi DA2: sama tidak read-only-nya
dengan DA1, dua kali.**
