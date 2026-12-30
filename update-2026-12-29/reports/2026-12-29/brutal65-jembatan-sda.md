# Brutal65 — Audit jembatan DA1→storage (S_DA): call-graph, peta memori, warisan state, monitor DA2, emulasi

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/flash/kirim/beli/login, unit anonim. Tugas dari
brutal64 §4: satu pertanyaan — dari kontrol DA1, rutin
storage apa yang terjangkau, dengan state init apa, lewat
alamat/vtable apa. Bahan dibaca ulang: brutal64, brutal10
(storage preloader), brutal11 (gerbang DA1), brutal14/19
(registry DA2/library DA1), brutal27 (dispatcher DA1),
brutal40/42/45 (platform/UFS DA1), brutal48 (init DA2),
brutal61 (emulasi). Binary diverifikasi ulang run ini:
`MT6833_2.bin` sha256 `fd05df0a…3d02`, DA1 file `0x39DC`
VA `0x200000` len code `0x51918`, DA2 file `0x553F4` VA
`0x40000000`; preloader acuan sha256 `44a9722d…717d9`
VA=file+`0x1FFF10`. Disassembly/scan/emulasi sendiri run
ini (rizin Thumb, scan BL/literal Python, Unicorn 2.1.4
scratch). Fakta = kode run ini; inferensi ditandai.

**VONIS: premis panel11 yang membuat S_DA=0,09 — "rutin
storage resident di preloader, state init tak diketahui,
kontrol DA1 tidak mewarisi vtable/BSS preloader terbukti"
— salah lapis dan kini tertutup dua arah. (1) Warisan
preloader memang TIDAK ada dan tidak bisa ada: DA1
direlokasi ke VA `0x200000` yang sama dengan image/BSS
preloader, crt0 menolkan BSS `0x270000–0x2773D0`; kode
`partition_write` preloader `0x234A60` dan head blkdev
preloader `0x270108`/flag `0x271958` tertimpa/ternolkan
(§2). (2) Itu tidak relevan, karena DA1 membawa stack
storage-nya sendiri yang lengkap dan meng-init-nya
sendiri sebelum dispatcher: strap → probe UFS
`0x206B90` → registrasi blkdev type 3 struct `0x276244`
dengan vtable baca/tulis terisi (`+0x1C=0x20892D`,
`+0x20=0x208945`, diverifikasi run ini §3) → clear-WP.
State init bukan lagi tak diketahui: ia dibuat ulang di
DA1, lalu dibuat ulang lagi di DA2 (BSS segar, strap
dibaca ulang, probe ulang, brutal48). (3) Yang TIDAK ada
adalah keterjangkauan host: registry DA1 20 handler hidup
tidak satu pun memanggil jalur tulis/baca storage;
satu-satunya handler menyentuh storage adalah
life-cycle `0x80007` dengan kode ctrl konstan 9; library
download/storage generik ada di image + ops table tapi
nol caller BL dan nol registrasi (scan run ini §4).
Di DA2, handler tulis partisi hanya terdaftar registry
besar pasca-SLA `0x11888` (caller tunggal handler SLA
`0x69D0`); monitor thread DA2 bukan struct-escape —
isinya loop cek charger + delay, nol input host (§5).
Jadi jembatan DA1→storage putus bukan di init/state/
vtable, tapi di reachability kontrol: mekanisme ada,
terinit, tervtable; tidak ada pintu host pra-SLA ke
sana. (4) Emulasi rantai yang feasible (register blkdev
+ dispatch vtable, dieksekusi run ini §6) membuktikan
persis yang sudah dibuktikan disassembly dan tidak
lebih; emulasi probe UFS penuh tidak feasible tanpa
model HW UFSHCI/PHY/DMA — men-stub-nya berarti
mengasumsikan jawaban. (5) Akibat ledger: Δ0,00pp,
S_DA tetap 0,09, U tetap 0,62% — tapi alasan titik itu
wajib ditulis ulang: 0,09 kini menghargai reachability/
SLA di bawah definisi kontrol B yang berlaku, bukan
ketidakpastian init. Satu garpu definisi yang panel
wajib kunci (§7): bila "kontrol B" suatu saat terbukti
berarti PC arbitrer di konteks DA1 (bukan sekadar
boot_to→DA2), S_DA harus diturunkan ulang dari nol dan
akan jauh di atas 0,09; selama kontrol B = jalur
boot_to/DA2, bukti run ini tidak memberi massa baru
tanpa dobel-hitung dengan 0,85/SLA.**

