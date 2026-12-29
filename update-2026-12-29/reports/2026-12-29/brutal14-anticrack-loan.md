# Brutal14 — Anti-crack + loan/PayJoy P661N: penulis reason, sumber flag 0x3a, gerbang menu

Tanggal bedah: 29 Des 2026. Offline murni, analisis statis.
**Tidak ada eksekusi binary, tidak ada flash, tidak ada sentuh HP, tidak ada kirim pesan.**
Unit brick anonim; tidak ada identitas pemilik/unit di laporan ini.
Titik berangkat: `brutal13-recovery-dalam.md` §2.1/§2.3 + `brutal10-recovery-bedah.md` §1.
Putaran ini membedah ulang binary acuan yang sama dan **mengoreksi satu vonis
brutal10** (§2 di bawah): flag `0x3a` yang memblokir update/wipe **bukan**
flag PayJoy di partisi persistent.

## 0. Vonis ringkas

1. **Koreksi brutal10: gerbang loan menu recovery membaca
   `get_securitycom_flag`, bukan `get_payjoy_flag`.** Byte yang dibandingkan
   dengan `0x3a` berasal dari **partisi `proinfo` offset `0x2a0000`**,
   bukan dari `frp`/`/persistent`. PLT yang dipanggil menu adalah
   `0x1ba250` = `get_securitycom_flag`; PLT `get_payjoy_flag` adalah
   `0x1b9fb0` dan tidak dipanggil di ketiga gerbang menu itu. Log error di
   jalur yang sama berbunyi persis `get_securitycom_flag fail, err: [%s]`.
2. **PayJoy yang sebenarnya adalah gerbang terpisah dengan syarat ganda:**
   properti `ro.default.financial_control == "1"` **dan** byte
   `frp[ukuran-0x2ef9] == 1` (fstab: `/persistent` = `/dev/block/by-name/frp`).
   Yang ia blokir di recovery acuan bukan SD/ADB update, melainkan
   **Enter fastboot** (action 14 dialihkan reboot ke recovery) dan
   **masuk layanan fastbootd** (`StartFastboot` menampilkan menu terbatas
   Reboot/Enter recovery/Reboot to bootloader/Power off). Ini konsisten
   dengan gerbang PayJoy di LK (brutal3 §1.3: tkv + byte `frp` offset
   ukuran-`0x2ef9`).
3. **Penulis reason `trigger_anti_crack_exception` tidak ada di bahan.**
   String itu hanya muncul satu kali di seluruh ramdisk acuan (di
   `system/bin/recovery` `0x3c091`), dan nol kali di LK acuan maupun
   preloader acuan (pencarian byte mentah). Reason hanya bisa masuk lewat
   argumen `--reason=<nilai>` dari baris-baris field `recovery` BCB di
   partisi `misc` (offset `+0x40`), atau `/cache/recovery/command`, atau
   argv proses recovery (service init tidak memberi argumen). Jadi
   penulisnya berada di luar bahan: userspace Android/vendor (system/
   vendor tidak termasuk vendor_boot acuan), build LK lain, atau alat
   servis yang menulis `misc`. Tidak bisa ditunjuk lebih spesifik dari
   bahan ini, dan tidak diklaim.
4. **Anti-crack bersifat satu kali pakai bila `FinishRecovery` berhasil:**
   sesudah menu anti-crack dipilih, alur memanggil `FinishRecovery`
   (`0xd1a80`) yang memanggil `clear_bootloader_message` (`0xd1c30`) dan
   menghapus `/cache/recovery/command`. Reboot berikutnya tidak lagi
   membawa reason itu, kecuali penulis asalnya menulis ulang. Ia
   mengunci **menu**, bukan partisi: tidak ada bukti ia mengubah
   proinfo/frp/misc selain pembersihan BCB normal itu.
