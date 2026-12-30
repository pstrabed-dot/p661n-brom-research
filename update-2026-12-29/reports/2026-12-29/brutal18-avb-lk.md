# Brutal18 — AVB/vbmeta parser + ARB di LK P661N (29 Des 2026)

Offline murni. Tidak PoC, tidak flash, tidak sentuh HP, tidak
kirim/beli/login. Unit anonim. Menutup sudut brutal16 §4.3+§4.8
(AVB/libavb vbmeta parser LK + oemkeystore + anti-rollback;
validitas cert/ARB) dan O10 sebagian.

## Vonis ringkas

**Parser AVB di LK adalah libavb upstream yang utuh dan
tervalidasi berlapis — tidak ditemukan celah parser yang bisa
diumpan dari host locked, dan seluruh taint-nya storage.**
Rantai: `avb_slot_verify` `0x60768` → load vbmeta (footer/header)
→ `avb_vbmeta_image_verify` `0x61928` (magic, versi, safe-add
semua offset/size, algoritma ≤5, hash+RSA) → iterator descriptor
`0x5d11c` (align, `num_bytes_following` ≤ sisa, safe-add) →
validator per-tag (hash `0x5d6c8`, hashtree `0x5d81c`, chain
`0x5c6c8`, footer `0x5d5ec`) yang semuanya menuntut
`num_bytes_following` persis sama dengan jumlah field-nya
(safe-add u64, bukan truncasi 32-bit). Kunci publik vbmeta
dipercaya hanya bila SHA-256-nya sama dengan hash OEM tertanam
(`avb_hal_verify_public_key` `0x5c030`, RSA-2048 persis), atau
device unlocked. Anti-rollback: indeks dari OTP group 2
(`avb_hal_read_rollback_index` `0x5bf38`, **argumen location
diabaikan** — semua location membaca indeks yang sama), ditambah
gerbang Tran terpisah di `proinfo+0x220200` (magic `0x0d7a5525`,
flags bit1, `0x5b374/0x5b458`). Hashtree tidak diverifikasi LK
sendiri — descriptor hanya diterjemahkan jadi cmdline dm-verity
untuk kernel. Tiga keanehan nyata tapi mati-oleh-gerbang:
(1) `validate_public_key_for_partition` `0x5c1cc` hanya menerima
nama partisi `"recovery"`, nama lain = IO-error 3;
(2) location ARB diabaikan (di atas);
(3) sampel vbmeta lokal ber-flags `2` (verification-disabled)
— provenance sampel tidak terverifikasi sebagai unit ini,
tidak diklaim. **Tidak ada jalur host, tidak ada kenaikan
unbrick; ini penutupan peta gerbang jalur sah.**

## 1. Bahan + metode

- LK `lk_b_135_88ez.img` 2.097.152 B, sha256
  `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a`
  (dihitung ulang, cocok brutal11/13/16). Payload file `0x200`,
  load `0x48200000`, VA = `0x48200000 + offset − 0x200`.
  Semua offset di bawah = offset file.
- Metode: string scan AVB/vbmeta/rollback/hashtree/oemkey/
  verity (90+ string, termasuk path sumber
  `platform/common/avb/libavb/*.c` di `0xc24e4–0xc5268`),
  xref PIC (`ldr [pc]`+`add pc`, toleransi align ±8) →
  atribusi fungsi batas-BL terdekat, disassembly Thumb
  Capstone wilayah `0x5b374–0x63xxx` + `0x21b70–0x21e00`.
  Batas fungsi metode brutal13 (±, fungsi tergabung ditandai).
- Sampel vbmeta lokal `vbmeta_8_huny.img` 4.096 B, sha256
  `f6da5489…61f6` — dipakai hanya sebagai contoh format,
  asal-usul/unit tidak terverifikasi di putaran ini.

## 2. Peta fungsi AVB di LK

