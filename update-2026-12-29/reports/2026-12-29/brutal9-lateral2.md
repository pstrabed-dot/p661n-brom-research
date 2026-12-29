# Brutal9 lateral2 — sudut tak terpikirkan gelombang dua, P661N (29 Des 2026)

Offline + web publik saja. Tidak login/beli/pesan/grup privat/sentuh
HP/flash/unduh paket. Unit brick anonim. Acuan dibaca: `brutal7-lateral.md`,
`brutal8-platform-lateral.md`, plus `brutal9-lk-recovery-oracle.md`
(paralel, untuk kombinasi oracle+LK+recovery — tidak diduplikasi di sini).
Binary diverifikasi ulang sesi ini: preloader `preloader_b_143_8ysh.img`
4.194.304 B sha256 `44a9722d…717d9`; LK `lk_b_135_88ez.img` 2.097.152 B
sha256 `a487d88c…068a`. Web dicek 29 Des 2026 ±16:25–16:45 WIB.
Label: **[BINARY]** offset file acuan, **[PRIMER]** halaman dibuka,
**[AGREGATOR/KLAIM]** indeks/blog tanpa log perangkat.
Catatan alat: satu fetch publik timeout, tidak diulang; halaman yang sama dibuka via fetch teks publik. Itu batas cakupan, bukan bukti isi paket.

## Vonis ringkas

**Tidak ada jalur unbrick free baru.** Sembilan sudut diuji; hasilnya
tiga penajaman diagnosis + enam vonis mati/bersyarat lama yang kini
berbukti lebih keras:
1. KPOC/off-mode-charge butuh LK+kernel; charger-only di preloader
   hanya deteksi + arus awal, bukan mode tulis/diagnosis baru.
2. Tabel mode AT/META/FACTORY lengkap dari string binary; tidak ada
   token ATE tersembunyi di luar yang sudah terpetakan.
3. Kombinasi tombol lain: hanya 3keys (VolUp+VolDown+uuswitch) di
   preloader + recovery/factory key di DT LK; download-key BootROM
   dead string. Tidak ada combo BROM.
4. USB: PL hanya CDC ACM 0e8d:2000; LK memuat pasangan 0e8d:201c di
   wilayah DT (file 0xdcbec) — kandidat PID fastboot, belum terbukti
   descriptor; META 0x2007 tidak ada di binary PL/LK (userspace).
5. Oracle signer DA diperdalam: generasi DA lokal terinventaris hash;
   string `DA SLA Customer Disabled.` ada di sebagian DA — itu string
   cabang, bukan bukti SLA mati di unit Transsion.
6. OTA exact-source: nol paket OTA P661N terindeks; yang baru
   terkonfirmasi primer adalah listing scatter V660 (bukan OTA).
7. Kombinasi oracle+LK+recovery: eksklusif per boot (brutal9-oracle).
8. Vendor MT6833 longgar: kelonggaran semua keputusan vendor/efuse/
   signer, tidak bisa dipinjam host.
9. Kesalahan scatter/DA publik (4032/8038/0x7024) adalah oracle
   diagnosis kelas masalah, bukan celah; mengedit scatter = bahaya.
Probabilitas unbrick gratis tidak digeser (±1–2% debat panel).

## 1. Mode charger / off-mode charging (KPOC)

Bukti binary sesi ini:
- PL: `[mt_charger_type_detection]` file 0x50069, `start charging...`
  0x500cc, `[PL][BATTERY] No Charger, Power OFF !` 0x5011b,
  `charging current=%d charger volt=%d` 0x50185, `USB/charger boot!`
  0x58b47. Jadi preloader memang mendeteksi charger dan bisa mulai
  arus awal + power-off bila tak ada charger — konsisten brutal7 §5
  (tahan sesi protokol sebagai preservasi, arus penuh belum terbukti).
- LK: `Kernel Power Off Charging with Charger/Usb` file 0x84678,
  `...without Charger/Usb` 0x846ac, `< Kernel Power Off Charging
  Detection Ok>` 0x84db0, `Bypass Kernel Power off charging mode and
  enter Alarm/Meta/Normal Boot` 0xa8350/0xa8394/0xa83d4,
  `[mt65xx_bat_init] KPOC+PWRKEY => change boot mode` 0xbff24,
  `oem off-mode-charge` 0xae3ec, env handler 0xa8314/0xa8334,
  DT `mode-kpoc` 0x130c3e, `lk_charger` 0x13558f.
