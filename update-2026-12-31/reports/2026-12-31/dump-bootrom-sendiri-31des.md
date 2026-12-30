# Dump BootROM MT6833 sendiri — 31 Des 2026

Mindset baru user 31 Des 2026 03.03 WIB: "tidak ada di publik"
bukan tembok. Kalau dump mask BootROM MT6833 tidak ada, kita buat
sendiri dari perangkat/bahan yang kita punya. Fokus tetap pintu
BROM P661N; langkah ini spesifik: bisakah kita dump BootROM-nya
sendiri, lewat jalur apa yang terbukti dari kode/bahan lokal.

Offline dulu. Tidak sentuh perangkat, tidak kontak orang, publik
hanya pembanding alamat/mekanisme. Label: **[FAKTA]** file/kode/log
lokal dibaca run ini atau laporan lokal yang dirujuk persis,
**[INFER]** inferensi, **[UKUR]** belum diketahui, harus diukur di
HP sehat user.

Bahan dibaca: `~/memory/topics/aio-hardbrick.md`,
`aio-brom-research-ledger.md`, `fokus-brom-31des0300.md`,
`brutal5-bootrom.md`, `brutal-bootmisc-permanent-disable.md`,
`brutal58-bootrom-hunt.md`, `brutal73-devapc-abort.md`,
`brutal85-dts-trm.md`, `brutal27-lk-dump.md`, `brutal37-expdb.md`,
`fuzz-preloader-protokol.md`, `laporan-da-peek-poke-24des2026.md`,
binary lokal `preloader_b_143_8ysh.img` (sha256 `44a9722d…`),
`lk_b_135_88ez.img` (`a487d88c…`), `tee_b_142_d139.img`,
`MT6833_2.bin`, DTB `brutal19-work/fdt.dtb`, sampel expdb sehat
`expdb_14_2wgh.img`, klon mtkclient lokal + `RE-MTKCLIENT.md`,
config kernel stok/LOS lokal.

## Vonis ringkas

**Dump sendiri belum terbukti bisa hari ini, tapi jalurnya bukan
"nunggu publik" — ada satu pengukuran read-only di HP sehat yang
memutuskan cabang berikutnya, dan dua jalur buat-sendiri yang
hidup bersyarat sesudahnya.**

- Alamat/ukuran BootROM menurut bukti lokal: **basis `0x0`,
  ukuran yang dibaca tool dump `0x20000` (128 KiB)**. SRAM di
  `0x100000+0x20000`, cache-share/preloader/DA1 di
  `0x200000+0x80000`. Wilayah gabungan ROM+SRAM+gap disebut
  slave **SRAMROM**, diklasifikasikan `<=0x1FFFFF`, dijaga
  DEVAPC + konfigurasi secure TrustZone. Apakah non-secure
  (LK/kernel/Android) boleh **membaca** ROM-nya: **[UKUR]** —
  izin per-domain dipegang ATF, tidak tertulis di binary/DT
  lokal dalam bentuk yang sudah terdecode.
- Jalur yang **mati dari kode lokal**: protokol preloader
  (whitelist baca tidak memuat ROM), DA stok pra/pasca-SLA
  (handler baca register tidak terdaftar), LK stok fastboot
  (allowlist partisi saja), expdb/last_kmsg/SRAM sisa (log,
  bukan isi ROM), TEE/ATF sebagai layanan (tidak ada SMC
  baca-ROM untuk non-secure di bahan lokal).
- Jalur yang **hidup bersyarat**: (1) Android root HP sehat
  **bila** kernel yang jalan punya `/dev/mem` — config
  stok/LOS lokal justru `CONFIG_DEVMEM is not set`, kernel
  InverseCrown yang sekarang jalan belum diukur; (2) kode
  non-secure buatan sendiri di HP sehat yang sudah unlock
  (kernel module/custom kernel, atau LK custom) yang membaca
  fisik `0x0` — hidup/matinya ditentukan izin DEVAPC SRAMROM
  untuk domain non-secure, persis yang belum terukur;
  (3) payload Kamakiri2 `dump_brom` — mekanismenya nyata dan
  alamat/ukurannya persis, tapi syaratnya sudah parkir BROM
  `0x0003`, jadi untuk P661N ia melingkar: dump-nya butuh
  pintu yang mau kita buka pakai dump itu. Di HP sehat pun
  sama, permanent-disable mengunci parkirnya.
