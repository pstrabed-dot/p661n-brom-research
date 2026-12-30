# Brutal72 — Daftar event residu 0,85 p(kontrol|lolos) garpu-b — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
langkah eksekusi/flash/kirim/beli/login. Bahan dibaca
asli: brutal68 (0,85 placeholder tanpa daftar event),
brutal69 (S_b, gerbang storage garpu-b), brutal71
(ledger, opsi garpu-b), brutal24 (wrap/QMU/I-cache),
brutal25+35+36 (QMU DECERR/handler), brutal27
(dispatcher/latch/ram_test), brutal31 (transport/sesi),
ditambah brutal9 §2–3 yang dirujuk brutal24 untuk
stack/urutan timpa. Ini audit definisi, bukan panel:
tidak ada titik digeser.

## Vonis

**0,85 kini bisa didefinisikan sebagai residu daftar
event §2 — tapi hanya sesudah dua konvensi batas
dinyatakan eksplisit (§1), dan definisi itu tidak
mengidentifikasi nilainya.** Daftar event membuat
0,85 terdefinisi sebagai `1 − P(gabungan event residu
| lolos)`; probabilitas tiap event, dependensinya,
dan massa mode-tak-terenumerasi tetap tanpa
denominator offline. Jadi statusnya berubah dari
"placeholder tanpa daftar event" (brutal68) menjadi
"placeholder berdaftar event, nilai tak
teridentifikasi" — kelas yang sama dengan S_b
(brutal69) dan Q_DA (brutal66/67). **Bukan titik
tetap**: tidak ada persamaan yang menentukan 0,85
dari dirinya; yang ada hanya plateau floor
(0,85 ∈ [0,844309, 0,878082) memberi U yang sama,
§5), dan plateau bukan identifikasi. **ΔU audit ini
eksak 0,00pp; U tetap 0,6176377227799%, B tetap
0,14025.**

Temuan partisi terpenting: **traversal stream ±3 GiB
sebelum chunk gap tidak dimiliki faktor mana pun
bila "lolos" dibaca temporal** (sesi lolos =
dispatcher siap, brutal31 §8 berhenti sebelum
boot_to; QMU lolos = chunk gap selesai). Kegagalan
selama traversal — crash prosesor lain karena
carveout DRAM tertimpa, disconnect/power di tengah
stream panjang — harus dimiliki 0,85, atau produk
B punya lubang tak berharga. Konvensi §1 menaruhnya
di 0,85; konsekuensinya "lolos" adalah sifat
epistemik (perilaku HW QMU + sesi terbangun), bukan
titik waktu sesudah gap.

## 1. Konvensi batas yang membuat partisi tegas

Tanpa konvensi ini daftar event tidak bisa dipartisi
(brutal68 §2, brutal69 gerbang 10). Konvensi yang
dipakai laporan ini — panel boleh memilih lain, tapi
wajib memilih satu dan menurunkan ulang bersama:

- **Lolos (awal 0,85)** = konjungsi epistemik:
  signer lolos (milik `g`), build acuan berlaku
  (milik `0,90`), sesi terbangun sampai boot_to
  diterima termasuk rezim cache terpilih (milik
  `p(sesi)`), dan perilaku QMU pada tulis
  BootROM/gap adalah discard+done+actual penuh
  (milik `p(QMU)`). Stream belum tentu berjalan;
  semua kegagalan sesudah titik ini yang bukan
  milik faktor lain adalah residu 0,85.
- **p(QMU) sempit**: hanya penyelesaian chunk
  BootROM/gap (done, actual = chunk, queue tidak
  stop). Efek samping tulis itu, actual parsial,
  dan tulis ke wilayah non-gap bukan milik p(QMU)
  — actual parsial dinyatakan **bukan lolos**
  (milik p(QMU) sebagai kegagalan), efek samping
  milik 0,85. Ini menutup dobel fase/actual yang
  historisnya ambigu (brutal24 §3.3 cabang b).
