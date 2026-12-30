# Brutal92-4 — Verifikasi formal sisa: closure, BFS registry, premis transkripsi, tiga premis TXWIN

Offline, HP tidak disentuh, tanpa PoC/payload/prosedur host.
Dibaca: brutal87-formal-model, brutal91 (gabungan, A DMA,
B kontrol, D emulasi), brutal86 closure, brutal89, audit-txwin,
brutal23. Binary acuan dibuka read-only run ini:
`preloader_b_143_8ysh.img` 4.194.304 B sha256 `44a9722d…717d9`
(diverifikasi ulang, cocok ledger), VA=file+0x1FFF10, Capstone
pytools. Skrip `/tmp/b92/` (bfs.py `53ca94a2…`, check.py
`15f83087…`, check2.py `91d0a44d…`).

## Vonis

**ΔU eksak 0,00pp.** U 0,6176377227799%, plafon S_b=1
5,2048781706700%, jarak 59,382pp/54,795pp. Satu koreksi
status premis, bukan massa: **tiga premis TXWIN brutal91-D
(P8 adjacency, P10 ring gate, P9 SETUP source) bukan sisa
terbuka ledger — ketiganya terputuskan offline dari binary
acuan run ini**; status "tak diketahui" di brutal91-D adalah
artefak batas enam file sudut itu, dan brutal91-A/B sebenarnya
sudah memuat dua dari tiga jawabannya. Sertifikat brutal87
berdiri, dengan peta sensitivitas premis baru (§3): P1/P2/P3
masing-masing tunggal fatal, P4 tidak.

## 1. Closure binary (brutal86 §2, cek ulang)

- Aritmetika persen dihitung ulang run ini, semua cocok:
  preloader 327/1.331=24,568→24,57%; DA1 371/599=61,94%
  (371/675=54,96%); DA2 181/639=28,33% (181/768=23,57%);
  LK 360/2.255=15,96%, replikasi 358/2.242=15,97%.
- Recount penyebut preloader dari binary run ini: scan pola
  BL Thumb `0x201000–0x24F700` = 10.685 instruksi BL,
  1.418 target unik, **1.315 target dalam rentang** vs
  1.331 brutal12 — selisih 16 (1,2%), metode scan pola
  halfword (false-positive data/tengah-fungsi) tidak identik
  metode brutal12, jadi ini replikasi aproksimasi, **bukan**
  reproduksi eksak. Urutan besar penyebut terkonfirmasi;
  angka 24,57% tetap batas bawah semu seperti brutal86
  (descent 1.317/1.331=98,95% batas atas semu).
- DA1/DA2/LK/recovery tidak di-recount dari binary run ini
  (binary DA/LK tidak dibuka sudut ini); persennya warisan
  brutal86 dengan catatan metodenya. Recovery tetap persen
  tidak terdefinisi (tanpa numerator fungsi) — tidak ada
  bahan baru yang mengisinya.
- Kesimpulan closure tidak berubah: persen antar-binary
  tidak sebanding, tidak dirata-rata, nol dampak U.

## 2. BFS registry (re-derivasi independen brutal87)

Model DA2 dibangun ulang dari nol run ini (alfabet adversarial
8–9 kelas: unknown/pra-ok/pra-latch/pra-exempt/sla-fail/aio/
post-code/shutdown/+sla-ok), bukan menjalankan skrip brutal87
(yang di /tmp dan sudah hilang):

| Mesin | Hasil run ini | brutal87 |
|---|---|---|
| DA2 pra-auth (sla-ok dikeluarkan) | 4 keadaan, 32 transisi, fase pasca 0, pelanggaran 0 | 4 / 28 / 0 |
| DA2 penuh | 8 keadaan, 72 transisi, eksekusi pasca tanpa sla-ok **0** | 8 / 64 / 0 |

Selisih transisi murni alfabet (shutdown/exempt dipisah);
keadaan dan vonis identik. Invarian induktif brutal87
(fase=pasca ⇒ sla-ok pernah) berlaku di re-derivasi ini.

