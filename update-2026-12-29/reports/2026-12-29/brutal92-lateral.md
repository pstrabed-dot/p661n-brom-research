# Brutal92-6 — Lateral software: audit ulang enam permukaan pra-auth belum tuntas di ledger — 30 Des 2026

Offline, tanpa PoC, tanpa perangkat, tanpa orang lain.
Dibaca asli run ini: `brutal91-gabungan-txwin-ep0.md`,
ledger `brutal71-ledger-jujur.md` +
`brutal89-sintesis-mentok.md` + `brutal70-audit-non-da.md`,
dan enam permukaan: DA1 EMI (`alternatif-da1-emi.md`),
adbd recovery (`brutal30-adbd-recovery.md`), RPMB
(`brutal46-rpmb.md`), UFS configure
(`brutal43-ufs-configure.md`), SELinux avtab
(`brutal32-selinux-avtab.md`), LK parser
(`brutal3-parser-lk.md` + penutup `brutal13-lk-closure.md`,
`brutal20-lk-sisa.md`, `brutal88-parser-diferensial.md`,
`brutal91-storage-boot.md` §2.6). Ini audit ulang
lateral, bukan bedah binary baru: tidak ada offset baru
yang diklaim, tidak ada lead mati dihidupkan.

## Vonis

**Nol primitif baru. ΔU eksak 0,00pp.** U kontinuitas
tetap 0,6176377227799%, plafon sensitivitas garpu-b
S_b=1 5,2048781706700%, jarak ke 60% 59,382pp /
54,795pp — persis brutal91. Keenam permukaan, diaudit
ulang satu-satu dan dikombinasikan antar-permukaan,
tetap jatuh ke kelas lama ledger: DoS sesi (EMI),
mati berlapis (adbd+avtab), severity sesi persisten
tanpa handler host (RPMB clear-WP, UFS configure),
oracle baca + set_active bersyarat LK tercapai (LK
parser). Tidak satu pun memenuhi empat syarat primitif
di §1 sekaligus, dan kombinasi antar-permukaan tidak
menambal syarat yang gagal di masing-masing (§3).

## 1. Kriteria primitif (alat audit run ini)

Permukaan hanya naik kelas jadi primitif full-software
offline bila **keempatnya** terbukti dari bahan:

1. **Terjangkau pra-auth** tanpa gerbang hulu yang
   sendirinya belum lolos bukti (LK tercapai, gadget
   terikat, kunci dikenal terbaca, signer DA1 lolos).
2. **Kontrol host** atas alamat/nilai/tujuan efek —
   bukan sekadar memicu efek tetap argumen internal.
3. **Efek berguna**: tulis storage bebas, kontrol
   aliran, atau kelas boot sah baru — bukan DoS,
   severity, atau oracle baca.
4. **Tidak dobel-hitung**: massa/event-nya belum
   dihargai di A/B/L/R/H ledger (brutal71).

Gagal satu = tetap kelas lama. "Belum tuntas" di
ledger untuk keenamnya ternyata berarti sisa
tidak-tahu penyempitan (§4), bukan celah massa.

## 2. Per permukaan

### 2.1 DA1 EMI — `cmd_init_dram` (gagal syarat 2, 3)

Bug nyata dua cacat, vonis lama berdiri: parser
`0x233d68` hanya cek `emi_count <= 30`, abaikan
argumen panjang, OOB read sampai 30×0x54=0x9C0 byte
dari `buf+0x70`; wrap allocator len≥0xFFFFFFF4 →
chunk 0xc, tapi `memset` raksasa jalan **sebelum**
`recv`, jadi satu-satunya overflow tulis fault/hang
sebelum data host masuk. Penentu struktural tidak
berubah: host sudah boleh mengirim blob EMI legit
berisi record yang sama lewat jalur normal — OOB
read hanya membaca heap tak terkendali sesudah
buffer, bukan memberi kontrol data baru; vtable
tetap `0x238f70`; SLA DA2 tidak tersentuh. Hasil
realistis crash/hang sesi DA1, pulih sesi baru.
Putaran sesudahnya tidak membuka ulang kelasnya:
brutal54 §3.3 menyatakan statusnya tetap ledger
(DoS/lead lama), brutal40/45 menutup EMI
release/dram-size stub tanpa menyentuh taint apply.
Sisa tidak-tahu asli (§4) adalah taint store
apply+init DRAM dan fault handler — penyempitan
kelas DoS, bukan massa: andaikan taint ditemukan
pun, nilai yang mengalir adalah field record yang
host memang sudah boleh kirim legit (syarat 2
tetap gagal kecuali store alamatnya sendiri
diturunkan dari field — itu yang belum terbukti
dan tidak boleh diandaikan).

