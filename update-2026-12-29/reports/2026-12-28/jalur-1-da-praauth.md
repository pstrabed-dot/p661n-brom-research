# Jalur 1 — Bedah DA pra-auth: tabel perintah DA1, handler/transport DA2 pra-SLA, signature ekor DA2 (28 Des 2026)

Offline/read-only murni. Tidak ada HP disentuh, tidak ada patch/flash/tulis,
tidak ada tool berbayar dibypass. Usulan 24 Des yang belum dijalankan,
dikerjakan dari biner.

## 0. Bahan dan identitas biner (penting: dua keluarga DA berbeda)

| Biner | Ukuran | SHA-256 | Catatan |
|---|---|---|---|
| `MT6833_2.bin` (kontainer terbukti P661N) | 771152 | `fd05df0a…53d02` | DA1+DA2 di dalamnya yang benar-benar jalan di P661N |
| DA1 region kontainer (`da1_region.bin`, muat `0x200000`) | 334360 (`0x51A18`) | `df464021…749c8` | code `0x51918` + sig `0x100`; build 4 Nov 2024 |
| DA2 region kontainer (`da2_region.bin`, muat `0x40000000`) | 421980 (`0x6705C`) | `484627c1…fbb0` | code `0x66F5C` (421724) + sig `0x100` |
| `da-auth-2/MT6833_DA1.bin` (standalone) | 330088 | `8a276ace…a61d` | build **3 Nov 2020**, ekor 256B entropi tinggi (signature) |
| `da-auth-2/MT6833_DA2.bin` (standalone) | 411004 | `9a3a1588…7dd` | **tanpa signature** (lihat §3); pasangan hash DA1 standalone |
| `MT6833_2025_DA1/DA2.bin` | 335824 / 419964 | `0f9bda3b…` / `a218b7fd…` | pasangan hash lain |
| `MT6833_15_2025_DA1/DA2.bin`, `MT6833_Preloader_DA1/DA2.bin` | 337208/410108, 333080/410108 | `722bc214…`/`c1591cde…`, `3b495557…`/`c1591cde…` | DA2 15_2025 = Preloader_DA2 byte-identik |

Fakta pasangan (hitung ulang 28 Des): DA1 standalone memuat
SHA-256(DA2 standalone penuh) di offset file `0x3A5BC`; DA1 2025 memuat
SHA-256(DA2 2025 penuh) di `0x3B700`; DA1 terbukti memuat
SHA-256(DA2 terbukti code 421724B) = `d9556aff…f801` di offset DA1
`0x3B740` (VA `0x23B740`). Jadi tiap DA1 mengunci tepat satu DA2.

Konsekuensi identitas: vonis untuk P661N hanya sah dari pasangan
kontainer terbukti. Pasangan standalone adalah DA generik lama
(2020) — registrasi DA2-nya bahkan tanpa split SLA (§2.4) — dan
terhalang DA ARB/DAA di preloader P661N (vonis lama, tidak
dihidupkan lagi di sini). Ia dipakai hanya sebagai pembanding.

Offset di bawah: "off" = offset file region; VA DA1 = `0x200000`+off,
VA DA2 = `0x40000000`+off.

---

## 1. (a) Tabel perintah DA1 — enumerasi lengkap

### 1.1 Mekanisme registrasi dan dispatcher

- Fungsi registrasi DA1: VA `0x20A018` (off `0xA018`),
  `push {r3,lr}` lalu 22 panggilan registrasi **tanpa satu pun cabang
  kondisional** (disassembly penuh off `0xA018`–`0xA0D6`, literal pool
  off `0xA0D8`–`0xA170`). Tidak ada predikat build/SLA/efuse di fungsi ini.
- `register_major` VA `0x2030A8`: node 16B `{next, code, 0, handler}`,
  head di BSS `0x273DC4` (literal off `0x30EC`).
- `register_devctrl` VA `0x203100`: node 12B `{next, code, handler}`,
  head BSS `0x273DD0` (literal off `0x3140`).
