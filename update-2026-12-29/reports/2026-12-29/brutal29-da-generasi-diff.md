# Brutal29-A — DA1/DA2 2023 vs 2024: diff handler/wrap/latch tuntas

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/pesan/unduhan. Bahan dibaca: `brutal21-da-generasi.md`,
`brutal22-k1k2-oracle.md` + `brutal22-panel.md`,
`brutal27-da1-dispatcher.md` + `brutal27-panel.md`, silang
`brutal12-da2023.md`, `brutal24-wrap-gerbang.md`, `brutal26-da2-sisa.md`.
Semua hash/offset/registry/dispatcher di bawah dihitung/disassembly
ulang run ini (Capstone Thumb) dari berkas lokal:
kontainer 2023 `MT6833_1.bin` 765.552 B sha256 `3d3b463e…ad91`
(DA1 file `0x39DC` 333.560 B `e3b53693…`, DA2 file `0x550D4`
417.180 B `aa612896…`); kontainer 2024 `MT6833_2.bin` 771.152 B
sha256 `fd05df0a…3d02` (DA1 `0x39DC` 334.360 B `df464021…`,
DA2 `0x553F4` 421.980 B `484627c1…`). DA1 VA `0x200000`,
DA2 VA `0x40000000`; offset DA2 = offset region.

**VONIS: 2024 = 2023 yang di-hardening, bukan generasi gerbang
baru. (1) Latch dispatcher IDENTIK semantik di keempat binary
(DA1/DA2 × 2023/2024): rumus, pengecualian, sentinel, penulis
tunggal, tidak bisa dibersihkan — brutal27 berlaku persis untuk
2023, hanya alamat latch bergeser (§3). (2) Wrap boot_to/recv
IDENTIK: len host tanpa clamp, tujuan `0x40000000`, chunk DMA
`0xFC00`, cache-clean sebelum start, `buf+=actual`/`sisa-=actual`
32-bit, hash DA2 tertanam memaku pasangan segenerasi (silang
2023↔2024 gagal hash terukur) — peta wrap brutal8/9/12/24 tidak
berubah antar generasi (§4). (3) Handler: DA1 2023 punya tepat
satu ekstra pra-SLA `0x40010` check_rpmb_key_status (baca-status);
DA2 pra-SLA identik 7 entri, tetapi DA2 pasca-SLA 2023 punya
4 devctrl efektif ekstra (`0x20006` set_meta_boot_flag, `0x40010`,
`0xE0003` read_register, `0x20009` set_register_value — dua
terakhir dengan allowlist 6 alamat yang di 2024 dikosongkan +
handler tidak didaftarkan) dan 2 bounds-check yang baru ada di
2024 (write_otp, set_rsc_info) (§2, §5). (4) Satu-satunya beda
wrap-kelas di handler pra-SLA: validasi ram_test 2023 memakai
`S+Z` 64-bit yang bisa overflow-wrap, 2024 memperbaikinya jadi
`D≥S ∧ D≥Z ∧ D−Z≥S`; kasus sesi `S=Z=0` lolos sama di keduanya,
dan jalur overflow 2023 mensyaratkan init_dram sukses dulu lalu
pattern destruktif — bukan primitif kontrol (§5.1). Digabung
brutal21 (signer K2 sama) + brutal22 (modulus SLA sama, OEM cert
M23→K1 berotasi): pasangan 2023 tidak memberi keunggulan
pra-SLA/SLA apa pun atas 2024; kelebihannya semua pasca-SLA,
di balik gerbang yang sama, dengan OEM cert yang justru bukan
K1. Tidak ada alasan menggeser g, p(sesi), atau B|DA1; pasangan
utama tetap 2024 terbukti.**

## 1. Kerangka generasi (sudah terputus, tidak diulang)

- Signer DA1+DA2: keempatnya lolos PSS K2 yang sama
  (brutal21 §2). 2023 bukan kandidat signer kedua.
- Modulus SLA/EMSG DA2: 2023 = 2024 byte-identik; modulus
  OEM-custom cert1-root berotasi M23 (`e00814eb…`, DA2-2023
  file `0x639B8`) → K1 (DA2-2024 file `0x646C4`) (brutal22 §4).
