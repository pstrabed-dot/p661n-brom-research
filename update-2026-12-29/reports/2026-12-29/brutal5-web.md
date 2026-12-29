# Sapuan brutal putaran 5 — sudut 5: log BROM 0x0003 MT6833 Transsion, 29 Des 2026

Web publik saja, tanpa login/beli/kirim pesan. Unit brick anonim.
Acuan anti-ulang: `brutal4-web.md` + `brutal3-web.md` (TXWIN beku,
CVE-2026-68669 tanpa PoC, bulletin v2.1, Oppo 15.0.0.21xx belum
terindeks, Samsung EZK1, gelombang PL-exploit MT6833 Oppo/Realme
SLA:OFF, Cheetah AntiCrack 18 Des klaim tanpa log, UnlockTool
2026.12.27.0 tanpa MT6833, BootROM MT6833 nol dump, DA/EMSG nol baru).
Putaran ini HANYA: (1) log BROM PID 0x0003 MT6833 Transsion
(itel/Infinix/Tecno) apa pun; (2) klaim tool vendor BROM MT6833
(UnlockTool/UMT/Hydra/Phoenix/AMT/Cheetah AntiCrack dll) yang belum
tersisir di brutal3/4; (3) forum/XDA/Telegram publik/YouTube berlog;
(4) cara masuk BROM MT6833 brand lain (Samsung A14, Oppo A79, Xiaomi,
Realme) + apakah mekanismenya bisa menyeberang ke Transsion config 0x5.
Semua URL diakses **29 Des 2026**.

Label: **[LOG]** log perangkat terpublikasi, **[KLAIM]** changelog/
marketing vendor tanpa log Transsion MT6833, **[PRIMER]** sumber
resmi/repo/halaman vendor dibuka langsung, **[AGREGATOR]** pihak ketiga.

## Vonis ringkas

**Nol log BROM 0x0003 MT6833 Transsion sukses di publik; vonis
ledger tidak berubah.** Log terdekat = kegagalan (Tecno KI8
timeout, Infinix X6711 crash-preloader gagal). Vendor baru yang
menyeberang ke Transsion MT6833 (MDMFixTool 24 Des, T-Tool Pro
beta, Octoplus, Griffin — belum di brutal3/4) semuanya klaim
**preloader mode** tanpa log, bukan BROM. Cheetah AntiCrack
dikonfirmasi primer: MT6833-nya hanya Oppo/Realme/OnePlus, log
AntiCrack publiknya Unisoc. Brand lain masuk BROM via tombol
(Xiaomi/Samsung config 0xe7) atau test point (Oppo A79, log
Hydra A59 config 0xe5 pid_0003); kamakiri2 sesudah BROM terbukti
di 0xe5/0xe7 dan config preloader 0x5 (SBC+DAA, SLA mati) bukan
penghalang tahap itu — yang tidak menyeberang adalah pintu
masuknya: tombol/crash terbukti mentok preloader di Transsion,
test point tidak publik.

## 1. Log BROM PID 0x0003 MT6833 Transsion — nol log sukses, yang ada log GAGAL

- Query `"PID_0003" OR "0x0003" MT6833 Tecno Infinix itel BROM log`,
  `MT6833 BROM mode testpoint Transsion`, `site:xdaforums.com MT6833
  BROM Infinix Tecno itel P55` (29 Des 2026): **nol** log
  `vid_0e8d&pid_0003` + HwCode 0989/MT6833 dari unit Transsion.
  Satu-satunya log pid_0003 yang muncul = Infinix Smart 5 X657C
  MT6761 (Hydra, 2023, config E5, SLA False) — chip lain, generasi
  lama. Vonis: tidak ada bukti publik Transsion MT6833 pernah
  enumerasi 0x0003 cmd-enabled.
  https://forum.gsmhosting.com/vbb/f1065/post-all-successfully-repaired-phones-hydra-tool-2506626/index217.html
