# Brutal69 — S_DA kondisional garpu asal (b): audit gerbang storage DA1 — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
langkah eksploitasi. Bahan: brutal68 (definisi asal B =
kontrol bersih wrap boot_to = eksekusi konteks DA1;
0,85 tanpa daftar event), brutal65 + panel65 (stack
storage DA1 terinit+tervtable, pulau call-graph, handler
nol tepi storage, library generik nol caller), brutal64
(produk B·S_DA·Q_DA, sensitivitas), brutal67 (Q_DA
placeholder, W*/H). Verifikasi ulang run ini ke binary
lokal `MT6833_2.bin` sha256 `fd05df0a…3d02`, DA1 file
`0x39DC` VA `0x200000` len 334360: disassembly Thumb
capstone fungsi kunci, scan BL (9194 site, cocok
brutal65), scan literal/string. Ini audit reachability
struktural, bukan panel: tidak ada titik digeser.

## Vonis

**Di garpu asal (b), jalur tulis storage secara
struktural ADA dan lengkap di image DA1, dan tidak ada
gerbang otorisasi kedua yang menutupnya: SLA hanya
gerbang registrasi DA2, policy hanya di library generik
mati, lock/ARB hanya gerbang boot (Q_DA), bukan gerbang
tulis. S_DA = 0,09 karena itu tidak bisa dipertahankan
sebagai kondisional pada eksekusi konteks DA1 — angka
itu menghargai ketiadaan pintu host pra-SLA, persis
peristiwa yang premis garpu (b) sudah lewati
(dobel-penalti brutal68 §4). Sisa S_DA|b murni
reliabilitas state/HW: kegagalan clear-WP yang tidak
dikondisikan sukses sesi, kegagalan tulis device di
bawah vtable, dan kelayakan state/argumen yang partisinya
vs 0,85 belum pernah ditulis. Tidak satu pun punya
denominator offline, jadi titik/rentang numerik
S_DA|b TAK TERIDENTIFIKASI dari bukti — yang defensible
hanya urutan (kelas mendekati 1 dikurangi residu, jauh
di atas 0,09), batas atas 1, dan tabel sensitivitas §4.
Panel yang mau memasang angka wajib melabelinya
placeholder judgment berdaftar event, sekelas 0,85/Q_DA,
dan memutuskannya bersama garpu + 0,85 (§5). ΔU audit
ini eksak 0,00pp; U tetap 0,6176377227799%.**

Definisi kondisional yang diaudit, dinyatakan eksplisit
karena panel belum menguncinya: S_DA|b = P(storage
tertulis berguna | kontrol eksekusi bersih di konteks
DA1 tercapai sesudah dispatcher jalan, build acuan).
Kondisi itu sudah memuat g, p(QMU), p(sesi), 0,85,
0,90 di dalam B — gerbang yang sudah dihargai di sana
tidak boleh dihargai lagi di S_DA|b.

## 1. Pulau call-graph dibaca dari garpu (b)

Brutal65 membuktikan call-graph DA1 dua pulau: pulau
bawah (init→probe→blkdev→vtable→driver) hidup dan
terinit tiap sesi; pulau atas (20 handler host) nol tepi
ke pulau bawah selain life-cycle ctrl-9 konstan
(`0x202FC4`, `r1=9` di `0x202FEC`, diverifikasi ulang);
library download/storage generik ada di image tapi nol
caller BL dan nol registrasi (scan run ini: `0x201E40`,
`0x201F78`, `0x201FBC`, `0x202018`, `0x20895C`,
`0x208A38`, `0x208A94`, `0x208B00`, `0x208B6C`,
`0x208D80` semuanya nol caller BL langsung).

Di garpu (a) boot_to/DA2, ketiadaan tepi itu adalah
gerbangnya. Di garpu (b) bacaan itu terbalik: tepi yang
hilang adalah persis yang digantikan premis kontrol
eksekusi. Yang menentukan S_DA|b bukan lagi "apakah
host punya pintu", melainkan "apakah pulau bawah
lengkap, terinit, dan tanpa gerbang internal". Tiga
temuan brutal65 yang di garpu (a) tidak memberi massa
menjadi penentu di garpu (b): stack dibangun sendiri
DA1 sebelum dispatcher, vtable terisi nyata, dan
kegagalan membangunnya = hang sebelum dispatcher
sehingga terkondisi oleh sukses sesi.

## 2. Audit gerbang per gerbang

