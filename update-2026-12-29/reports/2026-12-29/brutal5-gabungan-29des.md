# Brutal Mode Putaran 5 — Sintesis Gabungan (29 Des 2026)

Fokus tunggal putaran ini: cara masuk BROM 0x0003 cmd-enabled
Itel P55 5G P661N MT6833. Sintesis ini ditulis dari laporan sudut
yang SUDAH tersimpan di folder ini; panel semua AI belum tuntas
(lihat pengecualian) dan isinya tidak dikarang. Pemilik unit brick
dianonimkan. Acuan ledger: brutal4-gabungan-29des.md,
brutal3-gabungan-29des.md (folder ini).

Laporan sudut yang disintesis:
- brutal5-bootrom.md (11.883 B) — 6 dump BootROM saudara baru
- brutal5-efuse.md (15.257 B) — efuse/secure-boot config
- brutal5-preloader-reset.md (18.757 B) — preloader pintu reset
- brutal5-lk-pintu.md (11.382 B) — LK pintu reset/state
- brutal5-web.md (15.596 B) — log BROM publik + klaim vendor
- brutal5-panel.md (1.036 B) — panel, BERJALAN, baru ping

## Vonis utama

**Tidak ada cara baru masuk BROM 0x0003 yang bertahan. Vonis
ledger tidak berubah arah, diperkuat dari lima sudut independen.**
Selama header preloader utuh terbaca BootROM, GFH permanent-disable
0xc975e033 mengunci dan seluruh keputusan UART/USBDL (download key,
BOOT_MISC0 flag, auto) tidak pernah dicapai — kini terpetakan di
10 dump BootROM SoC saudara, nol pengecualian, keyakinan ±95%
untuk MT6833 (dump MT6833 persis tetap tidak ada publik).
Satu-satunya celah mekanisme tetap yang lama: header preloader
tak terbaca → GFH NULL → parkir cmd-enabled, yaitu force-BROM
(mati bersyarat) / rail UFS PMIC (lemah, donor-only) di ledger
brutal4. TXWIN tetap satu-satunya primitif tulis pre-auth hidup
dan bukan jalur BROM. Konsensus panel putaran 4 (±1% unbrick
gratis) tidak diperbarui putaran ini karena panel belum tuntas.

## Per sudut

### 1. BootROM saudara (brutal5-bootrom.md)

Enam dump yang belum pernah dibedah (MT6877, MT6855, MT6789,
MT6893, MT6895, MT6771) bentuk main-nya identik dengan 4 dump lama:
check_brom_cmd_disabled jalan dulu; locked (efuse bit8 atau GFH8
+0x2c == 0xc975e033) langsung muat preloader, keputusan USBDL/UART
tidak dicapai. Total 10 SoC, nol pengecualian. Nilai baru:
- Keputusan USBDL terpetakan penuh: mode default 7 (key+flag+auto),
  GFH7 bisa mematikan auto tapi bit key/flag selalu dipaksa hidup,
  timeout default 40 dtk lantai 3 dtk, auto-mode adalah stub
  return 1 — jadi bila header hilang, parkir tidak butuh download
  key, cukup enumerasi USB + handshake dalam timeout.
- Fallback sesudah locked tidak ada: load preloader gagal = fatal
  reset loop WDT + counter 'SR', bukan BROM. Timeout handshake,
  enumerasi gagal, watchdog expire: semua balik muat preloader
  atau reset. UART handshake 150 ms dan cabang magic anti-glitch
  (hanya MT6855/MT6789) tetap di belakang gerbang locked yang sama.
- Header korup sebagian (GFH8 hilang/versi salah) secara mekanisme
  membuka keputusan, tapi dari host pra-auth tidak ada penulis
  header — wilayah force-BROM lama, bukan jalur baru.

### 2. Efuse/secure-boot config (brutal5-efuse.md)

- BROM cmd-disable BUKAN ditentukan config 0x5. Config 0x5 = bit
  efuse SBC/SLA/DAA di reg 0x11c10060 (bit1=1 SBC, bit3=0 SLA-BROM
  mati, bit2=1 DAA; getter preloader + handler cmd 0xd8 dibedah).
  Pengunci BROM cmd dua sumber terpisah: efuse bit8 (layout
  inferensi MT6761, keyakinan sedang, status unit tidak terukur
  pra-auth) ATAU GFH8 permanent-disable (terbukti di header P661N
  file 0x10e8). GFH saja sudah mengunci selama header utuh.
