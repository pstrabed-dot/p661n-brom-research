# Brutal93-C — Rantai kepercayaan antar komponen: graf utuh, pinjaman transitif gugur di prasyarat tulis, ΔU 0,00pp — 31 Des 2026

Offline, tanpa PoC/payload/prosedur host/flash, HP tidak
disentuh. Dibaca asli run ini: brutal89 (sintesis mentok),
brutal90-panel+platform, brutal91-gabungan+storage-boot,
brutal92-gabungan+lateral; untuk tepi graf: brutal12
(policy img_auth), brutal13 (closure LK: modem/SCP/SSPM/
GZ/FDT/thermal), brutal15 (verify-chain DA2), brutal20
(logo/env sisa), brutal3-pmic-0xc7. Ini audit graf
kepercayaan, bukan bedah binary baru: nol offset baru
diklaim, nol lead mati dihidupkan (force-BROM, BOOT_MISC0/
USBDL, Kamakiri2, DA2 pra-SLA, TXWIN akumulasi — semua
tetap vonis brutal89/91/92).

## Vonis

**Nol permukaan baru, ΔU eksak 0,00pp.** U kontinuitas
tetap 0,6176377227799%, plafon sensitivitas S_b=1 tetap
5,2048781706700%, jarak ke 60% tetap 59,382pp/54,795pp
(brutal89/92). Graf kepercayaan P661N ternyata **sudah
terpetakan tepi demi tepi** di ledger, hanya belum pernah
digambar sebagai satu graf; sesudah digambar, setiap
kandidat "komponen dipercaya tapi tak diaudit" jatuh ke
satu dari tiga kelas lama: (i) di belakang cert-chain/
hash dengan input storage — prasyaratnya tulis storage
yang justru sedang dicari; (ii) internal firmware
coprocessor tanpa kanal input host/AP di keadaan brick;
(iii) state integritas lemah (para/misc/seccfg/expdb/
proinfo) yang penulis sah sempitnya hanya bisa menulis
nilai tetap/terbatas. Kepercayaan transitif yang bisa
"dipinjam" hanya satu dan sudah dihargai: image stok
bertanda tangan segenerasi (kelas W* brutal67/91, faktor
Q) — itu definisi restore sah, bukan celah, dan tetap
butuh pintu tulis (B/L/R) yang belum terbukti.

## 1. Graf kepercayaan (siapa memverifikasi siapa)

