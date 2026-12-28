# Bedah Semua Jalur — BROM / Free Unbrick Itel P55 5G P661N
Tanggal: 28 Des 2026 malam WIB. Koordinator + 13 investigator paralel independen.
Kondisi acuan: UBL off, layar hitam, preloader PID 0x2000 hidup, fastboot tidak masuk,
DA stok lolos DAA+sync, config 0x5 (SBC+DAA aktif, SLA preloader nonaktif), DA2 SLA aktif.
Batasan yang dipatuhi: offline/read-only, HP tidak disentuh, tidak flash/tulis, tidak hubungi
siapa pun, tidak beli kredit, tidak bypass lisensi/paywall/privat, hardware/test point dikecualikan.
Laporan per jalur: hidden_files/bedah-28des/jalur-*.md (13 file, total 200.684 byte).

## Vonis ringkas
Tidak ada jalur free unbrick yang terbukti hari ini. Satu vonis lama GUGUR besar
(restore stok 65–70%), beberapa vonis mati menguat, dan ada satu lead baru offline
(parser EMI DA1) yang belum dibedah tuntas. Keyakinan tinggi untuk ruang publik
terindeks + biner lokal yang dibedah; bukan klaim mustahil mutlak, bukan klaim 100% internet.

## Tabel semua jalur
| # | Jalur | Status | Bukti kunci | Gerbang tersisa | Uji penentu termurah | Risiko |
|---|-------|--------|-------------|-----------------|----------------------|--------|
| 1 | DA1 tabel perintah + DA2 pra-sla_verify + sig ekor DA2 | MATI sbg bypass pra-auth (tinggi) | DA terbukti MT6833_2.bin fd05df0a…; DA1 22 entry unconditional VA 0x20A018, tanpa write/read storage; sram_write_test mati konstanta feature_enable=0; ctrl_ram_test terclamp 0x233FA4; transport DA2 FUN_4000729C clamp 0x400072DA–F0 → 0xC0010006 payload tak dibaca; sig ekor DA2 0x100B tidak diverifikasi siapa pun, pengunci = hash code DA2 d9556aff… di DA1 off 0x3B740 | Parser EMI cmd_init_dram: baca *(buf+0x6C), parser (buf+0x70,…,len-0x70) tanpa cek len≥0x70 = OOB read heap + underflow argumen, eksploitasi belum dibedah; low-level USB FUN_400127F8 belum dibedah | Bedah statis parser EMI offline di biner sama | Nol (offline). Temuan operasional: gagal SLA melatch sesi → satu percobaan SLA per sesi DA2 |
| 2 | Force-BROM assert handler | NYATA di kode, JANGAN eksekusi (struktur tinggi, perilaku unit tidak tahu) | Dump preloader 0a8b7957…; force-check VA 0x23cd80, caller tunggal fatal handler 0x235df4; key1=VolDown (DTBO c9afc285… <115 114>); timing sampling state t0/t+1500/t+3000ms; yang dinolkan 0x800B header UFS_BOOT saja, GFH/kode utuh; flag handshake kemungkinan selalu 0 di build ini (setter tak ditemukan, enumerasi tak menyentuhnya) | Assert tercapai di unit?; is_BR runtime unit; cabang nama partisi "preloader" 0x2347e8; fallback slot vs parkir BROM 0x0003; DA/auth sesudah BROM | Watcher PID pasif tanpa handshake; probe read-only (lihat jalur 6); scan offline setter flag | Satu arah destruktif; cabang terburuk lebih buruk dari sekarang |
| 3 | Nolkan header preloader via DA stok | TANPA SLA: mati. SLA lolos: erase DIIZINKAN tapi membakar jalan pulang (tinggi, kode) | Tabel policy DA2 0x65FB0: dl_forbidden tidak pernah 1; cmd_format_partition 0x5304 lolos cek, UFS 0x30 tidak di-skip; skip-erase preloader dimatikan konstanta 0 di 0x4AA0C; tulis nol ditolak img_auth 0x4E56; cmd_download verifikasi sebelum erase 0x8F7A–0x90CE | SLA itu sendiri; pemetaan nama/section preloader GPT; perilaku boot sesudah header hilang | Read-only saja; uji erase tidak disarankan (hasil diramalkan kode, tak bisa dibatalkan sesudah reboot) | Kehilangan satu-satunya pintu DA terbukti |
| 4 | EMSG/SLA replay | BUKAN gratis: bayar-sekali-lalu-permanen-seunit (mekanisme tinggi, praktik sedang) | DA2 region 484627c1…; modulus SLA 0x4FF38 RSA-2048 exp 65537; challenge sla_get_random 0x10974; sla_verify 0x10A4C tidak pernah membaca random; ikatan hanya HRID[0:8]; tanpa nonce/expiry/counter/lockout | EMSG unit target pernah diterbitkan + tertangkap sisi host; replay belum uji perangkat; satu percobaan SLA per sesi (jalur 1) | Bila EMSG ada: satu sesi read-only 0x40013 → EMSG lama → cek SLA PASS | EMSG = kredensial bearer seunit; jangan beli kredit hanya buat uji |
| 5 | Klaster CVE | BELUM TERBUKTI, tanpa PoC terverifikasi (per CVE di bawah) | 24 bulletin MediaTek Jan 2025–Des 2026 + API NVD/CVE.org 8/8 dibuka langsung 28 Des 2026; MT6833 eksplisit 8/8; SSVC exploitation=none 8/8 | Fungsi/input persis tak dibuka MediaTek; status patch build/DA unit tak diketahui | Bedah offline fungsi kandidat di DA/preloader lokal (diff versi tambalan) | Nol offline |
| 6 | Restore set stok koheren via DA stok | VONIS LAMA 65–70% GUGUR sbg free; full-free ±10–18%, eksekusi gratis tanpa EMSG ±3–8%, bila tulis sah didapat set koheren hidup ±45–60% | Dua SLA: config 0x5 = SLA preloader nonaktif, tapi DA2 internal SLA_ENABLED_STATUS=1, perintah partisi hanya terdaftar sesudah sla_verify, baca pra-auth balas 0xC0010003; DA2 patch mati hash DA1 0xC0070004. Tulis AUP tak terbukti commit (tanpa log/readback, string suksesnya terbukti bohong) | Akses tulis sah (EMSG/auth server); versi terakhir jalan unit tak diketahui; log AUP tak ada | Tahap 0a: kumpulkan log AUP offline + satu sesi probe 0x40016 & satu probe baca (0xC0010003 = gerbang tertutup final). Nol tulis, nol kredit | Tulis: metadata misc/GPT sedang-tinggi; preloader dicentang terlarang percobaan pertama; nvram/Format All terlarang permanen |
| 7 | Kamakiri2/AIO + Carbonara/Heapbait/Fenrir/Kaeru/Penumbra | Kamakiri2 terbangun tapi BROM≠unbrick; sisanya MATI (tinggi) | AIO v1.4.18 0bff3673…; payload 612B 92159054… SRAM 0x100A00; DA1 pasangan ca053daf…; DA2 patch 0x10A4C; TAPI dasession.c:14 tidak ada writeData/formatFlash — jalur tulis belum dibangun. Carbonara boot_to 0x0020233C paksa 0x40000000; Heapbait V6 vs P661N V5; Fenrir/Kaeru butuh UBL; Penumbra DA stok tanpa auth + DA ARB | Nol log BROM 0x0003 P661N; seluruh rantai pasca-BROM belum dieksekusi; jalur tulis AIO belum ada | Bila donor/BROM ada: sesi read-only berjenjang berhenti di gagal pertama. Offline: bangun jalur tulis AIO | Hang BROM pulih power cycle; tulisan hanya SRAM pada uji read-only |
| 8 | Sapuan web + saturasi A–D | Tidak ada log sukses free asli; tidak mengubah vonis (tinggi, cakupan terukur) | UnlockTool 2026.12.22/.27 Preloader Auth MT6835/MT6765/MT6768 — MT6833 dilewati; TSM/Pandora MT6768; AMT auth Transsion Offline dicek langsung 28 Des; Phoenix Des 2026 kredit 2/5 (klaim free V7.0.5 Nov 2025 tak terbukti berlaku); log asli P661N hanya META FRP unit hidup + V1–V4 error | Menu vendor sesudah login, grup privat, database berbayar, konten tak terindeks/terhapus, sukses privat | Pantau rilis vendor (MT6833 disebut?) + status auth; verifikasi klaim Phoenix tanpa login bila kanal publik berubah | Jangan beli kredit AMT (offline); klaim vendor ≠ log |
| 9 | Parser cert2 CVE-2025-20730 + LK editan | Bukan obat matot; asuransi HP sehat UBL ( ±90%) | Dump 0a8b7957… string img_auth_required 0x57a2f; emulasi lama first-OID-wins 0x24a6a4/memcmp 0x24a186; argumen dominasi: skenario butuh-tulis mensyaratkan gerbang DA/SLA yang sama dgn restore stok dan didominasi total; skenario tanpa-tulis bukan sumbangan cert2 | Uji donor cert2 belum ada; mekanisme LK lolos belum dibedah | Petakan pemanggil part_load offline; Tahap 0a jalur 6 | Flash patch tanpa hash cocok+backup+jalan balik; update preloader menutup celah |