## 3. Premis transkripsi P1–P6: sensitivitas mutasi

Satu premis dirusak sekali jalan, BFS diulang — premis mana
yang benar-benar mengikat teorema:

| Mutasi | Pra-auth | Vonis |
|---|---|---|
| P1 rusak (registrasi liar registry besar) | 12 keadaan, pasca tercapai tanpa SLA | **fatal tunggal** |
| P2 rusak (tail registry_pra hidup) | 12 keadaan, pasca tercapai tanpa SLA | **fatal tunggal** |
| P3 rusak (match fuzzy menerima kode pasca) | 8 keadaan, eksekusi pasca tanpa SLA (fase tak masuk) | **fatal tunggal** |
| P4 rusak (latch bisa dibersihkan) | 4 keadaan, pasca tetap 0 | **tidak fatal** untuk reachability; hanya membunuh monotonitas latch |
| P5 rusak (kode storage masuk registry DA1) | irisan DA1∩storage ≠ ∅ secara himpunan | fatal untuk klaim DA1 saja |
| P6 rusak (penulis flag kedua) | jumlah keadaan sama; flag=1 ⇏ D7-ok (perlu bit riwayat) | fatal untuk klaim preloader saja |

Artinya sertifikat brutal87 bertumpu paling berat pada
P1+P2+P3 (caller tunggal, predikat konstanta, exact-match) —
ketiganya klaim scan falsifiable per binary, dan sumbernya
terverifikasi ada di ledger run ini (fuzz-da2-praauth,
brutal29 §2.2 predikat konstanta 1 `0x4A154`/`0x4A974`,
brutal27 §3 exact-match + `0x40015` tak terdaftar).
P4 yang selama ini disebut sejajar ternyata bukan penopang
reachability. Premis tidak diverifikasi ulang ke binary
DA1/DA2 run ini; keyakinan = keyakinan laporan asal.

## 4. Tiga premis TXWIN brutal91-D — terputuskan offline

### P8 adjacency: TERBUKTI (binary acuan)

GOT dibaca langsung run ini: `0x269BEC→0x2759EC` (URB RX),
`0x269BF0→0x275E1C` (URB EP0), `0x269BF4→0x27635C` (URB TX),
`0x269BF8→0x2762C4` (configured), `0x269BE4→0x2762C8`
(desc-ptr) — persis brutal4/17/20/23. Dari data RX
`0x275A08`: akhir cap `+0x400`, struct EP0 `+0x414`
(celah 0x14 B sesudah akhir data RX), field pointer EP0
`+0x424`, data EP0 `+0x430`, iface `+0x830`, ep-array
`+0x84C`, configured `+0x8BC`, pointer TX `+0x964`, ring RX
`+0xD70`, seccfg-ptr `+0xFC8` (dihitung ulang run ini).
Overflow maju RX **memang** berurutan menuju field pointer
EP0 — adjacency bukan asumsi. Yang tetap tertutup adalah
gerbang hulunya: akumulasi offset antar-paket tertutup kode
semua fase (brutal91-A §3, brutal23), jadi adjacency hanya
hidup kondisional di hilir gerbang yang tertutup itu.

### P10 ring gate: TERBUKTI ring terpisah, cabang gate=urb SALAH

Disassembly run ini `0x2456A8` (poll-count): `ldr r3,[r5]`
(ring struct) → `cmp r3,#0x200; bhs 0x2456E0` — ring count
≥0x200 melewati **poll sekaligus konsumen**; sesudah poll,
konsumen membaca URB RX `[dev+0x20]`, ring_put `0x20770C`,
lalu offset URB dinolkan `0x2456DE`. Jadi gerbang `<0x200`
berlaku atas count ring tty terpisah (`0x276778`, +0xD70),
**bukan** offset URB — cabang `gate=urb` model brutal91-D
yang membunuh overflow bulk lewat gerbang itu tidak berlaku
di binary acuan; dan cabang yang benar pun tidak membuka
akumulasi, karena gate melewati poll+konsumen bersamaan
(paket tertahan FIFO/NAK, brutal91-A §3). P10 tertutup dua
arah: bukan penolong, bukan pembunuh — netral terhadap
bootstrap.

