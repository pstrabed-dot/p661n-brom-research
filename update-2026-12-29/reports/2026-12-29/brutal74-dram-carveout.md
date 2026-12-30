# Brutal74 — Peta DRAM/carveout traversal wrap 0x40000000–0xFFFFFFFF (E1 brutal72) — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
langkah eksekusi/flash/kirim/beli/login. Bahan dibaca
asli: brutal72 (E1/E3/E4), brutal73 (DEVAPC/abort),
brutal24 §2 (decode DRAM), brutal7-sisa §2 (mblock),
timing-assert §1a/1d (urutan main/handshake).
Verifikasi ulang run ini ke binary lokal preloader
acuan `preloader_b_143_8ysh.img` sha256 `44a9722d…17d9`
(VA = file + `0x1FFF10`) dan DA1 2024 lokal
`MT6833_2.bin` sha256 `fd05df0a…3d02`, DA1 file
`0x39DC` VA `0x200000` len `0x51A18`. Metode: sapu
string/literal 64K-aligned, dump tabel mblock,
disassembly Capstone main/tz_init/sec_init/gz_pre_init.
Ini audit mekanisme, bukan panel: tidak ada titik
digeser.

## Vonis

**E1 brutal72 — crash/reset prosesor lain karena
carveout DRAM tertimpa selama traversal 3 GiB —
TERTUTUP sebagai mekanisme penghuni, dengan sisa
terbuka kecil yang berpindah kelas ke E4.**
Alasannya urutan boot, bukan peta alamat: pada tahap
DA1, penghuni carveout normal-boot (ATF/TEE/SSPM/
MCUPM/LK, apalagi SCP/modem yang bahkan tidak ada di
preloader) **belum dimuat dan belum dijalankan**.
Semua load itu ada di main preloader *sesudah*
`bldr_handshake` kembali (`0x22B216` → DEVAPC init
`0x22B270` → `tz_init 0x22B290` → SSPM/TEE/LK),
sedangkan sesi DA mengambil alih di dalam handshake
itu sendiri (dispatcher cmd jump DA, noreturn) —
main pasca-handshake tidak pernah tercapai dalam
sesi DA yang berhasil. Jadi stream traversal menimpa
sel DRAM yang pada tahap ini tidak dieksekusi
prosesor mana pun: AP menjalankan DA1 dari SRAM,
core sekunder terparkir/power-off, koprosesor belum
start. **Tidak ada lubang decode di 3 GiB pertama**
untuk varian RAM ≥4 GiB: tabel mblock statis hanya
memuat carveout tetap di `0x48200000–0x49100000`
(LK/ATF/dram-buf/boottags) dan entri dinamis
gz/SSPM/MCUPM beralamat/ukuran 0 (diisi saat reserve
normal-boot), nol literal/string yang menunjukkan
hole, alias, atau batas rank/channel di dalam
`0x40000000–0xFFFFFFFF`. Sisa terbuka bukan E1:
keadaan default EMI MPU/DEVAPC pada tahap DA
(proteksi region bisa menjawab SLVERR ke QMU) tidak
terbukti dari binary — itu kelas E4/p(QMU) (queue
stop karena respons error), bukan crash prosesor
lain, dan tidak boleh dihargai dua kali. **Koreksi
timing terhadap brutal73 §3**: DEVAPC init
`0x208178` (caller tunggal `0x22B270`) adalah
pasca-handshake, jadi dalam sesi DA ia **belum
berjalan** sebelum DA1 — keadaan DEVAPC tahap DA1
adalah default reset/BootROM, bukan konfigurasi
preloader. Vonis E6a brutal73 tidak berubah (mask
IRQ + nol handler DA1 berdiri sendiri), tapi
inferensi penyusutan E8 melemah dan sisa E18
bertambah satu butir (default DEVAPC/EMI-MPU).
**Pengaruh ke 0,85: nol geser** — menutup E1
menghapus satu alasan menurunkan 0,85, bukan
menaikkan titiknya; massa E1 tidak pernah dihargai
terpisah. **ΔU eksak 0,00pp; U tetap
0,6176377227799%, B tetap 0,14025.**

