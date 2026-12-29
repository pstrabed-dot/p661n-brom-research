# STATUS — 29 Des 2026

## Kondisi unit brick

Itel P55 5G (P661N, MT6833), UBL off, layar hitam, preloader PID 0x2000.
DA stok lolos DAA+sync, config 0x5, DA2 SLA per sesi dari server Transsion.
Phoenix (auth berbayar) sudah dijalankan pemilik, gagal diduga salah step, kredit terpakai; capture/error persis belum diketahui (lihat BRUTAL PUTARAN 5).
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

## BRUTAL PUTARAN 2–4 — 29 Des 2026 (sesudah commit 93a9869)

Sintesis: reports/2026-12-29/brutal2-gabungan-29des.md,
brutal3-gabungan-29des.md, brutal4-gabungan-29des.md. Laporan per
sudut brutal2-*.md, brutal3-*.md, brutal4-*.md di folder yang sama.
Transkrip mentah panel (panel3-raw/, panel4-raw/, JSON DeepSeek)
dikecualikan dari repo; vonis panel + klaim gugur ada di
brutal2-panel.md, brutal2-deepseek.md, brutal4-panel.md.
Pemilik unit brick dianonimkan di semua laporan.

- **DA2-FIFO MATI — koreksi brutal2 oleh brutal3.** Brutal2 menemukan
  recv DA2 mode FIFO tanpa clamp yang hidup bersyarat flag DMA;
  brutal3 membuktikan flag DMA 0x4006C7F0 = 1 pra-SLA (kmain
  memanggil switch(4,0) tanpa syarat sebelum registry pra-auth),
  keyakinan 99% binary ini. Jalur itu tertutup.
- **TXWIN satu-satunya primitif tulis pre-auth yang hidup.**
  Akumulasi 3 paket HS terjelaskan kode (polling, tanpa IRQ), tapi
  3 paket hanya 0x600 sedangkan pointer TX di +0x964: paket 4/5
  bergantung FIFO/DMA hardware + timing, belum uji perangkat.
  Pointer EP0 +0x424 pasti dalam jangkauan. Global
  0x2762c4–0x276324 terpetakan sebagian (flag usb_configured, ring
  TX tty, dua string descriptor CDC ACM); laporan parsial, efek
  tertimpa belum tuntas. Satu sudut brutal4 dihentikan pengaman
  runtime sebelum laporan — tidak ada vonis dari sudut itu.
- **PMIC cmd 0xc7 terpetakan:** power-cycle terkendali hidup
  keyakinan tinggi (retry slot tanpa cabut baterai); auth/storage
  mati. Hipotesis rail UFS (VEMC/VUFS via 0xc7 lalu reset AP)
  bersyarat lemah, donor sacrificial saja; penilaian laporan
  10–25% dinilai panel tepi atas (1–7%).
- **LK bersyarat keterjangkauan:** FASTBOOT bisa dipilih host tanpa
  auth, tapi OBTSAF bukan bukti LK tercapai. Thread fastboot tinggi
  hanya bila lk+sspm+mcupm+logo slot aktif utuh; nol bila
  lk/sspm/mcupm korup/salah cert; rendah bila logo unsigned.
  Bila tercapai: `oem dump` 25 partisi + `set_active` hidup locked,
  flash/erase/boot mati locked.
- **Permukaan baru N1–N6** (LK oem usb2jtag, preloader self-write
  log/devmsg, DA efuse/OTP/RPMB, persistensi RTC/PMIC/DDR-reserve,
  modem CCCI LK, DFD/kedump): bersyarat/mati, nol permukaan host
  pra-auth baru yang hidup. Tabel 43 permukaan brutal2 diperbarui
  brutal3 (A9/A12/A14/A16/B7/B9/C3/C7/C8/D3/D7/D8/E1).
