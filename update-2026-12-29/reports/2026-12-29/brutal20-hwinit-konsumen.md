# Brutal20 sudut A — konsumen field DA1 environment/hw_init sampai driver

Tanggal: 29 Des 2026. Offline, tanpa PoC/payload, HP tidak disentuh.
Acuan: `brutal19-da1-da2-sisa.md`, `brutal19-panel.md`, ledger aio-hardbrick.
Binary: `MT6833_2.bin`, 771152 byte, sha256
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`.
DA1 file `0x39DC`, code len `0x51918`, VA `0x200000`. DA2 file `0x553F4`,
code len `0x66F5C`, VA `0x40000000`. Semua offset di bawah VA Thumb.

## Vonis ringkas

Tidak ditemukan primitif host pra-registry baru dari konsumen field
environment/hw_init. Hasil per field:

| Field host | Konsumen terbukti | Kelas |
|---|---|---|
| log_level runtime `+4` | getter + compare verbosity DA1/DA2 | konfigurasi sah |
| log_channel runtime `+8` | pilih channel output bit0/bit1 | konfigurasi sah |
| system_os runtime `+0xC` | DA2: ukuran packet; DA1: hanya log | konfigurasi sah |
| ufs_provision runtime `+0x34` | tidak ada pembaca langsung DA1/DA2 | tampak mati |
| skip_erase_boot2 runtime `+0x2C` | DA2 erase dispatcher, skip boot2 saja | konfigurasi sah, perlu jalur erase DA2 |
| project type runtime `+0x28` | Yocto lk lookup + reroute write-labor | konfigurasi sah |
| project struct selain `+0x14` | tidak ditemukan | tampak mati |
| charger param `0x271170` | tidak ditemukan; probe charger sebelum hw_init | tampak mati, celah ops |
| dram bug-fix addr `0x271078` | tidak ditemukan; EMI/init_dram jalur lain | tampak mati, celah DRAMC |

Provision UFS paksa yang nyata hanya lewat storage-ctrl kode 13 + re-init,
yang di DA2 berada di handler pasca-SLA `set_ufs_config`; di DA1 tidak ada
caller host terdaftar untuk kode 13. Field environment `ufs_provision`
tidak tersambung ke jalur itu.

Implikasi panel: bukti ini melemahkan `H_hwinit` brutal19 sebagai sumber
provision/tulis-alamat/skip-policy, tetapi tidak membuktikan
`H_hwinit=0` mutlak karena celah struct-escape/ops di bawah. Tugas ini
tidak mengubah titik/rentang panel19.

## Metode dan celah descent

- Scan literal word pada semua offset 2-byte untuk alamat global target,
  lalu verifikasi site `ldr [pc]` dan konteks fungsi. Ini jalur bukti
  utama untuk klaim "tidak ada pembaca langsung".
- Runtime DA1 `0x2713C0`: 27 site literal-load terdeteksi. Runtime DA2
  `0x400727D8`: 36 site. Akses offset dalam window `0x90` diperiksa
  manual; alias register sesudah dipakai ulang adalah false positive dan
  dibuang (mis. DA2 `0x4000549C` ops `+0x28`, bukan runtime;
  `0x40009670` decode di dalam literal pool, bukan site nyata;
  DA1 `0x201D98` ops `+0xC`, bukan runtime system_os).
- Scan akses offset negatif dari base global tetangga
  (`0x271000/0x271020/0x271080/0x271084/0x271090/0x271140/0x271158/
  0x271174/0x2711E0/0x271310/0x2713A8/0x2713B0/0x2712B0`) tidak menemukan
  akses nyata ke charger/project/dram; hasil yang muncul false positive
  (`mov #-1`, `adc #-1`).
- Tidak ditemukan `movw/movt` pembentuk alamat runtime/charger/project/
  dram dari scan halves yang dilakukan.
- Recursive descent terarah dari main/ops/handler + literal xref.
  TBB storage-ctrl DA1 `0x208DA0` dan DA2 `0x4001017C` dibaca dan
  dipetakan manual. Descent otomatis penuh tidak bersih: TBB/TBH tanpa
  batas `cmp` yang pasti over-read tabel, dan `blx` register banyak
  (orde ratusan site). Ops table relevan (storage, EMI, PMIC, channel)
  diresolusi manual; `blx` lain adalah pengecualian eksplisit.