## 1. Peta DRAM dari binary (fakta)

- **Tabel mblock statis preloader `0x267EB0`**
  (entri `{addr,size,name_ptr}`, dibaca ulang run
  ini): `sram 0x100000+0x20000`, `cache share
  0x200000+0x80000`, `dram buf 0x48F00000+0x100000`,
  `boottags 0x49000000+0x100000`, `LK
  0x48200000+0x400000`, `ATF 0x48C00000+0x200000`,
  lalu `gz`/`SSPM-reserved`/`MCUPM-reserved`/
  `PICACHU para` semuanya **addr=0, size=0** di
  tabel statis. Artinya carveout tetap yang dikenal
  preloader seluruhnya terkumpul di 0x82–0x91 MiB
  pertama DRAM (`0x48200000–0x49100000`); carveout
  dinamis belum punya alamat sampai reserve
  normal-boot mengisinya. Nol entri di sisa
  `0x49100000–0xFFFFFFFF`.
- **Literal DRAM 64K-aligned** (sapu run ini,
  wilayah kode+rodata preloader `0x201000–0x280000`):
  yang bermakna hanya `0x40000000` (basis, tabel
  fungsi `0x263EB0`/`0x264840`), `0x40200000` (muat
  DA, `0x208DEC`/`0x2237BC`), `0x48200000` ×5,
  `0x48C00000` ×5, `0x48E00000` (pool tz_init
  `0x23FDF4`), `0x48F00000` ×3, `0x49000000`,
  `0x49100000`, dan tabel ukuran DRAM 64-bit di
  `0x263EA0–0x263ECC` (`0x20000000, 0x30000000,
  0x40000000, 0x60000000, 0x80000000, 0xC0000000` —
  opsi ukuran, bukan alamat). Sisanya pola
  instruksi/konstanta non-alamat. **Nol literal
  batas hole** (mis. akhir DRAM di tengah traversal,
  jendela alias, remap) di kedua binary.
- **DA1**: literal 64K-aligned bermakna hanya
  `0x40000000` ×2 (`0x23A1D0`, `0x251850` — basis
  boot_to/DA2) dan `0x40200000` (`0x231B7C`);
  string `dram_baseaddress: 0x%llx, size: 0x%llx`
  (`0x23C6F8`, `0x241048`) base+size 64-bit,
  `sysob_ram.dram,type=%d,base_address=%llx,
  size=%llx` (`0x23CA73`). Nol tabel carveout, nol
  mblock (sapu string `mblock` DA1 = 0).
- **EMI/rank/channel**: string preloader
  `DRAM rank0 size:0x%llx` (`0x252DDE`), `rank1`
  (`0x252DF6`), `[EMI] ch%d, rk%d, dram addr: %x`
  (`0x252E0E`), `EMI ch_cnt/rk_cnt/rank%d size`
  (`0x257FD5–0x257FF5`); DA1 padanannya
  `0x24C886/0x24C89E/0x24C8B6`, `EMI_CONA=%x`
  (`0x24BCFC`), `EMI_CONH=%x`
  (`0x24BD09`). Decode channel/rank adalah
  interleave EMI di bawah alamat fisik kontigu —
  tidak ada string/literal batas rank yang jatuh
  di dalam 3 GiB pertama; untuk RAM ≥4 GiB batas
  ukuran fisik (≥4 GiB dari basis) berada **di
  luar** traversal menurut aritmetika brutal24 §2.
  Yang tidak dibuktikan binary: granularitas
  interleave persis dan konfigurasi rank unit —
  keduanya tidak menciptakan hole alamat fisik
  (inferensi kelas EMI MediaTek, keyakinan sedang-
  tinggi; hole akan tampak sebagai mblock/literal
  remap, yang nol).