5. **Kedua gerbang loan bersifat fail-open pada error baca.** Byte
   securitycom di-preset `0` sebelum panggilan; bila
   `get_securitycom_flag` gagal (fstab/partisi tidak ditemukan, open/
   lseek/read gagal), yang dibandingkan tetap `0 != 0x3a`, jadi update/
   wipe **diizinkan**. Sama untuk PayJoy: byte di-preset `0`, gagal baca
   atau properti bukan `"1"` berarti fastboot diizinkan. Ini perilaku
   kode acuan, bukan jalur yang bisa dipicu dari luar tanpa mengubah
   state partisi.
6. **Tidak ada jalur sah baru.** Syarat jalur sah recovery bertambah dua
   gerbang yang kini terpetakan sumbernya: `proinfo[0x2a0000] != 0x3a`
   untuk SD/ADB update + wipe data, dan bukan
   (`financial_control=="1"` + `frp[...]==1`) untuk fastbootd. Peluang
   unbrick gratis tidak berubah dari brutal12/13 (±0,1–1,8%, tengah
   ±0,5%, penilaian bersyarat).

## 1. Bahan dan hash (dihitung ulang sesi ini)

Ramdisk diekstrak statis dari vendor_boot acuan yang sama dengan
brutal10/13; hash ramdisk LZ4 dan cpio cocok persis dengan kedua laporan
itu, jadi binary di bawah adalah binary yang sama.

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `vendor_boot_141_inys.img` | 67.108.864 | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| ramdisk LZ4-legacy (file `0x1000`) | 24.367.067 | `8e572b097d6d38d12dca8c6df7e821236c05f529b0a8a93da7cbfd14bfa55a44` |
| cpio terdekompresi | 61.816.576 | `8eb0765e483c44bc3854ecfc5bc39577b45cdf316ac486b76859e2d99eadb55c` |
| `system/bin/recovery` | 1.859.120 | `000e58443768d3e1a518776f71d3822ea26b541ea7886b682164f8195411b615` |
| `system/lib64/libbootloader_message.so` | 111.952 | `02a47bdb6e47890ceb39b2beb0b4e40856824f5a9b30c218ee780c18df2cc084` |
| `system/lib64/librecovery_ui.so` | 330.096 | `52d74f1a3e6655835135586780758ef64e1eaf839b0dc4dcb68c3791ae0a4571` |
| `system/etc/recovery.fstab` | 6.274 | `5fe44705472b27ac4ed60e104e63713cc101bb2478671285b5b8d4db01e3c337` |
| `lk_b_135_88ez.img` (LK acuan) | 2.097.152 | `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a` |
| `preloader_b_143_8ysh.img` | 4.194.304 | `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9` |

Build acuan V571, Android 12, SPL `2025-01-05` (brutal10). Offset =
offset file = VA PIE binary terkait. Pemetaan PLT dibuktikan dari
`.rela.plt` (urutan JUMP_SLOT) + basis `.plt`, bukan tebak: recovery
`.plt` `0x1b9d20`, entri pertama `0x1b9d40`, langkah `0x10`.
Nama fungsi statis dari MiniDebugInfo `.gnu_debugdata` recovery
(`main` `0xca054`, `start_recovery` `0xcdcd0`, `StartFastboot`
`0xf28d8`, `tran_anti_crack_exception` `0xd1714`, `FinishRecovery`
`0xd1a80`).

Baris fstab yang menentukan sumber partisi (persis):

```text
/dev/block/by-name/frp /persistent emmc defaults defaults
/dev/block/by-name/proinfo /proinfo emmc defaults defaults
/dev/block/by-name/para /para emmc defaults defaults
/dev/block/by-name/misc /misc emmc defaults defaults
/dev/block/by-name/tkv /tkv emmc defaults defaults
```

## 2. Koreksi brutal10: flag 0x3a = securitycom di proinfo, bukan PayJoy

### 2.1 PLT yang benar

| PLT recovery | Simbol (dari `.rela.plt`) |
|---|---|
| `0x1b9e10` | `read_bootloader_message` |
| `0x1b9e90` | `update_bootloader_message` |
| `0x1b9fa0` | `write_bootloader_message` |
| `0x1b9fb0` | `get_payjoy_flag(unsigned char*, std::string*)` |
| `0x1ba200` | `Device::GetReason() const` |
| `0x1ba250` | `get_securitycom_flag(unsigned char*, std::string*)` |
| `0x1ba310` | `clear_bootloader_message` |

