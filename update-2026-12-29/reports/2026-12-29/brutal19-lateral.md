# Brutal19 sudut D — lateral tak terpikirkan P661N free unbrick (29 Des 2026)

Offline + web publik. HP tidak disentuh, tanpa PoC/payload/flash/
login grup privat/kirim pesan/beli. Unit brick anonim.
Acuan anti-ulang dibaca sesi ini: ledger aio-hardbrick,
ledger `aio-brom-research-ledger.md`, brutal17 (da2-nama-mismatch,
diff-slot, txwin-paket6, wdt, panel), brutal18 (avb-lk, bcb-bootctrl,
init-fsmgr, panel, platform), plus inventaris lateral lama
brutal4-permukaan-baru, brutal7-lateral, brutal8-platform-lateral,
brutal9-lateral2, brutal16-cakupan-sisa §4. Metode anti-daur-ulang:
grep istilah atas seluruh arsip laporan lokal (`*.md`) sebelum mengklaim baru;
"baru" di bawah = nol bedah/nol sebutan di ledger brutal, dibuktikan
grep sesi ini. Bahan lokal dihitung ulang: GPT `gpt_sdc_1m_21_vixl.bin`
(58 entri), PL `preloader_b_143_8ysh.img`, LK `lk_b_135_88ez.img`
sha256 `a487d88c…068a`, DA `MT6833_2.bin`, `tee_b_142_d139.img`
8.388.608 B sha256 `fc600fa5…0f5b`, `sspm_b_144_lta3.img`
1.048.576 B sha256 `600f5cd3…81f5`, `logo_b_stock_3_h1jm.img`
8.388.608 B sha256 `5b4d1ce7…f0f0` (= logo_a stok, identik).
Web primer via Moli: gadgetmaya berhasil; lore.kernel.org timeout
parser; deepwiki persetujuan tidak terjawab tepat waktu dan
**tidak diulang** — isinya hanya dari crawl pencarian, dilabeli
agregator. Klaim vendor tanpa log P661N = gugur eksplisit (§11).

## 0. Vonis ringkas

**Tidak ada sudut lateral baru yang hidup sebagai tuas gratis.
Probabilitas unbrick gratis tidak digeser putaran ini** (jangkar
panel18 tetap). Yang didapat: lima penutupan peta yang belum pernah
masuk ledger — (1) sensor hub SCP: partisi ada, konsumennya LK
storage-taint, nol permukaan pra-LK; (2) image TEE ternyata ada
lokal (brutal16 §4.6 salah inventaris) dan isinya ATF bl31 + GZ,
bukan TA client yang bisa diumpan host; (3) eSIM/NFC/SE memang
tidak ada di perangkat ini — permukaan itu nol secara hardware,
bukan sekadar gerbang; (4) validitas waktu cert tidak diperiksa
PL/LK/DA (nol parser X.509/notAfter) — brutal16 §4.8 tertutup,
tetapi taint-nya tetap image storage; (5) provisioning UFS/RPMB
di DA (`devc_set_ufs_config`, `ufs_aio_configure_new_ufs`, RPMB
write-protect) nol sebutan ledger dan seluruhnya pasca-SLA.
Ditambah analisis oracle baru: oracle timing/error OAEP DA2
(kelas Manger) mati secara struktur — tanpa ciphertext target
tertangkap ia tidak menghasilkan apa-apa, dan dengan ciphertext
tertangkap replay EMSG sudah lebih kuat; sesi latch membatasi
query. PMIC/RTC/alarm/charger/PD/factory/logo semuanya sudah
di ledger atau mati oleh gerbang yang sama; nilai sisanya
diagnosis state, bukan tuas.

## 1. Sensor hub / SCP — BARU, MATI OLEH GERBANG (keyakinan tinggi)

- Ledger: "sensor hub" nol sebutan; SCP disebut sekilas
  (brutal11/13 daftar partisi). Belum pernah dibedah sebagai
  permukaan.
- GPT acuan memuat `scp_a/scp_b` di antara `dpm` dan `sspm` —
  jadi koprosesor sensor memang ada di layout P661N. Image SCP
  sendiri **tidak ada lokal** (yang ada `sspm_b`, tinysys-sspm,
  string IPI/PWRAP/GPUPM, nol string sensor — SSPM bukan sensor
  hub).
