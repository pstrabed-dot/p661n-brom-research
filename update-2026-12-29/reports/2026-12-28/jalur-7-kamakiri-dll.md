# Jalur 7 — Kesiapan Kamakiri2/AIO bila BROM 0x0003 tercapai + verifikasi ulang Carbonara/Heapbait/Fenrir/Kaeru/Penumbra

Investigator jalur 7 dari 9, independen. 28 Des 2026. Offline/read-only; HP tidak disentuh, tidak flash, tidak hubungi siapa pun, hardware dikecualikan.
Bahan: `~/memory/topics/aio-hardbrick.md`, `~/dreams/alignment/topics/aio-brom-dani-detail.md`,
repo `~/workspace/p661n-brom-research/`, source exe `~/workspace/aio-brom-exe/src/`,
`~/workspace/goals/aio-p661n-brick-rescue-app/STATUS.md` + laporan DA 24 Des di hidden_files yang sama,
`~/workspace/your_files/LAPORAN-CARBONARA-P661N.md`, `~/workspace/rea-cases/penumbra/RE-PENUMBRA.md`,
log perangkat `~/workspace/user/files/aio-p661n-log-20261129-113356_0_nr3m.txt`.
Hash di bawah diverifikasi ulang sendiri 28 Des 2026 dengan sha256sum atas berkas lokal.

---

## (a) Kamakiri2/AIO bila BROM 0x0003 tercapai

### Vonis satu kalimat
**BROM tercapai ≠ unbrick. Itu pindah gerbang** — dari gerbang masuk-BROM ke tiga gerbang berikutnya
yang semuanya belum teruji di perangkat: (1) eksekusi Kamakiri2 di BROM P661N asli,
(2) penerimaan DA1 pasangan + DA2 ter-patch sampai registrasi perintah pasca-SLA,
(3) jalur tulis/flash yang **belum dibangun sama sekali** di AIO/exe saat ini.
Keyakinan: tinggi (berdasar source + log, bukan inferensi).

### Rantai lengkap sebagaimana dibangun (fakta source)
Sumber: `aio-brom-exe/src/main.c` (port mekanisme AIO v1.4.17 = v1.4.18), `dapatch.c`, `dasession.c`.
AIO Android: BROM Patch (Kamakiri2) dibangun v1.4.14, commit `9bc79e8` repo pstrabed-dot/aio-p661n-rescue,
offline suite 464 PASS (catatan `aio-brom-dani-detail.md`); baseline v1.4.18 versionCode 139,
sha256 `0bff36737d29f285e1f3cf34e747b16941869ed371b92a1c532d8d49b30c0aff` (terverifikasi ulang hari ini).

1. **Deteksi + gerbang tahap**: watcher mengutamakan WinUSB, fallback COM; PID 0x0003 = STAGE_BROM,
   PID 0x2000 = STAGE_PRELOADER (`connect_found`, main.c). `action_kamakiri` menolak sesi non-BROM
   dan HW code ≠ 0x0989. Dialog konfirmasi di kode sendiri berbunyi jalur ini
   "belum pernah dijalankan ke perangkat mana pun".
2. **Handshake BROM** `A0 0A 50 05` echo terbalik (`brom_handshake`, main.c:473), lalu read-only test
   (HW code, target config, SOC/ME ID).
3. **Primitif 0xDA + linecode**: butuh transfer kontrol USB mentah → wajib driver WinUSB, bukan VCOM/COM
   (main.c:736). GET_LINE_CODING, lalu `da_read/da_write` (cmd 0xDA) untuk akses memori BROM.
   Linecode T1 membaca `0xDFE0` (ptr_send) sebagai tes bug CDC hidup/mati; T2 menulis payload + tes SRAM.