- Ledger: `oem off-mode-charge` locked hanya menulis env, mati bila
  sec_usbdl aktif (brutal5-lk-pintu); KPOC powerkey → reset,
  cabut charger → power off (bukan download).

Sudut baru yang diuji: (a) charger-only tanpa USB data sebagai
"boot aman" yang melewati handshake lalu KPOC — KPOC adalah boot
kernel dengan ramdisk charger; rantainya = rantai recovery brutal9-
oracle §1b (boot+vendor_boot+AVB), jadi unit yang LK/kernel-nya mati
tidak sampai KPOC, dan unit yang sampai KPOC membuktikan rantai
linux hidup (tanda, bukan tuas). (b) Alarm boot bypass KPOC
(0xa8350): RTC alarm hanya memilih boot normal/meta/alarm di LK;
tidak menulis state BootROM/preloader. (c) Baterai sangat rendah:
PL power-off tanpa charger (0x5011b) berarti boot cek LK dengan
baterai kritis bisa mati di preloader sebelum handshake — variabel
lapangan, bukan celah; cas dulu tanpa boot berulang (brutal6).
**Vonis: MATI sebagai jalur, HIDUP sebagai tanda rantai linux +
variabel daya. Keyakinan tinggi (string+ledger), sedang untuk arus
cas selama tahan-sesi preloader.**

## 2. Factory / META / ATE

Enumerasi string mode PL lengkap sesi ini (wilayah file 0x54f0e–0x5503b):
`AT+`, `AT+NBOOT`, `AT+OK`, `AT+UNKONWN` [sic], `METAMETA`,
`tran_meta_auth failed.`, `meta_com_id = %d`, `ATEM0001`, `ATEM0002`,
`ATEMATEX`, `FACTFACT`, `TCAFTCAF`, `ADVEMETA`, `ATEMEVDX`,
`FACTORYM`, `MYROTCAF`, `FASTBOOT`, `TOOBTSAF`, `METAFORB`,
`%s '%s' is forbidden!`. Tidak ada token AT/ATE lain di PL maupun LK
(pencarian `AT+`/`ATEM` seluruh binary: hanya daftar ini). Jadi
"ATE" bukan mode tersembunyi terpisah — ATEM* adalah balasan
challenge META (brutal3 §1.2), AT+NBOOT = ADVEMETA mode 5.
- METAMETA mode 1: tran_meta_auth 12+16 B + forbidden efuse.
- FACTFACT mode 4 / ADVEMETA+AT+NBOOT mode 5: forbidden flag sama.
- FACTORYM mode 6: tanpa forbidden flag, baca 12 B meta_com_id,
  tetap butuh LK+kernel+factory userspace; tidak melewati logo
  verify (brutal7 §9). Kemampuan tulis factory userspace tidak
  diaudit dan tidak terjangkau tanpa rantai linux.
- fast_meta: proinfo/GPIO + `In fast meta, bypass usb handshake.`
  PL 0x55446; input fisik/proinfo, bukan host (alternatif-praauth §4).
**Vonis: MATI pra-auth, keyakinan tinggi.** Satu-satunya asimetri
tetap FACTORYM tanpa forbidden — dan itu sudah di ledger, bukan baru.

## 3. Kombinasi tombol lain di preloader/LK

- PL: satu-satunya combo kode = 3keys 0x235c04: VolUp (key0) +
  delay 20 ms + VolDown (key1) + uuswitch_check 0x240da4 →
  boot_mode=2 (meta/UART menurut timing-assert §1b; label mode 2
  di ledger lain juga dipakai recovery RTC — jangan samakan tanpa
  bukti PLPL; yang pasti: bukan BROM, bukan pindah slot).
  String `3keys pressed: uuswitch working ...` PL 0x58361.
  VolDown sendiri tidak mengubah apa-apa (timing-assert).
- `download keys are pressed` PL 0x545f4: dead string tanpa xref
  (brutal7 §8) — combo download-key BootROM tidak ada di build ini.
