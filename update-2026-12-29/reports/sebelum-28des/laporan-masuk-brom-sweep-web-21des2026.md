# Laporan sweep web: cara masuk BROM murni PID 0x0003 di Itel P55 5G P661N MT6833

Tanggal sweep: 21 Des 2026 WIB.
Pertanyaan: adakah cara baru/terlewat yang **terbukti** memasukkan Itel P55 5G (P661N, MT6833) ke BROM murni `0E8D:0003`?

## Vonis

**Tidak ada cara baru yang terbukti.** Sampai 21 Des 2026 tidak ditemukan satu pun bukti publik yang sekaligus menunjukkan: model P661N eksplisit, enumerasi `0E8D:0003`, handshake BROM, lalu operasi/flash berhasil. Keyakinan **tinggi** untuk "tidak ada bukti publik terindeks" — bukan klaim mustahil secara hardware, dan bukan bukti tidak ada keberhasilan privat yang tidak dipublikasikan.

Konteks terkunci yang dipakai sebagai pembanding: combo Vol Up+Down di unit user/Dani menghasilkan preloader PID `0x2000`, bukan `0x0003`; crash preloader Transsion 2023+ gagal/ngestak; test point P661N belum publik, Borneo MAIN BITMAP berbayar belum terverifikasi label KCOL0; user menolak jalur hardware untuk kasus Dani, jadi test point hanya dicatat sebagai bukti/ketersediaan, bukan rekomendasi eksekusi. Unit Dani: UBL off, matot, mentok preloader `0x2000`.

Tiga jalur independen diperiksa: (1) GitHub Penumbra/mtkclient, (2) Hovatek/XDA/GSM-Forum/Martview, (3) klaim vendor Cheetah/TSM/UnlockTool/UMT/Infinity/MDMFixTool. Ketiganya bertemu di vonis yang sama.

## Jalur 1 — GitHub Penumbra / mtkclient (gratis)

