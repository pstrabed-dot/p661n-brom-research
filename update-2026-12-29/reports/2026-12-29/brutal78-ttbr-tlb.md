# Brutal78 — TTBR/TLB/MMU DA1 rezim B (E15, E9 terkait) — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
langkah eksekusi/flash/kirim/beli/login. Bahan: brutal72
E9–E15 (daftar event 0,85, konvensi K1), brutal8 §2,
brutal9 §3, brutal24 §5.2, brutal27 §6, brutal73 §1.
Verifikasi ulang run ini ke binary lokal: DA
`MT6833_2.bin` sha256 `fd05df0a…3d02`, DA1 file
`0x39DC` VA `0x200000` len `0x51A18` (sha256 DA1
`df464021…c8`), preloader acuan sha256 `44a9722d…17d9`.
Metode: disassembly Capstone fungsi MMU/cache/crt0/
ram_test, sapu encoding CP15 + caller BL/BLX seluruh
DA1, sapu literal, aritmetika chunk `0xFC00`. Fakta =
offset run ini; inferensi arsitektur Arm ditandai.
Ini audit mekanisme, bukan panel: tidak ada titik
digeser.

## Vonis

**E15 tertutup sebagai event mandiri di rezim B.**
Tabel halaman identitas 4 entri blok 1 GiB di BSS
`0x273BC0–0x273BDF` hanya tertimpa chunk 49972 —
tujuh chunk sesudah titik fetch kontrol rezim B
(chunk 49965, brutal24 §5.2) dan sesudah stack
(49971). Register TTBR/TTBCR/PRRR/NMRR/SCTLR tidak
berada di memori dan tidak disentuh traversal;
yang bisa tertimpa hanya isi tabel di memori, dan
itu pun hanya bila stream lanjut melewati kontrol
— yaitu cabang kegagalan E14, bukan massa
probabilitas baru. TLB basi dari rezim sebelum
ram_test dibersihkan `TLBIALL` dua kali di builder
sebelum MMU dinyalakan; sesudah ram_test peta
tidak diubah handler mana pun (remap jendela
ram_test ber-range hanya entri1–3, selalu diakhiri
TLBIALL sama; `S=Z=0` identitas penuh), jadi entri
TLB "basi" identik dengan entri segar. Sisa E15 yang nyata hanyalah
konsekuensi E14 (tabel tertimpa + TLB miss blok
baru sesudahnya) — menghargainya terpisah dari
E14 adalah dobel. **E9 menyusut tertutup
kondisional**: I-cache mati + `ICIALLU` (fakta
kode), blok VA kode ber-atribut Device-nGnRnE
sehingga salinan instruksi basi tidak cacheable
di L2 (inferensi arsitektur), branch predictor
yang tetap nyala tidak bisa mengeksekusi byte lama
secara committed; sisa silikon nonstandar adalah
E18, bukan E9 mandiri. **Pengaruh ke 0,85/p(QMU)/
S_b: nol geser. ΔU eksak 0,00pp; U tetap
0,6176377227799%, B tetap 0,14025.**

## 1. Peta identitas: builder, tabel, deskriptor (fakta)

Urutan rezim B, ram_test pertama lolos validasi
(flag `.data` `0x23A174` init 1, literal xref
tunggal `0x234148`): cache-off `0x2001B0` arg 3
dipanggil `0x233FF2`, MMU init `0x201250`
`0x233FF6`, enable `0x201290` `0x233FFA`, flag
dinolkan `0x234000`. Caller tunggal ketiganya di
sapu BL/BLX run ini; ram_test kedua tidak
mengulang urutan ini (flag sudah 0).

