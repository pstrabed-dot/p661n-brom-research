# Jalur 8C — Saturasi GitHub / XDA / Hovatek / Arsip Web
Tanggal akses semua URL: 28 Des 2026. Batasan: read-only, tanpa login, tanpa bypass paywall/lisensi, tanpa unduh/jalankan tool berbayar bajakan, tanpa hubungi orang. Klaim pihak ketiga dilabeli klaim. Ini BUKAN klaim literal 100% internet.

Konteks target: Itel P55 5G P661N, MT6833 Transsion, matot UBL off, preloader PID 0x2000, DA protokol V5. Pertanyaan: adakah jalur free unbrick / masuk BROM / DA-auth publik terverifikasi baru (Des 2026) di GitHub, XDA, Hovatek, arsip web?

## Vonis ringkas
- TIDAK ditemukan repo/tool publik baru Des 2026, log sukses asli, atau DA/auth file publik terverifikasi yang membuka P661N UBL-off preloader-0x2000 secara free. Keyakinan: TINGGI (dalam cakupan query di bawah).
- Yang ADA dan relevan tapi TIDAK menyelesaikan target:
  1. Carbonara (V5+V6 DA1 boot_to) — butuh DA1 bertanda tangan bila fused/DAA on; DA Transsion P661N yang sah + SLA tetap gerbang. Bukan BROM-entry.
  2. Heapbait/heapb8 + "Pesto" (klaim tool berbayar TFM) — V6/XML DA2 saja menurut sumber publik penumbra; P661N = V5, jadi tidak relevan langsung. Pesto tidak ditemukan sebagai kode publik; hanya klaim marketing tool berbayar (22-23 Des 2026).
  3. Kamakiri/kamakiri2 — exploit BROM; syaratnya sudah di BROM. Tidak ada bukti publik baru cara paksa preloader 0x2000 P661N -> BROM 0x0003.
  4. Fenrir/sprig/kaeru — butuh seccfg unlocked / LK bisa diflash; target UBL off, jadi tertutup. Fenrir repo diarsipkan/ditutup, PoC penuh tidak dipublikasikan (klaim penulis).
  5. MT6789 DA1 heap exploit (17 Des 2026, via Sploitus) — V6/XML, MT6789/MT8781V, PID 0x2000; pola menarik (DA1 parser) tapi bukan MT6833/V5 dan bukan Transsion. Inferensi: arah riset DA1-parser untuk V5 belum ada publiknya.
  6. CVE Des 2026 (CVE-2026-68669 preloader OOB incl. mt6833_firmware; CVE-2026-68600 DA integer-overflow, daftar chip V6-ish tanpa MT6833 di cuplikan) — bulletin saja, tanpa PoC publik terverifikasi untuk P661N. Label: klaim aggregator, perlu cek bulletin primer MediaTek (di luar cakupan C / jalur lain).
- XDA + Hovatek konsisten bertahun-tahun: P661N/Infinix Note 30 5G (MT6833) red-state/brick = free tools gagal (STATUS_BROM_CMD_SEND_DA_FAIL 0xC0060003, auth bypass handshake fail, mtkclient gagal), yang berhasil = AMT/tool berbayar/server auth. Tidak ada log sukses free asli ditemukan.
- DA/auth: tidak ada file DA/auth P661N publik terverifikasi (hash/provenance/log sukses) di GitHub/XDA/Hovatek. Yang beredar: firmware stok (scatter/preloader di dalamnya), halaman SEO firmware, dan klaim tool berbayar (AMT/TFM/Phoenix/HalabTech). Hovatek sendiri: thread permintaan DA P661N 7 Feb 2025 tanpa file terverifikasi di hasil; peringatan jangan naik >patch 2024 karena unlock tool pun gagal, perlu auth server/kredit (klaim member, Feb 2026).

## Temuan per sumber (fakta vs inferensi)

