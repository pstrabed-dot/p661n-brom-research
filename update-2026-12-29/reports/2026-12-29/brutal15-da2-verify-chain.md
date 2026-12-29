# Brutal15 — Rantai verifikasi image DA2 di bawah start_download (offline peta)

Offline murni. HP tidak disentuh, tanpa PoC/payload/flash/pesan.
Bahan: `da2_region.bin` sha256 `484627c1…fbb0` (region DA2
`MT6833_2.bin` off 349172 len 421980, VA `0x40000000+off`;
semua offset di bawah = offset region). Metode: Capstone
Thumb-2 sendiri sesi ini, disassembly utuh `cmd_download`
0x494C, `start_download` 0x8D18–0x98AA, `write_storage`
0x35D4, `write_data` 0x2D0C–0x3256, setter sig/cert,
`0x46774`/`0x469BC`/`0x45200`, dump tabel policy 0x65FB0
mentah, scan BL mentah untuk caller. Keyakinan 99% untuk
peta rantai/gerbang/offset; pengecualian anonim §10.

## 0. Vonis + koreksi brutal14

**Koreksi routing (brutal14 §3 terbalik):** `start_download`
0x8D18 adalah jalur **khusus preloader**, bukan jalur umum.
`cmd_download` 0x4B50–0x4B88 memakai pencari substring
0x115CC (bukan strcmp): nama mengandung `PRELOADER` **atau**
`preloader` → `start_download` 0x8D18 (caller BL tunggal
0x4B78); nama lain → `write_storage` 0x35D4 langsung.
Jadi rantai verifikasi per partisi ada di dua tempat:
preloader di 0x8D18 (§6), semua partisi lain di thread
`write_data` 0x2D0C di bawah 0x35D4 (§3–§5).

**Vonis rantai:** verifikasi image DA2 sepenuhnya digerbang
byte policy partisi (§2). Di build ini hanya dua keadaan
nyata: (a) `img_auth_required=1` — hanya daftar entri
berbyte `02` pada kombinasi sboot=1 & lock≠3 — image wajib
lolos cert-chain embedded (`seclib_image_check` 0x469BC)
atau hash-list dari external signature yang sudah
diverifikasi cert-chain-nya sendiri (0x46774); (b) policy
0 — mayoritas partisi (boot, vendor_boot, vbmeta, super,
userdata, dll) dan **semua** partisi pada kombinasi
sboot/lock lain — `security_check` dilewati total, tidak
ada sig/cert/hash image sama sekali di jalur download DA2.
`hash_binding` dan `dl_forbidden` tidak pernah 1 di tabel
build ini, jadi cabang hash-binding (§3.3/§6.3) mati
konstanta tabel. Mitigasi nyata lapis ini = SLA (brutal14)
+ policy img_auth untuk daftar `02`; sisanya integritas
transport/storage (checksum), bukan autentikasi.

Koreksi kecil brutal14 §5: blob external_signature dan
cert_file **bisa diisi ulang** per sesi (setter memset +
recv lagi, §7); yang sekali-isi hanya all-in-one.

## 1. Routing cmd_download 0x494C → dua jalur tulis

Sesudah policy 0x11BEC + cap ukuran (§2) dan status awal
terkirim (0x4B44), nama host dicek substring 0x115CC
(strlen + memcmp 0x114E0 di tiap posisi, return pointer
atau 0):

- Mengandung `PRELOADER` (0x4B54, `cbnz` 0x4B5C) atau
  mengandung `preloader` (0x4B62, `cbnz` 0x4B6E) →
  `start_download(base_u64,total_u64,part_info,policy)`
  0x4B78.
- Selain itu → `write_storage(base,total,part_info,policy)`
  0x4B88, lalu `0x7464(nama)` (dl_info) dan `0x2CEC`
  (clean external_signature, §3.5) di 0x4B90–0x4B94.
- `cmd_write_data` mentah 0x10004 juga masuk 0x35D4
  (0x4E9C), tetapi handler-nya menolak lebih dulu rentang
  yang menyentuh partisi berpolicy ≠0 (0x4E38–0x4E7A,
  status 0xC002000C) — jalur mentah tidak pernah membawa
  policy img_auth ke `write_data`.