- Permanent-disable adalah keputusan build vendor, bukan silikon:
  preloader Samsung SM-A146P lokal GFH type8 +0x2c = 0, P661N =
  0xc975e033, type7 keduanya sama kecuali timeout. Unit MT6833
  BROM cmd-enabled publik (Xiaomi/REVVL 0xe7, Cricket 0xe1,
  Oppo 0xe5, Samsung) dijelaskan penuh oleh dua tuas vendor:
  efuse SLA/DAA dan GFH permanent-disable. Variasi antar-unit
  se-model: nol bukti publik.
- LK P661N memuat mesin pembakar efuse Disable_BROM_CMD (string
  + androidboot.blow_disbrom); string membuktikan kemampuan,
  bukan kejadian di unit brick. Bit8 hanya menentukan apakah
  BROM tetap mati SESUDAH header hilang (force-BROM/rail/test
  point) — gerbang penentu hipotesis lama yang belum terukur,
  dan tidak bisa dibaca pra-auth dari host (whitelist READ32
  tidak mencakup efuse; HRID hanya via DA2 devctrl 0x40013).
- Decode bit config terkoreksi: SWJTAG 0x8, EPP 0x10, CERT 0x20,
  MEMREAD 0x40, MEMWRITE 0x80, CMD_C8 0x100. Label lama yang
  bergeser jangan dipakai (lihat pertentangan antar-laporan).

### 3. Preloader pintu reset (brutal5-preloader-reset.md)

Tidak ada urutan reset+state baru yang hidup, keyakinan tinggi
±90%. Semua jalur reset preloader terpetakan bermuara ke boot
normal ulang 0x2000, power-off PMIC, atau hang WDT di-kick.
Temuan pemetaan baru (bukan jalur baru):
- Cmd host 0x95 = reset SWRST terkendali sesudah tulis flag
  dramtest ke proinfo; reset host paling bersih, tetap 0x2000.
- WDT dikonfigurasi preloader sendiri (LENGTH 0x5008, enable
  bersyarat cmdline); host bisa menulis seluruh blok WDT via
  whitelist, tidak ada kombinasi bit yang menyentuh keputusan
  USBDL BootROM. Latch 0x10007024 bit13 hanya label boot-reason.
- Jebakan urutan BOOT_MISC0 dinyatakan eksplisit: selama sesi
  host RST_CON belum disetel (flag tidak tertahan); sesudah jump
  DA/LK RST_CON=1 tapi BOOT_MISC0=0x444CFFFC bit0=0 ditolak
  BootROM dan protokol preloader sudah serah kendali. Tidak ada
  urutan yang lolos dua gerbang sekaligus.
- Koreksi brutal3: decrement retry slot terjadi di preloader
  platform_init sebelum handshake, LK tidak perlu jalan —
  power-cycle preloader saja cukup menghabiskan retry, tetap
  bersyarat successful=0 yang belum terukur di unit brick.
- Rail UFS: pilihan pemicu reset hanya menentukan persistensi
  rail (gerbang G2 brutal4). Pemicu terbaik di kertas = SWRST
  whitelist dengan EXRST_EN + WDTRSTB_EN di-clear host; cmd 0x95
  terlemah (EXRST_EN selalu setel), PWRHOLD/assert mati/buruk.
  Vonis rail tetap lemah donor-only, panel 1–7%.

### 4. LK pintu reset/state (brutal5-lk-pintu.md)

LK bukan pintu ke BROM, keyakinan tinggi. Semua reset LK = WDT
SW reset (arch_reset 0x5bd5c, pemanggil terenumerasi lengkap)
atau PMIC full reset (0x5be6c); nol penulis BOOT_MISC0/RST_CON/
MISC_LOCK di seluruh LK. State yang bisa ditulis host locked
(RTC bit13/bit4, misc boot-fastboot, env usb2jtag/off-mode,
bootctrl slot) dikonsumsi LK/recovery, bukan BootROM — reset
selalu balik preloader normal 0x2000 yang sama selama header
utuh. Panic/logo/mblock = halt loop; AVB red = reset loop;
WDT boot-reason ke mode 99 mati di kode (reason dipetakan
{0,1,2}, cek ==3/==4 tidak pernah benar); meta/factory tidak
punya penulis state di LK. Yang berguna bersyarat LK tercapai
(brutal4): reboot-bootloader = persistensi fastboot + jendela
preloader berulang, set_active slot sebelah, recovery/fastbootd
bila AVB lolos, usb2jtag mux di kernel/recovery (fuse JTAG
belum terbukti, keyakinan rendah). Semua tetap bersyarat LK
fastboot tercapai, isi partisi unit brick belum diketahui.

### 5. Web log BROM + klaim vendor (brutal5-web.md)

