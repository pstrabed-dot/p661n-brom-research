# Brutal10 — Peta rutin storage + verifikasi preloader (audit permukaan, offline)

Offline murni, read-only. Unit anonim, tidak sentuh HP, tidak flash,
tidak PoC/payload/rantai eksploitasi. Binary acuan
`preloader_b_143_8ysh.img` sha256 `44a9722d…717d9` (4.194.304 B),
VA = file + `0x1FFF10`, Thumb-2. Disassembly Capstone 5.0.7 sendiri
sesi ini (scan linear 125.512 insn `0x201000–0x24F700`, 1.331 target
BL, 2.919 target ROPI `ldr [pc]`+`add pc`); `brutal9-stack-peta.md` +
`brutal7-agent-team.md` titik mulai, bukan bukti pengganti. Semua
offset di bawah VA kecuali disebut file.

**Vonis peta: storage dan verifikasi preloader adalah dua lapis
terpisah yang rapi. (1) Storage: satu-satunya jalur baca/tulis
partisi bernama adalah `partition_read 0x2349E4` /
`partition_write 0x234A60` → `partition_op 0x23493C` (cek batas
offset+len terhadap ukuran partisi GPT) → raw LU `0x23DE64/0x23DEE0`
→ `blkdev_read/write 0x206B2C/0x206B48` (bounce-buffer untuk
unaligned) → vtable blkdev `+0x20/+0x24` (UFS type 2 blksz `0x1000`,
eMMC type 1 blksz `0x200`). Tidak ada pemanggil jalur ini dari
dispatcher host kecuali `0x95` (proinfo isi tetap). (2) Verifikasi:
image partisi (LK/TEE/ATF/dll) dimuat `part_load 0x234B54` dengan
urutan header→cert-chain→muat→hash, digerbang satu bit
`img_auth_required`; DA host diverifikasi signature ekor `0x100` B
di alamat DRAM tetap, digerbang tipe sec + flag DA-verified
`0x271958` sebelum jump. Dispatcher 24 perintah konsumennya
terpetakan §4: tidak ada perintah baca/tulis partisi, ubah
slot/misc, atau poke memori di luar whitelist sempit. Keputusan
verifikasi ditentukan global §5, semuanya di BSS/GOT — tidak ada
yang ditulis dispatcher host secara sah.**

## 1. Rutin baca/tulis partisi UFS/eMMC

### 1.1 Lapisan bernama: partition_read/write → partition_op

| Fungsi | Argumen | Pemanggil (BL scan) |
|---|---|---|
| `partition_read 0x2349E4` | `r0`=nama, `r2/r3`=offset64, stack: buf, len | 7 situs: `0x206DB0` (bootctrl), `0x207E6C` (env), `0x226EB4`, `0x22970A`, `0x23CD66`, `0x23E880`, `0x24B364` |
| `partition_write 0x234A60` | sama, `r0` op dipaksa 1 (`0x234ABC`) | 19 situs: bootctrl `0x206F8C/0x206FAE`, log/env `0x229782–0x229AC0`, `0x22A2A6`, seccfg `0x23CE08`, anti-rollback/devmsg `0x23E902–0x23ECB2`, `0x23F1DE–0x23F264`, `0x24B09C` |
| `partition_op 0x23493C` | `r0`=op (0 baca, 1 tulis), `r1`=nama, `r2/r3`=offset64, stack buf+len | hanya dua wrapper di atas (`0x234A4C`, `0x234ACA`) |

Kedua wrapper: nama NULL → error `0x200002`, `strlen > 0x3F` →
`0x200003` (`0x2349FC–0x234A14` / `0x234A78–0x234A8E`), salin nama
ke buffer stack `0x40` B, resolve suffix A/B `0x2347E8`, lalu
`partition_op`. Catatan bentuk: wrapper baca tidak menyetel `r0`
sendiri — op 0 adalah nilai kembali sukses `0x2347E8`
(`cbz r0,0x234A3E`); wrapper tulis menyetel `r0=1` eksplisit.

`partition_op 0x23493C` (assert string `partition_op` di
`0x23498A`):

1. Lookup entri GPT by name `0x2347A8` (`0x234954`); gagal →
   `0x200000` → return −1 (`0x23495C–0x234960`, `0x2349CE`).
2. Ambil blksz `0x23DE2C` (`0x234964`, hasil di `[sp+0xC]`).
3. **Cek batas**: `offset64 + len` dibandingkan
   `entri[+4] (nr_sects) × blksz` 64-bit (`0x23496A–0x234984`,
   `mul`+`cmp/adc`+`bhs`); lewat → print error, return −1
   (`0x234986–0x234998`). Ini satu-satunya cek rentang partisi;
   ia percaya penuh field entri GPT (§1.3).
