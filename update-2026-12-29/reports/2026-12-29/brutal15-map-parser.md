# Brutal15 — Parser `.map` P661N: `ParseBlockMapFile` + `CreateFromBlockMap` tuntas

Tanggal bedah: 29 Des 2026. Offline murni, analisis statis instruksi-per-instruksi.
**Tidak ada PoC, tidak ada eksekusi binary, tidak ada flash, tidak ada sentuh HP,
tidak ada kirim pesan.** Unit brick anonim; tidak ada identitas pemilik/unit.
Titik berangkat: `brutal13-recovery-dalam.md` §4.3 (`.map` = taint pra-signature
terkuat userspace, batas parser belum dibedah) + `brutal14-panel.md`
(`ΔE_rec ≥ 0` tak-terkuantifikasi, penentu offline termurah = batas parser `.map`).
Laporan ini menutup batas itu.

## 0. Vonis ringkas

1. **Tidak ada overflow yang bisa dieksploitasi di parser `.map`.** Semua
   aritmetika panjang/jumlah di `ParseBlockMapFile`, `RangeSet::PushBack`,
   `RangeSet::GetSubRanges`, `FuseBlockDataProvider::ReadBlockAlignedData`,
   `run_fuse_sideload`, dan konsumen kedua `MemMapping::MapBlockFile`
   terbukti terikat atau wrap-nya tidak memberi jangkauan baru (bukti §5).
2. **Satu-satunya wrap nyata: `byte_offset = range_start × block_size`**
   (mul 64-bit, `ReadBlockAlignedData` lib `0x55b8`, `MapBlockFile` recovery
   `0x1aba94`). Range start raksasa (termasuk dari token negatif, §3.3) bisa
   meng-alias offset kecil. Itu **bukan jangkauan baru**: offset kecil yang
   sama bisa dipilih langsung dengan range start kecil, karena path dan
   ranges memang bebas. Offset negatif hasil wrap ditolak `pread`/`mmap`.
3. **Batas efektif jauh lebih ketat dari dugaan brutal13.** Caller recovery
   memasang `fuse_block_size = 65536` (`0xd5ec8`), ctor mewajibkan
   `65536 % source_block_size == 0` atau FATAL (`0x53d4–0x53ec`), jadi
   `block_size` `.map` yang hidup hanya pangkat dua 1…65536.
   `run_fuse_sideload` membatasi jumlah blok FUSE ≤ 262.144
   (`0x6244–0x624c`), jadi `file_size` efektif ≤ 16 GiB, dan parser sendiri
   membatasi total blok sumber ≤ 2³²−1 (`0x9eb8–0x9ebc`).
4. **Path tetap bebas total**: tanpa allowlist/prefix/`fstat`/`S_ISBLK`/
   `O_NOFOLLOW`; `open(path, O_RDONLY)` persis flags 0 (`0x58f0–0x58f4`),
   symlink diikuti. Ini baca-arbitrer sebagai root recovery ke dalam
   verifier, bukan tulis, bukan eksfiltrasi (§6).
5. **Ranges bebas urutan/overlap/duplikat**, dikonsumsi sebagai konkatenasi
   logis urutan file. Tidak ada cek terhadap ukuran device/partisi tujuan.
   Di luar device = baca gagal, bukan bocor.
6. **Temuan kecil baru, semua DoS/kebenaran, bukan bypass:**
   (a) `sscanf` longgar — token negatif diterima sebagai u64 raksasa,
   sampah ekor baris diabaikan, errno tidak dicek (§3.3);
   (b) nilai balik `RangeSet::PushBack` diabaikan parser (`0x9f50`) —
   terbukti tak terjangkau gagal dalam konteks parser (§5);
   (c) bug offset ekor `ReadBlockAlignedData` bila fetch terakhir
   < `source_block_size` (`0x56e8–0x56f0`) — data salah, signature gagal;
   (d) `block_size` bukan pembagi 65536 = abort proses anak FUSE;
   (e) konsumen kedua `MemMapping::MapBlockFile` (jalur BCB
   `--update_package=@…`, bukan picker SD) mem-`mmap` ranges tanpa batas
   pembagi/cap blok — risiko SIGBUS/OOM di proses recovery utama (§7).
