# Brutal27-B — LK `oem dump` allowlist: nilai oracle seccfg/misc/GPT, alternatif baca (30 Des 2026)

Offline murni. Tidak eksekusi, tidak sentuh HP, tidak flash/kirim.
Acuan wajib dibaca: `brutal11-lk-command.md` (31 command, dump
§3.2), `brutal13-lk-closure.md` (closure host 358/2.242),
`brutal20-lk-sisa.md` (parser fastboot dalam, sisa di luar
closure). Verifikasi ulang sesi ini dari binary yang sama:
LK `lk_b_135_88ez.img` 2.097.152 B, sha256 dihitung ulang
`a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a`.
Semua offset = offset file; VA = `0x48200000 + offset - 0x200`.
Ukuran partisi pembanding: `hasil-gpt-misc.txt` folder yang sama
(GPT unit sehat, 58 entri bernama) — ukuran unit brick bisa beda,
yang sah di lapangan adalah `getvar:partition-size:<nama>`.

## Vonis ringkas

**Dump adalah oracle baca terkuat yang hidup locked, tapi
lubangnya persis di tiga tempat yang paling ingin dibaca untuk
diagnosis brick: `misc` (BCB + bootctrl) dan GPT mentah tidak
bisa di-dump; `seccfg` justru bisa, utuh.** Allowlist 27 pointer
/ 25 unik di file `0xdd090` terdecode ulang sesi ini, cocok
brutal11 §3.2 persis. Dari 25 unik, **24 benar-benar teresolusi**
ke entri tabel partisi LK (termasuk `preloader` → entri sintetik
`preloader_<slot aktif>` boot region, bukan GPT), dan **1 entri
mati nama**: `vendor_bootmd1img` tidak ada di GPT sehat maupun
entri sintetik — dump-nya akan gagal di cek-ada/index, bukan
memberi `vendor_boot` atau `md1img`. Tidak ada bypass allowlist
dari bentuk argumen (strcmp persis, pemisah tepat 1 char, suffix
`_a/_b` ditolak allowlist, slot nonaktif hanya lewat
`set_active`+reboot yang menulis misc). Alternatif baca di luar
dump hanya oracle sempit: `getvar` (nama/ukuran/tipe semua
partisi + snapshot slot dari bootctrl misc + secure/unlocked),
`oem lks` (1 bit state seccfg), `flashing get_unlock_ability`
(4 B terakhir frp), `oem dump_pllk_log` + dump `expdb` (log,
mungkin memuat baris tabel partisi/boot — parsial, tak
terjamin), `oem get_socid`. **Tidak ada alternatif baca mentah
misc/GPT di 31 command locked** — yang tersisa hanya inferensi
dari oracle sempit itu + layout stok. Keyakinan tinggi untuk
mekanisme; isi unit brick tetap tak diketahui.

## 1. Allowlist terverifikasi ulang + resolusi nyata

Handler `oem dump` `0x32790` (r2/r3=1/0, hidup locked):
argumen efektif `cmd+len+1` (`adds r5,r0,#1` `0x3279a`), tabel
27 pointer `0x6c` B di `0xdd090` disalin ke stack (`0x327a2`),
`strcmp` satu-satu (`0x327bc–0x327c8`). Isi terdecode ulang
dari pointer (VA→file), urutan tabel:

```
expdb, lk, preloader, tranfs, boot, para, tkv, persist,
tranfs(dup), tee, logo, nvram, dtbo, vbmeta, vbmeta_system,
vbmeta_vendor, metadata, nvdata, seccfg, proinfo, frp,
persist(dup), spmfw, scp, sspm, gz, vendor_bootmd1img
```

25 unik, duplikat `tranfs`/`persist` tanpa efek. Yang **tidak**
ada: `misc`, `sgpt`/GPT, `mcupm`/`mcupmfw`, `vendor_boot`,
`init_boot`, `super`, `userdata`, `system*`, `vendor`,
`product`, `odmdtbo`, `sec1`, `otp`, `nvcfg`, `protect1/2`,
`boot_para`, `flashinfo`, `md1img`, `dpm`, `pi_img`.

Sesudah cocok: cek ada `0x54be0` (FAIL `[tran]: paritition does
not exist` `0xb195c`), index `0x542dc` (FAIL `get index failed`
`0xb1980`), offset `0x544e0`, region `0x5445c`, ukuran
`0x5453c`, malloc `0x1001` (`0x32826`), baca storage raw
`0x56180` per chunk `min(0x1000, sisa64)` (`0x32834–0x32890`),
kirim **raw tanpa header DATA** `usb_write` `0x29174`
(`0x32862`), OKAY `0x328ba`. Error baca di tengah = FAIL
sesudah byte parsial terkirim; host wajib tahu ukuran dari
`partition-size:` dulu dan menghitung byte sendiri. Log
internal handler mencetak `partiton size=0x%llx; offset=0x%llx`
(`0xb19b8`) — ke log LK, bukan ke host; hanya bisa bocor lewat
`dump_pllk_log`/`expdb` bila log itu tertangkap (§5).

