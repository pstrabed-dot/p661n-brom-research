# Brutal11 — Gerbang masuk DA1 (g): signer preloader + jump D5, P661N

Offline read-only, 29 Des 2026. HP tidak disentuh, tidak ada
eksekusi/flash/pesan/payload. Unit brick anonim. Bahan:
`brutal10-panel.md`, `brutal9-da1-sisa.md`,
`brutal10-storage-verify-peta.md` §3–5, `brutal8-da1-wrap.md`,
`brutal9-lateral2.md` §5/§9, `brutal8-platform-lateral.md` §4/§9.2,
`bedah-28des/jalur-1-da-praauth.md`. Hash di bawah dihitung ulang
run ini dari berkas lokal. Sisir 99% sudut ini; pengecualian §8.

**VONIS: g bukan peluang acak per percobaan — g adalah fungsi
deterministik (generasi signer preloader unit) × (DA1 persis yang
dikirim) × (tipe sec unit). Untuk pasangan Transsion terbukti
`MT6833_2.bin` pada preloader sekelas acuan, g = 1 bersyarat penuh
(§6 S1): D7 lolos → flag `0x271958`=1 → D5 jump → DA1 command
loop, dan jalur B (boot_to wrap brutal9) terbuka tanpa perlu
DA2/SLA sama sekali. Untuk DA vendor/generasi lain dan untuk DA1
hasil splice/patch, g = 0 pada tipe sec stok `0x11` (§6 S5).
Yang belum terputus hanya satu bit epistemik: generasi signer
unit brick relatif terhadap pasangan terbukti itu (lebih tua /
sekelas / lebih baru pasca-rotasi). Bit itu diputus oleh satu
data yang sudah ada atau tidak ada: tahap gagal Phoenix (§7) —
`0x7024` di D7 ⇒ g=0 untuk DA itu; sampai SLA/flash ⇒ g=1.
Tanpa data itu, rentang koordinator panel10 g ±0,5–0,8 berdiri;
angka panel 0,15–0,30 gugur karena memperlakukan gerbang
deterministik sebagai undian. Inventaris lokal: tepat SATU
pasangan Transsion terbukti P661N dan satu pasangan Transsion
2023 pendahulu; tidak ada DA Transsion lebih baru dari itu di
tangan — nama berkas "2025" lain adalah build vendor lain
2021/2023 (§5).**

## 1. Definisi g yang persis

g := DA1 mencapai command loop-nya di unit brick, yaitu tiga
gerbang berurutan lolos dalam satu sesi preloader yang sama:

1. **D7 verify**: preloader menerima DA1 dan verifikasi signature
   ekor lolos (atau dilewati cabang tipe sec, §3).
2. **D5 jump**: flag DA-verified `0x271958 == 1` saat D5 tiba.
3. **DA1 init**: crt0 + registrasi perintah + notify host selesai,
   dispatcher major `0x2031FC` menunggu perintah (termasuk
   `cmd_boot_to` major `0x10008`, handler `0x20233C`).

Di luar g: hash DA2 di boot_to, jump DA2, SLA di dalam DA2,
flash. Jalur B brutal9 hidup di dalam DA1 sebelum semua itu —
kegagalan SLA/flash tidak menutup B, dan keberhasilan SLA tidak
dibutuhkan B. Sebaliknya g=0 menutup B total untuk DA itu,
tanpa menyentuh jalur A (pra-handshake) atau L (LK/recovery).

## 2. Urutan sesi (deskriptif, dari binary acuan)

