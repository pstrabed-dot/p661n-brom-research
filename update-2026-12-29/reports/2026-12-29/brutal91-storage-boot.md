# Brutal91 — Sudut C: andaikan kontrol tercapai, storage → boot sah (offline)

Offline murni, anonim, HP tidak disentuh. Tanpa PoC, tanpa
payload, tanpa langkah flash/host, tanpa kirim/beli/login.
Pertanyaan yang dijawab hanya kondisional: **andaikan**
kontrol aliran DA1/preloader tercapai, jalur tulis UFS apa
yang tersedia di tiap lapis, gerbang apa yang tetap berdiri
sesudahnya (RPMB/seccfg/vbmeta/AVB/img_auth/slot-retry),
kelas image apa yang harus ada di storage agar boot
berikutnya sah, dan mana yang sudah tertutup ledger.

Bahan dibaca asli run ini: `~/memory/topics/aio-hardbrick.md`,
brutal10-storage-verify, brutal14-da2-pasca-sla,
brutal15-da2-verify-chain, brutal20-txwin-endgame,
brutal71-ledger-jujur, brutal82-paket-donor,
brutal89-sintesis-mentok. Karena RPMB/AVB/slot/W* tidak
tuntas di tujuh berkas itu, dibaca juga brutal18-avb-lk,
brutal18-bcb-bootctrl, brutal38-seccfg, brutal46-rpmb,
brutal67-rubrik-skor (W*/Q), brutal69-sda-garpu-b (S_b) —
disebut eksplisit tiap dipakai, bukan diselundupkan sebagai
isi tujuh berkas awal.

Verifikasi binary run ini (bukan salin laporan):
preloader acuan `preloader_b_143_8ysh.img` 4.194.304 B
sha256 `44a9722d…717d9` cocok; `MT6833_2.bin` 771.152 B
sha256 `fd05df0a…3d02` cocok, region DA2 file
349172+421980 sha256 `484627c1…fbb0` cocok. Tabel policy
DA2 `0x65FB0` dihitung ulang dari binary: 104 entri stride
`0x20`, byte `+0x14..+0x17` = `00 00 02 00` pada 20 entri,
`00 00 00 00` pada 84 entri, nol entri lain — persis
brutal14 §4/brutal15 §2. String preloader terkonfirmasi di
file: `partition_op` file `0x647D8`, `img_auth_required`
`0x57A2F`, `cert chain vfy fail` `0x57A66`, `seccfg`
`0x57D07`, `ufs_switch_part` `0x5DDA7`, `rpmb_ufs_set_wp`
`0x5E63D` (VA = file + `0x1FFF10`). Offset fungsi di bawah
adalah offset laporan asal pada binary ber-hash sama;
yang dihitung ulang run ini hanya hash, tabel policy,
dan string di atas.

## Vonis

**Tidak ada temuan pengubah keputusan. Mentok, ΔU eksak
0,00pp.** Tiga lapis kontrol yang sering dicampur ledger
harus dipisah, dan sesudah dipisah tidak ada lapis yang
membuka gerbang lapis berikutnya secara gratis:

1. **Kontrol preloader saja (TXWIN/EP0) ≠ storage, ≠ SLA.**
   Target teoritisnya hanya gerbang verifikasi sesi
   preloader (pointer seccfg `0x2769D0`, flag DA-verified
   `0x272158` — brutal20 §3.4/§4). Tidak ada flag storage,
   tidak ada target SLA di preloader (brutal20 §5, keyakinan
   tinggi). Korupsi keputusan img_auth preloader pun hanya
   hidup satu boot itu dan tidak menyentuh AVB LK, seccfg
   on-disk, RPMB, atau slot.
2. **Kontrol eksekusi DA1 (garpu-b) = storage stack hidup,
   SLA/policy DA2 tidak di jalur — tapi boot-verify tetap
   penuh.** Ini definisi S_b brutal69/71, bukan bukti baru:
   stack DA1 terinit+tervtable sebelum dispatcher, residu
   tinggal WP/device/state. Yang tertulis tetap harus
   lolos img_auth preloader + AVB LK pada boot berikutnya;
   kontrol DA1 tidak menandatangani image apa pun.