- Ukuran: DA1 +800 B, DA2 +4.800 B di 2024. String ≥6 char:
  DA1 3.185 vs 3.206 (irisan 3.161, cocok brutal12), DA2 3.768
  vs 3.803 (irisan 3.688) — satu lineage inkremental.
  String khusus-2024 (assert `((void*)0) != …`, `handler.c`,
  `efuse.c`, cek PL GFH, `allocate … failed`) = hardening/
  logging baru di library; string khusus-2023 yang bermakna
  hanya handler yang dihapus di §2 + `mtk_boot_mode_flag.*`.

## 2. Handler/registry: hitungan persis kedua generasi

Metode: simulasi registry dari disassembly (r0=code dari
immediate/pool, r1=handler pool, BL register_major/devctrl +
tail `b.w`), bukan dari tabel ledger.

### 2.1 DA1: 23 vs 22 entri, satu ekstra 2023

Registry DA1-2023 `0x209F58` (register_major `0x203114`,
register_devctrl `0x203138`), DA1-2024 `0x20A018`
(`0x2030A8`/`0x203100`). Tanpa cabang kondisional di keduanya.
Set code identik kecuali:

| | 2023 | 2024 |
|---|---|---|
| Entri total (incl. 2 sentinel) | **23** (7 major + 16 devctrl) | **22** (7 + 15) |
| Handler hidup non-sentinel | 21 | 20 |
| Ekstra | `0x40010` → `0x202E68` `devc_check_rpmb_key_status` | tidak ada (string pun hilang) |

Handler bersama bergeser kecil saja (boot_to `0x202348`→
`0x20233C`, ram_test `0x202D78` sama persis, sram_write_test
`0x202EE0`→`0x202E74` struktur gerbang sama, life_cycle
`0x203030`→`0x202FC4` tail). `0x40010` 2023: query status RPMB
via storage-ops (arg tetap `0x11`, kirim 4 B status, return
status ops — status `0xCxxxxxxx` melatch seperti handler lain).
Kelas baca-status pra-SLA; bukan penulis, bukan primitif wrap.
Koreksi hitungan lama berlaku dua arah: brutal12 "23 perintah"
2023 dan brutal27 "20 handler hidup" 2024 sama-sama benar
dengan definisi masing-masing.

### 2.2 DA2 pra-SLA: identik 7 entri

Registry pra DA2-2023 `0x113EC`, DA2-2024 `0x11B68`:
devctrl sentinel `0xE0000`→NULL, major sentinel `0x10000`,
major `0x10009` dispatcher devctrl, devctrl hidup
`0x40013`/`0x2000B` (SLA)/`0x2000C` (all-in-one)/`0x40016`
(sla_enabled). Predikat SLA-enabled konstanta 1 di keduanya
(2023 `0x4A154`, 2024 `0x4A974`); tail ke registry_besar mati
di keduanya. **Permukaan pra-SLA DA2 tidak berubah sama
sekali** — tidak ada handler 2023 yang bisa dipakai sebelum
SLA lolos.

### 2.3 DA2 pasca-SLA: 2023 lebih longgar 4 handler + 2 gate

Registry besar DA2-2023 `0x110F8` (register `0x6DF4`/`0x6E18`),
DA2-2024 `0x11888` (`0x700C`/`0x7064`). Major 12 identik
(`0x10001`–`0x10007`, `0x1000B`–`0x1000F`; celah
`0x10008`/`0x1000A` wilayah DA1 di keduanya).

| Devctrl besar | 2023 | 2024 |
|---|---|---|
| Upaya registrasi | 34 | 32 |
| Mati konstanta | 1 (`0x20010` set_update_fw, gate `0x4A18C()==1`, stub 0) | 3 (`0x20010` gate `0x4A9AC()==1` stub 0; `0xE0003` gate `0xBC5C()!=0` stub 0; `0x20009` gate `0xBC58()!=0` stub 0) |
| Bersyarat MMIO | `0x20011` set_ufs_config bila `MMIO 0x11C10060 & 0x100 == 0` (`0x11B04`) ∧ stub `0xB5A4()==0` | sama persis (`0x122A0` ∧ stub `0xBC54()==0`) |
| Efektif tanpa syarat | **32** | **28** |

