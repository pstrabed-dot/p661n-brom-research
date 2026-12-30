# Brutal28-A — Preloader build lain lokal: diff TXWIN / dispatcher / K2 vs acuan P661N

Offline murni, read-only, audit saja. Tanpa payload/PoC/urutan exploit.
HP tidak disentuh. Basis: brutal21-txwin-verifikasi,
brutal21-preloader-dispatcher, brutal21-da-generasi,
brutal22-k1k2-oracle, brutal23-txwin-perantara,
brutal23-rs4-mt6768, diff-preloader-samsung-p661n.
Acuan: `preloader_b_143_8ysh.img` 4.194.304 B, sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`,
build `20250106-150845`, VA = file + `0x1FFF10`, Thumb-2
(diverifikasi ulang sesi ini).

**Vonis: (1) Lokal TIDAK ada build preloader Transsion MT6833
lain selain acuan 20250106 itu sendiri — slot A/B/body/code
semuanya byte-identik di region TXWIN/dispatcher/K2; build
"lain" yang ada adalah Samsung MT6833 (A146U 2023, A226B/E426B,
A146P 20261117), RS4 MT6789 Transsion (20240322/20240523), dan
chip tetangga. (2) TXWIN: kode RX/EP0 + poll/tty Samsung
terbaru A146P praktis sama dengan acuan (byte-ident 0,947 di
region RX, cmp 48→47, poll cmp 17=17, literal FIFO
`0x11200018/20` sama-sama 1×) — TIDAK ada clamp cap `0x400`
baru, tidak ada perubahan konsumen/offset-reset yang terlihat;
konsisten diff-preloader-samsung (patch CVE-2026-68669 belum
terlihat di build itu). (3) Dispatcher: Samsung lama = set cmd
acuan minus `0x95` plus `0xFC` eksplisit; Samsung A146P 2026
dispatcher-nya DIPANGKAS KERAS — tinggal
`80/D5/D7/D8/E7/FC/FD/FE` (cmp-chain terukur, lihat §3),
semua cmd baca/tulis memori+PMIC hilang. RS4 sebaliknya
25 cmd = 24 acuan + `A3` ekstra, dispatch via tabel `tbh`
bukan cmp-chain. (4) K2 tetap eksklusif acuan P661N: nol di
semua build lain sesi ini; RS4 slot sesudah-K1 =
`fce5968b…` identik di dua build RS4 (bukan K2, belum uji PSS,
sama brutal22/23); Samsung K1/K2 dua-duanya nol — signer-nya
vendor sendiri, tidak diekstrak sesi ini. Tidak ada temuan
yang membuka jalur baru untuk unit brick; nilai sesi ini =
peta build lokal tuntas + bukti TXWIN tidak berubah antar-build
Samsung 2023→2026 dan dispatcher justru menyempit di build
terbaru.**

## 1. Inventaris bahan lokal (scan sesi ini)

Metode: (a) semua berkas bernama `*preloader*` >50 KB di
workspace: 131 berkas, 104 hash unik; (b) scan string
`usbdl_vfy_da` atas akar bahan firmware (rea-cases,
rs4-g99-bug-check, riset-bootchain, bug-hunt-matot, berkas lokal,
your_files, goal AIO + goal riset preloader, bedah-ddni,
p661n-brom-research; ≤30 MB/berkas): 32 hash unik, termasuk
3 bukan-binary (`.md`/`.txt`). Di luar akar itu tidak disisir
(workspace ±95 GB) — klaim "tidak ada" berlaku untuk cakupan
ini, sejalan cakupan brutal22.

Build relevan (MT6833 / Transsion / tetangga dekat):

| Build | sha256 (awal) | Tanggal build | Chip | K1 | K2 | usbdl |
|---|---|---|---|---|---|---|
| P661N slot B (acuan) | `44a9722d5069` | 20250106-150845 | MT6833 | 3 | 1 | 1 |
| P661N slot A / dump UFS | `0a8b79574967` | 20250106-150845 | MT6833 | 3 | 1 | 1 |
| P661N body terpotong | `1272682d0313` | 20250106-150845 | MT6833 | 3 | 1 | 1 |
| P661N code 0x70000 | `870f5791eb9b` | 20250106-150845 | MT6833 | 3 | 1 | 1 |
| Samsung A146P EZK1 | `b53cfdc4f86a` | 20261117-103315 | MT6833 | 0 | 0 | 1 |
| Samsung A146U (`preloader (2).img`, string `A146USQU1AWA7`) | `849b3b1b6bf1` | 2023 (string `20230130141612`) | MT6833 | 0 | 0 | 1 |
| Samsung A226BXXS4AVD6 | `a5893887618d` | — (tanpa string tanggal) | MT6833 | 0 | 0 | 1 |
| Samsung A226B/E426B lain (5 varian) | `307dad87…` dkk | — | MT6833 | 0 | 0 | 1 |
| Samsung A136U1UES1AVD2 | `638d0ff32894` | — | MT6833 | 0 | 0 | **0** |
| RS4 S666LN (fw) | `affd561cdd0f` | 20240523-161721 | MT6789/G99 | 3 | 0 | 1 |
| RS4 S666LN (fw-v1248) | `26049a8e9531` | 20240322-054105 | MT6789/G99 | 3 | 0 | 1 |
| Samsung A145RXXS4AWJ1 | `11b6de076e9b` | — | MT6769-class | 0 | 0 | 1 |

Sisa 104 hash = Samsung MT6765/MT6853/MT6877, Oppo MT6771,
mtkclient loader lama, DA1/DA2 bernama "Preloader" (bukan
preloader), arsip LZ4/tar BL A146P (isi sama `b53cfdc4…`
sesudah ekstrak), dan duplikat path. Tidak ada preloader
Transsion MT6833 build kedua (mis. V641 2025-05-14 dari
paket-b) di disk — kandidat itu tetap belum terunduh.

Kontrol metode: slot A vs acuan = ident 1,000 di semua region
(dispatcher/D7D5/RX/poll/handshake/secgate/K-region), shift 0.
Body terpotong ident 1,000 shift −0x1000. Jadi "build lain"
P661N lokal = nol; yang ada hanya salinan.

## 2. TXWIN (RX bulk / EP0 / poll-tty konsumen)

Region acuan: RX/TX/EP0 `0x244288–0x244C00` (file
`0x44378–0x44CF0`), poll/tty `0x24542C–0x2456E0` (file
`0x4551C–0x457D0`). Lokasi di build lain via voting 8-gram
mnemonic Capstone + verifikasi byte-ident pada shift terpilih;
cmp dihitung di region ter-align.

| Build | Shift RX | Byte-ident RX | cmp RX | Poll cmp | Imm `0x40` RX | Imm `0x200` poll |
|---|---|---|---|---|---|---|
| Acuan P661N | 0 | 1,000 | 48 | 17 | 6 | 6 |
| A146P 20261117 | −0x1964 | **0,947** | 47 | 17 | 6 | 6 |
| A146U 2023 | −0x7368 | 0,948* | 47 | 17 | 6 | 6 |
| A226B/E426B | −0xAB52± | 0,364† | 46 | 17 | 6 | 6 |
| A145R | −0x1497A | 0,934* | 47 | 17 | 6 | 6 |

\* dari scan window-exact sesi ini. † byte-ident rendah karena
fungsi bergeser relatif satu sama lain di dalam region
(mnemonic-ident ter-align-index 0,635; poll tetap 0,938) —
bukan bukti kode beda fungsi; cmp/imm tetap sekelas.

Temuan TXWIN:

- **Tidak ada clamp baru di mana pun.** Immediate `0x400`
  tidak muncul sebagai cmp/imm di region RX acuan maupun
  semua Samsung di atas (cap URB memang field struct, bukan
  immediate — brutal23); yang bisa dibandingkan adalah
  struktur: jumlah cmp RX 46–47 vs 48, imm `0x40` (batas EP0
  data-OUT) tetap 6, poll/tty cmp 17=17 dan imm `0x200`
  (ambang ring) tetap 6 di semua build. Konsumen
  ring_put+offset-reset brutal23 §2 tidak berubah bentuknya
  di build Samsung 2023 maupun 2026.
- Literal register FIFO MUSB identik hitungannya acuan vs
  Samsung MT6833: `0x11200018` 1×, `0x11200020` 1×,
  `0x11200012` 7×, `0x11200016` 3× (P661N, A146P, A226B sama
  persis). Handler EP0/RX satu lineage.
- RS4: literal FIFO `0x1120xxxx` **nol** — basis USB MT6789
  beda, layout TXWIN acuan tidak transferable ke RS4; diff
  fungsi-level RS4 tidak dilakukan sesi ini (pengecualian §5).
  Yang terukur di RS4 hanya dispatcher (§3) + D7 limit
  `cmp sl,#0x400000` sama dengan acuan.
