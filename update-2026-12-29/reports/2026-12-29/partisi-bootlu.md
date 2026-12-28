# Partisi/boot-LU force-BROM P661N — bedah 29 Des 2026

Offline read-only. Tidak ada HP disentuh.
Acuan awal: `bedah-28des/jalur-2-forcebrom.md` §5–6.
Bahan utama: `~/workspace/your_files/dump_preloader_ufs.bin`
4.194.304 byte, sha256
`0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73`,
identik byte-per-byte dengan `~/workspace/user/files/preloader_a_1_trrv.img`
(hash sama); `preloader_b_143_8ysh.img` 4.194.304 byte sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`.
VA = file offset + 0x1FFF10. Disassembly sendiri (Capstone Thumb).

## Vonis ringkas (temuan baru)

1. **Tidak ada scatter/GPT P661N asli di workspace lokal** pada scope
   yang dicek. Jadi isi tabel partisi runtime unit tetap belum
   terukur langsung. Keyakinan: tinggi (hasil pencarian negatif
   terbatas, scope di §1).
2. **Tabel partisi runtime preloader dibangun dari GPT**, bukan dari
   scatter dan bukan entri hardcoded: parser GPT 0x224374 membaca
   entri 0x80 byte, nama UTF-16 di +0x38, first/last LBA +0x20/+0x28.
   Keyakinan: tinggi.
3. **`part_rw` selalu memakai region generik 3** — nilai yang sama
   persis dengan yang dipakai membaca GPT (0x224584/0x22475c) — dan
   **mengabaikan field region di entri partisi** (+0xc). Keyakinan:
   tinggi (disassembly 0x23493c).
4. Konsekuensi yang mengubah asumsi lama: tulis 0x800 force-BROM
   **tidak secara eksplisit memilih boot LU** (tidak ada bBootLunEn,
   tidak ada pemilihan LU1/LU2 di jalur ini). Ia menulis ke region
   generik 3 pada LBA dari entri GPT bernama `preloader` /
   `preloader_<slot aktif>` — **bila entri itu ada di GPT**. Bila GPT
   user-LU tidak punya entri itu, lookup gagal `0x200000` dan tidak
   ada yang dinolkan. Mana yang benar di P661N: **tidak tahu**,
   penentunya readback GPT unit. Ini abu-abu baru yang lebih tajam
   dari §6 laporan 28 Des ("parkir vs fallback"): sebelumnya itu
   ada gerbang "apakah tulisnya mengenai header boot LU sama sekali".
5. Metadata AB yang dibaca 0x207068 terpetakan persis: partisi
   `misc` (fallback `bootctrl`), offset **0x800**, 0x20 byte, magic
   `0x42414342` di +4, byte slot di +0xc/+0xe. Keyakinan: tinggi.

## 1. Scatter/firmware lokal: tidak ditemukan yang asli

Scope pencarian (`rg --files` terbatas, bukan find seluruh home):
`goals/aio-p661n-brick-rescue-app/hidden_files`, `workspace/your_files`,
`workspace/rea-cases`, plus `workspace/user/files` (bahan laporan lama).

- Tidak ada file scatter P661N/MT6833 asli (`*scatter*.txt`,
  `MT6833*.txt`) di scope itu. Yang ada: `hidden_files/scatter-test/`
  berisi uji parser dengan **scatter sintetis** gaya MTK V1.1.2
  (HASIL-UJI.txt menyebut eksplisit "scatter sintetis"; entri
  preloader-nya region `EMMC_BOOT1_BOOT2` — itu data uji karangan,
  bukan bukti P661N). Di rea-cases hanya scatter Samsung
  (A326B/MT6853) dan XML SPFT generik, bukan P661N.
- Tidak ada dump GPT/misc/bootctrl P661N di scope itu. Dump yang ada:
  preloader_a/b + expdb (user/files), DA MT6833, payload kamakiri.
- Jadi pertanyaan "tabel runtime punya entri persis `preloader` atau
  hanya `preloader_a/b`" **tidak bisa dijawab dari file lokal**;
  yang bisa dijawab adalah dari mana tabel itu dibangun (§2), dan
  itu menggeser pertanyaannya menjadi isi GPT unit.

Fakta vs inferensi: ketiadaan file = fakta scope pencarian.
Bukan bukti scatter/GPT tidak ada di tempat lain.

## 2. Tabel runtime = GPT region generik 3

- Init tabel 0x2346b8 (dipanggil main 0x22b054): hanya memset tiga
  area cache (0x2800/0xa00/0x2800 byte di heap+0x760a4/0x788a4/
  0x798a4), set flag init=1, lalu 0x22475c(0) inisialisasi storage.
  **Tidak ada entri partisi hardcoded** yang ditanam di init ini.
  Keyakinan: tinggi.
- Lookup 0x234726: bila cache siap, jalan di entri stride 0x14,
  nama di +0x10 (pointer), cocok string 0x23df6c; bila belum,
  0x224584(name) mem-parse GPT langsung.
- Parser 0x224374: entri GPT stride 0x80; nama UTF-16 +0x38
  dikonversi 0x223ddc; first_lba u32 +0x20 → entri+0; size blok
  (last-first+1, last u32 +0x28) → entri+4; atribut GPT u32 +0x30 →
  entri+8; region (argumen pemanggil) → entri+0xc; nama → entri+0x10.
  Catatan: LBA dipotong 32 bit (hanya byte +0x20..0x23 dibaca).
- GPT dibaca 0x224584/0x22475c dengan region hasil
  `0x23ddcc(3)`. Jadi GPT yang diparse adalah GPT di region
  generik 3 — secara fungsi itu region user (GPT tidak tinggal di
  boot LU/RPMB). Label "user" = inferensi kuat dari peran, bukan
  string di dump. Keyakinan: tinggi untuk mekanismenya, sedang-tinggi
  untuk labelnya.
- String `preloader_a`/`preloader_b` **tidak ada** di dump preloader
  (scan string: hanya `preloader` polos, mis. VA 0x25b262 tabel
  policy sboot, dan `preloader_p661n_h334.bin` 0x269cf7). Nama
  bersuffix hanya hasil tempelan `_a`/`_b` saat runtime (§5 lama).
  Keyakinan: tinggi.

## 3. part_rw/storage: boot LU tidak dipilih di jalur ini

Rantai tulis force-BROM (verifikasi ulang):
`part_write` 0x234a60 → resolusi nama 0x2347e8 → `part_rw` 0x23493c
(r0=1 tulis) → `storage_write` 0x23dee0 → core 0x2068f8 →
ops node +0x24 (write block), +0x20 (read block untuk RMW parsial).

Di `part_rw` 0x23493c:

- Entri dari lookup 0x2347a8(name); kosong → error 0x200000.
- Ukuran blok dari node storage 0x23de2c (node+4).
- Offset absolut = `entri.first_lba * block_size + offset_user`
  (umlal 0x23499e); cek batas `offset+len <= entri.size*block_size`
  0x23496a–84.
- Region: **`movs r0,#3` hardcoded** di 0x2349ac (baca) dan
  0x2349be (tulis). Field region entri (+0xc) tidak pernah dibaca
  di fungsi ini. Satu-satunya caller storage read/write generik
  0x23de64/0x23dee0 di seluruh dump adalah part_rw ini
  (scan BL), selalu dengan 3.
