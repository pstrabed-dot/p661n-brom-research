# Brutal Mode Putaran 2 — Sintesis Gabungan (29 Des 2026)

Koordinator + 6 sudut: TXWIN pendalaman, DA1 EMI, sisir cakupan 99%, web putaran 2,
panel debat DeepSeek, panel debat Gemini/Groq/OpenRouter. Investigator Muse di semua
sudut; panel AI diberi fakta mentah, independen, klaim diverifikasi balik.

## Temuan baru

1. **Lubang baru: USB bawah DA2 (FIFO tanpa clamp, hidup bersyarat).**
   Audit penutup kemarin hanya DA1+endpoint+OAEP; DA2 tak pernah disentuh.
   Recv DA2 0x42CB4, bulk 0x42604; mode FIFO 0x42690 menyalin count register
   0x4198C tanpa cap, copy 0x41780 tanpa clamp ke sisa, sisa underflow →
   tulis sekuensial melewati buffer. Beda DA1 (mati, flag DMA=1 dari init):
   di DA2 flag DMA 0x4006C7F0 hanya disetel jalur r0≠0, sesi normal r0=0
   tidak menyetelnya, flag di BSS. Bila flag=0 pra-auth: length kecil +
   paket bulk lebih besar = tulis terkendali melewati buffer heap pra-SLA.
   Keyakinan sedang-tinggi cacat+jalur, sedang nilai flag runtime.
   Belum terbukti: BSS-zero entry DA2, count HS, layout heap, fault.
   Sumber: brutal2-cakupan.md.

2. **Tabel cakupan 43 permukaan** (preloader 17, DA1 10, DA2 pra-auth 10,
   parser storage/image 13, bersyarat 6) status tertutup-terbukti /
   tertutup-inferensi / belum-tercover / hidup + bukti laporan.
   Lubang urut nilai: DA2-FIFO, PMIC cmd 0xc7 peta efek register,
   parser LK (bersyarat LK jalan), depth≥4+bignum, taint init DRAM/heap,
   hardware USB+race IRQ (tak terputuskan offline).
   Sumber: brutal2-cakupan.md.

3. **Panel konvergen, vonis diperkuat.** Gemini+Qwen+GPT-OSS (OpenRouter
   mati: Nemotron 404, Gemma-4 429) sepakat titik putus TXWIN: perilaku
   DMA/controller lewat 0x400, global 0x2762c4–0x276324 tertimpa sebelum
   pointer TX, gerbang verifikasi DA/boot sesudah primitif.
   DeepSeek (5 putaran, 65.880 token tercatat): serangan terkuat
   reachability EP OUT pra-handshake belum terbukti perangkat; endgame
   bukan SLA bypass melainkan rutin storage langsung bila kontrol aliran
   preloader tercapai, gate sebenarnya verifikasi boot berikutnya.
   Probabilitas DeepSeek unbrick via TXWIN 0,3–0,7% usaha wajar
   (berayun, hanya urutan besar).
   Sumber: brutal2-panel.md, brutal2-deepseek.md.

4. **Web: nol temuan material baru.** TXWIN repo beku (commit terakhir
   6 Des, 0 issue, fork salinan), nol PoC MT6833; log PL P661N nol baru;
   bulletin v2.1 28 Des hanya wlan; Oppo A79 paket Des 2026 belum
   terindeks (jebakan: CPH2557 juga F25 Pro MT6877); Samsung A146P tetap
   EZK1 patch 5 Nov 2026; tool gratis baru semua chip lain tanpa log.
   Sumber: brutal2-web.md.

## Klaim panel yang gugur sesudah verifikasi

- GPT-OSS: TXWIN MT6779/MT6985 terbukti unbrick — karangan.
- Ketiga panel + sebagian DeepSeek: flag sla_verify di BSS preloader
  bisa di-flip — salah arsitektur, SLA di DA2, gerbang preloader =
  verifikasi DA software 0x23c854.
- Gemini: oracle SLA tran_meta_auth, KCOLO paksa BROM — gugur.
- Qwen: descriptor DMA .bss, mass-storage BootROM, DFU lock — gugur.
- DeepSeek: DA1 EMI tanpa mekanisme, risiko donor 40–70%, prioritas
  descriptor-dump di atas capture — gugur/dicabut sendiri.
- Panel melewatkan DA2-FIFO + PMIC 0xc7 sampai dilempar balik;
  sesudah itu DeepSeek sepakat DA2-FIFO prioritas offline berikutnya.

## Vonis

Tidak berubah arah: unbrick gratis belum terbukti, keyakinan tinggi;
TXWIN lead nomor satu, kini ditemani DA2-FIFO hidup bersyarat flag.
Dua primitif tulis pre-auth terbukti di kode, rantai penuh keduanya
belum terbukti. Penajaman label: read TX geometris vs observasi;
endgame storage langsung, bukan SLA bypass.

## Cakupan 99% + pengecualian eksplisit

- Sudut TXWIN pendalaman dan DA1 EMI: investigator dihentikan pengaman
  runtime sebelum laporan tersimpan; vonis akhir keduanya TIDAK dihasilkan
  putaran ini. DA1 EMI vonis lama (bug nyata, DoS, bypass <2%) tidak
  berubah. Konsumen field tertimpa TXWIN belum tuntas di luar panel.
- Build preloader unit brick belum diverifikasi (semua vonis build
  20250106-150845 unit sehat).
- Data unit brick nol (GPT/misc/expdb/log Phoenix belum ada).
- Hardware USB/PMIC/WDT, BootROM MT6833 tanpa dump publik,
  depth≥4/bignum/heap/LK belum baris-per-baris.
- OpenRouter mati putaran ini (404/429), panel efektif 3 suara + DeepSeek.
- Token DeepSeek: 65.880 tercatat + ping; kuota 100M praktis utuh.

## Langkah berikutnya

1. Capture Phoenix unit brick dulu — tetap penentu nomor satu,
   jangan dikorbankan untuk uji TXWIN/DA2-FIFO.
2. Offline murah: entry/crt0 DA2 + layout heap + pemanggil 0x42C5C
   (penutup flag DA2-FIFO); identifikasi global 0x2762c4–0x276324 +
   lokasi Secure Boot State; peta efek register PMIC 0xc7.
3. Uji donor TXWIN/DA2-FIFO hanya sesudah capture, kriteria tinggalkan
   eksplisit (ambang EP0 tanpa deviasi = hardware clamp, tinggalkan).
4. Pantau paket Oppo A79 15.0.0.21xx + build Samsung A14 ~Feb 2027.
