# Fuzz/audit tuntas SEMUA handler DA1 P661N — 29 Des 2026

Offline/read-only. HP tidak disentuh, tidak ada payload dikirim ke
perangkat, tidak ada uji perangkat. Metode: disassembly Capstone 5.0.7
sendiri atas `da1_region.bin` (334360 B, sha256 `df464021…749c8`,
VA = off + `0x200000`), enumerasi registrasi ulang, audit per handler
+ callee blob, scan call-target otomatis. Emulasi angr: env angr di VM
hilang (ModuleNotFoundError, skrip lama `t2_sweep.py` tidak jalan);
hasil simbolik lama yang sah hanya EMI (CONFIRMED-SYMBOLIC 29 Nov).
Unicorn tidak terpasang di pytools. Jadi vonis run ini statis +
aritmetika batas, bukan eksekusi simbolik baru — dinyatakan apa adanya.

## 1. Enumerasi: 22 entry, terverifikasi ulang dari byte

Fungsi registrasi `0x20A018`–`0x20A0D6`: 21 `bl` + 1 tail `b`
ke register_major `0x2030A8` / register_devctrl `0x203100`, tanpa
cabang kondisional. Semua handler pra-auth (DA1 tidak punya auth);
gerbang kriptografis satu-satunya hash DA2 di `cmd_boot_to`.

| Kode | Handler VA | Input host | Vonis |
|---|---|---|---|
| devctrl `0xE0000` | NULL sentinel | — | mati (tak dikenal `0xC0010004`) |
| major `0x10000` | `0x202310` sentinel | — | bersih (kirim status) |
| major `0x10008` | `0x20233C` cmd_boot_to | header `0x10` + blob len host ke `0x40000000` | curigana-DoS saja (§2) |
| major `0x10007` | `0x2024F0` cmd_shutdown | struct `0x1C` | bersih (§2) |
| major `0x1000A` | `0x202744` cmd_init_dram | len + blob EMI | curigana-DoS, bug nyata bukan bypass (laporan EMI 29 Des) |
| major `0x10009` | `0x203154` dispatcher devctrl | subkode 4B | bersih |
| major `0x10011` | `0x202E74` cmd_sram_write_test | struct `0x38` bila gerbang lolos | **mati ganda** (§2) |
| devctrl `0x40001` | `0x202B54` get_emmc_info | — kirim `0x68` | bersih |
| devctrl `0x40004` | `0x202BE8` get_ufs_info | — kirim `0xD0` | bersih |
| devctrl `0x4000C` | `0x202AD8` get_ram_info | — kirim `0x30` | bersih |
| devctrl `0x40005` | `0x202A30` get_version | — kirim 3B | bersih |
| devctrl `0x40007` | `0x202A6C` get_packet_length | — kirim 8B | bersih |
| devctrl `0x20002` | `0x202874` set_battery_opt | 4B | bersih |
| devctrl `0x20003` | `0x202974` set_checksum_level | 4B | bersih |
| devctrl `0x20004` | `0x2029CC` set_reset_key | 4B | bersih |
| major `0x1000B` | `0x2026B4` switch_usb_speed | 4B | bersih |
| devctrl `0x40009` | `0x20A180` get_partition_tbl_cat | — kirim 4B konstanta `0x64` | bersih |
| devctrl `0x4000A` | `0x202C7C` get_connection_agent | — kirim string | bersih |
| devctrl `0xE0002` | `0x202D78` ctrl_ram_test | struct `0x38` | bersih-terclamp (§2) |
| devctrl `0x4000D` | `0x20A1D0` get_chip_baseband | — kirim `0xC` | bersih |
| devctrl `0x4000B` | `0x202CE8` get_usb_speed | — kirim string | bersih |
| devctrl `0x80007` | `0x202FC4` storage_life_cycle | tanpa I/O host | bersih |

Cakupan: 22/22 entry terdaftar diaudit badannya; callee blob diaudit
(ram_test impl `0x233FA4`, check_parameter `0x2021A0`, download_data
`0x201CFC`, parser/apply EMI, recv core `0x20330C`). Library bersama
tak terdaftar (write/read/format data) tidak terjangkau dispatcher.

## 2. Bukti per kelompok

**Transport recv DA1 (fondasi semua handler) — clamp terbukti sendiri.**
Recv core `0x20330C`: baca header 12B, magic harus `0xFEEEEEEF`
(literal `0x203390`) selain itu `0xC0010005` payload tak dibaca;
`0x20334A`–`0x203360`: `cmp kapasitas, length; bhs` — kapasitas <
length → `0xC0010006`, payload tidak dibaca. Length host tidak bisa
melewati kapasitas buffer handler. Paket ditolak tertinggal di stream
→ desync sesi (DoS, pulih sesi baru).

**Get-* (9 handler) — bersih.** Nol recv. Kirim struct global tetap
panjang konstanta (`0x68/0xD0/0x30/3/8/4/0xC`) atau string rodata via
strlen `0x209C6C` atas string tetap (connection_agent, usb_speed —
pilihan string dari flag/nilai driver, bukan host). get_chip_baseband
membaca halfword MMIO `0x8000000..0x800000C` ke struct global
`0x271084`, kirim `0xC`. Tidak ada panjang/alamat host.

**Set-* + switch_usb (4 handler) — bersih.** Pola identik: recv
kapasitas 4 ke stack (`blx [chan]`), simpan 1 word ke global tetap
(`0x2713C0+0x20/+0/+0x24`), panggil vtable tetap. switch_usb:
`uxth` + `>>16` ke driver USB, delay 100 ms, nilai 0 diganti
`0xE8D2001`. Nilai host tidak pernah jadi alamat/panjang/pointer.

