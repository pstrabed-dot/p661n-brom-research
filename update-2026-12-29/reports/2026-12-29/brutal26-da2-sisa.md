# Brutal26-A — Isi sisa handler DA2 pasca-SLA + registry pra-SLA tuntas ulang (P661N MT6833)

Offline murni, peta saja. HP tidak disentuh, tanpa PoC/payload/flash/pesan.
Bahan dibaca ulang run ini: `brutal10-*.md` (tidak ada isi DA2 handler;
hanya singgungan SLA/platform/recovery), `brutal14-da2-pasca-sla-peta.md`,
`brutal15-da2-verify-chain.md`, `brutal19-da1-da2-sisa.md`; silang
`fuzz-da2-praauth.md` untuk registry pra. Binary dibedah sendiri ulang:
`MT6833_2.bin` 771152 B sha256
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`;
region DA2 file off 349172 len 421980 sha256
`484627c1494f98398db156f990f79f83817ea41990aa60c3aa9d9552a753fbb0`,
VA `0x40000000+off`. Semua offset di bawah = offset region DA2.
Metode: Capstone Thumb-2 sendiri (registry 0x11888/0x11B68, register
0x700C/0x7064, dispatcher 0x70B8/0x7160, seluruh band handler
0x494C–0x7160 + 0x11CF4–0x122A0), scan encoding BL seluruh region,
dump literal pool/tabel mentah. Keyakinan tinggi untuk
registry/dispatcher/isi handler; pengecualian §8.

## 0. Vonis

1. **Hitungan tuntas, tidak ada handler tersembunyi.** Registrasi hanya
   dari dua registry: `register_major` 0x700C 14 call site BL
   (2 pra + 12 besar), `register_devctrl` 0x7064 36 call site BL +
   1 tail `b.w` 0x11A12 (5 pra + 32 upaya besar). Scan BL:
   `registry_pra` 0x11B68 caller tunggal main 0x1DDC,
   `registry_besar` 0x11888 caller BL tunggal 0x69D0 (sukses SLA)
   + 1 tail mati konstanta 0x11BB0 (§1), `sla_verify` 0x10A4C caller
   tunggal 0x69C2. Nol literal u32 menunjuk kedua registry.
2. **Pra-SLA persis 7 entri**: major sentinel 0x10000, major
   dispatcher devctrl 0x10009, devctrl sentinel 0xE0000→NULL, dan
   4 devctrl hidup (0x40013/0x2000B/0x2000C/0x40016). Isi keempatnya
   §2; tidak ada baca/tulis partisi/register pra-SLA.
3. **Pasca-SLA efektif 12 major + 28 devctrl** (+1 bersyarat MMIO
   0x20011, +3 mati konstanta). Isi sisa yang di brutal14 hanya
   nama/kelas kini dibedah: get-info (§4), setter/ctrl kecil (§5),
   OTP/eFuse/shutdown/switch (§3), stub 0x80005. Tidak ditemukan
   penulis global sensitif (latch/policy/sboot/lock/registry) dari
   handler mana pun; pelemah policy di dalam sesi tetap
   `set_rsc_info` brutal19, tidak ada yang kedua sekelas.
4. **Handler mati lebih mati dari catatan brutal14**: register
   baca/tulis (0xE0003/0x20009) selain gerbang konstanta, allowlist
   alamatnya kosong (entri pertama `0xFFFFFFFF` = terminator);
   `set_update_fw` 0x20010 selain gerbang konstanta, validatornya
   stub selalu return 1 sehingga storage-ctrl tidak pernah tercapai
   walau terdaftar (§6).
5. Koreksi kecil brutal14: layout node register (§1), 0x40005 bukan
   packet-length melainkan string versi `"1.0"`, `cmd_shutdown`
   tidak pernah return normal, `get_random_id` deterministik
   (hash register chip), `get_partition_tbl_catagory` konstanta 100.

## 1. Registry + dispatcher tuntas ulang

`register_major` 0x700C: node 0x10 B `{next,+4 code,+8 0,+0xC handler}`,
head global `0x400692E8`. `register_devctrl` 0x7064: node 0xC B
`{next,+4 code,+8 handler}`, head `0x400692F4`. Keduanya prepend,
alloc gagal → assert hang (`handler.c` baris 0x2E/0x41). Duplikat
tidak dicek: registrasi ulang (SLA sukses kedua) menumpuk node
handler sama, yang termuda menang exact-match; tidak ada handler baru.

`registry_pra` 0x11B68 urutan daftar: devctrl 0xE0000→NULL,
major 0x10000→0x4920, major 0x10009→0x70B8, devctrl 0x40013→0x6890,
0x2000B→0x6950, 0x2000C→0x67F0, 0x40016→0x6F54. Ekor 0x11BA6:
predikat `0x4A974` = `movs r0,#1; bx lr` (SLA-enabled konstanta 1);
cabang predikat=0 tail-call `registry_besar` 0x11BB0 adalah kode
mati di build ini. Jadi secara statis registry_besar punya 2 call
site, secara dinamis 1 (0x69D0 sesudah sla_verify sukses).