Brutal10 §1 menyebut PLT `0x1ba250` sebagai `get_payjoy_flag`; itu
keliru. Bukti penguat di dalam recovery sendiri: string log
`get_securitycom_flag fail, err: [%s]` `0x37ddd` dipakai tepat sesudah
panggilan `0x1ba250` di ketiga gerbang menu.

Seluruh call site kedua fungsi di recovery (pindai instruksi `bl`):

- `get_securitycom_flag` (`0x1ba250`): `0xcf8c8` (wipe data),
  `0xcffa0` (adb update), `0xd0004` (sdcard update). Hanya tiga ini.
- `get_payjoy_flag` (`0x1b9fb0`): `0xcbd58` (main, action Enter
  fastboot), `0xf3264` (`StartFastboot`). Hanya dua ini.

### 2.2 Tiga gerbang menu persisnya

Handler menu di `start_recovery` (`0xcdcd0`):

- **Wipe data:** byte di-preset `0` (`sturb wzr` `0xcf8b4`), panggil
  `get_securitycom_flag` `0xcf8c8`; gagal → log `0x37ddd` di
  `0xcf8e4–0xcf8ec`; `cmp w19,#0x3a` `0xcf904`; sama →
  `Cannot do wipe data for device is in loan` `0x32fe6` xref `0xcf91c`,
  abort menu. Tidak sama → lanjut wipe (`0xd00f0`).
- **ADB update (action 4):** preset `0` `0xcff8c`, panggil `0xcffa0`,
  `cmp w19,#0x3a` `0xcffdc`; sama →
  `Cannot do adb update for device is in loan` `0x3c0bf` xref
  `0xcffe8`. Tidak sama → `ApplyFromAdb` `0xd38a4` dipanggil `0xd0130`.
- **SD card update:** preset `0` `0xcfff0`, panggil `0xd0004`,
  `cmp w19,#0x3a` `0xd0040`; sama →
  `Cannot do sdcard update for device is in loan` `0x31dc7` xref
  `0xd004c`. Tidak sama → `ApplyFromSdcard` `0xd6058` dipanggil
  `0xd01e8`.

Pesan "device is in loan" adalah label vendor untuk ketiga gerbang ini,
tetapi sumber byte-nya securitycom/proinfo. Label pesan tidak boleh
lagi dipakai sebagai bukti sumber partisi.

### 2.3 `get_securitycom_flag` di libbootloader_message (`0x9520`, 896 B)

- Baca fstab default (call `0x189e0` di `0x9560`), cari entri dengan
  mount_point persis `/proinfo` (string `0x5b02` xref `0x9578`, panjang
  8 dicek `0x95a4`, compare `0x95bc`); tidak ketemu →
  `failed to find proinfo partition` `0x5a45` xref `0x95ec`, return
  false.
- Ambil blk_device entri itu (fstab acuan:
  `/dev/block/by-name/proinfo`), buka (call `0x856c` di `0x966c`, lalu
  open PLT `0x18a20` di `0x968c`).
- `lseek(fd, 0x2a0000, SEEK_SET)` (konstanta `mov x1,#0x2a0000`
  `0x96b4`, `mov w2,wzr` `0x96b8`, call `0x18a30` `0x96bc`); hasil
  wajib persis `0x2a0000` (`cmp x0,#0x2a0,lsl #12` `0x96c0`), selain itu
  error `failed to lseek %s: %s` `0x5c50`.
- Baca **1 byte** (`mov w2,#1` `0x9738`, call `0x18b00` `0x973c`) ke
  pointer keluaran; sukses return true (`0x9744`), gagal return false
  dengan error `failed to read %s: %s` `0x5855` / `failed to open %s: %s`
  `0x60fd`.

