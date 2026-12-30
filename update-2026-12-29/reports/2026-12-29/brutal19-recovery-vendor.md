# Brutal19 sudut C — Parser sisa recovery + modul vendor/DTB P661N

29 Des 2026. Offline murni, analisis statis. **Tidak eksekusi binary, tidak
flash, tidak sentuh HP, tidak kirim pesan, tidak tulis PoC/payload.**
Unit brick anonim. Titik berangkat: brutal10/11/13/14/15/16/18 folder sama,
khususnya sisa brutal16 O4 (parser sisa recovery) + O5 (modul vendor/DTB).
Konteks yang tidak diulang sebagai temuan: recovery vendor_boot V571,
sideload hanya full OTA resmi, `.map` SD taint pra-signature (overflow
gugur brutal15), kernel 5.10.209 parser VFAT/exFAT/FUSE/MMC/USB/HID,
exFAT CVE-2025-38206 ENOMEM-gated, GPT CVE-2026-143295 same-disk,
UVC/HID bersyarat host.

## 0. Vonis ringkas

1. **Tidak ada rantai baru ke tulis partisi tanpa signature.** Semua parser
   sisa yang dibedah putaran ini berada di salah satu dari tiga posisi:
   (a) pasca whole-file signature paket (zip/metadata/payload/proto/op),
   (b) taint state persisten yang hanya bisa dibuat OTA sah sebelumnya
   (snapshot/COW `/metadata/ota`, metadata super liblp, FEC/verity di
   partisi target), atau (c) taint host/SD sempit dengan cek rentang
   terbukti di instruksi (transport minadbd, FUSE opcode, argumen wipe).
2. **Crash/leak saja bukan rantai — dinyatakan tegas.** Kalaupun ada bug
   parser yang belum ditemukan di permukaan (c), hasil maksimal yang
   terbukti dari struktur kodenya adalah crash proses recovery/minadbd,
   reboot, atau baca-oracle terbatas. Tidak ada jalur dari crash itu ke
   `write` partisi: proses yang crash tidak memegang fd tulis partisi
   target, dispatcher tidak punya service tulis bebas, dan gerbang
   signature berada di proses/fungsi sesudah parser tersebut. Mengklaim
   rantai butuh bukti kontrol aliran + primitif tulis; nol bukti itu
   ditemukan, dan laporan ini tidak menyusunnya.
3. **Sisa brutal13 §10 yang kini tertutup sebagai peta:** batas
   max_payload/version minadbd (angka persis §3.1), format argumen
   rescue-wipe (§3.2), opcode FUSE per-op (§3.3), setter/penentu byte
   mandatory metadata signature (§4.1), snapuserd/COW (§5), liblp/FEC
   posisi taint (§4.3), DLC/TKV/tranfs/`/sdcard_dev2` (§6), inventaris
   modul vendor + status signature modul (§7), DTB penuh node
   usb/mmc/otg/meta (§8).
4. **Temuan vendor yang layak dicatat, bukan celah:** 189/197 modul dimuat
   di recovery, **0/197 bertanda tangan modul** (`~Module signature
   appended~` absen semua) dan `CONFIG_MODULE_SIG` tidak set (brutal14)
   — tetapi satu-satunya pemuat adalah init dari ramdisk rantai boot
   bertanda tangan; tidak ada jalur muat `.ko` dari SD/host. Modul tes
   (`iommu_test`, `emi-mpu-test`, `tran_auto_test`, `spi_slave`,
   `meta` USB gadget pabrik) ikut dimuat di recovery; antarmukanya
   sysfs/proc/gadget yang tidak terinstansiasi konfigurasi recovery.
5. Peluang unbrick gratis **tidak berubah**. Putaran ini menutup peta,
   tidak menambah jalur hidup.

## 1. Bahan dan hash (dihitung ulang sesi ini)

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `vendor_boot_141_inys.img` (V571) | 67.108.864 | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| `bootv612_137_q506.img` (kernel 5.10.209) | 41.943.040 | `d5aec591b6feb410cfcde31186a50b7f1b8ac38fbe4d6d7f842b0729a5bf2845` |
| ramdisk LZ4 di vendor_boot `0x1000` | 24.367.067 | `8e572b097d6d38d12dca8c6df7e821236c05f529b0a8a93da7cbfd14bfa55a44` |
| cpio hasil bongkar (689 entri) | 61.816.576 | `8eb0765e483c44bc3854ecfc5bc39577b45cdf316ac486b76859e2d99eadb55c` |
| DTB di vendor_boot `0x173e000` | 191.487 | `27b75872edc8bbc71497014beabdf558261b7a7512e937e39dfe4632a76e3277` |
| `system/bin/minadbd` | 198.704 | `ff594cc65d2a5c3cedc16115c6c230c6f12433654ab97b5b7068512bbccb6d9f` |
| `system/bin/recovery` | 1.859.120 | `000e58443768d3e1a518776f71d3822ea26b541ea7886b682164f8195411b615` |
| `system/bin/update_engine_sideload` | 2.228.096 | `1af9a2bec86002bde5b9a657200582559234d4bff4c6c611ec9e1405cb243c34` |
| `system/bin/snapuserd` | 848.360 | `02372181903837571599e19d8d8b7ad24727c2c54f2a3d2d02971d65578fa073` |
| `system/lib64/liblp.so` | — | `524e991935c7adb9631aa71236ca29d2008f021e60a8e2a2c6bd1ba73318916e` |
| `system/lib64/libfec.so` | — | `da1be2a93d3e17c62dc54b6c68031e2c7b38df70b883b574098fce71bf5186b9` |
| `system/lib64/libfusesideload.so` | 52.984 | `851a03beed27312e923061e5f200353f0a14b572a6b694b801ca424edcd82701` |
| `system/lib64/libziparchive.so` | 79.768 | `0e0b6a6b1d34aab681bb562c1d468b44e3c50d9af8c2a99c8507b1307d1337e5` |
| `system/lib64/libfs_mgr.so` | 526.296 | `104aa6d7a5f7942612926ce57eff90225d23b505a2c97529e452ac6c73f29b7e` |

