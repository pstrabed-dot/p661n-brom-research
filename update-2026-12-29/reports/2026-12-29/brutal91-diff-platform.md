# Brutal91 — Sudut E: diff varian firmware MT6833 + sisir platform semua jalur (30 Des 2026)

Cek lokal + publik 30 Des 2026 19:00–19:01 WIB (primer web
crawl 12:01 UTC = 19:01 WIB). Tanpa unduh exe/paket, tanpa
login/beli/kirim, HP tidak disentuh, tanpa PoC/payload.
Bahan lokal dibaca: `~/memory/topics/aio-hardbrick.md`,
`brutal84-korpus-era-g.md`, `brutal90-platform.md`
(cutoff ±15:53 WIB), `brutal28-preloader-build.md`,
`brutal29-samsung-dispatcher.md`,
`diff-preloader-samsung-p661n.md`,
`brutal29-da-generasi-diff.md`, `paket-b-fw/`
(Samsung A14 5G A146PXXSMEZK1). Label: **[LOKAL]** dihitung
ulang sesi ini, **[PRIMER]** dibuka langsung sesi ini,
**[KLAIM]** vendor/blog tanpa log sesi, **[LOG]** log
perangkat, **[AGREGATOR]** indeks pihak ketiga.

## Vonis

**Nol material pengubah keputusan. Δ probabilitas 0.**
Diff lokal mengonfirmasi ulang (bukan temuan baru):
TXWIN/EP0 tidak berubah P661N 20250106 → Samsung A146P
20261117, tidak ada bounds check/clamp baru yang terukur,
dispatcher Samsung 2026 justru terpangkas 24→8 cmd, DA
2023→2024 adalah hardening pasca-SLA bukan gerbang baru.
Platform: lead UMT UltimateMTK v3.2 (3 Mar 2026) nyata
sebagai klaim rilis, tapi syaratnya test-point (hardware,
ditolak user untuk kasus ini) + dongle berbayar + model
teruji Oppo A79/F27 Pro+ saja — bukan jalur free software
P661N. TXWIN repo tidak berubah (7 commit, `64fad05…`).
Bulletin Jan 2027 tetap 404. Oppo A79: listing OTA
15.0.0.2200 terindeks 17 Des 2026, tapi level patch
keamanan + isi preloader-nya tidak terverifikasi —
bukan bahan diff pasca-patch ALPS11059162. Nol PoC/
patch-diff CVE-2026-68669 pihak lain, nol log pid_0003
MT6833 Transsion.

## 1. Diff lokal — verifikasi ulang sesi ini [LOKAL]

Hash dihitung ulang, cocok persis ledger:

| Bahan | Ukuran | sha256 | Build |
|---|---:|---|---|
| P661N `preloader_b_143_8ysh.img` | 4.194.304 | `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9` | `20250106-150845` @0x5532a |
| Samsung A146P EZK1 `paket-b-fw/preloader_a146p_ezk1.img` | 4.194.304 | `b53cfdc4f86a93642d89cfd86c20866fe65dd3b3be73f70b5f68e9604cf58031` | `20261117-103315` @0x52b02 |
| DA kontainer 2023 `MT6833_1.bin` | 765.552 | `3d3b463eba3a01d7e97d674c9c5ba25aeebc0331d0d5e65db2a42e4d9e23ad91` | generasi 2023 |
| DA kontainer 2024 `MT6833_2.bin` | 771.152 | `fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02` | generasi 2024 |

Hitungan literal/string sesi ini (kedua preloader):

- `ALPS11059162`: **0 / 0**. `CVE-2026-68669`: **0 / 0**.
  String patch ID tidak ada di binary mana pun — absennya
  bukan bukti patch ada/tidak (patch ID memang tidak
  wajib tertanam), hanya menutup jalur "cari string".