| # | Gerbang | Vonis di garpu (b) | Bukti |
|---|---|---|---|
| 1 | Reachability host/handler | tidak relevan — digantikan premis kontrol | §1; handler nol tepi + library nol caller (brutal65 §3, scan ulang run ini) |
| 2 | Init storage / state warisan | **terbuka, terkondisi sesi** | init `0x20895C`: pasang ops hba `0x207940(0,0)` → probe `0x206B90`; probe gagal (r0≠0, `0x208984`) → blkdev tidak diregistrasi, init return error → assert-hang platform sebelum dispatcher (brutal65 §2). Probe sukses → memset+isi blkdev `0x276244` (type 3, blksz `0x1000`, ctx `0x275244`, `+0x1C=0x20892D`, `+0x20=0x208945`, literal pool `0x208A18` diverifikasi) → `register_blkdev 0x209104` (caller tunggal `0x2089C0`) → clear-WP. Dispatcher jalan ⇒ rantai ini sudah sukses; warisan preloader tidak dibutuhkan (tertimpa relokasi+BSS, brutal65 §2) |
| 3 | SLA | **bukan gerbang DA1** | DA1 tidak punya handler/registry SLA; latch `0x273DC8` literal hanya 2 site, keduanya dispatcher (`0x2031F0`, `0x2032FC`, scan ulang). Wrapper blkdev `0x20892C/0x208944`, chunker `0x20780E/0x207862`, interface `0x208A94/0x208B00` tidak membaca latch/SLA apa pun (disassembly run ini: hanya cek null ops, alignment, active-LUN). String "DA SLA Customer Disabled." ada di image DA1 `0x23CEC0` tanpa literal xref — sisa library bersama. SLA murni gerbang registrasi handler tulis DA2 (registry besar caller tunggal handler SLA, brutal65 §4). Di garpu (b) SLA tidak perlu dihargai di mana pun; ia bypass oleh definisi, bukan oleh bukti baru |
| 4 | Policy partisi (dl_forbidden / hash_binding / need verification) | **hanya di lapis cmd mati** | string policy ada di DA1 (`0x23C28F`, `0x23C2BC`, `0x23C2EE`, `0x23C161`) tanpa literal xref run ini; library pemiliknya nol caller/nol registrasi (brutal65 §3, brutal14 §4: policy tak pernah 1 pun di DA2). Jalur blkdev/vtable/interface yang diaudit tidak memuat cek policy. Sisa policy yang nyata — image harus lolos img_auth/AVB saat boot — adalah Q_DA G2 (brutal67), bukan S_DA |
| 5 | Lock / seccfg / ARB | **gerbang boot, bukan gerbang tulis** | nol cek lock/seccfg/ARB di wrapper/chunker/interface DA1 (disassembly run ini). Lock menentukan penerimaan image saat boot (Q_DA G2/G4 brutal67) dan RPMB ber-kunci; partisi LU biasa tidak punya otorisasi per-partisi di jalur host-controller ini. W* brutal67 memang tidak menulis RPMB/preloader/GPT |
| 6 | Write-protect UFS | **residu nyata, tak terkondisi sesi** | clear-WP `0x2088B8` dipanggil init `0x2089E2` untuk tiga LU, tapi kegagalannya hanya dilog — init tetap return sukses (`0x2089E6–0x208A04`). Sesi jalan tidak membuktikan WP terbuka. Bila entri WP aktif dan clear gagal (mis. counter RPMB habis), tulis ke range terproteksi gagal di device. Keadaan WP/counter unit tak terbaca offline; nol denominator. Ini residu S_DA|b yang paling konkret |
| 7 | Active-LUN / section | terbuka struktural, soal pengetahuan argumen | `[hba+0x134]` diset −1 sesudah probe (`0x208980`); interface `0x208A94/0x208B00` menolak −1; switch-section `0x208A38` adalah kode yang mengisinya (pemetaan 1/2/3→0/1/2, disassembly run ini). Di bawah premis eksekusi, state ini bisa ditetapkan; memilih section/offset yang benar adalah pengetahuan layout — scatter=GPT acuan diketahui (brutal67), variasi layout unit masuk Q/W0, bukan gerbang otorisasi |
| 8 | Driver di bawah vtable | hidup, daun tak teraudit penuh | hba ops `+0x194/+0x198` diisi `0x2078B8` (literal `0x207671/0x207711`) sebelum probe; chunker hanya cek non-null lalu memanggil per potongan `0x2000` blok. Link/LU terbukti oleh probe+fDeviceInit yang terkondisi sesi; state machine SCSI/UPIU di bawahnya dipetakan antarmuka saja (pengecualian brutal65 §8 tetap). Kegagalan tulis spesifik device/media = residu HW tanpa denominator. Stack yang sama menulis di DA2 pasca-SLA — mekanisme terbukti kelas lapangan, frekuensinya tidak |
| 9 | Alignment / chunking | disiplin argumen, bukan gerbang | blksz `0x1000`; cek alignment 12-bit di `0x20796C/0x2079E8`; dispatch generik `0x209138` (`bx [struct+0x1C]`) / `0x20914A` (`bx [struct+0x20]`) tanpa gerbang tambahan (diverifikasi ulang) |
| 10 | Integritas state saat kontrol tercapai (stack/BSS/cache/buffer) | **tak terpartisi vs 0,85** | brutal65: BSS/stack belum tertimpa pada chunk kontrol; brutal68: 0,85 tidak punya daftar event, jadi tidak bisa dibuktikan apakah "kontrol bersih" sudah memuat state utuh+buffer koheren atau hanya PC. Bila hanya PC, residu ini milik S_DA|b; bila eksekusi usable utuh, milik B. Audit tidak bisa membagi tanpa definisi panel |
| 11 | Build / offset acuan | sudah dihargai 0,90, berkorelasi laten | semua offset milik build `fd05df0a…`; 0,90 menghargai kesamaan build tapi berkorelasi era dengan g/S_DA/Q_DA (brutal68 §3) — tidak boleh dihargai ulang di S_DA|b |
| 12 | Strap eMMC vs UFS | terkondisi sesi, inferensi unit | strap memilih ops UFS `0x238FAC` vs eMMC `0x238FCC` di platform_init; unit UFS adalah inferensi brutal40/65. Cabang eMMC punya stack sejajar; bukan gerbang tambahan yang teridentifikasi |
| 13 | Counter clear-WP / configure-LU | ledger H, bukan S | paparan otonom sesi (brutal66/67 G4); terjadi juga di sesi gagal, tidak didiskonkan ke S_DA|b |

