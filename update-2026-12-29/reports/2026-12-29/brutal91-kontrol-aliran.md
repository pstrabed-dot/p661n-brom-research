# Brutal91 sudut B — Rantai kontrol aliran sesudah primitif EP0 + DA1 wrap garpu-b (30 Des 2026)

Offline murni, read-only, audit pertahanan. HP tidak disentuh,
tanpa PoC/payload/urutan eksekusi/flash/kirim. Unit brick anonim.
Binary acuan diverifikasi ulang run ini (sha256 dihitung sendiri):
preloader build 20250106-150845 `preloader_b_143_8ysh.img`
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`,
VA = file + `0x1FFF10`, Thumb-2; `MT6833_2.bin`
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`,
DA1 file `0x39DC` len `0x51A18` VA `0x200000`, sha256 DA1
`df4640211d9212131a7fce484c7eb7a4eccbb3c12444b01889e0e34c9e4749c8`.
Bahan dibaca: `~/memory/topics/aio-hardbrick.md`, brutal7-txwin,
brutal7-agent-team, brutal8, brutal17, brutal20, brutal21,
brutal23, brutal24, brutal25, brutal35, brutal36,
brutal71, brutal72–81, brutal89. Offset kunci di bawah
disassembly/dihitung ulang sendiri run ini (Capstone), bukan
disalin dari ledger; yang warisan ditandai.

## Vonis

**Tidak ada temuan pengubah keputusan. Mentok di gerbang yang
sama, dengan bukti.** Peta target hilir primitif EP0 sudah
lengkap kelasnya sejak brutal17/20/21/23 dan verifikasi run
ini mengkonfirmasi offsetnya, tetapi seluruh rantai tetap
bersyarat satu gerbang hulu yang di kode acuan justru
tertutup: akumulasi bulk antar-paket tidak bertahan
(brutal23) — konsumen menolkan offset RX sesudah paket
pertama di semua fase bulk terbaca, dan fase poll-tanpa-
konsumen tidak bisa menemukan endpoint bulk (`find_ep`
tergerbang `usb_configured`). Jadi primitif tulis EP0 adalah
primitif **kondisional-HW** (butuh mekanisme count/FIFO/IRQ
di luar kode terbaca), bukan primitif terbukti terjangkau.
Target hilir sebaik apa pun tidak mengangkat gerbang hulu
itu. Sisi DA1 garpu-b sama: rantai hilir wrap (kontrol →
storage tanpa gerbang otorisasi kedua, brutal69) sudah
terpetakan, yang mengikat tetap reaksi QMU/fabric donor
(brutal35/36) + residu event 0,85 (brutal80/81).
**Angka tidak bergerak: U kontinuitas 0,6176377227799%,
plafon sensitivitas garpu-b S_b=1 sebesar 5,2048781706700%,
ΔU run ini eksak 0,00pp, target ≥60% belum tercapai**
(brutal71/89). A (kontrol pra-DA/TXWIN) tetap placeholder
0,0005; B tetap 0,14025. Tidak ada probabilitas dinaikkan.

## 1. Primitif kondisional: bentuk persis (verifikasi sendiri)

- Bulk RX `0x244288`: rute bulk memprogram DMA ke
  `[URB+0x10]+[URB+0x18]` (`0x2442AC–0x2442BE`), offset naik
  count HW (`0x2442E0–0x2442E4`), cap URB tidak dibaca.
  Data RX `0x275A08`, field pointer EP0 di `+0x424`
  (`0x275E2C`), pointer TX di `+0x964` — aritmetika dihitung
  ulang run ini, cocok brutal7.
- SETUP: handler menolkan offset EP0 `0x24468A`
  (`str r3,[r5,#0x18]`, r3=0), lalu `bl 0x244288` di
  `0x24468C`; rute EP0 menyalin 8B FIFO ke `[EP0+0x10]`,
  baru disalin ke setup-copy `EP0+8` (`0x244690–0x244698`)
  dan di-parse. Tulis mendahului parse; isi 8B adalah isi
  SETUP host, alamat dari field pointer EP0.
- Class OUT: `bmRequestType&0x60==0x20` → `0x24496C`,
  bRequest `0x20` → state=1 (`0x244982–0x244984`); data-OUT
  state=1 di `0x244A82–0x244A9E` memanggil `0x244288` yang
  sama, dest `[EP0+0x10]+[EP0+0x18]` (offset 8 sesudah
  SETUP), count dibanding `0x40` di `0x244AA2`. Jadi kelas
  tulis kedua ≤64B host-data di ptr+8. Syarat state/count
  persis brutal23 §1 (count ≤64 mengembalikan state ke 0;
  akumulasi EP0 tertutup kode).
