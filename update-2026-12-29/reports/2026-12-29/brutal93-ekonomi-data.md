# Brutal93-D — Ekonomi/insentif vendor + data publik salah baca — 31 Des 2026

Sudut D brutal93. Bukan pencarian lead teknis baru.
Bahan ledger dibaca run ini: brutal89 (sintesis mentok,
U 0,6176377227799%, plafon S_b 5,2048781706700%),
brutal90-platform, brutal91-gabungan, brutal92-gabungan,
brutal86-servis-closure (kanal Carlcare, L=0,0013),
brutal84 (korpus listing), brutal57 (log teknisi).
Cek publik segar run ini 31 Des 2026 ±02.50 WIB:
promo Smart Locker Carlcare ID, garansi itel ID,
trade-in Carlcare, beta Infinix, recall P55 5G,
R2R EU + aturan purna jual Indonesia, harga kredit
Phoenix, bulletin/CVE-2026-68669. Tanpa login/beli/
kirim/sentuh HP. Fakta vs inferensi dipisah.

## Vonis

**ΔU eksak 0,00pp. U tetap 0,6176377227799% (≈0,62%),
target ≥60% belum tercapai.** Ekonomi menjelaskan
kenapa mentok itu stabil, bukan kebetulan: auth adalah
aset kontrol (anti-maling/anti-crack/channel servis),
biaya marginal flash bagi Carlcare nyaris nol tapi
harga jual aksesnya ke teknisi ±5 kredit — vendor
rasional tidak melepasnya gratis ke publik dalam
kondisi apa pun yang teramati (EOL sekalipun).
**Satu kanal sah bertahan dan berbatas waktu hari
ini:** promo Smart Locker Carlcare — unit luar garansi
gratis *biaya jasa* s.d. **31 Des 2026**, dan service
center tutup lebih awal **15.00** hari ini. Flash
software = jasa tanpa suku cadang, jadi *bila* centre
menerima unit brick dan mengklasifikasikannya jasa,
total bisa Rp0. Itu belum terbukti: syarat promo soal
software/modifikasi tidak tertulis di materi publik
yang terbaca. Ini fakta lapangan/keputusan pemilik
unit, bukan massa yang bisa dimasukkan ke U (L
ledger tidak memuat komponen servis, brutal86;
sensitivitas ∂U/∂L≈0,995 tapi tanpa denominator
penerimaan klaim, angka apa pun = placeholder baru).
Semua ide lain di bawah: gugur sebagai free unbrick,
atau hanya jalan keluar (trade-in), atau tuas harga
wajar (regulasi), bukan gratis.

## 1. Kenapa auth ada — insentif tiap aktor

### Transsion (itel/Infinix/Tecno + Carlcare)
- **Mekanisme.** SLA/DAA + auth server adalah gerbang
  tulis storage. Yang dilindungi bukan cuma firmware:
  FRP/anti-theft, anti-crack (kunci cicilan/kios —
  plugin anti-crack disebut eksplisit di klaim tool
  Des 2026), IMEI/region, garansi palsu, dan monopoli
  channel servis resmi (180 lokasi + 22 Smart Locker
  di Indonesia per materi Carlcare 30 Des 2026).
  Melepas auth gratis menghancurkan nilai anti-crack
  (unit kredit macet bisa dibersihkan siapa pun),
  menaikkan nilai jual unit curian, dan memotong
  pendapatan servis. Biaya melepas >> biaya menahan.
- **Kapan gratis masuk akal bagi mereka** (inferensi
  dari struktur, cocok dengan dokumen brutal86):
  (a) garansi kerusakan non-artifisial — sudah
  dibayar di harga jual; (b) recall/keselamatan —
  menghindari liability; (c) promo jasa — biaya
  marginal teknisi kecil, imbalannya traffic, data,
  upsell suku cadang, loyalitas; (d) trade-in —
  margin unit baru. Di luar empat itu, gratis =
  subsidi ke teknisi pihak ketiga dan pasar gelap.
- **Bukti yang dibutuhkan** untuk mengklaim perubahan:
  dokumen resmi syarat promo/garansi wilayah unit,
  atau estimasi tertulis Rp0 dari centre. Klaim blog/
  grup bukan bukti (standar brutal57/86).