## 1. Peta memori tiga rezim (fakta)

| Rezim | Kode | BSS/state | Storage state |
|---|---|---|---|
| Preloader | VA `0x201000–±0x24F700` | head blkdev `0x270108`, flag DA `0x271958`, tabel GPT DRAM | blkdev UFS type 2 blksz `0x1000` register `0x243162`, vtable read `0x2430DC`/write `0x2430B8`, `partition_read 0x2349E4`/`partition_write 0x234A60`→`partition_op 0x23493C` (brutal10 §1) |
| DA1 | dimuat host ke DRAM `0x40200000`, crt0 relokasi ke VA `0x200000`, code s.d. `0x251918`, sp `0x270FF0` | BSS `0x270000–0x2773D0` dinolkan crt0; runtime `0x2713C0`, boot-arg `0x271310`, latch `0x273DC8`, hba UFS `0x274248`, blkdev struct `0x276244`, head `0x276268` | dibuat ulang §3 |
| DA2 | DRAM `0x40000000`, code `0x66F5C` | BSS `0x40066F60–0x400769C0` dinolkan crt0; hba `0x40069788`, blkdev `0x4006B7C4`, runtime `0x400727D8`, latch `0x400692EC` | dibuat ulang brutal48 §3 |

Literal xref run ini (DA1): blkdev struct `0x276244`
1 site (`0x208A18`, pool init), head `0x276268` 2 site
(`0x20911C/0x209134`, register/get), hba `0x274248`
7 site, latch `0x273DC8` 2 site (dua dispatcher saja).
Tidak ada literal DA1 menunjuk alamat rutin preloader
mana pun sebagai target warisan — dan tidak perlu:
wilayahnya sudah jadi milik DA1 sendiri.

## 2. Urutan init EMI/UFS/blkdev: sebelum DA1, di DA1, di DA2

**Sebelum DA1 (preloader).** EMI/DRAM: DA1 sendiri
dimuat dan jalan dari DRAM `0x40200000`, boot-arg
`{0x58885168,1,3}` di `0x401FFFF4` (brutal10 §3.6);
bit1 `+8` set membuat DA1 melewati EMI-release dan
PMIC-init-nya sendiri (brutal40 §1) — bukti kode bahwa
DRAM/EMI adalah warisan HW yang sah, satu-satunya
warisan yang memang diteruskan. UFS/blkdev/GPT
preloader: init untuk boot-nya sendiri (register
`0x243162`, `gpt_parse 0x22475C` via `0x2346B8`,
brutal10 §1.2–1.3), lalu **dibuang**: jump `0xD5` tidak
pernah kembali, relokasi DA1 menimpa image preloader
di VA yang sama, crt0 DA1 menolkan BSS bersama
termasuk head blkdev dan flag DA. Rutin resident
preloader sebagai jembatan = **mati struktural**, bukan
sekadar tak terbukti. Ini menutup cabang (1) brutal64
dengan hasil negatif yang bersih.

