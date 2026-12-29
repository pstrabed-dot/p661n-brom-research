# Brutal6 sudut 3 — LK tercapai P661N: checklist, tanda sah, urutan cek read-only (29 Des 2026)

Audit offline saja. Tidak sentuh HP, tidak flash/erase/unlock, tidak uji
perangkat. Pemilik unit brick dianonimkan. Ditulis bertahap.

## Bahan
- `brutal4-lk-terjangkau.md` (gerbang preloader→LK), `brutal3-parser-lk.md`
  (31 command, dispatcher, dump/set_active), `brutal5-lk-pintu.md`
  (reset/state LK, bukan pintu BROM), `brutal5-gabungan-29des.md`
  (sintesis + fakta Phoenix sudah jalan/gagal/kredit terpakai).
- LK `~/workspace/user/files/lk_b_135_88ez.img` 2.097.152 B,
  sha256 `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a`
  (dihitung ulang sesi ini, cocok brutal3/4/5). Offset = offset file LK.
- Verifikasi sesi ini dari binary: string `p661n_h334` file `0xae2fc`,
  `version-bootloader` `0xae148`, `current-slot` `0xae1bc`,
  `slot-successful:a/b` `0xae1ec/0xae200`, `slot-unbootable:a/b`
  `0xae214/0xae228`, `slot-retry-count:a/b` `0xae23c/0xae250`,
  `is-userspace` `0xae264`, `secure` `0xae308`, `unlocked` `0xae310`,
  `battery-voltage` `0xae354`; handler `oem dump` `0x32790` dibedah
  ulang (raw chunk `0x1000` file `0x32834–0x32890`, lalu OKAY, tanpa
  header DATA); thread fastboot `0x291ac` tunggu event USB timeout
  `0xea60` file `0x291e4–0x291e8`.

## Vonis ringkas
LK tercapai bisa dinilai tuntas dari enumerasi + getvar, tanpa menebak:
tanda sah satu-satunya = interface fastboot LK muncul **dan**
`getvar product` = `p661n_h334` + `is-userspace=no`. `OBTSAF`, PID
`0x2000`, logo layar, dan klaim tool bukan bukti. Ceknya murah tapi
**tidak nol-risiko**: tiap boot preloader bisa mengurangi retry slot
(bila successful=0) sebelum handshake, jadi host harus siap penuh
sebelum boot pertama dan jumlah boot dibatasi. Bila tercapai, nilai
terbesar = `oem dump` raw (expdb/seccfg/frp/lk/preloader) — dengan
koreksi: **`misc` dan GPT tidak ada di allowlist dump**; info slot
diambil dari getvar, ukuran partisi dari `partition-size:`. `set_active`
hidup locked tapi menulis bootctrl dan argumennya persis `_a`/`_b`;
itu langkah terakhir, bukan langkah cek. LK tetap bukan pintu BROM
(brutal5). Keyakinan tinggi untuk mekanisme/tanda; peluang unit aktual
tetap belum terukur (isi partisi slot aktif + log Phoenix belum ada).

## 1. Checklist syarat LK tercapai — dinilai dari data yang mungkin didapat

Status awal semua baris unit brick: **belum diketahui**, kecuali
preloader `0x2000` hidup dan Phoenix sudah jalan/gagal (capture, error
persis, keadaan HP sesudahnya belum diketahui). Kolom "bukti" = data
yang realistis didapat tanpa flash: log/screenshot Phoenix, capture
USB, enumerasi host, getvar/dump bila tercapai.

