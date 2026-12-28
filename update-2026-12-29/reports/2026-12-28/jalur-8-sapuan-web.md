# Jalur 8 — Sapuan web terbaru Des 2026: free unbrick P661N matot UBL off preloader 0x2000

Tanggal akses semua URL: **28 Des 2026** (WIB). Read-only, tanpa login, tanpa hubungi siapa pun, tanpa beli kredit.
Jawaban soal "100% internet": **tidak, dan tidak pernah bisa diklaim 100%** — yang bisa adalah sapuan semaksimal mungkin + log cakupan eksplisit di bawah. Klaim vendor = klaim; daftar dukungan ≠ log sukses.

## Vonis

**Tidak ada temuan baru yang mengubah vonis 21 Des 2026.** Tidak ditemukan log sukses asli P661N matot UBL-off gratis (model eksplisit + mode/PID + operasi tulis/flash berhasil sampai boot) di sumber publik terindeks yang dijangkau. Perkembangan Des 2026 nyata tapi **melewati MT6833/P661N**: UnlockTool/TSM menambah Preloader Auth Transsion MT6835 (22/17 Des), MT6765 (22/27 Des), MT6768 (27 Des) — bukan MT6833. Phoenix klaim Transsion Auth online 5 kredit (berbayar, harga berubah-ubah 2/5/10 di posting berbeda). AMT resmi hari ini: Infinix/Tecno/Itel Mediatek Auth **Offline**. TFM 4.3.0 (21–22 Des) tambah chipset Dimensity lain, daftar lama MT6833/P661N tetap klaim tanpa log matot. Penumbra v2.0.0 / mtkclient v2.1.4.1 tidak ada rilis baru Des 2026 yang membuka pintu BROM/auth P661N.
Keyakinan: **tinggi** untuk "tidak ada bukti publik terindeks yang terjangkau sapuan ini"; **bukan** bukti mustahil / tidak ada keberhasilan privat.

## Temuan per topik

### 1. UnlockTool Preloader Auth V2–V4, MT6833 Transsion, log P661N?
- Fakta lama (sama 21 Des): 2024.03.18.0 "TECNO/INFINIX Supported Preloader Auth V2, V3 — MT6765, MT6761, MT6833 New Security 2023, 2024", model Infinix/Tecno saja, **itel/P661N tidak disebut**. https://www.tembelpanci.com/2024/03/unlock-tool-v202403180-update-released.html
- Log MT6833 Transsion asli yang ada: Infinix X6832, `PRELOADER:0E8D:2000` → META FRP, UnlockTool 2025.01.20.0. Bukan P661N, bukan flash matot. https://www.martview-forum.com/threads/unlocktool-2025-01-20-0-tecno-infinix-mtk-v6-add-new-chips.129875/
- **Log P661N asli baru ketemu sapuan ini (bukan matot):** PinoyTechnician 11 Agu 2025, UnlockTool 2025.08.08.0, itel P661N build V641 patch 2025-05-05. Penulis: model tidak ada di daftar, tab MTK V1/V2/V3/V4 **puro error**; yang jalan tab Infinix **META Erase FRP**: `PRELOADER:0E8D:2000` → `META:0E8D:20XX/2007`, "Device bootloader must be locked!", lalu ADB FRP OK. Unit hidup (recovery/ADB jalan), bukan matot, bukan Preloader Auth flash. Ini justru bukti negatif: Preloader Auth V1–V4 error di P661N unit itu. https://pinoytechnician.com/threads/itel-p661n-p55-5g-password-frp-done-sa-ut-tool.240699/
- Baru Des 2026: **2026.12.22.0** TECNO/INFINIX Preloader Auth **MT6835** saja (11 model, no test point, FRP/reset/readback/write dump), OPPO MT6991. MT6833/P661N tidak disebut. https://repairmymobile.co.in/unlocktool-2026-12-22-0-update/ ; https://t.me/s/heartunlocks_news
- **2026.12.27.0** (terbaru, sesudah laporan 21 Des): Samsung Exynos 850 + TECNO/Infinix **MT6765 & MT6768** patch 2026. MT6833/P661N tidak disebut. https://www.mobilediagram.com/2026/12/unlocktool-2026-12-27-0.html
- Inferensi: jalur Preloader Auth UnlockTool untuk MT6833 berhenti di klaim 2024 model Infinix/Tecno; gelombang Des 2026 menggarap chipset tetangga, belum/tidak menyentuh P661N. Keyakinan tinggi soal isi changelog publik; isi menu sesudah login/aktivasi tidak tercek (celah).

