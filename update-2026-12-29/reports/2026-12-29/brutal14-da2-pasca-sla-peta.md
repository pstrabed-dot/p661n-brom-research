# Brutal14 — Peta DA2 pasca-SLA P661N (offline, peta saja)

Offline murni. HP tidak disentuh, tanpa PoC/payload/flash/pesan.
Bahan: `MT6833_2.bin` sha256 `fd05df0a…3d02`; DA2 off file 349172
len 421980 sha256 region `484627c1…fbb0`, VA `0x40000000+off`.
Semua offset = offset region DA2. Metode: Capstone Thumb-2 sendiri,
parse literal-pool registry 0x11888, string `__func__` per handler,
tabel policy `.data` 0x65FB0 dibaca mentah. Keyakinan 99% untuk
peta registry/nama/gerbang konstanta; pengecualian anonim di §7.

## 0. Vonis peta

Pasca-SLA = permukaan flash penuh: 12 major + 32 upaya devctrl,
efektif **12 major + 28 devctrl** (3 devctrl mati konstanta,
1 bersyarat MMIO, §2). Baca/tulis partisi ada di 6 major
(§3). Satu-satunya gerbang masuk tetap `sla_verify` sukses →
`registry_besar` 0x11888 (caller tunggal 0x69D0, handler
0x2000B). Tidak ada gerbang kedua sekelas SLA di dalam registry:
policy partisi hanya `dl_forbidden`/`img_auth_required`
bersyarat state (§4), dan di tabel build ini
`dl_forbidden`+`hash_binding` **tidak pernah** bernilai 1.
Mitigasi nyata = SLA itu sendiri + latch sesi (§5); sisanya
cek parameter/ukuran/nama partisi.

## 1. Registry besar 0x11888 — major (12, semua tanpa syarat)

Register: `register_major` 0x700C / `register_devctrl` 0x7064,
node 0x10B `{next,code,handler,0}` prepend linked-list.
Pool pasangan code/handler 0x11A18–0x11B64.

| Kode | Handler | Nama (`__func__`) | Kelas |
|---|---|---|---|
| 0x10001 | 0x494C | cmd_download | tulis partisi bernama |
| 0x10002 | 0x4C04 | cmd_upload | baca partisi bernama |
| 0x10003 | 0x5050 | cmd_format | erase rentang |
| 0x10004 | 0x4CFC | cmd_write_data | tulis rentang mentah |
| 0x10005 | 0x4EE0 | cmd_read_data | baca rentang mentah |
| 0x10006 | 0x5304 | cmd_format_partition | erase partisi bernama |
| 0x10007 | 0x540C | cmd_shutdown | reboot/shutdown, lolos latch |
| 0x1000B | 0x55D0 | cmd_switch_usb_speed | transport |
| 0x1000C | 0x5660 | cmd_read_otp_zone | baca OTP |
| 0x1000D | 0x5898 | cmd_write_otp_zone | tulis OTP |
| 0x1000E | 0x5B40 | cmd_write_efuse | tulis eFuse |
| 0x1000F | 0x5C20 | cmd_read_efuse | baca eFuse |

Celah major 0x10008/0x1000A tidak didaftarkan DA2 (wilayah DA1).
Pra-SLA yang tetap hidup sesudah registry besar: major
0x10000 sentinel, 0x10009 dispatcher devctrl; devctrl
0x40013/0x2000B/0x2000C/0x40016.

## 2. Registry besar — devctrl (32 upaya, 28 efektif)