4. Alamat absolut = `entri[+0] (start_lba) × blksz + offset`
   (`umlal 0x23499A–0x2349A4`).
5. Dispatch op: 0 → raw read `0x23DE64` (`0x2349A6–0x2349B4`),
   1 → raw write `0x23DEE0` (`0x2349B6–0x2349C6`), selain itu
   `0x200001`. Argumen raw: `r0=3` (part_id logis), `r2/r3`=alamat
   absolut64, stack buf+len.

### 1.2 Raw LU + blkdev (bounce, vtable)

Raw read `0x23DE64` / write `0x23DEE0` (bentuk identik):

- `blkdev = get_blkdev(1)` `0x2066C4` (`0x23DE6A–0x23DE76`);
  NULL → error `0x300000`, return −1.
- Petakan part_id logis → LU fisik `0x23DDCC` (`0x23DE92–0x23DE94`),
  hasilnya diteruskan sebagai argumen stack `+8` ke blkdev.
  Pemetaan bergantung tipe storage global `blkdev[+0]`
  (`0x23DDE8–0x23DE20`): type 1 dan type 2 memberi LU berbeda
  untuk part_id 1/2/4; part_id 3 (yang dipakai `partition_op`)
  → LU 3 di kedua tipe (`0x23DDFE–0x23DE00`, `0x23DE14`).
- Panggil `blkdev_read 0x206B2C` / `blkdev_write 0x206B48`;
  gagal → `0x300001/0x300002`, sukses → return len.

`blkdev_read/write` adalah wrapper tipis ke inti
`0x2066F0` (baca) / `0x2068F8` (tulis): argumen
`(blkdev, lba/addr64, buf, len64, LU)`. Inti menangani
unaligned head/tail lewat bounce buffer `blkdev[+0x14]`
(default buffer statis bila NULL, `0x20670A–0x20671A` /
`0x20690C–0x20691E`), bagian aligned langsung, semua dalam
aritmetika 64-bit terhadap `blkdev[+4]` blksz; transfer
sebenarnya selalu `blx [blkdev+0x20]` (baca, mis. `0x2067D2–0x2067D4`,
`0x20686C–0x206872`) / `blx [blkdev+0x24]` (tulis, `0x2069D4–0x2069D6`,
tulis unaligned = read-modify-write: baca bounce `+0x20` lalu
tulis `+0x24`, `0x2069D4–0x2069FA`). Len 0 → return 0; blkdev
NULL/blksz 0 → −1. **Tidak ada cek batas LBA di lapis ini** —
batas hanya di `partition_op` (§1.1) dan di driver (§1.4).

Registrasi blkdev (`register_blkdev 0x206698`, list global head
BSS `0x270108`, next `+0x1C`):

| Storage | Init | type `+0` | blksz `+4/+8` | read `+0x20` | write `+0x24` | bounce `+0x14` |
|---|---|---|---|---|---|---|
| eMMC | `0x22D628`, register `0x22D6E2` | 1 (`0x22D680`) | `0x200` (`0x22D65C`) | `0x22D550` | `0x22D52C` | ctx MMC |
| UFS | `0x243100`, register `0x243162` | 2 (`0x243144`) | `0x1000` (`0x243146–0x243154`) | `0x2430DC` | `0x2430B8` | ctx UFS `0x242398` |

`get_blkdev(type)` `0x2066C4` menelusuri list dan menerima
type 1↔2 sebagai alias (`0x2066CC–0x2066E6`) — pemanggil yang
minta type 1 mendapat blkdev UFS bila itu yang terdaftar.
Pemilih storage aktif `0x206CB8`: type 1 → probe MMC
`0x22D574`, type 2 → probe UFS `0x2431FC`; switch LU
`0x206D14` → `mmc_switch_part 0x22D5C4` / UFS `0x243224`.

### 1.3 Tabel partisi GPT (state yang dipercaya)

- Init sekali: `0x2346B8` (dipanggil `0x23C89A`) membersihkan
  arena DRAM tabel, setel flag GPT-valid byte = 1, lalu
  `gpt_parse 0x22475C` (`0x234712`) membaca GPT dari LU hasil
  pemetaan part_id 3 (`0x224760–0x224762`); header/entries
  dibaca dua tahap dengan buffer DRAM `+0x614A0/+0x624A0`
  (`0x224774–0x22478E`), string sukses di `0x2247E8`.