- Langkah pertama bukan baca fisik buta. Langkah pertama
  adalah blok probe root **read-only** di §4: ukur
  `/proc/iomem`, ada/tidaknya `/dev/mem` + config kernel yang
  benar-benar jalan, reserved-memory, node devapc/debugfs,
  dan jejak violation SRAMROM di dmesg. Outputnya memutuskan
  cabang dump berikutnya tanpa risiko crash dari baca alamat
  yang belum terbukti ter-map.

## 1. Peta alamat BootROM dari bahan lokal

### 1.1 Basis 0x0, ukuran dump 0x20000

- **[FAKTA]** Payload MT6833 mtkclient lokal
  (`rea-cases/mtkclient/src/stage1/targets/mt6833.h`):
  `send_usb_response=0x48f3`, `usbdl_ptr=0xdfe0`,
  `cmd_handler=0xedad`, `bladdr=0x102844`, `bladdr2=0x106b54`.
  Binary payload `mt6833_payload.bin` 612 B memuat konstanta
  yang sama di ekornya (`0x48f3`, `0x102b0c`, `0x1027bc`,
  `0x102844`, `0x106b54`, `0xedad` terbaca run ini). Handler
  dan fungsi BootROM MT6833 jadi beralamat rendah `<0x10000`,
  konsisten ROM berbasis `0x0`, bukan hafalan: seseorang
  pernah mengukur offset ROM chip ini untuk payload, dan
  offset itu tertanam di bahan lokal kita.
- **[FAKTA]** Kode dump di klon lokal membaca persis wilayah
  itu: `kamakiri2.py:126` `brom_register_access(0, 0x20000)`,
  `dump_brom(length=0x20000)` di kamakiri/kamakiri2/amonet/
  hashimoto/exploit_handler, `pltools.py:145-158`
  `run_dump_brom` length `0x20000`, payload generik membalas
  ack `0xC1C2C3C4` lalu host membaca `0x20000` byte
  (`pltools.py:103-115`). Jadi ukuran kerja dump BootROM
  keluarga ini = **128 KiB dari `0x0`**. Apakah mask ROM
  fisik persis 128 KiB atau lebih kecil dengan ekor
  gap/alias: **[UKUR]** dari dump pertama kita sendiri
  (bandingkan ekor terhadap pola gap).
- **[FAKTA]** Konfigurasi chip lokal (`RE-MTKCLIENT.md` §1.1,
  dari `brom_config.py` hwcode `0x989`):
  `brom_payload_addr=0x100A00` (di SRAM), `send_ptr=
  (0x102884,0xDFE0)`, `cmd_handler=0xEDAD`,
  `brom_register_access=(0xE3E8,0xE4A0)`,
  `blacklist=[(0x102844,0),(0x106B54,0)]`, `watchdog=
  0x10007000`, `efuse_addr=0x11C10000`. Semua konsisten:
  ROM `0x0–0x1FFFF`, SRAM mulai `0x100000`.

### 1.2 Tetangga wilayah: SRAM dan cache-share

- **[FAKTA]** Tabel mblock preloader `0x267EB0` (brutal7-sisa
  §2, brutal24 §3.2): `sram 0x100000+0x20000`,
  `cache share 0x200000+0x80000`, `LK 0x48200000+0x400000`,
  `dram buf 0x48F00000`. Kode preloader/DA1 hidup di
  cache-share; BootROM di `0x0`; gap `0x20000–0x100000` dan
  `0x120000–0x200000` tidak bernama di mblock.
