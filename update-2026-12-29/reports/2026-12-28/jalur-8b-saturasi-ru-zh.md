# Jalur 8B — Saturasi web RU + ZH + forum GSM: free unbrick / BROM P661N

Tanggal akses semua URL: **28 Des 2026**. Read-only, tanpa login, tanpa bypass paywall/lisensi, tanpa beli kredit, tanpa hubungi orang. Klaim vendor = label **KLAIM VENDOR**, bukan fakta terverifikasi. Bukan klaim literal 100% internet; cakupan terukur di bawah.

Konteks acuan: Itel P55 5G P661N, MT6833 (Dimensity 6080), Transsion, matot, UBL off, preloader PID 0x2000. Hardware/test point hanya dicatat, dikecualikan untuk unit acuan.

## Vonis ringkas

**Tidak ditemukan di cakupan RU/ZH/GSM-forum ini: log sukses asli free unbrick P661N matot UBL-off dari preloader 0x2000, file DA/auth publik yang terbukti jalan untuk P661N patch baru, maupun test point P661N terdokumentasi.** Yang ada konsisten: (1) firmware stok publik/premium melimpah tapi flash-nya butuh auth; (2) jalur yang diklaim jalan = tool berbayar/server-auth (AMT, TFM, TSM, UnlockTool, Pandora/Z3X, CM2/Infinity) atau klaim "free sementara" Phoenix/TFM yang tetap server-auth; (3) bypass gratis lama (ROM2Box/MTK Bypass Utility/mtkclient) dinyatakan di forum sendiri tidak jalan di patch 2024+ / tidak ada DA Dimensity 6080.
Keyakinan vonis dalam cakupan ini: **tinggi (±85%)** — bukan bukti mustahil global, hanya saturasi query di bawah tidak menghasilkan counterexample.

## Temuan per tema

### 1. Rusia / 4PDA — hampir kosong untuk unbrick
- Fakta: `site:4pda.to itel P55 5G` = 0 hasil. Query longgar menemukan thread diskusi umum "Itel P55 - Обсуждение" (Обсуждение = diskusi) isi obrolan pemakaian (agregasi, UFS, FaceID), bukan прошивка (firmware)/раскирпичить (unbrick)/восстановление (pemulihan). https://4pda.to/forum/index.php?showtopic=1083563&st=60
- Fakta: `"P661N" прошивка` tidak menghasilkan situs RU; hasilnya firmware-drive/romprovider berbahasa Inggris (lihat §4).
- Situs servis RU (contoh barnaul.teh-profi.net) hanya daftar harga "Обновление ПО (прошивка)" = update software, "Восстановление поврежденного Bootloader" = pemulihan bootloader rusak — jasa offline berbayar, tanpa metode/log. https://barnaul.teh-profi.net/remont_telefonov/itel/p55.htm
- Inferensi (keyakinan sedang-tinggi): P55 5G bukan model arus utama RU; komunitas RU tidak punya thread unbrick P661N yang terindeks publik.

### 2. China / ZH — generik MTK, nol spesifik P661N/Transsion-auth
- Fakta: query `P661N 救砖` (救砖 = selamatkan dari brick), `itel P55 5G 线刷` (线刷 = flash via kabel), `"P661N" 刷机包 固件 下载` (paket flash/firmware/unduh) → tidak ada halaman ZH spesifik P661N; hasil kembali ke romprovider/filefirmware/HalabTech (EN) + spek.
- Fakta: `传音 SLA 授权 MT6833 线刷 救砖` (传音 = Transsion, 授权 = otorisasi) dan `itel 传音 售后 线刷工具 SWD 授权账号` (售后 = purna jual, 授权账号 = akun otorisasi) → hasil ZH yang relevan hanya profil korporat Transsion (Sina/ZJOL/CNInfo), bukan tool/log. Artinya ekosistem servis Transsion di sumber ZH publik tidak membuka jalur auth.
- Artikel CSDN generik SP Flash Tool: 救砖核心原理 (prinsip inti penyelamatan brick), DA harus cocok platform termasuk MT6833, DA salah = gagal; artikel lain mengklaim "免授权救砖" (penyelamatan tanpa otorisasi) untuk daftar chip lama (MT6765/6771/6853… **MT6833 tidak di daftar judul**) dan paket unduhan di balik ekosistem CSDN. Ini klaim generik, bukan log P661N. https://blog.csdn.net/weixin_32390647/article/details/172425122 ; https://blog.csdn.net/weixin_29181861/article/details/169836477 ; https://blog.csdn.net/weixin_31960565/article/details/171686437
- Catatan CSDN lain: DA bawaan SPFT di MT6833 sering "SECURE BOOT ERROR", saran pakai DA dari firmware ori — konsisten dengan tembok DAA/SLA, bukan bypass. (Klaim artikel, keyakinan rendah-sedang, tanpa log P661N.)

