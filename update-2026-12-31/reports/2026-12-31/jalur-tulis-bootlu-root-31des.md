# Jalur baru masuk BROM: root menulis langsung Boot LU preloader

Tanggal: 31 Des 2026 (WIB). Dasar repo: `p661n-brom-research` commit `cb4a5c75`.
Status: **kandidat baru, bersyarat, belum terbukti di perangkat.** Satu uji kecil aman disiapkan di §6; belum dieksekusi pemilik.

## 1. Ringkasan vonis

Satu jalur baru bertahan untuk diuji: **dari Android sehat yang sudah root, tulis langsung blok preloader di UFS Boot LU lewat `/dev/block/by-name/preloader_a` atau `preloader_b`, bukan lewat LK atau fastboot.** Efeknya sama dengan fitur komersial "erase preloader": header preloader hilang, BootROM tidak menemukan GFH yang valid, lalu jatuh ke BROM.

Yang sudah terbukti: (a) pemilik pernah membaca `preloader_a` dari Android root dan hasilnya cocok byte-per-byte dengan dump; (b) di MTK UFS, Boot LU memang muncul sebagai blok disk biasa di Android (`/dev/block/sda`, `/dev/block/sdb` pada Redmi Kuras/TWRP rubens) dan bisa dipetakan sebagai `preloader_raw_a/b`; (c) jalur komersial erase-preloader memang menjual masuk BROM; (d) ada mekanisme proteksi tulis UFS yang dipasang LK pada sebagian perangkat MTK.

Yang belum terbukti dan menjadi gerbang: **apakah HP ini mengizinkan tulis ke Boot LU preloader saat bootloader unlocked dan root** (hardware write protect / `force_ro` / ro block), apakah BROM cmd-enabled (eFuse), dan apakah ada DA/auth yang bisa memulihkan sesudah BROM. Karena itu kandidat ini belum menaikkan peluang free unbrick ke 60%.

## 2. Mekanisme yang dituju

1. Preloader punya fitur force-BROM di VA `0x23cd80` (`sec_util_brom_download_recovery_check`): ia mengosongkan `0x800` byte pertama partisi "preloader" yang aktif, sehingga boot berikutnya tidak menemukan preloader dan masuk BROM (laporan `reports/03`, `reports/05`).
2. Di P661N, fitur itu **tidak tersambung**: GPT user area (58 entri) tidak punya entri preloader; `preloader_a/b` by-name menunjuk Boot LU. Akibatnya force-BROM gagal dengan error `0x200000` sebelum menulis (`peta-lengkap-forcebrom-29des2026.md` addendum 29 Des 05:02). Itu sebabnya force-BROM MATI BERSYARAT.
3. Yang tidak dilakukan force-BROM adalah menulis langsung ke Boot LU. Di eMMC lama, preloader ada di GPT user/boot area sehingga erase pertama 0x800 cukup. Di UFS A/B P661N, alamat fisik preloader ada di Boot LU (`mmcblk0boot0/1` menurut catatan; padanan UFS di perangkat lain `sda/sdb`). Menulis ke blok itu dari root tidak memerlukan nama "preloader" di GPT dan tidak lewat pemeriksaan LK.
4. Header preloader di dump 4 MiB: GFH magic `0xc975e033` di file offset `0x10e8`. Artinya 4 KiB pertama belum memuat GFH; uji tulis identik harus memakai **8 KiB pertama** (0x0–0x1fff) supaya blok yang diuji benar-benar memuat awal GFH. (Dump `preloader_a` sha256 `0a8b7957…e40b73`; `preloader_b` `44a9722d…6717d9`; build `20250106-150845`.)

## 3. Bukti yang bisa dibuka

### 3.1 Dari HP sendiri (bukti kuat, read-only)

