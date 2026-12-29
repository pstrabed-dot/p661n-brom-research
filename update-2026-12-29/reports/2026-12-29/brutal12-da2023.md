# Brutal12 — DA pasangan 2023: peta wrap berpindah, signer tak terputus

Offline read-only, 29 Des 2026. HP tidak disentuh, tidak ada
PoC/payload/flash/pesan. Unit brick anonim. Acuan:
`brutal11-gerbang-da1.md` (gerbang g, inventaris §5.1),
`brutal8-da1-wrap.md`, `brutal9-da1-sisa.md` (peta wrap DA1
Nov-2024). Semua hash/offset di bawah dihitung/disassembly
ulang run ini (Capstone) dari berkas lokal. Sisir 99% sudut
ini; pengecualian eksplisit §7.

**VONIS: peta wrap DA1 2024 BERPINDAH ke DA1 2023 hampir
1:1 — boot_to, recv DMA chunk `0xFC00`, cache-clean, stack,
BSS/flag/TTBR, framing, dispatcher semuanya semantik sama,
hanya VA sejumlah fungsi bergeser (tabel §3); nomor chunk
brutal9 dan jendela stack→flag tidak berubah. Perbedaan
pra-auth nyata hanya dua: handler ekstra `0x40010`
(devc_check_rpmb_key_status) di 2023 yang dihapus 2024, dan
penanganan error SHA di boot_to (§2.2) — keduanya tidak
menggeser gerbang wrap. Yang TIDAK berpindah adalah bukti
signer: pasangan 2023 belum terbukti lolos D7 di P661N mana
pun, dan offline tidak bisa diputus apakah kunci penandanya
sama dengan pasangan terbukti Nov-2024 atau generasi sebelum
rotasi (§5). Karena itu pasangan 2023 = kandidat KEDUA,
bukan pengganti utama: nilainya persis satu skenario —
unit bergenerasi signer lebih tua yang menolak DA1 2024 di
D7 (`0x7024`) tetapi menerima DA1 2023. Bila kunci ternyata
sama, 2023 redundan; bila unit lebih baru pasca-rotasi,
2023 ikut gugur. Bila g2023 = 1 tercapai, peluang jalur B
sesudahnya sekelas DA1 2024 (penilaian brutal9 ±5–10%
kontrol bersih tidak digeser laporan ini).**

## 1. Identitas pasangan (hash dihitung ulang)

| Berkas | Byte | sha256 | Code (−sig `0x100`) sha256 | Tail256 sha256 |
|---|---|---|---|---|
| `da1_2023.bin` | 333.560 (`0x516F8`) | `e3b5369360bf6686020b660d4133bcf6d0d9840fcc72443f5ea1e57b53f4129e` | `f94dd69ce7a936e39e1fc7f4eb082ee3476a182244425cf9a49947647aca3647` | `ea63f672cc6894539301095740a1d5c1d488bca455b025452c128315fc56bd2b` |
| `da2_2023.bin` | 417.180 (`0x65D9C`) | `aa6128969bde135ca7745e854cd5fcb63c76d3cf26e42b583bfb0cdbe04dbc18` | `b835e126b0c7e17c0e6e704f47e29caacac1f54eb4e670b96eeac228352cd864` | `c40e50c35c2b6c6979abe674597e8cd9f10a12ce51f0e62cce42166c85f16efd` |
| DA1 2024 (region `MT6833_2.bin` file `0x39DC`, len `0x51A18`) | 334.360 | `df4640211d9212131a7fce484c7eb7a4eccbb3c12444b01889e0e34c9e4749c8` | `134994ed157ee5db7c1c26443e8768ee13eda3920927c15672cdbfd92c6ea27c` | `31b5e50e0c0ce2075bc2fc9f66f1a7715dabbf68aa1cb61714cca82f9de7c49e` |
| DA2 2024 (region file `0x553F4`, len `0x6705C`) | 421.980 | `484627c1494f98398db156f990f79f83817ea41990aa60c3aa9d9552a753fbb0` | `d9556aff71ab7401c2d738b30dfef112d67e9464420d7dfff51e7bb09965f801` | `91243ba682a9552f11973c40a4f3b4e3697ea7b1505f25ff68eaea5d0835e899` |