### 3. Forum GSM / Hovatek / XDA — bukti negatif paling kuat
- Hovatek thread "Flashing stock rom in to ITEL P55 5G" (8 halaman; dibuka via Moli, hal.5): tutorial salin-tempel romprovider "disable SLA Authentication … (if not disabled You may face BROM error)", "load DA and Auth file", plus "Contact Me for Auth, unbrick…" (jasa). Balasan forum: **"Old stuffs / Don't work on 2024 security patch and above"** soal ROM2Box bypass SLA/DAA; pertanyaan v612/preloader & downgrade V446 dari V124 dijawab tidak bisa (blank). Tidak ada log sukses free. https://www.hovatek.com/forum/post-251387.html
- XDA (Infinix Note 30 5G MT6833 + penanya P661N sama persis): "most free tools do not provide my model's DA auth file. I only know that it is available in AMT and unlocking tools", error `STATUS_BROM_CMD_SEND_DA_FAIL (0XC0060003)`, "Dimensity 6080 doesn't have a DA file" (rujuk mtkclient issue 1224), P661N Red State: MTK Auth Bypass/SPFT/MTK Bypass Utility/MTKClient "All of them can't fix"; yang berhasil = AMT berbayar ("rent tool … under $5"). https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/post-89728246
- GSM-Hosting: `site:forum.gsmhosting.com itel P661N` = 0 hasil. Yang ada: pengumuman seksi baru Tecno/Infinix/itel 25 Des 2026 (firmware/hard reset/test points dipindah) dan rilis TFM 2.3.0: **KLAIM VENDOR** "Tecno | Infinix | Itel Auth Service Fully Free Now Until Next Notice", "Updated SLA challenge URL for Transsion devices", "Fixed Meta SLA MD5 verification" — membuktikan auth-nya server-side (SLA challenge URL), bukan file publik. https://forum.gsmhosting.com/vbb/f62/new-section-tecno-infinix-itel-phones-3459351/ ; https://forum.gsmhosting.com/vbb/f1119/tfm-multi-tool-release-2-3-0-added-oppo-realme-oneplus-tecno-infinix-itel-latest-sec-3428807/
- PinoyTechnician (premium, log terlihat di snippet/Moli sebagian): P661N FRP done via UnlockTool mode META, log asli `[META] ERASE FRP … COM70 [PRELOADER:0E8D:2000] … Chip ver : mt6833 … P661N-H334IJKLN-T-GL-250514V641`, catatan MTK tab error semua versi, jalan lewat tab Infinix META. Ini log sukses asli tapi **FRP di unit hidup via tool berbayar**, bukan unbrick matot/free. https://pinoytechnician.com/threads/itel-p661n-p55-5g-password-frp-done-sa-ut-tool.240699/

### 4. Firmware RU/CN/global — file ada, auth tidak ikut
- Daftar versi publik terindeks: V446_230911, V612_250106, V614, V641_250514, V660_250723, GL_V124_240911 (5,24 GB) dll. Romprovider sendiri menulis jalur resmi = "With Official Service Account: Transsion Flash Tool … preloader/brom", UBL = fastboot, selain itu "third party tool". https://romprovider.com/firmware/itel/P55/ ; https://romprovider.com/itel-power-55-p661n-firmware-flash-file-stock-rom/ ; https://firmwaredrive.com/folders/26106
- Premium/paywall: mobifirmware semua versi "==PREMIUM==", firmwarenext ₹60/6 credits + login, HalabTech download di balik support server, repairmymobile "All files are in premium section". Celah dicatat, tidak ditembus. https://mobifirmware.com/download-itel-p661n-firmware-stock-rom-flash-file/ ; https://www.firmwarenext.in/file/itel-p55-5g-p661n-h334ijkln-t-gl-250723v660-001 ; https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Scatter info publik (serviceemmc): PLATFORM MT6833, PROJECT p661n_h334, UFS, `preloader_p661n_h334.bin`, patch 2024-09-05 — data scatter, bukan DA/auth. https://www.serviceemmc.com/2025/01/itel-p55-5g-file-scatter-tutorial-flash.html