4. **Kamakiri2 inti** (`kamakiri_run`, main.c:875): verifikasi pin payload 612 byte
   sha256 `921590545eadd986ebdb152e268afea672e0d0930c43a0b25c5743623569ef03` (terverifikasi ulang hari ini,
   `aio-brom-exe/src/mt6833_payload.bin`); baca ptr_send dari `0xDFE0` (+8); tulis payload ke SRAM
   `0x100A00` via 0xDA; arahkan ptr_send ke `0x100A00`; kirim handshake `A0 0A 50 05`,
   tuntut echo `5F F5 AF FA` lalu ACK `A1 A2 A3 A4`. Payload inilah yang dimaksud mematikan
   SBC/DAA/SLA di BROM (mekanisme publik Kamakiri2/linecode; entri MT6833 hw_code 0x0989 ada di
   tabel linecode Penumbra: `wdt=0x10007000, ptr_usbdl=0xDFE0, ptr_da=0xE4A0, cert_addr=0x100A00`
   — `rea-cases/penumbra/RE-PENUMBRA.md` §2).
5. **SEND_DA DA1 pasangan** `MT6833_2-PAIR-KAMAKIRI.bin` 771.152 byte
   sha256 `ca053daf6c8bf899c2cc25d6b2c83b936d04605fd60381e12faae30048c2b208` (terverifikasi ulang hari ini),
   region DA1 @0x00200000. DA1 ini hasil splice: hanya 32 byte slot hash @offset region 243.520 diganti
   SHA-256 DA2 ter-patch; DA1-spliced sha256 `2e6406aa…b25a`. Di luar Kamakiri2, DA1 ini pasti ditolak
   DAA (tanda tangannya tidak lagi sah) — STATUS.md seksi "PASANGAN DA TERPATCH KAMAKIRI (29 Nov 2026)".
6. **JUMP_DA 0x00200000 → sync 0xC0 → Stage 3a otomatis**: attach sesi DA XFlash/V5, sync, info storage.
7. **Stage 3b Upload DA2 pasangan**: DA2 no-sig 421.724 byte sha256 `c2d31685…f30c`, ter-patch di
   12 posisi: offset region `0x10A4C` `F0 B5 06 46` → `00 20 70 47` (paksa `sla_verify` @0x40010A4C
   kembali 0), offset `0x9394` & `0x48EBC` konstanta anti-rollback `0xC0020053` dinolkan
   (`dapatch.c:64-65`, pin diverifikasi `dapatch_pair_extract`). Marker 0x10A4C dicek sebelum BOOT_TO
   (`dasession.c:1416-1419`). DA1 menerima DA2 ini karena slot hash-nya sudah diikat ulang (langkah 5);
   hash DA1 atas DA2 mencakup seluruh 421.724 byte kode, patch 0x10A4C masuk rentang
   (laporan DA 24 Des `laporan-da1-hash-policy-challenge-24des2026.md` §1, keyakinan tinggi).
8. **Auth dummy DA2**: baca `SLA_ENABLED_STATUS` (devctrl 0x40016; di DA2 stok = 1); bila ≠0 kirim
   `SET_REMOTE_SEC_POLICY` (0x2000B) berisi 256 byte nol (`attempt_da2_sla_dummy_auth`, dasession.c:1140).
   Di DA2 ter-patch, blob itu masuk `sla_verify` yang sudah dipaksa kembali 0, sehingga handler
   memanggil `FUN_40011888` — registrasi 12 perintah major + ±30 devctrl pasca-auth
   (laporan DA 24 Des `laporan-da-peek-poke-24des2026.md` §2: pemanggil hidup satu-satunya memang
   cabang sukses sla_verify; cabang predikat lain konstanta mati).
9. **Baca PGPT** (UPLOAD/READ_DATA) → Stage 3b lolos → backup nvram/nvdata (baca) terbuka.
   **Di sinilah rantai AIO/exe berhenti.** `dasession.c:14` eksplisit: "TIDAK ada writeData/formatFlash
   yang diekspos (sumber juga tidak menyambungkannya ke tombol tab BROM)".

