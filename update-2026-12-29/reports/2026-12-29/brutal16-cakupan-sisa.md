# Brutal16 — Audit cakupan sisa sesudah brutal15 P661N (29 Des 2026)

Offline murni. HP tidak disentuh, tidak flash, tidak kirim pesan,
tidak beli/login anonim. Bahan: `brutal12-cakupan99.md` (260 baris)
+ seluruh laporan brutal13 (5 berkas), brutal14 (5), brutal15 (4)
di folder ini — vonis/pengecualian tiap berkas dibaca, dan klaim
"belum disentuh" di §4 diverifikasi grep istilah atas 78 berkas
`brutal*.md` folder ini (nol sebutan = belum disentuh; sebutan
sekilas di daftar pengecualian ≠ dibedah, ditandai apa adanya).
Ini audit kelengkapan, bukan putaran exploit baru.

## Vonis ringkas

**Semua lubang peta yang dinamai brutal12 §3 sudah tertutup
sebagai peta oleh brutal13–15, kecuali empat sisa offline yang
tidak disentuh satu pun putaran 13–15, dan tidak ada permukaan
hidup baru yang lahir dari penutupan itu.** Sakelar USB↔UART mati
(log saja, brutal13), closure LK berpenyebut 358/2.242 tanpa
kandidat host baru (brutal13), recovery userspace + kernel parser
terpetakan (brutal13/14), `.map` overflow gugur (brutal15),
exFAT CVE-2025-38206 turun kelas — bug nyata pra-fix di Image,
pemicu ENOMEM di luar kendali kartu (brutal15), DA2 pasca-SLA
terpetakan registry + rantai verifikasi (brutal14/15), gerbang
loan terkoreksi jadi securitycom `proinfo[0x2a0000]==0x3a`
(brutal14), platform nol material baru dua sapuan berturut
(brutal13/14). Empat sisa offline brutal12 §5 yang **masih
menggantung persis seperti ditinggalkan**: target
function-pointer global TXWIN paket 6+, periode WDT/pet
preloader+DA1, diff preloader slot A/B 247 B, internal seclib
ASN.1/RSA baris-per-baris (grep atas brutal13–15: nol untuk
keempatnya). Angka terakhir yang terhitung panel15 (bahan
brutal14): **kontrol K 5,85% [2,8–10,1 joint], unbrick gratis
U 0,44% [0,1–1,7 joint] + ΔE_rec tak-terkuantifikasi** —
dengan catatan §3 bahwa bedah brutal15 belum masuk panel mana
pun dan dua ekor ΔE_rec (overflow `.map`, exFAT) sudah menyusut
kualitatif sesudah panel15, jadi ekor itu lebih kecil dari yang
panel15 akui, titiknya tidak berubah. Sisa masalah bentuknya
sama sejak brutal12: dua primitif bersyarat (TXWIN/EP0, DA1
boot_to wrap), satu jalur sah berlapis (LK → set_active/
recovery), oracle diagnosis, dan bukti Phoenix yang masih
hilang. **Tidak ada putaran offline berikutnya yang menaikkan
unbrick; yang tersisa offline hanya menutup peta (§2), donor
memutuskan primitif, lapangan memutuskan sisanya.**

## 1. Nasib lubang brutal12 sesudah brutal13–15