| Penilai | Yang dinilai | Mekanisme | Input | Kanal host pra-auth? |
|---|---|---|---|---|
| BootROM/efuse | preloader | SBC (dump BROM MT6833 tidak ada, brutal90) | storage LU boot | tidak |
| Preloader (sboot=1 compiled-in `0x11/0x11`, brutal12) | lk/sspm/mcupm/tee/gz/pi_img slot aktif, boot_para/dconfig | cert-chain sebelum muat + hash sesudah muat (brutal91 §2.3); semua nama slot jatuh policy **default** sama keras (brutal12 §3.2) | storage | tidak |
| Preloader | DA1 dari host | signer K2 Transsion (brutal92-2) | host USB | **ya — gerbang g/B** |
| DA1 | DA2 | hash DA2 terpaku DA1 segenerasi (brutal92-2) | host | sesudah DA1 lolos |
| Server SLA | registrasi registry DA2 | EMSG, caller tunggal (brutal91 §2.1) | host+server | **ya — gerbang R/S_DA** |
| DA2 (policy `02`, hanya sboot=1 & lock≠3) | lk/logo/tee1-2/oemkeystore/keystore/md1img/md1dsp/md1arm7/md3img/cam_vpu1-3/spmfw/mcupmfw/odmdtbo/dtbo + default | ext-sig hash-list atau seclib cert-chain+hash+versi, **cek nama cert vs partisi** `0x45FAC` (brutal15 §4-5) | host pasca-SLA | tidak (pasca-SLA) |
| DA2 | boot/vendor_boot/vbmeta*/seccfg/proinfo/GPT/super/dll | **tanpa verifikasi** — kepercayaan ditunda ke penilai boot (brutal15 §8) | host pasca-SLA | tidak |
| LK loader generik | logo, dtbo, dconfig, modem sub-image, scp, dpm, spmfw | cert-chain + hash + version, nama strncmp `0x20`, cap ukuran (brutal13 §5-6, brutal20 §5) | storage | tidak; modem parser jalan di `fastboot_init` sebelum thread fastboot |
| LK AVB | vbmeta (hash kunci OEM tertanam, RSA-2048) → hash descriptor boot/recovery; hashtree diteruskan ke dm-verity kernel; ARB indeks OTP group 2 + flag proinfo (brutal91 §2.5) | AVB | storage | tidak |
| LK | seccfg (major+bak, self-heal), misc/bootctrl (CRC32), BCB (tanpa integritas), para env (sig `ENV_v1` + checksum aditif), expdb, proinfo (token auth, flag ARB) | integritas lemah/tanpa kunci | storage | hanya penulis sempit §3 |
| ATF/TEE (dimuat preloader) | LK via SMC: DEVAPC default, `set_hw_locked_in_atf`, SPMFW SMC (brutal85/13) | SMC dari LK saja | LK | tidak |
| Coprocessor (mcupm/sspm/scp/modem/dpm/spmfw/cam_vpu) | AP via shared-memory/mailbox/CCCI/IPI | firmware bertanda tangan; IPC internal **tidak diaudit** | AP kernel/LK | tidak di keadaan brick |
| PMIC MT6359 / sub-PMIC MT6360 (charger) | daya/RTC/boot-reason; threshold thermal dari FDT+sensor (brutal13 §7) | register; MT6360 I2C tidak diekspos host | sensor/host cmd `0xc7` | ya, tapi kelas daya saja (brutal3) |

Dua sifat graf yang menentukan: **(a)** tidak ada tepi
dari host pra-auth ke komponen mana pun selain DA1
(signer) dan SLA — semua tepi lain inputnya storage
atau komponen yang sudah lolos tepi sebelumnya;
**(b)** penilai tidak pernah menilai ulang asal-usul
penulis storage — boot bersih menilai image/state apa
adanya. (b) adalah definisi masalah brick itu sendiri,
bukan celah baru: siapa pun yang sudah bisa menulis
storage memang menang, dan ledger menghargai pintu
tulisnya di B/L/R, bukan di graf ini.

## 2. Komponen "dipercaya tapi tak diaudit" — vonis per komponen

- **Firmware coprocessor internal (mcupm/sspm/gz/tee/
  scp/modem/dpm/spmfw/cam_vpu/pi_img): BERTAHAN sebagai
  utang audit, GUGUR sebagai permukaan.** Benar belum
  pernah dibedah internalnya (loader-nya di LK/preloader
  sudah: header `0x200`, magic, cap, nama, cert sebelum
  data, hash sesudah — brutal13 §6). Tapi permukaannya
  (mailbox, IPI, CCCI shared-memory, SMC TEE) inputnya
  AP yang sedang jalan; di unit brick tidak ada AP,
  host tidak punya kanal ke coprocessor, dan image-nya
  sendiri digerbang cert preloader/LK. Parser header
  pra-cert di loader adalah satu-satunya bagian yang
  menyentuh data belum terverifikasi, dan bounds-nya
  sudah terpetakan. Mengaudit internalnya tanpa kanal
  input tidak bisa menggerakkan massa — kelas yang sama
  dengan §1.8 brutal89 (di luar cakupan sah).
- **Logo: GUGUR.** Verify `0x1f36c` gerbang keras
  sebelum load/decompress, cap `logo_size<=0x1000000`
  signed, `logo-offset*` env atoi (brutal20 §5, brutal4
  gerbang 12). Decompressor internal tidak dibedah
  baris-per-baris (utang audit), inputnya partisi
  bertanda tangan. Logo korup/unsigned hanya menurunkan
  peluang LK tercapai (sudah di L), bukan membuka apa pun.
