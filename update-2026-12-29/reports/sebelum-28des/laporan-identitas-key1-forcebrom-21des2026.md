# Identitas key index 1 force-brom recovery P661N

Tanggal: 21 Des 2026. Offline murni, tidak ada HP disentuh.

## Vonis

**Key index 1 = Volume Down. Keyakinan tinggi (bukti board P661N dari DTBO dump sendiri, bukan konvensi platform).**

Pasangannya: key index 0 = Volume Up, key index 8 = Power.

Artinya pola force-brom recovery di preloader (VA 0x23cd80, lihat laporan RE sebelumnya) memakai **Volume Down**: tertekan saat assert, dilepas dalam 1500 ms pertama, ditekan lagi dalam 1500 ms kedua. Ini hanya identitas tombol; gerbang lain (assert handler, handshake USB belum sukses, `is_BR_cmd_disabled`, destruktif hapus header preloader) tetap berlaku persis seperti laporan sebelumnya. Jangan dieksekusi sebelum DA/auth BROM terbukti.

## Bukti utama: DTBO P661N (dump perangkat sendiri)

Bahan: `~/workspace/rea-cases/mcupm-p661n/work/dtbo_a.dtb` dan `dtbo_b.dtb`, byte-identik, SHA-256 `c9afc285337ea2dd9cdca60a2aef4596ff07514ed7e13544b6ac92fa23f6636b`, 48.196 byte. Didekode dengan parser FDT sendiri (magic 0xd00dfeed, 313 node).

Dua overlay menargetkan node keypad yang sama (fixup `keypad` -> fragment@9 dan fragment@58), isinya konsisten:

- fragment@9/__overlay__: `mediatek,hw-init-map = <115 114 0 0 ...>` (72 cell, sisanya 0), `pinctrl-0` ke kpdgpiodefault.
- fragment@58/__overlay__:
  - `mediatek,kpd-hw-map-num = <72>`
  - `mediatek,kpd-hw-init-map = <115 114 0 0 ...>` (72 cell, sisanya 0)
  - `mediatek,kpd-hw-pwrkey = <8>`, `mediatek,kpd-sw-pwrkey = <116>`
  - `mediatek,kpd-hw-dl-key0 = <0>`, `mediatek,kpd-hw-dl-key1 = <1>`, `mediatek,kpd-hw-dl-key2 = <8>`
  - `mediatek,kpd-hw-recovery-key = <0>`
  - `mediatek,kpd-hw-factory-key = <1>`

Semantik array: index array = HW keycode, nilai = Linux keycode. Ini bukan tebakan: DTS MediaTek publik menulis komentar persis `/*HW Keycode [0~71] -> Linux Keycode*/` di atas properti yang sama (`mediatek,hw-map-num = <72>`, `mediatek,hw-init-map`), diakses 21 Des 2026: https://os.unplugged.com/werunplugged/unplugged-kernel/raw/commit/d30235b04cd3197d935dd42181b0730359fa010c/arch/arm64/boot/dts/mediatek/k79v1_64_emmc.dts

Linux keycode: 114 = KEY_VOLUMEDOWN, 115 = KEY_VOLUMEUP, 116 = KEY_POWER (definisi input-event-codes; juga konsisten internal DTBO ini sendiri: sw-pwrkey 116 untuk power).

Jadi dari DTBO P661N langsung:
- HW key 0 -> 115 -> **Volume Up**
- HW key 1 -> 114 -> **Volume Down**
- HW key 8 -> power (hw-pwrkey 8, sw 116)

Konsistensi silang di DTBO yang sama: recovery-key = 0 (Volume Up, combo recovery standar Power+Vol Up) dan factory-key = 1 (Volume Down, combo factory MTK standar Power+Vol Down). dl-key0/1/2 = 0/1/8 = Vol Up + Vol Down + Power, persis tiga tombol download.

## Kenapa nomor index ini sama dengan index preloader

- Preloader dump (`preloader_a_1_trrv.img`): `key_pressed` VA 0x229188 membaca bit index langsung dari KP_STA 0x10010004 active-low, key 8 khusus power via PMIC. Tabel GPIO di VA 0x229060 berakhir literal `0x8000004f, 0x80000050` = GPIO79, GPIO80 (KROW0, KROW1), diverifikasi ulang byte-nya run ini.
- DTBO memakai ruang nomor yang sama: hw-pwrkey 8 = key power preloader, dl-key 0/1/8 = tiga tombol yang sama. Tidak ada pergeseran index antar tahap.
- LK dump (`lk_b_135_88ez.img`) membaca properti DT yang sama: string `mediatek,kpd-hw-recovery-key` file 0x85f90, `mediatek,kpd-hw-factory-key` 0x85fb0, `mediatek,kpd-hw-init-map` 0x86084, `MT65XX_FACTORY_KEY` 0x860d0. Jadi LK dan kernel memakai pemetaan DTBO ini; preloader memakai index hardware yang sama.

## Base DTB dan pinmux (catatan kejujuran)

- Base DTB (`p661n.dtb`, 191.423 byte) node `/kp@10010000` (reg 0x10010000, sama dengan basis KP preloader) berisi placeholder `mediatek,hw-init-map = <114 0 0 ...>`. Ini ditimpa overlay DTBO fragment@9 dan fragment@58 menjadi `<115 114 0 ...>`. Yang berlaku di perangkat adalah hasil overlay, dan dua overlay independen sepakat. Placeholder base tidak dipakai sebagai bukti.
- Pinmux kpdgpiodefault di DTBO hanya mencantumkan satu pin: `pinmux = <0x4f01>` = GPIO79 fungsi 1, bias-pull-up, input-enable. GPIO80 tidak muncul di pinmux DTBO/base DTB yang didekode. Kemungkinan fungsi default pin GPIO80 sudah KROW1 dari reset, atau konfigurasi pinnya di tempat lain. Ini celah kecil soal pinmux, tidak mengubah identitas key karena keymap DTBO menyebut index hardware langsung.
- Pemetaan GPIO ke index dari preloader: ROW_REG[0]=GPIO79, ROW_REG[1]=GPIO80, jadi key 1 (Vol Down) = GPIO80/KROW1, key 0 (Vol Up) = GPIO79/KROW0. Bagian GPIO ini dari urutan tabel preloader; identitas Vol-nya dari DTBO.

## Konvensi platform (pendukung, bukan bukti utama)

Source/DTS MTK publik lain menunjukkan pola sama: recovery key = Vol Up, factory key = Vol Down, hw-init-map index = HW keycode. Ini hanya koroborasi; vonis di atas berdiri dari DTBO P661N sendiri. Klaim laporan sebelumnya "konvensi row0=Vol Down, row1=Vol Up" **gugur untuk P661N**: di board ini row0/key0 = Vol Up, row1/key1 = Vol Down.

## Yang masih belum tertutup

- Identitas key 1: **tertutup**, Vol Down, keyakinan tinggi.
- Belum tertutup (di luar pertanyaan ini, dari laporan RE sebelumnya): nilai sec_cfg[8]/`is_BR_cmd_disabled` di unit matot, apakah assert img-auth-fail melewati handler yang sama, pemetaan partisi "preloader" ke slot A/B dan fallback BROM antar-slot, DA/auth sesudah BROM.
- Bukti penutup mutlak identitas tombol hanya uji fisik/log UART di unit donor; untuk keputusan pola tombol, bukti DTBO+LK+preloader yang konsisten ini sudah cukup dan tidak perlu mengorbankan unit untuk membuktikannya.