- Gerbang hulu (brutal23, tidak dibuka ulang): tiga caller
  `0x244288` saja (SETUP, EP0 data-OUT, bulk OUT ep1);
  nol jalur IRQ vektor (poll CPU `0x24542C`, caller handler
  tunggal `0x245486`); konsumen sync/tty menolkan
  `[RX+0x18]` sesudah tiap paket (`0x2456DE`, `0x245510–18`
  warisan); pra-configured `find_ep` hanya memindai entry0.
  Bootstrap tertutup: perantara yang bisa membuka akumulasi
  (`usb_configured +0x8BC`, ep-array `+0x84C`, ring RX
  `+0xD70`) semuanya di atas cap `0x400` yang tidak pernah
  dilewati satu paket (maks 512B HS) tanpa akumulasi yang
  justru dibunuh konsumen. **Ini temboknya; §2–3 menilai
  hilir andaikan tembok itu dilewati mekanisme HW tak
  terbaca — andaian, bukan bukti.**

## 2. Peta target hilir EP0: konsumen, jendela, perlindungan

Urutan fase menentukan hidup/mati (brutal20 §1, konsisten
graf warisan): `sec_init` jalan di main awal sebelum USB dan
tidak dipanggil ulang di dispatcher; `usb_init` mereset
global USB di awal handshake; cabang dispatcher dan cabang
boot-LK (handshake timeout) saling eksklusif dalam satu
sesi. Jendela tulis EP0 ada sesudah kedua init itu.