3. **DA2 pasca-SLA = permukaan flash penuh dengan satu
   gerbang masuk (SLA) dan policy img_auth bersyarat
   state** (brutal14/15). Di sinilah `dl_forbidden` dan
   `hash_binding` mati konstanta tabel (dihitung ulang di
   atas), tetapi daftar `02` (lk/tee/mcupm/dtbo/dll) tetap
   wajib cert-chain/hash-list pada sboot=1 & lock≠3.

Akibatnya kelas image yang membuat boot berikutnya sah
sudah diketahui dan sudah ada di inventaris (paket stok
V612 slot A + vbmeta trio, brutal67) — yang tidak ada
adalah bukti pintu masuknya dan keadaan unitnya. Itu
persis vonis brutal71/82/89; sudut ini tidak menggeser
satu digit pun: U kontinuitas `0,6176377227799%`, plafon
sensitivitas garpu-b `5,2048781706700%` pada S_b=1,
Q_DA `0,36` placeholder, jarak ke 60% `59,382pp`.

## 1. Tiga lapis kontrol, tiga permukaan storage berbeda

| Lapis andaikan | Jalur tulis UFS yang tersedia | Yang TIDAK terbuka oleh lapis ini |
|---|---|---|
| Preloader saja (dispatcher hidup, DA belum resident) | Hanya tulis storage sah dispatcher: cmd `0x95` proinfo isi tetap internal, tanpa argumen host (brutal10 §4). Jalur partisi bernama `partition_write 0x234A60 → partition_op 0x23493C → raw 0x23DEE0 → blkdev_write 0x206B48 → vtable +0x24` ada di binary tetapi pemanggilnya internal (bootctrl/env/seccfg/anti-rollback), bukan dispatcher — kecuali `0x95` | SLA DA2, registry DA2, tulis partisi bebas, AVB LK, seccfg/RPMB on-disk, slot persisten |
| Eksekusi konteks DA1 (garpu-b, B tercapai) | Stack storage DA1 sendiri: init `0x20895C` → probe `0x206B90` → blkdev `0x276244` (type 3, blksz `0x1000`, ctx `0x275244`, vtable `+0x1C=0x20892D`/`+0x20=0x208945`) → `register_blkdev 0x209104` → clear-WP `0x2088B8` (brutal69 gerbang 2). Di lapis blkdev→vtable→hba-ops ceknya hanya null-ops/alignment/active-LUN; tidak ada latch SLA/policy yang dibaca wrapper `0x20892C/0x208944` (brutal69 gerbang 3–4) | Tanda tangan image: img_auth preloader, AVB/ARB LK, lock seccfg, kunci RPMB — semua dinilai ulang boot berikutnya dari storage/efuse, bukan dari sesi DA1 |
| DA2 pasca-SLA (registry besar `0x11888` terdaftar) | 12 major + 28 devctrl efektif (brutal14 §1–2): download `0x10001/0x494C`, upload `0x10002/0x4C04`, format `0x10003/0x5050`, write_data mentah `0x10004/0x4CFC`, read_data `0x10005/0x4EE0`, format_partition `0x10006/0x5304`, di atas storage ops `0x40064D00`, thread `write_storage 0x35D4`/`write_data 0x2D0C` (brutal15 §1) | Gerbang masuknya sendiri (SLA/EMSG), img_auth daftar `02` pada state tertentu (§2.2), dan seluruh verifikasi boot (§2.3–2.6) |

Catatan routing yang mengikat ketiganya: preloader
`partition_op 0x23493C` adalah satu-satunya cek batas
partisi bernama (lookup GPT `0x2347A8`, cek
`offset+len ≤ nr_sects×blksz` `0x23496A–0x234984`, alamat
`start_lba×blksz+offset`); di bawahnya `blkdev_read/write
0x2066F0/0x2068F8` tidak punya cek batas LBA, transfer
nyata `blx [blkdev+0x20]` baca / `blx [blkdev+0x24]` tulis,
UFS type 2 blksz `0x1000` read `0x2430DC` write `0x2430B8`
register `0x243162`, switch LU `0x243034`/`ufs_switch_part
0x244088` (brutal10 §1). DA1/DA2 memakai stack sejajar
sendiri (di atas), bukan memanggil API preloader ini —
jadi "preloader storage API" bukan permukaan host di
lapis mana pun; ia hanya relevan sebagai konsumen
internal boot (bootctrl/seccfg/env) dan sebagai pembaca
image boot berikutnya.

