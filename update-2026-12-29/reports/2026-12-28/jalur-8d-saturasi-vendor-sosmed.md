# Jalur 8D — Saturasi vendor + sosmed publik + situs firmware
## Free unbrick Itel P55 5G P661N (MT6833 Transsion), matot, UBL off, preloader PID 0x2000

- Tanggal akses semua URL: **28 Des 2026** (WIB).
- Batasan dipatuhi: read-only, tidak login, tidak masuk grup privat/tertutup, tidak bypass paywall/lisensi, tidak beli kredit, tidak hubungi orang. Halaman premium hanya dicatat sebagai listing.
- Standar bukti: **daftar dukungan ≠ log sukses ≠ harga**. Klaim vendor/reseller = marketing sampai ada log asli (mode koneksi, PID, versi FW/patch, operasi, hasil).
- Tidak diklaim literal 100% internet. Ini saturasi query publik yang terindeks mesin pencari + kanal publik vendor pada tanggal akses.

## Vonis ringkas

1. **Tidak ditemukan satu pun log publik unbrick/flash sukses P661N matot UBL-off dari preloader 0x2000 secara free/offline** (keyakinan tinggi untuk cakupan publik terindeks ini). Yang ada: (a) daftar dukungan auth-flash berbayar/server, (b) log FRP via META pada HP hidup, (c) testimoni jasa remote tanpa log/tool/status UBL, (d) changelog marketing.
2. Jalur vendor yang paling eksplisit menyebut **P661N by name**: **AMT** (P55 5G–AUTH: Flash/FRP/Reset/Partition), **TFM** (via agregator ToolMatch: FRP/Reset/Flash), **Phoenix** (changelog v7.0.5: P661N, auth flash preloader/BROM, saat itu diklaim free; status Des 2026 berubah jadi kredit — lihat bawah), **UnlockTool** (log META FRP asli P661N, bukan flash).
3. **Preloader exploit generik MT6833/Transsion V4** diklaim UMT, NCK/Avengers, Hydra (auth server), DFT (meta auth), TFM (Heapbait/Pesto), TSM (auto-detect, Des 2026 baru MT6835/MT6765). **Tidak ada log P661N** untuk satu pun; satu log asli justru menunjukkan tab MTK UnlockTool v1–v4 error di P661N V641 dan yang jalan hanya META FRP.
4. Peringatan komunitas (Hovatek): patch >2024 → UnlockTool tidak bisa flash, perlu auth server + kredit (TSM/TFM disebut). Ini konsisten dengan tidak adanya log free.
5. Firmware publik terbaru yang teramati: **P661N-H334IJKLN-T-GL-250723V660** (23 Jul 2025, 6,76 GB, listing premium di beberapa situs; indeks romprovider menyebutnya stock GL). Di bawahnya V641 (250514), V612 (250106). **DA/auth file standalone publik terverifikasi untuk P661N: tidak ditemukan**; paket FW menyebut scatter/AUTO DA, dan panduan lama menyuruh load DA+auth tanpa membuktikan file-nya bebas dipakai tanpa server.
6. Borneo: ada data hardware P661N (main bitmap, in/out volt) — berguna diagnosis board/testpoint, **bukan** jalur auth/flash, dan berlisensi.

---

## Temuan per tool

### 1. UnlockTool
- **Daftar/klaim:** MTK BROM/preloader, SLA/DAA auth bypass otomatis, flash, FRP, UBL; brand termasuk itel/Tecno/Infinix; build 2026.11.23.0 dan 2026.12.22.0 (TECNO/INFINIX new preloader auth — chipset yang disebut MT6835, bukan MT6833). Sumber reseller/agregator, bukan log.
  - https://gsmtools365.com/unlocktool-4/ (akses 28 Des 2026)
  - https://t.me/s/heartunlocks_news (akses 28 Des 2026; ringkasan update 21–22 Des)