### 1a. Syarat host + preloader (gerbang 1–2 brutal4)
| # | Syarat persis | Bukti yang bisa didapat | Gagal terlihat sebagai |
|---|---|---|---|
| H1 | Kabel terdeteksi preloader; enumerasi USB ≤8 dtk (`bldr_handshake` PL file `0x27fd4`, timeout `0x1f40`) | Timestamp enumerasi `0e8d:2000`/COM di log host/Phoenix | Tidak ada enumerasi sama sekali |
| H2 | Kirim tepat `FASTBOOT` 8 B tanpa newline dalam jendela baca 2,5 dtk (`r5=0x9c4` PL `0x28014`); byte pertama bukan `0xa0` (jalur DA) | Capture/log host: 8 B terkirim + balasan `OBTSAF` | Tidak ada `OBTSAF` = mode tidak terpilih, boot normal |
| H3 | Lepas handle/disconnect ≤1 dtk sesudah `OBTSAF` (loop PL `0x2821a–0x2823c`) | Log host tutup port; enumerasi `0x2000` hilang | Preloader lanjut sesudah timeout; bukan fatal terbukti, tapi catat |
| H4 | Baterai cukup untuk boot stabil (mode 99 melewati cek OCV LK; cek >3499 mV hanya untuk `download:`) | `battery-voltage` getvar bila tercapai; perilaku brownout/reset acak bila tidak | Reset berulang tak beraturan, enumerasi putus-nyambung |
| H5 | Tidak ada tool lain merebut port (Phoenix/SPFT/DA tidak jalan bersamaan) | Log host: satu proses pemilik COM/bulk | `OBTSAF` hilang/terpotong, DA handshake menyela |

Catatan: H1–H2 lolos hanya membuktikan DRAM init + part_init/UFS dasar
preloader sudah dilewati boot itu (urutan main PL `0x2b008`, handshake
sesudah `store_switch_to_dram`+`part_init`). Itu bukti nyata, tapi
berhenti di gerbang 2 dari 15.

### 1b. Syarat rantai slot aktif (gerbang 3–7 brutal4) — inti yang belum terukur
| # | Syarat persis | Bukti yang bisa didapat | Gagal terlihat sebagai |
|---|---|---|---|
| S1 | Boot device ditemukan, suffix slot `_a`/`_b` dari prioritas misc (PL `0x2b434/0x2b680`; pemilih slot sebelum handshake) | `current-slot` getvar bila tercapai; log Phoenix bila memuat slot/partisi terbaca | "Second Bootloader Load Failed", tidak jump |
| S2 | `sspm_a/b` slot aktif ada + lolos cert/versi/auth (PL bl `0x2b46e`, inti `0x34c44`) | Tidak langsung: hanya inferensi dari LK tercapai/tidak; dump `sspm` tidak ada di allowlist (yang ada `scp`/`spmfw`) | Fatal sebelum LK load; sesudah `OBTSAF` senyap/hang |
| S3 | `lk_a/b` slot aktif ada, magic header benar, cert chain + img version + img auth lolos (`img_auth_required=1`; assert hang PL `0x35f08`, tanpa fallback slot) | Dump `lk` + hash banding `a487d88c…` bila tercapai; log Phoenix bila menulis/membaca lk | Assert hang: USB hilang, tidak re-enumerasi, perlu long-press |
| S4 | `mcupm_a/b` slot aktif lolos load+verify (PL bl `0x2b8f0`); TEE gagal saja tidak fatal | Inferensi dari tercapai/tidak; tidak ada dump mcupm di allowlist | Fatal sesudah LK load, LK tidak pernah jalan |
| S5 | GPT/boot-LUN cukup utuh sampai lk/sspm/mcupm ditemukan | `partition-size:<part>` + `has-slot:` getvar bila tercapai; daftar partisi di log Phoenix bila ada | Partisi tidak ditemukan = Load Failed; GPT rusak sebagian = dump gagal per partisi saja |
| S6 | Phoenix yang sudah jalan tidak menulis apa pun yang merusak rantai ini | **Log/screenshot error Phoenix persis + tahap gagalnya** (handshake/DA1/DA2/auth/flash) + ada/tidak capture | Tanpa ini, S2–S5 tidak bisa dinilai; jangan jalankan Phoenix lagi |