### Bagian teruji offline / HP sehat (fakta)
- **Offline**: konstruksi pasangan DA terverifikasi dua jalur independen 29 Nov 2026 — Python audit diff
  byte-per-byte (DA1' vs DA1 tepat 32 byte di slot; DA2' 10 byte berubah nilai) + harness Kotlin produksi
  `kamakiri-pair-test/TestMain.kt` 22/22 PASS (STATUS.md seksi pasangan Kamakiri). Pin hash payload/pasangan/
  DA stok (`MT6833_2.bin` sha256 `fd05df0a…d02`) cocok sampai hari ini (cek ulang saya).
- **HP sehat preloader 0x2000** (13 Des 2026, exe PC): handshake OK, HW 0x0989/MT6833, config 0x5
  (SBC+DAA aktif, SLA BROM nonaktif), SEND_DA klasik DA stok diterima checksum 0xBD76, JUMP_DA+0xC0,
  sesi DA nyambung, UFS 128 GB terbaca, Stage 3a PASSED — dua jalur COM3 dan WinUSB PID 0x2000
  (exe sha256 98f91f0a…, versi ringan 64da0722…; `aio-hardbrick.md`). Unit matot Dani pun mencapai
  titik yang sama di preloader 14 Des (Stage 3a PASSED, boot tetap mati).
- **Dinding DA2 stok terbukti di perangkat**: log 29 Nov 2026 HP sehat, Stage 3b upload DA2 + baca PGPT
  gagal berulang ("PGPT tidak terbaca lewat UPLOAD maupun READ_DATA") — konsisten SLA_ENABLED_STATUS=1
  dan dummy auth tidak diterima DA2 stok. Ini bukti perangkat bahwa tanpa patch 0x10A4C, DA2 tidak
  mendaftarkan perintah baca/tulis partisi.
- **Bukti transfer sebangsa (bukan P661N)**: tiga log independen REVVL 6 Pro 5G (MT6833, HW 0x989,
  config 0xe7 — lebih ketat dari P661N 0x05 karena SLA BROM menyala) mencatat payload 612B terkirim
  sukses ("Kamakiri - Done sending payload"); tahap DA generiknya bermasalah (hang / 0xc0070005).
  STATUS.md "VERIFIKASI LOG REVVL — CONFIG KETEMU (29 Nov 2026)". Inferensi wajar: tahap payload
  plausibel jalan di config P661N yang lebih longgar; tahap DA tetap milik uji donor.
  Kontra-contoh lemah: Realme 8 5G MT6833 config 0x5 gagal kamakiri2, tapi payload salah ukuran
  (1204B, bukan 612B kanonik), konteks preloader, USB tidak stabil — bukan bantahan (STATUS.md
  "LOG CONFIG 0x5 PUBLIK").

### Bagian belum teruji sama sekali (fakta ketiadaan bukti)
1. Eksekusi Kamakiri2 di BROM P661N mana pun — belum pernah ada log PID 0x0003, apalagi ACK A1 A2 A3 A4.
   Linecode T1/T2 juga belum pernah jalan di perangkat (gerbang kode mengunci ke sesi BROM).
2. Penerimaan DA1 pasangan oleh BROM sesudah defuse (apakah payload benar mematikan DAA di revisi
   BROM P661N ini, apakah SEND_DA lolos parameter + final status).
3. DA2 ter-patch benar-benar boot via BOOT_TO, dummy auth benar memicu registrasi FUN_40011888,
   PGPT terbaca (Stage 3b versi pasangan belum pernah lolos di perangkat mana pun).
4. Perintah tulis partisi pasca-registrasi: semantik, cek per-image, perilaku DA ARB/slot — belum
   diimplementasikan, belum diuji. Registrasi perintahnya sendiri baru terbukti dari bedah kode statis.
5. Hasil akhir unbrick: set image koheren, metadata slot, boot terverifikasi — di luar rantai ini.

