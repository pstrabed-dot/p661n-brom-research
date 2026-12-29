# Brutal16 — CVE-2026-143295 GPT parser vs kernel acuan 5.10.209 P661N

Tanggal bedah: 29 Des 2026. Offline, statis: disassembly Image acuan brutal14 +
sumber primer publik CVE. **Tidak ada PoC, tidak ada eksekusi, tidak ada flash,
tidak ada sentuh HP, tidak ada kirim pesan.** Unit brick anonim; tidak ada
identitas pemilik/unit. Titik berangkat: brutal14 §6/§7 kandidat #2
(GPT pra-mount, CVE-2026-143295 fix 5.10.276) yang waktu itu hanya
perbandingan versi. Brutal16 memverifikasinya ke fungsi Image.

## 0. Vonis ringkas

1. **Kode rentan terbukti ada di Image acuan, bukan sekadar perbandingan versi.**
   `efi_partition` di Image offset `0x96dc2c` meng-inline `is_pte_valid`
   persis bentuk pra-fix: hanya cek GUID NULL (`0x96dd6c`), `starting_lba >
   lastlba` (`0x96dd78`), `ending_lba > lastlba` (`0x96dd84`). **Tidak ada
   `cmp` starting-vs-ending di seluruh fungsi** (scan cmp x12/x13 hanya
   menemukan dua cmp lawan lastlba `x14`). Lalu ukuran dihitung
   `sub x9,x13,x12; add x9,x9,#1` di `0x96ddc4` — underflow u64 persis
   deskripsi CVE. Backport diam-diam **terbantah untuk Image ini**.
2. **Fix primer:** CVE-2026-143295, upstream commit
   `7e3801d12ebabaa3db6e2685ccc80b6e6f6d1ff7` "block: partitions: reject GPT
   entries with starting_lba > ending_lba", satu baris di
   `block/partitions/efi.c` `is_pte_valid()`:
   `le64_to_cpu(pte->starting_lba) > le64_to_cpu(pte->ending_lba) ||`.
   Masuk stable 5.10 di **5.10.276** (commit stable
   `8dd4d1f8f052ae5156c19c552285aaec92557626`), diumumkan 3 Des 2026.
   Bug diperkenalkan 2.6.12 (commit `1da177e4c3f4…`). Acuan 5.10.209
   (build 2 Sep 2024, SPL acuan 2025-01-05) 67 rilis stable di bawah fix,
   dan fix-nya sendiri baru terbit Des 2026 — tidak mungkin ada di build
   acuan, konsisten dengan disassembly poin 1.
3. **Reachability parser SD: terjangkau dan pemicunya deterministik dari isi
   kartu** — beda dengan exFAT brutal15 yang mentok syarat ENOMEM. Scan
   partisi berjalan saat block device SD terdaftar, sebelum mount dan jauh
   sebelum signature paket (brutal14 §3 langkah 2). Syaratnya hanya GPT
   yang lolos validasi header/CRC (CRC bisa dihitung pembuat kartu; bukan
   penghalang) dengan satu entri terbalik yang kedua LBA-nya ≤ lastlba.
   Hasilnya partisi bogus berukuran underflow di disk SD itu sendiri.
4. **Tetapi dampaknya terkurung di disk yang sama — dan disk itu milik
   penyerang.** Primer sendiri membatasi: "I/O through that partition is
   not confined to it and can access sectors outside the partition **on the
   same disk**". Di recovery, disk itu adalah kartu SD yang isinya memang
   disiapkan penyerang sektor-per-sektor; membaca/menulis sektor SD di luar
   partisi tidak memberi apa pun yang belum dimiliki. Partisi bogus relatif
   ke gendisk SD; tidak ada jalur dari sini ke eMMC/UFS internal (gendisk
   berbeda, batas kapasitas kartu tetap di driver MMC). Recovery juga tidak
   memberi shell untuk membuka node partisi mentah; yang ada hanya mount +
   picker, dan paket tetap digerbang whole-file signature (brutal13 §6).