**Di DA1 (sebelum dispatcher, sesudah sync/env/hw_init).**
Urutan persis brutal27 §1 + brutal40 §1–2, terkonfirmasi
call-site run ini: main `0x201700` → timer → PMIC
(dilewati arg preloader) → EMI-release (dilewati bit1)
→ `platform_init 0x209E44` (caller tunggal `0x20186E`)
→ registry `0x20A018` → notify SYNC → dispatcher
`0x2031FC` (caller tunggal `0x2018B2`). Di dalam
platform_init: WDT mati dulu, lima ops platform stub
`bx lr`, reset-key, strap satu baca `[0x100056F0] &
0x60000`, UFS → ops `0x238FAC[0]=0x20895C`, eMMC →
`0x238FCC[0]=0x20A758`, strap lain → assert-hang
`0x209FA4`. Jadi pada saat dispatcher pertama kali
menerima perintah host, storage sudah terinit atau
sesi sudah hang permanen — tidak ada keadaan
"dispatcher jalan tapi storage belum init".

**Di DA2.** Persis pola yang sama diulang dari BSS
segar: crt0 nol-kan BSS → pre-main kernel → main magic
+ copy boot-arg → `platform_init 0x11664` strap ulang
+ storage-init ulang penuh (probe `0xDF78`, blkdev
`0x4006B7C4` type 3, clear-WP lagi, configure-LU bisa
jalan lagi maks 4×) → registry pra-SLA → notify →
dispatcher (brutal48). Warisan DA1→DA2 hanya boot-arg
`0x58` B (dram struct, runtime log/packet/project);
hba/blkdev/latch/registry DA1 semuanya dibuang.
Konsekuensi: tidak ada state storage yang perlu
"bertahan" melewati transisi mana pun — tiap rezim
membangunnya sendiri, dan kegagalan membangunnya =
hang sebelum dispatcher, terlihat host sebagai SYNC
tidak datang.

## 3. Call-graph DA1 ke storage: lengkap di bawah, putus di atas

Rantai bawah (semua offset VA DA1, disassembly run ini
untuk mata rantai yang ditandai †):

```
platform_init 0x209E44
└─ UFS ops 0x238FAC[0] = init 0x20895C †
   ├─ 0x207940(0,0)        pasang ops hba +0x194.. (return diabaikan)
   ├─ probe 0x206B90 †     host-enable/link/NOP/fDeviceInit/LU
   │                       (timeout/retry brutal42; gagal→0xC0040060
   │                        →assert-hang platform)
   ├─ memset blkdev 0x276244 0x24 B †, lalu isi:
   │    +0x00 type=3, +0x04/+0x08 blksz=0x1000,
   │    +0x10 ctx=0x275244, +0x18 next (diisi register),
   │    +0x1C=0x20892D, +0x20=0x208945 †
   ├─ register_blkdev 0x209104 † (caller tunggal 0x2089C0;
   │    head 0x276268 BSS 0 → pasang, return 0)
   └─ clear-WP 0x2088B8    RPMB BOOT1/2/USER, return dilog saja
get-info ops[+4]=0x208C60  return diabaikan platform
```

Vtable blkdev terisi nyata, bukan placeholder:
`+0x1C=0x20892C` dan `+0x20=0x208944` adalah wrapper
pasangan yang menata argumen lalu tail ke `0x20780E` /
`0x207862`, yang masing-masing memanggil
`[hba+0x194]` / `[hba+0x198]` berpotongan `0x2000`
blok (disassembly run ini) — jalur baca/tulis UFS
kelas blkdev yang hidup. Wrapper dispatch generiknya
juga ada: `0x209138` = `bx [struct+0x1C]`,
`0x20914A` = `bx [struct+0x20]` (run ini). Di atasnya,
ops UFS lengkap di tabel `0x238FAC` (dibaca mentah run
ini): `+0` init, `+4` get-info, `+8` ctrl `0x208D80`,
`+0xC` switch-section `0x208A38`, `+0x10` `0x208B00`,
`+0x14` `0x208A94` (pasangan interface read/write,
keduanya cek `[hba+0x134]` active-LUN, string error
yang sama — cacat label, bukan cacat jalur),
`+0x18` `0x208B6C`. Ops generik storage di
`0x238F88+0x108..` dari basis ops `0x238E88`:
`0x201E40/0x201F78/0x201FBC/0x202018` (dispatch
berdasarkan byte tipe storage ke tabel UFS/eMMC,
disassembly run ini untuk `0x201FBC`: tipe `0x30`→
`0x238FAC`, tipe ≤2→`0x238FCC`, lalu `blx [ops+8]`).

