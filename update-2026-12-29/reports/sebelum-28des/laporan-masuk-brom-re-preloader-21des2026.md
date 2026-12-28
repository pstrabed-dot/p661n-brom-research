# Laporan RE Preloader P661N — Jalur Masuk BROM Murni PID 0x0003

Tanggal: 21 Des 2026. Riset offline murni. HP user tidak disentuh, tidak ada flash/reboot/tulis partisi.

Bahan: `~/workspace/user/files/preloader_a_1_trrv.img`
- Ukuran 4.194.304 byte, SHA-256 `0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73`
- Build string `20250106-150845` (file offset 0x5532c)
- Header UFS_BOOT di 0x0, GFH FILE_INFO di file 0x1000, load_addr GFH 0x200f10, file_len 0x6989c, content_offset/jump_offset 0xf0
- **Load address terverifikasi: VA = file offset + 0x1FFF10.** Bukti: entry ARM di file 0x10f4 (VA 0x201004) bercabang ke startup; literal main Thumb 0x22af19 menunjuk file 0x2b008 yang berisi `push.w {r4-r7,sb,sl,fp,lr}` awal fungsi main; literal scratch 0x201000 = file 0x10f0 (awal konten). Kode mayoritas Thumb-2 ROPI (ldr literal + add pc), string dirujuk relatif, bukan pointer absolut.
- Semua VA di laporan ini = file offset + 0x1FFF10. Offset file disebut bila perlu.

Metode: Ghidra 12.2 headless (ARM:LE:32:Cortex, base 0x1FFF10) + scan Capstone Thumb untuk semua target BL dan referensi ROPI ke string kunci, supaya fungsi yang tidak terbuat oleh auto-analysis tidak terlewat.

## Vonis ringkas

1. **Tidak ada combo tombol normal-boot di preloader ini yang memaksa BROM.** String "download keys are pressed" (file 0x545f4, VA 0x254504) **tidak punya xref sama sekali** — dead string. Keputusan download-key ada di BROM (sebelum preloader dimuat), bukan di dump ini; itu inferensi dari ketiadaan kode, bukan bukti isi BROM.
2. **Satu-satunya jalur BROM di dalam preloader adalah `sec_util_brom_download_recovery_check`** (VA 0x23cd80): ia **menghapus 0x800 byte pertama partisi "preloader"** (menulis nol), sehingga boot berikutnya BROM gagal memuat preloader dan parkir di BROM PID 0x0003. Ini destruktif satu arah.
3. Jalur itu **hanya dipanggil dari assert/fatal handler** (VA 0x23604c), bukan dari alur boot normal. Scan BL menyeluruh: satu-satunya caller fungsi force-brom adalah 0x235df4 di dalam assert handler.
4. Syaratnya bertumpuk: key index 1 tertekan saat assert terjadi, USB handshake belum sukses, `is_BR_cmd_disabled()` benar, lalu pola lepas-tekan dalam dua jendela 1500 ms.
5. Identitas fisik key index 1 (Vol Up atau Vol Down) **tidak terbukti dari dump** — hanya terbukti key index 0 dan 1 adalah dua tombol volume (GPIO79/GPIO80, KROW0/KROW1). Jangan klaim combo persis sebelum ada bukti pemetaan.

Keyakinan keseluruhan: **tinggi** untuk struktur kode (xref, caller, target tulis terbaca langsung); **rendah** untuk identitas fisik key 1; **belum terbukti di perangkat** apakah syarat `is_BR_cmd_disabled` terpenuhi di unit matot dan apakah BROM fallback ke slot preloader lain sesudah satu slot dihapus.

## 1. Tombol apa dan bagaimana dibaca

### key_pressed — VA 0x229188 (file 0x29278)
Decompile (disederhanakan):
```c
int key_pressed(uint key) {
    if (key < 0x48) {
        if (key == 8) {                       // power key via PMIC
            if (pmic_detect_powerkey() == 1) { print("power key is pressed\n"); return 1; }
        } else if ((*(ushort *)(0x10010004 + (key >> 4) * 4) & (1 << (key & 0xf))) == 0) {
            print("key %d is pressed\n", key); return 1;   // active-low
        }
    }
    return 0;
}
```
- Basis register keypad **0x10010000** (KP), status dibaca di **0x10010004** (KP_STA0), 16 bit per register, active-low.
- Key 8 = power key, dibaca lewat PMIC (FUN_00237ad8: baca register PMIC 0x2a, return 1 - bit).
- String "power key is pressed" file 0x545cb, "key %d is pressed" file 0x545e1, "download keys are pressed" file 0x545f4 (dead, tanpa xref).