`registry_besar` 0x11888: 12 major tanpa syarat + 32 upaya devctrl
persis tabel brutal14 §1–§2 (pool pasangan 0x11A18–0x11B64 dibaca
ulang, cocok semua kode/handler/gerbang: 0xBC5C/0xBC58/0x4A9AC
konstanta 0, 0x20011 bersyarat `0x122A0` = `MMIO 0x11C10060 & 0x100`
== 0 dan 0xBC54()==0 yang selalu benar — jadi syarat nyatanya
tinggal bit MMIO itu).

Dispatcher major 0x7160: recv kode 4 B, exact-match linked-list,
node sentinel 0x10000 di ekor → kirim `0xC0010003` (termasuk bila
host meminta 0x10000 sendiri; handler sentinel 0x4920 tidak pernah
dipanggil, isinya kirim status sama lalu return 0). Match → kirim
status 0 dulu, cek latch `0x400692EC`: latch=1 dan kode bukan
0x10007/0x10009 → kirim `0xC0010001`. Sesudah handler: kode 0x10007
keluar loop dispatcher; latch disetel bila status handler bit atas
`11` dan bukan `0xC0010003/0xC0010004` (rumus 0x722A–0x7244) —
probing id tak dikenal tidak melatch, error handler lain melatch.
State loop `0x400692F0==3` atau recv gagal → dispatcher return.

Dispatcher devctrl 0x70B8 (handler major 0x10009): recv kode 4 B,
exact-match, node sentinel 0xE0000 di ekor → `0xC0010004`
(termasuk permintaan 0xE0000 sendiri; handler NULL tidak pernah
dipanggil). Match → kirim status 0 dulu; latch=1 dan kode bukan
0x40015 → kirim `0xC0010001` (0x40015 tidak terdaftar di mana pun,
jatuh sentinel). Handler return diteruskan sebagai status akhir
ke dispatcher major, di situlah latch dinilai.

## 2. Isi 4 handler pra-SLA

- **0x40013 `devc_get_dev_fw_info` 0x6890**: tanpa recv host.
  Alloc selaras-0x80 2 MB (`g_dev_fw_info` ptr `0x400724C8`, size
  global `0x40072354`), memset nol, literal cabang 0x6948=0 →
  pengisi `0x10974(buf,&size)` (struct challenge 0x44, brutal
  fuzz/lead-hrid), kirim buf sepanjang size hasil, free, size=0,
  return status pengisi. Ptr global tidak dinolkan sesudah free;
  panggilan berikut alloc ulang menimpa. Alloc gagal = assert hang.
- **0x2000B `devc_set_remote_sec_policy` 0x6950** (SLA): alloc 2 MB
  tiap panggilan (ptr `0x4006ED48`, cap/size `0x400727B8`), memset,
  recv kapasitas 2 MB, literal 0x6A28=0 + predikat 0x4A974=1 →
  `sla_verify` 0x10A4C; sukses → `registry_besar` 0x69D0, gagal →
  status naik (kelas C0 = latch, satu percobaan gagal per sesi).
  Free + size=0 di semua jalan keluar; ptr tidak dinolkan.
  Tidak ada flag sekali-pakai: sukses berulang hanya menduplikat
  registry (§1).
- **0x2000C `devc_set_all_in_one_signature` 0x67F0**: sekali-isi
  (flag `0x400692E0`, kedua → `0xC0020042` = latch), alloc 8 MB
  (`*0x4006ED4C`, len `0x4006EDEC`), memset, recv kapasitas 8 MB,
  tidak diparse pra-SLA, tidak di-free. Konsumen hanya perbandingan
  all-in-one brutal15 §4–§5.
- **0x40016 `devc_get_sla_enabled_status` 0x6F54**: kirim predikat
  0x4A974 = 1 (4 B), return 0, tanpa input.

