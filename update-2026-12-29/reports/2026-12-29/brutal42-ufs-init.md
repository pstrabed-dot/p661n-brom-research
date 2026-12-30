# Brutal42 — Daun UFS link-init DA1: timeout/retry/assert, strap, LU (P661N MT6833)

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/kirim/beli/login, unit brick anonim.
Binary `MT6833_2.bin` 771.152 B sha256 dihitung ulang run ini
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`.
DA1 file `0x39DC`, VA `0x200000`, len `0x51A18`. Acuan:
brutal40 (platform_init/strap/assert-hang), brutal41
(boot-arg `+8`=3), brutal20 (provision). Semua offset VA
DA1, disassembly Capstone sendiri run ini. Fakta = dibaca
dari kode run ini; inferensi ditandai eksplisit.

**VONIS: daun UFS tidak punya poll tak berujung dan tidak
punya assert sendiri; semua gerbang kerasnya ber-retry
terbatas lalu return error ke assert-hang platform
`0x209FA4`.** (1) Timeout daun: host-enable ±100 ms,
UIC/DME ±500 ms per perintah, link-startup 4 percobaan,
NOP 10×100 ms, query descriptor/flag/attr 55 dtk per
perintah, exec-cmd 5 dtk (60 dtk opcode `0x42`),
fDeviceInit set/read masing-masing 10×, tunggu clear
5 dtk (§2). (2) Assert di rentang driver UFS
`0x204000–0x209C00` hanya dua self-loop null-hba
`0x205A04`/`0x20735A`, tak terjangkau dari init karena
hba selalu global `0x274248`; assert nyata tetap satu,
di platform_init sesudah WDT mati (§3). (3) Strap storage
tetap satu baca `0x100056F0` di seluruh DA1 (scan literal
run ini: satu site `0x209FC0`); daun UFS tidak membaca
strap lain — gear/lane dari DME attr lalu dicap HS-G3/
1 lane, bukan strap (§4). (4) **LU adalah gerbang +
efek samping terbesar daun ini**: config LU dinilai tidak
OK (active ≤2, boot LU ≠2, byte device-desc `+8`=0, atau
salinan boot-LU tidak cocok) → DA1 menulis ulang
configuration descriptor (`configure_new_ufs`) lalu
reinit host, maks 4 probe; gagal tulis/geometry →
init gagal → assert-hang. Sebaliknya LU-ready,
active=0, descriptor-length, get-device-info, power-mode
set, clear write-protect BOOT1/BOOT2/USER, dan get-info
semuanya return-diabaikan/ditutupi (§5). (5) Sisa
p(sesi) brutal40 tidak digeser naik oleh audit ini:
daunnya terbatas dan kebanyakan gagal ditelan; risiko
nyata tinggal link/HW mati, LU-cfg yang memicu
reconfigure berulang, dan worst-case waktu query 55 dtk
yang bisa melewati timeout host walau DA sendiri tidak
hang (§6). Usulan panel tetap p(platform/storage lolos |
sync/env/hw lolos) **0,98 [0,94–0,995]** per sesi
power-cycle, dengan catatan waktu §6.

## 1. Peta jalur init UFS (fakta)

`platform_init 0x209E44` strap UFS → ops `0x238FAC[0]=
0x20895C` (`0x209EB0–B6`):

1. `0x207940(0,0)` return **diabaikan** (`0x208970–74`):
   pasang ops hba `+0x194..+0x1C4` (`0x2078B8`, varian 1)
   dan byte hba `+0x131=1`. Arg tetap, tidak bisa gagal
   di jalur ini (varian >2 return −1 di `0x207966`,
   tidak terpakai).
2. `0x206B90` ufshcd probe/init — satu-satunya penentu:
   return nonzero → `0x20895C` return `0xC0040060`
   (`0x208984–98`) → platform assert-hang `0x209F86`.
   Return 0 → registrasi blkdev `0x209104` (type 3,
   blksz `0x1000`), lalu clear-WP `0x2088B8` yang
   return-nya hanya dilog (`0x2089E2–F6`, §5.4).
3. Get-info ops `[+4]=0x208C60` return diabaikan platform
   (`0x209EC6–D0`, §5.5).

Isi `0x206B90`: `0x205110` set basis tetap
`{UFSHCI 0x11270000, 0x10003000, PHY 0x11FA0000, 0x448,
3, 15, 15}` ke struct `0x27422C`, disalin ke hba
`0x274248` (`0x206BA2–BEA`; byte hba `+0x130=6` = tag
tetap, hba `+0xC=1`). Ops daun yang dipakai:
`+0x1A0=0x207318` NOP, `+0x1A4=0x207348` flag query,
`+0x1A8=0x2073AC` attr query, `+0x1AC=0x207410` baca
descriptor, `+0x1B0=0x20748C` tulis descriptor,
`+0x1B4=0x2072F8`/`+0x1B8=0x2072FE` DME get/peer-get
→ `0x2051A4`, `+0x1BC=0x207304` DME set → `0x2051DC`.
Semua query lewat `0x20598C`/`0x2059EC` → tunggu
`0x2056D8`; semua UIC lewat `0x2050DC` → tunggu
`0x20508E`.

## 2. Timeout/retry daun (fakta; satuan inferensi timer)

Timer: GPT `0x10008048` dibaca `0x20A2B0` (median 3×),
delay `0x20A38C` = arg×13 tick, `0x20A48C→0x20A3B8`
konversi arg→±arg×13000 tick (`0x20A358`, dihitung
ulang run ini: 5→65003, 55000→715028600). Inferensi:
tick 13 MHz, delay pertama µs, kedua ms — cocok string
`timeout_ms` di `0x205778`. Semua timeout di bawah
bergantung GPT maju; GPT beku = delay/poll ikut beku
(§7).

| Gerbang | Offset | Batas | Gagal = |
|---|---|---|---|
| Host enable: reset toggle `[0x10003000+0x448]` bit3, 10 µs + 10 ms | `0x204DD0`, `0x204E88` | poll HCE `[mmio+0x34]` bit0: 21 cek, 20×5 ms ≈100 ms | return −1; percobaan pertama langsung return init, tanpa retry (`0x206BEC–C00`) |
| UIC/DME satu perintah | `0x2050DC→0x20508E` | poll IS `[mmio+0x20]` bit10: 5001 iterasi ×100 µs ≈500 ms; HCS bit3 mati di awal → −1 seketika (`0x2050E0–108`) | −1; kebanyakan pemanggil mengabaikan (attr link di bawah) |
| Link startup | `0x206C06–DB8` | **4 percobaan** (`r8`=1..4, `cmp #5`): tiap percobaan DME attr `0xD0A60000`/`0x15850000` + `0x205BB8` (4 UIC) + UIC cmd `0x16` `0x2050DC`, semua return attr diabaikan; cek device-present HCS `[mmio+0x30]` bit0 | UIC gagal / device absent (`r4`=−1) → log `link startup fail, retrying` + host-enable ulang; host-enable ulang gagal → keluar dengan error link lama; habis 4 → return error link |
| Siap UTP sesudah link | `0x206CD0–CEC` | **tanpa retry**: `[mmio+0x30]` bit1–7 harus ==7, sesudah tulis `[mmio+0x50/54/24]` | `r4`=−1 → return init (bukan −11, tidak masuk retry luar) |
| NOP OUT | ops `+0x1A0=0x207318` | 10× query timeout 100 ms (`0x20731C–32E`) | return error NOP → return init |
| fDeviceInit set (flag 6=1) | `0x206D12–DEA`, ops `+0x1A4` | **10× query 55 dtk** (`movw 0xD6D8` di `0x20738A`) | return error terakhir → return init |
| fDeviceInit read/clear | `0x206D38–E08` | read 10×55 dtk; read sukses tapi flag masih 1 → busy-query ulang tanpa delay sampai 5 dtk (`0x4C4B40` µs, `0x206D2A`) | read habis → return error; tidak clear 5 dtk → `r4`=−22 return init |
| Descriptor length ×6 | `0x206E62–F60`, `0x205AA4` | 6× query 55 dtk (id 0/8/4/1/2/7) | **ditoleransi**: panjang default `0x40/0x62/6/0x90/0x23/0x44` disubstitusi, init lanjut; sekali saja per sesi (flag `0x274228`) |
| Query descriptor/flag/attr umum | `0x2059EC`, `0x207348`, `0x2073AC` | 55 dtk per perintah, tunggu `0x2056D8` poll IS bit tag / GPT | −15 timeout (`0x205780`), −16 OCS, −17 task-response, 15 kasus khusus (`0x205812–936`) |
| Exec-cmd (LU-ready, RPMB, device-info queue) | `0x205B18` | 5 dtk; 60 dtk bila byte cmd `+0xA==0x42` (`0x205B68–7A`) | return ke pemanggil; di init hampir semua diabaikan (§5) |
| Power-mode set | `0x205558→0x205334` | DME berantai + tunggu interrupt UIC_POWER_MODE IS bit4 5001×100 µs ≈500 ms (`0x2054C8–F4`), cek UMPCRS bit8–10==1 | return dilog saja di `0x20718A–1A8`, init tetap sukses |
| Retry luar probe | `0x206D6E–D86` | `r6`=4; hanya error **−11** yang mengulang ke host-enable `0x206BEC` | −11 ke-4 → log `retry number exceeded (reinit host)`, return −11. Satu-satunya penghasil −11 di daun ini adalah configure-LU sukses (§5.2); scan `mvn #0xA` rentang UFS: hanya `0x20665E` |

