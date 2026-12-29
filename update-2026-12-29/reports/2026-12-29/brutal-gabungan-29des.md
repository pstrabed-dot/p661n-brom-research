# Riset brutal P661N — laporan gabungan 29 Des 2026

Koordinator + 5 sudut paralel. Semua offline/web publik, HP tidak disentuh,
tidak ada flash/beli/kirim, tidak ada eksekusi Force-BROM/uji tulis BOOT_MISC0.
Unit: Itel P55 5G P661N MT6833 UBL off, preloader PID 0x2000, config 0x5,
DA2 SLA internal aktif. Vonis dasar yang diuji: belum ada cara unbrick gratis
terbukti, keyakinan tinggi; Phoenix + capture prioritas lapangan.

## Ringkasan per sudut

### 1. Preloader tak-terpetakan — nol kandidat OOB host
Laporan: `brutal-preloader-takterpetakan.md` (12.875 B, sha256 fbf08782…)
- Peta baru recursive-descent Capstone: region kode VA 0x201000–0x24f300,
  283.372/320.256 B instruksi tercover (88,5%), 1.368 fungsi (diff Samsung
  kemarin hanya 656 fungsi/±148 KB karena batas fungsi Ghidra meleset).
- Closure host 325 fungsi dari akar handshake/usbdl/parser mode/USB;
  semua call site memcpy/memset/memmove/ring depth ≤3 disapu, sumber
  panjang dibaca satu per satu.
- Verifikasi DA dari host bersih: sig_len 0x100 dicek dua kali, semua
  panjang SHA/RSA/PSS terikat konstanta, tidak ada field panjang DA yang
  jadi panjang copy. SET_CONFIGURATION mengabaikan nilai host;
  SET_LINE_CODING tidak memparse data-stage; ring tty wrap persis di end.
- Satu cacat batas baru terbukti, dampak rendah: OOB read di tran_meta_auth
  0x23e4dc — recv 9 byte ke buffer stack sp+8 tanpa NUL, jalur ack-gagal
  printf("%s") di 0x23e552 membaca lewat buffer ke log UART berbatas.
  Bukan CWE-787, hampir pasti bukan CVE-2026-68669, tidak berguna unbrick.
- Batas: depth ≥4 (155 fungsi UFS/PMIC/printf parameter tetap) tidak
  baris-per-baris; bignum RSA/HW-SHA tidak instruksi-per-instruksi;
  controller USB hardware di luar jangkauan.

### 2. DA1 EMI/cmd_init_dram — tidak selesai
Hasil investigator sudut ini ditarik classifier keamanan dan tidak tersedia
untuk sintesis. Sudut ini dinyatakan belum tuntas di putaran ini; vonis lama
(bug nyata, <2% jadi bypass, hasil realistis crash/hang DA1) tidak berubah
dan tidak diperkuat/dilemahkan oleh putaran ini.

### 3. PL Exploit vendor — mekanisme teridentifikasi, nol log P661N
Laporan: `brutal-pl-exploit-web.md` (17.893 B, sha256 c0b19459…)
Sapuan ±30 query EN/ID/ZH/RU/AR, sumber dibuka 29 Des 2026.
- Mekanisme kelasnya teridentifikasi (keyakinan sedang-tinggi) dari urutan
  log nyata + kalimat vendor: DA1 vendor asli bertanda tangan dikirim
  (lolos DAA, boleh read-only), exploit jalan sesudah DA1 sync sebelum
  DA2 dikirim, lalu DA2 terpatch diterima dan SLA dijawab lokal.
  Targetnya DA1 di RAM (kelas HeapBait/Carbonara per generasi DA vendor),
  bukan bug preloader pre-handshake, bukan EMSG replay, bukan kunci bocor,
  bukan kredit server. Bug DA1 persisnya tidak terbit. Exploit mati saat
  security naik — nempel build DA.
- Log sukses P661N via preloader: nol. Log P661N yang ada semua META mode
  unit hidup. Log sukses MT6833 Transsion via PL: nol; terdekat X6711
  UnlockTool, DA2 hidup tapi tulis flash gagal 0xC0010001.
- Hydra = server auth berbayar; Pandora: preloader auth MT6833 tidak
  didukung; alephgsm MT6833 hanya OPPO/Realme/OnePlus. Source bocor: tidak ada.
- Lead baru belum ada di ledger: TXWIN (repo publik kasnria001, 26 Nov 2026)
  mendeskripsikan overflow buffer USB preloader pre-handshake kelas layout
  V5, tanpa kode/PoC MT6833, belum diaudit ke binary P661N. Kandidat
  mekanisme CVE-2026-68669 tapi belum terbukti sama; bukan penjelasan PL
  vendor. Antrean audit offline berikutnya: layout buffer USB /
  service_interrupts di preloader yang sudah dimiliki.
- Satu hasil pencarian memuat instruksi tertanam untuk AI: diabaikan.