- LK DT: `mediatek,kpd-hw-pwrkey` 0x85f28, `kpd-hw-rstkey` 0x85f58,
  `kpd-hw-recovery-key` 0x85f90, `kpd-hw-factory-key` 0x85fb0,
  `kpd-hw-map-num/init-map` 0x8606c/0x86084, `keypad dts not found`
  0x860a0. Artinya LK punya pemetaan recovery/factory key dari DT —
  tapi itu sesudah LK jalan; tombol tidak menciptakan LK.
- Long-press power PMIC = reset paksa kelas power-cycle
  (`pmic: long power key press reboot!` PL 0x589c2), menghabiskan
  retry bersyarat yang sama seperti boot biasa.
- Klaim web generik "VolUp+VolDown+colok = BROM" **[KLAIM]** tidak
  berlaku Transsion MT6833: nol log 0x0003 (brutal8 §3), dan kode
  di atas menunjukkan combo itu justru masuk 3keys meta/UART.
**Vonis: MATI sebagai BROM/tulis, keyakinan tinggi. Nilai lapangan
satu: hindari VolUp+VolDown saat boot cek LK (mengalihkan mode).**

## 4. USB descriptor/class lain

- PL **[BINARY]**: template device descriptor file 0x69088,
  VID 0x0e8d PID 0x2000 di 0x69090, class CDC; interface CDC comm
  (02/02/01) + CDC data (0x0a), EP1 bulk + EP3 interrupt
  (audit-usb-endpoint). Pencarian pasangan VID/PID di PL: hanya
  0e8d:2000. Tidak ada RNDIS/MTP/ADB/mass-storage di preloader.