- **Cek publik penuh:** halaman promo + T&C Carlcare
  ID, aplikasi Carlcare (cek garansi IMEI, harga suku
  cadang, reservasi — fitur resmi terdaftar di Play
  Store), hotline resmi. IMEI hanya oleh pemilik unit.

### MediaTek
- **Mekanisme.** SLA/DAA adalah fitur platform yang
  dijual ke OEM; konfigurasi per OEM/firmware (log
  MT6833 beda-beda SLA/DAA antar merek, brutal57).
  MediaTek tidak punya hubungan retail dengan pemilik
  P661N; insentifnya menjual SoC + menjaga OEM.
  Bulletin keamanan (CVE-2026-68669, patch
  ALPS11059162) adalah kewajiban reputasi/regulasi,
  bukan kanal servis: patch mengalir ke OEM, bukan
  ke pengguna, dan tidak ada fixed version publik.
- **Gratis masuk akal?** Tidak ada skenario retail.
  Disclosure TXWIN ke MediaTek paling banter
  menghasilkan patch yang *menutup* celah — berlawanan
  dengan tujuan unbrick. **Gugur** sebagai kanal.
- **Cek:** bulletin bulanan + CVE record saja; itu
  sudah dipantau brutal90–92.

### Vendor tool (Phoenix/AMT/TFM/UMT/TSM/Fenix dll)
- **Mekanisme.** Mereka menjual kembali akses auth
  server per operasi: Phoenix Transsion MTK Auth
  **5 kredit** (panduan reseller, dicek run ini),
  kredit ±US$0,90/butir di reseller — konsisten
  dengan ±US$5 yang hilang di kasus pemilik unit. Modelnya
  sewa kelangkaan: supplier line bisa online/offline,
  harga berubah, kredit terpotong walau gagal
  (keluhan publik di post Phoenix sendiri). Gratis
  trial menghancurkan harga, mengundang abuse, dan
  membakar kredensial supplier (rate-limit/revoke).
- **Kapan gratis masuk akal:** hampir tidak pernah
  untuk operasi auth; yang gratis hanya unduh +
  registrasi client — jebakan baca nomor satu (§3).
- **Bukti yang dibutuhkan:** log sesi P661N bernama
  model+build+hasil, bukan daftar dukungan. Nol log
  seperti itu di publik (brutal57/92).
- **Cek publik:** status server + tabel kredit di
  situs tool sebelum top-up; jangan beli kredit
  untuk membuktikan klaim (AMT Transsion auth
  teramati offline di mirror, brutal57).

## 2. Ide per ide: mekanisme, bukti, cek, vonis

### 2.1 Promo Smart Locker — gratis biaya jasa luar garansi ⭐ BERTAHAN (hari ini saja)
- **Fakta publik run ini:** post resmi Carlcare
  Service ID (30 Sep 2026): program Smart Locker
  Monthiversary s.d. **31 Des 2026** — unit dalam
  garansi dapat hadiah, **unit luar garansi gratis
  biaya jasa**; post 28 Mei 2026: Smart Locker
  "GRATIS BIAYA LAYANAN". Halaman resmi Smart Locker
  (dibuka run ini, carlcare.com/id/news-detail/2865):
  loker hanya serah-terima, perbaikan tetap prosedur
  teknisi, "jika terdapat tagihan" dibantu centre —
  **tidak menyebut software, brick, atau modifikasi**.
  Pengumuman 30 Des: semua SC tutup **15.00, 31 Des
  2026**. 22 Smart Locker se-Indonesia (Wrapped 2026).
- **Mekanisme:** flash = jasa murni, nol suku cadang.
  Bila promo menanggung jasa dan centre menerima
  keadaan unit apa adanya, total Rp0 — satu-satunya
  jalur gratis terdokumentasi yang tidak mensyaratkan
  garansi. Insentif Carlcare: isi loker baru, traffic.
- **Yang belum terbukti:** (a) software/flash masuk
  kategori jasa promo atau pos biaya terpisah;
  (b) unit brick/modifikasi tidak dikecualikan;
  (c) lokasi Smart Locker terjangkau pemilik unit;
  (d) deposit hari ini sebelum tutup mengunci promo.
