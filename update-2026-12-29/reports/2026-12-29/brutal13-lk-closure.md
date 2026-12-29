# Brutal13 — Closure host LK P661N: leaf USB, kripto auth, env para, FDT, modem/CCCI+SCP/SSPM/GZ, hibboot/DFD/thermal (29 Des 2026)

Offline murni. Tidak PoC, tidak sentuh HP, tidak flash/kirim apa
pun. Unit anonim. Acuan: `brutal11-lk-command.md` (31 command,
23 hidup locked) + `brutal12-cakupan99.md` §3.2–3.3 (lubang:
closure LK tak punya penyebut, parser modem/scp/sspm/gz, FDT,
env para, hibboot/DFD/thermal, leaf USB `0x528e4`, kripto auth
`0x5ab24`). Putaran ini menutup lubang peta itu dari binary yang
sama; vonis command brutal11 tidak dibuka ulang.

## Vonis ringkas

**Closure host LK sekarang punya penyebut, dan tidak ada kandidat
baru yang hidup dari host locked.** Akar host (thread fastboot +
23 handler hidup brutal11) menjangkau **358 fungsi** (depth ≤9)
dari **2.242 batas fungsi** terenumerasi; 7 handler mati-locked
menjangkau 1.245 fungsi — selisihnya persis permukaan
flash/boot/AVB yang digerbang dispatcher. Leaf USB, kripto auth,
dan env para **memang** di dalam closure host, tapi inputnya
bukan host-bebas: USB bulk dibatasi chunk `0x4000` + GPD HW,
setup packet hanya request standar (class/vendor tidak sampai
gadget), auth membaca token base64 dari `proinfo` storage
(bukan `oem key` host), env yang bisa ditulis host hanya
nama/nilai literal tetap (`scp`/`scp_ap_uart`/`usb2jtag`/
`off-mode-charge` = `0`/`1`). FDT/dtbo/dconfig, modem/CCCI,
SCP/DPM/SPMFW, hibboot, DFD, thermal **di luar closure host**:
semuanya parser storage/DT yang jalan di jalur boot
(`load_images` `0x2a080`, closure 1.060 fungsi), digerbang
cert-chain+hash (image) atau sig+checksum aditif (env), dan
tidak terjangkau command locked mana pun. SSPM/GZ/TEE bahkan
tidak punya loader image di LK — hanya FDT reserved-memory
(SSPM) dan nama partisi di tabel/dump-allowlist (GZ/TEE);
pemuatan mereka urusan tahap sebelum/sesudah LK. Kandidat
storage-taint nyata tinggal kelas lama: parser image/FDT/env
yang hanya bisa diumpan bila storage sudah bisa ditulis —
yang justru tidak bisa dari locked.

## 1. Bahan + metode + penyebut closure

- LK `lk_b_135_88ez.img`, 2.097.152 B, sha256
  `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a`
  (dihitung ulang, cocok brutal11). Struktur image terparse
  ulang: header `lk` payload `0x1058b4` di file `0x200`
  (load `0x48200000`), lalu `cert1` `0x105ac0` (size `0x6c5`),
  `cert2` `0x106390` (`0x3d6`), **`lk_main_dtb` `0x106970`
  (size `0x2ebbf`, FDT magic di `0x106b70`, totalsize BE
  `0x2ebbf` persis)**, `cert1` `0x135730`, `cert2` `0x136000`,
  sisa nol. **Semua offset = offset file**;
  VA = `0x48200000 + offset - 0x200`.
- Metode: disassembly Thumb linear wilayah kode
  `0x200–0x84000` (207.967 insn valid; target BL berhenti di
  `0x83564`, sesudah itu rodata/tabel/GOT), scan BL/BLX langsung
  (**13.795 situs, 1.893 target**), target pointer Thumb di
  payload/GOT (**394 target, 431 situs** — handler fastboot dan
  `load_images` `0x2a080` masuk lewat sini, GOT di
  `0x1058dc`), xref string PIC (`ldr [pc]` + `add pc`,
  5.778 target / 10.654 situs; terverifikasi pada string
  brutal11). Batas fungsi = gabungan target BL + pointer +
  31 handler/thread dikenal = **2.242 batas**; atribusi call
  site ke batas terdekat sebelumnya. Ini penyebut yang hilang
  di brutal12 — dengan batas metode §9 (fungsi tail-call tanpa
  target, mis. core `set_env` `0x54f1c`, melebur ke batas
  sebelumnya; callback pointer di tengah fungsi memecah satu
  fungsi jadi dua; angka closure ±, bukan eksak).