### 1c. Syarat init LK (gerbang 8–15 brutal4)
| # | Syarat persis | Bukti yang bisa didapat | Gagal terlihat sebagai |
|---|---|---|---|
| L1 | Boot-arg PLPL valid + mode 99 sampai LK (magic `0x504c504c`, cek LK `0x23638`) | Perilaku: masuk fastboot, bukan boot normal/recovery; `oem dump_pllk_log` bila tercapai | Mode 99 hilang → boot linux app bisa jalan/reboot, fastboot tak terjamin |
| L2 | mblock PL↔LK cocok (magic `0x99999999`, versi 2, LK `0x3cd38`) | Inferensi; pasangan PL/LK beda build = curiga utama | Halt loop `0x3cd5c`: senyap, tidak re-enumerasi |
| L3 | `logo` slot aktif: hilang = aman; ada = cert verify lolos saat locked (LK `0x1f36c`, assert `0x32f8`); ukuran ≤`0x1000000` | Dump `logo` bila tercapai (tapi bila tercapai, gerbang ini sudah lolos); riwayat salah-flash logo dari log Phoenix | Panic platform_init sebelum thread: senyap/hang walau LK utuh |
| L4 | Storage/security/tkv/display init tidak halt (semua print-lanjut, LK `0x282c`) | Tercapai = lolos; seccfg/vbmeta/boot korup **tidak** menggagalkan thread | — (bukan gerbang keras) |
| L5 | PayJoy tidak mematikan layanan (flag tkv `0x23fc0` + byte frp; brutal3 §1.3 belum tuntas, init tetap terpanggil) | Dump `frp`/`tkv` bila tercapai; logo `fastboot disabled by payjoy!!!` (`0xad924`) di layar/log | Belum terbukti mematikan thread; jangan vonis dari sini |
| L6 | Thread fastboot dibuat + host enumerasi dalam tunggu event USB `0xea60`=60.000 (LK `0x291e4`, ditafsirkan ms) | Enumerasi interface fastboot + getvar menjawab | Lewat timeout → `arch_reset` (brutal5 `0x29318`): siklus reset, `0x2000` muncul lagi |
| L7 | Lock state apa pun (seccfg korup = locked) — bukan syarat tercapai | `unlocked`, `oem lks`, dump `seccfg` bila tercapai | Hanya menentukan command mana hidup, bukan tercapai/tidak |

**Bacaan checklist:** peluang tinggi hanya bila S2+S3+S4+L3 utuh
(lk+sspm+mcupm+logo slot aktif); nol bila lk/sspm/mcupm korup/salah
cert; rendah bila logo unsigned/korup. Satu-satunya baris yang bisa
dinilai sebelum boot percobaan adalah S6 (log Phoenix) — karena itu
log itu didahulukan, bukan boot berulang. Keyakinan tinggi (offset
brutal3/4); status unit per baris belum terukur.

## 2. Tanda sah tercapai vs tanda palsu + timeout realistis

### Tanda sah (harus dua-duanya)
1. **Enumerasi USB berubah** dari preloader `0e8d:2000` (CDC) menjadi
   interface fastboot LK (bulk, dikenali `fastboot devices`). VID/PID
   persis LK tidak dibuktikan offline di bahan ini — jangan jadikan
   angka PID tebakan sebagai syarat; yang dinilai perubahan interface
   + jawaban protokol.
2. **`getvar product` membalas `p661n_h334`** (string LK `0xae2fc`),
   diperkuat `is-userspace=no` (ini LK, bukan fastbootd),
   `version-bootloader` berawalan `p661n_h334-`, `current-slot` a/b.
   Satu getvar product yang benar sudah membuktikan thread fastboot
   LK melayani host; sisanya konfirmasi.

### Tanda palsu / tidak cukup
| Tanda | Kenapa bukan bukti |
|---|---|
| `OBTSAF` diterima | Hanya gerbang 1–2: mode terpilih di preloader. Rantai load sspm/lk/mcupm + init LK sesudahnya belum terjadi (brutal4) |
| PID `0x2000`/COM muncul | Itu preloader, keadaan awal unit brick; bukan LK |
| Logo/fastboot logo di layar | Logo ditampilkan platform_init sebelum apps_init/thread; panic logo pun di wilayah yang sama. Layar ≠ thread melayani USB |
| Klaim tool "switch to fastboot/bootrom done" | Klaim vendor tanpa enumerasi+getvar; pola log gagal publik persis begitu (brutal5-web) |
| `fastboot devices` kosong tapi layar fastboot | Thread belum/tidak melayani, atau host driver salah; belum tercapai sampai getvar menjawab |
| ADB/recovery/fastbootd menjawab (`is-userspace=yes`) | Itu userspace sesudah AVB lolos, permukaan beda; catat sebagai temuan lain, bukan LK tercapai |
| Getvar product lain | Bukan LK build ini; berhenti, jangan lanjut dump/set_active |