- **Bukti yang dibutuhkan:** estimasi/kuotasi tertulis
  (aplikasi/chat/hotline resmi) menyebut model,
  keadaan tidak boot, dan total Rp0 sebelum unit
  diserahkan. Tanpa itu, jangan serahkan unit atas
  dasar post promo.
- **Cek full software/publik (tanpa kirim apa pun
  dari sini):** siapkan 3 pertanyaan persis untuk
  kanal resmi — (1) instal ulang software unit itel
  tidak boot, luar garansi, via Smart Locker hari
  ini: total biaya? (2) apakah gratis biaya jasa
  promo berlaku untuk pekerjaan software? (3) syarat
  dokumen/IMEI apa? Jawaban tertulis = diskriminator.
  Eksekusi = keputusan pemilik unit, hari ini.
- **Vonis: BERTAHAN sebagai kanal sah berbatas
  waktu, massa tidak terkuantifikasi, ΔU 0.**

### 2.2 Garansi resmi — GUGUR kecuali fakta unit berkata lain
- **Fakta:** itel ID garansi resmi 12 bulan service+
  sparepart di Carlcare (listing official store run
  ini; konsisten brutal86). Gratis hanya non-
  artifisial; pengecualian modifikasi tidak sah
  tertulis di kebijakan wilayah lain (brutal86).
  P55 5G rilis Sep 2023; OTA terakhir V660 Jul 2025.
- **Mekanisme:** brick sesudah flash/modifikasi
  jatuh persis di pengecualian; garansi hanya hidup
  bila unit dibeli <12 bulan lalu DAN centre menilai
  kerusakan bukan artifisial. Menyampaikan keadaan
  apa adanya; jangan mengarang riwayat kerusakan.
- **Bukti/cek:** cek garansi IMEI di aplikasi
  Carlcare oleh pemilik + bukti beli. Itu fakta
  unit nol data di ledger — diskriminator lama
  brutal86/89, bukan temuan baru.

### 2.3 Recall / program keselamatan — GUGUR (nol temuan)
- Cek run ini: nol recall/bulletin keselamatan
  P55 5G terindeks; hasil hanya video restart dan
  halaman spek. Tanpa recall, tidak ada kewajiban
  perbaikan gratis di luar garansi. Pantau hanya
  bila pengumuman resmi muncul.

### 2.4 EOL / akhir dukungan — GUGUR, arahnya berlawanan
- **Fakta:** itel tidak menerbitkan komitmen update
  formal; praktik ±1–2 tahun patch (agregator,
  label estimasi). P55 5G (2023) hampir pasti lewat
  jendela. **Inferensi:** EOL menaikkan peluang
  diskon jasa/trade-in (mengosongkan stok, jual unit
  baru) tapi menurunkan peluang auth dilepas:
  tidak ada pendapatan, tetap ada risiko anti-crack/
  FRP untuk seluruh basis terpasang. Preseden OEM
  melepas SLA saat EOL: nol teramati di ledger.

### 2.5 Right-to-repair — GUGUR sebagai gratis, BERTAHAN sebagai tuas harga wajar
- **EU:** Directive 2024/1799 (berlaku transposisi
  31 Jul 2026) + Ecodesign 2023/1670: kewajiban
  repair harga *wajar* (bukan gratis), suku cadang
  7 tahun, software/firmware perbaikan untuk
  *professional repairer* non-diskriminatif — hanya
  untuk model yang dipasarkan di EU. P661N pasar
  India/Filipina (cek run ini: tidak dijual di
  Indonesia/EU menurut agregator spek; unit di
  Indonesia = jalur distribusi lain). Salah baca
  yang harus dihindari: hukum EU tidak menciptakan
  hak auth gratis untuk unit ini.
- **Indonesia:** UU 8/1999 Pasal 25 wajib suku
  cadang/fasilitas purna jual + penuhi garansi yang
  diperjanjikan; Permendag 33/2025 (berlaku 5 Okt
  2025, sumber sekunder run ini): jaminan minimum
  1 tahun, layanan purna jual ≥1 tahun sesudah masa
  jaminan. Itu kewajiban *ketersediaan* layanan,
  bukan gratis, bukan manual, bukan auth.