- A136U: `usbdl_vfy_da` nol dan literal FIFO nol — build ini
  tidak se-lineage permukaan download yang sama (atau string
  terpotong/terenkripsi); tidak dipakai sebagai pembanding
  TXWIN. Dicatat sebagai anomali inventaris, bukan temuan.

Konsekuensi ledger: gerbang akumulasi TXWIN brutal23
(bootstrap tertutup di kode) tidak dilemahkan/diperkuat build
lain; tidak ada build lokal yang menunjukkan varian RX dengan
clamp — jadi tidak ada "versi sudah dipatch" untuk dilokalisasi
diff-nya, konsisten vonis diff-preloader-samsung.

## 3. Dispatcher

Acuan: 24 cmd, cmp-chain `0x208A26–0x208B4A` (brutal21-B).
Sesi ini daftar cmd diekstrak ulang dari cmp-immediate
ter-align (acuan terkonfirmasi persis daftar brutal21).

- **Samsung lama (A146U 2023, A226B, E426B, A145R):** cmp-chain
  sama bentuknya, urutan beda:
  `FE D4 C6 A2 80 A1 C4 C5 D1 C7 D0 D2 D3 E7 D8 D5 D7 DB E1
  FC F0 FB FD` (+FE echo-check). Beda vs acuan dua:
  `0x95` (proinfo dramtest) **tidak ada** — cmd khusus
  Transsion; `0xFC` jadi cmp eksplisit (acuan via `blo`).
  Set efektif 23 cmd. Limit D7: `0x400000` + `0x60000` sama
  (A145R `0x40000` untuk batas kedua — beda chip/DRAM).
  A226B/E426B: cmp `0x400000` tidak terlihat di jendela
  ter-align (handler D7 bergeser keluar jendela; bukan bukti
  limit hilang — pengecualian §5).
