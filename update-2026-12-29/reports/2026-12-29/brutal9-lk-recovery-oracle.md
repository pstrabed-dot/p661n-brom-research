# Brutal9 — LK/recovery/oracle P661N: putusan offline + rancangan satu boot (29 Des 2026)

Audit offline saja. Tidak eksekusi, tidak flash, tidak sentuh HP,
tidak kirim pesan. Unit brick anonim. Ditulis bertahap.
Acuan dibaca: `brutal6-lk.md`, `brutal8-platform-lateral.md` (tugas),
ditambah `brutal4-lk-terjangkau.md`, `brutal3-parser-lk.md`,
`brutal5-lk-pintu.md`, `brutal7-lateral.md`, `fuzz-preloader-protokol.md`,
`brutal3-pmic-0xc7.md` (folder ini) untuk offset oracle/recovery.

## Bahan + verifikasi sesi ini (hash dihitung ulang)

| Bahan | Ukuran | sha256 |
|---|---|---|
| `lk_b_135_88ez.img` | 2.097.152 B | `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a` |
| `preloader_b_143_8ysh.img` | 4.194.304 B | `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9` |
| `vendor_boot_141_inys.img` | 67.108.864 B | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |

- LK header file `0x0`: magic `0x58881688`, payload size `0x1058b4`,
  nama `lk` (`0x6b6c`); payload file `0x200`, load `0x48200000`
  (brutal4). String terverifikasi sesi ini: `p661n_h334` file
  `0xae2fc` (+`0xaba30`), `version-bootloader` `0xae148`,
  `current-slot` `0xae1bc`, `is-userspace` `0xae264`, `secure`
  `0xae308`, `unlocked` `0xae310`, `battery-voltage` `0xae354`,
  `partition-size` `0xae0f4`, `has-slot` `0xae170`, `oem dump`
  `0xae290`, `set_active` `0xae4b4`, `reboot-recovery` `0xae2d4`,
  `reboot-fastboot` `0xae2e4`, `boot-recovery` `0xab138`,
  `boot-fastboot` `0xab0e4`, `fastboot disabled by payjoy!!!`
  `0xad924`, `Orange State` `0xbb00c`, `Red State` `0xbb050`,
  `sideload` **tidak ada** di LK (0 hasil — sideload bukan urusan LK).
- vendor_boot acuan: header `VNDRBOOT` v4, page 4096, kernel_addr
  `0x40080000`, ramdisk_addr `0x51100000`, vendor_ramdisk_size
  24.367.067 B, cmdline `bootopt=64S3,32N2,64N2`, header_size 2128,
  dtb_size 191.487 B, ramdisk table 1 entri: size 24.367.067,
  offset 0, **type 1 (platform)**, nama kosong. Tidak ada entri
  type 2 (recovery) — tapi ramdisk platform-nya sendiri memuat
  recovery (di bawah). Ramdisk LZ4-legacy (magic `02214c18`),
  terdekompresi 61.816.576 B, 689 entri cpio. Isi kunci:
  `system/bin/recovery` 1.859.120 B sha256
  `000e58443768d3e1a518776f71d3822ea26b541ea7886b682164f8195411b615`,
  `system/bin/update_engine_sideload` 2.228.096 B sha256
  `1af9a2bec86002bde5b9a657200582559234d4bff4c6c611ec9e1405cb243c34`,
  `system/bin/fastbootd` 1.240.096 B, `system/etc/security/otacerts.zip`
  (1 entri `releasekey.x509.pem`, sha256 awalan `47ab7eb2cab59f96`),
  `init.recovery.mt6833.rc`, `system/etc/recovery.fstab`,
  `lib/modules/modules.load.recovery`. String di binary recovery:
  `Package is for source build ` offset `0x3587c`,
  `ro.build.fingerprint` `0x35855`, `pre-device` `0x39dc5`,
  `pre-build` `0x37799`, `post-build-incremental` `0x35f1f`,
  `Downgrade package must have a pre-build version set, not allowed.`
  `0x3777b`, `Denying OTA because it's SPL downgrade` `0x377da`,
  `footer is wrong` `0x37ec3`.
- `init.recovery.mt6833.rc`: `on fs && property:ro.debuggable=0` →
  `start adbd`; symlink preloader_a/b ke boot LUN; exec
  `mtk_plpath_utils`. `recovery.fstab`: system/system_ext/vendor/
  product logical `slotselect,avb=…`, boot/vbmeta_vendor/
  vbmeta_system `slotselect`, misc/frp/seccfg/lk/logo/expdb polos.
- **Peringatan bahan:** vendor_boot/boot acuan lokal berasal dari
  unit sehat/riwayat lain, **bukan** dump unit brick; `boot_stock.img`
  lokal bahkan ramdisk GSI (`ro.bootimage.build.fingerprint=
  Android/gsi_arm64/…`, 8 Okt 2024). Semua putusan isi partisi di
  bawah = "bila unit brick sekelas acuan", bukan fakta unit.
  Build/firmware unit brick, slot aktif, isi misc/GPT: belum diketahui.