- Closure (BFS edge BL langsung):

| Akar | Fungsi | Depth maks | Di closure host? |
|---|---:|---:|---|
| Host: thread `0x291ac` + 23 handler hidup | **358** | 9 | — |
| 7 handler mati-locked (flash/erase/boot/ultra/tran_unlock/signature) | 1.245 | 12 | tidak (digembok dispatcher) |
| `fastboot_init` `0x2957c` | 132 | 7 | sebagian (init, bukan command) |
| `load_images` `0x2a080` (jalur boot) | 1.060 | — | tidak |
| Leaf USB queue `0x528e4` | 56 | — | **ya, 56/56** |
| USB IRQ/setup `0x53038` | 69 | — | root tidak, irisan 53 |
| Auth unlock `0x5ac1c` | 145 | — | **ya, 145/145** |
| Env init `0x54cf0` / get_env `0x54ee4` | 71 / 71 | — | init tidak, get ya |
| FDT merge `0x2c0ec` / dconfig `0x2bdd4` / dtbo `0x2c65c` | 140 / 249 / 172 | — | root tidak |
| Modem `0x51868` / SCP `0x1e418` / DPM `0x1ee70` / SPMFW `0x5a0bc` | 299 / 213 / 186 / 268 | — | root tidak |
| SSPM FDT `0x1f090` / DFD `0x48034` / kedump-expdb `0x2d824` | 76 / 156 / 161 | — | root tidak |

  Irisan besar pada baris boot adalah library bersama
  (printf/malloc/string/storage), bukan keterjangkauan host:
  yang menentukan taint adalah akarnya, bukan daun bersamanya.
  Indirect call di closure host: 20 situs, termasuk dispatcher
  handler `0x292c8` (`blx r3`), leaf storage `0x561a0`
  (`blx r1`, ops vtable), dan callback display/PMIC — tidak
  ada indirect call host yang targetnya dibangun dari isi
  command/download buffer (download buffer tetap tanpa
  konsumen eksekusi, brutal11 §5).

## 2. Leaf USB — host-taint, tertutup batas HW/chunk

Rantai: `usb_read` `0x28e64` / `usb_write` `0x28f40` →
queue `0x528e4` (satu-satunya pemanggil: `0x28ee2`, `0x28f6a`,
`0x28ffa`) → program GPD QMU `0x53d48` + cache ops
`0x22588/0x225d0/0x225e0` + kick endpoint `0x53b58`.
IRQ/setup handler `0x53038` (registrasi via GOT, bukan BL;
MMIO `0x11200000`), completion `0x51df4`, QMU interrupt
`0x52cbc`, `udc_init` `0x527f8`, gadget register `0x529f0`
("only one gadget supported" `0xbdb30`), `udc_start` `0x52a8c`.
VID:PID struct di file `0xdcbec` = `0e8d:201c` — PID LK
`0x201c` brutal9-lateral2 kini **terbukti di binary** (descriptor
dibangun runtime dari struct ini di `0x5248c/0x527f8`, bukan
byte descriptor statis).

- **Bulk OUT/IN**: `usb_read` chunk maks `0x4000`
  (`cmp fp,#0x4000` `0x28ec8`), request `{buf,len,cb}`;
  queue memeriksa `len <= 0xfc00` (`cmp r3,#0xfc00; bls`
  `0x5297e–0x52986`, log "udc_request exceeded…GPD_BUF_SIZE_ALIGN"
  `0xbdae8`) — dari fastboot tidak pernah tercapai karena chunk
  `0x4000`. Panjang aktual dari request+4 dipercaya
  (`0x28eb4`): bila aktual > diminta, sisa underflow tapi loop
  langsung keluar (`cmp r5,r1; bne` `0x28eb6–0x28ec0`), tidak
  ada chunk berikutnya yang menulis lebih jauh. Overflow
  mensyaratkan DMA HW menulis melewati GPD yang diprogram
  sebesar chunk — kelas bug HW/QMU, bukan parser host.
  **Vonis: MATI dari host (kode), sisa = perilaku HW tak
  teruji offline.**