Preloader acuan `preloader_b_143_8ysh.img` 4.194.304 B sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`,
build string `20250106-150845` (file `0x5532A`), VA = file +
`0x1FFF10`. Pasangan slot A `preloader_a_1_trrv.img` sha256
`0a8b7957…b73`, build time sama. Semua offset §2–3 VA preloader
kecuali disebut file.

1. Sync protokol `a0 0a 50 05`, timeout 300 ms, lalu loop baca
   1 byte + echo (kecuali `0xFE`), dispatch rantai cmp
   `0x208A26–0x208B4A`; perintah tak dikenal diabaikan, loop
   tanpa timeout (`0x2089F8–0x208A24`). Tidak ada cmd `0xD6`
   (jump BL), `0xE2` (send auth), `0xE3` (SLA) di dispatcher ini.
2. **Cmd `0xD7` send DA** (handler `0x208B8E`): host kirim
   addr/len/sig_len BE32 (di-echo); **addr host diabaikan**,
   tujuan tetap DRAM `0x40200000` (`0x208C00–0x208C0E`).
   `len > 0x400000` → assert download.c baris `0x22A` sebelum
   recv (`0x208BBA–0x208BDA`).
3. Recv `len` byte, checksum XOR16 dikirim balik
   (`0x208C10–0x208C38`) — integritas transport saja, bukan auth.
4. Gerbang tipe sec + verify signature ekor (§3). Gagal ⇒ status
   `0x7024`, DA di-memset 0 sepanjang `len`, assert baris `0x257`
   (`0x208CB0–0x208CD8`): **sesi mati, tidak ada retry dalam sesi
   yang sama**; percobaan berikutnya = boot/sesi baru. Sukses ⇒
   flag `0x271958` = 1, status 0.
5. **Cmd `0xD5` jump** (handler `0x208CE8`): addr host di-echo
   lalu diabaikan; flag `==1` ⇒ status 0, selain itu `0x7024` +
   assert baris `0x274` (`0x208CE8–0x208D34`). Argumen
   `{0x58885168, 1, 3}` ditulis `0x401FFFF4`, cache ops, jump
   tetap `0x40200000` via `0x22AE30` (`0x208D36–0x208D68`).
   Flag tidak direset sesudah sukses: D5 berulang dalam sesi
   sama tetap lolos gerbang flag (DA yang sama di RAM).
6. DA1 crt0 (VA image `0x200000`, relokasi dari `0x40200000`):
   I-cache dinyalakan `0x20006C–74`, sp `0x270FF0`, BSS
   `0x270000–0x2773D0` dinolkan; init → registrasi 22 perintah
   tanpa cabang kondisional (`0x20A018`, dipanggil `0x201880`)
   → notify host → command loop `0x2031FC`. Di titik ini g=1
   tercapai; `cmd_boot_to` (`0x10008`) sudah terdaftar pra-auth,
   DA1 tidak punya konsep auth sendiri.
7. (Di luar g) boot_to normal: header `0x10` + blob ke
   `0x40000000` (`0x20233C`, len `[sp+0x18]` `0x20236E`, recv
   `0x202378–7A`, framing paket 12 B brutal9 §7), SHA-256 atas
   len efektif vs tertanam `0x23B740` (literal `0x2024C8`,
   banding `0x2023DA–E8`); cocok ⇒ jump `0x40000000`
   (`0x20248E–9C`) = DA2, mismatch ⇒ memset + `0xC0070004`.
   SLA hidup di dalam DA2 sesudah jump itu.

## 3. Syarat D7 lolos: tipe sec × signature ekor

Dari `brutal10-storage-verify-peta.md` §3.3–3.5, diverifikasi
string run ini (`usbdl_vfy_da:disabled` file `0x50A71`,
`usbdl_verify_da: da_len…` file `0x50A8B`):

- Gerbang tipe sec `0x249620(1)` (`0x208C3E–0x208C48`): struct
  sec global field `+0` (diisi `sec_init 0x23C704` dari seccfg +
  efuse) `== 0x11` ⇒ verify aktif; `== 0x22` ⇒ bergantung efuse
  getter `0x24DA94`; `== 0` ⇒ verify dilewati
  (`usbdl_vfy_da:disabled`, `0x208C4E–0x208C5C`); nilai lain ⇒
  assert baris `0x4A`. Image stok = tipe `0x11` (ledger,
  konsisten kode). **Tidak ada bukti unit brick tipe 0/0x22** —
  cabang itu syarat kondisional di kode, bukan vonis unit.
- Bila aktif: kunci internal dimuat `0x249A80(buf,0x100)` via
  `0x23C864` (gagal ⇒ assert `0x42`); `len > 0x60000` ⇒ status
  `0x1D10`; `sig_len >= len` ⇒ `0x1D18`; selain itu
  `0x23C854(da, len−sig_len, sig_len)` menolak `sig_len != 0x100`
  lalu tail ke `seclib_verify 0x249AB8` (pemanggil
  `0x208C84–0x208C92`). Gagal ⇒ `0x7024`.
- Konsekuensi bentuk yang mengikat semua kandidat §5:
  (a) DA1 sah harus `len ≤ 0x60000`, `sig_len` persis `0x100`;
  pasangan terbukti `len 0x51A18` lolos bentuk ini.
  (b) Signature menutup `len−0x100` byte code: **mengubah satu
  byte code DA1 tanpa kunci privat signer = gagal verify
  deterministik** pada tipe `0x11`, walau ekor signature-nya
  disalin utuh. Ini memvonis DA1-spliced (§5) g=0 di preloader,
  sebelum soal hash DA2-nya relevan.
  (c) Kunci verifikasi adalah kunci internal preloader
  (`0x249A80`), bukan cert yang dikirim host: host tidak bisa
  membawa signer sendiri. Cocok/tidak = kunci privat penanda
  DA1 itu pasangan kunci internal unit atau bukan — itulah
  "generasi signer".

## 4. Flag `0x271958`: satu penulis, satu pembaca

- Byte global BSS `0x271958`, GOT slot `0x2698A0` → `0x271958`.
  Nol awal (BSS crt0). Penulis tunggal yang ditemukan scan
  BL/ROPI: D7 sukses `0x208CDC–0x208CE6` (store `0x208CE4`).
  Pembaca: D5 `0x208D02–0x208D08`.
- Tidak ada perintah dispatcher host yang menulis flag ini
  secara sah; whitelist memori host (`0xA1/0xA2/0xD0–0xD4`,
  validator `0x23CCA8`/`0x23CC38`, tabel tulis `0x2687E0` =
  {`0x10007000` len `0x1000`, `0x1001A080` len 4}) tidak mencakup
  BSS preloader — flag, DRAM DA `0x40200000`, dan image
  preloader semua di luar whitelist baca maupun tulis.
- Jadi D5 tanpa D7 sukses dalam sesi yang sama selalu `0x7024`
  + assert; tidak ada urutan perintah sah yang menyalakan flag
  selain verify D7 lolos. (Penulis via pointer tak langsung
  tidak tertutup scan linear — pengecualian §8, sama seperti
  brutal10 §6.)

## 5. Inventaris DA lokal: hash, generasi, pasangan DA2

Dihitung ulang run ini; dedup by sha256. Tail256 = 256 B
terakhir (wilayah sig DA1). "Pasangan" = sha256 DA2 yang
tertanam di DA1 itu, dicari run ini ke semua DA2 lokal
(full dan code−256).

### 5.1 Pasangan Transsion (satu-satunya yang relevan g)

| Berkas | Byte | sha256 | Build string | Pasangan DA2 tertanam |
|---|---|---|---|---|
| `MT6833_2.bin` kontainer (= `MT6833_2-DA-TERBUKTI-P661N.bin`) | 771.152 | `fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02` | kontainer `MTK_AllInOne_DA_v3.3001.2025/02/11.11:10_654171` | — |
| DA1 region kontainer, file `0x39DC`, len `0x51A18` = code `0x51918` + sig `0x100` | 334.360 | `df4640211d9212131a7fce484c7eb7a4eccbb3c12444b01889e0e34c9e4749c8`, tail256 sha `31b5e50e…` | `Nov  4 2024` | di DA1 off `0x3B740` (VA `0x23B740`): `d9556aff71ab7401c2d738b30dfef112d67e9464420d7dfff51e7bb09965f801` |
| DA2 region kontainer, file `0x553F4`, len `0x6705C` = code `0x66F5C` + sig `0x100` | 421.980 | `484627c1494f98398db156f990f79f83817ea41990aa60c3aa9d9552a753fbb0`; code saja (421.724 B) sha = `d9556aff…f801` persis di atas | `Transsion Customized. 2025-01-16` (SLA) | — |
| `da1_2023.bin` | 333.560 | `e3b5369360bf6686020b660d4133bcf6d0d9840fcc72443f5ea1e57b53f4129e`, tail256 sha `ea63f672…` | `Dec  6 2023` | di off `0x3B688`: `b835e126b0c7e17c0e6e704f47e29caacac1f54eb4e670b96eeac228352cd864` |
| `da2_2023.bin` | 417.180 | `aa6128969bde135ca7745e854cd5fcb63c76d3cf26e42b583bfb0cdbe04dbc18`; code−256 (416.924 B) sha = `b835e126…d864` persis di atas | `Transsion Customized. 2023-12-11` (SLA) | — |

- Pasangan terbukti: DA1 Nov-2024 mengunci tepat satu DA2,
  code 421.724 B `d9556aff…`; mengirim DA2 utuh termasuk sig
  `0x100` pasti gagal hash boot_to (hash atas code saja) —
  alur sah mengirim code_size saja, sig DA2 tidak pernah sampai
  perangkat dan tidak diverifikasi siapa pun di perangkat
  (jalur-1 §3). Untuk g, DA2 bahkan tidak perlu dikirim.
- Pasangan 2023: bentuk sama (hash atas code DA2), generasi
  Transsion pendahulu. **Belum terbukti jalan di P661N mana
  pun dalam ledger**; peta wrap brutal8/9 (handler `0x20233C`,
  hash `0x23B740`, stack, chunk) adalah peta DA1 Nov-2024 dan
  tidak berpindah otomatis ke DA1 2023 (hash tertanam saja
  sudah beda offset `0x3B688`).
- Turunan patch, g=0 di D7 tipe `0x11` (§3b):
  `DA1-spliced.bin` 334.360 B sha256 `2e6406aa…b25a` — beda
  dari DA1 terbukti tepat 32 B di off `0x3B740–0x3B75F` (hash
  DA2 diganti ke `DA2-patched-nosig.bin` 421.724 B sha256
  `c2d31685…f30c`), tail256 sama `31b5e50e…`. Signature lama
  atas code baru ⇒ `0x7024`. Kontainer
  `MT6833_2-PAIR-KAMAKIRI.bin` sha256 `ca053daf…b208` beda
  298 B dari kontainer terbukti (rentang file
  `0x3F11C–0xBC44F`) — kelas sama: hanya bermakna bila D7
  dilewati jalur lain, bukan gerbang ini.

### 5.2 DA vendor/generasi lain lokal (semua tail256 berbeda)

| Berkas DA1 | Byte | sha256 (awal) | Build string | Pasangan lokal |
|---|---|---|---|---|
| `MT6833_DA1.bin` | 330.088 | `8a276ace…` | `Nov  3 2020` | `MT6833_DA2.bin` 411.004 B `9a3a1588…`, hash full di DA1 off `0x3A5BC` |
| `MTK_AllInOne_DA_MT6833_DA1.bin` / `DA_PL_…` / `DA_PL_CRYPTO20_…` | 333.256 ×3 | `a89152d0…` / `61fd500e…` / `ead5d16b…` | `Jun  14 2021` | DA2 407.644 B ×3, tidak ada yang cocok hash tertanam run ini |
| `MT6833_DA1 (1).bin` | 335.944 | `dc4460e4…` | `Mar  8 2021` | tidak ada |
| `MT6833_15_2025_DA1.bin` (Oppo/Realme) | 337.208 | `722bc214…` | `May  9 2021`, string `[oppo]code version…` | tidak ada; DA2 senama 410.108 B `c1591cde…` |
| `MT6833_DA1 (2).bin` (oplus) | 338.104 | `dd1c2908…` | `Nov 24 2021` / oplus `Mar  3 2022` | tidak ada |
| `MT6833_Preloader_DA1.bin` | 333.080 | `3b495557…` | `Apr  1 2022` | tidak ada; DA2 senama = `c1591cde…` byte-identik DA2 15_2025 |
| `MT6833_2025_DA1.bin` (Vivo) | 335.824 | `0f9bda3b…` | `Dec 19 2023` | `MT6833_2025_DA2.bin` 419.964 B `a218b7fd…`, hash full di DA1 off `0x3B700` |

Nama berkas menipu generasi: "15_2025" = build 2021,
"2025" = build 2023. Tidak satu pun membawa string Transsion;
semua tail256 (wilayah sig) berbeda satu sama lain dan dari
pasangan terbukti. String `DA SLA Customer Disabled.` ada di
sebagian (termasuk pasangan terbukti dan Vivo/2025) — itu
string cabang log, bukan bukti SLA mati dan tidak menyentuh
gerbang D7 (brutal9-lateral2 §5, gugur eksplisit sebagai jalan
pintas). DA2 beberapa berkas berbagi tail256 identik
(`29ba2e3e…`) — sig DA2 tidak membedakan generasi; oracle
stage yang menentukan tetap DA1 di preloader.

## 6. Vonis deterministik per skenario build unit

| # | Skenario unit brick | DA yang dikirim | g | Dasar |
|---|---|---|---|---|
| S1 | Preloader sekelas acuan (build `20250106`, tipe sec `0x11`) — kelas yang DA terbukti memang jalan di P661N | DA1 terbukti `df464021…` (kontainer `fd05df0a…`) | **1** | Ledger: pasangan ini benar-benar jalan di P661N; bentuk D7 lolos §3 (`len 0x51A18 ≤ 0x60000`, sig `0x100`); flag→D5→loop §2. B terbuka; SLA tidak relevan |
| S2 | Preloader generasi signer lebih tua (kelas pasangan 2023) | DA1 terbukti Nov-2024 | **tidak terputus offline** | Arah sebaliknya analog §6-catatan: DA lama ditolak preloader baru terbukti analog; DA baru di preloader lama bergantung kunci sama/rotasi — tidak ada bukti lokal. Bila pasangan 2023 yang cocok untuk unit itu, g=1 untuk DA1 2023 tetapi peta wrap brutal9 tidak berlaku padanya (§5.1) |
| S3 | Preloader lebih baru dari acuan sesudah rotasi signer (mis. garis firmware publik mencapai V660 Jul-2025, isi preloader-nya tidak terverifikasi lokal) | DA1 terbukti Nov-2024 | **tidak terputus offline; 0 bila rotasi, 1 bila kunci sama** | Analog MT6789 (brutal8 §4): DA lama → `0x7024` sebelum SLA, DA baru lolos stage lalu mati SLA. Tidak ada DA Transsion lebih baru di tangan untuk menggantikan (§5) |
| S4 | Tipe sec `0` (verify mati) atau `0x22`+efuse longgar | DA1 apa pun bentuk sah §3a | **1 bersyarat kode** | Cabang `0x208C4E–0x208C5C`. Nol bukti unit brick begini; stok `0x11`. Tidak boleh dipakai menaikkan g unit |
| S5 | Tipe sec `0x11` (stok) | DA vendor lain §5.2, DA1-spliced, kontainer kamakiri-pair | **0** | Signer beda (tail256 semua beda, tanpa string Transsion) / code diubah di bawah sig lama (§3b). Hasil yang diharapkan: `0x7024` + memset + assert, sesi mati. Keyakinan tinggi untuk splice (mekanisme), sedang-tinggi vendor lain (belum uji per berkas di perangkat) |
| S6 | Build apa pun, bukti Phoenix mencapai DA2/SLA/flash (§7) | DA Phoenix | **1 terbukti untuk DA itu** | SLA hidup di DA2 sesudah boot_to hash lolos sesudah D5 sesudah D7 — rantai §2 tidak bisa dilompati |
| S7 | Build apa pun, bukti Phoenix `0x7024`/DAA di D7 dengan DA teridentifikasi = pasangan terbukti | DA1 terbukti | **0 untuk pasangan terbukti di unit ini** | Unit = S3-rotasi (atau DA korup/salah berkas bila hash tak terkonfirmasi). B mati sampai DA Transsion segenerasi unit diperoleh; A/L tidak berubah |

Catatan analog: satu-satunya log perangkat untuk pola rotasi
adalah MT6789 (Hovatek 11–12 Des 2026, brutal8 §4) — chip beda,
vendor sama. Ia membuktikan mekanismenya ada di ekosistem
vendor ini, bukan bahwa P661N berotasi di titik tertentu.
Garis firmware v612 (recovery boot vs vendor_boot) adalah
garis layout, **bukan** bukti garis signer DA; jangan pakai
v612/V641/V660 sebagai penentu g tanpa bukti stage.

## 7. Bukti Phoenix yang membedakan (tanpa boot baru)

Kredit terpotong saja membedakan **tidak ada apa-apa**. Yang
memutuskan adalah tahap + kode error persis + identitas DA
(nama/hash berkas yang dipakai Phoenix), dari log/screenshot/
capture yang sudah ada:

| Bukti tahap gagal Phoenix | Arti untuk g | Skenario |
|---|---|---|
| Tidak enumerasi / handshake timeout / port tidak muncul | g tak diketahui — bisa host/driver/polling jendela 2,5 dtk/daya (brutal8 §9.3), bukan vonis signer | — |
| `DAA_SIG_VERIFY_FAILED 0x7024` (atau assert/hang persis sesudah kirim DA1, sebelum "DA ready/stage1 OK") | D7 ditolak: g=0 **untuk DA itu**; bila DA = pasangan terbukti terkonfirmasi hash ⇒ S7; bila DA tak teridentifikasi ⇒ hanya DA itu yang gugur | S5/S7 |
| DA1/stage1 OK, lalu gagal hash DA2 `0xC0070004` | g=1; pasangan DA2 salah (mis. DA2 utuh+sig, atau DA2 beda pasangan §5) | S1/S6 |
| Stage1+2/DA2 OK, lalu SLA: "Server is not authenticated", tantangan SLA, status kelas `0x1D0D` | g=1 terbukti; mati di SLA server di dalam DA2 — B sudah terbuka selama DA1 jalan | S6 |
| SLA lolos, lalu error flash/layout/partisi (kelas 4032/8038, PMT/scatter mismatch) | g=1 dan auth lolos; masalah layout/storage/scatter, bukan gerbang DA1 | S6 |
| Read info sukses saja, tanpa log stage | Lemah: bisa devctrl pra-auth DA1/DA2; naikkan hanya bila log menyebut DA/stage yang jalan | condong S6, tidak memutus |
| Sukses flash sebagian/partisi tertulis | g=1; sekaligus nilai ulang rantai boot sebelum boot apa pun (brutal9-oracle fase 0) | S6 |

Urutan nilai data: (1) error persis + tahap, (2) identitas DA
Phoenix (hash berkas bila bisa), (3) capture/log mentah,
(4) keadaan unit sesudahnya. Satu baris tahap SLA/flash
memutuskan g=1; satu baris `0x7024` + DA teridentifikasi
memutuskan g=0 untuk DA itu. Keduanya lebih murah dan lebih
pasti daripada boot oracle DA-signer mana pun (harga oracle:
satu boot/kandidat, gagal = assert hang, brutal9-lateral2 §5)
— oracle tetap urutan terakhir, kandidat pertama DA sah
terbaru untuk device ini, tanpa D5, hanya bila keputusan
berikutnya benar-benar bergantung jawabannya.

## 8. Pengecualian eksplisit (99%)

- Build/generasi signer/tipe sec/efuse unit brick tidak
  diketahui; semua offset §2–4 adalah binary acuan
  `44a9722d…` — build unit lain bisa menggeser offset/layout,
  dan S2/S3 memang tidak terputus offline.
- Isi kriptografi `seclib_verify 0x249AB8` dipetakan
  antarmuka+urutan saja (sig `0x100`, kunci internal
  `0x249A80`); kebenaran RSA internal tidak diaudit
  baris-per-baris. Penulis flag `0x271958` via pointer tak
  langsung tidak tertutup scan linear.
- Analog rotasi signer = MT6789, belum teruji MT6833/P661N;
  DA vendor lain §5.2 belum diuji satu-satu di perangkat —
  vonis S5 vendor = sedang-tinggi, bukan ukur.
- Pasangan 2023 belum terbukti di P661N; asal-usul berkas
  lokal (selain pasangan terbukti) tidak diaudit provenansnya
  di run ini, hanya hash/build-string/pasangan hash.
- Format sesi Phoenix persis belum teramati: Phoenix bisa
  memakai DA/jalur auth sendiri di luar DA2 stok — karena itu
  §7 mensyaratkan identitas DA, dan `0x7024` tanpa identitas
  tidak memvonis pasangan terbukti.
- Nol eksekusi perangkat. g=1 di S1/S6 membuka gerbang masuk
  B saja; gerbang B berikutnya (decode DRAM, chunk penyeberang,
  WDT, isi dinamis chunk #49972 — brutal9 §8) tidak digeser
  laporan ini. Probabilitas kontrol/unbrick panel10 tidak
  dihitung ulang di sini selain mempertahankan g ±0,5–0,8
  tanpa bukti Phoenix.