Tanpa syarat (28): 0x40001 get_emmc_info 0x6044;
0x40002 get_nand_info 0x60D8; 0x40003 get_nor_info 0x6184;
0x40004 get_ufs_info 0x61C8; 0x4000C get_ram_info 0x5FC8;
0x40005 get_packet_length 0x5F20 (kirim 3B); 0x40007
get_packet_length/ram 0x5F5C (kirim 8B runtime-params+0x10);
0x20002 set_battery_opt 0x5E20; 0x80001 start_dl_info 0x62EC
(tail 0xB870); 0x80002 end_dl_info 0x631C (no-op return 0);
0x40009 get_partition_tbl_catagory 0x11CF4; 0x4000B
get_usb_speed 0x625C; 0x80003 lock_otp_zone 0x6348;
0x40008 get_random_id 0x11D44 (16B); 0x4000D
get_chip_baseband 0x11E28; 0x4000F cek-baterai 0x653C
(voltage/power_source, tanpa `__func__` cmd/devc);
0x80004 disable_emmc_reset_pin 0x64D8; 0x40012 get_dram_type
0x6784; 0x2000D set_rsc_info 0x6A34; 0x2000A
set_external_signature 0x66DC; 0x2000F set_cert_file 0x6BA4;
0x2000E set_reboot_mode 0x6B60; 0x4000E
check_status_otp_zone 0x63E0; 0x80005 stub 0x11FC4→0x4A978
(`movs r0,#0;bx lr`, no-op); 0x40014 get_hrid 0x11DC8 (16B);
0x80007 ctrl_storage_life_cycle_check 0x6E20;
0x80008 disable_sparse_erase 0x6E8C; 0x20012
set_dynamic_partition_map 0x6ED4.

Mati konstanta di build ini (handler ada, tidak pernah
terdaftar): 0xE0003 ctrl_read_register 0x65C8 — gerbang
0xBC5C `movs r0,#0`, `cbz` 0x1197C lewati register;
0x20009 set_register_value 0x664C — gerbang 0xBC58=0,
`cbz` 0x1198A; 0x20010 set_update_fw 0x6CA0 — gerbang
0x4A9AC=0, `cmp #1;bne` 0x119B8. Jadi baca/tulis register
mentah + update-fw **tidak** tersedia pasca-SLA build ini.

Bersyarat state: 0x20011 set_ufs_config 0x11FC8 hanya bila
0x122A0 `MMIO 0x11C10060 & 0x100 == 0` (`cbnz` 0x119C8
lewati) dan 0xBC54=0 lolos. Nilai MMIO saat registry =
tidak diketahui offline (§7).

## 3. Perintah partisi: syarat + alur

Chan handler: r0=struct `{+0 recv,+4 send}`; pola umum
recv struct → status 4B → data → status akhir 4B.
`pir_get_partition_info` 0x74B4: nama 0x40B → info 0x78B
(storage byte+0, section+4, offset u64+0x48, size u64+0x50,
flag+0x58/+0x5C, +0x68). `check_parameter` 0x47B0 memvalidasi
struct rentang. `0x7510` normalisasi info rentang
(`ANDROID`/`USRDATA`). Enumerasi partisi tersentuh rentang:
0x7A48 → daftar nama 0x40B/entri, dibebaskan 0x7CFC.

- **download 0x10001/0x494C**: recv nama 0x40B + size u64 8B.
  0x74B4 gagal → fallback 0x47B0. Policy 0x11BEC (§4):
  `dl_forbidden=1` → 0xC0020004; `hash_binding` atau
  (`img_auth=1` dan sig-global 0x4006923C+0x10 kosong) →
  size > runtime-params 0x400727D8+0x18 → 0xC0020005.
  Nama `PRELOADER`/`preloader` → jalur khusus 0x35D4,
  selain itu `start_download` 0x8D18 (sparse/dynamic,
  thread write_storage 0x35D4/write_usb 0x38E0 di bawahnya).
  Flag keamanan 0x11BE4 selalu `*out=1,return 0` — jalur
  policy selalu aktif, tidak bisa dimatikan host.
- **upload 0x10002/0x4C04**: recv nama 0x40B, 0x74B4,
  kirim status+size u64 partisi, lalu 0x38E0 stream baca.
  **Tanpa cek policy sama sekali** di handler.