Pola bersama: status recv blob diabaikan handler 0x2000B/0x2000C
(fuzz-da2-praauth §3, terkonfirmasi ulang: tidak ada cek return
blx recv di kedua handler) — recv gagal berarti blob nol/parsial
tetap diproses/dihanguskan slotnya, kelas DoS sesi.

## 3. Isi major pasca-SLA (12)

Rantai download/verify/policy = brutal15, format = brutal14 §3,
tidak diulang; yang dituntaskan run ini:

- 0x10001 download 0x494C, 0x10002 upload 0x4C04, 0x10003 format
  0x5050, 0x10004 write_data 0x4CFC, 0x10005 read_data 0x4EE0,
  0x10006 format_partition 0x5304: terkonfirmasi ulang call-graph
  handler (pir 0x74B4 / check_parameter 0x47B0 / policy 0x11BEC /
  enumerasi 0x7A48 hanya di handler yang brutal14 sebut; upload &
  read_data tanpa policy, izin-baca stub 0x4A9C4 selalu 1).
- **0x10007 `cmd_shutdown` 0x540C**: storage-ctrl kode 10
  (ops `0x40064D50+8`), recv struct 0x1C, kirim status 0, delay
  ops `0x40064C30+8` arg 0x30D40, runtime `0x400727D8+8=1`.
  Field struct: +0x14/+0x18 nonzero = lewati langkah USB/baterai
  pra-shutdown; +0 == 1 → rakit flag dari +8 (==1 → bit1), +0x10
  (==1 → bit2), +0xC (==1 → bit0, ==2 → bit4), lalu
  0xBC34()==0 dan stub 0x4A9BC()==0 → PMIC ops `0x40064CB0+0x18`
  (halfword struct+4, flag). +0 != 1 atau sesudah PMIC: loop delay
  0x1E8480 selamanya — **handler tidak pernah return normal**,
  jalan keluar dispatcher untuk 0x10007 praktis tak tercapai.
- **0x1000B `cmd_switch_usb_speed` 0x55D0**: recv 4 B, kirim
  status 0, delay 0x64 (`0x125BC`), nilai 0 diganti konstanta
  `0x0E8D2001`, USB ops `0x40064CA0+0` arg (1, low16, high16),
  return 0 selalu.
- **0x1000C/0x1000D OTP 0x5660/0x5898**: recv 8 B {offset,length}
  u32, lookup partisi tetap `otp` 0x74B4 + check_parameter 0x47B0,
  batas u64 terhadap ukuran partisi (offset+length di dalam,
  gagal `0xC004000B`), alloc length host (gagal `0xC0010007`),
  storage-ctrl kode 3 lalu read/write ops `0x40064D00`, stream
  per packet runtime+0x14 dengan ack recv 4 B per chunk
  (read_otp). write_otp menambah storage-ctrl kode 5/0x13/5 di
  sekitar tulis (status/lock OTP). Terikat partisi otp, bukan
  partisi bebas (brutal19 terkonfirmasi).
- **0x1000E/0x1000F eFuse 0x5B40/0x5C20**: alloc tetap 0x62D4;
  write recv 0x62D4 + struct 0xF8, read recv struct 0xF8 lalu
  kirim 0x62D4; ops `0x40064D70`, kirim status hasil, free.
  Ukuran host tidak ada; alloc gagal `0xC0010007`. Dampak fuse =
  sifat sesi SLA (brutal19).

## 4. Isi devctrl get-info pasca-SLA

Semua tanpa recv host (kecuali disebut), kirim struct global apa
adanya, return 0 — kecuali random/hrid yang meneruskan status
pengisi. Tidak ada yang menulis state selain counter log
`0x400692D8`.

