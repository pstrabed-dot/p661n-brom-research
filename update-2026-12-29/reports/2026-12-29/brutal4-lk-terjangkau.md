# Brutal4 sudut 3 — Keterjangkauan LK offline (29 Des 2026)

Audit kode offline saja. Tidak sentuh HP, tidak ada PoC/uji perangkat.
Status: FINAL offline 29 Des 2026 (ditulis bertahap sejak awal).

## Bahan
- Preloader: `~/workspace/goals/riset-celah-verifikasi-preloader-p661n-seminggu/hidden_files/bahan/preloader_b_143_8ysh.img`
  sha256 `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9` (dihitung sesi ini)
- LK: `~/workspace/user/files/lk_b_135_88ez.img` 2.097.152 B
  sha256 `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a` (cocok brutal3)
  Payload file `0x200`, ukuran `0x1058b4`, Thumb-2, load `0x48200000`.
  VA_LK = `0x48200000 + offset_file - 0x200`.
- Acuan: `brutal3-parser-lk.md`, `brutal3-gabungan-29des.md` (folder ini).
  Konteks tugas: unit brick salah-flash, preloader 0x2000 hidup,
  FASTBOOT bisa dipilih host tanpa auth terlihat; LK fastboot 31 cmd,
  flash/erase/boot mati locked, `oem dump` 25 partisi + `set_active`
  hidup locked BILA LK tercapai.

## Pertanyaan
1. Syarat persis preloader memilih FASTBOOT (boot mode cmd,
   verifikasi LK sebelum jump, img_auth).
2. Apa yang bisa menggagalkan LK sampai thread fastboot di unit
   salah-flash (DRAM, UFS, display, seccfg, vbmeta).
3. Urutan init LK sebelum thread fastboot.
4. Vonis peluang tercapai + keyakinan, bukti offset preloader+LK.

## Vonis ringkas
FASTBOOT mudah dipilih tanpa auth, tapi OBTSAF bukan bukti LK tercapai. Peluang thread fastboot tinggi hanya bila lk+sspm+mcupm+logo slot aktif utuh; nol bila lk/sspm/mcupm slot aktif korup/salah cert; rendah bila logo unsigned. Detail + tabel gerbang di akhir file.


## Temuan bertahap 1 — Preloader (file offset, VA=file+0x200000)

- Parser mode file `0x2a944`. Cabang FASTBOOT file `0x2ac58–0x2acaa`:
  strncmp `FASTBOOT` (string file `0x54feb`, bl `0x23e076`),
  balas `OBTSAF` (file `0x54ff4`+1, blx callback tulis `0x2ac90`),
  tulis boot mode `0x63` ke global VA `0x2744e8`
  (GOT file `0x6997c`, str file `0x2ac9c`), return 1.
  **Tidak ada cek forbidden** di cabang ini: cabang lain
  (METAMETA `0x2aa22`, FACTFACT `0x2ab74`, ADVEMETA `0x2abd4`,
  FACTORYM `0x2ac24`) semua `lsls r?,r7,#31; bmi 0x2acb6`
  (METAFORB, r7=[struct+4] file `0x2a950`); FASTBOOT tidak.
  Juga tidak ada auth di cabang FASTBOOT (banding METAMETA
  tran_meta_auth bl `0x23e5cc` file `0x2aa48`).
- Main preloader file `0x2b008`. Urutan sebelum handshake:
  sec lib init, dconfig, chip info, `part_init` (bl file
  `0x26f74`), gz_pre_init, read_meta_proinfo,
  `store_switch_to_dram` (bl `0x234a04` file `0x2b22e`),
  part_dump, rpmb, lalu `bldr_handshake` bl `0x227fd4`
  file `0x2b306`. Artinya: **bila host sudah bisa kirim
  FASTBOOT dan dapat OBTSAF, DRAM init + part_init/UFS dasar
  sudah dilewati** di boot itu (keyakinan tinggi, urutan kode).
  Syarat host: masuk jendela handshake, kirim tepat
  `FASTBOOT` (8 B), disconnect sesudah callback sukses
  (mekanisme brutal3/fuzz §1).
