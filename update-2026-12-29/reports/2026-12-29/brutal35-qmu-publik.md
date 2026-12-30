# Brutal35 — QMU/MUSB/MTU3 alamat tak terpetakan: bukti publik baru (30 Des 2026)

Offline read-only, HP tidak disentuh, tanpa PoC/payload/prosedur
eksekusi, anonim tanpa token/login privat. Acuan: brutal24-wrap-gerbang
§3 (gerbang QMU RX ±32 chunk ke BootROM/gap `0x0–0x200000`, DA1 hanya
keluar lewat bit done, nol timeout) dan brutal25-qmu-decerr (discard+done
55–75%, stop senyap 20–40%, parsial <5%, bus hang <5%, berdasar driver
`mtu3_qmu.c` + NIC-400 + DEVAPC). Run ini TIDAK mengulang `mtu3_qmu.c`;
sumber baru: datasheet register-level QMU USB2, PSPG Mentor MUSB,
driver musb upstream MediaTek, CLDMA, AHB/NIC-400 early-write-response,
source drop MT6833/mainline, errata/log publik.

**VONIS: penilaian brutal25 BERGERAK TURUN untuk discard. Bukti baru
dua arah dan saling menekan. (1) Datasheet MT7623N bab USB2.0/QMU —
base `0x11200000` dan offset QISAR `0xC00`/QIMR `0xC04` persis DA1
MT6833 — membuktikan di level register QMU USB2 (bukan cuma driver
MTU3) taksonomi error hanya ZLP/HDR/LEN/GPD-checksum + EP-MAC, nol bit
bus-error, dan error selain ZLP menghentikan HW. (2) Tetapi satu lapis
di bawah QMU, DMA Mentor MUSB yang sama bloknya punya bit BUSERR dan
PSPG-nya eksplisit: bus error di AHB = transfer DMA dihentikan seketika
+ interrupt, tanpa peduli INTEN. Jadi "QMU tidak punya jalur bus-error"
tidak lagi berarti "tulis error diabaikan sampai done"; bisa juga
berarti "DMA di bawahnya berhenti dan QMU tidak punya bit untuk
melaporkannya" = stop senyap. Penilaian baru (bukan ukur): discard+done
±40–60%; stop senyap tanpa done ±35–55%; done+actual parsial <5%;
interconnect tanpa respons <5%. Rentang tumpang tindih = praktis
imbang, condong discard tipis hanya karena tulis ke ROM/coarse-decode
bisa dijawab OKAY-discard dan early-write-response fabric bisa menelan
DECERR. Gerbang tetap donor-only; angka kontrol bersih brutal24
(±15–30%) tidak digeser run ini.**

## 1. Temuan primer baru: datasheet MT7623N, QMU USB2 register-level

Sumber: MT7623N Public Datasheet for Development Board v1.1
(2019-09-18, rilis Banana Pi BPI-R2), bab 12 USB2.0, hlm. 556–~665,
diambil utuh via Moli run ini (PDF 1305 hlm., 17 MB) dan diekstrak
lokal. Ini dokumen MediaTek register-level untuk IP USB2.0+QMU yang
sama kelasnya dengan DA1, bukan MTU3 USB3.

Fakta yang terbaca langsung (hlm. datasheet):

- Tabel fitur 12-1 (hlm. 556): USB2.0 OTG, "Generic Host QMU /
  Generic Dev QMU", 4 Tx + 4 Rx USBQ, 8 DMA channel, CPU slave
  interface AHB, **DMA master interface "AHB Busy Free Asynchronous
  Design"**, **Base Address `32'h11200000`**. Base ini identik dengan
  blok USB DA1 MT6833 brutal24 §3.1 (`0x11200000`, status `0x11200C00`,
  mask `0x11200C04`). QMU di sini master AHB, bukan AXI langsung —
  framing BRESP brutal25 perlu diterjemahkan ke HRESP AHB (§4).