Empat ekstra efektif 2023, semua hilang/dimatikan 2024:

1. **`0x20006` `devc_set_meta_boot_flag` handler `0x5D7C`** —
   recv struct 3 B {boot_mode, com_type, com_id}, panggil
   setter `0xB5A8`, return statusnya. Di 2024 handler+string
   `mtk_boot_mode_flag.*` hilang total (di DA1 string library
   ini ada di 2023, hilang 2024, handler tidak pernah
   terdaftar di DA1 generasi mana pun).
2. **`0x40010` `devc_check_rpmb_key_status` handler `0x64B0`**
   — sama kelas DA1 §2.1. Hilang total di DA2-2024.
3. **`0xE0003` `ctrl_read_register` handler `0x6528`** —
   terdaftar tanpa syarat 2023; recv 8 B {addr,…}, checker
   `0x117E4` atas tabel `0x40065A30`, lolos → baca `*addr`,
   kirim 8 B {addr,nilai}.
4. **`0x20009` `set_register_value` handler `0x65AC`** —
   terdaftar tanpa syarat 2023; recv 8 B {addr,nilai},
   checker `0x11780` atas tabel `0x400659F0`, lolos →
   `*addr = nilai`.

Allowlist kedua tabel 2023 identik isinya, 6 alamat lalu
terminator `0xFFFFFFFF`: `0x10005300`, `0x10005000`,
`0x10005200`, `0x10002460`, `0x11001000`, `0x1000108C`
(identitas MMIO tidak diverifikasi run ini; jangan labeli).
Di 2024 kedua tabel (`0x66CB0`/`0x66CF0`) entri pertamanya
sudah `0xFFFFFFFF` = kosong, DAN handler tidak didaftarkan —
mati dua lapis (brutal26 §6), sedangkan 2023 hidup dua lapis.
Ini hardening paling material antar generasi, tapi seluruhnya
**pasca-SLA**: registry_besar hanya jalan sesudah sla_verify
sukses, jadi tidak menyentuh gerbang g/SLA/pra-SLA.

## 3. Latch/dispatcher: identik keempatnya

Dispatcher devctrl+major adalah template kode yang sama di
DA1/DA2 kedua generasi (diff ternormalisasi alamat = nol
instruksi beda di badan fungsi; hanya pool):

| | DA1-2023 | DA1-2024 | DA2-2023 | DA2-2024 |
|---|---|---|---|---|
| Dispatcher devctrl | `0x203158` | `0x203154` | `0x6E38` | `0x70B8` |
| Dispatcher major | `0x203200` | `0x2031FC` | `0x6EE0` | `0x7160` |
| Latch | `0x273DD0` | `0x273DC8` | `0x40068064` | `0x400692EC` |
| Head major/devctrl | `0x273DCC`/`0x273DD8` | `0x273DC4`/`0x273DD0` | `0x40068060`/`0x4006806C` | `0x400692E8`/`0x400692F4` |

Aturan persis sama (brutal27 §3 berlaku verbatim untuk 2023):
sentinel dicek sebelum match (`0x10000`→`0xC0010003`,
`0xE0000`→`0xC0010004`, handler sentinel tidak dipanggil,
keduanya dikecualikan latch); match + latch=1 + code bukan
pengecualian (major `0x10007`/`0x10009`, devctrl `0x40015`
yang tidak terdaftar di generasi mana pun) → kirim
`0xC0010001`, handler tidak dipanggil; selain itu ack 0,
handler jalan, status return dinilai di dispatcher major:
latch disetel iff `status+0x3FFEFFFD ≤ 1` unsigned gagal
(bukan `0xC0010003/4`) **dan** `status & 0xC0000000 ==
0xC0000000`. Literal latch hanya muncul di dua pool
dispatcher di tiap binary (scan byte-exact run ini: tepat
2 kemunculan per binary) — penulis tunggal set-1, nol penulis
0 selain zero-BSS crt0, tidak ada perintah pembersih.
Konsekuensi sesi brutal27 (error `0xCxxxxxxx` pertama
meracuni sesi; ram_test/init_dram/sram/life_cycle gagal =
sesi selesai untuk perintah berguna) berlaku sama untuk
pasangan 2023. Tidak ada generasi yang lebih pemaaf.