| Lubang brutal12 | Ditutup oleh | Vonis sekarang |
|---|---|---|
| §3.1 Sakelar USB↔UART (celah nomor satu) | brutal13-usb-uart | MATI permukaan host (mux pin + log TX, tanpa RX/perintah); HIDUP diagnosis log kabel khusus |
| §3.2 Modem/CCCI+SCP/SSPM/GZ di LK | brutal13-lk-closure §6 | MATI dari host; parser storage+cert di jalur boot; SSPM/GZ/TEE tanpa loader LK |
| §3.3 LK non-fastboot (hibboot/DFD/thermal/FDT/env/leaf USB/kripto) | brutal13-lk-closure | MATI host-bebas; closure host 358/2.242 terenumerasi |
| §3.4 Recovery userspace dalam (minadbd/payload/SD/UI) | brutal13-recovery-dalam + brutal14-kernel-parser + brutal15-map/exfat | Terpetakan; `.map` baca-arbitrer-ke-verifier (overflow gugur), kernel SD taint pra-signature (exFAT turun kelas), anti-crack/securitycom/PayJoy terpetakan brutal14 |
| §3.5 Isi pasca-gerbang (DA2 pasca-SLA 458, DA1 228, meta/factory/kernel) | brutal14-da2-pasca-sla + brutal15-da2-verify (DA2 saja) | DA2: registry 12+28 + verify chain terpetakan, mati oleh SLA; DA1 228 + meta/factory/kernel userspace tetap isi tak diaudit |
| §3.6 Hardware bawah USB (Type-C/PD/charger/fuel gauge/RPMB/SPMI) | sebagian brutal13 thermal/charger | **Belum ditutup**: PD/Type-C/fuel-gauge/RPMB-internal nol bedah (lihat §4.9) |
| §3.7 Varian build (slot A/B diff, V660/V680, OTA region, DA baru) | brutal13/14-platform (listing saja) | **Belum ditutup**: isi V660 nol hash/daftar isi publik; diff 247 B belum diverifikasi |
| §3.8 Kanal tertutup (grup privat, menu kredit, full OTA internal) | — | Di luar cakupan, tidak berubah |
| §5 offline #2 TXWIN paket 6+ function-pointer | — | **Menggantung** (grep brutal13–15 nol) |
| §5 offline #4 label mode 2 + periode WDT | brutal13-usb-uart sebagian | Label terkoreksi (mux+log, bukan boot_mode=2); **periode WDT/pet tetap penilaian** |
| §5 offline #5 seclib internal + registry DA2 | brutal14/15 (registry+verify) | Registry tuntas; **seclib ASN.1/RSA internal tetap antarmuka saja** (brutal15 §10) |
| §5 offline #6 diff slot A/B + DA generasi baru | — | **Menggantung** |

## 2. Tabel sisa: offline / donor / lapangan

### 2A. Masih bisa diputus offline (bahan sudah ada, urut nilai)

| # | Sisa | Bahan | Nilai vonis |
|---|---|---|---|
| O1 | TXWIN paket 6+: target function-pointer global (`0x276778/0x276790/0x276840/0x276844`) sebagai target tulis 8B/64B | preloader acuan | Satu-satunya sisa offline yang menyentuh primitif hidup A; magnitudo sebelum bedah = karangan |
| O2 | Periode WDT/pet preloader + DA1 dari binary | preloader/DA acuan | Gerbang sesi dua primitif; sekarang penilaian |
| O3 | Verifikasi Image per-CVE kernel selain exFAT: GPT CVE-2026-143295, HID CVE-2024-50302, FUSE CVE-2026-100047, UVC CVE-2024-53104, VFAT (tanpa CVE cocok) | Image 5.10.209 brutal14 | Menutup ekor ΔE_rec satu-satu seperti exFAT brutal15; crash≠kontrol tetap |
| O4 | Parser sisa recovery: zip64, protobuf lite, FEC, liblp/metadata, snapuserd/COW, fastbootd userspace, BCB `@` reachability, retensi BCB, gerbang securitycom jalur wipe/install otomatis, DLC/TKV/tranfs, `/sdcard_dev2`, adoptable | ramdisk acuan | Peta jalur sah + ekor; semua di belakang gerbang recovery |
| O5 | Modul vendor tertutup audit dalam: `mtk-mmc.ko`, `musb_hdrc.ko`, `tran_otg.ko`, `phy-mtk-tphy.ko`, touch/keypad + DTB penuh (pin/VBUS/role) | ramdisk + vendor_boot acuan | Menjawab aktivasi USB host/OTG recovery dari sisi kode (runtime tetap donor) |
| O6 | DA2 pasca-SLA isi handler: sparse parser, OTP/efuse write, format, `dynamic_partition_map`/`set_rsc_info` parser host, cert_file → boot berikutnya, thread ring/packet-length | DA acuan | Nilai kondisional berbayar di luar U; bukan jalur gratis |
| O7 | Seclib internal ASN.1/RSA/SHA baris-per-baris (preloader + DA2 `0x45E90` dst) | preloader/DA acuan | Menutup antarmuka-saja brutal11/15; taint storage/host pasca-SLA |
| O8 | Diff preloader slot A/B 247 B `0x6a89c–0x6a993` | firmware lokal | Varian build; relevansi brick rendah |
| O9 | DA1 pasca-init 228 fungsi + preloader ops varian 40/RPMB internal/DRAMC-UFS PHY depth | DA/preloader acuan | Isi di belakang gerbang keterjangkauan; peta saja |
| O10 | Sudut baru §4 yang bahannya ada: nama partisi DA2 case-mismatch, BCB/bootctrl parser, AVB/vbmeta parser LK, logo parser LK, init/fs_mgr/sepolicy recovery, cert validity/ARB, bootconfig/ramoops | binary acuan | Lihat vonis per sudut §4 |

