# Paket A siap lapangan — verifikasi read-only + capture Phoenix (29 Des 2026)

Sudut 5. Offline saja, HP tidak disentuh. Bahan: lead-hrid-emsg.md,
lead-bootmisc-web.md, gerbang-rstcon-lk.md, fuzz-preloader-protokol.md,
fuzz-da2-praauth.md, STATUS.md, sumber AIO-BROM-PC di
`files/AIO-BROM-PC-P661N.zip` (`brom_core.py`), dan
`DaSessionClient.kt`/`DaSessionLogic.kt` AIO.

## Vonis ringkas

Dua deliverable selesai dan teruji offline. Belum ada yang teruji di
perangkat asli — bacaan lapangan pertama yang membuktikan.

1. **Skrip verifikasi READ-ONLY** (`paket-a/verifikasi_readonly_p661n.py`):
   pyserial di atas driver MediaTek USB VCOM (port COM), bukan
   pyusb/libusb. Alasan: VCOM adalah driver yang sudah dipakai
   SP Flash Tool/Phoenix di Windows; pyusb menuntut penggantian driver
   ke WinUSB (Zadig) yang merusak jalur VCOM itu, tanpa untung apa pun
   untuk tugas baca-saja. Pola persis AIO-BROM-PC (921600 8N1, DTR+RTS).
2. **Instruksi capture Phoenix** (`paket-a/INSTRUKSI-CAPTURE-PHOENIX.md`):
   bahasa polos, 22 langkah bernomor, siap kirim ke pemilik unit,
   plus form catatan sesi.

## Skrip: apa yang dilakukan / tidak dilakukan

Dilakukan: pantau enumerasi COM (VID/PID + timing muncul/hilang,
poll 50 ms) → handshake preloader gaya AIO (0xA0 terpisah, lalu
A0 0A 50 05 gema terbalik, retry 5×) → HW code 0xFD, target config
0xD8, MEID 0xE1 → **BOOT_MISC0 0x1001A080 via usbdl READ32 0xD1
count=1** + tafsir bit (magic 0x444C, timeout-field, BIT_EN, BIT_BROM)
→ log bertimestamp ke `logs/verifikasi-YYYYMMDD-HHMMSS.log` + JSON.

**HRID jujur soal tahapnya:** HRID tidak bisa dibaca dari usbdl
preloader (efuse 0x11C10140 di luar whitelist; whitelist read hanya
WDT/0x1001A080/SRAM) dan devctrl 0x40013 hanya terdaftar di DA2
pra-SLA. Jadi HRID hanya dibaca bila operator memberi `--hrid --da
MT6833_2.bin`: SEND_DA DA1 stok terpin hash fd05df0a… (file lain
ditolak sebelum kirim, HW code wajib terbukti 0x0989 dulu) → JUMP_DA
→ byte sinkron 0xC0 → sinkron DA1 urutan AIO (SYNC_SIGNAL,
SETUP_ENVIRONMENT log_channel=1, SETUP_HW_INIT_PARAMS, agent,
SET_CHECKSUM_LEVEL=0, packet length) → BOOT_TO DA2 stok terpotong sig
→ SLA_ENABLED_STATUS 0x40016 → **GET_DEV_FW_INFO 0x40013**, parse
struct 0x44 (versi 0x10005, HRID +0x14, cek HRID ulang +0x24), log
HRID privat + SHA256(HRID[0:8]) untuk banding antar-unit. Tanpa
`--hrid` skrip berhenti sesudah BOOT_MISC0 dan menyatakan HRID belum
dibaca. Framing DA header 12 byte magic 0xFEEEEEEF persis AIO.

Tidak pernah dilakukan (allowlist di kode, di luar daftar ditolak
sebelum kirim): WRITE32/WRITE16, tulis PMIC, reset/power, dramtest
proinfo, DOWNLOAD/WRITE_DATA/FORMAT DA, dan SET_REMOTE_SEC_POLICY
0x2000B — skrip tidak menyentuh SLA/EMSG sama sekali, jadi tidak
membakar percobaan SLA. Satu-satunya devctrl SET adalah
SET_CHECKSUM_LEVEL=0 (mesin sesi DA1 acuan). DA hanya di SRAM/DRAM.

## Uji offline (bukti, bukan klaim perangkat)

- `python3 -m py_compile` kedua file: lolos.
- `python3 test_verifikasi_readonly.py`: **22/22 PASS** melawan
  perangkat palsu di memori (handshake, HW/config/MEID, READ32
  BOOT_MISC0, penolakan DA tak terpin, SEND_DA/JUMP/sinkron DA1/
  BOOT_TO/HRID 0x40013, parsing challenge, allowlist menolak semua
  perintah tulis/auth). Pin hash di test dipatch hanya untuk
  kontainer palsu; di lapangan pin asli berlaku.