- `storage_write` 0x23dee0: node = 0x2066c4(1) (cari storage tipe
  1/2 yang saling cocok = boot storage generik), region diterjemah
  0x23ddcc(3), diteruskan apa adanya ke core/ops sebagai argumen
  stack terakhir. Core 0x2068f8 hanya urusan alignment/RMW blok;
  tidak ada pemilihan LU di sana.

Penerjemah region 0x23ddcc (input generik r4, tipe node [node+0]):

| input | tipe node 1 | tipe node 2 |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 0 | 3 |
| 4 | 3 | 4 |
| lain | 0/1 (rumus) | 3 |

Pola tipe-1 (3→0, 4→3) cocok persis akses partisi eMMC
(0=user,1=boot1,2=boot2,3=rpmb); pola tipe-2 meneruskan nomor
apa adanya, cocok LUN UFS bernomor sama dengan enum generik
(1/2=boot LU, 3=user, 4=rpmb). Pemetaan "tipe1=eMMC, tipe2=UFS"
dan label region = **inferensi** (tidak ada string enum di dump),
tetapi konsisten dengan: GPT dibaca region 3, dan string driver
`UFS_LU_BOOT1/BOOT2/USER` ada di jalur RPMB WP (VA 0x25e63c/0x25e669/
0x25e696) — bukan di jalur part_rw. String `bBootLunEn`/`BootLun`
tidak ada di dump. Keyakinan: tinggi untuk tabel angka,
sedang-tinggi untuk labelnya.

**Jawaban pertanyaan (2):** tulis 0x800 itu ke LU mana ditentukan
bukan oleh bBootLunEn dan bukan oleh slot metadata, melainkan oleh
(a) region generik 3 yang hardcoded (= region GPT/user), dan
(b) first_lba entri GPT bernama hasil resolusi. Slot metadata misc
hanya menentukan suffix nama (`_a`/`_b`) pada cabang suffix; ia
tidak memilih LU. Bila entri `preloader`/`preloader_a` tidak ada di
GPT region-3, tulis tidak terjadi sama sekali (error 0x200000,
diabaikan handler). Bila ada, yang tertulisi adalah LBA GPT-nya di
region 3 — apakah LBA itu secara fisik header boot LU bergantung
isi GPT/driver UFS unit, **belum terbukti** dari bahan lokal.