Jadi syarat gerbang menu persis: **`proinfo[0x2a0000] == 0x3a`**
(0x3a = ASCII `:`) memblokir; nilai lain atau error baca mengizinkan.
Siapa menulis byte itu di proinfo tidak ada di bahan (tidak ada fungsi
setter securitycom di lib acuan; ekspor lib hanya getter ini untuk
flag tersebut). Offset `0x2a0000` = 2.752.512, jadi proinfo acuan
diasumsikan lebih besar dari itu; ukuran partisi unit tidak diketahui.

## 3. PayJoy sebenarnya: financial_control + byte frp

### 3.1 `get_payjoy_flag` di libbootloader_message (`0x8a14`, 924 B)

- Baca fstab default (call `0x189e0` `0x8a4c`), cari mount_point persis
  `/persistent` (string `0x5646` xref `0x8a64`, panjang 11 dicek
  `0x8a90`); tidak ketemu →
  `failed to find PayJoy persistent partition` `0x5edf` xref `0x8ad0`,
  return false. Fstab acuan memetakan `/persistent` ke
  `/dev/block/by-name/frp`.
- Buka blk_device entri itu, `lseek(fd, -0x2ef9, SEEK_END)`
  (`mov x1,#-0x2ef9` `0x8bfc`, `mov w2,#2` `0x8c00`, call `0x18a30`
  `0x8c04`); hasil wajib persis `0xfd107` (`mov w8,#0xd107` +
  `movk w8,#0xf,lsl #16` `0x8c08–0x8c0c`, `cmp` `0x8c10`), artinya
  ukuran partisi yang diasumsikan **0x100000 (1 MiB)** dan offset byte
  flag **0xfd107**. Ukuran beda → error lseek, return false.
- Baca 1 byte (`0x8c84–0x8c8c`). Nilai yang dianggap aktif oleh
  pemanggil adalah persis `1` (lihat §3.2), bukan `0x3a`.

Offset dari akhir yang sama (`ukuran-0x2ef9`) dipakai LK untuk byte
`frp` PayJoy (brutal3 §1.3, fungsi LK file `0x24044`). Dua lapisan
membaca byte yang sama; itu bukti silang terkuat sumber flag ini.

### 3.2 Dua gerbang PayJoy di recovery

Syarat ganda di kedua tempat: properti `ro.default.financial_control`
(string `0x3432b`, xref `0xcbbd4` dan `0xf2fd4`) harus persis `"1"`
(panjang 1, byte `0x31` dicek `0xcbc54–0xcbc68` / `0xf3054–0xf306c`;
properti ini **tidak ada** di `prop.default` ramdisk acuan, jadi
nilainya datang dari prop vendor/build lain atau kosong), baru
`get_payjoy_flag` dipanggil. Properti bukan `"1"` → log
`ro.default.financial_control is none` `0x3c5eb` dan byte dianggap 0.

- **Menu Enter fastboot (action 14) di `main`:** switch action sesudah
  `start_recovery` kembali; action 14 masuk `0xcbbc0`, cek properti
  `0xcbc0c`, panggil `get_payjoy_flag` `0xcbd58`, `cmp w8,#1`
  `0xcbd74`. Byte `==1` → reboot dengan reason `userrequested,recovery`
  (`0x36a8a`, jalur `0xcc190–0xcc1b4`), yaitu fastbootd ditolak dan
  perangkat kembali ke recovery. Byte `!=1` (termasuk gagal baca, byte
  preset `0` di `0xcae68`) → log `payjoy flag is not 1  err is `
  `0x31d59` xref `0xcbf2c` lalu reboot `fastboot` (`0x3705b`, jalur
  `0xcc1b8–0xcc1dc`).