- Provenans 2023 terverifikasi run ini: `da1_2023.bin` =
  region file `0x39DC` dan `da2_2023.bin` = region file
  `0x550D4` dari kontainer `MT6833_1.bin` 765.552 B sha256
  `3d3b463eba3a01d7e97d674c9c5ba25aeebc0331d0d5e65db2a42e4d9e23ad91`,
  string kontainer `MTK_AllInOne_DA_v3.3001.2023/12/19.14:33_629679`.
  Offset region DA1 sama persis dengan kontainer 2024
  (`MT6833_2.bin` sha256 `fd05df0a…3d02`, DA1 file `0x39DC`,
  DA2 file `0x553F4`). Catatan sumber lokal memasangkan
  `MT6833_1.bin` sebagai pendahulu Transsion dari mirror yang
  sama dengan `MT6833_2.bin` (indeks mirror memasangkan yang
  terakhir ke entri P55 5G) — provenans mirror, bukan bukti
  jalan di perangkat.
- Build string DA1: 2023 `Dec  6 2023` (file `0x3B8BD`,
  `DA build time : %s %s` file `0x3B8A6`, jam `12:42:30`);
  2024 `Nov  4 2024` (file `0x3B989`, jam `11:43:53`).
  String `Transsion` tidak ada di DA1 kedua generasi; ada di
  DA2: 2023 `Transsion Customized. 2023-12-11.` (file
  `0x516B7` + `0x63DD1`), 2024 `Transsion Customized.2025-01-16`
  (file `0x64AE7`, varian sla_get_random/sla_verify
  `0x52202`/`0x522CA`). String `DA SLA Customer Disabled.`
  ada di DA1 keduanya (2023 file `0x3CD95`, 2024 `0x3CEC0`) —
  string cabang log, bukan bukti SLA mati (brutal11 §5.2).
- Kedekatan build: string ≥6 char DA1 2023 = 3.185 unik,
  2024 = 3.206, irisan 3.161. Ini build inkremental satu
  lineage, bukan DA vendor lain. Bentuk D7 sah keduanya:
  len `0x516F8`/`0x51A18` ≤ `0x60000`, sig ekor `0x100`
  (brutal11 §3a).
- crt0 identik kecuali akhir image: literal file
  `0xC4–0xD8` = {`0x200000`, `0x200000`, image-end, stack-top
  `0x271000`, BSS `0x270000`, BSS-end `0x2773D0`}; image-end
  2023 `0x251600` vs 2024 `0x251920` (selisih `0x320` =
  selisih len DA1 `0x320`). SCTLR I-cache `orr #0x1800`
  crt0 `0x20006C–74` sama; ICIALLU tepat 3 situs sama
  persis VA: `0x200200`, `0x20024C`, `0x20040C`.

## 2. boot_to + hash pasangan DA2

### 2.1 Peta yang sama

- Handler `cmd_boot_to` major `0x10008`: 2023 impl
  `0x202348`, 2024 impl `0x20233C` (+`0xC`); wrapper major
  `0x10000` 2023 `0x20231C`, 2024 `0x202310`. Frame sama:
  push {r4–r7,lr}, sub sp `#0x54`; lokal sama persis offset
  ([sp+4] status, [sp+8] len, [sp+0xC] outlen, [sp+0x10]
  header `0x10`, len header di [sp+0x18], hashbuf [sp+0x20]
  ukuran `0x30`).
- Urutan sama: recv header via vtable [ctx] (`0x202376–78`
  2023), len = [sp+0x18] (`0x20237A`), tujuan tetap
  `0x40000000` (`mov.w` `0x20237C`), recv blob
  (`0x202384–86`), nol clamp len/alamat di handler.
  Framing paket 12 B di bawahnya sama (§3) — len efektif
  tetap field payload header kedua, host-controlled 32-bit.
- Hash tertanam: 2023 di file `0x3B688` (VA `0x23B688`),
  isi = `b835e126…d864` = SHA-256 code DA2 2023 saja
  (416.924 B, `0x65C9C`), terverifikasi hitung run ini;
  hash DA2 utuh+sig tidak ada di DA1. Literal pointer hash
  di pool handler `0x2024D0` (2023) vs `0x2024C8` (2024);
  literal error `0xC0070004` di `0x2024D8` vs `0x2024C4`
  (urutan pool beda, nilai sama). Banding byte-per-byte
  sepanjang outlen, literal dimuat ulang tiap iterasi
  (2023 `ldr r2,[pc,#0xEC]` `0x2023E2`; 2024 `0x2023DE`) —
  sifat data-tertimpa brutal9 §1/§6 sama.