## 2. Gerbang sesudah kontrol, satu per satu

### 2.1 SLA — gerbang registrasi DA2, bukan gerbang storage

Registry besar DA2 hanya didaftarkan caller tunggal
`0x69D0` dari handler SLA `0x2000B` sesudah `sla_verify`
sukses (brutal14 §0). Pra-SLA permukaan tulis DA2 nol;
id mentah jatuh sentinel. Preloader tidak punya gerbang
SLA sama sekali (config `0x5` SBC+DAA, SLA nonaktif,
dispatcher tanpa cmd auth/SLA — brutal10 §4, brutal20 §5);
DA1 juga tidak (brutal69 gerbang 3). Maka: kontrol
preloader/DA1 tidak "melewati SLA" sebagai temuan —
SLA hanya ada di satu pintu (registrasi DA2), dan
garpu-b memang didefinisikan menghindarinya, bukan
membuktikannya bisa dilewati. Replay EMSG tetap syarat
capture seunit yang belum diketahui ada/tidak
(aio-hardbrick; brutal71 faktor R).
**Keyakinan: tinggi (±95%)** — caller tunggal + tabel
registry terpetakan, dihitung ulang sebagian run ini.

### 2.2 Policy DA2 img_auth — hidup hanya satu kombinasi state

Policy `0x11BEC` atas tabel `0x65FB0`: out `+4`
hash_binding=bit2, `+8` img_auth=bit1, `+0xC`
dl_forbidden=bit0; byte dipilih `0x4A7BC` dari
sboot×lock, `02` hanya terbaca pada sboot=1 & lock≠3
(byte `+0x16`). Dihitung ulang run ini: 20 entri `02`
(default, preloader, lk, logo, tee1/2, oemkeystore,
keystore, md1img/modem, md1dsp, md1arm7, md3img,
cam_vpu1-3, spmfw, mcupmfw, odmdtbo, dtbo + alias),
84 entri nol (boot, vendor_boot, init_boot, recovery,
vbmeta*, super, userdata, sgpt/pgpt, seccfg, nvram,
proinfo, persist, dll). `dl_forbidden`/`hash_binding`
tidak pernah 1 di kombinasi mana pun — cabang
hash-binding `write_data 0x2ED4–0x2F6E` dan preloader
`0x8FFE/0x906C` mati konstanta tabel (brutal15 §2–3, §6).
Pada img_auth=1, chunk wajib lolos external-signature
hash-list (`0x46774`, cert-chain + nama partisi) atau
`seclib_image_check 0x469BC` embedded; preloader khusus
legacy RSA `0x45200` + ver-check `0x48938` + ACC
(brutal15 §3.4, §6). Pada policy 0 — termasuk boot/
vendor_boot/vbmeta di semua state — DA2 tidak
memverifikasi image sama sekali; keasliannya urusan
boot (§2.4–2.5). Tulis mentah `0x10004` menolak rentang
berpolicy ≠0 (`0xC002000C`), jadi tidak ada jalur DA2
yang melewati img_auth daftar `02` selain mengubah
state sboot/lock itu sendiri.
**Keyakinan: tinggi (±95%) untuk tabel/gerbang;
keadaan sboot/lock unit anonim tidak diketahui** —
kolom mana yang aktif di unit brick adalah fakta unit,
bukan offline.

### 2.3 img_auth preloader — cert-chain sebelum muat, hash sesudah muat

Boot berikutnya menilai ulang dari storage:
`part_load 0x234B54` membaca header `0x200` B (magic
`0x58881688`), lalu bila `img_auth_required`
(`0x23CBF4()` dari getter sec `0x249704/0x24971C`) ≠0:
cert-chain `0x249E8C(nama_partisi, nama_image)` **sebelum**
image dimuat (gagal = assert `0x23604C`, berhenti),
muat via `blkdev_read`, lalu hash `0x24A14C` terhadap
hash dari cert terverifikasi (gagal = assert, tidak
lanjut ke LK). LK komposit tiga sub-image dan
TEE/ATF/mcupm/sspm melewati gerbang yang sama
(brutal10 §2). Konteks sec diisi `sec_init 0x23C704`
dari partisi `seccfg` + efuse sebelum USB; pointer
struct-nya `0x2769D0` adalah target teoritis TXWIN
paket 8 (brutal20 §3.4) — tetapi itu korupsi keputusan
satu sesi/boot, bukan perubahan storage: boot bersih
berikutnya membaca seccfg/efuse yang sama dan menilai
image yang sama dengan hasil yang sama. Image editan
di storage tetap tidak sah di boot bersih.
**Keyakinan: tinggi (±90%) urutan/gerbang; isi kripto
seclib internal pengecualian brutal10 §6.**