- **dtbo/odmdtbo/dconfig/FDT overlay: GUGUR sebagai
  permukaan, satu tepi BERTAHAN sebagai utang.** dtbo
  dobel-gerbang: policy DA2 `02` + cert/hash/version
  loader LK; dconfig cert dulu, cap `0x20000`, baru
  ufdt overlay (brutal13 §5). Internal ufdt/libfdt tidak
  diaudit baris-per-baris (brutal13 §9b) — input blob
  terverifikasi. Yang bertahan: apakah chained
  vbmeta_system/vendor benar diverifikasi LK di boot
  nyata belum tertutup (brutal18 §4/§7 via brutal91
  §2.5) — tepi kepercayaan tertunda DA2→LK yang belum
  terkonfirmasi ujungnya. Tetap pasca-tulis/pasca-SLA,
  jadi ΔU 0 walau jawabannya "tidak diverifikasi":
  yang bisa menulis vbmeta_system tanpa SLA sudah
  punya primitif yang lebih kuat.
- **Modem: GUGUR.** Sub-image cert+hash, CCCI/FDT
  storage-taint, parser jalan otomatis di fastboot_init
  sehingga image modem korup adalah DoS rantai LK
  (sudah kelas L), bukan tuas host (brutal13 §6).
- **Charging/thermal: GUGUR.** Tidak ada parser thermal
  di LK; threshold FDT, input sensor/PMIC, KPOC/
  off-mode-charge env literal `0/1` (brutal13 §7).
  Satu-satunya kanal host adalah PMIC cmd `0xc6/0xc7`
  preloader tanpa whitelist register — sudah diaudit
  tuntas brutal3: efek daya/reset/boot-reason/2sec-flag,
  nol register menyentuh SLA/seccfg/efuse/storage;
  hipotesis rail-UFS donor-only dan tidak dihidupkan
  di sini. MT6360 charger tidak terjangkau host.
- **oemkeystore/keystore: GUGUR.** Hanya nama di tabel
  policy; tidak ada parser keystore di LK, kunci OEM
  adalah hash tertanam (brutal18). Di DA2 keduanya
  policy `02`.
- **TEE/GZ loader di LK: TIDAK ADA** (nol string/xref,
  brutal13 §6) — dimuat preloader/ATF, tepi SMC-nya
  hanya dari LK. DEVAPC default dipegang TrustZone dan
  terbukti tak terpublikasi (brutal85) — utang fakta
  silikon, bukan permukaan host.

## 3. Parser input-bukan-host yang bisa dipengaruhi state

Kelas ini yang paling menjanjikan di atas kertas karena
integritasnya lemah; yang membunuhnya adalah penulisnya:

| State | Integritas | Penulis tanpa primitif tulis | Nilai yang bisa dibentuk | Konsumen parser |
|---|---|---|---|---|
| para env | checksum aditif + sig tetap | LK `set_env` literal saja (13 situs) | `0/1/start/pass/fail` | scp on/off, off-mode-charge, hibboot/resume→cmdline, logo-offset atoi, usb2jtag, md1_ccb_cap_gear |
| misc bootctrl/BCB | CRC32 / tidak ada | LK `set_active` (bersyarat LK tercapai) | pilihan slot | preloader slot/retry — **sudah dihargai L_slot** |
| expdb LK_LOG_STORE | header struct tetap | `oem printk-ratelimit` locked | `DISA/ENAB` tetap | kedump/expdb parser boot berikut — kelas log |
| proinfo | magic flag ARB; token auth storage | preloader cmd `0x95` isi tetap internal | tidak ada pilihan host | LK auth token, ARB flag |
| seccfg | SHA-256 tanpa kunci + transformasi belum tertutup | tidak ada (LK self-heal menimpa invalid) | — | lock/dm-verity; bukan field sboot (brutal91 §2.4) |
| GPT | tanpa integritas, percaya penuh entri | tidak ada (configure-LU/clear-WP otonom argumen tetap = severity H) | — | `partition_op`/`part_load` semua tahap |
| PMIC latch/flag | register | cmd `0xc7` host preloader | boot-reason, 2sec-reboot, WDT config | klasifikasi boot berikut — kelas daya brutal3 |

