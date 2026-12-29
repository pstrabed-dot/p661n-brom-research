# Sapuan brutal putaran 2 — web P661N, 29 Des 2026 pagi WIB

Sudut 4. Read-only, publik saja, tanpa login/beli/unduh tool/zip.
Acuan ledger: `brutal-pl-exploit-web.md`, `pembanding-pasca-patch.md`,
`audit-txwin.md` (semua 28–29 Des 2026). Yang dicari hanya yang
BARU/berubah dari ledger itu. Semua URL diakses 29 Des 2026.

Label: **[PRIMER]** sumber resmi/repo langsung dibuka,
**[LOG]** log perangkat terpublikasi, **[KLAIM]** changelog/marketing
vendor tanpa log P661N, **[AGREGATOR]** situs CVE/firmware pihak ketiga.

## Vonis ringkas

**Nol temuan material baru. Vonis ledger tidak berubah.**
Tidak ada PoC TXWIN MT6833, tidak ada log PL/preloader-auth P661N,
tidak ada CVE preloader/DA MT6833 baru, paket Oppo A79 patch Des
belum terindeks, Samsung SM-A146P belum ada build baru, tidak ada
tool gratis baru yang terbukti SLA-bypass Transsion MT6833.
Yang benar-benar baru hanya: (a) bulletin MediaTek Des 2026 naik
v2.1 pada 28 Des — tambahan wlan saja; (b) sederet klaim vendor
20–28 Des untuk chip lain (MT6765/MT6835/MT6789/MT6991), tanpa log
MT6833 Transsion/P661N. Keyakinan tinggi untuk repo TXWIN, bulletin,
dan daftar build Samsung (sumber primer/terindeks dibuka langsung);
sedang untuk Oppo/tool vendor (OTA dan log teknisi tidak selalu
terindeks publik).

## 1. Repo TXWIN — beku, fork basi, nol issue/PoC baru

- **[PRIMER]** https://github.com/kasnria001/mtk_preloader_txwin_exploit
  dibuka langsung + GitHub API 29 Des 2026: 7 commit, commit terakhir
  6 Des 2026 ("Update README to remove leaked content details"),
  `pushed_at` 7 Des 2026, isi tetap README + LICENSE +
  `DogdBypassDAA-rodin(1).zip`. Tidak ada kode/PoC MT6833.
- **[PRIMER]** Issues: 0 open, 0 total (`issues?state=all` kosong).
- **[PRIMER]** Forks: 5 (Redminote11tech, amats211, Aiaminm,
  lokey0905, NCLnclNCL), dibuat 6–16 Des 2026, **semuanya
  `pushed_at` sama dengan upstream** — salinan beku, nol commit
  tambahan, nol PoC turunan.
- **[AGREGATOR, tidak terverifikasi]** Vulners mencantumkan
  "TXWIN Preloader Exploit for MediaTek MT6989 Rothko — Working
  exploit (PoC)" tanpa tautan sumber yang bisa dibuka dari hasil
  pencarian; query GitHub `"txwin" mediatek preloader exploit poc`
  hanya mengembalikan repo kasnria001. Kalaupun nyata, itu MT6989
  (V6), bukan MT6833/P661N. Jangan hitung sebagai PoC publik.
  https://vulners.com/search/tags/Preloader
- **[AGREGATOR, jebakan]** cvefeed.io mengklaim CVE-2026-68669 punya
  "1 public PoC/Exploit at Github" — yang tertaut adalah repo riset
  P661N sendiri (lahir 20 Des 2026), bukan PoC. Abaikan.
  https://cvefeed.io/vuln/detail/CVE-2026-68669

## 2. Log PL exploit / preloader auth MT6833 Transsion & P661N — nol baru

Query EN+ID (`"P661N" preloader auth exploit`, `"MT6833" PL_EXPLOIT`,
`P661N flash preloader auth log sukses`) jenuh di materi lama:
changelog UMT v0.7/v0.8 2023, listing AMT/TFM/TSM "P661N - AUTH"
(aktivasi berbayar, tanpa log), firmware premium. **Tidak ada log
sukses preloader-auth P661N baru, tidak ada log PL MT6833 Transsion
baru.** Klaim lama yang muncul lagi dan sudah gugur di ledger:
Phoenix V7.0.5 "auth gratis" untuk P661N (auth nyata 5 kredit,
sudah ditarik — jangan hidupkan lagi).
https://t.me/s/PhoenixServiceToolUpdates/1991