- Entri tabel stride `0x14`: `+0` start_lba, `+4` nr_sects,
  `+8` ?, `+0xC` LU/part_id, `+0x10` pointer nama. Lookup
  `0x2347A8`: bila flag GPT-valid == 1, linear scan strcmp nama
  (`0x23472C–0x234774`), cocok → salin entri + nama (maks
  `0x50`) ke entri statis dan kembalikan itu
  (`0x234752–0x234790`); flag ≠ 1 → jalur fallback
  `0x224584` (`0x23477A`). 15 pemanggil lookup (part_load,
  LK, seccfg, cert, env, dll).
- `partition_get_ab 0x2347C8` (assert `0x23485E`): nama
  `>0x3F` ditolak; bila partisi `<nama>_a/_b` ada, suffix
  dipilih dari slot aktif `get_slot_suffix 0x207068`
  (`0x23486C–0x2348B6`): baca bootctrl `0x20` B via
  `0x206D44`, magic `BCAB` (`0x42414342`, `0x207090–0x207096`),
  bandingkan priority nibble slot A/B (`0x2070A4–0x2070BE`),
  kembalikan string suffix dari tabel ROPI `0x2070DC–0x2070E0`.
  Bootctrl rusak/magic salah → suffix default entri 0.
  Konsumen slot lain: `0x207100` (set active+retry),
  `0x2071FC` (get priority), `0x207250` (mark successful),
  `0x2072CC` (is slot bootable), `0x207318` (set unbootable),
  `0x207394` (get slot dari nama) — semua baca-modifikasi-tulis
  bootctrl `0x20` B yang sama lewat `0x206D44`, pemanggil di
  pemilih slot main `0x205F78–0x2060B0` dan `0x23C448`.

### 1.4 Driver UFS di bawah vtable

- `ufs_read 0x2430DC` / `ufs_write 0x2430B8`: switch LU dulu
  `0x243034` (gagal → return error), lalu tail ke SCSI
  read `0x2410F0` / write `0x241146` dengan LBA+count hasil
  konversi byte→blok di wrapper.
- `ufs_switch_part 0x244088`: validasi kombinasi
  (part_id, LU) — jalur sah hanya pola tertentu
  (`0x2440AE–0x244168`), selain itu return `0x28`/0 tanpa
  switch; switch nyata `0x243C08` (bangun UPIU query/SCSI,
  `0x243C08–0x243D20` dst). String `ufs_switch_part` invalid
  di `0x244044`, `LBA out of range` dicetak helper
  `0x244218–0x244250` untuk status SCSI `0x21/0x25/0x29`.
- RPMB/write-protect UFS ada sebagai rutin terpisah
  (string `rpmb_ufs_set_wp` dll, wilayah `0x243000–0x244000`)
  tetapi **tidak** berada di jalur `partition_op` biasa;
  pemanggilnya jalur seccfg/efuse, bukan dispatcher host.

## 2. Jalur muat + verifikasi image partisi (LK/TEE/ATF/dll)

### 2.1 part_load 0x234B54 — urutan persis

Argumen: `r0`=blkdev, `r1`=entri partisi (`[+0]` start,
`[+0xC]` LU), `r2`=pointer alamat muat keluar/masuk, `r3`=offset
dalam partisi, stack: pointer ukuran keluar + flag anti-rollback.
7 pemanggil: TEE/ATF `0x2278BC/0x2279C0`, LK komposit
`0x22ACCA/0x22AD14/0x22AD64/0x22ADA8`, `0x247140`.

1. Buffer header = arena DRAM global `+0x764A0`
   (`0x234B5A–0x234B80`); nama partisi dari buffer global
   `0x26F3A4` via `0x234908` (`0x234B70`).
2. `img_auth_required = 0x23CBF4()` disimpan `[sp+0x14]`,
   dicetak (`0x234BAA–0x234BC0`): bit1 dari gabungan
   `0x23CAE0` (dua getter sec `0x249704/0x24971C`,
   `0x23CAEC–0x23CB02`).
3. Baca header `0x200` B di `start×blksz + offset` via
   `blkdev_read` langsung (`0x234BC4–0x234BDE`) — **melewati
   cek batas `partition_op`**, percaya entri+offset pemanggil.
4. Parse header image `0x234ADC`: magic harus `0x58881688`
   (`0x234AE2–0x234AF2`), keluaran mode `[hdr+4]`, alamat muat
   `[hdr+0x28]`, ukuran `[hdr+0x2C]`, nama `[hdr+8]`
   (`0x234B18–0x234B24`). Magic salah → −1, tidak ada muat.