- Sesudah handshake (mode apa pun, termasuk 99), main TIDAK
  langsung jump LK. Urutan file `0x2b31a–0x2ba8e`:
  sec_boot_check, trustzone pre-init, cari boot device
  (bl `0x2067b4` file `0x2b3b0`, gagal = "can't find boot
  device" → Second Bootloader Load Failed `0x2ba06`),
  load SSPM `sspm_a/b` (bl `0x22ad8c` file `0x2b46e`,
  gagal fatal `0x2ba06`), parse header SSPM, **load LK
  `lk_a/lk_b`** (suffix dari boot device, cmp `_a` file
  `0x2b698`; bl `0x22ad8c` file `0x2b7f2`, dest `0x48200000`
  literal file `0x2b6d0`, gagal `r0!=0` → `0x2ba04/0x2ba06`
  fatal), load TEE `tee_a/b` (bl `0x22adcc` file `0x2b826`,
  ret hanya dicetak file `0x2b82a–0x2b836`, tidak fatal di
  main), cek/load GZ (bl `0x22720c` file `0x2b83a`),
  load MCUPM `mcupm_a/b` (bl `0x22ad8c` file `0x2b8f0`,
  gagal fatal), gz_post_init + trustzone post-init
  (file `0x2ba32/0x2ba54`), baru jump: r0=alamat LK
  (`[sp+0x2c]`, disimpan file `0x2b806`), r1=boot mode
  global, r2=`0x5920`, bl `0x22af80` file `0x2ba8e`
  ("Others, jump to ATF" string file `0x556e8`).
  Jadi SSPM/MCUPM/LK load gagal = LK tidak pernah jalan,
  walau FASTBOOT sudah diterima. TEE gagal saja tidak
  menghentikan main di titik ini.
- Load partisi inti file `0x34c44` (bl dari wrapper
  `0x2ad8c`): partisi tidak ditemukan → return -1
  (file `0x34c8c`); `img_auth_required` dihitung
  bl `0x23cce4` file `0x34ca0` (bit1 byte tabel sec-config
  per-partisi file `0x3cce4–0x3ccee`, tabel di BSS diisi
  sec-lib init, nilai runtime efuse/dconfig — tidak bisa
  dibaca dari file saja; konteks P661N img_auth_required=1);
  baca header 0x200 (bl `0x206c1c` file `0x34cc8`, gagal
  return -1); parse header bl `0x234bcc` file `0x34cde`
  (magic `0x58881688` cmp file `0x34bdc`, salah → -1
  "image doesn't exist" file `0x34ce6`).
  Bila img_auth_required != 0:
  (a) cert chain verify bl `0x249f7c` file `0x34d08`,
      gagal → "cert chain vfy fail" + assert
      bl `0x23613c` file `0x34d22`;
  (b) img version check bl `0x24bb18` file `0x34d28`,
      gagal → "img ver check fail" + assert file `0x34d44`;
  (c) sesudah payload dibaca ke DRAM, img auth
      bl `0x24a23c` file `0x34efa`, gagal → "fail(0x%x)"
      + assert file `0x34f18`.
  Assert file `0x3613c` → print → `0x35ec4` → loop abadi
  `b 0x35f08` file `0x35f08`. **Cert/ver/auth LK gagal =
  preloader hang, tidak jump, tidak ada fallback slot di
  jalur ini** (tidak terlihat retry slot lain sesudah
  assert; slot dipilih sebelum load dari suffix boot
  device). Overlap mblock juga assert (file `0x34e48/0x34e78`).
- Konsekuensi salah-flash: LK partisi aktif yang korup/
  salah tanda tangan/rollback version = FASTBOOT diterima
  (OBTSAF) lalu hang di load LK. LK utuh tapi SSPM/MCUPM
  korup = juga tidak sampai LK (fatal sebelum/sesudah LK
  load). Yang TIDAK menggagalkan di preloader: isi
  boot/vbmeta/seccfg/misc (tidak dibaca main preloader
  untuk jump LK; seccfg/vbmeta urusan LK), display
  (tidak ada init display di main preloader).

## Temuan bertahap 2 — Urutan init LK sebelum thread fastboot

Semua offset = offset file LK.

1. `lk_main` file `0x245c4`: heap/arch early (bl `0x252dc`,
   blx `0x222d4`), `platform_early_init` bl `0x34d4`
   file `0x245d4`, `target_early_init` bl `0x338`,
   konstruktor, heap init bl `0x36238`, thread
   `bootstrap2` + `iothread` dibuat (file `0x24658–0x24684`).
2. `platform_early_init` file `0x34d4`: devinfo, DRAM bank
   dari boot-arg (cek file `0x356a`, salah = print
   "[LK ERROR] DRAM bank number is not correct!!!"
   string file `0x84bec` lalu lanjut, bukan halt),
   WDT init, pmif/spmi, pmic_init, mt6360. Return semua
   diabaikan. DRAM fisik sudah di-init preloader; LK
   hanya membaca info DRAM/mblock dari boot-arg.
   Cek mblock PL↔LK file `0x3cd38`: magic di boot-arg
   +0xc50 harus `0x99999999` dan versi +0xc54 == 2,
   selain itu print "***Critical ERROR, PL and LK
   mblock mismatch, halt stop boot***" (string file
   `0xb4734`) + loop abadi file `0x3cd5c`. Ini gerbang
   pasangan preloader↔LK: LK dari build/keluarga lain
   yang lolos cert pun bisa halt di sini bila format
   mblock beda.