- DA2 entry `0x40000000` tampak header GFH; jalur copy boot-arg ke
  `0x4006ED50` belum ditelusuri penuh. Layout field cukup dari builder
  DA1 + main DA2, tetapi ini celah kecil yang dinyatakan.

## Peta writer → boot-arg → runtime DA2

Urutan main DA1 `0x201700`: runtime default `0x2037DC`, heap init
`0x209788`, ops stub, channel init, charger probe awal `0x209DD4`,
sync `0x203758`, environment `0x203438`, hw_init `0x203560`, ops init,
platform/storage `0x209E44`, registry `0x20A018`, dispatcher `0x2031FC`.
Environment/hw_init memang pra-registry/pra-SLA (brutal19).

Default runtime DA1 di `0x2037DC`: `+0=2`, `+4=2`, `+8=1`, `+0xC=1`,
`+0x10/+0x14=0x1000`, `+0x18=0x2000000`, `+0x20=1`, `+0x24=0x68`,
`+0x28=1` project, `+0x2C=0` skip_erase, `+0x30=0`. `+0x34`
ufs_provision tidak diinisialisasi eksplisit; diduga BSS nol.

Writer environment DA1 `0x203438`: log_level `0x2034CC` → `+4`,
log_channel `0x2034D0` → `+8`, system_os `0x2034D4` → `+0xC`,
byte host `&3` di `0x2034D6–0x2034DE` → `+0x34`. Sesudah itu hanya log.

Writer hw_init DA1 `0x203560`: charger alloc pointer → `[0x271170]`
(`0x2035FA–0x2035FC`, tidak di-free); project memcpy `0x18` ke
`0x271008`, `[struct+0x14]` → runtime `+0x28` (`0x203658–0x20366C`);
dram u64 payload `+0x18` → `[0x271078]` (`0x203690–0x203698`);
skip_erase payload `+0x14` → runtime `+0x2C` (`0x2036C2–0x2036C8`).
Project/dram/skip/unknown alloc di-free di `0x2036DE`; charger tidak.

Boot-arg DA1 di SRAM `0x271020`, dibangun sekitar
`0x20245A–0x20249C`: magic `0xFE4A4D42`, `+4` bit boot-flag,
`+8` sepanjang `0x18` dari struct DRAM `0x271158`
(`0x271140+0x18`), `+0x20` sepanjang `0x38` dari runtime `0x2713C0`.
Jadi yang dibawa ke DA2: project, skip_erase, disable_sparse `+0x30`,
ufs_provision `+0x34`. Charger pointer, project struct lengkap, dan
dram bug-fix tidak disalin. Jump `0x40000000` dengan `r0=0x271020`.

Main DA2 `0x40001CD0`: boot-arg dari `0x4006ED50`, magic dicek
`0x40001CE2–0x40001CEA`, copy `+8`/`0x18` ke `0x4006EEC8`, copy
`+0x20`/`0x38` ke runtime DA2 `0x400727D8`
(`0x40001D3A–0x40001D6A`), project `+0x28` disalin ke
`[0x4006ED30+0x14]=0x4006ED44`, cap `+0x18` dihitung ulang dari DRAM
size, lalu platform/storage `0x40011664`, registry pra-SLA
`0x40011B68`, dispatcher `0x40007160`.

Layout global tetangga DA1: `0x271000` heap free-list head,
`0x271008` project struct `0x18`, `0x271020` boot-arg `0x58`,
`0x271078` dram u64, `0x271090` storage/pir, `0x271140` DRAM/EMI,
`0x271170` charger pointer, `0x271174` eMMC info, `0x2711E0` UFS info,
`0x271310` boot-flag, `0x2713C0` runtime. Literal `0x271170` hanya di
pool hw_init `0x203728`; `0x271008` hanya `0x203720`; `0x271078` hanya
`0x203754` hw_init dan `0x203854` default init. DA2 tidak punya literal
`0x271170/0x271008/0x271078/0x2713C0`.

## Per field

### log_level `+4`, log_channel `+8`, system_os `+0xC`

- Log level: getter DA1 `0x201D68`, DA2 `0x40003D5C`
  (`ldr r0,[runtime+4]; bx lr`), dipakai pola `cmp #2/#4; bhi skip_log`.
  Host mengatur verbosity saja. Keyakinan tinggi.