## Vonis ringkas

1. **LK fastboot adalah cek pertama dan termurah informasinya.**
   Syaratnya persis rantai slot aktif §1; tanda sahnya protokol
   (§2), bukan enumerasi/logo/`OBTSAF`. Satu boot terencana
   brutal6 §3 tetap berlaku, tidak diganti oracle.
2. **Recovery sideload OTA exact-source: HIDUP bersyarat berlapis
   sebagai jalur tulis sah, MATI sebagai rencana sampai tiga syarat
   terbukti** — recovery benar-benar tercapai (§3), paket OTA resmi
   yang lolos cek source-build/SPL/otacerts ada di tangan, dan
   keputusan tulis diambil terpisah sesudah dump LK. Mekanismenya
   kini terbukti dari binary recovery acuan sendiri (string cek
   source-build/pre-build/SPL di atas), bukan cuma analog MT6789
   brutal8 §9.1. Peluang unit: rendah, belum terukur.
3. **META `0x2007`: MATI sebagai tuas, HIDUP sebagai tanda.**
   Butuh auth preloader + LK mode 1 + kernel + meta userspace;
   enumerasi 0x2007 bila muncul = bukti LK+kernel hidup (lebih kuat
   dari LK fastboot), ketiadaannya tidak membuktikan apa-apa (§4).
4. **Oracle bundle read-only: HIDUP sebagai diagnosis kelas
   silikon/efuse/boot-reason, nilai rendah, dan TIDAK gratis** —
   ia memakan boot yang sama yang bisa dipakai cek LK (byte pertama
   `0xa0` vs string `FASTBOOT` saling eksklusif per jendela
   handshake), sesi protokol tidak punya jalan keluar bersih, dan
   cabang DA-signer-nya membakar satu boot per kandidat dengan
   assert hang bila verifikasi gagal (§5). Urutan benar: LK dulu,
   oracle hanya bila LK gagal dan pertanyaan yang dijawab oracle
   benar-benar menentukan langkah berikut.
5. Tidak ada yang di sini membuka BROM, SLA, atau tulis bebas.
   Probabilitas unbrick gratis tidak digeser putaran ini.

## 1. Rantai partisi slot aktif yang harus utuh

Suffix slot (`_a`/`_b`) dipilih preloader dari prioritas misc
**sebelum** handshake (PL bl `0x2b434/0x2b680`); host tidak memilih
slot di boot itu. Gerbang berurutan (brutal4 tabel 1–15, brutal6 §1):

### 1a. Untuk LK fastboot tercapai (mode 99)
| Rantai | Harus utuh | Bila rusak |
|---|---|---|
| DRAM + UFS dasar + GPT sampai partisi ditemukan | init preloader sebelum handshake; GPT primer korup masih bisa fallback sekunder (LK string `Parsing Primary/Secondary GPT` file `0xbeb98/0xbec00`, brutal7-lateral §4) | tidak ada `OBTSAF`, atau Load Failed |
| `sspm_<slot>` | ada + cert chain + img version + img auth (`img_auth_required=1`, inti PL `0x34c44`, assert hang `0x35f08`) | fatal sebelum LK load; senyap sesudah `OBTSAF` |
| `lk_<slot>` | magic `0x58881688` + cert/versi/auth sama; pasangan mblock PL↔LK cocok (magic `0x99999999` versi 2, LK `0x3cd38`, halt `0x3cd5c`) + boot-arg PLPL valid (magic `0x504c504c`, LK `0x23638`) supaya mode 99 sampai | assert hang / halt loop / mode 99 hilang |
| `mcupm_<slot>` (+GZ) | load+verify PL bl `0x2b8f0` | fatal sesudah LK load, LK tidak pernah jalan |
| `tee_<slot>` | **tidak harus** — gagal hanya dicetak (PL `0x2b826`) | lanjut |
| `logo` (tanpa slot di fstab acuan) | hilang = aman; ada = cert verify lolos saat locked (LK `0x1f36c`, panic `0x32f8`), ukuran ≤`0x1000000`; mode 99 **tidak** melewati verify (hanya mode 1 meta) | panic platform_init sebelum thread fastboot |
| `seccfg`, `vbmeta*`, `boot`, `vendor_boot`, `super`, `userdata`, `frp`, `misc` (isi) | **tidak harus** untuk thread fastboot — seccfg korup = locked, vbmeta/boot korup baru menggagalkan boot sesudah `continue` | fastboot tetap melayani; dump/getvar menentukan langkah berikut |

Catatan slot: salah-flash slot **nonaktif** tidak menyentuh rantai
ini sama sekali; salah-flash slot aktif di lk/sspm/mcupm = nol di
boot itu, tanpa fallback slot otomatis sesudah assert cert.
Satu-satunya mekanisme pindah slot tanpa LK adalah retry misc:
successful=0 → retry (3-bit, maks 7) berkurang tiap boot preloader,
habis → unbootable → slot sebelah bisa terpilih; successful=1 →
retry tidak pernah berkurang, power-cycle sia-sia (brutal7-lateral
§4). Host tidak bisa membedakan successful 0/1 pra-auth.