| Fungsi | Offset | Bukti string |
|---|---|---|
| `avb_hal_read_rollback_index` | `0x5bf38` | `0xc2324/0xc2384` |
| `avb_hal_read_is_device_unlocked` (dugaan) | `0x5bfb0` | `lock_state` `0xc23e4` |
| `avb_hal_verify_public_key` | `0x5c030` | `0xc2308`, `oem_avb_key` `0xc2434` |
| `avb_hal_validate_public_key_for_partition` | `0x5c1cc` | `0xc24b8` |
| persist value ops (read/write) | `0x5c364/0x5c41a` | magic `0x90790804`, 8 slot × `0x14` |
| partition read/write HAL | `0x5c588/0x5c660` | cap ukuran `0x200000/0x200004` |
| chain descriptor validate | `0x5c6c8` | `0xc24e4`, `0xc2564` |
| cmdline generate | `0x5ca6c/0x5cc08` | `0xc32c7` |
| descriptor iterator `avb_descriptor_foreach` | `0x5d11c` | `0xc35c4` (13 situs) |
| footer validate | `0x5d5ec` | `AVBf` `0xc37e8`, `0xc37f0` |
| hash descriptor validate | `0x5d6c8` | `0xc385c` |
| hashtree descriptor validate | `0x5d81c` | `0xc38bc` |
| kernel-cmdline / property validate | `0x5d9c0/0x5dad8` | `0xc3924/0xc3990` |
| RSA verify | `0x5de64` (wilayah) | `avb_rsa.c` `0xc3a34` (9 situs) |
| slot verify inti (load+descriptor) | `0x5f000` | `avb_slot_verify.c` `0xc3e26` |
| `avb_slot_verify` | `0x60768` | idem, `avb.persistent_digest.` `0xc3fd4` |
| util safe-add/be64/be32 | `0x61300/0x6137c`, be64/be32 `0x610e4/0x610c8` (file) | `avb_util.c` `0xc4e00` |
| `avb_vbmeta_image_verify` | `0x61928` | `avb_vbmeta_image.c` `0xc4f4c` |
| user verification (footer/header load) | `0x62000/0x621d0` | `avb_user_verification.c` `0xc5268` |
| glue Tran boot/recovery verify | `0x629c0/0x62d1c` | `img_auth_required` `0xc54c4`, `avb_ret` `0xc576c` |
| ARB Tran proinfo | `0x5b374` (cek) / `0x5b458` (update) | `[ANTI_ROLLBACK]` `0xc1d0c–0xc1e6c` |
| OTP ver get/set | `0x6ed60/0x6ee08` (file) | `0xca640–0xca720` |
| dm-verity status seccfg | `0x21b70/0x21bfc` | `0xaa6e4–0xaa81c` |

`oemkeystore`/`keystore` (`0x8ea90/0x8ea9c`) hanya nama di
tabel partisi (bersama `tee1/tee2/userdata/md1img/…`), nol xref
PIC — tidak ada parser keystore di LK; kunci OEM adalah hash
tertanam (global di GOT `~0x10540a`), bukan partisi yang dibaca.

## 3. vbmeta header + descriptor: validasi persis

`avb_vbmeta_image_verify` `0x61928`:
- `len > 0xff` (`0x61944 cmp #0xff`), magic `AVB0` memcmp,
  `required_libavb_version_major == 1`, minor ≤ 2
  (`0x619d6/0x61a0e`), mismatch = `INVALID_VBMETA_HEADER`
  (`0xc5210`, situs `0x61f86` di fungsi hasil `0x61f6c`).
- `256 + authentication_block_size + auxiliary_block_size`
  safe-add u64 (`0x61a98–0x61aa4`, util `0x61300`) dan ≤ len;
  lalu lima pasang offset+size (hash, signature, public_key,
  public_key_metadata, descriptors) masing-masing safe-add +
  ≤ ukuran block-nya (`0x61b22–0x61c82`, lima pengulangan
  pola identik). Tidak ada truncasi ke 32-bit sebelum cek.
- `algorithm_type ≤ 5` (`0x61d16`); hash auth-block dan
  RSA verify sesudahnya (`0x61d50–0x61e00`, SHA + RSA
  `0x5de64`). Algoritma 0 (NONE) ditangani jalur upstream:
  tanpa signature, kepercayaan jatuh ke
  `verify_public_key` — yang di HAL ini menuntut hash OEM
  (lihat §4), jadi NONE tidak membuka locked.