### GitHub / kode publik
- bkerler/mtkclient: README menyatakan chipset V6 bootrom patched butuh loader valid; "For all devices with DAA, SLA and Remote-Auth activated no public solution currently exists". MT6833 bukan V6, tapi Transsion SLA/DAA+remote-auth adalah gerbangnya. URL: http://github.com:443/bkerler/mtkclient (akses 28 Des 2026). Keyakinan tinggi (teks repo).
- mtkclient issue #1224 dirujuk di XDA: "Dimensity 6080 doesn't have a DA file" (klaim poster XDA). URL disebut poster: https://github.com/bkerler/mtkclient/issues/1224 — tidak dibuka via Moli putaran ini; celah tercatat.
- shomykohai/penumbra + docs: dukung V5 (XFlash) & V6 (XML); FAQ resmi: "No signer available" = perlu auth, umumnya paid auth; 0x7017 BROM = perlu Auth file; 0x7024 = DA gagal verifikasi tanda tangan; DA SLA rejected = perlu paid auth. URL dibuka Moli: https://penumbra.itssho.my/Penumbra/FAQ (28 Des 2026). Ini pengakuan proyek open-source terdepan bahwa SLA/DAA tanpa exploit = bayar. Keyakinan tinggi.
- Carbonara docs (Moli): exploit DA1 boot_to overwrite hash DA2, V5+V6; fix MediaTek: alamat boot_to dipaksa 0x40000000; peringatan: "Unless the device is unfused, a signed DA1 is required... 0xc0070004 DA_HASH_MISMATCH because DAA enabled". URL: https://penumbra.itssho.my/Mediatek/Exploits/Carbonara (28 Des 2026). Inferensi untuk P661N: kalaupun DA stok Transsion bisa di-upload via preloader, SLA DA2 + hash-binding tetap harus lolos; Carbonara sendiri tidak memberi SLA signer Transsion. Belum ada log P661N+Carbonara publik.
- Heapbait docs (Moli): heap overflow DA2 fp_read_host_file, khusus V6, patch ~Nov 2024. URL: https://penumbra.itssho.my/Mediatek/Exploits/Heapbait (28 Des 2026). Tidak relevan V5.
- Kamakiri docs (Moli): BROM USB if_info wIndex + SendCert stale payload; BROM patched men-zero cert gagal. URL: https://penumbra.itssho.my/Mediatek/Exploits/Kamakiri (28 Des 2026). Syarat BROM dulu — inti masalah target belum terjawab publik.
- R0rt1z2 blog "Exploiting MediaTek's Download Agent" 30 Jan 2026 (Moli): heapb8 lahir dari reverse Chimera; target Nothing 2a V6. URL: https://blog.r0rt1z2.com/posts/exploiting-mediatek-datwo/ (28 Des 2026).
- penumbra issue #40 POCO M5 G99 (Moli): Carbonara sukses via preloader engineering/vulnerable (PID 0E8D:2000, SLA+DAA true, PGPT terbaca), tapi BROM mode stuck SendDA. URL: https://github.com/shomykohai/penumbra/issues/40 (28 Des 2026). Fakta: pola "preloader rentan + DA sah + Carbonara" nyata di Xiaomi V6. Inferensi: padanan P661N butuh DA1 sah Transsion yang belum patched Carbonara + SLA DA2 bisa dipatch — belum terbukti publik; DA P661N V5 strukturnya beda (XFlash).
- R0rt1z2/kaeru: payload ARMv7 LK, offset per device, harus flash LK termodifikasi. URL: https://github.com/R0rt1z2/kaeru (28 Des 2026, via search). UBL off = tertutup.
- R0rt1z2/fenrir: repo archived/closed; flaw bl2_ext tak terverifikasi saat seccfg unlocked; penulis: PoC kerja tidak dipublikasikan. URL: https://github.com/R0rt1z2/fenrir (28 Des 2026, via search). UBL off = tertutup.
- R0rt1z2/sprig: pengganti bl2_ext EL3 matikan SBC/SLA/DAA, harus inject+flash LK. URL: https://github.com/R0rt1z2/sprig (28 Des 2026, via search). Sama: butuh flash dulu.
- Jz8Root xiaomi-hyperos-bootloader-unlock: kamakiri BROM + RPMB magic, termasuk MT6833 Xiaomi (gold/light). URL: https://github.com/jz8root/xiaomi-hyperos-bootloader-unlock/blob/HEAD/README.md (28 Des 2026, via search). Fakta: MT6833 Xiaomi bisa BROM-exploit. Inferensi kunci: bedanya Transsion mengunci pintu masuk BROM/auth, bukan silikon MT6833-nya. Tidak ada port Transsion publik.
- site:github.com P661N: hanya OTA prober (ramabondanp/transsion-ota-prober-old), daftar device game/flashlight, issue bug app. Nol repo unbrick/DA/auth P661N. URL contoh: https://github.com/ramabondanp/transsion-ota-prober-old (28 Des 2026).
- MT6789 DA1 heap exploit 17 Des 2026 (Sploitus, githubexploit): DA1 XML CMD:DEBUG:DRAM-REPAIR overflow -> shellcode overwrite hash DA2 -> DA2 patch dummy SLA -> GPT/write; target PID 0x2000 preloader. URL: https://sploitus.com/exploit?id=6305F24E-BE12-5827-8C69-193987E73200&utm_source=rss&utm_medium=rss (28 Des 2026, via search; repo asal tidak dibuka/diunduh). Label: klaim README, belum diverifikasi jalan. Relevansi P661N: rendah langsung (V6 vs V5), sedang sebagai arah riset.
- CVE-2026-68669 (cvefeed, publikasi 7 Des 2026): preloader OOB write, mt6833_firmware termasuk; aggregator klaim "1 public PoC at Github" tapi tautan yang tampil justru repo riset P661N user sendiri (pstrabed-dot, lahir 20 Des 2026) — bukan PoC exploit. URL: https://cvefeed.io/vuln/detail/CVE-2026-68669 (28 Des 2026, via search). Jangan anggap ada PoC.
- CVE-2026-68600 DA integer overflow (7 Des 2026): chip list cuplikan MT6781/MT6789/MT6835... tanpa MT6833; aggregator: no public PoC. URL: https://cve.now/CVE-2026-68600 (28 Des 2026, via search).