- Dipanggil dari ekor DA_init: `bl 0x20A018` di VA `0x201880`
  (off `0x1880`), lalu notify host (`0x2037BC`), lalu command loop
  dispatcher major VA `0x2031FC` (off `0x31FC`). Urutan log string:
  "10.dagent_register_commands", "11.notify_host_DA_is_ready",
  "12.dagent_command_loop" (literal pool off `0x192C`–`0x1934`).
- Dispatcher major `0x2031FC`: recv 4B kode; jalan menyusuri registry;
  sentinel `0x10000` di ujung daftar → status `0xC0010003`
  (literal off `0x32F8`); cocok → kirim status 0 dulu, lalu
  `blx handler` di `0x2032B4`. Loop keluar bila kode `0x10007`
  (shutdown, literal off `0x3300`) atau state global `0x273DCC` == 3.
- Dispatcher devctrl VA `0x203154` (handler major `0x10009`): recv 4B
  subkode; sentinel `0xE0000` → `0xC0010004` (literal off `0x31EC`).
- **Error latch** (kedua dispatcher, sama seperti DA2): sesudah handler
  mengembalikan status dengan dua bit atas `11` dan
  `(status + 0x3FFEFFFD) mod 2^32 > 1`, latch global `0x273DC8` = 1
  (`0x2032C6`–`0x2032DE`). Pengecualian hitungan: `0xC0010003` → 0 dan
  `0xC0010004` → 1, keduanya tidak melatch. Sesudah latch: major hanya
  `0x10007`/`0x10009` yang dilayani (selain itu `0xC0010001`, literal
  off `0x3304`), devctrl hanya `0x40015` (literal off `0x31F4`) —
  kode yang **tidak terdaftar di DA1 maupun DA2**, jadi praktis semua
  devctrl tertutup sesudah satu error serius per sesi.

### 1.2 Tabel lengkap DA1 terbukti (22 entry, urutan registrasi)

Semua entry ini jalan **sebelum** cek hash DA2 dan tanpa auth apa pun —
DA1 memang tidak punya konsep auth; satu-satunya gerbang kriptografis
DA1 adalah hash DA2 di dalam `cmd_boot_to` itu sendiri.

| # | Kode | Handler VA (off) | Nama (string handler) | I/O host | Catatan |
|---|---|---|---|---|---|
| 1 | devctrl `0xE0000` | NULL | sentinel | — | tak dikenal → `0xC0010004` |
| 2 | major `0x10000` | `0x202310` (`0x2310`) | sentinel unsupported | kirim 4B `0xC0010003` | |
| 3 | major `0x10008` | `0x20233C` (`0x233C`) | `cmd_boot_to` | recv header `0x10`, recv blob ke `0x40000000` | hash SHA-256 atas blob vs tertanam `0x23B740`; mismatch → memset nol + `0xC0070004`; cocok → lompat `0x40000000`. Alamat header diabaikan (Carbonara mati, vonis lama) |
| 4 | major `0x10007` | `0x2024F0` (`0x24F0`) | `cmd_shutdown` | recv `0x1C` | mode host: async/dl-bit/home/fastboot (`iStack_20==2` → bit `0x10` "boot_up_to_fastboot_mode"); WDT/PMIC reset; tidak pernah kembali |
| 5 | major `0x1000A` | `0x202744` (`0x2744`) | `cmd_init_dram` | recv 4B len, recv blob len | blob EMI host → parser EMI (lihat §1.3) |
| 6 | major `0x10009` | `0x203154` (`0x3154`) | dispatcher devctrl | recv 4B subkode | |
| 7 | major `0x10011` | `0x202E74` (`0x2E74`) | `cmd_sram_write_test` | (recv `0x38` bila gerbang lolos) | **mati ganda**, lihat §1.3 |
| 8 | devctrl `0x40001` | `0x202B54` (`0x2B54`) | `devc_get_emmc_info` | kirim `0x68` | baca saja |
| 9 | devctrl `0x40004` | `0x202BE8` (`0x2BE8`) | `devc_get_ufs_info` | kirim `0xD0` | baca saja |
| 10 | devctrl `0x4000C` | `0x202AD8` (`0x2AD8`) | `devc_get_ram_info` | kirim `0x30` | baca saja |
| 11 | devctrl `0x40005` | `0x202A30` (`0x2A30`) | `devc_get_version` | kirim 3B `"1.0"` (literal off `0x2A64` → string off `0x3E85B`) | baca saja |
| 12 | devctrl `0x40007` | `0x202A6C` (`0x2A6C`) | `devc_get_packet_length` | kirim 8B | baca saja |
| 13 | devctrl `0x20002` | `0x202874` (`0x2874`) | `devc_set_battery_opt` | recv 4B | tulis config power `struct+0x20`, latch/release pkey |
| 14 | devctrl `0x20003` | `0x202974` (`0x2974`) | `devc_set_checksum_level` | recv 4B | simpan 1 word global |
| 15 | devctrl `0x20004` | `0x2029CC` (`0x29CC`) | `devc_set_reset_key` | recv 4B | simpan `struct+0x24`, panggil vtable+`0x10` |
| 16 | major `0x1000B` | `0x2026B4` (`0x26B4`) | `cmd_switch_usb_speed` | recv 4B | `speed & 0xFFFF`, `speed >> 16` ke driver USB; delay 100ms |
| 17 | devctrl `0x40009` | `0x20A180` (`0xA180`) | `devc_get_partition_tbl_catagory` | kirim 4B | baca saja |
| 18 | devctrl `0x4000A` | `0x202C7C` (`0x2C7C`) | `devc_get_connection_agent` | kirim string | "USB"/"UART" dari flag transport |
| 19 | devctrl `0xE0002` | `0x202D78` (`0x2D78`) | `devc_ctrl_ram_test` | recv `0x38`, kirim hasil `0x200` buffer | pattern-test DRAM, terclamp (§1.3) |
| 20 | devctrl `0x4000D` | `0x20A1D0` (`0xA1D0`) | `devc_get_chip_baseband` | kirim `0xC` | baca saja |
| 21 | devctrl `0x4000B` | `0x202CE8` (`0x2CE8`) | `devc_get_usb_speed` | kirim string | baca saja |
| 22 | devctrl `0x80007` | `0x202FC4` (`0x2FC4`) | `devc_ctrl_storage_life_cycle_check` | tanpa I/O host | panggil vtable storage `(dev,9,0,0,0,0,0)` |