- **[FAKTA]** DTB lokal: `/memory reg = <0x40000000
  0x3e605000>` (DRAM mulai `0x40000000`), reserved-memory
  hanya pool DRAM (ssmr/wifi/consys), **tidak ada node
  reserved untuk ROM/SRAM rendah**. Node rendah yang ada:
  `sleep_sram@1001e000`, `cpupm-sysram@11b000`,
  `lpm_sysram@11b500`, dan `devapc@10207000` dengan reg
  kedelapan **`0x10c000+0x1000`** (aperture SRAMROM, §1.3).
  Artinya dari sisi kernel, wilayah `0x0–0x1FFFFF` bukan RAM
  dan bukan reserved-memory biasa; ia wilayah slave
  SRAMROM di bawah DEVAPC.

### 1.3 Siapa yang menjaga: DEVAPC + TrustZone, bukan MMU kernel

- **[FAKTA]** Preloader mengkonfigurasi DEVAPC sendiri:
  init `0x208178`, string `[DEVAPC]SRAMROM DOM_REMAP
  0:0x%x, 1:0x%x` di file `0x508b2` (VA `0x2507C2`),
  base `0x10207000/0x10274000/0x10275000/0x11020000`,
  APC_CON ditulis, DOM_REMAP di-RMW (brutal73 §3).
- **[FAKTA log perangkat sendiri]** Sampel expdb sehat lokal
  memuat baris boot nyata (dibaca run ini):
  `[DEVAPC]SRAMROM DOM_REMAP 0:0xF9FFFFF8, 1:0xEBFF`,
  `[SEC] BR cmd is disabled`, lalu sesudah TZ:
  `[TZ_SEC_CFG] [A]SRAMROM SEC_ADDR:0x9000DC00,
  SEC_ADDR1:0xDC00, SEC_ADDR2:0xDC00`,
  `SEC_CTRL:0xB69, SEC_CTRL2:0xB6D, SEC_CTRL5:0xA000000,
  SEC_CTRL6:0xB6D0000`, sedangkan `[B]` (sebelum) semua nol.
  String formatnya ada di preloader file `0x5c4cb–0x5c61b`.
  Jadi ada konfigurasi secure SRAMROM yang **dipasang
  aktif** selama boot normal HP sehat. Semantik bit
  SEC_CTRL persisnya belum terdecode offline — jangan
  mengarang artinya; yang fakta: wilayah ini tidak
  dibiarkan polos.
- **[FAKTA]** ATF/TEE lokal (`tee_b`, string file
  `0x2c818–0x2f7c0`): `devapc_tee_set_protect`,
  `devapc_perm_get`, `sramrom_vio_handler`,
  `SRAMROM_SEC_VIO_STA/ADDR`, `ROM violation is triggered`,
  `SRAM violation is triggered`. Izin slave×domain dibaca
  kernel lewat SMC; SRAMROM satu entri vio 394 tanpa indeks
  kontrol kernel, klasifikasi diagnostik `vio_addr
  <=0x1FFFFF` = SRAMROM (brutal85 §2). Kernel tidak
  memprogram izinnya; TrustZone yang memegang.
- **[FAKTA]** Aperture `0x10c000` di DT devapc adalah
  aperture uji violation: driver membaca
  `sramrom_base + RANDOM_OFFSET` dengan komentar "test
  sramrom decode error violation" (brutal85 §2.3). Itu
  **bukan** jendela isi ROM; membacanya memang diharapkan
  memicu violation. Jangan jadikan probe baca.
- **[INFER]** Sesudah preloader/LK/kernel jalan, ROM hampir
  pasti tetap ter-decode sebagai slave SRAMROM (slave-nya
  masih ada di tabel DEVAPC kernel, violation-nya masih
  ditangani ATF), tapi **boleh-tidaknya domain non-secure
  membaca** adalah nilai izin yang dipasang ATF/preloader,
  dan nilai itu tidak tertulis terdecode di bahan lokal.
  Inilah satu-satunya pertanyaan yang menentukan jalur
  Android/LK/kernel-module, dan ia hanya bisa dijawab
  pengukuran di HP sehat — bukan pencarian publik.