`write_storage` 0x35D4: ctx global `*0x40069254` =
`{+0 flag_awal=1,+8 offset_u64=0,+0x10 total_u64,
+0x18/+0x1A hitungan chunk,+0x1C part_info,+0x20 policy}`
(0x35EA–0x3614), DL.Start 0xB9A0, thread
`write_storage_proc` 0x32C4 (caller tunggal `write_data`
0x3308) + `write_usb_proc` 0x3354 paralel lewat ring
`0x40069234` (slot 0x4C B, status +0xE0/+0xE4). Verifikasi
berjalan di thread storage per chunk packet, sebelum
chunk itu ditulis; chunk gagal verifikasi → status
0xC0020007 di ring+0xE4/+0xE8, thread berhenti, host
menerima status akhir error (0x36E0–0x36EE). Chunk
sebelumnya yang sudah lolos sudah terlanjur tertulis —
tidak ada rollback/erase pemulihan di rantai ini.

## 2. Gerbang policy: tabel 0x65FB0 × sboot/lock

`0x11BEC(nama,out)` → indeks 0x4A85C (scan 0x68 entri
stride 0x20, cocok strcmp persis 4 alias +4..+0x10, tak
ketemu → entri 0 `default`), lalu out: +4 `hash_binding`
= bit2 (0x4A900), +8 `img_auth_required` = bit1 (0x4A90C),
+0xC `dl_forbidden` = bit0 (0x4A918), +0x10 hash hex
terdekode (0x4A8C0, hanya `preloader` terisi dari string
0x40064868), +0x14 field tabel +0x1C (0x4A8B0, hanya
md1img/modem = 0x40065CD0). Byte policy dipilih 0x4A7BC
dari `sboot_state` (getter 0x1660) × `lock_state` (getter
0x45D84, nilai 1/2 dinormalisasi 4 di 0x4A7D6–0x4A7E0):
(sboot0,lock3)→byte+0x15, (0,≠3)→+0x14, (1,3)→+0x17,
(1,≠3)→+0x16; sboot selain 0/1 → byte 0 (0x4A844).

Isi tabel mentah (dump sesi ini, 104 entri): semua byte
`00 00 00 00` atau `00 00 02 00`. Yang `02` (byte+0x16):
default, preloader, lk, logo, tee1, tee2, oemkeystore,
keystore, md1img(+_a/_b), modem(+_a/_b), md1dsp, md1arm7,
md3img, cam_vpu1/2/3, spmfw/SPMFW, mcupmfw/MCUPMFW,
odmdtbo(+_a/_b/ODMDTBO), dtbo(+_a/_b/DTBO). Sisanya 0
semua: boot, vendor_boot, init_boot, recovery, system,
vendor, odm, vbmeta, vbmeta_system, vbmeta_vendor, cache,
secro, userdata, sgpt/SGPT, pgpt/PGPT, efuse/EFUSE, nvram,
protect1/2, proinfo, nvcfg, persist, persistent, super,
product, tkv, tranfs, cover (+duplikat product/tkv/cover,
entri 103 `NULL`×4). Catatan nama: `lk_a/lk_b`, `tee_a/b`,
`sspm*`, `mcupm*` (tanpa `fw`) tidak punya entri → jatuh
`default` yang sama kerasnya (`02`); `boot_a/b` dsb punya
alias eksplisit 0.

Akibat fakta, semua kombinasi state:

| Keadaan | hash_binding | img_auth | dl_forbidden |
|---|---|---|---|
| entri `02`, sboot1, lock≠3 | 0 | **1** | 0 |
| semua keadaan lain | 0 | 0 | 0 |

Di `cmd_download` (0x4ACE–0x4AF8): `dl_forbidden` →
0xC0020004 (mati tabel); `hash_binding` atau
(`img_auth` dan external_signature kosong
`0x4006923C+0x10==0`) → total > cap runtime
`0x400727D8+0x18` → 0xC0020005. Cap ini yang memaksa
image img_auth tanpa ext-sig muat satu packet; dengan
ext-sig terisi cap tidak berlaku (verifikasi per chunk
hash-list, §3.4). Flag keamanan 0x11BE4 selalu `*out=1`
— policy tidak bisa dimatikan host.