- **Setup packet EP0**: buffer urb, field di `+8` bmRequestType,
  `+9` bRequest, `+0xa` wValue, `+0xc` wIndex, `+0xe` wLength
  (baca `0x534b6–0x534c0`, `0x53556–0x5357a`). Type class/vendor
  (`tst r3,#0x60` `0x534bc`) **tidak** diteruskan ke gadget —
  jatuh ke state machine EP0/stall; yang jalan hanya request
  standar: switch bRequest ≤ `0xa` (`cmp r3,#0xa; bhi`
  `0x535b2–0x535b4`) = get_status/clear_feature/set_feature/
  set_address (`0x536a6`, wValue→alamat)/get_descriptor
  (`0x535ee`, jalan list descriptor, salin
  `min(wLength, desc_len)` `0x5360e–0x53622`)/get_config/
  set_config (`0x536b6`, callback gadget `blx r3` `0x536cc`
  dengan argumen tetap)/interface. Request TX/RX data-stage di
  luar itu: log "Unsupported command with RX/TX data stage"
  (`0xbde5c`/`0xbddd4`, situs `0x5357c`/`0x53642`). Tidak ada
  vendor request fastboot tersembunyi di leaf ini.
  **Vonis: host-taint sebatas enumerasi standar; MATI sebagai
  celah command/data.**
- **Reset/speed**: handler reset `0x531b2` ("mt_udc_reset"),
  FS/HS dibedakan bit MMIO (`0x53224`/`0x53456`), max-packet
  descriptor disesuaikan (`0x5325e–0x5328e`: `0x100`→64,
  `0x200`→`0x40` di offset endpoint). Variabel FS/HS yang di
  preloader menentukan akumulasi TXWIN tidak punya padanan
  parser di LK: bulk LK selalu chunk `0x4000` di atas QMU.

## 3. Kripto auth — storage-taint, host hanya memicu

`flashing unlock` → auth `0x5ac1c` (145 fungsi, di closure host
karena handler hidup, tapi inputnya bukan host):

- Plaintext yang dituntut: `"mt"` (`0xc1620`) + hex32 chipid
  16 B (`0x5ac70` get chipid, loop snprintf `%02x` `0x5ac98–
  0x5acc6`, total harus `0x22`=34, `cmp sl,#0x22` `0x5acce`).
- Token: panjang u32 di `proinfo+0x220000` (`0x5aa20`,
  partition_read `0x55e44` situs `0x5aa3e`), isi di
  `proinfo+0x220004` (`0x5aa64`, situs `0x5aa7c`). Panjang
  diterima `1..0x1fc` (`subs r3,r0,#1; cmp r3,#0x1fc; blo`
  `0x5acf4–0x5acfc`), malloc len+1, buffer di-nolkan.
  **`oem key` host (32 char, brutal11 §4) tidak dibaca di
  sini maupun di `0x5ab24`** — konsumen buffer key tetap tidak
  ditemukan di closure auth; vonis brutal11 berdiri.
- Dekode: token adalah **base64**. Panjang hasil dihitung
  `0x5a954` via `strstr "=="`/`"="` (`0xc1394`/`0xacee4`,
  situs `0x5a960`/`0x5a97a`) — bukan cek suffix; dekode
  `0x5a9a0` tabel di `0xc1318`, tulis `((len-3)/4+1)*3` B ke
  buffer stack `0x200`. Hasil **wajib tepat `0x100`**
  (`cmp r0,#0x100` `0x5ab90`, log "tmp_len(0x%x) is error"
  `0xc1590`) → encoded sah praktis 344 char berpadding `==`.
  Karakter invalid dipetakan tabel tanpa penolakan eksplisit,
  tapi hasil akhir tetap harus lolos OAEP+memcmp di bawah.
