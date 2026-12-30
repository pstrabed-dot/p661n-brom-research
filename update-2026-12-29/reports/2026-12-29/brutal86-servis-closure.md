# Brutal86 — Dokumen servis publik untuk L + penyebut closure per binary (P661N/MT6833) — 30 Des 2026

Offline/web publik, anonim, tanpa PoC/login/beli/HP disentuh.
Menjawab brutal83 §1.6 (penyebut closure total per binary)
dan §1.7 (kanal dokumen servis untuk L). Bahan lokal dibaca
run ini: brutal83, brutal71 (definisi L), brutal7-sisa §1/§6,
brutal12 §2, brutal13-lk-closure §1, brutal19-da1-da2-sisa
(metode), brutal20-lk-sisa §1, brutal26-da2-sisa §0–1, dan
inventaris simbol `brutal19-work/syms-*.txt` (dihitung ulang
run ini). Web: 8 kueri publik + 2 halaman resmi dibuka
(§1). Fakta dan inferensi dipisah eksplisit.

## Vonis

**ΔU eksak 0,00pp. U tetap 0,6176377227799%, L tetap
0,0013.** Dua hasil: (1) kanal servis resmi memang ada dan
terdokumentasi publik (Carlcare, garansi gratis untuk
kerusakan non-artifisial dalam masa garansi), tapi tidak
ada dokumen publik yang mendokumentasikan full-flash/
reinstall software gratis untuk unit brick di luar
syarat garansi itu — dan syaratnya sendiri (modifikasi
tidak sah dikecualikan, pembeli pertama, wilayah, masa
garansi unit) adalah fakta keadaan unit yang nol data,
bukan fakta dokumen. Di definisi L ledger sekarang
(jalur sah LK/recovery: L_slot 0,10% + L_unlock 0,03% +
L_ota 0, brutal71), servis garansi bukan komponennya;
memasukkannya adalah redefinisi panel, bukan temuan
dokumen, dan angkanya tidak bisa diisi dari dokumen
publik. (2) Penyebut closure kini terhitung untuk empat
dari lima binary dari bahan laporan yang ada — LK paling
bersih (360/2.255 = 15,96%), preloader/DA1/DA2 angkanya
bergantung metode secara material (§2), recovery tetap
tanpa numerator fungsi sehingga persen closure-nya tidak
terdefinisi, bukan nol. Tidak satu pun angka closure
menggerakkan B/S/Q/L/R; nilainya kejujuran klaim
kelengkapan, persis prediksi brutal83.

## 1. Dokumen servis publik (brutal83 §1.7)

Kueri run ini: "itel P55 5G service manual repair manual",
"itel warranty policy software service center Carlcare
official", "Carlcare itel servis resmi garansi software
gratis", "Transsion Carlcare after sales service warranty
terms unauthorized firmware", "site:carlcare.com/id
kebijakan layanan garansi itel", "\"P661N\" schematic
service manual MT6833", "itel Indonesia warranty 12
months Carlcare official support P55 5G", "Carlcare free
software update service day official software repair".

### Fakta (dokumen dibuka / hasil terindeks)

- **Kanal resmi ada, Indonesia termasuk.** Halaman resmi
  Carlcare Indonesia menyatakan Carlcare penyedia servis
  resmi Infinix/TECNO/itel, suku cadang asli, dan
  "Free In-warranty repair: We repair Infinix, TECNO and
  itel for free if phone is under warranty for
  non-artificial damage" — daftar layanannya layar,
  baterai, kamera, air, earpiece, port cas, speaker,
  tombol, motherboard; **software/full-flash tidak
  disebut di halaman ini**:
  https://www.carlcare.com/id/phone-repair-services/
  (dibuka run ini, crawl 30 Des 2026).