Pola seragam: **integritas lemah × penulis terkungkung
= tidak ada kontrol**. Nilai bebas (mis. string `resume`
ke cmdline kernel, entri env bebas, entri GPT bebas)
hanya bisa dibentuk penulis yang sudah punya tulis
storage — sirkular. Kombinasi antar-state juga tidak
menambal (searah brutal92-6 §3): expdb+para+misc
bersama tetap tiga nilai tetap, bukan satu nilai bebas.
Satu-satunya state yang efeknya kelas boot adalah misc
slot, dan massa keadaannya sudah di L — menghargainya
lagi di sini dobel-hitung.

## 4. Kepercayaan transitif yang bisa dipinjam — semua gugur kecuali yang sudah dihargai

1. **Indeks kunci tunggal 0** untuk semua 18 entri
   policy preloader (brutal12 §4.3): pelemahan desain
   nyata, tapi pinjamannya mensyaratkan kunci cert itu
   sendiri — kompromi kunci bukan jalur gratis, dan
   cek nama cert vs partisi (DA2 `0x45FAC`, loader LK
   strncmp nama) menutup tukar-antar-partisi. **Gugur.**
2. **Policy default karena nama slot tak cocok**
   (`lk_a`≠`lk`, `tee_a`≠`tee1`, sspm/mcupm tanpa entri):
   default sama kerasnya di preloader dan DA2 — rapuh
   terhadap perubahan tabel vendor, bukan celah build
   ini (brutal12 §3.2, brutal15 §9). **Gugur.**
3. **Image bertanda tangan model/generasi lain nama
   sama**: secara graf memang akan dinilai dari cert+
   nama+hash+versi, bukan dari asal unit — inilah
   pinjaman transitif satu-satunya yang nyata, dan ia
   persis kelas W*/Q (restore stok segenerasi,
   brutal67/91). Semantik baseline cek versi
   (`0x48B1C` DA2, `0x6e910` LK) terhadap rom-info
   storage belum tertutup penuh (utang audit), tapi
   menempatkan image tetap butuh pintu tulis B/L/R.
   **Bertahan sebagai definisi Q, ΔU 0.**
4. **Kepercayaan tertunda DA2 policy-0 → AVB LK**:
   boot/vbmeta ditulis tanpa verifikasi DA2 karena LK
   menilai saat boot; rantai ini utuh kecuali tepi
   chained-vbmeta §2. **Gugur sebagai permukaan**
   (pasca-SLA), bertahan sebagai utang konfirmasi.
5. **Oracle baca LK `oem dump`** (seccfg/frp/vbmeta/
   preloader/lk/scp/sspm/gz/dll): informasi keadaan,
   bukan otorisasi; sudah di L, jangan hargai dua kali
   (brutal92-6). **Gugur.**
6. **Coprocessor yang sudah jalan dipercaya AP**
   (SSPM thermal reboot, MCUPM DVFS, modem smem):
   kepercayaan arah keluar dari komponen bertanda
   tangan; host tidak bisa menyuntik ke arah sebaliknya
   tanpa AP. **Gugur.**

## 5. Cara bukti full-software (offline, tanpa perangkat)

Utang audit yang bertahan bisa ditutup dari meja;
kriteria promosi memakai empat syarat brutal92-6
(terjangkau pra-auth, kontrol host, efek berguna, tidak
dobel-hitung) — gagal satu, tetap kelas lama:

1. **Matriks pengikatan cert**: enumerasi statis field
   cert yang benar-benar dibandingkan di tiap penilai
   (preloader seclib, LK loader, DA2 seclib/ext-sig):
   nama, indeks kunci, hash, versi, OID. Menutup
   pertanyaan "pinjaman antar-model/antar-partisi"
   secara definitif tanpa perangkat.