- **Masuk `StartFastboot` (`0xf28d8`):** cek properti `0xf300c`,
  panggil `get_payjoy_flag` `0xf3264`, `cmp w8,#1` `0xf3280`. Byte
  `==1` → menu terbatas dibangun (string `Reboot system now`
  `0x372eb`, `Enter recovery` `0x3bc66`, `Reboot to bootloader`
  `0x37917`, `Power off` `0x3ccd1` di wilayah `0xf361c–0xf36c4`),
  layanan fastbootd tidak dimulai. Byte `!=1` → fastbootd normal
  dimulai (`0xf32c0` dst). Gerbang ini menutup jalan BCB
  `boot-fastboot` yang melewati menu action 14.

Di LK, gerbang yang sekelas: mode fastboot `0x63` + 
`tran_tkv_get_payjoy_flag` (file `0x23fc0`, membaca
`ro.default.financial_control` string file `0xab80c`, log
`[tran] %s: tkv_payjoy_flag = %d` file `0xab850`) + byte `frp`
ukuran-`0x2ef9` `==1` → boot mode di-nol-kan, log
`fastboot disabled by payjoy!!!` file `0xad924` (brutal3 §1.3, vonis
efek hilirnya tetap belum tuntas di sana). String LK pendukung sesi
ini: `check_payjoy_flag` `0xab280`, `tran_tkv_get_payjoy_flag`
`0xab8fc`, `ro.default.financial_control` `0xab80c`.

Siapa menulis byte `frp[0xfd107]` dan properti financial_control tidak
ada di bahan: tidak ada setter PayJoy di lib acuan, tidak ada string
properti itu di `prop.default` ramdisk. Kandidat penulisnya sama
kelasnya dengan §4.3: userspace vendor/Android atau provisioning
servis. Tidak diklaim lebih spesifik.

## 4. Anti-crack: rantai reason persisnya

### 4.1 Dari mana reason dibaca

1. `main` (`0xca054`) membaca BCB: `read_bootloader_message` PLT
   `0x1b9e10` dipanggil `0xca3ac`, struktur 0x800 byte di stack.
   Layout terbukti dari pemakaian: `command[32]` `+0x00`,
   `status[32]` `+0x20`, `recovery[768]` `+0x40`, `stage[32]` `+0x340`
   (stage dibaca dari `+0x340` di `0xca3d4`; field recovery di-split
   per baris `\n` di `0xca714–0xca734`). Di lib,
   `read_bootloader_message_from` (`0x8724`) membaca 0x800 byte
   (`mov w1,#0x800` `0x872c`) dari blk_device `misc`
   (`get_misc_blk_device` `0x80fc` mencari mount_point `/misc`
   string `0x5ec2` xref `0x818c`; fstab acuan
   `/dev/block/by-name/misc`).
2. Bila argv hanya nama program (vektor argumen 1 elemen, cek
   `0xca680`), argumen diambil dari baris field `recovery` BCB; baris
   pertama wajib persis `recovery` (string `0x31d50`, compare
   `0xca770–0xca788`), baris sisanya jadi argumen. Bila masih kosong,
   fallback `/cache/recovery/command` (string `0x391b1` xref
   `0xca834`, dibaca `0xca890–0xca89c`, di-split `\n`
   `0xca8d0–0xca8f0`).
3. Argumen diparse dua lapis. Di `main`, getopt long table di
   `0x1bc060` hanya empat opsi: `fastboot` (has_arg 0), `locale`
   (has_arg 1), `reason` (has_arg 1, string `0x39768`), `show_text`
   (val `t`). Nilai `--reason=<nilai>` disimpan ke BootState
   (`0xcb088–0xcb098`), lalu `Device::SetBootState` PLT `0x1b9f20`
   dipanggil `0xcb408` (implementasi librecovery_ui `0x1d654`:
   simpan pointer di `device+0x18`; BootState.reason string di `+0`,
   stage di `+0x18`, dibuktikan `Device::GetReason` `0x1d5dc` dan
   `Device::GetStage` `0x1d65c`).