- **Pengecualian modifikasi tertulis di kebijakan resmi
  wilayah lain.** Kebijakan servis Carlcare Bangladesh
  (itel: smartphone 12 bulan) mengecualikan "damage
  caused by unauthorized modification, disassemble and
  repair", di luar masa garansi, dan kartu garansi hanya
  pembeli pertama/tidak dapat dialihkan; isi storage bisa
  dihapus/diformat selama servis garansi:
  https://www.carlcare.com/bd/service-policy/mobile-phone/
  (dibuka run ini). Kebijakan Vietnam/Bangladesh/Senegal
  itel smartphone sama-sama 12 bulan di hasil terindeks
  (carlcare.com/vn|bd|sn/service-policy/); masa garansi
  berbeda per negara (Kenya 24 bulan di ringkasan pihak
  ketiga) — **tidak ada halaman kebijakan Indonesia yang
  terindeks pada kueri site: di atas**, jadi syarat persis
  wilayah unit tidak terbaca dari dokumen publik run ini.
- **Software gratis hanya sebagai promo wilayah/tanggal
  tertentu, bukan hak servis brick.** "Free Software
  Updates" muncul di Service Day India (Sabtu) dan Kenya
  24 Sep 2025, halaman resmi Carlcare India/Kenya:
  https://www.carlcare.in/in/tips-detail/repair-service-for-itel-infinix-techno-smartphones/
  dan
  https://carlcare.com/KE/tips-detail/itel-service-day-kenya-2025-special-repair-offers-premium-benefits/
  Keduanya bicara update/optimasi software unit yang
  berfungsi, bukan reinstall unit brick, dan bukan
  Indonesia. Klaim pihak ketiga bahwa service centre
  me-reinstall software unit tidak boot (halaman firmware
  model lain, bukan dokumen resmi, bukan P661N) tidak
  dipakai sebagai bukti:
  https://droid-developers.com/firmware/infinix/infinix-note-40-x6853/
- **Manual servis/skematik P661N/MT6833: nol terindeks.**
  Kueri service-manual dan schematic di atas mengembalikan
  video bongkar pihak ketiga, user manual agregator
  (manuals.plus, bukan dokumen resmi, klaim garansi
  2 tahun konteks India), dan hasil tak relevan (Sansui/
  Yamaha "661"). Nol hasil terindeks ≠ nol mutlak:
  dokumen servis internal/berbayar/login di luar cakupan
  dan tidak disentuh. Right-to-repair: tidak ada dokumen
  publik terindeks yang memberi hak manual/firmware
  P661N pada kueri run ini.

### Inferensi (dilabeli)

- Jalur servis resmi adalah jalur sah **berbayar atau
  bersyarat-garansi**, bukan jalur gratis terdokumentasi
  untuk keadaan brick ini: gratisnya terikat "under
  warranty + non-artificial damage", dan brick sesudah
  modifikasi/flash tidak sah jatuh persis di pengecualian
  tertulis wilayah lain. Apakah unit memenuhi syarat
  (masa garansi, pembeli pertama, wilayah jual, penilaian
  kerusakan artifisial oleh centre) adalah fakta unit/
  sesi — kelas yang sama dengan tiga fakta sesi brutal83
  §3.1, tidak bisa diisi dokumen.
- Karena itu L tidak berubah: L_slot/L_unlock/L_ota tidak
  disentuh dokumen servis, dan komponen servis-garansi
  baru tidak punya numerator/denominator publik (tidak
  ada statistik penerimaan klaim brick, tidak ada harga
  software resmi Indonesia terindeks). Menambahkannya
  sebagai angka sekarang = placeholder baru tanpa
  denominator, melanggar standar brutal71. Bila panel
  kelak meredefinisi L memasukkan servis resmi, dokumen
  ini menetapkan syarat tertulisnya; harganya tetap
  menunggu fakta unit. Sensitivitas saja (bukan usulan):
  ∂U/∂L = (1−E)(1−R) ≈ 0,9951, jadi tiap +0,10pp L
  ≈ +0,0995pp U — jauh dari 60% bahkan bila L naik
  sepuluh kali lipat.

## 2. Penyebut closure per binary (brutal83 §1.6)

