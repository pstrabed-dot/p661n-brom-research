# Brutal11 — Audit command fastboot LK locked P661N, satu-satu dari binary (29 Des 2026)

Audit offline saja. Tidak eksekusi, tidak sentuh HP, tidak flash/kirim
apa pun. Unit anonim. Acuan dibaca: `brutal6-lk.md`,
`brutal9-lk-recovery-oracle.md`, ditambah `brutal3-parser-lk.md`
sebagai pembanding — semua vonis di bawah diverifikasi ulang dari
binary sesi ini, dan koreksi atas ketiganya ditandai **[KOREKSI]**.

## Bahan + metode

- LK `lk_b_135_88ez.img`, 2.097.152 B,
  sha256 `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a`
  (dihitung ulang, cocok). Header `0x0`: magic `0x58881688`,
  payload `0x1058b4` di file `0x200`, load `0x48200000`.
  **Semua offset = offset file**; VA = `0x48200000 + offset - 0x200`.
  Thumb-2, tidak terenkripsi.
- Metode: decode semua situs registrasi di `fastboot_init` `0x2957c`
  (r0=prefix, r1=handler via GOT basis file `0x10536c`, r2, r3);
  scan encoding BL Thumb di seluruh payload untuk caller
  `fastboot_register` `0x28d44` / `publish` `0x28d80` / `set_env`
  `0x550fc` / `partition_write` `0x55f90` / `partition_erase`
  `0x560dc`; disassembly tiap handler + helper 1–2 lapis sampai
  leaf storage/RTC/env teridentifikasi.
- Hasil scan: **tepat 31 situs BL ke `0x28d44`, semuanya di
  `0x2962c–0x29bdc` (init)**; tidak ada pointer GOT/relokasi ke
  `0x28d44`/`0x28d80` di file. String `upload`, `fetch:`,
  `create-logical`, `delete-logical`, `resize-logical`, `snapshot`,
  `gsi`: 0 hasil. Jadi tidak ada command terdaftar tersembunyi di
  luar 31 ini (batas: registrasi tidak langsung lewat pointer yang
  dibangun runtime tidak bisa disingkirkan 100%, lihat §9).

## Vonis ringkas

Locked **bukan** permukaan baca-saja. Dari 31 command: **8 mati**
(need-unlock), **23 lolos dispatcher** (1 di antaranya,
`oem off-mode-charge`, mati bersyarat gerbang security). Dari 23
itu hanya **6 murni baca** (`getvar:`, `oem dump`,
`oem dump_pllk_log`, `oem lks`, `flashing get_unlock_ability`,
`oem get_socid`). Sisanya menulis RAM, env `para`, `expdb`,
`misc`, RTC, atau reboot/boot — termasuk beberapa yang selama ini
dianggap "flag ringan": `oem printk-ratelimit` menulis `expdb`
**[KOREKSI]**, `oem scp_status`/`scp_log_thru_ap_uart`/`usb2jtag`
menulis env persisten di `para` **[KOREKSI]**, dan `oem usb2jtag`
**tanpa argumen pun reboot** **[KOREKSI]**. Tulis partisi bebas,
erase bebas, dan boot image dari RAM tetap mati locked.

## 1. Dispatcher — gerbang persis

- Registrasi `0x28d44`: entry `0x18` B (`+0` next, `+4` prefix,
  `+8` strlen prefix, `+0xc` r2, `+0x10` r3, `+0x14` handler),
  **prepend** ke list (`0x28d70–0x28d74`) → urutan cek = kebalikan
  urutan registrasi. Ini yang menyelamatkan `reboot-bootloader`
  dari tertelan prefix `reboot`, dan `oem dump_pllk_log` dari
  `oem dump`.
- Thread `0x291ac`: tunggu event USB `0xea60` (`0x291e4`), baca
  command maks `0x40` B (`usb_read` `0x29226`), NUL-kan
  (`0x29234`), cocokkan **prefix** sepanjang entry (`strncmp`
  `0x37108` di `0x29260`), handler dipanggil `0x292c8` dengan
  `r0 = cmd + prefix_len`, `r1 = download_base`,
  `r2 = download_size`. **Akibat: sisa sesudah prefix adalah
  argumen, dan handler yang tidak memeriksa argumen menerima
  suffix apa pun** (`continueXYZ`, `oem lksXYZ`,
  `flashing unlockXYZ` semua jalan; §8).