### 1b. Tambahan untuk recovery tercapai (mode 2)
Di atas seluruh rantai 1a (LK harus jalan dulu), recovery menuntut
rantai boot linux slot aktif yang **jauh lebih panjang**:
`boot_<slot>` (kernel) + `vendor_boot_<slot>` (ramdisk platform
berisi recovery di acuan ini) + `dtbo_<slot>` + `vbmeta_<slot>` /
`vbmeta_system_<slot>` / `vbmeta_vendor_<slot>` lolos AVB locked
(red state = reset loop, LK wrapper `0x62cbc` brutal5), lalu kernel
+ first-stage init + modul `modules.load.recovery` + binary
recovery + `metadata`/`userdata` cukup sehat untuk recovery UI/
sideload (fstab acuan: metadata/userdata `formattable,check`).
Pemicu mode 2 yang sah: RTC bit4 (`reboot-recovery` dari LK,
handler `0x2a71c`), BCB misc `boot-recovery` (string LK `0xab138`),
kombinasi tombol, atau prioritas dua slot 0 ("no valid slot",
brutal7-lateral §4). **Tidak ada pemicu recovery dari host pra-LK**:
string mode preloader tidak punya cabang recovery; host yang belum
punya LK tidak bisa memaksa recovery. Konsekuensi urutan: recovery
selalu **sesudah** LK terbukti, bukan pengganti cek LK.
Garis firmware yang tercatat di memory proyek (fw <v612 recovery di
boot, v612+ di vendor_boot) tidak bisa diverifikasi dari acuan
lokal sesi ini — acuan vendor_boot di atas memuat recovery di
ramdisk platform, konsisten dengan salah satu sisi garis itu;
build unit brick menentukan, dan itu belum diketahui.

### 1c. Tambahan untuk fastbootd / META
- fastbootd (`is-userspace=yes`): rantai recovery 1b + BCB
  `boot-fastboot` (LK `0xab0e4`, ditulis `reboot-fastboot`
  `0x2a758` ke misc) + binary fastbootd di vendor ramdisk.
  Locked fastbootd tidak menulis partisi bebas; nilainya diagnosis
  (getvar userspace, snapshot) saja.
- META: §4.

## 2. Tanda enumerasi sah vs palsu

| Tanda | Vonis | Alasan/bukti |
|---|---|---|
| Interface fastboot muncul **dan** `getvar product` = `p661n_h334` (LK `0xae2fc`) + `is-userspace=no` (`0xae264`) | **SAH: LK fastboot tercapai** | Hanya thread fastboot LK build ini yang menjawab begitu; diperkuat `version-bootloader` berawalan `p661n_h334-`, `current-slot` a/b |
| Layar recovery resmi + menu (Apply update / Wipe / dll) + build/fingerprint terbaca di layar/log recovery | **SAH: recovery tercapai** | Rantai 1b utuh sampai userspace; catat build persis sebelum menyentuh menu apa pun — itu syarat §3 |
| `adb` sideload menjawab sesudah menu "Apply update from ADB" dipilih | **SAH: sideload siap** | `init.recovery` start adbd saat `ro.debuggable=0`; sebelum menu dipilih, adb diam bukan bukti recovery mati |
| `is-userspace=yes` + product sama | **SAH tapi permukaan lain: fastbootd** | AVB+recovery chain lolos; bukan LK, jangan dump/set_active ala LK |
| Enumerasi `0e8d:2007` (META) | **SAH: LK+kernel+meta hidup** | §4; lebih kuat dari LK fastboot, tapi bukan pintu tulis bebas |
| Layar `Orange State` (LK `0xbb00c`) | **LK hidup sampai AVB, unlocked** | Bukti LK jalan + seccfg unlocked; bukan bukti thread fastboot melayani USB |
| Layar `Red State` (LK `0xbb050`) | **LK hidup, AVB gagal** | Rantai 1a lolos, rantai 1b putus di vbmeta/boot/vendor_boot; fastboot LK masih mungkin lewat boot mode 99 terpisah |
| `OBTSAF` diterima | **PALSU sebagai bukti LK** | Hanya gerbang handshake preloader (mode terpilih); load sspm/lk/mcupm + init LK belum terjadi |
| PID `0x2000`/COM muncul | **PALSU** | Itu preloader, keadaan awal unit brick |
| Logo vendor / logo fastboot di layar | **PALSU** | Logo ditampilkan sebelum thread fastboot; panic logo di wilayah yang sama |
| Ikon cas / KPOC | **PALSU/tidak cukup** | Bisa LK charger-init saja; tidak membuktikan fastboot/recovery/meta |
| Klaim tool "switch to fastboot/bootrom done", `fastboot devices` kosong tapi layar fastboot | **PALSU** | Tanpa jawaban getvar, thread belum terbukti melayani (atau driver host salah) |
| Senyap total, USB hilang | **BUKAN BROM** | Konsisten assert cert/logo/mblock; BROM hanya PID `0x0003` yang menjawab perintah |
| Getvar product lain / serial default `H334P661N0123456` (LK `0xad8f4`) | **BERHENTI nilai ulang** | Product lain = bukan LK build ini; serial default = proinfo gagal dibaca, catat sebagai temuan, bukan kegagalan tercapai |