3. `bootstrap2` file `0x24554`: arch_init bl `0x25d04`,
   `platform_init` bl `0x282c` file `0x2458a`,
   `target_init` bl `0x33c`, `apps_init` bl `0x25c80`.
4. `platform_init` file `0x282c`, urutan tahap (profil
   string + bl): storage init bl `0x271c` file `0x285a`
   ("NAND/EMMC/UFS init" string file `0x84664`; UFS/eMMC
   dipilih bit reg `0x100056f0` file `0x2738`, partition
   init bl `0x6c224` file `0x278e`, gagal = print saja
   file `0x2796`, return void) → sec init bl `0x6e628`,
   `0x6d80c/0x6d88c`, Security init bl `0x5ac1c`
   file `0x28aa` (UNLOCK_VFY; hasil hanya set flag byte
   file `0x28b6/0x2fc0`, tidak halt) → tkv init
   (bl `0x3a3d4` file `0x296a`, gagal = print
   "tkv init fail" file `0x3012` lalu lanjut `0x2984`)
   → WDT doe, led, ENV init bl `0x54cf0/0x55104`,
   framebuffer reserve bl `0x3dad4` file `0x2aa6`
   (gagal = print file `0x301e` lalu lanjut) →
   disp init bl `0x35b70` file `0x2b0e`, video init
   bl `0x480c` (return diabaikan) → boot mode select
   bl `0x37a0` file `0x2b44` → wdt_check_exception,
   cek tombol (mode 99 melewati bl `0x1fc34`
   file `0x2be8–0x2bec`) → logo: hanya mode 1 (meta)
   yang melewati (cmp file `0x2c1a`, beq `0x2fd2`);
   mode 99 tetap logo verify bl `0x1f36c` file `0x2c40`
   + load_logo bl `0x57a5c` → charger init, DLPT,
   check sw_ocv (mode 99/1 melewati cek baterai
   bl `0x562e0`, cmp file `0x2d66`) → mt_clk_post_init,
   mt_dcm_init, charger start, RTC boot check,
   display update, backlight, sw_env, clkbuf →
   return file `0x2fbc`.
5. `apps_init` file `0x25c80`: semua app init dipanggil
   (entry+4, file `0x25c98–0x25ca4`), lalu app entry
   (entry+8) dibuat thread kecuali flag bit31
   (file `0x25cbc–0x25cda`). App mt_boot entry file
   `0x2875e`: serial dari proinfo (gagal = serial
   default `H334P661N0123456` string file `0xad8f4`,
   file `0x28840`), bl `0x5adcc/0x5aec4/0x6c434`,
   cek mode 99 file `0x287ec` (PayJoy bila 99,
   brutal3 §1.3), lalu **selalu** bl `0x28438`,
   `0x348`, `0x23dbc`, `0x527f8`, `0x54a20`, dan
   `fastboot_init` bl `0x2957c` file `0x2881c`.
   Jadi thread fastboot dibuat tanpa syarat mode;
   mode 99 menentukan boot-linux app tidak jalan/
   logo fastboot, bukan pembuatan thread. Thread
   entry file `0x291ac` menunggu event USB
   (bl `0x243a0` file `0x291e8`, timeout `0xea60`),
   lalu loop command (brutal3 §2).

## Temuan bertahap 3 — Penggagal LK per komponen

- **DRAM**: init fisik di preloader sebelum handshake;
  LK hanya baca boot-arg. Gagal DRAM = tidak sampai
  handshake/OBTSAF sama sekali. mblock mismatch
  PL↔LK = halt loop file `0x3cd5c` (di atas).
- **UFS/GPT**: part_init preloader sebelum handshake;
  storage init LK gagal = print, lanjut. Partisi
  hilang (lk_a/b, sspm, mcupm) = fatal di preloader
  main. GPT korup yang membuat partisi LK tidak
  ditemukan = Second Bootloader Load Failed, tidak
  jump. GPT korup tapi lk ditemukan = LK jalan,
  fastboot dump gagal per-partisi saja.