Iterator descriptor `0x5d11c`:
- Ulangi cek header (len > 255, magic, ptr align-4
  `0x5d156`), `descriptors_offset/size` dari header
  (`+0x60/+0x68`) safe-add, wilayah descriptor ≤ len image
  (`0x5d1a4–0x5d1e0`, termasuk cek wrap `cmp r4,fp bhs`).
- Per descriptor: sisa > 15, ptr align-4 (`0x5d1f8`),
  `num_bytes_following` be64 (`+8`) + 16 safe-add
  (`0x5d202–0x5d214`), hasil align-8 (`0x5d226 and #7`),
  ≤ sisa wilayah (`0x5d232–0x5d23c`), baru callback;
  maju sebesar total teralign (`0x5d24c`). Descriptor
  tumpang-tindih/negatif/wrap tidak lolos pola ini.

Validator per-tag (semua: memcpy struct tetap, cek tag,
safe-add field variabel, **total harus sama persis**
`num_bytes_following`):
- Hash `0x5d6c8`: struct `0x84`, tag 2 (`0x5d6ea`),
  basis `0x74`, + name/salt/digest (3× safe-add
  `0x5d75e–0x5d7a0`), sama-persis `0x5d7b0`.
- Hashtree `0x5d81c`: struct `0xb4`, tag 1 (`0x5d83e`),
  basis `0xa4`, + name/salt/root_digest/fec (safe-add
  `0x5d902–0x5d944`), sama-persis `0x5d954`.
- Chain `0x5c6c8`: struct `0x5c`, tag 4 (`0x5c6e8`),
  basis `0x4c` + name_len + public_key_len safe-add
  (`0x5c738–0x5c754`), sama-persis `0x5c762`;
  `rollback_index_location` divalidasi di slot-verify
  (`0xc45f8` situs `0x602ca`, `0xc2564` situs `0x5c79a`).
- Footer `0x5d5ec`: 64 B, magic `AVBf`, be32/be64 semua
  field, `version_major ≤ 1` (`0x5d644`). `vbmeta_size`
  footer dicek di user-verification (`0xc40fc` invalid size,
  `0xc4144 vbmeta_num_read <= vbmeta_size` assert).
- Property/kernel-cmdline `0x5dad8/0x5d9c0`: pola sama
  (path string `0xc3990/0xc3924`); isi cmdline descriptor
  hanya masuk cmdline kernel bila flags-nya mengizinkan
  (upstream), taint storage bertanda tangan.

Yang **tidak** dicek parser (dan tidak perlu untuk vonis):
isi `release_string`, reserved, `public_key_metadata`
(ukuran dicek, isi tidak), nama partisi descriptor
(kecocokan nama = urusan slot-verify saat load, bukan
validator), `image_size` vs ukuran partisi (dicek saat
hash/load di `0x5f000`, bukan di validator). Tidak satu pun
memberi tulis/baca di luar buffer: semua pointer turunan
sudah dibatasi sama-persis di atas sebelum dipakai.

## 4. Kepercayaan kunci + flags + glue Tran

- `avb_hal_verify_public_key` `0x5c030`: `num_bits>>3` harus
  `0x100` (RSA-2048 persis, `0x5c056`); SHA-256 atas
  `key+8` sepanjang 256 (`0x5c068–0x5c06e`) dibandingkan
  memcmp dengan hash OEM tertanam (`0x5c074–0x5c080`);
  cocok → `*out_trusted=1`. Tidak cocok + locked →
  trusted 0; tidak cocok + unlocked → tetap jalan jalur
  orange (log `oem_avb_key/vbmeta_avb_key` dump hex
  `0x5c0b2–0x5c156`, hanya bila debug on `0x48222d20`).
  RSA-4096/8192 vbmeta akan ditolak HAL ini walau libavb
  mendukung — kunci sah harus 2048.