7. **Peluang tidak berubah angka.** Kandidat bernama "overflow parser `.map`"
   gugur; yang tersisa dari `ΔE_rec` panel14 adalah baca-arbitrer-ke-verifier
   yang sudah dikenal brutal13, tetap tak-terkuantifikasi, tetap di belakang
   gerbang recovery-terjangkau + menu SD manual + loan + anti-crack.
   Kontrol ±2,8–10,1% dan unbrick gratis ±0,1–1,7% (panel14) tidak digeser
   laporan ini.

## 1. Bahan dan hash

Sama persis acuan brutal13, diverifikasi ulang sesi ini:

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `vendor_boot_141_inys.img` | 67.108.864 | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| `system/lib64/libfusesideload.so` | 52.984 | `851a03beed27312e923061e5f200353f0a14b572a6b694b801ca424edcd82701` |
| `system/bin/recovery` | 1.859.120 | `000e58443768d3e1a518776f71d3822ea26b541ea7886b682164f8195411b615` |

Offset = offset file = VA PIE binary terkait. Fungsi yang dibedah tuntas:

| Fungsi | Alamat | Ukuran |
|---|---|---:|
| `BlockMapData::ParseBlockMapFile` (lib) | `0x9be0` | 1908 |
| `BlockMapData::ParseBlockMapFile` (salinan statis recovery) | `0x1aae40` | 1908 |
| `FuseBlockDataProvider::CreateFromBlockMap` (lib) | `0x5864` | 712 |
| `FuseBlockDataProvider` ctor (lib) | `0x52fc` | 540 |
| `FuseBlockDataProvider::ReadBlockAlignedData` (lib) | `0x5518` | 844 |
| `RangeSet::PushBack` (lib) | `0x7364` | 400 |
| `RangeSet::GetSubRanges` (lib) | `0x7f90` | 1016 |
| `run_fuse_sideload` (lib) | `0x619c` | 2796 |
| `fetch_block` (lib) | `0x6c88` | — |
| `MemMapping::MapBlockFile` (recovery) | `0x1ab7cc` | 1520 |
| `MemMapping::MapFile` (recovery) | `0x1abdbc` | 1060 |
| `Package::CreateMemoryPackage` (recovery) | `0xe0870` | — |
| Child install-via-FUSE (recovery, statis) | `0xd5dd4` | — |

Salinan statis `ParseBlockMapFile` di recovery identik instruksi dengan
salinan lib (diff ternormalisasi hanya encoding offset string). Jadi satu
vonis parser berlaku untuk dua konsumen: FUSE (picker SD) dan mmap (BCB).
`RangeSet::Parse` lib `0x7504` **tidak** dipakai jalur `.map` (tidak ada
caller di lib); parser `.map` memakai `sscanf` + `PushBack` langsung.

## 2. Format persis dari kode

`ParseBlockMapFile(path)` lib `0x9be0`, sumber
`bootable/recovery/otautil/sysutil.cpp` (string `0x34d3`):

```text
<baris 0: path block device, utuh satu baris>
<baris 1: file_size block_size>        sscanf "%lu%u"  0x370f, call 0x9d68
<baris 2: range_count>                 sscanf "%zu"    0x3989, call 0x9e98
<baris 3..: end start>  (per range)    sscanf "%lu%lu" 0x3636, call 0x9f2c
```

Urutan token range terbukti dari register: token pertama masuk
`[sp,#0x28]`, token kedua `[sp,#0x20]`; `ldp x2,x1,[sp,#0x20]` di `0x9f38`
lalu `PushBack(pair{x1,x2})` di `0x9f50`, dan `PushBack` mewajibkan
`x2 > x1` (`subs x21,x2,x1; b.ls` gagal, `0x7380–0x738c`). Jadi
**token1 = end (eksklusif), token2 = start**, pair tersimpan
`(start, end)`, panjang = `end − start` dalam satuan blok sumber.

