# Jalur 4 — EMSG/SLA replay (audit kode DA2, 28 Des 2026)

Offline/read-only. HP tidak disentuh, tidak ada tool bypass dibuat.
Semua offset = offset region DA2 (base RAM `0x40000000`), diverifikasi
ulang sendiri dari biner dengan disassembly Thumb (capstone), bukan
menyalin laporan 24 Des.

## Bahan + hash

- DA terbukti P661N: `MT6833_2.bin` 771152 byte, sha256
  `fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`.
  Region DA2 `da2_region.bin` 421980 byte (`0x6705C`), sha256
  `484627c1494f98398db156f990f79f83817ea41990aa60c3aa9d9552a753fbb0`;
  tanpa signature ekor 421724 byte sha256
  `d9556aff71ab7401c2d738b30dfef112d67e9464420d7dfff51e7bb09965f801`.
- `~/workspace/rea-cases/da-auth-2/` (hash dicatat, BUKAN DA terbukti
  P661N): `MT6833_2025_DA2.bin` 419964 `a218b7fd…92f6a` (punya string
  `sla_verify.` generik, tanpa "Transsion Customized"),
  `MT6833_DA2.bin` 411004 `9a3a1588…77dd`,
  `MT6833_15_2025_DA2.bin`/`MT6833_Preloader_DA2.bin`/`MT6833_DA2 (1).bin`
  410108 `c1591cde…92c6`, `MT6833_DA_File/auth_sv5.auth` 2256
  `4e5a6ff5…56e6`. Modulus SLA P661N di bawah TIDAK muncul byte-per-byte
  di satu pun file da-auth-2 itu (dicek substring 256 byte). Jadi vonis
  jalur ini hanya sah untuk DA2 terbukti di atas.

## Fakta kode (terverifikasi ulang)

### Kunci SLA
- `sla_verify` di `0x10A4C` (string `0x522CA`
  "sla_verify():Transsion Customized. 2025-01-16.").
- Modulus: literal pool `0x10C14` → `0x4004FF38`, disalin 0x100 byte di
  `0x10A64`–`0x10A6E`. Modulus offset file/region **`0x4FF38`**, 256 byte
  big-endian, 2048-bit, ganjil, head `b4a6f836fd2ffcea…`, tail
  `…8f8b7967`, sha256(modulus) =
  `4f1ef5b4d4009da107db9dff7f87f7aea4c582945e33dcf3ed29919781d23937`.
  Satu-satunya u32 xref ke `0x4004FF38` di seluruh biner adalah pool
  `0x10C14` itu.
- Eksponen: pool `0x10C18` → `0x40050038`, 3 byte `01 00 01` (e=65537),
  disalin di `0x10A72`–`0x10A78`.
- Dekripsi: `bl 0x40048660` di `0x10AAA` (RSA OAEP menurut string
  `rsa_oaep_decrypt` di biner; parameter mode=1, modulus+eksponen di
  atas). Gagal dekripsi → return error `0xC002004A` (pool `0x10C48`),
  string `0x5230C` "SLA signature invalid."

### Challenge: get_random (devctrl 0x40013)
- Handler `0x6890` (`devc_get_dev_fw_info`), satu-satunya pemanggil
  `sla_get_random` (`0x10974`) adalah `bl` di `0x6904` (scan BL wilayah
  kode `0x0`–`0x52000`). Handler alternatif mati bila literal di pool
  `0x6948` nonzero — isinya 0, jadi jalur get_random yang hidup.
- `sla_get_random` `0x10974`: memset struktur global `0x4006B7F0`
  sebesar `0x44` (`0x10976`–`0x10980`), lalu:
  - `+0x00` versi `0x00010005` (pool `0x10A40`, ditulis `0x109FC`–`0x109FE`);
  - `+0x04` random 16 byte dari `FUN_400121E8` (`bl 0x10988`): SHA-256
    atas HRID[0:8] yang diduplikasi jadi 16 byte (baca efuse
    `0x11C10140`/`0x11C10144` di `0x12210`–`0x12228`, `bl sha256
    0x40048E44` di `0x1222A`), ambil 16 byte pertama (`0x12242`–`0x1224C`).
    Deterministik per unit. Satu-satunya entropi sesi: 1 byte TRNG
    (`bl 0x400496FC` di `0x1099C`) di-XOR ke 4 byte pertama random
    (`0x109BC`–`0x109D2`) — jadi hanya 256 varian, dan byte 4–15 tetap.
  - `+0x14` HRID 16 byte dari `FUN_40012268` (`bl 0x109D8`; baca 4 word
    efuse `0x11C10140..0x11C1014C` di `0x1226C`–`0x12282`).
  - `+0x24` HRID 16 byte LAGI (`bl 0x40010970`→`0x12268` di `0x109F8`,
    argumen panjang 0x20 tapi fungsi hanya menulis 16 byte; sisa
    `+0x34..0x43` nol dari memset). KOREKSI laporan 24 Des: ini bukan
    "hash 32 byte", ini duplikat HRID + padding nol.
  - Struktur `0x44` byte disalin ke buffer host (`0x10A10`–`0x10A16`),
    lalu flag global `*0x4006B7EC = 1` (`0x10A1A`–`0x10A20`).