- Gerbang r3 (need-unlock): r3=1 → `is_unlocked` `0x70acc`
  (state seccfg `== 3` via `0x23618`) di `0x292b0`; locked →
  handler dilewati, FAIL `not allowed in locked state`
  (string `0xadfec`, xref `0x29320`).
- Gerbang r2 (support-on-security): hanya dua command r2=0
  (`signature`, `oem off-mode-charge`). Logika `0x292a2–0x292f8`:
  bila `sec_usbdl_enabled` `0x6d1a4` nonzero **atau** (sec_usbdl
  nol tapi cek SBC `0x6d72c(1)` nonzero) → r2=0 diblokir FAIL
  `not support on security` (`0xadfd4`, xref `0x2930c`). Kedua
  fungsi return 1 untuk tipe konfigurasi `0x11`
  (`0x6d1ae`, `0x6d734`); nilai runtime unit tidak terbukti dari
  LK saja, dugaan kuat `0x11` dari konteks ledger. Vonis
  off-mode-charge bersyarat titik ini.
- State fastboot global: 1 = melayani, handler yang tidak
  menyetel state akhir dibalas FAIL `unknown reason` (`0xae008`,
  `0x292e4`); state 3 = error USB, `usb_read/write` langsung
  gagal sampai reset. Unknown command → FAIL `unknown command`
  (`0xae034`, `0x29276`).
- `fastboot_init` `0x2957c`: download_base tetap `0x49100000`
  (dari stub `0x4224`), max-download `0x8000000` (128 MiB)
  disimpan `0x2958c–0x295be`, 31 registrasi, thread stack
  `0x2000` prioritas `0x10` (`0x29c4c–0x29c68`).

## 2. Tabel 31 command — vonis baca/tulis locked

Kelas: **R** baca murni · **W-RAM** tulis RAM/flag sesi ·
**W-P** tulis persisten · **BOOT** reset/boot · **MATI** locked.
"Argumen persis" = bentuk yang diterima handler, bukan bentuk
klien fastboot standar.

| # | Prefix (string@file) | Handler | r2/r3 | Locked | Kelas | Argumen persis |
|---|---|---:|---|---|---|---|
| 1 | `getvar:` `0xae128` | `0x2aac0` | 1/0 | jalan | R | nama var persis / `all` |
| 2 | `signature` `0xae274` | `0x31a20` | 0/1 | **mati** | — | stub FAIL saja |
| 3 | `flash:` `0xae280` | `0x33124` | 1/1 | **mati** | — | — |
| 4 | `erase:` `0xae288` | `0x32d34` | 1/1 | **mati** | — | — |
| 5 | `oem dump` `0xae290` | `0x32790` | 1/0 | jalan | R | `+1 char` + nama partisi persis |
| 6 | `oem printk-ratelimit` `0xae29c` | `0x2a5c8` | 1/0 | jalan | **W-P expdb** | ` on` / ` off` (prefix) |
| 7 | `continue` `0xae2b4` | `0x2a4dc` | 1/0 | jalan | BOOT | suffix diabaikan |
| 8 | `reboot` `0xac690` | `0x2ab84` | 1/0 | jalan | BOOT | suffix diabaikan* |
| 9 | `reboot-bootloader` `0xae2c0` | `0x2abb4` | 1/0 | jalan | W-P RTC+BOOT | suffix diabaikan |
| 10 | `reboot-recovery` `0xae2d4` | `0x2a71c` | 1/0 | jalan | W-P RTC+BOOT | suffix diabaikan |
| 11 | `reboot-fastboot` `0xae2e4` | `0x2a758` | 1/0 | jalan | W-P misc+BOOT | suffix diabaikan |
| 12 | `download:` `0xae3b0` | `0x335b8` | 1/0 | jalan | W-RAM 128 MiB | hex, berhenti di non-hex |
| 13 | `oem p2u` `0xae3d0` | `0x2a680` | 1/0 | jalan | W-RAM | ` on` / ` off` (prefix) |
| 14 | `oem dump_pllk_log` `0xae3d8` | `0x2a54c` | 1/0 | jalan | R | suffix diabaikan |
| 15 | `oem off-mode-charge` `0xae3ec` | `0x2a7dc` | 0/0 | **bersyarat** | W-P para | ` 1` / ` 0` (prefix) |
| 16 | `oem key` `0xae400` | `0x338e8` | 1/0 | jalan | W-RAM | `+1 char` + tepat 32 char |
| 17 | `oem lks` `0xae408` | `0x33944` | 1/0 | jalan | R | suffix diabaikan |
| 18 | `boot` `0xac5cc` | `0x2abec` | 1/1 | **mati** | — | — |
| 19 | `oem tran_skip_confirm_key` `0xae410` | `0x33cfc` | 1/0 | jalan | W-RAM | suffix diabaikan |
| 20 | `flashing unlock` `0xae42c` | `0x339c4` | 1/0 | jalan, gerbang internal | W-P+erase bersyarat | suffix diabaikan |
| 21 | `flashing lock` `0xae43c` | `0x33b78` | 1/0 | jalan, gerbang internal | W-P+erase bersyarat | suffix diabaikan |
| 22 | `flashing get_unlock_ability` `0xae44c` | `0x33864` | 1/0 | jalan | R | suffix diabaikan |
| 23 | `oem get_socid` `0xae468` | `0x2a2c8` | 1/0 | jalan | R | suffix diabaikan |
| 24 | `oem scp_status` `0xae478` | `0x2a840` | 1/0 | jalan | R query / **W-P para** set | kosong=query, ` 1`/` 0`=set |
| 25 | `oem scp_log_thru_ap_uart` `0xae488` | `0x2a918` | 1/0 | jalan | R query / **W-P para** set | kosong=query, ` 1`/` 0`=set |
| 26 | `oem usb2jtag` `0xae4a4` | `0x2a9ec` | 1/0 | jalan | **W-P para + BOOT selalu** | kosong=query+reboot, ` 1`/` 0`=set+reboot |
| 27 | `set_active:` `0xae4b4` | `0x2afe0` | 1/0 | jalan | **W-P misc bootctrl** | tepat `_a` / `_b` |
| 28 | `oem ultraflash:` `0xae4c0` | `0x33190` | 1/1 | **mati** | — | — |
| 29 | `oem ultraflash_en` `0xae4d0` | `0x332a8` | 1/1 | **mati** | — | — |
| 30 | `ultraflash:` `0xae4c4` | `0x33190` | 1/1 | **mati** | — | suffix dari string #28 |
| 31 | `oem tran_unlock` `0xae4e4` | `0x32728` | 1/1 | **mati** | — | — |