Semua cocok brutal10/13/14/18. Header vendor_boot v4: page 4096,
header_size 2128, kernel_addr `0x40080000`, ramdisk_addr `0x51100000`,
dtb_size 191.487, dtb_addr `0x47c80000`, cmdline `bootopt=64S3,32N2,64N2`,
tabel ramdisk 1 entri type 1. Offset di laporan ini = VA PIE = offset
file, kecuali snapuserd: VA = offset file + `0x200000` (LOAD pertama
`0x200000`), dinyatakan eksplisit di §5. Simbol dari MiniDebugInfo
(`.gnu_debugdata`) diekstrak statis; scratch di `brutal19-work/`
(`syms-*.txt`, `dtb.dts`, disassembly per fungsi).

## 2. Peta gerbang (kerangka vonis)

```
host USB ── musb gadget/FunctionFS ── minadbd transport (cek §3.1)
                                        └─ dispatcher allowlist (brutal13 §3.2)
                                             ├─ reboot:{4 target}
                                             ├─ sideload-host:/rescue-install: ─┐
                                             ├─ rescue-getprop: (oracle baca)   │
                                             └─ rescue-wipe:userdata:<n> (§3.2) │
SD ── mtk-mmc/exFAT kernel ── picker ── .zip/.map ── FUSE (§3.3) ───────────────┤
                                                                               ▼
                                          /sideload/package.zip
                                          InstallPackage: verify_package
                                          (whole-file sig vs otacerts)
                                               │ lolos saja
                                               ▼
                                          metadata teks + metadata.pb (SPL)
                                          payload_properties.txt → --headers
                                               ▼
                                          update_engine_sideload:
                                          header CrAU → metadata signature
                                          (§4.1) → proto manifest → per-op
                                          hash → decompress → tulis extent
                                          slot target (§4.2)
state persisten (bukan host/SD): /metadata/ota snapshot/COW (§5),
metadata super liblp (§4.3), BCB/misc (brutal18), loan/anti-crack
(brutal10/13), tkv/tranfs (§6)
```

Setiap parser di bawah dinilai dari posisinya di peta ini. Parser yang
berada sesudah `verify_package` tidak bisa menjadi bypass signature
tanpa bug yang mengubah aliran kontrol proses recovery itu sendiri —
dan tidak ada bukti bug semacam itu di bedah ini.

## 3. minadbd + FUSE: sisa permukaan host pra-signature

### 3.1 Transport: angka batas persis (menutup brutal13 §10.4 sebagian)

- `check_header` `0x1d1f0`: magic `[pkt]` harus komplemen `[pkt+0x14]`
  (`mvn`+`cmp` `0x1d214–0x1d224`); `data_length` `[pkt+0xc]` dibandingkan
  unsigned terhadap `transport.max_payload` `[transport+0x118]`
  (`cmp x9,x8; b.hs` `0x1d22c–0x1d234`) — lebih besar ditolak.
- `atransport::update_version` `0x1c8c0`, dipanggil dari cabang CNXN
  `handle_packet` di `0x12654`: `version = min(host_version, 0x01000001)`
  (`cmp/csel lt` `0x1c8c4–0x1c8cc`), `max_payload = min(host_arg1,
  0x100000)` 1 MiB unsigned (`cmp x2,#0x100,lsl#12; csel lo`
  `0x1c8d0–0x1c8dc`), disimpan `[+0x110]`/`[+0x118]`. Jadi host tidak
  bisa menaikkan batas payload melewati 1 MiB lewat CNXN; ia hanya bisa
  menurunkannya.
- `send_connect` `0x119d4`: template paket di `.rodata 0x8658` =
  `CNXN, 0x01000001, 0x3` (max_payload yang diiklankan perangkat =
  `0x3`?? dibaca apa adanya: field ketiga template `0x00000003`;
  nilai efektif yang dipakai cek adalah hasil `update_version` di
  atas, bukan template ini — dicatat sebagai observasi, tidak
  disimpulkan lebih jauh). Banner keluar dibatasi: panjang string
  koneksi `> 0x1000` memicu log `Connection banner is too long`
  (`cmp x8,#1,lsl#12; b.ls` `0x11a60–0x11a64`, string `0x7b6e`).