### 2.2 adbd recovery (gagal syarat 1, 3)

Mati berlapis, tiap lapis cukup sendiri: cabang
locked hijau gadget ADB tidak pernah terikat UDC
dan adbd dihentikan recovery; orange ≠ auth mati
(`ro.adb.secure=1` di prop.default acuan, auth RSA
tetap wajib semua cabang); orange ≠ root (drop ke
uid/gid 2000, caps dibersihkan, `root:` ditolak
non-debuggable). Pola cacat `EVP_PKEY_cmp != 0 →
authorized` di `adbd_tls_verify_cert` (kelas
CVE-2026-0073) nyata di binary acuan tapi mati dua
gerbang sebelum tercapai: gadget tak terikat +
daftar kunci dikenal tak terbaca (`/adb_keys` tidak
ada di ramdisk, `/data/misc/adb/adb_keys` di
userdata FBE tak ter-mount). jdwp compiled-out;
remount/backup/disable-verity mati exec (binary
tidak ada di ramdisk). Loan/PayJoy bukan gerbang
adbd dan adbd bukan jalan memutarnya. Ledger
konsisten: brutal70 mencatat ekor recovery/OTG +
sisa adbd-recovery tidak pernah diberi massa di
L/U — dan audit ini tidak menemukan alasan memberi
massa sekarang.

### 2.3 SELinux avtab (penutup inferensi, bukan permukaan)

Bukan permukaan serangan; ia bukti penutup gerbang
terakhir adbd. Parse avtab acuan (dua parser cocok
55.521/55.521 entri): shell uid2000 hanya
`dev_type:blk_file { getattr }`, adbd nol allow
blk_file, capability shell kosong, nol transisi ke
su/recovery/fastbootd/kernel di seluruh avtab,
permissive_map kosong, bools 0, conditional 0.
Pembanding `recovery` memang punya tulis semua
node dev_type — parser tidak buta, shell/adbd
memang tidak di daftar. Bahkan domain `su` nol
allow blk_file. Jadi andaikan orange + kunci lolos
sekalipun (keduanya gagal di §2.2), shell berhenti
di getattr. Tidak ada yang bisa dihidupkan dari
sini tanpa bukti policy unit beda — itu fakta
build unit, bukan bedah offline.

### 2.4 RPMB (gagal syarat 2, 3; severity H)

Clear-WP `0x2088B8` adalah tulis persisten pra-SLA
nyata tak bersyarat host — BOOT1/BOOT2/USER
wp_type 4, argumen tetap, counter RPMB naik per
partisi sukses, diulang tiap init DA1 (dan DA2),
return ditelan. Tapi host tidak mengendalikan apa
pun: DA1-2024 nol handler RPMB/storage-r/w, ekstra
2023 `0x40010` hanya query status yang di UFS
jatuh ke error, DA2 pra-SLA nol RPMB, fungsi
data-read/write/program-key tidak terjangkau
(string yatim tanpa xref), kunci turunan seclib
label `"RPMB KEY"` bukan dari host/proinfo/frp.
WP tertinggal terbuka persisten tidak memberi host
apa pun tanpa primitif tulis storage pra-SLA;
pasca-SLA flash penuh sudah tersedia tanpa ini.
brutal91-storage-boot §2.6 mengkonfirmasi kelas
yang sama: severity sesi, bukan gerbang otorisasi.
Massa-nya milik ledger H (severity otonom di luar
gerbang B·S, brutal71) — menghargainya lagi di
sini dobel-hitung (syarat 4).

### 2.5 UFS configure (gagal syarat 2, 3; severity H)

`configure_new_ufs` cermin RPMB: tulis persisten
pra-SLA terpicu keadaan device, bukan input host.
Masuk configure praktis tak bisa dicegah host
(tiga syarat sederhana: bBootEnable/device-desc
gagal, active/boot LU tak memenuhi hitungan,
salinan boot-LU tak cocok); sesudah geometry
descriptor terbaca nol validasi sebelum
configuration descriptor hasil hitungan internal
(LU0/LU1 boot mem-type 3, LU2 mati, LU3 sisa,
LU4–7 mati) ditulis lalu dikunci atribut 4=1,
maks 4× per sesi, hang bila baru sukses kali ke-4.
Isi yang ditulis default internal dari geometry —
host tidak memilih layout, ukuran, atau tujuan.
Risikonya nyata tapi arahnya merugikan sesi (layout
lama terganti karena pemicu transient, lock
menutup undo, host tanpa log framed/UART2 tak bisa
membedakan sesi read-only dari yang sudah
menulis), bukan membuka tulis bebas. Sama seperti
RPMB: severity H, sudah di luar gerbang B·S di
ledger; bukan primitif.