### 2B. Hanya donor yang memutuskan (jangan unit brick/HP satu-satunya)

| # | Sisa | Keputusan yang diambil |
|---|---|---|
| D1 | TXWIN: akumulasi paket pra-handshake di HW, konsumsi EP0 URB, FS/HS + polling host, pointer-redirect stack | A hidup/mati |
| D2 | DA1 wrap: diskriminator len sedikit di atas DRAM fisik, decode ≥3GiB, DMA gap, chunk penyeberang, WDT sesi | B\|DA1 hidup/mati |
| D3 | Uji kandidat DA2023 + donor segenerasi signer | g_eff tanpa menyentuh unit |
| D4 | Rail UFS/PMIC `0xc7` | donor sacrificial saja, berisiko |
| D5 | Aktivasi USB host/OTG di recovery (VBUS, picker usbotg) + perilaku runtime `.map` (SELinux/cwd) + log UART kabel khusus | ekor recovery + diagnosis |
| D6 | Pemicu exFAT double-free (ENOMEM) di recovery donor | membuktikan/gugurkan syarat brutal15; dampak DoS saja yang terbukti publik |

### 2C. Hanya lapangan unit yang memutuskan (keputusan pemilik unit)

| # | Sisa | Keputusan yang diambil |
|---|---|---|
| L1 | **Bukti Phoenix persis** (error + tahap + identitas DA + keadaan unit sesudahnya) | g2024/g_eff, replay EMSG — penentu termurah, masih hilang sejak brutal12 |
| L2 | Satu boot LK terencana, command baca murni | L_slot kondisional; dump slot lain sehat/tidak |
| L3 | Observasi menu/log recovery bila tercapai (anti-crack/securitycom/PayJoy/snapshot/build) | gerbang jalur sah F1/F2 persis |
| L4 | Oracle PL/DA-signer cadangan sesudah LK gagal, satu boot per kandidat | g per kandidat; gagal = assert hang |
| L5 | Carlcare/kanal servis resmi; kanal rilis securitycom/PayJoy + unlock resmi bila ada (§4.11) | jalur sah berbayar/administratif, di luar U gratis |
| L6 | State unit apa pun: build/slot/misc/BCB/proinfo/frp/efuse/loan/snapshot | semua vonis acuan hanya sekuat asumsi ini |

## 3. Klaim basi / tertinggal antar-putaran (audit)

- **Panel tertinggal bahannya lagi**: panel15 berbahan brutal14;
  bedah brutal15 (`.map` overflow gugur, exFAT turun kelas, DA2
  verify chain) **belum pernah didebat panel**. Arahnya satu:
  ekor ΔE_rec menyusut (dua kandidat bernama melemah/gugur),
  titik K/U tidak digeser bedah mana pun. Angka panel15 sah
  sebagai terakhir terhitung, ekornya sudah basi ke atas.