- **Panel konsensus ±1%** peluang unbrick gratis (DeepSeek 1%,
  OpenRouter 1%, Groq 0,4%); web putaran 2–4 nol material baru
  (TXWIN beku 6 Des, CVE-2026-68669 tanpa PoC, bulletin v2.1,
  Oppo A79 paket Des belum terindeks, Samsung tetap EZK1).
- **Capture Phoenix tetap prioritas lapangan nomor satu**, sebelum
  kredit terpakai dan sebelum uji TXWIN/PMIC/LK apa pun.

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
2. Sesudah capture aman: cek LK fastboot tercapai (enumerasi
   fastboot + `getvar product`, bukan OBTSAF); bila ya `oem dump`
   expdb/seccfg/misc + `set_active` bila slot sebelah utuh.
3. Skrip Paket A read-only buat baseline BOOT_MISC0/HRID pembanding.
4. Uji TXWIN terkendali di donor (akumulasi paket 4/5 + pointer
   EP0), sesudah capture, bukan di unit brick/HP satu-satunya.
5. PMIC power-cycle retry slot sesudah capture; rail UFS hanya
   donor sacrificial.
6. Pantau build pasca-patch (Samsung ~Feb 2027, paket Oppo A79),
   log SLA:ON MT6833 Transsion, PoC CVE-2026-68669.
7. Cek garansi Carlcare.

## BRUTAL PUTARAN 5 — cara masuk BROM (29 Des 2026, sesudah e97eaced)

Fokus tunggal: masuk BROM 0x0003 cmd-enabled. Sintesis:
reports/2026-12-29/brutal5-gabungan-29des.md (+ 5 laporan sudut;
panel semua AI belum tuntas, berhenti di ping — pengecualian
eksplisit, konsensus ±1% tetap warisan brutal4).

- **BootROM:** 6 dump saudara baru dibedah (MT6877/6855/6789/6893/
  6895/6771), total 10 SoC nol pengecualian: permanent-disable/
  efuse locked melompati seluruh keputusan UART+USBDL
  (key/flag/auto). Keyakinan ±95% MT6833 (dump persis tidak ada
  publik). Nilai baru: auto-mode stub return 1 + timeout
  40 dtk/lantai 3 dtk terpetakan — bila header preloader hilang,
  parkir tidak butuh download key. Fallback sesudah locked tidak
  ada: load gagal = fatal reset loop WDT, bukan BROM.
- **Efuse:** config 0x5 (SBC+DAA, SLA-BROM mati, reg 0x11c10060)
  BUKAN penentu cmd-disable. Pengunci = GFH8 0xc975e033 (terbukti
  header P661N) atau efuse bit8 (inferensi layout, status unit
  tidak terukur pra-auth). Permanent-disable keputusan build
  vendor: Samsung SM-A146P lokal GFH type8 = 0. LK memuat mesin
  pembakar efuse Disable_BROM_CMD; kejadian di unit belum
  terbukti. Decode bit config terkoreksi (MEMREAD 0x40,
  MEMWRITE 0x80, CMD_C8 0x100); label lama bergeser jangan pakai.
- **Preloader pintu reset:** tidak ada urutan reset+state baru
  yang hidup (±90%). Cmd 0x95 = SWRST terkendali; WDT
  dikonfigurasi preloader sendiri; jebakan urutan BOOT_MISC0
  (RST_CON belum setel saat sesi host, sesudah jump flag
  0x444CFFFC ditolak); koreksi brutal3: decrement retry slot di
  preloader sebelum handshake, LK tidak perlu jalan. Pemicu
  reset rail UFS terbaik di kertas: SWRST whitelist dengan
  EXRST_EN + WDTRSTB_EN di-clear.
- **LK pintu:** LK bukan pintu BROM (tinggi). Semua reset WDT/
  PMIC, nol penulis BOOT_MISC0/RST_CON di LK, state host-locked
  dikonsumsi LK/recovery. Berguna bersyarat LK tercapai:
  reboot-bootloader persistensi, set_active, recovery/fastbootd
  bila AVB lolos.