Rantai atas (host→storage) putus total:

- Registry DA1 22 entri/20 handler hidup (brutal27 §2):
  nol handler download/upload/read/write/format/SLA.
  Satu-satunya handler menyentuh storage:
  `0x80007` life-cycle `0x202FC4`, yang memanggil
  `[0x238F88+0x10]=0x201FBC` dengan kode ctrl
  **konstan 9** dan argumen nol (disassembly run ini:
  `r1=9`, stack nol, `blx r4` di `0x202FF8`). Host
  tidak mengendalikan kode, offset, maupun buffer.
- Scan BL run ini (9194 site, 931 target unik):
  `0x201E40`, `0x201F78`, `0x201FBC`, `0x202018`,
  `0x20895C`, `0x208A38`, `0x208A94`, `0x208B00`,
  `0x208B6C`, `0x208D80` semuanya **nol caller BL** —
  hanya terjangkau lewat ops table, dan satu-satunya
  pemakai ops storage dari handler adalah life-cycle
  di atas. Literal ops storage `0x238F88` 7 site:
  1 handler life-cycle + 6 di dalam library
  download/storage itu sendiri (`0x203BA0–0x204C50`),
  yang tidak terdaftar dan tidak dipanggil handler.
- String library-nya lengkap di image DA1
  (`cmd_write_data`, `download partition = %s`,
  `pir_get_partition_info`, sparse/dynamic — scan
  string run ini): ini sisa codebase bersama DA1/DA2,
  mati oleh keterjangkauan, persis vonis brutal19.
  Kehadirannya membuktikan mekanisme, bukan pintu.

Jadi call-graph berbentuk dua pulau: pulau bawah
(init→probe→blkdev→vtable→driver) hidup dan terinit
tiap sesi; pulau atas (handler host) tidak punya tepi
ke pulau bawah selain ctrl-9 konstan. Jembatan yang
hilang adalah satu tepi kontrol, bukan state.

## 4. DA2: registry pra-SLA dan tempat handler tulis hidup

DA2 mengulang init storage-nya sendiri (§2), lalu
registry pra-SLA `0x11B68` hanya mendaftarkan sentinel
+ dispatcher devctrl + 4 devctrl (termasuk SLA
`0x2000B`). Handler tulis/baca partisi
(`cmd_download 0x494C`, `cmd_upload 0x4C04`,
`cmd_write_data 0x4CFC`, `cmd_read_data 0x4EE0`,
format, OTP/eFuse — brutal14 §1–3) hanya masuk lewat
registry besar `0x11888`, caller BL tunggal `0x69D0`
di dalam handler SLA (scan run ini). Storage ops DA2
`0x64D00` (dibaca mentah run ini: `+0=0x4000BF91`
read, `+4=0x4000BFE1` write, `+8` erase, …) dan ops
UFS `0x64D30` sejajar persis DA1 — mekanisme sama,
gerbang registrasi yang membedakan. Policy partisi
di dalamnya pun bukan gerbang kedua yang kuat
(dl_forbidden/hash_binding tak pernah 1, brutal14 §4);
gerbangnya satu: SLA. Ini konsisten dengan S_DA
sebagai harga reachability, bukan init.

## 5. Monitor thread + struct-escape DA2: tertutup negatif

Monitor `0x430A0` (entry literal tunggal `0xD20` di
pre-main, brutal48 §1.2) dibedah utuh run ini: loop
{ log level≤1 `"check system status:."`; `0x1AAF8`
cek charger; bila charger keluar → log + `0x1AB40(0)`
power-off; delay `0x3E8` via `0x101C` }. Nol recv
host, nol struct host, nol akses registry/latch/
storage, nol penulisan global selain lewat log sink
bersama. Ia bukan permukaan struct-escape; risiko
satu-satunya dari monitor adalah power-off bila
charger dicabut di tengah sesi (severity sesi, masuk
p(sesi)/Q, bukan S_DA) dan kontensi log sink
(brutal48 §5).

