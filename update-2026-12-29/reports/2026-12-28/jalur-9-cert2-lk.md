# Jalur 9 — Parser cert2 + LK editan vs matot UBL off (28 Des 2026)

Kondisi acuan: P661N matot, UBL off, preloader hidup PID 0x2000. Offline/read-only; tidak ada HP disentuh, tidak ada flash, tidak ada kontak pihak mana pun.

## Vonis

**Bukan obat matot. Asuransi HP sehat UBL + alat pasca-tulis. Untuk kondisi acuan: jalan buntu sebagai pintu masuk** (keyakinan tinggi, ±90%).

Alasan satu kalimat: cert2 dan LK editan sama-sama bekerja di *isi partisi yang sudah terpasang dan dijalankan preloader/LK* — keduanya mensyaratkan hal yang justru belum dimiliki unit matot: kemampuan menulis image (DA/SLA) atau bootloader sudah unlock. Tidak ditemukan jembatan baru yang mengubah urutan sebab-akibat itu.

## Verifikasi singkat hari ini (bukti primer di tangan)

- `~/workspace/your_files/dump_preloader_ufs.bin`: 4.194.304 byte, SHA-256 `0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73` — cocok catatan. String build `20250106` di file offset 0x5532a, `preloader_p661n_h334` 0x69de7, `img_auth_required` 0x57a2f, `partition.c` 0x57b24, `download keys are pressed` 0x545f4. String `[%s] img auth fail(0x%x)` di 0x618ec (= VA 0x2617fc dengan basis VA=file+0x1fff10), `img auth ok` 0x61906 — konsisten laporan lama.
- Patch Orange State lokal: `lk_no_orange_state.img` 2.097.152 byte, SHA-256 `d6ad0ff9…e0266` cocok README-nya (basis `a487d88c…`, patch 4 byte di 0x4abe0). Kandidat VolDown-fastboot `871dbc6e…afc` cocok catatan. Keduanya **belum uji flash** menurut catatan sendiri.

## Klaim kunci: status bukti

| Klaim | Status |
|---|---|
| Parser cert2 first-OID-wins, ekstraktor 0x24a6a4 tak terjangkar TBS; hash data 0x24a14c, memcmp 0x24a186 vs struct cert2+0x00; gagal → assert partition.c:284 | Laporan 21 Des (disassembly + emulasi Unicorn kode asli, vektor sintetis return 0, TBS stok SHA-256 `fef64087…`, hash ekstraksi penanda di luar TBS). **Tidak diulang hari ini** — laporan lama, tapi rinci offset/hash dan konsisten string dump yang kuverifikasi. Keyakinan perilaku parser: tinggi. |
| Pemetaan mismatch ini = CVE-2025-20730 | Inferensi (bulletin tak buka mekanisme; MT6833 tercantum, build Jan 2025 pra-tambalan). Keyakinan sedang-tinggi. Tidak menentukan vonis jalur ini. |
| MCUPM editan boot di perangkat | **Belum terbukti** — tak ada uji donor. |
| LK editan diterima saat unlock (Orange State hilang permanen) | Kesaksian grup + changelog ROM (Axion/Infinity X, dicek 15 Des) + pengalaman user. File lk patch ROM itu sendiri belum pernah di-diff lokal. Bukti perilaku: kuat; mekanisme kenapa lolos: belum dibedah. |
| MCUPM dimuat sebelum LK, dijaga cert preloader | expdb unit sehat (laporan lama; file expdb tidak kupegang hari ini): urutan sspm/lk/atf/tee/gz/mcupm/pi_img, `img_auth_required=1`. Keyakinan tinggi. |
| Force-BROM: assert handler 0x23604c satu-satunya pemanggil cek 0x23cd80; pola VolDown tekan→lepas→tekan 1500+1500 ms; nolkan 0x800 byte header preloader slot aktif | Laporan RE 21 Des (scan BL/xref). Tidak diulang hari ini. Keyakinan struktur kode: tinggi; perilaku unit matot: belum terukur. |

## Kenapa bukan obat (tiga syarat yang tak terpenuhi)

1. **Cert2 butuh image tertanam dulu.** Parser bercelah hanya berguna bila image hasil edit sudah tertulis di partisi dan preloader bercelah yang menjalankannya. Unit acuan: menulis = gerbang DA2/SLA yang belum lolos gratis. Celah verifikasi tidak membuka gerbang tulis — dua gerbang berbeda, urutannya tulis dulu, verifikasi kemudian.
2. **LK editan butuh unlock.** Penerimaan LK editan terbukti hanya pada UBL on; unit acuan UBL off. Dan LK dimuat sesudah MCUPM, jadi patch LK tak bisa menolong image yang gagal sebelum LK jalan.
3. **Preloader bercelah harus yang jalan.** Bila unit parkir BROM murni, yang jalan ROM chip, parser cert2 tidak ada. Unit acuan masih 0x2000 jadi syarat ini terpenuhi — tapi syarat 1 tetap menggagalkan.

## Jembatan yang ditimbang