- **Web:** nol log BROM 0x0003 MT6833 Transsion sukses publik;
  log terdekat kegagalan (Tecno KI8 timeout, Infinix X6711
  crash-preloader gagal). Vendor baru Desember (MDMFixTool,
  T-Tool Pro, Octoplus, Griffin) klaim preloader mode tanpa log,
  bukan BROM. Kamakiri2 sesudah BROM tidak dihalangi config
  preloader 0x5 secara mekanisme; pintu masuknya tidak
  menyeberang, test point tidak publik.
- **Lapangan tersusul:** Phoenix unit brick sudah dijalankan,
  gagal diduga salah step, kredit terpakai; capture ada/tidak,
  error persis, keadaan HP sesudahnya belum diketahui. Langkah
  berikutnya: bukti error + capture dulu, jangan jalankan
  Phoenix lagi sebelum error terbaca; lalu cek LK, PMIC retry
  hanya bila successful=0 terbukti, uji donor TXWIN.

## BRUTAL PUTARAN 6 — TXWIN/LK/rail UFS/pantau patch/panel (29 Des 2026, sesudah e25c3b0)

Fokus nomor 2,3,5,6 + panel putaran 5 yang belum tuntas. Sintesis:
reports/2026-12-29/brutal6-gabungan-29des.md. Tidak ada cara
unbrick free baru yang bertahan; ledger tidak berubah arah.
Transkrip mentah panel6-raw dikecualikan dari repo; rail UFS
tanpa file laporan sudut, vonisnya diringkas di sintesis gabungan.

- **LK tercapai — tuntas, siap lapangan** (brutal6-lk.md):
  checklist syarat host/preloader/rantai slot/init LK; tanda sah
  enumerasi fastboot LK + getvar product=p661n_h334 +
  is-userspace=no (OBTSAF/PID 0x2000/logo = palsu); tunggu
  enumerasi ±60 dtk, observasi 2–3 menit. Urutan read-only:
  bukti Phoenix dulu, script host armed sebelum boot, SATU boot
  terencana (tiap boot bisa decrement retry slot), getvar,
  oem lks, dump raw; command terlarang terdaftar eksplisit.
  Koreksi dump: raw chunk tanpa header, fastboot.exe biasa
  gagal, wajib klien raw; misc + GPT tidak ada di allowlist dump
  (koreksi sintesis lama); set_active argumen _a/_b, terakhir
  sesudah dump ter-hash + bukti slot sebelah sehat. Prioritas
  dump expdb → dump_pllk_log → seccfg → frp → lk → preloader →
  vbmeta* → sisanya.
- **Pantau patch — nol perubahan** (brutal6-pantau-patch.md,
  cek live 29 Des ±10.42–10.45 WIB): Oppo A79 15.0.0.21xx belum
  terindeks (CPH2557 = F25 Pro MT6877, bukan A79); Samsung A14
  P/U/U1 tetap EZK1 patch Nov 2026; bulletin MediaTek Des 2026
  tetap v2.1, CVE-2026-68669 tanpa PoC (klaim PoC agregator
  dibuka dan gugur); TXWIN beku, nol log pid_0003 Transsion
  MT6833. Tidak ada bahan pasca-patch, tidak ada unduhan.
- **Rail UFS PMIC — penilaian naik, tetap donor-only** (tanpa
  file laporan; ringkasan di sintesis gabungan): VUFS12 1,2 V
  terbukti di sub-PMIC I2C kelas MT6360, bukan MT6359, tidak
  terjangkau cmd 0xc7; pertanyaan VCCQ tertutup; rail penentu
  VEMC, VUFS 1,8 V pendukung. pmic_init_setting tidak menulis
  EN rail mana pun. Persistensi: reset biasa 20–35% bertahan;
  gerbang reset ke PMIC ditutup host 55–70%; gabungan sampai
  BROM cmd-enabled 8–18%, efuse bit8 pengali terbesar tak
  terukur. Layak donor sacrificial saja, tidak layak unit brick
  (jalur preloader 0x2000 aset terakhir, risiko korupsi FTL).