### Konfigurasi GPIO keypad — mtk_kpd_gpio_set VA 0x22909c, tabel VA 0x229060
- ROW_REG[0] = 0x8000004f → **GPIO79**, ROW_REG[1] = 0x80000050 → **GPIO80**, ROW_REG[2] = 0.
- COL_REG semua 0. Mode nibble 0x10 untuk kedua row.
- Jadi hanya dua tombol matriks: key index 0 dan 1, sesuai dua tombol volume. Pemetaan index→Vol Up/Down tidak ada di dump (tidak ada string volume, tidak ada tabel keymap). Konvensi MTK umum (row0 = Vol Down, row1 = Vol Up) hanya kandidat, **bukan bukti P661N**.

### Semua caller key_pressed (scan BL menyeluruh)
| Caller VA | Key | Konteks |
|---|---|---|
| 0x235c12 | 0 (r5=0) | cek 3keys di platform init |
| 0x235c26 | 1 | cek 3keys, sesudah delay 20 ms |
| 0x235e02 | 8 | assert handler: tunggu power key lepas |
| 0x236e46 | 8 | cek power key di alur boot/charger |
| 0x23cd84/0x23cdb8/0x23cdd6 | 1 | force-brom recovery check |

Tidak ada caller lain. Artinya preloader tidak memeriksa download keys di alur normal.

### 3keys — VA 0x235c04..0x235c58 (di platform init VA 0x235a50)
Syarat: `key_pressed(0)` && delay 20 ms && `key_pressed(1)` && `uuswitch_check()` (VA 0x240da4, manipulasi GPIO USB/UART switch, baca register, benar bila `(v & ~0x40) == 0x80`).
Bila terpenuhi: global boot mode = 2, `set_flag(1)` (VA 0x23a240), konfigurasi GPIO uuswitch (VA 0x2352ec), print `"%s 3keys pressed: uuswitch working ..."` (file 0x58361, tag [PLFM]).
Ini jalur **meta/UART**, bukan BROM. Boot mode 2 diteruskan ke LK/meta.

## 2. Syarat USB/baterai/flag/boot reason

### Force-brom recovery check — VA 0x23cd80 (file 0x3ce70)
Nama dari source publik MTK lama yang strukturnya identik: `sec_util_brom_download_recovery_check`, key = `KPD_DL_KEY2`, flag = `bUsbHandshakeSuccess`, gerbang = `is_BR_cmd_disabled()`. Nama fungsi di P661N adalah inferensi dari kecocokan string+struktur; logika di bawah murni dari dump.

```c
int brom_download_recovery_check(void) {          // VA 0x23cd80
    if (!key_pressed(1)) return 0;
    if (bUsbHandshakeSuccess != 0) return 0;      // byte di 0x10c034
    if (!is_BR_cmd_disabled()) return 0;          // VA 0x23c6c4
    print("[LIB] Start checking (1500 ms)\n");
    delay(1500);
    if (key_pressed(1)) { print("[LIB] Key is detected\n"); return 0; }
    print("[LIB] Key is not detected, wait for 1500ms \n");
    delay(1500);
    if (!key_pressed(1)) { print("[LIB] Key is not detected\n"); return 0; }
    print("[LIB] Key is detected\n");
    buf = sec_util_get_img_buf();                  // VA 0x23cd2c -> 0x10b034
    memset(buf, 0, 0x800);
    if (part_write("preloader", 0, 0, buf, 0x800) == 0x800
        || sec_error_code() == 0) {                // VA 0x234a60 / 0x2263f8
        print("[LIB] Force brom download recovery success\n");
        return 1;
    }
    print("[LIB] Write image fail for seek offset 0x%x\n", 0);
    return 0;
}
```
String terverifikasi: tag "LIB" file 0x5b472; "Start checking" file 0x5b453; "Key is not detected, wait" file 0x5b476; "Key is detected" file 0x5b4a2; nama partisi **"preloader"** file 0x5b352; "Write image fail" file 0x5b4b8; "Force brom download recovery success" file 0x5b4e4 (string penuh mulai 0x5b4e4, bukan 0x5b4e9 — 0x5b4e9 adalah tengah string).

Pola tombol persis: **key 1 tertekan pada saat cek dimulai → dilepas dalam 1500 ms pertama → ditekan lagi dalam 1500 ms kedua.** Menahan terus = gagal ("Key is detected" di cek pertama, return 0). Tidak menekan sama sekali = gagal di gerbang pertama.