- RSA: kunci tertanam di `0xc13dc`: modulus `0x100` B disalin
  `0x5ab2c–0x5ab4e`, eksponen 3 B di `+0x100`
  (`0x5ab52–0x5ab6c`) = **RSA-2048**. `rsa_oaep_decrypt`
  `0x1d9fc` (hash-type argumen 3, out cap `0x100` di
  `0x1da06–0x1da0e`, exptmod `0x71bd8`, OAEP decode
  `0x1d87c`), pembungkus `0x5ab24`. Plaintext disalin ke
  buffer stack `0x400` (`0x5abf0–0x5abfc`), lalu
  `memcmp(plain, "mt"+hex32, 0x22)` `0x5ad40–0x5ad52`.
  **Out_len tidak dicek == 0x22**: plaintext lebih panjang
  dengan prefix benar lolos (desain), lebih pendek gagal
  karena sisa buffer nol vs hex nonzero. Tulis nol di
  `buf+out_len*4` (`0x5ad4a`) maksimum `buf+0x400` = 4 B
  terakhir frame `0x434`, bukan overflow selama OAEP
  menghormati cap `0x100`-nya sendiri.
- Pemanggil kedua `0x5ab24`: `0x5b098` (Dev_ctrl, string
  `0xc1b50`) — jalur auth storage yang sama, bukan host.
  `oem tran_unlock` SHA1-5B dan `signature` stub tetap mati
  locked (brutal11 §7), tidak disentuh putaran ini.

**Vonis: MATI dari host.** Host locked hanya bisa *memicu*
auth (plus skip tombol); token, kunci, dan chipid semuanya
storage/efuse. Celah parser base64/OAEP adalah storage-taint
kelas seclib brutal11 — relevan hanya sesudah tulis storage,
yang tidak ada.

## 4. Env para parser — storage-taint, host tulis literal saja

Format persis (init `0x54cf0`, flush `0x54c70`, get core
`0x54c04`, set core `0x54f1c`, wrapper `get_env` `0x54ee4` /
`set_env` `0x550fc` tail ke core):

- Dua area `0x4000` B: area0 `para+0x20000`, area1 (sysenv
  read-only) `para+0x24000` (baca `0x54d3a`/`0x54e36`,
  partition_read situs `0x54d58`). Entri di `buf+8`:
  `name=value\0` berurutan, diakhiri `\0\0`.
- Sig `ENV_v1` (`0xbe6dc`) di `buf+0` **dan** `buf+0x3ff4`
  (salin 7 B `0x54c74–0x54c92`, nol di `+6`/`+0x3ffa`),
  checksum **aditif byte** atas `buf+8..0x3ff3` disimpan u32
  di `buf+0x3ffc` (loop `0x54c9c–0x54cac`, simpan `0x54cc4`;
  verifikasi init `0x54da8–0x54dcc`). Sig/checksum salah →
  area ditandai invalid, buffer di-nolkan (`0x54e00–0x54e0c`),
  **bukan** ditulis ulang default di init ini — koreksi kecil
  atas brutal11 §6 ("menulis env default bila invalid" tidak
  terbukti di `0x54cf0`; yang menulis adalah set_env/flush).
  Flush menulis penuh `0x4000` ke `para+0x20000`
  (partition_write situs `0x54cd0`).
- Get: scan entri terbatas `0x4000` (`cmp r4,#0x4000`
  `0x54c1a`), cocok nama sampai `=` (`0x54c3e–0x54c56`),
  return pointer nilai di buffer RAM. Set: tolak area≠0
  ("Can not write read-only sysenv area" `0xbe7c0`, situs
  `0x55092`), cek ruang `len(name)+len(value)+3` vs sisa
  sampai `buf+0x3fec` (`0x54f54–0x54f72`, overflow →
  "environment overflow" `0xbe82c`), hapus entri lama dengan
  geser (`0x54fd0–0x55066`), tulis `name=value\0\0`, flush.
  Tidak ada sanitasi `=`/newline di nama/nilai — tapi semua
  pemanggil set_env memakai literal: `scp`, `scp_ap_uart`,
  `usb2jtag`, `off-mode-charge`, `unlock_erase`,
  `md1_ccb_cap_gear`, `hibboot`, `resume`, `logo-offset*`
  (13 situs BL ke `0x550fc`, terenumerasi). Nilai host-locked
  hanya `0`/`1`/`start`/`pass`/`fail` dari handler.