- **write_data 0x10004/0x4CFC**: recv struct rentang 0x38B
  (storage/section/offset u64/length u64/nama 0x20B),
  0x7510+0x47B0, enumerasi 0x7A48, policy tiap partisi
  tersentuh: `dl_forbidden|img_auth|hash_binding == 1`
  (cek [sp+0x2C]/[sp+0x28]/[sp+0x24]) → 0xC002000C.
  Lolos → 0x35D4 tulis stream.
- **read_data 0x10005/0x4EE0**: struct rentang sama,
  0x7510+0x47B0, izin baca 0x4A9C4 selalu return 1
  (stub log saja) → 0x38E0 stream. Tanpa policy partisi.
- **format 0x10003/0x5050**: struct rentang 0x38B, status
  dikirim **sebelum** policy; enumerasi+policy hanya
  `dl_forbidden` ([sp+0x3C]) → 0xC002000C; erase via
  ops storage 0x40064D00+8, kecuali storage/section
  tertentu yang di-skip diam-diam (cek 0x122A0 MMIO +
  0xBC54=0 + storage 1/0x30 section 1..3, 0x521C–0x5254)
  lalu status sukses 0x40040005. Catat FORMAT_START/DONE
  0xB9A0/0xBAAC (dl_history).
- **format_partition 0x10006/0x5304**: recv nama 0x40B,
  0x74B4+0x47B0; policy kecuali nama `sgpt`/`SGPT`
  (0x5380–0x539C lewati 0x11BEC), `dl_forbidden` →
  0xC0020004; storage=1 section 2..4 di-skip status
  lama; erase ops+8 → 0x40040005.
- **OTP/eFuse**: read_otp 0x5660 pakai partisi `otp`
  0x74B4+0x47B0+izin-baca stub 0x4A9C4=1; write_otp
  0x5898, write_efuse 0x5B40, read_efuse 0x5C20 alloc
  buffer host-size; lock_otp 0x80003 + check_status
  0x4000E via 0x74B4. Detail batas OTP/eFuse tidak
  dibedah instruksi-penuh (§7).

## 4. Policy partisi 0x11BEC + tabel 0x65FB0

0x11BEC(nama,out): cari di tabel 0x68 entri stride 0x20
0x40065FB0, cocok 4 nama/entri (+4..+0x10), tak ketemu →
entri 0 `default`. Out: +4 `hash_binding`=bit2, +8
`img_auth_required`=bit1, +0xC `dl_forbidden`=bit0,
+0x10 hash hex (hanya `preloader` terisi, 0x40064868),
+0x14 field 0x1C (hanya md1img/modem = 0x40065CD0).
Byte policy entri+0x14..0x17 dipilih 0x4A7BC dari
`sboot_state` (0x1660) × `lock_state` (0x45D84):
kombinasi (1, ≠3) → byte+0x16, (1,3) → +0x17,
(0,3) → +0x15, (0,≠3) → +0x14.
Isi tabel mentah: semua entri byte = `00 00 00 00` atau
`00 00 02 00`. Yang `02`: default, preloader, lk, logo,
tee1/2, oemkeystore, keystore, md1img, modem, md1dsp,
md1arm7, md3img, cam_vpu1-3, spmfw, mcupmfw, odmdtbo,
dtbo. Sisanya (boot, vendor_boot, init_boot, recovery,
system, vendor, odm, vbmeta*, cache, secro, userdata,
sgpt, pgpt, efuse, nvram, protect1/2, proinfo, nvcfg,
persist, persistent, super, product, tkv, tranfs,
cover, duplikat product/tkv/cover) = 0 semua.
Akibat fakta: `dl_forbidden`/`hash_binding` tidak pernah 1
di kombinasi state mana pun; `img_auth_required=1` hanya
untuk daftar `02` pada sboot=1 & lock≠3. Di luar kombinasi
itu policy tidak menolak apa pun di handler §3.

## 5. State sesi pasca-SLA