- **String carveout**: preloader memuat
  `atf-reserved` (`0x25C291`), `atf-ramdump-reserved`
  (`0x25C385`), `atf-log-reserved` (`0x25C39A`),
  `tee-reserved` (`0x25CA03`), `tee-secmem`
  (`0x25C62D`), `gz-tee-static-shm` (`0x2538C4`),
  `SSPM-reserved` (`0x2553BD`), `MCUPM-reserved`
  (`0x25552D`), `lca_reserved_mem` (`0x255782`),
  `sec_mem_cfg.svp_mem_start/end` (`0x25C770/78A`),
  `res_mem_cfg.start/size` (`0x25C7FD/80F`).
  Sapu hitungan run ini: preloader `scp`/`SCP` = 0,
  `carveout` = 0; DA1 `sspm/SSPM/mcupm/MCUPM/tee/
  TEE/scp` = 0, `atf` hanya substring `platform`,
  `SCP` satu hit byte kode `0x2270BA` (bukan
  string), `modem` hanya `vmodem`/`VMODEM`/
  `MODEM_TEMP_SHARE_CTRL` (PMIC/PWRAP) plus
  `[md_power_down]…power off Modem` (`0x24672F`).
  SCP dan modem bukan penghuni tahap preloader/DA1
  sama sekali.

## 2. Urutan boot: penghuni belum start pada tahap DA1 (fakta kode)

Main preloader `0x22AF18` (disassembly run ini +
timing-assert §1a):

1. Pra-handshake: `platform_init 0x235A50`
   (`0x22AF5A`, termasuk DRAM init, CONNSYS init,
   boot-device), `sec_init 0x23C704` (`0x22AF74`),
   dconfig, boot-reason/charger, `part_init`,
   `gz_pre_init 0x226E84` (`0x22B078`),
   `store_switch_to_dram`, part_dump, rpmb,
   seclib meta-mode.
2. `bldr_handshake 0x227EE4` dipanggil `0x22B216`.
   Di dalamnya dispatcher `0x208930` menerima
   Send-DA/jump-DA; jump DA bersifat noreturn ke
   image DA (fuzz-preloader-protokol cmd `0xD5`,
   jump tetap via `0x22AE30`). Sesi DA yang
   berhasil **tidak kembali** ke main.
3. Pasca-handshake (hanya bila handshake kembali
   tanpa DA): `bl 0x234068` (`0x22B26C`), DEVAPC
   init `bl 0x208178` (`0x22B270`), `tz_init
   bl 0x23FD04` (`0x22B290`), lalu label
   `sec_boot_check`/`trustzone pre init`
   (string `0x25539B/0x2553AA`, xref pool
   `0x22B27A` base `0x255397`+`0x13`), load
   SSPM (`sspm_a/sspm_b` `0x2553CB/3D2`), TEE
   (`tee_a/tee_b` `0x2554F6/4FC`), LK, image lain,
   dan akhirnya `Others, jump to ATF`
   (`0x2555F8`).

`tz_init 0x23FD04` sendiri (disassembly run ini)
baru di titik itulah me-reserve carveout:
`mblock_alloc 0x22C43C` dengan pool tetap
`0x48C00000` (`0x23FDF8`) ukuran `0x200000`
(`0x23FD16`, atf-reserved), lalu alokasi
`0x80000` (ramdump) dan `0x40000`×2 (log) —
semua pasca-handshake. Reserve TEE
(`reserved_tee_addr/size` `0x25CA10`, teearg
`secDRamBase/secDRamSize` `0x25C925/942`) ada di
fungsi `0x240xxx` rantai tz yang sama. SSPM start
(`%s SSPM Start %s ddr reserved mode` `0x2554BE`)
juga pasca-load normal-boot.