- **Display/logo**: disp/video init gagal diabaikan,
  TAPI logo verify adalah gerbang keras: fungsi
  file `0x1f36c` — partisi logo tidak ada = return 0
  (file `0x1f40c`, aman); logo ada tapi cert verify
  bl `0x6d9c4` file `0x1f3ae` gagal dan locked =
  return nonzero (file `0x1f3ce–0x1f3e0`); caller
  platform_init file `0x2c4a` cmp !=0 → assert
  bl `0x35f14` file `0x32f8` (panic, string
  platform.c line 0x301). Logo size > 0x1000000 juga
  assert file `0x3212–0x3226`. Mode 99 tidak melewati
  logo verify (hanya mode 1). Jadi salah-flash logo
  unsigned/korup bisa panic LK sebelum fastboot,
  walau LK sendiri utuh.
- **seccfg**: tidak dibaca sebagai gerbang init;
  lock state dibaca per kebutuhan (file `0x23618` →
  `0x6e488`; global belum init = state 4 file
  `0x23622`). seccfg korup = lock state tidak dikenal
  → locked (is_unlocked hanya state 3, brutal3 §2),
  bukan halt. UNLOCK_VFY gagal di security init
  hanya set flag.
- **vbmeta/AVB**: tidak disentuh platform_init/
  fastboot_init; AVB hanya saat boot linux/recovery
  (brutal3 §6.2). vbmeta korup tidak menggagalkan
  fastboot LK; menggagalkan continue/boot sesudahnya.
- **misc/bootctrl**: boot mode select file `0x37a0`:
  meta-info PLPL valid (bl `0x23638` file `0x37bc`,
  magic `0x504c504c`, mode ∈ {1,2,4,5,6,7,0x63})
  = mode host dipertahankan, return langsung
  file `0x37c4`. PLPL tidak valid = mode ditentukan
  misc/tombol (bisa jadi 99 file `0x38ea/0x38fa`,
  bisa jadi normal/recovery/factory). Jadi syarat
  mode 99 sampai LK = boot-arg preloader utuh;
  pasangan PL/LK beda format bisa menghilangkan 99
  walau FASTBOOT diterima preloader.
- **PayJoy/disable_fastmeta**: brutal3 §1.2–1.3,
  belum tuntas, tidak terbukti mematikan thread.
- **Baterai/charger**: mode 99 melewati cek sw_ocv
  platform_init; download: tetap cek >3499 mV
  (brutal3 §4). Charger init gagal diabaikan.

## Temuan bertahap 4 — Syarat handshake + slot (preloader, offset file)

- `bldr_handshake` file `0x27fd4`: cek kabel bl `0x35a98`
  file `0x27fea/0x27ff8` (tidak ada kabel = return, boot
  normal); enumerasi USB timeout 8000 ms
  (`sb=0x1f40` file `0x28010`); jendela baca command
  2500 ms (`r5=0x9c4` file `0x28014`, cek elapsed
  file `0x2815c–0x28166`); baca tepat 8 byte
  (`r4=8` file `0x28124`, loop file `0x28186–0x281cc`,
  byte pertama `0xa0` = jalur DA terpisah file `0x2819c`);
  parser dipanggil via callback file `0x281fe`;
  parser return 0 = handshake gagal file `0x28200`;
  sukses = tunggu disconnect maks 1000 ms
  (cmp `0x3e8` file `0x28220`, loop file `0x2821a–0x2823c`).
  Jadi syarat host persis: kabel terdeteksi, enumerasi
  dalam 8 dtk, kirim `FASTBOOT` 8 B dalam jendela
  2,5 dtk, terima `OBTSAF`, disconnect ≤1 dtk.
  Tidak ada auth/forbidden khusus FASTBOOT (temuan 1).
- Slot bukan pilihan host: suffix `_a`/`_b` dari boot
  device (bl `0x7158` file `0x2b434/0x2b680`, strncmp
  `_a` bl `0x3e0c2` file `0x2b458/0x2b698`) menentukan
  `sspm_a/b`, `lk_a/b`, `tee_a/b`, `mcupm_a/b`.
  Salah-flash slot non-aktif tidak menyentuh rantai ini;
  salah-flash slot aktif = fatal di load/verify.
- `sec_boot_check` pasca-handshake (bl file `0x34158`
  dari `0x2b35c`) = cek voltase vproc2/vsram_proc2
  (string file `0x56e70/0x56e55`), return diabaikan
  main. Bukan gerbang.

## Tabel gerbang berurutan (gagal = akibat)