## 3. Rantai generik: write_data 0x2D0C per chunk

Argumen chunk `(buf,len)` dari ring; ctx `*0x40069254`
§1. Urutan persis:

### 3.1 Chunk pertama saja (ctx+0==1, 0x2D66–0x2E94)

1. Sparse? `0x2720(buf)` cek magic sparse `0xED26FF3A`;
   hasil disimpan `0x40069238`. Bila policy+0==0 (selalu,
   §10) deteksi jalan; sparse → init dynamic/sparse
   0x222C/0x2730, bukan sparse → init bulk 0x8A80.
   Ukuran efektif image (sparse: blok×chunk 0x2730)
   dibandingkan partisi max `part+0x50` (0x2E60–0x2E94),
   lewat → 0xC0040004.
2. **External signature pre-verify** (0x2D92–0x2DEA),
   hanya bila `hash_binding|img_auth != 0` DAN ext-sig
   terisi (`0x4006923C+0x10 != 0`): field +8/+0xC/+0x14
   struct ext-sig dinolkan, lalu
   `0x46774(part_name, ext_buf, ext_len, &ext+8,
   stack &ext+0xC)` (§4). Sukses → ext+0x14=1 (penanda
   hash-list sah). Gagal → log `Image signature verify
   failed`, status 0xC0020007, chunk tidak ditulis.
   Ext-sig kosong → langkah ini dilewati diam-diam.

### 3.2 security_check per chunk (0x2E94)

Gerbang masuk: `hash_binding|img_auth == 0` → lompat
0x3044, **tanpa verifikasi apa pun**, langsung tulis
§3.5. Bila ≠0: pointer image digeser header-skip
`ring+0x9C` (0x2EB8–0x2EC0, diisi jalur sparse/cert),
len dikurangi sama; lalu cabang:

### 3.3 Cabang hash_binding (policy+4≠0 — mati tabel)

0x2ED4–0x2F6E: ext+0x14 harus 1, kalau tidak error
0xC002000B (0x2EDA–0x2EEC); policy+0x10 (hash tabel)
harus ada, kalau tidak 0xC002000B (0x3240). Lalu
SHA-256 `0x48E44` (b.w 0x49814) atas chunk →
memcmp 0x114E0 vs policy+0x10 0x20 B; mismatch →
0xC0020009 (0x3244). Di build ini tak terjangkau karena
bit2 tak pernah 1 (§2).

### 3.4 Cabang img_auth (policy+8≠0, hash_binding=0)

0x2F70–0x302A, dua sub-jalur eksklusif:

- **Ext-sig terverifikasi** (ext+0x14≠0, 0x2F78): SHA-256
  chunk 0x48E44 (0x2F86), lalu 0x3174 memcmp 0x20 B vs
  hash-list berjalan `ext+8` (pointer maju +0x20 tiap
  chunk, sisa `ext+0xC` berkurang 0x20, 0x3228–0x323E);
  mismatch → `image hash list check fail` 0xC0020007;
  hash-list habis sebelum chunk habis → 0xC0020007
  (0x324C). Jadi tiap packet chunk terikat satu hash
  dari file ext-sig yang cert-chain-nya lolos §4.
- **Tanpa ext-sig sah** (ext+0x14==0, 0x2FE4):
  `seclib_image_check` 0x469BC
  `(part_name, img, len_u64, stack policy+0x14)` atas
  chunk utuh (§5); gagal → `Security deny` 0xC0020007.
  Inilah jalur image GFH bertanda tangan embedded;
  cap §2 memastikan chunk = image utuh.

### 3.5 Tulis + bersih-bersih

Lolos → offset header-skip dikembalikan (0x302C–0x3042),
tulis sparse 0x2324/0x2280 atau bulk 0x8AF8/0x8AC0 ke
storage ops `0x40064D00` (0x305A–0x3166), checksum
storage/sparse (0x4764 di state machine sparse
0x20C8/0x2324) adalah integritas, bukan sig. Chunk
terakhir (len 0) → `!!!! clean external_signature`
0x2CEC: ext buf di-memset sepanjang ext_len, +8/+0xC/
+0x10/+0x14 dinolkan — hash-list tidak bisa dipakai
ulang untuk partisi berikutnya tanpa setter baru.
`cmd_download` juga memanggil 0x2CEC sesudah 0x35D4
(0x4B94).