- **Log asli P661N (FRP saja, HP hidup):**
  - FB publik 25 Nov 2026: UnlockTool 2026.11.23.0, META mode, ITEL P661N mt6833 Android 13 build 23 Jul 2025, Erase FRP direct OK, factory reset recovery OK. Bukan flash, bukan matot.
    https://www.facebook.com/groups/366209978406487/permalink/1730156265345178/ (akses 28 Des 2026)
  - PinoyTechnician 11 Agu 2025 (judul premium, isi log terindeks publik): P661N V641 patch 2025-05-05, `PRELOADER:0E8D:2000`, penulis bilang model tidak ada, tab MTK v1/v2/v3/v4 error semua, yang berhasil **Infinix tab → META erase FRP**, UnlockTool 2025.08.08.0, bootloader locked. **Ini bukti negatif penting: preloader exploit generik gagal di unit itu; META FRP ≠ unbrick.**
    https://pinoytechnician.com/threads/itel-p661n-p55-5g-password-frp-done-sa-ut-tool.240699/ (akses 28 Des 2026)
- **Harga (reseller, berubah-ubah):** lisensi akun tanpa dongle/kredit per operasi (klaim reseller); kisaran $16,8–25/3bln, $25–35/6bln, $41,6–55/12bln; sewa 6 jam $0,30–1. Bukan free.
  - https://unlocktool.pk/ ; https://gsmplayer.org/category/unlocktool-activation-official-reseller ; https://gsm24h.com/blog/buy-vs-rent-unlocktool-cost-comparison-break-even-guide (akses 28 Des 2026)
- **Keyakinan:** tinggi bahwa dukungan P661N-nya = META FRP terbukti; flash matot UBL-off **belum terbukti** dan ada indikasi gagal di patch 2025.

### 2. UMT (Ultimate Multi Tool)
- **Daftar/klaim:** UltimateMTK2 v3.2 (Mar 2026) BROM exploit MT6833+MT6877, syarat preloader valid + testpoint benar, model teruji yang disebut OPPO A79/F27 Pro+ (bukan Transsion). v0.9 lama: Infinix/Itel/Tecno V4 (2024) preloader read/write/format/FRP. Dongle-protected.
  - https://www.cloudspress.com/download-umt-ultimatemtk2-v3-2-official-latest-version-requirements-and-safety-guide/
  - https://gsmxblog.com/umtv2-ultimatemtk-v0-9-download/
  - https://www.facebook.com/permalink.php?story_fbid=pfbid0ejM3GmASfLTF7FBjo5kbYJhToSE71LWjJfmNKEoczMzCCePUjqRJkxSm1x5MtJKCl&id=100083124321393 (akses 28 Des 2026; komentar campuran, ada laporan error model lain)
- **Log P661N:** tidak ditemukan. BROM exploit ≠ preloader 0x2000 (butuh masuk BROM/testpoint — di luar kondisi kasus).
- **Keyakinan:** sedang; klaim generik chipset, tanpa bukti model.

### 3. TFM Tool Pro
- **Daftar/klaim:** v4.3.0 (21 Des 2026) Heapbait & Pesto exploit, force detect preloader, 342 model MTK (itel hanya 5 model, daftar nama tidak terindeks); prosedur: pilih brand/model/chipset → auth bila perlu → Heapbait/Pesto → force preloader. v3.4.1: Transsion Auth server terintegrasi (Tecno/Infinix/Itel), DA server V1/V2/V3 dicoba bergantian bila Auto DA gagal.
  - https://www.mobilerdx.com/tfm-tool-pro-latest-version/ ; https://gsmtools365.com/tfm-tool/ ; https://t.me/s/heartunlocks_news (akses 28 Des 2026)
- **Agregator ToolMatch** (data dari daftar resmi tool, refresh berkali-kali sehari, verifikasi Moli di bawah): P661N–AUTH didukung TFM FRP·Reset·Flash.
  - https://techsaft.tech/m/itel/p55-5g-auth (akses 28 Des 2026, dibuka via Moli)