- `parse_banner` `0x11c1c` (0x990 B): tokenisasi `features=`; string
  fitur yang ada di binary hanya keluarga sendrecv/fixed_push
  (`sendrecv_v2` `0x653a`, `sendrecv_v2_lz4` `0x6807`,
  `sendrecv_v2_brotli` `0x77cf`, `sendrecv_v2_zstd` `0x7f42`,
  `sendrecv_v2_dry_run_send` `0x754a`, `fixed_push_mkdir` `0x858e`,
  `fixed_push_symlink_timestamp` `0x6db0`). Fitur ini milik jalur sync
  adbd penuh; dispatcher minadbd (brutal13 §3.2) tidak membuka service
  sync/shell, jadi negosiasi fitur tidak membuka permukaan baru di
  mode sideload/rescue. **Keyakinan: tinggi** untuk batas angka;
  perilaku runtime fitur tidak diuji perangkat.

Vonis §3.1: parser transport host pra-auth nyata tetapi sempit dan
berbatas terbukti. Crash di sini = minadbd mati, bukan tulis partisi.

### 3.2 `rescue-wipe:` format persis (menutup brutal13 §3.2)

`WipeDeviceService` `0xe9d4` (0x390 B):

- Argumen di-split `:` (konstruksi string `0x3a02` di `0xea08`,
  `Split` PLT `0xea28`); hasil wajib tepat 2 token (ukuran vector
  `0x30` dicek `cmp x8,#0x30; b.ne` `0xea44–0xea48`), selain itu
  `Failed to parse wipe device command arguments` `0x7446`.
- Token 0 wajib persis `userdata`: panjang 8 (`cmp x8,#8` `0xea60`)
  + `compare` terhadap string `0x65eb` (`0xea68–0xea80`). Token lain
  (termasuk nama partisi lain) ditolak.
- Token 1 diparse `ParseUint` (`0xfef0` dipanggil `0xeaac`), wajib
  sukses dan nilai `>= 8` (`cmp x8,#8; b.lo` `0xeab4–0xeab8`), selain
  itu `Failed to parse wipe device message size in` `0x7eb7`. Nilai
  itu ukuran pesan balasan (padding), bukan ukuran wipe.
- Lalu `WriteCommandToFd(8, socket_fd)` `0xeac8–0xeacc`,
  `WaitForCommandStatus` `0xeadc`, balasan `DONEDONE`/`FAILFAIL`
  8 byte + padding sampai ukuran token 1 (`0xeae4–0xebec`).

Jadi host di mode rescue hanya bisa meminta wipe userdata (di belakang
gerbang loan brutal10, dan mode rescue sendiri ditentukan recovery
saat fork, bukan host). Tidak ada varian wipe partisi lain. **Keyakinan:
tinggi** (instruksi langsung).

### 3.3 FUSE sideload per-opcode (menutup brutal13 §10.3 sebagian)

`run_fuse_sideload` lib `0x619c` (salinan minadbd `0x2a240`): sesudah
cek header minimum `cmp x0,#0x27; b.ls` `0x64d0–0x64d4` dan rentang
opcode `sub w8,w2,#1; cmp w8,#0x19; b.hi` `0x64dc–0x64e4`, dispatch
lewat jump table halfword di `.rodata 0x3a78` (basis `0x64fc`).
Hasil dekode 26 opcode:

| Opcode FUSE | Handler | Perilaku terbukti |
|---|---|---|
| 1 LOOKUP | `0x64fc` | nama dibandingkan; hanya `package.zip`/`exit` yang dikenal (satu file virtual, brutal13 §4.1) |
| 3 GETATTR | `0x66ac` | nodeid dibedakan 1/2/3 (`cmp x8,#3/#2/#1` `0x66c0–0x66dc`), selain itu error `-2` di `0x6714` |
| 14 OPEN | `0x6690` | nodeid 2 diterima, 3 → error khusus, selain itu `-2` (`0x6690–0x66a4`) |
| 15 READ | `0x654c` | nodeid wajib 2 (`cmp x8,#2` `0x6550`); offset/size → `fetch_block` `0x6c88`, sisa blok dihitung `msub` `0x65a4`, baca lintas blok mengambil blok berikut `0x65d0–0x65dc` |
| 18 RELEASE | `0x6af0` | balas sukses tanpa aksi |
| 25 FLUSH | `0x6af0` | sama |
| 26 INIT | `0x6600` | major wajib 7, minor `>5` (`cmp w1,#7` `0x6608`, `cmp w2,#5; b.ls` `0x6610–0x6614`), minor di-cap `0x21`, balasan versi dibatasi `0x17` (`0x6634–0x6640`) |
| 2,4–13,16,17,19–24 | `0x6b28` | `unknown fuse request opcode %d` — ditolak |

Tidak ada opcode tulis (WRITE=16, CREATE, SETATTR, dll semua ke
penolakan). Server FUSE ini read-only secara konstruksi; taint kernel
FUSE tetap tidak langsung seperti vonis brutal14 §5. Batas
offset/length READ diteruskan ke `fetch_block`/provider yang sudah
divonis brutal13 §4.1 + brutal15 (block 4096–4 MiB, hash blok ekstra,
range `.map` tervalidasi). **Keyakinan: tinggi** untuk enumerasi
opcode; cek per-field READ tidak diaudit ulang baris-per-baris di sini
karena sudah dicakup brutal15.

## 4. update_engine_sideload + metadata OTA