- Mismatch ⇒ status `0xC0070004` + memset CPU
  `0x40000000` sepanjang len (2023 `blx 0x200550`
  `0x20241A`; 2024 `0x202416`) — memset ikut membungkus
  seperti brutal8 §1. Cocok ⇒ boot-arg global sama persis
  VA: `0x271020` (magic `0xFE4A4D42`), `0x271158`,
  `0x271310` (field+8 ubfx bit1), `0x2713C0`; jump
  `0x40000000` (2023 `mov.w r3` `0x202498`, blx `0x2024A6`;
  2024 `0x20248E–9C`). Counter log global beda `+8`:
  `0x273DC8` (2023) vs `0x273DC0` (2024).
- SHA wrapper: 2023 `0x237EEC`, 2024 `0x237FA4` (−`0xB8`),
  isi sama: panggil core, tulis outlen `0x20` selalu
  (`0x237EF4–F6`). Core/update ikut −`0xB8`
  (`0x237E70`/`0x2381E8` vs `0x237F28`/`0x2382A0`) —
  sifat alamat 64-bit inti SHA brutal9 §6 tidak berubah
  kelasnya; fixed-point hash tetap mati dua arah.

### 2.2 Satu perbedaan semantik: error SHA

- 2024: SHA return ≠ 0 ⇒ log, status dipaksa `0xC0070004`,
  memset, langsung kirim status — banding hash tidak jalan
  (`cbnz` `0x2023BC`, pool error `0x2024C4`).
- 2023: SHA return ≠ 0 ⇒ log saja (`cbz` `0x2023C8` ke
  banding bila sukses; jalur error `0x2023CA–D6` jatuh ke
  banding yang sama `0x2023DA`). Outlen tetap `0x20` dari
  wrapper, hashbuf di-memset 0 sebelum SHA — jadi error SHA
  berujung banding hashbuf nol/parsial lawan tertanam ⇒
  mismatch ⇒ `0xC0070004` + memset yang sama. Bukan bypass:
  lolos hanya bila hashbuf kebetulan sama persis dengan
  tertanam, yang berarti SHA sebenarnya menghasilkan digest
  benar. Untuk wrap perbedaan ini inert — kontrol aliran
  mendahului SHA di kedua generasi (brutal8 §4/brutal9 §8).

## 3. Recv/stack/cache: peta wrap berpindah

| Komponen | DA1 2023 | DA1 2024 | Geser | Semantik |
|---|---|---|---|---|
| cache-clean ARM | `0x2003A8` | `0x2003A8` | 0 | byte-identik ≥64 B; DCCIMVAC per 64 B |
| memset | `0x200550` | `0x200550` | 0 | identik |
| main/init, panggil registrasi | `0x201880` | `0x201880` | 0 | urutan init sama, dispatcher dipanggil `0x2018B2` |
| registrasi handler | `0x209F58` | `0x20A018` | −`0xC0` | §4 |
| dispatcher major | `0x203200` | `0x2031FC` | +4 | frame push6+sub8+sub`0x80` sama |
| framing paket 12 B | `0x203310` | `0x20330C` | +4 | magic/len-check/`*len=header[8]` sama persis |
| timing wrapper | `0x204C70` | `0x204D30` | −`0xC0` | frame push4 sama, panggil framing `0x204C80`/`0x204D40` |
| transport wrapper | `0x237A38` | `0x237AF0` | −`0xB8` | len>`0xC` DMA, ≤`0xC` PIO byte sama |
| recv DMA | `0x237388` | `0x237440` | −`0xB8` | di bawah |
| setup endpoint | `0x235F30` | `0x235FE8` | −`0xB8` | diff instruksi hanya target branch |
| IRQ-status | `0x235DA8` | `0x235E60` | −`0xB8` | diff hanya target branch; nol timeout |
| status/start/actual/checksum | `0x235F04`/`0x235EF0`/`0x235ED0`/`0x235F10` | `0x235FBC`/`0x235FA8`/`0x235F88`/`0x235FC8` | −`0xB8` | diff hanya target branch |
| PIO byte | `0x237340` | `0x2373F8` | −`0xB8` | identik ≥64 B |
| USB init | `0x2361AC` | `0x236264` | −`0xB8` | identik ≥64 B |
| MMU init/builder | `0x201250`/`0x2010E4` | sama | 0 | peta 0–4 GiB RW brutal8 §2 sama; TTBR tabel `0x273BC0` sama |
| flag MMU sekali | `0x23A0C0` init 1 | `0x23A174` init 1 | −`0xB4` | caller tunggal ram_test `0x233F42`/`0x233FF6`; syarat ram_test pertama sama |
| WDT pet | `0x216364` | `0x216414` | −`0xB0` | caller BL tunggal EMI training `0x22EE40`/`0x22EEF0`, nol pointer; closure recv nol pet |