| Kode | Handler | Isi persis |
|---|---|---|
| 0x40001 get_emmc_info | 0x6044 | kirim 0x68 B dari `0x40071EE4` |
| 0x40002 get_nand_info | 0x60D8 | kirim 0x30 B dari `0x4006EE00` |
| 0x40003 get_nor_info | 0x6184 | memset nol lalu kirim 0x10 B `0x400727C8` (selalu nol) |
| 0x40004 get_ufs_info | 0x61C8 | kirim 0xD0 B dari `0x40071F50` |
| 0x4000C get_ram_info | 0x5FC8 | kirim 0x30 B dari `0x4006EEB0` |
| 0x40005 (tanpa `__func__`) | 0x5F20 | kirim string `"1.0"` 3 B — versi, bukan packet length (koreksi brutal14) |
| 0x40007 get_packet_length | 0x5F5C | kirim 8 B runtime `+0x10/+0x14` |
| 0x40009 get_partition_tbl_catagory | 0x11CF4 | kirim konstanta 0x64 (100) 4 B |
| 0x4000B get_usb_speed | 0x625C | USB ops `0x40064CA0+4` → string full/high/hyper/unknown-speed, kirim strlen |
| 0x40012 get_dram_type | 0x6784 | ops `0x40064CE0+0xC` isi 4 B stack, kirim 4 B |
| 0x40008 get_random_id | 0x11D44 | `0x121E8`: SHA-256 atas 16 B {MMIO `0x11C10140`, `0x11C10144`, ulangan keduanya}, kirim 16 B pertama hash — deterministik per chip, bukan acak; gagal hash `0xC0020008` tetap kirim buffer lalu return status (latch) |
| 0x40014 get_hrid | 0x11DC8 | `0x12268`: salin MMIO `0x11C10140–0x11C1014C` 16 B, kirim 16 B; argumen panjang handler 4, checker menolak ≤3 (`0xC0010007`) |
| 0x4000D get_chip_baseband | 0x11E28 | baca halfword MMIO `0x08000000/04/08/0C` + flag `0x4085C` (1/2), kirim struct 0xC B `0x4006EDF0` |

Catatan: struct info storage/RAM dikirim mentah termasuk field
yang belum tentu terisi bila storage tipe lain — isi runtime
bergantung init platform 0x11664, tidak diketahui offline (§8).

## 5. Isi devctrl setter/ctrl kecil pasca-SLA

- **0x20002 set_battery_opt 0x5E20**: recv 4 B → runtime+0x20
  (power_source_config, tanpa validasi nilai), lalu ops baterai
  `0x40064CB0` (+0 baca sumber, +0x14/+0x24/+0xC/+0x8 bersyarat
  nilai 0/1/2 × sumber), return 0 selalu. Nilai selain 0/1/2
  hanya tersimpan; konsumennya handler baterai di bawah.
- **0x4000F (tanpa `__func__`) 0x653C**: tanpa recv. Baca sumber
  ops+0; bila runtime+0x20==0 atau (==2 dan sumber==1): tegangan
  ops+4 dikirim 4 B, return 0. Selain itu kirim 0 (4 B) dan
  return `0xC0040001` — error ini melatch sesi (§1).
- **0x80001 start_dl_info 0x62EC**: tail `0xB870`; sekali-init
  (global `0x4006EDE8`), alloc sebesar info storage (fallback
  0x14000), memset 0xFF, lookup `flashinfo`, tulis dl_record
  (brutal19). **0x80002 end_dl_info 0x631C**: no-op return 0.
- **0x80003 lock_otp_zone 0x6348**: lookup `otp`, storage-ctrl
  kode 3 dipanggil tanpa syarat (storage byte dari struct hasil
  lookup), lalu bila lookup ≥0 kode 2; return status kode 2 /
  status lookup. **0x4000E check_status_otp_zone 0x63E0**: lookup
  `otp`, ctrl kode 3 lalu 5, kirim status mentah ctrl 5 (4 B),
  return dinormalisasi: hasil ctrl di {0x40040002,0x40040003,
  0x40040007..09} → return status lookup, selain itu
  `0xC0010001` (melatch walau status terkirim bukan error).
- **0x80004 disable_emmc_reset_pin 0x64D8**: storage-ctrl kode 6
  tipe 1, return status ctrl. **0x80007 life_cycle 0x6E20**:
  tipe storage 0xBB3C, ctrl kode 9, return status.
- **0x2000E set_reboot_mode 0x6B60**: recv 4 B → `0x430DC(nilai)`,
  return 0 selalu (isi 0x430DC = setter flag reboot, brutal14).
- **0x80008 disable_sparse_erase 0x6E8C**: runtime+0x30=1 satu
  arah, return 0. **0x80005 stub 0x11FC4**: tail stub 0x4A978
  return 0, tanpa recv/send sendiri.
- Setter blob terkonfirmasi ulang pola brutal15/19: 0x2000A
  external_signature 0x66DC (alloc sekali 2 MB `0x4006923C`,
  memset+recv ulang tiap panggilan, +0x10=len, return status
  recv), 0x2000F cert_file 0x6BA4 (alloc sekali 0x8000
  `0x400692E4`, recv ulang, 0xBB3C/0xBB8C/0xA290 tulis partisi
  cert, return status tahap), 0x20012 dynamic_partition_map
  0x6ED4 (alloc sekali 0x148 `0x400691FC`, memset+recv 0x148,
  return status recv mentah), 0x2000D set_rsc_info 0x6A34
  (brutal19: tulis 0x100 B offset host ke partisi bernama tanpa
  policy, cek hanya offset < size).
