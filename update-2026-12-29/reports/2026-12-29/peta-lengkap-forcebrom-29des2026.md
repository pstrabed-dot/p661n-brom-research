# Peta lengkap force-BROM tombol P661N — 29 Des 2026

Sintesis 4 jalur gali 29 Des 2026 (timing-assert.md, partisi-bootlu.md,
brom-fallback-web.md, handshake-expdb.md) + jalur-2-forcebrom.md 28 Des.
Offline/read-only, tidak ada HP disentuh. Bukan instruksi eksekusi.

## Rantai gerbang, urut boot

1. **Combo normal tidak ada.** "download keys are pressed" dead string.
   3keys (VolUp+VolDown+uuswitch) = meta/UART, bukan BROM. [terbukti kode]
2. **Assert harus tercapai.** Force-brom check VA 0x23cd80 hanya dipanggil
   fatal handler 0x235dd4 dari assert handler 0x23604c (47 caller).
   Dari gejala unit (PID 0x2000 hidup, DA lolos) assert pra-handshake
   tereliminasi; kandidat realistis partition.c (cert 234/240, hash 284,
   digerbangi flag auth per-image) + tz/gz pasca-handshake. Image pertama
   assert-capable pasca-handshake: SSPM, lalu TEE, LK.
   Tercapai/tidak di unit matot: TIDAK TAHU (expdb asimetris, lihat bawah).
3. **Timing assert.** Kontribusi handshake terukur: tanpa kabel ≈0 ms,
   charger saja 8000 ms enum, PC tanpa tool enum cepat + 2500 ms,
   power-skip enum paling awal ≈2 dtk. Durasi platform_init/DRAM/load
   tidak terhitung dari dump → t=0 absolut tidak tahu. Vol Down ditahan
   sejak awal tidak mengubah timing.
4. **Tombol.** Key 1 = Volume Down (DTBO board, GPIO80). Sampling state
   mentah KP_STA tanpa debounce di t=0 tertekan, t=1500 lepas,
   t=3000 tertekan. Delay 1500 ms akurat (GPT 13 MHz).
   WDT: tidak ada kick di handler/check/delay → risiko reset tengah pola
   terbuka; terkecil skenario kabel-PC, terbesar tanpa kabel/charger.
5. **Flag handshake.** bUsbHandshakeSuccess 0x10c034: setter tidak ada
   sejauh scan menyeluruh 180.948 instruksi + callback usbdl 0x22a854
   dibedah. Hampir pasti selalu 0 di build ini. Alasan hindari tool =
   sesi DA menghilangkan assert, bukan flag.
6. **is_BR_cmd_disabled.** Lolos untuk image stok build ini (tipe 0x11
   hardcoded satu cabang; record MMM tipe 8 0xc975e033 di file 0x10e8).
   Nilai runtime unit matot belum terukur.
7. **Tulis 0x800 — GERBANG BARU 29 Des.** Tabel partisi runtime dari GPT.
   part_rw region hardcoded 3 (sama dengan baca GPT), field region entri
   diabaikan, tidak ada pemilihan boot LU/bBootLunEn di jalur tulis.
   Tulis hanya mengenai sesuatu bila GPT region-3 unit punya entri
   "preloader"/"preloader_a"; bila tidak, lookup error 0x200000, nol efek.
   Bila ada, yang ditulisi LBA GPT region-3 — apakah itu header boot LU
   yang dibaca BootROM BELUM TERBUKTI untuk P661N. Klaim lama "header
   boot LU slot aktif dinolkan" sekarang bersyarat.
   Metadata slot: misc offset 0x800, magic 0x42414342, default _a bila korup.
8. **Boot berikutnya.** Fallback antar boot LU menyempit kuat ke TIDAK:
   JEDEC UFS satu Boot LU aktif via bBootLunEn, chip tidak pindah sendiri;
   yang menulis bBootLunEn HAL Android, bukan BootROM; kasus nyata MTK
   header boot rusak → bootrom port/stuck BROM, salinan sebelah tidak
   di-boot otomatis; nol kasus publik fallback otomatis MTK.
   Penilaian parkir BROM 0x0003 ±85% BILA gerbang 7 benar-benar menolkan
   header boot LU aktif. Sisa ±15%: tanpa log/kode BootROM MT6833 spesifik.