| Kelas target | Konsumen sesudah jendela | Jendela sebelum dipakai | Perlindungan / penutup | Vonis rantai |
|---|---|---|---|---|
| **Pointer struct seccfg `0x2769D0`** (+0xFC8 linear; GOT `0x269C38` diverifikasi run ini → `0x2769D0`) | Getter field `+0` di `0x249620` (deref `[ptr]` `0x24962A`, banding `0x11/0x22/0`, selain itu assert `0x249646`) dipanggil cmd DA-verify `0x208C48`; getter field `+4` di `0x249678` (`[ptr+4]` `0x249684`) → img-auth `part_load` cabang boot. Keduanya disassembly ulang run ini | Panjang: dari enumerasi sampai cmd verify (cabang dispatcher) atau `part_load` (cabang boot); tidak ada penulis ulang sah di kedua cabang | Nol validasi rentang/identitas pointer, nol cek null di getter; nilai field tak sah = assert terminal non-return (brutal21). `0x2769D4` BUKAN penentu (lock_state hanya di-log, brutal21 koreksi brutal20) | **Satu-satunya gerbang verifikasi bersih di peta** (dua field, dua cabang eksklusif). Bukan SLA, bukan storage |
| **Flag DA-verified byte `0x272158`** (GOT `0x2698A4` diverifikasi → `0x272158`) | `ldrb`+banding `==1` di `0x208D02–0x208D08` (gerbang jump DA); penulis sah `strb` `0x208CE4` sesudah verify sukses. Disassembly ulang run ini | Panjang: tidak pernah di-clear di dispatcher, termasuk di awal cmd verify (brutal21 §4) | Gerbang hanya membaca flag; tidak ada re-verify hash/cek header image resident di titik jump | Rantai gerbang ADA, **tidak cukup sendiri**: residensi image di DRAM adalah syarat terpisah tak terbukti; flag saja melompat ke isi DRAM apa adanya |
| **Konteks recv dispatcher `0x27215C`** (ROPI di `0x208BFC` dihitung ulang run ini → `0x27215C` persis, bukan slot GOT) | `blx r3` di `0x208C0E` dengan r3 = `[[ctx]+8]+4` (`0x208C06–0x208C0C`), di jalur recv cmd verify; helper transport sekelas (warisan brutal20 §4) | Sampai recv dispatcher berikutnya; konsumennya sendiri adalah transport sesi | Cek null/identitas vtable tidak terlihat di titik dispatch run ini; korupsi sekaligus memutus transport (self-limiting) | Dispatch indirek teoritis terdekat ke kontrol aliran di cabang dispatcher; tidak dibangun rantainya, transport rusak adalah harga strukturalnya |
| **Return address stack handler** (stack `0x200000..0x200C00`, SP awal `0x200BFC`: literal crt0 `0x201018=0x200000`, `0x20101C→0x264708=0xC00` diverifikasi run ini; handler push 8 reg `0x2445C8`, epilog `pop{...,pc}` `0x244B84`) | Pop epilog frame yang sedang berjalan; alamat slot LR deterministik per rantai frame tetap (peta brutal9, warisan; prologue/epilog diverifikasi run ini) | **Terpendek**: satu panggilan handler; parse SETUP berjalan di antara tulis dan pop | Canary dasar stack `0xDEADBEEF` pasif, tanpa pembaca ditemukan (brutal9); IRQ/FIQ dimask crt0 (`0x2010D0–0x2010EC` diverifikasi), polling bukan ISR, jadi tidak ada frame exception menyela | Kelas kontrol-aliran langsung secara struktur, tetapi kopling parse+isi SETUP dan gerbang hulu §1 membuatnya tetap teoritis; tidak ada bukti baru run ini |
| **Vtable picachu `0x2768A4`** (+0xE9C; GOT `0x269C20` diverifikasi) | Dispatch `bx/blx [ops+0/+4/+0xC/...]` `0x247FC0–0x248072` (disassembly ulang run ini), cek null saja | Tidak ada: cabang dispatcher tidak pernah menjalankannya; cabang boot setter `0x247FAC` (`str r0,[r3]` `0x247FB2`) menimpa balik sebelum dispatch pertama, tanpa poll USB di antaranya | Setter init adalah penutupnya sendiri | **MATI dua arah** (brutal20 §2 terkonfirmasi) |
| **Allocator/key-ptr seclib `0x2769F8..0x276A04`** (GOT `0x269B74→0x2769F8` diverifikasi) | Bump-alloc + key-load di jalur cert-verify (warisan brutal20 §3.4) | Cabang dispatcher: sampai verify; cabang boot: sebagian ter-reset `security_sync` sebelum cert-verify | Reset cabang boot; di dispatcher tidak ada reset | Target orde-dua: korupsi verify, bukan gerbang bersih/bypass terbukti |
| **Vtable blkdev / registry** | Blkdev dispatch storage: konsumen cmd proinfo + `part_load` (warisan brutal20 §4; alamat struct warisan, tidak diverifikasi ulang run ini — nol literal aligned di image untuk alamat klaimnya, aksesnya base+offset/registry). Registry: preloader dispatcher adalah switch cmd, bukan registry yang bisa ditambah; registry DA2 hidup sesudah DA jalan dan tergerbang SLA, tidak resident saat jendela EP0 | Sesudah handshake (cmd) / cabang boot | SLA DA2 tidak disentuh global preloader mana pun; storage dispatcher hanya cmd isi tetap | **Tidak ada flag/registry yang membuka storage atau SLA dari preloader** (brutal20 §5, brutal21 §5) |
| **Transport/descriptor/WDT/skalar** (ring RX/TX, device/iface/string, desc-ptr `0x2762C8` GOT `0x269BE4` diverifikasi, WDT `0x27684C..`, picachu skalar) | Descriptor walk, tty/ring, konsumen MMIO WDT, init DVFS (brutal17/20) | Antar-paket / sesudah handshake | Nilai tak sane cenderung memacetkan handler/konsumen sendiri (brutal23 §3) | Tanpa nilai auth; self-limiting, bukan rantai |

Catatan perlindungan lintas target:

- **DEVAPC/EMI-MPU tidak menjaga target SRAM/BSS ini.**
  DEVAPC adalah domain periferal (init-nya bahkan
  pasca-handshake, brutal74; tahap DA = default
  reset/BootROM, brutal76/85), EMI-MPU menjaga region DRAM
  dan bank region-nya dinolkan preloader pra-handshake
  (brutal75). Keduanya relevan untuk traversal DMA DA1
  (§3), bukan untuk tulis CPU EP0 ke BSS/stack SRAM.
  Perlindungan nyata target §2 hanyalah: gerbang hulu §1,
  assert nilai tak sah, setter/reset cabang, dan eksklusivitas
  cabang dispatcher-vs-boot.
- **Koherensi cache membedakan target data vs kode.**
  crt0 menyalakan I-cache dan mematikan D-cache
  (`0x2010F0–0x2010FC`: `orr #0x1000`, `bic #4`, diverifikasi
  run ini). Tulis EP0 adalah store CPU dan konsumen §2
  adalah load CPU yang sama: target data (pointer/flag/
  vtable-pointer/stack) koheren menurut konstruksi.
  Target kode/GOT di image SRAM tidak dinilai hidup di
  sini: fetch sesudah store CPU bergantung keadaan I-cache
  dan invalidasi yang tidak terbukti di jalur ini — kelas
  belum terputuskan, bukan klaim mati, dan tidak dipakai
  menaikkan angka.