Alur: `ReadFileToString(path, &content, false)` `0x9c20` (argumen ketiga 0;
seluruh file `.map` dibaca ke RAM, tanpa cap ukuran di call ini) →
`Trim` `0x9c38` → `Split("\n")` `0x9c5c` (delimiter `0xa02` di
`0x9c3c–0x9c4c`). Hasil sukses `BlockMapData` 0x48 byte:
`filename` string di `+0x00`, `file_size` u64 di `+0x18`,
`block_size` u32 di `+0x20`, `RangeSet` (vector pair + total blok)
di `+0x28` (konstruksi `0xa1c4–0xa200`). Gagal di titik mana pun =
optional kosong (nol 0x48 byte, mis. `0x9fe0–0x9fec`).

## 3. Validasi len / ranges / path, instruksi per instruksi

### 3.1 Struktur dan ukuran

| Cek | Bukti | Akibat |
|---|---|---|
| Jumlah baris > 3 (minimal 4) | hitung `bytes/24`, `cmp x8,#3; b.hi` `0x9c80–0x9c9c`; gagal `Block map file is too short: ` `0x396b` | tolak |
| Baris 1 parse tepat 2 angka | `cmp w0,#2; b.ne` `0x9d6c–0x9d70` | tolak |
| `file_size != 0` dan `block_size != 0` | `cbz` `0x9d74–0x9d80`; `Invalid size in block map file` `0x34f9` | tolak |
| Baris 2 parse tepat 1 angka | `cmp w0,#1; b.ne` `0x9e9c–0x9ea0` | tolak |
| `total_blocks = (file_size−1)/block_size + 1` | `sub/udiv/add` `0x9ea4–0x9eb4` | rumus ceil, aman overflow karena keduanya ≠ 0 |
| `total_blocks ≤ 0xFFFFFFFF` | `lsr x8,x21,#0x20; cbnz` tolak `0x9eb8–0x9ebc` | tolak |
| `range_count != 0` | `cbz` `0x9ec0–0x9ec4` | tolak |
| `lines.size() == range_count + 3` persis | `add x8,x8,#3; cmp; b.ne` `0x9ee0–0x9ee8`; `Invalid data in block map file` `0x38a5` | tolak |

Tidak ada cek lain atas `file_size`/`block_size` di parser: `block_size`
tidak wajib pangkat dua di sini, `file_size` tidak dibandingkan ukuran
device apa pun. Batas efektif datang dari hilir (§4).

`range_count + 3` tidak bisa wrap menipu: kesamaan dengan
`lines.size() ≥ 4` menuntut `range_count = lines.size() − 3` modulo 2⁶⁴,
yang untuk `lines.size() ≥ 4` hanya terpenuhi nilai kecil sebenarnya.
`range_count` dengan demikian terikat jumlah baris nyata file di RAM.

### 3.2 Ranges

Loop `i = 0..range_count−1`, baris `3+i` (offset `i×0x18 + 0x48` dari
`lines.data`, `0x9f04–0x9f1c`):

| Cek | Bukti |
|---|---|
| Parse tepat 2 angka | `cmp w0,#2; b.ne` `0x9f30–0x9f34`, `failed to parse range ` `0x3760` |
| `end > start` unsigned (panjang ≥ 1) | `subs x8,x2,x1; b.ls` tolak `0x9f38–0x9f40`, `Invalid range: ` `0x30a4` |
| Panjang ≤ sisa blok | `subs x21,x21,x8; b.lo` tolak `0x9f44–0x9f48` (borrow = tolak) |
| Masuk `RangeSet` | `PushBack` PLT `0x9f50`, nilai balik **diabaikan** |
| Jumlah panjang == `total_blocks` persis | sisa `x21` wajib 0, `cbz x21` `0xa18c`; selain itu `Invalid ranges: remaining blocks ` `0x3680` |

Konsekuensi: jumlah panjang ranges terkunci persis `total_blocks`
(≤ 2³²−1), tiap panjang ≥ 1 dan ≤ `total_blocks`. Yang **tidak** dicek:
urutan naik, overlap, duplikat, start/end terhadap ukuran device,
start/end terhadap `total_blocks` (start boleh raksasa asal panjang
kecil). Ranges dikonsumsi urutan file sebagai konkatenasi logis
(`GetSubRanges` jalan sekuensial, §5), jadi overlap = baca ulang blok
fisik yang sama, urutan acak = paket terpermutasi. Keduanya hanya
menghasilkan byte paket yang tetap masuk verifier.