Catatan gerbang yang **tidak** ada: tidak ada retry
host-enable pertama, tidak ada retry cek siap-UTP,
tidak ada fallback gear/lane lebih rendah bila link
gagal (attr link tetap), tidak ada status error ke host
— semua kegagalan keras bermuara assert-hang platform
yang sama, host hanya melihat notify SYNC tidak datang.

## 3. Assert/hang daun (fakta)

Scan linear Capstone skipdata `0x204000–0x209C00` run
ini: nol call assert `0x2095E4`, dua self-loop:

- `0x205A04`: query descriptor `0x2059EC` bila hba==NULL
  (`0x205A02 cbnz` / `b .`).
- `0x20735A`: flag query `0x207348` bila hba==NULL
  (`0x207358 cbnz` / `b .`).

Keduanya tak terjangkau dari init: semua pemanggil
melewatkan hba global `0x274248` (literal scan run ini:
7 site, semua global yang sama) atau `0x20667C` yang
selalu return global itu. Loop lain di daun semuanya
berbatas hitungan/GPT: link 4, NOP/flag 10, LU 8 entri
config (`0x20604A–78`), active-LU dari hitungan 8 entri
itu, descriptor/quirk list `0x208F8A–9E` berjalan di
tabel statis berterminator 0. Jadi hang permanen dari
daun ini hanya lewat tiga jalan: (a) return error →
assert-hang platform `0x209FA4` (WDT sudah mati,
power-cycle = sesi baru); (b) GPT tidak maju sehingga
delay/poll berbasis GPT tidak pernah selesai; (c)
struct-escape yang merusak hba/list — di luar bukti
offline (§7). Tidak ada assert isi storage, GPT
partisi, atau LU di daun ini.

