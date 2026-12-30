# Brutal77 — Penghuni SRAM 0x110000–0x120000 tahap DA1 (E7) — 30 Des 2026

Offline, anonim, HP tidak disentuh, tanpa PoC/payload/
langkah eksekusi/flash/kirim/beli/login. Bahan: brutal76
§4 (E7 terbuka menyempit), brutal72 E7, brutal24 §3.2
(chunk), brutal37 §2 (header log), brutal9 §1 (stack
preloader), brutal7-sisa §2 (mblock/heap). Verifikasi run
ini pada binary lokal acuan: DA1 `fd05df0a…` (file
`0x39DC`, VA `0x200000`, len `0x51A18`) dan preloader
`44a9722d…` (VA = file + `0x1FFF10`): sapu literal
4-byte-aligned, xref `ldr [pc,#imm]` Thumb, sapu
`mov.w/movw/movt` immediate, dan disassembly Capstone
situs kunci. Fakta = offset run ini; inferensi ditandai.

## Vonis

**E7 tertutup untuk penghuni hidup tahap DA1.**
`0x110000–0x120000` bukan heap/stack/buffer DA1:
heap DA1 berakhir persis di `0x110000`, stack DA1 di
cache-share, dan nol literal/xref DA1 menunjuk penghuni
di atas batas itu selain konstanta kalibrasi EMI.
Penghuni nyata wilayah itu adalah warisan preloader —
ram_console/plat-dbg/log-store/mrdump di
`0x11D000–0x120000` — yang konsumennya preloader
sendiri (mati sesudah jump DA noreturn), LK, dan boot
berikutnya, bukan dispatcher DA1. Menimpanya dengan
QMU merusak log/dump pasif; tidak ada jalur kode DA1
yang membacanya kembali sebelum/selama dispatcher,
jadi tidak ada mekanisme crash/derail dari korupsi
penghuni ini. Sisa formal hanya konsumen tak bernama
di luar kedua binary (prosesor lain / firmware
residen) — kelas E18, tanpa bukti ke arah itu, sama
seperti sisa aliasing brutal76. **Pengaruh ke
0,85/p(QMU)/S_b: nol geser. ΔU eksak 0,00pp; U tetap
0,6176377227799%, B tetap 0,14025.**

## 1. Batas bawah: heap DA1 berakhir di 0x110000 (fakta)

- Fungsi ukuran heap DA1 `0x204B3C`: `ldr r3,[pc,#4]`
  pool `0x204B44=0x101000`; `ldr r0,[pc,#8]` pool
  `0x204B48=0x110000`; `subs r0,r0,r3; bx lr` — arena
  `0x101000–0x110000`, ukuran `0xF000`. Ini satu-satunya
  literal `0x110000` di DA1 (n=1, sapu run ini), dan
  perannya batas atas heap, bukan base penghuni.
- Init heap `0x209788`: pool `0x2097AC=0x101000`
  disimpan ke struct kontrol BSS, ukuran dari
  `0x204B3C`, free-list di arena. Literal `0x101000`
  DA1 n=3 (`0x204B44/0x2097AC/0x231E48`; yang ketiga
  konstanta ukuran EMI, `moveq.w r5,#0x100000` di
  `0x231DF2` menunjukkan konteks kalibrasi, bukan heap).
- Closure recv nol malloc (brutal24 §3.2, brutal72 E7):
  heap tertimpa chunk 49948 jinak — sudah tertutup
  sebelum audit ini; audit ini hanya memastikan arena
  tidak meluber ke wilayah target.
- Stack DA1: crt0 ARM `0x200094–0x20009C` memuat pool
  `0x2000D0=0x271000`, `sub r1,#0x10; mov sp,r1` →
  SP awal `0x270FF0` di cache-share; BSS DA1
  `0x270000–0x2773D0` (pool `0x2000D4/D8`). Nol stack
  DA1 di bank sram.
- Stack preloader juga bukan di sini: `0x200000–0x200C00`,
  SP `0x200BFC` (brutal9 §1). Buffer USB/ring preloader
  di BSS `0x27xxxx` (brutal9 §4), buffer DA1/deskriptor
  QMU di BSS `0x2736B4` (brutal76 §5).

## 2. Sapu literal/xref wilayah target (fakta run ini)