Semua angka dari bahan laporan lokal; tidak ada bedah
binary baru run ini. "Terbedah" di bawah = masuk closure
host/pra-auth terenumerasi, **bukan** dibaca baris-per-
baris (depth≥4 sebagian sampling pola, brutal7/12).
Metode batas fungsi berbeda antar-binary dan antar-ronde;
persen antar-binary **tidak sebanding** dan tidak boleh
dirata-rata.

| Binary | Closure host/pra-auth | Penyebut total (metode) | % | Di luar closure |
|---|---|---|---|---|
| Preloader | 327 fungsi / 20.859 insn unik (brutal7 §1) | 1.331 target BL, scan Thumb `0x201000–0x24F700` (brutal12 §2) | **24,57%** | 2 BL-target berprologue + 40 pointer-ops varian (brutal7 §6) |
| DA1 | 371 fungsi / 42.827 insn (brutal7 §1) | 599 = 371 + 228 BL-target push di luar (brutal7 §6); 675 bila +76 pointer-tabel (tumpang tindih tak diketahui) | **61,94%** (54,96% versi 675) | 228 + 76, klaster storage/PMIC/USB pasca-init |
| DA2 | 181 fungsi / 7.551 insn pra-SLA (brutal7 §1) | 639 = 181 + 458 BL-target push pasca-SLA; 768 bila +129 pointer-tabel | **28,33%** (23,57% versi 768) | 458 + 129 registry pasca-SLA |
| LK | 360 fungsi, depth maks 9 (brutal20 §1; brutal13: 358) | 2.255 batas fungsi = target BL + pointer Thumb + handler dikenal, kode `0x200–0x84000` (brutal20 §1; brutal13: 2.242) | **15,96%** (358/2.242 = 15,97%) | ±1.895 batas; closure 7 handler mati-locked 1.293 (57,34%) |
| Recovery (+minadbd/update_engine_sideload/snapuserd) | **tidak ada hitungan fungsi closure di laporan mana pun** | penyebut simbol saja, dihitung run ini dari `brutal19-work/syms-*.txt`: recovery 3.329 entri symtab / 2.879 alamat nonzero; minadbd 629/413; update_engine_sideload 4.314/3.828; snapuserd 2.082/2.081 | **tidak terdefinisi** | menu 12/12, fastbootd 18/18, gerbang paket terpetakan (brutal10/12) — itu cakupan permukaan, bukan fungsi |

Catatan metode yang mengikat angka di atas:

- **Preloader 24,57% adalah batas bawah semu.** Descent
  tumpang tindih dari akar main+host mengembang ke 1.317
  fungsi (98,95% dari 1.331 target BL, brutal12 §2) —
  angka itu batas atas semu karena entry fallthrough
  menggandakan fungsi. Kebenaran di antara keduanya:
  yang benar-benar di luar main+host hanya 2 BL-target
  berprologue (`0x239D98`, `0x2485E0`) + 40 pointer-ops
  varian (brutal7 §6). Penyebut 1.331 memuat target
  tengah-fungsi/leaf yang bukan fungsi utuh, jadi
  "327/1.331" tidak boleh dikutip sebagai "75% preloader
  belum dibaca".
- **DA1 paling tidak stabil antar-metode.** Brutal19
  recount: linear BL-target 893, push-prologue 518,
  closure handler+dispatcher saja 183, reachable dengan
  ops-table penuh `0x238E88–0x238FE8` 924, di luar push
  tinggal 33. Angka 371/599 ledger dan 924/518 brutal19
  mengukur definisi berbeda (akar handler vs ops-table);
  keduanya sah di definisinya, tidak bisa digabung jadi
  satu persen. Yang menentukan taint tetap pemanggil+
  argumen, bukan posisi di luar closure (brutal19).
- **DA2 pasca-SLA isinya kini sebagian terbedah, tapi
  numerator closure tidak diperbarui.** Brutal14/19/26
  membedah isi handler pasca-SLA (efektif 12 major + 28
  devctrl, registry `0x11888`/`0x11B68`, brutal26 §0–1),
  namun tidak ada laporan yang menghitung ulang berapa
  dari 458+129 fungsi itu kini terbaca. Jadi 28,33%
  adalah closure pra-SLA terhadap total, bukan persen
  binary yang pernah disentuh — persen disentuh lebih
  tinggi, tidak terhitung di bahan yang ada.