- **Setup register** `0x2010A4` (caller tunggal
  `0x201256`): SCTLR dibaca helper `0x200158`,
  bit28/29 dibersihkan `0x2010AA` (`bic
  #0x30000000`), bit0 M dibersihkan `0x2010AE`,
  ditulis helper `0x200160` @`0x2010B2` (caller
  tunggal helper itu). Lalu `TTBCR` (`c2,c0,2`)
  `0x2010B8` = literal `0x2010D4` = `0xB0003000`;
  `PRRR/MAIR0` (`c10,c2,0`) `0x2010BE` = literal
  `0x2010D8` = `0xEEAA4400`; `NMRR/MAIR1`
  (`c10,c2,1`) `0x2010C4` = literal `0x2010DC` =
  `0xFF000004`; `MCRR p15,0,r3,r2,c2` `0x2010CC`
  dengan r3 = literal `0x2010E0` = `0x273BC0`,
  r2 = 0 → TTBR0 64-bit = `0x273BC0`. Helper
  TTBR0-pendek `0x200178` dan DACR `0x200180`
  nol caller — jalur LPAE ini satu-satunya penulis
  TTBR di DA1.
- **Decode TTBCR** (inferensi arsitektur dari nilai
  fakta): EAE=1 (LPAE), T0SZ=0 (wilayah TTBR0 =
  seluruh 4 GiB, TTBR1 warisan tidak terpakai),
  SH0=11 (walk inner-shareable), IRGN0/ORGN0=00
  (walk non-cacheable — isi tabel di SRAM terbaca
  walker apa adanya, tanpa isu koherensi cache;
  D-cache pun sudah mati sebelum init).
- **Builder** `0x2010E4`, dua panggilan dari init:
  map VA `0x0` ukuran `0x40000000` attr 0
  (`0x20125A–64`), map VA `0x40000000` ukuran
  `0xC0000000` attr `0x1C` (`0x201268–78`).
  Panggilan ketiga `0x201286` lewat wrapper
  `0x201280` (attr tetap `0x1C`) hanya dipanggil
  loop pattern ram_test `0x23408A` untuk remap
  jendela VA `0x40000000` bila basis jendela beda
  dari cache `[0x23A1D0]` (init image
  `0x40000000`); ram_test `S=Z=0` rezim B yang
  dikunci ledger tidak remap (brutal27 §5,
  terkonfirmasi nilai init run ini). Builder
  menulis deskriptor 64-bit `strd [ip]` `0x2011FA`
  ke `0x273BC0 + (VA>>30)*8` (base literal
  `0x201248`, satu dari hanya dua literal
  `0x273BC0` di seluruh DA1; satunya `0x2010E0`
  untuk TTBR) — tepat 4 entri, `0x273BC0–0x273BDF`,
  di dalam BSS `0x270000–0x2773D0` yang dinolkan
  crt0 (`0x2000A0–B4`, literal `0x2000D4/D8`), dan
  keempatnya ditimpa builder. Penulis tabel satu-
  satunya adalah builder ini; di luar init ia hanya
  jalan lagi lewat wrapper remap ram_test di atas,
  yang hanya mengubah entri1–3 (VA ≥1 GiB), tidak
  pernah entri0.
- **Deskriptor** (fakta konstruksi `0x201190–
  0x2011FA`): low = PA | `0x401` (`movw r0,#0x401`
  `0x2011CE`) | atribut tabel; high = PA-high |
  atribut tabel. `0x401` = valid + AF=1, bit1=0
  (blok, bukan tabel), AP[7:6]=00 (RW EL1),
  SH[9:8]=00, nG=0. PXN/UXN (bit53/54) = 0 untuk
  kedua map (high atribut 0; `orrne #0x400000`
  `0x2011D4` hanya bila attr bit24, tidak di sini).
  Indeks MemAttr: attr 0 → tidak memuat tabel
  atribut, low atribut 0 → indeks 0; attr `0x1C`
  → entri tabel atribut `0x24F7A0+0xC0` low
  `0x1C` high 0 → indeks 7. Dengan MAIR di atas
  (decode arsitektur): **blok0 VA 0–1 GiB =
  Device-nGnRnE (MAIR0 byte0 `0x00`), blok1–3
  VA 1–4 GiB = Normal WB RA/WA (MAIR1 byte3
  `0xFF`)**, keduanya RW+exec EL1, AF sudah 1
  sehingga tidak ada AF-fault maupun kebutuhan
  update deskriptor oleh walker.