- Log channel: output DA1 `0x201D74` membaca `[runtime+8]`; bit1 memilih
  ops channel `0x238E88+8`, bit0 memilih `+0xC`. Framing recv
  `0x20330C` juga cek bit1 di `0x20331E–0x203376`. DA2 setara sekitar
  `0x40003D68`. Shutdown menulis `+8=1` (DA1 sekitar `0x202542`, DA2
  sekitar `0x4000545E`). Konfigurasi output sah. Keyakinan tinggi.
- System_os: DA1 hanya writer + log; tidak ada pembaca lain yang
  terbukti. DA2 platform init `0x40011670–0x40011680`: `+0xC==1` →
  packet `+0x14=0x10000`, selain itu `0x200000`. Tidak ada efek
  SLA/policy yang ditemukan. Keyakinan sedang-tinggi.

Nilai ekstrem log_level/log_channel hanya kena compare/bit-test pada
konsumen yang ditemukan; tidak ada OOB/format issue yang terbukti.

### ufs_provision `+0x34` — tampak mati

Tidak ditemukan pembaca runtime `+0x34` di DA1/DA2 selain writer
environment, log environment `0x203518`, dan copy boot-arg sebagai
bagian runtime `0x38`. Tidak ada getter khusus `+0x34`.

Konsumen provision nyata adalah hba UFS `+0x10C` force_provision dan
flag custom `+0x108`, bukan runtime. DA1: platform init `0x209E44`
memilih storage dari MMIO `0x100056F0 & 0x60000`; UFS ops `0x238FAC`
(init `0x20895C`, get-info `0x208C60`, ctrl `0x208D80`). String
`'[UFS] Custom force provison=%d...'` di `0x23FA1A`, diload `0x206FEE`,
nilai dari hba `0x274248+0x10C/+0x110/+0x114/+0x118`. Di
`0x206F66–0x206F78`, bila flag `+0x108` bit0 mati, force `+0x10C`
dinolkan. Getter custom `0x238D34/0x238D3A/0x238D3E` konstanta
(TW `-1`, TW no-red `1`, HPB `-1`). Writer hba `+0x10C` relevan:
`0x206F78` dan `0x20701C` menolkan, `0x208E98` storage-ctrl case 13
set nilai (clamp `>2` menjadi 0, set flag `+0x108` bit0 di
`0x208E90–0x208EA8`). TBB ctrl `0x208DA0` kode 1–18 dipetakan manual;
kode 13 → `0x208E90`, 14 TW, 15 TW no-red, 16 HPB, 17/18 HPB pinned,
6/7/8/10/11 unsupported. Menurut brutal19 handler DA1 terdaftar hanya
memakai ctrl kode 9 konstan; tidak ada jalur host DA1 pra-SLA ke 13.
Flag `+0x108` diduga BSS nol saat init pertama, jadi force DA1 praktis
0 kecuali writer lain yang belum ditemukan.

DA2 pola sama: UFS ops `0x40064D30` (init `0x4000FD38`, get-info
`0x4001003C`, ctrl `0x4001015C`, TBB `0x4001017C`), string Custom di
`0x40050D78`, writer nol `0x4000E360/0x4000E404`, ctrl set force
`0x40010274`. Handler `set_ufs_config` DA2 `0x40011FC8` pasca-SLA
(brutal14/19): recv struct `0x1C`, log force dari struct host baru,
panggil ctrl 13,14,15,16,18,17 (`0x40012092–0x40012144`), re-init UFS
(`0x40012160–0x40012164`). Runtime `+0x34` dari DA1 tidak dibaca
sebelum UFS init DA2 maupun oleh handler ini.

Vonis: `ufs_provision=1` dari environment tidak terbukti memaksa
provisioning. Keyakinan sedang-tinggi untuk "tidak ada pembaca
langsung", sedang untuk "mati total" (celah struct-escape/`blx`).

### skip_erase_boot2 `+0x2C` — konsumen nyata, konfigurasi sah