### 2.6 LK parser (gagal syarat 1; kondisionalnya sudah dihargai L)

Permukaan locked LK memang tidak kosong **bila LK
tercapai**: `download:` 128 MiB buffer tetap tanpa
eksekusi/flash, `oem dump` baca raw 25 partisi unik
allowlist (termasuk seccfg/frp/expdb/vbmeta*/
preloader/lk), `set_active:` ganti slot,
`flashing unlock` hidup tapi tetap butuh
unlock_allowed frp + auth (skip tombol bukan
bypass), getvar/socid/lks/log. Yang mati locked:
flash/erase/boot/ultraflash/tran_unlock/signature
di dispatcher; AVB/dtbo input host mati (input
dari partisi, jalur host need-unlock); cacat bounds
sparse nyata tapi hanya sesudah unlock. Penutup
sesudahnya memperkuat, bukan membuka: brutal13
closure host 358/2.242, leaf USB/kripto auth/env
para di dalam closure tapi input bukan host-bebas
(auth token dari proinfo storage, env hanya literal
tetap), FDT/modem/SCP/SSPM/GZ/hibboot/DFD/thermal
di luar closure host (storage-taint, digerbang
cert/hash); brutal20 parser fastboot dalam berbatas
keras (command maks 0x40, download cap 0x8000000),
tiga cacat parser storage mensyaratkan storage
sudah bisa ditulis; brutal88 divergensi
cert/seccfg/GPT persis ledger, GPT taint storage
internal terpercaya. Gerbang pengikatnya tetap
satu dan bukan parser: LK harus dimuat/dijalankan
preloader dan melewati init sampai thread fastboot
— belum terbukti di unit brick. Kondisional LK,
mekanisme dump/set_active terbukti kode dan massa
keadaannya sudah dihargai L (L_slot 0,10% prior
keadaan partisi, brutal70/71); oracle dump nilai
unbrick langsungnya nol dan tidak boleh dihargai
dua kali. Parser LK tidak menambah massa di luar L.

## 3. Kombinasi lateral antar-permukaan

Dicek eksplisit supaya "belum tuntas" tidak
bersembunyi di sambungan:

- **EMI → SLA/storage**: tidak ada sambungan; EMI
  di DA1 pra-`cmd_boot_to`, SLA di DA2, buffer EMI
  tak pernah di-free tapi juga tak pernah jadi
  registry/storage. DoS + severity ≠ kontrol.
- **Clear-WP + configure (urutan init sama)**:
  keduanya efek samping otonom platform_init
  argumen tetap; WP terbuka tidak membuat isi
  configure bisa dipilih host, configure tidak
  membuat handler RPMB muncul. Gabungannya tetap
  severity H, arah risikonya ke sesi sendiri.
- **adbd + avtab**: avtab menutup lapis terakhir
  adbd; tidak ada transisi policy yang bisa
  dipinjam shell/adbd ke recovery/fastbootd.
  Pola EVP_PKEY_cmp tetap mati di gadget+kunci
  sebelum SELinux relevan.
- **LK dump → unlock/flash**: dump oracle baca,
  termasuk seccfg/frp, tapi membaca state tidak
  mengubahnya; unlock tetap frp+auth, flash/boot
  tetap mati locked, download tidak dieksekusi.
  Informasi ≠ otorisasi (brutal70: jangan hargai
  oracle dua kali).
- **LK set_active + RPMB/configure**: set_active
  bersyarat LK tercapai dan sudah di L_slot;
  WP/configure pra-SLA tidak membuat LK lebih
  tercapai dan tidak mengubah kelas boot sah W*
  (brutal91: kontrol mengubah siapa menulis, bukan
  apa yang sah; img_auth/AVB/ARB/RPMB WP/slot misc
  tetap penuh).
- **EMI/adbd/LK sebagai pengganti gerbang B**:
  ketiganya gagal syarat 1 atau 2 di hulu yang
  sama dengan ledger (signer/keadaan unit/LK
  tercapai); tidak ada yang memotong garpu-b
  DA1 (B=0,14025) atau A TXWIN (0,0005 placeholder,
  akumulasi tertutup kode brutal91).

## 4. Sisa tidak-tahu yang sah (penyempitan, bukan massa)

Dicatat supaya tidak diklaim tuntas, dan supaya
tidak dihidupkan jadi lead tanpa bukti baru:

1. EMI: taint store apply `0x233ce0` → init DRAM
   `0x230870`, fault handler DA1, layout heap sesi
   nyata. Penutupnya bedah statis lanjutan/emulasi
   inert — hasil terbaiknya mempersempit kelas DoS
   atau, hanya bila store alamat terbukti diturunkan
   dari field record, membuka pertanyaan syarat 2
   baru. Sampai bukti itu ada: DoS.
2. UFS configure: setter force provision sebelum
   init (force==1 paksa, force==2 lewati; sesi biasa
   force=0), isi tabel quirk vendor `0x208F6C`,
   semantik/persistensi lock + atomisitas write
   device. Struct-escape/blx ops belum tertutup
   formal — pengecualian yang sama di seluruh
   ledger, bukan celah khusus permukaan ini.
3. RPMB: keadaan kunci terprogram/counter/conf-block/
   WP unit anonim; cabang eMMC tidak diaudit baris
   demi baris (tak terjangkau strap UFS). Fakta unit.
4. adbd/avtab: kesamaan build/state unit dengan
   acuan V571 (verifiedbootstate, debuggable, isi
   userdata/adb_keys, hash adbd), mode enforcing
   runtime (avtab membuktikan policy, bukan mode),
   label runtime node. Fakta unit/donor.
5. LK parser: daun permission partisi, CERT,
   streaming ultraflash, setter slot, USB stack
   tidak dibedah sampai daun (brutal3 §8; sebagian
   ditutup closure brutal13/20), kripto UNLOCK_VFY
   tidak dibedah, nilai runtime sec_usbdl/lock/
   PayJoy/disable_fastmeta, slot A/build lain bisa
   beda, parser GPT LK/DA2 + 49 kasus seccfg
   bak-hash-salah tak dispesifikasikan bahan
   (brutal88). Semuanya kondisional LK tercapai —
   gerbang L, bukan massa parser baru.

Tidak satu pun butir di atas adalah diskriminator
offline yang menggerakkan U; diskriminator yang
mengikat tetap brutal89/91: tiga fakta sesi
berbayar yang sudah terjadi, sampel preloader
pasca-19-Feb-2025, boot LK read-only, donor
QMU/S_b.

## 5. Dampak ledger

- A (TXWIN 0,0005): tidak disentuh; EMI bukan
  jalur akumulasi EP0 dan tidak menambal gerbang
  akumulasi brutal91.
- B garpu-b (0,14025): tidak disentuh; RPMB/
  configure adalah severity otonom di dalam sesi
  DA1 yang sudah terkondisi signer+sesi, bukan
  pengali kontrol baru. S_b tetap sensitivitas,
  plafon 5,2048781706700%.
- L (0,0013): tidak disentuh; LK parser
  kondisionalnya sudah isi L, adbd/recovery ekor
  tetap tanpa massa sesuai definisi panel32+
  (brutal70) dan audit ini tidak menemukan
  mekanisme untuk memberi massa.
- R (0,0003): tidak disentuh; tidak ada permukaan
  di sini yang membuat capture EMSG ada/utuh.
- H (severity): RPMB clear-WP + UFS configure
  terkonfirmasi tetap di sini; label sesi DA1
  "tidak read-only" berdiri, alasan meminimalkan
  sesi percobaan, bukan menambahnya.

**Vonis akhir brutal92-6: audit ulang lateral enam
permukaan pra-auth belum tuntas — DA1 EMI DoS
(OOB read heap tak terkendali + memset wrap
sebelum recv, host sudah boleh kirim record legit,
SLA tak tersentuh), adbd recovery mati berlapis
(gadget hijau tak terikat, auth tetap wajib,
uid2000, pola EVP_PKEY_cmp mati di gadget+kunci),
SELinux avtab menutup lapis terakhir (shell hanya
getattr blk_file, adbd nol, nol transisi), RPMB
clear-WP dan UFS configure tulis persisten pra-SLA
argumen tetap tanpa handler/kontrol host (severity
H, bukan primitif), LK parser oracle baca +
set_active bersyarat LK tercapai yang massa
keadaannya sudah di L (flash/boot/unlock tetap
digerbang locked/frp+auth, parser dalam berbatas
keras, sisanya storage-taint). Kombinasi
antar-permukaan tidak menambal syarat primitif
yang gagal; sisa tidak-tahu §4 penyempitan/fakta
unit, bukan massa. Nol primitif baru, nol lead mati
dihidupkan, ΔU eksak 0,00pp: U kontinuitas
0,6176377227799%, plafon S_b=1 5,2048781706700%,
jarak ke 60% 59,382pp/54,795pp. Keyakinan tinggi
pada peta kelas (bahan dibaca asli run ini);
keyakinan mekanisme = keyakinan laporan asal
dengan pengecualiannya; nol uji perangkat.**