## 4. Wrap: boot_to + recv DMA identik, pasangan terpaku hash

- `cmd_boot_to` DA1: 2023 `0x202348`, 2024 `0x20233C`; frame
  push5+sub `0x54`, recv header `0x10`, len host `[sp+0x18]`,
  tujuan tetap `0x40000000`, recv blob, **nol clamp
  len/alamat** di keduanya. Hash tertanam = SHA-256 code DA2
  segenerasi saja (2023 di DA1 file `0x3B688` =
  `b835e126…d864`; 2024 file `0x3B740` = `d9556aff…801`,
  dihitung ulang run ini). Hash DA2 generasi seberang tidak
  ada di DA1 mana pun (find = −1 dua arah): **pasangan silang
  2023↔2024 pasti gagal hash** — memilih generasi = memilih
  pasangan utuh, tidak bisa campur DA1 longgar + DA2 longgar
  (dan memang tidak ada yang longgar di pra-SLA).
- Beda semantik tunggal boot_to (brutal12 §2.2, terkonfirmasi
  ulang): error SHA 2023 jatuh ke banding hashbuf
  nol/parsial → mismatch `0xC0070004` + memset; 2024 langsung
  paksa status sama + memset. Inert untuk wrap, bukan bypass.
- Recv DMA (transport bersama DA1+DA2): fungsi yang sama
  kelasnya di keempat binary — DA1-2023 `0x237388`,
  DA1-2024 `0x237440`, DA2-2023 `0x41DEC`, DA2-2024 `0x42604`
  (offset region). Chunk `sb=min(sisa,0xFC00)`
  (`cmp.w r4,#0xFC00` + `movhs.w sb,#0xFC00`, tepat 2 situs
  encoding ini per binary: send + recv), setup endpoint,
  **cache-clean `blx` ARM (DA1 `0x2003A8`, DA2 `0x400006A0`)
  atas `(buf,sb)` sebelum start**, poll done tanpa timeout,
  `sisa-=actual; buf+=actual` 32-bit membungkus, nol cek
  actual≤chunk. Framing paket 12 B, stack, BSS/TTBR/flag
  sama kelasnya (brutal12 §3). Nomor chunk/jendela stack→flag
  brutal9 tidak berubah antar generasi.
- DA2 tidak punya boot_to di generasi mana pun (major
  `0x10008` celah); wrap DA2 hanya transport recv di atas,
  dipakai handler download/write sesudah SLA/policy.

## 5. Beda handler lain yang material

### 5.1 ram_test DA1: overflow validasi diperbaiki 2024

Handler `0xE0002` `0x202D78` sama persis VA di keduanya;
impl 2023 `0x233EF4`, 2024 `0x233FA4` (EMI ops+0x10).
Validasi terhadap `D=dram_size` (`[0x271140+0x28]`), `S`=start,
`Z`=size, u64 unsigned:

- **2023**: lolos iff `D ≥ S` dan `D ≥ (S+Z) mod 2^64`
  (`adds/adc` di `0x233F10–1E`, tanpa cek overflow).
  `S+Z` yang membungkus melewati 2^64 bisa lolos dengan `Z`
  raksasa, asal `S ≤ D`.
- **2024**: lolos iff `D ≥ S ∧ D ≥ Z ∧ D−Z ≥ S`
  (`0x233FB4–D6`) — bentuk anti-overflow brutal27 §5.

Batasnya: sebelum init_dram `D=0` memaksa `S=Z=0` di kedua
generasi (cek pertama `D≥S` menutup overflow), jadi jalur
sesi `ram_test 0/0 → boot_to` identik dan init_dram tetap
bukan syarat. Overflow 2023 hanya terbuka sesudah init_dram
sukses (`D=4 GiB` stub, sama di keduanya), dan yang lolos
adalah pattern tulis/baca destruktif sepanjang `Z` dari
`0x40000000+S` dengan remap jendela 1 GiB — akan menabrak
wilayah DA2/unmapped dan gagal compare/fault jauh sebelum
wrap selesai; return error-nya melatch. Kelas DoS/destruktif
pasca-init_dram, bukan kontrol bersih, dan menyisipkan
init_dram justru menambah risiko latch (brutal27 §4).
Error code juga dibedakan 2024: range gagal `0xC004000B`
(pool `0x34164`) vs pattern gagal `0xC004000A` (`0x34168`);
2023 keduanya `0xC004000A` (pool tunggal `0x340AC`). Keduanya
`0xCxxxxxxx` = latch sama. Cache-off arg 3 + MMU identitas +
flag sekali (2023 `0x23A0C0`, 2024 `0x23A174`) + cache-on nol
caller: sama.

