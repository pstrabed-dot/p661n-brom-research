# Skrip verifikasi READ-ONLY P661N — cara jalan di PC Windows

File: `verifikasi_readonly_p661n.py`. Satu file, Python + pyserial.
Skrip ini **tidak menulis apa pun**: tidak tulis register, tidak tulis
partisi, tidak tulis PMIC, tidak kirim auth/EMSG, tidak force-BROM.
Perintah tulis bahkan tidak ada di daftar perintah yang boleh dikirim
(allowlist di dalam kode; perintah di luar daftar ditolak sebelum kirim).

## Kenapa port COM (pyserial), bukan pyusb/libusb

Di Windows, HP MediaTek mode preloader muncul sebagai **port COM** lewat
driver MediaTek USB VCOM — driver yang sama yang dipakai SP Flash Tool
dan Phoenix. pyserial memakai jalur itu apa adanya, jadi tidak ada
driver yang perlu diganti dan sesudahnya Phoenix tetap bisa jalan.

pyusb/libusb di Windows menuntut driver perangkat diganti ke WinUSB
(biasanya lewat Zadig). Itu mengganti driver VCOM yang dibutuhkan
Phoenix/SP Flash Tool, dan mengembalikannya merepotkan. Untuk tugas
baca-saja ini tidak ada untungnya. Pola COM ini juga pola yang sudah
dipakai AIO-BROM-PC (`brom_core.py`, baud 921600 8N1, DTR+RTS).

## Syarat di PC

1. Python 3.10+ dari python.org. Saat pasang, centang
   "Add python.exe to PATH".
2. pyserial, sekali saja (butuh internet saat itu):
   `py -m pip install --user pyserial`
   (atau `py -m pip install --user -r requirements.txt`)
3. Driver MediaTek USB VCOM terpasang. Tandanya: HP dicolok, muncul
   port COM baru di Device Manager (Ports). Kalau tidak ada port COM
   baru sama sekali, itu masalah driver PC, bukan skripnya. Pasang
   driver MTK (driver SP Flash Tool), lalu coba lagi.
4. Tutup Phoenix / SP Flash Tool / program lain yang memegang port COM.
   Satu port hanya bisa dipegang satu program.

## Cara jalan

Di folder ini, buka terminal (klik kanan folder → Open in Terminal),
lalu pilih salah satu:

```
py verifikasi_readonly_p661n.py
```
Mode pantau: skrip menunggu, **baru colok HP** sesudah skrip jalan.
Skrip mencatat timing enumerasi (PID muncul/hilang), handshake, lalu
baca HW code, target config (SBC/SLA/DAA), MEID, dan BOOT_MISC0
`0x1001A080` lewat READ32. HRID **tidak** dibaca di mode ini.

```
py verifikasi_readonly_p661n.py --hrid --da MT6833_2.bin
```
Sama seperti di atas, lalu lanjut membaca HRID. HRID hanya bisa dibaca
lewat DA2 (devctrl `0x40013`), tidak bisa dari preloader langsung, jadi
skrip mengirim DA1 stok ke SRAM, lompat, sinkron DA1, BOOT_TO DA2 stok,
lalu membaca struct challenge `0x44` byte (HRID di offset `+0x14`).
File DA wajib persis DA stok terpin hash
`fd05df0a…3d02` (MT6833_2.bin); file lain ditolak sebelum dikirim.
Tidak ada auth/EMSG yang dikirim, tidak ada partisi yang ditulis.
DA hanya hidup di SRAM/DRAM; cabut kabel = sesi selesai.

```
py verifikasi_readonly_p661n.py --port COM7 --stage preloader
py verifikasi_readonly_p661n.py --list-ports
```
Mode manual bila port sudah diketahui, dan daftar port untuk cek driver.

## Hasil dan log

Semua yang terjadi dicatat ke `logs/verifikasi-YYYYMMDD-HHMMSS.log`
plus ringkasan `.json` dengan nama yang sama: port, PID, HW code,
target config, MEID, BOOT_MISC0 + tafsir bitnya, dan bila `--hrid`
berhasil: HRID + SHA256(HRID[0:8]) untuk membandingkan antar-unit
tanpa menyebar HRID mentah.

Peringatan: log mode `--hrid` memuat HRID mentah. Itu identifier unit.
Simpan privat, jangan unggah/teruskan mentah ke grup/forum. Untuk
banding dua unit cukup kirim hash `SHA256(HRID[0:8])`-nya.

## Arti hasil yang mungkin

- `BOOT_MISC0 = 0x444CFFFC` — magic cocok, bit download mati. Ini pola
  `mtk_set_boot_mode(0,0)` sebelum jump DA/LK. Baseline saja.
- `BOOT_MISC0 = 0x444CFFFD` — bit USBDL_EN menyala.
- Nilai lain / status ditolak — catat apa adanya dari log, jangan
  menebak. RST_CON (retention) tidak bisa dibaca dari host, jadi nilai
  BOOT_MISC0 tidak membuktikan apa pun soal sesudah reset.
- **Jangan menulis BOOT_MISC0 / uji force-BROM sebelum capture Phoenix
  selesai.** Skrip ini memang tidak bisa melakukannya.
- Handshake gagal / SEND_DA ditolak / BOOT_TO gagal: cabut kabel,
  mulai sesi baru. Satu sesi satu percobaan, jangan diulang-ulang di
  sesi yang sama.

## Status bukti

Belum teruji di perangkat asli. Yang sudah diuji offline
(`python3 test_verifikasi_readonly.py`): parsing BOOT_MISC0/challenge,
framing paket DA, allowlist menolak perintah tulis/auth, dan urutan
byte sesi penuh melawan perangkat palsu di memori. Pola protokolnya
diport dari `brom_core.py` AIO-BROM-PC dan `DaSessionClient.kt` AIO
yang sudah terpetakan; bacaan pertamamu di unit asli yang membuktikan.
Apa pun hasilnya, kirim file lognya, jangan laporan dari ingatan.
