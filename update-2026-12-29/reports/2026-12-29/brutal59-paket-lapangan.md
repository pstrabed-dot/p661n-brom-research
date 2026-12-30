# Brutal59 — Paket siap lapangan P661N (tanpa eksekusi/kirim)

Offline, 30 Des 2026. HP tidak disentuh, tidak dikirim ke siapa pun,
unit brick anonim. Ini paket persiapan + kriteria berhenti, BUKAN
izin eksekusi: tiap tahap lapangan tetap butuh keputusan eksplisit
terpisah. Bahan: `paket-a/` (brutal-paket-a), brutal5-lk-pintu,
gerbang-rstcon-lk, brutal36-qmu-handler, brutal31/40-da1,
brutal7/20-txwin, brutal51/52 (gerbang sesi DA2).

## 0. Status yang mengubah urutan (penting)

Sesi Phoenix berbayar pertama SUDAH jalan dan gagal, kredit
terpakai; capture aktif/tidak, pesan error persis, dan keadaan HP
sesudahnya BELUM diketahui. Konsekuensi paket ini:

1. **Jangan ulangi operasi berbayar** sebelum tiga fakta itu ada:
   (a) capture `.pcapng` ada/tidak, (b) error persis Phoenix,
   (c) keadaan/PID HP sesudah sesi. Pengulangan tanpa membaca
   sesi pertama membakar kredit kedua untuk hasil yang sama
   (INSTRUKSI-CAPTURE-PHOENIX §D.22).
2. Paket capture di bawah berlaku untuk sesi berbayar BERIKUTNYA
   bila diputuskan, dan sebagai daftar forensik sesi pertama
   (folder log Phoenix + screenshot + saldo sebelum/sesudah masih
   bisa dikumpulkan sesudah fakta, capture tidak bisa dibuat ulang).
3. Uji tulis apa pun (force-BROM, BOOT_MISC0, TXWIN, QMU-gap)
   tetap ditahan sampai capture/log sesi pertama dibaca.

## 1. Paket capture Phoenix (paket-a, terverifikasi ulang run ini)

Isi `paket-a/` utuh, hash sha256 dihitung ulang 30 Des 2026:

| File | sha256 (awal) | Fungsi |
|---|---|---|
| `INSTRUKSI-CAPTURE-PHOENIX.md` | `1f173164…` | 22 langkah: Wireshark+USBPcap, uji flashdisk dulu, capture sebelum colok, semua interface bila ragu, tanpa filter, simpan `.pcapng` mentah, salin folder log utuh, cadangan |
| `FORM-CATATAN-SESI.txt` | `25183b37…` | saldo sebelum/sesudah, jam, versi, DA/fw, error persis, nama+ukuran pcapng |
| `verifikasi_readonly_p661n.py` | `9bf2c3f1…` | read-only via COM/VCOM: enumerasi PID, HW code, target config, MEID, BOOT_MISC0 READ32; `--hrid` hanya DA stok terpin `fd05df0a…3d02`, tanpa EMSG/tulis |
| `test_verifikasi_readonly.py` | `c6df4e4e…` | uji offline perangkat palsu |
| `README-SKRIP.md` / `JALANKAN.bat` / `requirements.txt` | `891716d5…`/`736d5d8d…`/`a4f65b74…` | cara jalan Windows, pyserial saja |

Verifikasi run ini: `py_compile` lolos; tes offline **semua PASS**
(termasuk penolakan perintah tulis/EMSG `0x2000B` oleh allowlist,
penolakan DA tak terpin). Belum teruji perangkat asli — bacaan
lapangan pertama yang membuktikan; jangan klaim lebih.

Yang dicari dari capture (untuk penangan): challenge devctrl
`0x40013` (struct `0x44` B, versi `0x10005`, random16 `+0x04`,
HRID16 `+0x14`), blob host→device `0x2000B` (±256 B RSA-OAEP dalam
framing DA magic `0xFEEEEEEF`), status balasan, DA yang dipakai
Phoenix, jalur SLA DA2 stok atau auth sendiri. File capture+log =
kredensial auth unit: privat, jangan unggah/sebar.

Pembaruan paket-a run ini: ditambah `CHECKLIST-LAPANGAN.txt`
(satu halaman centang, termasuk gerbang §0) — file lama tidak
diubah, hash di atas tetap berlaku.

## 2. Cek LK satu boot (read-only, rancangan saja)

Premis kode: LK bukan pintu BROM (brutal5: semua reset LK = WDT/
PMIC, nol penulis BOOT_MISC0/RST_CON, permanent-disable GFH
`0xc975e033`); LK hanya tercapai bersyarat lk+sspm+mcupm+logo slot
aktif utuh, dan nilainya diagnosis: `getvar` (`0x2aac0`),
`oem dump` 25 partisi allowlist (`0x32790`), `oem dump_pllk_log`
(`0x2a54c`), `oem lks`, `flashing get_unlock_ability` — semua
baca. `set_active` (`0x2afe0`) MENULIS bootctrl: di luar cek ini.

Satu boot = satu power-cycle teramati penuh, urutan:

1. Rekam enumerasi USB bertimestamp sejak colok: PID apa saja,
   urutan + durasi tiap PID (preloader `0x2000` saja? fastboot
   muncul? `0x0003` = temuan besar, catat mentah, jangan sentuh).
2. Layar/logo: muncul/tidak, teks persis, berapa detik.
3. Bila fastboot enumerasi: `getvar all` (atau variabel publish
   satu-satu), `flashing get_unlock_ability`, `oem lks`,
   `oem dump_pllk_log` — simpan output mentah utuh.