Recv DMA 2023 terverifikasi instruksi-per-instruksi lawan
2024: status gate `bl 0x235F04; cmp #1; bne PIO`
(`0x23739C–A2`), chunk `sb=min(sisa,0xFC00)`
(`cmp.w r4,#0xFC00` `0x2373AA`, `movhs.w sb,#0xFC00`
`0x2373B8`), setup endpoint (`bl 0x235F30` `0x2373D0`),
**cache-clean `blx 0x2003A8(buf,sb)` sebelum start**
(`0x2373D4–DA`), start (`bl 0x235EF0` `0x2373E2`), poll
flag done, IRQ-status (`bl 0x235DA8` `0x2373F0`), aktual
(`bl 0x235ED0` `0x23740A`), `sisa-=aktual; buf+=aktual`
32-bit membungkus (`0x23740E–10`), nol clamp, nol cek
aktual≤chunk, nol timeout. Literal pool recv memuat global
yang sama persis VA: ctx `0x2735B4` (pool `0x237458`),
flag done `0x277230` (pool `0x237464`), flag `0x277238`
(pool `0x23745C`); status `0x277234` pool `0x235F0C`.
Ctx lain `0x272D70`, deskriptor USB `0x2736B4` (kelas
chunk sama), heap SRAM — tidak ada global kunci yang
bergeser selain counter log + flag MMU di atas.

Stack: rantai frame identik ukuran di kedua generasi —
main push4, dispatcher push6+sub8+sub`0x80`, handler
push5+sub`0x54`, timing push4, framing push8+sub`0x80`,
transport push4, recv push8, setup push12 — di atas stack
top sama `0x270FF0`. Absolut brutal9 §2 (sp recv
≈`0x270E20`, saved LR ≈`0x270E3C`, bersyarat frame
transport runtime yang sama) berpindah apa adanya.

Konsekuensi chunk (0-based, `0xFC00`, dari `0x40000000`):
**nomor chunk brutal9 §3 tidak berubah** — penyeberang
`0xFFFFFFFF`/BootROM #49932, kode+cache-clean+handler+
literal hash-ptr #49964, recv loop+literal pool+hash
const #49968 (hash `0x23B688` dan `0x23B740` sama-sama di
rentang chunk itu), akhir image #49969–70 (image-end beda
`0x320` tetap di rentang sama), BSS+stack+ctx #49971,
ctx/TTBR/flag #49972. Jendela urutan bersih (berhenti
sesudah #49971, sebelum derail flag/ctx #49972), residensi
I-cache loop recv (working set <1 KiB, cache-clean set
sendirian), WDT tanpa pet selama stream, cabang chunk
penyeberang — semua gerbang brutal9 §8 berpindah kelas
dan urutannya. Tidak ada gerbang wrap yang membaik atau
memburuk material di 2023.

## 4. Handler pra-auth: satu ekstra di 2023

Registrasi tanpa cabang kondisional di kedua generasi
(dipanggil init `0x201880`, sesudahnya dispatcher).
2023 mendaftarkan **23** perintah, 2024 **22**. Set cmd
identik kecuali satu:

| Cmd | Handler 2023 | Handler 2024 |
|---|---|---|
| `0xE0000` | 0 (placeholder) | 0 |
| `0x10000` major | `0x20231C` | `0x202310` |
| `0x10008` boot_to | `0x202348` | `0x20233C` |
| `0x10007` | `0x2024FC` | `0x2024F0` |
| `0x1000A` | `0x202750` | `0x202744` |
| `0x10009` | `0x203158` | `0x203154` |
| `0x10011` | `0x202EE0` | `0x202E74` |
| `0x40001`/`0x40004`/`0x4000C`/`0x40005`/`0x40007` | `0x202B54`/`0x202BE8`/`0x202AD8`/`0x202A30`/`0x202A6C` | sama persis |
| `0x20002`/`0x20003`/`0x20004` | `0x202874`/`0x202974`/`0x2029CC` | sama persis |
| `0x1000B` | `0x2026C0` | `0x2026B4` |
| `0x40009` | `0x20A0D0` | `0x20A180` |
| `0x4000A` | `0x202C7C` | sama persis |
| `0xE0002` | `0x202D78` | sama persis |
| `0x4000D` | `0x20A120` | `0x20A1D0` |
| `0x4000B` | `0x202CE8` | sama persis |
| **`0x40010`** | **`0x202E68`** | **tidak ada** |
| `0x80007` | `0x203030` | `0x202FC4` |

Handler ekstra 2023 `0x202E68` teridentifikasi string
pool-nya: `devc_check_rpmb_key_status` (VA string
`0x24F5EB`), log `%s: storage[%d], rpmb_status[0x%x]`
(`0x23CC72`) — query status RPMB via vtable storage
(`blx [0x238ED0+0x10]` `0x202EA2–A6`, argumen tetap
`0x11`/`8` byte). String ini termasuk segelintir string
khusus-2023 (§1). Ia permukaan pra-auth tambahan kelas
baca-status, bukan penulis storage dan bukan primitif
wrap; penghapusannya di 2024 tidak membuka/menutup jalur
B. DA1 kedua generasi tidak punya konsep auth sendiri —
semua handler di atas hidup pra-DA2/SLA begitu g tercapai,
termasuk boot_to.

## 5. Signer generasi: tidak terputus offline

- Mekanisme (brutal11 §3, brutal11-seclib §4): D7 verify
  sig ekor `0x100` lawan kunci internal preloader yang
  dimuat dari getter sec/seccfg (`0x249A80(buf,0x100)`),
  bukan cert/kunci yang dibawa host. Kunci publik unit
  tidak ada di berkas lokal mana pun run ini, jadi
  verifikasi RSA atas sig 2023 vs 2024 tidak bisa
  dijalankan offline. Tail256 kedua DA1 berbeda
  (`ea63f672…` vs `31b5e50e…`) — wajib berbeda karena code
  berbeda, tidak membuktikan kunci berbeda.
- Uji negatif run ini: modulus 256 B di auth file lokal
  `tecno.auth` (2256 B, blok kunci berulang di file
  `0x2B8`/`0x4C4`/`0x6D0`, eksponen `0x10001`) **tidak**
  memverifikasi sig DA1 2023 maupun 2024 (4 kombinasi
  endian modulus/sig × e∈{65537,3}: hasil RSA tanpa
  struktur padding PKCS dan tanpa digest code). Kunci
  tool-auth ≠ kunci signer DA; auth file bukan oracle
  signer untuk pasangan mana pun. Keduanya gagal sama —
  tidak membedakan generasi.
- Bukti tidak langsung condong satu lineage: kontainer/
  offset region sama, global/layout sama, string irisan
  3.161/3.185, mirror yang sama memasangkan keduanya
  sebagai pendahulu/penerus untuk keluarga perangkat yang
  sama, DA2 sama-sama `Transsion Customized` beda tanggal.
  Itu bukti lineage build, **bukan** bukti kunci sama —
  rotasi signer di dalam lineage yang sama persis pola
  analog MT6789 brutal11 §6 (DA lama `0x7024`, DA baru
  lolos stage). Titik rotasi, bila ada, tidak teramati.
- Tiga keadaan yang mungkin, tidak terputus offline:
  (a) kunci sama Dec-2023→Nov-2024 ⇒ g2023 = g2024 di unit
  mana pun sekelas itu, 2023 redundan; (b) rotasi di antara
  keduanya ⇒ tepat satu yang lolos tergantung generasi
  preloader/seccfg unit; (c) rotasi sesudah Nov-2024 ⇒
  keduanya gugur di unit lebih baru (brutal11 S3/S7).
  DA2 SLA tanggal beda (2023-12-11 vs 2025-01-16) hanya
  relevan sesudah boot_to; untuk jalur B DA2 tidak perlu
  dikirim sama sekali.