5. **Peluang unbrick gratis tidak berubah** dari brutal12–15. Kandidat GPT
   brutal14 turun kelas menjadi "bug nyata, pemicu deterministik, dampak
   terkurung di media penyerang sendiri" — bukan jalur hidup, bukan
   primitif tulis internal, bukan bypass signature.

## 1. Bahan

Sama dengan brutal14 §1, diverifikasi ulang sesi ini dari boot acuan lokal:
boot sha256 `d5aec591…bf2845` (41.943.040 B), kernel gzip offset `0x1000`
sha256 `1b6f5d53…7e92b`, Image dekompresi statis 46.848.116 B sha256
`141f88275562c16fa98bdb8567860dc417c4983186db626738fa0059916abe91`.
Semua offset = offset file Image. Config tertanam (`IKCFG_ST` `0x1a34220`)
diekstrak ulang: `CONFIG_EFI_PARTITION=y`, `CONFIG_MSDOS_PARTITION=y`,
`CONFIG_MMC=y`, `CONFIG_MMC_BLOCK=y` (minors 8), `CONFIG_EXFAT_FS=y`,
`CONFIG_VFAT_FS=y`. String GPT di Image antara lain
`\x014GPT:Alternate GPT header not at the end of the disk.` `0x2036c0e`,
`\x014Alternate GPT is invalid, using primary GPT.` `0x203e356`,
`\x014Primary GPT is invalid, using alternate GPT.` `0x2062198`
(brutal14 mencatat `0x2036c10`, selisih 2 byte prefix printk; xref
disassembly sesi ini menunjuk `0x2036c0e` persis).

## 2. Fix commit dan sumber primer

- Pengumuman CVE primer (linux-cve-announce, Greg Kroah-Hartman,
  3 Des 2026): `https://lore.kernel.org/all/2026120332-CVE-2026-143295-a2d4@gregkh/`
  — deskripsi mekanisme, file terdampak `block/partitions/efi.c`,
  introduced 2.6.12 commit `1da177e4c3f41524e886b7f1b8a0c1fc7321cac2`,
  fixed 5.10.276 commit `8dd4d1f8f052ae5156c19c552285aaec92557626`
  (juga 5.15.227 / 6.12.120 / 6.18.66 / 7.3.7 / 7.4-rc2). Mitigasi resmi
  di pengumuman itu hanya "update ke stable terbaru"; cherry-pick commit
  disebut tidak direkomendasikan komunitas kernel.
- Patch stable primer (diff persis, 4 Des 2026):
  `https://lore.kernel.org/stable/20261204100705.658466463@linuxfoundation.org/`
  — upstream `7e3801d12ebabaa3db6e2685ccc80b6e6f6d1ff7`, diff 1 baris di
  `is_pte_valid()` seperti §0.2, `Fixes: 1da177e4c3f4`. Mekanisme menurut
  commit: entri terbalik lolos kedua cek lastlba, `efi_partition()`
  menghitung `size = ending_lba - starting_lba + 1` u64 underflow,
  nilai itu wrap di cek end-of-device `blk_add_partition()`
  (`from + size`) dan tidak muat di `i_size` signed (jadi negatif).
- Pencarian sesi ini untuk CVE parser GPT/`efi.c` lain 2025–2026 hanya
  mengembalikan CVE ini (plus aggregator-nya); tidak ada CVE GPT kedua
  yang terverifikasi primer untuk dibandingkan. Aggregator tidak dipakai
  sebagai vonis. SPL Android untuk fix ini tidak dicari/diklaim: fix
  terbit Des 2026, build acuan Sep 2024, dan disassembly §3 menentukan.

## 3. Fungsi di Image (disassembly, offset persis)

Nama fungsi built-in tidak ada sebagai string (kallsyms tidak diekstrak);
pemetaan nama↔offset inferensi kuat dari xref string GPT, struktur loop
entri 128 B, dan urutan cek yang persis `is_pte_valid` primer. Offset-nya
sendiri bukti langsung.