- **p(sesi) berhenti di boot_to diterima**:
  sync/env/hw_init/platform_init/dispatcher/latch/
  framing/ram_test adalah miliknya (brutal27/31).
  Kegagalan transport sesudah stream mulai milik
  0,85, bukan p(sesi) — memperluas p(sesi) sampai
  kontrol tanpa menurunkan ulang 0,94 adalah
  kesalahan kelas yang sama dengan 0,85 lama.
- **Kontrol bersih = K1 (akhir 0,85)**: eksekusi
  konteks DA1 yang dapat dipakai, dengan
  stack/BSS/deskriptor/flag/TTBR cukup koheren
  sehingga stack storage pada prinsipnya bisa
  dipanggil, dan stream tidak lagi menimpa.
  Bukan K0 (PC sekadar mencapai kode tertimpa).
  Dengan K1, integritas state adalah milik 0,85
  dan **bukan** S_b — ini memutuskan gerbang 10
  brutal69 ke sisi B. Pilihan K0 sah juga, tapi
  memindahkan E13–E15 ke S_b; yang tidak sah
  adalah K1 di B dan state-residu tetap di S_b
  sekaligus (dobel, §4).
- **S_b mulai sesudah K1**: clear-WP, tulis device
  di bawah vtable, active-LUN, alignment/argumen
  storage (brutal69 gerbang 6–9). **Q_DA mulai
  sesudah storage tertulis**: penerimaan image
  saat boot, lock/ARB/AVB (brutal69 gerbang 4–5).
  Severity crash/eskalasi milik ledger H, bukan
  probabilitas di faktor mana pun.

## 2. Daftar event residu 0,85

Status: **tertutup** = mekanisme diputuskan kode/
arsitektur dari laporan lama (massa residu nol
atau bukan probabilitas); **terbuka** = sisa
dinamika HW/state donor-only; **pilihan** = gugur
oleh pilihan rezim host, bukan keberuntungan.
Diskriminator = keadaan teramati yang membedakan
event itu di donor segenerasi, dinyatakan sebagai
interpretasi, bukan prosedur.

