# Brutal36 — Decode ulang handler QMU DA1 vs datasheet MT7623N (30 Des 2026)

Offline read-only, HP tidak disentuh, tanpa PoC/payload/prosedur
eksekusi, anonim tanpa token/login privat. Binary `MT6833_2.bin`
sha256 `fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`
(dihitung ulang run ini, cocok). DA1 file `0x39DC`, VA `0x200000`,
len `0x51A18`. Acuan: brutal35-qmu-publik (datasheet MT7623N bab 12:
QISAR `0xC00` bit25 RxQ_ERR/26 RxEP_ERR/27 TxQ_ERR/28 TxEP_ERR,
RQEIR `0xC90`, DMA_CNTL `0x204` bit8 BUSERR, PSPG Mentor terminate
pada bus error), brutal24-wrap-gerbang §3, brutal25-qmu-decerr.
Semua offset di bawah disassembly Capstone Thumb-2 sendiri run ini
atas DA1; sapu literal seluruh DA1 untuk kata `0x11200xxx` +
sapu konstruksi `add.w/mov.w #0x1120…`.

**VONIS: handler DA1 MEMBACA dan MEMBERSIHKAN bit error QISAR
25–28 serta register error-indication-nya, tapi tidak pernah
memulihkan queue-nya. Interrupt error ditelan di tiga titik persis:
(1) W1C QISAR tanpa syarat di awal handler, sebelum decode;
(2) cabang per bit yang hanya menulis balik
`indication & ~mask` tanpa resume/stop/flag — kecuali bit25 yang
menyetel satu flag software, dan flag itu terbukti spesifik ZLP,
bukan disconnect; (3) gerbang keluar handler yang hanya menerima
bit done {0,1,2,3,8,9,10,11}, selain itu spin lagi menunggu QISAR
nonzero berikutnya. DMA_CNTL/BUSERR tidak pernah dibaca jalur QMU;
satu-satunya akses DMA_CNTL di DA1 adalah jalur HSDMA Mentor
non-QMU, dan di sana pun BUSERR tidak pernah dicek — hanya DMAEN
yang di-poll. Decode ini mengkonfirmasi sisi software brutal24/35
persis dan mengoreksi dua labelnya (bit25/flag, pengelompokan
bit27–31), tapi tidak memberi bukti HW baru: p(QMU) tidak digeser
run ini, gerbang tetap donor-only.**

## 1. Dua handler, decode identik

Ada dua salinan decode QISAR di DA1, bukan satu:

- **Handler spin `0x235E60`** — caller `0x23611A` (kirim chunk QMU
  `0x2360F8`, caller `0x2371DE`/`0x23725A`) dan `0x2374A8`
  (recv besar `0x237440`, jalur boot_to brutal24). Spin internal
  sampai done.
- **Dispatcher `0x236834`** — caller `0x2370D6` (loop tunggu
  enumerasi), `0x2373A6`/`0x237416` (recv kecil `0x237338`),
  `0x237A64` (loop poll berbatas). Baca IntrUSB `0x1120000A`,
  IntrTX `0x11200002`, IntrRX `0x11200004` (W1C masing-masing
  `0x23683C–54`), lalu QISAR bila nonzero (`0x236856–5A`, nol =
  lewati ke pemrosesan MUSB `0x236960`), decode yang sama persis
  `0x236868–956`, set flag done bila ada bit done
  (`0x236958–5E`), lalu proses disconnect/endpoint MUSB. Tidak
  spin; pemanggil yang mengulang.

Keduanya berbagi pool register yang sama kelasnya (handler spin
pool `0x235F4C–84`, dispatcher pool `0x236A1C–6C`): QISAR
`0x11200C00`, RQEIR `0x11200C90`, `0x11200C94`, REPEIR
`0x11200CA0`, `0x11200CA4`, `0x11200CB0`, `0x11200CB4`, TEPEIR
`0x11200CC0`, `0x11200CC4`, `0x11200C70`, `0x11200C74`,
`0x11200C60`, `0x11200C64`, flag `0x277238`, flag done `0x277230`.
Sapu literal DA1: tiap alamat `0x11200Cxx` itu muncul tepat dua
kali (dua pool ini), kecuali `0x11200C08/C0C/C98/CA8/CB8/CC8`
yang hanya di fungsi enable (§4) dan `0x11200C00` juga hanya di
dua pool handler. Nol referensi lain ke wilayah QMU di DA1.