| Fungsi (inferensi) | Offset | Bukti |
|---|---|---|
| `efi_partition` (is_pte_valid inline) | `0x96dc2c`–`0x96df38` | panggil `find_valid_gpt` `bl 0x96df40` di `0x96dca0`; loop entri stride `lsl #7` (128 B) `0x96dd68`; detail di bawah |
| `find_valid_gpt` (+ compare header inline) | `0x96df40`–`0x96e47c` | xref semua string GPT di `0x96e24c`–`0x96e424`; cek protective MBR `0xaa55`/`0xee` di `0x96e0a0`–`0x96e110` |
| `is_gpt_valid`/`alloc_read_gpt_entries` | `0x96e480` / `0x96e640` | dipanggil `find_valid_gpt` di `0x96dfe0`/`0x96e000`/`0x96e140` |

Rantai cek entri di dalam `efi_partition` (entri = `ptes[i]`, basis `x13`,
stride 128 B; `lastlba` = `x14` dari kapasitas/sektor−1 di
`0x96dd14`–`0x96dd5c`):

1. GUID tipe NULL → skip: `ldp x12,x11,[x13]; orr x12,x12,x11;
   cbz x12,#0x96dcf8` (`0x96dd6c`–`0x96dd74`).
2. `starting_lba` (field `+0x20`) > lastlba → skip:
   `ldr x12,[x13,#0x20]; cmp x12,x14; b.hi #0x96dcf8`
   (`0x96dd78`–`0x96dd80`).
3. `ending_lba` (field `+0x28`) > lastlba → skip:
   `ldr x13,[x13,#0x28]; cmp x13,x14; b.hi #0x96dcf8`
   (`0x96dd84`–`0x96dd8c`).
4. **Tidak ada cek `x12 > x13`** sesudahnya. Scan seluruh
   `0x96dc2c`–`0x96df40` untuk cmp/subs yang menyentuh x12/x13 hanya
   menemukan `0x96dd7c cmp x12,x14` dan `0x96dd88 cmp x13,x14`.
   Inilah baris fix yang hilang, terbukti absen.
5. Partisi dicatat (put_partition inline): `from = starting_lba × skala`
   `mul x9,x12,x11; str x9,[x8,x10]` (`0x96ddb8`–`0x96ddbc`);
   `size = (ending_lba − starting_lba + 1) × skala`
   `sub x9,x13,x12; add x9,x9,#1; mul x9,x9,x11; str x9,[x8,#8]`
   (`0x96ddc4`–`0x96dde4`). Untuk entri terbalik sub ini underflow u64
   sebelum dikali skala sektor — persis primer.
6. Sesudahnya hanya pencatatan nama/label entri (`0x96de08`–`0x96dea4`,
   termasuk cek GUID khusus di `0x96de10`–`0x96de4c`) dan lanjut loop;
   tidak ada validasi ukuran tambahan di fungsi ini. Cek end-of-device
   yang wrap ada di `blk_add_partition` menurut primer; fungsi itu tidak
   didisassembly sesi ini (pengecualian §6).

Catatan skala: `x11` = faktor sektor logis/512 dari
`str x8,[sp,#0x10]` `0x96dc9c`, dimuat `ldp x3,x11,[sp,#8]` `0x96dda8`.
Untuk SD 512 B faktornya 1; underflow tidak bergantung padanya.

## 4. Reachability SD recovery

- Jalur kernel: kartu terpasang → `mtk-mmc` + core MMC built-in →
  block device terdaftar → scan partisi (`EFI_PARTITION=y`) →
  `efi_partition` `0x96dc2c`. Ini brutal14 §3 langkah 1–2: sebelum menu
  SD dipilih, sebelum mount exFAT/VFAT, jauh sebelum signature paket.
  Tidak ada fsck/userspace yang menyaring tabel partisi sebelum kernel.