### sla_verify (devctrl 0x2000B): yang dibandingkan, yang tidak
- Handler `0x6950` (`devc_set_remote_sec_policy`): terima blob host,
  `bl sla_verify` di `0x69C2` (satu-satunya pemanggil), sukses (return 0)
  → registrasi perintah besar `bl 0x40011888` di `0x69D0`. Tidak ada
  field policy yang diparse; blob = EMSG.
- Urutan di `sla_verify`: dekripsi RSA DULU (`0x10AAA`), baru cek flag:
  `ldr r2,[0x4006B7EC]` di `0x10AC4`–`0x10ACA`; flag 0 → error
  `0xC0020004` (pool `0x10C4C`, string `0x52323` "SLA random data
  invalid."). Jadi syarat sesi hanya: `0x40013` pernah dipanggil sesi
  DA ini. Isi random TIDAK dibaca: satu-satunya u32 xref ke alamat
  random `0x4006B7F4` di seluruh biner adalah pool `0x10A30` di dalam
  `sla_get_random` sendiri; `sla_verify` tidak punya xref ke sana.
- Ikatan identitas: HRID diambil dari struktur `+0x14`
  (pool `0x10C2C` = `0x4006B804`, `ldm` di `0x10AF2`) — hanya
  **HRID[0:8]**, diduplikasi, `chipid = hex16(SHA256(HRID[0:8]||HRID[0:8])
  [0:16])` = 32 char hex (`0x10AE0`–`0x10B2E`). Catatan: nilai ini
  identik dengan random dasar sebelum XOR TRNG.
- Pemeriksaan akhir: `DA_calc = hex64(SHA256(plaintext[0:8] ||
  chipid32))` (`0x10B40`–`0x10B98`), dibandingkan 0x40 byte dengan
  `plaintext[8:0x48]` lewat `bl 0x400114E0` di `0x10BD6`; sama → return
  0 ("SLA PASS" `0x52389`), beda → `0xC0020004` ("SLA Mismatch."
  `0x5237A`). Plaintext di luar byte `0x48` tidak dibaca.
- TIDAK ada di fungsi ini: perbandingan plaintext[0:8] vs random sesi,
  nonce, timestamp/kedaluwarsa, versi SLA, model, counter percobaan,
  lockout. Flag `0x4006B7EC` juga tidak dinolkan sesudah sukses maupun
  sesudah gagal dekripsi/mismatch (satu-satunya store nol di `0x10ADC`
  ada di jalur flag-sudah-0) — EMSG boleh dicoba berulang dalam sesi,
  dan `0x40013` boleh dipanggil ulang kapan pun pra-auth.

## Jawaban per pertanyaan

1. **Alur**: `0x40013` (challenge 0x44 byte: versi+random+HRID+HRID)
   → host/server membuat EMSG → `0x2000B` blob → RSA-OAEP decrypt
   kunci publik Transsion → cek flag pernah-get_random → cek hash
   plaintext vs chipid(HRID[0:8]) → registrasi perintah tulis.
2. **Challenge dari HRID**: random = SHA256(HRID[0:8]||HRID[0:8])[0:16]
   XOR 1 byte TRNG di 4 byte pertama. Hampir deterministik.
3. **get_random dibandingkan dengan apa**: tidak dibandingkan dengan
   apa pun. Hanya flag keberadaannya yang dicek.
4. **Ikatan EMSG**: ke HRID[0:8] unit (lewat chipid) + kunci privat
   pasangan modulus `0x4FF38`. Bukan ke sesi, bukan ke random, bukan
   ke waktu, bukan ke versi/model secara eksplisit di kode.
5. **Masa berlaku**: tidak ada di sisi DA. EMSG tidak memuat field
   expiry yang dibaca DA; kebijakan server saat menerbitkan tidak
   mengubah perilaku DA sesudah EMSG ada.
6. **Pakai ulang sesi berikutnya**: YA menurut kode — sesi DA baru,
   panggil `0x40013` (flag=1), kirim EMSG lama yang sama ke `0x2000B`.
   Berlaku juga lintas reboot; lintas versi DA hanya bila modulus +
   algoritma sama (belum teruji di DA lain).
7. **Pindah unit**: TIDAK, kecuali unit lain kebetulan berbagi
   HRID[0:8] yang sama (ikatan hanya 8 byte pertama, bukan 16).
   EMSG unit lain → chipid beda → "SLA Mismatch."
8. **Prasyarat menangkap**: EMSG adalah blob host→device; menangkapnya
   menuntut sesi auth sah yang pernah terjadi UNTUK UNIT ITU dan
   trafiknya terekam di sisi host (log tool/cache server-response/
   capture USB saat auth berbayar). Pasif dari challenge saja tidak
   bisa: challenge (random+HRID) publik, tapi membuat EMSG butuh kunci
   privat server. Menangkap EMSG unit orang lain tidak berguna (butir 7).
9. **Jalur gratis tanpa EMSG tertangkap**: tidak ada di kode ini.
   RSA-2048 e=65537, kunci privat tidak di biner; plaintext[0:8] bebas
   dipilih penerbit tapi tetap harus dibungkus operasi kunci privat.
   Klaim lama "46 modulus mtkclient tidak cocok modulus `0x4FF38`"
   (audit 24 Des) TIDAK kuulang penuh: daftar 46 modulus itu tidak ada
   di workspace lokal, jadi yang bisa kuverifikasi singkat hanya
   identitas modulusnya (sha256/head/tail di atas) untuk dicocokkan
   ulang siapa pun yang pegang daftarnya. Status: warisan audit lama,
   keyakinan sedang, bukan bukti baru jalur ini.

## Vonis jujur

**Bukan jalan gratis untuk unit yang belum pernah diauth.** Ini jalan
**bayar-sekali-lalu-permanen-seunit**: satu auth server sah untuk unit
itu, EMSG-nya ditangkap di sisi host, sesudah itu replay gratis
selamanya menurut kode DA2 ini. Untuk Dani: belum ada EMSG tertangkap
yang diketahui, jadi jalur ini belum membuka apa pun hari ini; nilai
praktisnya adalah memastikan auth berbayar berikutnya (kalau memang
diputuskan) tidak perlu dibayar dua kali untuk unit yang sama.
Keyakinan: **tinggi** untuk mekanisme kode (disassembly langsung,
xref lengkap), **sedang** untuk praktiknya (belum diuji di perangkat;
perilaku tool/server saat menerbitkan EMSG tidak dibedah di sini).

## Temuan baru vs lama

- Baru/koreksi: struktur challenge `+0x24` = duplikat HRID + nol,
  bukan hash; ikatan hanya HRID[0:8] (bukan HRID16); chipid identik
  random-dasar; flag tidak dinolkan sesudah sukses/gagal dan tidak ada
  counter/lockout percobaan; modulus da-auth-2 bukan modulus P661N.
- Lama terkonfirmasi ulang independen: modulus `0x4FF38`, e=65537,
  random tidak dibandingkan, replay seunit terbuka, pindah unit gagal.

## Gerbang + uji termurah + risiko

- Gerbang: (a) EMSG sah unit target pernah diterbitkan dan tertangkap;
  (b) uji perangkat replay belum pernah dilakukan.
- Uji termurah (kalau EMSG tertangkap ada): satu sesi DA read-only —
  `0x40013` lalu kirim EMSG lama ke `0x2000B`, cek "SLA PASS"/registrasi
  perintah, tanpa menulis apa pun. Tanpa EMSG, tidak ada uji murah;
  jangan beli kredit hanya untuk menguji hipotesis ini tanpa keputusan
  user.
- Risiko: mengandalkan replay = mengandalkan DA versi ini; DA masa
  depan bisa membandingkan random sungguhan. EMSG tertangkap adalah
  kredensial bearer seunit — simpan seperti kunci, jangan disebar.
  Menangkap trafik auth harus dari sesi sah milik sendiri.