### 3.3 Kelonggaran `sscanf` (taint sintaks)

Semua angka lewat `sscanf` `%lu`/`%u`/`%zu` tanpa cek errno, tanpa cek
sampah ekor, tanpa cek tanda:

- Sampah sesudah angka diabaikan: baris ukuran/count/range boleh
  berembel token lain; yang dihitung hanya konversi yang diminta
  (`cmp w0` terhadap jumlah konversi, bukan akhir string).
- Tanda `+`/`-` dan spasi awal diterima semantik `strtoul` C: token
  negatif menjadi u64 raksasa (mis. end `−1` = 2⁶⁴−1, start `−2` =
  2⁶⁴−2, panjang 1 — lolos semua cek §3.2). Implementasi bionic
  `vfscanf` tidak ada di bahan; vonis ini dari semantik C `sscanf`
  yang dirujuk format string, dicatat sebagai pengecualian §9.
- Token melebihi u64: perilaku saturasi/trunkasi bionic tidak dibedah
  dari binary libc (tidak di bahan). Untuk `%u` (`block_size`) token
  ≥ 2³² tidak divonis wrap-ke-kecil; batas hilir §4 tetap menyaring
  nilai akhir yang tersimpan.
- Desimal saja: `0x…` terbaca `0` lalu sampah, praktis ditolak cek
  jumlah konversi/nol.
- Baris path utuh: spasi interior dipertahankan, `\r` sisa CRLF di
  baris 0 ikut ke path (Trim hanya ujung keseluruhan file) sehingga
  `.map` CRLF gagal open path; NUL interior memotong path di `c_str`
  saat open. Baris angka kebal `\r` karena sampah ekor diabaikan.

### 3.4 Path

Parser tidak memvalidasi path sama sekali; baris 0 disalin apa adanya
(`basic_string` copy `0xa1e4–0xa1e8`). Validasi satu-satunya di
`CreateFromBlockMap` lib `0x5864`:

- Panjang filename 0 → return nullptr (`cbz` `0x58b0–0x58c4`).
  (Sesudah `Trim`, baris 0 kosong praktis tak tercapai; cek tetap ada.)
- `open(c_str, 0)` — `mov w1,wzr` `0x58f0`, `__open_2` PLT `0x58f4`:
  flags persis **O_RDONLY**, tanpa `O_NOFOLLOW`, tanpa `O_CLOEXEC`,
  tanpa `O_NONBLOCK`. Symlink diikuti, path relatif terhadap cwd
  proses anak (cwd tidak diverifikasi dari binary; pengecualian §9).
- Retry hanya EINTR: `cmp w8,#4; b.eq` ulang `0x5914–0x5920`.
  Gagal lain → log `Failed to open ` `0x3167`, return nullptr.
- **Tidak ada** `fstat`/`stat`, cek `S_ISBLK`, cek ukuran device,
  allowlist prefix, atau perbandingan path dengan `/sdcard` di
  `0x5864–0x5b2c`. Direktori lolos open (baca gagal kemudian),
  FIFO bisa memblokir open O_RDONLY sampai timeout induk,
  file reguler/char device/block device semua diterima sebagai fd.
- Sesudah open, fd dibungkus `unique_fd` (`0x592c–0x5944`), provider
  dialokasi 0x40 byte (`0x5948`), ranges disalin `memcpy`
  (`0x5964–0x59a0`), ctor dipanggil `0x59c4` dengan
  `(file_size, fuse_block_size dari caller, fd, block_size .map, ranges)`.
- `Valid()` lib `0x5ccc` hanya cek `fd != −1`; child recovery
  mengeceknya sebelum `run_fuse_sideload` (`0xd5f44–0xd5f50`), lalu
  `umount2("/sdcard", MNT_DETACH)` bila path paket berawalan `/sdcard`
  (`0xd5f54–0xd5f7c`) — fd yang sudah terbuka tetap hidup sesudah
  unmount, termasuk bila path di dalam `.map` menunjuk file di SD itu
  sendiri. Penanda `.map` di child adalah prefix `@` pada path paket
  (`StartsWith` 1 char `0xd5e04–0xd5e14`, dikupas 1 char), dipasang
  `ApplyFromSdcard` untuk akhiran `.map` (brutal13 §4.2).