- **[LOG gagal, XDA, dibuka primer 29 Des]** Tecno Spark 10 5G KI8
  MT6833 (build 2023-05-29): MTK Auth Bypass Tool, hold Vol Up —
  `BootMode: BootLoader[COM4]`, `Switch preloader to bootrom...done!`,
  `SecCFG SBC+SDA` (= config 0x5, sama kelas unit acuan), lalu
  `Dumping preloader from sram. Rx timeout in 30000`; Disable Auth →
  `BRom protocol error: ACK a0 != a0`. Artinya: klaim "switch to
  bootrom done" dari tool lama TIDAK berlanjut jadi sesi BROM yang
  bisa dibaca — timeout persis di gerbang sesudahnya. Bukan log
  0x0003 sukses; ini log kegagalan paling dekat yang publik.
  https://xdaforums.com/t/tecno-spark-10-5g-ki8.4694345/
- **[LOG anekdot gagal, XDA]** Infinix Note 30 5G X6711 MT6833:
  "transsion patched device… stuck at preloader mode! MTK Client
  exploitation fails because it requires mtk usb port detection, not
  preloader… even crashing the preloader to brom didn't work";
  thread saudara: SPFT `status_brom_cmd_send_da_fail (0xC0060003)`,
  cabut-pasang baterai + Vol Up/Down hanya menghasilkan preloader.
  Konsisten ledger: pintu BROM tombol dikunci Transsion generasi ini.
  https://xdaforums.com/t/bricked-infinix-note-30-5g-after-flashing-twrp-and-gsi-cant-install-mtk-drivers.4718286/
  https://xdaforums.com/t/my-phone-is-brick-after-relocking-the-bootloader.4665438/post-89555353
- **[KLAIM generik, bukan log]** Panduan SEO (fantom-market,
  kuntool, phonetoolhub, droidwin, pcnmobile) seragam menulis
  "hold both volume / test point CLK-KCOL0 → MediaTek USB Port
  PID 0003" untuk semua MTK termasuk Transsion/Oppo/Samsung, tanpa
  foto board MT6833 Transsion, tanpa log, sebagian jelas template
  (phonetoolhub bahkan mencampur Exynos/Dimensity di SM-A146M).
  Vonis: nol nilai bukti; jangan kutip sebagai cara masuk.
  https://kuntool.info/blog/mediatek-brom-mode-guide
  https://fantom-market.com/en/kak-razblokirovat-infinix-tecno-itel/

## 2. Klaim vendor BROM/preloader MT6833 yang BELUM di brutal3/4

- **[KLAIM, 24 Des 2026, dibuka primer via agregator changelog]**
  MDMFixTool: "World's first MT6833 Preloader Mode added" +
  Tecno/Infinix/itel + "all other legacy DAs added for BROM and
  Preloader Mode"; 21 Des MT6835 Transsion patch 2026, 13 Des
  "Preloader exploit Transsion" MT6789. Berbayar/rental, **tanpa
  log, tanpa model MT6833 disebut, mode yang diklaim = preloader
  (0x2000), bukan BROM 0x0003**. Pola sama gelombang vendor Des:
  yang menyeberang ke Transsion adalah jalur preloader-auth/
  exploit, bukan pintu BROM. Pantau log suksesnya; sampai ada,
  klaim saja.
  https://gsmrent.ru/forum/topic/79-obnovleniya-mdmfix
- **[KLAIM, Telegram publik dibuka primer 29 Des, tanggal post
  tidak tampil di mirror]** T-Tool Pro New Edition Beta: "Tecno,
  Infinix, and iTel Type 1 and 2 Preloader Mode [Beta Testing]
  MT6765/MT6768/MT6833". Beta, berbayar, tanpa log, preloader lagi.
  https://t.me/s/TtoolPro?before=318
- **[KLAIM]** Octoplus FRP v2.4.1: metode FRP preloader Tecno/
  Infinix MT6765/MT6768/MT6833 via "MTK Preloader V3"; Griffin-
  Unlocker V7.7.0: "Preloader Auth Free, No Need TestPoint"
  Infinix/Tecno/itel daftar chip termasuk MT6833. Keduanya via
  mirror Telegram, tanpa log/model/patch. Kelas sama: preloader.
  https://t.me/s/gsmsansar/24
  https://t.me/s/asunlocker?before=5940
