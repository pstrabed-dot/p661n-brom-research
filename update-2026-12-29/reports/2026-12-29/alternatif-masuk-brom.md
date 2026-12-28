# Alternatif masuk BROM P661N selain force-BROM tombol — 29 Des 2026

Riset offline + web publik read-only, diakses 29 Des 2026. Tidak ada HP
disentuh. Konteks: force-BROM assert di preloader terbukti mati di P661N
(GPT user LU tanpa entri preloader, tulis 0x800 gagal lookup). Pertanyaan:
jalur masuk BROM (PID 0x0003) lain tanpa bayar.

Label bukti: [LOG] = log/catatan perangkat nyata, [KODE] = bedah biner/source,
[KLAIM] = klaim vendor/panduan tanpa log model ini.

## Vonis ringkas

| Jalur | Vonis P661N | Keyakinan |
|---|---|---|
| Download key BootROM (combo volume) | **Mati di Transsion 2023+**: combo menghasilkan preloader 0x2000, bukan 0x0003 | Tinggi |
| Test point / KCOL0 | Prinsip nyata di MTK, **lokasi P661N tidak pernah terbit publik**; sesudahnya DA/auth BROM tetap gerbang | Tinggi |
| Baterai cabut / deep discharge / combo lain | Hanya menstabilkan preloader, **nol bukti 0x0003** di MT6833 Transsion | Tinggi |

Tidak ada jalur masuk BROM gratis terbukti untuk P661N. Yang tersisa
secara teori hanya test point yang lokasinya tidak diketahui publik,
dan itu pun belum menyelesaikan DA/auth sesudah BROM.

## 1. Download key di BootROM

Mekanisme generik MTK memang ada: BootROM memeriksa tombol download saat
power-on sebelum memuat preloader; di board resmi MediaTek Genio tombolnya
DOWNLOAD/VOLUME UP saat reset, enumerasi 0e8d:0003 beberapa detik [KODE/
dok resmi]. Di HP MTK lama combo volume+colok USB masuk BROM [KLAIM umum,
konsisten banyak log model lama]. Syaratnya: HP benar-benar mati, tombol
sudah tertekan sebelum daya USB masuk, tool sudah menunggu.

Tetapi di Transsion generasi P661N jalur ini dikunci:
- [LOG] Unit P661N user/Dani: Vol Up+Down menghasilkan preloader 0x2000,
  bukan 0x0003 (konteks terkunci laporan sweep 21 Des 2026).
- [LOG] Hovatek 7 Feb 2025, P661N bootloop: Vol Up+Down + SPFT error
  STATUS_BROM_CMD_SEND_DA_FAIL 0xC0060003; bypass tool "Disable SLA and
  DAA Error", "ACK a0 != a0"; mtkclient "Couldn't get device
  configuration"; crash preloader tidak menghasilkan BROM stabil.
  https://www.hovatek.com/forum/thread-48005.html
- [LOG anekdot] Infinix Note 30 5G X6711 (MT6833, se-vendor): update
  sesudah 2023 = "BROM mode lock", stuck preloader, crash preloader ke
  BROM tidak bekerja, test point tidak ditemukan panduannya.
  https://xdaforums.com/t/bricked-infinix-note-30-5g-after-flashing-twrp-and-gsi-cant-install-mtk-drivers.4718286/
- [KLAIM vendor] UMT UltimateMTK2 (berbayar) sejak 2023-2024: Infinix
  2023/2024 security ditangani di **preloader mode**; "Force BROM may not
  work on new security, use Test Point instead"; crash preloader "may not
  work on new security devices". MT6833 termasuk daftar preloader exploit
  mereka (model contoh X6711, LH8n), bukan BROM combo.
  https://forum.gsmhosting.com/vbb/f970/07-09-24-umtv2-umtpro-ultimatemtk2-v1-5-infinix-2024-preloader-exploit-more-3334882/