- Brutal14 "exFAT kandidat parser SD terkuat" **gugur** oleh
  brutal15 (pemicu ENOMEM). Brutal13 "`.map` taint terkuat
  userspace" bertahan kelasnya, kandidat overflow-nya gugur
  brutal15. Brutal14 routing `start_download` **terbalik**,
  dikoreksi brutal15 (khusus preloader substring). Label
  "loan/PayJoy" brutal10/13 **gugur sumbernya** (securitycom),
  efeknya bertahan (brutal14).
- Platform terakhir brutal14 (±19:04 WIB 29 Des); brutal15 tidak
  ada sapuan platform. "Nol material baru" berlaku per cutoff
  itu, bukan sesudahnya.
- Probabilitas tidak bergerak tiga panel berturut (13/14/15:
  U tengah 0,44%) karena putaran-putarannya menutup peta, bukan
  membuka jalur — penyusutan ekor, bukan massa baru. Itu hasil
  yang benar, bukan kegagalan; tapi putaran offline berikutnya
  dengan bahan yang sama akan menghasilkan hal yang sama.

## 4. Sudut baru tak terpikirkan (belum disentuh ledger)

Metode: grep istilah atas 78 berkas `brutal*.md`. "Nol" = nol
sebutan di seluruh ledger brutal; "sekilas" = disebut di daftar
pengecualian brutal12/13/14 tapi nol bedah. Vonis bukti jujur:
hampir semuanya **MATI OLEH GERBANG** (taint storage/pasca-SLA/
pasca-recovery) atau **TAK TERVONIS** (belum dibedah, relevansi
belum diketahui) — tidak satu pun diklaim jalur hidup, dan
magnitudo peluang untuk sudut mana pun sebelum bedah adalah
karangan. Diurut nilai peta, bukan peluang.

1. **Mismatch nama partisi DA2: policy lookup vs GPT lookup**
   (case/whitespace/NUL/panjang). Nol sebutan case-sensitivity
   nama partisi di ledger. Brutal15 membuktikan routing
   substring `preloader` murni nama host dan default tak dikenal
   = policy `02` sama keras; yang belum dicek: apakah lookup
   policy dan lookup part_info memakai normalisasi yang sama.
   Bila beda, nama varian bisa jatuh policy longgar tapi
   partisi keras (atau sebaliknya). Taint host **pasca-SLA** —
   nilai kondisional berbayar, bukan gratis. Offline O10,
   bahan ada. Vonis: TAK TERVONIS, satu-satunya sudut baru
   dengan taint host langsung (di belakang SLA).
2. **Parser struct BCB + bootctrl misc penuh** (command/status/
   stage/slot_suffix, magic/CRC slot info di LK). Nol sebutan
   parser BCB/bootctrl-CRC. Ledger hanya memakai reason BCB
   (brutal14) dan set_active menulis misc (brutal11); parser
   yang membaca state itu di LK/recovery belum dibedah.
   Taint storage, gerbang LK/recovery tercapai. Nilai: membaca
   state unit dari dump kelak, bukan celah host. MATI OLEH
   GERBANG sebagai tuas, HIDUP sebagai peta diagnosis.
3. **AVB/libavb vbmeta parser LK penuh + oemkeystore +
   anti-rollback index**. Nol sebutan libavb/ARB; vbmeta parser
   sekilas satu kali. Rantai boot slot aktif lolos AVB adalah
   gerbang jalur sah (brutal14 §5) tapi parsernya sendiri tidak
   pernah dibedah baris-per-baris. Taint storage. MATI OLEH
   GERBANG host; peta gerbang jalur sah belum tuntas tanpa ini.
4. **Logo partition image parser + LCM/panel init + touch
   firmware di LK**. Nol sebutan parser logo/LCM/touch-firmware
   (brutal12 §3.3 menyebut display/logo sekilas, brutal13 tidak
   menutupnya). Taint storage/DT, jalan otomatis di boot LK.
   MATI OLEH GERBANG; relevansi brick rendah kecuali DoS rantai
   boot seperti modem brutal13.