\* `rebootXYZ` masuk handler reboot; `reboot-bootloader` dsb.
menang karena prepend (§1). Situs registrasi berurutan:
`0x2962c, 0x29880, 0x29894, 0x298a8, 0x298bc, 0x298d0, 0x298e4,
0x298f8, 0x2990c, 0x29920, 0x29934, 0x29a4e, 0x29a76, 0x29a8a,
0x29a9e, 0x29ab2, 0x29ac6, 0x29ada, 0x29aee, 0x29b02, 0x29b16,
0x29b2a, 0x29b3e, 0x29b52, 0x29b66, 0x29b7a, 0x29b8e, 0x29ba4,
0x29bb8, 0x29bc8, 0x29bdc` (sesuai urutan tabel).

## 3. Baca murni (6) — bukti per command

### 3.1 `getvar:` handler `0x2aac0`
Argumen dibandingkan persis (`strcmp` `0x36fa0`): `all`
(string `0x873e8`, xref `0x2aac6`) → iterasi list publish, INFO
`%s: %s` (`0xaeb70`) per var, OKAY `Done!!` (`0xaeb68`);
nama persis → OKAY nilai; selain itu FAIL
`GetVar Variable Not found` (`0xaeb78`). Tidak ada handler
dinamis di sini: semua var **dipublish saat init** (snapshot,
bukan live) oleh `publish` `0x28d80` (30 situs BL, semua di
init + cabangnya) dan loop partisi `0x29388`.
Var statis terverifikasi dari situs publish: `version=0.5`
(`0xaaeb0`/`0xae130`), `version-preloader`, `version-bootloader`
= `p661n_h334-243228bb0-20241128143023-20250106152933`
(`0xaba30`), `version-baseband`, `current-slot`, `slot-count=2`,
`slot-successful:a/b`, `slot-unbootable:a/b`,
`slot-retry-count:a/b` (string `0xae1ec–0xae250`),
`is-userspace=no` (`0xae264`), `product=p661n_h334` (`0xae2fc`),
**`kernel=lk`** (`0xbca78`/`0x8ea74`, publish `0x29954`,
tak terdokumentasi), `secure`, `unlocked`, `warranty`
(`0xae31c`, publish cabang `0x29d02`), `off-mode-charge`
(`0xae3f0`, publish `0x29d1e`, nilai dari env), `serialno`,
`battery-voltage`, `battery-soc-ok`, `hw-revision`,
`erase-block-size`, `logical-block-size`, `variant`,
`max-download-size`. Loop `has-slot:` di init
(`0x29682–0x2973c`, maks 128 nama) dan loop `0x29388`
(maks 128 entri GPT) mempublish `has-slot:<base>`,
`partition-type:<nama>` (`0xae0e4`), `partition-size:<nama>`
(`0xae0f4`) untuk tiap partisi GPT — termasuk `misc` dan
partisi di luar allowlist dump. Nilai battery/slot/secure
adalah snapshot init; `max-download-size` bisa berubah oleh
ultraflash (mati locked, §7). Kelas **R**, keyakinan tinggi.

