# STATUS — 29 Des 2026

## Kondisi unit brick

Itel P55 5G (P661N, MT6833), UBL off, layar hitam, preloader PID 0x2000.
DA stok lolos DAA+sync, config 0x5, DA2 SLA per sesi dari server Transsion.
Phoenix (auth berbayar) sudah dibeli pemilik, hasil belum diketahui.
Jalur hardware (bongkar/test point) ditolak pemilik untuk kasus ini.

## MATI (bukti kode/log — jangan diulang tanpa bukti baru)

- Download key BootROM / combo tombol / cabut baterai: nol bukti PID 0x0003.
- Test point/KCOL0 sebagai jalan gratis: lokasi P661N tak terbit publik,
  kalaupun ketemu config 0x5 tetap menuntut DA signed.
- DA1 22/22 handler + bug parser EMI cmd_init_dram (0x202744): DoS saja.
- DA2 pra-auth: registry tulis hanya sesudah sla_verify, latch 1 gagal/sesi.
  OAEP decoder terdalam (0x483B0) diaudit instruksi-per-instruksi 29 Des:
  bersih, batas output 0xBE terbukti dari dalam decoder, underflow msglen
  tertangkap perbandingan unsigned. Endpoint/control-transfer preloader
  dan low-level USB byte-read DA1 juga tertutup (satu cacat laten FIFO
  bulk DA1 tanpa clamp, mode mati karena flag DMA=1). Laporan gabungan:
  reports/2026-12-29/audit-penutup-oaep-usb.md
- Protokol host preloader: whitelist memori sempit, DA/jump alamat tetap
  terverifikasi, nol perintah partisi/misc/slot.
- Parser preloader (GPT/MMM/part_load/cert2/misc/expdb/boot_para/proinfo):
  input storage, bukan host; sirkular tanpa SLA.
- Restore set stok via DA stok; CVE publik (termasuk CVE-2026-68669 MT6833
  tanpa PoC); kunci SLA bocor; free-auth tool; REA sebagai pembeda;
  chip-off/donor tidak ekonomis.


## TEMUAN BARU 29 Des 2026 pagi (sesudah commit c684851)

### TXWIN — lead hidup nomor satu

Cacat RX bulk USB preloader tanpa clamp terbukti di binary P661N kita
(build 20250106-150845): buffer URB kapasitas 0x400, jalur RX bulk
0x244288 menambah offset berjalan tanpa perbandingan terhadap 0x400;
jendela pre-handshake 2500 ms (bldr_handshake 0x227ee4), paket OUT
sebelum handshake terakumulasi tanpa dikonsumsi. Layout RAM: RX
0x2759ec (data 0x275a08), EP0 0x275e1c, TX 0x27635c. Overflow RX
menimpa pointer data EP0 di +0x424 dan pointer TX di +0x964.
Tulis memori terkendali host pre-auth terbukti secara layout;
kontrol aliran plausibel, belum terbukti. Kandidat mekanisme
CVE-2026-68669 terkuat sejauh ini, belum terbukti sama.
Laporan: reports/2026-12-29/audit-txwin.md dan txwin-layout-ram.md

### BOOT_MISC0 — praktis mati (turun dari hidup bersyarat)

Dua gerbang independen condong/gagal: (a) RST_CON — LK tidak pernah
menulis RST_CON, satu-satunya penulis mtk_set_boot_mode di preloader,
tidak ada pemanggil init boot normal, jadi bit retention kemungkinan
besar belum 1 di unit brick (gerbang-rstcon-lk.md). (b) permanent-
disable — dump BootROM publik 4 SoC MediaTek menunjukkan
check_brom_cmd_disabled() berjalan dulu; record 0xc975e033 membuat
BootROM langsung memuat preloader, flag USBDL tidak pernah dibaca
(gerbang b gagal keyakinan +-90-95%, ekstrapolasi 4 SoC, dump MT6833
persis tidak publik; brutal-bootmisc-permanent-disable.md).
Ramalan: tidak parkir, balik 0x2000. Jangan uji tulis sebelum
capture Phoenix.

### Paket B diff preloader + pembanding pasca-patch

Preloader Samsung SM-A146P build A146PXXSMEZK1 berhasil diambil dari
server resmi Samsung (range download BL saja, bukan unduh utuh):
build string 20261117-103315, 4.194.304 byte, sha256
b53cfdc4f86a93642d89cfd86c20866fe65dd3b3be73f70b5f68e9604cf58031
(binary tidak masuk repo, metadata saja). Diff lawan P661N: 84%
fungsi identik urutan mnemonic, nol bounds check baru — build itu
belum memuat patch ALPS11059162 (diff-preloader-samsung-p661n.md).
Per 29 Des 2026 tidak ada firmware MT6833 pasca-patch tersedia
publik; Oppo A79 5G terlihat patch Des 2026 di perangkat, paket
belum terindeks; Samsung A14 5G berikutnya realistis ~Feb 2027
(pembanding-pasca-patch.md). CVE-2026-68669 tetap tanpa PoC publik.