### 2.4 seccfg — lock/dm-verity, bukan sboot; self-heal di LK

Struct on-disk hanya `2×0x3C` di kepala partisi 8 MiB
(major `+0`, bak `+0x3C`): magic `0x4D4D4D4D`, lock_state
`+0x0C`, dm-verity state `+0x10`, hash `0x20` B di `+0x1C`
atas `+0..0x1B` dengan transformasi yang identitasnya
belum ditutup (brutal38 §1). **sboot/img_auth bukan
field seccfg** — di preloader dari basic-config
compiled-in `0x11/0x11`; dump seccfg tidak membuktikan
sboot unit. State 3 = unlocked (satu-satunya yang
membuka need-unlock LK); preloader hanya membaca major
(invalid → default RAM state 1, tanpa menulis), LK
membaca major+bak dan men-self-heal (restore bak /
default ditulis ke storage) sebelum fastboot
(brutal38 vonis). Akibat kondisional: menulis seccfg
bukan bagian write-set sah (§3) — ia tidak membuka
img_auth (bukan fieldnya), hash-nya tidak bisa
dihitung ulang host secara terbukti, dan LK akan
menimpa state invalid sebelum host menilai. Lock
state unit anonim tidak diketahui; ia juga ikut
menentukan kolom policy DA2 §2.2 (lock≠3).
**Keyakinan: tinggi untuk struktur/divergensi parser;
sedang untuk semantik state selain 3; transformasi
hash terbuka.**

### 2.5 vbmeta/AVB/ARB di LK — gerbang boot yang tidak disentuh DA

LK `avb_slot_verify 0x60768` → `avb_vbmeta_image_verify
0x61928` (magic `AVB0`, safe-add semua offset/size,
algoritma ≤5, hash+RSA) → descriptor iterator `0x5d11c`
+ validator per-tag sama-persis (hash `0x5d6c8`,
hashtree `0x5d81c`, chain `0x5c6c8`). Kunci vbmeta
dipercaya hanya bila SHA-256-nya = hash OEM tertanam
dan RSA-2048 persis (`avb_hal_verify_public_key
0x5c030`), atau device unlocked. Anti-rollback: satu
indeks OTP group 2 untuk semua location
(`avb_hal_read_rollback_index 0x5bf38`, argumen location
diabaikan) + gerbang Tran `proinfo+0x220200` magic
`0x0d7a5525` flags bit1 (`0x5b374/0x5b458`). Hashtree
tidak diverifikasi LK — diterjemahkan jadi cmdline
dm-verity kernel; hash descriptor (boot/recovery)
diverifikasi LK nyata (brutal18-avb §2–6). Paket stok
V612: vbmeta trio alg 1 SHA256_RSA2048 rollback 1
flags 0 (brutal67 §1.1) — lolos gerbang ini untuk unit
segenerasi, dengan plafon indeks ARB OTP/proinfo unit
yang tak terbaca offline. Sampel vbmeta flags-2 lokal
provenance-nya tak terverifikasi dan dikeluarkan dari
inventaris; flags-2 pun tetap butuh signature OEM atas
vbmeta itu sendiri. Chained vbmeta_system/vendor:
validate-partition LK hanya menerima nama `"recovery"`
(`0x5c1cc`), jadi mereka lewat chain descriptor vbmeta
utama atau tidak diverifikasi LK — mana yang terjadi
di boot nyata belum tertutup (brutal18-avb §4, §7).
**Keyakinan: tinggi (±90%) parser/kepercayaan kunci;
sedang untuk jalur chained nyata + nilai ARB unit.**

### 2.6 RPMB/WP — severity sesi, bukan gerbang otorisasi tulis