- **[PRIMER vendor dibuka langsung 29 Des]** Cheetah Tool Pro
  v2026.12.18.107.0 halaman resmi mengkonfirmasi persis catatan
  brutal4: AntiCrack BROM/Preloader untuk TECNO/Infinix/itel/
  VILLAON **tanpa chip/model disebut**, sedangkan "MT6833 & MT6877
  FULL SUPPORT" hanya di bawah judul OPPO/Realme/OnePlus. Log
  AntiCrack publik Cheetah yang ketemu (14 Des) = Tecno KN3/KL4
  **Unisoc** (`SPRD U2S Diag`), bukan MTK BROM. Versi lebih baru
  v2026.12.26.109.0 [AGREGATOR tsmtool, dicek 29 Des] fokus Samsung
  Qualcomm; AntiCrack diulang verbatim, tetap nol log MT6833
  Transsion. Vonis brutal4 berdiri, diperkuat primer.
  https://cheetah-tool.com/updates/10/380
  https://tsmtool.ru/en/download/cheetah-tool/
- **[KLAIM lama, mekanisme penting]** UMT UltimateMTK2 v0.6
  (3 Jul 2023): "Infinix 2023 Security in Preloader Mode — support
  MT6739/6X and 6833/77/93, Enable BROM (Preloader Mode): backup
  preloader and enable BROM to use other functions in BROM mode;
  Disable BROM to return" + peringatan vendor sendiri "Force BROM
  may not work on new security, use Test Point instead; Crash
  Preloader may not work on new security devices". Ini asal-usul
  fitur enable-BROM Transsion: ia bekerja dari sesi preloader yang
  sudah terauth/exploit di security 2023, bukan dari unit brick
  patch baru; nol log MT6833-nya publik. UMT 2026 (v3.3 "V6 support
  Infinix exploit", v3.4 META auth Transsion >Okt 2025, v3.5
  Force BROM(3)) hanya [AGREGATOR] crackgsmtools, tanpa log BROM
  Transsion MT6833.
  https://www.gem-flash.com/vb/printthread.php?s=7fd9347b1c339c8e892ebb6373c5f394&t=867668&pp=10&page=1
- **[AGREGATOR]** repairdock "Infinix 2023 MTK Preloader_1
  (…MT6833/77/93): UnlockTool Factory reset/FRP BROM, verified
  16 Dec 2026, hold VOL- enumerates MediaTek USB Port (BROM)".
  Entri database generik tanpa log/model/patch — bertentangan
  dengan log X6711 di §1; tidak bisa dihitung bukti 0x0003.
  https://repairdock.online/gsm_checker.php?id=1171
- Hydra/Phoenix/AMT/Pandora/NCK/EFT/TFM: sisir ulang 29 Des hanya
  mengembalikan (a) Hydra log BROM MT6833 brand lain (§3), (b)
  Phoenix V7.0.5/V8.1.0 changelog Transsion preloader/brom auth
  yang sudah gugur/kredit (brutal3), (c) AMT log BROM Oppo A79/A59
  test point (§3), (d) halaman marketing Pandora/NCK/EFT/TFM
  "BROM MT6833 + Transsion coverage" tanpa satu pun log Transsion
  MT6833. Nol klaim BROM MT6833 Transsion baru dari nama-nama ini.
  https://www.code-gsm.com/home/page?id=26&article=64

## 3. Cara masuk BROM MT6833 brand lain — log nyata + mekanismenya

Pola config dari log publik (bit: SBC 0x01, SLA 0x02, DAA 0x04,
MEMREAD 0x20, MEMWRITE 0x40, CMD_C8 0x80):

