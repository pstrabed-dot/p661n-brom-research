# Brutal25-A — QMU/MUSB DECERR: perilaku publik, hang vs discard (30 Des 2026)

Offline read-only, HP tidak disentuh, tanpa PoC/payload/prosedur
eksekusi. Acuan: brutal24-wrap-gerbang §3 (gerbang tunggal:
±32 chunk QMU RX menulis BootROM/gap `0x0–0x200000`, software
DA1 hanya keluar lewat bit done, nol timeout). Pertanyaan run
ini murni perilaku HW publik: driver kernel `mtu3_qmu`,
datasheet/errata MT6833/MUSB, prinsip interconnect.

**VONIS: "hang karena tidak ada yang menjawab bus" adalah
cabang paling tidak mungkin. Interconnect kelas ini menjawab
alamat tak-terdecode dengan DECERR (default slave) dan ROM
adalah slave terpetakan yang menolak/mengabaikan tulis —
keduanya menyelesaikan transaksi. Persoalan sebenarnya
bergeser satu lapis: apakah QMU mengabaikan BRESP error lalu
menyelesaikan GPD (done+actual penuh, data dibuang), atau
berhenti seperti pada error RX yang dikenalnya (stop tanpa
done sampai di-resume software — yang di DA1 berarti spin
selamanya). Bukti publik condong ke abaikan/discard: taksonomi
error QMU di driver resmi hanya checksum/length/ZLP, nol bit
bus-error di register exception maupun ISR. Tapi filosofi
error QMU yang terdokumentasi adalah stop-bukan-skip, jadi
cabang stop senyap tetap hidup serius. Penilaian (bukan ukur):
(a) done+actual penuh/discard ±55–75%; (c2) QMU stop/exception
tanpa done ±20–40%; (b) done+actual parsial <5%; (c1)
interconnect tanpa respons <5%. Gerbang tidak tertutup;
arahnya kini condong lolos, penentu tetap donor.**

## 1. Tiga lapis yang harus dipisah (brutal24 §3.3 dipertajam)

Brutal24 cabang (c) mencampur dua mekanisme fatal yang
probabilitasnya beda jauh:

- **(c1) Bus tidak menjawab** — tidak ada default slave,
  transaksi menggantung di interconnect.
- **(c2) Bus menjawab error, QMU berhenti** — BRESP
  DECERR/SLVERR diterima QMU, queue halt / exception tanpa
  bit done; handler DA1 menelan interrupt non-done lalu spin
  lagi (brutal24 §3.3), nol resume, WDT mati → fatal sama
  persis, tapi mekanismenya beda.
- **(a) Bus menjawab error/OKAY, QMU lanjut** — GPD selesai,
  HWO dibersihkan, IOC/done, actual = chunk; byte ke
  ROM/gap dibuang. Loop DA1 lanjut normal.
- **(b) Done + actual parsial** — butuh QMU menulis actual
  sebagian lalu tetap done; tidak ada preseden di driver
  publik (actual RX ditulis dari hitungan byte USB, §2).

## 2. Driver kernel mtu3_qmu: taksonomi error tanpa bus-error

Sumber primer dibaca utuh run ini (mirror kernel
`drivers/usb/mtu3/mtu3_qmu.c`, blob `3d77408e…`, §6):

- Header file sendiri: QMU = DMA descriptor GPD/BD, "refer to
  QMU Programming Guide" — panduan itu tidak publik; driver
  adalah satu-satunya jendela register QMU yang terbuka.
- GPD 16 B: flag HWO bit0 / BDP bit1 / BPS bit2 / ZLP bit6 /
  IOC bit7, checksum, next, buffer, data_len — cocok bentuk
  descriptor DA1 brutal24 §3.1 (lineage sama, MUSB vs MTU3).
- Error interrupt yang di-enable saat start, persis tiga:
  RX `QMU_RX_LEN_ERR | QMU_RX_CS_ERR` (`U3D_RQERRIESR0`) +
  `QMU_RX_ZLP_ERR` (`U3D_RQERRIESR1`); TX `QMU_TX_LEN_ERR |
  QMU_TX_CS_ERR` (`U3D_TQERRIESR0`). ISR exception
  `qmu_exception_isr` hanya mengenal `RXQ_CSERR_INT`,
  `RXQ_LENERR_INT`, `RXQ_ZLPERR_INT`, `TXQ_CSERR_INT`,
  `TXQ_LENERR_INT`. **Nol bit, register, atau handler untuk
  bus/AXI/BRESP error di seluruh file.**
- Semantik error yang dikenal = **stop, bukan skip**:
  komentar `qmu_error_rx` verbatim maknanya — bila RX error
  (selain ZLP) QMU berhenti, RQCPR menyimpan GPD yang kena,
  done IRQ baru muncul sesudah QMU di-resume; pemulihan
  driver = set BPS|HWO pada GPD itu + `mtu3_qmu_resume`.
  TX length-error serupa: bypass GPD + resume.