DA1, nilai aligned `0x110000–0x120000`: n=13 kata.
Rinciannya: `0x110000` n=1 (batas heap, §1);
`0x110022/0x110040/0x110051/0x1100B7/0x1100D9/
0x111001/0x111100` masing-masing n=1 dan `0x112A88`
n=2 — semuanya pool di fungsi kalibrasi EMI/DRAMC
(`0x21E7D4/0x21FFFC/0x220004/0x220B04/0x220B0C/
0x21EC2C/0x2200B0/0x230038/0x230244`), nilai identik
muncul di preloader pada fungsi kalibrasi yang sama
(pool `0x20C5A0/0x20DDCC/0x20DDE0`-kelas) — pola
konstanta timing, bukan alamat: tidak page-aligned,
tidak berpasangan base+ukuran, dan xref-nya
`ldr` satu kali per situs (`0x21E654/0x21FCAC/
0x2207B8/0x21FCBA/0x2207C6/0x21E9BA/0x21FEA8/
0x22FF6E/0x2300DA`) di tengah urutan tulis register
EMI. Sisa `0x11198C/0x111998/0x11F1C3` di tabel data
`0x25060C/0x250634/0x20E518`, nol xref `ldr`-literal.
Sapu `mov.w` immediate DA1: satu-satunya
`mov.w r3,#0x110000` di `0x219992`, berpasangan
`mov.w r2,#0x100000` di `0x21998E` sebagai argumen
region EMI-MPU `bl 0x23445C` — pasangan
`[0x100000,0x110000)` yang sama di preloader
`0x203790–0x2037A2`. Jadi DA1 sendiri
mendeskripsikan wilayah SRAM yang dilindungi/
dikenalnya hanya sampai `0x110000`.

Yang **tidak ada** di DA1 (fakta negatif sapu):
literal `0x11D000/0x11D800/0x11DEC0/0x11DF00/
0x11E000` n=0; signature log `0xABCD1234/0xCDAB3412`
n=0; string `ram_console/log_store/mrdump/pstore/
plat_dbg` n=0. DA1 tidak tahu penghuni §3 ada.

Preloader, nilai aligned wilayah target: n=48 kata,
terkonsentrasi nyata di `0x11D000+` (§3); di
`0x110000–0x11CFFF` hanya konstanta kalibrasi yang
sama seperti DA1 plus `0x111000` n=2 (pool
`0x201448/0x2015B4`, nol xref `ldr`-literal — data
crt0/tabel, bukan penghuni teralamat) dan
`0x11012D/0x115000/0x116000` n=1 di tabel
(`0x24EF54/0x269B14/0x2683E4`). **Inferensi:**
`0x110000–0x11CFFF` (52 KiB) adalah ruang kosong/
cadangan bank sram pada kedua binary — tidak ada
base+ukuran, struct, atau xref yang mengklaimnya.
Ketiadaan klaim bukan bukti silikon kosong, tapi
penghuni hidup tak bernama di sana harus tidak
dirujuk kedua binary yang menulis bank ini.

## 3. Penghuni nyata: warisan log/dump preloader (fakta)

Struct deskriptor di `0x11DEC0` (ukuran `0x40`,
di-memset nol di `0x23A906–0x23A90C`), diisi fungsi
`0x23A8F2–0x23A952` dan dicetak dengan format
`RAM_CONSOLE …` (string `0x25A4D6/0x25A552/0x25A5A2/
0x25A603`). Pasangan base+ukuran dari field struct:

| Wilayah | Isi | Bukti offset |
|---|---|---|
| `0x11D000+0x800` (atau `+0x1000`) | ram_console SRAM | literal pool `0x22769C=0x11D000` disimpan `[r4,#0xAC]` di `0x2275E0/0x2275C8`, ukuran `0x800` (`0x2275E6`) / `0x1000` (`0x2275CE`) per cabang; string `ram_console info sram_addr/sram_size` `0x2580BB/0x2580DD` |
| `0x11D800+0x400` | sram_plat_dbg_info | pool `0x23A9AC`, field `+4/+8` struct, dicetak pertama `0x23A948–0x23A954` |
| `0x11DC00–0x11DEC0` | celah tak bernama (0x2C0) | aritmetika batas di atas/bawah |
| `0x11DEC0+0x40` | struct deskriptor RAM_CONSOLE | pool `0x23A99C`, memset `0x23A906` |
| `0x11DF00+0x100` | sram_log_store header | pool `0x23A9B0` (14 pool total, 23 xref `ldr`-literal: `0x2269F0`, klaster `0x229280–0x22A73E`, `0x23A942`, `0x23FCB4/0x23FDDC`); sig `0xABCD1234` pool `0x22A1E4`, header berjalan `+0x34` sig `0xCDAB3412` pool `0x229688/0x22A79C` (brutal37 §2) |
| `0x11E000+0x2000` | mrdump SRAM | `mov.w r5,#0x11E000` `0x23A8F4`, field `+0x14/+0x18` (`0x23A910–0x23A918`), tepat mengisi ekor bank sampai `0x120000` |