- Latch global 0x400692EC (dispatcher major 0x7160):
  status handler error kelas 0xC0xxxxxx tertentu →
  latch=1; sesudahnya major hanya 0x10007 shutdown +
  0x10009 dispatcher, devctrl hanya 0x40015 (tidak
  terdaftar di mana pun → sentinel 0xC0010004). Sesi
  baru = ulang DA. Registry besar tidak pernah dicabut.
- Blob sekali-isi, tidak di-free, isi ulang ditolak/assert:
  all-in-one 0x2000C pra-SLA (8MB, ptr 0x4006ED4C,
  flag 0x400692E0); external_signature 0x2000A (2MB,
  struct 0x4006923C, +0x10 = penanda hadir dipakai
  download); cert_file 0x2000F (0x8000, 0x400692E4,
  lalu 0xBB3C/0xBB8C/0xA290 proses cert);
  dynamic_partition_map 0x20012 (0x148B, g_host_space_map,
  alloc-gagal = assert hang 0x10E50); set_rsc_info
  0x2000D (0x148B, cek offset < size partisi 0x74B4,
  tulis 0x100B via ops storage).
- Runtime-params 0x400727D8: +0x10/+0x14 packet length,
  +0x18 cap size img_auth, +0x20 power_source_config
  (gerbang baterai 0x4000F/0x20002), +0x30
  disable_sparse_erase (0x80008 set 1, satu arah).
- dl_info: start 0x80001 → 0xB870, end 0x80002 no-op;
  download/format mencatat DL.Start/Done + FORMAT_*.
- Reboot mode 0x2000E → 0x430DC; shutdown 0x10007
  baca struct 0x1C host (flag reboot/usb-toggle 0x42C5C
  switch(3) MMIO, bukan flag DMA), satu-satunya major
  yang tetap dilayani saat latch.
- Register ulang: 0x2000B tetap terdaftar pasca-SLA;
  SLA sukses kedua mendaftarkan duplikat (prepend,
  handler sama) — tidak ada handler baru.

## 6. Mitigasi (fakta peta, bukan saran PoC)

1. SLA adalah gerbang tunggal permukaan flash: tanpa
   EMSG sah, 12 major + 28 devctrl di atas tidak
   terdaftar dan id mentah jatuh sentinel exact-match.
2. Register mentah (0xE0003/0x20009) dan update-fw
   (0x20010) mati konstanta — permukaan pasca-SLA lebih
   sempit dari daftar handler di binary.
3. Policy partisi bukan gerbang kedua yang kuat di
   build ini: dl_forbidden/hash_binding tak pernah 1;
   img_auth hanya satu kombinasi sboot/lock dan di
   download hanya memicu cap ukuran bila sig-global
   kosong (verifikasi image lebih dalam di 0x8D18
   belum ditelusuri tuntas, §7 — jangan klaim
   unsigned-flash terbukti dari peta ini).
4. Baca (upload/read_data/read_otp) tanpa policy
   partisi; izin-baca stub selalu 1. Kerahasiaan
   partisi pasca-SLA = nol di level handler.
5. Latch membatasi percobaan error per sesi; blob
   sig/cert/map sekali-isi per sesi.

## 7. Pengecualian anonim / tidak diketahui

- Nilai MMIO 0x11C10060 bit8 saat registry → 0x20011
  set_ufs_config terdaftar atau tidak: tidak diketahui
  offline. Juga memengaruhi skip-erase format §3.
- sboot_state/lock_state unit anonim → kombinasi policy
  aktif tidak diketahui; peta §4 mencakup semua kombinasi.
- Rantai verifikasi image di bawah start_download
  0x8D18 / write_storage 0x35D4 (sparse, checksum,
  all-in-one/external sig) tidak dibedah tuntas run ini.
- Batas persis OTP/eFuse, isi struct rsc_info/cert,
  semantik 0x80005 stub dan 0x4000F baterai: nama/kelas
  saja, bukan audit batas.
- Perilaku storage ops 0x40064D00 per tipe (UFS/eMMC)
  dan thread write/read di bawah 0x35D4/0x38E0: di luar
  peta registry ini.