5. Bila `img_auth_required != 0` (`0x234C08–0x234C0C`):
   init konteks sec `0x23C690`, lalu **cert-chain verify
   `0x249E8C(nama_partisi, nama_image)` sebelum image dimuat**
   (`0x234C12–0x234C18`); gagal → print `cert chain vfy fail`
   + assert `0x23604C` baris `0xEA` (`0x234C1E–0x234C32`) —
   assert di sini = berhenti, bukan lanjut tanpa verifikasi.
   Lalu cek tambahan `0x24BA28(0)`; gagal → assert baris
   `0xF0` (`0x234C36–0x234C54`).
6. Alamat muat: `[hdr+0x28] == -1` → pakai `*r2` pemanggil
   (`0x234CB6–0x234CCE`); mode `[hdr+4] == 0` → translasi
   `0x23FC68(addr)` (`0x234CD0–0x234CDC`); selain itu cek
   tumpang-tindih terhadap tabel mblock global (entri `0xC` B,
   wilayah `+0x48..+0x78` dari ctx global, `0x234CDE–0x234D90`)
   — overlap → assert baris `0x99/0x9F`. Header+image disalin
   dulu ke slot arena `0x200` B berikutnya (`0x234C78–0x234CC2`).
7. Muat image: `blkdev_read` ukuran `[hdr+0x2C]` ke alamat
   muat dari `header_offset + 0x200` (`0x234D92–0x234DAE`);
   tulis alamat+ukuran keluar ke pemanggil
   (`0x234DB6–0x234DC8`).
8. Bila auth: **hash verify sesudah muat** `0x24A14C(addr, size)`
   (`0x234E00–0x234E0A`); gagal → assert baris `0x11C`
   (`0x234E12–0x234E28`). Image yang gagal hash sudah terlanjur
   di RAM tujuan, tetapi assert menghentikan boot sebelum
   eksekusi — tidak ada jalur "lanjut ke LK" sesudah gagal.
9. Opsional anti-rollback `0x249D6C(nama, hdr, out)` bila
   pemanggil memberi pointer (`0x234E44–0x234E54`).

### 2.2 Cert-chain + hash (seclib)

- `cert_chain_verify 0x249E8C(part, img)`: nol-kan konteks
  global (struct cert `0x8C` B ×2, ctx hash `0x244` B dengan
  field sig-len `0x100`, hash-len `0x20`, `0x249E92–0x249F20`),
  alokasi buffer cert `0x200` (`0x249F30–0x249F46`, gagal →
  `0x100006`), lalu loop baca blok cert `0x800` B dari partisi
  cert via callback baca `0x23CD5E` (`0x249F56–0x249F64`):
  parse `0x228F5C`, entri type 1 dicocokkan namanya dengan
  nama image (`0x249F82–0x249FB0`, strcmp persis), hash entri
  `0x249CCC` (`0x249FDC–0x249FEC`). Dua tahap berikutnya
  pola sama: baca+parse+cek `0x249C30` (`0x249FF2–0x24A026`),
  verifikasi signature `0x24AA34` (`0x24A028–0x24A054`), cek
  pubk-hash `0x249C10` (`0x24A056–0x24A064`), tahap akhir
  `0x249C7C` + `0x24AD50` + banding hash `0x20` B `0x24AF00`
  (`0x24A086–0x24A0E6`, mismatch → `0x101003`). Semua gagal
  → return kode error ≠ 0, dicetak `cert verify, part=%s
  img=%s` + `img auth fail/ok` (`0x24A0EA–0x24A110`).
  Pemanggil hanya `part_load` dan jalur env `0x207EB4`.
- `img_hash_verify 0x24A14C(addr, size)`: hash `0x249CCC`
  atas image dengan parameter dari ctx cert global
  (`[ctx+0x24] − size`, `0x24A162–0x24A174`), banding `0x20` B
  terhadap hash tersimpan ctx via `0x24AF00`
  (`0x24A17C–0x24A18A`); mismatch → `0x101004`. Jadi hash
  yang menentukan berasal dari cert yang sudah diverifikasi
  tahap §2.2, bukan dari header image itu sendiri.
- Konteks sec diisi `sec_init 0x23C704`: baca partisi
  `seccfg` (nama ROPI `0x23C79E–0x23C7A2`), verifikasi
  `0x2497B4` (gagal → assert baris `0xE5`), catat rentang
  partisi cert ke global (`0x23C7A8–0x23C7BE`), anti-rollback
  `0x24983C` → flag global = 1 bila lolos
  (`0x23C7C0–0x23C7DA`), muat kunci `0x249A80(buf, 0x100)`
  (`0x23C7F6–0x23C800`). `0x23C690` menyalin hasil getter
  sec ke tiga global konteks tiap `part_load` auth.

### 2.3 LK: pilihan slot + komposit tiga image