Fungsi pemakai: penulis log preloader mengakses
header `0x11DF00` dengan offset field (`+0x2C`
di `0x23FCBA`, `+0x54/+0x58` di `0x2269F2/F4`,
`+0x60` di `0x22A10E`, `+0x68` di `0x229282–0x22928A`,
`+0x80/+0x84` di `0x229C46/4C`); buffer log-nya
sendiri di DRAM (`0x40000`, brutal37 §2), header
SRAM hanya penunjuk/ukuran/signature. Konsumen
lain yang terbukti di bahan: LK membaca header ini
untuk menyimpan pllk_log ke expdb (brutal37 §2,
init LK mensyaratkan kedua sig + `buff_size 0x40000`).
Tidak ada konsumen DA1 (§2) dan tidak ada konsumen
dispatcher: log DA1 pergi ke UART/framed type-2
(brutal31), bukan ke header ini.

## 4. Hidup/mati saat dispatcher DA1

- Preloader: mati. Jump DA noreturn di dalam
  `bldr_handshake` (brutal74 §2 via brutal76 §5);
  penulis log, ram_console, dan plat-dbg tidak
  berjalan lagi. Isinya membeku sebagai sisa pasif.
- DA1: tidak pernah hidup. Nol xref, nol signature,
  nol string (§2); heap/stack/buffer/deskriptor DA1
  semuanya di `0x101000–0x110000` atau cache-share
  `0x27xxxx` (§1). Dispatcher/recv-loop tidak
  membaca wilayah target pada jalur mana pun yang
  terpetakan.
- LK/kernel boot berikutnya: hidup potensial, tapi
  sesudah sesi DA berakhir — bukan di dalam jendela
  kontrol K1 (brutal72 §1). Korupsi header mengubah
  apakah log boot ini tersimpan ke expdb pada boot
  sehat berikutnya; itu kehilangan diagnostik, bukan
  kegagalan kontrol.
- Prosesor/firmware lain (modem/ATF/dll): **inferensi
  batas** — tidak ada bukti di kedua binary bahwa
  ada master lain membaca `0x11D000–0x120000` selama
  sesi DA; mrdump/plat-dbg secara desain dibaca
  sesudah crash oleh boot berikutnya. Klaim
  sebaliknya adalah E18 formal.

## 5. Efek timpa QMU (aritmetika chunk, fakta + inferensi)

Chunk `0xFC00` (brutal24 §3.2): wilayah target
terbelah dua chunk — `0x110000–0x118800` di chunk
49949 (`0x108C00–0x118800`, sesudah ekor heap) dan
`0x118800–0x120000` di awal chunk 49950
(`0x118800–0x1F5000`, sisanya gap kedua). Jadi
penghuni log/dump `0x11D000–0x120000` tertimpa
seluruhnya di dalam chunk 49950, sebelum chunk
kode 49964.

- Bila QMU menyelesaikan kedua chunk (premis
  p(QMU)): yang hilang adalah sisa log preloader,
  plat-dbg, header log-store, dan mrdump SRAM.
  Tidak ada pembaca hidup (§4), jadi stream lanjut
  ke gap/kode tanpa efek samping dari penghuni ini.
  **Ini menutup mekanisme E7**, bukan sekadar
  menyempitkannya: penghuni yang dulu "tak
  terpetakan" (brutal76 §4) kini terpetakan dan
  terbukti pasif terhadap DA1.
- Bila QMU berhenti di chunk 49949/49950: itu
  kegagalan penyelesaian tulis bank/gap — milik
  p(QMU) sempit / E4 menurut wilayah chunk
  (brutal72 §1–2), bukan korupsi penghuni. Jangan
  dihargai dua kali sebagai E7.
- Efek tertunda satu-satunya yang terbukti
  mekanismenya: boot sehat berikutnya bisa gagal
  menyimpan pllk_log (sig header rusak, brutal37
  §2) — di luar definisi K1 dan di luar 0,85.

## 6. Vonis event & pengaruh ke faktor