| # | Event gagal | Mekanisme + bukti laporan lama | Status | Diskriminator donor |
|---|---|---|---|---|
| E1 | Crash/reset prosesor lain selama traversal DRAM | Stream menulis seluruh `0x40000000–0xFFFFFFFF` termasuk carveout ATF/modem/dll; brutal24 §2: carveout tetap sel DRAM, nol bukti SMMU/MPU di jalur QMU — tapi isi carveout yang sedang dipakai firmware lain tertimpa sebelum wrap tercapai. Tidak dihargai p(sesi) (berhenti di boot_to) maupun p(QMU) (gap) | terbuka | Tahap stream saat reset/hang terjadi (sebelum chunk gap = E1, bukan QMU); reset-reason |
| E2 | Keadaan EMI/DRAM unit tidak normal | Decode DRAM tertutup bersyarat varian RAM ≥4 GiB (brutal24 §2); sisa 1% laporan itu: EMI unit rusak/partial-self-refresh. Desain tertutup, keadaan unit tidak | terbuka (state unit) | Sesi normal DA1/DA2 stabil atau tidak pada donor/unit; korelasi generasi dicatat, bukan dihargai ulang di g/0,90 |
| E3 | Disconnect/suspend/power/PMIC reset di tengah stream panjang | Transport tanpa timeout/retry/resync; disconnect = poll selamanya, retry host = desync (brutal31 §3.2, §7). WDT sudah mati sesudah platform_init (brutal27/31), jadi tidak ada penyelamat maupun pembunuh dari WDT. Stream ±3 GiB adalah jendela paparan terpanjang di rantai | terbuka | Enumerasi USB hilang vs QISAR diam; tahap chunk saat putus |
| E4 | Queue stop error non-gap (LEN/CS/ZLP/EP) | Handler menelan bit error 25–28 tanpa resume; resume sesudah error hanya jalur ZLP recv kecil, di recv besar hanya sesudah done (brutal36 §2–3). Di chunk gap ini milik p(QMU); di chunk DRAM/SRAM/kode milik 0,85 — mekanisme sama, pemilik beda menurut wilayah chunk | terbuka | QISAR bit25/26 + field RQEIR (LEN/CS vs ZLP) + indeks wilayah chunk (brutal36 §7) |
| E5 | Efek samping tulis gap/ROM walau done+actual penuh | Decode kasar fabric: sebagian "gap" bisa jatuh ke jendela slave tetangga (brutal25 §3, brutal35 §2c); tulis yang dijawab OKAY-discard di satu jendela bisa menyentuh register periferal di jendela lain dan mengganggu clock/power/USB sebelum chunk kode. p(QMU) sempit §1 hanya menghargai done, bukan ketiadaan efek samping | terbuka | Done chunk gap tercapai tapi sesi/CPU/USB mati sesudahnya, sebelum chunk kode |
| E6 | Interrupt/abort asinkron dari tulis error | DEVAPC MediaTek mencatat pelanggaran master dan meng-interrupt prosesor (brutal25 §3); IRQ/FIQ dimask crt0 `0x20000C–14` (brutal24 §5.1, brutal27 §1) sehingga interrupt biasa tertahan, tapi abort asinkron tidak diputuskan laporan mana pun dan vektor exception DA1 tidak diaudit di bahan ini | terbuka, belum diaudit | Syndrome exception/reset-reason donor; loop recv hidup atau tidak sesudah chunk gap done |
| E7 | Korupsi penghuni SRAM/gap kedua | Chunk 49948 menimpa heap arena `0x101000` (jinak: closure recv nol malloc, brutal24 §3.2), chunk 49949–49963 SRAM ekor + gap `0x120000–0x200000` (brutal24 §3.2). Penghuni SRAM selain DA1 dan decode gap kedua tidak dipetakan | terbuka (heap tertutup) | Tahap chunk 49948–49963 saat derail, QISAR done atau tidak |
| E8 | Tulis DMA ke wilayah kode SRAM ditolak/dibuang | QMU terbukti mengakses cache-share `0x200000+0x80000` lewat writeback deskriptor BSS `0x2736B4` (brutal24 §3.1), tapi penerimaan tulis bulk ke wilayah kode `0x200000` chunk 49964 tidak terbukti terpisah; izin per-wilayah (DEVAPC) bisa beda antara BSS dan kode. p(QMU) sempit tidak memuatnya | terbuka | Chunk kode done tapi isi wilayah kode tidak berubah (readback donor) vs berubah |
| E9 | Fetch tidak segar rezim B (L2/prefetch) | I-cache mati permanen via ram_test, cache-on nol caller (brutal24 §5.2, brutal27 §6) — tertutup. Sisa: salinan basi L2 dinilai gugur oleh `DCCIMVAC` per chunk sebelum DMA (brutal24 §5.2, prinsip arsitektur Arm, bukan ukur MT6833); prefetch melampaui titik kontrol tidak diputuskan | terbuka kecil | Perilaku fetch pertama sesudah chunk kode pada donor: kode lama vs baru |
| E10 | Rezim A: D-cache warisan + jendela saved-LR | Tanpa ram_test: fetch resident 4-way tertutup (brutal24 §5.1), tapi D-cache tidak dinyalakan crt0 sehingga keadaannya warisan preloader (brutal27 §1, §6); kontrol via saved-LR hanya di jendela len berhenti sesudah chunk 49971 sebelum 49972 (brutal9 §3). Seluruhnya gugur bila rezim B dipilih — pilihan host, bukan massa probabilitas | pilihan (bukan residu bila B dikunci) | Rezim sesi tercatat; bila B, event ini nol secara definisi |
| E11 | Maintenance cache-clean fault di VA gap/kode | `DCCIMVAC 0x2003B0` per chunk mendahului DMA (brutal24 §1, §3.3); peta MMU identitas 0–4 GiB RW+exec sesudah ram_test (brutal27 §6) menutup fault translasi di kode; perilaku miss-maintenance di silikon MT6833 dinilai dari prinsip Arm, bukan ukur (brutal24 §7) | terbuka kecil (kode tertutup) | Abort tepat di batas chunk sebelum DMA mulai vs sesudah |
| E12 | Literal pool/flag dibaca tak koheren selama loop | Chunk 49968 menimpa recv/IRQ/setup + literal pool `0x237510`, flag done `0x277230` poll `0x23749E` (brutal9 §3); nilai dinamis deskriptor/ctx/saved-register tidak diketahui offline. Di rezim B titik fetch pertama chunk 49965 mendahului semua itu (brutal24 §5.2) — event hanya hidup bila eksekusi kembali ke loop | terbuka, kondisional E14 | Derail di iterasi chunk ≥49968 vs kontrol tercapai di 49965 |
| E13 | Stack/BSS tertimpa sebelum K1 | Chunk 49971 `0x263400–0x273000` menimpa BSS awal + seluruh stack aktif (sp recv ≈`0x270E20`, saved LR ≈`0x270E3C`, brutal9 §2); loop tidak membaca saved frame, return path membacanya. Di bawah K1 ini milik 0,85, bukan S_b | terbuka (urutan tertutup) | Kontrol tercapai tapi return/stack tidak koheren |
| E14 | Kontrol tercapai tapi stream lanjut menimpa | Chunk 49972 `0x273000–0x282C00` menimpa ctx `0x2735B4`, deskriptor `0x2736B4`, TTBR `0x273BC0`, flag `0x277230/34/38` — derail paling mungkin menurut brutal9 §3. K1 mensyaratkan stream berhenti/diversi sebelum ini; kegagalan berhenti adalah event 0,85, bukan S_b | terbuka | Tahap chunk saat derail (49972 = E14); flag/deskriptor berubah di tengah poll |
| E15 | TTBR/TLB tak koheren sesudah kontrol | Tabel TTBR `0x273BC0` hanya dibaca walker saat TLB miss; blok VA 0–1 GiB resident selama loop (brutal9 §3). Menentukan hanya pada VA blok baru/exception sesudah K1 — di bawah K1 milik 0,85, di bawah K0 milik S_b | terbuka, partisi konvensi | Fault translasi sesudah kontrol vs sebelum |
| E16 | Recv selesai normal tanpa diversi | SHA di belakang semua gerbang; hash mismatch return `0xC0070004` melatch (brutal27 §7). Bukan gerbang menuju K1 — kegagalannya adalah tidak terdiversi sebelum recv selesai, sudah tercakup E14 | tertutup sebagai gerbang mandiri | Status akhir sesi vs kontrol tercapai |
| E17 | Balapan DMA vs fetch/data | Handler spin menunggu done sebelum setup chunk berikut memanggil cache-clean (brutal24 §5.2, brutal36 §2); actual dibaca sesudah done `0x235F88`. Urutan program menutup balapan di titik kontrol rezim B | tertutup | — |
| E18 | Mode tak terenumerasi | Perilaku HW tak terdokumentasi di luar E1–E17 (fabric, DEVAPC konfigurasi tahap DA1, revisi QMU MT6833 — kosong publik brutal35 §6). Residu definisi wajib memuatnya, kalau tidak daftar ini mengklaim exhaustiveness yang tidak dibuktikan | terbuka secara definisi | Hanya donor; tidak ada diskriminator offline |