- **Log P661N:** tidak ditemukan. Komentar FB publik Nov 2026 pada tutorial TFM 3.5.0-beta berisi banyak laporan gagal boot/model tidak jalan (model lain) — sinyal kehati-hatian, bukan bukti P661N.
  - https://www.facebook.com/groups/tfmtoolpro/permalink/2138098386820380/ (akses 28 Des 2026)
- **Kredit:** akun/login + auth server; harga per operasi P661N tidak terindeks publik. Bukan free/offline murni (auth server).
- **Keyakinan:** sedang-tinggi untuk "terdaftar auth-flash"; rendah untuk "pasti sukses matot UBL-off" tanpa log.

### 4. AMT (Android Multi Tool)
- **Daftar eksplisit P661N:** "P55 5G - AUTH P661N — Factory Reset, Reset FRP, Flash, Fix DL Image Error, EMMC/UFS Health Check, Fix Auto Fastboot, Partition Manager" (47 model itel, list updated 27 Des 2026 di mirror; daftar resmi androidmultitool.com dirujuk sebagai final).
  - https://www.androidmultitool.org/supported-models/itel (akses 28 Des 2026, dibuka via Moli; catatan: domain .org adalah mirror/reseller, bukan situs resmi .com)
  - https://news.halabtech.com/itel-p55-5g-auth-p661n-en-2026-02/ (akses 28 Des 2026; halaman SEO reseller, operasi sama)
  - https://techsaft.tech/m/itel/p55-5g-auth (AMT FRP·Reset·Flash)
- **Auth server:** 13 server auth; cluster Transsion termasuk "Infinix/Tecno/Itel Mediatek Auth" + "Transsion Anti Crack Fix Auth"; status online/offline berubah-ubah dan harus dicek di papan status resmi sebelum job (tidak login → status live 28 Des tidak terverifikasi langsung; klaim panduan 27 Des 2026 menyebut server-board aktif).
  - https://gsm24h.com/blog/amt-tool-v1-3-6-7-download-guide ; https://gsm24h.com/blog/how-to-use-amt-tool-android-multi-tool-guide (akses 28 Des 2026)
- **Harga reseller:** aktivasi ±$4,72/1bln promo, $9,61/3bln, $16,20/6bln, $27,11/12bln; kredit ±$0,90/credit untuk operasi auth server. Sumber: https://vietunlock.com/id/services/android-multi-tool-amt (akses 28 Des 2026). Angka reseller, bukan harga resmi final.
- **Log P661N:** tidak ditemukan log flash; ada komentar FB ID (Agu 2026) menyarankan androidmultitool.com untuk flash P661N dan testimoni "berhasil tanpa AMT" untuk bootloop (fastboot, bukan matot). XDA: pengguna Infinix Note 30 5G MT6833 unbrick dibantu AMT (model saudara, bukan P661N, berbayar/jasa).
  - https://www.facebook.com/ascfileslovers/posts/pfbid02ts5MhXfXjat5CxXKFEs8swg79CNDtVtzDLWbWtoVL9G3ERRCvna3zx4hJKxoenN2l
  - https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/page-4#post-89728233 (akses 28 Des 2026)
- **Keyakinan:** tinggi terdaftar auth-flash; sukses matot spesifik belum berlog publik.

### 5. Phoenix Service Tool
- **Klaim terkuat by-name:** v7.0.5 changelog — Authorization Services Infinix/Tecno/Itel: Flashing, FRP, Factory Reset, DL Image Fix, Preloader/Brom; model itel termasuk **P55 5G (P661N)**; saat itu "100% free, no credits, no license until further notice".
  - https://t.me/s/PhoenixServiceToolUpdates/1991 ; https://crackgsmtools.blogspot.com/2025/12/phoenix-service-tool-v810-latest.html ; https://www.youtube.com/watch?v=udbR-kZXrAs (deskripsi mengulang changelog, bukan video log) (akses 28 Des 2026)