- Main memilih nama: suffix slot dari `0x207068`, bandingkan
  2 char dengan tabel suffix (`0x22B590–0x22B5A8`); cocok →
  `lk_a` (ROPI `0x22B5B2`), tidak → `lk_b` (`0x22B6F8`).
  Muat pertama `load_part_image 0x22AC9C` (`0x22B702`):
  lookup nama `0x2347A8`, gagal → print `partition not found`
  return −1; sukses → `part_load(blkdev, entri, &addr, 0)`
  (`0x22AC9C–0x22ACCE`). Gagal muat → main berhenti di
  `0x22B70A–0x22B914`, tidak ada fallback slot sebelah di
  jalur ini.
- Lalu partisi kedua (nama dari suffix sama, `0x22B70E–0x22B736`)
  dimuat komposit `0x22ACDC`: `part_load` image-0, cek header
  berikutnya `0x234EF0` di `addr+0x200`, bila ada `part_load`
  image-1 di offset sesudahnya, lalu `part_load` image-2
  (`0x22AD0A–0x22ADAE`), finalisasi `0x23FC64` +
  `0x23FBFC/0x23FC08` (`0x22ADC0–0x22ADEC`). Tiap sub-image
  melewati gerbang cert+hash §2.1 yang sama; satu gagal →
  seluruh komposit gagal (`0x22AD1A–0x22AD24` dst).
- Image lain main dengan pola sama: partisi pertama
  (nama suffix, `0x22B344–0x22B37E`, parse sub-image
  `0x58901690` `0x22B3B0–0x22B412`) dan partisi terakhir
  sebelum lompat LK `0x22AE90` (`0x22B996–0x22B99E`).
  Alamat lompat LK berasal dari header image terverifikasi,
  bukan dari host/storage mentah.

## 3. Jalur DA host (muat + verifikasi + jump)

Dispatcher §4 cmd `0xD7` (send DA) + `0xD5` (jump), handler
`0x208B8E` / `0x208CE8`:

1. Host kirim addr/len/sig_len (BE32, di-echo); **addr host
   diabaikan**, tujuan tetap DRAM `0x40200000`
   (`0x208C00–0x208C0E`). `len > 0x400000` → assert
   download.c baris `0x22A` sebelum recv (`0x208BBA–0x208BDA`).
2. Recv `len` byte via callback tty, checksum XOR16 dikirim
   balik (`0x208C10–0x208C38`) — integritas transport saja.
3. Gerbang tipe sec `0x249620(1)` (`0x208C3E–0x208C48`):
   struct sec global field `+0` == `0x11` → return 1
   (verify aktif, `0x24962A–0x249660`); == `0x22` → bergantung
   efuse `0x24DA94` (`0x24963A–0x249644`); == 0 → return 0 =
   **verify dilewati** (`usbdl_vfy_da:disabled`,
   `0x208C4E–0x208C5C`); nilai lain → assert baris `0x4A`.
   Untuk image stok tipe `0x11` verify aktif (warisan ledger,
   konsisten kode ini).
4. Bila aktif: cek kunci internal `0x23C864` (muat kunci
   `0x249A80(buf,0x100)`, gagal → assert baris `0x42`,
   `0x23C864–0x23C886`); `len > 0x60000` → status `0x1D10`;
   `sig_len >= len` → status `0x1D18` + print
   `usbdl_verify_da: da_len < sig_len` (`0x208C64–0x208C82`);
   selain itu verify ekor: `0x23C854(da, len−sig_len, sig_len)`
   yang menolak `sig_len != 0x100` lalu tail ke
   `seclib_verify 0x249AB8` (`0x23C854–0x23C862`,
   pemanggil `0x208C84–0x208C92`). Gagal → status `0x7024`.
5. Status ≠ 0 → DA di-memset 0 sepanjang `len` + assert
   baris `0x257` (`0x208CB0–0x208CD8`): sesi mati, tidak ada
   retry dalam sesi yang sama. Sukses → flag DA-verified
   byte global `0x271958` = 1 (`0x208CDC–0x208CE6`, GOT slot
   `0x2698A0` → `0x271958`), status 0.
6. Cmd `0xD5` jump: addr host di-echo lalu diabaikan; hanya
   bila flag `0x271958 == 1` status 0, selain itu `0x7024`
   + assert baris `0x274` (`0x208CE8–0x208D34`). Argumen
   `{0x58885168, 1, 3}` ditulis `0x401FFFF4`, cache ops ARM,
   jump tetap `0x40200000` via `0x22AE30`
   (`0x208D36–0x208D68`). Flag tidak pernah direset dispatcher
   sesudah sukses — sekali verified, `0xD5` berulang dalam
   sesi yang sama tetap lolos gerbang flag (DA yang sama).