## 4. External signature verify 0x46774 (caller tunggal 0x2DBE)

Argumen `(nama_partisi, buf, len, &hash_list_ptr,
stack &hash_list_len)`; NULL mana pun → 0xC0030007
(0x467A2–0x46972). Isi file = rangkaian blok GFH cert
0x200 B: parse cert1 0x45E90/0x45DF0/0x4478C, cek
0x46074, parse cert2 (offset cert1+0xC+0x200) 0x43F8C,
**cek nama cert vs nama partisi** 0x45FAC
(`ctx_cert+0x22C`, 0x46842–0x46852), parse blok
hash-list 0x460AC, verifikasi signature cert2
0x4436C (0x468B6–0x468CC). Bila cert membawa field
hash-list (+0x58/+0x5C ctx 0x40076610 ≠0), out
hash_list_ptr/len diisi menunjuk ke dalam buf ext-sig
(0x468DC–0x468F0) — inilah yang dikonsumsi §3.4.
Lalu gerbang versi/kunci: 0x1C9C/0x1CB8 (sboot/lock
turunan), bila perlu cek versi image 0x48B1C(nama,0)
atau jalur all-in-one: ekstrak 0x48C90 + 0x4635C,
bandingkan potongan file ext-sig dengan buffer
all-in-one `*0x4006ED4C` memcmp (0x4694C–0x4695C),
mismatch → 0xC0020041. Sukses → `external sig vfy ok`;
gagal di tahap mana pun → kode tahap itu diteruskan,
ext+0x14 tetap 0.

## 5. seclib_image_check 0x469BC (caller tunggal 0x3008)

Argumen `(nama, img, len_u64, stack policy+0x14)`.
Loop sub-image GFH di dalam chunk (0x469E0): header
0x800 (fallback 0x200) 0x45DF0, parse cert1 0x4478C,
hash cert1 0x46010 (0x20 B), cert2 0x46010, byte
verified-boot sig di cert2 (0x46ADC–0x46B28: type 2 +
byte 0x30 → panjang sig DER-ish dihitung, dilewati),
parse ulang cert1/cert2 blok berikutnya 0x4478C/
0x46074/0x43F8C, cek nama 0x45FAC vs nama partisi
(0x46C0C), verifikasi sig cert2 0x4436C (0x46C92),
gerbang 0x1C9C/0x1CB8, lalu **hash image vs hash cert**
0x446DC dua kali 0x20 B (0x46CCC/0x46CDA, mismatch
0xC002002B/0xC002002C), cek versi 0x460E4 + 0x48B1C
(anti-rollback versi, §6.4 pola sama). Cabang
all-in-one (0x46D36): 0x4635C ekstrak, bandingkan
dengan `*0x4006ED4C` (daftar entri 0x10 B di
0x40075508, hitungan `*0x4006CA9C`), tak ketemu →
0xC0020041. Sub-image berikutnya diproses sampai len
habis; header cert berikutnya tak ada → selesai sukses
(0x46D18). Semua gagal = return ≠0 → §3.4 menolak chunk.

## 6. Rantai preloader: start_download 0x8D18

Satu packet utuh (cap §2; loop packet 0x8E12 tetap ada
tetapi verifikasi §6.2 jalan tiap chunk yang masuk —
chunk kedua akan diperlakukan sebagai header preloader
baru). Urutan:

1. **Header**: `0x8CB4(buf)` ukuran blok header dari
   magic awal: `EMMC_BOOT`→0x800, `UFS_BOOT`/
   `COMBO_BOOT`→0x1000, selain itu 0 (0x8CB4–0x8CEE).
   Header ≥ chunk → 0xC0020006 (0x8F0A–0x8F24).
   `0x19E4(buf+hdr, sisa)` update rom-info RAM (cari
   `AND_ROMINFO_v`, set flag ACC 0x40069195/98);
   gagal → error diteruskan (0x8F34–0x8F4E).
2. **Hash-binding** (policy+4≠0, mati tabel): SHA-256
   0x48E44 atas `buf+hdr` → memcmp vs policy+0x10
   (hash hex tabel preloader); policy+0x10 kosong →
   0xC002000B (0x8FFE), mismatch → 0xC0020009 (0x906C),
   sig-verify gagal → 0xC0020008 (0x9004). Tak
   terjangkau di build ini (§2).