Clear-WP adalah tulis persisten pra-SLA nyata tapi
efek-samping sesi: tiap `platform_init` DA1 yang lolos
init UFS menjalankan `ufs_clr_write_protect 0x2088B8`
(BOOT1/BOOT2/USER, wp_type 4, argumen tetap, tanpa input
host, return hanya dilog), diulang di init DA2
`0xFC94→0xFB78→0xFAF0` — maks 3+3 counter RPMB terbakar
per rangkaian sesi, WP tertinggal terbuka persisten
bila sesi putus (brutal46 vonis; ledger H brutal67 G4,
bukan Q/S). Host pra-SLA tidak punya handler baca/tulis
RPMB di DA1/DA2; fungsi data-read/write/program-key
tidak ada (string yatim); kunci HMAC turunan seclib
label `"RPMB KEY"` `0x238924→0x238C0C`, bukan dari
host/proinfo/frp. Di preloader, rutin RPMB/WP wilayah
`0x243000–0x244000` tidak berada di jalur
`partition_op` biasa; pemanggilnya seccfg/efuse
(brutal10 §1.4). Residu S_b yang konkret tinggal:
clear-WP gagal diam-diam (mis. counter habis) + entri
WP aktif → tulis range terproteksi gagal di device
(brutal69 gerbang 6). Keadaan WP/counter unit tak
terbaca offline, nol denominator.
**Keyakinan: tinggi untuk mekanisme/ketiadaan handler;
massa residu tak teridentifikasi.**

### 2.7 Slot/retry/bootctrl — misc tanpa integritas kriptografi

Bootctrl `0x20` B di misc `+0x800`: suffix `+0`, magic
`0x42414342` `+4`, version `+8`, nb_slot `+9`,
slot_info `+0xC/+0xE` (priority bit0-3, retry bit4-6,
successful bit7), CRC32 standar atas 28 byte pertama
di `+0x1C` — CRC bukan MAC. Tiga parser beda aturan:
preloader magic+CRC, LK magic saja (`0x4b110`), HAL
CRC saja; BCB misc `+0` `0x800` B tanpa magic/CRC/versi
sama sekali, virtual-AB misc `+0x8000` tanpa CRC
(brutal18-bcb §2, §4). Pilihan slot preloader:
`get_slot_suffix 0x207068` banding priority nibble;
konsumen retry/successful/unbootable `0x207100/
0x207250/0x207318` baca-modifikasi-tulis struct yang
sama. Dua batas yang mengikat: (a) gagal muat LK di
main preloader = berhenti boot itu, **tidak ada
fallback slot sebelah di jalur muat** (brutal10 §2.3) —
retry hanya bisa bekerja antar power-cycle lewat
decrement, syarat successful slot aktif = 0 dan slot
sebelah sehat; misc unit sehat acuan `0x9e/0x9f`
successful=1 kedua slot, jadi retry-slot mati untuk
keadaan itu (aio-hardbrick). (b) LK `get_active
0x4b340` hanya priority; successful/retry/suffix
diabaikan untuk pilihan aktif. Keadaan misc unit brick
tidak diketahui — inilah diskriminator D1 brutal67
(q 0,8–0,95 bila memang cuma slot/misc), bukan fakta.
**Keyakinan: tinggi format/parser; sedang untuk
dinamika retry antar-boot (belum uji perangkat);
keadaan unit nol data.**

### 2.8 GPT/layout/LU + super/data — gerbang Q, bukan S

`partition_op` percaya penuh entri GPT (start/nr_sects/
LU/nama stride `0x14`, flag valid sekali parse
`gpt_parse 0x22475C`, tanpa re-validasi per akses —
brutal10 §1.3); `part_load` bahkan melewati cek batas
itu. Layout acuan diketahui persis (scatter V612 =
GPT dump acuan 58 partisi offset demi offset, brutal67
§1.1), tetapi GPT unit brick belum dibaca — force-BROM
sudah mati bersyarat justru karena GPT sehat tidak
punya entri preloader (aio-hardbrick). Configure-LU
(maks 4 tulis persisten bila pemicu terpenuhi,
brutal42/43 via brutal67 G4) dan clear-WP adalah
paparan otonom sesi ledger H, terjadi juga pada sesi
gagal. Super/dynamic, userdata/metadata, identitas
(nvram/proinfo/seccfg) adalah gerbang hasil Q
(G1/G5 brutal67), bukan gerbang tulis: storage bisa
tertulis sempurna dan boot tetap gagal/degradasi
bila generasi/varian (Base vs Global), metadata, atau
identitas tidak cocok.
**Keyakinan: tinggi layout acuan; keadaan unit terbuka.**

