# Brutal27-A — DA1 dispatcher/devctrl audit tuntas + syarat sesi ram_test (P661N MT6833)

Offline read-only, HP tidak disentuh, tanpa PoC/payload/prosedur
host, unit brick anonim. Binary `MT6833_2.bin` 771.152 B sha256
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`
(dihitung ulang run ini, cocok). DA1 file `0x39DC`, VA `0x200000`,
len `0x51A18` (code `0x51918` + sig `0x100`). Acuan dibaca ulang:
brutal24-wrap-gerbang §5.2/§7, brutal24-panel, brutal25-panel,
brutal19-da1-da2-sisa, brutal11-gerbang-da1. Semua offset di bawah
VA DA1, disassembly Capstone sendiri run ini (Thumb; wilayah
`0x200000–0x201700` ARM). Ini penutup sisa panel24 penentu (3)
"audit dispatcher/devctrl offline sisa (p(sesi) tanpa donor)" yang
panel25 tidak lagi cantumkan.

**VONIS: sisi dispatcher/devctrl sesi ram_test→boot_to TUNTAS
offline dan deterministik — tidak ada gerbang state/auth yang
tersembunyi, tapi ada satu jebakan sesi yang brutal24 belum
sebut: latch error.** (1) Registry tunggal 22 entri (7 major +
15 devctrl, termasuk 2 sentinel), tanpa registrasi kondisional,
tanpa handler tersembunyi (§2). (2) Dispatcher DA1 punya latch
persis kelas DA2: handler yang return status `0xCxxxxxxx` (selain
`0xC0010003/4` kode tak dikenal) melatch sesi permanen — sesudah
itu `boot_to`/`ram_test`/`init_dram` ditolak `0xC0010001` sebelum
handler jalan, dan tidak ada penulis yang membersihkan latch di
binary (§3). (3) Karena itu ram_test yang **gagal range**
(`0xC004000B`, sebelum cache-off) atau gagal pattern
(`0xC004000A`) bukan kegagalan yang bisa diulang dalam sesi yang
sama: ia meracuni sesi. Percobaan pertama harus lolos (§5).
(4) Syarat range bisa dihindari total: `dram_size` masih 0 sebelum
`cmd_init_dram` sukses, dan start=size=0 lolos validasi terhadap
dram_size berapa pun termasuk 0, pattern-nya nol-byte dan tidak
menyentuh DRAM, return 0 — jadi `init_dram` **bukan** syarat
ram_test maupun boot_to, dan melewatinya menghilangkan satu
sumber error pelatch (§4–§5). (5) Cache-off+MMU ram_test pertama
permanen dalam sesi: cache-on `0x20020C` nol caller (scan BL/BLX
seluruh DA1 run ini), SCTLR-write helper hanya dipanggil jalur
MMU ram_test, flag sekali `0x23A174` (init `.data` =1) hanya
dibaca/dinolkan ram_test impl (§6). Sisa p(sesi) sesudah audit
ini bukan lagi dispatcher: tinggal transport host, init platform
di keadaan unit brick, dan perilaku HW QMU brutal24/25.
Keyakinan tinggi untuk fakta kode; angka p(sesi) usulan §8
penilaian panel, bukan ukur.

## 1. Urutan sesi pra-dispatcher (syarat sebelum perintah apa pun)

Dari crt0 + main `0x201700` (brutal19 terkonfirmasi ulang,
ditambah detail yang mengikat sesi):

1. crt0 ARM `0x200000`: relokasi image ke `0x200000` bila perlu
   (termasuk `.data`, jadi flag `0x23A174`=1 segar), IRQ/FIQ mask,
   SCTLR |= `0x1800` (I-cache + branch predictor; **D-cache bit2
   tidak disentuh crt0** — keadaan D-cache rezim A warisan
   preloader, bukan jaminan DA1), sp `0x270FF0`, BSS
   `0x270000–0x2773D0` dinolkan (latch/head registry/state mulai
   0), main dipanggil `0x2000C0`.
2. Main: boot-arg di `0x271310` (magic `0x58885168` dari
   preloader), runtime init `0x2037DC`, channel init, lalu tiga
   tahap host **sebelum** registry: sync `0x203758` (kata
   `0x434E5953`; mismatch → hang loop `0x2037A4`), environment
   `0x203438` (magic `0x00010100`, cek versi DA `0x237F2C`;
   gagal → kirim status lalu hang `0x20352C`), hw_init
   `0x203560` (magic `0x00010101`; gagal/alloc → hang
   `0x203706`). Ketiganya gerbang hang, bukan latch: sesi yang
   salah tahap di sini mati total, tidak ada dispatcher untuk
   diprobe. Isi field = brutal19 (log/project/skip_erase/
   ufs_provision/dram bug-fix addr), tidak ada yang menyentuh
   latch/cache/dram_size.
3. Init platform: gpt, pmic (dilewati bila boot-arg `+8` nonzero
   = mode preloader), release_dram EMI ops+4 (dilewati bila
   bit1 boot-arg `+8` set — arg preloader `{…,1,3}` brutal11
   berarti bit0+bit1 set, dua-duanya dilewati di jalur
   preloader), platform_init `0x209E44` (storage dll).
   `0x209DD4` sebelum sync menyetel dram base
   `[0x271140+0x20]=0x40000000` tapi **bukan** dram_size.
4. Registry `0x20A018` (caller tunggal main `0x201880`), notify
   SYNC `0x2037BC`, dispatcher major `0x2031FC` (caller tunggal
   main `0x2018B2`). Dispatcher return (recv gagal, §3) →
   main return → tidak ada loop pemulihan di DA1.

## 2. Registry tuntas: 22 entri, nol kondisional, nol tersembunyi

Scan BL/BLX run ini: `register_major 0x2030A8` tepat 7 call
site, `register_devctrl 0x203100` tepat 14 BL + 1 tail `b.w`
`0x20A0D2`, semuanya di registry `0x20A018`. Nol literal u32 di
DA1 menunjuk registry/register/dispatcher selain pool call site
itu. Node major `0x10` B `{next,+4 code,+8 0,+0xC handler}` head
`0x273DC4`; node devctrl `0xC` B `{next,+4 code,+8 handler}`
head `0x273DD0`; keduanya prepend, alloc gagal → assert hang
(`handler.c` baris `0x2E`/`0x41`). Duplikat tidak dicek tapi
registry hanya jalan sekali dari main, jadi tidak ada penumpukan.
Tidak ada cabang kondisional/MCU-efuse di registry: semua entri
di bawah selalu terdaftar di build ini.

Major (7): sentinel `0x10000→0x202310`, `0x10008 cmd_boot_to
0x20233C`, `0x10007 cmd_shutdown 0x2024F0`, `0x1000A
cmd_init_dram 0x202744`, `0x10009 devctrl-dispatcher 0x203154`,
`0x10011 cmd_sram_write_test 0x202E74`, `0x1000B
cmd_switch_usb_speed 0x2026B4`.

Devctrl (15): sentinel `0xE0000→NULL`, `0x40001 get_emmc_info
0x202B54`, `0x40004 get_ufs_info 0x202BE8`, `0x4000C
get_ram_info 0x202AD8`, `0x40005 get_version 0x202A30` (kirim
string 3 B), `0x40007 get_packet_length 0x202A6C`, `0x20002
set_battery_opt 0x202874`, `0x20003 set_checksum_level
0x202974`, `0x20004 set_reset_key 0x2029CC`, `0x40009
get_partition_tbl_catagory 0x20A180` (konstanta 100),
`0x4000A get_connection_agent 0x202C7C`, `0xE0002
devc_ctrl_ram_test 0x202D78`, `0x4000D get_chip_baseband
0x20A1D0`, `0x4000B get_usb_speed 0x202CE8`, `0x80007
devc_ctrl_storage_life_cycle_check 0x202FC4` (tail).

Koreksi hitungan ledger: handler hidup non-sentinel = 6 major +
14 devctrl = **20**, bukan 21/22 (brutal19/framing lama
menghitung sentinel). Tidak ada handler register baca/tulis,
download, atau SLA di DA1 — permukaan perintah DA1 memang hanya
20 ini, dan satu-satunya yang menyentuh cache/MMU adalah
ram_test.

## 3. Dispatcher + latch: aturan persis

### 3.1 Major `0x2031FC`

Loop: state `[0x273DCC]==3` → return; recv kode 4 B via ctx
`0x238E88+0` (recv `0x204D30`), recv gagal (return nonzero) →
state=0, return (sesi berakhir, §1.4). Recv sukses → state=1.
Traversal linked-list exact-match, sentinel dicek **sebelum**
match: kode tak dikenal (termasuk `0x10000` sendiri) jatuh ke
sentinel → kirim `0xC0010003` saja (tanpa ack 0; handler
sentinel `0x202310` tidak pernah dipanggil), status itu
dikecualikan dari latch (di bawah). Match → latch `[0x273DC8]`
dicek: latch=1 dan kode bukan `0x10007`/`0x10009` → kirim
`0xC0010001`, handler **tidak** dipanggil. Selain itu kirim ack
0, panggil handler(ctx `0x238E88`), simpan return sebagai
status (major handler mengirim status akhirnya sendiri; major
dispatcher tidak mengirim ulang). Sesudah handler: kode
`0x10007` → keluar loop dispatcher (praktis tak tercapai,
shutdown tidak pernah return §7). Latch disetel `0x2032C6–DE`
bila status bukan `0xC0010003`/`0xC0010004` (uji
`status+0x3FFEFFFD ≤ 1` unsigned) **dan** dua bit atas status
`= 11` (`status & 0xC0000000 == 0xC0000000`). Status 0, positif
kecil, atau `0x4xxxxxxx` tidak melatch.

### 3.2 Devctrl `0x203154` (handler major `0x10009`)

Recv kode 4 B (return recv tidak dicek; buffer stack tidak
dinolkan — short-read transport = kode sampah, kelas transport
§8). Sentinel `0xE0000` dicek sebelum match: kode tak dikenal
(termasuk `0xE0000` sendiri, handler NULL tidak dipanggil) →
kirim `0xC0010004`, return itu ke major (dikecualikan latch).
Match → latch dicek: latch=1 dan kode bukan `0x40015` → kirim
`0xC0010001`, return itu; `0x40015` tidak terdaftar di mana pun
jadi pengecualian ini mati (jatuh sentinel). Selain itu kirim
ack 0, panggil handler(ctx), kirim return handler sebagai
status akhir 4 B, return ke major di mana latch dinilai.
Jadi urutan kawat devctrl: ack 0 → (data/log handler bila ada)
→ status akhir; major biasa: ack 0 → status/data handler
sendiri; kode tak dikenal major: satu status error saja.
Probing kode tak dikenal aman dari latch di kedua level, tapi
framing jawabannya beda — itu fakta deskriptif, bukan anjuran
probe.

### 3.3 Latch/state: penulis tunggal, tidak bisa dibersihkan

Literal xref run ini: latch `0x273DC8` hanya di pool kedua
dispatcher (`0x2031F0`, `0x2032FC`); state `0x273DCC` hanya
`0x2032E4`; head registry hanya register+dispatcher. Scan
akses berbasis counter log `0x273DC0` (tetangga latch/state di
struct yang sama) di seluruh handler: semua hanya
`[counter]++`, nol akses `+8`/`+0xC`. Penulis latch satu-satunya
`0x2032DE` (set 1); nol penulis 0 selain zero BSS crt0. State
=3 tidak punya penulis yang ditemukan — cabang keluar itu mati
di DA1 (sisa codebase bersama DA2), keluar nyata hanya recv
gagal. Konsekuensi: **sekali latch, sesi DA1 ini selesai untuk
semua perintah berguna**; yang tersisa hanya kode tak dikenal,
devctrl tak dikenal, dan shutdown. Pemulihan = sesi DA1 baru
(image dimuat ulang/crt0 jalan lagi), bukan perintah.

## 4. dram_size dan init_dram: bukan syarat

Struct DRAM `0x271140`: default runtime init `0x2037DC`
`[+0]=2`, `[+8]=0x200000`, `[+0x10]=0x70000`, `[+0x18]=0`
(dram_type/flag), `[+0x20]` base dan `[+0x28]` size tidak
disentuh di sana (BSS 0, lalu base=`0x40000000` oleh
`0x209DD4`). Jadi **dram_size = 0 sejak dispatcher mulai**.

Satu-satunya penulis dram_size: `cmd_init_dram 0x202744` jalur
sukses — recv len 4 B + blob parameter host (alloc sebesar len
host; alloc gagal assert hang), EMI ops+0 `0x233D68` validasi
+ init `0x233CE0`; sukses → `[+0x18]=1`, EMI ops+8 `0x233E64`
mengisi size, kirim+return status. Isi ops+8 itu stub:
`0x233E48` return `{r0=0, r1=1}` → **dram_size selalu
`0x1_00000000` (4 GiB) sesudah init_dram sukses**, berapa pun
RAM fisik. Gagal EMI → status `0xC0070005`/`0xC0040050`/status
init diteruskan, dram_size tetap 0, dan status `0xCxxxxxxx`
itu **melatch sesi** (§3.3) — boot_to sesudahnya ditolak.
`get_ram_info 0x4000C` hanya membaca struct ini (kirim `0x30`
B, return 0), tidak mengisinya.

`cmd_boot_to 0x20233C` tidak membaca dram struct sama sekali:
header `0x10`, len `[sp+0x18]`, tujuan tetap `0x40000000`, recv,
SHA, jump — nol cek init_dram/dram_size/cache/MMU (brutal8/9/24
terkonfirmasi). DRAM fisik untuk recv itu urusan preloader yang
sudah memuat DA1 ke DRAM sebelum jump; DA1 tidak memverifikasi
ulang. Maka urutan sesi yang sah menurut kode tidak mewajibkan
init_dram di titik mana pun sebelum ram_test/boot_to, dan
menjalankannya menambah risiko latch tanpa menambah syarat
yang dibutuhkan dua perintah itu.

## 5. ram_test: syarat persis, kegagalan = latch

Handler `0x202D78`: alloc log buf `0x200` (gagal → assert hang
`commands.c` baris `0x5F6`), memset 0, recv struct kapasitas
`0x38` ke stack — **return recv dan len hasil tidak dicek, stack
struct tidak dinolkan** (short-read = field sampah; transport
yang benar mengisi penuh). Field yang dipakai: byte `+0` dan
word `+4` hanya dilog; u64 start `+8`, u64 size `+0x10`. Panggil
EMI ops+0x10 `0x233FA4(start,size,logbuf,0x200)`, kirim log
string sepanjang strlen, free, return status impl. Framing
devctrl §3.2 berlaku: ack 0 → log string → status akhir.

Impl `0x233FA4` validasi persis terhadap `D=[0x271140+0x28]`
dram_size, `S`=start, `Z`=size, semua u64 unsigned:
lolos iff `D ≥ S` **dan** `D ≥ Z` **dan** `D−Z ≥ S`
(≡ `S+Z ≤ D` tanpa overflow). Gagal → return `0xC004000B`
**sebelum** cache-off/MMU/flag disentuh — dan status itu
melatch (§3.3), jadi ram_test gagal-range tidak bisa diulang
di sesi yang sama dan boot_to sesudahnya tertutup. Ini koreksi
material atas framing brutal24 §5.2 ("range kecil/nol lolos")
yang tidak menyebut harga kegagalannya.

Kasus `S=Z=0`: lolos untuk D berapa pun termasuk D=0 (sebelum
init_dram). Sesudah validasi: flag/cache/MMU §6, lalu pattern
loop: jendela 1 GiB, remap VA `0x40000000` via `0x201280` hanya
bila basis jendela beda dari cache `[0x23A1D0]` (init
`0x40000000`, jadi S=0 tidak remap), pattern `0x233EEC` atas
chunk `min(sisa, jendela)` kata. Z=0 → satu panggilan pattern
len 0 kata: loop tulis/compare `0x233E74` nol iterasi, nol
akses DRAM, return 0; impl menulis log PASS ke buf, return 0.
Tidak melatch. Z>0 → pattern tulis/baca destruktif atas
`[0x40000000+S, +Z)` (termasuk wilayah DA2 bila S kecil),
gagal compare → `0xC004000A` melatch, cache sudah terlanjur
mati tapi boot_to tertutup latch. Ram_test kedua: flag sudah 0
(§6), validasi+pattern jalan lagi apa adanya; tidak ada
larangan pengulangan selain latch bila gagal.

## 6. Cache-off/MMU: permanen dalam sesi, penulis tunggal

Hanya pada ram_test lolos-validasi pertama (`[0x23A174]!=0`,
init `.data` 1, literal xref tunggal `0x234148`): cache-off
ARM `0x2001B0` arg 3 — bit1: SCTLR.C dibersihkan `0x2001D4–D8`
+ clean/invalidate set/way `0x200264` (atau invalidate
`0x2002F0` bila D-cache sudah mati); bit0: SCTLR.I dibersihkan
`0x2001F4–F8`; selalu ICIALLU `0x200200`, IRQ mask dipulihkan.
Lalu MMU init `0x201250`: `0x2010A4` matikan SCTLR.M+bit29/30,
TTBR `0x273BC0`, map LPAE blok 1 GiB VA `0–1 GiB→PA 0` dan
`1–4 GiB→PA 1–4 GiB` identitas (`0x2010E4` dua kali), enable
`0x201290` SCTLR.M=1. Flag dinolkan `0x234000`. Urutan ini
tidak punya cabang gagal yang return error: sesudah validasi
lolos, cache-off+MMU selalu terjadi sebelum pattern.

Permanensi: cache-on ARM `0x20020C` nol caller BL/BLX di
seluruh DA1 (scan run ini; brutal24 terkonfirmasi), helper
SCTLR-write `0x200160` hanya dipanggil `0x2010B2` (MMU init),
SCTLR-read `0x200158` hanya MMU init/enable. Tidak ada handler
lain (termasuk init_dram/boot_to/shutdown/switch_usb) yang
memanggil cache-on/MMU-off; EMI init `0x233CE0`/`0x230870` dan
release `0x230290` tidak menyentuh helper itu. Jadi dalam satu
sesi DA1, sekali ram_test pertama lolos, I+D-cache mati dan MMU
identitas nyala sampai sesi berakhir — rezim B brutal24 §5.2
tidak bisa dibatalkan perintah berikutnya, termasuk init_dram
sesudahnya. Yang tidak dibuktikan kode: keadaan D-cache awal
rezim A (crt0 tidak menyalakannya, §1.1) dan perilaku QMU DMA
terhadap MMU CPU (DMA fisik, peta identitas, jadi tidak ada
translasi yang berubah untuk alamat 0–4 GiB).

## 7. Handler lain: return/latch/state yang relevan sesi

- Return 0 selalu (tidak melatch, recv host diabaikan
  return-nya): semua get-info (`0x40001/04/0C/05/07/09/0A/0D/
  0B`), setter `0x20002` (runtime `+0x20` + ops baterai),
  `0x20003` (runtime `+0` checksum level), `0x20004` (runtime
  `+0x24` reset key + ops), `0x1000B switch_usb` (recv 4 B,
  0→`0x0E8D2001`, USB ops, return 0). Tidak satu pun menulis
  latch/registry/dram_size/cache/MMU. Stack recv mereka tidak
  dinolkan: short-read = nilai sampah tersimpan, tetap return 0.
- `0x80007 life_cycle`: storage-ctrl kode 9 konstan, return
  status ctrl apa adanya — bila status itu `0xCxxxxxxx`, ia
  melatch. Satu-satunya devctrl get/ctrl yang bisa meracuni
  sesi selain ram_test.
- `0x10011 sram_write_test`: gerbang ganda mati — feat
  `0x238D30` konstanta 0 (dan MMIO bit `0x238244`) → kirim +
  return `0xC002000C`, **melatch**. Memanggilnya sebelum
  boot_to menutup sesi; ledger "mati" terkonfirmasi, harga
  latch-nya baru di sini.
- `0x10007 shutdown`: recv struct `0x1C`, kirim status 0,
  runtime `+8=1`, langkah PMIC/USB/baterai bersyarat field,
  lalu loop delay `0x1E8480` selamanya — tidak pernah return,
  pengecualian latch untuknya tidak pernah terpakai.
- `0x10008 boot_to`: return status recv/`0xC0070004` hash
  mismatch (melatch, tapi itu sesudah stream selesai — sesi
  memang berakhir di situ untuk jalur wrap), atau jump DA2
  tidak return. Nol cek state selain latch dispatcher.
- `0x1000A init_dram`: §4, gagal = latch.
- Sentinel/unknown: §3, tidak melatch.

Tidak ada handler yang menulis head registry, latch (selain
dispatcher), state, flag cache, atau dram_size selain
init_dram (§4) — penulis state sensitif sesi tuntas terpetakan.

## 8. Audit vs ledger + nilai p(sesi)

- **KONFIRMASI**: registry tunggal tanpa kondisional
  (brutal19), ram_test devctrl `0xE0002` tanpa auth, cache-off
  arg 3 + MMU + flag sekali, cache-on nol caller, S=Z=0 lolos
  dram_size 0 (brutal24 §5.2), boot_to tanpa clamp/cek state.
- **BARU**: latch DA1 persis (global, rumus status, pengecualian
  `0xC0010003/4` + `0x10007/9` + `0x40015` mati, penulis
  tunggal, tidak bisa dibersihkan); harga latch ram_test
  gagal (`0xC004000B/A`), init_dram gagal, sram_write_test
  (`0xC002000C`), life_cycle; dram_size=0 awal dan stub 4 GiB
  sesudah init_dram; init_dram bukan syarat ram_test/boot_to;
  framing ack/log/status per kelas perintah; hitungan handler
  hidup 20; state=3 mati; crt0 tidak menyalakan D-cache;
  recv-return diabaikan + stack tak dinolkan di
  ram_test/devctrl/setter.
- **GUGUR/dikoreksi**: "tidak ada gerbang state yang terlihat
  di dispatcher devctrl" (brutal24 §5.2) → latch ada dan
  mengikat urutan; "urutan sesi persis … tidak diuji, hanya
  tidak ada gerbang auth/state" (brutal24 §7) → urutan sah
  kini persis dari kode: pra-registry hang-gates → dispatcher
  belum latch → ram_test pertama harus lolos validasi (S=Z=0
  selalu lolos) → boot_to; init_dram boleh dilewati dan
  sebaiknya tidak disisipkan sebelum boot_to karena risiko
  latch-nya. Panel24/25 p(sesi)=0,90 [0,75–0,98] memuat
  ketidakpastian dispatcher yang sekarang tertutup.
- **TETAP HIDUP**: perilaku QMU gap/ROM (brutal25, dominan),
  g signer (brutal11), transport host yang benar-benar
  mengisi struct/framing dan membaca ack+log+status tanpa
  desync, init platform/storage di keadaan unit brick (hang
  sebelum dispatcher tidak terlihat dari binary), keadaan
  D-cache warisan rezim A, build DA unit vs acuan.

Usulan masukan panel (penilaian, bukan vonis laporan ini):
p(sesi) 0,90 → **0,95 [0,85–0,99]** — sisa 5% untuk
transport/init-brick, bukan dispatcher. Dengan faktor panel25
lain tetap (p(QMU) 0,40 × p(kontrol|lolos) 0,85 × p(build)
0,90), produk B|DA1 27,54% → 29,07%, titik judgment panel
bergerak ±+1,5pp. Angka unbrick keseluruhan tidak digeser
laporan ini; panel yang memutuskan adopsi.

## 9. Pengecualian eksplisit

- Nol uji perangkat, nol PoC/payload/prosedur host; urutan di
  §8 adalah syarat yang dibaca dari kode, bukan resep eksekusi.
- Framing transport di bawah recv/send ctx (`0x20330C`/
  `0x20339C`, packet 12 B brutal9) tidak diaudit ulang run ini;
  short-read/desync dinilai dari handler yang mengabaikan
  return recv, bukan dari uji transport.
- Isi ops di bawah handler (storage-ctrl life_cycle, PMIC,
  baterai, USB, EMI init `0x230870`) antarmuka+return saja;
  status persis life_cycle/init_dram di unit brick tidak
  diketahui offline.
- Scan caller/literal adalah scan linear BL/BLX + pool;
  pemanggilan lewat pointer ops-table di luar handler band
  tidak tertutup formal, tapi tidak ada ops entry yang menunjuk
  cache-on/registry/dispatcher (tabel `0x238E88`/`0x238F70`
  dibaca run ini).
- Build DA1 unit brick bisa beda dari acuan `fd05df0a…`;
  semua offset/nilai di atas milik build ini.

**Vonis akhir brutal27-A: dispatcher/devctrl DA1 tuntas.
Sesi ram_test→boot_to sah persis bila pra-registry lolos,
belum ada status `0xCxxxxxxx` yang melatch, dan ram_test
pertama lolos validasi — syarat terakhir selalu terpenuhi
pada start=size=0 tanpa init_dram, dengan pattern nol-byte
dan cache-off+MMU permanen sesudahnya. Satu-satunya cara
sesi ini gagal dari sisi kode adalah error pelatch sebelum
boot_to (ram_test/init_dram/sram_write_test/life_cycle
gagal) atau hang pra-registry/alloc. Sisa penentu jalur B
kembali ke QMU gap/ROM dan g, bukan dispatcher.**