- **Isi tulis terkopling parse.** 8B SETUP adalah sekaligus
  request yang di-parse sesudah copy; kelas data ≤64B
  mensyaratkan state class yang sah. Audit ini tidak
  menilai kombinasi isi apa pun; kopling itu sendiri
  adalah kendala struktural yang membedakan primitif ini
  dari tulis bebas murni.

## 3. DA1 cmd_boot_to wrap ~3GiB (garpu-b): hilir sudah peta, hulu donor

- Fondasi diverifikasi ulang run ini: handler `0x20233C`
  (Thumb), header recv via `blx [r6]` `0x20236C`, len dari
  header `0x20236E`, basis `mov.w r0,#0x40000000`
  `0x202370`, recv `blx [r6]` `0x202378–7A`, nol clamp len.
  Recv DMA `0x237440`: chunk `min(sisa,0xFC00)`
  `0x237462–0x237470`, cache-clean `blx 0x2003A8`
  `0x237492` sebelum start QMU `0x23749A`, poll done +
  handler status `0x235E60` (W1C QISAR `0x235E6A`
  diverifikasi; gerbang keluar done-saja dan BUSERR tak
  pernah dibaca = brutal36). Cache-clean ARM `0x2003A8`
  = loop `DCCIMVAC` + DSB (disassembly ARM run ini).
- Urutan timpa (aritmetika dihitung ulang run ini, chunk
  `0xFC00`): kode DA1/cache-clean chunk 49964, recv loop
  49968, stack/BSS 49971, TTBR/flag/deskriptor 49972.
  Kontrol aliran secara urutan mendahului SHA/jump handler
  (brutal8 §4); SHA hanya menjaga len normal. Di rezim
  ram_test (I+D-cache mati permanen, brutal24 §5.2/78),
  fetch segar dan state pada fetch kontrol pertama koheren
  menurut konstruksi; kerusakan stack/BSS/TTBR adalah anak
  kegagalan-diversi E14, bukan massa terpisah (brutal79).
- Perlindungan traversal (brutal73–81, diringkas tanpa
  membuka ulang): carveout DRAM mati tahap DA (E1 tertutup),
  EMI-MPU region dinolkan pra-handshake (pemicu E4 carveout
  tertutup, brutal75), DEVAPC init pasca-handshake sehingga
  tahap DA default dan IRQ-nya termask tanpa handler DA1
  (E6a tertutup, brutal73/74), slave periferal di luar
  jendela koheren (E5 bentuk langsung tertutup, brutal76),
  penghuni SRAM `0x110000–0x120000` pasif (E7 tertutup,
  brutal77), TTBR/TLB anak E14 (brutal78). Sisa terbuka
  tujuh kelas: **E2, E3, E4, E8, E11, E14, E18**
  (brutal80), E3/E4/E11 menyempit tapi tidak tertutup
  (brutal81). Massa tiap event tetap tanpa denominator.
- Gerbang QMU: sisi software tuntas sampai instruksi
  (brutal36); perilaku HW menulis BootROM/gap tetap
  donor-only, penilaian publik imbang discard+done
  ±40–60% vs stop senyap ±35–55% (brutal35, penilaian
  bukan ukur; jangan dicampur dengan placeholder ledger
  p(QMU)=0,35). Handler menelan error tanpa resume, jadi
  cabang stop = spin tanpa timeout.
- Hilir garpu-b: andaikan kontrol konteks DA1 tercapai,
  jalur storage DA1 lengkap tanpa gerbang otorisasi kedua;
  SLA hanya gerbang registrasi DA2 (brutal69). Karena itu
  S_DA=0,09 adalah dobel-penalti di garpu ini dan residu
  S_b (WP/device/integritas-state) tak teridentifikasi
  numerik; plafon S_b=1 hanya 5,2048781706700% (brutal71).
  Registry DA1 pra-SLA ∩ storage = ∅ (brutal87 via
  brutal89): tanpa kontrol wrap, tidak ada pintu host
  pra-SLA ke storage; dengan kontrol, registry tidak lagi
  yang mengikat.

## 4. Angka gerbang jujur