3. **Img-auth** (policy+4==0, policy+8≠0, 0x9072):
   `0x45200(buf+hdr, sisa)` legacy RSA verify (caller
   tunggal 0x907E): parse GFH 0x44C84/0x44A24, SHA-256
   0x48E44, banding hash 0x446DC, verifikasi sig
   0x44CC8; gagal → 0xC0020006 (0x9096). Policy 0
   (kombinasi state lain) → sig **dan** ver-check
   dilewati (0x9078 cbz 0x90D4).
4. **Ver-check** (hanya sesudah sig lolos): gerbang
   `0x48B0C` membaca global .data `0x40065C50` = 1 di
   binary (satu-satunya literal xref 0x48B18, tidak ada
   penulis lain terpetakan) → `0x48938(part_name,
   buf+hdr)` banding versi rom-info storage vs RAM +
   tipe sig, image lebih tua → 0xC0020053 (0x9138).
5. **ACC/HACC**: `0x1698(&en,&off,&len,1)` dari rom-info;
   en → `0x49144` + enkripsi/segel `0x49160(buf+off,
   len,1)` + `0x49154`, gagal → 0xC0020007 (0x90D4–
   0x9136). En=0 → lewati.
6. **Tulis combo**: DL.Start, erase partisi (storage
   ops+8, 0x917C), assert GFH magic `0x004D4D4D` +
   type FILE_INFO (0x91AC–0x91E6, assert = hang loop),
   cabang per storage type (flash_dev_type GFH+0x1A vs
   part storage): eMMC/UFS/NAND masing-masing bangun
   header boot (0x9FF8/0x9B10/0x9D84 + gen-header
   0xA004/0x9B1C/0x9D90 bila perlu), tulis blok-blok
   0x10 B descriptor, **readback checksum** 0x4764
   hanya bila runtime-params `0x400727D8` bit1 nyala
   (0x92C8/0x94A8/0x95C4/0x96F8), sync/ctrl akhir
   0x428C. Sesudah DL.Done sukses: `0x8C4C` reload
   rom-info + HACC init 0x491C8 (0x9864–0x9884).

External signature **tidak** dipakai jalur preloader:
cap §2 tetap berlaku walau ext-sig terisi bila
hash_binding/img_auth dan ext kosong; ext terisi hanya
mengangkat cap, verifikasi tetap §6.3 embedded.

## 7. Setter sig/cert/all-in-one (permukaan host pasca-SLA)

- `set_external_signature` 0x2000A/0x66DC: alloc sekali
  2 MB `0x4006923C+0` (cap +4), tiap panggilan memset
  2 MB + recv file, +0x10 = panjang diterima. Tanpa
  verifikasi saat setter; verifikasi ditunda §4 pada
  download pertama berpolicy ≠0. Dibersihkan §3.5.
- `set_all_in_one_signature` 0x2000C/0x67F0 (pra-SLA
  juga hidup): alloc 8 MB `*0x4006ED4C`, flag
  0x400692E0 sekali-isi (kedua → 0xC0020042). Konsumen
  hanya perbandingan §4/§5 cabang all-in-one.
- `set_cert_file` 0x2000F/0x6BA4: alloc sekali 0x8000
  `*0x400692E4`, tiap panggilan recv + tulis ke partisi
  cert storage via 0xBB3C (tipe storage) / 0xBB8C
  (cari partisi `cert`) / 0xA290 (parse GFH cert layout,
  tulis per storage eMMC/UFS/NAND/combo). Ini menulis
  cert ke storage untuk boot berikutnya; **bukan**
  gerbang verifikasi download berjalan — rantai §3–§6
  tidak membaca buffer cert_file.

## 8. Vonis per partisi (download pasca-SLA, build ini)