Bukti nama: string nama handler di cluster off `0x4F88A`–`0x4F9C8`
(+ `0x5000F`/`0x5002F`), literal penunjuknya di pool masing-masing
handler (mis. `cmd_boot_to` literal off `0x24B4`, `cmd_init_dram`
off `0x2848`, `cmd_sram_write_test` off `0x2FA0`).

Yang **tidak ada** di DA1: read/write/format/upload data storage
(`cmd_write_data`/`cmd_read_data`/`cmd_format` string-nya ada di
binary off `0x3C232` dst. sebagai library bersama, tapi tidak ada
handler terdaftar dan tidak ada string nama handler-nya di cluster
DA1), peek/poke register, set_remote_sec_policy, set_external_signature
(string ada off `0x3CD99` tanpa xref literal — kode mati di DA1).

### 1.3 Handler DA1 yang berpotensi berbahaya — hasil audit

1. **`cmd_sram_write_test` (`0x10011`) — mati ganda, keyakinan tinggi.**
   Gerbang di awal handler: jalan hanya bila `sbc_enable==0 &&
   feature_enable!=0`. `sbc_enable` = `FUN_00238244` (off `0x38244`):
   bit1 register efuse/config. `feature_enable` = `FUN_00238D30`
   (off `0x38D30`): `movs r0,#0; bx lr` — **konstanta 0 di build ini**.
   Jadi handler selalu balas `0xC002000C` (literal off `0x2FB4`) +
   log "Security Boot Check is enable(%d) or the feature is
   disabled(%d)." (string off `0x3CEFE`), tanpa membaca input host.
   Andaipun hidup, isinya `check_parameter` (`0x2021A0`) +
   download-data (`0x201CFC`) ke base dari struct host `0x38` —
   primitif tulis yang memang sengaja dimatikan. Di P661N config
   `0x5` SBC aktif pula, jadi dua-duanya menutup.