## 2. Handler spin langkah demi langkah (`0x235E60`)

```
235E62  ldr r2,[pc,#0xE8]      ; r2 = 0x11200C00 QISAR
235E64  ldr r3,[r2]            ; spin sampai QISAR != 0
235E66  cmp r3,#0 / beq 235E62
235E6A  str r3,[r2]            ; W1C: tulis balik SELURUH snapshot
235E6C  adds r2,#4             ; 0x11200C04 QIMR
235E6E  ldr r2,[r2]
235E70  bic.w r3,r3,r2        ; r3 &= ~QIMR (bit ter-mask dibuang dari decode)
```

Titik telan pertama ada di `0x235E6A`: W1C membersihkan semua
bit yang menyala pada snapshot — done, error 25–28, empty 16/17,
juga bit yang tidak pernah didecode (4–7, 12–15, 18–24 termasuk
bit24 RxBEQ_ERR datasheet, 29–31) — sebelum satu pun diuji.
Sesudah instruksi ini, satu-satunya salinan informasi error
adalah r3 di register dan register indication §3; QISAR sendiri
sudah bersih. Bila bit error menyala bersamaan dengan done,
keduanya dibersihkan dalam tulis yang sama dan handler keluar
lewat jalur done tanpa jejak di QISAR.

Decode done `0x235E74–AC`, konsisten persis brutal24 §3.3:

- `lsls r0,r3,#0x16` (`0x235E74`): tanda = bit9. `ite pl`:
  bit9=0 → `ubfx r2,r3,#8,#1` (r2 = bit8); bit9=1 → `mov r2,#1`.
  Jadi r2 awal = bit8 OR bit9 (R0/R1 done).
- `tst` berurutan `0x400` bit10 (`0x235E7E`), `0x800` bit11
  (`0x235E86`), `#1/#2/#4/#8` bit0–3 (`0x235E8E–AC`): ada yang
  menyala → r2=1.
- Himpunan done final **{0,1,2,3,8,9,10,11}** = T0–T3 + R0–R3
  pada peta QISAR MT7623N. Tidak ada bit done queue 4–7
  (4–7/12–15) — konsisten init yang hanya mengaktifkan queue
  1–4 (§4) dan resume yang mengalamati RQCSR/TQCSR queue 0–3
  (`0x235FA8`: RX `(ep+0x1120080)<<4` = `0x11200810+16*(ep-1)`,
  TX `(ep+0x112009F)<<4` = `0x11200A00+16*(ep-1)`, nilai tulis
  `2` = RESUME, bukan START).

Decode error/empty, urutan persis di kode (bukan urutan nomor
bit): **25, 27, 26, 28, 17, 16**.

| Bit QISAR | Arti MT7623N | Uji di handler | Aksi persis |
|---|---|---|---|
| 25 | RxQ_ERR_INT | `lsls r1,r3,#6; bpl` `0x235EAE–B0` | §3: RQEIR `0xC90` dibaca, flag ZLP mungkin disetel, writeback |
| 27 | TxQ_ERR_INT | `lsls r4,r3,#4` `0x235EE6` | `0xCB0 &= ~[0xCB4]` `0x235EEA–F6` |
| 26 | RxEP_ERR_INT | `lsls r4,r3,#5` `0x235EF8` | `0xCA0 &= ~[0xCA4]` (REPEIR) `0x235EFC–F08` |
| 28 | TxEP_ERR_INT | `lsls r0,r3,#3` `0x235F0A` | `0xCC0 &= ~[0xCC4]` (TEPEIR) `0x235F0E–1A` |
| 17 | RxQ_EMPTY | `lsls r1,r3,#0xE` `0x235F1C` | `0xC70 &= ~[0xC74]` `0x235F20–2C` |
| 16 | TxQ_EMPTY | `lsls r3,r3,#0xF` `0x235F2E` | `0xC60 &= ~[0xC64]` `0x235F32–3E` |