- `reports/06-cert2-hash-data-and-emulation.md` baris 156–163: pemilik membaca `preloader_a` dari `/dev/block/by-name/preloader_a` dalam keadaan read-only; 4.194.304 byte, sha256 `0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73`, identik dengan dump UFS sebelumnya. **Artinya node blok preloader memang ada dan bisa dibaca dari Android root.**
- `update-2026-12-29/reports/2026-12-29/peta-lengkap-forcebrom-29des2026.md` baris 80–89: GPT user LU tidak punya preloader; `preloader_a/b` by-name menunjuk `mmcblk0boot0/1`; misc metadata menyebut slot B aktif.
- `reports/06` juga mencatat A vs B hanya beda 247 byte di `0x6a89c–0x6a993`; kode dan header identik. Jadi menulis uji identik ke salah satu slot tidak mengubah perilaku boot.

### 3.2 Analog publik MTK UFS (bukti bahwa jalurnya nyata di kelas chip ini)

- `dimensity-twrp-dev/device_xiaomi_rubens-TWRP`, berkas `mtk_plpath_utils/mtk_plpath_utils.cpp` (branch `twrp-12.1_A13`): mendefinisikan `UFS_PL_A "/dev/block/sda"`, `UFS_PL_B "/dev/block/sdb"`, membaca header `UFS` lalu memetakan Boot LU lewat dm-linear menjadi `preloader_raw_a/b` (`create_pl_path`, `create_dm`). URL: https://raw.githubusercontent.com/dimensity-twrp-dev/device_xiaomi_rubens-TWRP/twrp-12.1_A13/mtk_plpath_utils/mtk_plpath_utils.cpp ; ringkasan: https://deepwiki.com/dimensity-twrp-dev/device_xiaomi_rubens-TWRP/7.2-mtk_plpath_utils-preloader-partition-symlinks . Ini membuktikan kernel MTK UFS mengekspos Boot LU sebagai blok disk yang bisa dibaca/di-dm-map, bukan tersembunyi di firmware.
- `Lbybbs/oplus-mtk-ufs-write-protect` (OPPO/OnePlus/Realme MT6993, Android 17): LK menjalankan `sec_write_protect_flow()` dan memasang **UFS Boot LU write protection**. Dalam keadaan pseudo-relock, root bisa membaca tapi menulis partisi boot slot aktif → `Remote I/O error`; dmesg: `Sense Key : 0x7`, `ASC=0x27 ASCQ=0x1`, `critical target error`, `op 0x1:(WRITE)`; non-current slot normal. URL: https://github.com/Lbybbs/oplus-mtk-ufs-write-protect . Ini **bukan bukti P661N** (chip, vendor, dan state beda), tapi membuktikan gerbang tulis yang harus diukur.

### 3.3 Konteks metode serupa

- Forum Hovatek umum (Mei 2026) menyebut pada Transsion pasca-patch 2025 jalan gratis hanya bila UBL, dengan erase preloader → BROM (klaim forum, bukan log P661N): https://www.hovatek.com/forum/thread-49725.html (tercatat di `update-2026-12-29/reports/2026-12-28/jalur-8a-saturasi-en-id-es.md`).
- Alat komersial menjual "Enter BROM [Erase Preloader]" (catatan riset 28 Des); mekanismenya sama, bayarnya yang beda. Jalur ini tidak dipakai karena pemilik menolak berbayar.

## 4. Yang diperiksa ronde ini dan gugur/ditahan

| Jalur | Bukti | Vonis |
|---|---|---|
| Stock LK fastboot `erase: preloader` | Handler `0x32d34`: butuh entri GPT bernama preloader (`Cannot get preloader partition in GPT`); P661N GPT user tidak punya entri itu. Di LK lain (poco-c75) ada larangan eksplisit "Forbidden to erase boot/preloader partition." | Mati untuk stok LK P661N; hanya hidup dengan LK custom. |
| Stock LK fastboot `flash: preloader` | Cabang `0x31f1c–0x31f32` bisa menolak `flash preloader is not permitted.` (`brutal3-parser-lk.md` baris 528–530); LK lain butuh CERT auth. | Bukan jalur gratis yang siap. |
| Preloader resmi versi lebih lama tanpa GFH tipe-8 | Firmware Drive punya "Itel Power 55 P661N Preloader File.zip" 244 KB bertanggal 05-12-2023, tapi wajib sign-in; https://firmwaredrive.com/folders/22905 . Isi dan status kuncinya belum diverifikasi. | Ditahan; berbayar/login, belum terbukti lebih longgar. |
| LK custom untuk erase Boot LU | LK editan terbukti diterima saat unlock, tetapi butuh biner LK, patch, dan flash LK ke HP satu-satunya. | Ditahan di belakang jalur root; risiko lebih tinggi. |
| Force-BROM stock `0x23cd80` dan crash preloader | Sudah gugur 29–31 Des: nama preloader tidak ada di GPT; crash preloader kembali ke preloader, bukan BROM. | Mati. |