- Konsekuensi partisi: fetch eksekusi DA1 sendiri
  (SRAM `0x200000`, blok0 Device) sesudah ram_test
  adalah premis rezim B yang berjalan normal di
  dispatcher; bila silikon memfaultkan fetch
  Device, sesi mati di ram_test itu juga — milik
  p(sesi), bukan event traversal E15. Audit ini
  tidak mengklaim perilaku fetch-Device MT6833
  terukur; yang fakta hanya deskriptornya.

## 2. SCTLR rezim B: bit yang diputuskan, bit warisan

Sapu CP15 run ini: situs SCTLR nyata hanya di
wilayah ARM `0x200000–0x200430` (crt0, helper
`0x200158/160`, cache-off `0x2001B0`, cache-on
`0x20020C` nol caller). Nilai akhir adalah warisan
preloader/BootROM yang dimodifikasi persis:

| Bit | Keadaan rezim B | Bukti |
|---|---|---|
| M (0) | 1 | dibersihkan `0x2010AE`, diset enable `0x201296` (`orr #1`) lalu tail ARM `0x2012AC: b 0x200160` |
| C (2) | 0 | cache-off `bic #4` `0x2001D4–D8` bila sebelumnya nyala; cache-on nol caller |
| Z (11) branch-predict | 1 | crt0 `orr #0x1800` `0x200070`; cache-off hanya membersihkan bit12, bukan bit11 |
| I (12) | 0 | crt0 menyalakan, cache-off `bic #0x1000` `0x2001F4–F8` + `ICIALLU` `0x200200` |
| 28/29 | 0 | `bic #0x30000000` `0x2010AA` |
| lain (A, V, EE, TE, WXN, SA, …) | warisan, tidak disentuh DA1 | nol situs tulis lain; isi warisan tidak ada di binary DA1/preloader yang dibedah (sapu preloader tidak menemukan penulis SCTLR/TTBR nyata — encoding kandidat di `0x201462/48A` adalah data) |

Catatan fakta: enable tidak diikuti ISB/DSB di
jalur `0x201290→0x200160→bx lr`. Sinkronisasi
konteks sesudah tulis SCTLR.M karena itu
bergantung pada cabang-cabang berikutnya
(return ram_test, pattern, dispatcher, boot_to
kemudian) — inferensi bahwa rezim pasti berlaku
saat traversal, bukan ukur. Ini tidak membuka
massa E15 baru: kegagalan sinkronisasi akan
tampak sebagai sesi ram_test/dispatcher tidak
normal, milik p(sesi).

## 3. TLB: basi dari mana, dan kenapa tidak menentukan

- **Basi pra-ram_test tertutup.** Builder sesudah
  menulis deskriptor memanggil helper `0x200188`
  @`0x201200` (`mcr p15,0,r0,c8,c7,0` = TLBIALL,
  r0=0) lalu `dsb sy` `0x201204`, `isb sy`
  `0x201208` — dua kali, sekali per panggilan map,
  keduanya sebelum SCTLR.M diset. Entri TLB warisan
  preloader/BootROM (bila MMU sebelumnya nyala
  dengan peta lain) terinvalidasi di core ini
  sebelum peta identitas berlaku. Caller tunggal
  helper TLBI adalah builder; nol TLBI di closure
  recv/dispatcher.