### 4.1 Byte mandatory metadata signature: penentunya (menutup brutal13 §7.1)

Brutal13 menemukan cabang di `0xedd08`: byte `[payload+0x70]` menentukan
apakah kegagalan validasi metadata signature fatal atau diabaikan
(`Ignoring metadata signature validation failures` `0x24224`).
Sesi ini:

- Scan seluruh `.text` update_engine untuk `strb …, [#0x70]`: hanya
  empat, dan tidak satu pun setter byte ini pada objek payload
  (`0xe4190` inisialisasi nol objek lain, `0xfe4bc` field
  `PartitionWriter` ctor `0xfe498`, dua di wilayah protobuf
  `0x1e1418/0x1e194c`). Jadi byte itu bukan ditulis sebagai bool
  terpisah.
- Layout `InstallPlan::Payload` dari copy-ctor `0xcd51c`: vector di
  `+0x00`, qword di `+0x18`, string `+0x28`, vector `+0x40`, u32
  `+0x58`, string `+0x60`, string `+0x78`, bool `+0x90`. Offset
  `+0x70` adalah word ketiga string di `+0x60` (kapasitas heap
  libc++ / data SSO). String itu terisi dari header `METADATA_HASH`
  (tabel pointer `.data.rel.ro`: `FILE_SIZE` `0x272b1`→ptr `0x20dbf8`,
  `FILE_HASH` `0x272bb`→`0x20dc00`, `METADATA_SIZE` `0x272c5`→
  `0x20dc08`, `METADATA_HASH` `0x272d3`→`0x20dc58`, otacerts
  `0x26fee`→`0x20dcc0`). Hash base64 SHA-256 (44 char) selalu heap,
  kapasitas ≥44 → byte `+0x70` bukan nol → mandatory. Header absen →
  string kosong → byte nol → cabang ignoring.
- Artinya cabang ignoring hanya tercapai bila `payload_properties.txt`
  paket tidak membawa `METADATA_HASH`. Pada jalur sah itu berarti paket
  tidak lengkap — dan paket itu tetap harus lolos whole-file signature
  sebelum `payload_properties.txt` dibaca (brutal13 §6), operation hash
  per-op, dan signature payload akhir. Menghilangkan `METADATA_HASH`
  dari paket resmi merusak whole-file signature-nya sendiri.

**Keyakinan: sedang-tinggi** — layout + scan setter terbukti; pemetaan
persis string `+0x60` = metadata_hash adalah inferensi dari tabel
header + urutan field, bukan nama simbol. Kesimpulan gerbangnya tidak
bergantung pada inferensi itu: sumber header tetap isi zip pasca-signature.

### 4.2 Extent/op: batas yang ada

- `ValidateManifest` `0xeed40`, `ParseManifestPartitions` `0xef288`,
  `ValidateOperationHash` `0xf066c` — urutan hash-sebelum-decompress
  sudah terbukti brutal13 §7.2 (`0xee2cc` sebelum Perform*).
- Cek extent di kode statis: `Extent at location` `0x14aab` +
  `exceeds maximum block count` `0x117c9` (xref `0x1d66f0`/`0x121060`,
  wilayah extent_utils), `has zero extents` `0x1330a` (xref
  `0x1d5c10`), `operation.dst_length() % block_size_ == 0` `0x1fb24`,
  `operation.src_length() % block_size_ == 0` `0xee49`,
  `Extents are being received out-of-order` `0x1ddbd`.
- Tulis extent dibatasi fd partisi target yang dibuka
  `PartitionWriter` dari nama partisi manifest yang sudah dipetakan ke
  slot target/dynamic partition; extent di luar ukuran partisi gagal
  di tulis/`pwrite`, bukan menulis partisi tetangga (fd terpisah per
  partisi). Ini pernyataan struktur, bukan audit baris-per-baris
  `DirectExtentWriter::Write` `0xf676c`.

Vonis: manifest/op adalah taint **paket resmi** (pasca dua signature).
Bug di sini, kalaupun ada, butuh paket bertanda tangan untuk
menjangkaunya — bukan jalur tanpa signature. **Keyakinan: tinggi**
untuk posisi gerbang, **sedang** untuk kelengkapan cek extent.

### 4.3 liblp + libfec: taint state, bukan paket/host

- `liblp.so`: `ParseGeometry` `0x1ea98`, `ParseMetadata` (internal)
  `0x1f264`, `ReadMetadata` `0x20364`, `ValidateMetadataRegion`
  `0x25e5c`. String validasi: `Logical partition metadata has invalid
  magic value` `0x9d29`, `invalid slot count` `0xa0aa`, `invalid
  extent table entry size` `0xa11e`, `invalid partition table entry
  size` `0xa567`, `invalid group table entry size` `0xa3f9`,
  `Extent table entry is out of bounds` `0x9c17`, `Partition
  references invalid extent` `0xa62b`, `Extents must appear in
  increasing order` `0x9f77`, `Logical partition has invalid extent
  list` `0x9e1d`, `bytes; integer overflow` `0xa334`, checksum SHA-256
  (`SHA256_Init/Update/Final` diimpor, `fs_mgr::SHA256` `0x7797`).
  Sumber byte: metadata di awal partisi `super` (state persisten
  hasil flash/OTA sebelumnya), dibaca recovery/update_engine/fastbootd
  (ketiganya NEEDED `liblp.so`). Host/SD tidak bisa menulis metadata
  super dari recovery tanpa jalur tulis yang justru sedang dicari —
  lingkaran tertutup. Metadata baru yang ditulis update_engine
  diturunkan dari manifest paket resmi + metadata lama
  (`MetadataBuilder::NewForUpdate` `0x10fc0`,
  `VerifyExtentsAgainstSourceMetadata` `0x165b0`).