## 5. Peluang (kasar, bukan janji)

- Uji tulis identik 8 KiB berhasil (root bisa menulis Boot LU): belum diketahui, perkiraan kasar **40–60%** (state unlocked dan beda vendor LK).
- Kalau tulis berhasil, menghapus GFH preloader aktif membuat BootROM tidak menemukan preloader sah → BROM `0x0003` cmd-enabled: perkiraan **60–80%**, bergantung eFuse/BR cmd disable yang belum terbaca.
- Gabungan peluang masuk BROM: kira-kira **25–45%**. Pemulihan sesudah BROM tetap gerbang terpisah (DA/auth gratis belum ada); jadi belum memenuhi target 60% unbrick.

## 6. Satu uji aman berikutnya (belum dijalankan; menunggu pemilik)

Tujuan: mengukur gerbang tulis tanpa mengubah satu byte pun isi preloader. Caranya menulis **kembali byte yang sama persis** (8 KiB pertama yang sudah didump) ke blok preloader. Tidak ada perubahan konten; risiko praktis nol selama file backup utuh dan device benar.

Langkah (root, di HP sehat; jalankan satu blok ini saja):

```sh
ls -l /dev/block/by-name/preloader_a /dev/block/by-name/preloader_b
P=/dev/block/by-name/preloader_a
dd if="$P" of=/tmp/pl_head.bak bs=4096 count=2
ls -l /tmp/pl_head.bak   # harus 8192 byte
sha256sum /tmp/pl_head.bak
dd if=/tmp/pl_head.bak of="$P" bs=4096 count=2; echo "dd_exit=$?"
sync
dmesg | tail -n 25
```

Yang dibaca:
- `ls -l` menunjukkan device nyata (mis. `mmcblk0boot0` atau `sda`). Catat.
- `dd_exit=0` dan dmesg tanpa `I/O error`/`critical target error`/`Write Protect` → gerbang tulis **terbuka**; kandidat hidup.
- `dd_exit` non-nol, `I/O error`, `Remote I/O error`, atau dmesg `ASC=0x27 ASCQ=0x1` → UFS WP aktif; kandidat ini **mati** tanpa patched LK.
- Kalau `dd` menolak di level permission/ro (mis. `Read-only file system`, `Operation not permitted`), cek `blockdev --getro "$P"` dan (bila node mmcblk) `cat /sys/block/$(basename $(readlink -f "$P"))/force_ro`; jangan `echo 0` dulu tanpa melapor.

Jangan lanjut ke erase/zero header walaupun uji ini sukses. Langkah destruktif (nolkan minimal 8 KiB pertama, memuat GFH di 0x10e8, di Boot LU preloader lalu reboot) hanya layak dipertimbangkan setelah jalan balik dari BROM atau donor terbukti; HP ini satu-satunya.

## 7. Ringkas bukti vs dugaan

| Klaim | Status |
|---|---|
| Root bisa membaca Boot LU `preloader_a` 4 MiB, hash cocok | Terbukti (pemilik, 21 Des; report 06). |
| Boot LU MTK UFS tampil sebagai blok disk (`sda/sdb`) dan bisa di-dm-map | Terbukti di perangkat lain (source rubens). |
| UFS Boot LU write protection disetel LK ada dan menolak root write dengan EIO | Terbukti di MT6993 OPPO; belum diukur di P661N. |
| P661N mengizinkan root menulis Boot LU preloader pada state unlocked | Dugaan; diuji oleh §6. |
| Menghapus header preloader membuat BootROM masuk `0x0003` cmd-enabled | Mekanisme didukung kode preloader + praktik komersial; belum diuji di P661N. |
| Ada DA gratis yang bisa flash sesudah BROM | Belum terbukti; gerbang terpisah. |