## Detail CVE (jalur 5, sumber primer dibuka 28 Des 2026)
- CVE-2024-20141 (V5 DA CWE-123, ALPS09291402) & CVE-2024-20142 (V5 DA CWE-787,
  ALPS09291406): kandidat device utama, belum terbukti, tanpa PoC.
- CVE-2025-20639/20641/20642: BARU turun peringkat — Patch ID bersama klaster
  Flash Tool / AV:L → condong sisi host PC (inferensi, sedang).
- CVE-2026-68669 (preloader CWE-787, ALPS11059162): prasyarat terkuat
  (physical, no priv, UI tidak perlu), fungsi/input tak diketahui, klaim PoC
  agregator bertentangan/tidak terverifikasi.
- CVE-2025-20696 (DA CWE-787): bersyarat DA rentan jalan, protokol tak disebut primer.
- CVE-2025-20730: syarat System terkonfirmasi primer; bukan obat matot.
- Tanggal bulletin ≠ status patch: OEM dinotifikasi ≥2 bulan sebelum publikasi,
  build 20250106 tidak otomatis pra-patch. Sapuan 24 bulletin: tidak ada CVE
  tulis preloader/DA MT6833 baru.

## Temuan BARU yang mengubah vonis lama
1. **Restore stok 65–70% gugur** (jalur 6): premis "SLA inactive → tulis terbuka"
   salah; DA2 SLA internal aktif, baca pra-auth pun tertutup. Repo brom-research
   basi di titik ini. Ini perubahan terbesar malam ini.