- **Status Des 2026 (berubah):** kanal Telegram resmi publik memuat status server: Transsion Auth ✅ dengan harga **2 kredit** di satu postingan dan **5 kredit** di postingan lain; Anticrack/Trigger P7 3–5 kredit; "Server 24/7 Online" adalah klaim kanal. Reseller: pay-per-operation, auth flash umumnya 2–8 kredit tergantung brand/SoC; Transsion flash/FRP/DL fix pernah free di v8.1.0. **Konflik free vs kredit = kebijakan berubah; jangan anggap free per 28 Des 2026.**
  - https://t.me/s/PhoenixServiceToolUpdates?before=2137 ; https://t.me/s/PhoenixServiceToolUpdates?after=2034 ; https://gsm24h.com/gsm-service/phoenix-service-tool-credits ; https://unlockresellers.com/pages/phoenixservicetool (akses 28 Des 2026; kanal dibuka via Moli)
- **Log P661N:** tidak ditemukan. Log FB yang ada: anti-crack MT6789 (model lain), 5 kredit, komentar ada yang bilang kadang gagal.
  - https://www.facebook.com/permalink.php?story_fbid=pfbid0UjzXauFTR26qksSBYUpSUdRz33Q31iQbavCtwPpfm82K4sL1nLTXuVvFMvcx8pMtl&id=100086678792798 (akses 28 Des 2026)
- **Keyakinan:** tinggi P661N pernah masuk daftar; sedang soal harga/status hari ini (hanya klaim kanal/reseller, tanpa login tidak bisa verifikasi konsol live).

### 6. DFT Pro
- **Klaim:** MT6833 dalam daftar PL exploit Oppo/Realme + perbaikan preloader Infinix/Tecno/Vivo (v3.8.1); meta mode auth MT6833 dan V6 preloader protocol (v3.9.7, 2024); RSA AUTH Itel/Tecno/Infinix untuk Unisoc. Lisensi tahunan berbayar (listing reseller).
  - https://t.me/s/DFTProOfficial/31 ; https://www.firmwareforest.com/2024/02/dft-pro-v397-new-update-version-2024.html ; https://www.danielectro.com/server-service/dft-pro-tool-1-year---new-user (akses 28 Des 2026)
- **Log/daftar P661N:** tidak ditemukan. Meta auth ≠ flash matot.
- **Keyakinan:** rendah-sedang untuk kasus ini.

### 7. EFT Pro Dongle
- **Klaim terbaru:** v5.7.1 (7 Des 2026) MT6833 FRP/format untuk **Oppo/Realme/OnePlus** (80+ model), bukan Transsion. Lama (2023): Tecno/Infinix preloader 2023 MT6833 dkk — itel tidak disebut. SPD RSA AUTH Itel/Infinix/Tecno (Unisoc, bukan P661N MTK). Aktivasi 1 tahun berbayar.
  - https://gsmxblog.com/eft-pro-dongle-latest-setup/ ; https://tg.me/eft_pro_shop/8802 ; https://www.martview-forum.com/threads/eft-dongle-pro-version-4-5-1-free-2023.88293/ (akses 28 Des 2026)
- **Log P661N:** tidak ada. **Keyakinan:** tinggi bahwa update Des 2026 tidak menyasar P661N.

### 8. Chimera
- **Klaim:** new security 2024 Tecno/Infinix/Xiaomi; MT6833 yang disebut: Infinix Hot 30 5G, Note 30 5G, Note 12 Pro 5G, Tecno Spark 10 5G. Itel yang terdaftar kebanyakan Unisoc lama. Lisensi tahunan (reseller menyebut Basic ±$99,9/thn).
  - https://chimeratool.cn/en/download/details/40.57.1309 (akses 28 Des 2026 via indeks pencarian; Moli timeout — lihat log Moli)