- Done path `qmu_done_rx`: request selesai bila HWO GPD
  bersih dan GPD bukan current; `actual` diambil dari field
  data_len GPD yang ditulis HW. Tidak ada field status
  error per-GPD yang dibaca driver — GPD tidak punya tempat
  melaporkan "tulis bus gagal" ke software.
- `mtu3_qmu_stop` poll `QMU_Q_ACTIVE` dengan timeout 1 ms
  dan log "stop qmu failed" — driver mengantisipasi QMU
  bisa tidak berhenti bersih, tapi itu jalur stop, bukan
  error bus.

Dua tafsir atas ketiadaan bit bus-error, dua-duanya konsisten
dengan driver (persis peringatan brutal24 §3.4, kini dengan
isi file penuh):

1. **BRESP tidak masuk logika exception QMU** → tulis error
   diabaikan, byte dihitung dari sisi USB/FIFO, GPD selesai
   normal. Ini tafsir hemat: memeriksa BRESP per burst dan
   mengaitkannya ke queue butuh logika + bit status yang
   tidak terlihat ada; jalur data RX adalah FIFO→AXI posted
   write, hitungan actual tidak bergantung respons bus.
2. **Bus error di luar model desain** — driver/QMU
   mengasumsikan buffer selalu DRAM sah (dma_pool, request
   gadget); BRESP error mungkin mengunci state machine
   tanpa bit exception yang terdokumentasi. Filosofi
   stop-pada-error di atas membuat tafsir ini tidak bisa
   dibuang: QMU yang dikenal tidak pernah skip GPD bermasalah
   sendiri, selalu menunggu software bypass+resume — dan
   DA1 tidak punya kode resume/bypass sama sekali.

Catatan lineage: ini MTU3 (USB3), DA1 MT6833 adalah
MUSB+QMU USB2 (brutal24 §3.1). Register exception MTU3
(`U3D_RQERRIESR0/1`) tidak dipetakan 1:1 ke status DA1
`0x11200C00`; yang dipinjam hanya taksonomi error dan
filosofi stop-nya, bukan nomor bit.

## 3. Interconnect: DECERR menjawab, hang bukan perilaku normal

- TRM Arm CoreLink NIC-400 (primer, §6): transaksi yang
  tidak decode ke tujuan legal **menerima respons DECERR**;
  untuk master AHB-Lite dipetakan ke ERROR. Default slave
  adalah bagian desain interconnect standar Arm, bukan
  opsi eksotis. MT6833 tidak terbukti memakai NIC-400
  persis — ini bukti kelas interconnect Arm, bukan bukti
  silikon MT6833.
- Wilayah paparan brutal24 §3.2 bukan satu jenis:
  BootROM di `0x0` adalah **slave terpetakan** (ROM);
  tulis ke ROM pada slave umumnya dijawab OKAY-discard atau
  SLVERR — dua-duanya menyelesaikan burst, bukan DECERR
  dan bukan hang. Gap `0x20000–0x100000` dan
  `0x120000–0x200000` adalah lubang decode → default slave
  DECERR bila fabric-nya standar. SRAM `0x100000` dan
  cache-share `0x200000` sudah terbukti bisa ditulis QMU
  (descriptor writeback, brutal24 §3.1).
- Decode kasar memperkecil paparan lebih jauh: fabric SoC
  lazimnya decode per jendela besar; sebagian "gap" bisa
  saja jatuh ke jendela slave tetangga dan dijawab
  SLVERR/OKAY-discard. Tidak ada peta decode MT6833 publik
  untuk membuktikan jendela mana — dicatat sebagai arah
  yang menguntungkan discard, bukan klaim.
- Kontra-bukti MediaTek yang nyata: fabric MTK punya
  DEVAPC (TrustZone data protection) — pelanggaran master
  ke slave tak-berizin **dicatat dan di-interrupt ke
  prosesor**, menurut commit driver `mtk-devapc` (mt6779,
  §6). Itu perilaku "transaksi selesai + laporan", bukan
  stall. Sebaliknya, bus-protection power-domain MTK bisa
  membuat DMA stall bila bus domain tertutup (kasus MT6768
  kamera, patch pmdomain Des 2026, §6) — tapi itu isolasi
  domain daya yang sengaja ditutup, bukan lubang decode;
  QMU USB di sesi DA1 jelas domainnya hidup (ia sedang
  memindahkan data). Keadaan DEVAPC untuk master QMU ke
  wilayah ROM/gap pada tahap DA1 tidak diketahui publik;
  bila DEVAPC menolak, responsnya tetap kelas error
  selesai, dan keputusan kembali ke §2 (QMU abaikan vs stop).

**Nilai lapis interconnect: (c1) hang-tanpa-respons <5%.**
Yang tersisa murni reaksi QMU terhadap respons error.

## 4. Datasheet/errata MT6833/MUSB: kosong publik