- `validate_public_key_for_partition` `0x5c1cc`: nama
  partisi harus persis `"recovery"` (`0x856b4`, memcmp
  `0x5c208–0x5c212`), selain itu return 3
  (`AVB_IO_RESULT_ERROR_NO_SUCH_PARTITION`-kelas) di
  `0x5c21a`. Sesudah itu pola hash-OEM yang sama
  (`0x5c24a` 2048, `0x5c25c–0x5c274`). Akibat peta:
  chained vbmeta bernama selain recovery (mis.
  `vbmeta_system/vendor`, string ada di `0xb1f54/0xb1f64`)
  tidak bisa lolos jalur validate-partition ini; mereka
  harus lewat chain descriptor di vbmeta utama
  (public_key_len di descriptor, §3) atau tidak diverifikasi
  LK sama sekali. Mana yang terjadi di boot nyata =
  state/build unit, di luar bahan (pengecualian §7).
- Flags slot-verify: bit2 (`0x607da ands #4`,
  NO_VBMETA_PARTITION) menuntut validate-partition ada
  (`0xc49c0`); bit1 (`0x60c00 ands #2`) jalur
  verification-error; header flags bit0 hashtree-disabled
  (`0x5f8be tst #1`), bit1 verification-disabled ditangani
  di `0x5f000` wilayah (`0x60a28 ands #2` di `0x60768`).
  Chained vbmeta ber-flags ≠ 0 ditolak
  (`0xc4234`, `!is_main_vbmeta` `0xc4260`).
- Glue `0x62d1c`: flags ke `avb_slot_verify` (`0x62f74`
  call `0x60768`) dibangun dari state: bit0
  ALLOW_VERIFICATION_ERROR = 1 hanya bila fungsi state
  `0x62970` mengembalikan 0 (`0x62dc6–0x62dce`
  `clz>>5`), bit1 ditambah di `0x62ec4` sesudah cek
  lock-state. `img_auth_required` (`0xc54c4`, situs
  `0x629a6` di `0x62970`) adalah gerbang cert-chain
  part_load lama (brutal10/12), bukan sakelar AVB baru.
  Hasil `avb_ret` dicatat, min_ver OTP diperbarui
  sesudah sukses (`0x63072–0x6307e`, §5).

## 5. Anti-rollback: dua lapis, location diabaikan

- libavb: `avb_hal_read_rollback_index` `0x5bf38` —
  argumen location (r1) **tidak pernah dibaca**; selalu
  `get_avb_otp_ver(2, &a)` (`0x5bf4a–0x5bf52`) dan
  `sec_get_otp_ver(2, &b)` (`0x5bf66–0x5bf6a`),
  `*out = max(a,b)` u32, high-word 0 (`0x5bf72–0x5bf7e`).
  Gagal salah satu + locked = IO-error 2; + unlocked =
  lanjut dengan nilai parsial (log `0xc2324/0xc2384`).
  Perbandingan image-vs-stored di slot-verify
  (`0xc4378` situs `0x5fb74`, `ERROR_ROLLBACK_INDEX`
  `0xc47b8`); location header/chain di luar rentang
  ditolak (`0xc4728` situs `0x601e0`) — tapi karena HAL
  mengabaikan location, semua location sah (0..N) berbagi
  satu indeks OTP group 2. Downgrade satu partisi chained
  tanpa menurunkan indeks utama tidak terdeteksi lapis ini;
  tetap butuh signature sah, jadi bukan celah host.
- Tulis indeks: `0x6ee08` set min_ver group, bypass bila
  kondisi tertentu (`0xca6cc`), `set rollback count`
  `0xca6fc/0xca720`; dipanggil glue sesudah verify sukses
  (`0x62d1c` wilayah `0x63042+`). Efuse/OTP fisik tidak
  dibedah (pengecualian).