| # | Gerbang | Bukti | Gagal |
|---|---|---|---|
| 1 | DRAM+part_init preloader | main `0x2b008`, handshake sesudahnya | tidak ada OBTSAF |
| 2 | Handshake FASTBOOT | PL `0x27fd4`, parser `0x2ac58` | mode normal |
| 3 | Boot device/suffix | PL bl `0x67b4` `0x2b3b0`, suffix `0x2b698` | Load Failed, no jump |
| 4 | SSPM load+verify | PL bl `0x2ad8c` `0x2b46e` | fatal `0x2ba06` |
| 5 | LK load+cert+versi+auth | PL bl `0x2ad8c` `0x2b7f2`, inti `0x34c44` | return-1 fatal / assert hang `0x35f08` |
| 6 | TEE load | PL bl `0x2adcc` `0x2b826` | print saja, lanjut |
| 7 | GZ + MCUPM load+verify | PL bl `0x2ad8c` `0x2b8f0` | fatal |
| 8 | Jump LK, boot-arg PLPL+mode | PL `0x2ba8e`, LK cek `0x23638` | mode 99 hilang bila PLPL invalid |
| 9 | mblock PL↔LK cocok | LK `0x3cd38`, halt `0x3cd5c` | loop abadi |
| 10 | platform_early (PMIC/WDT) | LK `0x34d4` | return diabaikan |
| 11 | storage/security/tkv/disp | LK `0x282c` | print, lanjut |
| 12 | logo verify (locked) | LK `0x1f36c`, assert `0x32f8` | panic sebelum fastboot |
| 13 | charger/RTC/OCV | LK `0x2cbc–0x2fbc` | mode 99 lewati OCV |
| 14 | apps_init → mt_boot | LK `0x25c80`, `0x2875e` | thread selalu dibuat |
| 15 | fastboot_init + USB event | LK `0x2957c`, thread `0x291ac` | tunggu enumerasi host |

Offset PL = file (VA = file+0x200000), offset LK = file.

## Vonis peluang tercapai (bersyarat, bukan satu angka)

Fakta kode (keyakinan tinggi): memilih FASTBOOT mudah dan
tanpa auth; OBTSAF hanya membuktikan gerbang 1–2. Rantai
3–15 sesudahnya tidak bisa dilompati host.

- Salah-flash hanya di boot/vbmeta/vendor_boot/super/
  userdata/seccfg/frp/misc, lk+sspm+mcupm+logo slot aktif
  utuh: peluang thread fastboot tercapai **tinggi**.
  vbmeta/seccfg/boot korup tidak menggagalkan thread;
  hanya menggagalkan boot sesudah continue.
- `lk` slot aktif korup/salah cert/rollback versi, atau
  `sspm`/`mcupm` slot aktif korup: peluang **nol** di
  boot itu — assert hang / Load Failed sebelum jump,
  tanpa fallback slot otomatis.
- `logo` slot aktif unsigned/korup (locked): peluang
  **rendah** — panic platform_init sebelum apps_init,
  walau LK utuh. Logo hilang total justru aman.
- GPT/boot-LUN rusak sampai lk tidak ditemukan: **nol**.
  GPT rusak tapi lk ditemukan: LK jalan, dump gagal
  per partisi.
- Pasangan PL/LK beda format (mblock/PLPL): halt loop
  atau mode 99 hilang; thread tetap dibuat tapi boot
  linux app bisa jalan/reboot — layanan fastboot
  tidak terjamin.
- PayJoy aktif: belum terbukti mematikan thread
  (brutal3 §1.3 belum tuntas); jangan vonis.
- Unit brick aktual: partisi yang salah-flash dan slot
  aktif belum diketahui dari bahan offline ini, jadi
  peluang aktual **belum terukur**. Yang terukur:
  syaratnya persis tabel di atas. Uji lapangan tetap
  sesudah capture Phoenix aman (brutal3 gabungan);
  tanda tercapai = enumerasi USB fastboot LK +
  `getvar product` = p661n_h334, bukan OBTSAF.

Keyakinan: gerbang kode tinggi (offset langsung);
peluang per skenario sedang-tinggi (bergantung isi
partisi unit); peluang unit aktual rendah/belum tahu
karena data partisi tidak ada di bahan offline.

## Lubang cakupan

- Nilai runtime img_auth_required (tabel BSS efuse/
  dconfig) tidak terbaca dari file; konteks P661N = 1.
- Isi partition-init LK `0x6c224` dan driver UFS tidak
  diaudit assert/hang internalnya.
- USB gadget init/enumerasi LK (bl `0x527f8`, `0x5bd5c`)
  belum dipetakan tuntas; thread dibuat ≠ terbukti
  enumerasi di semua mode.
- App boot-linux paralel saat PLPL invalid belum
  ditelusuri; PayJoy belum tuntas (warisan brutal3).
- GZ/TZ post-init preloader tidak diaudit dalam.