2. **`devc_ctrl_ram_test` (`0xE0002`) — terclamp ke DRAM, bukan
   primitif alamat bebas.** Host kirim struct `0x38`
   {storage, section, start u64, size u64}; impl vtable+`0x10`
   (`0x238F70`+`0x10` → `0x233FA5`, fungsi `0x233FA4`) memvalidasi
   `start <= dram_size`, `size <= dram_size`, `start+size <= dram_size`
   (dram_size dari struct init_dram +`0x28`/`0x2C`) sebelum pattern
   test `FUN_00233EEC` per jendela mapping `0x40000000`/`0xC0000000`.
   Gagal validasi → "DRAM_Test_Failed, offset or length…" dan status
   error. Tidak bisa mencapai SRAM DA1 (`0x200000`) atau MMIO:
   alamat fisik = offset DRAM + basis jendela. Maksimum merusak isi
   DRAM (termasuk wilayah DA2 sebelum DA2 dimuat) — tidak ada
   keuntungan, hash boot_to tetap memeriksa image yang dikirim.
   Bila init_dram belum jalan, dram_size=0 → selalu gagal.
3. **`cmd_init_dram` (`0x1000A`) — satu-satunya parser blob besar
   pra-hash; ada sisa pertanyaan clamp, belum terbukti primitif.**
   Alur (`0x202744`): recv 4B `len` host → `malloc(len)`
   (`FUN_002097B4`); NULL → assert halt loop (`0x202780`–`0x202792`);
   memset 0; recv blob kapasitas `len` (transport menolak paket >
   kapasitas, §2.2); lalu **tanpa cek `len >= 0x70`** membaca
   `emi_count = *(buf+0x6C)` dan memanggil parser EMI
   `(**vtable)(buf+0x70, emi_count, hash_id, len-0x70)`.
   Host yang mengirim `len < 0x70` membuat baca OOB heap dan
   `len-0x70` underflow sebagai argumen panjang parser. Ini fakta
   kode; apakah parser EMI (`buf+0x70` dst.) menulis OOB secara
   terkendali **tidak dibedah tuntas di jalur ini** dan tidak ada
   bukti primitif. Konteks: blob EMI normal berasal dari preloader
   host-side; DRAM belum hidup saat ini, heap di SRAM. Dicatat
   sebagai gerbang tersisa kelas bug-parser, bukan celah terbukti.
   Status return recv juga diabaikan handler ini (dan kebanyakan
   handler) — paket pendek membuat sisa buffer nol (memset dulu).
4. **`cmd_boot_to` (`0x10008`) — panjang blob tanpa clamp DRAM.**
   Header `0x10` {addr u64 diabaikan, len, …}; recv ke `0x40000000`
   kapasitas = len header; transport hanya memeriksa
   paket ≤ kapasitas (keduanya host). Tidak ada cek len terhadap
   ukuran DRAM. Host bisa menulis melewati ujung DRAM ke wilayah
   unmapped/MMIO → crash/hang, bukan tulis alamat terkendali
   (basis tetap `0x40000000`). Sesudah recv, hash atas panjang paket
   aktual; mismatch → memset nol sepanjang len itu juga.
5. **`cmd_shutdown` (`0x10007`)** — reboot mode host termasuk
   fastboot bit, tapi itu jalur boot normal berikutnya (LK tetap
   harus hidup); bukan bypass. Sudah dikenal, bukan temuan baru.
6. Set battery/checksum/reset-key/switch-usb: 4B nilai ke struct
   driver masing-masing, tanpa alamat host. Get-*: kirim struct
   global tetap. Storage life cycle: tanpa input host.

**Vonis (a):** tidak ada entry kode-host tanpa cek hash yang memberi
tulis storage, tulis RAM alamat bebas, atau eksekusi kode host di DA1
terbukti. Semua 22 entry memang pra-auth (DA1 tidak punya auth), tapi
isinya info/setelan/init-DRAM/boot_to-terhash/shutdown, dan dua
kandidat tulis (`sram_write_test`, `ctrl_ram_test`) masing-masing
mati-konstanta dan terclamp-DRAM. Keyakinan tinggi untuk tabel dan
gerbang; sedang untuk sisa parser EMI (belum dibedah parsernya).

### 1.4 DA1 standalone (pembanding)