- **Nilai nyata:** bila centre menolak servis sama
  sekali atau harga tidak wajar, kanal pengaduan
  Ditjen PKTN/BPSK adalah tuas sah untuk *servis
  berbayar wajar*. Bukan free unbrick.

### 2.6 Trade-in Carlcare — jalan keluar, bukan unbrick
- **Fakta run ini:** program Trade-In Carlcare ID
  ada (halaman resmi service.carlcare.com): tukar HP
  lama memenuhi kriteria → potongan unit baru, di
  OSC tertentu (daftar terindeks: Makassar, Roxy,
  Surabaya Marina, Banda Aceh, Jambi, Samarinda,
  Bandung, Medan, Banjarmasin, Palu, Kupang,
  Balikpapan, Jember, Depok — Semarang/Purwodadi
  tidak ada di daftar itu).
- **Mekanisme:** margin unit baru + nilai refurb.
  Unit brick kemungkinan nilai nol/ditolak kriteria
  (perlu pemeriksaan). **Bukti/cek:** daftar model
  eligible + grade kondisi mati total, dari tautan
  resmi program. Vonis: exit option pemilik unit,
  ΔU 0, jangan dihitung unbrick.

### 2.7 Program beta — GUGUR
- Beta yang ada: Infinix India Beta Testing Squad
  (unit trial kiriman, NDA, merek/region lain) dan
  XOS fans beta (OTA untuk unit berfungsi). Tidak
  ada beta itel P661N, dan beta memberi OTA, bukan
  SLA. Unit brick tidak bisa ikut. Salah baca:
  label "BETA" di klaim tool (mis. Cheetah MT6833
  BETA untuk Oppo, brutal90) bukan program beta.

### 2.8 Dokumen servis / RMA / kartu perpanjangan — GUGUR
- Manual servis/skematik P661N nol terindeks
  (brutal86, tidak berubah). RMA = kanal garansi
  §2.2 dengan gerbang sama. Kartu garansi
  perpanjangan/layar di aplikasi Carlcare dibeli
  sesudah brick hampir pasti mengecualikan kerusakan
  yang sudah ada; membeli untuk mengklaim brick lama
  = misrepresentasi, jangan.

### 2.9 Goodwill counter — mungkin, tidak terkuantifikasi
- **Inferensi:** biaya marginal flash bagi centre
  ≈ menit teknisi (auth internal, tanpa kredit).
  Diskresi goodwill (pelanggan pertama, reputasi)
  secara ekonomi murah bagi mereka. Tapi itu
  keputusan orang di counter, bukan kebijakan;
  tidak bisa dijanjikan, tidak bisa diberi angka.
  Cara sah mencobanya sama dengan §2.1: minta
  estimasi tertulis apa adanya. Bertahan sebagai
  kemungkinan lapangan, ΔU 0.

## 3. Data publik yang salah dibaca — daftar koreksi

| Data | Salah baca | Bacaan benar (sumber) |
|---|---|---|
| Promo Smart Locker "gratis" | software gratis | gratis **biaya jasa** luar garansi s.d. 31 Des 2026; software/brick tidak disebut (post resmi + halaman resmi dibuka run ini) |
| Service Day "Free Software Updates" | reinstall brick gratis | update unit berfungsi, India/Kenya (brutal86) |
| Phoenix "free download/register" | operasi gratis | Transsion MTK Auth 5 kredit/operasi (panduan reseller run ini) |
| Daftar dukungan tool (TSM 22 Des 2026, Fenix Sec 11-2026, UMT) | P661N teruji | klaim tanpa log; model disebut MT6765/MT6789/anti-crack, P661N/MT6833 tidak bernama teruji (cek run ini + brutal92) |
| Listing firmware (LI9 V1002, X6711 V833, halaman update 2026) | build baru 2026 | tanggal build di nama (240314/250219), tanggal halaman ≠ build; V933 placeholder (brutal84/90) |
| Hovatek "Sec 2024 patch" DA | generasi DA baru | repack byte-identik 2023 (brutal92) |
| OTA P661N V660 | firmware penuh terbaru | incremental, tanpa preloader/lk di rantai (brutal11/84) |
| CVE-2026-68669 affected MT6833 + EPSS 0,37% | peluang unbrick | daftar chipset terdampak + skor eksploitasi generik; nol PoC, nol fixed version (cek run ini + brutal92). 0,37% bukan U dan tidak berhubungan |
| Log UnlockTool P661N FRP done | BROM/flash terbukti | PRELOADER 0x2000→META 0x2007, FRP unit sehat (brutal57) |
| AMT "Offline" | mati permanen resmi | mirror board, status berubah-ubah (brutal57) |
| Samsung MTK BROM rescue repo | transferable ke Transsion | config Samsung, SLA Transsion beda (brutal92) |
| Garansi 24 bulan (Kenya/manual agregator) | berlaku ID | ID 12 bulan; masa beda per negara (brutal86 + run ini) |
| R2R EU 2026 | auth/manual gratis global | harga wajar, profesional, model pasar EU saja (§2.5) |