Resolusi nama `partition_get_index` `0x542dc` (diverifikasi
ulang): `para` (`0xb1f40`, situs `0x542e2`) dan `misc`
(`0x85958`, situs `0x543b2`) diperlakukan tanpa suffix slot;
nama lain dicoba sebagai `<nama><suffix slot aktif>` (suffix
dari `0x4b340`, format `%s%s` `0xad2e4`) di tabel maks 128
entri, fallback nama polos. Konsekuensi:

- Nama ber-slot di allowlist (`lk`, `boot`, `tee`, `logo`,
  `dtbo`, `vbmeta*`, `tkv`, `spmfw`, `scp`, `sspm`, `gz`,
  `preloader`) = **slot aktif saja**. `oem dump lk_a` gagal
  allowlist (strcmp persis, `lk_a` tidak di tabel). Slot
  nonaktif hanya tercapai sesudah `set_active:_a/_b` (tulis
  misc bootctrl `0x800/0x20`, brutal11 §6) + reboot ke LK slot
  itu — itu operasi tulis+boot, bukan baca murni, dan LK yang
  menjawab sesudahnya adalah LK slot tujuan (allowlist-nya
  belum tentu sama).
- `preloader` teresolusi bukan dari GPT (GPT sehat: tidak ada
  `preloader*`) tapi entri sintetik partition-init `0x545d0`:
  tabel `calloc(0x85, 0x18)`, entri `preloader_a`/`preloader_b`
  (string `0xbe2f0`/`0xbe334`, log `g_partition_all[1]/[2]`)
  ukuran `0x400` blok (situs `0x546f2–0x546fc`) di boot region
  UFS, plus entri `sgpt` (`0xbe2b0`) untuk GPT sekunder.
  Jadi dump `preloader` = 4 MiB boot-LU slot aktif (bila blok
  4096) — nilai diagnosis tertinggi sesudah seccfg/expdb:
  header + isi preloader yang benar-benar dipakai boot.
- `vendor_bootmd1img`: string hanya muncul sekali di binary
  (allowlist `0xb1f94`, satu-satunya pointer ke sana
  `0xdd0f8`), tidak ada entri GPT/sintetik bernama itu di
  layout sehat (`vendor_boot_a/b` 64 MiB dan `md1img_a/b`
  200 MiB adalah partisi lain). Vonis: **entri mati** —
  lolos allowlist, gagal cek-ada/index. Bukan jalan ke
  `vendor_boot` (recovery) maupun modem. Keyakinan
  sedang-tinggi (bergantung tabel partisi unit; nama ini
  gabungan dua nama, pola sisa template Transsion).

Total yang bisa di-dump slot aktif (ukuran GPT sehat):
±696–699 MiB (tee_a 5 MiB vs tee_b 8 MiB), didominasi
`tranfs` 301,56 MiB + `nvram` 65 + `nvdata` 64 + `persist`
48,97 + `expdb`/`boot` 40+40. Chunk USB `0x1000` raw tanpa
framing: dump besar = lama dan rapuh putus di tengah tanpa
resume/offset — dump hanya yang menjawab pertanyaan spesifik.

## 2. Nilai per kelompok (apa yang benar-benar terbaca)

| Kelompok | Isi | Nilai diagnosis brick |
|---|---|---|
| `seccfg` 8 MiB, `frp` 1, `proinfo` 3 | state lock, unlock_allowed (4 B terakhir frp), token unlock di `proinfo+0x220000` (brutal13 §3) | **Tertinggi**: bedakan locked state 1/2 vs unlocked 3 vs korup/tak terbaca 4; cek token ada/tidak tanpa memicu auth |
| `preloader` 4 MiB sintetik, `lk` 2 MiB aktif | image boot-LU + LK slot aktif utuh | Hash lawan stok: preloader/LK tertimpa/korup/versi lain terbukti byte-per-byte |
| `expdb` 40 MiB, `para` 0,5 MiB | LK_LOG_STORE/kedump, env `para+0x20000/0x24000` (brutal13 §4) | Log boot terakhir + env (`scp`, `hibboot`, `resume`, `unlock_erase`): jejak tahap gagal |
| `boot` 40, `dtbo` 8, `vbmeta*` 8+8+8, `tee` 5/8, `logo` 8 aktif | image slot aktif + cert/hash AVB | Verifikasi slot aktif utuh/tertanda; vbmeta memuat hash deskriptor partisi lain (bukan misc/GPT/seccfg) |
| `scp` 6, `sspm` 1, `gz` 32, `spmfw` 1 aktif | firmware coprocessor | Hash lawan stok; relevan bila LK mati sebelum fastboot (brutal13 §6: modem/SCP dimuat di fastboot_init) |
| `nvram` 65, `nvdata` 64, `persist` 48,97, `metadata` 32, `tkv` 1, `tranfs` 301,56 | data perangkat/pengguna | Sensitif/privat, nilai brick rendah; jangan dump tanpa pertanyaan spesifik, jangan sebar |