Konsekuensi untuk traversal: pada saat DA1
menerima stream, wilayah `0x48200000–0x49100000`
dan calon wilayah tee/sspm/mcupm/gz adalah DRAM
kosong (atau sisa isi boot sebelumnya — tidak
dieksekusi siapa pun), bukan firmware hidup.
Menimpanya tidak bisa meng-crash prosesor lain
karena tidak ada prosesor lain yang menjalankannya.
Ini menutup E1 sebagaimana dirumuskan brutal72
("isi carveout yang sedang dipakai firmware lain
tertimpa") — premis "sedang dipakai" gugur oleh
urutan kode.

Yang hidup pada tahap DA1, untuk kelengkapan:
AP boot core (DA1 di SRAM `0x200000+0x80000`),
USB/QMU, EMI/DRAMC, PMIC/PWRAP, UFS controller
(belum tentu aktif), CONNSYS yang di-init
`platform_init` (firmware-nya dimuat kernel, bukan
preloader — inferensi kelas; nol string load
connsys-fw di preloader run ini), dan core AP
sekunder terparkir. Tidak satu pun mengeksekusi
dari DRAM traversal; stack/heap DA1 di SRAM
(brutal7-sisa §2, brutal9). Sisa isi DRAM dari boot
sebelumnya (mis. LK/ATF lama pada warm reboot)
tidak mengubah vonis: tanpa prosesor yang
menjalankannya, menimpa hanya mengubah byte mati.
Pengecualian yang tidak bisa ditutup offline:
always-on MCU tak bernama yang mengeksekusi dari
DRAM tanpa jejak string/literal di kedua binary —
kelas E18, bukan E1, dan tidak ada bukti ke arah
itu di bahan ini.

## 3. EMI MPU / proteksi region: sisa terbuka, kelas E4 bukan E1

- String preloader: `emi_mpu_slverr` (`0x252C55`),
  `EMI SLVERR ENABLED` (`0x252C64`), `EMI SLVERR
  DISABLED` (`0x252C78`), `[EMI] EMI_MPU_CTRL 0x%x`
  (`0x252E49`), berdekatan parameter DOE lain
  (`emi_isu 0x252C8D`, `emi_dcm 0x252CAB`).
  Sapu xref run ini (pool relatif PIC `ldr.w
  [pc,#imm]`+`add pc`, pola yang terbukti untuk
  string main/tz) **tidak menemukan** xref kode ke
  keempat string EMI-MPU itu di `0x201000–0x250000`,
  dan nol pointer absolut/relatifnya di rodata
  `0x250000–0x280000`. Jadi fungsi pengatur/print
  EMI MPU tidak teridentifikasi dari binary ini —
  bisa diakses lewat tabel DOE/parameter bernama,
  GOT, atau kode yang tidak terjangkau sapu ini.
  Klaim yang sah hanya: mekanisme EMI MPU +
  opsi SLVERR **ada** di lineage preloader ini,
  keadaan armed/default-nya pada tahap DA tidak
  terbukti.
- DA1: nol string `EMI_MPU`/`emi_mpu`/`SLVERR`/
  `DEVAPC`/`devapc` (sapu hitungan run ini).
  DA1 tidak mengonfigurasi proteksi DRAM; ia
  mewarisi keadaan preloader/BootROM apa adanya,
  sama seperti DEVAPC (brutal73 §3, dengan koreksi
  timing §2 di atas: yang diwarisi adalah default,
  bukan init `0x208178`).
- `sec_init 0x23C704` dan `gz_pre_init 0x226E84`
  berjalan pra-handshake (disassembly run ini:
  sec_init membaca field efuse/dconfig dan memanggil
  `0x23C690/0x23CCFC/0x23C894`; gz_pre_init membaca
  konfigurasi dari storage `0x2349E4`). Apakah salah
  satunya meng-arm EMI MPU region untuk carveout
  yang belum di-reserve tidak terdecode run ini —
  dicatat sebagai celah, bukan temuan. Argumen
  arah (inferensi, keyakinan sedang): proteksi
  region normalnya dipasang bersamaan reserve/load
  pemiliknya (tz_init/tee-reserve pasca-handshake),
  jadi pada tahap DA region proteksi carveout
  kemungkinan belum armed; tapi default BootROM
  bisa saja sudah memasang region secure tetap,
  dan binary ini tidak membuktikan dua-duanya.
- Bila region proteksi ternyata armed dan domain
  QMU tidak diizinkan, akibatnya adalah respons
  error-selesai (SLVERR) ke QMU pada chunk
  carveout — persis kelas E4 brutal72 (queue stop
  non-gap) / reaksi QMU brutal25/36, **bukan**
  crash prosesor lain. Menghitungnya di E1 dan E4
  sekaligus adalah dobel-penalti. Diskriminator
  donor: tahap chunk saat stream berhenti —
  berhenti tepat di batas `0x48200000`/`0x48C00000`
  (chunk ≈1600-an, jauh sebelum gap) menunjuk
  proteksi region; lanjut melewati `0x49100000`
  menutup cabang ini untuk unit itu. Interpretasi
  keadaan, bukan prosedur.

## 4. Hubungan E3/E4 (tidak berubah, satu penajaman)

- **E3** (disconnect/power di tengah stream ±3 GiB):
  tidak tersentuh audit ini. Peta DRAM yang bersih
  tidak memperpendek jendela paparan; E3 tetap
  terbuka penuh.
- **E4** (queue stop non-gap): bertambah satu
  kandidat pemicu konkret di wilayah DRAM —
  SLVERR EMI MPU/DEVAPC-default pada chunk carveout
  (§3) — yang sebelumnya tersembunyi di dalam
  rumusan E1. Massa gabungan E1+E4 tidak berubah
  oleh pemindahan kelas ini; yang berubah hanya
  diskriminatornya (batas chunk carveout vs tahap
  acak). Handler menelan bit error tanpa resume
  (brutal36) berlaku sama untuk pemicu ini.
- E2 (keadaan EMI unit) tetap terpisah: decode
  desain tertutup, keadaan unit brick tidak.

## 5. Vonis event terkait & pengaruh ke faktor

| Event | Status sesudah audit ini | Alasan ringkas |
|---|---|---|
| E1 crash prosesor lain via carveout | **tertutup** (mekanisme penghuni) | ATF/TEE/SSPM/MCUPM/LK dimuat+distart pasca-handshake normal-boot (`0x22B270–0x22B800`-an); sesi DA noreturn di dalam handshake; SCP/modem tidak ada di tahap ini; carveout tetap hanya `0x48200000–0x49100000`, dinamis addr/size=0 di tabel `0x267EB0` |
| Lubang decode 3 GiB pertama | **tertutup** bersyarat RAM ≥4 GiB (menguatkan brutal24 §2) | nol literal/mblock hole/alias/batas rank di `0x40000000–0xFFFFFFFF`; base+size 64-bit; batas fisik ≥4 GiB di luar traversal |
| E3 disconnect/power stream panjang | terbuka (tidak berubah) | §4 |
| E4 queue stop non-gap | terbuka, **bertambah pemicu** SLVERR proteksi region carveout | EMI MPU ada di lineage (`0x252C55–0x252E49`), armed/default tahap DA tak terbukti; DA1 nol konfigurasi proteksi |
| E6a IRQ DEVAPC (brutal73) | tertutup (tidak berubah) | mask CPSR + nol handler DA1; koreksi timing DEVAPC-init tidak menyentuhnya |
| E8 tulis DMA kode SRAM | terbuka-formal, penyusutan brutal73 **melemah** | DEVAPC init pasca-handshake → keadaan tahap DA = default reset/BootROM, bukan konfigurasi preloader; yang tetap membuktikan izin QMU→SRAM adalah writeback deskriptor BSS itu sendiri (brutal24 §3.1), bukan peta domain |
| E18 mode tak terenumerasi | terbuka, bertambah butir | default EMI MPU/DEVAPC tahap DA, always-on MCU tanpa jejak binary, isi `sec_init`/`gz_pre_init` soal proteksi region |

- **0,85**: tidak digeser. E1 tertutup menghapus
  satu kelas kegagalan dari daftar brutal72 §2,
  arahnya sama dengan kredit penutupan pasca-panel24
  dan penutupan E6a brutal73 (0,85 cenderung terlalu
  rendah untuk daftarnya), tapi massa E1 tidak
  pernah dihargai terpisah dan sisa E4/E18 tidak
  punya denominator offline. 0,85 tetap plateau
  floor `[0,844309, 0,878082)`, bukan titik tetap.
- **p(QMU)**: tidak berubah. SLVERR carveout, bila
  ada, adalah respons error-selesai yang reaksinya
  (done vs stop) sudah menjadi penentu p(QMU)/E4;
  audit ini tidak menambah cabang HW baru.
- **S_b**: tidak berubah; tidak ada gerbang storage
  yang tersentuh peta DRAM.
- **ΔU eksak 0,00pp; U = 0,6176377227799%,
  B = 0,14025 (tetap).**

## 6. Pengecualian eksplisit

- Fungsi pengatur EMI MPU tidak teridentifikasi
  (nol xref string dari sapu PIC run ini); keadaan
  armed/default EMI MPU dan DEVAPC pada tahap DA,
  serta apakah `sec_init`/`gz_pre_init`
  pra-handshake memasang proteksi region, tidak
  terdecode — sisa terbuka §3, bukan vonis.
- Koreksi timing DEVAPC terhadap brutal73 §3
  bersandar pada: caller tunggal init `0x208178`
  di `0x22B270` (brutal73) + urutan main run ini +
  jump DA noreturn di dalam handshake
  (fuzz-preloader-protokol). Bila ada jalur DA
  lain yang kembali ke main lalu masuk DA lagi,
  keadaan DEVAPC bisa berbeda — tidak ada bukti
  jalur itu di bahan ini.
- Granularitas interleave channel/rank dan
  konfigurasi DRAM unit brick anonim tidak diukur;
  vonis hole tertutup bersyarat varian RAM ≥4 GiB
  dan decode kontigu kelas EMI MediaTek.
- Sisa isi DRAM boot sebelumnya, keadaan core
  sekunder/CONNSYS persis, dan always-on MCU tanpa
  jejak binary tidak diputuskan offline (E18).
- Semua offset milik build acuan preloader
  `44a9722d…` dan DA1 `fd05df0a…`; build unit bisa
  beda (0,90). Nol uji perangkat; diskriminator
  donor tetap interpretasi keadaan (tahap chunk
  berhenti vs batas carveout `0x48200000`/
  `0x48C00000`/`0x49100000`), keputusan di tangan
  panel/user, jangan unit brick/HP satu-satunya.

**Vonis akhir brutal74: E1 tertutup. Peta DRAM dari
binary sendiri — tabel mblock `0x267EB0` (carveout
tetap hanya LK `0x48200000+0x400000`, ATF
`0x48C00000+0x200000`, dram-buf/boottags
`0x48F00000–0x49100000`; gz/SSPM/MCUPM addr/size=0),
literal basis `0x40000000`/`0x40200000` tanpa satu
pun batas hole/alias/rank di `0x40000000–0xFFFFFFFF`,
string base+size 64-bit DA1 `0x23C6F8` — tidak
menunjukkan lubang decode di 3 GiB pertama varian
RAM ≥4 GiB. Dan penghuni carveout belum hidup pada
tahap DA1: DEVAPC init `0x22B270`, `tz_init
0x22B290` (reserve atf `0x48C00000+0x200000` di
`0x23FD04`), load SSPM/TEE/LK dan jump ATF semuanya
pasca-handshake normal-boot, sedangkan sesi DA
noreturn di dalam `bldr_handshake 0x22B216`; SCP/
modem nol jejak tahap ini, DA1 nol string
tee/sspm/mcupm/mblock/proteksi. Traversal karena
itu menimpa DRAM mati, bukan firmware prosesor
lain. Sisa terbuka berpindah kelas: EMI MPU
(`emi_mpu_slverr 0x252C55`, `EMI_MPU_CTRL 0x252E49`,
nol xref kode run ini) dan DEVAPC-default tahap DA
— koreksi timing brutal73 §3, init-nya
pasca-handshake — bisa menjawab SLVERR pada chunk
carveout bila proteksi region armed; itu pemicu E4,
bukan massa E1 kedua. E3 tidak berubah, E8
penyusutannya melemah, E18 bertambah butir default
proteksi. Pengaruh ke 0,85/p(QMU)/S_b nol geser;
ΔU eksak 0,00pp, U tetap 0,6176377227799%, B tetap
0,14025. Keyakinan tinggi pada urutan boot/tabel
mblock (disassembly + dump run ini); keyakinan
sedang pada decode kontigu dan keadaan proteksi
region (kelas EMI + ketiadaan xref, bukan ukur
MT6833).**