- Syarat format: parser GPT hanya jalan bila kartu berformat GPT yang
  lolos `find_valid_gpt` (protective MBR `0xee`/`0xaa55` dicek
  `0x96e0a0`–`0x96e110`, header primer/alternat dibandingkan
  `0x96e15c`–`0x96e200`, CRC header/entri di `is_gpt_valid`). SD bawaan
  umumnya MBR/superfloppy exFAT, jadi GPT harus disiapkan sengaja oleh
  pembuat kartu — yang memang pihak yang mengendalikan isi kartu. CRC32
  bukan penghalang kriptografi; ia hanya konsistensi format.
- Syarat entri: GUID tipe non-NULL, `starting_lba` dan `ending_lba`
  masing-masing ≤ lastlba kartu, dan starting > ending. Semua
  dikendalikan isi kartu secara deterministik; tidak ada syarat
  ENOMEM/tekanan memori seperti exFAT brutal15. Keyakinan tinggi untuk
  "partisi bogus tercipta di level kernel" dari disassembly + primer.
- Yang **tidak** terbukti: apakah picker/mount helper recovery akan
  me-mount partisi GPT SD itu (fstab sdcard `11240000.mmc*`, helper
  mencoba exFAT untuk sdcard device — brutal13 §5.1/brutal14 §3), dan
  apa yang terjadi bila superblock exFAT/VFAT dibaca dari partisi
  berukuran negatif/bogus itu. Itu pertanyaan perilaku perangkat yang
  tidak diuji (batas tugas). Bahkan skenario terburuk yang masuk akal
  dari bahan — mount gagal, picker kosong, atau crash/DoS recovery —
  tidak membuka tulis internal.
- USB-OTG: parser yang sama akan jalan untuk storage USB **bila** mode
  host aktif, yang belum terbukti di recovery (brutal14 §4B). Vonis
  dampaknya identik: terkurung di disk USB penyerang sendiri.
- Internal eMMC/UFS: tabel partisinya juga diparse `efi_partition` yang
  sama saat boot, tetapi isinya bukan taint SD; entri terbalik di GPT
  internal mensyaratkan sudah bisa menulis GPT internal — yaitu sudah
  punya yang mau dicari. Bukan jalur masuk.

Vonis reachability: **parser terjangkau, pemicu deterministik, dampak
terkurung same-disk**. Batasnya bukan pemicu (seperti exFAT), melainkan
tidak adanya batas privilese yang dilintasi.

## 5. Mitigasi dan hardening

- Mitigasi resmi primer: update kernel / commit fix satu baris (§2).
  Untuk perangkat ini itu berarti firmware dengan kernel ≥ fix — di luar
  kendali analisis offline ini, dan bukan sesuatu yang bisa dipasang ke
  unit brick lewat jalur yang sedang dicari. Tidak ada mitigasi
  konfigurasi recovery yang terbukti menonaktifkan scan GPT SD
  (`EFI_PARTITION=y` built-in, bukan modul yang bisa tidak dimuat).
- Validasi format yang ada (`find_valid_gpt`/`is_gpt_valid`: signature,
  protective MBR, CRC header+entri, perbandingan primer/alternat,
  cek head-level `last_usable < first_usable` yang disebut primer)
  menyaring kartu rusak acak, **bukan** kartu yang disiapkan sengaja.
- Hardening build (config tertanam, diverifikasi ulang sesi ini):
  `CFI_CLANG=y`+shadow, `SHADOW_CALL_STACK=y` (bukti prolog
  `paciasp; str x30,[x18],#8` di `0x96dc2c`), `ARM64_PTR_AUTH=y`,
  `ARM64_BTI=y`+`BTI_KERNEL`, `RANDOMIZE_BASE=y`, `STRICT_KERNEL_RWX=y`,
  `HARDENED_USERCOPY=y`, `UBSAN=y`, `SECURITY_SELINUX=y` dengan LSM
  `lockdown,yama,loadpin,safesetid,integrity,selinux,…`. Relevansinya
  di sini kecil: bug ini korupsi logika ukuran partisi, bukan korupsi
  memori — CFI/SCS/PAC/BTI/KASLR tidak mencegahnya, UBSAN bounds tidak
  men-trap wrap u64 biasa. Yang membatasi dampak adalah arsitektur
  block layer (partisi relatif ke gendisk SD, kapasitas kartu di driver
  MMC) + tidak adanya userspace bebas di recovery + gerbang signature
  paket, bukan hardening compiler.