### XDA
- Thread Infinix Note 30 5G X6711 MT6833 red-state (21 Sep 2024, Moli dibuka): OP sembuh via AMT (berbayar); poster P661N: MTK Auth Bypass/SP Flash/MTK Bypass Utility/MTKClient semua gagal berminggu-minggu; "only AMT Tool can fix it" (klaim poster); saran rent tool <$5. URL: https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/post-89728209 (28 Des 2026).
- XDA auth bypass utility thread: kamakiri-based, daftar SoC termasuk mt6833 — tapi itu bypass SLA/DAA di BROM untuk device yang bisa masuk BROM; bukan bukti P661N Transsion bisa. URL: https://xdaforums.com/t/mod-dev-mediatek-mtk-auth-bypass-sla-daa-utility.4232377/page-13 (28 Des 2026, via search).
- Thread P661N lain (vbmeta/boot request, TWRP touch, root lagi sesudah red-state 29 Okt 2025): tidak ada metode free unbrick terdokumentasi; yang "got it back fixed" tidak menjelaskan cara free-nya di cuplikan. URL: https://xdaforums.com/t/i-want-a-vbmeta-img-and-boot-img-for-itel-p55-5g.4737042/ (28 Des 2026, via search).

### Hovatek
- Thread permintaan DA/auth P661N 7 Feb 2025 (Moli dibuka): red state, SP Flash 0xC0060003, MTK Auth Bypass V30 "Disable SLA and DAA Error" + "ACK a0 != a0", mtkclient "Couldn't get device configuration". URL: https://www.hovatek.com/forum/thread-48005.html (28 Des 2026). Log gagal asli, bukan sukses.
- Thread flashing P661N (update Feb 2026): firmware V446/V612, ROM2Box diklaim bypass tapi member: "Old stuffs, don't work on 2024 security patch and above"; peringatan >2024 patch unlock tool gagal, perlu auth server/kredit TSM/TFM (klaim member). URL: https://www.hovatek.com/forum/post-251387.html dan https://www.hovatek.com/forum/post-251304.html (28 Des 2026, via search).
- Blog Hovatek Tecno Pop 7 Pro MT6761: mtkclient payload sukses di chip lama SLA-off; penulis sendiri bilang Transsion recent butuh Auth lokal/remote ala paid tool/Carlcare. URL: https://www.hovatek.com/blog/my-experience-unbricking-a-dead-boot-tecno-pop-7-pro-bf7/ (28 Des 2026, via search). Bukan bukti untuk MT6833.
- Koleksi firmware Hovatek P661N: signed/factory, flash via paid tool PAC. URL: https://www.hovatek.com/forum/thread-49811.html (28 Des 2026, via search).