### Timeout realistis (dari kode + margin host)
- Preloader: enumerasi ≤8 dtk, jendela command 2,5 dtk, disconnect
  ≤1 dtk. Host script harus sudah armed sebelum colok/boot; kirim
  manual sesudah lihat COM hampir pasti telat di jendela 2,5 dtk.
- Sesudah `OBTSAF`: load+verify sspm/lk/tee/mcupm dari UFS + init LK
  tidak punya timeout total di kode yang dibedah; wajarnya detik,
  bukan menit. **Tunggu enumerasi fastboot maks ±60 dtk** sambil
  mencatat timestamp tiap enumerasi hilang/muncul.
- Thread LK menunggu event USB `0xea60` (60.000, ditafsirkan ms)
  lalu `arch_reset`. Jadi host harus enumerasi + getvar pertama
  dalam jendela itu; jangan biarkan unit duduk di fastboot tanpa
  host terhubung.
- Pola siklus ±60 dtk (`0x2000` → hilang → `0x2000` lagi) =
  konsisten thread timeout reset atau loop boot lain; pola senyap
  total tanpa re-enumerasi >2–3 menit = konsisten assert/panic/halt
  (cert LK, logo, mblock). Dua pola ini beda kesimpulan, makanya
  observasi 2–3 menit dengan log timestamp wajib, bukan vonis dari
  10 dtk pertama. Keyakinan sedang-tinggi (timeout kode tinggi,
  tafsir pola dari brutal4/5).

## 3. Urutan cek read-only paling aman (langkah demi langkah)

Prinsip: **satu boot terencana mengalahkan banyak boot coba-coba.**
Tiap boot preloader menjalankan pemilih slot sebelum handshake;
bila successful slot aktif=0, retry berkurang tiap boot (retry 3-bit,
maks 7) dan pada retry habis slot ditandai unbootable lalu bisa
pindah slot (alternatif-praauth-slot §3, koreksi brutal5: decrement
di preloader, LK tidak perlu jalan). Itu bisa menolong (pindah ke
slot sehat) atau menghabiskan kesempatan menilai slot sekarang —
jadi jumlah boot dicatat dan dibatasi, bukan diulang bebas.
Tanpa flash/erase/unlock/download/continue/reboot-recovery.

### Persiapan (sebelum HP disentuh)
0a. **Ambil dulu bukti Phoenix**: screenshot/log error persis, tahap
    gagal, ada file capture atau tidak, keadaan HP sekarang masih
    `0x2000` atau berubah. Bila log menunjukkan Phoenix sempat
    menulis partisi, checklist §1b dinilai ulang sebelum boot apa
    pun. Risiko: nol. Berhenti di sini bila log belum ada dan bisa
    didapat — itu data termurah.
0b. Siapkan host: script armed yang (i) mencatat timestamp semua
    enumerasi USB, (ii) begitu port preloader muncul langsung kirim
    `FASTBOOT` 8 B tanpa newline, baca `OBTSAF`, tutup handle,
    (iii) lalu polling `fastboot devices` + getvar. Tutup
    Phoenix/SPFT/tool DA lain. Siapkan folder log + ruang dump.
    Risiko: nol ke HP. Script diuji logikanya offline dulu.
0c. Baterai: cas secukupnya bila bisa tanpa boot berulang; kabel
    data yang terbukti. Jangan kirim byte `0xa0`/DA, jangan buka
    Phoenix untuk "coba lagi".

