# Brutal10 — sisir ulang platform P661N/MT6833 (29 Des 2026)

Web publik saja, tanpa login/beli/pesan/grup privat/sentuh HP/flash/unduh paket.
Unit brick anonim. Cek live 29 Des 2026 ±16:55–17:17 WIB, acuan anti-ulang
`brutal8-platform-lateral.md` (±16:13–16:35 WIB) + `brutal7-platform.md` +
`brutal9-lateral2.md` (V660). Primer dibuka via Moli
kecuali disebut crawl pencarian. Label: **[PRIMER]** dibuka langsung,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** vendor/blog tanpa log uji,
**[AGREGATOR]** indeks/CVE/forum pihak ketiga. Karangan = gugur eksplisit.

Catatan alat: dua fetch Moli (tg.me mirror Mubira, HalabTech V660) gagal/
approval tidak terjawab dalam sesi ini — tidak diulang. Isi keduanya
diambil dari crawl pencarian sesi ini + pembukaan primer brutal9 (HalabTech).
Itu batas cakupan, bukan bukti isi.

## Vonis ringkas

**Tidak berubah. Nol material baru yang menggerakkan vonis sejak brutal8**
(±40 menit sebelumnya; permukaan yang "baru terindeks" semuanya material
lama yang sudah di ledger atau gugur sesudah dibuka). Nol log BROM
0x0003 MT6833 Transsion, nol TXWIN/EP0-overflow baru, nol PoC/patch-diff
CVE-2026-68669 (klaim "1 PoC" cvefeed = repo riset sendiri, gugur),
nol PL-exploit MT6833 Transsion berlog, nol DA/auth bocor baru.
Pembanding Oppo A79 / Samsung A14 tetap pra-patch-Des. OTA P661N:
nol paket OTA terindeks; V660 tetap listing scatter tunggal tanpa
daftar isi publik. Sisa hidup ledger tetap: TXWIN primitif + capture
Phoenix + cek LK fastboot/recovery. Probabilitas unbrick gratis
tidak digeser (±1–2% debat panel).

## 1. GitHub repo/issue/code

- **[PRIMER, Moli 29 Des]** TXWIN `kasnria001/mtk_preloader_txwin_exploit`:
  7 commit, 5 fork, 10 star, root hanya `DogdBypassDAA-rodin(1).zip` +
  README + LICENSE; README overflow pre-handshake `service_interrupts()`
  sama persis. Nol commit/issue/fork pengembangan, nol MT6833.
  https://github.com/kasnria001/mtk_preloader_txwin_exploit
- **[PRIMER, Moli 29 Des]** `Zenofex/SoC-BootROMs`: katalog MediaTek
  tetap 48 image; grep `mt6833` pada halaman ter-fetch = **0 hasil**
  (yang ada mt6789/mt6855/mt6893/mt6895/mt8127 dst). Dump BootROM
  MT6833 tetap tidak ada. https://github.com/Zenofex/SoC-BootROMs
- Query GitHub MT6833 BROM/SLA/DAA 29 Des: hanya repo ledger lama
  (`triath/samsung-mtk-brom-rescue` Samsung, `Jz8Root/xiaomi-hyperos-
  bootloader-unlock` mensyaratkan Kamakiri BROM, `WUNELEZI1/mtkclient-rs`
  tanpa MT6833) + topik `brom` (24 repo, isinya repo-repo itu + generik).
  Nol repo/issue PoC baru.

## 2. CVE-2026-68669 + bulletin MediaTek/vendor

- **[PRIMER, Moli 29 Des]** Bulletin MediaTek Desember 2026: Published
  2026-12-07, **Updated 2026-12-28**; "not aware of any active
  exploitation". Sama brutal8 (versi 2.1, 28 Des). Bulletin Januari
  2027 belum ada.
  https://www.mediatek.com/product-security-bulletin/december-2026
- **[AGREGATOR, konsisten]** Feedly (updated 27 Des): "no evidence that
  a public proof-of-concept exists". PatchCVE/it-sb/vulnerable.now/
  everycve/stack.watch/vuln.today: public exploit none, EPSS ±0,37%
  (28 Des), record berhenti 7 Des. Nol patch diff ALPS11059162.
  https://feedly.com/cve/CVE-2026-68669
- **[KARANGAN agregator — gugur, dibuka primer Moli 29 Des]** cvefeed.io
  mengklaim "1 public PoC/Exploit available at Github" untuk
  CVE-2026-68669; tab Public Exploits-nya menunjuk
  repo riset sendiri, bukan PoC
  exploit. Jangan kutip sebagai PoC. Kelas jebakan sama SOCRadar/
  Vulners brutal6/7. https://cvefeed.io/vuln/detail/CVE-2026-68669

## 3. Log BROM 0x0003 MT6833 Transsion — tetap nol