### Brutal gabungan + Paket A

Mekanisme PL Exploit vendor teridentifikasi kelasnya: exploit DA1
di RAM sesudah DA1 sync, DA2 terpatch diterima, SLA dijawab lokal;
log sukses P661N via preloader tetap nol (brutal-pl-exploit-web.md).
Preloader terpetakan 88,5% instruksi, closure host 325 fungsi bersih
dari OOB write terjangkau host selain TXWIN
(brutal-preloader-takterpetakan.md). Paket A siap lapangan: skrip
verifikasi read-only Windows + instruksi capture Phoenix di
reports/2026-12-29/paket-a/ (test offline 22/22, belum teruji
perangkat). Sintesis: brutal-gabungan-29des.md. Sudut DA1 EMI tidak
tuntas putaran ini; vonis lama (<2% bypass) tidak berubah.

## MATI BERSYARAT

- Force-BROM tombol preloader (0x23cd80): hanya dipanggil assert handler,
  pola Vol Down t=0/1500/3000ms, tulis 0x800 nol ke partisi "preloader".
  GPT HP sehat P661N (58 entri) tidak punya entri preloader/preloader_a/b
  (preloader di boot LU), jadi di layout stok resolusi nama gagal dan
  tulis tidak pernah terjadi. Label MATI BERSYARAT, bukan MATI absolut,
  karena GPT unit brick sendiri belum pernah dibaca langsung; peluang
  hidup sangat rendah (GPT unit brick harus beda dari layout stok, assert
  harus tercapai, pola tombol dan tulis harus berhasil). Jangan eksekusi.

## HIDUP BERSYARAT

1. **Lead BOOT_MISC — PRAKTIS MATI per audit 29 Des pagi (lihat TEMUAN BARU di atas); teks lama di bawah dipertahankan sebagai riwayat:**
   whitelist usbdl rw `0x1001a080` len 4 = BOOT_MISC0/USBDL_FLAG.
   Fungsi preloader 0x2358d4 = mtk_set_boot_mode: lock 0x1001a100=0xAD98,
   RST_CON 0x1001a108|=1, relock, tulis BOOT_MISC0 (magic 0x444C0000).
   Lock hanya melindungi RST_CON, BOOT_MISC0 sendiri tidak dilindungi,
   tapi host tidak bisa menjangkau lock/RST_CON (di luar whitelist) dan
   nilai awal RST_CON belum terukur. Gerbang terbesar: record 0xc975e033
   = GFH_BROM_SEC_CFG m_cmd_mode_permanent_dis; belum ada bukti flag
   USBDL mengalahkannya. Sesudah parkir BROM pun config 0x5 + SLA tetap.
   Nilai kandidat: 0x444CFFFD (kaeru reboot_emergency) vs 0x444CFFFF
   (bit USBDL_BROM) — semantik bit1 belum terbukti. RST_CON tidak bisa
   dibaca lewat usbdl (di luar whitelist), jadi matriks tafsir harus
   memperhitungkan retensi yang tak terukur dari host.
   Laporan: reports/2026-12-29/lead-bootmisc-web.md
2. Retry pindah slot otomatis bila successful bit slot aktif = 0.
3. EMSG replay seunit (terikat HRID[0:8], tanpa expiry, 1 gagal/sesi DA2).
   HRID hampir pasti unik per SoC (efuse); banding dua unit via devctrl
   pra-SLA 0x40013 (HRID16 di struct challenge +0x14), nol kredit.
   Capture Phoenix wajib sebelum sesi: USBPcap+Wireshark, blob devctrl
   0x2000B +-256B + challenge 0x40013.
   Laporan: reports/2026-12-29/lead-hrid-emsg.md
4. Cek garansi Carlcare (IMEI + tanggal beli).
5. Phoenix yang sudah dibeli, lewat preloader, log lengkap + capture.

## TIDAK TERJANGKAU / BELUM TAHU

Kode BootROM tertutup; grup privat teknisi; file unit brick (nol);
assert tercapai atau tidak; nilai awal RST_CON; semantik bit USBDL_BROM;
scatter/firmware stok utuh; dump seccfg/proinfo/boot_para; LK slot A;
vbmeta penuh; emulasi simbolik baru (angr/Unicorn env hilang).

## Langkah berikutnya urut

1. Capture Phoenix unit brick — prioritas lapangan nomor satu,
   hasil belum diketahui. Siapkan capture sebelum Phoenix jalan
   (tidak bisa diulang); instruksi di reports/2026-12-29/paket-a/.
2. Skrip Paket A read-only buat baseline BOOT_MISC0/HRID pembanding.
3. Uji TXWIN terkendali di donor (rancangan di txwin-layout-ram.md),
   sesudah capture, bukan di unit brick/HP satu-satunya.
4. Power-cycle retry slot hanya sesudah capture.
5. Pantau build pasca-patch (Samsung ~Feb 2027, paket Oppo A79).
6. Cek garansi Carlcare.