### Gerbang is_BR_cmd_disabled — VA 0x23c6c4 (file 0x3c7b4)
```c
int is_BR_cmd_disabled(void) {
    int v = 0;
    if (sec_config_type_ok() == 1            // VA 0x249620
        && sec_get_field(&v) == 0            // VA 0x249530, v = sec_cfg[8]
        && v != 0) {
        print("[SEC] BR cmd is disabled\n"); // file 0x5b07e, tag SEC file 0x5af61
        return 1;
    }
    return 0;
}
```
- `sec_config_type_ok` (VA 0x249620): field tipe sec config == 0x11 → benar; == 0x22 → benar hanya bila bit efuse (VA 0x24da94: `(*reg & 3) >> 1`) == 1; == 0 → salah; selain itu assert.
- Nilai `sec_cfg[8]` di unit matot tidak diketahui dari dump. Ini gerbang yang belum terbukti terpenuhi.

### bUsbHandshakeSuccess — byte 0x10c034
Hanya dibaca di fungsi force-brom (scan ROPI + movw/movt tidak menemukan setter lain di dump; setter kemungkinan ter-inline di jalur handshake atau memang selalu 0 sampai handshake DA sukses). Syarat praktis: **jangan sampai USB handshake preloader sukses sebelum assert** — artinya tool di PC tidak boleh sudah tersambung dan menyelesaikan handshake PID 0x2000.

### Assert/fatal handler — VA 0x23604c (file 0x3613c), satu-satunya pemanggil
```c
void assert_handler(file, line, msg) {
    print("<ASSERT> %s:line %d %s\n", ...);   // file 0x585a5
    ... matikan cache/MMU bila perlu ...
    print("PL fatal error...\n");            // file 0x583f7
    brom_download_recovery_check();          // VA 0x23cd80, hasil diabaikan
    print("PL delay for Long Press Reboot\n"); // file 0x5840a
    for (i = 3; i != 0; i--) {               // tunggu power key lepas
        if (!key_pressed(8)) break;
        wdt_kick(); delay(5000);
    }
    while (1) {}                             // hang
}
```
Konsekuensi: jalur force-brom hanya hidup **pada saat preloader assert/fatal**. Pada boot sehat, pola tombol yang sama tidak melakukan apa-apa. Sesudah sukses menghapus preloader, handler tetap hang; BROM baru muncul sesudah reboot berikutnya (long-press power / cabut baterai / WDT).

Relevansi kasus matot: temuan bedah sebelumnya — kegagalan verifikasi image berujung `img auth fail` + assert partition.c:284. Bila assert itu melewati handler yang sama (belum diverifikasi caller-per-caller di laporan ini), maka jendela force-brom terbuka tepat pada boot yang gagal itu, asal key 1 sudah tertekan sebelum assert tercapai. Ini inferensi beralasan, bukan bukti perangkat.

## 3. Sesudah terdeteksi: tetap 0x2000, reset ke 0x0003, atau serah ke LK/meta?

Tiga jalur berbeda, jangan dicampur:

1. **Download mode preloader (PID 0x2000)** — alur normal main (VA 0x22af18): sesudah init, `bldr_handshake` (VA 0x227ee4) memeriksa kabel USB; bila ada, enumerasi timeout 8000 ms, handshake timeout 2500 ms, lalu DA diterima/dijalankan lewat usbdl (string "usbdl_send_da" file 0x50a7d, "usbdl_jump_da" file 0x50aeb, "usbdl_vfy_da:disabled" file 0x50a71; xref ROPI di VA 0x208c50/0x208cb6/0x208d18). Power key tertekan membuat enumerasi dilewati ("Enumeration(Skip): powerkey pressed" file 0x53cbc, xref VA 0x227fc6). Ini tetap preloader, bukan BROM, dan tidak ada cek download-key di sini.
2. **Meta mode** — dari fast_meta/proinfo (read_meta_proinfo VA 0x235ed8, cek pin fastmeta VA 0x235e54: GPIO 0x3f dibaca 16x, semua 0 = fast meta) atau 3keys+uuswitch di atas. Di main: `seclib_brom_meta_mode` (file 0x55403) hanyalah label log timing `#T#%s=%d`; fungsi VA 0x24daf8 mengembalikan bit efuse `(*reg & 0xf) >> 3`, bila 1 print "[BLDR] %s META DIS" (file 0x55419) dan meta dimatikan. Bila fast meta aktif, USB handshake dilewati ("In fast meta, bypass usb handshake." file 0x55446) dan boot lanjut serah ke LK dengan mode meta. **Bukan BROM.**
3. **Force BROM** — hanya jalur hapus-preloader di atas. Tidak ada reset langsung ke BROM dari preloader; BROM PID 0x0003 muncul pada boot berikutnya karena preloader sudah tidak valid. Apakah BROM lalu fallback ke slot preloader lain (A/B UFS boot LU) tidak bisa dijawab dari dump ini — partisi yang ditulis bernama "preloader" (lookup tabel partisi VA 0x2347e8/0x23493c, tulis via VA 0x234a60 dengan flag tulis=1, offset 0), pemetaan slotnya tidak terbedah tuntas.