- **Samsung A146P 20261117: dispatcher terpangkas.**
  Cluster cmp-cmd terbesar di seluruh file hanya 9:
  `FE D8 D5 D7 80 FC E7 FD FE` di file `0x83A4`; tidak ada
  cluster cmp-cmd kedua, tidak ada `tbh` dispatch di area
  dispatcher (tbh hanya di `0x34892/0x42E62/0x42ED6`, area
  USB/sec), tidak ada subs-range cmd. Artinya cmd
  baca/tulis memori (`A1/A2/D0–D4`), PMIC (`C6/C7`), `C4/C5`,
  `DB/E1/F0/FB/95` **dihapus** di build 2026 ini; sisa
  permukaan = info (`D8/E7/FC/FD/FE`), terminal `80`, dan
  gerbang DA `D7→D5` dengan limit sama `0x400000/0x60000`.
  Ini penyempitan permukaan pra-auth antar-generasi Samsung,
  arah berlawanan dengan harapan "build baru = cmd baru".
  Untuk P661N tidak transferable (vendor/build beda), tapi
  membunuh asumsi dispatcher 24-cmd itu universal MT6833.
- **RS4 (dua build, identik struktur):** dispatch bukan
  cmp-chain melainkan `sub r1,r0,#0xC4; cmp r1,#0x23; tbh`
  (file `0x84D8`, v1248 `0x74D8`) + tabel kedua `FB–FE` +
  cmp `80/95/A1/A2/A3/F0`. Dekode tabel sesi ini: cmd hidup
  = 24 acuan **+ `A3`** = 25. Handler `A3` file `0x8900`:
  framing tetap, tanpa len dari host — baca 0x100 B lewat
  helper, olah ke buffer 0x40 B, kirim 0x40 B + status;
  semantik persis (ID/random) tidak divonis sesi ini.
  `D6/E2/E3` tetap mati (target tabel = loop-back `0x852C`),
  sama seperti acuan. Jadi di lineage Transsion dispatcher
  justru bertambah satu cmd info di chip tetangga, bukan
  berkurang.