5. **Recovery init userspace: init.rc, fs_mgr fstab parser,
   sepolicy parser, property service**. Nol sebutan
   sepolicy/fs_mgr-parser. Bahan ada di ramdisk acuan. Taint
   ramdisk tepercaya — bukan permukaan penyerang; nilai peta:
   siapa mount apa, SELinux enforcing atau tidak (pengecualian
   brutal15 §6.4 `tran_disable_selinux` belum dibedah), urutan
   layanan fastbootd/minadbd. TAK TERVONIS sebagai peta,
   MATI sebagai celah (inputnya image bertanda tangan).
6. **TEE/ATF image (tee1/2) + keymint/Widevine + RPMB sisi
   secure**. Nol sebutan bl31/TEE-OS/keymint/Widevine;
   TrustZone sekilas. Brutal13 membuktikan LK tidak memuat
   GZ/TEE; isi image TEE dan parser SMC dari kernel/LK belum
   disentuh sama sekali. Bahan image TEE belum terinventaris
   lokal. Gerbang cert-chain. MATI OLEH GERBANG; lubang peta
   terbesar yang tersisa secara ukuran, terkecil relevansinya
   ke brick pra-auth.
7. **Modem internal + CCCI kernel shared-memory + connsys
   WMT WiFi/BT firmware loader**. Nol sebutan WMT/CCCI-kernel/
   modem-internal; connsys sekilas dua kali. Loader LK tuntas
   brutal13; firmware modem itu sendiri dan driver kernel yang
   memarse responsnya belum. Taint firmware storage, gerbang
   Android/kernel jalan. MATI OLEH GERBANG brick.
8. **Jendela validitas cert + waktu RTC + anti-rollback
   efuse dalam verifikasi**. Nol sebutan notAfter/validity/ARB.
   Seclib/LK memeriksa hash/sig/versi (brutal11/15); apakah
   masa berlaku cert dan indeks rollback diperiksa, dan dari
   jam apa, belum pernah ditanyakan ke binary. Offline bahan
   ada. TAK TERVONIS; kalaupun longgar, taint-nya image
   storage, bukan host.
9. **USB PD/Type-C CC + fuel gauge + charger IC**. Nol sebutan
   Type-C/PD; fuel gauge sekilas dua kali; brutal12 §3.6
   menamainya, brutal13 hanya thermal/charger LK. Relevansi
   bukan parser: variabel daya/timing sesi TXWIN/DA1 di donor
   (negosiasi PD mengubah arus/timeout) dan tanda diagnosis.
   Donor/lapangan, bukan offline. TAK TERVONIS sebagai
   variabel sesi.
10. **Kernel parser partisi internal persisten: f2fs/ext4/
    erofs + metadata/snapshot COW geometry**. Brutal14 tabel
    #11 menandainya "bukan permukaan SD" dan berhenti; parser
    yang memount userdata/metadata korup di recovery belum
    dibedah. Taint state unit sendiri. MATI OLEH GERBANG
    recovery; nilai diagnosis state.
11. **Kanal sah administratif yang belum pernah diaudit**:
    rilis securitycom/PayJoy resmi, unlock bootloader resmi
    Transsion/Itel, garansi/board-swap Carlcare, trade-in.
    Nol sebutan unlock-resmi/rilis-securitycom/board-swap di
    ledger. Bukan permukaan teknis; bukti keberadaan kanal
    untuk unit ini nol dan tidak diklaim ada. Lapangan L5,
    keputusan pemilik unit. TAK TERVONIS — dan satu-satunya
    sudut yang bisa menyelesaikan loan/anti-crack tanpa
    primitif apa pun bila kanalnya nyata.
12. **Image sesama grup Transsion MT6833 (Infinix/Tecno)
    signer sama**. Pinjaman vendor lain mati tiga gerbang
    (brutal12 baris 30); sesama grup dengan signer generasi
    sama belum pernah diuji sebagai bahan diff/oracle. Nol
    sebutan. Bahan sah belum ada lokal; jangan klaim signer
    sama sebelum hash/cert dibandingkan. TAK TERVONIS,
    bersyarat bahan.