Event yang **bukan** residu 0,85 di bawah konvensi
§1, dicatat agar tidak masuk lagi lewat pintu
belakang: signer (`g`); offset/build beda (`0,90`,
dikondisikan lolos — kegagalan karena build beda
tidak boleh dihargai lagi di 0,85); latch/framing/
short-read/ram_test gagal/platform_init hang
(`p(sesi)`, brutal27/31); queue stop/actual parsial
chunk gap (`p(QMU)`); clear-WP/tulis device/
active-LUN/alignment (`S_b`, brutal69); SLA/policy/
lock sebagai gerbang tulis (tidak ada di garpu-b,
brutal69 gerbang 3–5); penerimaan image boot
(`Q_DA`); associativity/core (4-way dua core,
brutal24 §5.1); chunk penyeberang counter-lebar
(jinak/menyatu QMU, brutal24 §4); WDT (mati,
brutal17 via brutal24/27); heap tertimpa (jinak,
E7); SHA (E16).

## 3. Partisi tegas ringkas

| Faktor | Miliknya | Batas yang diputuskan di sini |
|---|---|---|
| p(QMU) | done+actual penuh+queue hidup pada chunk BootROM/gap saja | actual parsial = gagal QMU; efek samping (E5/E6) dan chunk non-gap (E4/E7/E8) bukan QMU |
| p(sesi) | sampai boot_to diterima, termasuk rezim cache terpilih | traversal stream sesudah itu (E1/E3) bukan sesi |
| **0,85** | **E1–E9, E11–E15, E18** (E10 hanya bila rezim A tidak dikunci keluar; E16/E17 tertutup) | awal = konjungsi epistemik lolos, akhir = K1 usable |
| S_b | WP/device/active-LUN/argumen storage sesudah K1 | integritas stack/BSS/deskriptor/flag/TTBR **bukan** S_b di bawah K1 |
| Q_DA | penerimaan image saat boot sesudah storage tertulis | crash sebelum K1 adalah event 0,85; severity-nya milik H, bukan Q_DA |
| g / 0,90 | signer / kesamaan build | dikondisikan lolos; korelasi laten era-build tetap (brutal68 §3), daftar event tidak menyembuhkannya |