Timeout realistis tetap brutal6 §2: enumerasi preloader ≤8 dtk,
jendela `FASTBOOT` 2,5 dtk, disconnect ≤1 dtk, tunggu fastboot
±60 dtk, observasi pola 2–3 menit (siklus ±60 dtk = reset berulang/
thread timeout `0xea60`; senyap >2–3 menit = assert/panic/halt).

## 3. Recovery sideload OTA exact-source — syarat build persis

Mekanisme (binary recovery acuan, §Bahan): paket sideload
diverifikasi terhadap `otacerts.zip` (`releasekey.x509.pem` tunggal
di acuan) — paket tidak bertanda tangan kunci itu ditolak sebelum
isi dibaca (`footer is wrong` `0x37ec3` untuk footer tanda tangan
zip). Metadata paket (`META-INF/com/android/metadata`, dibaca
recovery + `update_engine_sideload`) dicek berlapis:

| Cek | String/bukti acuan | Akibat gagal |
|---|---|---|
| `pre-device` = device unit | `pre-device` recovery `0x39dc5` | abort sebelum tulis |
| Incremental: `pre-build` (fingerprint sumber) = `ro.build.fingerprint` unit persis | `Package is for source build ` `0x3587c` + `ro.build.fingerprint` `0x35855`; analog log MT6789 brutal8 §4 persis pola ini | abort "source build X but expected Y", nol tulis |
| Downgrade: wajib `pre-build` terisi + SPL tidak turun | `Downgrade package must have a pre-build version set, not allowed.` `0x3777b`; `Denying OTA because it's SPL downgrade` `0x377da` | abort |
| `post-build-incremental` / timestamp vs build unit | `post-build-incremental` `0x35f1f` | paket lebih tua dari unit ditolak kecuali downgrade sah di atas |
| Payload A/B: `update_engine_sideload` menulis slot **nonaktif**, snapshot merge, bootctrl pindah slot sesudah sukses | binary ada di acuan (hash §Bahan); fstab `slotselect` | gagal di tengah = slot aktif lama tetap boot (desain A/B), tapi snapshot/metadata bisa tertinggal — bukan operasi read-only |

Syarat paket yang bisa dipakai, dinyatakan persis:
(a) OTA resmi bertanda tangan releasekey Transsion untuk device ini;
(b) **incremental**: fingerprint sumber = fingerprint unit brick
persis (build yang sedang terpasang, bukan build yang diinginkan);
(c) **full OTA**: tanpa `pre-build`, tetap harus lolos pre-device,
SPL tidak downgrade, dan post-build tidak lebih tua — full OTA
resmi P661N tidak terindeks publik di ledger (listing hanya scatter
V124/V446, brutal8 §9.1); (d) baterai/storage cukup untuk
update_engine + snapshot merge.
Yang **tidak** memenuhi syarat: scatter firmware, OTA model/build
lain, paket incremental dari fingerprint tetangga, zip modifikasi
(tanda tangan gugur), OTA yang server berikan untuk fingerprint
lain. Mencoba sideload paket salah-sumber memang abort sebelum
tulis menurut mekanisme di atas + analog MT6789, tapi tetap
**dilarang dalam boot cek pertama** (§6): ia menghabiskan sesi
recovery, dan "abort sebelum tulis" adalah perilaku acuan/analog,
bukan jaminan build unit brick.
Nilai nyata cabang ini hari ini: satu-satunya jalur **tulis sah
tanpa DA/SLA/unlock** bila tiga syarat vonis ringkas #2 terbukti.
Hari ini ketiganya belum: recovery belum terbukti tercapai, build
unit belum diketahui (jadi exact-source tidak bisa dicari), paket
belum di tangan. Urutan membuka syaratnya: LK dump/getvar dulu
(build petunjuk dari `version-bootloader`, hash boot/vendor_boot
dump vs build dikenal, expdb), recovery screen build kedua,
pencarian paket exact-source ketiga — bukan sebaliknya.
Keyakinan: mekanisme tinggi (binary acuan), peluang unit rendah
(rantai 1b + ketersediaan paket), transfer acuan→unit sedang
(build unit tidak diketahui).

## 4. META 0x2007