- **LK satu-satunya penyebut yang direplikasi.** Dua
  enumerasi independen (brutal13: 358/2.242; brutal20:
  360/2.255) sepakat 15,96–15,97%; selisih ±2/±13 murni
  enumerasi pointer/batas. Sisa ±1.895 terpetakan kasar
  per akar (handler mati-locked, `load_images` `0x2a080`,
  AVB, FDT, modem/SCP/DPM/SPMFW, display, library) —
  terpetakan ≠ terbedah.
- **Recovery: penyebut simbol bukan penyebut fungsi
  terbedah.** 2.879 simbol beralamat nonzero di binary
  recovery (1.859.120 B, sha256 `000e5844…b615`,
  brutal10/13) adalah inventaris, bukan closure; tidak
  ada BFS akar-host recovery di laporan mana pun, jadi
  numerator-nya kosong dan persennya tidak terdefinisi.
  Mengisi numerator dari menu/fastbootd (12/12, 18/18)
  akan mencampur satuan permukaan dengan fungsi.

## 3. Pengecualian eksplisit (99%)

(a) Web: 8 kueri + 2 halaman resmi dibuka run ini;
halaman kebijakan Indonesia tidak terindeks pada kueri
itu — syarat wilayah unit bisa berbeda dari Bangladesh/
Vietnam dan tidak direka. Dokumen privat/berbayar/login
(manual servis internal, menu vendor, grup) di luar
cakupan; nol terindeks bukan nol mutlak.
(b) Closure: angka dikutip dari laporan, bukan bedah
ulang binary run ini; hanya hitungan simbol recovery dan
aritmetika persen yang dihitung run ini. Metode batas
fungsi tiap laporan ± (tail-call melebur, callback
memecah fungsi, descent tumpang tindih) — persen di §2
mewarisi ± itu.
(c) Keadaan unit (garansi, pembeli, wilayah, build/era,
slot, capture sesi) tetap nol data; tidak ada titik U
yang berubah status placeholder-nya oleh run ini.
(d) Build acuan bisa beda dari build unit (faktor 0,90);
offset/angka closure milik acuan.

**Vonis akhir brutal86: dokumen servis publik menetapkan
kanal resmi Carlcare ada di Indonesia dengan perbaikan
gratis hanya dalam garansi untuk kerusakan
non-artifisial, pengecualian tertulis untuk modifikasi
tidak sah di kebijakan wilayah lain, software gratis
hanya promo Service Day India/Kenya untuk unit berfungsi,
dan nol manual servis/skematik P661N/MT6833 terindeks —
tidak ada full-flash gratis terdokumentasi untuk unit
brick, dan kelayakan garansi adalah fakta unit nol data,
jadi L tetap 0,0013 di definisi sekarang. Penyebut
closure dari bahan laporan: preloader 327/1.331 target BL
= 24,57% (batas bawah semu; di luar main+host hanya
2+40), DA1 371/599 = 61,94% (metode ops-table brutal19
tidak sebanding: reachable 924, luar push 33), DA2
pra-SLA 181/639 = 28,33% (isi pasca-SLA sebagian
terbedah brutal14/19/26 tanpa numerator baru), LK
360/2.255 = 15,96% (direplikasi brutal13/20), recovery
tanpa numerator fungsi — penyebut simbol 3.329/2.879
saja, persen tidak terdefinisi. ΔU eksak 0,00pp, U tetap
0,6176377227799%, jarak ke 60% tetap 59,382pp. Kedua
sudut brutal83 §1.6–1.7 kini tertutup sebagai pekerjaan
ledger: yang tersisa bukan dokumen atau penyebut,
melainkan fakta unit/sesi. Keyakinan tinggi pada fakta
dokumen yang dibuka dan aritmetika; sedang pada nol
temuan manual (cakupan kueri) dan persen closure
non-LK (metode antar-ronde).**