- Query `"pid_0003" OR "0e8d:0003" MT6833 Infinix Tecno itel` 29 Des:
  kembali blog SEO generik (frpb.in, kuntool — panduan VID:PID, nol log
  perangkat, nol model MT6833 Transsion teruji; frpb.in bahkan
  menaruh 0x0003 di MT6765/68 lama). **[KLAIM generik — gugur.]**
  http://frpb.in/tools/transsion-frp-bypass
  https://kuntool.info/blog/mediatek-brom-mode-guide
- Nol log `vid_0e8d&pid_0003` + HwCode 0989 dari itel/Infinix/Tecno
  MT6833 di semua platform putaran ini.

## 4. XDA / Reddit / Hovatek

- XDA query P661N/X6711 BROM/preloader 29 Des: nol thread/post baru
  soal kasus ini. Yang kembali thread lama chip lain (Nord CE 2
  MT6877 DAA 0x7024 + Carbonara DA 2022, 9 Des; Moto MT6879
  preloader bootloop 0e8d:2000, 13 Des; Redmi 13C testpoint) —
  analog kelas DA-signer, bukan material Transsion MT6833, dan
  Carbonara/HeapBait sudah gugur di ledger untuk config ini.
  https://xdaforums.com/t/how-to-reflash-from-preloader.4812101/#post-90852781
- Reddit: `site:reddit.com MT6833 BROM preloader Infinix Tecno itel
  brick` 29 Des = **no results**. Platform kosong untuk kasus ini.
- Hovatek: tidak ada thread P661N/X6711 baru terindeks; analog
  MT6789 brutal8 §4 dan P661N lama brutal7 tetap acuan terakhir.

## 5. YouTube / Telegram publik / blog teknisi

- YouTube query MT6833 PL-exploit Transsion Des 2026: nol video
  berlog 0x0003/TXWIN; yang terindeks changelog vendor (TSM
  v2026.12.22, 3 hari lalu) + agregator CVE. Deskripsi ≠ log.
- **[KLAIM lama, crawl 29 Des — sudah di ledger brutal5/7]**
  Telegram publik Mubira/MDMFixTool 24 Des: "World First MT6833
  Preloader Mode Added", daftar model MT6833 termasuk X6711 dan
  **P55 5G (P661N)**. Daftar model tanpa log sesi, patch level,
  mode uji, atau hasil flash — kelas klaim vendor yang sama;
  penyebutan P661N eksplisit tidak menaikkan nilai buktinya.
  https://tg.me/mubiraofficial/1803
  https://tg.me/mubiraofficial/1804
- **[KLAIM lama, dibuka primer Moli 29 Des — sudah di ledger
  brutal2/3]** ART v8.0.9.5 (artikel 28 Des): "Transsion MTK
  Without Auth", model baru yang didaftar Infinix Note 50/GT 30
  dan Tecno Camon 40/Pova — **bukan MT6833, bukan P661N/X6711**,
  nol log. GSM6 sendiri menandai klaim vendor belum teruji.
  https://www.techbydeepak.com/2026/12/art-v8095-download-transsion-mtk.html
- Blog SEO/karangan lama (hosbootloader, ToroBoro, flashguidehub
  SWD generik) muncul lagi; sudah digugurkan brutal7/8, jangan kutip.
- Nol channel publik TXWIN/CVE-2026-68669 terindeks. Grup privat
  tidak disentuh.

## 6. Forum Cina / Rusia / SourceForge

- Query Cina (`MT6833 preloader 漏洞 BROM 传音 绕过 SLA`): nol writeup
  Cina baru; kembali GSM6 Inggris, CSDN lama soal MTK-AuthBypass
  V31 chip lama (MT6572–MT6765, mensyaratkan BROM sudah masuk),
  dan repo Xiaomi ledger. Nol 52pojie/Bilibili TXWIN/MT6833.
  https://blog.csdn.net/weixin_32770423/article/details/166076308
- Query Rusia/4PDA: nol hasil 4PDA relevan; kembali UMT v0.6/v0.8
  2023 (PL-exploit Infinix MT6833, tested Smart 7/Pop 7 Pro chip
  lain, peringatan vendor force-BROM/testpoint) + blog generik.
  Nol log BROM/PL MT6833 Transsion.
  https://halabtech.com/umtv2-umtpro-ultimatemtk2-v0-8/
- SourceForge query MT6833/mtkclient/preloader: nol proyek baru;
  hasil teratas repo GitHub ledger + situs generik mtkclient.
  MTKMETAUtilityV92 2023 brutal7 tetap yang terakhir.

## 7. Vendor tool — permukaan sama, kelas sama

- MDMFixTool (24 Des, §5) dan ART v8.0.9.5 (28 Des, §5): klaim
  preloader/no-auth tanpa log Transsion MT6833; sudah di ledger,
  bukan update 28–29 Des yang relevan.
- SharpMTKClient/Chimera/TSM/AMT/Cheetah/UMT: tidak ada changelog
  atau log baru 29 Des terindeks yang menyeberang ke Transsion
  MT6833 (cek brutal8 §7 tetap berdiri). TSM YouTube v2026.12.22
  hanya deskripsi fitur generik.