### DA/auth sesudah Kamakiri2 masih mentok di mana?
Jawaban presisi: **secara desain, dinding SLA DA2 sudah dijawab oleh pasangan ter-patch** — bukan
dengan kunci privat (tidak ada; 46 modulus mtkclient tidak cocok modulus SLA DA2 offset file 0x4FF38,
tecno.auth bukan kunci SLA — audit 24 Des), melainkan dengan mengganti DA2 yang berjalan:
sla_verify dipaksa kembali 0 di 0x10A4C, DA1 diikat ulang hash-nya, dan DAA BROM dimatikan payload
agar DA1 splice diterima. Jadi mentoknya bukan lagi "SLA tidak bisa dijawab", melainkan
**seluruh jawaban itu belum pernah dieksekusi**: satu mata rantai gagal (payload tidak defuse,
DA1 ditolak, DA2 tidak boot, registrasi tidak terjadi) = kembali mentok, dan tidak ada jalur
cadangan auth gratis (auth server Transsion berbayar; EMSG replay seunit hanya bila pernah ada
sesi auth sah tertangkap — belum ada, laporan DA 24 Des §3).
Ditambah gerbang yang sering terlupa: **sesudah 3b pun AIO belum bisa menulis apa pun** (butir 9 di atas).
Unbrick butuh pembangunan jalur tulis + review + uji donor bertahap, bukan sekadar menekan Run.

### Uji termurah (bila suatu hari BROM tercapai / donor tersedia)
Satu sesi read-only berjenjang, berhenti di kegagalan pertama, nol tulis flash:
log PID 0x0003 + handshake → T1 baca 0xDFE0 → Kamakiri2 sampai ACK → SEND_DA pasangan → 3a →
3b baca PGPT saja. Tiap tahap adalah vonis terpisah. Risiko: hang di BROM (pulih power cycle,
tulisan hanya SRAM sesi), driver WinUSB harus terikat ke PID 0x0003; risiko naik kelas hanya
bila jalur tulis dibangun dan dijalankan tanpa backup readback penuh.

---

## (b) Verifikasi ulang jalur lama dari bukti lokal

Tidak ada bukti lokal baru yang menghidupkan satu pun vonis tutup di bawah. Semua tetap mati
untuk kondisi Dani (UBL off, preloader 0x2000 hidup, belum pernah BROM 0x0003).

### Carbonara (CVE-2023-32871) — MATI, keyakinan tinggi
Bukti penentu satu baris: handler `cmd_boot_to` DA1 2025 @0x0020233C membaca alamat host lalu
membuangnya dan memaksa tujuan `0x40000000` (instruksi ±0x00202370/0x0020237C); slot hash DA2
@0x0023B740 tidak bisa ditimpa, mismatch = 0xC0070004 + citra dinolkan
(`LAPORAN-CARBONARA-P661N.md` §3, bedah Ghidra DA1 region dari MT6833_2.bin offset file 14.812,
334.360 byte, sha256 region diawali df464021). DA1 Transsion Des 2023 (MT6833_1.bin) identik
strukturnya (§4). Celah jujur: DA1 pra-2023 tidak ada sampel — celah pengetahuan, bukan jalur hidup,
dan DA lama toh kena DA ARB. Pemetaan ke CVE-2023-32871 plausibel, bukan resmi; vonis bertumpu kode.
Tidak pernah dijalankan sebagai serangan ke HP sehat — disengaja, kode sudah penentu.

### Heapbait — MATI untuk P661N, keyakinan tinggi (bukti lokal tidak langsung)
Bukti penentu satu baris: Heapbait adalah overflow heap DA2 **V6/XML** (`fp_read_host_file` via
CMD SECURITY-SET-ALLINONE-SIGNATURE, ditambal ±Nov 2024), sedangkan DA P661N adalah **V5/XFlash**
— permukaan serangannya tidak ada (`p661n-brom-research/reports/02-cve-and-bug-sweep.md` baris 89;
V5-nya P661N terbukti lokal dari bedah DA di atas). Catatan jujur: bukti lokal soal Heapbait sendiri
bersumber dokumentasi Penumbra yang dibuka 21 Des, bukan bedah sampel V6 lokal; klaim TFM
"Heapbait & Pesto" untuk P661N adalah klaim vendor tanpa log/PID/mekanisme (report 02 baris 90).