Rantai persis: string `METAMETA` di preloader → cek forbidden
(efuse META DIS, flag bit31; `METAFORB` bila terbakar) →
`tran_meta_auth` (challenge `METASLA`, respons hash 12+16 B;
brutal3 §1.2, brutal4 temuan 1) → mode 1 ke LK (satu-satunya mode
yang melewati logo verify, LK platform_init cmp mode 1) → LK cek
meta-info boot-arg (`0x23638`, log `[META] Check meta info from
pre-loader`, string LK `0xab138` wilayah) → boot kernel + meta
userspace (`/system_ext/etc/init/hw/meta_init.system.rc` di acuan
ledger) → enumerasi META `0x2007`. Gerbang tambahan:
`disable_fastmeta` byte proinfo (LK `0x23c90`, brutal3 §1.2) bisa
mematikan fast-meta; parser perintah meta host **tidak ada di LK**
(brutal3 §6.1) — kemampuan NV/kalibrasi hidup di meta userspace
yang tidak diaudit di sini. `FACTORYM` (mode 6) dan `ADVEMETA`
(mode 5) tidak digerbang forbidden flag yang sama (brutal7-lateral
§5), tapi tetap butuh LK+kernel+userspace yang sama dan tidak
melewati logo verify — bukan jalan pintas auth, dan tidak ada
parser host yang diketahui untuk memanfaatkannya.
Vonis: **MATI sebagai tuas** (auth hash tidak dimiliki host;
mengirim `METAMETA` tanpa material auth hanya membakar boot dan
mungkin mencatat percobaan), **HIDUP sebagai tanda** (§2: 0x2007
muncul = LK+kernel+meta hidup, rantai 1b pada dasarnya utuh).
Log publik P661N satu-satunya (UnlockTool META FRP, unit sehat
V641, brutal8 §9.4) konsisten: META hanya terlihat di unit hidup.
Keyakinan sedang-tinggi.

## 5. Oracle bundle read-only — isi, nilai, harga

Semua oracle di bawah hidup di **sesi protokol preloader**: byte
pertama `0xa0` + sync `a0 0a 50 05` dalam jendela handshake yang
sama dengan string mode. Konsekuensi keras: **satu boot hanya bisa
satu cabang** — `FASTBOOT` (LK) atau `0xa0` (oracle/DA), tidak
keduanya. Dispatcher lengkap 24 perintah (brutal7-lateral §1,
rantai cmp VA `0x208a26–0x208b44`); yang read-only murni:

| Oracle | Perintah | Balasan | Menjawab apa | Tidak menjawab |
|---|---|---|---|---|
| Versi protokol | `0xfb` | send16 7, send16 0 (VA `0x208b60`) | sesi protokol hidup | build unit |
| HW code | `0xfd` | send16 `[0x8000000]` | kelas silikon (HwCode) | build/slot |
| HW subcode | `0xfc` | send16 `[0x8000004]`, `[0x8000008]`, `[0x800000c]` | revisi silikon | build/slot |
| Target config efuse | `0xd8` | send32 bit: `0x24da94`→bit0, `0x24daf8`→bit1, `0x24dae8`→bit2 (fuzz-protokol §3) | kelas efuse (bit1 wilayah META DIS menurut brutal7-lateral §5 — tafsir bit per bit belum dipetakan tuntas, catat mentah) | build persis, slot, misc |
| Chip/soc id | `0xe1` / `0xe7` | send32 `0x10`+16 B / `0x20`+32 B | identitas SoC | apa pun soal partisi |
| NOP/echo | `0xc5`/`0xdb`, `0xc4` | status 0 / echo32 | sesi masih melayani, timing host | — |
| PMIC baca | `0xc6` + BE16 reg (dispatcher VA `0x208a8c`→`0x208f38`; MT6359 via PMIF, brutal3-pmic §1–2) | echo reg, 0, status, nilai | lihat daftar reg aman di bawah | charger MT6360 (I2C, tidak terjangkau), tegangan baterai persis (reg FG/AUXADC belum terpetakan alamat→nilai) |

Reg PMIC baca-saja yang terpetakan dari binary (brutal3-pmic §3):
`0xa` SWCID, `0xc` PONSTS, `0xe` POFFSTS, `0x16/0x18` PG_SDN_STS,
`0x1a/0x1c` OC_SDN_STS, `0x1e` BUCK_OC_SDN_STATUS, `0x150`
TOP_RST_STATUS, `0x2a` TOPSTATUS, `0x5b8/0x5ba` RTC_SPAR0/1,
`0xa16/0xa88` status charger/CHRDET [INFER]. Nilai gabungannya:
**klasifikasi boot/reset terakhir** (pwrkey/WDT/OC/PG/charger)
dan bukti PMIC hidup — berguna membedakan "mati karena daya"
vs "mati karena rantai partisi", tidak lebih. Membaca reg di luar
daftar ini = menebak peta MT6359; dilarang dalam rencana (§6),
dan `0xc7` (tulis PMIC, tanpa whitelist) **bukan oracle** —
terlarang mutlak di boot cek.

