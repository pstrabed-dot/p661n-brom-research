# Brutal73 — Abort asinkron/DEVAPC selama traversal wrap & eksekusi DA1 (E6 brutal72) — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
langkah eksekusi/flash/kirim/beli/login. Bahan dibaca
asli: brutal72 (daftar event 0,85, E6 "terbuka, belum
diaudit"), brutal69 (S_b garpu-b, gerbang 10 state),
brutal25 §3 (DEVAPC kelas mt6779), brutal8 §2 (nol
VBAR DA1), brutal24/27 (mask crt0, MMU identitas).
Verifikasi ulang run ini ke binary lokal
`MT6833_2.bin` sha256 `fd05df0a…3d02`, DA1 file
`0x39DC` VA `0x200000` len 334360 (`0x51A18`, sha256
DA1 `df464021…c8`), dan preloader acuan
`preloader_b_143_8ysh.img` sha256 `44a9722d…17d9`,
VA = file + `0x1FFF10` (brutal21). Metode: sapu
encoding CP15 ARM+Thumb seluruh DA1, sapu literal/
string, disassembly Capstone fungsi kunci DA1 +
fungsi DEVAPC preloader. Ini audit mekanisme, bukan
panel: tidak ada titik digeser.

## Vonis

**E6 brutal72 terbelah tiga dan dua pertiganya
tertutup. (a) Interrupt DEVAPC: TERTUTUP sebagai
pengganggu loop recv** — DA1 tidak punya handler
exception/IRQ sama sekali, tidak menulis VBAR/
MVBAR, tidak menginisialisasi GIC, dan IRQ/FIQ
dimask crt0 serta tidak pernah dibuka lagi di jalur
sesi normal; pelanggaran DEVAPC karena itu paling
jauh tercatat di VIO_STA dan pending di interrupt
controller, tidak menghentikan traversal. (b)
**Abort sinkron CPU** (fetch/data/cache-maintenance):
DA1 juga tidak punya handler-nya — nol baca
DFSR/IFSR/DFAR/IFAR di seluruh image — jadi bila
terjadi, ia jatuh ke vektor warisan BootROM/
preloader yang isinya tidak ada di bahan offline,
dan DA1 tidak punya jalur pemulihan apa pun;
konsekuensinya sesi mati (hang/reset), tapi
pemicunya bukan event mandiri baru, melainkan
E11/E12/E15 yang sudah terdaftar. (c) **Abort
eksternal asinkron CPU (SEA)**: satu-satunya sisa
E6 yang benar-benar terbuka — bit A CPSR tidak
dimask crt0 (`0xC0` hanya I+F) dan warisan
preloader `0xD3` juga A=0 — tapi tulis DMA QMU
yang dijawab BRESP error bukan SEA CPU; sumber
SEA yang masuk akal hanya posted-write/writeback
CPU sendiri, yang di loop recv praktis hanya
cache-maintenance per chunk (sudah E11). **E8
menyusut** (izin DEVAPC per-slave, bukan per-offset
di dalam SRAM yang sama — inferensi, §4), **E5 dan
E18 tetap terbuka tapi menyempit**: konfigurasi
DEVAPC tahap DA1 kini bukan kosong publik —
preloader menginisialisasinya sebelum DA dimuat
dan DA1 tidak mengubahnya sama sekali (§3) — sisa
tak diketahui tinggal peta master/slave QMU,
routing IRQ, dan isi handler warisan. **Pengaruh
ke 0,85/p(QMU)/S_b: nol geser.** Audit ini menutup
satu alasan untuk menurunkan 0,85 (interrupt
DEVAPC membunuh loop), bukan menaikkan titiknya;
p(QMU) tidak berubah karena respons DEVAPC tetap
kelas error-selesai (brutal25); S_b tidak berubah
karena abort sebelum K1 milik 0,85 dan sesudah K1
milik residu device/state S_b (partisi brutal72
§1). **ΔU eksak 0,00pp; U tetap 0,6176377227799%,
B tetap 0,14025.**

## 1. DA1: nol handler, nol vektor, nol syndrome (fakta binary)

- **crt0 ARM `0x200000`**: `b 0x200004`, stub
  `blx 0x204B96` (`bx lr`), lalu mask
  `0x200008–14`: `mrs r0,apsr; mov r1,#0xC0;
  orr r0,r0,r1; msr cpsr_fsxc,r0`. `0xC0` = bit I
  (IRQ) + bit F (FIQ). **Bit A (abort asinkron,
  `0x100`) tidak disentuh.** SCTLR hanya
  `|=0x1800` (I-cache+branch-predict) di
  `0x20006C–74`; bit V (vektor tinggi) dan M tidak
  disentuh crt0 — keduanya warisan.
- **Sapu CP15 seluruh DA1** (encoding ARM aligned
  + Thumb halfword-aligned, Capstone): situs nyata
  hanya di wilayah ARM `0x200000–0x200430` (SCTLR
  `c1,0,0` ×6 tulis, CPACR `c1,0,2`, ACTLR
  `c1,0,1`, TTBR0 `c2,0,0` `0x200178`, DACR
  `c3,0,0` `0x200180`, TLB invalidate `c8,7,0`,
  cache maintenance `c7,*`) dan MMU helper Thumb
  `0x2010B8–CC` (TTBCR `c2,0,2`, PRRR/NMRR
  `c10,2,0/1`, MCRR TTBR `c2`). **Nol encoding
  VBAR (`c12,0,0`), MVBAR (`c12,0,1`), DFSR
  (`c5,0,0`), IFSR (`c5,0,1`), DFAR (`c6,0,0`),
  IFAR (`c6,0,2`)** — pencarian pola mentah ARM
  (semua Rt) dan decode Thumb sama-sama kosong.
  Ini mengkonfirmasi brutal8 §2 dengan cakupan
  syndrome yang brutal8 belum sapu.
- **String**: nol `DEVAPC`, `exception`, `fault`,
  `violation`, `irq`/`fiq` handler di DA1; `ABORT`
  di `0x240A84` adalah nama perintah SCSI UFS,
  bukan handler. Satu-satunya kelas "handler"
  fatal DA1 adalah assert: print `0x2095E4` lalu
  loop diri, mis. `0x20121E: b 0x20121E` sesudah
  assert MMU-init, pola sama di platform_init
  (brutal40 §2.7). Assert bukan exception handler:
  ia hanya tercapai lewat panggilan kode biasa.
- **GIC/interrupt controller**: nol literal
  page-aligned `0x0C000000–0x0C0FFFFF` di DA1
  (satu-satunya kata di rentang itu, `0x0C070000`
  di pool `0x2514D0`, adalah data tabel, bukan
  base GIC yang dirujuk kode mana pun yang
  ditemukan). Handler USB `0x235E60` bukan ISR:
  ia fungsi polling biasa yang dipanggil loop recv
  `0x2374A8`, spin membaca status QMU
  `0x11200C00` sampai nonzero (`0x235E62–68`),
  membersihkan bit, menyetel flag done
  `[0x277230]` (`0x235F44–46`). Nol registrasi
  vektor, nol EOIR, nol baca IAR di jalur ini.
- **IRQ tidak pernah dibuka di sesi normal.**
  Helper `irq_enable 0x2000DC` (`bic #0x80; msr
  cpsr_c`) dan `irq_disable 0x2000EC`
  (`orr #0x80; msr cpsr_c`) ada, tapi satu-satunya
  caller `irq_enable` adalah `0x21723E` di fungsi
  power `0x2171C8` (counter lock: disable saat
  counter→1 `0x2171DC`, enable saat kembali 0),
  yang hanya tercapai lewat power-ops `+0x28`
  (`0x238F6C` = `0x21668D` → thunk `0x21668C` →
  `0x2171C8`), dipanggil tunggal di
  `0x20257E–82` di dalam handler shutdown
  `0x2024F0` — handler yang berakhir loop kirim
  status selamanya `0x20263E–58`, tidak pernah
  return ke dispatcher. Helper cache
  `0x2001B0/0x20020C` memakai `cpsid aif`
  (`0x2001BC/218`) lalu memulihkan CPSR tersimpan
  (`msr cpsr_fc,ip` `0x200204/25C`) — memulihkan
  keadaan termask, bukan membuka. Nol `cpsie`
  Thumb nyata di DA1 (4 kandidat mentah
  `F3AF80xx` semuanya `nop.w` data). Kesimpulan
  fakta: **selama traversal wrap, CPSR.I=1 dan
  CPSR.F=1 terus-menerus**, kecuali host memanggil
  shutdown lebih dulu (di luar urutan garpu-b;
  sesudah itu sesi memang berakhir).

## 2. Vektor warisan: preloader juga tidak menulis VBAR (fakta + batas)

- Preloader acuan: entry ARM `0x201000`, CPSR
  disetel `0x2010D0–EC` menjadi mode SVC `0xD3`
  lalu `|=0xC0` (I+F mask, A tetap 0), SCTLR
  `|=0x1000`, `bic #4`. Sapu CP15 preloader
  (file `0x1000–0x90000`, ARM+Thumb): **nol tulis
  VBAR/MVBAR, nol baca DFSR/DFAR**. Satu-satunya
  akses `c12` nyata adalah `c12,0,2` di
  `0x2011B8–D4` (RMW bit0 lalu bit1 + DSB/ISB,
  di fungsi park/WFI `0x2011AC–E8`) — bukan VBAR
  (opc2=2 ≠ 0) dan tidak dinamai di sini karena
  identitas registernya tidak terverifikasi dari
  bahan; yang mengikat hanya: ia bukan penulisan
  vektor. Kandidat `c12` kedua di file `0x29120`
  adalah false-positive decode ARM atas kode
  Thumb.
- Konsekuensi: vektor exception selama DA1 jalan
  adalah **warisan BootROM** (VBAR reset / SCTLR.V
  warisan), tidak diubah preloader maupun DA1.
  Isi handler BootROM tidak ada di bahan offline
  ini (dump BootROM MT6833 tidak termasuk yang
  dibaca run ini) — **inferensi yang dilarang**:
  mengklaim handler warisan akan return, hang,
  atau reset. Yang fakta hanya sisi DA1: tidak
  ada kode DA1 yang bisa menangkap, mencatat
  syndrome, atau memulihkan sesi sesudah abort;
  dan stream DMA yang menulis wilayah `0x0`
  (chunk 49932) menulis ke ROM, jadi vektor itu
  sendiri tidak tertimpa stream bila decode ROM
  berlaku (brutal25 §3).
- Mode: DA1 mewarisi SVC termask dari preloader;
  crt0 tidak mengubah mode. Abort sinkron di SVC
  masuk mode Abort dengan SPSR/LR_abt — tidak ada
  stack abort yang disiapkan DA1 (sp tunggal
  `0x270FF0` crt0, brutal27 §1), jadi handler
  warisan apa pun bekerja dengan stack warisan
  mode-nya sendiri, di luar kendali DA1.

## 3. DEVAPC: dikonfigurasi preloader, tidak disentuh DA1 (fakta baru)

Ini menutup sebagian E18 brutal72 ("konfigurasi
DEVAPC tahap DA1 kosong publik"): konfigurasinya
ada di binary preloader acuan dan DA1 mewarisinya
apa adanya.

- **Init preloader `0x208178`**, caller tunggal
  `0x22B270` — sesudah handshake, sebelum
  `tz_init 0x22B290` (urutan timing-assert §1.9).
  String-nya eksplisit: `[DEVAPC]Device APC domain
  init setup:` (VA `0x2505B2`), `APC_CON:`
  (`0x2505D9`), `Domain Setup: INFRA_AO / PERI_AO
  / PERI_PAR_AO / FMEM_AO` (`0x2506C3–75A`),
  `SRAMROM DOM_REMAP` (`0x2507C2`), `MMSYS/
  CONNSYS/TINYSYS DOM_REMAP` (`0x2507EC–86F`).
- **Clear violation** helper `0x2080F0`:
  `str -1,[base+0xF20]` (SHIFT_STA, string
  `0x25057F` dicetak bila nonzero `0x208104–0A`),
  lalu loop `str -1,[base+0x400+i*4]` untuk
  VIO_STA (string `0x250598`). Empat base:
  `0x10207000` (13 reg), `0x10274000` (6),
  `0x10275000` (8), `0x11020000` (3)
  (`0x208188–AE`). Jadi register DEVAPC MT6833
  tertanam di blok infra/peri dengan VIO_STA di
  `+0x400` dan SHIFT_STA di `+0xF20` — pola yang
  konsisten dengan driver `mtk-devapc` publik
  (offset per-SoC, brutal25), kini dengan base
  MT6833 dari binary sendiri.
- **APC_CON**: tulis `1` ke lima register
  `0x10030F00, 0x10034F00, 0x10038F00,
  0x1003CF00, 0x10044F00` (`0x2081B2–C2`, r5=1),
  lalu baca-balik dan cetak. **DOM_REMAP**: RMW
  field-field 3–5 bit di `0x10030A00/0x10034A00`
  (+ langkah `0x8000`), `0x10030900/0x10034900`,
  `0x10030800/0x10030810/0x10044800` dan tetangga,
  dengan nilai domain 1/2/3/6/7/8/9/14/22 dsb
  (`0x2081E4–0x2086EA`). Pemetaan persis
  master→domain dan slave→APC tidak terdecode
  offline (nama slave per bit tidak ada di
  string); yang fakta: domain setup **aktif dan
  disengaja**, bukan keadaan reset polos.
- **VIO_MASK tidak ditulis** di seluruh fungsi
  init `0x208178–0x2086EA` (disassembly manual
  utuh run ini): tulisannya hanya clear
  SHIFT/VIO_STA, APC_CON=1, dan RMW DOM_REMAP.
  Keadaan mask violation karena itu warisan
  reset/BootROM — tidak diketahui. Ini tidak
  mengubah vonis §1: mask di DEVAPC hanya
  menentukan IRQ dibangkitkan atau tidak; di
  ujung CPU, CPSR.I=1 dan nol handler/GIC-init
  DA1 membuat IRQ itu tidak bisa mengganggu loop
  recv dalam kedua cabang mask.
- **DA1 nol sentuh DEVAPC**: nol literal di
  rentang base di atas (`0x10207000–7FFF`,
  `0x10274000–5FFF`, `0x10030000–44FFF` kosong;
  satu kata `0x11020F0E` di pool `0x23B694` adalah
  data, bukan base `0x11020000`), nol `movt`
  pembangun base itu, nol string DEVAPC. Literal
  `0x1001A080` yang ada di DA1 (pool `0x2163D0`,
  dipakai fungsi reset/WDT `0x2162A8`) adalah
  BOOT_MISC0, bukan DEVAPC — jangan tertukar.

## 4. Akses gap/ROM/MMIO: sinkron, asinkron, atau selesai-error

Pemisahan mekanisme (fakta arsitektur + fakta
binary di atas; perilaku silikon MT6833 tetap
inferensi kelas):

| Akses | Jalur | Hasil yang didukung bukti | Status |
|---|---|---|---|
| QMU DMA tulis BootROM `0x0` | slave ROM terpetakan | OKAY-discard/SLVERR, transaksi selesai (brutal25 §3); bukan abort CPU karena master-nya QMU, bukan CPU | milik p(QMU) |
| QMU DMA tulis gap `0x20000–0x100000`, `0x120000–0x200000` | lubang decode, tanpa slave DEVAPC | DECERR default-slave (kelas NIC-400, brutal25); tidak ada slave → tidak ada pelanggaran DEVAPC untuk dicatat | milik p(QMU) |
| QMU DMA tulis slave ber-DEVAPC tanpa izin domain (mis. MMIO tetangga bila decode kasar, E5) | DEVAPC | transaksi dijawab error-selesai + VIO_STA tercatat + IRQ dibangkitkan bila tak termask di DEVAPC; IRQ tertahan CPSR.I=1, nol handler DA1 → loop recv tidak terganggu; keputusan lanjut/stop kembali ke reaksi QMU terhadap BRESP (p(QMU), brutal25/36) | E6a tertutup; sisa E5 |
| QMU DMA tulis SRAM kode `0x200000` chunk 49964 (E8) | slave SRAM yang sama dengan BSS/deskriptor `0x2736B4` yang terbukti ditulis QMU (brutal24 §3.1) | DEVAPC memeriksa master×slave/domain, bukan offset di dalam slave (kelas driver publik + APC_CON per grup slave §3); izin ke BSS karena itu sangat menyarankan izin ke kode | E8 menyusut, terbuka-formal |
| CPU DCCIMVAC per chunk atas VA gap/ROM/kode `0x2003B0` (E11) | translasi identitas 0–4 GiB RW+exec sesudah ram_test (brutal8 §2, brutal27 §6) | fault translasi tertutup; sisa: external abort pada maintenance ke wilayah device/gap, yang bila asinkron tidak termask bit A | E11 terbuka kecil |
| CPU store PIO fallback / fetch dari wilayah tertimpa / stack tertimpa (E12–E15) | akses CPU sinkron | data/prefetch abort sinkron → vektor warisan, DA1 nol pemulihan → sesi mati; ini konsekuensi E12–E15, bukan massa E6 baru | tertutup sebagai mekanisme, terbuka sebagai pemicu |
| Posted-write/writeback CPU error asinkron (SEA) | CPU, bit A=0 warisan | abort asinkron bisa diambil di tengah loop recv; sumber plausibel hanya maintenance/writeback CPU, bukan BRESP DMA | E6c terbuka kecil |

Dua koreksi bacaan yang mengikat:

1. **"DEVAPC meng-interrupt prosesor" (brutal25)
   tidak berarti "menghentikan DA1".** Interrupt
   itu IRQ biasa; DA1 berjalan termask tanpa
   handler. Cabang yang bisa membunuh traversal
   bukan IRQ-nya, melainkan (i) respons error ke
   QMU bila QMU berhenti karenanya — itu p(QMU)
   yang sudah dihargai, jangan dihargai lagi di
   E6 — dan (ii) efek samping register slave yang
   kebetulan terdecode (E5). Menghitung E6
   sebagai massa kegagalan mandiri di atas p(QMU)
   adalah dobel-penalti kelas brutal68/69.
2. **Abort asinkron bukan sinonim interrupt.**
   Satu-satunya jalur asinkron yang tidak termask
   adalah SEA CPU (bit A). DMA error tidak
   menghasilkan SEA ke CPU yang sedang polling
   flag SRAM; mengklaim E6 besar dari DEVAPC saja
   mencampur dua mekanisme. Massa E6c yang tersisa
   terikat pada perilaku cache-maintenance silikon
   (E11), bukan pada DEVAPC.

## 5. Vonis event terkait & pengaruh ke faktor

| Event | Status sesudah audit ini | Alasan ringkas |
|---|---|---|
| E5 efek samping tulis gap/ROM | **terbuka** (tidak berubah) | decode kasar + slave tetangga tetap tak terpetakan; DEVAPC aktif (§3) membuat sebagian akses MMIO ditolak-tercatat, tapi register yang domainnya mengizinkan QMU tetap bisa tersentuh |
| E6 interrupt/abort asinkron | **terbelah: E6a IRQ DEVAPC tertutup; E6b abort sinkron tertutup sebagai mekanisme (vektor warisan, nol pemulihan DA1), pemicunya milik E11/E12/E15; E6c SEA CPU terbuka kecil** | §1–4 |
| E8 tulis DMA kode SRAM ditolak | **terbuka-formal, massa menyusut** | izin per-slave + BSS terbukti ditulis QMU; sisa formal: subregion firewall SRAMROM tak terpetakan (DOM_REMAP SRAMROM diset preloader, isinya tak terdecode) |
| E11 cache-maintenance fault | **terbuka kecil** (tidak berubah, kini terhubung E6c) | translasi tertutup, external abort maintenance + bit A terbuka |
| E18 mode tak terenumerasi | **terbuka, menyempit** | konfigurasi DEVAPC tahap DA1 kini terpetakan sebagian (base/APC_CON/DOM_REMAP/clear, DA1 nol ubah); sisa: peta master QMU→domain, slave per bit APC, routing IRQ DEVAPC (IRQ vs FIQ/monitor), isi handler BootROM, keadaan VIO_MASK warisan |

- **0,85**: tidak digeser. Audit ini menghapus
  E6a dari daftar massa residu dan memindahkan
  E6b ke konsekuensi event lain, yang secara
  arah membuat 0,85 cenderung terlalu rendah
  untuk daftar brutal72 §2 — arah yang sama
  dengan kredit-penutupan pasca-panel24
  (brutal72 §4.2) — tapi besarnya tetap tak
  teridentifikasi: tidak ada denominator offline
  untuk E6c/E5/E8-sisa, dan 0,85 tetap plateau
  floor `[0,844309, 0,878082)`, bukan titik tetap.
- **p(QMU)**: tidak berubah. DEVAPC yang aktif
  konsisten dengan cabang error-selesai brutal25;
  IRQ tertahan tidak menambah cabang stop baru.
  Reaksi QMU terhadap BRESP tetap penentu donor.
- **S_b**: tidak berubah. Abort sebelum K1 milik
  0,85; abort sesudah K1 (mis. saat panggilan
  storage) adalah residu device/state S_b di
  bawah partisi K1 brutal72 §1 — dan karena DA1
  nol handler, abort sesudah K1 sama fatalnya,
  hanya pemilik faktornya yang beda. Gerbang
  WP/device brutal69 tidak tersentuh audit ini.
- **ΔU eksak 0,00pp; U = 0,6176377227799%,
  B = 0,14025 (tetap).** Bahkan penghapusan penuh
  E6 dari residu tidak bisa dihitung harganya
  tanpa massa E6 yang memang tidak pernah
  dihargai terpisah di dalam 0,85.

## 6. Pengecualian eksplisit

- Isi handler/vektor BootROM MT6833 tidak dibaca
  run ini; "sesi mati bila abort sinkron" adalah
  fakta sisi DA1 (nol pemulihan), bukan klaim
  tentang perilaku handler warisan (return/hang/
  reset tak diputuskan).
- Routing IRQ DEVAPC (GIC SPI biasa vs FIQ/
  monitor) tidak terbukti dari binary; vonis E6a
  tertutup bersyarat routing IRQ biasa — kelas
  driver publik `mtk-devapc` (IRQ handler kernel)
  mendukungnya, silikon MT6833 tidak diukur.
  Bila ternyata FIQ, CPSR.F=1 tetap menahannya;
  hanya routing monitor/SEA yang mengubah vonis,
  dan tidak ada bukti ke arah itu di bahan ini.
- Pemetaan master QMU→domain DEVAPC dan slave
  SRAM/ROM→bit APC tidak terdecode; E8 menyusut
  oleh inferensi granularitas slave, bukan oleh
  peta MT6833 terverifikasi.
- Sapu encoding/literal tidak menutup akses
  register yang dibangun aritmetika dari base
  lain secara formal; klaimnya "nol encoding
  VBAR/syndrome + nol literal/string DEVAPC +
  nol caller irq_enable di jalur sesi", bukan
  bukti formal ketiadaan di seluruh image.
- Semua offset milik build acuan `fd05df0a…`
  (DA1) dan preloader `44a9722d…`; build unit
  bisa beda (0,90). Nol uji perangkat;
  diskriminator donor tetap: loop recv hidup
  sesudah chunk gap done (E6a/E5), tahap chunk
  saat derail (E11/E12–E15), isi wilayah kode
  sesudah chunk 49964 (E8) — interpretasi keadaan,
  bukan prosedur; keputusan di tangan panel/user,
  jangan unit brick/HP satu-satunya.

**Vonis akhir brutal73: celah E6 brutal72
tertutup dua pertiga. DA1 tidak punya handler
exception/IRQ, tidak menulis VBAR/MVBAR, tidak
membaca syndrome abort, tidak menginisialisasi
GIC, dan IRQ/FIQ dimask crt0 `0x200008–14` tanpa
pernah dibuka di jalur sesi normal (satu-satunya
`irq_enable` ada di jalur shutdown yang tidak
return); preloader acuan juga tidak menulis VBAR,
jadi abort sinkron apa pun jatuh ke vektor
warisan BootROM dengan nol pemulihan DA1.
DEVAPC MT6833 dikonfigurasi preloader sebelum DA
dimuat — init `0x208178`: clear SHIFT_STA
`+0xF20`/VIO_STA `+0x400` di empat base
`0x10207000/0x10274000/0x10275000/0x11020000`,
APC_CON=1 di lima register `0x1003xF00/
0x10044F00`, DOM_REMAP INFRA/PERI/PERI_PAR/FMEM/
SRAMROM — dan DA1 tidak menyentuhnya sama sekali.
Karena itu pelanggaran DEVAPC selama traversal
paling jauh tercatat + IRQ pending tertahan,
tidak menghentikan loop recv (E6a tertutup);
tulis gap tanpa slave tidak kena DEVAPC sama
sekali; tulis ROM/gap yang dijawab error adalah
milik p(QMU), bukan massa E6 kedua. Sisa terbuka:
SEA CPU lewat cache-maintenance (E6c≡E11, bit A
tidak termask), efek samping slave tetangga
(E5), izin subregion SRAM formal (E8 menyusut
oleh granularitas per-slave), dan sisa E18
(peta master/slave, routing IRQ, handler
warisan, VIO_MASK warisan). Pengaruh ke
0,85/p(QMU)/S_b nol geser; ΔU eksak 0,00pp, U
tetap 0,6176377227799%, B tetap 0,14025.
Keyakinan tinggi pada fakta binary (sapu
encoding/literal + disassembly run ini);
keyakinan sedang pada inferensi granularitas
DEVAPC dan routing IRQ (kelas publik, bukan ukur
MT6833).**