Registrasi di off `0x8E7x`–`0x8F3x` (literal pool off `0x8F3C`):
19 pasangan literal + 4 entry immediate = **23 entry**, sama persis
dengan DA1 terbukti **plus** devctrl `0x40010` →
`devc_check_rpmb_key_status` (handler `0x202CD4`, string nama off
`0x4E96A`, literal off `0x2D40`). Build 2020, pasangan DA2 tanpa SLA
split — tetap tidak bisa dipakai di P661N karena DA1-nya sendiri
terhalang DAA/ARB preloader (vonis lama). Bukan jalur hidup.

---

## 2. (b) DA2 pra-SLA: handler + transport

### 2.1 Registry pra-auth DA2 terbukti

Registrasi pra-auth `FUN_40011B68` (off `0x11B68`): sentinel devctrl
`0xE0000`→NULL, major `0x10000`→`0x40004920` (unsupported,
`0xC0010003`), major `0x10009`→dispatcher devctrl `0x400070B8`, dan
4 devctrl: `0x40013`→`0x40006890`, `0x2000B`→`0x40006950`,
`0x2000C`→`0x400067F0`, `0x40016`→`0x40006F54` (literal pool off
`0x11BB8`–`0x11BE0`). Registrasi besar `FUN_40011888` (off `0x11888`,
12 major `0x10001`–`0x1000F` + ±30 devctrl, literal off
`0x11A18`–`0x11B64`) hanya dari cabang sukses `sla_verify`
(`bl 0x40011888` di `0x400069D0`) atau cabang mati predikat SLA=0
(`0x40011BB0`; predikat `FUN_4004A974` konstanta 1). Ini menguatkan
laporan 24 Des, sekarang dengan enumerasi literal lengkap:
46 pasangan literal terdeteksi di DA2 terbukti (1 di antaranya
kebetulan data di pool sla_verify off `0x10A40`, bukan registrasi).

Dispatcher DA2 identik pola DA1: major `FUN_40007160`, devctrl
`FUN_400070B8`, error latch yang sama (latch BSS `0x400692EC`,
literal off `0x7260`/`0x7154`), devctrl pengecualian latch `0x40015`
(literal off `0x7158`) yang tidak terdaftar di mana pun.

**Konsekuensi operasional baru:** status gagal SLA
`0xC002004A` (dekripsi gagal, literal off `0x10C48`) / `0xC0020004`
(flag/hex gagal, literal off `0x10C4C`) melatch sesi — sesudah satu
percobaan `0x2000B` gagal, devctrl lain (termasuk `0x40013` dan
`0x2000B` ulang) dibalas `0xC0010001` sampai sesi DA diulang dari
awal. Satu percobaan SLA per sesi DA2. (Hitungan latch:
`0xC002004A + 0x3FFEFFFD = 0x10047 > 1`, bit atas `11`.)

### 2.2 Transport recv — clamp terbukti di lapisan paket

Rantai: handler → `param_1[0]` = wrapper `FUN_4000C06C`
(off `0xC06C`, statistik saja) → recv inti `FUN_4000729C`
(off `0x729C`) → low-level read vtable `0x40064C00`+`0x8`
(diisi init `FUN_40006F94`: USB `0x4001296D`, UART `0x40042CB5`).

Recv inti `0x4000729C`:
- Baca header 12B: {magic, type, length} ke buffer stack.
  Magic harus `0xFEEEEEEF` (literal off `0x7320`), selain itu
  status `0xC0010005` (literal off `0x7324`), payload tidak dibaca.
- **Clamp inti** di `0x400072DA`–`0x400072F0`:
  `ldr r1,[r5,#8]` (length host), `ldr.w r3,[r9]` (kapasitas dari
  handler), `cmp r3,r1; bcs` — bila kapasitas < length: status
  `0xC0010006` (literal off `0x7328`), **payload tidak dibaca sama
  sekali**. Bila lolos: `*kapasitas = length`, low-level read
  tepat `length` byte ke buffer handler.
- Low-level USB `FUN_4001296C` → loop `0x40012828`: baca **per byte**
  (`FUN_400127F8`) sampai `ptr == buf+length`, tidak pernah melewati
  length. Tidak ada salin paket utuh tanpa batas.