DA1: tidak ada pembaca selain writer/log. DA2: erase dispatcher
`0x40003DC4`, cek di `0x40003E30–0x40003E44`. Struct partisi di `r4`:
`[r4+4]==3` → return 0; `[r4+4]==2` dan runtime `+0x2C!=0` → log
`'#SKIP ERASE BOOT2'` (`0x4004C84F`), return 0. Bila tidak skip, lanjut
ops storage (eMMC `0x40064D50` di `0x40003E46`, UFS `0x40064D30` di
`0x40003E80`) dengan offset/size struct `+0x48/+0x50`. Caller BL
langsung: `0x400040A6`, `0x40004118`, `0x40004180`, semuanya dalam
fungsi erase/format range sekitar `0x40003F62–0x4000418E` — jalur
format/download DA2 yang menurut ledger brutal14 pasca-SLA; rantai
caller sampai handler tidak ditutup ulang di tugas ini, jadi kelas
reachability dinyatakan bersyarat pada ledger itu.

Efek hanya tidak meng-erase boot2 pada erase yang memang sudah
dipanggil. Tidak mengubah policy/img_auth/SLA/alamat tulis, tidak
meng-erase partisi lain. Nilai host tidak dibatasi 0/1; konsumen hanya
cek nonzero. Keyakinan tinggi untuk konsumen+efek, sedang untuk
reachability persis.

### Project type `+0x28` dan struct `0x271008`

Hanya `[struct+0x14]` yang terkonsumsi, lewat runtime `+0x28`.
Default 1 Normal, 2 Yocto. DA1 pir lookup `0x203E0C`: storage flag
`[0x271090]==0` dan project `==2` → log Yocto, lk info hard-code dari
eMMC struct `0x271174+8/+0xC`; selain itu lookup `'preloader'`.
DA2 pir `0x4000825C` pola sama (`0x4000826A–0x40008270`, eMMC struct
`0x40071EE4`). Write-labor DA2 `0x40004378–0x4000439A`: project `==2`
dan `[struct+4]==1` sesudah switch eMMC gagal → tail `0x4000428C`
dengan argumen ter-nol-kan (`r0=1,r1=4,r2=0,r3=0`, stack nol); bukan
tulis alamat bebas. Global DA2 `0x4006ED44` hanya punya site writer
literal `0x40001D5C`; tidak ada pembaca literal. Field struct lain dan
global itu tampak mati. Nilai selain 2 jatuh ke jalur Normal pada
konsumen yang ditemukan. Tidak ada efek SLA/signer/img_auth.
Keyakinan sedang-tinggi untuk project type, sedang untuk "field lain
mati total".

### Charger param `0x271170` — tidak ditemukan konsumen

Literal hanya writer hw_init; tidak disalin ke boot-arg; DA2 tidak
mereferensikan alamat itu; string probe charger hanya DA1
(`0x240ED4/0x240F19`). Probe charger awal `0x209DD4` jalan sebelum
sync/environment/hw_init, jadi param host tiba sesudah probe.
Handler battery `devc_set_battery_opt` DA1 sekitar `0x202874`
(string `Charger_VBUS_limit` `0x23C935` diload `0x202900`) membaca/
menulis runtime `+0x20`, bukan charger pointer secara literal; PMIC ops
`0x238F44` diresolusi sebagian (stub `0x2164E1...`, entry `+0x14/+0x24`
dipanggil handler). Ops init sesudah hw_init di main
(`0x238ED8[0]/[0xC]` stub, `0x238EE8[0]=0x213369`, EMI
`0x238F70+4=0x233E44`, platform `0x209E44`) tidak punya literal charger.
Scan base tetangga/offset negatif negatif.

Isi alloc sepenuhnya host-controlled dan pointer tidak di-free, jadi
konsumen tersembunyi lewat ops/`blx` yang belum teresolusi tetap celah
nyata, bukan bukti mati mutlak. Keyakinan sedang.

### Dram bug-fix addr `0x271078` — tidak ditemukan konsumen

Literal hanya writer hw_init + default init penol u64; tidak ke
boot-arg; DA2 tidak mereferensikan. String `'Write DRAM repair address
is allowed/forbidden!'` DA1 `0x23D18C/0x23D1B3`, DA2
`0x4004DD14/0x4004DD3B`, tanpa literal-load yang ditemukan — diduga
dead string/sisa codebase. EMI ops DA1 `0x238F70`
(`0x233D68/0x233E44/0x233E64/0x234170/0x233FA4`) bekerja dari tabel
`0x23A178`, global `0x277220`, struct DRAM `0x271140`, tanpa literal
`0x271078`. Handler `cmd_init_dram` DA1 `0x202744` memakai blob EMI
host (`+0x12`, `+0x70`, type `+0x6C`) dan struct `0x271140`, bukan
global bug-fix. Platform DRAM detect juga struct `0x271140`.