- **Basi pasca-init tidak ada isinya.** Sesudah
  ram_test, peta tidak diubah handler mana pun
  (penulis tabel tunggal builder, caller luar-init
  tunggal loop ram_test, §1), dan setiap remap
  ram_test pun diakhiri TLBIALL+DSB+ISB yang sama
  di builder. Entri TLB lama karena itu = entri
  baru; untuk `S=Z=0` itu identitas blok 1 GiB di
  keempat entri. Bila ram_test ber-range sempat
  remap, entri1–3 menunjuk jendela DRAM terakhir
  — keadaan sesi pilihan host yang diketahui dari
  range-nya, bukan basi: fetch/stack/flag blok0
  tetap identitas Device, yang berubah hanya
  translasi VA ≥1 GiB (maintenance buf traversal
  dan akses DRAM sesudah K1), kelas E11/partisi
  sesi, bukan E15. Tidak ada ASID/nG yang
  membedakan (nG=0, TTBR high=0).
- **Residensi selama traversal** (inferensi):
  CPU terus mengakses blok0 (fetch recv/setup/
  cache-clean, stack `0x270E20`-kelas, flag
  `0x277230`, ctx/deskriptor, MMIO USB
  `0x11200C00` — semua <1 GiB), dan DCCIMVAC per
  chunk menyentuh VA buf yang menyeberangi
  blok1→2→3→0. Blok0 karena itu hampir pasti
  resident saat wrap; blok1–3 pernah tersentuh
  translasi maintenance, residensinya saat K1
  tidak diputuskan offline (kebijakan eviksi HW).
  Selama tabel utuh, miss sekalipun berjalan ke
  deskriptor yang benar menurut tabel saat itu —
  residensi tidak menentukan apa pun sebelum
  chunk 49972.
- **Batas**: TLBIALL `c8,c7,0` adalah invalidasi
  lokal core ini, bukan inner-shareable variant.
  Core lain yang berjalan dengan TLB warisan tidak
  terbukti ada di sesi DA1 (dispatcher satu utas);
  klaim sebaliknya kelas E18.

## 4. Traversal menimpa apa, urutan persis

Aritmetika chunk `0xFC00` dari buf `0x40000000`
(run ini, cocok brutal9 §3/brutal24 §3.2):

| Chunk | Wilayah | Relevansi MMU |
|---|---|---|
| 49964 | `0x1F5000–0x204C00` | kode crt0/cache-clean/helper SCTLR/TTBR tertimpa di memori — register state sudah terpasang, nol eksekusi ulang helper di closure recv |
| 49965 | `0x204C00–0x214800` | setup chunk ini memanggil cache-clean tertimpa = titik fetch kontrol rezim B; tabel/stack/flag masih utuh |
| 49968 | `0x234000–0x243C00` | recv/literal pool tertimpa (E12, hanya bila eksekusi kembali ke loop) |
| 49971 | `0x263400–0x273000` | BSS awal + stack aktif (E13) |
| 49972 | `0x273000–0x282C00` | ctx `0x2735B4`, deskriptor `0x2736B4`, **tabel TTBR `0x273BC0` @offset `0xBC0`**, flag `0x277230` @offset `0x4230` (E14) |

Jadi traversal sebelum kontrol tidak menyentuh
tabel maupun state MMU; kode penyiap MMU tertimpa
49964 tidak mengubah register yang sudah terpasang.
DMA QMU menulis alamat fisik dan tidak lewat MMU
CPU (brutal8 §2, nol bukti SMMU) — peta identitas
tidak menolong/menghalangi traversal, hanya
menentukan fetch/data/maintenance CPU tidak
memfault translasi di VA mana pun 0–4 GiB (E11
sisa external-abort maintenance, bukan translasi).

Bila stream lanjut ke 49972 (kegagalan berhenti =
E14): tabel dan flag tertimpa dalam chunk yang
sama, flag di offset lebih besar; urutan tulis
QMU di dalam chunk tidak diputuskan offline.
Loop yang masih hidup mengakses hanya blok0
(§3), yang translasinya resident — walker tidak
membaca tabel tertimpa sampai TLB miss/eviksi
atau akses blok baru/exception. Itulah satu-
satunya mekanisme E15 yang tersisa, dan ia
mensyaratkan E14 lebih dulu. Di bawah K1
brutal72 (stream berhenti/diversi sebelum 49972)
tabel utuh dan E15 nol secara konstruksi; di
bawah K0 ia milik S_b — partisi konvensi, bukan
probabilitas tambahan di kedua sisi.