4. Di `start_recovery`, argumen key=value lain diparse terpisah
   (`locale` `0xcdf04`, `fastboot` `0xcdf44`,
   `prompt_and_wipe_data` `0xcdf84`, `reason` `0xcdfc4`, `rescue`
   `0xce004`, `retry_count` `0xce044`, `security` `0xce084`,
   `sideload` `0xce0c4`, `sideload_auto_reboot` `0xce104`,
   `shutdown_after` `0xce144`, `update_package` `0xce15c`, `wipe_ab`
   `0xce200`, `wipe_cache` `0xce250`, `wipe_data` `0xce340`,
   `wipe_package_size` `0xce360`, `tran_custom` `0xce3a8`). Reason
   untuk anti-crack diambil dari `Device::GetReason` PLT `0x1ba200`
   dipanggil `0xce504`, dicetak `reason is [%s]` `0x3ba67` xref
   `0xce4cc`, lalu dibandingkan: panjang wajib persis `0x1c`
   (`cmp x8,#0x1c` `0xce550`) dan isi persis
   `trigger_anti_crack_exception` (string `0x3c091` xref `0xce55c`,
   `std::string::compare` PLT `0x1b9e60` dipanggil `0xce570`), hasil
   boolean di `w19` (`cset w19,eq` `0xce57c`).

Service init tidak memberi argv: `service recovery /system/bin/recovery`
tanpa argumen (`system/etc/init/hw/init.rc` baris 72). Jadi pada boot
normal, satu-satunya sumber `--reason=` adalah BCB `misc` atau
`/cache/recovery/command`.

### 4.2 Gerbang menu anti-crack

Flag `w19` hanya dipakai di satu titik: sebelum menu utama
ditampilkan, `cbz w19,#0xd0908` di `0xcf188`. Nol → menu normal 12
item (brutal10 §1). Satu → `tran_anti_crack_exception(device)`
`0xd1714` dipanggil `0xcf190`, hasilnya disimpan sebagai action
(`0xcf194`), lalu `FinishRecovery` dipanggil `0xd079c`.

Di dalam `tran_anti_crack_exception`: header `Custom recovery UI. `
`0x38b3a` xref `0xd1754`, `Error: Trigger anti-crack exceptions. `
`0x3a32e` xref `0xd177c`,
`       Your can reboot or power off now.` `0x370d4` xref `0xd17b8`;
menu hanya ` Reboot system now` `0x324a3` xref `0xd1850` dan
` Power off` `0x370fd` xref `0xd1874`. Nilai kembali dari pilihan
menu dihitung `0xd1a38–0xd1a58` (pilihan 0 → action 1; pilihan 1 →
action 9 menurut instruksi `csinc`; pemetaan action 9 di switch main
adalah jalur unknown/reboot `0xcc1e0`, bukan Power off action 8 di
tabel menu librecovery_ui — anomali vendor ini dicatat apa adanya,
perilaku runtime-nya tidak diuji dan tidak diklaim).

Penting: flag anti-crack **tidak** menggerbangi aksi otomatis BCB yang
diparse sebelum menu (update_package/wipe_data/sideload/rescue di
§4.1 butir 4 tidak membaca `w19`). Ia hanya mengganti menu interaktif.
Aksi otomatis tetap tunduk gerbang paket (brutal10 §2), gerbang
securitycom untuk wipe menu (§2.2; jalur wipe otomatis tidak dibedah
ulang di sini), dan baterai.

### 4.3 Penulis reason: tidak ada di bahan

Pencarian byte mentah sesi ini:

- Seluruh ramdisk acuan (441 file hasil ekstrak): string
  `trigger_anti_crack_exception` hanya di `system/bin/recovery`
  `0x3c091`. `anti_crack`/`anti-crack` juga hanya di recovery
  (`0x3c099`/`0x3a33d`). Tidak ada di `libbootloader_message.so`,
  `librecovery_ui.so`, `fastbootd`, `minadbd`,
  `update_engine_sideload`, init, atau modul `.ko` ramdisk.