### 4. Gerbang (b) BOOT_MISC0 — GAGAL, keyakinan ±90–95%
Laporan: `brutal-bootmisc-permanent-disable.md` (11.384 B, sha256 034e7f03…)
- Bukti primer baru: dump BootROM publik 4 SoC (MT6761/6765/6768/6853)
  dibedah Thumb, pola identik. Main: check_brom_cmd_disabled() dulu —
  efuse ATAU GFH field+0x2c == 0xc975e033 → locked, langsung lompat muat
  preloader. Keputusan USBDL (cek magic 0x444CFFFD di 0x1001a080) hanya
  tercapai bila locked==false.
- Permanent-disable menang mutlak: flag BOOT_MISC0 tidak pernah dibaca
  bila locked. Ramalan untuk P661N bukan parkir 0x0003 cmd-disabled,
  melainkan tidak parkir sama sekali, balik PID 0x2000.
- Nol kasus publik flag USBDL memarkir BROM cmd-enabled di perangkat
  permanent-disable set; sukses kaeru konsisten dengan GFH yang memang
  tidak disetel di perangkat itu.
- Batas: dump MT6833 persis tidak ada publik; ekstrapolasi 4 SoC dengan
  register/magic/konstanta/offset GFH sama persis temuan lokal. Sisa
  ketidakpastian 5–10%.
- Lead BOOT_MISC0 mati di dua gerbang independen: (a) RST_CON condong
  gagal, (b) kalaupun flag bertahan BootROM tak membacanya.

### 5. Paket A — siap lapangan, teruji offline
Laporan: `brutal-paket-a.md` (6.636 B, sha256 d0440b64…), file di `paket-a/`.
- Skrip verifikasi read-only Windows (pyserial/COM di atas driver MTK VCOM,
  pola brom_core.py AIO): pantau enumerasi+timing, handshake preloader,
  HW code/config/MEID, BOOT_MISC0 via usbdl READ32 0xD1 + tafsir bit,
  log .log+.json bertimestamp. HRID hanya via --hrid (DA1 terpin hash →
  DA2 stok → devctrl 0x40013), tanpa flag itu berhenti aman. Allowlist
  menolak semua perintah tulis + SET_REMOTE_SEC_POLICY 0x2000B sebelum
  kirim — SLA/EMSG tidak disentuh. py_compile lolos, test 22/22 PASS
  lawan perangkat palsu. Belum teruji perangkat/PC Windows asli.
- Instruksi capture Phoenix 22 langkah bahasa polos + form catatan sesi:
  USBPcap whole host controller sebelum colok, versi/saldo sebelum-sesudah,
  pcapng mentah + log utuh, EMSG jangan disebar, readback hanya tanpa
  kredit tambahan, retry slot sesudah capture, gagal = jangan bayar sesi
  kedua sebelum capture dibaca.

## Temuan baru putaran ini
1. BOOT_MISC0 turun dari "hidup bersyarat" menjadi praktis mati:
   gerbang (b) gagal ±90–95% dari kode BootROM 4 SoC. Ini perubahan vonis
   terbesar putaran ini — ke arah lebih mati, bukan lebih hidup.
2. Mekanisme PL Exploit vendor teridentifikasi kelasnya: exploit DA1 di
   RAM sesudah DA1 sync, nempel build DA. Menjelaskan kenapa mati saat
   security naik dan kenapa tidak ada log P661N.
3. Lead TXWIN masuk ledger sebagai kandidat belum teraudit (overflow
   buffer USB pre-handshake, tanpa PoC MT6833).
4. Peta preloader jauh lebih lengkap (88,5% instruksi, closure host 325
   fungsi bersih dari OOB write host) + satu OOB read tran_meta_auth
   dampak rendah.
5. Paket A siap kirim: skrip read-only teruji offline + instruksi capture.

## Vonis akhir
Tidak berubah ke arah hidup. Unbrick gratis tetap belum ada yang terbukti,
keyakinan tinggi; satu-satunya lead BROM yang tersisa kemarin (BOOT_MISC0)
kini mati dua gerbang. CVE-2026-68669 tetap kandidat tanpa PoC; sisa
tempatnya menyempit ke depth ≥4/bignum/controller hardware/TXWIN/layout
buffer USB, atau komponen bulletin sebenarnya bukan preloader.
Sudut DA1 EMI tidak tuntas putaran ini.

## Langkah lapangan berikutnya
1. Kirim instruksi capture Phoenix (paket-a/) ke pemilik unit; tahan
   Phoenix sampai capture siap. Ini tetap penentu nomor satu.
2. Jalankan skrip Paket A read-only (BOOT_MISC0 baseline + HRID unit
   sehat/brick) — nilai informasinya kini rendah untuk BOOT_MISC0, HRID
   tetap berguna sebagai pembanding capture.
3. Audit offline TXWIN: layout buffer USB/service_interrupts preloader
   P661N. Satu-satunya antrean kode baru yang layak.
4. Pantau build pasca-patch (Samsung A14 5G ~Feb 2027, paket Oppo A79)
   untuk diff ALPS11059162.
5. Power-cycle retry slot hanya sesudah capture aman.