### 2. TFM Tool Pesto/Heapbait klaim P661N
- TFM Pro **v4.3.0** rilis 21–22 Des 2026: tambah 19 model Dimensity MT6858/MT6899/MT6989 (Infinix/Tecno/Realme/Oppo/OnePlus, **itel tidak di gelombang ini**), promosi "Heapbait & Pesto". https://tfmtool.com/downloads ; https://www.facebook.com/tfmtool/posts/pfbid02yU82WRnhXkLrxiNNJmaZyQoV8EEmow1R5a7s6MbBiYe1mQtvy9RwhFWR5LpYM6uCl ; https://t.me/s/heartunlocks_news
- Daftar lama v4.0.0 (8 Des): 342 model, MT6833 termasuk, Itel 5 model, prosedur "Authorization: No Authentication, Exploit Heapbait/Pesto, Force Detect Preloader". Tetap **klaim daftar**, tanpa log P661N matot; P661N eksplisit di daftar MT6833 (catatan lokal 18 Des) tidak disertai bukti uji. https://forum.gsmhosting.com/vbb/f1119/tfm-tool-pro-added-4-0-0-mtk-v5-v6-xiaomi-infinix-tecno-oppo-realme-many-models-free-3458123/ ; https://www.mobilerdx.com/tfm-tool-pro-latest-version/
- Agregator dukungan (bukan log): P661N "Auth" — AMT/TFM FRP·Reset·Flash, TSM FRP·Reset; sumbernya daftar tool sendiri. https://techsaft.tech/m/itel/p55-5g-auth ; https://softtechnologytools.com/tool-check/itel/p55-5g/
- Komentar publik v4.3.0: keluhan anticrack server offline, laporan gagal model lain — anekdot, bukan P661N. Keyakinan: klaim TFM belum naik kelas jadi bukti.

### 3. Phoenix / AMT status auth Transsion sekarang
- **AMT resmi, dicek langsung 28 Des 2026 via Moli + fetch teks (hasil sama):** `Infinix / Tecno / Itel Mediatek Auth | Offline`, Spreadtrum Auth Offline, Transsion Anti Crack Fix Auth Offline. Versi tool v1.3.6.7. Jadi jangan beli kredit AMT untuk auth Transsion saat ini. https://androidmultitool.com/
  - Kontras: halaman reseller lama menulis Online (stale, 46 hari) https://gsmguru.in/shop/android-multi-tool-amt-tool/ dan posting FB 25 Des 2026 log AMT "Server Offline" saat Fix Anti Crack Tecno. https://www.facebook.com/groups/1875501970475479/permalink/1934089677950041/
- **Phoenix (klaim channel resmi, bukan verifikasi independen):** posting terbaru terjangkau: V8.7.0, "Transsion Auth ✅ Price: 5 Credits", "Tecno | Infinix | Itel Online, Auth Flashing – ON", diselingi maintenance/server back online. https://t.me/s/PhoenixServiceToolUpdates?before=2137
  - Harga tidak stabil antarposting: 2 kredit (posting lain), 10 kredit (posting lain), 5 kredit (terbaru terjangkau + panduan reseller 17 Des 2026 "Transsion MTK Auth 5"). https://t.me/s/PhoenixServiceToolUpdates?before=2053 ; https://t.me/s/PhoenixServiceToolUpdates?before=2081 ; https://www.backlightpro.com/en/guides/phoenix-credit-guide
  - Fakta vs klaim: online+5 kredit = klaim vendor hari ini; tidak ada log P661N, tidak ada bukti operasi berhasil di P661N matot, dan kredit tetap berbayar (di luar "free"). Status bisa berubah sewaktu-waktu (channel sendiri: "can go offline at any time").