- LK acuan (`lk_b_135_88ez.img`): nol `trigger_anti_crack`, nol
  `anti_crack`, nol `--reason`. Yang ada: `boot-recovery` `0xab138`,
  `boot-fastboot` `0xab0e4`, `[RECOVERY]` `0xab12c`,
  `check_ota_result` `0xab148`, `ota-pass` `0xab19c`, `ota-fail`
  `0xab1ac` — LK membaca/menulis command BCB kelas boot-mode, tetapi
  tidak ada bukti LK menulis baris `--reason=trigger_anti_crack_exception`.
- Preloader acuan: nol string yang sama, nol `payjoy`, nol
  `financial_control`.

Vonis penulis: **di luar bahan**. Secara mekanisme, penulis harus
memiliki tulis ke `misc` field `recovery` (baris
`--reason=trigger_anti_crack_exception` sesudah baris `recovery`)
atau ke `/cache/recovery/command`, atau bisa menjalankan recovery
dengan argv. Kandidat kelasnya: layanan/framework vendor di Android
(system/vendor/product tidak termasuk vendor_boot acuan), alat servis
dengan akses tulis misc, atau build LK/firmware lain dari acuan.
Membedakan ketiganya butuh bahan system/vendor atau dump misc unit;
keduanya tidak ada di sesi ini. Klaim vendor "AntiCrack bypass" di
ledger web (brutal4/5) tetap tanpa log/model dan tidak mengubah vonis
ini; itu klaim alat berbayar soal BROM/preloader, bukan bukti penulis
reason recovery ini.

Pembersihan: `FinishRecovery` (`0xd1a80`) memanggil
`clear_bootloader_message` PLT `0x1ba310` di `0xd1c30` dan menghapus
`/cache/recovery/command` (string `0x391b1` xref `0xd1c60`, unlink
call `0x1ba320` `0xd1cac`). Jadi sesudah pilihan menu anti-crack,
BCB dibersihkan oleh recovery sendiri; reason tidak persisten kecuali
ditulis ulang penulis asalnya atau `FinishRecovery` gagal (kegagalan
itu tidak dibedah tuntas). Di awal boot, `main` juga menulis ulang
BCB dengan argumen tersisa (`update_bootloader_message` PLT
`0x1b9e90` dipanggil `0xcac60`); retensi persis baris reason pada
penulisan ulang itu tidak ditelusuri instruksi-per-instruksi dan
masuk pengecualian §6.

## 5. Tabel gerbang menu recovery (gabungan, terkoreksi)

| Gerbang | Sumber state persis | Syarat blokir | Yang diblokir | Bukti kunci |
|---|---|---|---|---|
| Anti-crack | BCB `misc` field `recovery` baris `--reason=` (atau `/cache/recovery/command`, argv) | reason persis `trigger_anti_crack_exception` (28 byte) | Menu interaktif → Reboot/Power off saja | compare `0xce550–0xce570`, menu `0xd1714`, titik pakai `0xcf188` |
| Securitycom ("loan" di pesan) | `proinfo[0x2a0000]` | byte `== 0x3a` | SD update, ADB update, wipe data dari menu | PLT `0x1ba250`, cmp `0xcf904`/`0xcffdc`/`0xd0040`, getter lib `0x9520`, lseek `0x96b4` |
| PayJoy | prop `ro.default.financial_control` + `frp[0xfd107]` (1 MiB) | prop `=="1"` dan byte `==1` | Enter fastboot (→ reboot recovery), layanan fastbootd (→ menu terbatas) | PLT `0x1b9fb0`, cmp `0xcbd74`/`0xf3280`, getter lib `0x8a14`, lseek `0x8bfc` |
| PayJoy LK | tkv + `frp[ukuran-0x2ef9]` | flag tkv aktif dan byte `==1` | Boot mode fastboot LK di-nol-kan (efek hilir belum tuntas, brutal3) | LK `0x23fc0`, log file `0xad924` |
| Paket OTA | isi paket + otacerts | signature/metadata/SPL/timestamp/incremental (brutal10 §2) | Install payload | brutal10/13, tidak berubah |