| Partisi | sboot1+lock≠3 | state lain |
|---|---|---|
| preloader (substring) | legacy RSA sig + ver + ACC (§6) | rom-info + ACC saja, tanpa sig |
| lk, logo, tee1/2, oemkeystore, keystore, md1img/modem(+_a/_b), md1dsp, md1arm7, md3img, cam_vpu1-3, spmfw, mcupmfw, odmdtbo, dtbo (+_a/_b), nama tak dikenal (default) | ext-sig hash-list **atau** seclib cert-chain+hash+versi (§3.4) | tanpa verifikasi image |
| boot, vendor_boot, init_boot, recovery, system, vendor, odm, vbmeta*, cache, secro, userdata, sgpt, pgpt, efuse, nvram, protect1/2, proinfo, nvcfg, persist, persistent, super, product, tkv, tranfs, cover (+alias _a/_b) | tanpa verifikasi image | tanpa verifikasi image |

Catatan: `lk_a/lk_b` dsb yang tak berentri jatuh default
= baris kedua. Verifikasi boot/vendor_boot/vbmeta di DA2
memang tidak ada; keasliannya urusan AVB/LK saat boot,
di luar binary ini. Tulis mentah 0x10004 menolak rentang
berpolicy img_auth, jadi tidak ada jalur tulis DA2 yang
melewati §3.4 untuk partisi baris kedua selain mengubah
keadaan sboot/lock itu sendiri.

## 9. Mitigasi (fakta peta)

1. SLA gerbang tunggal masuk permukaan ini (brutal14);
   di dalamnya, img_auth hanya sekuat kombinasi
   sboot/lock runtime — state lain mematikan seluruh
   verifikasi image DA2 termasuk preloader.
2. Default tak dikenal sama keras dengan entri bernama
   `02` — kebetulan konfigurasi tabel, bukan desain
   terpisah; nama slot A/B bergantung default ini.
3. Ext-sig mengikat per-chunk hash-list dan dibersihkan
   sesudah satu partisi; all-in-one sekali-isi;
   cert_file menulis storage tanpa verifikasi setter
   terpetakan di 0x6BA4/0xA290 selain parse GFH layout.
4. Chunk terverifikasi ditulis sebelum chunk berikutnya
   dinilai; kegagalan tengah jalan meninggalkan image
   parsial tertulis (tanpa rollback di rantai ini).

## 10. Pengecualian anonim / tidak diketahui

- Nilai runtime sboot_state/lock_state unit anonim →
  kolom §8 yang aktif tidak diketahui offline; peta
  mencakup semua kombinasi. Penulis global ver-check
  0x40065C50 selain inisial .data=1 tidak ditemukan
  scan literal; penulis berpointer terhitung tak tertutup.
- Isi kriptografi seclib di bawah antarmuka §4–§6
  (0x45E90/0x45DF0 parse GFH, 0x4478C/0x46074/0x43F8C/
  0x460AC parse cert, 0x4436C/0x44CC8 verify sig,
  0x446DC banding hash, 0x49814 SHA-256, 0x4635C
  ekstrak all-in-one, 0x48B1C/0x48C90/0x48938 versi)
  dipetakan urutan+gerbang saja, bukan audit RSA/hash
  baris-per-baris. Semantik field GFH/cert persis
  (OID, indeks kunci) di luar peta ini.
- Field policy+0 (dibaca 0x2D76 sebagai penanda lewati
  deteksi sparse) tidak ditulis 0x11BEC; diasumsikan 0
  dari inisialisasi handler — penulis lain tak terpetakan.
- Header-skip ring+0x9C: pengisi persis per jalur
  sparse/cert tidak ditelusuri tuntas; nilai runtime
  memengaruhi rentang byte yang di-hash §3.2.
- Ukuran packet chunk vs hash-list ext-sig (satu hash
  per chunk §3.4) bergantung runtime-params packet
  length host/DA; ketidakcocokan = gagal verifikasi,
  bukan lewati — perilaku persisnya tak uji perangkat.
- Storage ops 0x40064D00 per tipe, thread ring
  0x32C4/0x3354, sparse state machine di bawah 0x2324:
  antarmuka saja. Assert GFH §6.6 diasumsikan hang
  (loop `b .` terlihat), perilaku WDT tak uji perangkat.
- Nama partisi host yang mengandung substring preloader
  tetapi menunjuk partisi GPT lain: routing §1 murni
  nama host, part_info dari lookup nama yang sama —
  kombinasi anehnya tidak diuji, hanya fakta kode.