### Penumbra
- Repo dibuat 2025-08-27, AGPL-3.0, README hanya mengklaim dukungan protokol V5 (XFlash) dan V6 (XML), unlock "on vulnerable devices", tanpa daftar model/chipset. MT6833 adalah V5, tapi tidak disebut eksplisit; P661N tidak disebut. https://github.com/shomykohai/penumbra
- Rilis v1.0.0–v2.0.0 menambahkan BROM setup EMI, Kamakiri2/linecode, HeapB8, perintah CLI `crash`, Carbonara, BROM SLA challenge, Remote Auth Signer. Semuanya **mengasumsikan device sudah di BROM** atau menyerang DA/preloader; tidak ada yang mengklaim memaksa masuk BROM di device yang USBDL-nya dikunci. https://github.com/shomykohai/penumbra/releases
- Kode `boot-pl` v2 eksplisit menolak jalan di luar BROM ("You can only run this command in Brom / Please reboot the device into Brom mode") — Penumbra memakai BROM, tidak menyediakan pintu masuknya. https://git.kaerulabs.com/shomy/penumbra/blame/commit/b8b515babec6229afc24f24730d45ce5fd5970a0/tui/src/cli/commands/device/bootpl.rs
- FAQ resmi mengakui dinding auth: "No signer available" = kebanyakan perlu paid auth; error BROM `0x7017` perlu Auth file; SLA `0x1D0D` = perlu online auth dari paid tools atau berharap exploit masa depan. https://penumbra.itssho.my/Penumbra/FAQ
- Issue terindeks terbaru 18 Des 2026 (#180) soal lisensi, bukan BROM P661N. https://github.com/shomykohai/penumbra/issues/180

### mtkclient
- README saat ini (repo dibuat ulang 2026-01-18): instruksi generik vol up/down + power untuk brom mode — persis combo yang di unit user/Dani menghasilkan preloader `0x2000`. Daftar chipset V6 bootrom-patched tidak memuat MT6833 (diperlakukan V5 lama); tidak ada klaim/test P661N. https://github.com/bkerler/mtkclient
- Rilis terakhir v2.1.4.1 (18 Mar 2026): fix Carbonara check V6, heapbait 64-bit, fix MT6771. Carbonara/heapbait adalah exploit DA1, bukan cara memaksa enumerasi `0x0003`. Tidak ada penyebutan MT6833/P661N/Transsion. https://github.com/bkerler/mtkclient/releases
- Perintah `mtk crash` ("Crash da in order to enter brom") ada sejak lama, tapi itu jalur yang sudah terkunci konteksnya gagal di Transsion 2023+. https://raw.githubusercontent.com/ChalesYu/mtkclient/main/README.md

## Jalur 2 — Forum Hovatek / XDA / GSM-Forum / Martview

Semua laporan publik yang menyebut P661N/P55 5G eksplisit adalah **kegagalan** masuk BROM, tanpa log PID `0x0003`:

- Hovatek 26 Jan–12 Feb 2024, P55 5G (P661) MT6833 eksplisit: Vol Down+Power/Vol Down hanya memunculkan "Preloader" di COM, SP Flash gagal `0xC0060003 STATUS_BROM_SEND_DA_FAIL`, crash preloader → "USB not recognized". Gratis, gagal. https://www.hovatek.com/forum/thread-46669.html
- Hovatek 7 Feb 2025, P661N eksplisit: Vol Up+Down → `STATUS_BROM_CMD_SEND_DA_FAIL (0xC0060003)`; auth bypass → "Disable SLA and DAA Error"; mtkclient `da seccfg unlock` → "Couldn't get device configuration"; crash preloader → USB not recognized. Gratis, semua gagal. https://www.hovatek.com/forum/thread-48005.html
- Hovatek 16–20 Feb 2025, P55 5G MT6833: satu-satunya klaim "crash successful" (MTK Utility). **Bukan bukti PID 0003**: log menunjukkan `BootMode: BootLoader [COM5]` sebelum dan sesudah crash, tanpa VID/PID, device disconnect-reconnect berulang, SP Flash tetap `0xC0060001`, partisi LK/boot/vbmeta sudah terhapus (keadaan beda dari Dani). Moderator 5 Mei 2025 menjawab "Use test point", tanpa lokasi/foto/log sukses. https://www.hovatek.com/forum/thread-48043.html
- XDA Sep 2024: pengguna P661N eksplisit menyatakan MTK Auth Bypass, SP Flash, MTK Bypass Utility, MTKClient semua tidak bisa memperbaiki; saran AMT berbayar di thread itu konteksnya Infinix X6711 MT6833, bukan log sukses P661N. https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/post-89728238
- XDA Feb 2025, X6711 MT6833 (saudara se-vendor/se-chipset): unit Transsion update setelah 2023 "BROM mode lock", stuck preloader, crash preloader ke BROM tidak bekerja, test point tidak ditemukan panduannya. Anekdot, konsisten konteks terkunci, bukan bukti P661N. https://xdaforums.com/t/bricked-infinix-note-30-5g-after-flashing-twrp-and-gsi-cant-install-mtk-drivers.4718286/
- Martview 11 Mar 2025, P661N MT6833 eksplisit tapi mode **META/SP_META** pada unit unlocked (orange), bukan BROM; flash stock diarahkan ke tool profesional berbayar. https://www.martview-forum.com/threads/tecno-p55-5g-p661n-imei-repair-successfully-done-by-android-utility-v168-00-6688.132280/
- Martview/Octoplus 20 Mar 2026: "Added Reset FRP — Itel P55 5G (P661N)", mode tidak disebut, tanpa log/PID, dongle berbayar. Support-list marketing, bukan bukti BROM. https://www.martview-forum.com/threads/octoplus-frp-tool-v-3-0-0-unlock-bootloader-xiaomi-17series-and-reset-frp-meizu-tcl.184872/
- Borneo 18 Okt 2026: ITEL P55 5G (P661N) MAIN BITMAP ditambahkan, akses berbayar; label KCOL0/foto titik/log BROM tidak terverifikasi dari halaman publik. Dicatat sebagai ketersediaan, bukan rekomendasi eksekusi. https://www.borneoschematics.in/daily-updates/borneo-schematics-daily-update-october-18-2026

Pembanding yang sering menyesatkan (bukan bukti P661N):
- Panduan generik Hovatek force BROM diuji di LG Stylo 6/X220PM, bukan Transsion MT6833. https://www.hovatek.com/blog/how-to-force-a-mediatek-device-into-brom-mode/
- Log MT6833 PID `0003` + handshake ada untuk Xiaomi Poco M3 Pro 5G (Hydra berbayar) — brand lain yang USBDL-nya tidak dikunci. https://forum.gsmhosting.com/vbb/f1065/xiaomi-poco-m3-pro-5g-m2103k19pg-frp-remove-hydra-tool-done-3415389/
- Log BROM `0003` MT6833 juga ada di Redmi Note 10 5G (2022) dan REVVL 6 Pro 5G (2023) — non-Transsion, firmware lama. https://xdaforums.com/t/solved-no-recovery-no-fastboot-is-there-a-way-back.4506697/ ; https://www.hovatek.com/forum/thread-45526.html
- Log Transsion PID `0003` ada untuk chipset lama MT6761 (Infinix Smart 6, 2023), bukan MT6833 keamanan 2023+. https://www.martview-forum.com/threads/infinix-smart-6-frp-reset-done.91703/

## Jalur 3 — Klaim vendor terbaru

Tidak satu pun menampilkan log P661N `0E8D:0003`, handshake BROM P661N, atau cara software memaksa preloader `0x2000` → BROM tanpa test point. Pola berulangnya: **MT6833 disebut di bagian Oplus (OPPO/Realme/OnePlus), sedangkan klaim Transsion-nya chipset lain** — menggabungkan dua bagian changelog itu adalah kesalahan baca.

### Cheetah Tool Pro V2026.12.18.107.0 (18 Des 2026, berbayar)
- Changelog resmi: "MediaTek — NEW AntiCrack Bypass Method", "BROM / PRELOADER MODE", brand TECNO/Infinix/itel/VILLAON. Bagian terpisah: OPPO/Realme/OnePlus MT6833 & MT6877 Full Support.
- P661N tidak disebut; MT6833 Transsion/itel tidak disebut (MT6833 hanya Oplus). AntiCrack ≠ BROM entry/auth bypass; klaim bisa dipakai di mode BROM/preloader bukan bukti bisa memindahkan unit dari preloader ke BROM. Tanpa log PID/model uji. Lisensi $27/3bln–$49/12bln, kredit $0,9; belum diketahui apakah operasi ini makan kredit tambahan.
- https://cheetah-tool.com/forum/thread/200/CHEETAH-TOOL-PRO-V202612181070-NEW-2026-UNISOC-EXPLOIT-EXPANDED-DEVICE-SUPPORT-961 ; https://cheetah-tool.com/buy_license ; penjelasan AntiCrack: https://isptestpoint.com/how-to-remove-anti-crack-metamode-on-transsion-mtk-spd-devices

### TSM Tool Pro 2026.12.17 — Transsion Preloader AUTH (17 Des 2026, berbayar/kredit)
- Yang ditambahkan hari itu: Dimensity 6100+/6300 **MT6835**. Versi 2026.12.14: Transsion Preloader AUTH hanya MT6768 + MT6789. **MT6833 tidak disebut** di kedua daftar; P661N tidak disebut. Mode awal preloader (jalur AUTH), bukan masuk BROM. Vendor sendiri memberi disclaimer tidak semua model/firmware terverifikasi.
- https://tsmtool.ru/en/updates/ ; https://www.mobilerdx.com/tsm-tool-pro/ ; konteks 14 Des: https://mobilforum.uz/threads/tsm-pro-edition-2026-12-14-major-update.9911/

### UnlockTool Preloader Auth V2/V3/V4 (berbayar)
- 2024.03.18.0: "TECNO/INFINIX Supported Preloader Auth V2, V3", CPU termasuk **MT6833**, security 2023/2024. https://www.clangsm.com.br/topic/154251-unlocktool-202403180-released-update/
- 2025.01.20.0: Preloader Auth V1–V4 mode preloader; contoh log `PRELOADER:0E8D:2000`, `Chip ver: mt6833`, perangkat **Infinix X6832** (FRP). Itu bukti log preloader AUTH di MT6833 Transsion lain — bukan BROM, bukan P661N. https://www.martview-forum.com/threads/unlocktool-2025-01-20-0-tecno-infinix-mtk-v6-add-new-chips.129875/
- Versi terbaru terindeks 2026.12.19.0 membahas OPPO/Realme MT6765/MT6768, bukan Transsion MT6833/P661N. Lisensi contoh $20/3bln. https://UnlockTool.me/pricing
- Vonis: jalur preloader AUTH berbayar MT6833 Transsion lain; plausibel relevan sebagai jalur servis lewat preloader, **bukan bukti P661N didukung, bukan cara masuk BROM**.

### UMT / UltimateMTK (dongle berbayar)
- v1.5, 7 Sep 2024: "Infinix/Itel/Tecno V4 (2024) Preloader Exploit" termasuk MT6833, model contoh X6711; P661N tidak ada di daftar terbaca. Vendor sendiri: "Force BROM may not work on new security, use Test Point instead", crash preloader "may not work on new security devices". Mode awal preloader. https://forum.gsmhosting.com/vbb/f970/07-09-24-umtv2-umtpro-ultimatemtk2-v1-5-infinix-2024-preloader-exploit-more-3334882-print/ ; mirror: https://www.martview-forum.com/threads/07-09-24-umtv2-umtpro-ultimatemtk2-v1-5-infinix-2024-preloader-exploit-and-more.118930/
- v3.2, 3 Mar 2026: "New BROM Exploit" MT6833 + MT6877, syarat **test point** + preloader valid, lepas TP segera setelah BROM terdeteksi; model uji OPPO A79 5G dan OPPO F27 Pro+ 5G. P661N/Transsion tidak disebut sebagai model uji; tanpa log PID P661N. Ini klaim BROM exploit MT6833 paling eksplisit, tapi bergantung hardware dan contohnya OPPO — bertabrakan dengan penolakan jalur hardware user. https://telegram.me/s/umtdongle ; https://gsmmeta.com/news/umt-mtk-v32-released-03-03-2026-download-link ; https://www.martview-forum.com/threads/03-03-26-umtv2-umtpro-ultimatemtk-v3-2-new-brom-exploit-for-mt6877-and-mt6833.179788/

### Infinity Box / CM2MT2 (dongle/digital berbayar)
- CM2MT2 v3.22 bertanggal 13 Des 2026. Klaim relevan lama: FireFly DA mode preloader termasuk MT6833, perangkat secure harus vendor DA sesuai (paket berisi DA Tecno/Infinix). Update v2.84 menyebut connection methods untuk Infinix/Tecno/itel terbaru.
- Tidak ditemukan penyebutan P661N, exploit baru MT6833 Transsion Des 2026, atau log BROM `0x0003`/sukses P661N. Jalur vendor DA lewat preloader, bukan bukti masuk BROM.
- https://infinity-Box.biz/?r=42 ; https://forum.infinity-box.com/viewtopic.php?t=26&start=435&sid=b2d2b5c32232107aa08c9c155ff301f5&view=print ; https://t.me/s/InfinityBox?before=640

### MDMFixTool (berbayar) — dua klaim yang sering dicampur
- 10–11 Des 2026: Preloader Mode OPPO/Realme/OnePlus termasuk **MT6833** — bukan Transsion. https://www.facebook.com/groups/799507236218166/permalink/1157498517085701/
- 13–14 Des 2026: "Preloader Exploit Transsion Tecno Infinix Itel" hanya **MT6789** new security; model itel yang disebut RS4 S666LN, VistaTab 30 Pro/30GT. P661N/MT6833 Transsion tidak disebut. Mode preloader, tanpa log PID. https://t.me/s/unlocktruenews
- Vonis: tidak relevan langsung untuk P661N MT6833.

### Phoenix Service Tool (klaim channel, tanggal tidak jelas)
- Satu-satunya klaim yang menyebut Itel P55 5G (P661N) eksplisit bersama "Preloader / Brom mode" Authorization, diklaim gratis tanpa kredit. Tanpa log, tanpa PID, tidak jelas mode awalnya preloader atau BROM, dan klaim gratisnya bertentangan dengan bukti harga/auth Phoenix yang sudah diketahui. Marketing, bukan terbukti. https://t.me/s/PhoenixServiceToolUpdates?before=2007

## Kandidat terkuat (dan batasnya)

1. **Untuk masuk BROM murni secara software: tidak ada kandidat terbukti.** Klaim BROM exploit MT6833 paling eksplisit adalah UMT v3.2, tapi syaratnya test point + model uji OPPO — gugur untuk kasus Dani (hardware ditolak, P661N belum terverifikasi).
2. **Untuk menghidupkan unit lewat preloader (bukan BROM):** UnlockTool Preloader Auth V2–V4 adalah klaim terkuat yang menyentuh MT6833 Transsion, dengan contoh log `0E8D:2000` di Infinix X6832. Batasnya: P661N/itel tidak disebut, berbayar, belum ada log sukses P661N matot UBL off.
3. **Klaim terbaru (Des 2026) tidak mengubah vonis:** Cheetah AntiCrack brand-level (MT6833 hanya Oplus), TSM menambah MT6835 (MT6833 belum), MDMFixTool Transsion hanya MT6789. Perkembangan AUTH Transsion nyata untuk MT6768/MT6789/MT6835, tapi MT6833 P661N belum ikut.

## Yang masih belum tercek

- Isi berbayar Borneo MAIN BITMAP P661N — apakah benar ada label KCOL0/test point BROM (dicatat saja, bukan untuk dieksekusi di kasus Dani).
- Menu internal sesudah login/aktivasi tiap tool vendor (Cheetah/TSM/UnlockTool/UMT/Infinity/MDMFixTool/Phoenix) dan log privat Telegram/Facebook teknisi; biaya kredit per operasi Cheetah/TSM untuk Transsion.
- Pencarian issue/discussion di dalam GitHub Penumbra & mtkclient secara exhaustive (sweep ini memakai indeks web + halaman repo/rilis; issue mtkclient lama #1224 era sebelum repo dibuat ulang Jan 2026 tidak bisa dibuka lagi). Isi chip database Penumbra untuk HW code MT6833 `0x989` dan apakah perintah `crash` Penumbra v1.1.0+ beda mekanisme dari mtkclient belum dibaca diff-nya. Tanggal persis rilis Penumbra v1.1.0/v2.0.0 tidak terindeks.
- Lampiran log/foto thread Hovatek yang tidak terbaca teksnya; thread GSM-Forum/Martview login-walled/tidak terindeks; grup Telegram/Discord Penumbra dan komunitas Transsion tertutup; forum non-Inggris.
- Apakah unit P661N firmware sangat awal/pre-v612 berperilaku beda — bukti publik tidak memisahkan versi firmware cukup untuk menyimpulkan itu.
- Uji langsung pada P661N: tanpa log model + PID + hasil operasi, semua klaim vendor di atas tetap level changelog/marketing.

## Kesimpulan untuk kasus Dani

Vonis terkunci tidak berubah. Penumbra/mtkclient gratis dan aktif dikembangkan, tapi yang ditambahkan adalah penanganan **sesudah** masuk BROM/DA (BROM SLA, auth, Carbonara/heapbait), bukan pintu masuk BROM untuk Transsion MT6833 yang USBDL-nya dikunci preloader. Vendor berbayar pun, pada klaim terbarunya, menyerang lewat **preloader AUTH/exploit** atau **test point**, bukan memaksa BROM secara software — dan belum satu pun membuktikan P661N. Tanpa test point (ditolak user) atau auth/server berbayar lewat preloader, tidak ada bukti publik `PID 0x0003` di P661N sampai 21 Des 2026.