Log MT6833 terbaru yang ketemu semuanya Oppo (bukan Transsion),
semua tool berbayar, dan patch-nya bukan Des 2026:
- **[LOG vendor]** Oppo A79 5G CPH2557, MRST Pro 20 Des 2026, boot
  `OPPO_V5_6833_2026`, FRP erase OK. Screenshot promosi, bukan log
  teks; tidak menyebut patch level perangkat.
  https://www.facebook.com/ngoclam.gsm/posts/pfbid038N8qLv9uXDeuj3BJc2RdJyC4h4wsv6QrQ3bsRBCzqNDzyoiK2HZohqwuGyu3SHdrl
- **[LOG vendor]** CPH2557 via TSM Pro 27 Des 2026: patch
  **2026-11-01**, FRP OK. Dan 14 Des: patch 2026-11-01, build
  30 Okt 2026. Jadi perangkat A79 yang beredar di teknisi masih
  patch Nov, bukan Des.
- **[KLAIM]** AMT v1.3.6.7 (14 Des), Cheetah Tool Pro
  V2026.12.10.104.0, EFT Pro (7 Des): "MT6833 new security"
  Oppo/Realme/OnePlus termasuk CPH2557. Berbayar, tanpa log
  Transsion. https://kuntool.info/blog/amt-v1-3-6-7-update-oppo-realme-oneplus-mt6877-mt6833

## 3. Bulletin CVE MediaTek — v2.1 28 Des, tambahan wlan saja

- **[PRIMER]** https://www.mediatek.com/product-security-bulletin/december-2026
  dibuka langsung 29 Des 2026. Riwayat versi di kaki bulletin:
  v1.0 7 Des, v2.0 18 Des (tambah CVE-2027-20593 s.d. 20601),
  **v2.1 28 Des 2026 (tambah CVE-2027-20602 s.d. 20604)** — ini
  satu-satunya perubahan sejak ledger. Ketiganya subcomponent
  **wlan** (chip MT76xx/MT79xx), tidak menyentuh preloader/DA/MT6833.
- **[PRIMER]** Seluruh bulletin Des 2026 hanya punya **satu** entri
  subcomponent preloader (CVE-2026-68669, MT6833 termasuk, Report
  Source: Internal) dan **satu** entri DA (CVE-2026-68600, integer
  overflow; daftar chipnya mulai MT6835 — **MT6833 tidak termasuk**,
  konsisten ledger). Tidak ada CVE preloader/DA MT6833 lain.
- Bulletin Januari 2027 belum ada: indeks resmi
  https://www.mediatek.com/product-security-bulletin mentok di
  Desember 2026 per 29 Des 2026.
- Status CVE-2026-68669 tidak berubah di agregator (record CVE
  terakhir diubah 7 Des 2026; SSVC exploitation none; bukan KEV;
  "no public PoC" di Feedly/PatchCVE/vuln.today per 27–28 Des).
  Hubungan TXWIN = CVE ini tetap inferensi, belum dikonfirmasi resmi.

## 4. Oppo A79 5G CPH2557 patch Des 2026 — paket tetap belum terindeks

- **[AGREGATOR]** deviceinfo.app masih menunjukkan patch Desember
  2026 dari **1 share** yang sama (kernel 6.6.118, Android 15);
  share lain yang terlihat: November 2026 dan September 2026.
  Tidak ada share/build baru. https://www.deviceinfo.app/devices/oppo/a79-5g/
- Query paket (`CPH2557_15.0.0`, `15.0.0.2000/2100/2200`, OTA
  Desember 2026) tidak mengembalikan paket 15.0.0.21xx apa pun;
  yang terindeks tetap 15.0.0.2000(EX01) Okt 2026 sesuai ledger.
  **Paket pasca-patch belum bisa diambil publik. Vonis pembanding
  tidak berubah.**
- ⚠️ Jebakan identifier baru: kode **CPH2557 juga dipakai Oppo
  F25 Pro 5G (MT6877)** di listing firmware berbayar
  (build `CPH2557_11.F.71_2710_202610301807`). Jangan sampai paket
  itu yang diambil sebagai "A79 MT6833" — chipnya beda.
  https://smgroupmaster.com/files/oppo-f25-pro-5g-cph2557-11-f-71-2710-202610301807-flash-file/30785

## 5. Samsung SM-A146P — belum ada build baru