## 4. Dobel: terbukti, tertutup, terbuka

**Terbukti tumpang tindih (struktural, besar tak
teridentifikasi):**

1. **0,85 × S_DA lama.** Di garpu-b S_DA = 0,09
   menghargai ketiadaan pintu host yang premis
   kontrol sudah lewati (brutal68 §4, brutal69).
   Daftar ini menambah lapis kedua: bila K1 dipakai
   dan residu state brutal69 gerbang 10 tetap di
   S_b, E13–E15 dihargai dua kali. Salah satu
   harus kosong secara definisi.
2. **Kredit penutupan sesudah panel24.** 0,85 lahir
   panel24 sebagai pengisi residu rentang 15–30%
   (brutal68 §1); sesudah itu I-cache ditutup dua
   arah (brutal24), dispatcher/latch dituntaskan
   (brutal27), transport dipetakan (brutal31), dan
   kreditnya masuk p(sesi)/p(QMU) yang digeser
   berulang — 0,85 tidak pernah diturunkan ulang.
   Sebagian isi asal 0,85 karena itu sudah dibayar
   di faktor tetangga sementara penaltinya tetap
   di 0,85. Arah biasnya: 0,85 kini cenderung
   terlalu rendah untuk daftar §2, tapi besarnya
   tidak bisa dihitung karena isi asal tidak pernah
   ditulis.
3. **Traversal tak dimiliki (lubang, kebalikan
   dobel).** Di bawah bacaan temporal "lolos",
   E1/E3 tidak dihargai di mana pun. Konvensi §1
   menutup lubang dengan memindahkannya ke 0,85 —
   tapi itu berarti 0,85 panel24, yang lahir sebelum
   partisi ini, tidak bisa diklaim sudah memuatnya
   dengan harga yang benar.

**Tertutup oleh konvensi §1 (bukan oleh bukti
baru):** actual parsial/fase (ke p(QMU)); efek
samping gap (ke 0,85, keluar dari p(QMU)); state
integrity (ke 0,85/K1, keluar dari S_b); transport
pasca-boot_to (ke 0,85, keluar dari p(sesi));
build/signer (dikondisikan, keluar dari 0,85);
severity crash (ke H, keluar dari Q_DA/0,85 sebagai
probabilitas kedua).