**cmd_shutdown — bersih.** Struct `0x1C` stack; field dibandingkan
`==1/==2` saja membentuk bitmask reboot (termasuk fastboot `0x10`);
halfword `sp+0x18` ke vtable PMIC; loop delay tak berujung. Tidak ada
salin/loop berpanjang host. Jalur boot normal, LK tetap harus hidup.

**cmd_sram_write_test — mati ganda, terverifikasi ulang.**
`0x202E80` sbc_get `0x238244` = bit1 reg `0x11C10060`;
`0x202E86` feat_get `0x238D30` = `movs r0,#0; bx lr` konstanta 0.
Syarat `sbc==0 && feat!=0` (`0x202EB6`/`0x202EB8`) tak pernah lolos
di build ini → balas `0xC002000C` tanpa membaca input host. Isi mati
di belakangnya pun tergerbang check_parameter `0x2021A0`: storage/
section harus cocok tabel info, dan `start+size` divalidasi 64-bit
terhadap kapasitas region (`0x20226A`–`0x202286`) sebelum
download_data `0x201CFC`. Primitif tulis yang sengaja dimatikan dua lapis.

**ctrl_ram_test — bersih-terclamp.** Recv struct `0x38` stack,
alloc tetap `0x200`, memset `0x200`. Impl `0x233FA4` validasi 64-bit
sebelum pattern: `start<=dram_size`, `size<=dram_size`,
`dram_size-size>=start` (`0x233FB4`–`0x233FD6`, dram_size struct
`0x271140+0x28`), gagal → error tanpa pattern. Alamat fisik =
offset DRAM + jendela `0x40000000`, tak bisa ke SRAM DA1/MMIO.
size=0: end=start-1, loop langsung keluar (`0x234060`–`0x234066`).
Hasil ditulis sprintf `0x209C08` ke buffer `0x200` yang di-memset
dulu; handler kirim strlen-nya — format string tetap, bukan host.
Maksimum merusak isi DRAM; hash boot_to tetap memeriksa image.

**cmd_boot_to — curigana-DoS saja.** Header `0x10`, len host tanpa
clamp DRAM, recv ke basis tetap `0x40000000` (alamat header diabaikan).
Len melewati DRAM → tulis unmapped/MMIO → crash, basis tak terkendali.
SHA-256 `0x237FA4` atas panjang aktual, banding byte-per-byte ke
tertanam `0x23B740`; mismatch → memset nol sepanjang len + error;
cocok → lompat `0x40000000`. Tidak ada jalan eksekusi tanpa preimage
hash DA2. Len=0: hash kosong mismatch, memset 0.

**cmd_init_dram — bug nyata, bukan bypass** (detail laporan
alternatif-da1-emi.md): OOB read parser count≤30 abaikan len,
wrap allocator len≥`0xFFFFFFF4`→chunk `0xC` terpotong memset
raksasa sebelum recv, vtable tetap `0x238F70`, buffer tak di-free.
Run ini tambahan taint scan kasar apply `0x233CE0` + init DRAM
`0x230870`: apply hanya simpan pointer/count global lalu panggil
init; store di jendela init ke struct/MMIO basis literal/global,
nilai dari record = konfigurasi DRAM sah yang memang boleh dikirim
host lewat blob legit. Tidak ditemukan store beralamat dari record.
Taint tuntas per-field tidak dilakukan (batas dinyatakan).

**storage_life_cycle — bersih.** Tanpa I/O host; vtable storage
`(dev,9,0,0,0,0,0)` argumen konstanta.

**Dispatcher** major `0x2031FC` + devctrl `0x203154`: recv kode 4B
kapasitas tetap, jalan linked-list registry, sentinel, error latch
`0x273DC8` (satu error serius → hanya shutdown/devctrl `0x40015`
tak terdaftar yang tersisa). Handler dipanggil `blx` dari node
registry, bukan dari input host.

## 3. Target yang dicari: tidak ditemukan

- Primitif tulis memori alamat host: **tidak ada** (satu-satunya
  kandidat sram_write_test mati konstanta; ram_test terclamp DRAM;
  boot_to basis tetap+terhash; init_dram tulis nol tak terkendali
  terpotong fault).
- Kontrol aliran host: **tidak ada** (semua blx dari vtable/registry/
  channel tetap; tidak ada pointer blob didereferensi sebagai kode).
- Baca storage pra-SLA: **tidak ada** (DA1 nol handler storage data;
  get_* hanya struct info global).

## 4. Sisa tidak-tahu (jujur)

1. Low-level USB byte-read di bawah recv core (vtable `0x238E98+8`)
   tidak dibedah byte-per-byte run ini; clamp-nya di lapisan paket.
2. Taint per-field init DRAM `0x230870` dan turunannya belum tuntas;
   scan store kasar saja.
3. Perilaku fault handler saat memset/boot_to menabrak unmapped.
4. Emulasi simbolik baru tidak jalan (env angr hilang); vonis statis.
   Skrip sweep lama ada tapi label handler-nya sebagian tertukar dan
   hasilnya tidak tercatat — tidak dipakai sebagai bukti.

Keempatnya kelas DoS/konfigurasi-DRAM-sah, tidak ada yang terlihat
menuju SLA DA2. Uji perangkat tidak direkomendasikan dari permukaan ini.

## Vonis

Permukaan DA1 **tertutup**: 22/22 entry terdaftar diaudit, tidak ada
kandidat baru. Dua bug lama (EMI OOB/wrap) tetap DoS. DA1 tidak
memberi tulis storage, tulis RAM bebas, eksekusi host, atau baca
storage sebelum SLA. Alternatif gratis tidak lahir dari DA1.