## 4. Batas hilir yang mengunci parser (jalur picker SD)

1. **Caller**: child recovery `mov w1,#0x10000` di `0xd5ec8` →
   `CreateFromBlockMap(path, 65536)`. Sama untuk `.zip`
   (`0xd5f24–0xd5f28`).
2. **Ctor** lib `0x52fc`: simpan `fuse_block_size_ [this+0x10]`,
   `file_size_ [this+8]`, fd `[this+0x14]`, `source_block_size_ [this+0x18]`,
   ranges `[this+0x20..0x38]`. Cek
   `fuse_block_size_ % source_block_size_ == 0`:
   `udiv/msub` `0x53d4–0x53e0`, `cbnz` → `Check failed:
   fuse_block_size_ % source_block_size_` `0x3829`, LogMessage
   severity 6 (FATAL) `0x5420–0x5510`. Pembagi nol mustahil
   (`block_size != 0` parser). Jadi `block_size` hidup =
   pembagi 65536 = {1,2,4,…,65536}; selain itu proses anak FUSE abort
   sebelum mount, induk menunggu timeout lalu kill (brutal13 §4.2).
3. **`run_fuse_sideload`** lib `0x619c`: `fuse_block_size` wajib
   4096…4 MiB (`cmp #0xfff; b.ls` gagal `0x61f0–0x61f4`,
   `cmp #0x400000; b.hi` gagal `0x61f8–0x61fc`) — 65536 lolos.
   `num_blocks = (file_size−1)/65536 + 1` (`0x6238–0x6240`) wajib
   ≤ 262.144 (`cmp w2,#0x40000; b.hi` `0x6244–0x624c`,
   `file has too many blocks (%u)` `0x3358`). Cap ini tidak bisa
   di-wrap: `file_size ≤ block_size × (2³²−1)` dari parser dan
   `block_size ≤ 65536` dari ctor, jadi `num_blocks ≤ 2³²−1` dan
   perbandingan 32-bit di `0x6244` melihat nilai sebenarnya.
   Efektif: **`file_size ≤ 262.144 × 65.536 = 16 GiB`**, vektor hash
   per blok ≤ 262.144 × 32 B = 8 MiB (`__append` `0x6260`),
   dua buffer malloc 64 KiB (`0x6284`, `0x6294`).
4. **`fetch_block`** lib `0x6c88`: blok di luar `num_blocks` =
   memset nol (`0x6cc8–0x6cd0`, `0x6eb8–0x6ec4`); blok terakhir parsial
   di-nol-kan ekornya (`0x6cf0–0x6d08`); data dibaca via vtable
   `ReadBlockAlignedData` `0x6d10–0x6d20`, gagal = −5 (`0x6ed4`);
   SHA256 blok dihitung dan dicache (`0x6d34–0x6d40`) — hash dari data
   yang dibaca sendiri, konsisten-diri, bukan gerbang atas `.map`.

Gabungan batas jalur SD: `block_size` pangkat dua ≤ 65536,
`total_blocks ≤ 2³²−1`, `file_size ≤ 16 GiB`, jumlah panjang ranges
persis `total_blocks`, tiap range panjang ≥ 1. Yang tetap bebas
penuh: path, start tiap range (u64), urutan/overlap ranges.

## 5. Audit overflow per operasi