- `usbdl_vfy_da`: 1 / 1 (P661N @0x50a71, A146P @0x4e721).
- Literal FIFO MUSB identik hitungannya: `0x11200018` 1/1,
  `0x11200020` 1/1, `0x11200012` 7/7, `0x11200016` 3/3 —
  handler EP0/RX satu lineage, sejalan brutal28 §2 /
  brutal29 §4.
- Literal validator SRAM `0x11F10000`: 1 / **0**; magic
  oracle `0x08825252`: 1 / **0**; string `proinfo`: 13 /
  **0** — permukaan cmd memori/PMIC/storage memang dicabut
  dari dispatcher A146P (brutal29 §1), bukan disembunyikan.
- Literal tujuan DA `0x40200000`: 2 / 2 — gerbang D7→D5
  sekelas (brutal29 §3).

Kesimpulan diff (menggabungkan hitungan sesi ini +
diff fungsi brutal28/29/diff-preloader, tidak diulang
penuh): 552/656 fungsi identik mnemonic, nol bounds
check baru di fungsi permukaan host terpetakan, region
RX byte-ident 0,947 cmp 47 vs 48, poll cmp 17=17,
GET_DESCRIPTOR string OOB masih ada di A146P. Build
Samsung 20261117 kemungkinan belum memuat ALPS11059162
(inferensi keyakinan sedang, diff-preloader) — ia
kontrol negatif, bukan peta patch. Tidak ada build
Transsion MT6833 kedua lokal (brutal28 §1); korpus
listing 25 build/5 model, signer K2 terverifikasi
berhenti 19 Feb 2025, nol sampel isi sesudahnya
(brutal84) — sudut E tidak menambah sampel isi.

DA 2023 vs 2024 [LOKAL string + brutal29-A]: string
`check_rpmb_key_status` 2→0, `set_meta_boot_flag` 1→0,
`read_register`/`set_register_value` tetap ada sebagai
string tapi handler tidak didaftarkan di 2024. Pra-SLA
DA2 identik 7 entri; ekstra 2023 semua pasca-SLA;
2 bounds check baru 2024 (write_otp, set_rsc_info)
pasca-SLA. Jadi tidak ada varian DA lokal yang membuka
pra-auth, dan tidak ada bounds-check TXWIN/EP0 di DA
(kelas bug-nya di preloader, bukan DA).

## 2. UMT UltimateMTK v3.2 — lead test-point Mar 2026

- **[KLAIM rilis, primer sindikasi dibuka 19:01 WIB]**
  GsmMeta (published 2026-03-04, updated 2026-12-30):
  "[03-03-2026] UMTv2/UMT Pro UltimateMTK v3.2 — New
  BROM Exploit for MT6833 & MT6877", syarat valid
  preloader + test point benar, lepas TP saat BROM
  terdeteksi, jangan short GND; model teruji Oppo A79
  5G (CPH2553) + F27 Pro+ 5G (CPH2643), preloader
  termasuk paket; force BROM mungkin gagal di security
  baru, pakai TP. Dongle/box UMT wajib (card manager).
  https://gsmmeta.com/news/umt-mtk-v32-released-03-03-2026-download-link
- Koroborasi sekelas: Telegram publik UMT Dongle
  (crawl 42 hari lalu) teks rilis sama; Facebook publik
  4–7 Mar 2026 tiga post grafis rilis sama (satu varian
  menyebut A78 5G CPH2653 — inkonsistensi sindikasi,
  bukan log). YouTube: v3.3 "enhanced BROM exploit
  MT6877/MT6833" (293 hari lalu) — klaim video, tanpa
  log sesi P661N/Transsion yang bisa diverifikasi dari
  metadata. Exe tidak diunduh (larangan tugas + dongle).
  https://telegram.me/s/umtdongle
  https://www.youtube.com/watch?v=m3Tin7coDpQ