Koreksi label brutal24 §3.3: "bit27–31 → bersihkan mask QMU
`0xC60–CC4`" tidak tepat pengelompokannya. Yang dibersihkan
adalah register indication di `0xC60/C70/C90/CA0/CB0/CC0` dengan
mask pasangannya di `+4`; bit29–31 tidak diuji sama sekali;
bit16/17 adalah empty, bukan error. Arah akibat software-nya
tidak berubah.

Gerbang keluar, titik telan ketiga:

```
235F40  cmp r2,#1
235F42  bne 0x235E62           ; bukan done -> spin QISAR lagi
235F44  ldr r3,[pc,#0x3C]      ; 0x277230
235F46  str r2,[r3]            ; flag done = 1
235F48  pop {r4,r5,pc}
```

Nol timeout, nol penghitung putaran, nol baca RQCSR/TQCSR
ACTIVE/STOP, nol resume di dalam handler. Interrupt error-saja
(25–28 tanpa done) menghasilkan persis: W1C QISAR, writeback
indication, lalu spin di `0x235E62–68` menunggu QISAR nonzero
berikutnya. Bila HW berhenti sesudah error itu (filosofi
stop-pada-error datasheet brutal35 §1, terminate HSDMA §2),
QISAR tetap nol dan spin ini tidak pernah keluar; recv besar
tidak pernah kembali untuk memeriksa flag apa pun, WDT mati
(brutal17). Ini mekanisme fatal cabang (c2) yang sekarang
terpetakan instruksi demi instruksi, bukan lagi ringkasan.

## 3. Bit25 dan flag `0x277238`: spesifik ZLP, bukan disconnect

Cabang bit25 handler spin `0x235EB2–E4` (dispatcher salinan
`0x2368A6–E2`):

```
235EB2  ldr r4,[pc,#0x9C]      ; 0x11200C90 RQEIR
235EB4  ldr r0,[pc,#0x9C]      ; 0x11200C94 (mask pasangan RQEIR)
235EB6  ldr r5,[pc,#0xA0]      ; 0x277238 flag
235EB8  ldr r1,[r4]            ; RQEIR
235EBA  ldr r0,[r0]            ; mask
235EBC  bic.w r0,r1,r0         ; r0 = RQEIR & ~mask
235EC0  ldr r1,[r5]            ; flag lama
235EC2  tst r0,#0x01000000     ; bit24
235ECA  tst r0,#0x02000000     ; bit25
235ED2  tst r0,#0x04000000     ; bit26
235EDA  tst r0,#0x08000000     ; bit27 -> ada yang menyala: r1=1
235EE2  str r1,[r5]            ; flag = lama OR (bit24-27 RQEIR)
235EE4  str r0,[r4]            ; RQEIR = RQEIR & ~mask
```

RQEIR per datasheet brutal35: field per queue di byte terpisah —
ZLP_ERR bit31–24, HDR_ERR, LEN_ERR, GPD_CSERR. Handler hanya
menguji bit24–27, yaitu field ZLP untuk queue 0–3. Jadi flag
`0x277238` disetel **hanya** oleh ZLP queue 0–3 yang lolos mask
`0xC94`; error LEN/CS/HDR pada bit25 yang sama tidak menyetel
flag apa pun. Label "flag disconnect" brutal24 gugur; brutal35
sudah mengoreksi bit25 menjadi RxQ_ERR, run ini mempersempit
flag-nya menjadi ZLP-spesifik. Bukti silang dari fungsi enable
RX `0x235E00` (§4): yang di-unmask di `0x11200C98` (RQEIR+8)
adalah bit `q-1`, `8+q-1`, `24+q-1` — tiga field error per
queue di offset byte 0/8/24, field byte 16 (HDR, wimax only
menurut datasheet) tidak di-unmask. Pemetaan field handler dan
enable konsisten satu sama lain tanpa meminjam datasheet.

Pemakai flag:

- Recv kecil `0x237338`: poll flag done `0x277230`
  (`0x2373A0`), panggil dispatcher (`0x2373A6`), bila flag ZLP
  ==1: bersihkan flag (`0x2373B4`), RESUME RX (`0x23739C` →
  `0x235FA8` r1=1), poll lagi. Ini satu-satunya resume
  sesudah error di seluruh jalur QMU DA1, dan pemicunya ZLP —
  error yang menurut datasheet justru tidak menghentikan HW.
- Recv besar `0x237440`: flag hanya diperiksa **sesudah**
  handler spin kembali (`0x2374AC–B0`), yaitu sesudah done
  sudah terjadi; bila flag==1, flag dibersihkan (`0x2374B6`),
  RESUME ditulis (`0x2374BA`), lalu poll flag done yang sudah
  1 dan lanjut ke actual (`0x23749E–C2`). Resume di sini
  sesudah-fakta, tidak bisa menyelamatkan chunk yang berhenti
  tanpa done karena handler tidak pernah kembali untuk
  mencapainya.
- Cabang 26/27/28/17/16 tidak menyetel flag, tidak resume,
  tidak stop. Nol caller resume lain: sapu DA1, `bl 0x235FA8`
  hanya di `0x23739C`, `0x23749A` (resume awal chunk recv
  besar), `0x2374BA`.

Semantik arah mask `+4`/`+8` tidak bisa diputuskan dari binary
saja: handler menulis balik `indication & ~[X+4]` persis,
enable menulis bit field ke `[X+8]`. Apakah `[X+4]` bit=1 berarti
"ter-mask" (yang dibersihkan handler adalah indication ter-mask,
yang tak ter-mask tertinggal sticky) atau "ter-enable" (handler
membersihkan yang ter-enable) adalah soal definisi register
MT6833 yang tidak ada di bahan publik; efek operasional handler
di atas tidak bergantung pada pilihan itu. Dicatat sebagai
inferensi terbuka, bukan fakta.

## 4. Init/enable: error bit memang di-unmask, empty di-mask lagi

Init QMU `0x236264` (flag sekali `0x277234`, caller
`0x236508`/`0x237A7C`/`0x237AC2`): panggil `0x236228` lalu loop
q=1..4 RX enable `0x235E00` + TX enable `0x236160`.

- `0x236228`: per q, descriptor RX `0x235DD4` menulis basis ring
  ke RQSAR `0x11200814+16*(q-1)`, USBGCSR `0x11200B00` |=
  `1<<(15+q)` (QUE_EN_RX bit16–19); descriptor TX `0x236124`
  menulis TASAR `0x11200A04+16*(q-1)`, USBGCSR |= `1<<(q-1)`
  (QUE_EN_TX bit0–3). QMU mengontrol keempat queue RX+TX;
  jalur HSDMA §5 adalah jalur terpisah untuk endpoint non-QMU/
  cadangan, bukan jalur recv besar.
- RX enable `0x235E00` (q=r0, 1–4): QCR0 `0x11200800` |=
  `1<<(q-1)` (`0x235E12–1A`); tulis `0x11200C08` =
  `(0x100<<(q-1)) | 0x06000000 | 0x20000` (`0x235E1C–2C`) =
  bit done R(q-1), bit25, bit26, bit17; tulis `0x11200C0C` =
  `0x20000` bit17 (`0x235E2E–34`); tulis `0x11200C98` =
  bit `q-1 | 8+q-1 | 24+q-1` (`0x235E36–40`); tulis
  `0x11200CA8` = `1<<(q-1)` (`0x235E42–44`); tulis RQCSR
  `0x11200810+16*(q-1)` = 1 START (`0x235E46`).
- TX enable `0x236160` (jalur r1≠1): QCR0 |= `1<<(15+q)`
  (`0x236180–84`, bit16–19); `0x11200808` |= `0x1000000<<(q-1)`
  (`0x236186–90`); tulis `0x11200C08` = bit done T(q-1) |
  `0x18000000` bit27,28 | `0x10000` bit16 (`0x236192–9E`);
  tulis `0x11200C0C` = `0x10000` bit16 (`0x2361A0–A2`); tulis
  `0x11200CB8` = bit `q-1 | 8+q-1 | 16+q-1` (`0x2361A4–B8`);
  tulis `0x11200CC8` = `1<<(q-1)` (`0x2361BA–BC`); tulis TQCSR
  `0x11200A00+16*(q-1)` = 1 START (`0x2361BE`).

