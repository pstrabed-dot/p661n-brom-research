# Jalur 8A — Saturasi mesin pencari EN/ID/ES: free unbrick / BROM P661N
Tanggal akses semua URL: 28 Des 2026. Read-only, tanpa login, tanpa bypass paywall/lisensi, tanpa kontak orang, tanpa sentuh HP.
Konteks target: Itel P55 5G P661N MT6833 Transsion, matot, UBL off, preloader PID 0x2000, DA2 SLA aktif.
Standar: klaim vendor = klaim; daftar dukungan ≠ log sukses; fakta vs inferensi dipisah.

## Vonis ringkas
- TIDAK ditemukan log sukses asli publik: P661N UBL-off matot/preloader-2000 diunbrick GRATIS (tanpa kredit/server auth berbayar) dengan bukti log flash selesai + boot. Keyakinan tinggi (dalam cakupan terukur di bawah), bukan literal 100% internet.
- Yang ada: (1) kegagalan free tool di P661N/Transsion MT6833; (2) sukses via auth berbayar/jasa remote (AMT, auth flash); (3) klaim vendor Phoenix V7.0.5 (9 Nov 2025) auth Transsion incl. P661N "free for now / until further notice" — klaim daftar, TANPA log sukses P661N matot UBL-off, status gratisnya di Des 2026 tidak terbukti (sumber 2026 lain menyebut Phoenix kredit/akun); (4) exploit generik MT6833 (kamakiri dll) yang mensyaratkan sudah BROM 0003, bukan jalan 2000→0003 terbukti di P661N.
- Inferensi: temboknya tetap SLA/DA auth server Transsion atau masuk BROM 0003 yang belum terbukti publik untuk unit ini.

## Temuan relevan (URL + akses 28 Des 2026)

### 1. Kegagalan free tool — P661N langsung
- XDA thread relock/red-state: user P661N "did everything from MTK Auth Bypass tool and SP Flash Tool to MTK Bypass Utility and MTKClient. All of them can't fix"; Infinix Note30 5G MT6833 di thread sama: auth bypass "Handshake Failed", DA tidak ada, akhirnya unbrick dibantu AMT (berbayar). Fakta: laporan user forum, bukan log mentah. https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/page-4 (dibuka via Moli, sukses)
- Hovatek "Itel P55 5G Solutions" (Feb 2025): partisi terhapus, blank, terdeteksi VCOM/preloader, SPFT error 0xC0060001 S_BROM_CMD_STARTCMD_FAIL; crash preloader→bootrom "crash successful!" di MTK Utility TAPI BROM reconnect terus-menerus, mtkclient gagal/disconnect; saran "use test point" tanpa foto/lokasi TP P661N, tanpa tindak lanjut sukses. Fakta penting: crash≠BROM stabil 0003 terbukti, dan crash≠flash sukses. https://www.hovatek.com/forum/thread-48043.html (Moli sukses, grep diverifikasi)
- Hovatek flashing P55 5G: sukses flash v612 via Android Utility Pro tab Xiaomi mensyaratkan UBL + fastboot (bukan kasus target); ROM2Box disable-auth disebut "old stuffs, don't work on 2024 security patch and above". https://www.hovatek.com/forum/thread-49411-page-6.html (Moli sukses)
- Hovatek Transsion umum (Mei 2026): DAA aktif; komentar: patch keamanan 2025+ "no free tools can work, even AMT requires 5 credits and online server from transsion"; jalan gratis hanya bila UBL (erase preloader→BROM). Klaim forum, searah temuan lain. https://www.hovatek.com/forum/thread-49725.html (Moli sukses)

### 2. Sukses = auth/jasa (bukan gratis)
- Facebook remote service P55 5G "unbricked via auth flash", stock restore, foto boot — jasa remote, bukan metode gratis, tanpa log. https://www.facebook.com/groups/1442778705795443/permalink/35872944762352064/ (snippet indeks; tidak dibuka login)
- Daftar dukungan berbayar: AMT/TFM/TSM untuk P55 5G-AUTH P661N (flash/FRP/reset) — daftar vendor, bukan log. https://techsaft.tech/m/itel/p55-5g-auth ; https://news.halabtech.com/itel-p55-5g-auth-p661n-en-2026-02/ (akses 28 Des 2026 via indeks)
- TSM Pro log FRP P661N via META (patch 2024-09-05) — FRP di unit hidup/META, bukan unbrick matot, tool berlisensi. Snippet Facebook, 28 Des 2026.