- LK **[BINARY]**: pasangan 0e8d:201c ditemukan tepat satu kali,
  file 0xdcbec, di wilayah data DT (dikelilingi tabel SYS_LAST_*),
  bukan template device descriptor (tidak ada pola 12 01 valid
  dengan VID/PID itu di LK). String `MediaTek` 0xad9cc / `Android`
  0xad9d8 ada (kandidat iManufacturer/iProduct fastboot), gadget
  tunggal (`only one gadget supported` 0xbdb30), HS/FS 0xbdda4/
  0xbddbc. Penajaman brutal6 §pengecualian ("VID/PID fastboot LK
  tidak dibuktikan"): kandidat PID fastboot LK = 0x201c dari DT,
  **belum** terbukti descriptor yang benar-benar disajikan —
  buktikan hanya dari enumerasi unit hidup/donor, jangan klaim.
- META 0x2007: pasangan 0e8d:2007 tidak ada di PL maupun LK —
  konsisten enumerasi META dibuat meta userspace kernel, bukan
  PL/LK (brutal8 §9.4, brutal9-oracle §4).
- Class request CDC 0x20–0x23 + standard request saja; vendor
  request ditolak (audit-usb-endpoint). SET_CONFIGURATION nilai
  sembarang = re-init endpoint, variabel donor TXWIN saja
  (brutal7 §7).
**Vonis: MATI sebagai celah, keyakinan tinggi; satu penajaman
diagnosis (kandidat PID LK 0x201c, keyakinan rendah-sedang).**

## 5. DA generasi signer oracle, diperdalam

Inventaris lokal sesi ini (hash dihitung ulang, tail = 256 B terakhir
= wilayah sig menurut fuzz-protokol §6):
- DA1: `MT6833_DA1.bin` 330.088 B, `(1)` 335.944, `(2)` 338.104,
  `MT6833_Preloader_DA1` 333.080, `MT6833_2025_DA1` 335.824
  (= Vivo_Loader), `MT6833_15_2025_DA1` 337.208 (= Oppo/Realme).
  Semua tail256 berbeda → signer/material beda per generasi/vendor.
- DA2: beberapa berkas 410.108 B berbagi tail256 identik
  (`29ba2e3e…`) walau isi kepala beda — sig DA2 tidak membedakan
  generasi sejelas DA1; oracle stage yang menentukan tetap DA1
  di preloader, bukan DA2.
- String `DA SLA Customer Disabled.` **[BINARY]** ada di
  Vivo/2025 DA1+DA2, Preloader_DA1, Common_DA2; tidak ada di
  Oppo/15_2025. Di berkas yang sama tetap ada `sla_verify.`,
  `SLA signature invalid.`, `SLA PASS`, `devc_get_sla_enabled_status`
  — jadi string itu cabang log bila status SLA customer mati,
  **bukan** bukti DA itu bebas SLA di unit Transsion: status dibaca
  dari device/efuse saat runtime, dan gerbang pertama tetap sig
  DA1 oleh preloader (0x7024 bila ditolak + assert hang,
  brutal9-oracle §5a). Mengirim DA "SLA disabled" vendor lain ke
  P661N tetap mati di signer bila kuncinya beda (brutal7 §3b).
- Harga oracle tidak berubah: satu boot per kandidat, gagal =
  assert hang, sukses tanpa jump = flag ter-set lalu long-press.
  Urutan kandidat bila pernah dipakai: DA sah generasi terbaru
  untuk device ini dulu (brutal9-oracle §5a).
**Vonis: HIDUP diagnosis generasi signer (sedang), MATI unbrick
(tinggi). String SLA-disabled bukan jalan pintas — gugur eksplisit.**

## 6. OTA exact-source: sumber paket publik

- Pencarian publik 29 Des: nol paket OTA (full/incremental) P661N
  terindeks. OTAChecker punya banyak OTA Transsion incremental
  exact-from (mis. itel lain, pola `Incremental update: requires
  the exact from build`) tapi query P661N tidak mengembalikan
  entri P661N **[AGREGATOR]**. https://otachecker.com/devices
- **[PRIMER, dibuka 29 Des]** Listing scatter terbaru terkonfirmasi:
  `P661N-H334IJKLN-T-GL-250723V660.zip`, 6,76 GB, tanggal listing
  2026-11-29, kategori P661N — ini paket scatter DA, **bukan OTA**,
  tidak diunduh (di luar izin sesi). Artinya garis firmware publik
  P661N mencapai V660 (Jul 2025), lebih baru dari V641 yang dikenal
  ledger; isi/preloader-nya tidak terverifikasi sesi ini.
  https://support.halabtech.com/index.php?a=downloads&b=file&id=1163754
- Mekanisme exact-source sudah terbukti binary recovery acuan
  (brutal9-oracle §3): pre-device, pre-build=fingerprint persis,
  SPL tidak downgrade, otacerts releasekey. Scatter V660 tidak
  memenuhi syarat sideload apa pun (format + tanda tangan beda).
- Sumber sah yang tersisa bila recovery hidup + build terbaca:
  OTA yang server berikan untuk fingerprint persis itu, atau full
  OTA resmi bila suatu hari terindeks. Keduanya belum ada di tangan.
**Vonis: BERSYARAT berlapis (mekanisme tinggi, peluang rendah);
paket publik hari ini nol untuk sideload. V660 hanya relevan
sebagai bahan diff preloader pasca-V641 bila diperoleh sah.**

## 7. Kombinasi oracle + LK + recovery

Sudah diputus brutal9-lk-recovery-oracle §5–6, diringkas tanpa
duplikasi: satu boot satu cabang (byte pertama 0xa0 oracle/DA vs
string FASTBOOT LK saling eksklusif di jendela handshake yang sama);
recovery selalu sesudah LK terbukti (tidak ada pemicu recovery dari
host pra-LK); oracle tidak mengubah keputusan LK/recovery sehingga
bukan boot pertama; DA-signer urutan terakhir. Kombinasi baru yang
diuji di sini dan gugur: (a) oracle PMIC dulu untuk "memastikan
daya" sebelum LK — membakar boot + decrement retry yang sama,
padahal getvar battery-voltage LK menjawab hal yang sama bila LK
hidup, dan bila LK mati oracle daya tidak membuka LK; (b) FACTORYM
sebagai pengganti recovery — butuh rantai linux yang sama tanpa
menu sideload; (c) KPOC sebagai bukti recovery — KPOC membuktikan
kernel charger, bukan recovery UI/sideload (§1).
**Vonis: urutan brutal9-oracle berdiri, keyakinan tinggi.**

## 8. Build MT6833 vendor lain konfigurasi longgar

- Samsung A146P GFH type8=0: keputusan vendor, tidak bisa dipinjam
  (brutal7 §3, tiga gerbang). Build terbaru tetap EZK1 Nov 2026
  (brutal8 §8) — belum ada donor diff pasca-patch Des.
- Xiaomi gold/light BROM cmd-enabled + config longgar: dijelaskan
  GFH+efuse vendor (brutal5-efuse, brutal7 §11); bukan konfigurasi
  yang bisa disuntik ke unit Transsion.
- Oppo/Realme gelombang PL-exploit Des 2026 + DA 15_2025 lokal:
  DA-nya ada di tangan (§5) tapi signer-nya bukan signer P661N;
  klaim vendor tool MT6833 tetap tanpa log Transsion (brutal8 §7).
- Vivo/Common DA string SLA-disabled: §5, cabang log, bukan
  kelonggaran yang transfer.
- Satu-satunya pinjaman yang hidup tetap pengetahuan: diff
  pasca-patch vendor lain untuk lokalisasi CVE-2026-68669, menunggu
  paket Des 2026+ terindeks (brutal8 §8).
**Vonis: MATI dipinjam, keyakinan tinggi.**

## 9. Kesalahan scatter/DA publik sebagai oracle

Pola publik **[AGREGATOR/KLAIM, konsisten antar-sumber, tanpa log
P661N]**: SPFT 4032/BROM CMD fail = DA/scatter/preloader/auth tidak
cocok model atau SLA; 8038 PMT changed = layout scatter ≠ layout
unit; 0x7024 DAA_SIG_VERIFY_FAILED = signer DA ditolak preloader;
SLA "Server is not authenticated" = DA lolos stage, mati di SLA
(analog MT6789 brutal8 §4). Nilai lateralnya: respons error
mengklasifikasikan **tahap** kegagalan (signer vs SLA vs layout)
tanpa menulis — oracle yang sama kelasnya dengan §5, dengan harga
boot yang sama. Yang gugur eksplisit: mengedit scatter (nama chip/
layout) untuk "memaksa" cocok — scatter adalah peta alamat; peta
salah menulis partisi di alamat salah, termasuk preloader.
https://gsm6.com/sp-flash-tool-error-4032/
https://gsm6.com/mediatek-scatter-file-chipset-mismatch-error-2027/
**Vonis: HIDUP diagnosis tahap (sedang), MATI sebagai celah
(tinggi). Error Phoenix persis tetap data termurah yang belum ada.**

## Vonis akhir + pengecualian eksplisit (99%)

Tidak ada jalur unbrick free baru dari gelombang dua. Penajaman
nyata: enumerasi token AT/META lengkap tanpa ATE tersembunyi;
KPOC = tanda rantai linux, bukan tuas; kandidat PID fastboot LK
0x201c dari DT (belum terbukti descriptor); inventaris hash DA
menunjukkan oracle signer hidup di DA1 dan string SLA-disabled
bukan jalan pintas; listing scatter V660 terkonfirmasi primer tapi
bukan OTA dan isinya belum terverifikasi; nol OTA exact-source
P661N terindeks. Urutan lapangan tidak berubah: bukti Phoenix →
satu boot LK terencana (hindari VolUp+VolDown, baterai cukup) →
dump → nilai offline → keputusan tulis terpisah; oracle/DA-signer
cadangan; TXWIN donor; rail donor-only.

Pengecualian eksplisit (1% + di luar cakupan): (a) build/state
slot/misc/efuse/PayJoy unit brick tidak diketahui — semua vonis
offset/isi acuan hanya sekuat asumsi sekelas; (b) isi paket V660
dan OTA tidak terindeks tidak terverifikasi (tidak diunduh sesi
ini; satu fetch publik timeout, tidak diulang);
(c) PID 0x201c belum dibuktikan enumerasi nyata; label boot_mode=2
3keys vs recovery belum disamakan dari PLPL; (d) analog MT6789
untuk signer/SLA/sideload belum teruji MT6833; (e) grup privat,
menu vendor berlogin/kredit, komentar tak terindeks tidak disentuh.
Ketiadaan publik bukan bukti mustahil; cukup untuk "tidak terbukti,
tidak berubah".
