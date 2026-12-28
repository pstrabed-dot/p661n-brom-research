# BROM fallback boot LU — sisir web publik

Tanggal akses semua sumber: 29 Des 2026 WIB (28 Des 2026 UTC).
Read-only web publik. Tidak ada HP disentuh, tidak ada login/kontak.
Acuan lokal: `bedah-28des/jalur-2-forcebrom.md` §6–7 — force-brom P661N
menolkan 0x800 byte header preloader slot aktif; unknown: boot berikutnya
parkir BROM PID 0x0003 atau fallback ke UFS boot LU slot sebelah.

## Vonis

**Menyempit kuat ke parkir BROM 0x0003, belum tertutup mutlak.**
Estimasi penilaian (bukan angka terukur): parkir BROM ±85%, fallback/
hasil lain ±15%. Tidak ditemukan satu pun kasus publik fallback otomatis
antar boot LU pada MediaTek; semua bukti arahnya sebaliknya. Yang belum
ada: log/dokumentasi MT6833/Transsion/P661N spesifik sesudah header
preloader slot aktif dirusak, dan kode BootROM MT6833 itu sendiri.
Penutup mutlak tetap donor identik dikorbankan.

## Rantai bukti terkuat

1. **UFS device tidak memilih sendiri.** JEDEC: dua Boot LU boleh ada,
   "only one of them will be active during the boot process"; yang aktif
   ditentukan atribut `bBootLunEn` (01h=A, 02h=B, 00h=disabled) dan
   dipetakan ke Boot WKLU (W-LUN 30h). Tidak ada mekanisme di spesifikasi
   device UFS untuk pindah LU sendiri bila isi LU aktif rusak — yang bisa
   menulis atribut itu host (SoC), bukan chip UFS.
2. **Di Transsion, yang menulis bBootLunEn adalah bootctrl HAL di
   Android**, saat `setActiveBootSlot` (slot 0→1/A, slot 1→2/B), bukan
   BootROM dan bukan preloader. Artinya pemilihan LU aktif adalah state
   persisten di atribut UFS; tidak ada agen yang mengubahnya di jalur
   boot awal sebelum preloader jalan.
3. **Kasus nyata header boot region dirusak → BROM port, LU sebelah utuh
   tidak dipakai otomatis:**
   - Developer MTK META Utility (penjelasan proses force/exit BootROM,
     Vivo MT6765/MT6771 eMMC): format primary boot region (BOOT1-A)
     sampai MAGIC header hilang/rusak → "now we will get bootrom port
     each time device connected to PC". Salinan di boot region sebelah
     ada, tapi tidak di-boot otomatis.
   - Samsung MTK UFS (kasus A32 5G/A326U dsb): Primary Boot Region
     Container (LU-0) rusak → "stuck at BROM port"; perbaikan yang
     didokumentasikan: salin LU1→LU0 lewat ISP, atau tulis ulang LU-0.
     Kalau BROM fallback otomatis ke LU1, kelas brick ini tidak akan ada.
     Caveat: Samsung memakai COMBO_BOOT + SEC CTRL khusus; chip kasus
     ini MT6853/MT8768, bukan MT6833, dan kerusakan LU-0-nya bukan
     persis nol-0x800 force-brom.
4. **Desain fitur force-brom sendiri** (source MTK publik MT6592,
   `sec_util_brom_download_recovery_check` /
   `sec_util_force_brom_download_recovery`): nolkan 2048 byte pertama
   partisi preloader, print "Force brom download recovery success".
   Fungsi yang sama persis masih ada di dump preloader P661N A/B
   (bedah lokal §1/§5) — MediaTek mempertahankannya di platform A/B UFS,
   yang hanya masuk akal bila efeknya (masuk BROM) tidak dibatalkan
   fallback. Ini inferensi desain, diperkuat poin 1–3, bukan bukti
   langsung perilaku BROM MT6833.

## Bukti lawan / celah yang menjaga 15%

- **Fallback salinan kedua dalam boot region yang sama pernah terbukti
  di MTK lama:** NCC Group/Fox-IT pada MT8163V (eMMC): dua salinan
  preloader di BOOT0; salinan pertama gagal verifikasi → BootROM memuat
  salinan kedua; keduanya rusak → Download Mode. Ini fallback
  *intra-region*, bukan antar-LU, dan platform eMMC non-A/B lama.
  Relevansinya: membuktikan BootROM MTK *bisa* punya logika coba-lagi.
  Apakah boot LU P661N berisi salinan kedua preloader sesudah image
  pertama (yang header 0x800-nya saja dinolkan) adalah pertanyaan yang
  bisa dijawab dari dump lokal — di luar cakupan sisir web ini, dan
  belum dijawab laporan §5 (yang dipetakan hanya 0x800 byte pertama).