2. **Lead baru: parser EMI DA1** (jalur 1) OOB read/underflow tanpa cek len≥0x70 —
   belum dibedah eksploitasinya, jangan diklaim celah, tapi ini satu-satunya
   permukaan pra-auth yang belum tertutup vonis.
3. Satu percobaan SLA per sesi DA2 (latch gagal) — replay EMSG harus sekali jalan.
4. Erase preloader sesudah SLA diizinkan kode (dl_forbidden kosong) — menjelaskan
   klaim AMT, tapi membakar jalan pulang.
5. Force-BROM: timing sampling state, flag handshake kemungkinan selalu 0,
   yang dinolkan hanya header UFS_BOOT.
6. EMSG terikat HRID[0:8] saja. CVE 20639/41/42 condong host.
7. Web Des 2026: gelombang Preloader Auth vendor melewati MT6833 terus
   (MT6768→MT6835→MT6765); AMT offline; Phoenix tidak free lagi menurut kanal resmi.
8. Kamakiri2: sesudah BROM pun AIO belum punya jalur tulis sama sekali.

## Cakupan internet (eksplisit, bisa diaudit — BUKAN klaim 100% internet)
Tanggal akses semua: 28 Des 2026. Browser utama Moli (skill moli-browser dibaca
investigator web); Chromium cloud tidak dipakai (tidak ada login/CAPTCHA yang
dikerjakan); kegagalan Moli dicatat per jalur dan dialihkan ke fetch teks/snippet.
- Jalur 5 CVE: 24/24 bulletin MediaTek Jan 2025–Des 2026 via Moli
  (mediatek.com/product-security-bulletin/<bulan>); corp.mediatek.com timeout →
  varian www sukses. NVD halaman JS "Loading" di Moli → API primer NVD
  (services.nvd.nist.gov) + CVE.org (cveawg.mitre.org) 8/8 HTTP 200.
  Celah lama NVD/CVE.org tidak dibuka langsung: TERTUTUP.