Jadi panjang host tidak bisa melewati kapasitas buffer handler di
lapisan transport. Sisa risiko bukan overflow transport, melainkan:
(1) payload yang ditolak (length > kapasitas) tertinggal di stream —
header berikutnya membaca payload sebagai header, magic mismatch,
sesi desync/wedged (DoS saja, pulih dengan sesi DA baru);
(2) handler yang mengabaikan status return recv (mayoritas) lalu
memproses buffer yang sudah di-memset-nol — perilaku deterministik,
bukan OOB; (3) parser di dalam handler atas isi blob (EMI di DA1,
RSA OAEP di DA2) — diaudit di §1.3 dan §2.3.

Send inti `FUN_4000732C`: header {magic,1,length} + payload,
tanpa clamp (panjang dari handler sendiri).

### 2.3 Empat handler pra-SLA — audit batas

1. **`0x40013` `devc_get_dev_fw_info` (`0x40006890`)** — tidak ada
   recv input host sama sekali. Alloc `0x200000`
   (`FUN_40011056(0x80,0x200000)` di `0x400068B8`), memset nol,
   `sla_get_random` (`0x40010974`) mengisi struct tetap `0x44`B
   di BSS `0x4006B7F0` {versi `0x10005`, random16, HRID16, HRID16,
   nol16}, salin `0x44` ke buffer, set flag `*0x4006B7EC=1`
   (`0x40010A20`), handler kirim `*len=0x44`, free. Cabang
   alternatif literal `DAT_40006948=0` mati. Koreksi kecil atas
   laporan 24 Des: field +`0x24` bukan hash 32B melainkan HRID
   16B kedua + 16B nol (`FUN_40012268` menulis 4 word saja).
   Tidak ada permukaan panjang host.
2. **`0x2000B` `devc_set_remote_sec_policy` (`0x40006950`)** —
   alloc `0x200000`, memset, recv kapasitas `0x200000`
   (`blx r3` di `0x400069A8`), lalu bila literal `DAT_40006A28==0`
   (ya, konstanta) dan predikat SLA=1: `sla_verify(buf, len_aktual)`
   di `0x400069C2`. Len aktual = panjang paket host ≤ `0x200000`
   (clamp transport). Di dalam `sla_verify` (`0x40010A4C`):
   - Modulus SLA 256B dari off `0x4FF38` (VA `0x4004FF38`, literal
     off `0x10C14`), eksponen 3B off `0x50038`.
   - Dekripsi `FUN_40048660(1,0,0,exp,3,mod,0x100,buf,len,len,&outlen)`:
     loop chunk `0x100`B (`0x40048698`–`0x400486FC`), tiap chunk
     OAEP-decrypt `FUN_40048518` output maks `0xBE`B ke temp
     `malloc(len)`; akumulasi output ≤ `len*0xBE/0x100 < len`,
     tidak overflow temp maupun copy-back. `len==0` ditolak di
     awal (`param_9/param_10==0` → error). Len bukan kelipatan
     `0x100`: chunk terakhir membaca nol sesudah blob di dalam
     alloc 2MB yang di-memset — dekripsi gagal, bukan OOB.
   - Gagal chunk mana pun: temp dibebaskan, buf di-memset-nol
     sepanjang len, error `0xC002004A`.
   - Sukses: plaintext di buf, `outlen` **diabaikan**; cek flag
     random, lalu banding `buf[8:0x48]` vs hex
     SHA-256(`buf[0:8]` || hex(SHA-256(HRID16-dup))) — mekanisme
     replay seunit laporan 24 Des tetap berlaku. Plaintext pendek
     dari OAEP sah tidak bisa dibuat tanpa kunci privat, jadi
     abaian outlen bukan celah yang bisa dipakai host.
   - Tidak ada parsing policy sebelum verify (vonis 24 Des utuh).