- **P661N:** tidak ditemukan di daftar terindeks. **Keyakinan:** sedang (daftar dinamis bisa berubah; tanpa login tidak bisa cek penuh).

### 9. Hydra Tool
- **Klaim:** v2024.11.14.2 — Infinix/Tecno/Itel Auth Server free tanpa kredit untuk dongle Pro Pack, "all security versions" (klaim forum); v2025.6.22.0 — DA MT6833 untuk Oppo/Realme/OnePlus preloader patch 2025. Pro Pack aktivasi sekali untuk dongle; digital user full access (berbayar).
  - https://forum.gsmclinic.com/portal.php?page=24 ; https://forum-gsmdevelopers.com/threads/hydra-tool-v2025-6-22-0-mtk-compatibility-fixes-new-exploit-da-for-motorola-oppo.6044/ (akses 28 Des 2026)
- **Log P661N:** tidak ada. **Keyakinan:** rendah-sedang; klaim auth server 2024 belum tentu masih online Des 2026.

### 10. MRT / MRST / FRT (keluarga terkait, sering tertukar)
- MRT klasik tidak menunjukkan dukungan P661N terindeks. MRST MTK V6 (Mar 2026) fungsi generik MTK, komentar pengguna minta modul Transsion (indikasi belum ada). FRT (dongle MRTKEY) mengklaim Transsion meta SLA auth + MT6833 DA Oppo 2025.
  - https://www.facebook.com/reel/884238981279145/ ; https://mobilforum.uz/threads/frt-flash-repair-tool-updates.4549/ (akses 28 Des 2026)
- **Log P661N:** tidak ada. **Keyakinan:** rendah.

### 11. NCK / Avengers / UMT Preloader Tool
- **Klaim paling teknis soal versi auth:** v1.0 (Jan 2024) BROM exploit MT6833 dkk + Preloader Exploit Infinix V1/V2/V3 (Infinix/Tecno/iTel); fungsi erase/FRP/UBL/RPMB. Update berikutnya: V4 (2024) preloader exploit MT6761/65/68/**MT6833**/MT6891/93 read/write/format/FRP; v1.3 (Feb 2025) V4 diperluas MT6835/6855/6895/6983; v1.9 (Jun 2025) catatan penting: **penomoran V4/V5 versi mereka sendiri, bukan standar tim lain**; v2.5 (daftar unduhan, tanpa tanggal jelas) META FRP/PayJoy Infinix/Tecno/itel. Dongle/box berbayar; unduhan butuh akun.
  - https://forum.gsmhosting.com/vbb/f826/nck-box-premium-v2-nck-pro-mtk-preloader-tool-v1-0-released-26-01-2024-a-3258405/
  - https://www.martview-forum.com/threads/nck-team-mtk-preloader-tools-released-01-02-2025.130268/
  - https://nckforum.com/index.php?r=post&id=1030
  - https://nckboxpremium.com/downloads/ (akses 28 Des 2026 via indeks; Moli timeout)
- **Log P661N:** tidak ada. V4 generik ≠ terbukti di preloader P661N patch baru; dan fungsi awalnya bukan full flash matot.
- **Keyakinan:** sedang untuk eksistensi exploit generik; rendah untuk kasus spesifik.

### 12. Infinity CM2 (CM2MT2)
- **Klaim:** koneksi diperbarui untuk infinix/tecno/itel terbaru (v2.84); model itel MTK lain disebut (S24, RS4); MT6833 UFS + bootloader unlock generik sejak v2.31. Dongle/aktivasi berbayar, update aktif 2026 (klaim reseller v3.22).
  - https://t.me/s/InfinityBox?before=640 ; https://t.me/s/InfinityBox?before=631 ; https://forum.infinity-box.com/viewtopic.php?t=26&start=390&sid=7f762e92818f5f32b5d2abc5c9a38fc0&view=print ; https://gsmtools365.com/infinity-cm2mt2/ (akses 28 Des 2026)