DRAMC init lebih dalam (`0x211000–0x234000`) bisa menerima struct
argumen hasil copy tidak langsung; negatif mutlak belum terbukti.
Keyakinan sedang.

## Tepi lama, dikoreksi/dikuantifikasi

- Alloc hw_init bukan `malloc(0)`: `0x2097BA(0x40,len)` menukar argumen
  ke aligned_alloc `0x20967C(size=len, align=0x40)`. Ukuran blok
  `align4(len+0xC)+0x40` (minimum `0x4C`), header di `ptr-0xC`,
  tanpa memset. Koreksi brutal19: buffer payload tidak di-nol-kan;
  recv framing `0x20330C` menulis payload host, sisa field di luar
  `len_byte` adalah stale heap. Discriminator `[alloc+8]`, project
  `+0x14`, dram `+0x18`, skip `+0x14` bisa membaca stale heap bila
  `len_byte` pendek, termasuk sisa payload param sebelumnya yang
  di-free. Tetapi host dapat mengirim nilai yang sama langsung lewat
  param normal, jadi tidak ada keuntungan primitif yang terbukti.
  Baca `[alloc+8]` untuk `len=0` masih di dalam slack blok, bukan OOB
  heap yang terbukti.
- Heap DA1 `0x101000–0x110000` = `0xF000` byte (init `0x209788`,
  ukuran dari `0x204B3C`). Charger type-1 tidak di-free dan pointer
  ditimpa: 255 param `len=255` butuh blok ±`0x14C` × 255 ≈ 84.660 >
  61.440, jadi exhaustion tercapai dan alloc NULL masuk jalur error
  hw_init (log + halt). Kelas DoS sesi pra-registry saja; host memang
  bisa menggantung sesi dengan tidak mengirim. Bukan rantai tulis.

## Pra-registry vs pasca-SLA

Pra-registry yang terbukti berdampak: verbosity/channel log, packet
size DA2, skip erase boot2 (efek di dalam erase DA2), pilihan Yocto,
DoS heap charger, stale-heap field pendek. Tidak satu pun membuka
tulis/flash/provision tanpa SLA.

Pasca-SLA yang tetap gerbang: `set_ufs_config` ctrl-13 + re-init
provision, format/erase range, download/write-labor. SLA DA2 tetap
gerbang utama sesuai ledger; tidak ada bypass baru dari sudut ini.
TXWIN tetap lead terpisah, tidak disentuh tugas ini.

## Pengecualian eksplisit

1. `blx` register/ops table belum teresolusi penuh; konsumen charger/
   dram/project lewat pointer struct yang diteruskan sebagai argumen
   (struct-escape) belum dibuktikan negatif mutlak. Site runtime yang
   mungkin meneruskan pointer (mis. DA1 `0x201C1E/0x2033AC`, DA2
   `0x40003698` membaca `[runtime]` saja) tidak menunjukkan escape
   `+0x2C/+0x34`, tetapi audit escape menyeluruh tidak dilakukan.
2. DRAMC init dalam dan PMIC/charger ops belum dibedah sampai daun.
3. Rantai caller erase DA2 sampai handler/registry bersandar pada
   ledger brutal14, tidak ditutup ulang di sini.
4. Jalur copy boot-arg DA2 ke `0x4006ED50` dan entry GFH belum penuh.
5. BSS nol untuk `+0x34` dan hba `+0x108` adalah dugaan layout, bukan
   bukti inisialisasi.
6. Descent TBB/TBH otomatis over-read; hanya switch storage-ctrl yang
   dipetakan manual. Angka visited descent tidak dikutip sebagai
   closure.

## Keyakinan akhir

- Tidak ada pembaca langsung ufs_provision/charger/project-struct/
  dram: sedang-tinggi (literal scan), turun ke sedang untuk klaim
  mati total karena pengecualian 1–2.
- Skip_erase dan project type konfigurasi sah terkonsumsi: tinggi
  untuk efek, sedang untuk reachability erase.
- Log/system_os konfigurasi sah: tinggi/sedang-tinggi.
- Kesimpulan "tidak ada primitif pra-registry baru dari konsumen
  hw_init/environment": sedang-tinggi. Ini melemahkan `H_hwinit`
  brutal19, bukan menutupnya ke nol dan bukan mengubah panel.