## 6. Vonis kandidat: utama tetap 2024, 2023 kedua bersyarat

1. **Utama: pasangan terbukti Nov-2024** (`MT6833_2.bin`
   `fd05df0a…`, DA1 `df464021…`). Satu-satunya yang
   terbukti jalan di P661N; peta wrap brutal8/9 adalah
   petanya; g=1 bersyarat penuh di preloader sekelas acuan
   (brutal11 S1). Tidak ada alasan offline menggantinya
   dengan 2023 yang belum terbukti di perangkat mana pun
   dalam ledger.
2. **Kedua: pasangan 2023** (`MT6833_1.bin` `3d3b463e…`,
   DA1 `e3b53693…`, DA2 code hash `b835e126…`). Nilai
   tunggalnya skenario (b) arah tua: bukti D7 `0x7024`
   dengan DA1 2024 teridentifikasi hash (brutal11 S7)
   membuka kemungkinan unit bergenerasi signer lebih tua,
   dan saat itu 2023 adalah satu-satunya kandidat
   Transsion lebih tua di tangan — dengan peta wrap yang
   sudah terpetakan penuh di laporan ini (§2–3), jadi
   tidak ada biaya pemetaan ulang. Tanpa bukti `0x7024`
   itu, menguji 2023 lebih dulu hanya membakar satu
   sesi/boot oracle (gagal = assert hang, brutal11 §7)
   untuk informasi yang lebih murah didapat dari tahap
   gagal Phoenix yang sudah ada.
3. Bila bukti Phoenix mencapai DA2/SLA/flash: g2024 = 1
   terbukti, 2023 tidak relevan. Bila `0x7024` tanpa
   identitas DA: belum memvonis siapa pun (brutal11 §7) —
   identitas/hash DA yang dipakai adalah data penentu
   sebelum kandidat kedua dinaikkan.
4. Sesudah g tercapai, kedua generasi setara untuk jalur
   B: gerbang sisa (decode DRAM ≥3 GiB, DMA BootROM/gap,
   chunk penyeberang, I-cache, WDT, isi dinamis chunk
   #49972) identik kelasnya; handler ekstra `0x40010` dan
   beda error-SHA 2023 tidak mengubahnya. Probabilitas
   kontrol bersih/unbrick tidak digeser laporan ini.

## 7. Pengecualian eksplisit (99%)

- Generasi signer/seccfg/tipe sec unit brick tidak
  diketahui; kunci publik unit tidak tersedia offline,
  uji auth-file negatif §5 hanya menutup satu kandidat
  kunci yang salah, bukan membuktikan apa pun soal kunci
  sebenarnya. Keadaan (a)/(b)/(c) §5 tidak terputus.
- Pasangan 2023 belum terbukti jalan di P661N mana pun;
  provenansnya mirror publik (catatan sumber lokal),
  bukan dump perangkat. Build unit lain bisa menggeser
  offset preloader; offset DA1 di sini persis untuk dua
  berkas yang di-hash §1 saja.
- Isi handler selain boot_to/registrasi/ekstra `0x40010`
  tidak diaudit ulang baris-per-baris; kesamaan handler
  lain dinilai dari VA/registrasi + string, bukan diff
  penuh tiap handler. Closure recv diaudit fungsi-per-
  fungsi; caller via vtable runtime bisa terlewat scan
  BL linear (sama seperti brutal9 §9).
- Geometri/associativity L1I, keadaan MMU/D-cache/VBAR/
  WDT warisan preloader, decode DRAM, perilaku DMA
  BootROM/gap/chunk penyeberang: donor-only, sama persis
  pengecualian brutal8 §7/brutal9 §9 — berpindah ke 2023
  tanpa perubahan.
- Nol eksekusi perangkat. Laporan ini memetakan kandidat
  kedua; ia tidak menaikkan g unit, tidak mengubah urutan
  nilai bukti Phoenix brutal11 §7, dan tidak memberi
  prosedur uji — keputusan oracle tetap di tangan user
  sesudah bukti tahap yang sudah ada dibaca.