- **TXWIN — BELUM TUNTAS** (brutal6-txwin.md kerangka saja,
  investigator terinterupsi): identifikasi final global EP0..TX,
  konsumen pointer, rantai endgame, rancangan uji donor tidak
  dihasilkan putaran ini. Vonis lama berdiri: primitif tulis
  pre-auth hidup, EP0 +0x424 terjangkau, TX +0x964 butuh paket
  4/5 hardware.
- **Panel — BELUM TUNTAS** (brutal6-panel.md parsial): ping
  semua hidup; putaran 1 mentah Gemini/Groq/OpenRouter-cadangan
  menjawab, DeepSeek putaran 1 kosong/503; debat silang +
  verifikasi klaim tidak jalan, usul mentah tidak disintesis
  sebagai vonis. Konsensus ±1% tetap warisan brutal4.
  Transkrip mentah panel6-raw dikecualikan dari repo.
- **Lapangan:** bukti Phoenix gagal (error persis + capture
  ada/tidak + keadaan HP) tetap langkah pertama; jangan
  jalankan Phoenix lagi sebelum terbaca. Lalu satu boot
  terencana cek LK sesuai brutal6-lk.md §3.

## DEBAT SEMUA AI — 3 PUTARAN SALING SERANG (29 Des 2026)
- Peserta: DeepSeek V4.1 Flash (20.510 token tercatat; R1 gagal
  503/429, masuk R2), Gemini, Groq GPT-OSS + Qwen, OpenRouter
  Nemotron cadangan. R1 usul, R2 serang terlemah, R3 revisi.
- **Tidak ada usul unbrick gratis baru yang bertahan.**
  Probabilitas akhir: DeepSeek 1% (0-3), Gemini 0,5% (0-1),
  GPT-OSS ≤3% (0-3), Qwen 4% (1-5), OpenRouter 2% (0-5).
  Median ±1-2%, konsisten konsensus lama ±1%.
- Klaim gugur: GPT-OSS total (4 repo karangan, angka 12/11/9
  unit tanpa log, efuse ditulis 0, 46%); Gemini I2C 0xC4/
  WRITE32 SRAM/UART EP0; Qwen interrupt-DMA (polling murni);
  OpenRouter JTAG/DA2 DMA write/UART-ROM. DeepSeek bersih,
  satu cacat atribusi dicatat.
- Sisa nyata tetap ledger lama: TXWIN primitif hidup, cek LK
  fastboot read-only langkah lapangan termurah, capture
  Phoenix belum diketahui, rail UFS donor-only.
- Laporan: reports/2026-12-29/debat-panel-29des.md.
  Transkrip mentah panel-debat-raw dikecualikan dari repo.

## BRUTAL PUTARAN 7–8 — EP0/DA1 wrap/platform (29 Des 2026, sesudah d559e33)

Laporan: reports/2026-12-29/brutal7-{txwin,sisa-binary,lateral,web,
platform,panel,agent-team}.md dan brutal8-{da1-wrap,
platform-lateral}.md. Transkrip mentah panel/agent dikecualikan
dari repo. Pemilik unit brick dianonimkan di semua laporan.
Repo: 7 laporan brutal7 + 2 laporan brutal8 tertunda sesudah
head d559e33; seksi ini dan 9 laporan itu masuk pada commit
berikutnya.