- **Kenapa tidak mengubah keputusan:** (a) masuknya via
  test-point = hardware, user menolak jalur hardware
  untuk kasus ini (aio-hardbrick); (b) berbayar dongle,
  bukan free; (c) model teruji Oppo, nol log
  P661N/itel/Infinix/Tecno MT6833, nol log pid_0003
  Transsion; (d) "BROM exploit" di sini sesudah TP
  parkir BROM — tidak menjawab gerbang 1 (masuk BROM
  tanpa bongkar) maupun SLA DA2 Transsion. Kelasnya
  sama ledger lama: klaim vendor berbayar belum terbukti
  untuk P661N. Yang akan mengubah kelas: log sesi
  Transsion MT6833 pid_0003 + operasi tulis sukses
  tanpa TP/dongle — tidak ditemukan.

## 3. TXWIN repo + CVE-2026-68669

- **[PRIMER 19:01 WIB]** `kasnria001/mtk_preloader_txwin_exploit`:
  commits **7**, stars 10, forks 5, releases 0, commit
  `64fad050e28d38d39b481482a6b23ecdaaded87d`, dibuat
  2026-11-26 — persis brutal90, nol commit/fork/issue
  baru terindeks. README tetap klaim V5 TX-pointer /
  V6 EP-struct, syarat High-Speed 0x200/paket, tanpa
  target MT6833/P661N bernama. Zip di repo tidak diunduh.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[AGREGATOR]** CVE-2026-68669: preloader OOB write
  missing bounds check, Patch ALPS11059162 / MSV-8112,
  MT6833 termasuk, published 7 Des 2026, fixed version
  tidak terdaftar, "no GitHub PoC", SSVC exploitation
  none, bukan KEV. Nol patch-diff pihak lain.
  https://www.patchcve.com/reference/cve/CVE-2026-68669
  https://feedly.com/cve/CVE-2026-68669

## 4. Bulletin Jan 2027

- **[PRIMER 19:01 WIB]** `https://www.mediatek.com/product-security-bulletin/january-2027`
  → **HTTP 404**. Query bulletin Jan 2027: hasil teratas
  tetap Desember 2026 (published 2026-12-07). Slug pola
  bulan; slug beda bisa terlewat (pengecualian).

## 5. Oppo A79 patch Des 2026

- **[PRIMER 19:01 WIB]** ROMProvider CPH2553: versi
  teratas `CPH2553_15.0.0.2200(EX01)`, updated
  **17 Des 2026**, OTA 5.223,83 MB, region in, MD5
  `ea30d48fe2f0de9f8f98c65320e16115`. Query versi persis
  + security patch: nol sumber menyebut level patch-nya.
  Tanggal listing ≠ patch Des 2026, dan OTA Oppo tidak
  membuktikan preloader ikut diperbarui/berisi
  ALPS11059162. Paket tidak diunduh.
  https://romprovider.com/firmware/oppo/CPH2553/
- **[LOG/KLAIM tool, pra-Des patch]** Facebook publik:
  TSM 14 Des 2026 log A79 CPH2557 patch **2026-11-01**
  build 30 Okt 2026; 11 Des patch 2026-09-01; GMT
  4 Des "September 2026 Security Patch". AMT v1.3.6.7
  (14 Des), Cheetah 10 Des, EFT 7 Des: klaim support
  MT6833 BETA/new security — semua ledger brutal90,
  nol paket patch Des, nol preloader terambil.
  https://cheetah-tool.com/updates/10/377

## 6. Platform lain: XDA / Reddit / YouTube / Facebook

Query sesi ini (±19:00–19:01 WIB): XDA MT6833
BROM/TXWIN/P661N, Reddit MT6833 BROM/itel P55,
YouTube UMT v3.2, Facebook MT6833 preloader exploit
Transsion, `"pid_0003" MT6833 itel Infinix Tecno`.