Ringkasnya: gerbang otorisasi (SLA, policy, lock)
semuanya berada di lapis yang premis garpu (b) tidak
lewati — registry DA2, library cmd mati, boot ROM/LK.
Di lapis yang benar-benar menulis (blkdev→vtable→
hba ops→driver) cek yang ada hanya null-ops, alignment,
dan active-LUN. Yang tersisa bukan izin, melainkan
keandalan: WP, device, dan integritas state.

## 3. Penurunan S_DA|b: struktural terbuka, numerik tak teridentifikasi

S_DA|b = 1 − P(residu), residu = {clear-WP gagal dan
range terproteksi} ∪ {tulis device gagal di bawah
vtable} ∪ {state/argumen tak layak yang belum dihargai
0,85}. Ketiga himpunan tidak punya denominator:
keadaan WP/counter unit anonim tak terbaca, frekuensi
kegagalan tulis stack DA tidak pernah diukur ledger,
dan partisi event 0,85 tidak pernah ditulis (brutal68).
Memberi titik — termasuk mengutip kelas p(link UFS)
brutal40/42 sebagai angka — akan mengarang: link sudah
terkondisi sukses sesi di kondisional ini, jadi
p(link) pun bukan residu yang tepat, hanya penunjuk
kelas.

Yang defensible dinyatakan:

1. **Urutan**: S_DA|b jauh di atas 0,09. Mempertahankan
   0,09 di garpu (b) berarti menghargai ketiadaan pintu
   host dua kali (sekali di B/0,85 sebagai harga
   memperoleh kontrol, sekali di S_DA).
2. **Batas**: S_DA|b ≤ 1, dan < 1 secara struktural
   karena residu WP/device nyata (gerbang 6/8) — bukan
   kepastian.
3. **Kelas**: reliabilitas state/HW kondisional, bukan
   reachability. Justifikasi panel11 (init tak
   diketahui) dan justifikasi panel65 (reachability
   pra-SLA) keduanya tidak berlaku di garpu ini.
4. Rentang asal 0,04–0,15 mati di kedua garpu (panel65
   untuk (a), audit ini untuk (b)).

## 4. Aritmetika eksak dan sensitivitas (bukan usulan geser)

Baseline tidak digeser audit ini: B = 0,14025,
Q_DA = 0,36, S_DA buku 0,09, U = 0,6176377227799%,
ΔU = 0,00pp. Kemiringan brutal64/65: U(%) =
0,16395460156 + 5,04092356911·S_DA (B, Q ditahan).
Bila panel kelak mengganti S_DA dengan titik garpu-(b)
S_b sambil menahan B/Q — hanya sah bila 0,85
didefinisikan ulang bersamaan, §5 — harganya:

| S_b | U | ΔU vs kini |
|---|---|---|
| 0,50 | 2,6844163861150% | +2,0667786633351pp |
| 0,70 | 3,6926010999370% | +3,0749633771571pp |
| 0,80 | 4,1966934568480% | +3,5790557340681pp |
| 0,90 | 4,7007858137590% | +4,0831480909791pp |
| 0,95 | 4,9528319922145% | +4,3351942694346pp |
| 1,00 | 5,2048781706700% | +4,5872404478901pp |