## 4. Dispatcher host 24 perintah + konsumennya

Sync `a0 0a 50 05`, timeout 300 ms, lalu loop baca 1 byte,
echo kecuali `0xFE`, dispatch rantai cmp `0x208A26–0x208B4A`
(terverifikasi ulang sesi ini: 23 cmp eksplisit + `0xFC` via
`blo 0x208B6E`); perintah tak dikenal diabaikan, loop tanpa
timeout (`0x2089F8–0x208A24`). Helper BE16/32
`0x208718/0x208740/0x208774/0x2087A4`, nilai host di-echo.

| Cmd | Handler | Konsumen / state yang disentuh |
|---|---|---|
| `0x80` | `0x208D6A` | send16 0, delay, loop kick WDT + cek power; tidak kembali normal |
| `0x95` | `0x2088F4` | **satu-satunya tulis storage**: baca proinfo `0x234` B `0x24B334`, tulis `"dram"`+byte 4 di `+8/+0xC`, tulis balik `0x24B06C`, reset `0x2459CC`. Isi tetap internal, tanpa argumen host |
| `0xA1`/`0xD2` | `0x208DCE`→`0x208860` r0=1 | write16 memori, validator §4.1, tanpa status awal/akhir (`0xD2` alias persis `0xA1`) |
| `0xA2` | `0x208DC2`→`0x2087E4` r0=1 | read16 memori, validator, status |
| `0xC4` | `0x208A5C` inline | echo dua BE32, status 0; tanpa efek |
| `0xC5`/`0xDB` | `0x208FE4` | nop, status 0 |
| `0xC6` | `0x208F38` | baca PMIC reg BE16 via `0x2379F8` mask `0xFFFF`; echo reg, 0, status, nilai |
| `0xC7` | `0x208A96` inline | tulis PMIC reg BE16 = val BE16 via `0x237A38` mask `0xFFFF`, **tanpa whitelist reg**; konsumen = daya/reset PMIC saja |
| `0xD0` | `0x208DC6`→`0x2087E4` r0=0 | read16 varian tanpa status awal |
| `0xD1` | `0x208E5C` inline | read32 memori, align %4 + count≠0 + overflow count×4 dicek (`0x208E7A–0x208E8A`), validator r2=1 |
| `0xD3` | `0x208DD2`→`0x208860` r0=0 | write16 varian dengan status |
| `0xD4` | `0x208EBA` inline | write32 memori, cek sama `0xD1` (`0x208EDA–0x208EEC`), validator r2=0 |
| `0xD5` | `0x208CE8` | jump DA §3.6, gerbang flag `0x271958` |
| `0xD7` | `0x208B8E` | send+verify DA §3.1–3.5 |
| `0xD8` | `0x208D98` | target config: bit0/1/2 dari efuse getter `0x24DA94/0x24DAF8/0x24DAE8`, send32 |
| `0xE1` | `0x208F80` | chip id 16 B `0x24919C` (nol bila gagal), send32 len + data |
| `0xE7` | `0x208FB2` | soc id 32 B `0x2491CC`, pola sama |
| `0xF0` | `0x208B26` inline | recv32, status 0 bila == `0x08825252` (`0x208B30–0x208B3C`) |
| `0xFB` | `0x208B60` | versi: send16 7, send16 0 |
| `0xFC` | `0x208B6E` | hw subcode: send16 `[0x8000004/8/C]` |
| `0xFD` | `0x208B82` | hw code: send16 `[0x8000000]` |
| `0xFE` | `0x208B4A` inline | tanpa echo, balas byte 3 |

Tidak ada cmd `0xD6` (jump BL), `0xE2` (send auth), `0xE3`
(SLA) — jatuh ke abaikan (`bne 0x2089FC`). Tidak ada konsumen
storage/partisi/slot/misc di tabel ini selain `0x95`.

### 4.1 Validator memori (konsumen 0xA1/0xA2/0xD0–0xD4)

Wrapper `0x23CCA8`: `addr+len` wrap 32-bit → error
`0x105002` (`0x23CCAC–0x23CCDA`). Inti `0x23CC38` +
kontainmen `0x23CC14` terhadap tabel ROPI: tulis
`0x2687E0` = {`0x10007000` len `0x1000`, `0x1001A080` len 4};
baca `0x2687F0` = dua range itu + {`0x11F10000` len `0x1000`}
(nilai tabel dibaca langsung sesi ini). Di luar → error
`0x105006`, status protokol `0x1000` (baca) / `0x1001`
(tulis). DRAM DA `0x40200000`, image preloader, BSS global
§5, misc/bootctrl: semua di luar whitelist, baca maupun
tulis ditolak secara sah.