- SELinux mode enforcing sesungguhnya di recovery tidak diklaim
  (sama seperti brutal15 §5, prop penonaktifan vendor tidak dibedah);
  kalaupun enforcing, ia membatasi siapa membuka node partisi, bukan
  penciptaan partisi bogusnya.

## 6. Cakupan 99% dan pengecualian eksplisit

Klaim yang sah: **99% pertanyaan brutal16** — fix commit/versi, absennya
baris fix di Image acuan dengan offset persis, reachability scan SD
recovery, batas dampak same-disk, mitigasi — terjawab dengan bukti
primer (lore CVE + lore patch) + disassembly. Bukan 99% kernel, bukan
99% state unit, bukan bukti eksploitasi.

Pengecualian:

1. Nama fungsi↔offset inferensi perilaku/xref; tabel kallsyms tidak
   diekstrak. Offset dan urutan cek adalah bukti langsung, label nama
   tidak sekuat offset-nya.
2. `blk_add_partition` (cek end-of-device yang wrap, `i_size` negatif)
   tidak didisassembly sesi ini; bagian itu diterima dari pernyataan
   primer, bukan diverifikasi di Image.
3. Perilaku mount/picker recovery terhadap partisi GPT bogus di SD
   tidak diuji dan tidak diklaim (§4); termasuk apakah SD berformat
   GPT muncul sama sekali di picker. Tidak ada PoC/uji perangkat,
   sesuai batas tugas.
4. Build/state unit brick bisa beda dari acuan v612/V571 (brutal14 §8);
   kernel unit bisa lebih baru. Vonis hanya untuk Image acuan
   5.10.209. Fix Des 2026 membuat backport di build acuan mustahil
   secara waktu dan terbantah secara disassembly, tetapi unit dengan
   firmware jauh lebih baru tidak dinilai di sini.
5. CVE GPT lain di luar CVE-2026-143295: pencarian sesi ini tidak
   menemukan yang terverifikasi primer; itu bukan bukti tidak ada.
   Parser MBR (`MSDOS_PARTITION=y`, fungsi di sekitar `0x96d780`)
   tidak diaudit CVE-nya di laporan ini.
6. Mode SELinux enforcing dan aktif-tidaknya PAC/BTI/MTE di CPU unit
   tidak dibuktikan; tidak menentukan vonis (§5).
7. Peluang unbrick gratis tidak berubah dari brutal12–15
   (±0,1–1,8%, tengah ±0,5%). Brutal16 menutup kandidat GPT brutal14:
   bug-nya nyata, pra-fix terbukti di Image, pemicunya deterministik —
   dan tetap tidak melintasi batas apa pun yang berguna untuk unbrick.

## 7. Kesimpulan ledger

- CVE-2026-143295: **terkonfirmasi rentan di Image acuan 5.10.209**
  (cek starting-vs-ending absen di `efi_partition` `0x96dc2c`, underflow
  di `0x96ddc4`), fix upstream `7e3801d1…` masuk 5.10.276, diumumkan
  3 Des 2026, sesudah SPL acuan 2025-01-05.
- Reachability SD recovery ada dan deterministik di level parser,
  gugur di level dampak: partisi bogus hanya menjangkau sektor lain di
  kartu penyerang sendiri, bukan storage internal, bukan signature.
- Kandidat #2 brutal14 resmi turun kelas, sejajar exFAT brutal15
  (dengan alasan gugur yang berbeda: exFAT mentok pemicu, GPT mentok
  batas dampak). Vonis brutal10/13/14 ("tidak ada jalur recovery
  membuka BROM/SLA/tulis bebas") bertahan, diperkuat.