- **Secara teori BootROM bisa** memindai kedua LU / menulis ulang
  bBootLunEn sendiri. White paper Western Digital soal UFS boot justru
  *merekomendasikan* ROM melakukan itu sebagai mitigasi — rekomendasi
  itu ada karena ROM pada umumnya tidak melakukannya. Tidak ditemukan
  bukti BootROM MTK melakukannya.
- Cabang nama-persis `"preloader"` di resolusi partisi (laporan §5):
  pemetaannya ke LU mana belum tereliminasi; bila target tulis ternyata
  bukan LU aktif menurut bBootLunEn (mis. metadata misc dan atribut UFS
  tidak sinkron), hasil boot berikutnya bisa beda dari vonis di atas.
- Tidak ada log publik P661N/MT6833/Transsion: header preloader slot
  aktif rusak → PID teramati. Kasus Hovatek P661 (MT6833) yang ditemukan
  hanya preloader hidup + error DA 0xC0060003, bukan header dinolkan.

## Sumber (URL, akses 29 Des 2026 WIB, yang dibuktikan, kekuatan)

| Sumber | Membuktikan persis | Kekuatan |
|---|---|---|
| https://files.slop.gay/?file=docs/Specifications/UFS/UFS4p0_Spec_PDF_Split/UFS4p0_Spec_Sec13_UFS_Functions.pdf (JEDEC 220F §13.1, via snippet pencarian) | Satu Boot LU aktif, dipilih bBootLunEn, dipetakan ke WKLU 30h; tidak ada fallback di sisi device | Kuat (spesifikasi), tapi soal device UFS, bukan BROM MTK |
| https://documents.westerndigital.com/content/dam/doc-library/en_us/assets/public/western-digital/collateral/white-paper/white-paper-host-boot-rom-code-vulnerability-and-mitigation.pdf | Boot WKLU = rujukan virtual ke LU yang ditunjuk bBootLunEn; ROM yang baik *seharusnya* mengatur ulang bBootLunEn saat gagal — mitigasi, bukan perilaku umum | Sedang (white paper vendor, generik) |
| https://raw.githubusercontent.com/TeamWin/android_device_tecno_LH8n/android-12.1/bootctrl/boot_region_control.cpp | Bootctrl Transsion (Tecno LH8n) menulis QUERY_ATTR_IDN_BOOT_LUN_EN 1=A/2=B saat ganti slot; copyright MediaTek 2020 | Kuat untuk mekanisme pemilihan LU di Transsion; bukan perilaku BROM |
| https://raw.githubusercontent.com/TeamWin/android_device_tecno_LH8n/android-12.1/bootctrl/BootControl.cpp | setActiveBootSlot memanggil SetBootRegionSlot — ganti slot Android = ganti boot LU | Sedang-kuat (snippet) |
| https://www.martview-forum.com/threads/mtk-meta-utility-v55-auth-bypass-tool.68281/ | Penjelasan developer tool: format primary boot region sampai MAGIC rusak → bootrom port tiap colok (Vivo MT6765/MT6771 eMMC); MT6833P disebut hanya soal auth server | Sedang (klaim developer tool, tanpa log PID mentah; eMMC, bukan UFS A/B) |
| https://www.drajatari.eu.org/2022/08/freemtk-meta-utility-v51-mtk-auth.html | Samsung MTK: LU0 rusak → brick; fix salin LU1→LU0 via ISP; LU0=Boot-A, LU1=Boot-B, salinan sekunder tidak di-boot otomatis | Sedang (halaman mirror changelog tool; Samsung COMBO_BOOT/SEC CTRL, bukan MT6833) |
| https://www.mfdl.io/changelog | Changelog tool yang sama: A326U LU-0 rusak = stuck at BROM port; A13 5G MT6833 stuck BootROM karena PGPT rusak (bukan header preloader) | Lemah-sedang (changelog vendor tool) |
| https://git.kaerulabs.com/mediatek-stuff/proprietary_bootable_bootloader_preloader_mt6592/raw/branch/master/src/security/sec_util.c | Source MTK lama: force-brom = nolkan 2048 byte preloader; syarat key+handshake+is_BR_cmd_disabled identik struktur dump P661N | Kuat untuk desain fitur; platform lama single-preloader |
| https://www.fox-it.com/nl-en/there-s-a-hole-in-your-soc-glitching-the-mediatek-bootrom/ | MT8163V: dua salinan preloader dalam BOOT0, fallback salinan kedua, keduanya rusak → Download Mode (observasi logic analyzer + UART) | Kuat untuk MT8163V eMMC; relevansi ke MT6833 UFS A/B tidak langsung — bukti lawan terkuat |
| https://xdaforums.com/t/fixing-bricked-preloader-on-mediatek-mtk-devices.4670984/ | REVVL 6 Pro (MT6833): preloader brick, boot1/boot2 UFS_BOOT, FILE_INFO di 0x1000, tulis ulang kedua boot region via mtkclient dari BROM | Lemah untuk pertanyaan fallback (tidak menyatakan PID sesudah satu sisi rusak; menulis kedua sisi) |
| https://www.hovatek.com/forum/post-241379.html | P661/MT6833: preloader terdeteksi, DA fail 0xC0060003; tidak ada header dinolkan | Lemah / tidak menjawab |
| https://ncunlock.com/mediatek-brom-mode/ | Generik: BROM 0E8D:0003 vs preloader 0E8D:2000; preloader rusak → BROM | Lemah (blog SEO generik, tanpa log) |