### Boot percobaan tunggal
1. Colok/boot **sekali** dengan script armed. Diharapkan: enumerasi
   `0x2000` → `OBTSAF` → `0x2000` hilang → interface fastboot muncul
   dalam ±60 dtk. Risiko: satu decrement retry bersyarat (di atas).
   Berhenti menilai gagal sebelum 2–3 menit observasi pola (§2),
   kecuali ada tanda bahaya fisik (panas/bau) — cabut, selesai.
2. Begitu fastboot muncul, segera (dalam jendela thread):
   ```
   fastboot devices
   fastboot getvar product
   fastboot getvar is-userspace
   fastboot getvar version-bootloader
   fastboot getvar current-slot
   ```
   Diharapkan: `p661n_h334`, `no`, `p661n_h334-…`, `a`/`b`.
   Risiko: nol (baca). **Berhenti total** bila product bukan
   `p661n_h334` atau is-userspace `yes` — itu bukan LK ini,
   jangan dump/set_active.
3. Panen getvar baca-saja, simpan mentah ke file log:
   ```
   fastboot getvar all
   fastboot getvar slot-count
   fastboot getvar slot-successful:a
   fastboot getvar slot-successful:b
   fastboot getvar slot-unbootable:a
   fastboot getvar slot-unbootable:b
   fastboot getvar slot-retry-count:a
   fastboot getvar slot-retry-count:b
   fastboot getvar unlocked
   fastboot getvar secure
   fastboot getvar battery-voltage
   fastboot getvar battery-soc-ok
   fastboot getvar max-download-size
   ```
   (`serialno` boleh dicatat lokal, jangan disebar.) Risiko: nol.
   Nilai: successful/retry/unbootable dua slot = pengganti baca
   misc yang tidak bisa di-dump; battery = syarat langkah berikut.
4. Baca-saja tambahan:
   ```
   fastboot oem lks
   fastboot flashing get_unlock_ability
   ```
   Diharapkan: `lks = <n>`, `unlock_ability = <n>`. Risiko: nol
   (handler baca frp/seccfg; brutal3 §3.2). Ini **bukan** unlock;
   jangan lanjut ke `flashing unlock`/`oem key`/`tran_skip_confirm_key`.
5. `oem dump_pllk_log` + dump partisi prioritas §4 dengan klien
   raw (bukan `fastboot.exe` biasa, lihat §4). Risiko: baca storage
   saja; risiko nyata hanya putus di tengah = file parsial, tandai
   ukuran/hash, ulangi partisi itu saja dalam sesi yang sama.
6. Sesudah semua data sesi ini tersimpan dan ter-hash: putuskan
   §4 set_active/reboot-bootloader secara sadar, atau akhiri sesi
   dengan cabut kabel / long-press. **Jangan** `continue` (boot
   linux, AVB menentukan, bisa loop), jangan `reboot-recovery`/
   `reboot-fastboot` (menulis misc BCB), jangan `download:` (tidak
   membuka apa pun saat locked, brutal3 §4).

### Yang sengaja tidak dilakukan di urutan ini
`flash:`/`erase:`/`boot`/ultraflash/`oem tran_unlock` (mati locked,
mencoba hanya membuang sesi), `flashing unlock/lock`, `oem key`,
`oem tran_skip_confirm_key`, `oem usb2jtag`, `oem scp_*`,
`oem printk-ratelimit`, `oem p2u`, `oem off-mode-charge` (semua
menulis flag/env atau gerbang unlock; nol nilai diagnosis LK
tercapai). Keyakinan tinggi (dispatcher brutal3 + state brutal5).

## 4. Bila hidup: prioritas dump, set_active, reboot-bootloader

