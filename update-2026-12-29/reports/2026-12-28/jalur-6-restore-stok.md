# Jalur 6 — Restore set stok koheren via DA stok (audit ulang 28 Des 2026)

Investigator jalur 6/9, independen. Offline/read-only. HP tidak disentuh,
tidak ada flash/tulis, tidak menghubungi siapa pun, tidak beli kredit,
hardware dikecualikan. Bahan: `~/memory/topics/aio-hardbrick.md`,
`~/dreams/alignment/topics/aio-brom-dani-detail.md`,
`laporan-fullfree-19des2026.md` (goal riset-celah),
`laporan-da-peek-poke-24des2026.md` +
`laporan-da1-hash-policy-challenge-24des2026.md` (goal aio),
repo `~/workspace/p661n-brom-research/`.

## VONIS

**Kandidat lama 65–70% GUGUR sebagai jalur free via DA stok.** Angka itu
lahir 19 Des dari premis "SLA inactive (config 0x5) → gerbang tulis DA2
praktis terbuka" (`laporan-fullfree-19des2026.md` Sudut 5: "gerbang tulis
DA ±15%"). Bedah DA 24 Des membalik premisnya: ada **dua SLA berbeda**,
dan yang menggerbang baca/tulis partisi justru AKTIF.

Keyakinan diperbarui, dipecah supaya tidak menipu:

| Pertanyaan | Keyakinan |
|---|---|
| Restore koheren bisa **dieksekusi gratis** lewat DA stok `MT6833_2.bin` tanpa EMSG/auth | **±3–8%** (hampir gugur; sisa hanya bila DA yang dipakai di unit acuan ternyata build lain) |
| **Bila** akses tulis sah didapat (auth server/EMSG seunit/DA lain yang sah), set koheren ≥v612 kedua slot menghidupkan unit | **±45–60%** (penyebab hitam belum terukur: bisa ARB/seccfg/preloader/hardware) |
| Jalur ini utuh sebagai solusi **full-free** hari ini | **±10–18%**, dan itu pun bertumpu pada klaim tulis AUP yang belum terbukti (lihat §3). Tanpa klaim AUP: ±3–8% |

Jadi restore koheren tetap **hipotesis isi-flash terkuat**, tapi bukan lagi
**jalur eksekusi gratis**. Yang runtuh bukan resep set-nya, melainkan
pintu masuknya.

## 1. Fakta vs inferensi (bukti sesi DA yang ada)

FAKTA (log perangkat 13–14 Des, dikutip `aio-hardbrick.md` baris donor +
repo `docs/results-at-a-glance.md`): unit acuan UBL off, COM5 PID `0x2000`,
handshake OK, HW `0x0989`/MT6833, `config 0x5`, Send DA diterima
(checksum `0xBD76`), `JUMP_DA+0xC0`, DA1 sync, UFS 128 GB terbaca,
Stage 3a PASSED, boot tetap mati. Penumbra connect tapi pasang image gagal.

FAKTA (kode DA, bedah 24 Des atas `MT6833_2.bin` 771152 byte,
sha256 `fd05df0a…d02`, DA2 di `0x40000000`):

- Pra-auth DA2 hanya mendaftarkan 4 devctrl: `0x40013` get_dev_fw_info,
  `0x2000B` set_remote_sec_policy (= kirim EMSG), `0x2000C`
  set_all_in_one_signature, `0x40016` SLA status
  (`laporan-da-peek-poke-24des2026.md` §2).
- `0x40016` mengembalikan predikat `FUN_4004A974()` = konstanta 1 →
  **SLA_ENABLED_STATUS=1**. Cabang predikat==0 yang mendaftarkan perintah
  tanpa auth adalah kode mati di build ini.
- Perintah partisi (12 major `0x10001`–`0x1000F`, ±30 devctrl, registrasi
  `FUN_40011888`) hanya terdaftar sesudah `sla_verify` (EMSG RSA-OAEP,
  terikat HRID unit) mengembalikan 0
  (`laporan-da1-hash-policy-challenge-24des2026.md` §2–3).
- Cocok bukti perangkat: pra-auth UPLOAD/READ_DATA membalas
  `0xC0010003` UNSUPPORTED_COMMAND (peek-poke §2). **Baca partisi pun
  digerbang, bukan cuma tulis.**