- `libfec.so`: `fec_open` `0x783c`, `verity_parse_header` `0xb1f4`,
  `validate_header` `0xb548`, `parse_table` `0xb6b0`,
  `parse_ecc_header` `0x7ef8`, `parse_avb_image` `0xd198`,
  `avb_vbmeta_image_verify` `0xf2ec`, `avb_rsa_verify` `0xfb98`.
  Konsumen: update_engine_sideload + libfs_mgr (NEEDED keduanya).
  Sumber byte: footer verity/FEC + vbmeta di partisi target/sumber
  (state persisten) dan, untuk verity writer, manifest paket resmi
  (brutal13 §7.3). Bukan permukaan pra-auth.

Vonis §4.3: parser liblp/FEC adalah parser **state**, setara kelas
BCB/misc brutal18. Korupsi state bisa membuat recovery menolak/gagal,
bukan membuka tulis bebas. **Keyakinan: tinggi** posisi taint;
**sedang** kelengkapan validasi internal.

### 4.4 Metadata OTA: file yang benar-benar dibaca recovery

- Ada di recovery: `META-INF/com/android/metadata` `0x33da0`,
  `META-INF/com/android/metadata.pb` `0x3545f`, `payload.bin`
  `0x324ec`, `payload_properties.txt` `0x353ee`,
  `META-INF/com/google/android/update-binary` `0x34409` (jalur
  non-A/B lama; gerbangnya brutal10).
- **Tidak ada** string `care_map`, `apex_info`, `compatibility.zip`
  di recovery maupun update_engine_sideload (grep nol) — file itu
  urusan update_engine Android/otapreopt, bukan sideload recovery.
  Permukaan itu tertutup oleh ketiadaan konsumen, bukan oleh audit.
- Urutan tetap brutal13 §6: `verify_package` `0xda9a0` sebelum cek
  metadata `0xdaa24`. Parser zip64 (`ParseZip64ExtendedInfoInExtraField`
  libziparchive `0x956c`, `OpenArchiveInternal` `0x865c`,
  `InitializeCentralDirectory` `0x92a8`) dan protobuf lite
  (482.432 B, `default_recursion_limit_` + `exceeded maximum protobuf
  size of 2GB` ada di binary) keduanya pasca-signature untuk zip
  biasa. Satu-satunya zip pra-signature adalah `otacerts.zip` dari
  ramdisk acuan sendiri.

## 5. Snapshot/COW/snapuserd (menutup brutal13 §7.3)

- `snapuserd` VA = file + `0x200000`. `main` VA `0x249e84` →
  `Daemon::StartServer` `0x2497cc` → `Daemon::Run` `0x249b70`.
  Protokol socket (`snapuserd.rc`: service disabled, socket
  `snapuserd` stream 0660 system system, user root, seclabel
  `u:r:snapuserd:s0`): pesan teks `init` `0x4ae0`, `start` `0x6cae`,
  `stop` `0xf1b`, `query` `0x248a`, `delete` (string `Malformed
  delete message` `0x43a7`); `SnapuserdServer::Parsemsg` VA `0x241504`
  = split delimiter, `Receivemsg` VA `0x241dd4`, `Resolveop` VA
  `0x241188`, `AddHandler` VA `0x24247c` (argumen init = tiga
  sub-argumen: `Malformed message, expected three sub-arguments`
  `0x2e2` — cow device, backing device, merge device),
  `HandleClient` VA `0x243634`. Klien sahnya hanya proses sistem
  (libsnapshot di recovery/Android) lewat socket 0660; host USB/SD
  tidak punya jalur ke socket ini.
- COW parser: `Snapuserd::ReadMetadata` VA `0x245ec8` (0x1458 B),
  `CowReader::GetHeader` VA `0x25c548`, `GetFooter` VA `0x25c564`;
  string `Could not read COW footer` `0x3d88`, `No COW footer found`
  `0x5d9c`, `Error in merge operation. Found invalid metadata`
  `0x20f1`, `ProcessCowOp: Invalid cow_op` `0x4b2e`. Sumber byte COW:
  partisi COW di super yang dibuat OTA Virtual A/B sebelumnya.
- Di recovery: `CreateSnapshotPartitions` `0xe1ef0` dipanggil dari
  `main` di `0xcf988` (awal, sebelum menu) →
  `SnapshotManager::RecoveryCreateSnapshotDevices` `0x1237d4`:
  membaca state `/metadata/ota` (`0x3424b`), `/metadata/ota/snapshots`
  (`/snapshots` `0x32cea`), proto `SnapshotStatus`
  (`ReadSnapshotStatus` `0x11225c`), lalu membuat dm-snapshot device
  bila merge menggantung. `FinishPendingSnapshotMerges` `0xe1d64`
  hanya dipanggil dari `WipeData` `0xe51b0` di `0xe522c` — bukan dari
  menu install. update_engine_sideload memakai
  `SnapshotManagerStub`/`SnapshotMergeStatsStub` (simbol stub di
  `0xbe264`/`0xbf188`): sideload full tidak membuat snapshot
  (konsisten brutal10 §6).