Hubungan `is_BR_cmd_disabled()`/sec config: fungsi itu ada di **preloader**
(VA 0x23c6c4), membaca sec config dari record MMM image preloader
(tipe 0x11, field 0xc975e033), dan menjadi syarat force-brom recovery.
Tidak ada bukti kode bahwa nilai itu yang membuat BootROM mengabaikan
download key; BootROM tertutup dan tidak ada di dump. Yang terbukti hanya
perilakunya: combo tidak menghasilkan 0x0003. Menghubungkan keduanya
sebagai sebab-akibat = inferensi belum terbukti. Di dump preloader P661N
juga tidak ada string emergency download/RTC dl flag; satu-satunya string
terkait "download keys are pressed" (file 0x545f4) dead string tanpa xref,
dan "[SEC] BR cmd is disabled" (file 0x5b07e). Jadi jalur
emergency-download ala preloader lama (are_dl_keys_pressed KPCOL0+PWR+
HOME, platform_emergency_download, flag RTC) tidak ada badannya di build
ini [KODE lokal]. Pembanding: Moto G23 (MT6768, fused) trigger itu ada di
preloader dan log expdb membuktikan fungsinya terpanggil, tetapi hasilnya
tetap reboot ke preloader, bukan BROM, karena enumerasi download di
perangkat fused terjadi saat inisialisasi preloader [LOG/KODE model lain].
https://itssho.my/blog/article/unlocking-the-motorola-g23

## 2. Test point / KCOL0

Prinsipnya nyata di MTK: KCOL0/KPCOL0 adalah kolom keypad yang bila
di-ground saat power-on dibaca BootROM/preloader sebagai download key
paksa [KODE G23 di atas; KLAIM vendor UMT "use Test Point instead", dengan
syarat saat test point memilih preloader valid di tool]. Di banyak model
MTK ini satu-satunya jalan ke 0x0003 saat combo dikunci.

Untuk P661N spesifik: **lokasinya tidak pernah terbit publik** sejauh
sapuan 21 Des + 28 Des + run ini.
- KunTool eksplisit: "No hardware test point documented for this model".
  https://kuntool.info/model/sync-official-itel-p661n (diakses 29 Des 2026)
- Borneo Schematics menambahkan MAIN BITMAP P661N 18 Okt 2026, tetapi
  berbayar dan label KCOL0/foto titik/log BROM tidak terverifikasi dari
  halaman publik (laporan sweep 21 Des).
- Hovatek thread P55 5G Feb 2025: moderator menyarankan "use test point"
  tanpa lokasi/foto/log sukses.
- Model saudara MT6833 Transsion (X6711, LH8n) sama: tidak ada foto TP
  publik yang terverifikasi; halaman panduan generik yang mengklaim
  "CLK/KCOL0 test point" untuk LH8n tidak menampilkan foto board dan
  isinya template [KLAIM lemah].

Syarat sesudah test point, kalaupun lokasinya ketemu: masuk BROM hanya
membeli PID 0x0003. Gerbang berikutnya tetap berdiri: target config 0x5
(SBC+DAA aktif, SLA inactive), DA harus bertanda tangan vendor yang benar,
DA lama kena DA ARB, dan Kamakiri2 (payload MT6833 publik) belum terbukti
tembus sampai DA bisa menulis di P661N/Transsion config ini. Jadi test
point menyelesaikan pintu masuk, bukan unbrick gratisnya.

## 3. Baterai cabut / deep discharge / combo lain

- [LOG anekdot X6711] Cabut-pasang baterai lalu Vol Up+Down+colok:
  hasilnya **preloader mode** terdeteksi flash tool, bukan BROM; pengguna
  lain di thread yang sama tetap kena 0xC0060003.
  https://xdaforums.com/t/my-phone-is-brick-after-relocking-the-bootloader.4665438/post-89555353
- Deep discharge / tunggu baterai habis: hanya memastikan HP benar-benar
  mati sebelum combo; tidak mengubah keputusan BootROM. Di P661N combo
  sesudahnya tetap preloader.
- Combo varian (Vol Up saja, Vol Down saja, Vol Up+Down+Power): panduan
  generik MTK [KLAIM], nol log 0x0003 di MT6833 Transsion; yang teramati
  di P661N/X6711 selalu 0x2000 atau error DA.
- Baterai dicabut total lalu colok USB tanpa baterai: metode lama sebagian
  model MTK [KLAIM generik], nol bukti di Transsion MT6833; di unit
  baterai tanam ini juga berarti bongkar, sama kelasnya dengan test point.

## Kesimpulan

Tiga jalur alternatif semuanya mentok di titik yang sama: Transsion
generasi ini mengunci pintu BROM dari tombol, lokasi test point P661N
tidak publik, dan trik baterai hanya menstabilkan preloader. Masuk BROM
gratis untuk P661N tidak terbukti ada; kalaupun test point suatu hari
ketemu, DA/auth sesudah BROM masih harus dibuktikan terpisah. Jalur yang
terbukti hidup tetap lewat preloader (auth server/tool berbayar atau
service center), bukan lewat BROM.