## 4. Strap (fakta + batas)

- Satu-satunya baca strap storage: `[0x100056F0] &
  0x60000` di `platform_init 0x209E96–AA`; literal
  `0x100056F0` muncul **satu site** di seluruh DA1
  (scan word run ini). `0`=UFS, `0x20000`=eMMC,
  lain=assert-hang. Daun UFS tidak membaca ulang strap
  dan tidak punya fallback jenis storage lain.
- Yang mirip strap di daun bukan strap: basis tetap
  `0x205110` (UFSHCI/clock/PHY), reset toggle clock
  `0x204DD0`, hitung ulang register PHY `0x238D88`
  (baca-tulis `0x11FA8030/34`, `0x11FA8130/34`, tanpa
  poll), quirk vendor dari descriptor `0x208F6C`
  (hba `+0x24`), gear/lane maksimum dari DME attr
  `0x15810000/0x15610000/0x15870000/0x15860000`
  (`0x20526C`) lalu dicap HS-G3 + 1 lane di
  `0x205558` (`0x205568–5B4`). Gagal baca attr gear =
  return −1 dari `0x20526C`, tapi tertutup bug masking
  §5.3.
- Akibat: strap salah/tak dikenal tetap vonis brutal40
  (selalu gagal tiap sesi, bukan transient); strap UFS
  benar tidak menjamin link naik — itu gerbang §2,
  bukan strap.

## 5. LU (fakta)

### 5.1 Cek config: return diabaikan, efek samping menentukan

Urutan sesudah fDeviceInit clear: descriptor-length
(§2) → `0x208F6C` get-device-info+quirk return
**diabaikan** (`0x206F62–66`; di dalamnya `0x206684`
baca device/vendor/HPB/health descriptor 55 dtk dan
3 queue-cmd 5 dtk, semua kegagalan hanya mengosongkan
field) → provision default dari hba `+0x108` BSS 0
(force `+0x10C=0`, brutal20/40 tetap) → `0x205FCC`
check_lu_cfg return **diabaikan langsung**
(`0x206FF6–700`), tapi menulis hba `+0x52`=active LU
dan menentukan cabang berikutnya lewat nilai return
yang dibandingkan belakangan:

- check_lu_cfg baca configuration descriptor (55 dtk),
  hitung 8 entri: active = type 1 (type 2 ikut bila
  hba `+0xF1`), boot = entri 0–1 berbyte kedua ≠0.
  Active ≤2 atau boot ≠2 → return −19 (`0x206092`);
  baca descriptor gagal → return error baca.
- Cabang configure (`0x20700C–54`): force provision
  `+0x10C==2` → lewati semua cek LU. Selain itu,
  **salah satu** dari hba `+0x56==0` (byte device-desc
  `+8` nol atau get-device-info gagal sebelum
  `0x20670E`), check ==−19, atau force==1 → force
  dinolkan lalu configure §5.2. Error check selain −19
  (mis. timeout baca −15) dengan `+0x56≠0` justru
  lolos ke salinan boot-LU `0x206AEC` (baca config
  lagi 55 dtk, return diabaikan); salinan 3 LU pertama
  ke hba `+0x1C8` harus memenuhi `+0x1C8≠0, +0x1C9==1,
  +0x1D8≠0, +0x1D9==2` (`0x207038–54`), kalau tidak →
  configure juga. Jadi hampir semua kegagalan LU
  bermuara configure, bukan return error langsung.

### 5.2 Configure_new_ufs: tulis config descriptor, maks 4×

`0x206620→0x206100`: baca geometry descriptor (55 dtk;
gagal → return error, tanpa tulis) → hitung ukuran LU
`0x205C50` ×3 (pembagian geometry; `udiv` nol = 0 di
ARM, tanpa trap) → susun 8 entri LU → **tulis
configuration descriptor** ops `+0x1B0` (55 dtk;
gagal → return error) → set flag attr `0x205C34`.
Sukses → wrapper `0x206620` reset clock `0x204DD0`
lalu return **−11** (`0x20665E`) → retry luar §2:
probe ulang dari host-enable, maks **4 probe total**,
jadi maks 4× tulis config dalam satu sesi bila cek LU
tetap gagal/`+0x56` tetap 0; sesudah itu return −11 →
assert-hang platform. Ini efek samping tulis ke UFS
sebelum SLA, di dalam init DA1 biasa — bukan primitif
host (host tidak mengendalikan isi config; isinya
dihitung dari geometry + provision default 0), tapi
sesi yang LU-cfg-nya dinilai buruk tidak read-only.
Unit brick anonim yang UFS-nya pernah terbaca 128 GB
(brutal40 §3) inferensinya LU-cfg sudah OK sehingga
jalur ini tidak terpicu; itu inferensi, bukan bukti
isi config unit.

### 5.3 LU-ready, 26 MHz, power-mode: kebanyakan ditelan

- Active LU hba `+0x52==0` → log `bug: active_num_lu
  shall not be 0`, **lanjut**, bukan gagal
  (`0x207068–7C`). Tag tetap 6 sibuk → LU-ready
  dilewati (`0x205160`, `0x207082–88`).
- Per LU aktif (≤8): cmd `0x2077DA` + exec `0x205B18`
  timeout 5 dtk, retry hanya dalam jendela 15 ms
  (`0x3A98` µs, `0x207094–C6`) — send yang timeout
  5 dtk langsung melewati jendela; return per LU
  diabaikan. Well-known LUN `0xC4` sama
  (`0x2070C8–104`).
- Baca attr 26 MHz `0x205B84` gagal → lompat power-
  mode, bukan gagal (`0x207104–0E`). Nilai ≠1 → set
  attr `0x205B9A`; **set gagal adalah gerbang keras**
  return error (`0x207116–34`).
- Get max power-mode `0x20526C` gagal → `r4=r7`
  (`0x2071AE`), r7 = error baca 26 MHz; bila baca itu
  sukses r7=0 sehingga kegagalan power-mode
  **tertutup jadi sukses** (`0x206D6E→2071B2`). Set
  power-mode `0x205558` return hanya dilog.

### 5.4 Clear write-protect BOOT1/BOOT2/USER

Koreksi rincian brutal40 §2: `0x2088B8` bukan cek LU
generik, tapi `ufs_clr_write_protect` berurutan
partition 1,2,3 wp_type 4 (`0x2088BA–916`), gagal
pertama menghentikan sisanya. Jalur clear:
`0x20879C→0x208714` RPMB read-counter
(`0x208110`, 2 exec-cmd) + secure-WP conf-block write
(`0x207DD0`, 3 exec-cmd), tiap exec 5 dtk. Return
akhir hanya dilog pemanggil `0x20895C`; init tetap
sukses dan blkdev sudah terdaftar sebelum ini.

### 5.5 Get-info sesudah init