- Rantai tulis merge (COW → partisi base) hanya ada bila state
  `/metadata/ota` + COW valid sudah ada, yang hanya bisa dibuat OTA
  sah di Android. Di unit brick tanpa state itu, permukaan ini tidak
  terjangkau; dengan state itu pun isi COW adalah hasil OTA
  bertanda tangan, dan merge menulis ke partisi yang namanya dari
  state tersebut — bukan partisi bebas pilihan host.

Vonis §5: taint state persisten kelas §4.3. Crash snapuserd =
merge gagal, bukan tulis bebas. **Keyakinan: tinggi** posisi taint
dan pemanggil; **sedang** validasi internal COW (tidak baris-per-baris).

## 6. Vendor: DLC/TKV/tranfs/`/sdcard_dev2`

- `tkv.ko` (22.064 B, sha256 `cabf8008…476f62`) membuat `/proc/tkv`;
  `tkv_recovery.ko` (22.256 B, `e3ec8cdb…c4c58`) membuat
  `/proc/tkv_recovery`, membaca `/chosen` bootargs (`tkv=`,
  `tkv_base=`, string di modul), parse k/v (`k/v pair corrupted`).
  `prop.default` baris 770 + 863: `import /proc/tkv`. Jadi nilai TKV
  berasal dari bootargs/partisi `tkv` (fstab baris 138
  `/dev/block/by-name/tkv`), diteruskan LK — state persisten, bukan
  host/SD.
- DLC: recovery membaca `ro.default.tran.dlc_support` `0x3ba4b`
  (xref `0xcb4d4`), log `tkv tran_dlc_support value=1,DLC support`
  `0x34892` (xref `0xcb604`) vs `value !=1,DLC not support` `0x31d21`
  (xref `0xcc4bc`). DLC di sini gerbang fitur update dari nilai TKV,
  bukan parser paket baru; nilai selain 1 **menutup** jalur, bukan
  membuka.
- `tranfs`: fstab `/dev/block/by-name/tranfs /tranfs ext4 …
  first_stage_mount,nofail`; recovery `tran_get_file_path` `0xf5140`
  memakai `/tranfs/recovery/` `0x365a0` (xref `0xf51ac`) untuk log
  (`copy_logs` `0xf54e0`, `tran_rm_dir` `0xf4d04`). Parser ext4-nya
  kernel atas partisi persisten; isinya ditulis sistem/Transsion,
  bukan host/SD recovery. Mount tranfs di rc tes pabrik sudah
  divonis brutal18.
- `/sdcard_dev2` `0x34597` xref `0xfb244` di wilayah
  `load_volume_table` — entri volume sintetis kedua untuk sdcard,
  bukan mount point baru yang bisa dipilih host; picker tetap
  brutal13 §5.2. Adoptable storage: fstab sdcard
  `encryptable=userdata` (brutal14/18), kunci di metadata — SD
  adoptable unit lain tidak terbaca tanpa kunci userdata unit itu.

Vonis §6: semuanya state persisten/gerbang penyempit. **Keyakinan:
tinggi** untuk sumber taint; isi persis partisi tkv/tranfs unit brick
tidak diketahui (pengecualian).

## 7. Modul vendor: inventaris + taint host/SD

197 `.ko` di ramdisk (total 27.645.672 B), 189 di
`modules.load.recovery`, 166 di `modules.load` normal. Delapan yang
**tidak** dimuat di recovery: `mcupm`, `mtk-dvfsrc-devfreq`,
`mtk-dvfsrc-helper`, `mtk-lpm`, `mtk-lpm-plat-v1`, `mtk-lpm-dbg-common-v1`,
`mtk-lpm-dbg-mt6833`, `mtk_cpuhp`. Recovery-only vs normal: 31 modul
(termasuk touch `adaptive-ts`/`chipone_icnl99xx`, `lzo`/`lzo-rle`,
`zram` pendukungnya `zsmalloc`). Semua vermagic sama
`5.10.209-android12-9+ SMP preempt mod_unload modversions aarch64`,
lisensi GPL/GPL v2/Dual BSD-GPL, **0/197 bertanda tangan modul**.

Kelas taint (yang benar-benar makan input luar di recovery):