## 5. Global state penentu keputusan verifikasi

| Global | Diisi oleh | Dibaca / menentukan |
|---|---|---|
| Flag DA-verified byte `0x271958` (GOT `0x2698A0`) | cmd `0xD7` sukses saja (`0x208CE4`); BSS nol awal (crt0 brutal9 §1) | cmd `0xD5` jump (`0x208D02–0x208D08`); tidak ada penulis lain di scan BL/ROPI sesi ini |
| Struct sec global (GOT dari `0x249624`), field `+0` tipe, `+4` subtipe | `sec_init 0x23C704` dari partisi `seccfg` + efuse | `0x249620` tipe `0x11/0x22/0` → verify DA aktif/efuse/mati; `0x249678` pola sama field `+4` untuk jalur image |
| `img_auth_required` (bukan global: hasil `0x23CBF4()` per `part_load`) | getter sec `0x249704/0x24971C` | gerbang cert-chain + hash di `part_load` (`0x234C0C`, `0x234E04`) |
| Konteks cert/hash global (struct `0x8C`×2, ctx `0x244`, hash tersimpan) | `cert_chain_verify 0x249E8C` (nol-kan + isi tiap panggilan) | `img_hash_verify 0x24A14C` banding hash; anti-rollback `0x249D6C` |
| Flag anti-rollback global (`0x23C7D8` store) | `sec_init` bila `0x24983C` lolos | konsumen versi image di seclib (di luar peta rinci §6) |
| Tabel kebijakan sec: 18 entri stride `0x1C` (GOT `0x23CB94`), field nama `+4/+8/+0xC`, byte policy `+0x14/+0x16` | init sec (warisan: sboot/lock state dicetak `0x23CB1C–0x23CB34`) | lookup nama partisi `0x23CB7C` → indeks; getter policy `0x23CB38–0x23CB62` |
| Tabel partisi GPT DRAM + flag valid byte (`0x234710` store) | `gpt_parse 0x22475C` sekali | lookup `0x2347A8`, batas `partition_op`, alamat `part_load` — dipercaya penuh, tanpa re-validasi per akses |
| List blkdev head `0x270108`, struct type/blksz/bounce/vtable | registrasi eMMC/UFS §1.2 | semua baca/tulis; vtable pointer di BSS, bukan ROM |
| Bootctrl misc `0x20` B (storage, bukan RAM) | `0x207100/0x207250/0x207318` + LK/Android | pilihan slot `lk_a/lk_b` §2.3, suffix partisi A/B §1.3 |
| Tabel mblock (ctx global `+0x48..+0x78`, entri `0xC` B) | init DRAM/reservasi | cek overlap alamat muat `part_load` §2.1.6 |
| Buffer nama partisi `0x26F3A4`, arena header DRAM `+0x764A0` | pemanggil `part_load` / init | nama untuk cert verify + print; header image sementara |

Pola umumnya: keputusan verifikasi = fungsi (tipe sec dari
seccfg/efuse) × (cert/hash dari partisi cert) × (flag sesi
DA). Tidak ada satu pun yang bisa disetel dispatcher host
secara sah; permukaan tulis host hanya whitelist §4.1 +
PMIC + proinfo-tetap + DRAM DA yang diverifikasi.

## 6. Pengecualian eksplisit (sisir 99% sudut ini)

- Isi kriptografi seclib (`0x249AB8`, `0x24AA34`, `0x24AD50`,
  `0x249CCC` hash, `0x24AF00` banding) dipetakan
  antarmuka+urutan saja; kebenaran RSA/hash internal tidak
  diaudit baris-per-baris sesi ini (warisan brutal3/7:
  sig `0x100` B, hash `0x20` B).
- Nilai runtime global §5 (tipe sec unit tertentu, isi
  seccfg/bootctrl/GPT unit brick, slot aktif) tidak diketahui
  offline; peta ini binary acuan, build unit lain bisa geser
  offset/layout (warisan brutal7-lateral §2).
- Konsumen flag anti-rollback + tabel kebijakan sec di luar
  `part_load`/DA (mis. LK) tidak ditelusuri tuntas; yang
  terbukti hanya penulis + lookup-nya.
- Jalur env `0x207E6C–0x207ED2` memakai cert+hash yang sama
  untuk image env; rincian format env tidak dipetakan.
- Driver SCSI UFS di bawah `0x2410F0/0x241146` dan MMC di
  bawah vtable eMMC: hanya antarmuka + switch LU dipetakan,
  bukan state machine UPIU/CMD penuh. RPMB/WP tidak diaudit.