| Brand/model | Masuknya | Config terbaca | Hasil |
|---|---|---|---|
| Xiaomi Note 10 5G / Poco M3 Pro (missi) | tombol BROM (mtkclient hint vol) | **0xe7** SBC+SLA+DAA+bit tinggi | [LOG] BROM detected, kamakiri2 payload terkirim, DA xflash jalan, tulis sukses |
| REVVL 6 Pro 5G | tombol BROM | **0xe7** | [LOG] kamakiri2 sukses, dump preloader |
| Oppo A59 5G CPH2617 (Android 15) | BROM, cara masuk tak disebut (komentar forum menanyakan TP/preloader, tak dijawab) | **0xe5** SBC+DAA+bit tinggi, SLA False | [LOG Hydra 14 Feb 2026, dibuka primer] `vid_0e8d&pid_0003`, HwCode 0989, "Successfully Exploited", config→00, DA patch jalan, FRP ok |
| Oppo A79 5G CPH2553/2557 | **test point** (foto TP + log AMT; komentar: TP bersih = sekali jalan) | tak ditampilkan | [LOG foto vendor] MediaTek USB Port, "exploiting for BROM access", DA terkirim, FRP/reset ok patch s.d. Nov 2025/Feb 2026 |
| Samsung A14 5G SM-A146U | jendela preloader ±2,5 dtk/17 dtk ditangkap mtkclient, crash-to-BROM reconnect port lain (repo brutal3) | tak dipublikasikan | [PRIMER repo] tulis bootchain via BROM + Odin same-version, sekali di satu unit |
| Realme 8 5G (RUI 4.0 preloader) | crash preloader **gagal** | **0x5** SBC+DAA saja | [LOG gagal Hovatek] "not getting into BROM and crashing preloader isnt working", kamakiri2 `payload answered instead: 4,774`; moderator: crash-to-BROM tak jalan sesudah dipatch, test point bila ada; akhirnya selesai via UnlockTool berbayar (metode tak disebut) |
| MT6833 tak disebut brand (XDA) | tanpa tombol = preloader; semua tombol = terdeteksi lalu hilang | **0x5** SBC+DAA, SLA False | [LOG gagal] "We're not in bootrom, trying to crash da" → `DAA_SIG_VERIFY_FAILED 0x7024`; vol-+power → kamakiri2 macet |
| Tecno KI8 / Infinix X6711 (Transsion) | Vol Up / crash preloader | SBC+SDA (=0x5) | [LOG gagal §1] timeout / ACK error / tetap preloader |

Sumber tabel:
https://xdaforums.com/t/solved-no-recovery-no-fastboot-is-there-a-way-back.4506697/
https://forum.gsmhosting.com/vbb/f1065/xiaomi-poco-m3-pro-5g-m2103k19pg-frp-remove-hydra-tool-done-3415389/
https://www.hovatek.com/forum/thread-49085.html
https://forum.gsmhosting.com/vbb/f1065/oppo-a59-5g-cph2617-android-15-frp-remove-success-hydra-tool-3435571/
https://www.facebook.com/androidmultitoolss/posts/pfbid02Wy55dUDHtBt3kjNP8MsYVViQCfwMaZWaFHGxmJayrCGpHvmxX9JEjyGTd4tiya3Al
https://github.com/triath/samsung-mtk-brom-rescue
https://www.hovatek.com/forum/post-239954.html
https://xdaforums.com/t/unlocking-bootloader-for-all-mtk-devices.4349243/post-89194229

## 4. Apakah mekanisme brand lain menyeberang ke Transsion config 0x5?

**Vonis: yang menyeberang hanya separuh belakangnya, pintu depannya
tidak.** Tiga lapis, jangan dicampur:

1. **Pintu masuk (enumerasi 0x0003 cmd-enabled) — TIDAK menyeberang
   terbukti.** Xiaomi/REVVL/Samsung bisa ditangkap di BROM dari
   tombol/jendela bootloop; Oppo A79 butuh test point fisik. Di
   Transsion MT6833, semua log publik menunjukkan tombol + crash
   preloader berhenti di preloader 0x2000 (§1), dan lokasi test
   point P661N/X6711/KI8 tidak publik terverifikasi (XDA X6711:
   "No guides for this on entire internet"). Mekanisme Oppo
   (short TP) secara prinsip generik MTK, tetapi tanpa titik
   board yang terverifikasi ia bukan jalur yang bisa dieksekusi,
   dan user sudah menolak jalur hardware untuk unit ini.
2. **Config 0x5 bukan pengunci SLA-nya.** Log Realme/XDA config 0x5
   gagal bukan karena SLA (SLA-nya False, sama seperti Oppo 0xe5
   yang sukses), melainkan karena sesi itu masih preloader:
   bit tinggi MEMREAD/MEMWRITE/CMD_C8 (0xe0) hanya muncul di log
   yang benar-benar BROM (0xe5/0xe7). Jadi config 0x5 terbaca di
   preloader tidak membuktikan BROM-nya akan menolak; ia
   membuktikan unit belum pernah sampai BROM. Koreksi penting
   untuk ledger: jangan vonis "config 0x5 = kamakiri pasti gagal"
   — yang terbukti gagal adalah kamakiri/crash-DA **dari sesi
   preloader** config 0x5.