- **XDA:** hasil lama semua — kamakiri/bypass_utility
  (2021, MT6833 terdaftar), Redmi Note 10 5G, Infinix
  X6711 brick (jawaban: Transsion pasca-2023 terkunci
  preloader, crash gagal), Samsung A22 5G test-point.
  Nol TXWIN, nol P661N, nol metode baru.
  https://xdaforums.com/t/mod-dev-mediatek-mtk-auth-bypass-sla-daa-utility.4232377
  https://xdaforums.com/t/bricked-infinix-note-30-5g-after-flashing-twrp-and-gsi-cant-install-mtk-drivers.4718286/
- **Reddit:** nol hasil query persis.
- **YouTube:** UMT v3.3 klaim (§2), MRST/UnlockTool/AMT
  klaim generik MT6833 — nol log Transsion pid_0003,
  nol TXWIN bernama. Komentar tak terindeks = pengecualian.
- **Facebook publik:** MDMFixTool 24 Des "World First
  MT6833 Preloader Mode" Tecno/Infinix/itel + AHTOOLS
  18 Des — keduanya sudah ledger (brutal platform
  sebelumnya), klaim grafis tanpa log sesi; nol post
  baru sesudah cutoff brutal90 yang terindeks sesi ini.
  https://www.facebook.com/permalink.php?story_fbid=pfbid02sLCxpQPPf1tb23565Fqu7aP8TUCCdurCV5ajWKkoCjeM4fJRjvQNmhqSWVdznDDBl&id=61596352569556
- **pid_0003:** log yang ditemukan Xiaomi evergo/Redmi
  Note 10 5G (UMT v1.1 Jan 2024, Tr Tools) — **[LOG]
  tapi bukan Transsion**, config SLA/DAA beda, tidak
  transferable. Nol log pid_0003 itel/Infinix/Tecno
  MT6833. Panduan generik BROM/test-point = klaim.
  https://forum.gsmhosting.com/vbb/f970/28-01-24-umtv2-umtpro-ultimatemtk2-v1-1-infinix-tecno-itel-preloader-mode-3259702/index2.html

## 7. Pengecualian eksplisit (99%)

(a) Grup privat, menu vendor balik login/kredit/dongle,
komentar YouTube/Facebook tak terindeks tidak disentuh.
(b) Diff sesi ini level hash/literal/string + mengutip
diff fungsi brutal28/29; perubahan 1–2 instruksi clamp
via register di fungsi tak terpetakan bisa terlewat —
klaim "nol bounds check baru" sekuat metode itu.
(c) Bulletin Jan 2027 slug pola bulan saja.
(d) Listing Oppo A79 15.0.0.2200 bisa saja berisi patch
Des tanpa terindeks levelnya — yang divonis hanya
"bukan bahan diff terverifikasi", bukan "patch tidak ada".
(e) UMT v3.2 bisa saja bekerja di Oppo via TP; vonis
hanya soal transfer ke P661N free-software.
(f) Salinan web crawl bisa tertinggal dari keadaan
sebenarnya menit-menit terakhir.

**Vonis akhir brutal91: sudut E tuntas tanpa material
pengubah keputusan — diff P661N 20250106 vs Samsung
A146P 20261117 vs DA 2023/2024 mengonfirmasi TXWIN/EP0
tanpa clamp baru, dispatcher menyempit, hardening DA
pasca-SLA; UMT v3.2 = test-point+dongle+Oppo-teruji,
bukan jalur free P661N; TXWIN repo diam di 7 commit
`64fad05…`; bulletin Jan 2027 404; Oppo A79 listing
17 Des 2026 tanpa level patch/isi preloader
terverifikasi; nol PoC/patch-diff CVE-2026-68669, nol
log pid_0003 Transsion di web/GitHub/XDA/Reddit/
YouTube/Facebook publik per 30 Des 2026 19:01 WIB.
Pantau hanya bila berubah: commit TXWIN, bulletin
Jan 2027, build MT6833 terbukti pasca-ALPS11059162
(preloader terambil), log pid_0003 Transsion, log
sesi UMT/MDMFixTool/AHTOOLS di Transsion MT6833.**