Struct-escape lain yang sudah tertutup ledger dan
tidak dibuka lagi run ini: boot-arg copy `0x58` B
tanpa validasi tapi konsumennya hanya magic/dram/
runtime (brutal48 §7); hw_init DA1 `len_byte=0` tepi
DoS, field lain konfigurasi sah (brutal19); penulis
latch tunggal dispatcher, head registry hanya
register+dispatcher, policy/lock global nol penulis
di band handler (brutal14/19/27). Pengecualian formal
yang tetap sama di semua laporan: scan BL/literal
linear tidak menutup pemanggilan pointer tak langsung
secara formal — tapi ops table yang bisa menunjuk ke
storage sudah dibaca mentah run ini dan pemakainya
terpetakan §3; sisa celahnya adalah korupsi memori
yang belum terbukti ada, bukan jalur yang terlewat.

## 6. Emulasi rantai: yang feasible dieksekusi, sisanya asumsi

Dieksekusi run ini (Unicorn 2.1.4 Thumb, scratch,
harness sha256 `73082252…`, isi inert, nol HW):

1. `register_blkdev 0x209104` dengan struct persis
   isian init UFS (`type=3, blksz=0x1000, ctx=0x275244,
   +0x1C=0x20892D, +0x20=0x208945`, head BSS 0):
   return `r0=0`, head `0x276268` menjadi `0x276244`,
   `next+0x18=0`. Registrasi bekerja apa adanya dari
   state BSS segar.
2. Dispatch wrapper `0x20914A` dengan `[struct+0x20]`
   diganti sentinel: sentinel terpanggil tepat sekali.
   Wrapper benar-benar melompat ke vtable `+0x20`
   tanpa gerbang tambahan di lapis ini.

Yang ini buktikan: bentuk dispatch + registrasi dari
state segar — persis yang disassembly sudah tunjukkan.
Yang tidak bisa diemulasi tanpa mengarang: probe UFS
`0x206B90` ke bawah (UFSHCI `0x11270000`, PHY
`0x11FA0000`, clock/reset `0x10003000`, GPT timer,
DMA UTP, descriptor device) dan driver tulis di bawah
vtable. Men-stub probe return 0 lalu "membuktikan"
rantai sampai blkdev adalah sirkular: keberhasilan
link/LU di unit brick adalah pertanyaan HW yang sudah
dihargai p(sesi) brutal40/42 (0,98) dan bukti log
UFS-terbaca unit anonim, bukan pertanyaan S_DA.
Emulasi berikutnya di rantai ini tidak menambah bukti
tanpa model HW UFS; sama seperti vonis brutal61 untuk
TXWIN. Feasibility: **feasible untuk lapis dispatch
(sudah jalan), tidak feasible secara evidential untuk
lapis HW.**

## 7. Akibat ke S_DA dan ledger (anti-dobel dikunci)

Pemetaan anti-dobel brutal64 §4 diterapkan: escape/
kontrol → B (0,85), keterjangkauan storage spesifik →
S_DA, severity hasil → Q_DA, kegagalan sesi → p(sesi).

- Cabang ketidakpastian yang **runtuh** run ini:
  state init storage di konteks DA1/DA2 (terbukti
  dibangun ulang tiap rezim sebelum dispatcher),
  keberadaan vtable/blkdev terisi, urutan EMI/UFS/
  blkdev, monitor sebagai struct-escape (negatif),
  warisan preloader (negatif struktural).