2. **Tepi chained-vbmeta**: telusuri statis pemanggil
   `avb_slot_verify`/chain descriptor di LK sampai
   daftar partisi yang benar-benar diverifikasi di
   jalur boot normal vs fastboot; hasil biner.
3. **Closure per loader** metode brutal86 untuk
   ufdt/libfdt, decompress logo, parser header modem/
   scp/dpm/spmfw: penyebut fungsi + taint dari field
   header pra-cert ke alokasi/ukuran — membuktikan
   parser pra-verifikasi tidak punya store terkendali
   field, atau menemukan yang punya (satu-satunya
   hasil yang bisa mengubah kelas).
4. **Fuzz diferensial inert** gaya brutal88 untuk
   parser state §3 (para/misc/BCB/seccfg/GPT/expdb):
   divergensi antar-penilai (preloader vs LK vs DA)
   atas state yang sama; promosi hanya bila divergensi
   bisa dicapai penulis terkungkung §3, bukan penulis
   storage bebas.
5. **Inventaris image bertanda tangan publik** nama/
   versi/hash per komponen coprocessor antar-model
   MT6833 (listing saja): memetakan pinjaman §4.3
   tanpa mengunduh/menulis apa pun; hasilnya tetap
   kelas Q.

Tidak satu pun dari lima ini, bahkan bila hasilnya
paling longgar, menyentuh pengali mengikat
(A/B/g/S_b/Q_DA/L/R): semuanya hilir pintu tulis atau
di dalam komponen bertanda tangan. Nilai mereka
kejujuran ledger, persis kelas brutal84-88.

## 6. Angka jujur + pengecualian

- **ΔU eksak 0,00pp.** U 0,6176377227799%, plafon
  S_b=1 5,2048781706700%, jarak 59,382pp/54,795pp.
  Target ≥60% belum tercapai; sudut rantai kepercayaan
  tidak mendekatkannya.
- Bertahan (utang audit, bukan lead): internal
  coprocessor/IPC, internal ufdt/logo-decompress,
  tepi chained-vbmeta, semantik baseline cek versi,
  matriks pengikatan cert preloader.
- Gugur sebagai permukaan unbrick: logo, dtbo,
  modem, charging/thermal, keystore, TEE/GZ di LK,
  pinjaman kunci-tunggal/default-policy/oracle-dump,
  semua parser state §3 di luar L_slot yang sudah
  dihargai.
- Pengecualian: graf dibangun dari laporan ledger
  yang dibaca run ini (brutal3/12/13/15/20/89-92),
  bukan bedah binary baru; internal seclib kripto,
  BROM, dan firmware coprocessor di luar bahan;
  keadaan unit (slot/misc/para/seccfg/GPT/lock) nol
  data; build acuan bisa beda dari build unit
  (faktor 0,90). Keyakinan tinggi pada struktur graf
  dan vonis prasyarat; keyakinan mekanisme per tepi =
  keyakinan laporan asalnya.

**Vonis akhir brutal93-C: rantai kepercayaan
preloader→LK/DA1/DA2, img_auth, AVB/vbmeta, seccfg,
mcupm/tee/gz/scp/sspm dan pendampingnya (logo/dtbo/
modem/charging/thermal/cam_vpu/keystore) sesudah
digambar sebagai satu graf tidak menyisakan tepi
host-pra-auth baru: komponen tak-diaudit internalnya
(coprocessor, ufdt, logo-decompress) tidak punya kanal
input di keadaan brick, parser state integritas-lemah
(para/misc/expdb/proinfo/seccfg/GPT) hanya bisa
ditulis nilai tetap oleh penulis terkungkung yang sah,
dan pinjaman transitif satu-satunya yang nyata —
image stok bertanda tangan segenerasi — sudah dihargai
sebagai kelas W*/Q di hilir pintu tulis B/L/R yang
belum terbukti. ΔU 0,00pp, U tetap 0,6176377227799%,
plafon 5,2048781706700%, target ≥60% belum tercapai.
Diskriminator mengikat tetap fakta lapangan/donor
brutal89/92, bukan sudut ini.**