Inferensi register (label tegas): `0xC04` QIMR dibaca handler
sebagai mask yang di-bic; DA1 tidak pernah menulis `0xC04`
langsung, hanya menulis `0xC08`/`0xC0C` absolut per queue.
Pola itu hanya masuk akal bila `0xC08`/`0xC0C` adalah pasangan
mask-clear/mask-set (tulis-1-untuk-mengubah), dan urutan
tulisnya memberi hasil akhir: done T0–T3/R0–R3 dan error
25/26/27/28 ter-unmask, empty 16/17 di-unmask lalu di-mask lagi
oleh tulisan `0xC0C` sesudahnya. Himpunan decode handler §2 =
himpunan ter-unmask ini + cabang empty yang secara konfigurasi
init mati (bit empty yang menyala di QISAR raw tetap di-W1C,
lalu dibuang `bic QIMR` sebelum uji empty). Bila tafsir
mask-clear/set ini salah, yang gugur hanya label konfigurasinya;
urutan tulis dan nilai persisnya fakta binary.

Konsekuensi untuk gerbang: bit error 25–28 bukan bit yang
kebetulan tertinggal ter-mask. Driver DA1 sengaja meng-unmask
keempatnya, handler sengaja membersihkan indication-nya, lalu
sengaja tidak melakukan apa-apa lagi kecuali resume ZLP di recv
kecil. Desain ini konsisten dengan dua dunia HW yang sama
seperti brutal25/35: error yang tidak menghentikan queue
(done tetap datang, cabang discard), atau error yang
menghentikan queue dan driver ini memang tidak punya pemulihan
(cabang stop senyap). Binary tidak memilih di antara keduanya.

## 5. DMA_CNTL/BUSERR: tidak dibaca jalur QMU; jalur HSDMA pun tidak mengeceknya

Sapu literal DA1: nol kata `0x11200204`/`0x11200214`
(DMA_CNTL_0/1 datasheet). Satu-satunya akses wilayah DMA Mentor
adalah lewat literal `0x11200208` (pool `0x2365F4`) dan
`0x11200218` (pool `0x236630`), yaitu DMA_ADDR channel 0/1,
dengan CNTL di alamat itu dikurangi 4:

- Baca HSDMA `0x2365BC` (ep≠0, `0x2365D4–EE`): `[0x11200208]` =
  buf, `[0x1120020C]` = len, `strh` ke `0x11200204` nilai
  `(ep<<4)|0x600|1` — DMAEN bit0=1, DMADIR bit1=0, INTEN
  bit3=0, ENDPNT bit7:4=ep, BUSERR bit8 ditulis 0, BURST
  bit10:9=3. Lalu poll `ldrh [0x11200204]`, `lsls #0x1F`,
  `bmi` ulang (`0x2365E8–EC`): hanya bit0 DMAEN yang diuji,
  tunggu sampai 0. BUSERR bit8 tidak pernah diuji, tidak
  dibersihkan secara eksplisit, tidak dilaporkan ke pemanggil;
  fungsi kembali tanpa nilai status error.
- Tulis HSDMA `0x2365F8` (ep≠0, `0x236610–2A`): sama persis di
  channel 1, `[0x11200218]`/`[0x1120021C]`, `strh` ke
  `0x11200214` nilai `(ep<<4)|0x600|3` (DMAEN+DMADIR), poll
  DMAEN saja.