### Fenrir — MATI untuk kondisi ini, keyakinan tinggi
Bukti penentu satu baris: Fenrir butuh seccfg **unlocked** + arsitektur `bl2_ext` + bisa flash lk
ter-patch via fastboot; Dani UBL off dan P661N tidak punya bl2_ext menurut catatan lokal
(report 02 baris 91; repo R0rt1z2/fenrir archived, P661N tidak di daftar perangkat).
Catatan jujur: ketiadaan bl2_ext di P661N bersumber catatan lokal, bukan bedah ulang saya hari ini.

### Kaeru — MATI sebagai jalan masuk/auth, keyakinan tinggi
Bukti penentu satu baris: Kaeru adalah payload ARMv7 yang disisipkan ke image LK dan hanya bekerja
bila LK ter-patch itu bisa diflash **dan dijalankan**; unit matot terkunci tidak bisa keduanya,
dan Kaeru bukan jalan masuk BROM maupun bypass auth DA (report 02 baris 92). Koreksi konteks
15 Des tetap berlaku: saat unlock, LK editan memang diterima di P661N (Orange State), jadi payload
sisipan Kaeru tidak diperlukan di kasus unlock — dan tidak menolong kasus terkunci.

### Penumbra — paket GUI MATI di dua gerbang; mesin linecode-nya bukan vonis mati
Bukti penentu satu baris: PenumbraGUI yang dibedah hanya membawa DA stok MT6833_2.bin **tanpa auth/
kolom auth**, DA lama kena DA ARB fuse, dan kunci privat SLA Transsion tidak ada di keyring lokal
Penumbra (isinya tepat 1 kunci "Motorola ODMs" — `RE-PENUMBRA.md` §4); di preloader ia connect dan
DA stok lolos di unit Dani tapi pasang image gagal (`aio-hardbrick.md`, `docs/da-auth-and-tools.md`).
Nuansa yang tidak boleh hilang: mesin Penumbra sendiri punya linecode dengan entri MT6833 0x0989
eksplisit (RE-PENUMBRA.md §2) — jadi bila BROM 0x0003 tercapai, Penumbra/mtkclient kelas itu adalah
implementasi alternatif rantai yang sama dengan Kamakiri2 AIO, bukan jalur terpisah yang hidup hari ini.
Gerbang 1 (masuk BROM) tetap dindingnya; gerbang 2 (DA/auth) tetap butuh DA ter-patch seperti pasangan AIO.

---

## Temuan baru vs lama
- Baru hari ini: hanya verifikasi ulang hash pin (payload 612B, pasangan Kamakiri, DA stok, APK v1.4.18)
  — semuanya cocok, nol penyimpangan. Tidak ada bukti baru yang mengubah vonis mana pun.
- Penajaman yang layak dicatat (sintesis dari source, bukan temuan lapangan): gerbang sesudah BROM
  bukan cuma "DA2 SLA" — desain pasangan sudah menjawab SLA di atas kertas; gerbang nyata berikutnya
  adalah eksekusi yang belum teruji **dan** ketiadaan jalur tulis di AIO/exe (dasession.c:14).
  Siapa pun yang mengira "BROM dapat = tinggal flash" akan mentok di Stage 3b baca-saja.
- Semua vonis (b) adalah vonis lama yang terkonfirmasi ulang, bukan vonis baru.

## Ringkasan gerbang berurutan
0x2000 → [masuk BROM 0x0003: BELUM ADA CARA TERBUKTI] → [Kamakiri2 defuse: dibangun, belum diuji] →
[DA1 pasangan + DA2 ter-patch + dummy auth → registrasi: dibangun, belum diuji] →
[PGPT/baca: dibangun, belum lolos di perangkat] → [tulis/flash: BELUM DIBANGUN] →
[set koheren + slot + boot terverifikasi: belum teruji].