Ini melemahkan kalimat lama "header preloader slot aktif dinolkan"
menjadi bersyarat: benar hanya bila GPT unit memang memuat entri
itu dengan LBA yang memetakan ke header boot LU slot aktif.
Desain fitur MTK menyiratkan pada platform asal entri itu ada dan
memetakan benar; untuk P661N UFS A/B itu belum terukur.
Keyakinan pelemahan ini: tinggi (mekanisme), hasil unit: tidak tahu.

## 4. Metadata AB misc: format/offset persis

0x207068 (get suffix) → 0x206d44(buf, 0) baca metadata:

- Partisi: global flag di 0x2659ec (init -1); pertama kali dicek
  `part_exists("misc")` (string VA 0x24fb80): ada → flag 0, tidak
  ada → flag 1. Nama dari tabel 0x2659f0 = [`misc`, `bootctrl`].
- Baca: part_read(nama, offset **0x800**, len **0x20**) ke cache
  BSS; salin 0x20 byte ke buf pemanggil (0x206e9e).
- Validasi di 0x206d44: magic u32 di **+4** harus `0x42414342`
  ("BCAB" little-endian; literal di 0x206fd8), CRC32 (0x206b64,
  0x1c byte) disimpan di +0x1c; magic/CRC rusak → init default
  (byte +8=1, +0xc=0xff, +0xe=0x7f, CRC ditulis ulang) dan
  ditulis balik ke offset 0x800 yang sama. Ada juga jalur konversi
  format AVB (string VA sekitar 0x24fbc0–0x24fd40).
- 0x207068 menilai: magic +4 tidak cocok → kembalikan suffix
  default tabel[0] = `_a` (bukan NULL); baca gagal → NULL.
  Byte slot0 **+0xc**, slot1 **+0xe**: prioritas = nibble bawah
  (`&0xf`), retry = bit 4–6 (`ubfx #4,#3`, hanya di-print).
  prioritas slot0 >= slot1 → indeks 0 (`_a`, string 0x24f762),
  selain itu indeks 1 (`_b`, 0x24f741); tabel suffix di 0x2659f8.
  Bit successful (bit7) tidak dinilai di fungsi ini.
- Layout ini = boot_control MTK bergeser 4 byte dari AOSP
  (magic di +4 bukan +0; slot_info mulai +0xc, stride 2 byte).
  Label field selain yang dibaca kode = inferensi dari format
  boot_control publik + nilai default; offset/magic/nibble yang
  dibaca = fakta disassembly. Keyakinan: tinggi.

Catatan: karena 0x206d44 bisa **menulis balik** default bila
metadata rusak, membaca suffix bukan operasi murni read-only
terhadap misc — tetapi itu di luar jalur force-BROM itu sendiri
dan hanya terpicu metadata korup.

## 5. Fakta / inferensi / tidak tahu

Fakta (disassembly/file, keyakinan tinggi):
- Tidak ada scatter/GPT/misc P661N asli di scope lokal §1.
- Tabel runtime dari GPT region generik 3; entri 0x14 byte
  {first_lba, size_blk, gpt_attr, region, name_ptr}.
- part_rw region hardcoded 3, region entri diabaikan; offset =
  first_lba*block_size.
- Penerjemah region 0x23ddcc tabel angka §3.
- Metadata AB: misc/bootctrl offset 0x800, magic +4, slot byte
  +0xc/+0xe, prioritas nibble bawah, default `_a`.
- Dump yang dibedah = preloader_a persis (hash).

Inferensi (sedang-tinggi):
- Region generik 3 = user, 1/2 = boot1/boot2, 4 = rpmb;
  tipe node 1 = eMMC, 2 = UFS.
- Label field boot_control selain yang dibaca kode.

Tidak tahu (penentu, urut termurah):
1. Isi GPT unit: ada entri `preloader`/`preloader_a`/`preloader_b`
   atau tidak, first_lba/size-nya. Readback GPT read-only lewat DA
   yang sudah lolos menutup §3 sekaligus cabang nama-persis §5 lama.
2. Bila entri ada: LBA itu memetakan fisik ke boot LU atau area
   user biasa (butuh peta LUN driver/DA unit yang sama).
3. Parkir BROM vs fallback slot (§6 lama) — tetap belum tertutup,
   dan sekarang antre sesudah nomor 1–2.
4. DA/auth sesudah BROM — tidak berubah dari laporan 28 Des.

Uji read-only termurah yang menutup paling banyak: readback GPT
(user LU) + misc 0x800/0x20 + expdb dalam satu sesi DA stok yang
sudah lolos. Tanpa itu, klaim "force-BROM menolkan header boot LU
slot aktif di P661N" berstatus **belum terbukti**, bukan fakta.