| Kelas | Modul | Input luar | Vonis |
|---|---|---|---|
| SD host | `mtk-mmc` (210.120 B, `86c7b47d…`), `mtk-mmc-autok`, `mtk-mmc-dbg`, `sd_tray`, `cqhci` | respons kartu SD, DMA/IRQ | parser pertama SD; CVE cocok tidak ditemukan (brutal14); audit baris-per-baris modul tertutup belum — pengecualian, bukan temuan |
| USB gadget | `musb_hdrc` (739.168 B, `6ad794a1…`), `musb_main`, `phy-mtk-tphy`, `extcon-mtk-usb`, `tran_otg` (54.040 B, `48b453f8…`) | setup/bulk host PC (gadget pasti), descriptor perangkat (host/OTG bersyarat brutal16) | jalur gadget ke minadbd §3; host bersyarat aktivasi |
| USB-C PD/charger | `tcpc_class`, `tcpc_mt6360`, `rt_pd_manager`, `mtk_pd_adapter`, `tran_chg`, dll | pesan PD partner, CC/VBUS | parser PD ada di modul; hasil maksimal negosiasi daya — tidak ada jalur ke tulis partisi yang terbukti; tidak diaudit dalam |
| Input fisik | `mtk-kpd`, `mtk-pmic-keys`, `adaptive-ts`, `chipone_icnl99xx` (611.912 B), `tran_fp` | tombol/sentuh/fingerprint | hanya menu yang sama (brutal13 §8) |
| Gadget pabrik | `meta` (72.056 B, `f5e1fc35…`, alias `mediatek,usb_meta`) | fungsi gadget `mass_storage,acm`, `/dev/ttyGS*` | tidak terinstansiasi: configfs recovery hanya `ffs.adb`/`ffs.fastboot` (init.rc/brutal18); mode meta dipilih LK/boot mode, bukan host recovery |
| Tes/debug | `iommu_test`, `emi-mpu-test`, `tran_auto_test`, `spi_slave`, `aee_*`, `mrdump`, `monitor_hang` | sysfs/proc bila diakses | tidak ada userspace bebas di recovery untuk mengaksesnya (tanpa shell, SELinux enforcing brutal18) |
| TEE/secure | `mcDrvModule`, `isee`, `sec`, `teeperf`, `iommu_secure` | SMC ke TEE | di luar cakupan; bukan taint host/SD langsung |
| Jaringan | `cfg80211` (2.062.176 B), `mac80211` (2.094.344 B) | — | dimuat tanpa driver WLAN hw di daftar; tidak ada netdev/interface di recovery yang terbukti |
| Storage internal | `ufs-mediatek-mod`, `phy-mtk-ufs`, `rpmb`, `rpmb-mtk`, `blocktag` | respons UFS/RPMB | state perangkat sendiri, bukan host/SD |
| Sisanya | clock/pinctrl/regulator/thermal/drm/panel/audio-spi/i2c/dvfsrc/emi/smi/cmdq/gpu/zram/lzo/dll | DT/regulator/IRQ internal | taint DT (§8) + hardware internal |

Pemuatan: hanya init tahap awal dari `lib/modules/` ramdisk
(brutal18 §2); tidak ada `insmod` dari SD/host, tidak ada service
yang menerima file `.ko`. Modul tak bertanda tangan + `MODULE_SIG`
mati hanya relevan bila penyerang sudah punya tulis ramdisk/shell —
yaitu sudah melewati gerbang yang sedang dicari. **Keyakinan: tinggi**
inventaris/taint kelas; **rendah-sedang** untuk ketiadaan bug di
dalam modul tertutup (tidak diaudit baris-per-baris — dinyatakan,
bukan diklaim bersih).

## 8. DTB: isi + taint

- Wrapper MTK: magic BE `d7b7ab1e`, ukuran total `0x2ebff`, header
  `0x40` byte, lalu FDT standar `d00dfeed` totalsize `0x2ebbf` di
  offset `0x40` (191.487 = 0x40 + 0x2ebbf, pas). `dtc` membongkar
  bersih: 7.591 baris DTS, 490 node `compatible`, `__symbols__` ada.
- `chosen/bootargs`: `console=tty0 root=/dev/ram 8250.nr_uarts=4
  rcupdate.rcu_expedited=1 vmalloc=400M swiotlb=noforce
  firmware_class.path=/vendor/firmware page_owner=on
  androidboot.hardware=mt6833 transparent_hugepage=never
  initcall_debug=1 pelt=8`; `kaslr-seed = <0 0>` di acuan (LK
  mengisi saat boot nyata — asumsi umum, tidak dibuktikan di sini).
- Node kunci: `mmc@11230000` (eMMC/UFS-side, `no-sd`, `non-removable`,
  hs400) vs `mmc@11240000` (SD, `no-mmc`, `cd-gpios`, UHS SDR104,
  bus-width 4) — konsisten fstab `11240000.mmc` sdcard;
  `usb0@0x11200000` `mediatek,mt6833-usb20`, `dr_mode="otg"`,
  `usb-role-switch`, `num_eps=0x10`, endpoint ke `extcon_usb`
  (`mediatek,extcon-usb`, `tcpc="type_c_port0"`,
  `mediatek,bypss-typec-sink=1`); `usb_meta` (`mediatek,usb_meta`,
  udc = usb0); `usb-phy@11e40000` `mediatek,generic-tphy-v2`;
  `touch` (`mediatek,touch`, tanpa reg — probe lewat modul touch);
  `firmware/scmi`, `reserved-memory`, trusty/nebula SMC node.
- Taint DTB: sumbernya vendor_boot (rantai AVB brutal18), overlay
  `dtbo`/`odmdtbo` dari partisi bertanda tangan vbmeta, patch
  `chosen` oleh LK. **Tidak ada loader DTB/overlay dari SD/host di
  recovery** (grep recovery/init: nol selain overlayfs snapshot).
  Parser FDT kernel makan byte image bertanda tangan; bug di sana
  butuh tulis image dulu — lingkaran yang sama seperti modul.
  `firmware_class.path=/vendor/firmware`: permintaan firmware modul
  (mis. touch) mengarah ke partisi vendor, yang di recovery tidak
  di-mount first-stage (brutal18) — firmware dari SD tidak terjangkau
  lewat jalur ini.