### 4. Penumbra / mtkclient update terbaru
- Penumbra rilis teratas tetap **v2.0.0** (BROM SLA, scatter flash, Remote Auth Signer, HeapB8) — semua sesudah masuk BROM/DA, tidak ada pintu masuk BROM P661N / bypass SLA Transsion gratis. Tidak ada rilis Des 2026 lebih baru di halaman releases saat dicek. https://github.com/shomykohai/penumbra/releases
- mtkclient rilis teratas tetap jalur **v2.1.4/2.1.4.1** (Carbonara check V6, heapbait 64-bit, MT6771) — exploit DA, bukan auth P661N. https://github.com/bkerler/mtkclient/releases
- XDA 9 Des 2026 (OnePlus MT6877, bukan P661N) mengonfirmasi pola umum: DAA menolak DA generik, mtkclient/Penumbra hanya jalan dengan DA vendor yang sah. https://xdaforums.com/t/how-to-reflash-from-preloader.4812101/#post-90852781

### 5. Log sukses asli P661N matot UBL-off gratis — hasil nihil, yang ketemu:
- Hovatek/XDA: tetap kegagalan lama (21 Des) + thread firmware; Hovatek Feb 2026: ROM2Box/auth bypass "Don't work on 2024 security patch and above". https://www.hovatek.com/forum/post-251387.html ; https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/post-89728238
- Facebook publik: (a) klaim remote service "ITEL P55 5G bootloop/bricked unbricked via auth flash" 11 Mei 2026 — foto logo/home, **tanpa log, tanpa PID, auth = berbayar**, bukan gratis, kondisi awal tidak terbukti matot UBL-off preloader-only. https://www.facebook.com/groups/1442778705795443/permalink/35872944762352064/ (b) jasa Indonesia "Done Device ITEL P55 5G" Jan 2026, log AUP fastboot FAILED super lalu foto hidup — metode tidak terbukti, bukan log gratis. https://www.facebook.com/groups/rootcustomrom/permalink/2383633928755006/ (c) TSM META FRP P661N Agu 2026 (unit hidup, META, berbayar). https://www.facebook.com/groups/230987493378548/permalink/932551916555432/
- YouTube: pencarian tidak memunculkan video log P661N matot gratis yang bisa diverifikasi (hasil didominasi halaman firmware generik). Telegram publik: channel vendor (Phoenix/HeartUnlocks/maz_gadget) isinya changelog/klaim, tanpa log P661N matot. GitHub: P661N hanya repo user sendiri/ROM, tidak ada tool/log baru.
- MDMFixTool video 23 Des 2026: META/preloader FRP Infinix X6832 MT6833 + Tecno — bukan P661N, bukan matot flash. https://www.facebook.com/reel/3080809438928421/

## Temuan baru vs 21 Des 2026
1. UnlockTool 2026.12.22.0 (MT6835) + **2026.12.27.0 (MT6765/MT6768)** — gelombang Preloader Auth Transsion berlanjut, MT6833/P661N tetap dilewati.
2. TSM 2026.12.22 tambah MT6765 (catatan channel: "Preloader Mode Only so brom mode not included"). https://t.me/s/heartunlocks_news
3. TFM v4.3.0 (21–22 Des) — chipset baru lain, bukan P661N.
4. Phoenix V8.7.0 klaim Transsion Auth online 5 kredit (harga antarposting 2/5/10, tidak stabil).
5. AMT resmi 28 Des: Transsion MTK Auth **Offline** (terverifikasi langsung, bukan screenshot lama).
6. Log PinoyTechnician P661N (Agu 2025, baru ketemu): Preloader Auth V1–V4 error, META FRP jalan di unit hidup — bukti negatif tambahan.
Tidak satu pun mengubah vonis free-unbrick.

## Tabel cakupan (log eksplisit)