### 4a. Protokol dump yang benar (jebakan host)
Handler `oem dump` LK `0x32790`: argumen sesudah prefix+1, jadi
bentuk persis `oem dump expdb` (atau `oem dump:expdb`). Allowlist
27 pointer/25 unik di file `0xdd090` (brutal3 §3.1). Balasan
**bukan** protokol fastboot standar: tidak ada header `DATA`,
partisi dikirim raw per chunk `0x1000` (file `0x32834–0x32890`
sesi ini), sesudah byte terakhir baru `OKAY`. Klien `fastboot.exe`
biasa akan menafsirkan byte raw sebagai respons dan gagal/hang.
Urutan benar per partisi:
```
fastboot getvar partition-size:expdb     # catat ukuran persis
# klien raw bulk: kirim "oem dump expdb", baca tepat partition-size
# byte ke file, lalu baca OKAY; hash sha256 file hasil
```
Tanpa ukuran dari getvar, batas raw/OKAY ambigu. Verifikasi:
ukuran file = partition-size, dump ulang partisi kecil (seccfg)
sekali dan hash harus sama; beda = transfer tidak bersih, jangan
percaya isinya. Partisi di luar allowlist dibalas FAIL
`paritition is not in permission dump` — termasuk **`misc` dan
GPT/`partition`**, koreksi atas singkatan "dump misc/GPT" di
sintesis sebelumnya: keduanya tidak bisa di-dump lewat jalur ini.
Penggantinya: slot dari getvar §3 langkah 3, peta partisi kasar
dari `partition-size:`/`partition-type:`/`has-slot:` per nama.

### 4b. Urutan prioritas dump + nilai informasinya
| Urutan | Partisi | Nilai untuk kasus ini |
|---|---|---|
| 1 | `expdb` | Riwayat crash/panic/kedump; paling mungkin menjawab titik berhenti boot sebelumnya |
| 2 | `oem dump_pllk_log` (command, bukan partisi) | Log preloader+LK sesi ini; bukti gerbang mana yang dilewati |
| 3 | `seccfg` | Lock state persis; menilai `unlocked`/`lks` dan apakah seccfg korup (=locked) |
| 4 | `frp` | `unlock_allowed` (4 B terakhir) + byte PayJoy; menilai gerbang unlock tanpa mencobanya |
| 5 | `lk` | Hash banding build dikenal `a487d88c…` (file partisi mentah bisa beda padding dari .img; banding header/payload, jangan vonis dari hash file saja). Ambigu: nama `lk` menyelesaikan slot aktif menurut lookup partisi — catat current-slot bersama dump |
| 6 | `preloader` | Build/GFH header unit; menilai pasangan PL↔LK + permanent-disable di unit ini |
| 7 | `vbmeta`, `vbmeta_system`, `vbmeta_vendor` | Kenapa boot sesudah LK gagal (AVB), walau tidak menggagalkan fastboot |
| 8 | `boot`, `dtbo`, `tee`, `logo` | Isi slot aktif yang akan dinilai AVB/logo; logo menjelaskan gerbang L3 untuk slot sebelah |
| 9 | `proinfo`, `para` | Identitas/parameter + `disable_fastmeta` di proinfo (brutal3 §1.2) |
| 10 | `scp`, `spmfw`, `gz`, `vendor_bootmd1img`, `tranfs`, `tkv`, `persist`, `nvram`, `nvdata`, `metadata` | Terakhir; sebagian sensitif/privat (nvram/persist/metadata) — dump hanya bila pertanyaan spesifik, simpan lokal, jangan sebar |

Selesai dump = sesi diagnosis tuntas tanpa satu pun tulis. Itu
hasil maksimum read-only; jangan tukar dengan percobaan tulis.

### 4c. `set_active` — syarat, bentuk persis, risiko
- Hidup locked (handler LK `0x2afe0`, setter `0x4b490`, brutal3).
  Argumen dibandingkan persis `_a`/`_b`, jadi perintah raw-nya
  `set_active:_b` — `fastboot set_active b` mengirim `set_active:b`
  dan **gagal** di LK ini; bentuk host yang benar
  `fastboot set_active _b` (atau klien raw). Sukses = OKAY,
  gagal = `set slot b failed!`.
- Ini **menulis bootctrl/misc**, bukan read-only. Syarat sebelum
  berani: (i) semua dump §4b tersimpan+ter-hash, (ii) current-slot
  + successful/unbootable/retry dua slot terbaca, (iii) ada alasan
  bukti slot sebelah lebih sehat (mis. slot aktif unbootable/
  retry habis, slot sebelah successful/prioritas hidup) — bukan
  sekadar coba-coba, (iv) paham boot berikutnya preloader memuat
  lk+sspm+mcupm+logo slot sebelah: bila rantai sebelah korup,
  LK bisa tidak tercapai lagi dan jalan balik `set_active` ikut
  hilang (tidak ada fallback otomatis saat assert cert).