Vonis §8: DTB menutup pertanyaan aktivasi dari sisi deklarasi
(OTG/role-switch/VBUS regulator `usb-otg-vbus` memang dideklarasikan;
aktivasi runtime tetap vonis brutal16: bersyarat, belum terbukti di
recovery). DTB sendiri bukan permukaan taint host/SD. **Keyakinan:
tinggi.**

## 9. Tabel vonis akhir per kandidat

| # | Kandidat | Taint | Posisi vs signature | Bukti kunci | Vonis |
|---|---|---|---|---|---|
| 1 | Transport minadbd | host USB | pra | `check_header 0x1d1f0`, `update_version 0x1c8c0` cap 1 MiB | sempit, berbatas; crash ≠ tulis |
| 2 | rescue-wipe | host (mode rescue) | pra, gerbang loan | `WipeDeviceService 0xe9d4`, token persis `userdata` | hanya wipe userdata |
| 3 | FUSE opcode | kernel recovery | pra | jump table `0x3a78`, 7 opcode read-only | tidak ada opcode tulis |
| 4 | Zip64/protobuf metadata | isi paket | **pasca** whole-file | `InstallPackage 0xda9a0` sebelum `0xdaa24` | bukan bypass |
| 5 | care_map/apex/compat | — | — | grep nol di recovery+UE sideload | tidak ada konsumen |
| 6 | Metadata signature mandatory | header paket resmi | pasca whole-file | byte `+0x70` = string METADATA_HASH, scan setter nol | ignoring hanya paket tak lengkap resmi |
| 7 | Manifest extent/op | paket resmi | pasca 2 signature | hash `0xee2cc` sebelum Perform*, cek extent `0x14aab/0x117c9` | taint paket sah |
| 8 | liblp metadata super | state persisten | di luar paket | `ParseMetadata 0x1f264`, validasi+SHA256 | lingkaran tertutup |
| 9 | libfec verity/FEC | state + manifest resmi | di luar/pasca | `fec_open 0x783c`, `verity_parse_header 0xb1f4` | bukan pra-auth |
| 10 | snapuserd/COW | `/metadata/ota` + COW | state OTA sah | `main VA 0x249e84`, socket 0660, stub di sideload | merge hanya state lama |
| 11 | DLC/TKV/tranfs | bootargs/partisi | gerbang penyempit | `0xcb4d4`, `/proc/tkv`, `/tranfs/recovery/` | menutup, bukan membuka |
| 12 | Modul vendor 189 | SD/USB/input/PD | ramdisk bertanda tangan | 0/197 signed, vermagic tunggal | muat hanya oleh init |
| 13 | meta/test modules | gadget/sysfs | tidak terinstansiasi | configfs hanya ffs.adb/fastboot | mati di recovery |
| 14 | DTB/overlay | vendor_boot/dtbo | rantai AVB | wrapper `d7b7ab1e`+FDT `0x40`, 490 compatible | bukan taint host/SD |

## 10. Cakupan 99% dan pengecualian eksplisit

Klaim sah: **99% permukaan parser sisa recovery + modul vendor/DTB
pada binary acuan V571 yang dienumerasi di laporan ini** sudah
dipetakan posisi taint dan gerbangnya dengan bukti hash/offset.
Bukan 99% masalah, bukan 99% isi modul tertutup, bukan 99% state
unit brick.

Pengecualian:
1. Isi modul vendor tertutup (terutama `mtk-mmc`, `musb_hdrc`,
   `tran_otg`, `phy-mtk-tphy`, PD/charger, touch) tidak diaudit
   baris-per-baris; ketiadaan CVE cocok ≠ bersih.
2. Validasi internal COW/liblp/FEC/protobuf/zip64 tidak
   baris-per-baris; yang terbukti posisi taint + keberadaan cek.
3. Build/state unit brick bisa beda acuan V571: isi `/metadata/ota`,
   COW, metadata super, tkv/tranfs, misc/BCB, loan/anti-crack,
   slot, versi firmware — nol data unit.
4. Aktivasi USB host/OTG runtime di recovery tetap belum terbukti
   (brutal16); DTB hanya membuktikan deklarasi hardware.
5. Tidak ada pengujian perangkat; semua vonis statis. Perilaku
   runtime (timing, error kernel, state persisten) bisa beda.
6. Paket full OTA resmi tetap belum terindeks keberadaannya
   (brutal10/11); semua jalur paket bersyarat paket itu.

**Kesimpulan ledger:** sisa O4/O5 brutal16 tertutup sebagai peta.
Tidak ada parser sisa recovery, modul vendor, atau DTB yang memberi
rantai ke tulis partisi tanpa signature. Crash/leak parser — kalaupun
ada yang belum ditemukan — berhenti di crash/oracle, bukan rantai,
karena tidak ada primitif tulis dan gerbang signature berada sesudah
parser pra-signature serta sebelum semua parser pasca-signature.
Sisa hidup keseluruhan tidak berubah dari brutal16/18 (TXWIN,
jalur sah berlapis, diagnosis Phoenix termurah).