- Assert `0x23604C` diasumsikan berhenti (pola MTK +
  tidak ada return path terlihat di situs §2/§3); perilaku
  persisnya (hang vs reset WDT) belum uji perangkat.
- Scan BL linear bisa melewatkan pemanggil tak langsung
  (vtable/callback): hitungan pemanggil = BL langsung saja.
  Penulis flag `0x271958` via pointer tak langsung tidak
  tertutup scan ini — vonis "satu penulis" = tidak ditemukan
  penulis lain, bukan terbukti mutlak.
- HW belum uji: perilaku storage rusak/GPT korup, DA recv
  terputus, PMIC reg tertentu — semua donor-only, tidak
  dieksekusi di sini.

## 7. Rekomendasi mitigasi vendor (pertahanan, bukan PoC)

1. **Samakan cek batas semua jalur baca image**: `part_load`
   membaca header+image via `blkdev_read` langsung tanpa cek
   `offset+size ≤ ukuran partisi` seperti `partition_op`
   (§2.1.3/7). Terapkan cek yang sama (termasuk overflow
   64-bit `start×blksz+offset+size`) sebelum baca pertama.
2. **Validasi field header sebelum pakai**: ukuran image
   `[hdr+0x2C]` dan alamat `[hdr+0x28]` hanya dicek overlap
   mblock pada satu cabang mode (§2.1.6); cabang `addr==-1`
   dan mode 0 melewati cek itu. Terapkan cek rentang DRAM +
   ukuran maksimum partisi di semua cabang, sebelum muat.
3. **Jangan muat sebelum hash untuk image sensitif**, atau
   muat ke arena karantina lalu salin sesudah hash lolos —
   saat ini image gagal hash sudah berada di alamat tujuan
   final dan hanya assert yang mencegah eksekusi (§2.1.8).
   Assert harus terbukti fail-closed (reset terkendali),
   bukan hang yang bisa dilanjutkan.
4. **Reset flag DA-verified** di awal tiap cmd `0xD7` dan
   sesudah `0xD5`, ikat flag ke hash DA yang diverifikasi,
   supaya jump berulang/DA tertukar dalam sesi tidak lolos
   gerbang lama (§3.6).
5. **Tipe sec 0 = verify mati harus mustahil di produksi**:
   `0x249620` return 0 melewatkan verifikasi DA sepenuhnya
   (§3.3). Bila fitur debug, gerbang efuse permanen + log,
   jangan hanya field seccfg yang bisa korup.
6. **Whitelist PMIC cmd `0xC7`** ke reg daya yang memang
   dibutuhkan servis; saat ini reg 16-bit apa pun bisa
   ditulis host pra-auth (§4).
7. **Integritas tabel GPT/bootctrl**: entri GPT dan priority
   bootctrl dipercaya penuh untuk batas+slot (§1.1, §1.3,
   §2.3). Tambahkan CRC/range sanity (start+nr dalam
   kapasitas LU, nama tercetak) saat parse, dan fallback
   slot sebelah yang terverifikasi bila slot terpilih gagal
   cert/hash — saat ini gagal = berhenti (§2.3).
8. **Pisahkan vtable/flag dari BSS yang bisa ditimpa**:
   list blkdev, flag DA, konteks cert di BSS biasa (§5);
   pertimbangkan MPU/region read-only sesudah init untuk
   vtable + flag, sejalan mitigasi layout brutal9 §6.

## 8. Vonis + keyakinan

- Peta storage §1 (wrapper→op→raw→blkdev→vtable, cek batas
  satu titik, GPT/bootctrl dipercaya): **tinggi (±90%)**,
  disassembly langsung + tabel dibaca dari binary.
- Urutan verifikasi image §2 + DA §3 (cert sebelum muat,
  hash sesudah muat, sig ekor `0x100`, flag jump):
  **tinggi (±90%)** untuk urutan/gerbang; isi kripto
  internal pengecualian §6.
- Dispatcher 24 + konsumen §4: **tinggi (±95%)**,
  rantai cmp diverifikasi ulang cmp-per-cmp sesi ini.
- Global penentu §5: **sedang-tinggi**; penulis tak langsung
  tidak tertutup scan (§6).
- Dampak: sudut storage+verifikasi tidak memberi permukaan
  host baru — tidak ada perintah partisi/slot, verifikasi
  DA/LK berlapis cert+hash+flag. Yang tersisa sebagai
  catatan desain adalah §7.1–7.5 (cek batas part_load,
  muat-sebelum-hash, flag tak direset, sec-type 0, PMIC
  tanpa whitelist), semuanya fakta peta untuk vendor,
  bukan jalur unbrick terbukti.
