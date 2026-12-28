# Audit kelengkapan cakupan gali unbrick gratis P661N — 29 Des 2026

Offline/read-only, inventaris file lokal + penilaian permukaan sisa di luar
lima jalur (DA1 handler, DA2 pra-auth, protokol preloader, parser preloader,
web CVE/kunci). Kondisi acuan Dani: preloader PID 0x2000, UBL off, layar hitam.

## 1. Inventaris bahan lokal

### Ada
| Bahan | Bukti lokal |
|---|---|
| Preloader A+B | `user/files/preloader_a_1_trrv.img` + `preloader_b_143_8ysh.img`, masing-masing 4.194.304 B, build 20250106-150845 |
| DA stok terbedah | `rea-cases/da2-sla-re/work/da1_region.bin`, `da2_region.bin`, `da2_nosig.bin` + Ghidra proj DA1/DA2 |
| DA varian lain | `da1_2023.bin`, `da2_2023.bin` (work yang sama); laporan jalur-1 menyebut MT6833_2.bin, MT6833_2025, MT6833_15_2025, MT6833_Preloader, da-auth-2 pair |
| DA AllInOne + auth | `user/files/MTK_AllInOne_DA_1_33jr.bin` 1.530.180 B; `auth_sv5_0_m4wa.auth` 2.256 B; paket DA___AUTH_0/1 zip; MT6833_2-PAIR-KAMAKIRI bin |
| LK | `lk_b_135_88ez.img` 2.097.152 B + `dump_lk_23_4hr6.bin` 2.097.152 B (slot dump kedua tak berlabel) |
| TEE/SSPM slot B | `tee_b_142_d139.img` 8.388.608 B; `sspm_b_144_lta3.img` 1.048.576 B |
| MCUPM A+B | `mcupm_a_3_9cy0.img`, `mcupm_b_2_9pea.img`, masing-masing 1.048.576 B |
| DTBO, boot, vendor_boot | dtbo_a/b, boot_b, bootv612, vendor_boot, logo a/b |
| vbmeta | `vbmeta_8_huny.img` hanya 4.096 B — header saja, partisi GPT-nya 8 MiB, TIDAK utuh |
| expdb sehat, GPT, misc | expdb 41.943.040 B; gpt_sdc_1m + misc_head_64k (29 Des, CRC cocok) |
| Laporan | bedah-28des 13 jalur + bedah-29des alternatif/timing/partisi/handshake/fallback |

### Tidak ada / kurang
- **Scatter + firmware stok utuh versi apa pun: tidak ada** (hanya scatter
  sintetis uji parser). Versi firmware Dani persis juga belum diketahui.
- **seccfg, proinfo, boot_para, para, frp, nvram/nvdata/protect, persist,
  otp, sec1, metadata, super: tidak ada dump-nya.** (nvram dkk memang
  jangan diminta — sensitif; seccfg/proinfo/boot_para yang relevan teknis.)
- LK slot A berlabel, TEE/SSPM slot A, gz_a/b, scp, dpm, pi_img, md1img,
  spmfw (ada dump_spmfw), tkv: sebagian besar tidak ada/slot tunggal.
- vbmeta utuh A/B + vbmeta_system/vendor: tidak ada (4 KB saja).
- **File unit Dani: nol.** expdb, GPT, misc, preloader A/B, log Phoenix,
  timing PID — semua belum ada. Ini lubang bahan terbesar, bukan kode.
- Foto board/test point P661N, dump BootROM (tertutup, memang tak bisa),
  log UART unit mana pun, tangkapan sesi SLA/EMSG sah unit Dani: tidak ada.

## 2. Permukaan sisa di luar lima jalur