- §12.5 USBQMU: QCR0 offset `0x800`, RQCSR0 `0x810` (bit15 RXQ_ACTIVE,
  bit2 STOP, bit1 RESUME, bit0 START), RQSAR0 `0x814`, TQCSR0 `0xA00`,
  USBGCSR `0xB00` (QUE_EN_RXn/TXn: 1 = queue dikontrol QMU, 0 = DMA
  channel boleh dipakai software langsung), QISAR `0xC00`, QIMR `0xC04`
  (reset `0x1E03FFFF`), IOCDISR `0xC30`, QMU_HWVER `0xC40`
  (reset `0x00002402` di MT7623), TQEMIR `0xC60` dst. Rentang
  `0xC60–0xCC4` yang di DA1 disentuh handler brutal24 §3.3 adalah
  persis wilayah empty/error-indication mask register di datasheet ini.
- QISAR `0xC00` (hlm. 615–616): bit0–7 T0–T7Q_DONE_INT, bit8–15
  R0–R7Q_DONE_INT, bit16 TxQ_EMPTY, bit17 RxQ_EMPTY, bit24
  RxBEQ_ERR_INT, **bit25 RxQ_ERR_INT, bit26 RxEP_ERR_INT, bit27
  TxQ_ERR_INT, bit28 TxEP_ERR_INT**, semua W1C. Deskripsi verbatim
  maknanya: RxQ_ERR_INT/TxQ_ERR_INT "set when the RxQ/TxQ detects
  errors **and stops its operation**", alasan di Error Indication
  Register; RxEP/TxEP_ERR_INT = error paket USB di MAC, "HW Queue may
  need to be stopped and restarted". Ini memetakan handler DA1
  brutal24 §3.3 persis: bit done DA1 {0,1,2,3,8,9,10,11} = T0–T3 +
  R0–R3 done; bit25 yang brutal24 baca sebagai flag disconnect adalah,
  pada peta QISAR ini, RxQ_ERR_INT; bit27–31 mencakup TxQ_ERR_INT dan
  TxEP_ERR_INT. Tafsir ulang ini tidak mengubah akibat software
  (bukan done → spin lagi), tapi mengubah label diskriminator donor:
  bit25 menyala pada chunk gap = RxQ error-stop, bukan disconnect.
- RQEIR `0xC90` (§12.5.29): per RX queue hanya empat jenis error —
  `RnQ_ZLP_ERR` (bit31–24), `RnQ_HDR_ERR` (wimax only), `RnQ_LEN_ERR`,
  `RnQ_GPD_CSERR`. TQEIR (§12.5.37): LEN_ERR + GPD_CSERR. REPEIR
  `0xCA0`/TEPEIR `0xCC0`: `RnEP_ERR`/`TnEP_ERR` = "USB MAC related
  error which may require SW to stop the corresponding queue".
  **Nol bit bus/AXI/AHB/HRESP error di seluruh §12.5** (sapu teks bab
  12 run ini: `bus error`/`DECERR`/`SLVERR`/`BRESP`/`exception` = 0
  kemunculan di wilayah QMU; satu-satunya "Bus error" di bab ini ada
  di DMA_CNTL, §2 di bawah).
- Catatan ZLP di RQEIR, verbatim maknanya: "ZLP_ERR will not cause HW
  to stop, **unlike all the other errors**." Filosofi stop-pada-error
  brutal25 yang tadinya inferensi dari komentar driver MTU3 kini
  tertulis di datasheet QMU USB2 sendiri.

Nilai §1: ketiadaan jalur bus-error naik kelas dari "driver MTU3 tidak
menampakkannya" menjadi "register QMU USB2 se-base/se-offset dengan
DA1 memang tidak punya bit-nya". Itu menguatkan dua tafsir brutal25
sekaligus dan tidak memilih di antara keduanya — persis karena lapis
di bawahnya (§2) ternyata punya jalur bus-error sendiri.

## 2. Kontra-bukti primer: DMA Mentor di bawah QMU menghentikan transfer pada bus error

Blok yang sama di datasheet MT7623N masih memuat DMA channel Mentor
klasik di samping QMU:

- §12.4.48 DMA_CNTL_0 offset `0x204`: bit13 DMAABORT, bit12 DMAREQUEST,
  bit11 DMACHEN, bit10:9 BURST_MODE, **bit8 BUSERR "Bus error"**,
  bit7:4 ENDPNT, bit3 INTEN, bit2 DMAMODE, bit1 DMADIR, bit0 DMAEN.
  DMA_ADDR_0 `0x208` alamat DMA 32-bit. USBGCSR QUE_EN (§1) menentukan
  apakah queue/DMA dikontrol QMU atau software langsung — QMU duduk
  di atas DMA channel ini, bukan menggantikan bus master-nya secara
  terbukti.
