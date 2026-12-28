# Alternatif selain bayar — sisir web publik 29 Des 2026

Read-only, tanpa login/kontak/beli. Semua URL diakses 29 Des 2026.
Kondisi acuan: P661N matot UBL off, preloader 0x2000, Phoenix sudah dibeli Dani.

## Vonis ringkas
**Tidak ditemukan jalur gratis yang terbukti log sukses untuk P661N spesifik.**
Yang ada: (a) garansi/promo Carlcare bersyarat, (b) klaim "free auth" vendor
tool tanpa log P661N, (c) tool berbayar yang statusnya berubah-ubah,
(d) jalur teknisi hardware berbayar. Phoenix yang sudah dibeli tetap
jalur auth paling masuk akal hari ini.

## 1. Gratis / promo resmi
- Carlcare Indonesia: perbaikan gratis hanya dalam garansi untuk kerusakan
  non-human-error. https://www.carlcare.com/id/phone-repair-services/
- Garansi itel 12 bulan, tidak termasuk human error dan modifikasi di luar
  Carlcare (post resmi Carlcare ID, 17 Feb 2025).
  https://www.instagram.com/p/DGKHZ2ossul/
  P661N rilis Okt 2023 → unit Dani hampir pasti lewat 12 bulan, dan salah
  flash berisiko dinilai human error/modifikasi. Gratis garansi kecil peluangnya,
  tapi cek IMEI/tanggal beli tetap langkah termurah sebelum apa pun.
- Promo "Gratis Update/Check Software + Cleaning" Carlcare OSC & ASC-E
  (post 2 Mar 2026). https://www.instagram.com/p/DVXb5ClDyUU/
  Itu update/check software unit hidup, bukan janji unbrick matot auth.
  Belum terbukti berlaku untuk kasus Dani; jangan klaim bisa.
- Perpanjangan garansi 365 hari itel Rp123.000, syarat ponsel masih dalam
  300 hari pemakaian + masih garansi → tidak menolong unit matot lama.
  https://klikcare.com/one-year-warranty-extension-service-for-infinix-tecno

## 2. Klaim free auth tool — iklan, bukan log P661N
- TFM rilis 2.3.0 (12 Nov 2025) mengklaim "Tecno/Infinix/Itel Auth Service
  Fully Free Until Next Notice, direct preloader, no credit".
  https://forum.gsmhosting.com/vbb/f1119/tfm-multi-tool-release-2-3-0-added-oppo-realme-oneplus-tecno-infinix-itel-latest-sec-3428807/
  Klaim vendor lama, tanpa log sukses P661N di hasil sisir ini. TFM versi
  baru (3.4.x, Nov–Des 2026) kembali bicara lisensi/kredit dan heapbait
  V6 (P661N V5). https://www.facebook.com/tfmtool/posts/pfbid0bL7r234snEPkWNcsJ8ygDpuVD3zA46RQ8qFYHvRQtoz3zSKS8ixUae5pp39B8EYrl
- Hydra v2025.12.28.2: Transsion Meta Mode SLA Auth "Free Without Credit",
  tapi tool-nya aktivasi berbayar dan daftar model contohnya bukan P661N;
  fungsinya FRP/factory reset meta, bukan bukti flash unbrick P661N.
  https://mobilforum.uz/threads/hydra-tool-v2025-12-28-2-added-transsion-meta-mode-sla-auth-and-hydra-digital-christmas-new-year-campaign.9034/
- UST Tool "free 10-day activation" = halaman SEO tool; tabelnya sendiri
  menulis Transsion firmware flash = No, hanya FRP/reset.
  https://riserom.com/ust-tool/
- Log P661N yang benar-benar ditemukan justru: remote unbrick via
  **auth flash berbayar** (teknisi, Mei 2026, foto boot sesudahnya) —
  bukti auth flash bekerja, bukan bukti gratis.
  https://www.facebook.com/groups/779967843500098/permalink/1315563119940565/

## 3. Status tool berbayar hari ini (sumber publik)
- **AMT**: papan status mirror resmi, dicek 28 Dec 2026 16:30 UTC:
  Infinix/Tecno/itel Mediatek Auth **Offline**, Anti Crack Fix Offline.
  https://www.androidmultitool.org/server-status
  Konsisten log user Jun 2026: flash ITEL P55 5G AUTH gagal "Server Offline".
  https://www.facebook.com/groups/amtofficial/permalink/27336711119345693/
  Jangan beli kredit AMT untuk P661N selama papan itu offline.