### Kata kunci per bahasa
| Bahasa | Query |
|---|---|
| Inggris | UnlockTool Preloader Auth V4 MT6833 Transsion itel P661N December 2026; TFM Tool Pesto Heapbait Itel P55 5G P661N MT6833; Phoenix Service Tool Transsion MTK auth online credit December 2026 AMT auth offline; Penumbra mtkclient update December 2026 BROM MT6833; "UnlockTool" 2026.12.22 TECNO INFINIX preloader auth MT6835 changelog; AMT Android Multi Tool Transsion auth server status online offline December 2026; "P661N" dead boot repair flash done GSM forum Hovatek XDA; itel P55 5G P661N dead unbrick YouTube flash auth tool; mtkclient release December 2026 github bkerler; TFM Tool Pro 4.3.0 December 2026 changelog P661N itel models list; "P661N" site:github.com OR site:xdaforums.com OR site:hovatek.com brick; "itel P55 5G" unbrick auth flash done December 2026 telegram |
| Indonesia | Itel P55 5G P661N matot unbrick preloader auth flash sukses; "P661N" "auth flash" OR "preloader" sukses hidup lagi teknisi |
| Rusia (query EN di indeks RU/vendor) | UnlockTool Transsion MT6833 preloader auth V2 V3 V4 Infinix Tecno itel log → tsmtool.online/updates (RU) terbaca |
| China | 传音 MT6833 preloader auth 解锁工具 Infinix Tecno itel 刷机 → hasil relevan hanya MDMFixTool FB + blog CSDN generik BROM (bukan P661N) https://blog.csdn.net/weixin_32496547/article/details/165964741 |

### Sumber benar-benar dibuka (fetch teks / Moli), 28 Des 2026
| Sumber | Jalur | Hasil |
|---|---|---|
| https://androidmultitool.com/ | **Moli markdown** + fetch teks | OK, status Offline terbaca dua jalur sama |
| https://github.com/shomykohai/penumbra/releases | **Moli** + fetch teks | OK, v2.0.0 teratas |
| https://github.com/bkerler/mtkclient/releases | **Moli** + fetch teks | OK, v2.1.4 jalur teratas |
| https://pinoytechnician.com/threads/itel-p661n-p55-5g-password-frp-done-sa-ut-tool.240699/ | **Moli** + fetch teks | OK, log META FRP P661N |
| https://t.me/s/PhoenixServiceToolUpdates?before=2137 | **Moli** + fetch teks | OK, klaim online 5 kredit |
| https://www.mobilediagram.com/2026/12/unlocktool-2026-12-27-0.html | Moli **GAGAL** (fetch readiness timeout 25 dtk) → fallback fetch teks browser.open | OK via fallback; kegagalan Moli dicatat, bukan diam-diam pindah |
| Hasil search lain (changelog mirror, FB publik, Hovatek/XDA cuplikan, agregator) | browser.search cuplikan terindeks | Dibaca sebagai cuplikan; tidak semua dibuka penuh — dilabeli klaim/cuplikan di atas |

Catatan Moli: perintah tambahan parent datang sesudah sebagian search; halaman kunci dibuka ulang via Moli (`~/tools/bin/moli fetch --dump markdown`) untuk verifikasi. 5/6 OK, 1 timeout → fallback fetch teks (bukan Chromium login; tidak ada login/CAPTCHA yang dibutuhkan).

### Sumber gagal / tidak terjangkau
- Menu internal tool vendor sesudah login/aktivasi (UnlockTool/TFM/Phoenix/AMT/TSM): tidak login sesuai batasan — daftar model internal P661N tidak terverifikasi langsung.
- Grup Telegram/Facebook privat teknisi, Discord Penumbra, database berbayar (Borneo bitmap, firmware premium mobifirmware dll): tidak diakses (login/paywall).
- Lampiran foto/log thread forum yang tidak terindeks teks; video YouTube tanpa transkrip/log; posting FB yang hanya ringkasan indeks.
- Indeks search tidak exhaustif: query site: dan bahasa lain bisa melewatkan halaman tak terindeks/terhapus/baru <24 jam.

### Celah tak terjangkau (kenapa bukan 100%)
Grup privat & chat teknisi, server auth vendor (isi & log operasi), database skematik/firmware berbayar, konten terhapus/tak terindeks, bahasa selain EN/ID/RU/ZH yang disisir, dan keberhasilan privat yang tidak dipublikasikan. Sapuan ini = publik terindeks + halaman resmi vendor yang terbuka, per 28 Des 2026.

## Kesimpulan jalur 8
Free unbrick P661N matot UBL-off: **tetap tidak ada bukti publik**. Yang bergerak di Des 2026 adalah auth berbayar untuk chipset tetangga (MT6835/MT6765/MT6768) dan klaim Phoenix online 5 kredit; AMT Transsion auth offline hari ini. Bukti yang akan mengubah vonis: log P661N eksplisit matot UBL-off, mode/PID awal, operasi tulis/flash, hasil boot — gratis maupun berbayar, belum ada yang publik terjangkau.