### 3.2 `oem dump` handler `0x32790` — allowlist persis
Argumen efektif `cmd + len + 1` (`adds r5,r0,#1` `0x3279a`):
bentuk sah `oem dump <part>` atau `oem dump:<part>`, pemisah
1 char apa pun. Allowlist 27 pointer di file `0xdd090`
(disalin `0x6c` B ke stack `0x327a2`, `strcmp` satu-satu
`0x327bc–0x327c8`), isi persis terdecode dari tabel pointer:

```
expdb, lk, preloader, tranfs, boot, para, tkv, persist,
tranfs(dup), tee, logo, nvram, dtbo, vbmeta, vbmeta_system,
vbmeta_vendor, metadata, nvdata, seccfg, proinfo, frp,
persist(dup), spmfw, scp, sspm, gz, vendor_bootmd1img
```
25 unik. **[KOREKSI brutal6 §1b]** `sspm` **ada** di allowlist;
yang tidak ada: `misc`, GPT/`partition`, `mcupm`, `vendor_boot`
(yang ada `vendor_bootmd1img`, partisi lain), `super`,
`userdata`, `system*`, `vendor`, `product`, `odmdtbo`.
Nama di luar daftar → FAIL `[tran]: paritition is not in
permission dump` (`0xb1a74`). Cocok → cek ada (`0x54be0`),
index (`0x542dc`), offset (`0x544e0`), region (`0x5445c`),
ukuran (`0x5453c`), malloc `0x1001` (`0x32826`), baca storage
raw `0x56180` per chunk `min(0x1000, sisa64)` (`0x32834–0x32890`),
kirim **raw tanpa header DATA** lewat `usb_write` `0x29174`
(`0x32862`), memset buffer, selesai OKAY (`0x328ba`). Error
baca di tengah → FAIL sesudah byte parsial terkirim (host wajib
tahu ukuran dari `partition-size:` dulu; brutal6 §4a tetap).
Resolusi slot di `0x542dc`: nama tanpa suffix `_a/_b` dicoba
sebagai `<nama><suffix slot aktif>` (suffix dari `0x4b340`,
format `%s%s` `0xad2e4`) di tabel GPT 128 entri, fallback nama
polos — jadi `dump lk` = `lk_<slot aktif>` bila ada. Tidak ada
cek unlock tambahan di handler. Kelas **R** (baca storage
sensitif: seccfg/frp/nvram/persist/metadata/tkv/tranfs),
keyakinan tinggi.

### 3.3 `oem dump_pllk_log` handler `0x2a54c`
Ambil pointer+ukuran log dari `0x4dee8`/`0x4df14`, kirim INFO
per chunk `0x14` B (`memcpy` `0x2a59c`, INFO `0x2a5a2`), OKAY
`0x2a5ae`, state fastboot disetel 0 lalu 1 (`0x2a57c/0x2a5b4`).
Baca RAM log saja. Kelas **R**.

### 3.4 `oem lks` handler `0x33944`
`0x6f2fc`: baca state via `0x23618`, `*out = (state != 3)`
(`0x6f30c–0x6f312`), return 0. Balasan INFO `lks = %d`
(`0xb2474`) + OKAY; jadi **lks=1 locked, lks=0 unlocked
(state 3)**; seccfg tak terbaca → state 4 (`0x23622`) → lks=1.
Tidak membaca partisi langsung di handler (state global dari
init). Kelas **R**, keyakinan tinggi.