- **UnlockTool** 2026.12.22.0: preloader auth Transsion baru untuk
  **MT6835**, bukan MT6833/P661N; tool akun berbayar.
  https://t.me/s/heartunlocks_news dan https://gsmtools365.com/unlocktool-6/
  Gelombang preloader auth Des 2026 melewati MT6833.
- **TSM Pro** 2026.12.17/22: Transsion preloader auth MT6835 lalu MT6765,
  MT6833 disebut "next chips" di rilis 10 Des — belum rilis untuk P661N
  per sisir ini. https://t.me/s/maz_gadget
- **Phoenix Service Tool** V10.7.0: platform kredit, tab Transsion,
  MTK preloader; free auth yang diiklankan untuk Samsung/Xiaomi, bukan
  Transsion. Komentar komunitas menyarankan Phoenix karena servernya
  online saat AMT offline — saran, bukan log sukses P661N.
  https://gsmtools365.com/phoenix-service-tool/
  https://www.mobilerdx.com/phoenix-service-tool/
- Daftar dukungan tool P55 5G (agregator, cek berkala): TFM + AMT untuk
  flash; tidak ada tool gratis di daftar.
  https://softtechnologytools.com/tool-check/itel/p55-5g/

## 4. Chip-off UFS / ISP (jalur teknisi, berbayar)
- Sisir ini tidak menemukan log publik chip-off/ISP spesifik P661N.
  Secara mekanisme teknisi UFS (EasyJTAG/F64/UFI) bisa tulis langsung
  storage melewati auth, tapi itu inferensi umum, bukan bukti model ini,
  dan user menolak jalur hardware untuk kasus Dani.
- Kisaran biaya publik Indonesia (estimasi SEO, lemah, bukan tarif pasti):
  Direct ISP/repair storage Rp150–250 rb; reball/ganti IC UFS jasa
  Rp200–350 rb + part Rp150–500 rb.
  https://direktoriservice.com/biaya-service-hp-bootloop/
  Listing jasa reball CPU/RAM/eMMC/UFS matot Rp335.000 di Shopee.
  https://shopee.co.id/jasa-servis-reball-ic-cpu-ram-emmc-ufs-kasus-mati-total-i.198204675.27210652935
  Risiko: microsolder, RPMB/IMEI, data hilang, garansi pengerjaan tidak jelas.

## 5. Donor / board swap
- Harga mainboard resmi P661N (Carlcare India, Des 2026, di luar pajak+jasa):
  128+4 ₹4.103–6.838; 128+6 ₹4.117–4.248; 256+8 ₹6.693–11.328.
  https://itel-parts.trackit.co.in/india/mobile/p55-5gp661n
  Itu harga India, bukan tarif Indonesia; menunjukkan board resmi mahal
  relatif harga HP-nya.
- Unit second P55 5G Indonesia terdaftar ±Rp1,25–2,0 jt (agregator).
  https://biggo.id/s/itel%20p55%20second
  Mesin matot Rp165 rb yang muncul itu P55 4G 8/128, BUKAN P661N — jangan
  tertukar. https://www.tokopedia.com/find/itel-p55-8-128
- Board swap = IMEI/data ikut board donor, harus varian persis, dan
  harganya mendekati beli unit second utuh. Tidak ekonomis dibanding
  auth flash, kecuali board donor sehat sangat murah dan terverifikasi.

## Urutan waras
1. Cek garansi Carlcare via IMEI/tanggal beli (gratis, peluang kecil).
2. Pakai Phoenix yang sudah dibeli, preloader, firmware stok koheren
   versi persis, log lengkap disimpan.
3. Jangan beli kredit AMT (offline) / jangan kejar klaim free TFM/Hydra/UST
   tanpa log P661N.
4. Chip-off/board swap hanya bila Phoenix mentok total dan pemilik
   menerima biaya+risiko hardware.

## Batas sisir
Query web publik ID/EN soal Carlcare, auth gratis, status AMT/UnlockTool/
TFM/Phoenix/TSM, chip-off/ISP, donor. Grup privat Telegram/WhatsApp dan
log teknisi tertutup tidak terjangkau; ketiadaan log gratis di publik
bukan bukti mutlak tidak ada, tapi cukup untuk vonis "tidak terbukti".