Catatan privasi: seccfg/frp/nvram/persist/metadata/tkv/tranfs
adalah data perangkat — dump hanya lokal, jangan kirim ke
grup/pihak lain. Nilai oracle tidak butuh menyebar isinya;
hash + field state cukup untuk vonis.

## 3. Oracle `seccfg` — utuh, plus 1-bit cadangannya

- **Dump raw = jawaban penuh.** `oem dump seccfg` membaca
  partisi polos 8 MiB (tanpa suffix slot; seccfg tidak
  ber-slot di GPT). Dari isinya: state lock persis (bukan
  cuma locked/unlocked), tanda korup/tertimpa (magic/struktur
  vs stok), dan apakah seccfg yang membuat dispatcher menolak
  command need-unlock. Ini satu-satunya partisi keamanan yang
  allowlist-nya dibuka — desain Transsion, bukan celah.
- Cadangan 1-bit tanpa dump: `oem lks` `0x33944` →
  `lks = %d` (`0xb2474`), **1=locked (state≠3, termasuk
  korup state 4), 0=unlocked (state 3)**; `getvar:unlocked`,
  `getvar:secure`, `getvar:warranty` snapshot init
  (brutal11 §3.1). Lks/getvar tidak bisa membedakan state
  1 vs 2 vs 4 — hanya dump yang bisa.
- `flashing get_unlock_ability` `0x33864` membaca 4 B
  terakhir `frp` (bukan seccfg); frp tak ada → ability
  terbaca 1 tapi gerbang auth tetap (brutal11 §3.5). Dump
  `frp` memberi hal yang sama plus seluruh isi.
- Yang **bukan** oracle seccfg aman: `flashing lock` hidup
  locked dan bisa mengubah state seccfg + erase bersyarat
  (brutal11 §6) — jangan dipakai sebagai probe. `flashing
  unlock` memicu auth token proinfo + erase bila sukses.
  Keduanya tulis destruktif, bukan baca.
- Batas: membaca seccfg tidak memberi jalan menulisnya.
  `flash:`/`erase:` mati locked di dispatcher `0x292b0`
  (brutal11 §7); closure host brutal13/20 tidak punya
  konsumen tulis storage bebas. Oracle ini diagnosis, bukan
  tuas unbrick.

## 4. Oracle `misc` — tidak ada baca mentah, hanya snapshot slot

`misc` (0,5 MiB) **tidak di allowlist** dan tidak ada command
lain yang mengembalikan isinya:

- Isi yang tak terbaca: BCB offset 0 (command recovery/
  fastboot, status, stage), bootctrl offset `0x800` 0x20 B
  mentah (suffix, magic `ABCB` `0x42414243`, byte slot
  `+0xc/+0xe`, CRC `+0x1c`). Bootctrl read internal
  `0x4b110` membaca `partition_read("misc",0x800,0x20)`
  (`0x4b136–0x4b146`) tapi hasilnya tidak pernah diekspor
  mentah ke host.
- Yang bocor, snapshot init saja: `getvar:current-slot`,
  `slot-count=2`, `slot-successful:a/b`,
  `slot-unbootable:a/b`, `slot-retry-count:a/b`
  (string `0xae1bc–0xae250`, publish init brutal11 §3.1) —
  turunan byte bootctrl saat LK start. Itu cukup untuk tahu
  slot mana aktif/sukses/retry, **tidak** cukup untuk tahu
  magic/CRC bootctrl sah, suffix byte persis, atau isi BCB.
  Snapshot tidak diperbarui `set_active` (mutasi getvar dari
  command hidup hanya `off-mode-charge`/`max-download-size`,
  brutal20 §2.3) — sesudah set_active, getvar tetap nilai
  lama sampai reboot.