| Gerbang | Status | Angka |
|---|---|---|
| Akumulasi bulk → pointer EP0 (hulu TXWIN) | Tertutup di kode acuan (brutal23); sisa = mekanisme HW di luar kode, donor-only | A=0,0005 placeholder, bukan posterior |
| Target hilir EP0 (seccfg/flag/recv-ctx/stack) | Ada secara kode bersyarat hulu; picachu/D4/SLA/storage mati | Tidak ada faktor terpisah; menghargainya lagi = dobel |
| Signer/build unit (g) + sesi | Placeholder campuran era, korelasi laten (brutal71/84) | g=0,561 |
| QMU gap + residu 0,85 + build | Donor-only; 0,85 berdaftar event E2/E3/E4/E8/E11/E14/E18, nilai tak teridentifikasi | p(QMU)=0,35, 0,85, 0,90 semua placeholder; B=0,14025 |
| S_b garpu-b | Struktural terbuka, numerik tak teridentifikasi | Plafon S_b=1: U=5,2048781706700% |
| **U kontinuitas** | Placeholder warisan, Δ0 brutal83–91 | **0,6176377227799%**, jarak ke 60% = 59,38pp |

## 5. Pengecualian eksplisit

- Verifikasi run ini: hash kedua binary, GOT
  seccfg/flag/picachu/desc-ptr/allocator, ROPI konteks recv,
  disassembly SETUP/class/data-OUT/RX, getter seccfg,
  gerbang flag, dispatch picachu, crt0 stack/cache/mask,
  handler boot_to, recv DMA, handler QMU, cache-clean,
  aritmetika offset/chunk. Warisan (tidak dihitung ulang):
  graf BL kelengkapan caller, peta frame stack penuh
  brutal9, konsumen base+offset, alamat struct blkdev,
  semantik tabel policy penuh, daftar event brutal72–81.
- Build/unit lain bisa menggeser layout/alamat/fase; peta
  ini binary acuan saja. Keadaan unit brick (build/signer,
  slot, misc/GPT/seccfg/RPMB, efuse) nol data.
- Perilaku HW yang bisa membalikkan §1/§3 hanya donor yang
  memutuskan: count melebihi maxpacket, FIFO menyerahkan
  dua paket sekali baca, IRQ di luar poll, reaksi
  QMU/fabric ke gap, default DEVAPC tahap DA. Menyebutnya
  bukan izin menjalankannya; tahap donor/lapangan adalah
  keputusan eksplisit terpisah (brutal82/89).
- Kelas target kode/GOT image SRAM (§2 catatan cache)
  belum terputuskan offline dan tidak diklaim mati/hidup.

## 6. Mitigasi vendor (pertahanan)

1. Clamp RX bulk terhadap cap URB di `0x244288` (akar semua
   target §2) + pertahankan invarian konsumen-menolkan-offset
   dan gerbang `find_ep` yang saat ini menyelamatkan secara
   tidak sengaja (brutal23 §6).
2. Validasi identitas pointer keputusan sebelum pakai:
   struct seccfg harus di arena dikenal, vtable
   picachu/recv/blkdev harus persis tabel terdaftar; cek
   null tidak cukup. Pisahkan arena buffer USB dari
   flag/konteks/pointer keputusan (guard/MPU).
3. Gerbang jump DA memverifikasi ulang hash image resident,
   bukan flag byte saja; clear flag di awal cmd verify.
4. DA1: clamp len boot_to terhadap ukuran DRAM sah,
   timeout + cek error/BUSERR di loop recv QMU, resume/
   abort eksplisit pada error non-ZLP.
5. Regresi: bulk OUT berlebih pra-handshake dan sesudah
   configured harus berakhir NAK/reset bersih dengan
   keputusan DA-verify/img-auth tetap sah; len boot_to
   raksasa harus ditolak sebelum DMA pertama.

**Vonis akhir brutal91: rantai kontrol aliran hilir kedua
primitif sudah terpetakan tuntas kelasnya — seccfg pointer
+ flag DA + konteks recv + stack LR di sisi EP0 (picachu,
D4, SLA, storage, registry mati sebagai target preloader),
kontrol-sebelum-SHA + storage-tanpa-gerbang-kedua di sisi
DA1 garpu-b — dan tidak satu pun mengubah keputusan,
karena yang mengikat adalah gerbang hulu yang tertutup di
kode (akumulasi EP0, brutal23) dan gerbang HW donor
(QMU/fabric + residu event). Mentok offline terkonfirmasi
lagi dengan verifikasi offset sendiri; ΔU eksak 0,00pp,
U tetap 0,6176377227799%, plafon garpu-b 5,2048781706700%,
free unbrick belum tercapai. Diskriminator berikutnya tetap
fakta lapangan/donor brutal89 §3, bukan putaran bedah
berikutnya. Keyakinan tinggi pada offset/konsumen yang
diverifikasi run ini; sedang pada kelengkapan base+offset
warisan; nol keyakinan baru soal perilaku HW.**