Nol log BROM PID 0x0003 MT6833 Transsion sukses di publik.
Log terdekat justru kegagalan: Tecno KI8 timeout sesudah klaim
"switch to bootrom done" tool lama, Infinix X6711 crash-preloader
gagal tetap preloader. Vendor yang baru menyeberang ke Transsion
MT6833 bulan ini (MDMFixTool 24 Des, T-Tool Pro beta, Octoplus,
Griffin) semuanya klaim preloader mode tanpa log, bukan BROM.
Cheetah AntiCrack terkonfirmasi primer: MT6833-nya hanya
Oppo/Realme/OnePlus, log AntiCrack publiknya Unisoc. UMT
enable-BROM 2023 bekerja dari sesi preloader terauth security
2023, bukan unit brick patch baru.
Mekanisme brand lain: yang menyeberang hanya separuh belakang.
Kamakiri2 sesudah BROM cmd-enabled terbukti di config 0xe7/0xe5
dan secara mekanisme tidak dihalangi config preloader 0x5
(SLA-nya mati); pintu masuknya (tombol/crash) terbukti tidak
menyeberang ke Transsion, test point tidak publik terverifikasi.
Koreksi ledger dari sudut ini: jangan vonis "config 0x5 =
kamakiri pasti gagal" — yang terbukti gagal adalah kamakiri/
crash-DA dari sesi preloader config 0x5.

### 6. Panel semua AI (brutal5-panel.md) — BELUM TUNTAS

Laporan panel berhenti di tahap ping: DeepSeek, Gemini, Groq
GPT-OSS + Qwen, OpenRouter cadangan semua PING-OK 29 Des 2026
(DeepSeek ping 2.694 token tercatat). Putaran usul mekanisme
baru dan debat silang TIDAK dihasilkan putaran ini; tidak ada
usul panel yang disintesis atau diverifikasi di sini, dan
konsensus ±1% brutal4 tidak diperbarui. Ini pengecualian
eksplisit, bukan vonis panel.

## Temuan baru vs ledger mati

Baru putaran ini, semuanya pemetaan/penjelasan, nol jalur hidup
baru: keputusan USBDL + auto-stub + timeout terpetakan (sudut 1);
config 0x5 dipisah tegas dari cmd-disable + GFH Samsung type8=0
sebagai bukti keputusan vendor + mesin pembakar efuse di LK
(sudut 2); cmd 0x95, konfigurasi WDT oleh preloader, jebakan
urutan BOOT_MISC0, koreksi retry decrement di preloader, tabel
pemicu reset rail (sudut 3); enumerasi lengkap reset LK +
state host-locked dan konsumennya (sudut 4); log gagal KI8/X6711
+ vendor preloader-mode Desember + koreksi config 0x5 vs kamakiri
(sudut 5). Ledger mati tetap mati: combo/download key, crash
preloader, Force-BROM mati bersyarat, BOOT_MISC0/USBDL praktis
mati, Kamakiri2 syarat BROM, DA2-FIFO mati, test point tidak
publik + hardware ditolak kasus ini.

## Yang hidup bersyarat (tidak berubah dari brutal4)

- TXWIN: satu-satunya primitif tulis pre-auth hidup, bukan BROM;
  pointer EP0 +0x424 dalam jangkauan terbukti kode, pointer TX
  +0x964 butuh paket 4/5 hardware DMA/FIFO + timing.
- Header preloader tak terbaca (force-BROM mati bersyarat /
  rail UFS lemah donor-only panel 1–7%): satu-satunya celah
  mekanisme BROM, kini dengan auto-stub terpetakan dan bit8
  efuse sebagai gerbang penentu yang belum terukur.
- LK fastboot bersyarat isi partisi slot aktif: oem dump
  25 partisi + set_active + reboot-bootloader persistensi.
- PMIC power-cycle cmd 0xc7: retry slot, hidup keyakinan tinggi.

## Pertentangan antar-laporan (verifikasi silang)

1. **Decode bit config: brutal5-web vs brutal5-efuse.**
   Tabel pola config brutal5-web §3 memakai mask lama
   (MEMREAD 0x20, MEMWRITE 0x40, CMD_C8 0x80). Brutal5-efuse §5
   membawa koreksi mask dari commit mtkclient fork Shomy
   (MEMREAD 0x40, MEMWRITE 0x80, CMD_C8 0x100, plus SWJTAG 0x8,
   EPP 0x10, CERT 0x20) dan memperingatkan label lama bergeser.
   Sintesis ini memakai decode terkoreksi efuse; angka config
   mentah log publik (0x5/0xe5/0xe7/0xe1) tidak berubah, hanya
   label bit atasnya. Kesimpulan kedua sudut (config 0x5 bukan
   pengunci SLA/kamakiri) tetap sejalan sesudah koreksi.