3. **`0x2000C` `devc_set_all_in_one_signature` (`0x400067F0`)** —
   alloc tetap `0x800000` sekali saja (flag BSS `0x400692E0`,
   panggilan kedua → `0xC0020042` literal off `0x688C` dan
   melatch sesi), memset, recv kapasitas `0x800000`
   (`blx r3` di `0x40006854`), simpan pointer/len global
   (`0x4006ED4C`/`0x4006EDEC`) untuk verifikasi image pasca-auth
   (konsumen literal di off `0x450A0`, `0x465B4`, `0x46608` dst.).
   Buffer tidak pernah dibebaskan. Panjang host terclamp transport;
   isi blob tidak diparse pra-SLA. Maksimum: host menghabiskan
   8MB heap sekali per sesi.
4. **`0x40016` SLA status (`0x40006F54`)** — kirim predikat
   `FUN_4004A974()` (=1) 4B, tanpa input host.

Sentinel `0x10000`/`0xE0000`: kirim status saja.

**Vonis (b):** tidak ada overflow/clamp-gap transport dan tidak ada
handler pra-SLA yang menulis ke alamat/panjang host di luar buffer
alloc-nya. Permukaan pra-SLA DA2 = 2 blob terclamp (2MB EMSG,
8MB all-in-one-signature sekali pakai) + 1 info keluar + 1 status.
Keyakinan tinggi. Temuan tambahan: satu percobaan SLA per sesi
akibat error latch (§2.1) — mengubah cara uji/replay harus
direncanakan, bukan membuka bypass.

### 2.4 DA2 standalone (pembanding)

Satu fungsi registrasi `0x40010688` (off `0x10688`) mendaftarkan
semua entry sekaligus (sentinel, major `0x10000`–`0x1000F` termasuk
`0x10008` boot_to dan `0x10009` devctrl, ±30 devctrl termasuk
`0x2000B`/`0x2000C`/`0x40013`, tanpa `0x40016`), hanya satu entry
kondisional predikat di `0x400107E4` (`bl 0x4004872C; cmp r0,#1`).
Tidak ada split pra/pasca-SLA. Ini DA generik lama; pasangannya
DA1 2020 terhalang di preloader P661N. Bukan jalur hidup, dan
memakai DA2 ini dengan DA1 terbukti mustahil karena hash DA1
mengunci DA2 terbukti (§0).

---

## 3. (c) Siapa memverifikasi 256 byte signature ekor DA2?

**Jawaban: tidak ada yang memverifikasinya di perangkat pada alur
stok P661N. Keyakinan tinggi.**

Bukti berlapis:

1. **Kontainer** `MT6833_2.bin`: entry DA2 di header file offset
   `0xA8`–`0xB8` = {offset `0x553F4`, size `0x6705C`, load
   `0x40000000`, code_size `0x66F5C`, sig_size `0x100`}. Entry DA1
   sama pola: size `0x51A18` = code `0x51918` + sig `0x100`.
   Signature adalah field kontainer, bukan bagian code.
2. **DA1 `cmd_boot_to` (`0x20233C`) hanya memeriksa hash.**
   Seluruh fungsi (off `0x233C`–`0x24AB`): recv header, recv blob
   ke `0x40000000`, SHA-256 `func_0x237FA4` atas panjang paket
   aktual, banding 32B ke tertanam `0x23B740`, mismatch → nolkan +
   `0xC0070004`, cocok → siapkan struct parameter → `blx 0x40000000`.
   Tidak ada panggilan RSA/verify, tidak ada pembacaan 256B ekor,
   tidak ada modulus di DA1 untuk itu. Hash tertanam =
   SHA-256(code 421724B) persis; SHA-256(code+sig) ≠ tertanam
   (hitung ulang §0). Maka host yang mengirim sig ikut serta
   **pasti gagal hash** — alur yang terbukti jalan di P661N
   mengirim code_size saja, signature tidak pernah sampai ke
   perangkat.
3. **Preloader** hanya menerima DA1 lewat send_da; DA2 tidak pernah
   dikirim ke preloader. Yang diverifikasi preloader (DAA, config
   `0x5` SBC+DAA) adalah DA1 — dan memang ekor DA1 terbukti
   256B entropi tinggi (254/256 byte nonzero, tail SHA-256
   `31b5e50e…`), konsisten signature RSA-2048. (Mekanisme persis
   verifikasi DA1 di preloader adalah inferensi dari config DAA +
   vonis lama, bukan dibedah ulang di jalur ini.)