## 3. Kelas yang harus ada di storage agar boot berikutnya sah

Dinyatakan sebagai kelas/write-set ledger (W* brutal67
§2), bukan prosedur: prinsipnya slot A saja (slot B =
jalan balik), vbmeta+misc commit terakhir, nol tulis
preloader/GPT/seccfg/RPMB/identitas.

- **Nol image (D1):** bila kerusakan hanya slot/misc,
  yang berubah hanya metadata misc (bootctrl `0x800/
  0x20` + BCB seperlunya). Nol image adalah write-set
  sah terkecil; syaratnya slot tujuan benar-benar sehat
  — tak terbukti offline.
- **Inti boot-chain slot A (D2/D3, W2):** lk_a, tee_a,
  mcupm_a, sspm_a, gz_a, boot_a, vendor_boot_a, dtbo_a,
  lalu vbmeta_system_a + vbmeta_vendor_a + vbmeta_a
  sebagai penutup, misc slot-active paling akhir.
  Total image 123.482.016 B. Ini kelas yang menutup
  rantai: mcupm/sspm/tee/lk lolos img_auth cert-chain
  preloader (§2.3) sekaligus policy DA2 daftar `02`
  (§2.2), boot/vendor_boot/dtbo lolos hash AVB LK dan
  vbmeta trio lolos hash-OEM/ARB (§2.5). Firmware
  pendamping (md1img/spmfw/pi_img/dpm/scp, W2+
  +64.657.712 B) hanya bila hash awal mismatch.
- **Restore penuh slot A (D4, W3):** W2+ + super Base
  4.470.609.496 B (total 4.658.749.224 B); super_empty/
  userdata format adalah keputusan data (S1) di luar
  inti, bukan syarat boot sah.
- **Tidak pernah di W*:** preloader LU0/LU1, pgpt/sgpt,
  seccfg, nvram/nvdata/nvcfg/proinfo/protect/persist/
  frp/otp, metadata, tranfs/tkv/logo, seluruh slot B.
  Alasannya per gerbang di §2: preloader/GPT mengubah
  penilai itu sendiri (eskalasi brick), seccfg tidak
  membuka apa pun (§2.4), identitas unit lain tidak
  boleh dipakai (G5), RPMB/WP bukan ditulis host (§2.6).
- **Yang tidak bisa diganti kelas lain:** image editan/
  unsigned untuk daftar `02`, vbmeta bertanda tangan
  kunci non-OEM, rollback di bawah indeks OTP unit,
  dan image generasi/varian salah (D9) — semuanya gagal
  di §2.2/§2.3/§2.5 walau tulis storage-nya sempurna.
  Kontrol DA1 mengubah siapa yang menulis, bukan apa
  yang dinilai sah boot berikutnya.

## 4. Yang sudah tertutup ledger (jangan daur ulang)

- Force-BROM mati bersyarat (GPT sehat tanpa entri
  preloader); BOOT_MISC0/USBDL praktis mati; Kamakiri2
  syarat sudah BROM; crash preloader tidak jatuh ke
  BROM (aio-hardbrick).
- DA2 pra-auth mati; registry pasca-SLA hanya lewat
  SLA; policy dl/hash mati konstanta; register mentah
  `0xE0003/0x20009` + update-fw `0x20010` mati
  konstanta build ini (brutal14 §2).
- Picachu vtable `0x2768A4` mati sebagai endgame
  (setter menimpa balik sebelum dispatch, brutal20 §2);
  TXWIN tidak membuka SLA/storage (brutal20 §5).
- AVB parser LK tanpa celah host; BCB/bootctrl
  storage-taint saja; seccfg oracle tidak pasif dan
  bukan field sboot (brutal18, brutal38).
- RPMB host pra-SLA tidak ada; clear-WP severity H,
  bukan jalur (brutal46). Configure-LU idem H.
- Restore stok ≥v612 sebagai jalan gratis gugur
  (DA2 SLA internal); L_ota=0 publik terindeks
  satu-satunya sub-titik berdenominator (brutal71).