9. **Sesudah BROM.** DA/auth P661N config 0x5 belum terbukti; Kamakiri2
   syarat sudah BROM, belum terbukti tembus DA-tulis di model ini.
   Jalan pulang tulis ulang header tanpa auth tidak terbukti.

## Uji expdb asimetris (baru 29 Des)
expdb = riwayat banyak boot (sampel sehat 18 rekaman), ditulis LK dari
buffer RAM; fatal handler tidak flush expdb. Boot assert yang tidak
mencapai LK kemungkinan tidak tercatat. Menemukan <ASSERT>/img auth fail
= bukti kuat assert tercapai; tidak menemukan ≠ bukti assert absen.
Watcher PID pasif + readback preloader naik nilainya relatif expdb.

## Sisa abu-abu + penutup termurah
| # | Celah | Penutup |
|---|---|---|
| 1 | GPT region-3 unit punya entri preloader(_a)? LBA-nya header boot LU? | Readback GPT user LU read-only via DA stok (satu sesi dengan misc+expdb) |
| 2 | Assert tercapai di unit? | expdb (asimetris) + watcher PID pasif timing + readback image SSPM/TEE/LK/mcupm banding stok |
| 3 | Build/record MMM preloader unit | Readback preloader_a/b, hash + u32 0x10e8 |
| 4 | Slot aktif + sinkron misc vs bBootLunEn | Readback misc 0x800; bBootLunEn tidak terbaca read-only terbukti |
| 5 | Parkir vs fallback mutlak | Hanya donor identik dikorbankan / log BootROM MT6833 spesifik |
| 6 | DA/auth sesudah BROM | Hanya donor parkir BROM / log model+config sama |
| 7 | WDT timeout runtime | Tidak terbukti dari dump; skenario kabel-PC meminimalkan |

## Vonis
Mekanisme nyata, gerbang awal cenderung lolos, TAPI dua penentu belum
tertutup dan satu gerbang baru (GPT region-3) antre paling depan.
Urutan waras tetap: Phoenix/preloader dulu; readback read-only
GPT+misc+expdb+preloader; force-brom hanya sesudah penentu tertutup
atau keputusan sadar mengorbankan unit.

## ADDENDUM 29 Des 05:02 — GPT asli P661N dibaca, gerbang 7 GUGUR
User dump read-only dari HP sehatnya: gpt_sdc_1m.bin sha256 8d9ef3dc…a603
(CRC header+entri cocok), misc_head_64k.bin sha256 47307d9b…a27.
Hasil parse (hasil-gpt-misc.txt): LBS 4096, 58 entri bernama di GPT user LU
(sdc), TIDAK ADA entri preloader/preloader_a/preloader_b/preloader_raw_a.
misc metadata magic 0x42414342 cocok, byte slot 0x9e vs 0x9f → slot B aktif
(sesuai kondisi HP user). preloader_a/b by-name menunjuk mmcblk0boot0/1
(boot LU), bukan partisi sdc.
Akibat: resolusi nama force-brom gagal di cabang _a → error 0x200000,
tulis 0x800 TIDAK TERJADI di GPT model ini. Fitur warisan desain eMMC
(entri preloader di GPT user) tidak nyambung ke layout UFS A/B P661N.
Sisa syarat: GPT unit Dani diasumsikan layout stok sama (belum dibaca
langsung); tabel runtime hanya dari GPT region-3 (tidak ada entri
hardcoded/sintetis boot LU terbukti di bedah kode).
Vonis baru: pola tombol force-BROM di P661N hampir pasti tidak melakukan
apa-apa — bukan parkir BROM, bukan destruktif. Print "success" pun bisa
false-positive (OR sec_error_code==0).