### 3.5 `flashing get_unlock_ability` handler `0x33864`
`0x33624`: `frp` ada? (`0x54be0`), ukuran (`0x54bc0`), baca
4 B terakhir (`partition_read` `0x55e44` di `0x3366a`,
offset ukuran-4) = `unlock_allowed`. INFO
`unlock_ability = %d` (`0xb240c`) + OKAY. Catatan: frp tidak
ada → `*out=1`, return 0 (`0x3367c–0x3368a`) — ability terbaca
1, tapi gerbang auth unlock tetap (§6). Kelas **R**.

### 3.6 `oem get_socid` handler `0x2a2c8`
Salin 32 B socid dari struct global (`0x2a294`: sumber
`[global]+0x59dc`, memcpy `0x2a2aa`), hex-encode 2×16 B,
INFO `dump socid...`/`finish dump` (`0xae64c/0xae65c`) + OKAY.
Baca RAM/efuse-cache saja. Kelas **R**.

## 4. Tulis RAM / flag sesi (4)

- **`download:`** §5 terpisah.
- **`oem key`** `0x338e8`: argumen `+1`, strlen harus tepat
  `0x20` (`0x338f2`) selain itu FAIL `argument size is wrong`;
  salin `0x21` B ke buffer global + NUL di `[0x20]`
  (`0x33910–0x3391e`), log `key is '%s'...`, OKAY. **Konsumen
  buffer ini tidak ditemukan di handler `flashing unlock`** —
  auth `0x5ac1c` membaca token dari `proinfo` offset
  `0x220000` (len 4 B `0x5aa20`, isi `0x5aa64`, partition_read
  `0x55e44`), bukan dari key/download **[KOREKSI dugaan
  brutal3 §3.2]**. Kelas W-RAM; nilai unlock-nya belum terbukti.
- **`oem tran_skip_confirm_key`** `0x33cfc`: flag global=1
  (`0x33d10`), OKAY `set skip key OK` (`0xb2638`); sudah set →
  OKAY `already skip`. Flag dicek `flashing unlock/lock`
  (`0x339e8`, `0x33bf6`) melewati polling volume key. W-RAM,
  tapi membuka gerbang fisik unlock (§6).
- **`oem p2u`** `0x2a680`: argumen prefix ` on`/` off`
  (`0xae904/0xae944`, `strncmp` `0x37108`); set dua global RAM
  (`0x2a6d8/0x2a6de` on, `0x2a6f0/0x2a6f6` off) lalu panggil
  `0x4e32c` yang isinya **`bx lr` stub** — tidak ada tulis
  storage/cmdline persisten **[KOREKSI brutal3 "flag/cmdline"]**.
  Argumen lain → FAIL `unknown argument` + state dinolkan.
  Kelas W-RAM.

## 5. `download:` + buffer — parser persis

Wrapper `0x335b8`: jalur ultra hanya bila dua global
ultraflash sama-sama nonzero (`0x335c6/0x335d0` → `0x32fd0`+
parser ultra `0x3336c`); selain itu parser normal `0x31a70`;
return 0 → tail `0x330dc` (publish ulang max-download-size).
Ultraflash tidak bisa diaktifkan locked (§7), jadi locked
selalu jalur normal.
Parser `0x31a70`:
- Hex 64-bit manual (tbb `0x31a94`; digit `0x31bb8`, upper
  `0x31b9e`, lower `0x31ad0`), **berhenti di char non-hex
  pertama dan mengabaikan sisanya** (`download:10ZZ` = 0x10;
  tanpa digit = 0) **[baru]**.
- Cek baterai `0x31a58` → `0x1bf28(5)` harus `> 0xdab`
  (3499, ditafsirkan mV) selain itu FAIL
  `low power, need battery charging.` (`0xb11cc`).
- High dword dibuang (`movs r5,#0` `0x31afa`): ukuran efektif
  low32, trunkasi modulo 2^32 **sebelum** cek batas.
- Ukuran > max `0x8000000` → FAIL `data is too large`
  (`0xb11f0`, cmp `0x31b1c`). Balasan raw `DATA%08x`
  (`0xb1204`, kirim `0x28f40` di `0x31b3e`, bukan INFO).
- `download_size=0` dulu (`0x31b16`), timestamp global,
  `usb_read(download_base=0x49100000, size)` `0x31b70`;
  chunk USB maks `0x4000` (`0x28ec8`), request
  `{buf,len,cb}` ke stack USB `0x528e4`, panjang aktual dari
  request+4 dipercaya (`0x28eb4`) — kelas kepercayaan count HW,
  belum terbukti celah (brutal3 §4 tetap).