- Konsumen get_env (20 situs): `scp`/`scpctl`/`scp_ap_uart`
  (`0x1e21c/0x1e320/0x1e3dc`), `usb2jtag` (`0x1fb7c`),
  `off-mode-charge` (`0x1fcb8`), `md1_ccb_cap_gear`
  (`0x20b98`), `hibboot`/`resume` (mt_boot `0x27712–0x278f4`),
  `MTK_DEVICE_ID` (`0x28764`), `logo-offset*` (`0x39f2c`).

**Vonis: parser MATI dari host; HIDUP storage-taint lemah.**
Checksum aditif + sig tetap = env bisa ditempa siapa pun yang
sudah bisa menulis `para`, dan nilai `resume` mengalir ke
cmdline kernel (§7). Dari locked, `para` hanya bisa *dibaca*
(`oem dump para`) dan ditulis sepotong lewat set_env literal
di atas — tidak ada jalan host membentuk entri bebas.

## 5. FDT parser — storage/DT-taint, di luar host

Sumber blob, semuanya bukan host: (a) `lk_main_dtb` tertanam
di image LK sendiri (`0x106b70`, totalsize `0x2ebbf` — DT
driver LK, string "lk driver fdt is NULL" `0x83854` situs
`0x688`); (b) DTB kernel dari boot image; (c) `dtbo`/`dtbo_a`
partisi (`0x2c65c` load_dtbo_buffer_by_name, retry slot
sebelah `0x2c914` "Retry load_dtbo_from_backup" `0xaf9a0`);
(d) `dconfig-dt` di `boot_para` (`0x2bdd4`, string `0xaf504`
situs `0x2be12`). `flash:`/`boot` host yang bisa mengumpan
blob bebas mati locked (brutal11 §7); `oem dump dtbo` baca saja.

- dtbo table `parse_dtbo_tbl` `0x2c41c`: magic dt_table_header
  dicek (`0xaf874` situs `0x2c584`), `dt_entry_cnt` out-of-bound
  ditolak (`0xaf8a4` situs `0x2c5b8`), index ≥ num_of_dtbo
  dipaksa 0 (`0x2c4fe–0x2c514`). Load `0x2c65c`: cert-chain
  `0x6d9c4` + hash `0x6dc54` + version `0x6e910` (callee list
  terverifikasi), total_len dicap (brutal3 §6.3: cmp
  `0x8000000` `0x2c804`), baru overlay.
- dconfig `0x2bdd4`: cert verify dulu ("dconfig image cert
  verify failed" `0xaf510` situs `0x2bf9e`, hash
  `0x6dc54` situs `0x2bfdc`), ukuran DT < `0x20000`
  (`cmp r3,#0x20000; bhs` `0x2bea8`), FDT magic dicek
  (`0xaf590` situs `0x2bfaa`), merged ≤ DTB_MAX_SIZE
  (`0xaf634` situs `0x2c028`), lalu `ufdt_install_blob`
  `0x3c66c` + `ufdt_apply_overlay` `0x3c728` + `fdt_pack`
  (libfdt `0x3870c/0x388f0`).
- Merge umum `0x2c0ec`: `fdt_open_into` → ufdt install →
  apply overlay → pack, semua error path berstring
  (`0xaf6d4/0xaf6ec/0xaf70c/0xaf72c`, situs
  `0x2c1ae–0x2c1f2`); totalsize overlay dicek
  (`0xaf780` situs `0x2c378`). ufdt internal
  `0x3b168–0x3ca54` (node pool, fixup, fragment) dan libfdt
  `0x372dc–0x38xxx` tidak diaudit baris-per-baris — kelas
  parser DT standar, inputnya blob terverifikasi cert.
- Konsumen FDT di jalur host hanya baca properti tetap:
  `mediatek,scp` status/sram (`0x1e0b4/0x1e154`), radio_md_cfg
  (`0x50374`), reserved-memory SSPM (§6). Host tidak bisa
  mengubah DT lewat command locked mana pun.

**Vonis: MATI dari host; storage-taint di belakang cert.**
Satu-satunya DT tanpa cert adalah `lk_main_dtb` tertanam —
itu bagian image LK yang sudah digerbang cert LK sendiri
sebelum LK jalan, bukan permukaan baru.

## 6. Modem/CCCI + SCP/SSPM/GZ (+DPM/SPMFW/TEE)