### 5. Status auth Transsion di tool RU/CN-origin & GSM
- **Pandora/Z3X** (tim asal RU): KLAIM VENDOR changelog 10.5.16 (22 Des 2026) hanya "new MT6768 preloader bypass for Transsion" — **bukan MT6833/P661N**; tool berbayar lisensi/online. Daftar SoC generik menyebut MT6833 tapi tanpa log P661N. https://www.mobilerdx.com/z3x-pandora-pro-tool/ ; https://www.code-gsm.com/home/page?id=26&article=64
- **CM2/Infinity** ("Chinese Miracle 2"): dongle+renewal, modul MTK, KLAIM authenticated DA untuk DAA/SLA; tidak ada entri/log P661N spesifik ditemukan. https://www.code-gsm.com/home/page?id=26&article=30 ; perbandingan Pandora vs CM2: nilai tool = "maintained auth coverage", SLA memblokir metode free lama. https://gsm6.com/pandora-vs-cm2-transsion.txt
- **AMT/TFM/TSM**: agregator ToolMatch (dibuka Moli) mendaftar P661N "P55 5g - Auth": AMT FRP/Reset/Flash, TFM sama, TSM FRP/Reset BROM — semuanya kredit/aktivasi. Nama modelnya sendiri pakai label "- Auth". https://techsaft.tech/m/itel/p55-5g-auth ; HalabTech: "ITEL P55 5G – AUTH … Get Instant Activation". https://news.halabtech.com/itel-p55-5g-auth-p661n-en-2026-02/
- **Phoenix Service Tool**: KLAIM VENDOR V7.0.5/V8.1.0 "Authorization Services FREE … Infinix, Tecno, Itel … Itel P55 5G (P661N) … Preloader/Brom … no credits/license until further notice", kontak Telegram untuk model/DA error. Ini satu-satunya klaim "free" spesifik P661N — tapi tetap **server-auth vendor** (bukan DA publik/offline), tanpa log sukses P661N matot yang bisa diverifikasi di cakupan ini, dan riwayat konteks proyek: Phoenix terbukti berbayar kredit untuk kasus acuan. Label: klaim belum terbukti, jangan jadikan vonis free. https://t.me/s/PhoenixServiceToolUpdates/1991
- **TSM Pro** KLAIM 17 Des 2026: "TRANSSION Preloader AUTH — Auto Detection [2026 Patches]" + MT6835 baru; bukan bukti P661N. **UMT**: KLAIM Disable Auth SLA/DAA + Crash Preloader, daftar SoC termasuk MT6833 generik. **Transsion SWD**: tool resmi, versi baru butuh akun servis resmi. Semua berbayar/server.
- Bypass gratis lama: MTK Bypass Utility daftar SoC termasuk mt6833 (generik, era exploit lama) — dibantah konteks P661N oleh Hovatek (patch 2024+) & XDA di atas. https://www.getdroidtips.com/unbrick-mediatek-phone-without-auth-file/

### 6. Test point P661N
- Tidak ditemukan dokumentasi test point/ISP P661N. KunTool eksplisit: "No hardware test point documented for this model". Query ISP/pinout hanya menghasilkan spek. Dicatat saja; hardware dikecualikan untuk unit acuan. https://kuntool.info/model/sync-official-itel-p661n

## Log cakupan & saturasi

Query pencarian web: **19** dalam 4 putaran (RU 6, ZH 5, EN/GSM 8; beberapa campuran).
Putaran 1 (5): RU прошивка/раскирпичить/восстановление+4PDA; EN unbrick BROM GSM Forum; ZH 救砖/线刷/授权; EN MT6833 SLA bypass DA; "P661N" test point.
Putaran 2 (5): site:4pda.to (0 hasil); RU прошивка скачать SLA; site:forum.gsmhosting.com P661N (0 hasil); ZH 传音 SLA; ZH "P661N" 刷机包.
Putaran 3 (5): RU CM2 авторизация; "itel P55" 4pda/прошивка (ketemu thread diskusi); Pandora/Z3X P661N; ZH MT6833 免授权 DA; "P661N" DA auth free.
Putaran 4 (4): gsmforum.ru/mobile-files Transsion SLA; "P661N" прошивка; ZH 售后 SWD 授权账号; test point ISP pinout.
**Titik jenuh: putaran 4** — hasil hanya mengulang romprovider/firmware-drive/spek/tool-berbayar yang sama, nol sumber primer baru, nol log/DA/test-point baru. Dua query site: kunci (4PDA, GSM-Hosting) kosong untuk P661N sejak putaran 2.

### Moli (jalur utama buka halaman publik, 9 percobaan)
Berhasil via `~/tools/bin/moli fetch --dump markdown`: hovatek.com (isi thread terbaca), romprovider.com, techsaft.tech, pinoytechnician.com (sebagian; premium), kuntool.info (sebagian/JS, snippet pencarian melengkapi).
Gagal di Moli → dialihkan ke snippet hasil pencarian saja (tanpa login/Chromium, sesuai batas subagent & read-only): 4pda.to (SSL UNEXPECTED_EOF), forum.gsmhosting.com (Cloudflare security verification), blog.csdn.net (markdown kosong), gsm6.com (timeout stylesheet; versi .txt terindeks pencarian dipakai).
Tidak ada situs yang dibuka via browser cloud Chromium dalam tugas ini.

### Celah login/paywall (dicatat, tidak ditembus)
PinoyTechnician premium thread; mobifirmware/firmwarenext/HalabTech/RepairMyMobile firmware premium+login; CSDN unduhan paket; GSM-Hosting di balik Cloudflare (isi via indeks pencarian); tool vendor (AMT/TFM/TSM/Pandora/CM2/UnlockTool/Phoenix) butuh lisensi/kredit/server-auth; 4PDA gagal teknis di Moli (bukan paywall terbukti).

## Fakta vs inferensi
Fakta: kekosongan 4PDA/GSM-Hosting untuk P661N, isi Hovatek/XDA, daftar tool "- Auth", changelog Pandora MT6768, log META UnlockTool, label premium firmware.
Inferensi: pasar RU/CN tidak memelihara jalur free P661N karena modelnya pasar emerging-market di luar RU/CN-domestik dan auth Transsion server-side; klaim free Phoenix/TFM adalah promosi server-auth temporer, bukan bypass publik.