### Arsip web
- Satu-satunya arsip relevan yang muncul: web.archive.org snapshot PR mtkclient Carbonara #1558 (14 Jan 2026), dirujuk blog R0rt1z2. URL: https://web.archive.org/web/20260114133700/https://github.com/bkerler/mtkclient/pull/1558 — dibuka via Moli 28 Des 2026: hasil kosong/grep nol (Moli gagal render arsip GitHub). Fallback: cuplikan search + blog primer; TIDAK dialihkan ke Chromium (subagent tanpa live browser; bukan kebutuhan login/CAPTCHA). Celah tercatat.
- Query arsip lain tidak memunculkan snapshot DA/auth P661N atau tool free yang hilang.

### Klaim tool berbayar Des 2026 (label klaim, tidak diuji, tidak diunduh)
- TFM Tool Pro 4.3.0 (22-23 Des 2026): klaim Heapbait+Pesto untuk MT6858/MT6899/MT6989 + "try other MTK model", No Authentication + Force Detect Preloader. P661N/MT6833 tidak disebut. URL: https://www.techbydeepak.com/2026/12/tfm-multitool-pro-v430-released-added.html (28 Des 2026, via search).
- AMT v1.3.6.7 (27 Des 2026, klaim blog GSM): 13 auth server termasuk Infinix/Tecno/Itel MTK Auth; kredit/lisensi. URL: https://gsm24h.com/blog/amt-tool-v1-3-6-7-download-guide (28 Des 2026, via search).
- HalabTech/TechSaft: P661N AUTH didukung AMT/TFM/TSM (klaim daftar dukungan). URL: https://news.halabtech.com/itel-p55-5g-auth-p661n-en-2026-02/ (28 Des 2026, via search).
- Phoenix klaim free Transsion flash termasuk P661N (blog crack tools, tidak dibuka/diunduh, tidak terverifikasi; bertentangan dengan catatan user Phoenix butuh kredit). URL dicatat saja: https://crackgsmtools.blogspot.com/2025/12/phoenix-service-tool-v810-latest.html (28 Des 2026, via search). Jangan jadikan dasar vonis.

## Log query (18 query, 4 putaran)
Putaran 1 (inti): "P661N itel P55 5G brom preloader auth github"; "MT6833 SLA EMSG Transsion DA auth"; "kamakiri MT6833 mtkclient"; "carbonara heapbait pesto fenrir kaeru MediaTek exploit"; "mtkclient Transsion auth SLA".
Putaran 2 (situs): "penumbra MT6833 DA V5 Transsion"; "site:github.com P661N"; "site:xdaforums.com itel P55 5G P661N brick"; "site:hovatek.com P661N DA auth file"; "\"pesto\" MediaTek DA exploit penumbra carbonara".
Putaran 3 (penajaman): "\"MT6833\" \"EMSG\" OR \"SLA\" github mtkclient issue" (EMSG: nol hasil relevan — istilah EMSG tidak muncul di publik GitHub/XDA/Hovatek pada query ini); "github MediaTek DA exploit December 2026 MT6789 heap"; "\"kaeru\" MediaTek exploit github"; "web.archive.org mtkclient Transsion auth bypass"; "\"P661N\" DA file auth download free".
Putaran 4 (jenuh): "fenrir MediaTek github R0rt1z2 bl2_ext"; "\"pesto\" exploit MediaTek DA2 github"; "itel P55 5G unbrick free December 2026".
Titik jenuh: putaran 4 hanya mengulang fenrir/heapbait/TFM/firmware-SEO yang sudah tercatat; nol sumber primer baru. Berhenti di 18 query.