- Sukses persis size → `download_size=size` (`0x31b86`), OKAY.
  Size 0 sah: `DATA00000000` lalu OKAY, download_size=0.
  Gagal/kurang → FAIL `Read USB error` (`0xb1240`), state=3
  (`0x31c08`) mematikan USB fastboot sesi itu.
Konsumen buffer locked: **tidak ada yang mengeksekusi/menulis
storage** — `flash:`/`boot`/ultraflash mati (§7), auth unlock
tidak membaca buffer (§4). Kelas **W-RAM 128 MiB**
(`0x49100000–0x49900000`), keyakinan tinggi.

## 6. Tulis persisten + boot (inti koreksi)

Leaf persisten yang teridentifikasi (dipakai berulang di bawah):
- `set_env` `0x550fc` → core `0x54f1c` → flush `0x54c70`:
  checksum + `partition_write` `0x55f90` ke **`para` offset
  `0x20000`, len `0x4000`** (`0x54cc6–0x54cd0`, string `para`
  `0xb1f40`). `get_env` `0x54ee4` membaca env yang sama; init
  env `0x54cf0` **menulis env default ke para bila env
  invalid** — jadi query env pun berpotensi W-P sekali.
- `partition_write` `0x55f90` / `partition_read` `0x55e44` /
  `partition_erase` `0x560dc` (string `partition_write`
  `0xbf110` dst). Scan BL: erase hanya dipanggil dari
  `0x3369c` (unlock/lock erase) — tidak ada jalur erase lain.

Per command:
- **`oem printk-ratelimit`** `0x2a5c8`: ` on`→`0x4e330(1)`,
  ` off`→`0x4e330(0)`; `0x4e330` membalik bit (`clz>>5`) lalu
  `0x4e0dc(2, !input)` menulis struct `LK_LOG_STORE` `0x34` B
  ke **`expdb`** via partition_write (`0x4e18c`, string
  `expdb` `0xafc68`, field `DISA`/`ENAB` `0x4e1be/0x4e1d0`).
  **[KOREKSI: bukan flag cmdline; ini tulis expdb yang bisa
  menimpa header log store — jangan dipakai sebelum dump
  expdb.]** Argumen lain → FAIL `unknown argument`.
- **`oem scp_status`** `0x2a840`: kosong → query
  `0x1e21c` (FDT `mediatek,scp` status + env `scp`), INFO
  `Current SCP setting:%s`, OKAY, tanpa reboot. ` 1`/` 0`
  (prefix `0xaea08`/`0xbae48`) → setter `0x1e2c8`:
  `set_env("scp", "1"/"0")` (`0x1e2ea`, nama `0xa74b4`) =
  **W-P para**, INFO `Turn on/off SCP` + `Plz reboot...`,
  OKAY. **[KOREKSI argumen: `1/0`, bukan on/off.]**
- **`oem scp_log_thru_ap_uart`** `0x2a918`: pola sama; query
  `0x1e3dc`, set `0x1e7dc` → `set_env("scp_ap_uart",...)`
  (`0x1e7fe`, nama `0xa75dc`) **W-P para**, minta reboot.
- **`oem usb2jtag`** `0x2a9ec`: query `0x1fb7c`
  (`get_env("usb2jtag")` `0xae4a8`), set `0x1fbb0`
  (`set_env("usb2jtag",...)` `0x1fbf6`) **W-P para**; semua
  jalur (query/set/gagal-argument yang lolos prefix) jatuh ke
  INFO `Done!!` + OKAY + **`arch_reset(1)` `0x5bd5c` di
  `0x2aa54`** — query pun reboot **[KOREKSI]**. Apakah JTAG
  fisik terbuka sesudah reboot tidak terbukti offline.
- **`oem off-mode-charge`** `0x2a7dc`: ` 1`/` 0` → helper
  `0x2a788` update var getvar + tail `0x1fc48`:
  `set_env("off-mode-charge","%d")` (`0x1fc74`, nama
  `0xae3f0`) **W-P para**. Tapi r2=0: mati bila gerbang
  security aktif (§1) — vonis **bersyarat nilai sec_usbdl/SBC**,
  dugaan mati di unit ini.