- Nilai: satu-satunya cara host locked mengganti rantai yang
  dimuat preloader. Tidak memperbaiki partisi apa pun; AVB tetap
  memverifikasi slot tujuan saat boot normal.
- Urutan bila diputuskan: `set_active:_<sebelah>` → verifikasi
  OKAY → `reboot-bootloader` (di bawah) → ulangi §3 langkah 2–3
  di sesi baru dan banding current-slot. Satu kali, lalu nilai;
  jangan bolak-balik slot.

### 4d. `reboot-bootloader` — nilai + risiko
- Handler LK `0x2abb4`: tulis RTC bit13 lalu `arch_reset(1)`
  (brutal5). Boot berikutnya LK `boot_mode_select` membaca bit13
  → mode 99 lagi, bit dibersihkan. Nilai: persistensi fastboot
  tanpa jendela handshake 2,5 dtk, sesi kedua untuk dump ulang/
  verifikasi, dan pasangan wajib set_active agar slot baru diuji
  tetap dalam niat fastboot. Tiap reset juga membuka jendela
  preloader — script host **tidak** boleh mengirim DA/Phoenix di
  jendela itu; `FASTBOOT` ulang tidak perlu (RTC sudah mode 99,
  PLPL valid pun mode 99).
- Risiko: satu boot tambahan = satu decrement retry bersyarat
  lagi; bila rantai slot tujuan assert hang sebelum LK, bit13
  belum dibersihkan LK sehingga boot manual berikutnya tetap
  mencoba mode 99 di rantai yang sama. Bukan pintu BROM: reset
  selalu balik preloader `0x2000` yang sama (brutal5, keyakinan
  tinggi).
- `reboot` biasa (PMIC full reset, boot normal) dan `continue`
  tidak dipakai di urutan cek: keduanya menyerahkan unit ke
  AVB/boot linux yang memang brick.

## 5. Bila tidak tercapai: kesimpulan sah + langkah berikutnya

### Yang sah disimpulkan (tergantung pola teramati)
| Pola | Kesimpulan sah | Keyakinan |
|---|---|---|
| Tidak ada `OBTSAF` | Mode tidak terpilih: timing host/kabel/jendela 2,5 dtk, atau preloader tidak sampai handshake boot itu. Belum ada info soal LK | Tinggi |
| `OBTSAF`, lalu senyap tanpa re-enumerasi >2–3 menit | Rantai sesudah handshake berhenti keras: kandidat lk/sspm/mcupm cert-assert, logo panic, mblock halt, Load Failed. **Tidak bisa dibedakan** tanpa log/dump | Tinggi untuk "berhenti sesudah gerbang 2", rendah per kandidat |
| `OBTSAF`, siklus re-enumerasi ±60 dtk | Ada reset berulang: thread timeout, AVB/boot loop, atau mode 99 hilang. LK mungkin sempat jalan; fastboot tidak melayani | Sedang |
| Fastboot muncul, getvar product salah/is-userspace yes | Bukan LK ini; berhenti, catat sebagai permukaan lain | Tinggi |
| Fastboot + product benar, dump FAIL per partisi | LK tercapai; partisi itu hilang/GPT rusak sebagian/di luar allowlist | Tinggi |

### Yang TIDAK sah disimpulkan
- "LK rusak" / "slot sebelah juga rusak" / "logo penyebabnya" —
  tanpa dump/log, semua kandidat §1b–1c masih terbuka.
- "Sudah BROM" dari senyap/PID hilang — BROM hanya PID `0x0003`
  cmd-enabled yang menjawab; senyap konsisten assert hang.
- "Phoenix gagal karena LK" atau sebaliknya — error Phoenix
  belum terbaca; dua kegagalan itu belum terhubung bukti.