- Konsumen pra-Android satu-satunya: LK `load_scp` (file
  `0xa7268`), `load_scp_image` (`0xa79b4`, log `0xa773c` "%d bytes
  (max size=0x%x)"), `platform/mt6833/mt_scp.c`. Inputnya image
  partisi storage; PL dan DA nol string `scp`, nol string
  `sensor` (PL/DA; LK hanya thermal-sensor/imgsensor DT).
- Kelas arsitekturnya (primer publik, chip lain): patch kernel
  13 Des 2026 MT6983 — sensor terhubung ke SCP, firmware SCP
  membaca sensor, AP bertukar IPI + ring shared-memory, firmware
  dimuat bootloader, start lewat secure monitor
  (lore.kernel.org, crawl pencarian sesi ini; fetch Moli timeout,
  jadi label **[AGREGATOR/crawl]**, bukan primer terbaca).
  MT6833 bukan MT6983 — pola kelasnya sama, detailnya tidak
  diklaim.
- Vonis: tidak ada jalur host→SCP sebelum LK+kernel jalan;
  sensor fisik (accel/gyro/ALS/prox) tidak punya parser host.
  Kalaupun firmware SCP cacat, taint-nya image bertanda tangan.
  **MATI sebagai tuas; peta tertutup.**

## 2. TrustZone/TEE client — inventaris dikoreksi, MATI OLEH GERBANG

- brutal16 §4.6: "bahan image TEE belum terinventaris lokal".
  **Koreksi: ada.** `tee_b_142_d139.img` 8 MiB, header GFH nama
  `atf`, payload di `0x200` berawalan `EET KTM` (MTK TEE
  terbalik), isi nontrivial sampai `0xefd55`. String terbaca:
  `plat/mediatek/common/bl31_fiq_handler.c` (`0x28fae`),
  `atf-ramdump-reserved`, `GZ CONFIGS/GZ RESERVE MEM SIZE/GZ
  EXEC START OFFSET` (`0x2998e–0x29aa7`), RGU-ATF dump register.
  Jadi partisi `tee` = ATF bl31 + pemuat GZ (GenZone), dan ada
  partisi `gz_a/b` terpisah di GPT.
- Nol string keymint/Widevine/TA di PL/LK/DA (brutal4 sudah
  mencatat secure-element/keymaster/gatekeeper 0 string; sesi ini
  dikonfirmasi ulang). Klien TEE (keymint dsb.) hidup di Android
  userspace; SMC dari LK hanya DEVAPC (brutal4). PL `gz_init`/
  `gz rpmb_key fail` (`0x53459`) inputnya image storage + RPMB.
- Vonis: tidak ada TA/client yang bisa diumpan host pra-auth;
  parser SMC sisi kernel di belakang gerbang Android.
  **MATI OLEH GERBANG; lubang inventaris brutal16 tertutup.**

## 3. eSIM / modem / NFC / SE — permukaan NOL secara hardware

- **[PRIMER, Moli 29 Des]** Spek P661N: SIM Dual nano, **eSIM
  Not supported, NFC Not supported**
  (https://www.gadgetmaya.com/product/itel-p55-5g/). Agregator
  spek, bukan situs resmi itel — tetapi konsisten dengan binary:
  PL/LK/DA nol string `esim|euicc`, dan brutal4 mencatat NFC
  hanya DT/prop LK tanpa konsumen pra-Android.
- Modem: `md1img_a/b` di GPT, loader LK tuntas brutal13, CCCI
  kernel brutal16 §4.7. AT/META userspace pasca-LK (brutal12).
  SIM fisik tidak punya jalur ke AP sebelum modem+kernel jalan;
  STK/toolkit di belakang Android.
- Vonis: eSIM/SE/NFC **bukan gerbang — perangkatnya tidak ada**
  (keyakinan tinggi untuk eSIM/NFC dari dua sumber independen:
  spek + nol string). Jangan usulkan lagi sudut ini untuk P661N.

## 4. Validitas cert + jam RTC — brutal16 §4.8 TERTUTUP (peta)

- Grep sesi ini PL/LK/DA: `notafter|notbefore|validity|x509`
  = **nol** di ketiganya; satu-satunya "expired" adalah
  `[RTC]Expired alarm` (PL) dan `RPMB write counter is expired`
  (PL/LK/DA). Parser cert2/GFH adalah parser custom hash+sig
  (ledger CVE-2025-20730), bukan X.509 — tidak ada masa berlaku
  yang bisa kedaluwarsa atau dipalsukan lewat jam RTC.
- PL memang membaca RTC (`Current RTC time:[%d/%d/%d %d:%d:%d]`
  `0x5830b`, `check Boot status-RTC` `0x5892c`, `[RTC]rtc
  spar/alarm clear` `0x5a82e`) — untuk boot-reason/alarm, bukan
  verifikasi. ARB efuse sudah brutal18-avb-lk.
- Vonis: sudut "cert kedaluwarsa / jam dimundurkan" **mati
  karena mekanismenya tidak ada** (keyakinan sedang-tinggi,
  string-level; parser tanpa string tidak terbantahkan mutlak —
  pengecualian §12). Kalaupun ada, taint-nya image storage.

## 5. RPMB / provisioning UFS di DA — BARU di ledger, pasca-SLA

- Nol sebutan ledger: `devc_set_ufs_config` (DA `0xb69e7`),
  `ufs_aio_configure_new_ufs` (`0x53440`, log geometry/conf-desc
  `0x42df6–0x42f74`), `ufs_aio_check_lu_cfg` (`0x53413`),
  `ufs_aio_otp_update_lock_mark` (`0x53472`),
  `rpmb_ufs_set_wp/clr_wp` (`0x5398d/0x53502`, log boot1/boot2
  WP `0x43f30/0x43f68`), `interface_check_RPMB_key_status`
  (`0xb6a6c`), `cmd_read/write_otp_zone` (`0xa51c8/0xa50ea`,
  otp_zone sudah brutal14 pasca-SLA).
- Artinya DA memang membawa provisioning pabrik penuh: tulis
  config descriptor UFS (LU/boot-LU), kunci OTP, write-protect
  RPMB/boot LU. Tetapi seluruhnya handler DA2 di belakang
  `sla_verify` (brutal14-da2-pasca-sla-peta; DA1 22/22 tertutup).
  Tidak ada devctrl pra-auth yang menjangkaunya (audit penutup
  29 Des). `bBootLunEn` writer tetap HAL Android (ledger).
- Vonis: **peta baru, tuas nol.** Nilai satu-satunya: bila sesi
  SLA berbayar kelak terjadi, permukaan ini menjelaskan apa yang
  tool servis bisa lakukan (reprovision LU) — dan kenapa
  capture sesi itu berharga. Bukan jalur gratis.

## 6. PMIC / RTC / alarm / fuel gauge — sudah ledger, sisa oracle diagnosis

- Sudah di ledger: SPAR/BBPU/alarm (brutal4 N4), MT6359 PMIC +
  MT6360 charger/sub-PMIC (brutal3-pmic-0xc7, brutal4-pmic-rail),
  2sec-reboot, rail UFS donor. Tidak didaur ulang.
- Baru sesi ini (string PL, nol sebutan ledger): fuel gauge
  `fg_init` (`0x4f9bc` `b_monitor_soff_validtime…shutdown_pmic_time`),
  `[fg_set_2sec_reboot]set PMIC_RG_SYSTEM_INFO_CON0` (`0x4fb35`),
  `rtc_bbpu_power_on` (`0x58ba4`), dump PONSTS/POFFSTS/
  PG_SDN/OC_SDN/THERMALSTATUS (`0x58f27–0x59039`).
- Sudut yang belum pernah dirumuskan: **state-oracle pasif**.
  Urutan boot-reason PMIC/RTC (alarm vs charger vs pwrkey vs
  2sec) + pola arus/LED menentukan apakah unit mencapai LK,
  parkir PL, atau reset-loop — tanpa handshake host. Ini kelas
  yang sama dengan tanda LK-fastboot ledger (enumerasi +
  getvar), hanya sumber tandanya daya, bukan USB. Ia membedakan
  state untuk keputusan (mis. apakah cek LK layak), tidak
  mengubah state. Alarm terjadwal butuh RTC alarm disetel
  Android sebelumnya — pada unit brick tidak bisa disetel dari
  host pra-auth (nol penulis SPAR/alarm dari host; penulisnya
  kernel/PL sendiri).
- Vonis: **HIDUP sebagai diagnosis lapangan, MATI sebagai tuas**
  (keyakinan tinggi). Jangan jual sebagai jalur masuk.

## 7. Charger / USB-PD / Type-C — mati, dan manipulasi VBUS = hardware

- PL/DA nol string Type-C/PD (brutal4; dikonfirmasi pola sesi
  ini), Type-C hanya sub-PMIC I2C internal LK. MT6360 = charger
  IC; PL hanya deteksi tipe charger + ambang tegangan/arus
  (`0x50069–0x501b9`, `No Charger, Power OFF`).
- Sudut belum dirumuskan: negosiasi PD dari host mengubah VBUS/
  arus → brownout/reset terpicu daya. Vonis: itu injeksi daya
  kelas fault-injection/glitching yang sudah di ledger
  (panel4/5/7/11 + brutal4-pmic) dan di luar mandat software
  pemilik unit; reset hasilnya kembali ke PL `0x2000`, bukan
  BROM. Variabel sesi TXWIN/DA1 (brutal16 §4.9) tetap tak
  tervonis sebagai variabel donor, bukan tuas.
- KPOC/off-mode-charge sudah brutal9-lateral2 §1. **MATI.**

## 8. Logo/LCM/touch parser LK — brutal16 §4.4 dipersempit

- LK: `load_logo` (`0x84980`), `logo verify` (`0x84958`),
  batas `logo_size <= 0x1000000` (`0x84964`), `show logo`,
  animasi kapasitas baterai. Image logo stok: GFH nama `logo`,
  tabel offset di `0x200` (entri pertama `0x3d` gambar,
  ukuran total `0x1931c9`), payload terkompresi (nol string
  format). Logo A=B identik byte-per-byte.
- Parsernya jalan otomatis di boot LK atas image storage
  terverifikasi (`logo verify`); host locked tidak mengumpannya.
  Touch firmware: nol konsumen LK di luar DT (brutal4).
- Vonis: **MATI OLEH GERBANG**; bedah parser logo penuh tidak
  mengubah vonis brick (taint storage) — dicatat sebagai
  penyempitan, bukan penutupan baris-per-baris.

## 9. Factory/test mode lain — enumerasi ditutup, tidak ada pintu baru

- Sudah ledger: META/FACTORYM/ADVEMETA/fastmeta (brutal4),
  ATE, KPOC, memtester/flashtest rc + boot mode 90/91 permissive
  (brutal18-init-fsmgr, pemicu flag `dram_info` storage).
- LK string sesi ini konsisten: `=> META MODE` (`0x845e0`),
  `[FACTORY] Enable/Disable factory mode` (`0x84d24–0x84d64`),
  kpd recovery/factory key DT (`0x85fb0`). Tidak ditemukan mode
  tes tambahan yang terjangkau host/tombol di luar daftar itu;
  semua pemicu = tombol fisik→LK, flag partisi, atau pin/proinfo.
- Vonis: **tidak ada factory/test mode baru** (keyakinan
  sedang-tinggi, string+ledger). Gerbangnya tetap LK tercapai.

## 10. Side-channel timing/oracle — analisis baru, mati secara struktur

Belum pernah masuk ledger sebagai analisis (side-channel hanya
satu sebutan spekulasi UFS PHY yang dicabut sendiri; oracle
ledger = oracle diagnosis signer/OTA). Tiga oracle kandidat:

1. **Oracle OAEP DA2 (kelas Manger/Bleichenbacher).** DA2
   mendekripsi blob SLA RSA-OAEP; decoder diaudit bersih
   instruksi-per-instruksi (audit-oaep-48518). Kalaupun error/
   timing membedakan padding sah, oracle dekripsi hanya berguna
   terhadap **ciphertext target**. Tanpa capture sesi berbayar
   unit itu, tidak ada target — query atas ciphertext buatan
   sendiri tidak menghasilkan kredensial. Dengan capture,
   replay EMSG seunit (ledger) sudah memberi hasil yang sama
   tanpa ribuan query. Ditambah latch satu-gagal per sesi DA2
   membatasi laju query. **Mati secara struktur, bukan sekadar
   belum dicoba** (keyakinan tinggi pada argumennya; keberadaan
   perbedaan timing itu sendiri tak tervonis dan tidak perlu).
2. **Oracle perbandingan hash/sig cert2/img_auth.** Perbandingan
   hash di PL atas image storage; host tidak bisa mengumpan
   kandidat per byte (taint storage, satu boot satu vonis).
   Timing tidak teramati dari host pra-handshake. **Mati.**
3. **Oracle state daya/USB (§6).** Satu-satunya oracle yang
   hidup — diagnosis, bukan ekstraksi rahasia.

Tidak ada PoC/payload ditulis; ini vonis arsitektur.

## 11. Kanal administratif + klaim vendor — gugur eksplisit

- Unlock resmi Transsion (brutal16 §4.11, belum pernah diaudit):
  pencarian sesi ini **tidak menemukan halaman/tool unlock
  resmi itel/Transsion**. Yang ada agregator
  (bootloader-unlock-wall-of-shame via deepwiki, crawl pencarian,
  fetch Moli tidak ter-approve → **[AGREGATOR]**): itel MediaTek
  = Itel ID terikat ±2 minggu → toggle OEM unlocking → fastboot
  standar; model lebih baru disebut butuh token per-device
  Transsion. Keduanya mensyaratkan Android jalan + akun — untuk
  unit brick UBL-off tidak terjangkau, dan bukan kanal
  unbrick. **Tidak diklaim ada kanal resmi untuk unit ini.**
- Klaim vendor/tool sesi ini: androidroottool "unlock via META"
  (2026-12-04) — **[KLAIM]** tanpa log P661N, kelas sama dengan
  vendor PL-exploit ledger. **Gugur eksplisit** sesuai aturan:
  tanpa log perangkat P661N, nol bobot.
- Carlcare/board-swap/trade-in: tetap lapangan, keputusan
  pemilik unit (ledger). Tidak ada bukti baru sesi ini.

## 12. Partisi sisa inventaris (pi_img/dpm/tkv/flashinfo/sec1/otp)

GPT 58 entri memuat nama yang belum pernah dipetakan konsumennya
secara utuh: `pi_img_a/b`, `dpm_a/b` (LK `load_dpm`/
`verify_load_DPM_image` `0xa7b14–0x7c60`, storage-taint),
`tkv_a/b` (sudah disebut brutal14/15 sebagai policy),
`flashinfo` (DA `0xa48cd` "skip write mmc dl info" — log
download pabrik, pasca-SLA), `sec1`, `otp` (DA otp_zone §5),
`boot_para/para/persist/protect1-2/nvcfg`. Semua konsumennya
PL/LK/DA atas storage atau pasca-SLA; nol permukaan host baru
ditemukan dari string. Dicatat supaya inventaris partisi
lengkap; bedah isi per partisi = peta, bukan tuas.

## 13. Pengecualian eksplisit (99%)

- Vonis "mati" di atas = mati **sebagai tuas gratis pra-auth
  untuk kondisi unit ini** (UBL off, PL `0x2000`, DA2 SLA),
  bukan bukti permukaan itu aman secara umum.
- String-level negative (cert validity, eSIM, sensor, PD)
  tidak membantahkan parser tanpa string / kode terkompresi;
  keyakinan diturunkan sesuai itu di tiap vonis.
- Image SCP, gz, pi_img, sec1 tidak ada lokal; vonisnya dari
  konsumen LK/DA + GPT, bukan isi image.
- Web: satu primer terbaca (gadgetmaya, agregator spek);
  lore/deepwiki hanya crawl pencarian berlabel; tidak ada
  halaman resmi itel/MediaTek yang terbuka sesi ini untuk
  eSIM/unlock — ketiadaan kanal resmi adalah "tidak ditemukan",
  bukan bukti tidak ada.
- Keadaan unit brick sesudah Phoenix (capture/error/state)
  tetap belum diketahui; tidak ada vonis di sini yang
  bergantung padanya.
- Sisa hidup ledger tidak berubah: TXWIN primitif tulis
  terkendali (rantai kontrol aliran belum terbukti), DA1
  boot_to wrap 5–10%, LK fastboot bersyarat, replay EMSG
  bersyarat capture, retry slot, Carlcare. Putaran lateral ini
  **tidak menambah dan tidak mengurangi** daftar itu.