### 3. Klaim Phoenix gratis — satu-satunya kandidat "free auth", belum terbukti
- Kanal resmi Phoenix (t.me publik): V7.0.5, Authorization Services Infinix/Tecno/Itel (flash/FRP/reset/DL fix, preloader/BROM), model incl. Itel P55 5G (P661N), "completely free for now... no credits, no license until further notice", 9 Nov 2025. Diverifikasi teks penuh via Moli. https://t.me/s/PhoenixServiceToolUpdates/1991 (Moli sukses)
- Batas: (a) ini klaim vendor + daftar model, bukan log sukses; (b) "until further notice" >1 tahun lalu dari akses; (c) sumber 2026 lain menggambarkan Phoenix sebagai credit-based/akun (mis. https://mobi.easeus.com/unlock-phone/phoenix-service-tool.html , https://gsmunlocksolution.com/phoenix-service-tool-v10-7-0/ — indeks 28 Des 2026) tanpa konfirmasi Transsion-auth masih 0 kredit; (d) tidak ada laporan user publik P661N matot UBL-off sukses via jalur gratis ini di sapuan ini. Status: KLAIM BELUM TERBUKTI, layak dicatat sebagai celah uji (di luar batasan tugas ini: tidak login/unduh tool), bukan vonis bisa.

### 4. Exploit generik MT6833 — syarat BROM, bukan jalan masuk
- Kamakiri/carbonara/heapbait/hashimoto/amonet = modul mtkclient untuk BROM/preloader security bypass; kamakiri MT6833 terbukti di Xiaomi (gold/camellia) yang bisa masuk BROM. Tidak ada bukti P661N. https://deepwiki.com/sakuraedltool-sys/sakuraedl/4.2-mtk-exploits-and-authentication ; https://droidwin.com/unlock-bootloader-on-xiaomi-via-exploit-no-account-168-hours-wait/ (indeks 28 Des 2026)
- Fenrir/kaeru: fenrir syarat UBL (preloader tak verifikasi bl2_ext saat unlocked; Nothing/CMF), kaeru kode di LK chip tertentu. Tidak relevan UBL-off matot. https://cybersecuritynews.com/nothing-phone-code-execution-vulnerability/amp/ (indeks)
- Pesto: tidak muncul sebagai exploit MTK relevan di sapuan ini (hasil fenrir/kaeru saja). Celah istilah: mungkin nama internal/lain ejaan.
- Force BROM/crash preloader: UMT (berbayar) sendiri mencatat "Force BROM may not work on new security, use Test Point instead", exploit BROM MT6833 baru mereka syarat TP benar + preloader valid, model uji Oppo, bukan Transsion. https://telegram.me/s/umtdongle (indeks 28 Des 2026). AUP/TFM crash disebut di daftar fitur, tanpa log P661N.
- Test point P661N: KunTool eksplisit "No hardware test point documented for this model". https://kuntool.info/model/sync-official-itel-p661n (Moli sukses). Tidak ada foto TP P661N publik di sapuan ini.
- EMSG: tidak ada hasil publik relevan EMSG-replay gratis di query EN/ID/ES ini (hasil = Phoenix/AMT kredit). Konsisten dugaan EMSG hanya di kode/server.
- CVE-2025-20730: preloader insecure default, syarat sudah System privilege, MT6833 termasuk, "no public PoC" per agregator. Bukan jalan matot UBL-off. https://www.wiz.io/vulnerability-database/cve/cve-2025-20730 (indeks)
- BROM 0003 vs preloader 2000: panduan umum 2026 menegaskan PID dan bahwa Dimensity baru "usually cannot be repaired with a free tool and a key combo". https://ncunlock.com/mediatek-brom-mode/ (Moli sukses)

### 5. Firmware/SPFT generik = jebakan snippet
- Situs firmware P661N (romprovider/flashfilefirmware/filefirmware) menulis "unbrick" + SPFT vol up+down, tapi halaman sendiri mensyaratkan official service account / DA+auth / disable SLA; bukan bukti flash gratis sukses di SLA aktif. https://romprovider.com/firmware/itel/P55/ ; https://flashfilefirmware.com/firmware/itel-p55-5g-p661n-firmware-stock-rom/ (indeks)
- ES (pantallazo.es dll): hanya hard-reset/recovery/FRP generik, nol auth/BROM P661N. ID: mayoritas lupa pola/FRP A666LN (Unisoc, model beda) + debat auth server berbayar ±Rp150rb jasa (FB 27 Des 2026 snippet).

## Log query lengkap (25 query, 5 putaran)
Putaran 1 (6): EN "P661N itel P55 5G unbrick dead boot BROM" relevan (XDA, FB auth, firmware); EN "\"itel P55 5G\" dead boot unbrick preloader" relevan (Hovatek UBL-fastboot); EN "MT6833 Transsion preloader auth bypass SLA DA" relevan generik/vendor; EN "MediaTek BROM 0003 force brom preloader 2000" relevan umum; ID "cara unbrick itel P55 5G matot bypass auth" relevan (Hovatek ROM2Box mati 2024+); ES "desbrickear itel P55 5G MT6833 bypass auth" TIDAK relevan (hard reset).
Putaran 2 (6): EN kamakiri/carbonara/heapbait MT6833 relevan generik; EN pesto/fenrir/kaeru relevan sebagian (fenrir UBL); EN Transsion EMSG SLA Phoenix AMT relevan (kredit, Hovatek AMT); EN "\"P661N\" test point BROM" relevan (KunTool no TP, Phoenix claim); ID masuk brom test point matot relevan (Hovatek crash); ES bypass auth MT6833 relevan vendor ES (EFT/Octoplus berbayar, Honor).
Putaran 3 (6): EN "\"P661N\" auth flash success log" = jasa/daftar, bukan log gratis; EN mtkclient MT6833 Transsion crash = Samsung/Xiaomi/Oppo, bukan P661N; ID P661N Phoenix AMT kredit = klaim free lama + daftar; ES flashear auth brom muerto = tidak relevan; EN CVE-2025-20730 = syarat System, no PoC; EN force brom AUP TFM = UMT/AUP daftar fitur.
Putaran 4 (4): EN unbrick free no auth, ID bypass gratis tanpa kredit, ES desbrickear gratis sin auth, EN red state fix free — SEMUA berulang: XDA/Hovatek/firmware/vendor yang sama + FRP/hard-reset; satu-satunya baru: TSM META FRP (bukan target), FB debat jasa auth ID. Titik jenuh mulai di sini.
Putaran 5 (3): EN Phoenix P661N free 2026, ID "\"P661N\" unbrick gratis log sukses", ES "\"P661N\" auth gratis flasheo exitoso" — berulang penuh (Phoenix t.me sama, firmware sama, spek/FRP Octoplus/Chimera berbayar). Berhenti: 2 putaran berturut tanpa sumber relevan baru untuk target.

## Moli vs fallback
- Dibuka via Moli (fetch markdown, ~/tools/bin/moli 1.1.37): hovatek thread-48043, thread-49725, thread-49411-page-6; xdaforums page-4; t.me/s/PhoenixServiceToolUpdates/1991 (+grep verifikasi klaim P661N/free); kuntool P661N; ncunlock BROM. 7/7 sukses, 0 gagal.
- Fallback Chromium: TIDAK dipakai (subagent ini memang tanpa browser live; tidak ada kebutuhan login/CAPTCHA untuk halaman publik di atas).
- Hanya snippet indeks (tidak dibuka): Facebook grup/post (login-walled untuk verifikasi penuh — celah), YouTube Phoenix, situs vendor/firmware/CVE agregator yang isinya daftar/klaim dan sudah cukup dari snippet terindeks; dicatat sebagai belum dibuka penuh.

## Celah
- Facebook/Telegram grup privat, forum berbayar (RepairMyMobile premium, mobifirmware PREMIUM), file premium: tidak diakses (batasan). Di situlah log jasa mungkin ada, tapi itu jalur berbayar, bukan free.
- Phoenix free-auth status Des 2026 tidak bisa dipastikan tanpa login/unduh tool (di luar batasan) — celah terbesar untuk klaim "gratis".
- Istilah pesto tidak terpetakan; EMSG publik nihil di 3 bahasa ini.
- Mesin pencari = satu indeks browser.search; bukan Google/Bing/Yandex langsung, bukan video transcript penuh, bukan bahasa lain (PT/FR/AR/RU/UR/BN — pasar Transsion besar) — di luar tugas A.

## Statistik cakupan
25 query / 5 putaran (EN 14, ID 6, ES 5), ±130 hasil snippet ditinjau, 7 halaman dibuka penuh via Moli, jenuh putaran 4–5. Keyakinan vonis "tidak ada log sukses gratis publik P661N UBL-off matot di cakupan ini": TINGGI. Keyakinan "tidak ada di seluruh internet": TIDAK DIKLAIM.