- Tran terpisah: `0x5b374` baca `proinfo` offset
  `0x220200` ukuran `0x200` (`0x5b38c–0x5b3a0`, nama
  `proinfo` literal `0xab08a`), magic harus `0x0d7a5525`
  (`0x5b3a8–0x5b3b4`), flags bit1 = aktif (`0x5b3d0–0x5b3da`);
  magic salah/baca gagal = return 0 (tidak aktif).
  `0x5b458` update: bandingkan versi global, cek
  magic/data_len (`0xc1e30/0xc1e4c`), tulis 12 B di offset
  sama (`0x5b4fa–0x5b50c`). Ini gerbang storage biasa:
  siapa bisa tulis proinfo sudah di dalam; dari locked
  tidak terjangkau. `androidboot.anti_rollback_status`
  (`0xc1ed0`) + `avb_img_ver` (`0xc1f10`) diteruskan ke
  kernel dari `0x5b540`.
- Validitas waktu cert (brutal16 §4.8): nol string
  notAfter/validity/RTC di wilayah AVB; vbmeta tidak punya
  field waktu dan LK tidak memeriksanya. Cert image
  (cert1/cert2 part_load) urusan seclib brutal11/15,
  tidak dibuka ulang.

## 6. Hashtree + hash: siapa memverifikasi apa

- Hash descriptor: LK memuat partisi, hash salt+image,
  banding digest (`0xc454c` situs wilayah `0x5f000`);
  `image_size` membatasi yang dihash. Ini verifikasi
  boot/recovery nyata di LK (glue `boot/recovery vfy
  time` `0xc5744`).
- Hashtree descriptor: LK **tidak** membaca tree/root
  untuk verifikasi; descriptor diterjemahkan jadi
  parameter dm-verity cmdline (`0x5ca6c/0x5cc08`,
  `androidboot.vbmeta.*` `0xc33b4–0xc34b8`,
  `veritymode` `0xc34f8`), kernel yang menegakkan.
  Descriptor invalid = `0xc46a4` situs `0x6028e`;
  managed mode persist `avb.managed_verity_mode`
  (`0xaa780`, `0xc4c10–0xc4cc4`) + digest persist
  `avb.persistent_digest.` (`0xc3fd4`) di persist HAL
  `0x5c364/0x5c41a` (8 slot, magic `0x90790804`).
  FEC hanya flag cmdline (`0xbb108–0xbb1e8`).
- Sampel lokal (§1): header v1.0, alg 2
  (SHA256_RSA2048), auth `0x240`, aux `0x780`,
  pk `0x408`, rollback 0, **flags 2**
  (verification-disabled), descriptor chain `system`
  rb_loc 1 + hashtree. Bila sampel ini memang vbmeta
  unit sekelas, flags-2 bertanda tangan berarti LK
  melewati verifikasi descriptor sesudah signature
  vbmeta lolos — tetap butuh kunci OEM untuk menandatangani
  vbmeta itu sendiri. Provenance tidak terverifikasi;
  jangan jadikan vonis unit.

## 7. Pengecualian eksplisit (1% + di luar cakupan)

Berlaku untuk LK acuan `a487d88c…068a` saja. Di luarnya:
vbmeta/vbmeta_system/vendor nyata unit brick (isi, flags,
rollback, slot), state lock/efuse/OTP/proinfo unit,
apakah chained partition benar-benar diverifikasi di boot
nyata (§4 validate-partition), perilaku kernel dm-verity
sesudah cmdline, RSA/SHA internal baris-per-baris
(`0x5de64` wilayah hanya dipetakan, bukan diaudit penuh —
kelas seclib-internal brutal16 O7), persist HAL di luar
magic/slot, dan build LK lain. Atribusi fungsi ± metode
brutal13; tiga fungsi HAL tergabung di batas-BL yang sama
dipisah manual dari push/pop. Tidak ada eksekusi/flash/
sentuh HP/PoC dalam putaran ini.

**Vonis akhir brutal18: AVB/vbmeta LK tuntas sebagai peta —
parser libavb upstream tervalidasi safe-add sama-persis di
semua descriptor, kunci dipercaya hanya lewat hash OEM
RSA-2048 atau unlocked, ARB satu indeks OTP group 2 untuk
semua location plus gerbang proinfo Tran, hashtree
diserahkan ke kernel. Nol celah parser, nol taint host,
nol kenaikan unbrick; sisa jalur sah tetap persis seperti
brutal16: boot LK terencana + bukti Phoenix, bukan AVB.**