- State antar-cmd: tidak ada bukti flag DA-verified berubah
  antar-build; D7→D5 tetap satu-satunya gerbang urutan di
  semua build yang ter-align (Samsung lama, A146P, RS4
  struktur tabel). Verifikasi byte flag per build tidak
  dilakukan (pengecualian §5) — klaim ini level struktur
  cmd, bukan level flag.

## 4. K2 / signer

- K2 (`89681617…ee20`, file acuan `0x685D8`) hanya di 4 hash
  P661N §1 — semuanya build yang sama. Nol di A146P, A146U,
  A226B/E426B, A136U, A145R, RS4 dua build. Memperkuat
  brutal22: K2 eksklusif preloader P661N lokal.
- K1 (`0d14f0d6…c1f9`): 3× di P661N, 3× di tiap RS4, nol di
  semua Samsung. Slot sesudah-K1 RS4 identik di build
  20240322 dan 20240523: sha256 blob
  `fce5968b598ee65eb5e9323d6a5aa6def8b6c14ec44a8844e6a6a26d41f20fb0`,
  ganjil — kandidat modulus signer-DA RS4 yang sama dengan
  brutal22/23, stabil antar-build RS4, tetap belum uji PSS
  (DA MT6789 lokal nol). Bukan K2, jangan dilabeli K2.
- Samsung: signer D7-nya bukan K1/K2; blob modulus Samsung
  tidak diekstrak sesi ini (pola ASN.1 cert acuan tidak
  muncul di preloader mana pun termasuk acuan — kunci
  compiled-in raw, jadi ekstraksi butuh xref secgate per
  build; di luar cakupan sesi). Secgate `0x249620` ter-align
  di A146P shift −0x18B0 mnemonic-ident 0,577 cmp 9=9 —
  fungsi sekelas, kunci beda.
- Konsekuensi: tidak ada build lokal yang menjawab bit-K2
  unit brick (brutal21 §3) — satu-satunya sumber K2 tetap
  dump acuan; build Transsion MT6833 pasca-20250106 tetap
  bahan yang hilang (paket-b).

## 5. Pengecualian eksplisit (99%)

- Cakupan scan string hanya akar bahan §1, bukan seluruh
  workspace; berkas >30 MB dan arsip terkompresi/terenkripsi
  (selain BL A146P yang sudah diekstrak) tidak terlihat.
  Build di dalam arsip firmware besar yang belum diekstrak
  bisa lolos dari inventaris ini.
- Diff TXWIN level region/cmp/imm, bukan disassembly
  baris-per-baris per build; perubahan satu-dua instruksi di
  dalam region (mis. clamp via register, bukan immediate)
  tidak akan terlihat metode ini. Klaim "tidak ada clamp
  baru" = tidak ada perubahan struktur terukur + konsisten
  diff fungsi-level diff-preloader-samsung untuk A146P.
- RS4 TXWIN/poll tidak di-diff fungsi-level (basis USB beda);
  A136U tidak ter-align sama sekali; A226B limit D7 di luar
  jendela align. Flag DA-verified per build tidak diverifikasi
  byte-level. Semantik cmd `A3` RS4 tidak divonis.
- Modulus signer Samsung tidak diekstrak; peran blob RS4
  `fce5968b…` tetap analogi layout, belum uji PSS.
- Nol eksekusi perangkat. Laporan ini tidak menggeser g,
  probabilitas TXWIN/unbrick, atau urutan kandidat DA;
  dispatcher terpangkas A146P adalah fakta build Samsung,
  bukan bukti apa pun tentang unit P661N brick.

## 6. Dampak ledger

1. "Cari build preloader lain lokal" — **tuntas untuk cakupan
   §1**: tidak ada build Transsion MT6833 kedua; jangan
   ulangi scan yang sama tanpa bahan baru.
2. TXWIN antar-build Samsung 2023→2026 stabil tanpa clamp —
   lokalisasi patch CVE-2026-68669 tetap butuh build yang
   terbukti pasca-patch (diff-preloader-samsung), bukan
   build lokal mana pun saat ini.
3. Dispatcher bukan konstanta platform: 23 cmd Samsung lama,
   ±8 cmd Samsung 2026, 25 cmd RS4, 24 cmd acuan. Asumsi
   permukaan cmd harus per-build.
4. Bit-K2 tetap terbuka dan hanya bisa dijawab bahan
   Transsion pasca-20250106 atau uji perangkat — bukan
   build lokal yang sudah ada.