3. **Sesudah BROM cmd-enabled, payloadnya menyeberang di atas
   kertas.** Kamakiri2 MT6833 publik sukses di config 0xe7
   (Xiaomi/REVVL, SLA hidup sekalipun) dan 0xe5 (Oppo/Hovatek):
   payload menonaktifkan SBC/DAA/SLA sesi itu (config→00 di log
   Hydra) lalu DA tak bertanda tangan jalan. Tidak ada alasan
   config Transsion yang terbaca di preloader (0x5) menghalangi
   tahap ini **bila** enumerasi 0x0003 cmd-enabled tercapai —
   tetapi itu kondisional yang belum pernah teramati di Transsion
   MT6833, dan permanent-disable/cmd-disabled (ledger brutal)
   bisa membuat 0x0003 pun bisu. Bukti penentu tetap satu:
   log `pid_0003` + handshake + config terbaca dari unit Transsion
   MT6833. Sampai itu ada, "bisa menyeberang" = inferensi
   mekanisme, bukan fakta lapangan.

## 5. YouTube / Telegram publik / forum lain

- YouTube (query EN+ID P661N/X6711 BROM/test point, 29 Des): nol
  video berlog 0x0003 Transsion MT6833; yang muncul embed tutorial
  SPFT generik di halaman firmware + Hovatek lama. [AGREGATOR]
- Telegram publik: Phoenix updates (sudah gugur), UMT dongle
  (PL exploit Infinix MT6833 lama + peringatan force-BROM), TSM
  (Transsion PL auth MT6835, MT6833 baru di sisi Realme), T-Tool
  Pro beta (§2), CF-Tools/Hydra/Infinity changelog preloader lama.
  Nol postingan log BROM 0x0003 Transsion MT6833.
  https://t.me/s/umtdongle?before=1214
  https://t.me/s/maz_gadget
- [AGREGATOR lemah] efrp.app mengklaim EFT Pro "Write Flash
  X6711, Mode BROM, patch 2024-06-05" tanpa log — label mode di
  database, bukan bukti enumerasi. Tidak dihitung.
  https://efrp.app/features/device/3272/infinix-note-30-5g-x6711

## Kesimpulan

Sisir sudut-5 (14 query EN/ID + 5 sumber dibuka primer: changelog
MDMFix, halaman resmi Cheetah, XDA KI8, Telegram T-Tool Pro, log
Hydra Oppo A59): **nol log BROM PID 0x0003 MT6833 Transsion sukses
di publik**; log terdekat justru kegagalan (KI8 timeout sesudah
"switch to bootrom done", X6711 crash-preloader gagal). Vendor
yang baru menyeberang ke Transsion MT6833 bulan ini (MDMFixTool
24 Des, T-Tool Pro beta, Octoplus, Griffin) semuanya mengklaim
**preloader mode**, bukan BROM — konsisten dengan pintu BROM
Transsion yang terkunci dan jalur hidup yang lewat preloader-auth.
Mekanisme brand lain: kamakiri2 sesudah BROM terbukti di 0xe5/0xe7
dan secara mekanisme tidak dihalangi config preloader 0x5, tetapi
pintu masuknya (tombol/crash) terbukti tidak menyeberang, test
point-nya tidak publik. Vonis ledger tidak berubah: belum ada
cara gratis terbukti masuk BROM unit ini; pantau (a) log sukses
MDMFixTool/T-Tool MT6833 Transsion, (b) log AntiCrack Cheetah
MTK (bukan Unisoc), (c) log pid_0003 Transsion MT6833 dari siapa
pun. Prioritas lapangan tetap capture Phoenix dulu.

Batas sapuan: grup privat Telegram/WhatsApp/Facebook, menu vendor
sesudah login, skematik berbayar (Borneo dkk), dan log teknisi tak
terindeks tidak terjangkau. Ketiadaan di publik ≠ bukti mutlak
tidak ada; cukup untuk vonis "tidak terbukti, tidak berubah".