- **`set_active:`** `0x2afe0`: argumen `strcmp` persis `_b`
  (`0xaf9d4`, xref `0x2affc`) / `_a` (`0xaf488`, `0x2b01e`)
  → setter `0x4b490`; lain → FAIL
  `command parameter is not allowed!` (`0xaefe4`). Jadi bentuk
  raw `set_active:_b`; `fastboot set_active b` gagal.
  Setter: index slot `0x4b2e4`, baca bootctrl `0x4b110(buf,0)`,
  set suffix + magic `ABCB` `0x42414243` (`0x4b4fc`), byte
  prioritas slot target `0x7f` (`0x4b50a`), retry slot lain
  di-cap nibble `0xe` (`0x4b514–0x4b522`), CRC `0x5c82c`,
  tulis `0x4b110(buf,1)` → `partition_write("misc",
  offset 0x800, len 0x20)` (`0x4b200–0x4b210`, CRC di +0x1c).
  Magic bootctrl invalid saat baca → default disintesis di RAM
  (`0x4b164–0x4b1c2`, kedua slot prioritas 0x7f) lalu ditulis
  — set_active di misc korup menimpa bootctrl dengan default
  + target. Kelas **W-P misc**, keyakinan tinggi. Risiko
  rantai slot tujuan: brutal6 §4c tetap berlaku.
- **`reboot`** `0x2ab84`: OKAY, jeda `0x320` ms, tail
  `0x5be6c` PMIC/WDT full reset. Tanpa tulis storage/RTC.
- **`reboot-bootloader`** `0x2abb4`: OKAY, jeda, RTC
  `0x1d410(1)` (bit fastboot, brutal5: bit13), `arch_reset(1)`
  `0x5bd5c`. **W-P RTC + BOOT**.
- **`reboot-recovery`** `0x2a71c`: global RTC-porting nol →
  FAIL `Not support this function (need RTC porting)`
  (`0xae9b4`); selain itu RTC `0x1d4d0(1)` (`0x2a728`), OKAY,
  `arch_reset(1)`. **[KOREKSI brutal3: RTC, bukan tulis misc
  BCB.]** W-P RTC + BOOT.
- **`reboot-fastboot`** `0x2a758`: `0x236a0` menulis BCB
  `boot-fastboot` (`0xab0e4`) ke `misc`
  (partition_write `0x23720`), gagal → FAIL
  `recovery_set_fastboot_cmd failed` (`0xae9e4`); sukses OKAY
  + `arch_reset(1)`. **W-P misc + BOOT**.
- **`continue`** `0x2a4dc`: state=0 (`0x2a4ee`); jalur normal
  OKAY + cleanup + boot linux `0x28438` (AVB menentukan);
  jalur lain INFO `phone will continue boot up after 5s...`
  (`0xae8dc`), jeda 5000 ms, boot juga. BOOT, tanpa tulis
  storage langsung.
- **`flashing unlock`** `0x339c4`: layar konfirmasi `0x33764`,
  polling volume key kecuali flag skip (`0x339e8–0x33a04`);
  INFO start; `unlock_allowed` frp (§3.5) nol → FAIL;
  auth `0x5ac1c` (token proinfo §4, verifikasi kunci publik
  tertanam `0x5ab24`, plaintext `mt`+hex32 socid `0x5aca0`)
  gagal → FAIL `Unlock auth failed!` (`0xb252c`); sukses →
  INFO, **erase `0x3369c`** (`set_env unlock_erase=start`
  para, erase `userdata`/`metadata`/`md_udc`/`cache` bila ada
  via `0x560dc`, `set_env unlock_erase=pass`), set state
  seccfg=3 via `0x6f358(0)`→`0x23634`, OKAY. Destruktif
  bersyarat frp+auth; skip-key hanya menghapus konfirmasi
  fisik, bukan auth.
- **`flashing lock`** `0x33b78`: cek state `0x6f318`
  (`*out=(state==1)`), layar `0x337f0`, key/skip, stub
  `0x6d888` selalu 0 (`0x33c2c`); set state via
  `0x6f358(1)` (state1→2, selain itu→4, `0x6f370–0x6f3e4`)
  menulis seccfg; erase `0x3369c` pada cabang state tertentu
  (`0x33c78–0x33cbc`). Dari locked pun bisa mengubah state
  seccfg dan berpotensi erase — **jangan dianggap no-op**.

## 7. Mati locked (8) — bukti