Pola umumnya satu: **tanggal halaman, label daftar,
dan kata "free" di materi marketing selalu lebih
longgar dari syarat operasinya.** Ledger brutal84–92
sudah benar menolaknya; run ini hanya menambah
promo Smart Locker dan klaim TSM/Fenix ke daftar.

## 4. Kanal sah belum dipakai — urut nilai

1. **Estimasi tertulis Carlcare hari ini** (§2.1):
   satu-satunya diskriminator ekonomi yang bisa
   mengubah "gratis" dari klaim promo jadi angka
   Rp0 atau bukan, sebelum promo hangus 31 Des
   15.00. Pemilik unit yang menjalankan.
2. **Cek garansi IMEI di aplikasi Carlcare** oleh
   pemilik (§2.2): menutup fakta kelayakan garansi
   yang nol data sejak brutal86.
3. **Daftar eligible trade-in** (§2.6): nilai exit
   bila unbrick gagal; cek publik, tanpa komitmen.
4. **Pengaduan PKTN/BPSK** hanya bila servis resmi
   ditolak/harga tak wajar (§2.5): tuas harga, bukan
   gratis, dan lambat — bukan untuk hari ini.

Tidak ada kanal sah lain yang belum dipakai yang
ditemukan run ini. Diskriminator teknis lama tetap:
tiga fakta sesi berbayar yang sudah terjadi
(brutal89 §3) — ekonomi tidak menggantikannya.

## 5. Pengecualian eksplisit (99%)

(a) Syarat promo Smart Locker dibaca dari post +
halaman resmi publik; T&C lengkap promo tidak
terindeks — pengecualian software/modifikasi bisa
ada di dokumen yang tidak publik. (b) Harga kredit
Phoenix dari panduan reseller, berubah-ubah; angka
resmi hanya di status server tool. (c) Aturan
Indonesia dikutip dari teks UU + ringkasan sekunder
Permendag 33/2025, bukan nasihat hukum. (d) R2R EU
dari ringkasan sekunder + nomor regulasi; status
transposisi per negara berubah. (e) Keadaan unit
(garansi, wilayah beli, lokasi pemilik vs Smart
Locker) nol data. (f) Nol temuan recall/manual =
nol terindeks pada kueri run ini, bukan nol mutlak.

**Vonis akhir brutal93-D: insentif vendor membuat
auth gratis publik tidak rasional bagi Transsion,
MediaTek, maupun vendor tool — yang gratis hanya
yang sudah dibayar di tempat lain (garansi, promo
jasa, margin trade-in). Satu kanal bertahan:
promo Smart Locker gratis biaya jasa luar garansi
yang hangus hari ini 31 Des 2026 (SC tutup 15.00),
dengan syarat software/brick belum tertulis —
diskriminatornya estimasi tertulis Rp0 dari kanal
resmi, dijalankan pemilik unit. Garansi, recall,
EOL, beta, manual/RMA gugur; R2R hanya tuas harga
wajar; trade-in hanya jalan keluar. Data publik
yang paling sering salah baca: kata "free", tanggal
halaman listing, daftar dukungan tool, dan skor
CVE. ΔU eksak 0,00pp, U tetap 0,6176377227799%,
free unbrick belum tercapai, target ≥60% belum
tercapai. Keyakinan tinggi pada struktur insentif
dan koreksi salah baca; sedang pada cakupan promo
(T&C tidak publik).**