- **[KLAIM]** knoxwizard/SupportUnlocker 23 Des: "Added Transsion
  MT6789" (RS4 S666LN dkk) — chip lain, daftar model, nol log,
  dan mensyaratkan akun. Bukan MT6833. https://tg.me/supprtgsm/3403

## 8. Pembanding pasca-patch — tetap pra-Des

- **Oppo A79 (CPH2553/2557):** nol paket 15.0.0.21xx / patch Des
  2026 terindeks. **[PRIMER, Moli 29 Des]** OPPO Security Center
  menampilkan paket patch 12/2026 generik (bulletin Android),
  tanpa build A79 bernama; satu OTA manual terindeks berisi
  "November 2026 Android security patch". Daftar dukungan
  Cheetah (10 Des) bukan paket. Vonis brutal7/8 berdiri.
  https://security.oppo.com/en/mend
- **Samsung A14 (SM-A146P/U/U1):** **[PRIMER, Moli 29 Des]**
  SamFrew latest build tetap `A146PXXSMEZK1`, rilis 15 Des 2026,
  patch Nov 2026. Nol build sesudah EZK1.
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- Jalur diff pasca-patch tetap menunggu paket Des 2026+ vendor
  MT6833 mana pun yang masih didukung; belum ada yang terindeks.

## 9. OTA P661N + isi V660

- **OTA:** nol paket OTA (full/incremental) P661N terindeks publik
  29 Des (query V660/OTA + brutal9 §6). Yang ada alat prober lama:
  **[PRIMER, Moli 29 Des]** `ramabondanp/transsion-ota-prober-old`
  (112 commit, fork google-ota-prober) mendaftar itel P55 5G
  (P661N) sebagai device terlacak dan menarik link OTA dari server
  Google berdasarkan fingerprint stock — alat, bukan paket; tanpa
  fingerprint persis unit brick ia tidak memberi apa-apa, dan
  menjalankannya di luar izin sesi ini (tidak dijalankan).
  https://github.com/ramabondanp/transsion-ota-prober-old
- **V660 isi:** satu-satunya listing publik tetap HalabTech
  `P661N-H334IJKLN-T-GL-250723V660.zip`, 6,76 GB, tanggal listing
  2026-11-29, 78 visits/1 download (crawl sesi ini; primer dibuka
  brutal9). Query nama persis + `250723V660` + `P661N-H334`:
  **nol mirror, nol daftar isi, nol hash, nol scatter/preloader
  terpublikasi** dari listing mana pun. RomPalace: API metadata
  publiknya menjawab `not_found` untuk brand=itel code=P661N
  **[PRIMER, Moli 29 Des]** dan halaman itel-nya tidak memuat
  P661N/P55 pada grep ter-fetch — arsip itu tidak punya entri
  model ini. Jadi isi V660 (preloader berubah/tidak vs V641,
  patch level, signer) **tetap tidak terverifikasi**; paketnya
  scatter DA, bukan OTA, tidak memenuhi sideload exact-source
  brutal8 §9.1, dan tidak diunduh sesi ini.
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Nilai V660 tidak berubah dari brutal9: bahan diff preloader
  pasca-V641 **bila** diperoleh sah dan isinya diverifikasi
  hash/offset; sebagai unbrick hari ini nol.

## Batas + pengecualian eksplisit (99%)

Vonis "tidak berubah" berlaku 99% untuk **material publik terindeks
per 29 Des 2026 ±17:17 WIB**. Pengecualian eksplisit (1% + di luar
cakupan): (a) grup privat Telegram/WhatsApp/Facebook dan menu vendor
di balik login/kredit/akun tidak disentuh; (b) komentar YouTube tak
terindeks teks; (c) OTA/paket belum terindeks, isi V660, dan log
teknisi tak terpublikasi; (d) build/state slot/misc/efuse unit brick
tidak diketahui — offset TXWIN dan cabang recovery/META hanya
sekuat asumsi itu; (e) dua fetch Moli gagal/approval timeout sesi
ini (tg.me, HalabTech) tidak diulang — isi keduanya dari crawl +
primer brutal9; (f) fork/issue GitHub yang tidak terindeks pencarian
bisa terlewat. Ketiadaan publik bukan bukti mustahil; cukup untuk
"tidak terbukti, tidak berubah".

Pantau berikutnya hanya bila berubah: commit/issue TXWIN, log
pid_0003 Transsion MT6833, PoC CVE-2026-68669 bernama repo selain
repo sendiri, log sesi MDMFixTool/ART Transsion MT6833 patch 2024+,
paket Oppo A79 15.0.0.21xx / Samsung sesudah EZK1, bulletin MediaTek
Jan 2027, entri mt6833 di Zenofex, daftar isi/hash V660 atau OTA
P661N terindeks. Lapangan tetap: capture Phoenix → cek LK/recovery
(catat build layar recovery bila muncul) → TXWIN donor (variabel
FS/HS + polling host).