- **Jejak P661N nyata tapi bukan auth:** indeks file NVRAM publik Infinity untuk itel/p661n (71 file, s.d. Nov 2025) — membuktikan unit P661N pernah dikerjakan ekosistem CM2 (backup NVRAM), bukan log unbrick.
  - http://dl2.infinity-box.com/00/?dir=nvram-mtk/itel/p661n/ (akses 28 Des 2026; hanya listing dibaca, tidak mengunduh)
- **Keyakinan:** sedang.

### 13. Pandora (Z3X)
- **Klaim Des 2026:** v10.5.16 (22–25 Des 2026) preloader bypass **MT6768** Transsion + anti-crack BROM; bukan MT6833. Reseller generik mencantumkan MT6833 dalam SoC didukung dan META FRP Infinix/Tecno/Itel (v9.24). Aktivasi/kredit berbayar, box atau digital.
  - https://www.mobilerdx.com/z3x-pandora-pro-tool/ ; https://www.techbydeepak.com/2026/12/pandora-tool-ultra-10516-new-tecno.html ; https://www.code-gsm.com/home/page?id=26&article=64 (akses 28 Des 2026)
- **Log P661N:** tidak ada. **Keyakinan:** tinggi update Des bukan untuk chipset ini.

### 14. Borneo Schematics
- **Fakta daftar:** ITEL P55 5G (P661N) main bitmap (update 18 Okt 2026 di mirror), in/out volt list memuat ITEL P55 5G(P661N), list updated 28 Des 2026 (mirror borneoschematics.in; resmi updateborneo.com). Konten di balik lisensi/login — tidak diakses.
  - https://www.borneoschematics.in/daily-updates/borneo-schematics-daily-update-october-18-2026
  - https://www.borneoschematics.in/supported-models/in-out-volt (akses 28 Des 2026, dibuka via Moli)
  - https://www.instagram.com/p/DWK2tDlj1hA/ (slide P55 5G voltage before/after power key; akses 28 Des 2026)
- **Relevansi:** diagnosis hardware/testpoint saja. Bukan auth/flash. **Keyakinan:** tinggi.

### Bonus di luar daftar tapi muncul terus: TSM Tool Pro
- Des 2026 agresif: Transsion Preloader AUTH Auto Detection [2026 patches]; 14 Des MT6768/MT6789, 17 Des tambah MT6835, 22 Des tambah MT6765; fungsi FRP/reset/read-write firmware/dump; disclaimer "tidak semua model terverifikasi". **MT6833 belum disebut** dalam gelombang ini. ToolMatch: P661N TSM hanya FRP·Reset (bukan Flash).
  - https://www.facebook.com/tsm.tool.pro/posts/pfbid0ypemLLjtTffgF6FjmsazPs6w8F29ktAE1iiwqT3ynmivtBKUmEG2aNbnvaGUPi24l ; https://t.me/s/heartunlocks_news ; https://techsaft.tech/m/itel/p55-5g-auth (akses 28 Des 2026)

---

## Preloader auth V2–V4 / Pesto — sintesis
- Penomoran V1–V5 **tidak standar antar-vendor** (NCK menyatakannya eksplisit). Jadi "V4" di satu tool ≠ "V4" di tool lain; jangan samakan dengan versi auth file Transsion tanpa bukti.
- Pesto/Heapbait = nama exploit TFM (prosedur force preloader). Carbonara/Heap disebut TSM untuk Oplus; SharpMTKClient (source berbayar) mengklaim MT6833 advanced preloader exploit no-auth — klaim jualan source, tanpa log P661N, tidak diverifikasi, dan di luar batas free.
  - https://alephgsm.com/2022/01/13/csharp-mtkclient/ (akses 28 Des 2026)
- Bukti lapangan terkuat justru negatif: UnlockTool tab MTK v1–v4 error di P661N V641 (log PinoyTechnician di atas) dan peringatan Hovatek patch >2024 butuh auth server kredit.
  - https://www.hovatek.com/forum/post-251304.html ; https://www.hovatek.com/forum/post-251387.html (akses 28 Des 2026)