## 2. Jalur dump sendiri, satu-satu

### (a) Android root HP sehat — HIDUP BERSYARAT, ukur dulu

- **[FAKTA]** Config kernel stok dan LOS lokal sama-sama:
  `# CONFIG_DEVMEM is not set`, `# CONFIG_PROC_KCORE is not
  set`, `CONFIG_DEBUG_FS=y`, `CONFIG_PSTORE_RAM=y`. Tanpa
  DEVMEM, `/dev/mem` tidak ada; root saja tidak membuka
  baca fisik dari userspace.
- **[UKUR]** Kernel yang sekarang jalan di HP user adalah
  InverseCrown 5.10.275, config-nya belum pernah diukur
  dari perangkat. Bisa saja beda. Probe §4 membaca
  `/proc/config.gz` perangkat langsung.
- **[FAKTA]** DT tidak memberi reserved-memory ROM (§1.2),
  jadi `/proc/iomem` diperkirakan hanya menampilkan DRAM
  `0x40000000+` dan MMIO; bila ternyata ada range rendah
  bernama sramrom/reserved, itu bukti baru yang mengubah
  cabang. Probe membaca iomem apa adanya, tidak menebak.
- Vonis: jangan usul `dd if=/dev/mem` baca `0x0` sekarang.
  Alamat belum terbukti ter-map untuk non-secure, izin
  DEVAPC belum diketahui, baca buta bisa external-abort/
  violation. Probe dulu, baca fisik hanya sesudah bukti
  map+izin, dan itu pun satu word terkendali di langkah
  berikutnya, bukan blok ini.

### (b) Protokol preloader whitelist — MATI untuk ROM

- **[FAKTA]** Validator memori preloader (fuzz-preloader-
  protokol §4): read hanya `0x10007000+0x1000` (WDT),
  `0x1001a080+4` (BOOT_MISC0), `0x11f10000+0x1000`
  (SRAM read-only). ROM `0x0–0x1FFFF` di luar whitelist,
  baca ditolak status `0x1000/0x1001`. Tidak ada perintah
  baca partisi/memori bebas lain di dispatcher lengkapnya.
- `0x11f10000` itu bukan ROM dan bukan SRAM BootROM
  `0x100000`; jangan tertukar.

### (c) DA1/DA2 sebelum SLA — MATI lewat DA stok

- **[FAKTA]** DA2 stok: handler `devc_ctrl_read_register`
  (`0xE0003`) dan `devc_set_register_value` (`0x20009`)
  ada di binary tapi **tidak pernah terdaftar** — pra-auth
  hanya 4 devctrl, pasca-auth pun digerbang predikat
  konstanta 0; validatornya menolak `>=0x40000000` dan
  whitelist-nya kosong (laporan-da-peek-poke). Baca
  partisi pra-auth dibalas `0xC0010003`.
- **[FAKTA]** Kode host mtkclient memang punya
  `daloader.dump_brom` yang membaca `0x0` sepanjang
  `0x200000` lewat `readmem` DA (mtk_daloader.py:377) —
  tapi itu mensyaratkan sesi DA dengan handler baca yang
  hidup, yaitu DA ter-patch. DA ter-patch mensyaratkan
  Kamakiri/BROM atau SLA. Melingkar untuk P661N.
- DA1 adalah loader DA2 ke `0x40000000`; tidak ada handler
  baca-memori host terpetakan di DA1 bahan lokal.

### (d) LK/fastboot — stok MATI, custom di HP sehat HIDUP BERSYARAT

- **[FAKTA]** LK stok: `oem dump` allowlist 25 nama partisi
  slot aktif, strcmp persis, tidak ada baca memori/offset
  bebas di 31 command locked (brutal27). `oem dump
  preloader/lk/tee/expdb` memberi image partisi, bukan ROM.