- Probe tulis (bukan baca, jangan untuk diagnosis):
  `set_active:_a/_b` sukses hanya membuktikan tulis misc
  berhasil — bootctrl magic invalid pun disintesis default
  di RAM lalu ditimpa (brutal11 §6), jadi sukses tidak
  membuktikan misc lama sehat, dan probe-nya menghancurkan
  bukti bootctrl lama. `reboot-fastboot` `0x2a758` menimpa
  BCB dengan `boot-fastboot` (`0x236a0`, tulis `0x23720`)
  lalu reset: sukses/gagal = misc ada + bisa ditulis, isi
  BCB lama hilang. `reboot-recovery` jalur RTC, bukan misc
  (koreksi brutal11).
- Oracle perilaku pra-LK: BCB yang berisi command recovery
  bisa membuat unit masuk recovery/fastbootd dan tidak
  pernah melayani thread LK — itu bukti tidak langsung isi
  BCB, tapi hanya bila rantai boot sampai sejauh itu, dan
  tidak membedakan nilai BCB persis.
- `getvar:partition-size:misc` / `partition-type:misc`
  membuktikan entri misc ada di tabel + ukurannya; bukan isi.

**Vonis misc: baca mentah TIDAK ADA dari LK locked.**
Alternatifnya inferensi slot-snapshot + perilaku boot, atau
jalur di luar LK (recovery/fastbootd/DA) yang di luar closure
host brutal13 dan tidak diaudit putaran ini.

## 5. Oracle GPT — peta nama/ukuran, bukan tabel mentah

GPT/`sgpt` tidak di allowlist; tidak ada dump header/entri:

- Yang terbaca: `getvar:all` / `getvar:partition-type:<nama>`
  / `getvar:partition-size:<nama>` (template `0xae0e4`/
  `0xae0f4`, format ukuran `%llx` `0xae0dc`, loop maks 128
  entri `0x29388`) untuk **semua** entri tabel LK termasuk
  di luar allowlist (`misc`, `super`, `userdata`,
  `vendor_boot_a/b`, `mcupm_a/b`, `sgpt`, `preloader_a/b`)
  + `has-slot:<base>` (loop init `0x29682–0x2973c`).
  Respons INFO ter-cap `0x40` (brutal20 §2.3) tapi
  nama+ukuran terpanjang layout ini muat; query per nama
  menghindari truncasi `all`.
- Yang **tidak** terbaca: start LBA/offset tiap partisi,
  GUID tipe/unik, atribut, CRC header/entri, my/alt LBA,
  first/last usable, urutan entri persis (publish prepend
  membalik urutan di `getvar:all`), dan apakah tabel yang
  dipakai LK berasal dari GPT primer atau sekunder
  (partition-init punya fallback `sgpt`, string
  `Parsing Primary/Secondary GPT` `0xbeb98`/`0xbec00`).
  Offset hanya bisa **diinferensi** dari nama+ukuran+layout
  stok (`hasil-gpt-misc.txt`: 58 entri, misc LBA 7432,
  seccfg 79872, dst) dengan asumsi layout tak berubah —
  inferensi, bukan bacaan; partisi yang digeser tanpa
  mengubah nama/ukuran tidak terdeteksi.
- Syarat tercapai: LK harus sudah memparse GPT dan mencapai
  fastboot_init. GPT korup yang menggagalkan parse sebelum
  thread fastboot = tidak ada oracle sama sekali dari LK;
  getvar yang menjawab membuktikan tabel setidaknya
  terparse (primer atau sekunder).
- Bocoran parsial mungkin: log partition-init mencetak
  `[0x%016llx-0x%016llx] (%.8ld blocks): "%s"`
  (`0xbe3a0`) per partisi dan dump handler mencetak
  size/offset — bila baris itu tertangkap `oem
  dump_pllk_log` (INFO chunk `0x14` B, brutal11 §3.3) atau
  `expdb`, offset GPT terbaca dari log. Bergantung level
  log + retensi buffer unit; **tidak terjamin**, bukan
  pengganti dump GPT. Sama untuk baris bootctrl/seccfg di
  log. Ini satu-satunya alternatif baca offset/misc yang
  mungkin, dan sifatnya untung-untungan log.

## 6. Bypass allowlist — semua tertutup

Diuji dari parser brutal20 §2 + handler §1 di atas:

| Percobaan | Hasil | Bukti |
|---|---|---|
| `oem dump misc` / `sgpt` / `vendor_boot` / `mcupm` | FAIL not in permission dump | strcmp allowlist `0x327bc`, string `0xb1a74` |
| `oem dump lk_a` (slot nonaktif) | FAIL allowlist | `lk_a` tidak di tabel 27 |
| Kapital/trailing space/`seccfg␣` | FAIL allowlist | strcmp persis, tanpa trim/casefold |
| Pemisah bukan spasi (`oem dump:seccfg`, 1 char apa pun) | Jalan, nama tetap harus allowlist | argumen `+1` `0x3279a` |
| NUL tertanam (`seccfg\0misc`) | Terbaca `seccfg` saja | C-string di semua handler (brutal20 §2.1) |
| Command >0x40 / desync packet | Sisa jadi command berikut, gerbang sama | framing `0x40` (brutal20 §2.1) |
| `download:` buffer → flash/boot | Mati locked, buffer tanpa konsumen | brutal11 §5/§7, brutal13 §1 |
| `getvar:` nama bebas | Hanya list publish init, strcmp persis | brutal20 §2.3 |
| Env query bebas (`scp_status` dsb) | Nama/nilai literal tetap, bukan baca partisi bebas | brutal13 §4, brutal20 §3 |
| `oem key` 32 char | Buffer RAM tanpa konsumen auth | brutal11 §4, brutal13 §3 |

Tidak ada pola argumen kelima (brutal20 §2.4): suffix
diabaikan / prefix literal / strcmp persis / pemisah-1-char.
Nama partisi bebas, offset, dan panjang tidak pernah datang
dari host di command hidup mana pun.

## 7. Urutan baca aman bila LK fastboot tercapai (locked)

Baca murni dulu, tulis tidak sama sekali:

1. `getvar:all` (simpan mentah) + query per nama untuk
   `partition-size:` partisi target dump; `current-slot`,
   `slot-*`, `secure`, `unlocked`, `warranty`,
   `version-bootloader`, `battery-voltage`.
2. `oem lks`, `flashing get_unlock_ability`, `oem get_socid`,
   `oem dump_pllk_log` (log dulu sebelum dump besar menimpa
   konteks sesi; chunk INFO `0x14` B, rakit ulang).
3. Dump kecil penentu: `seccfg` (8 MiB), `para` (0,5),
   `frp` (1), `proinfo` (3), `lk` aktif (2), `preloader`
   aktif (4). Hitung byte vs `partition-size:`, hash lokal,
   banding stok. Raw tanpa DATA: klien harus membaca tepat
   ukuran partisi lalu menunggu OKAY.
4. `expdb` (40 MiB) bila log tahap gagal dibutuhkan —
   **sebelum** `oem printk-ratelimit` apa pun (itu menulis
   expdb, brutal11 §6).
5. Image slot aktif (`boot`/`dtbo`/`vbmeta*`/`tee`) hanya
   bila pertanyaan AVB/slot; firmware coprocessor hanya bila
   dugaan SCP/SSPM/GZ. `tranfs`/`nvram`/`nvdata`/`persist`/
   `metadata` terakhir dan hanya dengan alasan spesifik.
6. Jangan probe dengan `set_active`, `reboot-fastboot`,
   `flashing lock/unlock`, `oem usb2jtag` (reboot+para),
   flag env set — semuanya menulis bukti yang mau dibaca.

## 8. Pengecualian eksplisit

(a) LK slot/build lain bisa beda allowlist/ukuran; ini LK
slot B acuan brutal11/13/20. (b) Isi GPT/misc/seccfg/para/
expdb unit brick, slot aktifnya, dan apakah LK-nya tercapai
sama sekali tidak diketahui offline — vonis di atas adalah
peta oracle **bila** thread fastboot LK menjawab. (c) Ukuran
dari `hasil-gpt-misc.txt` unit sehat; `vendor_bootmd1img`
mati dinilai dari layout itu + ketiadaan string/entri lain
di binary. (d) Retensi/level `dump_pllk_log` dan isi expdb
tidak terbukti memuat baris partisi/misc pada unit mana pun.
(e) Recovery/fastbootd/meta/DA sebagai pembaca misc/GPT di
luar LK tidak diaudit putaran ini (closure brutal13 hanya
host LK). (f) Tidak ada eksekusi/flash/sentuh HP.

**Vonis akhir brutal27-B: dump allowlist memberi seccfg utuh
+ preloader/LK aktif + expdb/para/frp/proinfo sebagai oracle
diagnosis terkuat locked (24/25 unik teresolusi,
`vendor_bootmd1img` mati nama), tapi misc dan GPT mentah
memang tidak dibuka: misc hanya bocor sebagai snapshot slot
getvar, GPT hanya sebagai peta nama/ukuran/tipe, dan tidak
ada alternatif baca mentah keduanya di 31 command locked —
sisa jalannya inferensi layout stok, bocoran log
pllk/expdb yang tak terjamin, atau pembaca di luar LK.**