- Dispatcher `0x236834` tidak membaca DMA_CNTL sama sekali;
  interrupt BUSERR PSPG brutal35 §2 ("interrupt tanpa peduli
  INTEN") tidak punya pembaca di DA1. INTEN pun ditulis 0 di
  kedua jalur HSDMA di atas.

Jadi jawaban persisnya: **DA1 tidak membaca/membersihkan bit
BUSERR di mana pun.** Di jalur QMU (recv besar/kirim chunk)
register DMA_CNTL tidak disentuh sama sekali — bila QMU MT6833
mengemudikan HSDMA di bawahnya dan bus error meng-terminate
channel + menyetel BUSERR, tidak ada kode DA1 yang akan melihat
bit itu; yang terlihat handler hanya ketiadaan done (dan
mungkin bit25/26 bila QMU mengangkatnya). Di jalur HSDMA
non-QMU, terminate karena bus error akan terlihat hanya sebagai
DMAEN kembali 0 — persis sama dengan selesai normal — dan
fungsi kembali seolah sukses. Itu bukti desain driver, bukan
bukti perilaku HW QMU: jalur HSDMA tidak dipakai recv besar
boot_to (caller baca HSDMA `0x235852`/`0x2374EE`/`0x2376D0`/
`0x237732` adalah jalur endpoint/cadangan non-QMU recv besar;
recv besar `0x237440` memakai setup QMU `0x235FE8` + resume +
handler spin).

Catatan konstruksi alamat: sapu `add.w/mov.w #0x1120…` di DA1
hanya menemukan konstruksi wilayah USB di `0x235DE4–2363F0`
(descriptor SAR, RQCSR/TQCSR resume/enable, FADDR
`0x11200000` di `0x2363E8/F0`) — tidak ada akses QMU/DMA
tersembunyi di luar region driver USB `0x235D00–0x237B00`.
Satu `add.w #0x112000` di `0x232938` adalah wilayah EMI/
register lain, bukan USB (basisnya bukan `0x11200000`).

## 6. Fakta vs inferensi

Fakta binary run ini (offset di atas):

- Dua handler decode identik; W1C QISAR penuh sebelum decode;
  `bic QIMR`; done {0,1,2,3,8,9,10,11}; cabang 25/27/26/28/
  17/16 hanya writeback indication; bit24/29–31 tak diuji;
  keluar hanya lewat done; nol timeout/resume/stop di handler.
- Flag `0x277238` hanya dari bit24–27 RQEIR sesudah mask;
  resume sesudah error hanya untuk flag itu, dan di recv besar
  hanya sesudah done.
- Init mengaktifkan QUE_EN_RX/TX queue 0–3, menulis
  `0xC08/C0C/C98/CA8/CB8/CC8` dengan nilai persis §4, START
  kedelapan queue.
- DMA_CNTL hanya disentuh jalur HSDMA non-QMU, `strh` dengan
  BUSERR=0/INTEN=0, poll DMAEN saja; BUSERR tak pernah dibaca
  di seluruh DA1 (sapu literal + konstruksi alamat).

Inferensi (bukan fakta MT6833):

- Nama register MT7623N (QISAR/QIMR/RQEIR/REPEIR/TEPEIR,
  bit25–28) dipinjam dari brutal35; DA1 sendiri tidak
  membuktikan nama, hanya offset dan pola pakai yang cocok
  persis dengan peta itu.
- `0xC08/C0C` = mask-clear/mask-set dan `0xCB0` = TQEIR,
  `0xC60/C70` = empty indication: dari pola pasangan
  indication/mask/mask-control, bukan datasheet MT6833.
- Arah semantik mask indication `+4` (§3) terbuka.
- Apakah QMU MT6833 mengemudikan HSDMA CNTL yang sama,
  apakah bus error mengangkat bit25/26, dan apakah fabric
  menelan DECERR: tetap kosong publik seperti brutal35 §6.
  Decode handler tidak menjawab satu pun dari ketiganya.

Koreksi terhadap ledger: brutal24 "bit25 → flag disconnect"
dan "bit27–31 → bersihkan mask" diganti §2–3 laporan ini;
brutal35 "handler menelan bit25–28" terkonfirmasi dan
dipertajam menjadi tiga titik telan §2. Angka cabang
brutal35 (discard ±40–60%, stop senyap ±35–55%) dan p(QMU)
tidak digeser: run ini menutup sisi software sampai instruksi
terakhir, sisi HW tetap satu perilaku yang tidak ada di binary.

## 7. Diskriminator donor diperbarui (interpretasi keadaan, tanpa prosedur)

Keadaan register yang membedakan cabang, dibaca sebagai
interpretasi saja — keputusan, unit, dan eksekusi di tangan
user, jangan unit brick/HP satu-satunya. Karena handler
meng-W1C QISAR dan menulis balik indication, keadaan sesudah
handler berjalan sudah terhapus sebagian; yang membedakan
adalah kombinasi bit yang tersisa dan flag software:

| Keadaan teramati | Tafsir |
|---|---|
| Bit done R(q) menyala, actual = chunk penuh, RQEIR bersih | Cabang discard+done brutal35 (a): tulis error/OKAY-discard tidak menghentikan queue |
| Bit25 menyala tanpa done, RQEIR field LEN (bit8+q) atau CS (bit q) menyala, flag `0x277238` tetap 0 | Stop via error queue non-ZLP: handler sudah menelan QISAR, tidak ada resume yang akan datang dari DA1 |
| Bit25 tanpa done, RQEIR hanya field ZLP (bit24+q), flag `0x277238`=1 | ZLP murni: satu-satunya error yang punya jalur resume, dan hanya di recv kecil; di recv besar tetap menunggu done |
| Bit26 (REPEIR `0xCA0` bit q) dan/atau bit27/28 tanpa done | Error MAC/queue TX-RX ditelan handler tanpa flag/resume; sama fatalnya dengan stop senyap bila done tidak menyusul |
| Tidak ada bit QISAR baru sama sekali sesudah chunk gap, RQEIR/REPEIR bersih, tetapi DMA_CNTL bit8 BUSERR (`0x204`/`0x214`) menyala | Terminate HSDMA senyap brutal35 §2: QMU tidak mengangkat error, DA1 tidak pernah membaca BUSERR — diskriminator paling tajam untuk mekanisme itu |
| Tidak ada bit baru, BUSERR bersih, RQCSR ACTIVE bit15 tetap menyala | Queue menunggu penyelesaian yang tidak datang tanpa laporan error di lapis mana pun (stop senyap murni / interconnect tanpa respons) |
| RQCSR ACTIVE mati tanpa done dan tanpa bit error | Queue berhenti tanpa laporan; bedakan dari baris di atas lewat ACTIVE, bukan QISAR |

Dua hal yang tidak lagi perlu didiskriminasi donor: apakah
software akan resume sesudah error non-ZLP (tidak, §2–3) dan
apakah BUSERR akan dibaca DA1 (tidak, §5). Yang tersisa murni
perilaku HW pada chunk gap pertama.

## 8. Pengecualian eksplisit

- MT7623N ≠ MT6833: nama/bit register lineage IP QMU USB2
  se-base/se-offset, revisi QMU MT6833 tidak diketahui
  (brutal35 §8 berlaku penuh).
- Sapu literal/konstruksi alamat adalah sapu DA1 acuan
  `fd05df0a…`; build DA unit brick bisa beda. Akses register
  lewat pointer yang dihitung dari basis non-`0x1120…` di luar
  region driver USB tidak ditemukan sapu ini, tapi sapu
  linear Thumb atas wilayah data/pool bisa menghasilkan
  positif palsu — klaim "nol akses lain" dibatasi pada
  literal pool + konstruksi immediate yang terverifikasi
  manual di region driver.
- Nol uji perangkat, nol PoC/payload/prosedur host. Satu
  perilaku HW tetap hanya donor yang memutuskan.

**Vonis akhir brutal36: handler QMU DA1 membaca dan
membersihkan bit error 25–28 serta indication-nya, meng-unmask
keempatnya saat init, lalu menelannya tanpa pemulihan —
W1C QISAR di `0x235E6A`, writeback indication tanpa
flag/resume untuk 26/27/28/17/16, flag ZLP-spesifik untuk
bit25, dan gerbang keluar done-saja {0,1,2,3,8,9,10,11} di
`0x235F40–42`. BUSERR DMA_CNTL tidak pernah dibaca DA1 di
jalur mana pun. Sisi software gerbang QMU kini tuntas sampai
instruksi; discard vs stop senyap tetap ditentukan HW donor,
dengan BUSERR + RQEIR field + RQCSR ACTIVE sebagai
diskriminator tertajam.**