- **[FAKTA]** HP sehat user bootloader-nya unlock dan LK
  editan terbukti diterima (patch Orange State pernah
  jalan). LK berjalan non-secure sesudah ATF; LK custom
  yang membaca fisik `0x0` secara teknis bisa dibangun
  sendiri. Hidup/matinya = izin DEVAPC SRAMROM untuk
  domain LK. Belum terukur. Ini jalur buat-sendiri yang
  sah sesudah probe Android, bukan langkah pertama:
  membangun+flash/boot LK custom lebih invasif daripada
  probe read-only, dan baca pertamanya harus satu word
  dengan jalan pulang terbukti.

### (e) Payload BROM/Kamakiri2 dump_brom — mekanisme NYATA, syarat melingkar

- **[FAKTA]** Syarat persis dari kode lokal: perangkat
  parkir BROM (enumerasi `0e8d:0003`, handshake cmd),
  Kamakiri2 menulis payload ke `brom_payload_addr=
  0x100A00` di SRAM lewat celah linecode, membelokkan
  `send_ptr`, payload generik dump membalas ack
  `0xC1C2C3C4` dan host membaca **`0x20000` byte dari
  basis ROM** (pltools/kamakiri2 di §1.1). Payload khusus
  MT6833 612 B ada lokal, offset ROM-nya terisi penuh.
- **[FAKTA]** P661N tidak bisa parkir BROM dari keadaan
  sekarang: GFH permanent-disable `0xc975e033` mengunci
  sebelum keputusan USBDL (fokus-brom-31des0300, 10 dump
  saudara). HP sehat sama konfigurasinya. Jadi jalur ini
  tidak bisa dipakai untuk **membuat** dump pertama kita;
  ia baru berguna sesudah pintu BROM terbuka dengan cara
  lain. Mencatatnya sebagai "cara dump" tanpa syarat ini
  adalah melingkar.

### (f) Sisa SRAM/expdb/last_kmsg — MATI untuk isi ROM, hidup untuk log konfigurasi

- **[FAKTA]** expdb = ring log pllk 2 MiB + kedump/mrdump;
  ram_console header SRAM `0x11df00`, buffer DRAM
  `0x40000`; pstore RAM aktif di config. Isinya log
  preloader/LK/kernel, bukan byte ROM. Tidak ada penulis
  yang menyalin ROM ke SRAM/expdb di bahan lokal.
- **[FAKTA]** Nilai nyatanya sudah terbukti run ini:
  expdb sehat memberi nilai DEVAPC/SRAMROM boot nyata
  (§1.3) tanpa menyentuh perangkat. Itu bukti konfigurasi,
  bukan dump.

### (g) TEE/ATF — MATI sebagai layanan baca untuk kita

- **[FAKTA]** ATF memegang DEVAPC dan handler violation
  SRAMROM (§1.3); SMC yang terpetakan di bahan lokal untuk
  kernel adalah baca izin (`devapc_perm_get`) dan clear
  violation, bukan baca isi ROM. Tidak ada TA/SMC
  dump-ROM non-secure di tee_b yang terpetakan. Secure
  world secara fisik bisa membaca ROM, tapi tidak ada
  pintu layanan yang diberikan ke kita di binary lokal.

## 3. Urutan buat-sendiri yang masuk akal

1. **Probe Android read-only** (§4) — ukur /dev/mem, config
   kernel jalan, iomem, devapc/debugfs, dmesg violation.
2. Cabang dari hasil probe:
   - `/dev/mem` ada + iomem memuat range rendah: langkah
     berikutnya baca **satu word** terkendali di alamat
     yang terbukti ter-map, dengan log violation dipantau.
     Bukan di blok probe ini.
   - `/dev/mem` tidak ada (perkiraan dari config lokal):
     jalur Android userspace tertutup oleh config, bukan
     oleh publik. Berikutnya kode non-secure buatan
     sendiri di HP sehat unlock: kernel module/custom
     kernel `ioremap(0)` baca satu word, atau LK custom
     setara. Keduanya menguji satu hal yang sama: izin
     DEVAPC SRAMROM untuk non-secure. Satu word dulu,
     jalan pulang siap, jangan langsung 128 KiB.
   - Baca satu word kena violation/abort: bukti izin
     secure-only. Maka dump sendiri hanya tersisa dari
     secure world (tidak ada layanan, §2g) atau sesi BROM
     (melingkar, §2e) — dan vonis itu akan berbasis
     pengukuran perangkat kita, bukan ketiadaan publik.
   - Baca satu word lolos dan isinya cocok pola ROM
     (bandingkan handler `0xedad` dll): dump penuh
     `0x0+0x20000` dari jalur yang sama, hash, bedah
     `check_brom_cmd_disabled` MT6833 asli.