- DA2 patch + DA1 stok mati: DA1 hash SHA-256 seluruh kode DA2
  (421724 byte, tanpa signature ekor 256 byte), mismatch →
  `0xC0070004` (hash-policy §1). Tidak ada DA2 hasil edit yang bisa
  menyelundup lewat DA1 stok.

INFERENSI (keyakinan tinggi): `config 0x5` = SBC+DAA aktif, SLA
**BROM/preloader** nonaktif — itu yang membuat DA stok bertanda tangan
diterima tanpa auth file. Ia **tidak** mematikan SLA internal DA2.
Laporan 19 Des dan repo (`docs/da-auth-and-tools.md`: "SLA is inactive
(config 0x5), so no SLA key is needed for this session") mencampur dua
lapis ini. "UFS 128 GB terbaca / Stage 3a" adalah info storage dari
sesi DA1/awal DA2, **bukan** bukti readback partisi bisa jalan.

Jawaban langsung tugas: **restore ini butuh SLA lolos** bila memakai DA
stok ini — EMSG sah untuk HRID unit itu (server Transsion berbayar, atau
replay EMSG seunit yang pernah tertangkap; replay terbuka secara kode
karena random sesi tidak dibandingkan, hash-policy §3, tapi belum ada
EMSG unit acuan tertangkap dan belum diuji perangkat). Tanpa itu,
perintah tulis tidak pernah terdaftar. Ini bukan soal image stok vs
editan; DA2 tidak membedakan — gerbangnya registrasi perintah.

## 2. Syarat persis restore koheren (bila pintu tulis terbuka)

Resep lama tetap benar sebagai syarat isi; tidak ada yang dilonggarkan:

1. **Satu paket utuh, satu garis**: firmware stok P661N satu versi,
   **≥ versi terakhir yang pernah jalan** di unit itu dan di garis
   **v612+** (v612 ke atas satu base; <v612 recovery di `boot`,
   v612+ recovery di `vendor_boot` — repo `docs/device-and-boot-chain.md`).
   Dilarang campur image antar-paket/antar-versi, termasuk vbmeta dari
   paket lain. Versi terakhir jalan unit acuan **belum diketahui** —
   ini lubang data, bukan detail (ARB bisa menolak/membisukan set lebih
   tua; klaim forum V446-di-atas-V124 = blank dikutip fullfree Sudut 5,
   keyakinan sedang).
2. **Kedua slot** untuk semua partisi A/B boot-chain: `mcupm_a/b`,
   `lk_a/b`, `tee_a/b`, `vbmeta_a/b`, `boot_a/b`, `vendor_boot_a/b`,
   plus partisi A/B lain yang ada di scatter paket itu (mis. `dtbo_a/b`,
   `vbmeta_system_a/b` — **verifikasi dari scatter paket kandidat,
   jangan diasumsikan ada**). Scatter full-flash biasa tidak otomatis
   menulis kedua slot benar; menulis slot A sementara slot aktif B rusak
   adalah kandidat kegagalan lama yang belum tereliminasi.
3. **Slot metadata benar**: slot aktif di `misc` (bootloader control)
   dan atribut GPT harus menunjuk slot yang set-nya koheren; sesudah
   tulis kedua slot, metadata tidak boleh menunjuk sisa set lama.
   Menulis metadata = tulis; hanya bila Tahap 0 membuktikan mismatch.
4. **Preloader tidak dicentang** pada percobaan pertama. Preloader hidup
   adalah satu-satunya pintu yang terbukti (PID `0x2000` + DA diterima);
   menulisnya mempertaruhkan pintu itu demi partisi yang belum terbukti
   rusak. (Juga: preloader baru bisa menutup celah parser yang sedang
   diriset — gerbang proyek lain, tetap berlaku.)
5. **Jangan disentuh**: `nvram`, `nvdata`, `tranfs`, `tkv` (identitas/
   kalibrasi/IMEI), dan secara umum partisi identitas lain di scatter
   (`proinfo`/`persist` bila ada). **Format All gugur** — menghapus
   identitas itu dan tidak menambah peluang boot.
6. **Mode**: Download Only untuk tulis minimal partisi mismatch;
   Firmware Upgrade hanya bila layout/PMT terbukti mismatch. Bukan
   Format All + Download.
7. **Readback hash wajib** sesudah tulis: hash SHA-256 tiap partisi
   tertulis (sepanjang image paket; ekor partisi di luar panjang image
   diperiksa terpisah) harus sama dengan image sumber. "Write OK" dari
   tool bukan bukti (lihat §3); boot terverifikasi satu-satunya sukses.
8. **Syarat pintu (baru, mengalahkan semua di atas)**: sesi DA harus
   lolos SLA (EMSG seunit) atau memakai DA sah lain yang terbukti
   mendaftarkan perintah partisi di unit ini. Tanpa bukti itu, langkah
   1–7 tidak bisa dimulai — dan memaksakan tool lain tanpa log hanya
   mengulang AUP.

## 3. Kenapa tulis AUP sebelumnya gagal boot — ketegangan SLA

Riwayat tercatat (`aio-hardbrick.md`): scatter kepleset ke `mcupm`
(1 Des), lalu AUP crash-preloader + full flash "menulis tapi tetap
hitam/mcupm kepasang/adb kosong/cuman preloader doang"; AUP juga
menampilkan "reboot to fastboot success" ×2 padahal HP tidak masuk
fastboot. TFM crash-preloader gagal (10 Des). Penumbra pasang image
gagal. Credit ±200rb/$5 hilang cuma read info (21 Des, penyebab belum
terkonfirmasi).

Ketegangan: kalau DA2 stok menggerbang tulis di balik EMSG, **lewat apa
AUP menulis?** Hipotesis terkuat dari bukti, urut:

1. **AUP tidak terbukti benar-benar menulis partisi** (keyakinan
   ±40–50% sebagai penjelasan tunggal/parsial). Tidak ada log AUP,
   daftar partisi, versi paket, atau readback hash di bahan mana pun;
   string sukses AUP terbukti bohong di kasus yang sama ("reboot to
   fastboot success" tanpa fastboot). "Full flash menulis" bisa berarti
   tool menyelesaikan urutan host-nya (kirim DA, kirim image ke buffer,
   terima ACK parsial) tanpa commit partisi, atau menulis sebagian.
   Penumbra gagal pasang image justru konsisten dengan gerbang SLA.
2. **AUP memakai DA/auth sendiri** (keyakinan ±30–40%): build DA lain
   (predikat SLA bisa beda antar-build — di DA stok kita konstanta 1,
   itu fakta build ini, bukan hukum semua DA), atau auth/EMSG dari
   server AUP, atau jalur crash-preloader/exploit tertutup kelas
   "Preloader Exploit" vendor. AUP memang tool servis berbayar/berlisensi
   di banyak fitur; bahan tidak mencatat versi AUP, DA yang dipakai,
   atau apakah ada login/kredit saat itu. DA lama acak akan kena DA ARB
   (terbukti menghalangi DA lama Penumbra), jadi DA AUP — kalau ada —
   harus cukup baru untuk lolos DAA+ARB.
3. **AUP menulis sungguhan tapi set-nya tidak koheren** (keyakinan
   ±45–60% *bersyarat* tulisnya nyata): versi/slot/ARB/vbmeta campuran,
   slot aktif menunjuk set rusak, atau paket < garis v612 / < versi
   terakhir jalan. Ini hipotesis lama 19 Des; ia tetap penjelasan
   terbaik untuk "tulis beres, boot hitam, fastboot tidak masuk"
   (kerusakan di/sebelum LK: mcupm/lk/tee/slot metadata), tapi ia
   **mengandaikan** pintu tulis yang belum dibuktikan.

Yang tidak bisa dipertahankan lagi: gabungan lama "AUP menulis lewat
DA stok yang sama + SLA inactive jadi gerbang terbuka". Salah satu
harus lepas: entah tulis AUP tidak nyata/sebagian, entah pintunya bukan
DA stok tanpa auth.

Catatan jujur: bagaimana scatter awal bisa menulis `mcupm` di unit UBL
off juga tidak terdokumentasi (tool/keadaan unit saat itu tidak ada di
bahan). Itu lubang kronologi yang sama; jangan diisi karangan.
**Tidak tahu** — dan justru itu yang harus ditutup sebelum vonis naik.

## 4. Tahap 0 read-only — didesain ulang (yang lama ikut runtuh)

Tahap 0 lama ("readback+hash lewat DA yang sama, nol risiko") mengandaikan
baca partisi bebas. Bedah 24 Des + `0xC0010003` pra-auth menunjukkan
baca pun digerbang. Jadi Tahap 0 dipecah dua: **0a** yang benar-benar
bisa tanpa auth, **0b** yang hanya jalan bila 0a mengejutkan.

### Tahap 0a — tanpa auth, nol tulis (uji termurah, penentu gerbang)

Urutan, berhenti di hasil pertama yang menentukan:

1. **Offline dulu, HP tidak disentuh**: kumpulkan log/screenshot AUP
   lama (versi AUP, nama DA/auth yang tampil, versi paket yang
   diflash, daftar partisi tercentang, pesan error persis) dan kronologi
   scatter awal (tool apa, unit UBL off sejak kapan). Ini satu-satunya
   bukti yang bisa membedakan hipotesis §3.1 vs §3.2 tanpa menyentuh HP.
2. Sesi DA stok yang sudah terbukti (PID `0x2000`, DA hash dicatat —
   pastikan file DA persis `MT6833_2.bin` sha256 `fd05df0a…d02` atau
   catat bedanya): baca `0x40016` SLA_ENABLED_STATUS.
   - `=1` → gerbang DA2 aktif di unit ini, sesuai kode. Lanjut butir 3
     hanya untuk konfirmasi, lalu berhenti: restore free via DA ini gugur.
   - `=0` → DA di unit ini build lain; kandidat lama hidup lagi,
     lanjut Tahap 0b penuh.
3. Satu perintah baca partisi kecil (mis. READ_DATA/UPLOAD ke `misc`
   atau GPT) sebagai probe:
   - `0xC0010003` → baca digerbang; Tahap 0b tidak bisa jalan tanpa
     auth. Jangan coba-coba perintah tulis "sekalian".
   - Data kembali → gerbang ternyata terbuka di unit/DA ini; lanjut 0b.
4. `0x40013` get_dev_fw_info **hanya bila** memang akan mengejar jalur
   EMSG/replay: ia menyetel flag sesi dan mengembalikan HRID+random.
   HRID adalah identitas unit — catat privat, jangan disebar/diunggah.
   Untuk vonis jalur 6 saja, butir ini tidak perlu.

Risiko 0a: praktis nol untuk flash (tidak ada perintah tulis); risiko
sisa hanya operasional (sesi DA menggantung → cabut/reboot preloader,
unit kembali ke keadaan semula yang memang hitam). Probe baca yang
ditolak tidak mengubah isi UFS menurut kode registry.

### Tahap 0b — readback penuh (hanya bila 0a membuktikan baca terbuka)

Urutan baca (kecil→besar, yang menentukan dulu), semua read-only,
hash SHA-256 tiap hasil + catat panjang baca:

1. GPT (kedua salinan bila ada) — layout/PMT vs scatter paket kandidat.
2. `misc` — slot aktif/metadata; `expdb` — cari `img_auth_required`,
   hasil cert verify, assert terakhir (apakah boot sampai verifikasi
   mcupm/lk, gagal di mana); `seccfg` — keadaan lock/ARB yang terbaca.
3. Boot-chain kedua slot: `mcupm_a/b`, `lk_a/b`, `tee_a/b`,
   `vbmeta_a/b` (+ `vbmeta_system_a/b`, `dtbo_a/b` bila ada di GPT),
   `boot_a/b`, `vendor_boot_a/b`.
4. Hash preloader kedua boot LU (baca saja, untuk identitas build;
   **bukan** untuk ditulis).
5. Bandingkan tiap hash dengan **satu** paket kandidat ≥v612 (hash
   sepanjang image paket; periksa ekor partisi). Parse rollback index
   vbmeta. Tentukan: set koheren atau campuran, slot aktif menunjuk
   set mana, versi terbaca vs versi terakhir jalan.

Keputusan bercabang:

- **Set campuran/slot salah terbukti** → resep §2 hidup sebagai rencana
  tulis minimal (hanya mismatch, kedua slot); tetap butuh pintu tulis
  sah (§2 butir 8) sebelum eksekusi.
- **Set sudah koheren + slot benar + expdb cert lolos tapi hitam** →
  restore gugur; masalah di luar isi set (ARB/seccfg/preloader/
  hardware) — jangan flash ulang set yang sama.
- **expdb cert gagal pada partisi X** → X (dan pasangannya di slot lain)
  adalah target tulis minimal; bukan full flash membabi buta.
- **Hash terbaca ≠ yang pernah "ditulis" AUP** → tulis AUP terbukti
  tidak commit (§3.1 menang); semua kesimpulan dari "AUP pernah menulis"
  dibatalkan.
- **GPT/layout mismatch vs paket** → satu-satunya alasan mempertimbangkan
  Firmware Upgrade; tetap bukan Format All.

## 5. Risiko tiap langkah tulis (bila nanti dieksekusi — jangan sekarang)

| Langkah | Risiko | Catatan |
|---|---|---|
| Tulis partisi boot-chain mismatch, kedua slot, Download Only | Sedang: putus di tengah (kabel/baterai/host) meninggalkan set lebih campuran dari semula; slot aktif bisa menunjuk set setengah jadi | Mitigasi: readback hash tiap partisi, urutan slot tidak-aktif dulu, metadata terakhir; tetap tidak nol |
| Tulis slot metadata `misc`/GPT | Sedang-tinggi: metadata salah = boot menunjuk set rusak/kosong walau image benar | Hanya bila 0b membuktikan mismatch; catat isi lama byte-per-byte dulu |
| Firmware Upgrade (layout/PMT) | Tinggi: menulis ulang layout menyentuh banyak partisi sekaligus; salah paket = mismatch menyeluruh | Hanya bila GPT terbukti mismatch; paket harus persis garis unit |
| Centang preloader | **Tinggi/terlarang di percobaan pertama**: gagal = kehilangan satu-satunya pintu terbukti (PID 0x2000 + DA lolos), bisa parkir tanpa jalan pulang terbukti | Juga menutup celah parser riset lain |
| Sentuh `nvram/nvdata/tranfs/tkv` / Format All | **Terlarang**: hilang IMEI/kalibrasi/identitas, tidak bisa dipulihkan dari paket stok | Tidak menambah peluang boot; gugur permanen |
| Pakai tool tertutup tanpa log (ulang AUP) | Tinggi secara bukti: hasil apa pun tidak bisa diaudit, string sukses terbukti bohong di kasus ini; risiko kredit hilang terulang (±200rb sudah pernah) | Tanpa log DA/auth/partisi/hash, jangan |
| Downgrade paket < versi terakhir jalan / < v612 | Tinggi: ARB menolak atau boot blank; recovery pindah partisi antar-garis | Versi terakhir jalan wajib diketahui dulu |

## 6. Temuan baru vs lama, gerbang, uji termurah

Baru sejak vonis 19 Des (yang mengubah angka): bedah DA 24 Des —
SLA_ENABLED_STATUS=1, registrasi perintah hanya sesudah `sla_verify`,
baca pra-auth `0xC0010003`, DA2 patch mati di hash DA1. Itu membatalkan
premis "SLA inactive → tulis terbuka" dan ikut membatalkan Tahap 0
readback bebas. Repo `p661n-brom-research` (21 Des) masih memuat premis
lama ("no SLA key needed", plausibilitas 65–70%) — **basi di titik ini**,
jangan dikutip tanpa koreksi 24 Des.

Tidak berubah: resep set koheren §2; Format All/nvram/preloader tetap
terlarang; belum ada bukti set campuran karena readback belum pernah
jalan; versi terakhir jalan unit acuan belum diketahui.

Gerbang tersisa, urut: (1) bukti tulis AUP nyata atau tidak + lewat DA/
auth apa; (2) SLA_ENABLED_STATUS + probe baca di unit acuan (Tahap 0a);
(3) bila baca terbuka: hasil 0b (campuran vs koheren, expdb, slot);
(4) pintu tulis sah (EMSG/auth/DA lain) — di luar batas free hari ini.

Uji termurah penentu: **Tahap 0a butir 1 (offline, log AUP) lalu butir
2–3 (satu sesi DA, dua probe read-only)**. Nol tulis, nol kredit.
Hasil `SLA=1` + `0xC0010003` menutup jalur free via DA stok secara
final; hasil sebaliknya menghidupkan kembali kandidat lama dan
membuka Tahap 0b.