- Audit grep: opcode tulis/auth hanya muncul di daftar terlarang +
  dokumentasi, tidak ada jalur kirimnya.

## Instruksi capture Phoenix: isi kunci

USBPcap+Wireshark dipasang dan **diuji merekam dulu** (flashdisk)
sebelum Phoenix disentuh; capture whole host controller (semua
interface USBPcap bila ragu) dimulai **sebelum HP dicolok**, tanpa
filter; versi Phoenix/DA dan saldo kredit dicatat + screenshot
sebelum dan sesudah; pcapng mentah disimpan apa adanya + folder log
Phoenix disalin utuh + form catatan; cadangan folder dibuat sebelum
apa pun; peringatan EMSG = kredensial bearer seunit, jangan disebar/
diunggah, kirim privat saja. Urutan sesudah capture: readback
read-only hanya bila tanpa kredit tambahan (tetap sambil capture),
baru power-cycle/retry slot dinilai; tulis BOOT_MISC0/Force-BROM
tetap ditahan sampai capture dibaca; gagal di tengah = jangan ulangi
operasi berbayar kedua sebelum capture pertama diperiksa. Bagian
akhir menyebut persis yang dicari penangan di pcap (challenge
0x40013 struct 0x44, blob 0x2000B ±256B RSA-OAEP dalam framing
0xFEEEEEEF, status sesudahnya, jalur auth Phoenix sebenarnya).

## File paket-a/ (ukuran + sha256)

| File | Byte | SHA-256 |
|---|---|---|
| verifikasi_readonly_p661n.py | 41373 | 9bf2c3f175ed841a53c8d43c0d0f5a7c54f711f60e9cb1595824d01f3f29c48d |
| test_verifikasi_readonly.py | 16621 | c6df4e4e4535fc9f365123172d2e7a0b906dd415b1f89dbd184a95b84e750809 |
| INSTRUKSI-CAPTURE-PHOENIX.md | 6914 | 1f173164fceac155ae7ac65136ee28c276569b2cd1d68f0a884ded9f7a6731ba |
| README-SKRIP.md | 4588 | 891716d54966d9fc72cb37f240442a2dc0933ae33b40d7e4f146d45a446b7253 |
| JALANKAN.bat | 990 | 736d5d8d954a906fc9089bd500c734d2607e1ceaefdc18fbc0393b7757987ae5 |
| FORM-CATATAN-SESI.txt | 886 | 25183b37232260119b69180062ef350c2a3a04166ea588636880a11e892dd928 |
| requirements.txt | 14 | a4f65b742fe9fcf72c5231047a0955602c7d7a4020a9dadbadeb818eb97122b5 |

Catatan kirim: file DA `MT6833_2.bin` tidak disalin ke paket-a
(sudah ada di `files/` goal + zip AIO-BROM-PC); operator menunjuknya
lewat `--da`. Log mode `--hrid` memuat HRID mentah — privat.

## Batas jujur: belum teruji perangkat

- Skrip belum pernah jalan melawan P661N asli (sehat maupun brick),
  PC Windows asli, maupun driver VCOM asli. Yang terbukti hanya
  logika/urutan byte melawan model protokol terpetakan + perangkat
  palsu. Timing enumerasi, perilaku COM saat preloader lewat,
  penerimaan SEND_DA/BOOT_TO di unit brick, dan jawaban 0x40013 di
  unit target semuanya menunggu lapangan.
- BOOT_MISC0 terbaca pun hanya baseline: RST_CON retention tidak
  terbaca dari host (di luar whitelist), jadi tidak membuktikan
  nilai bertahan sesudah reset (gerbang-rstcon-lk.md tetap terbuka,
  condong gagal).
- HRID dua unit belum dibandingkan; lead batch belum mati oleh
  pengukuran, baru oleh semantik/desain (lead-hrid-emsg.md).
- Format sesi Phoenix persis belum teramati: Phoenix bisa memakai
  DA/jalur auth sendiri di luar devctrl DA2 stok. Instruksi capture
  sengaja merekam mentah whole-controller supaya apa pun jalurnya
  tertangkap; identifikasi blob 0x2000B dilakukan sesudahnya.
- USBPcap di PC pemilik belum terverifikasi terpasang/berfungsi;
  instruksi mewajibkan uji rekaman flashdisk dulu sebelum kredit
  dipakai, tapi hasil uji itu belum ada.