| # | Operasi | Bukti | Vonis |
|---|---|---|---|
| 1 | `total_blocks=(file_size−1)/block_size+1` | `0x9ea4–0x9eb4`, cap 2³²−1 `0x9eb8` | Aman; kedua operand ≠ 0, hasil terikat |
| 2 | `range_count+3 == lines.size()` | `0x9ee0–0x9ee8` | Wrap tak terjangkau (§3.1) |
| 3 | `len=end−start`, sisa `remaining−=len` | `0x9f38–0x9f48` | `end>start` unsigned, borrow ditolak; jumlah persis total |
| 4 | `PushBack`: `blocks_ += len` | cek `blocks_ < ~len` `0x7394–0x73a0`, `RangeSet size overflow` `0x39da` | Aman; konservatif off-by-one. Nilai balik diabaikan parser `0x9f50`, tetapi gagal tak terjangkau di konteks parser: len ≥ 1 sudah dicek, kumulatif ≤ 2³²−1 |
| 5 | `GetSubRanges(start,num)`: `start+num ≤ blocks_` | `adds; b.hs` carry ditolak, `cmp; b.ls` `0x7fc8–0x7fdc` | Aman |
| 6 | `GetSubRanges`: `sub_start = range_start + delta` | `0x8074–0x807c`; delta < len range dan `range_end ≤ 2⁶⁴−1` ⇒ `sub_start ≤ range_end−1` | Tidak bisa wrap; subrange hasil tetap di dalam range asal |
| 7 | `GetSubRanges`: `sub_end` aritmetika modulo | `0x80f0–0x80f4` | Hasil ≤ `range_end`; `PushBack` gagal ⇒ nullopt ⇒ baca gagal (`0x80f8–0x8100`), bukan lolos |
| 8 | `ReadBlockAlignedData`: `offset=fuse_block_size×start_block`, cek `offset ≤ file_size−fetch_size` | mul u32×u32 `0x5558`, `subs; b.lo` + `cmp; b.hi` `0x5560–0x556c` | Aman; produk < 2⁶⁴, cek tanpa penjumlahan wrap |
| 9 | `byte_len = subrange_len × source_block_size` | mul `0x55bc`; subrange_len ≤ `fetch/source` | ≤ `fetch_size` ≤ 64 KiB; total tulis ke buffer 64 KiB = `fetch_size` persis termasuk ekor |
| 10 | **`byte_offset = range_start × source_block_size`** | mul 64-bit `0x55b8`, argumen `ReadFullyAtOffset` `0x55cc` | **Wrap nyata, tanpa jangkauan baru** (di bawah) |
| 11 | Ekor: `tail_offset = last_end × source` | mul `0x56f0` | Wrap sama seperti #10 |
| 12 | `MapBlockFile`: `mapped = ceil×block_size`, `len=range_len×block_size` | mul recovery `0x1ab844`, `0x1aba90`; ceil ≤ 2³²−1, block u32 | Produk ≤ (2³²−1)² < 2⁶⁴, tidak wrap; mmap raksasa gagal ENOMEM terhandle `0x1ab864–0x1ab868` |
| 13 | `MapBlockFile`: `mmap offset = range_start × block_size` | mul `0x1aba94` | Wrap sama seperti #10; offset tak sejajar halaman/negatif ditolak kernel |
| 14 | Alokasi: file `.map` utuh + Trim + Split + vector baris | `0x9c20–0x9c5c`, tanpa cap | Amplifikasi memori sebanding ukuran file SD; OOM = abort anak FUSE (picker) — DoS saja |

Soal #10/#11/#13, presisi: dengan `block_size=4096`, start `2⁵²`
memberi `byte_offset` wrap ke 0; start `2⁶⁴−2` memberi `−8192`
sebagai `loff_t`, ditolak. Alias ke offset kecil mana pun yang
tercapai wrap juga tercapai langsung dengan start kecil pada path
yang sama, karena tidak ada batas start terhadap device. Jadi wrap
ini cacat kebenaran/robustness, bukan eskalasi: himpunan byte yang
bisa disajikan sebagai paket tidak bertambah.

Bug ekor terpisah: bila fetch terakhir `< source_block_size`
(`num_blocks` subrange = 0, optional kosong), offset ekor dihitung
`source_block_size × start_block` (`0x56e8–0x56f0`) alih-alih berbasis
`fuse_block_size × start_block`. Panjang baca tetap
`fetch_size % source_block_size` terikat buffer; hasilnya data dari
offset salah → signature gagal. Kebenaran saja, bukan overflow.

## 6. Taint pra-signature, sesudah batas diketahui

Urutan tetap brutal13 §6: picker SD → fork anak → parse `.map` →
open path bebas O_RDONLY → FUSE menyajikan `/sideload/package.zip`
→ induk `InstallPackage` → `verify_package` whole-file signature
satu releasekey sebelum metadata/zip/payload dibaca.