## 4. Blok probe pertama — root, READ-ONLY, satu tempel

Di terminal HP sehat: ketik `su` lalu Enter dulu, sesudah
prompt root tempel blok ini utuh. Tidak ada tulis, tidak ada
reboot, tidak ada baca fisik. Output kecil, kirim balik utuh.

```sh
echo ==id==; id; uname -a
echo ==iomem==; cat /proc/iomem 2>/dev/null | head -n 80
echo ==devmem==; ls -l /dev/mem /dev/kmem 2>&1
zcat /proc/config.gz 2>/dev/null | grep -E 'CONFIG_DEVMEM|CONFIG_STRICT_DEVMEM|CONFIG_IO_STRICT_DEVMEM|CONFIG_DEVKMEM|CONFIG_PROC_KCORE'
echo ==reserved==; ls /sys/firmware/devicetree/base/reserved-memory/ 2>/dev/null
for d in /sys/firmware/devicetree/base/reserved-memory/*/; do echo "$d"; od -An -tx1 "$d/reg" 2>/dev/null; od -An -tx1 "$d/size" 2>/dev/null; done
echo ==devapc==; ls -ld /sys/bus/platform/devices/*devapc* 2>/dev/null; ls /sys/kernel/debug 2>/dev/null | grep -iE 'devapc|sram|mtk'
find /sys/kernel/debug -maxdepth 2 \( -iname '*devapc*' -o -iname '*sramrom*' \) 2>/dev/null
echo ==cmdline==; cat /proc/cmdline
echo ==dmesg==; dmesg 2>/dev/null | grep -iE 'sramrom|devapc|bootrom' | tail -n 30
echo ==pstore==; ls -l /sys/fs/pstore/ 2>/dev/null
echo ==SELESAI==
```

Cara membaca outputnya:

- `==devmem==` ada `/dev/mem` **dan** config
  `CONFIG_DEVMEM=y`: jalur Android hidup; lanjut ukur iomem
  sebelum baca apa pun. `/dev/mem` tidak ada / config
  `is not set`: userspace tertutup, cabang kernel-module/
  LK-custom (§3.2).
- `==iomem==` memuat range mulai `00000000-` atau nama
  sramrom/reserved rendah: bukti map baru. Hanya DRAM
  `40000000-` + MMIO: sesuai DT lokal, ROM bukan wilayah
  kernel.
- `==reserved==` hanya pool DRAM: sesuai DTB lokal. Ada
  entri rendah baru: catat reg-nya, itu mengubah peta.
- `==devapc==` ada debugfs/sysfs devapc: langkah berikut
  baca izin/violation dari situ dulu sebelum baca fisik.
- `==dmesg==` ada baris violation SRAMROM/ROM: bukti
  akses non-secure pernah ditolak. Kosong: belum ada
  bukti apa-apa, bukan bukti boleh.

## 5. Batas jujur

- Alamat `0x0` + ukuran dump `0x20000` terbukti dari
  payload/kode dump lokal; ukuran mask fisik persis dan
  isi ekornya hanya terbukti sesudah dump pertama.
- Izin baca non-secure ke SRAMROM belum terukur; semua
  jalur Android/LK/kernel-module bergantung padanya.
- Semantik bit SEC_CTRL/DOM_REMAP belum terdecode; nilai
  log expdb dicatat apa adanya, tidak ditafsirkan paksa.
- Tidak ada perangkat disentuh run ini. Blok §4 belum
  dijalankan; hasilnya menentukan cabang §3.
