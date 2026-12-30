# Brutal81 — Persempitan offline E3/E4/E11 sisa 0,85 — 30 Des 2026

Offline/web publik, anonim, HP tidak disentuh, tanpa
PoC/payload/langkah eksekusi/flash/kirim/beli/login.
Bahan dibaca asli: brutal80 (E3/E4/E11 sisa), brutal73
(DEVAPC/abort/SEA), brutal72 (daftar event/konvensi),
ditambah brutal24/31/35/36/40/44/78 untuk offset yang
dirujuk. Verifikasi ulang run ini ke binary lokal
`MT6833_2.bin` sha256
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`,
DA1 file `0x39DC` VA `0x200000` len `0x51A18` sha256
`df4640211d9212131a7fce484c7eb7a4eccbb3c12444b01889e0e34c9e4749c8`
(dihitung ulang, cocok brutal73). Disassembly Capstone
sendiri run ini: cache-clean `0x2003A8`, crt0
`0x200000`, handler `0x235E60`, setup `0x235FE8`,
actual/resume/checksum `0x235F88–0x235FE8`, recv besar
`0x237440`, dispatcher `0x236834`, shutdown `0x2024F0`;
sapu string PMIC/charger/timer/disconnect seluruh DA1.
Sumber primer Arm dibuka run ini (§1). Ini audit
penyempitan, bukan panel: tidak ada titik digeser.

## Vonis

**Ketiga event menyempit nyata, tidak satu pun tertutup
penuh, dan massa ketiganya tetap tanpa denominator.
E11 menyempit paling jauh**: semua kelas MMU fault
pada `DCCIMVAC` tertutup oleh deskriptor rezim B +
aturan Arm, VA gap/ROM/kode berada di blok Device yang
sama dengan VA deskriptor yang sudah di-maintenance
tiap chunk dalam sesi normal, dan tidak ada line dirty
yang bisa di-writeback — sisa E11 hanya external abort
IMPLEMENTATION DEFINED pada maintenance miss/Device
atau walk, yang arsitektur Arm secara eksplisit tidak
menjanjikan ada/tidaknya. **E3 menyempit ke paparan
lingkungan murni**: nol timer/PMIC/charger/WDT
software yang berjalan atau bisa menginterupsi selama
stream (closure recv terverifikasi ulang, IRQ/FIQ
termask, PMIC-init dilewati, charger hanya probe
pra-sync), jadi sisa E3 adalah disconnect/suspend
host, VBUS/baterai, dan proteksi PMIC otonom —
kejadian lingkungan selama jendela stream ±3 GiB,
bukan sifat kode. **E4 terurai taksonominya dan
sebagian besar pemicunya gugur sebagai keberuntungan
silikon**: alamat tujuan chunk tidak masuk field error
QMU mana pun; CS tertutup sebelum chunk 49968
(checksum dihitung DA1 sendiri, HWO ditulis terakhir),
ZLP tidak menghentikan HW, HDR wimax-only dan tidak
di-unmask, LEN adalah kebenaran framing host, TX
27/28 tidak punya aktivitas TX selama stream —
sisa fatal E4 adalah EP/MAC error, LEN bila framing
host salah, bit24 RxBEQ yang tak bernama, dan reaksi
QMU MT6833 terhadapnya. **Pengaruh ke 0,85: nol
geser.** Penyempitan ini menghapus alasan menurunkan
0,85, sama seperti brutal73–80, tanpa memberi
denominator untuk menaikkannya. **ΔU eksak 0,00pp;
U kontinuitas tetap 0,6176377227799%, B tetap
0,14025**; 0,85 tetap di plateau floor
[0,8443093549, 0,8780817291) dan sensitivitas
0,85 = 1 tetap hanya U = 0,6902270221751% (brutal72
§5, brutal80). Vonis ≥60% tidak tersentuh.

## 1. E11 cache-clean/SEA: MMU fault tertutup, sisa external abort IMP-DEF

### 1.1 Fakta binary (run ini)

- Cache-clean ARM `0x2003A8`: `add r2,r0,r1`;
  `bic r0,r0,#0x3F`; loop `0x2003B0: mcr p15,0,r0,
  c7,c14,1` (= `DCCIMVAC`) per 64 B, `blo` ke
  `0x2003B0`; lalu `0x2003C0–C4`: `mov r0,#0; mcr
  p15,0,r0,c7,c10,4` (= DSB), `bx lr`. **DSB di
  ekor tiap panggilan** — maintenance selesai
  sebelum pemanggil lanjut; di recv besar urutannya
  setup `0x237488` → cache-clean buf `0x237492`
  (`blx 0x2003A8`) → resume QMU `0x23749A`, jadi
  jendela maintenance chunk itu tertutup DSB
  sebelum DMA chunk dimulai. Ini mempertajam
  diskriminator brutal80: derail sebelum resume
  chunk VA-novel pertama menunjuk E11; derail
  sesudah DMA berjalan bukan maintenance chunk itu
  (kecuali imprecise, §1.3).
- Dua panggilan per chunk: setup membersihkan
  deskriptor GPD (len `0x10`, `0x23606E`) dan recv
  membersihkan buf chunk (len `0xFC00`). Deskriptor
  di BSS `0x2736B4`-kelas (brutal24/36), yaitu
  **blok0 VA 0–1 GiB yang sama** dengan gap
  `0x0–0x200000`, ROM, kode `0x200000`, stack, dan
  MMIO USB. Maintenance atas VA blok0 karena itu
  bukan kejadian novel saat wrap: ia sudah jalan
  tiap chunk sesi normal sebagai premis "lolos".
  Yang novel hanya PA di bawahnya (gap/ROM), bukan
  atributnya.
- Rezim B (brutal78, tidak dibuka ulang): SCTLR
  M=1, C=0, I=0; deskriptor identitas 4×1 GiB
  RW+exec, AF=1, blok0 Device-nGnRnE (MAIR0 byte0
  `0x00`), blok1–3 Normal WB. Cache-off ram_test
  clean/invalidate set/way + `ICIALLU`, cache-on
  nol caller (brutal24 §5.2). CPU tidak pernah
  membaca buf chunk (brutal24 §3.3), QMU master AHB
  non-koheren (brutal35 §1) — tidak ada jalur
  alokasi line buf ke cache CPU sesudah cache-off.
- crt0 `0x200008–14`: mask `0xC0` (I+F) saja, bit A
  (`0x100`) tidak disentuh; DA1 nol handler/VBAR/
  syndrome (brutal73 §1, terkonfirmasi ulang offset
  crt0 run ini).

### 1.2 Fakta spesifikasi Arm (sumber primer, dibuka 30 Des 2026)

- Cacheability alamat maintenance ditentukan entri
  translasi **dimodifikasi kontrol SCTLR.{I,C}**;
  clean = update observer pemilik cache dibuat
  terlihat ke titik tujuan, invalidate atas alamat
  Normal Non-cacheable/Device memastikan alamat itu
  tidak ada di cache; clean-and-invalidate = clean
  lalu invalidate lokasi sama. Arm ARM A-profile
  G4.4.6:
  https://support.arm.com/documentation/ddi0487/maa/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-6-About-cache-maintenance-in-AArch32-state
- MMU fault selalu sinkron; **cache maintenance
  tidak bisa menyebabkan Permission fault** (kecuali
  stage-2 walk / FEAT_CMOW stage-2, keduanya butuh
  EL2 yang tidak ada di sesi DA1 SVC tunggal);
  **Domain fault tidak bisa terjadi pada cache
  maintenance**; Translation/Address-size fault
  bisa, tapi hanya bila deskriptor fault/reserved
  atau PA di atas lebar output; Access-flag fault
  IMP-DEF untuk maintenance, tapi mensyaratkan
  AF=0. Arm ARM G5.11.1:
  https://support.arm.com/documentation/ddi0487/maa/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts/-G5-11-1-Types-of-MMU-faults
- External abort adalah error sistem memori di luar
  deteksi MMU; sinkron/precise-async/imprecise-
  async; **IMP-DEF external abort mana yang
  didukung**; async = SError, di AArch32 diambil
  sebagai asynchronous Data Abort; CPSR.A bit8
  adalah mask SError (0 = tidak termask). Arm ARM
  G4.6 + register CPSR:
  https://support.arm.com/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-6-External-aborts
  dan https://developer.arm.com/documentation/ddi0601/latest/AArch32-Registers/CPSR--Current-Program-Status-Register
- Kelas core Arm modern melaporkan external abort
  pada cache maintenance secara **asinkron** (TRM
  Cortex-A520/A720/A725, pola teks identik; dicatat
  sebagai pola kelas, **bukan** bukti A55/A76
  MT6833 — halaman external-abort spesifik A55/A76
  tidak ditemukan pencarian run ini, celah cakupan
  dinyatakan): mis.
  https://support.arm.com/documentation/102517/0004/Memory-management/Responses

### 1.3 Inferensi dan sisa

- **Tertutup**: Permission, Domain, Translation,
  Address-size, Access-flag fault pada `DCCIMVAC`
  rezim B — deskriptor valid identitas AF=1,
  PA < 4 GiB, aturan Arm di atas. Berlaku untuk
  VA DRAM, gap, ROM, dan kode sekaligus; tidak ada
  kelas MMU yang membedakan VA novel dari VA
  deskriptor yang sudah rutin.
- **Tidak ada writeback yang bisa error**: blok0
  Device + C=0 → line blok0 tidak bisa resident
  dirty; blok1–3 Normal WB tapi C=0, cache sudah
  diinvalidate cache-off, CPU tidak membaca buf,
  DMA tidak mengalokasi — clean atas buf adalah
  miss tanpa data dirty di kedua rezim blok.
  Clean karena itu tidak punya transaksi data
  writeback ke PA gap/ROM yang bisa dijawab error.
  Ini inferensi dari fakta binary + definisi clean
  Arm, bukan janji arsitektur bahwa miss tidak
  mengeluarkan transaksi apa pun.
- **Sisa terbuka, sempit**: (i) implementasi
  MT6833/DSU mengeluarkan transaksi eksternal pada
  maintenance miss/Device dan fabric menjawab
  error → SEA asinkron, bit A terbuka, DA1 nol
  handler → sesi mati (brutal73 E6c); arsitektur
  Arm membiarkan ini IMP-DEF, jadi spesifikasi
  publik tidak bisa menutupnya; (ii) external abort
  pada translation-table walk saat TLB miss blok
  baru — walk membaca tabel di SRAM blok0, akses
  rutin, bukan spesifik VA gap; (iii) ECC/parity
  cache/TLB (kelas E18/E2, bukan E11 murni).
  DSB ekor `0x2003C4` membatasi jendela surfacing
  ke sebelum resume QMU chunk itu sejauh abort-nya
  precise; imprecise tetap mengaburkan batas
  (brutal80) — diskriminator tahap karena itu
  menguat tapi tidak mutlak.
- **Status E11: terbuka-kecil, menyempit dari
  brutal80** (MMU fault kini tertutup per kelas
  dengan sitasi Arm, bukan "translasi tertutup"
  umum; VA novel terbukti se-atribut dengan VA
  rutin). Penutupnya mentok donor/silikon: routing
  SEA dan perilaku maintenance-miss DSU MT6833
  tidak ada di spesifikasi publik.

## 2. E3 disconnect/power: software tertutup, sisa paparan lingkungan

### 2.1 Fakta binary (run ini + laporan lama terverifikasi offset)

- **Closure stream nol panggilan timer/PMIC/
  charger.** Call graph recv besar `0x237440`
  terverifikasi ulang: stub `0x235DD0`, cek
  `0x235FBC`, setup `0x235FE8`, cache-clean
  `0x2003A8`, resume `0x235FA8`, handler spin
  `0x235E60`, actual `0x235F88`; cabang byte-FIFO
  `0x2374CC–FA` hanya fungsi endpoint/HSDMA
  `0x2367AC/0x2367C8/0x2365BC/0x2367E0`. Setup
  hanya cache-clean + memset `0x200550` +
  checksum `0x235FC8`. Handler hanya membaca
  pool QMU `0x11200C00–CC4` + flag `0x277230/38`
  (pool dibaca ulang run ini, cocok brutal36 §1).
  Nol literal GPT `0x10008040`-kelas, PWRAP
  `0x100268xx`, WDT `0x10007000`-kelas, atau
  charger di closure ini.
- **Timer tidak bisa menginterupsi**: GPT di-init
  sekali di main (`0x20A494`, tulis `0x10008040/44`,
  kalibrasi delay-100, brutal44 §1), sesudah itu
  hanya dibaca fungsi delay; IRQ/FIQ termask crt0
  dan tidak pernah dibuka di jalur sesi (brutal73
  §1), DA1 nol GIC-init/handler. GPT free-running
  tanpa pembaca periodik di closure = tidak ada
  timeout software yang bisa membunuh atau
  menyelamatkan stream.
- **WDT mati dan tidak dinyalakan lagi**:
  langkah pertama platform_init `0x209E48–4E`
  (brutal17/31/40); nol penulis WDT di closure.
- **PMIC/charger tidak berjalan selama stream**:
  pmic_init ops `0x213368` hanya bila boot-arg
  `+8`==0, jalur preloader `+8`=3 melewatinya
  (brutal40 §1, brutal44 §2.4); probe charger
  `0x209DD4` pra-sync sekali, return diabaikan
  (brutal40 §1); reset-key PMIC `0xA12`
  bit12/13/14–15 ditulis sekali di platform_init
  sesudah WDT mati (brutal44 §2.1–2.2) — sesudah
  itu PMIC otonom, tidak di-poll DA1; string
  `disconnect usb.` `0x23C5B8`, `pmic cold_reset`
  `0x23C628`, `enable wdt` `0x23C652` hanya
  terujuk pool shutdown `0x20267C–0x2026A8`
  (sapu pointer run ini), dan shutdown
  `0x2024F0` hanya jalan atas perintah host,
  berakhir loop status `0x20263E–58` tidak return
  (disassembly run ini). Sapu string menemukan
  keluarga charger/baterai/thermal PMIC lengkap
  (`[PL][BATTERY] No Charger, Power OFF !`
  `0x24389E`, `charger out, power off` `0x24F643`,
  `THERMALSTATUS`/`OC_SDN`/`PG_SDN` `0x244964–
  0x244A22`, `IsUsbCableIn` `0x24489B`) tapi nol
  pointer literal ke string-string itu dari
  closure stream; mereka milik jalur init/
  shutdown/power, bukan loop recv.
- **Disconnect tidak terlihat handler**: handler
  spin hanya poll QISAR `0x11200C00` sampai
  nonzero, W1C, gerbang keluar done-saja
  `0x235F40–42` (disassembly run ini cocok
  brutal36 §2); IntrUSB/IntrTX/IntrRX hanya
  dibaca-W1C dispatcher `0x23683C–54`, yang tidak
  dipanggil recv besar. Disconnect/reset/suspend
  host di tengah chunk karena itu tidak menyetel
  flag, tidak mengeluarkan spin, dan tidak
  me-reset state DA1; retry host = desync
  permanen (brutal31 §3.2, §7).

### 2.2 Sisa dan status

- **Tertutup sebagai mekanisme software**: timer
  timeout, WDT kill/rescue, PMIC/charger polling,
  shutdown inisiatif DA1, disconnect-flag — tidak
  satu pun ada di jalur stream.
- **Terbuka, lingkungan murni**: kabel/host
  disconnect atau suspend, VBUS hilang, baterai
  habis di bawah beban stream panjang, proteksi
  PMIC otonom (thermal/over-current/long-press
  two-key yang dikonfigurasi reset-key), host
  berhenti memasok byte. Lajunya fungsi lingkungan
  dan durasi stream (kecepatan host), tidak
  teridentifikasi dari binary; jendela paparan
  ±3 GiB adalah fakta urutan, bukan durasi.
  Diskriminator brutal80 tetap dan kini lebih
  tajam: enumerasi USB hilang = E3; enumerasi utuh
  + QISAR diam tanpa bit error = E3-suspend/host-
  stall atau E14; QISAR bit error = E4.
- **Status E3: terbuka, menyempit ke paparan
  lingkungan.** Massa mentok donor/lingkungan;
  tidak ada audit binary lanjutan yang bisa
  menghargainya.

## 3. E4 queue-stop non-gap: taksonomi pemicu

### 3.1 Fakta handler/setup (run ini)

- Handler spin `0x235E60`: W1C QISAR penuh
  `0x235E6A` sebelum decode, `bic QIMR`
  `0x235E70`, done {0,1,2,3,8,9,10,11}
  `0x235E74–AC`, cabang error urutan 25/27/26/28/
  17/16 hanya writeback indication
  `indication & ~[X+4]`, flag `0x277238` hanya
  dari RQEIR bit24–27 (ZLP queue 0–3), keluar
  hanya done `0x235F40–46` (brutal36 §2–3,
  terverifikasi ulang kepala handler + pool run
  ini). Resume sesudah error hanya ZLP, dan di
  recv besar hanya sesudah done (`0x2374AC–BA`).
- Enable RX `0x235E00` meng-unmask done + bit25/26
  + bit17 lalu me-mask lagi bit17; field RQEIR
  yang di-unmask per queue: bit `q-1` (CS),
  `8+q-1` (LEN), `24+q-1` (ZLP) — field `16+q-1`
  (HDR) tidak di-unmask. Enable TX meng-unmask
  bit27/28 + bit16 lalu me-mask bit16 (brutal36
  §4). Bit24 RxBEQ_ERR tidak di-unmask enable
  mana pun dan tidak diuji handler (brutal35 §1,
  brutal36 §2).
- Setup RX (cabang `r3`=0, `0x23605A`): cache-clean
  deskriptor `0x23606E`, tulis buf `[GPD+8]`
  `0x236076`, len `[GPD+0xC]` `0x23607A` (=
  `0xFC00` per chunk dari recv `0x237462–70`),
  next `[GPD+4]` `0x2360B6`, flag byte0 |= `0x7F`
  `0x2360BE–C2`, checksum `0x235FC8` (jumlah byte
  GPD, `mvn`, `uxtb`) disimpan `[GPD+1]`
  `0x2360C4–CC`, **HWO bit0 disetel terakhir**
  `0x2360D0–D4`. Deskriptor ping-pong di BSS,
  tertimpa stream baru di chunk 49972 (brutal79).
- Taksonomi register (datasheet QMU se-base,
  brutal35 §1): RQEIR hanya ZLP/HDR(wimax)/LEN/
  GPD-CS; REPEIR/TEPEIR = error MAC; QISAR
  25/27 = queue error-stop, 26/28 = EP/MAC;
  **nol bit bus-error di QMU**; ZLP verbatim
  "will not cause HW to stop, unlike all the
  other errors".

### 3.2 Taksonomi per pemicu di chunk non-gap

| Pemicu | Syarat kejadian | Status sesudah audit |
|---|---|---|
| CS (RQEIR bit q) | GPD korup antara setup dan baca QMU | **Tertutup sebelum 49968**: checksum dihitung DA1 atas GPD final, HWO terakhir, deskriptor di BSS tak tertimpa sampai 49972; korupsinya sesudah itu anak E14, bukan E4 mandiri. Sisa formal: fault HW baca deskriptor (E18) |
| LEN (RQEIR bit 8+q) | Panjang paket host tak cocok GPD len `0xFC00` | **Pilihan framing host, bukan keberuntungan**: deterministik dari sisi pengirim; reaksi QMU (stop per datasheet) tetap HW, tapi pemicunya bisa dibuat nol oleh framing benar — massa residu hanya bila host salah, kelas yang sama dengan desync brutal31 |
| ZLP (RQEIR bit 24+q) | Paket nol/short | **Bukan queue-stop**: datasheet eksplisit tidak menghentikan HW; satu-satunya error ber-flag + resume; di recv besar akibatnya actual parsial dan loop lanjut (`buf+=actual`), bukan mati |
| HDR (RQEIR bit 16+q) | Header wimax | **Tertutup di mode USB**: wimax-only per datasheet dan field-nya tidak di-unmask enable DA1 |
| EP/MAC (bit26, REPEIR) | Error paket USB di MAC (CRC/babble/stall kelas MAC) | **Terbuka**: pemicu kabel/host/MAC, handler menelan tanpa flag/resume; bila HW stop tanpa done, spin selamanya. Ini sisa fatal utama E4 |
| TX queue/EP (bit27/28) | Error queue TX | **Tidak punya pemicu selama stream**: recv besar tidak mengantre TX; queue TX ter-enable tapi idle. Sisa formal: error TX basi dari status pra-stream menyala sendirian tanpa done pada poll pertama — W1C menelannya, spin menunggu done RX yang tetap datang bila RX sehat |
| Empty (bit16/17) | Queue kosong | **Di-mask lagi oleh enable**; bit raw tetap di-W1C lalu dibuang `bic QIMR` sebelum uji (brutal36 §4) |
| RxBEQ (bit24) | Tidak bernama di bahan publik | **Terbuka-formal**: tidak di-unmask, tidak diuji; bila ia menghentikan queue, gejalanya stop senyap tanpa bit error ter-decode — tak terbedakan dari E3/E14 tanpa register mentah donor |
| Bus-error tujuan | Tulis DMA dijawab error fabric | **Bukan field QMU**: alamat tujuan (DRAM/SRAM/kode) tidak masuk RQEIR/REPEIR; tujuan non-gap adalah slave sah, jadi pemicu terminate BUSERR senyap (brutal35 §2, brutal36 §5) absen kecuali lewat E2 (EMI unit), E5 (decode kasar), E8 (DEVAPC kode) — pemiliknya event itu, bukan E4 |

- Konsekuensi partisi: E4 di chunk DRAM/SRAM/kode
  **tidak** mewarisi ketidakpastian p(QMU) gap.
  p(QMU) adalah reaksi QMU terhadap tulis
  gap/ROM yang dijawab error; E4 non-gap adalah
  error protokol GPD/MAC yang taksonominya kini
  tertutup kecuali EP + bit24. Menghitung E4
  sebesar p(QMU) adalah dobel kelas brutal68/69.
- **Status E4: terbuka, menyempit** ke EP/MAC
  error (+ LEN bila framing host salah + bit24
  formal) dan reaksi stop QMU MT6833 terhadapnya.
  Kejadian EP adalah laju kabel/host; reaksi
  silikon mentok donor. Diskriminator brutal36 §7
  tetap: bit25+field LEN/CS, bit26/REPEIR,
  BUSERR, RQCSR ACTIVE, indeks wilayah chunk.

## 4. Pengaruh ke 0,85 dan pengecualian

- Ketiga penyempitan searah brutal73–80: menghapus
  alasan menurunkan 0,85 (MMU fault maintenance,
  timer/PMIC software, CS/ZLP/HDR/TX sebagai
  queue-stop) tanpa denominator menaikkan.
  Komponen bernama 0,85 tetap cenderung terlalu
  rendah; bias neto tetap tak teridentifikasi
  (brutal80: lubang traversal historis, E14/E18
  tanpa denominator). Daftar sisa brutal80 tidak
  berubah nama: E2, E3, E4, E8, E11, E14, E18 —
  E3/E4/E11 kini berbutir lebih sempit di dalam
  kelasnya.
- Dependensi yang tersisa nyata: E3 bisa tampak
  sebagai E4 (host stall tanpa bit error), E11
  SEA mengaburkan batas chunk, bit24 E4 tampak
  sebagai E3/E14. `1 − P(E2∪E3∪E4∪E8∪E11∪E14∪E18
  | lolos)` tetap identitas definisi, bukan
  persamaan nilai.
- **ΔU eksak 0,00pp; U = 0,6176377227799%,
  B = 0,14025 (tetap).** Sensitivitas bukan ΔU:
  0,85 = 1 hanya U = 0,6902270221751%; plafon
  garpu-b S_b = 1 tetap 5,2048781706700%, jauh
  dari 60% (brutal80).
- Pengecualian: nama register QMU dipinjam
  datasheet se-base (MT7623N ≠ MT6833, brutal35
  §8); halaman external-abort spesifik
  Cortex-A55/A76 tidak ditemukan run ini, pola
  async cache-maintenance adalah kelas core Arm
  modern + IMP-DEF arsitektur, bukan ukur MT6833;
  sapu string/pointer tidak menutup akses PMIC
  lewat pointer ops terhitung di luar closure
  yang disapu — klaimnya closure stream nol
  panggilan/literal timer-PMIC-charger, bukan
  ketiadaan di seluruh image; semua offset milik
  build acuan `fd05df0a…`, build unit bisa beda
  (0,90). Nol uji perangkat; diskriminator donor
  adalah interpretasi keadaan, bukan prosedur,
  jangan unit brick/HP satu-satunya.

**Vonis akhir brutal81: E11 menyempit ke external
abort IMP-DEF pada maintenance miss/Device — semua
MMU fault `DCCIMVAC` tertutup aturan Arm (Permission/
Domain mustahil pada maintenance, Translation/
Address-size/AF gugur oleh deskriptor identitas
AF=1), VA gap/ROM/kode se-blok Device dengan VA
deskriptor yang di-maintenance tiap chunk, nol line
dirty untuk di-writeback (blok0 Device + C=0, buf
tidak pernah dibaca CPU), DSB ekor `0x2003C4`
menutup jendela sebelum resume QMU; sisa SEA bit-A
terbuka + walk/ECC mentok silikon donor. E3
menyempit ke paparan lingkungan murni — closure
stream terverifikasi nol timer/PMIC/charger/WDT,
GPT tanpa pembaca periodik dan IRQ termask, WDT
mati platform_init, pmic_init dilewati `+8`=3,
charger probe pra-sync sekali, disconnect tak
terlihat handler spin yang hanya poll QISAR;
sisa disconnect/suspend/VBUS/baterai/proteksi PMIC
otonom selama stream ±3 GiB, massa lingkungan tak
teridentifikasi. E4 terurai: alamat tujuan bukan
field error QMU, CS tertutup sebelum 49968
(checksum sendiri `0x235FC8`, HWO terakhir
`0x2360D0`), ZLP tidak menghentikan HW, HDR
wimax/tak ter-unmask, LEN framing host, TX tanpa
aktivitas, empty termask; sisa fatal EP/MAC
bit26 + bit24 RxBEQ formal + reaksi QMU. Ketiganya
tetap terbuka bermassa tak teridentifikasi, daftar
sisa 0,85 tidak berubah nama, komponen bernama
tetap berbias 0,85 terlalu rendah, bias neto tak
teridentifikasi. ΔU eksak 0,00pp, U tetap
0,6176377227799%, B tetap 0,14025. Keyakinan tinggi
pada fakta binary run ini + sitasi Arm primer;
sedang pada pola async kelas core dan nama register
QMU se-base.**