### P9 SETUP source: TERBUKTI — kedua cabang model91 tak persis

Disassembly run ini handler EP0: offset EP0 dinolkan
`0x24468A`, `bl 0x244288` menyalin 8 B FIFO ke
`[EP0+0x10]`; lalu `0x244690–0x244698`:
`memcpy(EP0+8, [EP0+0x10], 8)`; parse membaca copy itu —
`ldrb r3,[r5,#8]` bmRequestType `0x24469C`, field lain
`[r4,#8..0xF]` (r4=struct EP0). Jadi sumber parse adalah
copy `EP0+8`, **tetapi copy itu dibaca dari alamat di field
pointer EP0**. Konsekuensi kondisional (bila pointer EP0
sudah tertimpa, yang hulunya tertutup §P8): SETUP menulis
8 B ke alamat tertimpa, lalu membaca balik 8 B dari alamat
yang sama ke EP0+8 dan mem-parse hasil baca itu — bukan
"dispatch normal" (cabang copy_elsewhere brutal91-D) dan
bukan sekadar "input tak diketahui" (cabang urb_buffer):
input dispatch = isi memori di alamat hasil timpa sesudah
tulis 8 B itu, atau fault bila tak terpetakan. Bentuk
tahap-2 brutal7/21/91-B terkonfirmasi persis dari instruksi.

## 5. ΔU + pengecualian

- **ΔU eksak 0,00pp.** Ketiga premis terputuskan ke arah
  yang sudah diasumsikan ledger utama (adjacency ya, ring
  terpisah, SETUP tahap-2 ada bentuknya) dan semuanya di
  hilir gerbang akumulasi yang tertutup kode; tidak ada
  pengali U yang disentuh. Sisa TXWIN tetap tiga
  pengecualian hardware brutal91-A §3 (RXCOUNT>maxpacket,
  FIFO >1 paket/DMA, handler luar poll) = donor-only.
- Pengecualian 99%: (a) adjacency/ring/SETUP milik build
  acuan `44a9722d…`; build unit bisa geser layout (0,90).
  (b) Recount BL aproksimasi metode, bukan reproduksi
  brutal12. (c) BFS/mutasi atas model transkripsi; P1–P6
  tidak di-scan ulang ke binary DA run ini. (d) Nol uji
  perangkat; tidak ada prosedur host diturunkan/dianjurkan.

**Vonis akhir brutal92-4: verifikasi formal sisa mentok
dengan satu koreksi status. Closure aritmetika cocok +
penyebut preloader tereplikasi aproksimasi (1.315 vs 1.331
target BL, metode beda), recovery tetap tak terdefinisi.
BFS registry re-derivasi independen mengkonfirmasi
brutal87 (pra-auth 4 keadaan nol pasca; penuh 8 keadaan
nol eksekusi pasca tanpa SLA), dan mutasi premis
menunjukkan P1/P2/P3 masing-masing tunggal fatal sedangkan
P4 bukan penopang reachability. Tiga premis TXWIN
brutal91-D terputuskan offline dari binary acuan: adjacency
terbukti (GOT RX/EP0/TX berurutan, pointer EP0 +0x424 dari
data RX), ring gate terbukti atas ring tty terpisah dan
melewati poll+konsumen bersamaan (cabang gate=urb salah,
gate netral), SETUP source terbukti parse dari copy EP0+8
yang dibaca dari [EP0+0x10] (kedua cabang model91 tak
persis; tahap-2 = tulis lalu baca-balik-parse). Semuanya
hilir gerbang akumulasi tertutup kode brutal91-A, jadi
ΔU eksak 0,00pp, U tetap 0,6176377227799%, plafon
5,2048781706700%. Keyakinan tinggi pada disassembly/arit-
metika/BFS run ini; sisa penentu tetap fakta lapangan/
donor brutal89/91.**