- **Primitif EP0 — kualitas TXWIN naik, rantai belum jadi**
  (brutal7-txwin.md tahap 1 peta EP0..TX final;
  brutal7-agent-team.md konsumen EP0 terverifikasi kode):
  sesudah 3 paket HS menimpa pointer EP0 (+0x424), tiap SETUP
  pra-handshake memberi tulis 8 byte isi SETUP host ke alamat
  pilihan host [EP0+0x10] (0x24468a→0x244288), tanpa TX/paket 5,
  tanpa SET_CONFIGURATION, offset direset tiap SETUP. Class OUT
  ≤64 byte ke ptr+8 juga hidup kode, syarat state belum penuh.
  Keyakinan kode tinggi; eksekusi hardware, rantai ke kontrol
  aliran/storage/verifikasi boot, dan SLA bypass BELUM terbukti.
  Donor ambang terkecil saja, jangan unit brick.
- **Sisa binary/lateral brutal7 — nol primitif/jalur baru lain**
  (brutal7-sisa-binary.md, brutal7-lateral.md): depth≥4
  preloader/DA1/DA2 terenumerasi, primitif kedua terbukti tidak
  ada selain kandidat DA1 boot_to wrap; dispatcher preloader
  tepat 24 perintah, 0xd2 alias persis 0xa1, 0xd6/0xe2/0xe3
  tidak ada di preloader ini. Variabel donor baru: full-speed
  vs high-speed dan tahan sesi/PMIC baca (diagnosis).
- **DA1 boot_to wrap brutal8 — gerbang dipetakan persis**
  (brutal8-da1-wrap.md): MMU DA1, bila aktif sesudah ram_test
  pertama, memetakan seluruh 0–4 GiB RW sehingga gap VA bukan
  penghalang cache-clean; kontrol aliran secara urutan kode
  mendahului SHA karena cache-clean 0x2003a8 tertimpa pada byte
  stream 0xC02003A8 dan dipanggil chunk berikutnya. Penentu
  tersisa hanya donor: decode DRAM ≥3 GiB, DMA di
  BootROM/gap 0x0–0x200000, I-cache stale, WDT/sesi ±3 GiB.
  Penilaian investigator brutal8 sampai kontrol aliran
  ±10–20% (naik dari 5–15% awal brutal7; panel brutal7 yang
  kredibel sebelumnya menilai kontrol DA1 0,8–1% — selisih ini
  belum diputuskan panel brutal8). Primitif kedua depth≥4:
  tidak ada yang terbukti; temuan storage-strlen 0x20418A
  taint storage, bukan host. Jangan stream ke unit brick.
- **Web/platform brutal7+8 — nol material baru**
  (brutal7-web.md, brutal7-platform.md,
  brutal8-platform-lateral.md, cek live terakhir 29 Des
  ±16.13–16.35 WIB): nol log BROM 0x0003 MT6833 Transsion,
  nol PoC/patch-diff CVE-2026-68669, TXWIN beku, bulletin
  MediaTek Des 2026 tetap v2.1, Oppo A79 dan Samsung A14 tetap
  pra-patch-Des, klaim vendor baru tanpa log P661N gugur
  sebagai bukti. Lateral brutal8: recovery sideload OTA
  exact-source dan rotasi generasi signer DA sebagai oracle
  diagnosis (analog MT6789) — bersyarat/mati sebagai unbrick.
- **Panel — brutal7 tuntas, brutal8 belum konsensus**
  (brutal7-panel.md): tidak ada jalur baru; angka kredibel R3
  DA1 kontrol 0,8–1%, TXWIN kontrol 0,6–1,2%, union unbrick
  dua jalur 0,3–0,8%, total gratis tetap ±1% (0,5–2%).
  Panel brutal8 baru putaran R1, belum ada konsensus
  R2/R3, usul R1 tidak disintesis sebagai vonis.
- **Lapangan tidak berubah:** bukti Phoenix gagal (error
  persis + capture ada/tidak + keadaan HP) tetap langkah
  pertama; lalu satu boot terencana cek LK/recovery
  (catat build layar recovery bila muncul); uji TXWIN/DA1
  hanya donor sesudahnya. Probabilitas unbrick gratis
  keseluruhan tidak digeser hanya dari offline putaran ini.
