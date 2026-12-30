# Brutal76 — Peta slave/domain traversal gap 0x0–0x3FFFFFFF (E5/E7/E8 brutal72) — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
langkah eksekusi/flash/kirim/beli/login. Bahan dibaca
asli: brutal72 (E5/E7/E8), brutal73 (DEVAPC/abort),
brutal74 (carveout + koreksi timing DEVAPC),
brutal75 (EMI MPU), brutal24 §3 (peta chunk),
brutal25 §3 (DECERR/decode kasar), brutal7-sisa §2
(mblock/heap). Verifikasi run ini: sapu literal
aligned kedua binary acuan (DA1 `fd05df0a…`, file
`0x39DC` VA `0x200000` len `0x51A18`; preloader
`44a9722d…`, VA = file + `0x1FFF10`). Ini audit
peta, bukan panel: tidak ada titik digeser.

## Vonis

**Jendela traversal yang relevan hanya
`0x0–0x282C00`; seluruh MMIO/USB/DEVAPC berada
≥0x10000000, yaitu ≥4120 chunk `0xFC00` sesudah
titik derail/kontrol — tidak pernah dicapai stream
yang masih koheren.** Karena itu **E5 tertutup
sebagai "tulis gap menyentuh register periferal
tetangga" dalam bentuk langsungnya**: satu-satunya
slave di jendela relevan menurut literal/mblock
adalah BootROM (`0x0`), SRAM `0x100000+0x20000`,
dan cache-share `0x200000+0x80000`; sisanya gap
tanpa slave. Sisa E5 hanya aliasing decode-kasar
(gap memantul ke slave lain) — formal, tanpa bukti
binary, kelas E18. **E7 terbuka menyempit**: heap
tertutup (brutal72), penghuni `0x110000–0x120000`
di atas heap dan decode gap kedua
`0x120000–0x200000` tetap tak terpetakan. **E8
terbuka-formal, menyusut lagi**: DEVAPC tahap DA
adalah default reset/BootROM (init pasca-handshake
tidak tercapai, brutal74 §2), dan di bawah default
itu QMU terbukti menulis deskriptor BSS
`0x2736B4` di jendela cache-share yang sama dengan
kode `0x200000` — izin QMU→slave itu empiris, bukan
inferensi konfigurasi; sisa formal hanya firewall
subregion di dalam jendela yang sama. **Pengaruh
ke 0,85/p(QMU): nol geser. ΔU eksak 0,00pp; U
tetap 0,6176377227799%, B tetap 0,14025.**

## 1. Peta slave dari literal (fakta run ini)

Sapu literal 4-byte-aligned bernilai page-aligned
`0x10000000–0x13FFFFFF`, dikelompokkan per 1 MiB:

| Wilayah | DA1 | Preloader | Contoh nilai |
|---|---|---|---|
| `0x10000000` infra | n=19 | n=33 | `0x10003000/5000/6000/7000/C000`, `0x10018000`, `0x10024000–29000` |
| `0x10200000` infra/EMI/DEVAPC | n=23 | n=34 | `0x10210000`, `0x10219000`, `0x10226000` (EMI MPU, pool DA1 `0x233694`), `0x10234000–36000`, `0x10244000/46000`; preloader juga `0x10207000` (DEVAPC) |
| `0x11000000` peri | n=4 | n=13 | `0x11002000/3000`, `0x11015000/17000`, preloader `0x11020000` (DEVAPC) |
| `0x11200000` USB/QMU | pool eksplisit | n=3 page + kata register | DA1 pool `0x235E4C=0x11200800`, `0x235F4C=0x11200C00`, `0x235E50–5C=0x11200C08/0C/98/A8` (total 87 kata di jendela `0x11200000–0x1120FFFF`) |
| `0x11C00000–0x11F00000` peri | n=23 gabungan | n=23 gabungan | `0x11C10000`, `0x11D00000–22000`, `0x11E01000/2000`, `0x11F00000` |
| `0x13000000+` | n=9 | n=4 | `0x13008000`, `0x13E00000` (DA1) |

Fakta yang mengikat: **nol literal MMIO di bawah
`0x10000000`** di kedua binary selain wilayah SRAM/
kode itu sendiri; granularitas base infra adalah
4 KiB (`0x10003000` vs `0x10005000`), jadi decode
MMIO MT6833 menurut binary ini halus, bukan
jendela kasar multi-MiB. Base DEVAPC lengkap dari
brutal73 §3: `0x10207000/0x10274000/0x10275000/
0x11020000`, APC_CON `0x10030F00…0x10044F00` —
semuanya ≥`0x10000000`.