**Tetap terbuka:** korelasi laten era-build
g×0,90×S_b×Q_DA (brutal68 §3, brutal71 §2) — daftar
event tidak mengubahnya; dependensi antar-event
E1–E18 (mis. E5 dan E6 berbagi penyebab fabric
yang sama, E13/E14/E15 berbagi sebab stream-lanjut
yang sama) sehingga `1 − P(gabungan)` tidak bisa
didekati produk marginal; dan E18 membuat
exhaustiveness tidak terbukti.

## 5. Titik tetap atau tak teridentifikasi; ΔU eksak

Definisi residu adalah identitas, bukan persamaan
titik tetap: `0,85 := 1 − P(∪E_i | lolos)` tidak
menentukan ruas kanan. Tidak ada umpan balik dari
0,85 ke probabilitas event-nya di bahan mana pun,
jadi tidak ada `x = f(x)` yang bisa diselesaikan.
Yang ada hanya plateau floor brutal68 §5: produk
`0,35×0,94×0,85×0,90 = 0,251685` → floor 25%;
0,85 boleh bergerak di **[0,8443093549,
0,8780817291)** tanpa mengubah floor, B, atau U.
Plateau itu menyembunyikan gerak, bukan
mengidentifikasi titik — 0,85 = 0,85 di dalam
plateau bukan bukti 0,85 benar.

Audit ini tidak menggeser titik apa pun:

```
ΔU = 0,00pp eksak
U  = 0,6176377227799%   B = 0,14025   (tetap)
```

Harga perubahan definisi bila panel kelak
menurunkan ulang (diagnostik, bukan usulan):
floor 24% → B = 0,13464, U = 0,5994903979311%
(Δ −0,0181473248488pp); floor 26% → B = 0,14586,
U = 0,6357850476287% (Δ +0,0181473248488pp).
Bahkan 0,85 = 1 hanya U = 0,6902270221751%
(brutal68 §5) — daftar event ini, sebersih apa pun
partisinya, tidak menyentuh vonis 60%.

## 6. Pengecualian eksplisit

- Enumerasi E1–E18 adalah enumerasi kelas dari
  laporan lama, bukan bukti formal exhaustiveness;
  E18 dinyatakan terbuka justru karena itu.
- E6 (abort asinkron/vektor exception DA1) dan
  penghuni SRAM E7 tidak diaudit di bahan yang
  dibaca; keduanya dicatat sebagai celah cakupan,
  bukan temuan mekanisme.
- Semua offset/chunk milik build acuan
  `fd05df0a…`; build unit bisa beda (0,90).
- Nol uji perangkat; diskriminator donor adalah
  interpretasi keadaan, keputusan dan eksekusi di
  tangan panel/user, jangan unit brick/HP
  satu-satunya.

**Vonis akhir brutal72: dengan konvensi batas §1 —
lolos sebagai konjungsi epistemik signer/build/
sesi/perilaku-QMU, p(QMU) sempit done+actual gap,
p(sesi) berhenti di boot_to diterima, kontrol
bersih = K1 usable — faktor 0,85 terdefinisi
sebagai residu daftar event E1–E18: traversal
carveout/power/transport, efek samping dan abort
tulis gap, penerimaan tulis kode SRAM, fetch/
maintenance koherensi, dan integritas
stack/BSS/deskriptor/flag/TTBR sampai K1, plus
mode tak terenumerasi. Partisi itu menutup dobel
actual-parsial, state-vs-S_b, dan transport-vs-sesi
secara konvensi, membuktikan tumpang tindih
historis kredit penutupan pasca-panel24 dan
dobel-penalti S_DA lama, dan menutup lubang
traversal yang tak dimiliki faktor mana pun.
Nilainya tetap tak teridentifikasi — bukan titik
tetap, hanya plateau floor [0,844309, 0,878082) —
karena probabilitas/dependensi event dan massa
E18 tanpa denominator offline. ΔU eksak 0,00pp,
U tetap 0,6176377227799%, B tetap 0,14025.
Keyakinan tinggi pada partisi/definisi (teks
laporan dikutip); keyakinan sedang pada kelengkapan
kelas event (E18 terbuka secara definisi).**