4. Bila langkah 3 bersih dan diputuskan terpisah: `oem dump`
   partisi diagnosis kecil dulu (`vbmeta_a/b`, `seccfg`, `expdb`),
   hash tiap file hasil di PC. Bukan `nvram/persist/frp` tanpa
   alasan (data unit sensitif, simpan privat).
5. Akhiri dengan cabut kabel / power-off normal. **Tanpa**
   `set_active`, reboot-bootloader berulang, flash/erase/boot
   (mati locked, jangan dicoba-coba), atau combo tombol baru.

Kriteria berhenti cek LK: fastboot tidak enumerasi dalam jendela
boot itu → selesai, vonis "LK tak tercapai boot ini", jangan
power-cycle berulang memburu; output getvar menunjukkan slot/
unlock tak terduga → berhenti, baca dulu sebelum dump; dump error
di tengah → simpan parsial + error persis, jangan ulangi boot itu.

## 3. Donor QMU/DA1/TXWIN — kriteria berhenti per gerbang

Semua donor = unit sehat/donor terpisah, bukan unit brick, bukan
HP harian. Satu sesi satu percobaan; hasil mentah (log byte +
timestamp) disimpan apa pun hasilnya. Berhenti = berhenti tahap
itu, bukan "coba sekali lagi dengan variasi".

### 3.1 DA1 (transport/sesi) — brutal31/40
- Gerbang: SEND_DA DA stok terpin → jump → byte sinkron `0xC0` →
  sync framed 4 B → env/hw_init → SYNC dispatcher.
- **Berhenti bila:** `0xC0` tidak datang sebelum ±10 dtk (WDT
  reset; catat, sesi baru hanya bila diputuskan); status
  `0x7024`/assert (vonis gerbang env, bukan transport — jangan
  utak-atik transport); SYNC absen sesudah hw_init (kandidat hang
  platform/storage brutal40 / HACC-DA2 brutal51 — bedakan tahap
  DA1 vs DA2 dari log, jangan campur); enumerasi PID berubah tak
  terduga. Nol retry dalam sesi yang sama.

### 3.2 QMU (chunk gap) — brutal36
- Fakta kode: handler menelan error QISAR 25–28 (W1C + writeback
  indication), nol resume kecuali flag ZLP bit25; keluar hanya
  lewat bit done {0,1,2,3,8,9,10,11}; BUSERR DMA_CNTL tidak
  pernah dibaca DA1. Sisi HW (discard vs stop senyap) hanya donor
  yang memutuskan — diskriminator: RQEIR field LEN/CS vs ZLP,
  flag `0x277238`, BUSERR `0x11200204/214` bit8, RQCSR ACTIVE.
- **Berhenti bila:** chunk gap pertama menghasilkan error tanpa
  done dan QISAR berikutnya tidak datang dalam jendela amatan
  yang ditetapkan sebelum mulai (itu jawaban stop-senyap, bukan
  kegagalan uji — jangan kirim chunk tambahan memburu done);
  BUSERR menyala (terminate HSDMA senyap terkonfirmasi sebagai
  mekanisme, tahap selesai); donor tidak kembali ke enumerasi
  normal sesudah power-cycle (hentikan seluruh rangkaian donor,
  nilai ulang risiko sebelum sesi apa pun lagi).

### 3.3 TXWIN/EP0 (primitif tulis pre-auth) — brutal7/20
- Fakta kode: tulis terkendali alamat pre-auth terbukti di kode;
  3 paket HS `0x600` terbukti, paket 4/5 belum uji HW; rantai
  kontrol-aliran/storage/boot belum terbukti, bukan SLA bypass.
- **Berhenti bila:** paket 4 tidak diterima/terpotong HW (batas
  primitif = temuan, jangan paksa paket 5+); efek tulis tidak
  teramati di konsumen yang dirancang (EP0/TX struct) — berhenti,
  baca ulang peta, jangan geser alamat coba-coba; preloader donor
  crash/reset di luar pola yang dirancang; keadaan donor sesudah
  sesi tidak kembali persis baseline (enumerasi+handshake
  read-only paket-a) → rangkaian berhenti total sampai dinilai.

### 3.4 Aturan lintas gerbang
- Baseline donor dulu (paket-a read-only: PID, HW code, config,
  BOOT_MISC0) sebelum tahap apa pun; tanpa baseline, hasil tahap
  tidak bisa ditafsir → jangan mulai.
- Satu variabel per sesi. Error persis + log mentah wajib; laporan
  dari ingatan tidak diterima sebagai hasil.
- Kredit/auth berbayar tidak dipakai di donor untuk "membuktikan"
  jalur gratis. Capture wajib menyala untuk sesi berbayar apa pun.
- Target kemungkinan ≥60% hanya naik dari gerbang terbukti di
  atas; paket ini sendiri tidak menaikkan angka apa pun.

## 4. Checklist lapangan

Versi centang satu halaman: `paket-a/CHECKLIST-LAPANGAN.txt`
(gerbang §0 → persiapan capture → sesi → sesudah → LK satu boot →
donor). Jangan jalan bila kotak gerbang §0 belum terisi.

## Vonis

Paket siap di atas kertas: capture+form+skrip read-only teruji
offline, cek LK satu boot read-only terdefinisi, kriteria berhenti
QMU/DA1/TXWIN eksplisit per gerbang. Yang menghalangi lapangan
bukan paketnya, tapi tiga fakta sesi Phoenix pertama (capture?
error? keadaan HP?) — tanpa itu, langkah berbayar berikutnya
buta. Keyakinan tinggi soal isi paket (hash+tes run ini); nol
klaim lapangan baru.