- PSPG MUSBMHDRC Mentor Graphics (PSPG-40161.03-FC, 25 Mei 2007,
  176 hlm., diambil via Moli run ini) §17.3 "Bus Errors", verbatim:
  "If a bus error occurs while the DMA controller is accessing memory
  on the AHB, the DMA controller will **immediately terminate the DMA
  transfer and interrupt the processor** with the Bus Error (D8) bit
  of the CNTL register set." Interrupt itu tidak dipengaruhi INTEN
  (CNTL.D3). Bit D8 = BUSERR yang sama dengan §12.4.48 di atas;
  AHB_HRESPM[1:0] adalah input respons master-nya.
- Driver upstream yang memakai DMA ini: `musbhsdma.c` (Mentor HSDMA)
  dan abstraksi `musb_dma.h` mengenal status
  `MUSB_DMA_STATUS_BUS_ABORT` ("transaction(s) aborted due to dma or
  memory bus error") terpisah dari CORE_ABORT. Jadi di lineage MUSB,
  bus error adalah kejadian kelas-satu yang menghentikan channel,
  bukan kejadian yang diabaikan diam-diam.

Konsekuensi untuk gerbang: tulis QMU RX ke gap yang dijawab HRESP
ERROR (default slave AHB / DECERR terpetakan, §4) secara desain
menghentikan DMA channel di tengah chunk. Agar cabang discard+done
tetap terjadi, QMU harus memperlakukan terminasi DMA itu sebagai
penyelesaian GPD: membersihkan HWO, menulis actual = chunk penuh,
menyalakan done — padahal byte tidak pernah mendarat dan FIFO RX
tidak terkuras normal. Tidak ada dokumen publik yang menyatakan QMU
melakukan itu; yang terdokumentasi justru kebalikannya di dua lapis
(QMU: error = stop kecuali ZLP; HSDMA: bus error = terminate +
interrupt). Cabang stop senyap kini punya mekanisme konkret berlapis:
HRESP ERROR → HSDMA terminate + BUSERR → QMU menunggu penyelesaian
yang tidak datang / mengangkat RxQ_ERR/EP_ERR tanpa done → handler
DA1 menelan bit non-done (bit25/26/27/28) lalu spin, nol resume,
WDT mati (brutal24 §3.3, brutal17).

Yang menahan §2 agar tidak membalik vonis sepenuhnya: (a) belum
terbukti QMU MT6833 memakai DMA_CNTL Mentor yang sama persis —
"AHB Busy Free" bisa berarti master QMU sendiri yang melewati CNTL;
QUE_EN hanya membuktikan pembagian kontrol, bukan jalur data.
(b) MT7623 adalah SoC kelas MT2701 (2015), QMU_HWVER `0x2402`;
revisi QMU MT6833 (2020, Dimensity 700) tidak diketahui publik dan
bisa berbeda. (c) Sebagian paparan bukan gap: BootROM adalah slave
terpetakan dan decode kasar fabric bisa menjawab OKAY-discard tanpa
HRESP ERROR sama sekali (brutal25 §3) — untuk chunk-chunk itu discard
tetap jalan bahkan bila §2 benar penuh. Gerbang ditentukan chunk gap
pertama yang benar-benar kena ERROR, bukan rata-rata 32 chunk.

## 3. Driver/source drop MT6833–MT6853–MT6789: tidak ada QMU error handling publik

- Upstream MediaTek MUSB (`drivers/usb/musb/mediatek.c`, Min Guo,
  patch Jan 2019, masuk kernel 2020): quirk W1C interrupt status,
  private data-toggle, **no dedicated DMA interrupt line**; DMA-nya
  Mentor HSDMA (`USB_INVENTRA_DMA`, perubahan `musbhsdma.c` di seri
  yang sama), **bukan QMU**. Jadi driver musb publik MediaTek tidak
  pernah mengemudikan QMU; QMU hanya dipakai driver vendor/downstream
  dan firmware seperti DA1. Ketiadaan handler bus-error di upstream
  musb bukan bukti soal QMU.
- Source drop MT6833 publik ada (kernel Xiaomi camellia/camellian
  Redmi Note 10 5G / POCO M3 Pro 5G, fork komunitas aktif s.d. Des
  2026), tapi sisir run ini tidak menemukan file/driver usb20-QMU
  atau penanganan error QMU yang terindeks publik dari drop itu;
  query `usb20_qmu`/`musb_qmu`/`RQEIR`/`RxQ_ERR_INT` tidak menghasilkan
  kode vendor. Dicatat sebagai cakupan sisir, bukan bukti file tidak
  ada di dalam drop.
- Mainline MT6833 baru mulai Nov 2026 (DTS Xiaomi Redmi Note 13 5G
  "gold", seri Rui Cao): CPU/GIC/WDT/UART saja, "pin, clock and power
  domain controllers, PMIC wrapper, UFS and USB are to follow".
  MT6789 mainline baru pwrap/SPI Nov 2026. Nol node USB MT6833/
  MT6853/MT6789 mainline yang menjawab soal ini, konsisten brutal25 §4.
- Errata/datasheet register MT6833/MT6853/MT6789, QMU Programming
  Guide, dan log publik "QMU hang/error pada alamat tak terpetakan":
  tidak ditemukan run ini (query §6). Ketiadaan dua arah, tidak dipakai
  sebagai bukti cabang mana pun. Bulletin keamanan MediaTek Des 2026
  yang menyebut MT6833/MT6853/MT6789 adalah CVE modem/preloader,
  bukan errata USB/QMU.

## 4. Interconnect AHB: DECERR→ERROR, kecuali early write response menelannya

Karena master QMU/HSDMA adalah AHB (§1–2), pertanyaan interconnect
yang tepat bukan BRESP tapi HRESP:

- TRM Arm CoreLink NIC-400 (DDI0475): transaksi yang tidak decode ke
  tujuan legal menerima DECERR; **untuk master AHB-Lite, DECERR
  dipetakan ke AHB-Lite ERROR** — dengan syarat eksplisit: pemetaan
  itu berlaku bila early write response tidak dikonfigurasi, atau
  EWR+INCR-promotion dengan transaksi non-cacheable, atau burst AHB
  tidak dipecah. Kebalikannya yang penting: fabric yang mengaktifkan
  early write response dapat menjawab OKAY ke master AHB sebelum
  respons AXI akhir diketahui, sehingga DECERR tidak pernah sampai
  sebagai HRESP ERROR ke HSDMA — tulis gap menjadi discard senyap di
  level fabric dan DMA selesai normal. Konfigurasi fabric MT6833
  (NIC-400 atau bukan, EWR nyala atau tidak, cacheable atau tidak
  untuk master USB) tidak ada di bahan publik.
- Prinsip AHB umum (sekunder): default slave menjawab alamat tak
  terpetakan dengan ERROR dua siklus, master tidak hang; tanpa default
  slave master menggantung. Ini mempertahankan (c1) bus-hang <5%
  brutal25, kini di terminologi AHB yang benar untuk IP ini.
- DEVAPC/bus-protection MediaTek: tidak ada temuan baru spesifik
  MT6833/MT6853/MT6789 run ini; posisi brutal25 §3 (violation =
  transaksi selesai + interrupt ke prosesor; stall hanya isolasi
  power-domain yang sengaja ditutup) tidak berubah dan tidak diulang
  sebagai temuan baru.

## 5. Lineage pembanding: CLDMA dan filosofi queue MediaTek

- CLDMA modem MediaTek (driver t9xx, seri patch Des 2026): GPD/HWO
  sekeluarga QMU; konfirmasi tim HW di mailing list — DMA engine
  **halts when it reports QUEUE_ERROR and fetches no more
  descriptors**; illegal-memory check CLDMA hanya menandai pointer
  GPD/BD/data nol (dimatikan driver lewat UL/SO_DUMMY). Ini bukan
  bukti QMU, tapi lineage desain queue MediaTek yang sama: error
  queue = halt + tunggu software, dan pemeriksaan alamat ilegal
  yang ada pun sempit (nol saja), bukan validasi wilayah.
- Mailing list mtu3 Des 2026 (MT6983 VBUS, teardown, completion
  callback) tidak menyentuh bus-error QMU; tidak ada commit/patch
  publik soal QMU alamat tak terpetakan yang ditemukan.

## 6. Nilai akhir: cabang bergerak, gerbang tidak tertutup

| Cabang | Brutal25 | Brutal35 | Penggerak |
|---|---|---|---|
| (a) discard+done, actual penuh | 55–75% | **±40–60%** | Turun: HSDMA terminate-on-bus-error (§2) adalah mekanisme konkret melawan done bersih; tertahan oleh OKAY-discard ROM/coarse-decode + kemungkinan EWR fabric (§4) + kemungkinan QMU melewati CNTL |
| (c2) stop senyap tanpa done | 20–40% | **±35–55%** | Naik: dua lapis terdokumentasi stop/terminate (§1–2), QMU tanpa bit bus-error untuk melaporkannya, handler DA1 menelan bit25–28 |
| (b) done + actual parsial | <5% | <5% | Tetap: tidak ada preseden actual parsial di datasheet/driver mana pun |
| (c1) interconnect tanpa respons | <5% | <5% | Tetap: default slave AHB/NIC-400 menjawab ERROR |

Angka penilaian dari bukti kelas, bukan ukur MT6833; rentang (a) dan
(c2) sengaja tumpang tindih karena satu fakta penentu — apakah QMU
MT6833 mengemudikan HSDMA CNTL yang terminate-on-BUSERR, dan apakah
fabric-nya menelan DECERR lewat early write response — tidak ada di
bahan publik. Yang berubah nyata dari brutal25 bukan cuma angka:
mekanisme (c2) kini spesifik dan bisa didiskriminasi donor lebih
tajam. Pada chunk gap: done bit8–11 menyala = (a); bit25 RxQ_ERR_INT
dan/atau bit26 RxEP_ERR_INT menyala tanpa done = (c2) via jalur
error QMU; tidak ada bit baru sama sekali sesudah chunk gap =
(c2) senyap murni (DMA terminate tanpa laporan QMU) atau (c1).
Membaca QISAR `0x11200C00` + RQEIR `0x11200C90` + DMA_CNTL BUSERR
(bit8, offset `0x204` per datasheet MT7623) pada donor membedakan
ketiganya — keputusan dan eksekusi tetap di tangan user, jangan
unit brick/HP satu-satunya.

Fakta primer vs lineage, dipisah tegas:
- **Primer (dokumen IP-nya sendiri):** MT7623N datasheet bab 12
  (base/offset QISAR/QIMR/RQEIR, taksonomi error QMU, ZLP-exception,
  DMA_CNTL BUSERR, QUE_EN, AHB master); PSPG MUSBMHDRC §17.3
  (terminate + interrupt pada bus error AHB); TRM NIC-400
  (DECERR→AHB ERROR bersyarat EWR); patch upstream mediatek musb
  (HSDMA bukan QMU); DTS mainline MT6833 Nov 2026 (USB belum ada).
- **Lineage/inferensi (bukan MT6833):** MT7623 QMU rev `0x2402` =
  QMU MT6833; QMU mengemudikan CNTL Mentor yang sama; fabric MT6833
  = NIC-400 dengan/tanpa EWR; CLDMA halt = perilaku QMU; ROM/gap
  dijawab OKAY-discard oleh decode kasar.
- **Kosong publik:** datasheet/errata register MT6833/MT6853/MT6789,
  QMU Programming Guide, driver vendor usb20-QMU terindeks, log
  QMU bus-error/hang, konfigurasi DEVAPC/EWR MT6833 tahap DA1.

## 7. Sumber & cakupan (diakses 30 Des 2026)

Moli dipakai dulu: PDF MT7623N (17 MB, 1305 hlm.) dan PSPG
MUSBMHDRC (1,7 MB, 176 hlm.) diambil utuh via `moli fetch` dan
diekstrak lokal; fetch halaman Arm NIC-400 via Moli tidak selesai
(persetujuan runtime timeout, tidak diulang) — isi NIC-400 di §4
dari cuplikan hasil browser.search atas URL TRM yang sama.
Sisanya browser.search publik, anonim, tanpa login.

- MT7623N datasheet (bab 12 USB2.0/QMU, hlm. 556–665):
  https://cdn.hackaday.io/files/1598986841076032/MT7623N_Public_Datasheet_for_Development_Board_v1.1.pdf
  cermin unduhan yang sama:
  https://download.banana-pi.dev/d/ca025d76afd448aabc63/files/?p=%2FDocuments%2FBPI-R2%2FMT7623N_Public_Datasheet_for_Development_Board_v1.1.pdf&dl=1
- PSPG MUSBMHDRC Mentor (§17.3 Bus Errors, DMA_ERR D8):
  https://github.com/hartmannathan/lupyuen.github.io/raw/91d3406df91f1440b7ed54582944aa760a01fa2f/images/Musbmhdrc.pdf
- Upstream musb MediaTek (HSDMA, quirk W1C, no DMA IRQ line):
  https://lore.kernel.org/linux-usb/1547516626-5084-5-git-send-email-min.guo@mediatek.com/raw
- musb_dma.h BUS_ABORT (abstraksi DMA MUSB):
  https://gitlab.manjaro.org/tsys/linux-pinebook-pro/-/blame/31d141e3a666269a3b6fcccddb0351caf7454240/drivers/usb/musb/musb_dma.h
- TRM NIC-400 slave interfaces (DECERR→AHB ERROR, syarat EWR):
  https://developer.arm.com/documentation/ddi0475/g/functional-description/interfaces/slave-interfaces?lang=en
- CLDMA QUEUE_ERROR halt (konfirmasi tim HW, mailing list):
  http://lists.infradead.org/pipermail/linux-mediatek/2026-December/118970.html
- Mainline MT6833 DTS v2 (USB menyusul, belum ada):
  https://lore.kernel.org/lkml/20261117-mt6833-base-v2-0-058a0685c40c@udp0.com/T/
- Source drop MT6833 Xiaomi camellia (ada, QMU tidak terindeks):
  https://github.com/PallzNtDv/kernel_xiaomi_mt6833
- AHB default slave/HRESP (sekunder, prinsip):
  https://www.vlsimentor.com/ahb/default-slave

Query sisir tanpa hasil relevan: `MT6833 MT6853 MT6789 kernel source
musb QMU usb20`; `usb20_qmu musb_qmu MediaTek`; `RQEIR RxQ_ERR_INT`;
`QMU 11200000 MediaTek USB`; `mtu3 bus error AXI error BRESP`;
`mtk-devapc MT6833 MT6853 MT6789`; `MediaTek bus timeout infracfg`;
`qmu error dmesg MediaTek USB gadget RXQ TXQ`.

## 8. Pengecualian eksplisit

- MT7623 ≠ MT6833: base/offset/taksonomi dipinjam sebagai lineage IP
  QMU USB2 yang sama, revisi QMU MT6833 tidak diketahui.
- PSPG Mentor 2007 ≠ integrasi MediaTek: BUSERR/terminate adalah
  perilaku DMA Mentor; apakah QMU MT6833 melewati atau mengemudikan
  CNTL itu tidak terbukti publik.
- NIC-400 ≠ fabric MT6833 terbukti; EWR/DEVAPC tahap DA1 tidak
  diketahui. CLDMA ≠ QMU.
- "Tidak ditemukan" = cakupan sisir §7, bukan bukti tidak ada.
- Nol uji perangkat, nol PoC/payload/prosedur. Satu perilaku HW
  tetap hanya donor yang memutuskan.

**Vonis akhir brutal35: bukti publik baru menggerakkan gerbang dari
"condong discard" menjadi imbang. Datasheet QMU USB2 se-base dengan
DA1 membuktikan QMU tidak punya bit bus-error dan error selain ZLP
menghentikan HW; PSPG Mentor membuktikan DMA di bawahnya menghentikan
transfer seketika pada bus error AHB. Discard+done turun ke ±40–60%,
stop senyap naik ke ±35–55%. Yang menyelamatkan discard tinggal
jawaban OKAY-discard fabric/ROM, early write response, atau QMU yang
melewati DMA Mentor — tiga-tiganya tidak terbukti di MT6833.**