4. **DA2 sendiri** tidak memeriksa ekornya: entry DA2 menerima
   struct parameter dari DA1 dan langsung init + registrasi
   pra-auth; wilayah sig bahkan tidak dimuat ke RAM (host tidak
   mengirimnya, §3.2). String verifikasi signature di DA2
   (`devc_set_external_signature` off `0x4FD52`, handler
   `0x40006784`; "Image signature verify failed" off `0x4C296`)
   adalah untuk image yang ditulis pasca-auth, bukan DA2 sendiri.
5. **Pembanding standalone memperkuat:** DA2 standalone/2025/
   15_2025/Preloader tidak punya signature sama sekali — 256B
   terakhirnya tabel data (21 byte nonzero, string `dtbo_a`/
   `dtbo_b` di tail offset +20/+52, identik di tiga varian
   berbeda kode) dan hash DA1 pasangannya atas **seluruh file**.
   DA1 standalone sebaliknya selalu berekor entropi tinggi.
   Pola konsisten: signature hanya bermakna untuk stage yang
   diserahkan ke preloader (DA1); signature DA2 di kontainer
   adalah kelengkapan format/host-tool (SPFT mungkin memeriksa
   di sisi host — di luar biner ini, tidak diklaim).

Konsekuensi: mengutak-atik 256B ekor DA2 tidak mengubah apa pun di
perangkat; yang mengunci DA2 adalah hash SHA-256 di DA1, dan yang
mengunci DA1 adalah DAA preloader. Tidak ada celah "sig tidak
dicek" yang bisa dipakai karena code-nya sendiri terhash penuh.

---

## 4. Vonis jalur 1

- **Hidup/mati:** jalur pra-auth DA **mati sebagai bypass** —
  belum terbukti ada primitif tulis/eksekusi pra-auth; yang ada
  hanya sisa pertanyaan parser EMI `cmd_init_dram` (len < `0x70`
  OOB read + underflow argumen) yang belum dibedah parsernya dan
  tidak boleh diklaim celah.
- **Apakah mengubah vonis lama?** Tidak. Menguatkan: hash DA1 penuh
  (24 Des), policy 0x2000B bukan policy (24 Des), peek/poke mati
  (24 Des), Carbonara mati. Baru: tabel DA1 lengkap 22 entry
  unconditional; `sram_write_test` mati konstanta feature=0;
  `ctrl_ram_test` terclamp DRAM; clamp transport paket terbukti
  (`0x400072DA`); chunking OAEP sla_verify aman dari overflow;
  satu percobaan SLA per sesi (error latch); signature ekor DA2
  tidak diverifikasi siapa pun di perangkat dan tidak pernah
  dikirim; DA standalone = pasangan generik 2020 tanpa split SLA,
  terhalang DAA/ARB + hash pasangan.
- **Gerbang tersisa:** (1) parser EMI init_dram atas blob pendek/
  cacat; (2) parser lain di handler DA1 (switch_usb, shutdown
  struct) — permukaan kecil; (3) bug di low-level USB byte-read
  `FUN_400127F8` belum dibedah; (4) EMSG replay seunit tetap
  satu-satunya pintu DA yang terbuka secara kode, syarat EMSG sah
  tertangkap (jalur 4).
- **Uji penentu termurah (offline, tanpa HP):** bedah parser EMI
  yang dipanggil `cmd_init_dram` (vtable di literal pool handler,
  callback `(**PTR)(buf+0x70, count, id, len-0x70)`) khusus
  perilaku len<`0x70`/count besar — murni statis di biner yang sama.
  Uji perangkat apa pun (mis. kirim DA standalone) **tidak**
  direkomendasikan dari jalur ini: vonis ARB/DAA sudah menutupnya
  dan batas tugas offline.
- **Risiko:** nol untuk laporan ini (read-only). Risiko bila sisa
  parser EMI dikejar ke perangkat tanpa bukti offline: crash sesi
  DA / desync transport; jangan sentuh unit acuan.
- **Keyakinan:** tinggi untuk tabel DA1/DA2, clamp transport,
  gerbang sram/ram-test, signature ekor; sedang untuk dampak
  parser EMI (fakta OOB-nya tinggi, eksploitasinya tidak tahu).