| Event | Status sesudah audit ini | Alasan ringkas |
|---|---|---|
| E7 korupsi penghuni SRAM/gap kedua | **tertutup** (penghuni hidup DA1); sisa formal E18 | heap berakhir `0x110000` (`0x204B3C` pool `0x204B44/48`), stack DA1 `0x270FF0`, nol xref DA1 ke `0x11D000+`/sig log; penghuni nyata `0x11D000–0x120000` = ram_console/plat-dbg/log-store/mrdump warisan preloader (struct `0x11DEC0`, header `0x11DF00`, mrdump `0x11E000+0x2000`), konsumennya preloader-mati/LK/boot-berikutnya; `0x110000–0x11CFFF` tanpa klaim base+ukuran di kedua binary; decode gap kedua tetap milik p(QMU) (brutal76 §4) |
| E18 | terbuka, menyempit lagi | sisa: konsumen eksternal tak bernama wilayah ini selama sesi DA, aliasing fabric, subregion SRAMROM warisan, nilai default DEVAPC |

- **0,85**: tidak digeser. E7 tidak pernah dihargai
  terpisah di dalam 0,85 (brutal72: residu gabungan
  tanpa denominator per event); menutupnya menghapus
  alasan menurunkan 0,85, bukan menaikkan titik.
  Plateau floor `[0,844309, 0,878082)` tetap bukan
  titik tetap (brutal72 §5).
- **p(QMU)**: tidak berubah. Penerimaan tulis chunk
  49949/49950 tetap penentu donor; audit ini hanya
  membuktikan isi yang tertimpa tidak melawan balik.
- **S_b**: tidak berubah.
- **ΔU eksak 0,00pp; U = 0,6176377227799%,
  B = 0,14025 (tetap).**

## 7. Pengecualian eksplisit

- Sapu literal/xref tidak menutup akses via pointer
  hasil hitungan (base+offset dari struct boot-arg/
  env) di DA1; yang tertutup adalah rujukan langsung
  dan kepemilikan heap/stack/buffer. Pointer warisan
  ke header log lewat boot-arg tidak ditemukan di
  bahan brutal41/27/31 yang dibaca, tapi itu
  ketiadaan temuan, bukan bukti formal.
- `0x110000–0x11CFFF` "kosong/cadangan" adalah
  inferensi dari ketiadaan klaim di dua binary,
  bukan peta silikon MT6833 resmi; BootROM bisa
  menaruh struktur di sana sebelum preloader —
  yang mengikat hanya: tidak ada konsumen DA1/
  preloader yang terpetakan untuknya.
- Konsumen prosesor lain selama sesi DA tidak
  terukur offline; sisa itu E18, bukan massa E7.
- Semua offset milik build acuan `fd05df0a…`/
  `44a9722d…`; build unit bisa beda (0,90).
- Nol uji perangkat; diskriminator donor tetap
  tahap chunk saat derail (49949/49950 vs 49964/
  49972) sebagai interpretasi keadaan, keputusan di
  tangan panel/user, jangan unit brick/HP satu-satunya.

**Vonis akhir brutal77: E7 tertutup. Batas heap DA1
persis `0x110000` (fungsi `0x204B3C`, pool
`0x204B44=0x101000` dan `0x204B48=0x110000`), stack
DA1 `0x270FF0` di cache-share, dan sapu run ini
menemukan nol literal/xref DA1 ke penghuni di atas
batas itu selain konstanta kalibrasi EMI dan pasangan
region EMI-MPU `[0x100000,0x110000)` di `0x21998E–
0x219992`. Penghuni nyata `0x110000–0x120000` adalah
warisan preloader di ekor bank: ram_console
`0x11D000+0x800`, plat-dbg `0x11D800+0x400`, struct
deskriptor `0x11DEC0+0x40`, header log-store
`0x11DF00+0x100` (23 xref preloader, sig
`0xABCD1234/0xCDAB3412`), dan mrdump
`0x11E000+0x2000` sampai tepat `0x120000`;
`0x110000–0x11CFFF` tanpa klaim di kedua binary.
Konsumennya preloader yang mati sesudah jump DA
noreturn, LK, dan boot berikutnya — bukan dispatcher
DA1, yang bahkan tidak memuat signature/string-nya.
Timpa QMU chunk 49949/49950 karena itu hanya
menghapus log/dump pasif; kegagalan menyelesaikan
chunk itu sendiri milik p(QMU)/E4, bukan E7, dan
efek tertunda yang terbukti hanya kehilangan
penyimpanan pllk_log pada boot sehat berikutnya, di
luar K1. Sisa formal konsumen eksternal tak bernama
adalah E18. Pengaruh ke 0,85/p(QMU)/S_b nol geser;
ΔU eksak 0,00pp, U tetap 0,6176377227799%, B tetap
0,14025. Keyakinan tinggi pada peta literal/xref dan
kepemilikan heap/stack; keyakinan sedang pada
ketiadaan konsumen eksternal (ketiadaan bukti binary,
bukan ukur silikon).**