### 5a. DA signer stage sebagai oracle — harga sebenarnya
Mekanisme (fuzz-protokol §6): `0xd7` kirim DA (len ≤`0x60000` untuk
verifikasi, sig persis `0x100` B, verify `0x249ab8`); sukses =
flag DA-verified=1 + status 0; **gagal = status `0x7024`, DA
di-memset 0, lalu assert hang** (download.c:0x257) — sesi mati,
perlu long-press. Analog MT6789 (brutal8 §4/§9.2): DA generasi
lama ditolak `0x7024` sebelum SLA, DA generasi baru lolos stage
lalu mati di SLA — jadi hasil verify membedakan generasi signer
preloader unit. Harga di P661N: **satu boot per kandidat DA**,
kandidat gagal = assert hang, kandidat sukses = flag ter-set dan
godaan `0xd5` jump (menjalankan DA1 = bukan read-only lagi,
dilarang §6; keluar sesi tetap long-press/reset). Kesimpulan pun
ambigu satu arah: sukses membuktikan signer menerima DA itu;
gagal bisa berarti signer lebih baru **atau** DA salah/corrupt/
bukan untuk device ini. Vonis: HIDUP diagnosis generasi signer,
keyakinan sedang (analog, belum teruji MT6833), **urutan terakhir**
— hanya bila LK gagal, log Phoenix tidak ada, dan keputusan
berikutnya (mis. layak/tidak mencoba Phoenix ber-DA generasi X)
benar-benar bergantung jawaban ini. Kandidat pertama bila pernah
dilakukan: DA generasi **terbaru** yang sah untuk device ini
(peluang sukses tertinggi, satu boot), bukan yang lama.

### 5b. Harga sesi oracle secara keseluruhan
- Boot yang sama tidak bisa dipakai cek LK (eksklusif di atas),
  dan tiap boot bisa mengurangi retry slot bila successful=0 —
  oracle yang "read-only" tetap menghabiskan satu decrement
  bersyarat yang sama seperti boot LK.
- Loop perintah protokol tanpa timeout, WDT di-kick tiap iterasi
  (VA `0x2089fc`): sesi tertahan selama host terhubung; jalan
  keluar bersih tidak terpetakan (disconnect → recv gagal = nilai
  0 → dispatch diabaikan → loop lanjut; `0x80` reset/power
  semantiknya belum tuntas). Rencana harus menganggap keluar =
  long-press power, boot berikutnya terhitung baru.
- Yang didapat (kelas silikon/efuse/boot-reason) **tidak mengubah**
  keputusan LK/recovery/sideload. Karena itu oracle bukan boot
  pertama; ia boot cadangan bila LK senyap dan pertanyaan daya/
  efuse/signer menjadi penentu. Keyakinan tinggi untuk harga ini
  (kode dispatcher/handshake), sedang untuk tafsir bit `0xd8`.

## 6. Rancangan urutan cek lapangan — satu boot terencana

Prinsip: **satu boot, satu cabang, host armed sebelum colok,
semua observasi ber-timestamp, berhenti pada kriteria yang
ditulis sebelum mulai.** Anggaran boot total dicatat sejak awal
(retry maks 7 + 1); tidak ada boot "coba lagi" tanpa mengubah
variabel atau mendapat data baru. Ini rancangan, bukan izin
eksekusi — eksekusi menunggu keputusan pemilik unit + bukti
Phoenix (brutal6 §3 langkah 0a tetap gerbang pertama).

### Fase 0 — sebelum HP disentuh (risiko nol)
0.1 Ambil bukti Phoenix: error persis, tahap gagal
    (handshake/DA1/DA2/auth/flash), capture ada/tidak, keadaan HP
    sekarang. Bila Phoenix sempat menulis partisi, nilai ulang
    rantai §1 sebelum boot apa pun. **Berhenti di sini** bila
    bukti ini bisa didapat tapi belum ada.
0.2 Host siap: script armed mencatat timestamp semua enumerasi
    USB; begitu port preloader muncul langsung kirim `FASTBOOT`
    8 B tanpa newline, baca `OBTSAF`, tutup handle ≤1 dtk; lalu
    polling fastboot + getvar. Polling rapat (brutal8 §9.3:
    polling host lambat/driver lain merebut CDC bisa melewatkan
    jendela 2,5 dtk — kegagalan host, bukan vonis pintu).
    Tutup Phoenix/SPFT/tool DA lain. Folder log + ruang dump siap,
    klien raw dump (§6 fase 2) teruji logikanya offline.
0.3 Baterai secukupnya tanpa boot berulang; kabel data terbukti.
    Kamera siap untuk foto layar (logo/Orange/Red/recovery build)
    — layar adalah data, bukan hiasan.

### Fase 1 — boot tunggal cabang LK (boot #1)
1.1 Colok/boot **sekali**. Catat urutan: enumerasi `0x2000` →
    `OBTSAF` → `0x2000` hilang → interface fastboot / layar /
    senyap / siklus, masing-masing ber-timestamp. Observasi
    penuh 2–3 menit sebelum vonis gagal (pola §2).