## Log Moli (browser default, skill dibaca dulu)
Dibuka via Moli fetch markdown (sukses, isi terbaca): penumbra Heapbait, blog R0rt1z2, Hovatek thread-48005, XDA 4694239, penumbra Carbonara, penumbra Kamakiri, penumbra FAQ, GitHub penumbra issue #40. Total 8/9 sukses.
Gagal di Moli: web.archive.org PR #1558 (kosong). Dialihkan ke: cuplikan browser.search + blog primer R0rt1z2. Chromium tidak dipakai (tidak ada login/CAPTCHA/takeover; subagent tidak punya live browser).
Sumber lain dibaca via cuplikan browser.search (discovery), bukan dibuka penuh — ditandai "via search" di atas.

## Statistik cakupan
- Query: 18 dalam 4 putaran. Hasil unik relevan dinilai: ~45 URL. Dibuka penuh via Moli: 8. Via cuplikan search: sisanya.
- GitHub: repo/issue/docs dinilai ~14. XDA: ~6 thread. Hovatek: ~5 thread/blog. Arsip: 1 snapshot relevan (gagal render Moli). Aggregator CVE/tool-claim: ~8.
- Log sukses free P661N asli ditemukan: 0. DA/auth publik terverifikasi: 0. Repo baru Des 2026 relevan langsung: 0 (MT6789 exploit = tidak langsung).

## Celah (belum tertutup jalur C)
1. GitHub code search login-only / isi repo MT6789 exploit asal tidak dibuka (hanya README via Sploitus); repo asal persisnya belum teridentifikasi dari cuplikan.
2. mtkclient issue #1224 dan PR Carbonara #1558 tidak terbaca penuh (arsip gagal di Moli).
3. Bulletin primer MediaTek Des 2026 untuk CVE-2026-68669/68600 belum dibuka di jalur ini.
4. "Pesto" mungkin nama internal TFM untuk varian heapbait/carbonara V5 (klaim Xiaomi V5 free 8 Des 2026) — tidak ada kode/dok publik; tidak bisa diverifikasi tanpa tool berbayar (dilarang batasan).
5. Forum tertutup/Telegram/Discord, bahasa non-Inggris/Indonesia, dan file di hosting premium tidak dicakup — sesuai batasan read-only publik.
6. Apakah DA stok P661N (dari firmware sah) + penumbra Carbonara V5 pernah dicoba siapa pun: tidak ada log publik; ini celah eksperimen, bukan celah pencarian.

## Inferensi akhir
Pintu yang terkunci bukan silikon (MT6833 Xiaomi bisa kamakiri; MT6833 ada di daftar bypass lama) melainkan kombinasi Transsion: preloader tidak mau jatuh ke BROM + DA/SLA remote-auth. Semua exploit publik 2025-2026 yang jalan (carbonara/heapbait/fenrir/sprig/kaeru/MT6789-DA1) butuh salah satu dari: sudah BROM, DA sah yang rentan, atau seccfg unlocked — target tidak punya ketiganya secara terbukti. Sampai ada log P661N asli atau DA/auth terverifikasi, vonis free-unbrick publik = belum ada. Keyakinan tinggi dalam cakupan ini; bukan klaim 100% internet.