| Permukaan | Terjangkau dari kondisi Dani? | Bahan | Vonis cakupan |
|---|---|---|---|
| LK fastboot | Hanya bila boot lolos SSPM/TEE/LK — gejala layar hitam+preloader hidup menyiratkan berhenti sebelum/saat LK, belum terukur | lk_b ada | Belum diaudit tuntas (parser fastboot/AVB/dtbo di LK), tapi gerbang keterjangkauan belum lolos; audit LK = nilai bersyarat |
| LK meta mode (METAMETA) | Sama, butuh LK jalan; digerbang tran_meta_auth challenge-response (alternatif-praauth-slot) | lk_b ada | Sebagian terpetakan, parser perintah meta LK belum diaudit |
| TEE/gz (TrustZone) | Dimuat preloader sebelum LK; assert tz/gz kandidat pasca-handshake | tee_b ada, gz tidak ada | Belum diaudit; permukaan host-nya nol (tidak ada input host), hanya relevan bila image korup memicu assert |
| SSPM/SCP/DPM/MCUPM coprocessor | Dimuat+auth preloader; MCUPM parser cert2 sudah dibedah tuntas | sspm_b, mcupm a/b ada; scp/dpm/pi_img tidak | MCUPM tertutup; SSPM/SCP parser image belum, tapi inputnya storage bukan host |
| seccfg/OTP/efuse | Dibaca preloader/DA, tidak ditulis host pra-SLA | dump tidak ada | Belum terpetakan isi/format lokal; jalur ubah UBL tanpa SLA tidak dikenal |
| RPMB | Kunci RPMB di TEE/UFS, DA akses sesudah SLA | tidak ada | Tertutup secara desain; belum ada audit lokal, peluang nol dari host |
| Deskriptor/atribut UFS (bBootLunEn) | Ditulis HAL Android/bootctrl, bukan host preloader (brom-fallback-web) | GPT/misc ada | Terpetakan; ubah dari host pra-SLA tidak ada jalurnya |
| PMIC/charger boot path | Power-key skip enum + charger timeout terpetakan (timing-assert); parser charger/PMIC register belum | preloader dump ada | Sisa kecil: audit cabang charger/boot-reason preloader belum tuntas, input fisik bukan host |
| Stack USB descriptor preloader | Enumerasi sebelum handshake; descriptor parsing di sisi host, device-side endpoint handler sebagian di protokol jalur | preloader dump ada | Endpoint/control transfer handler belum diaudit terpisah dari usbdl |
| DRAM init preloader (dramc/emi) | Jalan sebelum handshake, input dari EMI record image sendiri | preloader dump ada | Assert dramc 10 caller terklasifikasi; parser EMI preloader (bukan DA1) belum diaudit |
| Watchdog/RTC/boot-reason flag | WDT tanpa kick di handler terpetakan; RTC flag BROM tidak ditemukan | preloader dump ada | Sebagian besar tertutup; sisa: timeout WDT runtime tak terukur offline |
| Slot retry/bootctrl | Terpetakan (alternatif-praauth-slot): hidup bersyarat successful=0 | misc sehat ada, misc Dani tidak | Tertutup sisi kode, terbuka sisi data unit |
| AVB/vbmeta parser (LK) | Butuh LK jalan | vbmeta cuma 4 KB | Bahan kurang + gerbang LK belum lolos |
| FRP/metadata/super/userdata | Android/LK layer, jauh sesudah gerbang sekarang | tidak ada | Tidak relevan kondisi matot preloader |
| Host-side: driver/USB timing, Phoenix protocol | Phoenix sudah dibeli Dani; tangkapan sesi sah = EMSG replay bersyarat | log Phoenix tidak ada | Belum ada bahan; nilai praktis tinggi (jangan buang kredit) |
| AIO exe/APK sendiri | Alat sendiri, bukan permukaan target | ada | Di luar cakupan unbrick gratis |

## 3. Kesimpulan cakupan

Permukaan yang benar-benar terlewat dan masih bernilai, urut:
1. **Data unit Dani** (expdb/GPT/misc/preloader/log Phoenix/timing PID) —
   bukan permukaan kode baru, tapi penentu semua vonis bersyarat.
2. **Audit LK** (fastboot+meta+AVB parser) — hanya bernilai bila terbukti
   boot Dani mencapai LK; bahan lk_b cukup untuk mulai.
3. **Endpoint USB + cabang charger/PMIC + parser EMI preloader** — sisa
   kecil di dump yang sudah ada, input bukan host/SLA, peluang rendah.
4. **seccfg/proinfo/boot_para dump sehat** — melengkapi peta, bukan jalur
   tulis; bisa diambil read-only dari HP sehat seperti GPT/misc kemarin.
Sisanya tertutup desain (RPMB/OTP/BootROM), tidak terjangkau (Android
layer), atau bahan memang tidak bisa ada (kunci privat, dump BootROM).