## 5. E9 terkait: fetch segar rezim B

- L1I: mati permanen (SCTLR.I=0, cache-on nol
  caller) + `ICIALLU` saat cache-off — tertutup
  fakta kode (brutal24 §5.2 terkonfirmasi ulang).
- L2/prefetch: blok0 Device-nGnRnE (§1) berarti
  wilayah kode tidak cacheable menurut atribut
  peta sendiri; salinan instruksi basi di L2
  karena itu tidak punya mekanisme arsitektur
  untuk bertahan, diperkuat DCCIMVAC per chunk
  atas wilayah kode sebelum DMA chunk 49964
  (brutal24 §5.2). Label: prinsip arsitektur Arm,
  bukan ukur MT6833 — prefetch spekulatif yang
  mengisi L2 dari memori Device atau DMA yang
  tidak menginvalidasi L2 adalah perilaku
  silikon nonstandar, kelas E18.
- Branch predictor SCTLR.Z=1 tetap nyala (§2):
  prediksi basi hanya menyebabkan salah-prediksi
  dan flush; target fetch tetap dibaca dari
  memori sesudah DMA. Bukan mekanisme eksekusi
  committed byte lama. BTB tidak perlu
  diinvalidasi untuk kebenaran, hanya performa.
- Vonis E9: tertutup sebagai event mandiri;
  sisa formal pindah E18. Tidak ada diskriminator
  donor baru yang dibutuhkan selain yang sudah
  ada (fetch pertama kode lama vs baru = bukti
  silikon nonstandar, bukan massa E9 terpisah).

## 6. Vonis event & pengaruh ke faktor

| Event | Status sesudah audit ini | Alasan ringkas |
|---|---|---|
| E15 TTBR/TLB tak koheren sesudah kontrol | **tertutup mandiri rezim B**; sisa = konsekuensi E14 | tabel `0x273BC0–0x273BDF` 4×blok1GiB identitas (builder `0x2010E4`, TTBR MCRR `0x2010CC`), tertimpa hanya chunk 49972 sesudah titik kontrol 49965; register CP15 tidak di memori; TLBIALL+DSB+ISB builder `0x201200–208` membersihkan basi pra-init; sesudah ram_test peta tak diubah handler (remap entri1–3 selalu TLBIALL) sehingga basi pasca-init identik segar; miss hanya menentukan bila tabel sudah tertimpa (E14) + blok baru/exception |
| E9 fetch tidak segar rezim B | **tertutup kondisional**, sisa E18 | I-cache mati + ICIALLU fakta; blok0 Device-nGnRnE tidak cacheable (MAIR0 byte0 `0x00`, deskriptor `0x401`); Z=1 hanya mispredict; L2/prefetch nonstandar = E18 |
| E11/E12/E13/E14 | tidak berubah | E11 sisa external-abort maintenance; E12 kondisional kembali-ke-loop; E13/E14 urutan chunk terkonfirmasi, E15 kini dinyatakan anak E14 bukan saudara probabilitasnya |

- **0,85**: tidak digeser. E15/E9 tidak pernah
  dihargai terpisah di dalam 0,85 (residu gabungan
  brutal72); menutupnya menghapus alasan
  menurunkan 0,85 dan menghapus satu dobel
  potensial (E15 di atas E14), bukan menaikkan
  titik. Plateau floor `[0,844309, 0,878082)`
  tetap bukan titik tetap.
- **p(QMU)**: tidak berubah; penerimaan tulis
  chunk 49972 tetap penentu donor kelas E4/E14.
