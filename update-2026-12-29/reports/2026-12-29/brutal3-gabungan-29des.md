# Brutal Mode Putaran 3 — Sintesis Gabungan (29 Des 2026)

Delapan sudut: flag DA2-FIFO, global TXWIN, PMIC 0xc7, parser LK,
depth≥4/bignum/heap, parser sisa+race IRQ, web putaran 3, panel debat
semua AI (DeepSeek 3 putaran, Gemini, Groq GPT-OSS+Qwen, OpenRouter
pengganti Nemotron-3.5-Lightning). Klaim panel diverifikasi investigator
ke binary; yang gugur dicatat.

## Perubahan vonis terbesar

1. **DA2-FIFO MATI — koreksi brutal2 C3.** Flag DMA 0x4006C7F0 = 1
   pra-SLA, keyakinan 99% binary ini. BSS 0x40066F60–0x400769C0
   di-nol-kan crt0 DA2 sendiri, tapi kmain 0xC46 memanggil tanpa syarat
   0x11624 switch(4,0) → setter 0x41428 → flag=1, sebelum registry
   pra-auth dan SYNC. Pemanggil ops-struct ini terlewat brutal2.
   Handler switch lain hanya pasca-SLA dan tak mengosongkan flag.
   Heap DA2 basis 0x400769C0; flag/latch/registry di bawah basis heap.
   C3: H/BT → TT mati. Primitif tulis pre-auth hidup tersisa hanya
   A5 TXWIN. Sumber: brutal3-da2fifo-flag.md.
   Catatan panel: framing DeepSeek "FIFO bila flag≠1" benar secara
   kode, tapi nilai flag runtime kini terputuskan 1 oleh investigator;
   lebar counter remaining jadi moot untuk jalur ini.

2. **PMIC 0xc7 terpetakan (A9 BT → TT).** Chip MT6359 via PMIF/PWRAP,
   bukan MT6358; MT6360 charger + MT6315 tidak terjangkau cmd ini.
   Power-cycle terkendali HIDUP keyakinan tinggi (0xa08 RG_PWRHOLD,
   RMW 0xc6+0xc7) — retry slot tanpa cabut baterai, tidak mengubah
   misc/slot. Boot-reason BERSYARAT sedang (flag 2sec-reboot 0xd9a,
   RTC BBPU/SPAR, long-press/WDT 0x14a–0x14e, unlock 0xa3a=0x4729).
   Auth/storage MATI tinggi: tak ada reg PMIC di rantai
   SLA/seccfg/BOOT_MISC0/USBDL. Hipotesis turunan belum tertutup:
   matikan rail UFS lalu reset AP → fallback BROM? keyakinan
   rendah–sedang, donor saja sesudah capture. Sumber:
   brutal3-pmic-0xc7.md.

3. **Parser LK (E1 BT → TT bersyarat keterjangkauan).** Host bisa
   pilih FASTBOOT mode 99 di preloader tanpa auth terlihat; penghalang
   = LK harus jalan sampai thread fastboot di unit brick (belum
   terukur). 31 command terpetakan. Mati locked: flash/erase/boot/
   ultraflash/tran_unlock/signature. Hidup locked bila LK tercapai:
   `oem dump <part>` baca raw 25 partisi termasuk seccfg/frp/expdb/
   preloader/lk/boot (diagnosis paling bernilai), download: buffer
   128MiB tanpa eksekusi, set_active: ganti slot locked,
   oem tran_skip_confirm_key (tetap gerbang frp+auth). Cacat sparse
   bounds terbukti tapi hanya sesudah unlock. Sumber:
   brutal3-parser-lk.md.

4. **Depth≥4/bignum/heap naik kelas.** A14 RSA preloader MATI tinggi
   (HW crypto engine MMIO 0x10210000, sig persis 0x100, operand
   tetap). C7 RSA DA2 MATI tinggi batas luar. B9 heap DA1 MATI bypass
   (DoS sesi saja), C8 heap DA2 MATI mandiri (penguat C3 kini moot),
   B7 taint DRAM DA1 MATI store-beralamat (sisa DoS/OOB-read parser),
   A12 depth≥4 MATI kelas sampling keyakinan sedang (indirect call
   tak ikut, dinyatakan). Sumber: brutal3-depth-bignum-heap.md.

5. **Parser sisa + race IRQ tertutup.** D3 UTF-16 GPT TT bersih,
   D7 para/PICACHU TT sirkular nilai nol, D8 EMI TT sirkular,
   sisa cert/GFH non-storage habis. Race IRQ terputuskan kode:
   tidak ada IRQ, polling murni, IntrTxE/RxE/USBE dimatikan eksplisit;
   akumulasi TXWIN deterministik 3 paket HS tanpa konsumen (offset
   1536, menimpa pointer EP0 +0x424) — penjelasan kode klaim
   "3 paket" TXWIN. A16 tertutup; penentu A5 sisa A15 hardware +
   timing host. WDT timeout warisan BROM, tak terputuskan offline.
   Sumber: brutal3-parser-race.md.