### 5.2 Bounds-check baru 2024 (pasca-SLA DA2)

- **write_otp `0x1000D`**: 2024 handler `0x5898` cek di
  `0x5A98–5AC8` offset host ≤ ukuran partisi otp, gagal log
  `Input offset[0x%x] exceed partition max size…` + status
  `0xC004000B` (latch), sebelum write-ops. 2023 handler
  `0x5780` langsung `base+offset` → write-ops tanpa cek itu
  (cek `check_parameter` awal tetap ada di keduanya).
- **set_rsc_info `0x2000D`**: 2024 handler `0x6A34` cek di
  `0x6AC6–6AF4` offset < ukuran partisi, gagal log
  `offset[0x%llx] is not less than the partition[%s] max
  size…` + `0xC004000B`, sebelum baca `0x100` B di
  `base+offset`. 2023 handler `0x68B8` langsung baca
  `base+offset64` tanpa cek.
  Keduanya pasca-SLA; set_rsc_info tetap pelemah policy
  internal yang sama kelasnya (brutal19/26), hanya offset
  liarnya kini ditolak 2024.

### 5.3 Yang tidak berubah

Pra-SLA DA2 (§2.2), major DA2 12, gate `0x20010`/`0x20011`,
sram_write_test gerbang mati, shutdown tidak return,
get-info/setter DA1 return 0, string `DA SLA Customer
Disabled.` cabang log di keempatnya. Assert/logging 2024
lebih kaya (string §1) tanpa gerbang baru yang teramati di
registry/dispatcher/wrap.

## 6. Implikasi ke ledger/panel

1. **g tidak bergerak**: signer sama (brutal21), permukaan
   pra-SLA 2023 tidak lebih longgar kecuali baca-status RPMB.
   Menguji 2023 sesudah `0x7024` teridentifikasi tetap nol
   informasi signer (panel22 penentu 2).
2. **p(sesi)/B|DA1 tidak bergerak**: latch, wrap, ram_test
   0/0, cache/MMU permanen identik; overflow ram_test 2023
   di luar urutan sesi sah brutal27 dan destruktif. Angka
   panel27 (sesi 0,93) berlaku untuk pasangan mana pun yang
   lolos D7.
3. **Pasca-SLA adalah satu-satunya tempat 2023 lebih
   longgar** (register r/w allowlist 6 alamat, meta_boot_flag,
   rpmb status, tanpa 2 bounds-check) — relevan hanya bila
   SLA sudah lolos, keadaan di mana flash penuh 2024 pun
   sudah tersedia; dan OEM cert 2023 = M23 bukan K1
   (brutal22) bisa mengubah verify image pasca-SLA ke arah
   yang belum terpetakan. Bukan tuas free-unbrick.
4. Urutan kandidat tetap: pasangan 2024 terbukti utama;
   2023 redundan. Diff generasi ini tertutup — jangan
   dibedah ulang tanpa bahan DA generasi baru.

## 7. Pengecualian eksplisit (99%)

- Isi handler bersama tidak di-diff baris-per-baris semuanya;
  kesamaan dinilai dari registry + dispatcher/wrap/ram_test
  disassembly penuh + string diff. Hardening library 2024
  yang hanya tampak sebagai string assert/PL-GFH/allocate
  tidak diaudit isinya run ini.
- Identitas 6 alamat allowlist register 2023 tidak
  diverifikasi ke datasheet; dampak fisik meta_boot_flag/
  register-write tidak diuji perangkat (pasca-SLA saja).
- Nilai MMIO gate `0x20011`, keadaan unit brick, build DA
  unit vs acuan: tetap tidak diketahui offline, sama seperti
  brutal21/22/27.
- Nol eksekusi perangkat, nol prosedur host. Laporan ini
  memetakan diff; ia tidak menggeser probabilitas panel.