- Semua sudut offline brutal83 tertutup brutal84–88;
  sisa hanya fakta lapangan/donor (brutal89).

## 5. Keyakinan per gerbang + Δ probabilitas

| Gerbang | Vonis kondisional | Keyakinan |
|---|---|---|
| SLA registrasi DA2 | Satu pintu, caller tunggal; preloader/DA1 tanpa SLA | Tinggi ±95% |
| Policy DA2 img_auth | Hidup hanya sboot1+lock≠3 daftar `02`; dl/hash mati tabel (dihitung ulang) | Tinggi ±95% tabel; state unit ? |
| img_auth preloader | Cert sebelum muat + hash sesudah; korupsi sesi tidak persisten | Tinggi ±90% |
| seccfg | Lock/dm-verity saja, self-heal LK, hash transform terbuka | Tinggi struktur; sedang semantik |
| vbmeta/AVB/ARB LK | Hash-OEM RSA2048 / unlocked; ARB OTP group2 + proinfo | Tinggi ±90%; chained/ARB unit ? |
| RPMB/WP | Clear-WP otonom H; nol handler host; residu WP/counter | Tinggi mekanisme; massa ? |
| Slot/retry | Format/parser tuntas; retry antar-boot syarat successful=0 | Tinggi format; sedang dinamika |
| GPT/LU/super | Layout acuan persis; unit belum dibaca | Tinggi acuan; unit ? |
| S_b (tulis \| kontrol DA1) | Struktural terbuka, <1, numerik tak teridentifikasi | Urutan tinggi; titik tidak ada |
| Q (boot sah \| tertulis) | q_i berjangkar W*/V612, w_i terbuka, titik 0,36 placeholder | q sedang; Q tak teridentifikasi |

**Δ probabilitas: 0,00pp.** Run ini tidak membawa bukti
baru yang menggerakkan faktor mana pun — verifikasi
hash/policy/string mengkonfirmasi ledger, bukan
menambah denominator. U tetap `0,6176377227799%`
placeholder kontinuitas, plafon S_b=1
`5,2048781706700%`, target ≥60% belum tercapai dan
tidak bisa dicapai dari sudut ini (brutal71/89).
Diskriminator termurah tetap di luar offline: tiga
fakta sesi berbayar yang sudah terjadi (capture/error/
keadaan unit), lalu keadaan misc/GPT/seccfg/RPMB unit,
lalu donor kelas S_b/Q (brutal82/89) — menyebutnya
bukan izin menjalankannya.

## 6. Pengecualian eksplisit

Keadaan unit brick nol data di semua gerbang bertanda
`?` di §5 (build/era, sboot/lock, misc/slot, GPT,
seccfg, WP/counter RPMB, indeks ARB, generasi/varian
Base-Global). Daun driver UFS/SCSI di bawah vtable,
isi kripto seclib/RSA internal, perilaku assert
(hang vs reset), jalur chained-vbmeta nyata, dan
dinamika retry antar-boot belum uji perangkat.
Build unit lain bisa menggeser offset/layout (faktor
0,90 brutal71). "Tertutup" berarti tertutup pada
binary/bahan acuan ber-hash di atas, bukan mustahil
mutlak untuk material privat yang tidak ada di meja.

**Vonis akhir brutal91: andaikan kontrol tercapai,
storage memang tersedia di lapis DA1 (stack terinit,
SLA/policy bukan gerbangnya) dan penuh di DA2
pasca-SLA (policy img_auth bersyarat), tetapi tidak
tersedia dari kontrol preloader saja; dan di semua
lapis boot berikutnya tetap dinilai img_auth
cert-chain preloader, seccfg lock/dm-verity, AVB
hash-OEM + ARB OTP/proinfo di LK, slot/retry misc,
serta residu RPMB/WP — sehingga hanya kelas image
stok bertanda tangan segenerasi (W* slot A + vbmeta
trio + misc commit terakhir, nol preloader/GPT/
seccfg/identitas) yang membuat boot sah. Semua itu
sudah ada di ledger brutal10/14/15/18/20/38/46/67/
69/71/82/89; run ini hanya memisahkan tiga lapis
kontrol dan memverifikasi hash + tabel policy dari
binary. Mentok, ΔU 0,00pp, U 0,6176377227799%,
plafon 5,2048781706700%, target ≥60% belum tercapai.**