13. **Bootconfig/cmdline parser kernel + ramoops/pstore/
    expdb parser sisi host**. Nol sebutan bootconfig/ramoops.
    Taint cmdline dari LK/env (storage); expdb dibaca dump
    LK (brutal11) tapi parser isinya untuk diagnosis belum
    dipetakan. HIDUP DIAGNOSIS potensial, MATI sebagai tuas.
14. **Input fisik lain sebagai pemicu mode**: tray SIM/SD,
    headset jack, hall sensor, fingerprint fisik, eSIM/NFC/SE.
    Nol sebutan headset/hall; NFC/eSIM sekilas brutal12.
    Semua gerbang Android/TEE/menu yang sama. MATI OLEH
    GERBANG; dicatat supaya daftar permukaan fisik lengkap,
    bukan karena menjanjikan.
15. **Host-side parser Phoenix/SPFT (scatter/auth file) +
    protokol SLA dari capture**. Ledger memakai Phoenix
    sebagai oracle tahap; parser host dan format auth-nya
    sendiri belum dibedah. Bukan permukaan unit; nilai hanya
    bila capture L1 kelak ada (replay R). TAK TERVONIS,
    bersyarat capture.

Yang **bukan** sudut baru (sudah disebut ledger, jangan daur
ulang sebagai temuan): fault injection/glitching (panel4/5/7/11
+ brutal4-pmic — hardware, di luar mandat pemilik unit),
PNG/libpng recovery (brutal13 §8, taint ramdisk), AT command/
meta-factory userspace (brutal12 §3.5/§5, pasca-gerbang),
proinfo/nvram/calibration (nama partisi di allowlist/policy,
isi parser belum — masuk O9/O10 kelas storage), USB hub/FS-HS
(variabel donor D1 sejak brutal12).

## 5. Pengecualian eksplisit (1% + di luar cakupan)

Audit ini berlaku untuk ledger brutal12–15 + binary acuan yang
mereka pakai (preloader `44a9722d…717d9`, LK `a487d88c…068a`,
DA `fd05df0a…3d02`, vendor_boot V571, kernel 5.10.209). Di
luarnya: build/state/efuse/loan/slot/misc unit brick (nol data),
tahap gagal Phoenix, isi V660/V680 dan OTA region lain, material
privat/berbayar/grup tertutup, isi TEE/modem/meta/factory/system/
vendor userspace, perilaku HW (USB FIFO/flow, DMA, WDT, PMIC,
UFS PHY, PD), dan material publik sesudah cutoff platform
brutal14 ±19:04 WIB 29 Des 2026. Grep "belum disentuh" sekuat
istilah yang dipilih; sinonim yang tidak dicoba bisa menyembunyi-
kan sebutan — vonis §4 adalah "tidak ditemukan di ledger",
bukan "terbukti tidak pernah dipikirkan siapa pun". Tidak ada
eksekusi/flash/sentuh HP/kirim pesan/beli dalam putaran ini;
§2B/2C adalah rancangan keputusan pemilik unit, bukan instruksi
yang dijalankan.

**Vonis akhir brutal16: cakupan peta pra-auth acuan sekarang
tuntas sampai kernel dan pasca-SLA, empat sisa offline brutal12
masih menggantung (TXWIN paket 6+, WDT, diff slot, seclib
internal), lima belas sudut baru terdaftar dengan vonis bukti
masing-masing — nol di antaranya jalur hidup terbukti, satu
ber-taint host di belakang SLA (nama partisi DA2), satu
administratif (kanal rilis/unlock resmi), sisanya storage/
gerbang/diagnosis — dan penentu termurah tidak berubah sejak
brutal12: tahap gagal Phoenix. Tanpa data lapangan itu, putaran
berikutnya hanya bisa menutup peta lebih rapat; ia tidak akan
menaikkan unbrick.**