2. **Angka rail UFS:** laporan brutal4 10–25% vs panel brutal4
   1–7%; brutal5-preloader-reset memakai angka panel. Sintesis
   memakai 1–7% sebagai penilaian gabungan, 10–25% dicatat
   sebagai tepi atas investigator.
3. **Langkah lapangan "capture Phoenix dulu"** di brutal4 dan
   brutal5-web sudah tersusul fakta lapangan sesudah laporan
   itu ditulis: Phoenix unit brick sudah dijalankan, gagal
   diduga salah step, kredit terpakai; capture aktif atau
   tidak, pesan error persis, dan keadaan HP sesudahnya belum
   diketahui. Urutan di bawah disesuaikan; isi teknis laporan
   sudut tidak terpengaruh.
4. Selebihnya konsisten silang: GFH Samsung type8=0 (efuse)
   sejalan repo Samsung crash-to-BROM (web); auto-stub/header
   NULL (bootrom) sejalan gerbang rail G3 (preloader-reset,
   brutal4); nol penulis BOOT_MISC0 di LK (lk-pintu) sejalan
   gerbang-rstcon dan jebakan urutan (preloader-reset);
   config 0x5 Realme/XDA gagal dari preloader (web) sejalan
   pemisahan config vs cmd-disable (efuse).

## Pengecualian 99% eksplisit

- **Panel semua AI belum tuntas:** brutal5-panel.md berhenti di
  ping; usul mekanisme baru + debat silang + verifikasi klaim
  panel tidak dihasilkan putaran ini. Konsensus ±1% adalah
  warisan brutal4, bukan hasil putaran 5.
- Dump BootROM MT6833 persis tidak ada publik (katalog 48 image
  Zenofex/SoC-BootROMs dibuka 29 Des 2026); vonis BootROM
  ekstrapolasi 10 SoC saudara, keyakinan ±95%, sisa 5% di situ.
- Efuse bit8 MT6833 layout inferensi MT6761 (sedang); status
  terbakar unit brick tidak terukur pra-auth; apakah LK build
  ini membakarnya di boot normal belum terbukti offline.
- Build preloader/LK unit brick belum diverifikasi; data unit
  brick nol (GPT/misc/expdb/log Phoenix belum ada); isi partisi
  slot aktif, successful/retry, dan keterjangkauan LK belum
  terukur. Keadaan unit sesudah Phoenix gagal belum diketahui.
- Hardware tak terputuskan offline: DMA/FIFO TXWIN paket 4/5,
  persistensi rail PMIC, fuse JTAG, nilai runtime sec_usbdl,
  detik LENGTH WDT. Recovery/fastbootd userspace tidak diaudit.
- Web: grup privat, menu vendor sesudah login, skematik
  berbayar, log tak terindeks tidak terjangkau; ketiadaan
  publik bukan bukti mutlak tidak ada.

## Langkah lapangan berikutnya

1. **Bukti Phoenix gagal dulu:** screenshot/log error persis +
   ada file capture pcapng atau tidak + keadaan HP sekarang
   (masih 0x2000?). Capture yang ada menyelamatkan EMSG;
   tanpa capture, pintu Phoenix tertutup sampai kredit baru.
   Jangan jalankan Phoenix lagi sebelum errornya terbaca.
2. Cek LK fastboot tercapai (enumerasi fastboot + getvar
   product, bukan OBTSAF); bila ya oem dump expdb/seccfg/misc/
   preloader/lk + set_active bila slot sebelah utuh; log LK/
   expdb sekalian dicatat bila memuat androidboot.blow_disbrom.
3. PMIC power-cycle retry slot hanya bila ada bukti
   successful=0; reset berulang tanpa bukti itu menghabiskan
   sesi tanpa mengubah state (koreksi sudut 3).
4. Uji donor TXWIN fokus akumulasi paket 4/5 + pointer EP0;
   rail UFS hanya donor sacrificial dengan pemicu SWRST
   whitelist EXRST_EN + WDTRSTB_EN di-clear.
5. Pantau: log pid_0003 Transsion MT6833 dari siapa pun, log
   sukses MDMFixTool/T-Tool MT6833 Transsion, log AntiCrack
   Cheetah MTK, paket Oppo A79 15.0.0.21xx, build Samsung A14
   pasca-patch ~Feb 2027, PoC CVE-2026-68669.