Bahkan S_b = 1 hanya U 5,20%: garpu (b) memperbaiki
koherensi ledger dan menaikkan U beberapa pp, tidak
menyentuh vonis 60% (brutal64: B, S, Q ketiganya wajib
>0,5993; B dan Q tetap di bawah). Angka tabel adalah
harga keputusan panel, bukan temuan audit.

## 5. Yang wajib diputuskan panel bersama

1. **Garpu definisi B secara eksplisit.** (b) asal
   panel24 (kontrol wrap = eksekusi DA1) atau (a) label
   panel65 (boot_to/DA2). Audit ini + brutal68
   menunjukkan (b) adalah definisi yang faktor-faktor B
   (p(QMU), 0,85) sebenarnya hargai; memilih (a)
   menuntut B|DA1 diturunkan ulang tanpa wrap dan SLA
   dihargai eksplisit. Diam = dobel-penalti atau
   salah-harga terus berjalan.
2. **Daftar event 0,85 dan partisinya vs S_DA|b.**
   Khususnya: "kontrol bersih" termasuk integritas
   stack/BSS/cache/buffer dan timing pasca-dispatcher,
   atau hanya PC? Jawaban itu menentukan isi residu
   S_DA|b (gerbang 10) dan apakah tabel §4 boleh dipakai
   dengan B ditahan.
3. **Bentuk S_DA|b di buku.** Tiga pilihan sah: (i)
   placeholder judgment berdaftar event residu
   (WP/device/state) dengan label bukan-posterior,
   sekelas 0,85/Q_DA; (ii) tak teridentifikasi +
   sensitivitas saja, U dilaporkan sebagai skenario
   kondisional garpu, bukan titik tunggal; (iii) tetap
   0,09 hanya bila panel memilih garpu (a) dan
   menurunkan B ulang. Tidak sah: titik S_b baru dengan
   B/0,85 ditahan tanpa definisi ulang.
4. **Korelasi era-build** g × 0,90 × S_DA|b × Q_DA
   (brutal68 §3) dinyatakan dalam penurunan bersama,
   bukan empat marginal dikalikan diam-diam.
5. Q_DA tidak berubah oleh garpu: batas S (tulis
   berhasil) vs Q (boot berguna) brutal66/67 tetap.

## 6. Pengecualian eksplisit (99%)

- Nol uji perangkat; keadaan WP/counter/LU/media unit
  anonim tidak terbaca offline. Daun driver di bawah
  vtable dipetakan antarmuka+dispatch, bukan state
  machine penuh (warisan brutal65 §8).
- Scan BL/literal linear tidak menutup pemanggilan
  pointer tak langsung secara formal; klaim gerbang
  adalah "nol cek SLA/policy/lock di jalur yang
  didisassembly + nol xref literal", bukan bukti formal
  ketiadaan di seluruh image.
- Timing kontrol pasca-dispatcher adalah bagian
  definisi kondisional §Vonis; kontrol yang tercapai
  sebelum platform_init adalah kondisional lain yang
  panel harus definisikan bila dimaksud.
- Offset milik build acuan `fd05df0a…`; build unit bisa
  beda (0,90).

**Vonis akhir brutal69: di garpu asal (b) — kontrol
bersih wrap = eksekusi konteks DA1 — jalur tulis
storage ada, lengkap, terinit dan tervtable sebelum
dispatcher, dan audit gerbang per gerbang ke binary
DA1 lokal tidak menemukan gerbang otorisasi kedua:
SLA hanya registrasi DA2, policy hanya library cmd
mati nol caller, lock/ARB hanya gerbang boot di Q_DA;
di jalur blkdev→vtable→driver ceknya hanya null-ops,
alignment, active-LUN. S_DA = 0,09 karena itu
dobel-penalti di garpu ini dan tidak defensible sebagai
kondisionalnya. Sisa S_DA|b adalah residu
WP/device/integritas-state tanpa denominator —
struktural terbuka kelas mendekati 1 dikurangi residu,
numerik tak teridentifikasi; titik apa pun adalah
placeholder judgment yang wajib diputuskan panel
bersama pilihan garpu dan daftar event 0,85.
Sensitivitas: S_b = 0,9 → U 4,7007858137590%
(+4,0831480909791pp), S_b = 1 → U 5,2048781706700%;
vonis 60% tak tersentuh. ΔU audit eksak 0,00pp, U tetap
0,6176377227799%, B tetap 0,14025. Keyakinan tinggi
pada peta gerbang (disassembly+scan run ini); keyakinan
sedang pada kelas residu (struktur, bukan frekuensi).**