Syarat jalur sah recovery untuk unit anonim, dinyatakan persis:
rantai recovery tercapai (LK+boot+vendor_boot+dtbo+vbmeta slot aktif
lolos AVB, brutal9/10) **dan** reason BCB bukan anti-crack (atau
sudah dibersihkan satu boot) **dan** `proinfo[0x2a0000] != 0x3a`
(atau error baca) untuk SD/ADB/wipe **dan** bukan PayJoy aktif untuk
fastbootd **dan** paket full OTA resmi lolos gerbang brutal10 §2e
untuk install. Membaca ketiga state itu dari luar recovery tidak ada
jalurnya di binary acuan; terlihatnya hanya dari perilaku menu/log
recovery, atau dari dump `misc`/`proinfo`/`frp` yang belum ada.

## 6. Cakupan 99% dan pengecualian eksplisit

Klaim yang sah: **99% gerbang anti-crack + loan/PayJoy pada binary
acuan V571 yang dienumerasi di laporan ini** — sumber partisi dan
offset kedua flag, PLT/call site persis, syarat nilai persis,
fail-open error baca, rantai reason BCB→argumen→BootState→menu, dan
ketiadaan penulis reason di ramdisk/LK/preloader acuan — sudah
dipetakan dengan bukti hash/offset. Itu bukan 99% masalah, bukan 99%
binary, dan bukan 99% state unit brick.

Pengecualian eksplisit:

1. **Penulis ketiga state tidak ada di bahan.** Siapa menulis
   `--reason=trigger_anti_crack_exception` ke misc,
   `proinfo[0x2a0000]=0x3a`, `frp[0xfd107]=1`, dan properti
   `ro.default.financial_control` berada di system/vendor/Android
   userspace, provisioning, atau firmware lain yang tidak termasuk
   vendor_boot/LK/preloader acuan. Tidak ditunjuk, tidak diklaim.
2. **Build/state unit brick bisa beda dari acuan V571.** Isi
   misc/BCB, proinfo, frp, tkv, prop financial_control, ukuran
   partisi frp/proinfo, slot aktif, dan versi firmware unit tidak
   diketahui. Getter PayJoy mengasumsikan frp tepat 1 MiB; ukuran
   beda membuatnya error dan fail-open di acuan ini.
3. **Tidak ada pengujian perangkat.** Semua vonis statis; anomali
   nilai kembali menu anti-crack (pilihan Power off → action 9)
   dan efek hilir PayJoy LK tidak diuji runtime.
4. **Retensi BCB belum tuntas.** Penulisan ulang BCB di awal `main`
   (`0xcac60`) dan kegagalan `FinishRecovery` tidak ditelusuri
   sampai membuktikan reason selalu hilang sesudah satu boot.
5. **Jalur wipe/install otomatis BCB** tidak dibedah ulang gerbang
   securitycom-nya di putaran ini; yang dibuktikan hanya tiga gerbang
   menu §2.2 dan bahwa flag anti-crack tidak menggerbangi parse aksi
   otomatis.
6. Peluang unbrick gratis tetap penilaian bersyarat brutal12/13
   (±0,1–1,8%, tengah ±0,5%); brutal14 tidak menambah jalur hidup,
   ia mengoreksi sumber flag dan menutup pertanyaan penulis reason
   sejauh bahan memungkinkan.

## 7. Kesimpulan untuk ledger

- Koreksi masuk ledger: **flag `0x3a` = securitycom `proinfo[0x2a0000]`,
  bukan PayJoy persistent.** Vonis brutal10 soal *efeknya* (SD/ADB
  update + wipe terblokir) bertahan; vonis soal *sumbernya* gugur.
- PayJoy sebenarnya menggerbangi fastboot/fastbootd, konsisten
  recovery↔LK pada byte `frp` yang sama, dengan syarat properti
  financial_control.
- Anti-crack adalah gerbang menu satu kali dari reason BCB; penulisnya
  di luar bahan dan tidak bisa ditunjuk dari vendor_boot/LK/preloader
  acuan. Data lapangan termurah yang bisa mengubah vonis ini tetap
  sama: dump/log recovery atau isi misc unit, yang belum ada.