## Media sosial publik
- **YouTube:** tidak ditemukan video log unbrick/flash P661N UBL-off. Hasil teratas: video changelog Phoenix (deskripsi, bukan log), FRP bypass tanpa PC, hard reset A666LN (model Unisoc beda), bongkar casing, review. Query site:youtube.com jenuh di FRP/review.
  - https://www.youtube.com/watch?v=udbR-kZXrAs ; https://www.youtube.com/watch?v=HJQ4LiK9L6s (akses 28 Des 2026)
- **Telegram publik:** kanal vendor (Phoenix, DFT, Infinity, HeartUnlocks agregator, EFT) — isinya changelog/status server/harga kredit, bukan log P661N. Grup privat tidak dimasuki.
- **Facebook publik:** testimoni jasa remote ID ("done unbrick P55 5G via remote", stuck fastboot/bootloop) tanpa tool/log/UBL; satu postingan PH "unbricked via auth flash" (Mei 2026) tanpa log; diskusi 27 Des 2026: auth server tidak 24 jam, saran service center ±Rp150rb (klaim komentar), tawaran jasa remote auth. Semua = bukti pasar jasa berbayar ada, bukan bukti metode free.
  - https://www.facebook.com/yt.danz.241949/posts/pfbid031dgGBR9JRtr3HJtUbDoLDHXFAa46psfWrcmSkHfKHy621EgNoXLqTyUJzsD5vLKEl
  - https://www.facebook.com/groups/3533747626847504/permalink/4315133425375583/
  - https://www.facebook.com/groups/1442778705795443/permalink/35872944762352064/
  - https://www.facebook.com/groups/2284350755269703/permalink/2900062533698519/ (akses 28 Des 2026)

## Situs firmware
- **Terbaru teramati:** P661N-H334IJKLN-T-GL-250723V660 (6,76 GB; premium ₹60/6 kredit di firmwarenext, listing HalabTech 29 Nov 2026, indeks romprovider updated 19 Nov 2025). Lalu V641 250514, V612 250106, V437 241113, V124 240911, V80 240516, V680 231124 (penomoran tidak monoton — V680 tanggalnya lebih tua; jangan urutkan dari angka saja).
  - https://romprovider.com/firmware/transsion/P661N/ ; https://mobifirmware.com/download-itel-p661n-firmware-stock-rom-flash-file/ ; https://www.firmwarenext.in/file/itel-p55-5g-p661n-h334ijkln-t-gl-250723v660-001 ; https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754 ; https://firmwaredrive.com/folders/26106 ; https://firmwarefile.com/itel-power-55-p661n/ (akses 28 Des 2026; tidak mengunduh, tidak bypass premium)
- **DA/auth file:** tidak ada file DA/auth standalone P661N publik yang terverifikasi hash/provenans. Panduan SP Flash lama menyuruh load DA+auth dan disable SLA (ROM2Box) dengan catatan "don't work on 2024 security patch and above". Scatter P661N: MT6833, UFS, project p661n_h334, Da Select AUTO DA (situs ID).
  - https://www.hovatek.com/forum/post-251387.html ; https://romprovider.com/itel-power-55-p661n-firmware-flash-file-stock-rom/ ; https://www.serviceemmc.com/2025/01/itel-p55-5g-file-scatter-tutorial-flash.html (akses 28 Des 2026)
- Inferensi: paket FW saja tidak menyelesaikan auth; gerbangnya tetap server auth/exploit vendor.