1.2 Bila fastboot muncul, segera dalam jendela thread (±60 dtk):
    `fastboot devices`, `getvar product`, `getvar is-userspace`,
    `getvar version-bootloader`, `getvar current-slot`.
    **Kriteria berhenti total:** product ≠ `p661n_h334` atau
    is-userspace `yes` → bukan LK ini; catat, jangan dump/
    set_active, akhiri sesi (cabut/long-press).
1.3 Bila sah: panen getvar baca-saja lengkap (brutal6 §3 langkah
    3: all, slot-count, slot-successful/unbootable/retry-count
    a+b, unlocked, secure, battery-voltage, battery-soc-ok,
    max-download-size, partition-size per partisi target dump)
    + `oem lks` + `flashing get_unlock_ability`. Simpan mentah.
    (serialno catat lokal, jangan disebar.)
1.4 Bila tidak muncul: klasifikasikan pola persis §2/brutal6 §5
    (tanpa OBTSAF = host/timing; OBTSAF+senyap = rantai §1a putus
    tak terbedakan; siklus ±60 dtk = reset berulang; Orange/Red
    State di layar = LK hidup, AVB yang putus). **Jangan** boot
    ulang identik — boot berikutnya hanya bila variabel berubah
    (perbaikan host) atau cabang berubah (fase 3), dan terhitung
    dalam anggaran.

### Fase 2 — hanya bila LK sah: dump, lalu keputusan terpisah
2.1 Dump raw prioritas brutal6 §4b (expdb → dump_pllk_log →
    seccfg → frp → lk → preloader → vbmeta* → boot/dtbo/tee/logo
    → proinfo/para; nvram/persist/metadata hanya bila pertanyaan
    spesifik). Protokol: `partition-size:<part>` dulu, klien raw
    baca tepat sejumlah itu byte lalu `OKAY`, hash sha256, dump
    ulang partisi kecil untuk verifikasi transfer. `misc`/GPT
    tidak di allowlist — slot dari getvar, bukan dump.
2.2 Sesudah dump tersimpan+ter-hash, **berhenti dan nilai
    offline**: build petunjuk, slot mana sehat, logo slot sebelah,
    apakah recovery (§3) atau set_active punya dasar bukti.
    `set_active:_a`/`_b` (bentuk persis, brutal6 §4c) dan
    `reboot-recovery`/`reboot-bootloader` adalah **keputusan
    tulis terpisah**, bukan kelanjutan otomatis sesi ini;
    masing-masing menghabiskan boot berikutnya + decrement retry
    bersyarat, dan set_active ke rantai korup bisa menghilangkan
    jalan balik LK.
2.3 Akhiri sesi: cabut kabel / long-press. Jangan `continue`,
    jangan `reboot` normal — keduanya menyerahkan unit ke AVB/
    boot linux yang brick.

### Fase 3 — cabang cadangan, hanya bila fase 1 gagal bersih
Urutan nilai: (a) satu boot ulang LK dengan perbaikan host bila
fase 1 cacat host terbukti; (b) boot oracle §5 (sync `0xa0`,
`0xfb/0xfd/0xfc/0xd8/0xe1/0xe7`, PMIC `0xc6` daftar reg §5 saja,
catat mentah, keluar long-press) bila pertanyaan daya/efuse/
boot-reason menentukan langkah; (c) boot DA-signer §5a satu
kandidat terbaru, tanpa `0xd5`, hanya bila generasi signer
menentukan keputusan Phoenix; (d) power-cycle terhitung maks
total ±8 boot untuk memberi retry kesempatan pindah slot —
keputusan pemilik unit, berhenti segera bila pola berubah.
Recovery/sideload/META **tidak** masuk fase 3: ketiganya butuh LK
terbukti dulu (§1b/§4) dan, untuk sideload, paket exact-source
di tangan (§3).

### Kriteria berhenti (salah satu cukup)
- Product/is-userspace salah (§6.1.2); layar recovery/fastbootd/
  META muncul tak terduga → foto + catat build, jangan sentuh
  menu/command tulis, nilai offline dulu.
- Panas/bau/baterai kembung/perilaku daya abnormal → cabut, selesai.
- Anggaran boot habis atau pola sama berulang tanpa variabel baru.
- Dump transfer tidak bersih (ukuran/hash ulang beda) → jangan
  percaya isi, jangan naik ke keputusan tulis dari data itu.
- Bukti Phoenix yang baru muncul menunjukkan partisi rantai §1
  sudah ditulis → nilai ulang sebelum boot berikutnya.