## 4. Jalur software/register/flag dari preloader sehat untuk memaksa BROM boot berikutnya?

- **Tidak ditemukan** flag RTC/register/boot-reason "masuk BROM" di dump ini. String "brom" hanya muncul dua kali: label log `seclib_brom_meta_mode` dan string force-brom. BOOT_REASON (file 0x57e36, xref VA 0x23545a) hanya dicetak, tidak ada cabang ke BROM.
- Satu-satunya mekanisme persisten adalah **menghapus header preloader itu sendiri** (0x800 byte nol di offset 0 partisi "preloader"). Itu bukan flag; itu perusakan sengaja dan satu arah dari sisi preloader.
- Dari Android/root sehat, menulis nol ke preloader_a/b secara teori menghasilkan efek yang sama, tapi itu di luar dump ini, destruktif, dan **tidak direkomendasikan** — apalagi gerbang DA/auth sesudah BROM tetap ada, jadi masuk BROM saja tidak menyelesaikan unbrick dan menghilangkan jalur preloader 0x2000 yang sekarang masih hidup.

## 5. Bukti kode vs inferensi

**Bukti kode langsung (keyakinan tinggi):**
- Load base VA = file + 0x1FFF10; entry, main, ROPI konsisten.
- key_pressed VA 0x229188: key 8 = power PMIC; key lain = bit KP_STA 0x10010004 active-low.
- GPIO keypad hanya GPIO79/GPIO80 (KROW0/KROW1), tanpa kolom.
- "download keys are pressed" tanpa xref (dead string).
- Force-brom VA 0x23cd80: pola tekan-lepas-tekan 1500+1500 ms, gerbang bUsbHandshakeSuccess=0 dan is_BR_cmd_disabled, tulis 0x800 byte nol ke partisi "preloader" offset 0.
- Satu-satunya caller force-brom adalah assert handler VA 0x23604c; sesudahnya hang, bukan reset.
- 3keys (key0+key1+uuswitch) = meta/UART, boot mode 2.
- bldr_handshake VA 0x227ee4 = download preloader PID 0x2000, timeout enum 8 dtk / handshake 2,5 dtk, power key melewati enumerasi.
- seclib_brom_meta_mode hanya label log; META DIS dari bit efuse VA 0x24daf8.

**Inferensi (keyakinan sedang):**
- Nama fungsi MTK (sec_util_brom_download_recovery_check, KPD_DL_KEY2, is_BR_cmd_disabled, bUsbHandshakeSuccess) dari source publik MT6592 lama yang string dan strukturnya identik. Logika P661N tidak bergantung pada nama ini.
- Keputusan download-key untuk BROM ada di BootROM, karena preloader tidak memeriksanya.
- Assert img-auth-fail pada unit matot melewati handler yang sama sehingga jendela force-brom terbuka saat boot gagal.

**Belum terbukti (keyakinan rendah / tidak diketahui):**
- Key index 1 = Vol Up atau Vol Down.
- Nilai sec_cfg[8] dan tipe sec config di unit matot → is_BR_cmd_disabled benar atau tidak.
- Pemetaan partisi "preloader" ke slot A/B dan perilaku fallback BROM antar-slot.
- Apakah pola tombol praktis bisa dieksekusi manusia tepat pada jendela assert tanpa log UART.

## Risiko yang wajib disampaikan sebelum ada yang mencoba

Menghapus preloader bersifat satu arah: sesudah itu tidak ada lagi PID 0x2000, tidak ada DA stok yang sudah terbukti lolos, dan satu-satunya pintu tersisa BROM 0x0003 yang gerbang DA/auth-nya (DAA/SBC, DA ARB, kunci privat tidak publik) **tetap belum terpecahkan**. Jalur ini menukar masalah "mentok preloader" menjadi "mentok BROM tanpa DA" dan membakar kandidat restore stok koheren lewat DA preloader. Jangan dieksekusi di unit mana pun sebelum ada DA/auth BROM yang terbukti jalan, atau keputusan sadar bahwa unit itu dikorbankan untuk bukti PID 0x0003.