- **0x20011 set_ufs_config 0x11FC8** (bersyarat §1): recv struct
  0x1C stack (field dilog: force_provision/tw_size_gb/tw_no_red
  dkk), tanpa validasi handler, lalu UFS ops `0x40064D30+8` kode
  0xD,0xE,0xF,0x10 (4 B), 0x12 (8 B), 0x11 (4 B) berurutan —
  berhenti di status negatif pertama — terakhir ops+0 arg 0.
  Provisioning destruktif adalah fungsi sahnya; pasca-SLA +
  bersyarat registrasi.

## 6. Handler mati konstanta — isi lengkap

- **0xE0003 ctrl_read_register 0x65C8** (gerbang 0xBC5C=0): recv
  8 B {addr,…}, checker 0x11F60 atas tabel 0x4A988 →
  `0x40066CF0`, lolos → baca `*addr`, kirim 8 B {addr,nilai}.
- **0x20009 set_register_value 0x664C** (gerbang 0xBC58=0): recv
  8 B {addr,nilai}, checker 0x11EFC atas tabel 0x4A980 →
  `0x40066CB0`, lolos → `*addr = nilai`.
- Kedua checker: scan 16 entri tabel, entri `0xFFFFFFFF`
  (entri+1==0) = terminator, cocok persis = lolos, selain itu
  `0xC004000D`. Dump mentah kedua tabel: entri pertama
  `0xFFFFFFFF`, sisanya 0 — **allowlist kosong**, jadi walau
  handler terdaftar, semua alamat ditolak. Mati dua lapis.
- **0x20010 set_update_fw 0x6CA0** (gerbang 0x4A9AC=0, syarat
  ==1): alloc sekali 1 MB `0x400692DC`, recv kapasitas 1 MB,
  log 0x100 B pertama, validator `0x4A9B0` = stub `movs r0,#1`
  selalu gagal → return 1 sebelum storage-ctrl kode 0xC
  (ops `0x40064D00+0x10`) tercapai. Mati dua lapis juga.

## 7. Audit penulis state + vonis permukaan

Penulis global sensitif dari seluruh band handler (literal xref
run ini + brutal19): latch `0x400692EC`, head registry
`0x400692E8/F4`, policy table `0x40065FB0`, lock `0x4006CA98`,
sboot — tidak ada penulis di handler; yang ditulis handler hanya
runtime-params (+0x20 baterai, +0x30 sparse-erase, +8 shutdown),
blob sig/cert/map/all-in-one, counter log, struct info chip.
Cap img_auth runtime+0x18 dan packet length +0x10/+0x14 tidak
ditulis handler mana pun.

Permukaan akhir: pra-SLA = challenge + EMSG + all-in-one +
status (4 devctrl) di balik dispatcher exact-match + latch;
pasca-SLA = flash penuh brutal14/15 + isi §3–§5, dengan
set_rsc_info satu-satunya pelemah policy internal dan
register/update-fw mati dua lapis. Tidak ada handler sisa yang
belum terpetakan isinya di registry mana pun; yang belum tuntas
tinggal isi di bawah antarmuka ops/storage/seclib (§8), bukan
handler-nya.

## 8. Pengecualian / tidak diketahui

- Nilai MMIO `0x11C10060` bit8 saat registry_besar → 0x20011
  terdaftar atau tidak: tidak diketahui offline (juga memengaruhi
  skip-erase format brutal14).
- Isi runtime struct info get_* (terisi init platform/storage
  tipe apa) dan semantik ops di bawah handler (storage-ctrl per
  tipe, PMIC/baterai/USB ops, 0x430DC, 0x4085C, pengisi
  dev_fw_info 0x10974): antarmuka + urutan saja, bukan audit
  driver. Dampak fisik set_ufs_config/lock_otp/eFuse tidak
  diuji perangkat.
- sboot/lock runtime unit anonim → kolom policy brutal15 §8
  yang aktif tidak diketahui; peta mencakup semua kombinasi.
- Descent tidak menyelesaikan semua `blx` register di bawah
  handler (ops table); klaim "tidak ada penulis sensitif"
  berbasis literal xref band handler + brutal19, keyakinan
  sedang-tinggi, bukan bukti formal.
- Perilaku allocator atas alloc blob berulang (2/8/1 MB) dan
  short-read transport: kelas DoS sesi, tidak diuji perangkat.