`0x208C60`: salin config 3 LU `0x206AEC` (cache hba
`+0x132==1` dari §5.1, kalau tidak baca lagi 55 dtk;
gagal → return `0xC0040060`), ukuran LU0–2
`0x207240` (exec 5 dtk per LU berbyte enable ≠0),
id/fw/serial/vendor dari field hba. Platform
mengabaikan return-nya; kegagalan di sini tidak
menghang sesi, hanya mengosongkan info.

## 6. Waktu worst-case dan p(sesi)

Normal (device menjawab): semua tahap milidetik,
notify SYNC datang sesudah platform_init. Patologis
tapi terbatas (link naik, query tidak dijawab):
fDeviceInit set saja 10×55 dtk = 550 dtk sebelum
return; descriptor-length 6×55 dtk dan device-info
±5×55 dtk + 3×5 dtk semuanya ditelan sebelum LU;
configure menambah geometry+tulis 110 dtk per probe,
maks 4 probe. Jadi DA bisa sibuk **puluhan menit**
sebelum assert-hang/sukses, jauh melewati timeout
tunggu host pada umumnya — kegagalan sesi praktis di
keadaan itu ditentukan timeout host/power-cycle,
bukan hang DA. Sebaliknya link mati cepat: 4 percobaan
× (8 UIC ×0,5 dtk) + host-enable ≈ belasan detik lalu
return → assert-hang diam.

Usulan panel: angka brutal40 **tidak digeser** —
p(platform/storage lolos | sync/env/hw lolos, sesi
power-cycle, host menunggu cukup lama) **0,98
[0,94–0,995]**. Alasan tidak naik: gerbang keras
host-enable/link/NOP/fDeviceInit/set-26MHz/LU-configure
nyata dan belum teruji di unit brick dengan build ini.
Alasan tidak turun: tidak ada poll/assert tak
berujung di daun, strap satu baca, dan mayoritas
kegagalan LU/descriptor/power/WP ditelan atau
diperbaiki sendiri lewat configure+reinit. Sisa
p(sesi) sesudah laporan ini praktis tetap QMU dan g,
ditambah satu syarat operasional: host harus menunggu
notify SYNC tanpa timeout pendek, dan sesi yang
memicu configure-LU tidak read-only (§5.2).

## 7. Pengecualian eksplisit (99%)

- Nol uji perangkat run ini; bukti UFS unit brick dari
  log tool lain (brutal40 §3), build DA sesi itu tidak
  terverifikasi identik `fd05df0a…`, isi LU config unit
  tidak dibaca offline.
- Satuan µs/ms/ms-55dtk adalah inferensi dari konstanta
  timer ×13/×13000 dan string `timeout_ms`; frekuensi
  GPT persis tidak dibaca dari datasheet run ini.
  Semua batas hitungan (4/10/21/5001/8) fakta kode.
- Nama register HCS/HCE/IS/UMPCRS dan attr DME adalah
  inferensi UFSHCI/UFS standar dari offset/bit; yang
  fakta adalah offset, bit, dan cabangnya.
- Scan assert/self-loop linear skipdata bisa salah
  tafsir byte literal sebagai instruksi dan sebaliknya;
  dua self-loop yang dilaporkan terverifikasi manual
  konteks cabangnya, ketiadaan assert lain di rentang
  UFS keyakinan sedang-tinggi, bukan formal.
- hba `+0x20` (pemilih jalur DME `0x20513C` di
  `0x206C24/206CCA`) tidak ditemukan penulisnya di
  rentang UFS; diasumsikan BSS 0 sehingga jalur inline
  yang jalan. Struct-escape/`blx` ops belum tertutup
  formal (brutal20/40).
- RPMB daun di bawah `0x208110/0x207DD0` (HMAC, frame)
  tidak diaudit baris demi baris; yang diaudit batas
  exec-cmd dan return-nya. eMMC, PMIC/I2C reset-key,
  timer delay daun di luar GPT tetap pengecualian
  brutal40.
- Build DA1 unit bisa beda dari acuan; offset/nilai
  milik build ini.

**Vonis akhir brutal42: daun UFS link-init tertutup
sebagai gerbang terbatas, bukan tembok hang. Timeout/
retry semua berangka, assert hanya null-hba tak
terjangkau plus assert platform, strap tetap satu
baca, dan LU kebanyakan ditelan — kecuali config LU
buruk yang memicu tulis ulang configuration descriptor
+ reinit maks 4× sebelum assert-hang. Risiko sesi yang
tersisa dari daun ini: HW/link mati, LU-cfg buruk
berulang, dan waktu query 55 dtk yang mengalahkan
timeout host; bukan poll tak berujung.**