Sisir run ini (query di §6): tidak ditemukan datasheet
register-level MT6833, errata MUSB/QMU, maupun QMU
Programming Guide yang dirujuk header driver. Yang ada:
datasheet sekunder (USB2.0 OTG, brutal24 §8), patch DTS
MT6833 mainline Nov 2026 (watchdog/serial, tanpa node USB
yang menjawab soal ini), dan lore soal VBUS MUSB/MTU3 yang
tidak menyentuh DMA error. Nol laporan publik "QMU hang
pada alamat tak-terpetakan" dan nol laporan sebaliknya —
ketiadaan dua arah, tidak dipakai sebagai bukti salah satu.

## 5. Nilai akhir hang vs discard

| Cabang | Mekanisme | Penilaian |
|---|---|---|
| (a) discard+done | BRESP error/OKAY-discard diabaikan QMU, actual penuh | ±55–75% |
| (c2) stop senyap | BRESP error menghentikan queue, exception tanpa done, DA1 spin | ±20–40% |
| (b) actual parsial | done dengan actual < chunk | <5% |
| (c1) bus hang | interconnect tanpa default slave | <5% |

Angka adalah penilaian dari bukti kelas (driver + TRM +
DEVAPC), bukan ukur MT6833; rentang sengaja lebar karena
satu fakta penentu (BRESP masuk logika QMU atau tidak)
tidak ada di bahan publik. Dibanding brutal24 yang menolak
memberi angka cabang: kini (c1) bisa dicoret praktis dan
(a) jadi cabang tunggal paling mungkin, tapi (c2) cukup
besar sehingga gerbang **tidak** boleh dinyatakan lolos.
Probabilitas kontrol bersih brutal24 (±15–30%) tidak
digeser run ini — menggesernya butuh donor, bukan tafsir
driver. Diskriminator donor tetap satu pertanyaan brutal24
§3.4, kini lebih tajam: done pada chunk gap = (a);
exception/stop tanpa done = (c2); keduanya bisa dibedakan
dari status register saja tanpa menunggu hang bus.

## 6. Sumber & cakupan (diakses 30 Des 2026)

Moli dicoba dulu sesuai aturan default: fetch
`mtu3_qmu.c` mirror TI kena 503, fetch u-boot blame kosong,
fetch Arm/vlsimentor tidak selesai (persetujuan runtime
timeout — tidak diulang). Fallback baca teks primer via
browser.open/search; URL di bawah verbatim dari hasil tool.

- Driver QMU kernel (dibaca utuh, blob `3d77408e…`):
  https://git.ti.com/cgit/ti-linux-kernel/ti-linux-kernel/tree/drivers/usb/mtu3/mtu3_qmu.c?id=1e942b5bb18e8a9709a5cb5293b15dd54ed79f98
- GPD format (patch asal mtu3, HWO/BPS/IOC/chksum):
  https://lkml.indiana.edu/hypermail/linux/kernel/1608.3/01697.html
- TRM NIC-400, DECERR untuk transaksi tak-terdecode:
  https://developer.arm.com/documentation/ddi0475/g/functional-description/interfaces/slave-interfaces?lang=en
- DEVAPC MTK, violation dicatat + interrupt:
  https://lwn.net/ml/linux-kernel/1601882449.15742.4.camel@mtkswgap22/
- Bus-protection stall DMA (MT6768, kontra-bukti terbatas):
  https://lore.kernel.org/lkml/20261216-mtk-pm-bus-prot-undo-v1-1-fba03880589d@gmail.com/T/
- Prinsip DECERR/default-slave (sekunder, konteks):
  https://www.vlsimentor.com/axi/bresp-rresp-errors

Query sisir tanpa hasil relevan: `MT6833 datasheet errata
USB MUSB QMU`; `MediaTek MUSB QMU GPD bus error`;
`MediaTek USB QMU programming guide`; `MT6833 memory map
BootROM SRAM 0x11200000`; `U3D_RQERRISR QMU error`.

## 7. Pengecualian eksplisit

- MTU3 ≠ MUSB MT6833; taksonomi error dipinjam sebagai
  lineage QMU, bukan identitas register.
- NIC-400 ≠ fabric MT6833 terbukti; DEVAPC mt6779 ≠
  konfigurasi MT6833 tahap DA1.
- Nol errata/datasheet register MT6833 publik ditemukan;
  "tidak ditemukan" = cakupan sisir §6, bukan bukti tidak ada.
- Nol uji perangkat, nol PoC/payload/prosedur. Keputusan
  donor di tangan pemilik, jangan HP satu-satunya/unit brick.

**Vonis akhir brutal25-A: hang bus praktis gugur; discard
+done adalah cabang paling mungkin karena QMU publik tidak
punya jalur bus-error sama sekali, tetapi filosofi
stop-pada-error QMU menjaga cabang stop-tanpa-done tetap
hidup ±20–40%. Satu perilaku HW, kini dengan dua kandidat
mekanisme yang jelas, tetap hanya donor yang memutuskan.**