### Command/aksi terlarang dalam rancangan ini
| Terlarang | Alasan |
|---|---|
| `flash:`/`erase:`/`boot`/ultraflash/`download:` | mati locked / tidak membuka apa pun; membuang sesi |
| `flashing unlock/lock`, `oem key`, `oem tran_unlock`, `oem tran_skip_confirm_key` | gerbang unlock; bukan diagnosis |
| `continue`, `reboot` normal | serahkan ke AVB/boot brick |
| `reboot-recovery`/`reboot-fastboot`/`set_active` dalam sesi cek pertama | tulis misc/RTC/bootctrl; keputusan terpisah sesudah dump (§6.2.2) |
| `oem usb2jtag`, `oem scp_*`, `oem p2u`, `oem off-mode-charge`, `oem printk-ratelimit` | tulis flag/env; nol nilai diagnosis |
| Byte pertama `0xa0` + `0xd7`/`0xd5` (kirim/jump DA), Phoenix/SPFT jalan bersamaan | cabang DA/SLA/kredit; §5a hanya sebagai boot terencana terpisah tanpa jump |
| `0xc7` tulis PMIC, `0x95` dramtest, write16/32 memori (`0xa1/0xd2/0xd3/0xd4`), baca SRAM whitelist | tulis state/storage/memori; bukan oracle read-only |
| `METAMETA`/`FACTFACT`/`ADVEMETA`/`FACTORYM` | auth/forbidden/userspace belum terbukti; membakar boot (§4) |
| Sideload paket apa pun, wipe/factory reset di recovery | tulis; syarat §3 belum terbukti |
| Boot berulang tanpa mencatat jumlah + pola | menghabiskan retry slot tanpa data |

## 7. Vonis akhir

| Pertanyaan | Vonis | Keyakinan |
|---|---|---|
| Rantai slot aktif untuk LK | lk+sspm+mcupm+logo slot aktif utuh (+GPT/DRAM/UFS dasar, mblock/PLPL cocok); tee/seccfg/vbmeta/boot/vendor_boot tidak menentukan thread | Tinggi (offset brutal4/6) |
| Rantai tambahan recovery | Seluruh rantai LK + boot/vendor_boot/dtbo/vbmeta* slot aktif lolos AVB + kernel/recovery userspace; pemicu mode 2 hanya dari LK/tombol/misc, bukan host pra-LK | Tinggi mekanisme, sedang transfer acuan→unit |
| Tanda sah vs palsu | Sah = protokol (getvar product+is-userspace, layar recovery+build, adb sideload sesudah menu, 0x2007); palsu = OBTSAF/PID 0x2000/logo/ikon cas/klaim tool; Orange/Red State = LK hidup, AVB yang dinilai | Tinggi |
| Sideload exact-source | Mekanisme terbukti binary acuan (otacerts, pre-device, pre-build=fingerprint persis, SPL); hidup bersyarat berlapis, mati sebagai rencana sampai recovery+build+paket terbukti | Tinggi mekanisme, rendah peluang unit |
| META 0x2007 | Mati sebagai tuas (tran_meta_auth+forbidden+disable_fastmeta+userspace), hidup sebagai tanda LK+kernel hidup | Sedang-tinggi |
| Oracle bundle | Hidup diagnosis silikon/efuse/boot-reason; harga = satu boot eksklusif + decrement retry bersyarat + keluar long-press; DA-signer = satu boot/kandidat, gagal assert hang, tanpa jump | Tinggi harga/mekanisme, sedang tafsir bit + analog signer |
| Urutan lapangan | Phoenix evidence → satu boot LK terencana → dump → nilai offline → keputusan tulis terpisah; oracle/DA-signer cadangan berurutan; recovery hanya sesudah LK | Tinggi |
| Peluang unit aktual | Belum terukur: build, slot aktif, isi lk/sspm/mcupm/logo, successful/retry, log Phoenix — semuanya belum ada | — |

## Batas + pengecualian eksplisit (99%)

Vonis di atas berlaku 99% untuk **binary acuan lokal + ledger
folder ini per 29 Des 2026**. Pengecualian eksplisit (1% + di luar
cakupan): (a) build/firmware unit brick bisa beda dari acuan
(lk/preloader/vendor_boot lokal dari unit/riwayat lain; boot lokal
bahkan GSI) — offset, isi ramdisk, garis recovery boot/vendor_boot,
dan tafsir bit `0xd8` hanya sekuat asumsi sekelas; (b) isi partisi
slot aktif, misc/bootctrl, GPT, efuse, PayJoy/disable_fastmeta,
dan keadaan sesudah Phoenix unit brick tidak diketahui — peluang
aktual tidak bisa diangka; (c) analog MT6789 untuk DA-signer dan
abort sideload belum teruji di MT6833 unit ini; (d) meta/recovery
userspace tidak diaudit baris-per-baris (string + fstab + init rc
saja); (e) VID/PID fastboot LK, semantik keluar sesi protokol
(`0x80`/disconnect), dan pembersihan RTC bit4 sesudah
reboot-recovery belum dibuktikan offline; (f) paket OTA resmi
exact-source mungkin ada di kanal tidak terindeks — ketiadaan di
ledger bukan bukti tidak ada. Tidak ada eksekusi/flash/sentuh HP/
kirim pesan dalam putaran ini; §6 adalah rancangan untuk
keputusan pemilik unit, bukan instruksi yang sudah dijalankan.