Jalur boot `load_images` `0x2a080` (pointer GOT `0x1058dc`,
bukan BL — sebabnya closure brutal7–11 tidak melihatnya):
urutan terverifikasi dari situs BL di `0x2a080–0x2a232` =
SPMFW `0x5a0bc` (`0x2a0e6`) → SCP `0x1e418` (`0x2a118`) →
modem `0x34ee4` (`0x2a166`, bersyarat mode) → DPM `0x1ee70`
(`0x2a1b2`), diselingi flag SCP/UART/JTAG dari env dan
`0x1e834` (tulis register `0x1072xxxx`, bukan loader).
Di fastboot, modem tetap dimuat sekali oleh `fastboot_init`
→ `0x28cdc` ("load modem image in fastboot mode to get radio
version" `0xade64`) → tail `0x34ee4` → `load_modem_image`
`0x51868` (pointer `0x105a10`), hanya untuk
`version-baseband` (`0x51524` salin versi ke buffer getvar,
`N/A` bila gagal `0x28d0a`). Jadi parser modem **jalan
otomatis sebelum thread fastboot melayani** — bagian rantai
LK-tercapai brutal6, bukan permukaan command.

- **Modem/CCCI** `0x51868` (299 fungsi): FDT `support_detect`
  (`0x518b4`), v2.0/v1.0 (`0xbd00c`/`0xbd02c`), share-memory
  dari FDT (`share_memory_size` `0x5196c`, `ap_md_nc_smem`
  `0x51980`), header table `hdr_count`/`hdr_tbl_inf`
  (`0x51998–0x519c0`, entri `0x18` B), SMC
  `set_hw_locked_in_atf` (`0x51a06–0x51a2c`). Sub-image
  `0x50fbc`: header `0x200` B, magic `0x58881688`
  (`0x50fe4–0x51004`), nama di `+8` strcmp nama yang diminta
  (`0x51006`), ukuran `+4` wajib ≤ cap pemanggil
  (`cmp r3,r2; bhi` `0x51078–0x51080`), align `+0x44`,
  offset data `+0x34`; cert-chain `0x50d14` (policy
  `img_auth_required`, situs `0x50d4a–0x50d98`, verify
  `0x6d9c4`) sebelum baca data, hash `0x50e4c`
  (`md1rom`/`md3rom` + SBC LTE/C2K, `0x50e76–0x50eec`)
  sesudahnya; baca mentah partisi `0x50b84`
  (partition_read situs `0x50baa`, cache sync `0x50bb6`).
  Check-header modem `0x515a8` (ukuran vs chk_hdr
  `0x517f0`, DSP bypass `0x51678`). Semua input partisi
  `md1img` dkk + FDT; host hanya membaca hasilnya lewat
  getvar/dump `vendor_bootmd1img`.
- **SCP** `0x1e418` (213): status dari FDT `mediatek,scp` +
  env `scp` (`0x1e21c`), partisi `scp` (`0xa74b4` situs
  `0x1e490`, nama slot dibangun strlen/strncpy
  `0x1e4a2–0x1e4c0`), reserved `SCP-reserved` (`0x1e430`),
  image `tinysys-scp-RV55_A`/`_dram` (`0x1e558`/`0x1e580`),
  ukuran dicap `0x100000` (`cmp r8,#0x100000` `0x1e5b0`),
  loader generik `0x1df78` → partisi `0x3a54` + cert
  `0x6d9c4` (`0x1dfc2`) + version `0x6e910` + hash `0x6dc54`
  (`0x1dfee`). Env host `scp=0/1` hanya menyalakan/mematikan
  pemuatan boot berikutnya.
- **DPM** `0x1ee70` (186) dan **SPMFW** `0x5a0bc` (268):
  pola sama — partisi `dpm` (`0xa7b94` situs `0x1eed0`) /
  `spmfw` (`0xc0e50` situs `0x5a0c2`), reserved-memory FDT,
  loader `0x1ecf8`/`0x3a54`, cert+version+hash
  (`0x5a16e/0x5a18c/0x5a1c6`), SPMFW diakhiri SMC
  (`0x5a208–0x5a232`). Loader generik `0x3a54`: header
  `0x200`, magic `0x58881688` (`0x3afc–0x3b08`), ukuran `+4`
  dicek terhadap ukuran partisi 64-bit (`0x3b0a–0x3b28`,
  `blo` tolak), nama `+8` strncmp `0x20` (`0x3b2a–0x3b38`),
  cert2 magic `0x58891689` di `+0x30` (`0x3b3a–0x3b46`).
- **SSPM**: tidak ada loader image. Satu-satunya fungsi
  `0x1f090`: cari `/reserved-memory/reserve-memory-sspm_share`
  di FDT (`0xa7c78` situs `0x1f090`), set `status=okay`
  (`0x1f0aa–0x1f0cc`), baca `debug-only`. Sisanya string
  bootreason/dump. **GZ/TEE**: nol string loader, nol xref
  nama partisi selain tabel partisi (`gz` `0xb1f90`, `tee`
  `0xb1f50`) dan dump-allowlist brutal11. Pemuatan
  SSPM/GZ/TEE terjadi di luar LK (preloader/ATF) — konsisten
  brutal6 S2 (sspm digerbang sebelum LK).

**Vonis: semua MATI dari host; storage-taint di belakang
cert-chain+hash+version.** Pengecualian yang perlu dicatat:
modem parser jalan di fastboot_init, jadi image modem korup/
crafted di storage bisa menggagalkan LK mencapai thread
fastboot (DoS rantai, bukan celah host) — dan `oem dump`
memberi host baca `scp`/`sspm`/`gz`/`spmfw`/`vendor_bootmd1img`
untuk diagnosis persis itu.

## 7. Hibboot / DFD / thermal (+kedump, charger)

- **Hibboot** (mt_boot, situs `0x2770a–0x27942`): get_env
  `hibboot` → atoi (`0x27722`), gerbang boot-mode
  (`cmp r3,#9/#7/#2/#4` `0x2772a–0x2773c`); get_env `resume`,
  bila ada dan hibboot aktif, nilai resume ditempel ke
  cmdline kernel ` resume=%s` snprintf cap `0xc8`
  (`0x278f2–0x2790c`); sesudahnya env `hibboot=0` ditulis
  ulang (`0x2780a–0x27816`, gagal → log `0xad3ec`). Tidak ada
  parser image hibernasi di LK — resume adalah urusan kernel;
  LK hanya meneruskan string env. **Storage-taint cmdline**
  (env tempaan §4 → cmdline), **MATI dari host** (nama env ini
  tidak bisa diset command locked).
- **DFD** `0x48034` (156, pemanggil mt_boot `0x27afa` log
  "[DFD] dfd_mcu_init_v1 failed" `0xad35c`): properti FDT
  `mediatek,dfd_cache`/`dfd,base_addr`/`rg_dfd_timeout`
  (`0x4820e–0x4876e`), malloc drv, set base addr MMIO.
  GPU DFD `0x18a10/0x18ae4` (MTCMOS), trigger status
  `0x2148`. Input = FDT tertanam + register HW; tidak ada
  parser blob host/storage selain FDT §5. Kedump/expdb
  `0x2d824` (161): baca header ELF-ish dari expdb
  (`0x2dc14–0x2dc80` magic/phnum/phoff dicek), CRC
  ram_console/pstore (`0x2db26`/`0x2da82`), partisi expdb
  ukuran dicek (`0x2d78e`). Storage-taint kelas log-dump;
  host locked hanya bisa menimpa header LK_LOG_STORE lewat
  `oem printk-ratelimit` (brutal11) dan membaca expdb via dump.
- **Thermal**: tidak ada parser thermal di LK. Hanya
  bootreason string `SPM_Thermal_reboot`/`Thermal_reboot`
  (`0xac5d4`/`0xac624`, situs `0x2631e`/`0x26332` di tabel
  bootreason `0x261c0`) dan charger/battery: threshold suhu
  dari FDT (`temp_t0..t4_threshold` `0x56ac8`), over-temp
  log (`0x5757a`), KPOC (`0x57930`). Input sensor/PMIC/FDT,
  bukan host/storage blob. **MATI sebagai permukaan.**

## 8. Tabel kandidat final (taint × vonis)

| # | Kandidat | Taint | Vonis locked | Bukti kunci |
|---|---|---|---|---|
| 1 | Bulk USB actual-length/QMU | host | MATI (kode); sisa HW | chunk `0x4000` `0x28ec8`, cap `0xfc00` `0x5297e`, keluar saat aktual≠minta `0x28eb6` |
| 2 | EP0 setup class/vendor | host | MATI | `tst #0x60` `0x534bc` tak ke gadget; standar ≤`0xa` `0x535b2` |
| 3 | Descriptor VID:PID | host baca | HIDUP diagnosis | struct `0xdcbec` = `0e8d:201c` |
| 4 | Auth token base64/OAEP | storage proinfo | MATI dari host | len `1..0x1fc` `0x5acf4`, hasil wajib `0x100` `0x5ab90`, RSA-2048 `0xc13dc`, memcmp `0x22` `0x5ad4a` |
| 5 | `oem key` → auth | host | MATI (tak dikonsumsi) | closure auth 145 tanpa pembaca buffer key |
| 6 | Env para entri bebas | storage para | MATI dari host; tempaan bila para tertulis | sig+checksum aditif `0x54c70`, set literal saja, area1 read-only `0x55092` |
| 7 | FDT/dtbo/dconfig overlay | storage+cert | MATI dari host | cert `0x2bf9e`, cap `0x20000` `0x2bea8`, ufdt `0x3c728` |
| 8 | Modem sub-image/CCCI | storage+cert | MATI; jalan di fastboot_init (DoS rantai bila korup) | magic+cap `0x50fe4/0x51078`, cert `0x50d14`, hash `0x50e4c` |
| 9 | SCP/DPM/SPMFW image | storage+cert | MATI | loader `0x3a54` magic/ukuran/nama, cert `0x6d9c4`+hash `0x6dc54` |
| 10 | SSPM/GZ/TEE loader di LK | — | TIDAK ADA | SSPM hanya FDT `0x1f090`; GZ/TEE nol loader/xref |
| 11 | Hibboot/resume cmdline | storage env | MATI dari host | ` resume=%s` cap `0xc8` `0x278f2`, env tak bisa diset host |
| 12 | DFD/kedump expdb | FDT/HW/storage log | MATI dari host | FDT props `0x48034`, CRC/header `0x2d824` |
| 13 | Thermal/charger | sensor/FDT | MATI | bootreason `0x261c0`, threshold FDT `0x56ac8` |

## 9. Pengecualian eksplisit (1% + luar cakupan)

(a) Angka closure bergantung metode batas fungsi §1:
tail-call tanpa target BL/pointer (core set_env `0x54f1c`,
beberapa helper mt_boot) melebur ke batas sebelumnya, callback
pointer memecah fungsi; 358/1.245/2.242 adalah enumerasi
terbaik offline, bukan ground truth compiler. Indirect call
di luar 20 situs host (vtable storage/PMIC/display) tidak
di-resolve targetnya satu-satu. (b) Internal libfdt/ufdt
(`0x372dc–0x3ca54`), OAEP decode (`0x1d87c`), exptmod
(`0x71bd8`), dan QMU GPD programming (`0x53d48`) dinilai dari
gerbang masuk/keluarnya, bukan baris-per-baris. (c) Perilaku
HW USB (DMA QMU, FS/HS), nilai runtime sec_usbdl/SBC/lock,
isi GPT/para/proinfo/dtbo/modem unit brick, dan build/slot
LK lain tidak diketahui — vonis di atas untuk binary acuan
ini. (d) Parser pasca-gerbang lain (AVB penuh, boot image,
recovery) tetap di luar closure host oleh dispatcher, tidak
dibedah ulang. (e) Tidak ada eksekusi/flash/sentuh HP/PoC
dalam putaran ini.

**Vonis akhir brutal13: lubang peta LK brutal12 tertutup —
closure host 358/2.242 fungsi terenumerasi, leaf USB dan
kripto auth terbukti tertutup untuk input host bebas, env/FDT/
modem/SCP/DPM/SPMFW/hibboot/DFD/thermal semuanya storage/DT/
sensor-taint di belakang cert atau di luar LK (SSPM/GZ/TEE),
dan tidak ada kandidat host baru. Sisa hidup ledger tidak
berubah: dua primitif bersyarat preloader/DA1, jalur sah
LK→set_active/recovery, dan bukti tahap gagal Phoenix sebagai
penentu termurah.**