- Mengulang boot tanpa batas "sampai bisa": tiap boot bisa
  menghabiskan retry; sesudah retry habis perilaku berubah
  (mark unbootable/pindah slot) dan data slot awal hilang.

### Langkah berikutnya (berurutan)
1. **Baca bukti Phoenix** (error persis + capture ada/tidak +
   keadaan HP). Ini menentukan apakah rantai slot mungkin sudah
   diubah Phoenix. Jangan beli/jalankan kredit baru sebelum ini.
2. Bila percobaan pertama cacat host (script telat, tool lain
   merebut port): satu boot ulang terencana §3 dibenarkan.
   Bila percobaan pertama bersih dan senyap: boot ulang identik
   tidak menambah info selain decrement retry.
3. Opsi terbatas sadar-risiko: power-cycle terhitung maks total
   ±8 boot (retry 3-bit maks 7 + 1) sambil log enumerasi, hanya
   untuk memberi mekanisme retry kesempatan pindah slot bila
   successful=0 — berhenti segera bila pola berubah (fastboot
   muncul = kembali §3 langkah 2; pola sama sesudah batas =
   mekanisme terkunci successful=1 atau rantai dua slot gagal).
   Ini keputusan pemilik unit, bukan langkah otomatis.
4. Jalur lain tetap seperti ledger brutal5: TXWIN uji donor
   (bukan unit ini), Phoenix hanya sesudah error terbaca,
   Carlcare sebagai opsi resmi. LK tidak tercapai tidak membuka
   BROM dan tidak menutup TXWIN; keduanya permukaan beda.

## Vonis akhir
| Pertanyaan | Vonis | Keyakinan |
|---|---|---|
| Syarat LK tercapai bisa di-checklist dari data realistis | Ya — §1, dengan S6 log Phoenix sebagai satu-satunya penilaian pra-boot | Tinggi |
| Tanda sah vs palsu | Sah = enumerasi fastboot + `getvar product=p661n_h334` + `is-userspace=no`; `OBTSAF`/logo/klaim tool palsu | Tinggi |
| Cek read-only aman | Aman bersyarat: satu boot terencana, getvar/dump raw, tanpa command tulis; risiko sisa = decrement retry per boot | Tinggi |
| Nilai bila hidup | Dump expdb/seccfg/frp/lk/preloader + getvar slot; misc/GPT tidak bisa di-dump (koreksi); set_active `_a/_b` langkah terakhir; reboot-bootloader persistensi | Tinggi |
| Tidak tercapai = vonis apa | Hanya titik pola §5; penyebab per partisi belum terukur, bukan BROM, bukan vonis slot sebelah | Tinggi |
| Peluang unit aktual | Belum terukur sampai log Phoenix + satu boot terencana; syaratnya persis §1 | — |

Bukti kunci: gerbang PL/LK brutal4 (handshake PL `0x27fd4`, load
`0x2b46e/0x2b7f2/0x2b8f0`, assert `0x35f08`, logo LK `0x1f36c`,
mblock `0x3cd38`); dispatcher/dump/set_active brutal3 (dump
`0x32790`, allowlist `0xdd090`, set_active `0x2afe0`); reset/RTC
brutal5 (arch_reset `0x5bd5c`, RTC bit13, thread timeout
`0x29318`); verifikasi sesi ini: sha256 LK cocok, string getvar
`0xae148–0xae364`, dump raw chunk `0x1000` tanpa header DATA,
thread tunggu `0xea60` file `0x291e4`.

## Lubang cakupan
- VID/PID + descriptor fastboot LK tidak dibuktikan offline;
  tanda sah sengaja bertumpu protokol getvar, bukan PID tebakan.
- Lookup nama `lk`/`preloader` di dump ke slot persis tidak
  dibedah; catat current-slot tiap dump.
- Setter slot `0x4b490` rincian byte bootctrl warisan brutal3,
  tidak dibedah ulang; PayJoy/disable_fastmeta belum tuntas.
- Isi partisi unit, log/capture Phoenix, keadaan HP sesudah
  Phoenix: belum ada — seluruh peluang aktual bergantung itu.