Pencarian yang dijalankan (semua 29 Des 2026 WIB): sec_util_brom_download_recovery_check,
"Force brom download recovery success", bBootLunEn fallback, QUERY_ATTR_IDN_BOOT_LUN_EN
MediaTek, mtkclient boot1/boot2 UFS, preloader_a corrupted preloader_b,
UFS_BOOT/COMBO_BOOT header, itel P55 5G P661N BROM 0003 (EN+ID), Transsion MT6833
force BROM, stuck at BROM LU0, Primary Boot Region brick, Android A/B bBootLunEn
fallback, bootrom two copies preloader, boot_region_control SetBootRegionSlot.
Tidak ada hasil yang menunjukkan fallback antar-LU otomatis di MTK mana pun.

## Fakta vs inferensi vs tidak tahu

Fakta:
- UFS device hanya menyajikan satu Boot LU aktif via WKLU, dipilih
  bBootLunEn; device tidak berpindah sendiri.
- Di Transsion, bBootLunEn ditulis bootctrl Android saat ganti slot.
- Kasus publik header/isi boot region primer rusak (eMMC Vivo, UFS
  Samsung) berakhir di BROM port/stuck BROM, bukan boot dari salinan
  sebelah; perbaikan = tulis ulang region primer.
- Fitur force-brom MTK sejak source lama memang menolkan 2048 byte
  header preloader untuk memaksa BROM, dan fungsi itu masih ada di
  preloader P661N A/B.
- MTK lama (MT8163V eMMC) punya fallback salinan kedua *dalam* BOOT0.

Inferensi:
- BROM MT6833 membaca preloader dari LU aktif menurut bBootLunEn (atau
  LU tetap yang setara), gagal validasi header nol → parkir download
  mode PID 0x0003, tanpa mencoba LU sebelah. Keyakinan ±85%.
- Metadata slot misc dan bBootLunEn unit normal sinkron, sehingga
  target tulis force-brom = LU yang benar-benar di-boot BROM.

Tidak tahu:
- Perilaku persis BootROM MT6833 (tidak ada kode/log publik spesifik).
- Ada/tidaknya salinan kedua preloader di dalam satu boot LU P661N
  yang bisa jadi fallback intra-LU sesudah 0x800 pertama dinolkan.
- Cabang nama-persis "preloader" memetakan ke LU mana di unit target.
- Nilai bBootLunEn + sinkronnya dengan misc di unit matot spesifik.

## Implikasi untuk keputusan

Unknown fallback tidak lagi 50/50: bukti publik menumpuk ke parkir
BROM. Itu kabar baik untuk tujuan masuk BROM, kabar buruk untuk
keselamatan: cabang "gagal tapi tidak merusak" (fallback) sekarang
kecil. Force-brom tetap pertaruhan satu arah yang hasilnya hampir
pasti menukar preloader hidup dengan BROM tanpa DA/auth terbukti
(laporan §7 tidak berubah oleh sisir ini). Dua penutup murah sebelum
keputusan apa pun: (1) cek dump boot LU lokal ada salinan kedua
preloader atau tidak; (2) readback misc + nilai bBootLunEn unit target
bila jalur read-only memungkinkan.