- Cabang yang **tetap** menentukan S_DA: tidak ada
  tepi host pra-SLA ke jalur tulis; di DA2 tepi itu
  digerbang registrasi pasca-SLA. Di bawah definisi
  kontrol B yang berlaku di ledger (kontrol tercapai
  lewat jalur DA/boot_to, bukan PC arbitrer terbukti),
  membuka tepi itu adalah persis peristiwa SLA/
  kontrol yang sudah dihargai di B — menaikkan S_DA
  dari bukti mekanisme yang sama = dobel-hitung.
- Maka **ΔS_DA = 0, S_DA tetap 0,09, U tetap 0,62%**,
  dengan justifikasi titik diganti: bukan lagi
  "state init tak diketahui/tidak mewarisi vtable"
  (salah, tertutup), melainkan "mekanisme storage
  lengkap+terinit di DA1 dan DA2, reachability host
  pra-SLA nol, gerbang tunggal registrasi SLA".
  Rentang asal panel11 0,04–0,15 tidak lagi punya
  dasar mekanismenya; panel yang menurunkan ulang
  titik dari nol harus menghargai reachability saja.
- **Garpu definisi untuk panel (satu-satunya jalan
  S_DA meloncat):** bila suatu bukti kelak menunjukkan
  kontrol B = eksekusi arbitrer di konteks DA1/DA2
  (bukan hanya memilih image DA2), maka §3 membuktikan
  target panggilnya ada, terinit, dan tervtable
  sebelum dispatcher — S_DA kondisional pada kontrol
  semacam itu mendekati p(link UFS lolos) kelas
  brutal40/42, bukan 0,09. Itu perubahan definisi B,
  bukan Δ dari audit ini; mengklaimnya sekarang akan
  mengarang primitif yang tidak terbukti.
- Plafon tetap brutal64: S_DA=1 sendiri U 5,20%;
  audit ini tidak mengubah aritmetika penentu 60%.

## 8. Pengecualian eksplisit (99%)

- Nol uji perangkat; link/LU unit brick, strap, dan
  isi config UFS unit tidak dibaca offline. Bukti
  UFS-terbaca unit anonim dari log tool lain
  (brutal40 §3), build DA sesi itu tak terverifikasi
  identik `fd05df0a…`.
- Scan BL linear bisa false-positive di literal pool
  dan melewatkan `blx` register/TBB; klaim "nol caller"
  = nol caller BL langsung + ops table dibaca mentah +
  pemakai literal terpetakan. Korupsi memori tak
  terbukti tetap pengecualian formal semua laporan.
- Daun driver di bawah vtable (`0x20780E/0x207862` ke
  bawah, SCSI/UPIU, RPMB) dipetakan antarmuka+dispatch,
  bukan state machine penuh; eMMC tidak dibedah
  (strap unit UFS, inferensi brutal40).
- Emulasi hanya lapis register+dispatch dengan
  sentinel; nol klaim perilaku HW/storage nyata.
- Build DA/preloader unit bisa beda dari acuan;
  offset milik build ini. Nama fungsi dari string/
  bentuk kode, inferensi standar.

**Vonis akhir brutal65: jembatan DA1→storage putus di
reachability, bukan di init. Warisan preloader mati
struktural (tertimpa relokasi+BSS), tapi DA1 dan DA2
masing-masing membangun stack storage lengkap sendiri
sebelum dispatcher — strap, probe UFS, blkdev type 3
tervtable baca/tulis, clear-WP — dan emulasi
register+dispatch membuktikan lapis itu jalan dari
state segar. Yang tidak ada: tepi host pra-SLA ke
jalur tulis (DA1 hanya ctrl-9 konstan; DA2 handler
tulis hanya registry pasca-SLA), dan monitor DA2
bukan struct-escape (loop charger saja). S_DA tidak
bergerak (Δ0, tetap 0,09, U 0,62%) karena menaikkan
dari mekanisme ini akan dobel-hitung gerbang
kontrol/SLA di B; yang berubah adalah alasannya —
ketidakpastian init panel11 tertutup, sisa S_DA murni
harga reachability, dan satu-satunya jalan meloncat
adalah bukti kontrol arbitrer yang mengubah definisi
B itu sendiri.**