- **S_b**: tidak berubah di bawah K1; akses blok
  baru sesudah K1 berjalan ke tabel utuh bila
  stream berhenti sebelum 49972 (identitas penuh
  untuk ram_test `S=Z=0`; entri1–3 jendela remap
  bila ram_test ber-range, §3).
- **ΔU eksak 0,00pp; U = 0,6176377227799%,
  B = 0,14025 (tetap).**

## 7. Pengecualian eksplisit

- Decode TTBCR/MAIR/deskriptor dan perilaku
  TLBIALL/Device-fetch adalah arsitektur Arm umum
  diterapkan ke nilai fakta binary; tidak diukur
  di silikon MT6833. Fetch dari blok0 Device
  khususnya hanya dibuktikan tidak langsung oleh
  desain sesi ram_test→dispatcher.
- Nilai SCTLR/TTBR warisan preloader/BootROM dan
  keadaan core lain tidak ada di bahan offline;
  yang diputuskan hanya bit yang ditulis DA1 dan
  invalidasi lokal core DA1.
- Residensi/eviksi TLB blok1–3 dan urutan tulis
  QMU di dalam chunk 49972 tidak diputuskan;
  keduanya hanya menentukan di cabang E14.
- Semua offset milik build acuan `fd05df0a…`;
  build unit bisa beda (0,90).
- Nol uji perangkat; diskriminator donor tetap
  tahap chunk saat derail (49965 kontrol vs 49972
  tabel/flag) dan fault translasi sesudah kontrol
  sebagai interpretasi keadaan, keputusan di tangan
  panel/user, jangan unit brick/HP satu-satunya.

**Vonis akhir brutal78: E15 tertutup sebagai event
mandiri di rezim B dan E9 tertutup kondisional
menyusut ke E18. Peta MMU DA1 adalah identitas
LPAE 4 entri blok 1 GiB di tabel BSS
`0x273BC0–0x273BDF` (TTBR0 MCRR `0x2010CC`,
TTBCR `0xB0003000`, MAIR0 `0xEEAA4400`, MAIR1
`0xFF000004`, deskriptor low PA|`0x401` RW+exec
AF=1; blok0 Device-nGnRnE, blok1–3 Normal WB),
dibangun builder `0x2010E4` sesudah cache-off dan
sebelum SCTLR.M=1, dengan TLBIALL+DSB+ISB
`0x201200–208` yang membersihkan TLB basi
pra-ram_test; sesudah ram_test peta tidak diubah
handler mana pun (remap jendela ram_test ber-range
hanya entri1–3 dan selalu diakhiri TLBIALL yang
sama; `S=Z=0` identitas penuh) sehingga TLB basi
pasca-init identik dengan segar.
Traversal tidak menyentuh register CP15 dan hanya
menimpa isi tabel pada chunk 49972 — tujuh chunk
sesudah titik fetch kontrol 49965 dan bersamaan
flag/ctx/deskriptor — sehingga ketidakkoherenan
TTBR/TLB hanya hidup sebagai konsekuensi stream
lanjut E14 plus TLB miss blok baru, bukan massa
terpisah; menghargainya sendiri adalah dobel.
SCTLR rezim B terputuskan M=1, C=0, I=0, Z=1,
bit28/29=0 di atas warisan tak terukur, dan fetch
segar ditopang I-cache mati + ICIALLU + blok kode
Device yang tidak cacheable, dengan branch
predictor basi hanya berakibat mispredict. Sisa
silikon nonstandar, core lain, dan eviksi TLB di
cabang E14 adalah E18/formal. Pengaruh ke
0,85/p(QMU)/S_b nol geser; ΔU eksak 0,00pp, U
tetap 0,6176377227799%, B tetap 0,14025. Keyakinan
tinggi pada konstruksi tabel/urutan chunk/caller;
keyakinan sedang pada decode arsitektur yang
diterapkan ke silikon MT6833.**