Wilayah rendah menurut tabel mblock preloader
`0x267EB0` (brutal74 §1, brutal7-sisa §2): `sram
0x100000+0x20000`, `cache share 0x200000+0x80000`,
lalu DRAM mulai `0x40000000`. BootROM di `0x0`
(ukuran persis tak terpetakan; brutal24/25).
Tidak ada entri mblock/literal slave lain di
`0x0–0x3FFFFFFF` selain MMIO ≥`0x10000000` di
atas. Literal rendah DA1 yang berulang hanya
konstanta ukuran (`0x10000` n=17, `0x50000`,
`0xFF000` — pola ukuran/batas, bukan base slave)
plus `0x101000` (heap) dan `0x200000` (kode).

## 2. Aritmetika jendela traversal (fakta)

Chunk `0xFC00` (brutal24 §3.2): paparan gap/ROM
chunk 49932–49963 (`0x0–0x1F5000`), kode mulai
49964 (`0x200000` @off `0xB000`), derail/flag/
deskriptor/TTBR di 49972 (`0x273000–0x282C00`).
Sesudah `0x282C00` stream tidak lagi koheren:
ctx `0x2735B4`, deskriptor `0x2736B4`, TTBR
`0x273BC0`, flag `0x277230` sudah tertimpa
(brutal72 E14) — kontrol bersih K1 atau derail
terjadi di sini, bukan ribuan chunk kemudian.

Jarak dari `0x282C00`: ke MMIO pertama
`0x10000000` = 4120 chunk lagi; ke DEVAPC
`0x10207000` ≈ 4153 chunk; ke USB `0x11200000`
≈ 4413 chunk; ke DRAM `0x40000000` ≈ 16604 chunk.
Angka-angka itu di luar jendela koheren dengan
margin tiga orde. **Inferensi yang sah**: efek
samping periferal lewat alamat langsung
`0x10000000+` bukan mekanisme E5 yang hidup;
yang hidup hanya (a) respons slave rendah itu
sendiri (ROM/SRAM/cache-share — milik p(QMU)/E7/
E8), dan (b) aliasing.

## 3. E5: aliasing adalah satu-satunya sisa

- **Bentuk langsung tertutup** (§1–2): tidak ada
  register clock/power/USB di `0x0–0x282C00`
  menurut literal kedua binary, dan stream koheren
  tidak mencapai `0x10000000+`.