Semua r3=1, diblokir dispatcher `0x292b0` sebelum handler:
`signature` `0x31a20` (handler pun hanya FAIL
`Signature command not supported` `0xb11ac`, dobel mati r2=0),
`flash:` `0x33124`, `erase:` `0x32d34`, `boot` `0x2abec`
(parser boot image dari download buffer, gerbangnya murni
need-unlock), `oem ultraflash:`/`ultraflash:` `0x33190`,
`oem ultraflash_en` `0x332a8`, `oem tran_unlock` `0x32728`
(SHA1 argumen, 5 B pertama hex vs hardcoded `aaeafe6dab`
`0xb18dc` cmp `0x32746`, set allow_fastboot — tidak terjangkau
locked; desain lemah hanya sesudah unlock). Tidak ditemukan
jalur lain dari command hidup ke handler-handler ini:
download buffer tidak dieksekusi (§5), set_active hanya
memilih slot yang tetap di-AVB saat boot, dump baca saja.

## 8. Command tak terdokumentasi + jebakan prefix

Tak terdokumentasi (di luar fastboot standar): `oem dump`,
`oem printk-ratelimit`, `oem p2u`, `oem dump_pllk_log`,
`oem off-mode-charge`, `oem key`, `oem lks`,
`oem tran_skip_confirm_key`, `oem get_socid`, `oem scp_status`,
`oem scp_log_thru_ap_uart`, `oem usb2jtag`, `oem tran_unlock`
(mati), `oem ultraflash*` (mati); getvar `kernel`, `warranty`,
`off-mode-charge`. String `oem ` lain di file hanya log
(`allow_fastboot` `0xb1906`, `oem key and dm_cert key...`
`0xca0fd`), bukan command.
Jebakan bentuk persis (semua dari §1–6):
1. Prefix match: suffix bebas di handler tanpa cek argumen;
   argumen flag `strncmp` prefix (` 1XYZ`, ` onXYZ` lolos).
2. `oem dump`/`oem key`: pemisah tepat 1 char sesudah prefix.
3. `set_active:` butuh `_a/_b`, bukan `a/b`.
4. `download:` hex berhenti di non-hex, trunkasi 64→32 bit.
5. Dump raw tanpa DATA; download DATA tanpa INFO. Klien
   standar salah tafsir keduanya.
6. Query `oem usb2jtag` reboot; set scp/usb2jtag/off-mode
   menulis para; printk menulis expdb. "Cek ringan" yang
   benar-benar ringan hanya 6 command §3.

## 9. Vonis akhir + pengecualian 99%

| Pertanyaan | Vonis | Keyakinan |
|---|---|---|
| Command tersembunyi di luar 31 | Tidak ada (scan BL 31/31 di init, string absen) | Tinggi |
| Baca murni locked | 6: getvar, dump, dump_pllk_log, lks, get_unlock_ability, get_socid | Tinggi |
| Dump allowlist | 27 pointer/25 unik §3.2, `sspm` termasuk, misc/GPT/mcupm/vendor_boot tidak | Tinggi |
| set_active locked | Hidup, tulis misc bootctrl `0x800/0x20`, argumen `_a/_b` | Tinggi |
| oem lks | Hidup baca, 1=locked 0=unlocked(state3) | Tinggi |
| getvar | Snapshot publish init + has-slot/partition-type/size 128 entri; `all` sah | Tinggi |
| download buffer | Hidup locked, 128 MiB di `0x49100000`, tanpa konsumen eksekusi/tulis locked | Tinggi |
| Flag "ringan" | printk=expdb, scp/jtag/off-mode=para env, usb2jtag query=reboot, p2u=RAM stub | Tinggi |
| flash/erase/boot/ultra/tran_unlock/signature | Mati locked di dispatcher | Tinggi |
| flashing unlock/lock | Hidup bersyarat frp+auth / state; destruktif (erase+seccfg) | Tinggi mekanisme |

Pengecualian eksplisit (1% + luar cakupan): (a) LK slot/build
lain bisa beda — ini LK slot B build di atas; (b) nilai runtime
`sec_usbdl`/SBC, lock state, PayJoy, isi GPT/misc/para/expdb
unit brick tidak diketahui — vonis off-mode-charge dan peluang
LK tercapai (brutal6/9) bergantung itu; (c) registrasi command
tidak langsung lewat pointer runtime / parser host lain di
luar fastboot (meta userspace, recovery) tidak diaudit di sini;
(d) leaf USB stack `0x528e4`, kripto auth `0x5ab24`, dan
semantik bit RTC persis tidak dibedah sampai daun; (e) efek
fisik JTAG/SCP sesudah reboot tidak terbukti offline.
Tidak ada eksekusi/flash/sentuh HP dalam putaran ini.