## Log Moli (browser default) vs fallback
Dibaca skill dulu: ~/workspace/custom-skills/moli-browser/SKILL.md. Binary ~/tools/bin/moli fetch --dump markdown.
- **Berhasil via Moli (4):** https://techsaft.tech/m/itel/p55-5g-auth (tabel AMT/TFM/TSM terkonfirmasi), https://www.androidmultitool.org/supported-models/itel (47 model, updated 27 Des 2026), https://t.me/s/PhoenixServiceToolUpdates (kanal publik render), https://www.borneoschematics.in/supported-models/in-out-volt (list updated 28 Des 2026).
- **Gagal di Moli (3), timeout 25 dtk parser-blocking stylesheet:** https://mobifirmware.com/download-itel-p661n-firmware-stock-rom-flash-file/ , https://nckboxpremium.com/downloads/ , https://chimeratool.cn/en/download/details/40.57.1309 . Dialihkan ke **cuplikan indeks browser.search** (bukan Chromium cloud, karena tidak ada kebutuhan login/CAPTCHA dan cuplikan sudah memuat fakta yang dipakai; ditandai sebagai sumber indeks, keyakinan diturunkan).
- Pencarian sumber memakai browser.search sesuai skill; halaman publik kunci dibuka Moli. Tidak ada login/CAPTCHA/takeover yang dibutuhkan, jadi Chromium cloud tidak dipakai.

## Statistik cakupan + titik jenuh
- **26 query pencarian** (EN 19, ID 5, RU 1, ZH 1) + 7 fetch Moli. Vendor diminta: 14/14 tercakup (UnlockTool, UMT, TFM, AMT, Phoenix, DFT, EFT, Chimera, Hydra, MRT, NCK, CM2, Pandora, Borneo) + TSM bonus.
- Putaran: (1) tool inti EN+ID, (2) UMT/DFT/EFT/Chimera/Hydra, (3) MRT/NCK/CM2/Pandora/Borneo, (4) YouTube/firmware/auth V2-V4/Pesto/log P661N/RU, (5) harga/ZH/FB ID/V660, (6) konfirmasi jenuh 2 query beda frasa.
- **Titik jenuh:** putaran 6 hanya mengembalikan Phoenix v7.0.5, AMT/ToolMatch, FB jasa yang sama, firmware V124/V660 yang sama — nol entitas/metode baru. Query ZH/RU tidak memberi sumber primer baru (hasil generik DA). Di titik itu saturasi publik terindeks dinyatakan tercapai untuk cakupan ini.

## Celah (yang tidak bisa ditutup read-only publik)
1. Status live auth server AMT/Phoenix/TFM/TSM pada jam ini (butuh login/konsol tool) — hanya klaim kanal/reseller.
2. Daftar model persis di dalam tool (TFM itel 5 model; Chimera dinamis; UnlockTool) tanpa akun.
3. Log sukses flash matot P661N mungkin ada di grup privat/forum premium (PinoyTechnician premium, GSM-Forum support area) — tidak dimasuki sesuai batasan.
4. Harga final per operasi P661N (kredit Phoenix 2 vs 5 bertentangan antar-postingan; AMT kredit per operasi tidak dirinci publik).
5. Apakah exploit V4/Pesto/Heapbait benar jalan di preloader P661N patch ≥2025 — tidak ada log; bukti terdekat justru kegagalan tab MTK UnlockTool.
6. DA/auth file asli di dalam paket V660 (premium, tidak diunduh/dibedah di jalur ini).
7. Video YouTube/TikTok tanpa kata kunci P661N/auth bisa luput dari indeks.

## Kesimpulan untuk misi free unbrick
Jalur vendor/sosmed/firmware publik **tidak menyediakan metode free terbukti** untuk kasus ini; yang tersedia adalah auth server berbayar (AMT/TFM/Phoenix/TSM/UnlockTool sewa) atau dongle exploit generik tanpa log model. Nilai jalur ini: (a) peta harga/status untuk pembanding, (b) bukti negatif preloader exploit generik di patch baru, (c) firmware V660 sebagai target flash bila auth didapat, (d) Borneo untuk diagnosis hardware. Bukan jalan free itu sendiri. Keyakinan keseluruhan: **tinggi** untuk vonis "tidak ada log free publik", **sedang** untuk detail harga/status server.