- **Aliasing decode-kasar tetap formal-terbuka**:
  bila fabric men-decode gap `0x20000–0x100000`
  atau `0x120000–0x200000` dengan bit alamat
  terpotong, tulis gap bisa mendarat di slave
  tetangga (mirror SRAM/ROM, atau — jauh lebih
  tidak masuk akal mengingat granularitas 4 KiB
  §1 — jendela MMIO). Bukti binary melawan, bukan
  menutup: mblock menyatakan SRAM tepat
  `0x20000`/`0x80000` dan gap sebagai bukan-SRAM
  (brutal7-sisa §2b: "gap ternyata alias SRAM
  bertentangan tabel mblock"); nol literal mirror
  (mis. base SRAM kedua) di kedua binary. Mirror
  ROM pun jinak (discard/SLVERR, brutal25 §3);
  mirror SRAM mengubah E5 menjadi korupsi SRAM —
  itu E7, jangan dihargai dua kali.
- Diskriminator donor tetap brutal72: done chunk
  gap tercapai tapi sesi mati sebelum chunk kode
  ⇒ kandidat alias/efek-samping; lanjut sampai
  49964 ⇒ cabang ini gugur untuk unit itu.
  Interpretasi keadaan, bukan prosedur.

## 4. E7: penghuni SRAM dan gap kedua

- `0x100000–0x101000`: bawah heap, tak terpetakan
  penghuninya di bahan ini.
- `0x101000–0x110000`: heap arena DA1 (literal
  `0x2097AC/0x204B44–48`, brutal7-sisa §2);
  closure recv nol malloc ⇒ tertimpa jinak
  (brutal24 §3.2, brutal72 E7) — **tertutup**.
- `0x110000–0x120000`: sisa bank sram di atas
  heap. Nol literal DA1/preloader yang menunjuk
  penghuni aktif di sini pada tahap DA (stack DA1
  `0x270FF0` di cache-share, brutal27 §1; stack/
  heap preloader tidak dirujuk sesudah jump DA
  noreturn, brutal74 §2). **Terbuka menyempit**:
  penghuni pasif (sisa preloader/BootROM) tidak
  bisa meng-crash apa pun bila tertimpa; yang
  belum tertutup hanya kemungkinan struktur hidup
  tak bernama — kelas E18, tanpa bukti ke arah itu.
- Gap `0x120000–0x200000` (896 KiB, chunk
  49949-ekor s.d. 49963): tanpa slave menurut
  mblock; decode-nya (DECERR default-slave vs
  alias) adalah premis p(QMU) itu sendiri
  (brutal25 §3), bukan massa E7 kedua. E7 yang
  tersisa murni soal penghuni SRAM, bukan gap.

## 5. E8 + DEVAPC default tahap DA

Urutan yang sudah terkoreksi (brutal74 §2,
brutal75 §2): `platform_init` pra-handshake
menolkan region EMI MPU; DEVAPC init `0x208178`
baru di `0x22B270` pasca-handshake dan tidak
tercapai dalam sesi DA (jump DA noreturn di dalam
`bldr_handshake 0x22B216`); DA1 nol sentuh DEVAPC
(brutal73 §3). Jadi keadaan DEVAPC tahap DA =
**default reset/BootROM, nilai tak diketahui
offline** — bukan konfigurasi preloader, dan
bukan pula terbukti "semua terbuka".

Namun default itu terikat empiris oleh operasi
normal sesi DA itu sendiri (fakta mekanisme,
brutal24 §3.1): QMU membaca GPD dan menulis
writeback status ke deskriptor `0x2736B4` di
cache-share `0x200000+0x80000` pada setiap chunk,
di bawah DEVAPC-default yang sama. Kode DA1
`0x200000` berada di jendela slave yang sama.
Maka:

- Izin master-QMU → slave cache-share: **terbukti
  empiris** (bukan inferensi granularitas lagi).
- Yang belum terbukti: tidak adanya firewall
  subregion di dalam jendela `0x80000` itu yang
  membedakan subwilayah kode dari BSS/deskriptor
  untuk master QMU. Preloader tidak memprogramnya
  (init DEVAPC tak tercapai; DOM_REMAP SRAMROM
  brutal73 §3 juga pasca-handshake), jadi
  subregion semacam itu harus warisan
  reset/BootROM — mungkin secara formal, tanpa
  bukti binary ke arah itu, dan BootROM sendiri
  menaruh preloader/DA di jendela yang sama.
- E8 karena itu **terbuka-formal, massa menyusut
  lebih jauh dari brutal73**: penolakan tulis kode
  menuntut proteksi subregion warisan yang tidak
  diprogram siapa pun di rantai boot yang terbedah.
- Catatan simetri: argumen empiris yang sama tidak
  berlaku untuk bank sram `0x100000` (QMU tidak
  terbukti menulis ke sana dalam operasi normal;
  heap diakses CPU) — penerimaan tulis chunk
  49948–49949 ke bank itu adalah sisa formal E7/
  p(QMU)-tetangga, bukan E8.

## 6. Vonis event & pengaruh ke faktor

| Event | Status sesudah audit ini | Alasan ringkas |
|---|---|---|
| E5 efek samping tulis gap/ROM | **tertutup bentuk langsung; sisa alias formal (E18)** | slave jendela koheren `0x0–0x282C00` hanya BootROM/SRAM/cache-share (mblock `0x267EB0`); MMIO/USB/DEVAPC ≥`0x10000000` berjarak ≥4120 chunk sesudah derail; granularitas literal MMIO 4 KiB melawan decode kasar; mirror SRAM = E7, jangan dobel |
| E7 korupsi penghuni SRAM/gap kedua | **terbuka menyempit** | heap `0x101000–0x110000` tertutup jinak; `0x110000–0x120000` penghuni tak terpetakan tapi tanpa rujukan hidup tahap DA; decode gap `0x120000–0x200000` milik p(QMU), bukan massa E7 |
| E8 tulis DMA kode SRAM ditolak | **terbuka-formal, menyusut** | QMU→cache-share terbukti empiris via writeback deskriptor `0x2736B4` di bawah DEVAPC-default; kode satu jendela `0x200000+0x80000`; sisa: firewall subregion warisan reset/BootROM yang tak diprogram rantai boot terbedah |
| DEVAPC tahap DA | **default reset/BootROM, nilai tak diketahui** | init `0x208178` pasca-handshake `0x22B270` tak tercapai (brutal74); DA1 nol sentuh (brutal73); terikat empiris hanya untuk QMU→cache-share/DRAM |
| E18 | terbuka, menyempit | sisa: aliasing fabric, penghuni `0x110000–0x120000`, subregion SRAMROM warisan, nilai default DEVAPC |

- **0,85**: tidak digeser. Menutup bentuk langsung
  E5 dan menyusutkan E7/E8 menghapus alasan
  menurunkan 0,85 (arah sama brutal73–75), tapi
  massa ketiganya tidak pernah dihargai terpisah
  dan sisa formal/E18 tanpa denominator offline.
  Plateau floor `[0,844309, 0,878082)` tetap bukan
  titik tetap (brutal72 §5).
- **p(QMU)**: tidak berubah. Done+actual chunk
  gap/ROM tetap penentu donor; audit ini hanya
  menunjukkan tidak ada slave periferal di jendela
  itu yang bisa memberi efek samping di luar
  respons error-selesai yang sudah dihargai.
- **S_b**: tidak berubah.
- **ΔU eksak 0,00pp; U = 0,6176377227799%,
  B = 0,14025 (tetap).**

## 7. Pengecualian eksplisit

- Sapu literal tidak membuktikan ketiadaan slave
  yang tidak pernah dirujuk kedua binary; klaimnya
  "nol literal/mblock slave di jendela koheren
  selain ROM/SRAM/cache-share", bukan peta silikon
  MT6833 resmi. Ukuran BootROM persis tak
  terpetakan.
- Aliasing fabric, nilai default DEVAPC, dan
  firewall subregion SRAMROM tidak terukur offline;
  ketiganya sisa formal/E18, bukan vonis.
- Aritmetika chunk memakai `0xFC00` dan urutan
  brutal24 §3.2 build acuan `fd05df0a…`; build unit
  bisa beda (0,90).
- Nol uji perangkat; diskriminator donor adalah
  interpretasi keadaan (tahap chunk saat derail vs
  49948/49964/49972), keputusan di tangan
  panel/user, jangan unit brick/HP satu-satunya.

**Vonis akhir brutal76: peta slave traversal gap
tertutup untuk jendela yang relevan. Literal kedua
binary acuan menaruh seluruh MMIO di
`0x10000000+` (infra `0x10003000…`, EMI/DEVAPC
`0x10207000/0x10226000/0x10274000`, USB/QMU pool
DA1 `0x235E4C=0x11200800` dan `0x235F4C=
0x11200C00`) dengan granularitas base 4 KiB,
sedangkan mblock `0x267EB0` hanya memberi slave
rendah BootROM `0x0`, sram `0x100000+0x20000`,
cache-share `0x200000+0x80000` sebelum DRAM
`0x40000000`. Stream koheren berakhir di derail/
kontrol `0x282C00` (chunk 49972); MMIO terdekat
berjarak 4120 chunk lagi, USB 4413 chunk — tidak
dicapai. E5 karena itu tertutup dalam bentuk
"tulis gap menyentuh register periferal tetangga",
tersisa aliasing decode-kasar formal tanpa bukti
binary (mirror SRAM pun masuk E7, bukan massa
kedua). E7 terbuka menyempit: heap
`0x101000–0x110000` jinak tertutup, penghuni
`0x110000–0x120000` tak terpetakan tanpa rujukan
hidup tahap DA, decode gap kedua milik p(QMU).
E8 terbuka-formal menyusut: DEVAPC tahap DA adalah
default reset/BootROM (init `0x208178`
pasca-handshake tak tercapai, DA1 nol sentuh),
dan di bawah default itu QMU terbukti menulis
deskriptor `0x2736B4` di jendela cache-share yang
sama dengan kode `0x200000`; penolakan tulis kode
menuntut firewall subregion warisan yang tidak
diprogram rantai boot terbedah. Pengaruh ke
0,85/p(QMU)/S_b nol geser; ΔU eksak 0,00pp, U
tetap 0,6176377227799%, B tetap 0,14025.
Keyakinan tinggi pada peta literal/aritmetika
jendela (sapu run ini + mblock); keyakinan sedang
pada ketiadaan aliasing/subregion (ketiadaan bukti
binary, bukan ukur silikon).**