Yang dikendalikan file `.map` di SD, semuanya pra-signature:
path yang dibuka root recovery, `file_size`/`block_size` dalam batas
§4, dan konkatenasi ranges (termasuk pengulangan/permutasi blok fisik
mana pun yang bisa dibaca fd itu). Yang tidak didapat: tulis ke
path/device (O_RDONLY di dua konsumen), byte keluar ke SD/host
(tidak ada jalur tulis balik di fungsi yang dibedah; log hanya
memuat path/nilai range), atau lolos verifier (byte hasil tetap
harus paket bertanda tangan releasekey yang sama; menunjuk partisi
berisi OTA resmi tersimpan tidak mengubah gerbang itu).

Syarat berlapis tidak berubah: recovery tercapai, menu SD dipilih
manual, loan tidak memblokir, anti-crack tidak mengunci, filesystem
SD terbaca kernel. SELinux domain recovery bisa menolak sebagian
path meski root — kebijakan tidak ada di bahan, jadi "path bebas"
adalah vonis kode userspace, bukan jaminan setiap path terbaca di
unit nyata (§9).

## 7. Konsumen kedua: `MemMapping::MapBlockFile` (bukan picker SD)

`Package::CreateMemoryPackage` recovery `0xe0870` (satu-satunya
caller di main `0xcef0c`, jalur `--update_package` BCB/argumen)
→ `MemMapping::MapFile` `0x1abdbc`: path berawalan `@` (`cmp #0x40`
`0x1abe10–0x1abe14`) dikupas 1 char → `MapBlockFile` `0x1ab7cc`.
Picker SD dan sideload adb memakai `CreateFilePackage`
(`0xd5bf0`, `0xd46c8`), bukan jalur ini. Siapa menulis argumen BCB
berawalan `@` tidak dibedah di sini; reachability dari SD menu
**tidak** terbukti.