- **[AGREGATOR terindeks, konsisten lintas situs]** samdb/samfrew/
  droid-developers (dicek ulang 28–29 Des 2026): terbaru tetap
  **A146PXXSMEZK1**, patch 5 Nov 2026, rilis 8–15 Des 2026.
  Varian MT6833 lain sama: SM-A146U `A146USQSLEZK1`,
  SM-A146U1 `A146U1UESNEZK1`, semua patch Nov 2026.
  https://samdb.org/model/SM-A146P
  https://samfrew.com/devices/galaxy-a14-5g/sm-a146p
- Tidak ada build patch Des 2026/Jan 2027. Kandidat pembanding
  Samsung tetap build quarterly berikutnya (~Feb 2027, support
  berakhir 31 Jan 2027) sesuai ledger.

## 6. Tool gratis baru klaim SLA/auth bypass Transsion — semua klaim, chip lain

Tidak satu pun menyebut MT6833 Transsion/P661N dengan log.
- **[KLAIM]** Knox Wizard v0.9.94 (20 Des 2026, Needrom): "Transsion
  flash/partition tanpa auth/kredit", tapi modul MTK-nya
  **MT6768 model selection** dan aktivasi tetap butuh
  hardware-ID key + login. Tanpa log P661N/MT6833.
  https://www.needrom.com/download/knox-wizard-tool-v0-9-94/
- **[KLAIM]** Android Root Tool v8.0.9.5 (28 Des 2026): "Transsion
  MTK Preloader Without Auth" untuk model-model baru
  (Note 50/GT 30 Pro/Camon 40/Pova 7 — chip generasi baru, bukan
  MT6833; itel tidak disebut). Tool berlisensi, tanpa log.
  https://androidroottool.com/download/
- **[KLAIM]** UnlockTool 2026.12.22.0: preloader auth baru
  Tecno/Infinix **MT6835** + Oppo MT6991, tanpa test point.
  2026.12.27.0: Tecno/Infinix **MT6765** patch 2026. MT6833 tidak
  ikut di keduanya. Berbayar (aktivasi).
  https://rafisolution24.com/latest-version-unlock-tool-2026-12-22-0-r/
- **[KLAIM]** TSM Pro V2026.12.22-0903: "Transsion Preloader AUTH
  Auto Detect" tambahan **MT6765**; yang beredar gratis adalah
  DarsUnlocker, loader bajakan untuk login tool berbayar itu —
  bukan bypass SLA, dan bukan MT6833.
  https://bypassfrpfiles.com/2026/12/darstool-tsm-loader/
- **[KLAIM]** Scorpion Tool Pro: "BROM & Preloader Auth FREE, zero
  credits" hanya untuk **MT6789** Transsion. Berbayar untuk sisanya.
  https://t.me/s/scptool?before=222
- Kelas lama yang muncul lagi, bukan baru untuk kita: exploit DA1
  heap MT6789/MT8781V (XML `CMD:DEBUG:DRAM-REPAIR`, dummy SLA,
  terindeks Sploitus 17 Des 2026) — DA XML V6, sedangkan DA P661N
  XFlash; kelas HeapBait/Carbonara yang sudah gugur di ledger.
  https://sploitus.com/exploit?id=6305F24E-BE12-5827-8C69-193987E73200&utm_source=rss&utm_medium=rss

## Kesimpulan

Putaran 2 = **nol material**. TXWIN tetap lead hidup satu-satunya
dan repo-nya beku sejak 6–7 Des; tidak ada PoC/fork/issue baru yang
membantu layout/chain P661N. Pembanding pasca-patch tetap belum ada
di publik (Oppo paket belum terindeks + jebakan CPH2557=F25 Pro;
Samsung mentok EZK1 patch Nov). Bulletin MediaTek hanya bertambah
wlan pada 28 Des. Klaim vendor 20–28 Des semuanya chip lain
(MT6765/MT6835/MT6789/MT6991) atau aktivasi berbayar, tanpa satu
pun log MT6833 Transsion/P661N. Prioritas lapangan tidak berubah:
capture Phoenix unit brick dulu; pantau paket Oppo 15.0.0.21xx dan build
Samsung berikutnya ~Feb 2027.

Batas sapuan: grup privat Telegram/WhatsApp, menu vendor sesudah
login, database DA/firmware berbayar, dan log teknisi tak terindeks
tidak terjangkau. Ketiadaan di publik ≠ bukti mutlak tidak ada;
cukup untuk vonis "tidak terbukti, tidak berubah".