### A. Image gagal verifikasi → assert → force-BROM
Sudah dipertimbangkan sejak 21 Des; penilaian ulang hari ini tidak menemukan penguat baru, malah pelemah logis:
- Cert2 **tidak relevan** di sini: pemicunya kegagalan verifikasi, bukan lolosnya. Image rusak biasa pun assert partition.c:234/240/284 → handler sama → cek force-BROM sama.
- Bila boot unit acuan *sudah* mencapai assert img-auth, jembatan ini tidak butuh tulis apa pun — tapi itu berarti ia bukan sumbangan jalur cert2/LK, melainkan jalur force-BROM murni, dan belum terukur apakah boot-nya sampai assert (expdb unit matot belum dibaca).
- Bila boot *belum* assert dan kita mau menanam image gagal: menanam butuh tulis DA/SLA — gerbang yang sama dengan restore stok. **Argumen dominasi (temuan sintesis baru):** begitu tulis lolos, restore set stok koheren mendominasi total — peluang boot langsung tanpa membakar header preloader. Menanam image gagal demi force-BROM adalah pilihan yang didominasi: risiko sama di gerbang tulis, hasil akhir lebih buruk (BROM 0x0003 tanpa DA/auth terbukti, kandidat restore tertutup).
- Timing/gerbang (laporan lama): assert terjadi sesudah jendela `bldr_handshake`, jadi handshake tool yang sukses sebelum assert dapat menggagalkan (`bUsbHandshakeSuccess` 0x10c034, setter tak ditemukan — belum pasti). Pola tombol harus tepat: VolDown tertekan saat assert, lepas <1500 ms, tekan lagi <1500 ms; tahan terus = gagal. `is_BR_cmd_disabled` cenderung lolos (MMM type-8 `0xc975e033` di image stok; belum diukur di unit matot). Sesudah sukses pun: fallback slot BROM tak diketahui, DA/auth sesudah 0x0003 tertutup. Destruktif satu arah.

### B. LK patch sebagai asuransi HP sehat UBL
Sah, tapi sempit. Orange State patch: kosmetik + hemat 5 detik, bukti komunitas kuat, file lokal belum uji flash. Kandidat VolDown→fastboot: belum terverifikasi lengkap, **jangan flash**. Bahkan versi jadinya hanya menolong bila rantai preloader→MCUPM→LK masih utuh dan masalahnya di sesudah LK; tidak menolong preloader/LK/MCUPM rusak, tidak menolong UBL off, tidak membuka BROM. Nilai: asuransi murah untuk unit sehat unlock, nol untuk unit acuan.

### C. Cert2 untuk partisi lain via DA stok bila SLA lolos
Secara kode plausibel umum: `part_load` 0x234b54 generik, expdb menunjukkan jalur cert yang sama untuk sspm, lk, atf, tee, gz, mcupm, pi_img — jadi mismatch parser, bila terbukti di perangkat, mestinya berlaku ke semua image ber-cert2 di jalur itu (inferensi; pemanggil per image belum dipetakan satu-satu, cek versi partition.c:240 dan field idx6/idx9 belum dipahami). Tapi untuk unbrick ini tidak menambah pintu: syarat tulisnya identik, dan argumen dominasi A berlaku — SLA lolos ⇒ tulis stok dulu. Nilai cert2-partisi-lain adalah **pasca-unbrick**: OC MCUPM, LK/TEE editan tanpa unlock, persistensi. Itu hadiah sesudah pintu terbuka, bukan kuncinya.

## Temuan baru vs lama
- Baru (sintesis, bukan bukti perangkat): argumen dominasi — setiap skenario jalur ini yang mensyaratkan tulis DA/SLA didominasi restore stok; setiap skenario tanpa tulis (assert yang sudah terjadi) bukan sumbangan cert2/LK. Maka jalur 9 tidak bisa menjadi *pintu masuk* unbrick dalam kondisi apa pun yang konsisten dengan bukti sekarang.
- Lama yang ditegaskan ulang: parser mismatch terbukti offline; penerimaan perangkat belum; LK editan = fakta unlock saja; force-BROM mekanis mungkin, strategis merugikan sebelum DA/auth BROM terbukti.

## Gerbang tersisa
1. Expdb unit matot belum dibaca: boot sampai assert img-auth atau berhenti di tempat lain?
2. `is_BR_cmd_disabled` + build/MMM preloader unit matot belum diukur.
3. Fallback slot BROM sesudah header slot aktif dinolkan: tak diketahui.
4. DA/auth sesudah 0x0003: tertutup untuk jalur gratis yang dikenal.
5. Penerimaan MCUPM/LK editan via cert2 di perangkat: belum uji donor identik + jalan pulang terbukti.

## Uji termurah (read-only, nol tulis)
Tahap 0 lewat DA stok yang sudah lolos: readback+hash expdb, preloader_a/b (record MMM type-8 + build), metadata slot aktif, mcupm/lk/tee/vbmeta kedua slot. Ini menutup gerbang 1–2 dan sekaligus bahan kandidat restore stok. Offline murni pendamping: petakan pemanggil `part_load` per image dari dump yang ada (menutup inferensi C tanpa perangkat).

## Risiko
- Mengeksekusi force-BROM (termasuk varian tanam-image-gagal) sebelum DA/auth BROM terbukti: menukar "preloader hidup + DA lolos + kandidat restore terbuka" menjadi "parkir BROM tanpa jalan pulang terbukti". Risiko terbesar jalur ini, dan tidak dibeli oleh keuntungan apa pun dari cert2/LK.
- Flash patch LK lokal (Orange/candidate) tanpa hash cocok + backup luar HP + jalan balik fastboot: bootloop yang sebenarnya bisa dihindari; kandidat VolDown belum selesai dibedah.
- Update firmware/preloader unit riset: bisa menutup celah parser yang menjadi nilai pasca-unbrick jalur ini.