Perbedaan batas vs jalur FUSE: tidak ada cek pembagi 65536, tidak
ada cap 262.144 blok. `MapBlockFile`: parse sama → filename kosong
tolak (`0x1ab818–0x1ab82c`) → reservasi `mmap` anon PROT_NONE
sebesar `ceil×block_size` (`0x1ab830–0x1ab860`, flags `0x22`) →
open path O_RDONLY EINTR-retry (`0x1ab884–0x1ab8c8`) → per range
`mmap(MAP_SHARED|MAP_FIXED, PROT_READ, len, fd, start×block_size)`
berurutan di reservasi (`0x1aba88–0x1abaac`), gagal di tengah =
cleanup munmap/close. Overflow aritmetika tetap aman (§5 #12–13),
tetapi `block_size`/`file_size` raksasa dalam batas parser bisa
meminta reservasi virtual sangat besar (gagal ENOMEM terhandle),
dan range di luar EOF/device yang berhasil di-mmap bisa SIGBUS saat
verifier membaca — crash proses recovery utama, bukan anak FUSE.
DoS/kebenaran; tetap baca-saja, tetap masuk verifier yang sama.

## 8. Tabel temuan

| # | Temuan | Bukti kunci | Kelas |
|---|---|---|---|
| 1 | Path bebas, O_RDONLY, tanpa fstat/allowlist/NOFOLLOW | `0x58f0–0x58f4`, `0x5864–0x5b2c` tanpa cek | Baca-arbitrer pra-signature ke verifier (brutal13, kini tuntas) |
| 2 | `block_size` hidup hanya pembagi 65536 | caller `0xd5ec8`, ctor `0x53d4–0x53ec` | Batas keras; selain itu abort anak |
| 3 | `file_size` efektif ≤ 16 GiB, total blok ≤ 2³²−1 | `0x9eb8`, `0x6244–0x624c` | Batas keras |
| 4 | Jumlah panjang ranges persis total; overlap/urutan bebas | `0x9f38–0x9f48`, `0xa18c` | Konkatenasi logis bebas, tanpa cek device |
| 5 | Wrap `start×block_size` alias offset | mul `0x55b8`/`0x56f0`/`0x1aba94` | Cacat robustness, nol jangkauan baru |
| 6 | Token negatif/sampah ekor `sscanf`, errno diabaikan | format `0x370f/0x3989/0x3636`, call `0x9d68/0x9e98/0x9f2c` | Sintaks longgar; start raksasa lolos, terikat #5 |
| 7 | Nilai balik `PushBack` diabaikan parser | `0x9f50` | Tak terjangkau gagal dalam konteks parser |
| 8 | Bug offset ekor fetch < source | `0x56e8–0x56f0` | Data salah, signature gagal |
| 9 | Tanpa cap ukuran file `.map`/baris | `0x9c20–0x9c5c` | DoS memori anak FUSE |
| 10 | Konsumen mmap BCB tanpa cap FUSE | `0xe0870`, `0x1abe10`, `0x1ab7cc` | SIGBUS/OOM recovery utama; reachability BCB belum terbukti |

Tidak ditemukan: tulis bebas, overflow buffer, integer overflow
yang memperluas jangkauan baca, bypass signature, jalur keluar
data, atau permukaan baru menuju BROM/SLA.

## 9. Cakupan 99% dan pengecualian eksplisit

Klaim yang sah: **99% batas parser `.map` pada binary acuan V571**
— format, validasi len/ranges/path, aritmetika overflow dua
konsumen, dan batas hilir FUSE — sudah divonis instruksi-per-
instruksi dengan bukti offset. Itu bukan 99% masalah, bukan 99%
state unit brick, dan tidak menggeser angka panel14.

Pengecualian eksplisit:

1. **Libc tidak di bahan.** Semantik persis bionic `sscanf`
   (negatif, saturasi >u64, trunkasi `%u`), `Trim`/`Split`/
   `ReadFileToString` libbase, dan abort LogMessage FATAL
   diasumsikan dari semantik C/konvensi AOSP, bukan dibedah dari
   binary libc/libbase unit.
2. **Kernel tidak di bahan.** Perilaku `pread`/`mmap` di luar
   device, FIFO, `/proc`, char device, dan parser FAT/exFAT SD
   adalah semantik kernel umum, tidak diuji perangkat.
3. **SELinux dan cwd proses anak** tidak diverifikasi; path yang
   lolos kode bisa ditolak kebijakan, path relatif bergantung cwd.
4. **Reachability BCB `@`** (siapa menulis `--update_package`,
   apakah bisa dari SD) tidak dibedah; jalur picker SD terbukti
   memakai FUSE, bukan mmap.
5. **Build/state unit brick bisa beda** dari acuan V571: versi
   firmware, isi misc/BCB termasuk reason anti-crack, loan,
   slot, dan state persisten tidak diketahui.
6. **Tidak ada pengujian perangkat.** Semua vonis statis; timing,
   error kernel, dan perilaku runtime bisa beda. Tidak ada PoC
   dibuat atau dijalankan untuk laporan ini.
7. Peluang tetap penilaian bersyarat panel14: kontrol
   ±2,8–10,1% (tengah ±5,8%), unbrick gratis ±0,1–1,7%
   (tengah ±0,44%), `ΔE_rec` `.map` tetap tak-terkuantifikasi
   di luar titik — kini dengan kandidat overflow parser gugur,
   sisa ekornya baca-arbitrer-ke-verifier + gerbang recovery.

## 10. Kesimpulan untuk ledger

- Penentu offline panel14 "batas parser `.map`" **selesai**:
  parser ketat pada panjang/jumlah, longgar pada path/start/
  sintaks, dan kelonggaran itu tidak menghasilkan overflow
  yang bisa dipakai. `.map` tetap taint pra-signature terkuat
  userspace recovery, tetapi kelasnya terkunci: baca-saja,
  terikat 16 GiB/pangkat-dua, hasil masuk verifier.
- Vonis brutal13 ("tidak ada jalur recovery yang membuka
  BROM/SLA/tulis bebas") **bertahan** sesudah parser `.map`
  dibedah tuntas. Ekor bernama yang gugur: overflow parser
  `.map`. Ekor yang hidup: baca-arbitrer-ke-verifier di dalam
  gerbang recovery, parser kernel filesystem SD, penulis reason
  anti-crack, dan reachability BCB `@` — semuanya di luar
  bahan atau tak-terkuantifikasi, bukan massa peluang baru.