- Jalur 8 utama: 12 query EN + 2 ID + RU + ZH; Moli OK: AMT resmi, Penumbra/
  mtkclient releases, PinoyTechnician, Phoenix Telegram; mobilediagram timeout
  di Moli → fallback fetch teks.
- Saturasi A (EN/ID/ES): 25 query, 5 putaran, ±130 snippet; jenuh putaran 4–5
  (hasil berulang penuh). Moli 7/7 halaman sukses (Hovatek, XDA, t.me Phoenix,
  KunTool, NCUnlock).
- Saturasi B (RU/ZH/GSM): 19 query, 4 putaran; jenuh putaran 4. Moli 9 percobaan:
  sukses Hovatek/romprovider/techsaft/kuntool sebagian; gagal 4pda SSL EOF,
  GSM-Hosting Cloudflare, CSDN markdown kosong, gsm6 timeout → snippet saja.
- Saturasi C (GitHub/XDA/Hovatek/arsip): 18 query, 4 putaran, ±45 URL dinilai;
  jenuh putaran 4. Moli 8/9 sukses; web.archive.org kosong di Moli → snippet+blog primer.
- Saturasi D (14 vendor + TSM, YouTube/Telegram/FB publik, firmware): 26 query
  (EN19 ID5 RU1 ZH1); jenuh putaran konfirmasi terakhir. Moli 4 sukses,
  3 timeout stylesheet → snippet indeks.
- Total terukur: ±104 query pencarian 5 bahasa (EN/ID/ES/RU/ZH) + 24 bulletin
  primer + 16 panggilan API CVE/NVD + puluhan halaman dibuka via Moli.
  Kata kunci: P661N, itel P55 5G, MT6833 Transsion, preloader auth bypass, SLA,
  DA auth, BROM 0003, force brom, kamakiri, carbonara, heapbait, pesto, fenrir,
  kaeru, EMSG, test point, unbrick, dead boot, matot, раскирпичить, прошивка,
  救砖, 线刷, 传音 SLA 授权, desbrickear, dll (log lengkap per file jalur).
- Celah tak terjangkau (dicatat, tidak ditembus): grup/forum privat teknisi,
  menu & daftar model vendor sesudah login, database berbayar (Borneo bitmap,
  firmware premium), unduhan CSDN, konten tak terindeks/terhapus, sukses privat
  tanpa log publik, isi DA/auth paket FW V660 premium, status live auth server
  tanpa akun. Karena celah ini ada, klaim literal "100% internet" tidak ditulis;
  yang diklaim: sapuan publik terindeks sampai jenuh di tiap klaster bahasa/sumber.

## Urutan langkah berikutnya paling masuk akal
1. Offline nol risiko: bedah parser EMI cmd_init_dram + low-level USB DA1
   (lead baru jalur 1); diff DA/preloader versi tambalan untuk kandidat CVE
   20141/20142/68669.
2. Offline: bangun jalur tulis AIO pasca-Kamakiri2 (sekarang belum ada) +
   harness, supaya BROM tercapai suatu hari tidak mentok lagi.
3. Read-only di unit (butuh persetujuan pemilik unit, di luar investigasi ini):
   Tahap 0a probe 0x40016 + probe baca, watcher PID pasif, kumpulkan log AUP.
4. Pantau vendor: MT6833 masuk gelombang Preloader Auth? AMT auth online lagi?
   Phoenix free claim berubah? Jangan beli kredit sebelum status terbukti.
5. Bila suatu hari bayar auth sekali untuk unit ini: tangkap EMSG (replay
   permanen seunit, satu percobaan per sesi) + restore set koheren syarat jalur 6.
6. Force-BROM/erase preloader: hanya keputusan sadar mengorbankan unit atau
   donor identik; bukan langkah berikutnya.