6. **Web putaran 3: nol material baru.** TXWIN beku 6 Des, CVE-2026-
   68669 tetap tanpa PoC, bulletin v2.1 wlan saja, Oppo A79 paket Des
   belum terindeks, Samsung tetap EZK1, BootROM MT6833 nol di katalog
   48 image. Pola baru bukan material: gelombang vendor "2026
   preloader exploit" MT6833 khusus Oppo/Realme (SLA:OFF di log
   terbuka, beda mekanisme P661N SLA hidup). Sumber: brutal3-web.md.

7. **Panel:** DeepSeek 97.608 token tercatat (+ping ≈103.686 dari
   100M); Gemini r1 jalan r2 menolak; Groq dua model jalan; OpenRouter
   utama mati 404/429, pengganti Nemotron-3.5-Lightning jalan.
   Konsensus silang: unbrick sub-1%, angka 5–15% dan PMIC force-BROM
   ditolak panel lain. Karangan terdeteksi: Gemini (PMIC force-BROM,
   MT6358), GPT-OSS (reg BROM 0xc7, BOOT_SEL), Qwen (boot jumper PMIC),
   Nemotron (OTP via USB, DA2 jendela 2500ms). DeepSeek bersih dari
   karangan tool/CVE; endgame-nya (storage langsung, verified boot
   membantu restore stock signed) konsisten ledger. Transkrip mentah:
   panel3-raw/.

## Tabel 43 permukaan — status diperbarui (yang berubah)

- A5 TXWIN: H, tetap lead nomor satu; akumulasi 3 paket kini
  terjelaskan kode, penentu sisa hardware DMA/FIFO + timing host.
- A9 PMIC 0xc6/0xc7: BT → TT; power-cycle hidup, auth/storage mati.
- A12 depth≥4: TI → TT kelas sampling (sedang). A14: TI → TT mati.
- A16 race IRQ: BT → TT tertutup (polling, tanpa IRQ).
- B7 taint DRAM: BT → TT mati store-beralamat. B9 heap DA1: BT → TT.
- C3 DA2-FIFO: H/BT → TT MATI (flag=1 pra-SLA). C7: TI → TT mati.
  C8 heap DA2: BT → TT mati mandiri.
- D3/D7/D8: BT → TT (bersih/sirkular). D10 coprocessor: tetap BT
  sebagian, input storage.
- E1 parser LK: BT → TT bersyarat LK tercapai; oem dump/set_active
  hidup locked bila tercapai.
- Sisanya tidak berubah dari brutal2-cakupan.md.

## Pengecualian 99% eksplisit

- Sudut global TXWIN 0x2762c4–0x276324: laporan investigator tidak
  tersimpan putaran ini (dihentikan pengaman runtime); identifikasi
  per-global belum dihasilkan, konsumen EP0/TX dari laporan TXWIN
  sebelumnya tetap acuan.
- Laporan panel brutal3-panel.md tidak tersimpan; transkrip mentah
  panel3-raw/ + ringkasan sintesis ini penggantinya.
- Build unit brick belum diverifikasi; data unit brick nol;
  keterjangkauan LK fastboot di unit brick belum terukur.
- Hardware: DMA/FIFO EP OUT, RxCount multi-paket, WDT BROM,
  persistensi rail PMIC, fallback BROM MT6833 — tak terputuskan
  offline. BootROM MT6833 tanpa dump publik.
- D10 parser coprocessor, kriptografi auth unlock LK 0x5ac1c,
  nilai runtime sec_usbdl/PayJoy — belum tuntas.

## Vonis akhir

Tidak berubah arah, diperkuat: unbrick gratis belum terbukti,
keyakinan tinggi. Dua primitif brutal2 menyusut jadi satu: TXWIN.
Nilai baru putaran ini bukan primitif, tapi alat diagnosis/retry
bersyarat: PMIC power-cycle terkendali + LK oem dump/set_active
bila fastboot tercapai.

## Langkah lapangan berikutnya

1. Capture Phoenix unit brick dulu — tetap nomor satu, jangan
   dikorbankan uji TXWIN/PMIC/LK.
2. Sesudah capture aman, urut nilai: cek LK fastboot tercapai atau
   tidak (oem dump expdb/seccfg/misc bila ya), PMIC power-cycle
   untuk slot retry, uji donor TXWIN kriteria tinggalkan eksplisit.
3. Pantau gelombang PL-exploit vendor menyeberang ke Transsion
   MT6833 log SLA:ON, paket Oppo A79 15.0.0.21xx, Samsung ~Feb 2027.
