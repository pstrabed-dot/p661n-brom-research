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
  Transkrip mentah panel dikecualikan dari repo.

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

## BRUTAL PUTARAN 9 — stack/DA1-sisa/LK-oracle/lateral2/panel (29 Des 2026, sesudah 399503f)

Laporan: reports/2026-12-29/brutal9-{lk-recovery-oracle,stack-peta,
da1-sisa,lateral2,panel}.md. Transkrip mentah panel dikecualikan
dari repo. Pemilik unit brick dianonimkan di semua laporan.

- **Stack preloader terpetakan, frame deterministik**
  (brutal9-stack-peta.md): stack 0x200000-0x200C00 (3 KiB) di
  bawah image 0x201000, SP awal 0x200BFC, canary pasif
  0xDEADBEEF di 0x200000 — bukan di BSS 0x27xxxx. Overflow
  linear RX naik menjauhi stack, tidak ada return address di
  jalur linear itu. Rantai frame konsumen USB pra-handshake
  tetap (polling, bukan ISR, IRQ/FIQ dimask): handler USB
  0x2445C8 masuk SP=0x200A9C, slot LR handler 0x200A98;
  kedalaman-5 (RX/EP0 copy 0x244288 dkk) SP masuk 0x200A54,
  slot LR 0x200A50. Global paket-6+ sesudah TX terpetakan
  konsumennya; satu-satunya tanpa konsumen ditemukan flag
  0x276840 (hanya di-nol-kan init). Kontrol via stack, kalau
  ada, harus lewat konsumen pointer tertimpa (EP0), belum
  terbukti hardware.
- **DA1 wrap — kontrol bersih turun ke 5-10%**
  (brutal9-da1-sisa.md): jalur fetch cache-clean hasil timpa
  (brutal8) sekarang tidak mungkin — I-cache hampir pasti
  resident untuk seluruh loop recv, kode lama terus jalan
  sementara DMA menimpa memori. Loop justru bisa bertahan
  melewati timpa kode; titik kontrol masuk akal pindah ke
  data: saved return address di stack saat recv selesai,
  sebelum chunk flag/ctx. Tetap bersyarat rantai panjang
  (DMA lolos DRAM >=3GiB + BootROM/gap + chunk penyeberang
  0xFFFFFFFF, WDT tidak memotong stream +-3GiB tanpa pet,
  isi frame/flag tertimpa tidak menderail loop); SHA bukan
  fixed-point murni (inti SHA HW membaca alamat 64-bit).
  Penilaian kontrol bersih +-5-10%, turun dari 10-20%
  brutal8. Donor-only, jangan stream ke unit brick.
- **LK/recovery/oracle — vonis urutan lapangan**
  (brutal9-lk-recovery-oracle.md): LK fastboot cek pertama
  dan termurah informasinya, tanda sahnya protokol, bukan
  enumerasi/logo. Recovery sideload OTA exact-source hidup
  bersyarat berlapis sebagai jalur tulis sah (mekanisme
  terbukti dari binary recovery acuan: cek source-build/
  pre-build/SPL/otacerts), mati sebagai rencana sampai
  recovery tercapai + paket resmi lolos cek ada di tangan +
  keputusan tulis terpisah sesudah dump LK. META 0x2007
  mati sebagai tuas, hidup sebagai tanda LK+kernel hidup.
  Oracle bundle read-only hidup sebagai diagnosis kelas
  silikon/efuse/boot-reason, nilai rendah, tidak gratis:
  eksklusif per boot lawan cek LK (byte pertama 0xa0 vs
  string FASTBOOT), DA-signer membakar satu boot per
  kandidat dengan assert hang bila gagal. Urutan: bukti
  Phoenix, satu boot LK terencana, dump, nilai offline;
  oracle cadangan. Tidak ada yang membuka BROM/SLA/tulis
  bebas; probabilitas tidak digeser dari laporan ini.
- **Lateral gelombang dua — nol jalur baru**
  (brutal9-lateral2.md): sembilan sudut diuji (KPOC/
  off-mode-charge, tabel token AT/META/FACTORY lengkap
  tanpa token ATE tersembunyi, kombinasi tombol hanya
  3keys + recovery/factory key, USB PL hanya CDC ACM
  0e8d:2000 dengan kandidat PID fastboot LK 0e8d:201c di
  wilayah DT belum terbukti descriptor, oracle signer DA,
  OTA exact-source nol paket P661N terindeks, kombinasi
  oracle+LK+recovery eksklusif per boot, vendor MT6833
  longgar tidak bisa dipinjam host, kesalahan scatter/DA
  publik sebagai oracle diagnosis). Hasil tiga penajaman
  diagnosis + enam vonis mati/bersyarat lama berbukti
  lebih keras. Probabilitas unbrick gratis tidak digeser.
- **Panel R2+R3 (lanjutan panel8) — konsensus menyempit**
  (brutal9-panel.md): dua rantai hidup (A: EP0 3 paket ke
  slot LR; B: DA1 wrap), empat mati diakui panel
  (hash-overwrite/fixed-point, function-pointer/auth/
  storage simbol karangan, tty/desc-ptr sebagai kontrol,
  BSS persisten multi-sesi). Angka peserta valid kontrol
  +-1-12% / unbrick +-0,1-1,3%; penilaian koordinator
  kontrol union 6-17%, unbrick gratis 0,6-3% (penilaian,
  bukan ukur; P(storage|kontrol) 0,10-0,20 belum ada bukti
  rutin tulis callable). Token DeepSeek tercatat total
  panel8+9: 72.012. Catatan metode: anonimitas ringkasan
  membuat 4/5 peserta salah mengaku usul terkuat di R2;
  Gemini menolak R3, Qwen R3 kosong 2x — angka mereka
  tanpa final sah. Penentu termurah berikutnya: audit
  offline SP/call-chain + WDT, lalu uji donor saja.

## BRUTAL PUTARAN 10 — storage-verify/recovery/platform/panel/DA2-praauth (29 Des 2026, sesudah 399503f)

Laporan: reports/2026-12-29/brutal10-{storage-verify-peta,
recovery-bedah,platform,panel}.md. Transkrip mentah panel
dikecualikan dari repo. Pemilik unit brick dianonimkan di
semua laporan. Laporan file DA2 praauth putaran ini tidak
ada; ringkas faktualnya di bawah, tanpa laporan terpisah.

- **Storage + verifikasi preloader terpetakan, nol permukaan
  host baru** (brutal10-storage-verify-peta.md): satu-satunya
  jalur partisi bernama partition_read 0x2349E4 /
  partition_write 0x234A60 -> partition_op 0x23493C (cek
  batas offset+len terhadap ukuran partisi GPT) -> raw LU ->
  blkdev vtable; tidak ada pemanggil dari dispatcher host
  kecuali 0x95 (proinfo isi tetap). Image partisi dimuat
  part_load 0x234B54 urutan header->cert-chain->muat->hash,
  digerbang bit img_auth_required; DA host diverifikasi
  signature ekor 0x100 B di DRAM tetap, digerbang tipe sec +
  flag DA-verified 0x271958 sebelum jump. Dispatcher 24
  perintah: tidak ada baca/tulis partisi, ubah slot/misc,
  atau poke memori di luar whitelist sempit; global penentu
  verifikasi di BSS/GOT, tidak ditulis dispatcher secara
  sah. Catatan desain vendor (bukan jalur unbrick): cek
  batas part_load, muat-sebelum-hash, flag DA-verified tak
  direset, sec-type 0 mematikan verifikasi DA, PMIC 0xC7
  tanpa whitelist, GPT/bootctrl dipercaya penuh.
  Keyakinan peta tinggi (±90-95%).
- **Recovery dibedah — koreksi brutal9: incremental
  exact-source MATI, hanya full OTA** (brutal10-recovery-
  bedah.md, binary acuan vendor_boot V571, bukan dump unit
  brick): update_engine_sideload menolak payload
  incremental di recovery karena snapshot tidak bisa dibuat;
  yang bisa hanya full OTA bertanda tangan releasekey,
  pre-device cocok, timestamp tidak lebih tua (atau
  downgrade sah), SPL tidak turun (atau bit spl_downgrade).
  Menu recovery 12 item tanpa "Apply update from ADB";
  yang ada Apply update from SD card, Enter rescue (ADB
  sideload via minadbd), Enter fastboot. Gerbang baru:
  flag loan/PayJoy aktif memblokir sdcard update, adb
  update, dan wipe data. fastbootd locked: getvar +
  snapshot-update cancel|merge saja; flash/erase/
  set_active/logical ditolak locked. RescueParty mati
  untuk kelas brick ini. Tidak ada yang membuka BROM/SLA/
  tulis bebas; cabang OTA menyempit ke full OTA resmi yang
  belum terbukti ada di tangan (nol paket OTA P661N
  terindeks).
- **Platform sisir ulang — nol material baru**
  (brutal10-platform.md, cek live 29 Des ±16.55-17.17 WIB):
  nol log BROM 0x0003 MT6833 Transsion, nol PoC/patch-diff
  CVE-2026-68669 (klaim PoC agregator = repo riset sendiri,
  gugur), nol PL-exploit MT6833 Transsion berlog, nol
  DA/auth bocor baru, bulletin MediaTek Des 2026 tetap
  v2.1 (updated 28 Des), pembanding Oppo A79/Samsung A14
  tetap pra-patch-Des, V660 tetap listing scatter tunggal
  tanpa daftar isi/hash publik. Probabilitas tidak digeser
  dari sisiran ini.
- **DA2 praauth (ringkas faktual, tanpa file laporan):**
  registry pra-SLA mati; ack wire alamat stack; replay
  EMSG bersyarat. Tidak ada jalur praauth baru yang
  terbukti membuka SLA/tulis bebas dari ringkasan ini.
- **Panel R1+R2+R3 atas brutal9 — kontrol/unbrick
  menyusut** (brutal10-panel.md): slot LR preloader
  deterministik 0x200A50 tetapi overflow RX menjauhi stack,
  rantai pointer-redirect + akumulasi HW belum terbukti;
  fetch cache-clean DA1 gugur oleh I-cache, kontrol DA1
  pindah saved-LR chunk #49971 sebelum derail #49972,
  bersyarat DA1 sudah jalan. Panel final sah konvergen
  kontrol ±2,8-2,9% (gerbang masuk DA1 dinilai rendah
  g=0,15-0,30); penilaian koordinator kontrol ±3,5-11%,
  unbrick gratis ±0,3-2,8% (penilaian, bukan ukur; g
  koordinator 0,5-0,8), turun dari panel9 ±6-17% /
  ±0,6-3%. Tiga peserta tanpa final sah. Token DeepSeek
  panel10 tercatat 42.332; kumulatif panel8+9+10 114.344.
  Penentu termurah: bukti Phoenix persis (tahap gagal
  memutuskan g), satu boot LK terencana, lalu donor saja.
- **Lapangan tidak berubah:** bukti Phoenix gagal (error
  persis + capture ada/tidak + keadaan HP) tetap langkah
  pertama; lalu satu boot terencana cek LK/recovery (bila
  recovery/fastbootd tercapai catat fingerprint/SPL/
  snapshot-update-status/loan sebelum menu tulis apa pun;
  pencarian paket = full OTA, bukan incremental); uji
  TXWIN/DA1 hanya donor sesudahnya. Jangan stream ke unit
  brick.

## BRUTAL PUTARAN 11 — seclib/gerbang-DA1/LK-command/full-OTA/panel (29 Des 2026, sesudah 1fe8941)

Laporan: reports/2026-12-29/brutal11-{seclib,gerbang-da1,
lk-command,full-ota-hunt,panel}.md. Transkrip mentah panel
dikecualikan dari repo. Pemilik unit brick dianonimkan di
semua laporan. Tidak ada cara unbrick gratis baru yang
terbukti putaran ini; probabilitas keseluruhan menyusut
(lihat panel).

- **Seclib preloader — satu celah parser nyata, taint
  storage bukan host** (brutal11-seclib.md): ekstraktor
  cert2 first-OID-wins tak terjangkar TBS (kelas
  CVE-2025-20730), tetapi nol dari lima antarmuka kripto
  bisa diumpan host pra-auth. Panjang sig DA dipaku 0x100
  dua lapis, total cert <=0x1000 terhadap buffer tetap
  0x1000, padding hash wrap gagal tertutup, assert hang
  fail-closed. Tiga kandidat batas kecil kelas
  DoS/OOB-read dari image storage ter-craft, bukan
  lolos-auth terbukti. Gerbang sec-type/img_auth tidak
  bisa disetel host; risiko desain sec-type 0 = verify
  mati + indeks policy default 0 nama tak dikenal.
- **Gerbang masuk DA1 (g) — deterministik, bukan undian**
  (brutal11-gerbang-da1.md): g = fungsi (generasi signer
  preloader unit) x (DA1 persis) x (tipe sec). Pasangan
  Transsion terbukti pada preloader sekelas acuan: g=1
  bersyarat penuh (D7 lolos -> flag 0x271958=1 -> D5 jump
  -> DA1 command loop; jalur B boot_to wrap terbuka tanpa
  DA2/SLA). DA vendor/generasi lain dan DA1 splice/patch:
  g=0 pada tipe sec stok 0x11. Satu bit epistemik tersisa:
  generasi signer unit relatif pasangan terbukti, diputus
  tahap gagal Phoenix (0x7024 di D7 => g=0; sampai
  SLA/flash => g=1). Tanpa data itu rentang koordinator
  panel10 g +-0,5-0,8 berdiri; angka panel 0,15-0,30
  gugur. Inventaris: tepat satu pasangan Transsion
  terbukti P661N + satu pendahulu 2023; nol DA Transsion
  lebih baru di tangan.
- **Command fastboot LK locked diaudit satu-satu — locked
  bukan baca-saja** (brutal11-lk-command.md): tepat 31
  command terdaftar, 8 mati need-unlock, 23 lolos
  dispatcher (1 mati bersyarat gerbang security), hanya
  6 murni baca (getvar:, oem dump, oem dump_pllk_log,
  oem lks, flashing get_unlock_ability, oem get_socid).
  Koreksi: oem printk-ratelimit menulis expdb;
  oem scp_status/scp_log_thru_ap_uart/usb2jtag menulis
  env persisten para; oem usb2jtag tanpa argumen pun
  reboot. Tulis partisi bebas/erase bebas/boot image RAM
  tetap mati locked. Urutan lapangan LK wajib hanya
  command baca murni di atas.
- **Full OTA resmi P661N — nol terindeks, distribusi
  incremental-only** (brutal11-full-ota-hunt.md, cek live
  29 Des +-17.26-17.45 WIB): rantai OTA publik terpetakan
  10 paket semuanya incremental (Feb 2024-Jul 2025,
  Android 13), mengoreksi brutal10-platform (nol full,
  bukan nol paket). Build terakhir 250723V660, SPL
  2025-07-05, tanpa update sesudahnya. Carlcare =
  layanan service center, bukan unduhan full OTA;
  paket servis publik kelas scatter/SWD, bukan OTA zip.
  Cabang recovery-OTA tidak naik.
- **Panel R1+R2+R3 atas brutal10 — unbrick menyusut**
  (brutal11-panel.md): brutal10 menyempitkan, bukan
  membuka; catatan desain storage/verify sirkular,
  recovery hanya full OTA (nol paket), DA2 pra-SLA mati
  selain EMSG replay bersyarat capture, platform nol.
  Final sah DeepSeek+Gemini konvergen unbrick
  +-0,26-0,30%; koordinator revisi g 0,5-0,8 ->
  0,25-0,65 dan pecah S per jalur: kontrol +-2,2-9,3%
  (tengah +-5%), unbrick gratis +-0,1-1,8% (tengah
  +-0,5%, penilaian), turun dari panel10. Tiga peserta
  tanpa final sah. Token DeepSeek panel11 tercatat
  54.863; kumulatif 169.207.
- **Lapangan tidak berubah:** bukti Phoenix gagal (error
  persis + tahap gagal memutuskan g + capture ada/tidak
  + keadaan HP) langkah pertama; lalu satu boot
  terencana cek LK hanya command baca murni; uji
  TXWIN/DA1 hanya donor sesudahnya. Jangan stream ke
  unit brick.

## BRUTAL PUTARAN 12 — policy-imgauth/DA2023/cakupan99/platform/panel (29 Des 2026)

Laporan: reports/2026-12-29/brutal12-{policy-imgauth,da2023,
cakupan99,platform,panel}.md. Transkrip mentah panel
dikecualikan dari repo. Pemilik unit brick dianonimkan di
semua laporan. Tidak ada cara unbrick gratis baru yang
terbukti putaran ini; tengah probabilitas turun tipis
(lihat panel).

- **Tabel kebijakan img_auth terbaca offline — default
  tidak permisif** (brutal12-policy-imgauth.md): tabel
  statis 18 entri x 0x1C; entri 0 `default` policy sama
  persis entri bernama 1-14 (byte +0x14=0x01 sboot 0,
  +0x16=0x03 sboot 1), mengoreksi brutal11 yang bilang
  isi entri 0 tak terbaca. Di bawah sboot=1 bit auth = 1
  untuk semua image termasuk sspm/mcupm/vendor_boot yang
  jatuh ke default. sboot di build acuan dari konstanta
  compiled-in 0x11/0x11, bukan seccfg — jalur sec-type 0
  brutal11 tidak terjangkau dari storage di build ini.
  Entri auth-mati 15/16 (nama kosong) dan 17 (`NULL`)
  tidak terjangkau pemanggil mana pun. Lock state tidak
  menentukan bit auth, hanya dicetak. Kelemahan lapis
  ini: indeks kunci cert (+0) = 0 untuk semua 18 entri,
  tidak ada pemisahan kunci per image.
- **DA pasangan 2023 — peta wrap berpindah, signer tak
  terputus** (brutal12-da2023.md): peta wrap DA1 2024
  berpindah ke DA1 2023 hampir 1:1 (boot_to, recv DMA
  chunk 0xFC00, cache-clean, stack, BSS/flag/TTBR,
  framing, dispatcher; nomor chunk dan jendela
  stack->flag tidak berubah). Beda pra-auth nyata hanya
  handler ekstra 0x40010 (devc_check_rpmb_key_status,
  dihapus 2024) dan penanganan error SHA boot_to;
  keduanya tidak menggeser gerbang wrap. Bukti signer
  tidak berpindah: pasangan 2023 belum terbukti lolos
  D7 di P661N mana pun, kunci sama vs generasi pra-rotasi
  tidak terputus offline. Kandidat kedua bersyarat:
  bernilai persis bila unit signer lebih tua menolak
  DA1 2024 di D7 (0x7024) tetapi menerima 2023.
- **Audit cakupan 99% brutal7-11 — sah hanya penyebut
  sempit** (brutal12-cakupan99.md): yang tuntas 99%
  adalah permukaan terjangkau host pra-auth binary
  acuan (dispatcher preloader 24/24, closure depth>=4
  preloader/DA1/DA2, LK 31/31, recovery 12/12,
  fastbootd 18/18, seclib 5/5, rantai OTA publik
  10/10). Bukan 99%: total fungsi binary (closure host
  preloader 327 dari 1.331 target BL; LK/recovery tanpa
  hitungan closure), isi pasca-gerbang (DA2 pasca-SLA
  458 fungsi di luar closure), state unit brick (nol
  data), material privat/berbayar. Vonis jujur: 99%
  permukaan pra-auth acuan, bukan 99% masalah. Sisa
  hidup tidak berubah bentuk: TXWIN/EP0 + DA1 boot_to
  wrap bersyarat, jalur sah LK -> set_active/full-OTA
  bersyarat berlapis, oracle, bukti Phoenix termurah.
- **Platform sisir ulang — nol material baru**
  (brutal12-platform.md, cek live 29 Des +-18.01-18.13
  WIB): nol log BROM 0x0003 MT6833 Transsion, nol
  TXWIN/EP0 baru, nol PoC/patch-diff CVE-2026-68669
  (klaim PoC agregator tetap repo riset sendiri), nol
  PL-exploit MT6833 Transsion berlog, nol DA/auth bocor
  baru, nol dump BootROM MT6833. Pembanding Oppo A79 /
  Samsung A14 tetap pra-patch-Des 2026. OTA: vonis
  brutal11 berdiri (nol full, 10 incremental, terakhir
  250723V660). Probabilitas tidak digeser sisiran ini.
  Batas: satu batch fetch primer tidak tuntas sesi itu
  (timeout/kerangka), isinya dari crawl + primer
  brutal9/10/11 — batas cakupan, bukan bukti isi.
- **Panel R1+R2+R3 atas brutal11 — tengah turun tipis**
  (brutal12-panel.md): seclib storage-taint nol efek,
  g deterministik membunuh ekor rendah tetapi campuran
  skenario rotasi berbobot besar; koordinator g +-0,47
  [0,30-0,65], kontrol +-2,5-9,3% (tengah +-5,3%),
  unbrick gratis +-0,1-1,6% (tengah +-0,42%,
  penilaian), dari panel11 +-2,2-9,3%/+-5,1% dan
  +-0,1-1,8%/+-0,5%. Final terkuat DeepSeek U 0,387%;
  tiga peserta tanpa final sah. Token DeepSeek panel12
  tercatat 68.903; kumulatif 238.110.
- **Lapangan tidak berubah:** bukti Phoenix gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama, satu bukti
  menggerakkan kontrol +-5x; lalu satu boot terencana
  cek LK hanya 6 command baca murni; uji TXWIN/DA1
  hanya donor sesudahnya. Jangan stream ke unit brick.

## BRUTAL PUTARAN 13 — usb-uart/LK-closure/recovery-dalam/platform/panel (29 Des 2026)

Laporan: reports/2026-12-29/brutal13-{usb-uart,lk-closure,
recovery-dalam,platform,panel}.md. Transkrip mentah panel
dikecualikan dari repo. Pemilik unit brick dianonimkan di
semua laporan. Tidak ada cara unbrick gratis baru yang
terbukti putaran ini; lubang peta brutal12 tertutup,
tengah probabilitas naik tipis hanya dari kandidat
DA2023 (lihat panel atas brutal12).

- **Sakelar USB↔UART preloader — mati sebagai permukaan
  host, hidup sebagai log diagnosis** (brutal13-usb-uart.md):
  bukan protokol — nol VID/PID diperiksa, nol byte host
  dibaca, nol parser perintah UART, nol RX (akses UART
  preloader hanya init + putc polling). Pemicu murni fisik:
  VolUp+VolDown saat platform_init + kabel UART khusus
  terdeteksi elektris dari line-state D+/D-, lalu pin USB
  di-mux ke UART dan log dialihkan keluar; switch justru
  menutup enumerasi USB CDC. String UART META jalur log
  terpisah di ujung boot-ke-LK, gerbangnya rantai META lama.
  Koreksi ledger: gerbang 3keys tidak menulis boot_mode
  (yang ditulis global lain init 1 -> 2 + flag log UART),
  label "boot_mode=2 meta/UART" brutal9 tidak persis.
  Lubang offline nomor satu brutal12 tertutup; probabilitas
  tidak berubah.
- **Closure host LK berpenyebut — nol kandidat host baru**
  (brutal13-lk-closure.md): akar host (thread fastboot +
  23 handler hidup brutal11) menjangkau 358 fungsi
  (depth <=9) dari 2.242 batas fungsi terenumerasi;
  7 handler mati-locked menjangkau 1.245 — selisihnya
  permukaan flash/boot/AVB yang digerbang dispatcher.
  Leaf USB di dalam closure tapi input bukan host-bebas:
  bulk chunk 0x4000 + GPD HW, setup packet hanya request
  standar. Auth membaca token base64 dari proinfo storage
  (bukan oem key host; oem key tidak dikonsumsi closure
  auth). Env yang bisa ditulis host hanya nama/nilai
  literal tetap. FDT/dtbo/dconfig, modem/CCCI, SCP/DPM/
  SPMFW, hibboot, DFD, thermal di luar closure host:
  parser storage/DT/sensor jalur boot, digerbang
  cert-chain+hash atau sig+checksum env. SSPM/GZ/TEE
  tidak punya loader image di LK. Sisa storage-taint
  kelas lama: hanya bisa diumpan bila storage sudah
  bisa ditulis, yang tidak bisa dari locked.
- **Recovery dalam — parser di belakang gerbang brutal10,
  dua temuan baru** (brutal13-recovery-dalam.md): tidak
  ada bypass baru. (a) File .map di SD taint pra-signature
  terkuat userspace recovery: isi .map (ukuran, block
  size, ranges, path block device bebas) diparse dan path
  dibuka O_RDONLY sebelum signature paket FUSE
  diverifikasi — baca-arbitrer sebagai "paket", bukan
  tulis, hasil tetap masuk verifier, bukan eksploitasi
  terbukti. (b) Anti-crack vendor: reason
  trigger_anti_crack_exception mengunci recovery ke menu
  Reboot/Power off saja, gerbang penyempit jalur sah di
  luar peta brutal10, penulis reason tidak diketahui.
  Auth minadbd dilewati di state sideload/rescue dengan
  dispatcher service allowlist persis, bukan shell bebas.
  Urutan payload bersih: hash per-op dicek sebelum
  decompress/tulis. Parser filesystem SD sesungguhnya
  tidak ada di bahan (FAT/exFAT di kernel boot image,
  bukan vendor_boot acuan) — pengecualian terbesar,
  dinyatakan eksplisit. Vonis brutal10 bertahan: tidak
  ada jalur recovery yang membuka BROM/SLA/tulis bebas.
- **Platform sisir ulang — nol material baru**
  (brutal13-platform.md, cek live 29 Des mulai +-18.32
  WIB): nol log BROM 0x0003 MT6833 Transsion, nol
  TXWIN/EP0 baru, nol PoC/patch-diff CVE-2026-68669
  (klaim PoC agregator tetap repo riset sendiri / tanpa
  repo-log yang bisa dibuka), nol PL-exploit MT6833
  Transsion berlog, nol DA/auth bocor baru, nol dump
  BootROM MT6833. Pembanding Oppo A79 / Samsung A14
  (EZK1 patch Nov 2026, bukan patch-Des) tetap
  pra-patch-Des 2026. OTA vonis brutal11/12 berdiri:
  nol full, 10 incremental, terakhir 250723V660,
  isi V660 scatter tetap listing tunggal tanpa daftar
  isi/hash publik. Batas: satu batch fetch primer tidak
  tuntas sesi itu, isinya dari crawl + primer
  brutal9/10/11/12 — batas cakupan, bukan bukti isi.
- **Panel R1+R2+R3 atas brutal12 — tengah naik tipis
  dari DA2023** (brutal13-panel.md): satu-satunya
  penggerak titik kandidat DA2023 menambah massa rotasi
  signer di antara Dec-2023 dan Nov-2024, g_eff +-0,55
  [0,36-0,73] lawan g2024 +-0,46 [0,30-0,65]. Policy
  auth-hidup, cakupan99, platform-nol nol efek titik.
  Koordinator: kontrol +-2,8-10,1% (tengah +-5,8%),
  unbrick gratis +-0,1-1,7% (tengah +-0,44%, penilaian),
  dari panel12 +-2,5-9,3%/+-5,3% dan +-0,1-1,6%/+-0,42%.
  Final terkuat DeepSeek orde benar sesudah koreksi
  satuan, bobot skenarionya ditolak; Gemini/Lightning
  gugur, Groq tanpa keluaran. Token DeepSeek panel13
  tercatat 96.716; kumulatif 334.826. Laporan
  usb-uart/LK-closure/recovery-dalam/platform putaran
  ini menutup lubang peta tanpa jalur hidup baru,
  tidak menggeser angka panel.
- **Lapangan tidak berubah:** bukti Phoenix gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu satu
  boot terencana cek LK hanya 6 command baca murni
  (hindari combo VolUp+VolDown yang mengalihkan pin
  USB ke UART); uji TXWIN/DA1 hanya donor sesudahnya.
  Jangan stream ke unit brick.

## BRUTAL PUTARAN 14 — kernel-parser/anticrack-loan/da2-pasca-sla-peta/platform/panel (29 Des 2026)

Laporan: reports/2026-12-29/brutal14-{kernel-parser,
anticrack-loan,da2-pasca-sla-peta,platform,panel}.md.
Transkrip mentah panel dikecualikan dari repo. Pemilik
unit brick dianonimkan di semua laporan. Tidak ada cara
unbrick gratis baru yang terbukti putaran ini; lubang
bahan kernel brutal13 tertutup sebagai peta, satu vonis
brutal10 dikoreksi sumber flag-nya, panel atas brutal13
tidak menggeser titik.

- **Kernel boot acuan terbedah — parser SD built-in,
  taint pra-signature terpetakan, eksploitasi tidak
  terbukti** (brutal14-kernel-parser.md): kernel stok
  5.10.209-android12-9 (build 2 Sep 2024) terikat
  vermagic ke modul vendor_boot acuan brutal13, config
  tertanam terbaca utuh. VFAT/exFAT/FUSE/MMC/USB-storage/
  UAS/HID/GPT-MBR semuanya built-in (=y): kartu SD
  mengendalikan respons MMC, tabel partisi, superblock
  dan direktori exFAT/VFAT sebelum whole-file signature
  paket diverifikasi — permukaan pra-auth terbesar yang
  tersisa. Versi ini di bawah fix upstream beberapa CVE
  parser publik terjangkau SD/USB secara prinsip (antara
  lain exFAT CVE-2025-38206 fix 5.10.239, HID
  CVE-2024-50302, UVC CVE-2024-53104, FUSE
  CVE-2026-100047, GPT CVE-2026-143295); backport
  per-CVE tidak dibuktikan dan ada CVE bukan bukti
  rantai ke tulis partisi. USB host/OTG drivernya
  lengkap tetapi aktivasinya di recovery belum terbukti;
  gadget FunctionFS/minadbd tetap jalur USB pasti
  (brutal13). Vonis brutal10/13 bertahan.
- **Anti-crack + loan — koreksi brutal10 soal sumber
  flag 0x3a** (brutal14-anticrack-loan.md): gerbang menu
  recovery yang memblokir SD/ADB update + wipe membaca
  get_securitycom_flag, byte proinfo[0x2a0000]==0x3a,
  bukan PayJoy di frp/persistent; efek brutal10
  bertahan, sumbernya gugur. PayJoy sebenarnya gerbang
  terpisah syarat ganda (ro.default.financial_control
  =="1" dan byte frp[ukuran-0x2ef9]==1) yang memblokir
  Enter fastboot/fastbootd, konsisten recovery-LK.
  Penulis reason trigger_anti_crack_exception tidak ada
  di bahan (string hanya di recovery, nol di LK/
  preloader acuan); reason masuk lewat BCB misc
  --reason=, penulisnya di luar bahan. Anti-crack
  mengunci menu satu kali pakai bila FinishRecovery
  membersihkan BCB; kedua gerbang loan fail-open pada
  error baca. Tidak ada jalur sah baru; syarat jalur
  sah bertambah dua gerbang yang kini terpetakan.
- **Peta DA2 pasca-SLA — SLA gerbang tunggal permukaan
  flash** (brutal14-da2-pasca-sla-peta.md): registry
  besar hanya terdaftar sesudah sla_verify sukses;
  efektif 12 major + 28 devctrl (3 devctrl mati
  konstanta, 1 bersyarat MMIO tak diketahui offline).
  Baca/tulis partisi di 6 major; tidak ada gerbang
  kedua sekelas SLA di dalam registry, policy partisi
  dl_forbidden/hash_binding tidak pernah bernilai 1 di
  tabel build ini, baca tanpa policy partisi, latch
  membatasi percobaan error per sesi. Peta saja:
  verifikasi image di bawah start_download belum
  tuntas, jangan klaim unsigned-flash terbukti dari
  peta ini.
- **Platform sisir ulang — nol material baru**
  (brutal14-platform.md, cek live 29 Des mulai +-19.04
  WIB): nol log BROM 0x0003 MT6833 Transsion, nol
  TXWIN/EP0 baru, nol PoC/patch-diff CVE-2026-68669
  (klaim PoC agregator tetap repo riset sendiri / chip
  lain / tanpa repo-log yang bisa dibuka), nol
  PL-exploit MT6833 Transsion berlog, nol DA/auth bocor
  baru, nol dump BootROM MT6833. Pembanding Oppo A79 /
  Samsung A14 tetap pra-patch-Des 2026. OTA vonis
  brutal11-13 berdiri: nol full, 10 incremental,
  terakhir 250723V660, isi V660 scatter tetap listing
  tunggal tanpa daftar isi/hash publik. Batas: satu
  batch fetch primer tidak tuntas sesi itu
  (persetujuan tidak terjawab tepat waktu), isinya dari
  crawl + primer brutal9-13 — batas cakupan, bukan
  bukti isi.
- **Panel R1+R2+R3 atas brutal13 — titik tidak
  bergeser** (brutal14-panel.md): UART mati, closure LK
  358/2.242, .map taint pra-signature dan anti-crack,
  platform nol — semuanya nol titik; .map adalah ekor
  bernama tak-terkuantifikasi di dalam gerbang
  recovery-terjangkau (bukan terbukti nol, tidak masuk
  titik), anti-crack memotong sub-jalur SD-update
  sebesar tak diketahui. Koordinator: kontrol
  +-2,8-10,1% (tengah +-5,8%, aritmetika titik 5,85%),
  unbrick gratis +-0,1-1,7% (tengah +-0,44%,
  penilaian), sama dengan panel13. DeepSeek terkuat
  tiga ronde; Gemini karangan magnitudo R1/R2 lalu
  menerima koreksi, Lightning salinan, Groq nol
  keluaran (429 + cap reasoning). Token DeepSeek
  panel14 tercatat 98.932; kumulatif 433.758. Laporan
  kernel-parser/anticrack-loan/da2-pasca-sla-peta/
  platform putaran ini tidak masuk angka panel14.
- **Lapangan tidak berubah:** bukti Phoenix gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu satu
  boot terencana cek LK hanya 6 command baca murni
  (hindari combo VolUp+VolDown yang mengalihkan pin
  USB ke UART); uji TXWIN/DA1 hanya donor sesudahnya.
  Jangan stream ke unit brick.

## BRUTAL PUTARAN 15 — exfat-cve/map-parser/da2-verify-chain/panel (29 Des 2026)

Laporan: reports/2026-12-29/brutal15-{exfat-cve,
map-parser,da2-verify-chain,panel}.md. Tidak ada laporan
platform putaran ini (file brutal15-platform tidak ada;
sisir platform terakhir brutal14, nol material baru).
Transkrip mentah panel dikecualikan dari repo. Pemilik
unit brick dianonimkan di semua laporan. Tidak ada cara
unbrick gratis baru yang terbukti putaran ini; kandidat
parser SD terkuat brutal14 turun kelas, kandidat overflow
parser .map gugur, lubang verifikasi image DA2 brutal14
tertutup sebagai peta, panel atas brutal14 tidak
menggeser titik.

- **CVE-2025-38206 exFAT — rentan terbukti di Image
  acuan, pemicu di luar kendali kartu**
  (brutal15-exfat-cve.md): exfat_free_upcase_table
  0x784cf4 kvfree tanpa store NULL sesudahnya — pola
  pra-fix persis, backport diam-diam terbantah oleh
  disassembly, bukan perbandingan versi. Fix upstream
  1f3d9724 (satu baris sbi->vol_utbl=NULL) masuk stable
  5.10.239; acuan 5.10.209 di bawahnya, SPL Android
  pemuat fix tidak ditemukan. Reachability mount SD
  recovery ada di level kode dan isi kartu bisa memaksa
  free pertama, tetapi double-free menuntut
  exfat_load_default_upcase_table gagal sesudahnya —
  praktis hanya ENOMEM alokasi 128 KiB, tidak
  dikendalikan kartu (penilaian Ubuntu Low, mount lokal
  CAP_SYS_ADMIN). Dampak terbukti publik double-free/
  DoS, nol PoC publik ditemukan, nol bukti kontrol/
  tulis/unbrick; CFI/SCS/PAC/BTI + slab hardening
  menaikkan biaya lanjut. Kandidat parser SD terkuat
  brutal14 resmi turun kelas; vonis brutal10/13/14
  bertahan diperkuat. Pengecualian: free kedua belum
  terpetakan tuntas di build ini, kernel unit brick
  bisa beda dari acuan.
- **Parser .map tuntas — nol overflow yang bisa
  dieksploitasi** (brutal15-map-parser.md): semua
  aritmetika panjang/jumlah ParseBlockMapFile,
  RangeSet, ReadBlockAlignedData, run_fuse_sideload,
  dan konsumen kedua MemMapping::MapBlockFile terikat
  atau wrap-nya nol jangkauan baru. Satu wrap nyata
  byte_offset=range_start x block_size hanya meng-alias
  offset kecil yang bisa dipilih langsung. Batas efektif
  jauh lebih ketat dari brutal13: block_size hidup
  hanya pangkat dua 1-65536 (65536 % source == 0 atau
  FATAL), blok FUSE <= 262.144, file_size efektif
  <= 16 GiB, total blok sumber <= 2^32-1. Path tetap
  bebas total (open O_RDONLY flags 0, tanpa allowlist/
  fstat/S_ISBLK/O_NOFOLLOW, symlink diikuti):
  baca-arbitrer root recovery ke dalam verifier, bukan
  tulis/eksfiltrasi. Ranges bebas urutan/overlap/
  duplikat sebagai konkatenasi logis. Temuan kecil baru
  kelas DoS/kebenaran: sscanf longgar (token negatif
  jadi u64 raksasa, sampah ekor diabaikan), nilai balik
  PushBack diabaikan (tak terjangkau gagal), bug offset
  ekor fetch, abort anak FUSE, konsumen mmap BCB tanpa
  cap (SIGBUS/OOM recovery utama, reachability BCB
  belum terbukti). Kandidat bernama overflow parser
  .map gugur; sisa ekor baca-arbitrer-ke-verifier
  brutal13 tetap tak-terkuantifikasi di belakang gerbang
  recovery + menu SD manual + loan + anti-crack.
- **Rantai verifikasi image DA2 — policy partisi
  gerbang tunggal, koreksi routing brutal14**
  (brutal15-da2-verify-chain.md): start_download 0x8D18
  khusus preloader (substring PRELOADER/preloader di
  nama host, caller BL tunggal 0x4B78), partisi lain
  lewat write_storage/write_data. Verifikasi image
  sepenuhnya digerbang byte policy: img_auth_required=1
  hanya daftar entri byte 02 pada sboot=1 & lock!=3
  (lk, tee, modem, dtbo, mcupmfw, nama tak dikenal
  default, dll) — wajib cert-chain embedded atau
  hash-list external signature terverifikasi cert-chain;
  policy 0 (boot, vendor_boot, vbmeta, super, userdata,
  dll, dan semua partisi pada kombinasi sboot/lock
  lain) security_check dilewati total, nol sig/cert/hash
  image di jalur download DA2. hash_binding/dl_forbidden
  tidak pernah 1 di tabel build ini, cabang hash-binding
  mati konstanta. Tulis mentah menolak rentang berpolicy
  img_auth. Koreksi kecil brutal14: external_signature
  dan cert_file bisa diisi ulang per sesi, yang
  sekali-isi hanya all-in-one; cert_file menulis cert
  storage untuk boot berikutnya, bukan gerbang download
  berjalan. Chunk terverifikasi ditulis sebelum chunk
  berikutnya dinilai, gagal tengah jalan = image parsial
  tanpa rollback. Nilai runtime sboot/lock unit tidak
  diketahui offline; isi kriptografi seclib dipetakan
  urutan+gerbang saja. Mitigasi nyata lapis ini tetap
  SLA (brutal14) + img_auth daftar 02; peta ini nilai
  kondisional pasca-SLA, bukan jalur gratis.
- **Panel R1+R2+R3 atas brutal14 — titik tidak
  bergeser** (brutal15-panel.md): kernel parser menamai
  ekor tak-terkuantifikasi yang panel14 sudah akui,
  anti-crack/loan koreksi mekanisme, peta DA2 pasca-SLA
  nilai kondisional berbayar di luar U, platform nol —
  semuanya nol titik. Koordinator: kontrol +-2,8-10,1%
  (tengah +-5,85%), unbrick gratis +-0,1-1,7% (tengah
  +-0,44%, penilaian), sama dengan panel13/14. Koreksi
  label masuk ledger: yang memblokir SD/ADB/wipe
  securitycom, anti-crack hanya kunci menu satu kali
  pakai, PayJoy memblokir fastboot/fastbootd; L tak
  berubah karena L_ota=0. DeepSeek terkuat tiga ronde;
  Gemini bersih angka cacat label, GPT-OSS keluar sekali
  lalu 429, Qwen nol keluaran, Lightning terpotong/
  salinan. Token DeepSeek panel15 tercatat 55.137;
  kumulatif 488.895. Laporan exfat-cve/map-parser/
  da2-verify-chain putaran ini tidak masuk angka
  panel15 (panel menilai brutal14).
- **Lapangan tidak berubah:** bukti Phoenix gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu satu
  boot terencana cek LK hanya 6 command baca murni
  (hindari combo VolUp+VolDown yang mengalihkan pin
  USB ke UART); uji TXWIN/DA1 hanya donor sesudahnya.
  Jangan stream ke unit brick.

## BRUTAL PUTARAN 16 — gpt-cve/hid-uvc/da2-seclib/cakupan-sisa/panel (29 Des 2026)

Laporan: reports/2026-12-29/brutal16-{gpt-cve,hid-uvc,
da2-seclib,cakupan-sisa,panel}.md. Transkrip mentah panel
dikecualikan dari repo. Pemilik unit brick dianonimkan di
semua laporan. Tidak ada cara unbrick gratis baru yang
terbukti putaran ini; kandidat GPT brutal14 turun kelas
(bug nyata, dampak terkurung kartu sendiri), HID/UVC
rentan versi/SPL/config di belakang satu gerbang aktivasi
USB host recovery yang belum terbukti di perangkat,
antarmuka seclib DA2 terpetakan pasca-SLA, audit cakupan
menutup peta brutal12-15 dengan sisa yang dinamai, panel
atas brutal15 tidak menggeser titik. Laporan
gpt-cve/hid-uvc/da2-seclib/cakupan-sisa putaran ini belum
masuk angka panel16 (panel menilai brutal15).

- **CVE-2026-143295 GPT — rentan terbukti di Image acuan,
  dampak terkurung disk penyerang** (brutal16-gpt-cve.md):
  efi_partition 0x96dc2c meng-inline is_pte_valid bentuk
  pra-fix — hanya cek GUID NULL dan starting/ending_lba
  lawan lastlba, nol cmp starting-vs-ending di seluruh
  fungsi, ukuran underflow u64 di 0x96ddc4; backport
  diam-diam terbantah disassembly. Fix upstream
  7e3801d1 masuk stable 5.10.276, diumumkan 3 Des 2026;
  acuan 5.10.209/SPL 2025-01-05 jauh di bawahnya.
  Reachability parser SD deterministik dari isi kartu
  (scan partisi pra-mount, pra-signature, CRC bisa
  dihitung pembuat kartu) — beda exFAT brutal15 yang
  mentok ENOMEM. Tetapi primer membatasi dampak ke
  sektor lain pada disk yang sama: kartu SD penyerang
  sendiri, gendisk berbeda dari storage internal, batas
  kapasitas kartu tetap di driver MMC, recovery tanpa
  shell node mentah, paket tetap whole-file signature.
  Kandidat #2 brutal14 resmi turun kelas; bukan primitif
  tulis internal, bukan bypass signature. Pengecualian:
  blk_add_partition tidak didisassembly sesi ini,
  perilaku picker terhadap GPT bogus tidak diuji, kernel
  unit bisa beda dari acuan.
- **HID CVE-2024-50302 + UVC CVE-2024-53104 — rentan
  versi/SPL/config, satu gerbang host belum terbukti**
  (brutal16-hid-uvc.md): acuan 5.10.209 di bawah fix
  5.10.230 kedua CVE, SPL acuan 2025-01-05 di bawah SPL
  fix UVC 2025-02-05 dan HID 2025-03-05, driver built-in
  (CONFIG_HID/USB_HID/HID_GENERIC/HIDRAW/
  USB_VIDEO_CLASS/MEDIA_USB_SUPPORT=y). UVC primer
  terkuat: out-of-bounds write parser descriptor saat
  probe/enumerasi, plug-and-parse pra-auth bila host
  menyala, tanpa membuka /dev/video*. HID kelas leak
  report buffer, tetapi CONFIG_INIT_ON_ALLOC_DEFAULT_ON=y
  membuat dampak leak di build ini belum tervonis.
  Rantai aktivasi host recovery lengkap di bahan: DTB
  usb0 dr_mode=otg + usb-role-switch + extcon + TCPC,
  DTBO lokal node tran_otg, modules.load.recovery memuat
  phy/musb/extcon/tran_otg/tcpc/charger, extcon impor
  role-switch + string switch role to host/VBUS.
  Gerbang tunggal: tran_otg_enable default 0, hanya
  ditulis 1 probe bila boot mode atag,boot != 0 atau
  sysfs OTG_CTL yang tidak ditulis init recovery mana
  pun; nilai boot mode recovery tidak ada di bahan.
  Host mati = HID/UVC tak terjangkau; host menyala =
  keduanya terjangkau. Dugaan kuat bisa menyala, bukti
  perangkat pengecualian nomor satu; backport per-CVE
  tidak dibuktikan per baris, DTBO lokal belum tentu
  DTBO unit, rantai eksploitasi tidak dinilai, nol PoC.
- **Antarmuka seclib DA2 — cert-chain nyata, ikatan nama
  dan versi storage lemah konfigurasi**
  (brutal16-da2-seclib.md): seclib_image_check 0x469BC +
  cert-chain 0x46774 terpetakan caller tunggal scan BL.
  Cert1 (kunci subjek RSA-2048, ikat root fuse/custom)
  -> cert2 (dua hash SHA-256 image + versi + hash-list
  opsional), verifikasi kriptografi nyata berlapis.
  Tiga kelemahan konfigurasi build ini: (1) ikatan nama
  partisi = sw_id OID.7 dan dump tabel policy 104/104
  entri field+0 = 0 — syarat nama hanya OID.7=0 untuk
  semua partisi, hash image tetap membedakan isi;
  (2) anti-rollback versi storage gagal = versi 0,
  jalur ext-sig storage_ver=0 eksplisit — lapis keras
  tersisa cek OTP/rollback-index; (3) skip-list
  sub-image md1/modem tanpa cert-chain. Penajaman
  brutal15: all-in-one bukan pengganti hash-compare,
  sesudah cocok jatuh kembali ke banding dua hash + cek
  versi. Mitigasi tetap root fuse/OEM -> cert1 -> cert2
  + dua hash; semuanya pasca-SLA, bukan jalur gratis,
  bukan klaim bisa dilewati tanpa cert sah. Inti bignum
  RSA/SHA-256 dipetakan antarmuka+gerbang saja.
- **Audit cakupan sisa — peta brutal12-15 tertutup,
  sisa dinamai, nol permukaan hidup baru**
  (brutal16-cakupan-sisa.md): semua lubang peta
  brutal12 §3 tertutup sebagai peta oleh brutal13-15
  kecuali sisa offline yang masih menggantung saat
  audit ditulis: target function-pointer global TXWIN
  paket 6+, periode WDT/pet preloader+DA1, diff
  preloader slot A/B 247 B, internal seclib ASN.1/RSA
  baris-per-baris. Catatan urutan putaran ini:
  brutal16-da2-seclib memetakan antarmuka seclib sesudah
  audit itu, inti bignum/RSA tetap antarmuka saja —
  sisa seclib menyempit, tidak tuntas baris-per-baris.
  Lima belas sudut baru terdaftar dengan vonis bukti
  masing-masing, nol jalur hidup terbukti. Kesimpulan
  audit: tanpa data lapangan, putaran offline berikutnya
  hanya menutup peta lebih rapat, tidak menaikkan
  unbrick; donor memutuskan primitif, lapangan sisanya.
- **Panel R1+R2+R3 atas brutal15 — titik tidak
  bergeser, ekor recovery melemah** (brutal16-panel.md):
  exFAT rentan terbukti tapi pemicu ENOMEM di luar
  kartu, overflow .map gugur, DA2 policy-0 nilai
  kondisional pasca-SLA — semuanya nol titik.
  Koordinator: kontrol K 5,85% [2,8-10,1 joint],
  unbrick gratis U 0,44% [0,1-1,7 joint envelope
  longgar], persis panel15; ekor tak pernah masuk titik
  jadi titik/rentang tidak turun. Urutan penentu
  berubah: (1) bukti tahap+identitas DA Phoenix,
  (2) donor segenerasi/uji DA2023, (3) satu boot LK
  6 command baca murni/observasi recovery (termurah),
  (4) bedah offline bahan baru system/vendor sah,
  (5) log UART diagnosis. DeepSeek terkuat tiga ronde;
  Gemini bersih angka cacat label, GPT-OSS sekali lalu
  429, Qwen nol keluaran, Lightning salah definisi/
  label terbalik/salinan. Token DeepSeek panel16
  tercatat 73.437; kumulatif 562.332.
- **Lapangan tidak berubah:** bukti Phoenix gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu satu
  boot terencana cek LK hanya 6 command baca murni
  (hindari combo VolUp+VolDown yang mengalihkan pin
  USB ke UART); uji TXWIN/DA1 hanya donor sesudahnya.
  Aktivasi USB host recovery (tran_otg_enable/boot
  mode) pertanyaan perangkat terbuka dari hid-uvc.
  Jangan stream ke unit brick.

## BRUTAL PUTARAN 17 — txwin-paket6-peta/wdt/diff-slot/da2-nama-mismatch/panel (29 Des 2026)

Laporan: reports/2026-12-29/brutal17-{txwin-paket6-peta,
wdt,diff-slot,da2-nama-mismatch,panel}.md. Transkrip mentah
panel dikecualikan dari repo. Pemilik unit brick
dianonimkan di semua laporan. Tidak ada cara unbrick
gratis baru yang terbukti putaran ini; empat sisa peta
brutal16 tertutup (O1 target function-pointer TXWIN
paket 6+, O2 periode WDT/pet, O8 diff slot A/B, sudut
mismatch nama DA2 brutal16 §4.1), panel atas brutal16
tidak menggeser titik. Laporan txwin-paket6-peta/wdt/
diff-slot/da2-nama-mismatch putaran ini belum masuk
angka panel17 (panel menilai brutal16).

- **Peta .bss paket 6–8 TXWIN — satu vtable dispatch,
  nol callback USB/WDT/seclib** (brutal17-txwin-paket6-
  peta.md): rentang 0x276378..0x276A08 (dari data RX
  0x275A08, HS 512 B/paket) berisi tepat satu pointer
  vtable/ops yang di-dispatch bx/blx — 0x2768A4 picachu
  ops paket 8, konsumennya seluruhnya jalur init
  DVFS/efuse, bukan handler USB dan bukan loop
  handshake. Sisanya pointer data (ring/device/
  descriptor/seclib-struct) dan skalar. Sisa O1
  brutal16 tertutup sebagai peta mitigasi; kontrol
  aliran tidak terbukti — gerbang HW akumulasi paket
  pra-handshake melewati cap 0x400 dan timing konsumen
  sesudah overwrite tetap belum uji perangkat, penentu
  donor. Pengecualian: lima global ber-GOT tanpa xref
  langsung dan buffer base+offset bisa punya konsumen
  tak langsung di luar sweep linear; vonis nol callback
  = tidak ditemukan, bukan terbukti mustahil.
- **Periode WDT 10 detik — gerbang WDT DA1 wrap dan
  TXWIN gugur dua-duanya** (brutal17-wdt.md): preloader
  menyetel LENGTH=0x5008 (10 << 11) dan mengaktifkan
  WDT default sebelum handshake, pet terpetakan 16
  situs, pet terakhir sebelum jump DA di 0x22AE3A.
  DA1 mematikan WDT di init-nya sendiri sebelum
  dispatcher, jadi stream cmd_boot_to ±3 GiB berjalan
  tanpa batas WDT; jendela enum/handshake 8,0/2,5 detik
  di bawah 10 detik dan meng-pet tiap iterasi. WDT
  hanya membatasi celah tanpa pet >±10 detik di dalam
  satu perintah/load/hang preloader (stall = reset ke
  0x2000, state boot sama); hang DA1 tidak di-reset
  WDT. Sisa O2 brutal16 tertutup; penentu wrap tersisa
  donor untuk decode DRAM/DMA/chunk penyeberang.
- **Diff slot A/B 247 B — ekor tanda tangan per
  instans, bukan varian build** (brutal17-diff-slot.md):
  slot A dan B identik byte-per-byte (kode, data, GFH,
  build, header UFS_BOOT, padding) kecuali ekor 248 B
  sesudah akhir body GFH (0x6a89c–0x6a993, 247 B beda,
  1 B sama kebetulan), di luar file_len GFH sehingga
  tidak dimuat BROM ke VA preloader dan tidak
  direferensikan pointer mana pun. Bentuknya konsisten
  material tanda tangan teracak per instans atas body
  identik (hash body 1272682d…e950e6); identitas
  kriptografis persis dan ikatan slot/konteks eksternal
  tidak diklaim — penentunya BROM/donor, bukan offline,
  bukan alasan menyentuh unit. Semua offset VA laporan
  sebelumnya berlaku identik kedua slot; diff tidak
  menjelaskan brick, tidak membuka/menutup jalur
  unbrick. Sisa O8 brutal16 tertutup, label varian
  build terkoreksi jadi instans penandatanganan.
- **Mismatch nama partisi DA2 — nyata, arahnya
  mengeraskan** (brutal17-da2-nama-mismatch.md): tiga
  lookup tiga aturan — policy strcmp persis
  case-sensitive, GPT/PMT strncasecmp case-insensitive
  panjang-persis, routing + sintesis preloader/lk
  substring case-sensitive (plus prefix n=4 PGPT/SGPT).
  Nama varian yang lolos GPT tetapi meleset dari alias
  policy jatuh ke entri 0 default berbyte 02, sama keras
  dengan entri bernama keras; cek silang seluruh alias
  tabel menemukan nol tabrakan case-fold longgar↔keras
  dan nol alias longgar mengandung lk/preloader. Di
  build acuan ini mismatch nama bukan celah img_auth,
  ia membuat beberapa nama sah lebih keras dari maksud
  tabel. Sudut baru brutal16 §4.1 tertutup sebagai peta;
  seluruhnya pasca-SLA, penentu tetap SLA di depan dan
  state sboot/lock di dalam. Pengecualian: isi PMT/GPT
  unit anonim, cabang pir aktif, nama host tepat 0x40 B
  tanpa NUL tidak diuji perangkat.
- **Panel R1+R2+R3 atas brutal16 — titik tidak
  bergeser, komposisi ekor berubah** (brutal17-panel.md):
  GPT same-disk tertutup total, UVC bersyarat host masuk
  puncak ekor, peta seclib DA2 tuntas kondisional —
  nol massa peluang baru dua arah. Koordinator: kontrol
  K 5,85% [2,8–10,1 joint], unbrick gratis U 0,44%
  [0,1–1,7 joint envelope longgar], persis panel16.
  Ekor hidup tersisa urut bersyarat: UVC bila host
  menyala > baca-arbitrer .map ke verifier > exFAT
  ENOMEM/DoS > HID leak lemah > GPT gugur, semua
  belakang gerbang recovery sama, union bukan jumlah.
  Urutan penentu: (1) bukti tahap+identitas DA Phoenix,
  (2) donor segenerasi/uji DA2023, (3) satu boot LK
  baca murni/observasi recovery, (4) uji host donor
  gerbang UVC/HID, (5) bedah offline TXWIN
  function-pointer, (6) bahan baru system/vendor sah +
  log UART. Catatan urutan: penentu (5) sudah dikerjakan
  putaran ini sebagai peta (txwin-paket6-peta di atas),
  hasilnya belum dinilai panel. DeepSeek terkuat tiga
  ronde; Gemini angka benar label/formula cacat,
  Groq+Lightning 429 nol suara R3. Token DeepSeek
  panel17 tercatat 71.565; kumulatif 633.897.
- **Lapangan tidak berubah:** bukti Phoenix gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu satu
  boot terencana cek LK hanya 6 command baca murni
  (hindari combo VolUp+VolDown yang mengalihkan pin
  USB ke UART); uji TXWIN/DA1 hanya donor sesudahnya.
  Aktivasi USB host recovery (tran_otg_enable/boot
  mode) tetap pertanyaan perangkat terbuka. Jangan
  stream ke unit brick.

## BRUTAL PUTARAN 18 — bcb-bootctrl/avb-lk/init-fsmgr/panel/platform (29 Des 2026)

Laporan: reports/2026-12-29/brutal18-{bcb-bootctrl,avb-lk,
init-fsmgr,panel,platform}.md. Transkrip mentah panel/agent
dikecualikan dari repo. Pemilik unit brick dianonimkan di
semua laporan; binary firmware tidak masuk repo (hash +
metadata saja). **Free unbrick BELUM tercapai** — tidak ada
cara unbrick gratis baru yang terbukti putaran ini; tiga
sudut brutal16 tertutup sebagai peta (§4.2 BCB/bootctrl,
§4.3+§4.8 AVB/ARB LK, §4.5 init/fs_mgr/sepolicy), platform
nol material baru, panel atas brutal17 tidak menggeser
titik. Laporan bcb-bootctrl/avb-lk/init-fsmgr/platform
putaran ini belum masuk angka panel18 (panel menilai
brutal17).

- **BCB/bootctrl misc — magic `0x42414342`, CRC32 bukan
  MAC, tiga parser tiga aturan** (brutal18-bcb-bootctrl.md):
  magic bootctrl terkoreksi dari transposisi nibble
  brutal11 (`ABCB`/`0x42414243`) jadi `0x42414342` ("BCAB"
  little-endian, byte dump `42 43 41 42` di misc+0x804);
  integritasnya CRC-32 standar (polinom terbalik
  `0xedb88320`, atas 28 byte, cocok dump acuan
  `0x45f153cd`), bukan MAC — siapa pun yang menulis misc
  bisa menghitungnya. LK hanya memeriksa magic (CRC salah
  tetap diterima), boot HAL hanya memeriksa CRC (magic
  salah tapi CRC cocok diterima; CRC salah → struct ditimpa
  default ditulis balik), preloader memeriksa keduanya.
  BCB sendiri tanpa magic/CRC/versi di semua parser —
  keamanannya murni gerbang siapa bisa menulis misc.
  Taint host dari locked hanya dua perintah LK berargumen
  tetap (`set_active:_a/_b`, `reboot-fastboot`) dan boot HAL
  sesudah recovery/fastbootd tercapai; nol jalur host
  menulis field BCB/bootctrl bebas pra-LK/pra-recovery.
  Cacat parser yang ada kelas storage-taint DoS/overread
  (`stage` di-`strlen` tak terbatas di recovery, `command`
  di-`strcmp` tak terbatas di LK, penulis BCB LK menulis
  0x800 byte sebagian tak terinisialisasi), bukan kontrol.
  Retensi BCB brutal14 §6.4 sebagian tertutup: penulisan
  ulang awal `main` recovery mempertahankan `stage`+
  `reserved`+argumen sisa termasuk `--reason=`. Nilai
  utamanya diagnosis state unit dari dump misc kelak.
- **AVB di LK — libavb upstream utuh, taint storage**
  (brutal18-avb-lk.md): `avb_slot_verify` 0x60768 →
  `avb_vbmeta_image_verify` 0x61928 (magic, versi, safe-add
  semua offset/size, algoritma ≤5, hash+RSA) → iterator
  descriptor 0x5d11c (align, `num_bytes_following` ≤ sisa,
  safe-add) → validator per-tag (hash/hashtree/chain/footer)
  yang menuntut `num_bytes_following` persis jumlah
  field-nya (safe-add u64). Kunci publik vbmeta dipercaya
  hanya bila SHA-256-nya sama hash OEM tertanam
  (`avb_hal_verify_public_key` 0x5c030, RSA-2048 persis)
  atau device unlocked. Anti-rollback dari OTP group 2
  (`avb_hal_read_rollback_index` 0x5bf38, argumen location
  diabaikan — semua location indeks yang sama) + gerbang
  Tran terpisah `proinfo+0x220200` (magic `0x0d7a5525`).
  Hashtree tidak diverifikasi LK sendiri, hanya
  diterjemahkan jadi cmdline dm-verity kernel. Keanehan
  mati-oleh-gerbang: `validate_public_key_for_partition`
  0x5c1cc hanya menerima nama `"recovery"`; sampel vbmeta
  lokal ber-flags 2 provenance tak terverifikasi, tidak
  diklaim. Nol celah parser yang bisa diumpan host locked;
  penutupan peta gerbang jalur sah, nol kenaikan unbrick.
- **Init/fs_mgr/sepolicy recovery — rc tes pabrik ada,
  gerbangnya mati** (brutal18-init-fsmgr.md): init, fs_mgr,
  sepolicy, property service makan input ramdisk bertanda
  tangan/cmdline LK/DT/state partisi — nol permukaan host
  baru sebelum gerbang recovery brutal10/13. Temuan
  terpenting: `init.memtester.rc`/`init.flashtest.rc` hidup
  di ramdisk (`start adbd` + service tes + `mount_all`
  tranfs) dan LK bisa memilihnya via
  `androidboot.init_rc=` (boot mode 90; mode 91 flashtest
  plus `androidboot.selinux=permissive`), tetapi pemicunya
  flag string struct `dram_info` partisi (`recrety`→90,
  `recemmc`→91) yang ditulis alur tes LK sendiri — tanpa
  tulis partisi jalur mati oleh gerbang storage yang sama.
  `ro.vendor.tran_disable_selinux=851` mati di ramdisk
  (nol konsumen binary di 689 entri, pola nomor urut prop
  vendor); SELinux recovery enforcing dipaksa init sesudah
  load policy kecuali cmdline mode 91. First-stage mount
  dilewati total di recovery; mount per kebutuhan
  `EnsurePathMounted` atas `recovery.fstab` yang hash-nya
  identik `first_stage_ramdisk/fstab.mt6833`. Peluang
  unbrick gratis tidak berubah.
- **Platform publik — nol material baru** (brutal18-
  platform.md): sisir live 29 Des ±21:05–21:20 WIB sejak
  cutoff brutal14 (±19:04 WIB) tidak menemukan material
  yang menggerakkan vonis; permukaan "baru terindeks"
  semuanya material lama ledger, klaim vendor tanpa log,
  atau agregator karangan yang gugur. Satu koreksi
  kelengkapan, bukan vonis: TFM v4.3.0 (22 Des, chip
  MT6858/MT6899/MT6989) terlewat di brutal14 yang mencatat
  TFM V4.0.0 — tetap nol MT6833 baru, nol log. Nol log BROM
  0x0003 MT6833 Transsion, nol TXWIN/EP0-overflow baru, nol
  PoC/patch-diff CVE-2026-68669 (klaim PoC agregator =
  repo riset sendiri / tanpa repo-log yang bisa dibuka),
  nol PL-exploit MT6833 Transsion berlog, nol DA/auth bocor
  baru, nol dump BootROM MT6833 (katalog Zenofex 48 image,
  grep nol mt6833). OTA P661N tetap nol full OTA, 10
  incremental, terakhir 250723V660. Batas cakupan: primer
  telegramindex + HalabTech gagal fetch dan tidak diulang
  sesi ini (isi dari crawl + primer brutal9–14).
- **Panel R1+R2+R3 atas brutal17 — titik tetap**
  (brutal18-panel.md): O1/O2 tertutup sebagai peta (satu
  vtable picachu init-time; WDT 10 detik gugur sebagai
  gerbang wrap DA1/TXWIN), diff slot nol dampak, mismatch
  nama DA2 mengeraskan pasca-SLA — nilainya keyakinan +
  daftar gerbang menyempit, bukan massa peluang.
  Koordinator: kontrol K 5,85% [2,8–10,1 joint], unbrick
  gratis U 0,44% [0,1–1,7 joint envelope longgar; jangan
  kutip presisi], persis panel17. Sisa gerbang hidup:
  TXWIN gerbang HW akumulasi paket donor; wrap DA1 gerbang
  decode DRAM/DMA/chunk/isi dinamis donor; ekor recovery
  UVC host > .map > exFAT > HID > GPT gugur (union, bukan
  jumlah); permukaan kondisional pasca-SLA. Urutan
  penentu: (1) bukti tahap+identitas DA Phoenix, (2) donor
  segenerasi/uji DA2023, (3) satu boot LK baca
  murni/observasi recovery, (4) decode DRAM/DMA/chunk wrap
  donor, (5) uji host donor gerbang UVC/HID, (6) state
  cmdline/sboot/lock/PMT unit, (7) verifikasi ekor slot
  donor/BROM, (8) bedah offline bahan baru system/vendor
  sah + log UART. DeepSeek max konsisten terkuat; Gemini
  angka benar label cacat; Groq+Lightning 429 nol suara.
  Token DeepSeek panel18 tercatat 50.206; kumulatif
  684.103.
- **Lapangan tidak berubah:** bukti Phoenix gagal (error
  persis + tahap gagal + identitas DA + capture ada/tidak +
  keadaan HP) langkah pertama; lalu satu boot terencana
  cek LK hanya 6 command baca murni (hindari combo
  VolUp+VolDown yang mengalihkan pin USB ke UART); uji
  TXWIN/DA1 hanya donor sesudahnya. Jangan stream ke unit
  brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 19 — seclib-asn1/da1-da2-sisa/recovery-vendor/lateral/panel/platform (29 Des 2026)

Laporan: reports/2026-12-29/brutal19-{seclib-asn1,
da1-da2-sisa,recovery-vendor,lateral,panel,platform}.md.
Transkrip mentah panel (`panel19-raw/`) dikecualikan dari
repo. Pemilik unit brick dianonimkan di semua laporan;
binary firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — tidak ada cara unbrick
gratis baru yang terbukti putaran ini; empat sudut bedah
tertutup sebagai peta, satu ekor tak-terkuantifikasi baru
(H_hwinit) terdaftar, platform nol material baru, panel
atas brutal19 tidak menggeser titik.

- **Seclib ASN.1/DER + RSA internal — nol host-taint
  pra-auth** (brutal19-seclib-asn1.md): pengecualian
  brutal11 §8 / brutal16 §11 tertutup. Satu-satunya
  permukaan seclib yang bisa diumpan host sebelum auth
  adalah sig DA preloader (tanpa ASN.1, PSS ketat) dan
  ciphertext SLA DA2 (OAEP, sudah bersih). Parser ASN.1
  yang cacat hanya terjangkau dari storage (cert-chain
  preloader saat boot) atau host pasca-SLA (image/ext-sig
  DA2 sesudah otorisasi server berbayar) — bukan pintu
  free-unbrick unit locked preloader `0x2000` + DA2 SLA
  internal. Cacat nyata kelas sama di kedua binary
  (codebase seclib yang sama): desinkronisasi TBS ↔
  ekstraksi OID kelas CVE-2025-20730 berlaku juga di DA2
  (brutal16 belum menandainya eksplisit), panjang DER
  tanpa batas, offset payload GFH `[hdr+0x34]` tanpa cek
  ≤ total. Semuanya taint storage/pasca-SLA, nol titik.
- **DA1 pra-registry + isi handler DA2 pasca-SLA — ekor
  H_hwinit, set_rsc_info pasca-SLA**
  (brutal19-da1-da2-sisa.md): main DA1 `0x201700`
  menjalankan sync, environment setting, dan
  `cmd_set_hw_init_parameter` sebelum registrasi perintah
  `0x20A018` dan dispatcher `0x2031FC` — permukaan
  pra-SLA DA1 bukan hanya 21 handler terdaftar. Tahap
  environment/hw_init terbukti host-recv pra-registry,
  tetapi primitif kontrol + konsumen driver belum
  terbukti (isi: konfigurasi sah host — log, project,
  skip_erase_boot2, ufs_provision, dram bug-fix addr —
  plus dua tepi kelas DoS `len_byte=0` dan heap
  exhaustion); masuk sebagai ekor H_hwinit
  tak-terkuantifikasi sejajar ΔE_rec, nol titik, jangan
  dijumlah ke B|DA1. "228 fungsi luar closure" sebagian
  besar driver varian + library bersama, library download
  DA1 mati keterjangkauan. Kandidat kontrol pra-SLA lama
  (boot_to wrap `0x20233C`) tetap satu-satunya, penilaian
  brutal8/9 tidak berubah. Pasca-SLA, `set_rsc_info`
  `0x6A34` melemahkan policy img_auth secara nyata:
  menulis 256 byte ke offset pilihan host di partisi
  bernama mana pun yang ditemukan pir, tanpa cek policy
  `0x11BEC`, hanya cek `offset < size` bukan
  `offset+0x100 <= size`, dapat diulang per potongan —
  bukan bypass SLA, tetap butuh sesi SLA, nol titik U,
  nilai persistence saja bila SLA sudah dibayar. Dynamic
  partition map + sparse parser terikat bounds;
  OTP/eFuse/cert/UFS-config pasca-SLA kemampuan sah sesi
  SLA; tidak ada penulis global sensitif (lock, policy
  table, latch SLA) di band handler.
- **Recovery sisa + modul vendor/DTB — nol rantai**
  (brutal19-recovery-vendor.md): tidak ada rantai baru ke
  tulis partisi tanpa signature. Semua parser sisa yang
  dibedah berada pasca whole-file signature paket, taint
  state persisten dari OTA sah sebelumnya, atau taint
  host/SD sempit dengan cek rentang terbukti di instruksi.
  Crash/leak parser bukan rantai — hasil maksimal terbukti
  crash proses recovery/minadbd, reboot, atau baca-oracle
  terbatas. Modul vendor 0/197 signed tetapi loader hanya
  ramdisk bertanda tangan — nol jalur muat host. Peta
  tertutup, nol titik.
- **Lateral — nol baru** (brutal19-lateral.md): sudut tak
  terpikirkan (SCP/TEE/eSIM/RTC/OAEP-oracle dan inventaris
  lateral lama brutal4/7/8/9/16) mati gerbang/target;
  grep anti-daur-ulang atas seluruh ledger brutal sebelum
  klaim baru; klaim vendor tanpa log unit gugur eksplisit.
  Nol rantai free end-to-end baru, nol titik.
- **Platform publik — nol material baru**
  (brutal19-platform.md): sisir live 29 Des ±22:18–22:25
  WIB sejak cutoff brutal18 (±21:20 WIB) tidak menemukan
  material yang menggerakkan vonis. Nol log BROM 0x0003
  MT6833 Transsion, nol TXWIN/EP0-overflow baru, nol
  PoC/patch-diff CVE-2026-68669, nol DA/auth bocor baru,
  nol dump BootROM MT6833. Batas cakupan: sebagian batch
  fetch primer (HalabTech, telegramindex) kedaluwarsa/
  gagal dan tidak diulang sesi ini — celah cakupan, bukan
  bukti isi.
- **Panel R1+R2+R3 atas brutal19 — titik tetap**
  (brutal19-panel.md): empat sudut nol titik, satu ekor
  baru H_hwinit di luar titik/rumus/rentang sejajar
  ΔE_rec. Koordinator: kontrol K 5,85% [2,8–10,1 joint],
  unbrick gratis U 0,44% [0,1–1,7 joint envelope longgar;
  komponen tertulis maks 1,525%, selisih envelope bukan
  penampung ekor; jangan kutip presisi], persis panel18.
  Sisa gerbang hidup persis panel18 + H_hwinit: TXWIN
  gerbang HW akumulasi paket donor; wrap DA1 gerbang
  decode DRAM/DMA/chunk/isi dinamis donor; hw_init
  gerbang primitif+konsumen driver; ekor recovery ΔE_rec
  urut UVC host > .map > exFAT > HID > GPT gugur (union,
  bukan jumlah); permukaan kondisional pasca-SLA termasuk
  set_rsc_info tanpa policy dan desync ASN.1 (semua
  pasca-SLA/storage, nol U). Urutan penentu: (1) bukti
  tahap+identitas DA sesi berbayar gagal + capture EMSG
  ada/tidak, (2) donor segenerasi/uji DA2023, (3) satu
  boot LK baca murni/observasi recovery, (4) decode
  DRAM/DMA/chunk wrap donor, (5) tuntas konsumen
  hw_init/environment offline, (6) uji host donor TXWIN +
  UVC/HID, (7) state cmdline/sboot/lock/PMT unit,
  (8) bedah offline bahan baru + log UART. Suara panel
  tipis (DeepSeek penuh; Groq/Gemini/OpenRouter 429 nol
  suara — nol suara bukan dukungan/penolakan); 7 rantai
  spekulatif model lemah semua gugur taint/aritmetika
  sesudah verifikasi balik ke laporan. Token DeepSeek
  panel19 tercatat 98.188 + R3 kosong; kumulatif 782.291
  + R3.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu satu boot
  terencana cek LK hanya command baca murni (hindari combo
  VolUp+VolDown yang mengalihkan pin USB ke UART); uji
  TXWIN/DA1 hanya donor sesudahnya. Jangan stream ke unit
  brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 20 — hwinit-konsumen/seclib-isi/txwin-endgame/lk-sisa/panel/platform (29 Des 2026)

Laporan: reports/2026-12-29/brutal20-{hwinit-konsumen,
seclib-isi,txwin-endgame,lk-sisa,panel,platform}.md.
Transkrip mentah panel (`panel20-raw/`) dikecualikan dari
repo. Pemilik unit brick dianonimkan di semua laporan;
binary firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — tidak ada cara unbrick
gratis baru yang terbukti putaran ini; ekor H_hwinit
melemah, endgame TXWIN terpetakan ke target seccfg/flag
DA, LK dan platform nol, panel atas brutal20 tidak
menggeser titik.

- **Konsumen hw_init/environment DA1 — sah/mati, H
  melemah** (brutal20-hwinit-konsumen.md): tidak ditemukan
  primitif host pra-registry baru. Field yang terbukti
  konsumennya adalah konfigurasi sah (log_level,
  log_channel, system_os, skip_erase_boot2, project type);
  ufs_provision, project struct selain `+0x14`, charger
  param, dan dram bug-fix addr tampak mati (tidak ada
  pembaca langsung DA1/DA2). Bukti ini melemahkan ekor
  H_hwinit brutal19, tetapi belum menolakkannya mutlak:
  celah struct-escape/ops (blx, DRAMC/PMIC) belum
  tertutup. Nol titik.
- **Isi seclib — HW, e=65537** (brutal20-seclib-isi.md):
  tidak ada kompresor SHA-256 SW dan tidak ada bignum RSA
  SW di jalur seclib preloader/DA2-PSS; keduanya wrapper
  ke engine kripto HW yang sama. Eksponen RSA tetap
  65537 (`0x10001`) di kedua binary; modulus HW tanpa
  validasi SW tidak terjangkau host pra-auth (taint
  storage/pasca-SLA). Pengecualian brutal19 §10 tertutup,
  vonis pra-auth/pasca-SLA tidak berubah. Nol titik.
- **TXWIN endgame — picachu mati, seccfg+flag DA rantai
  teoritis kode bersyarat HW**
  (brutal20-txwin-endgame.md): vtable picachu `0x2768A4`
  mati sebagai target endgame — konsumen dispatch hanya
  di jalur boot sesudah handshake gagal/timeout, dan
  setter menimpa balik pointer itu sebelum dispatch
  pertama. Rantai teoritis ada di level kode untuk dua
  gerbang verifikasi: pointer struct seccfg `0x2769D0`
  (paket 8, dibaca dispatcher DA-verify dan boot
  img-auth sesudah jendela EP0) dan flag DA-verified
  (di luar paket 6–8, dibaca gerbang jump DA). Tidak ada
  target yang secara kode membuka SLA, dan tidak ada
  flag yang membuka storage. Semua bersyarat gerbang HW
  yang sama: akumulasi bulk pra-handshake dan tulis EP0
  belum uji perangkat. Nol titik baru.
- **LK sisa — nol** (brutal20-lk-sisa.md): tidak ada
  host-taint pra-auth baru di luar ledger. Parser
  fastboot dalam berbatas keras; env para/FDT/logo/
  SSPM/MCUPM storage-taint atau tidak ada loader-nya di
  LK — storage-taint bukan tuas dari locked. Nol titik.
- **Platform publik — nol** (brutal20-platform.md):
  sisir live 29 Des ±23:06–23:15 WIB sejak cutoff
  brutal19 (±22:25 WIB) tidak menemukan material yang
  menggerakkan vonis. Nol log BROM 0x0003 MT6833
  Transsion, nol TXWIN/EP0-overflow baru, nol
  PoC/patch-diff CVE-2026-68669, nol DA/auth bocor baru,
  nol dump BootROM MT6833. Nol titik.
- **Panel R1+R2+R3 atas brutal20 — titik tetap**
  (brutal20-panel.md): koordinator kontrol K 5,85%
  [2,8–10,1 joint], unbrick gratis U 0,44% [0,1–1,7
  joint envelope longgar], persis panel19; H_hwinit
  melemah, belum nol, tetap di luar titik/rumus/rentang.
  Sisa gerbang hidup persis panel19 dengan target
  endgame TXWIN seccfg/flag DA (bukan picachu, bukan
  SLA/storage). Suara panel tipis (DeepSeek penuh,
  GPT-OSS R1 diagnostik, tiga lainnya nol suara — nol
  suara bukan dukungan/penolakan).
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu donor
  segenerasi/uji DA2023; satu boot LK baca murni; decode
  DRAM/DMA/chunk wrap donor; uji host donor TXWIN +
  UVC/HID. Jangan stream ke unit brick. Free unbrick
  BELUM tercapai.

## BRUTAL PUTARAN 21 — da-generasi/kernel-modul/panel/platform/preloader-dispatcher/txwin-verifikasi (29–30 Des 2026)

Laporan: reports/2026-12-29/brutal21-{da-generasi,
kernel-modul,panel,platform,preloader-dispatcher,
txwin-verifikasi}.md. Transkrip mentah panel
(`panel21-raw/`) dikecualikan dari repo. Pemilik unit
brick dianonimkan di semua laporan; binary firmware
tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — tidak ada cara unbrick
gratis baru yang terbukti putaran ini; signer DA
2023=2024 terputus offline, endgame TXWIN menyempit ke
satu pointer + satu flag, satu primitif OOB-read baru
kelas info-leak/DoS, kernel nol, panel praktis tidak
menggeser titik.

- **Signer DA2023 = DA2024, K2, g_eff 0,561**
  (brutal21-da-generasi.md): koreksi brutal11/12 —
  generasi signer terputus offline dan jawabannya SAMA.
  Kunci publik verifikasi D7 compiled-in di preloader
  acuan (modulus 256 B K2 di VA `0x2684E8`); DA1+DA2
  pasangan Dec-2023 dan Nov-2024 keempatnya lolos
  RSA-PSS di bawah K2 yang sama. Skenario rotasi signer
  2023–2024 mati; pasangan 2023 bukan kandidat kedua —
  D7 menerima 2023 iff menerima 2024. Satu bit tersisa:
  K2 unit brick sama dengan K2 acuan atau tidak.
  Panel21: g2024 = g_eff = 0,561.
- **TXWIN — satu pointer + satu flag**
  (brutal21-txwin-verifikasi.md): rantai brutal20
  terkonfirmasi di level kode, endgame menyempit ke
  satu pointer seccfg `0x2769D0` (dua field) + satu
  flag byte DA-verified `0x272158`. D4 keluar dari
  daftar target keputusan. DA unsigned diterima bila
  field `+0=0` (tinggi di level kode); tercapainya via
  TXWIN belum terbukti — penentu tetap gerbang HW donor
  dan bukti lapangan.
- **GET_DESCRIPTOR OOB leak — primitif baru pra-auth**
  (brutal21-preloader-dispatcher.md): `GET_DESCRIPTOR`
  tipe string tidak mengecek indeks string; idx ≥6
  (tabel sah 0–5) membaca .data/GOT sesudah tabel
  sebagai pointer sumber — OOB read/crash pra-handshake,
  kelas info-leak/DoS (≤255 B per request). Bukan tulis,
  bukan auth/SLA/storage, tidak membuka DA. Dispatcher
  24 cmd terkonfirmasi lengkap, tidak ada cmd tersembunyi.
- **Kernel/modul — nol** (brutal21-kernel-modul.md):
  inventaris 189 modul `modules.load.recovery` tuntas;
  tidak ada modul filesystem/HID/usb-storage/UVC
  (parser kelas itu built-in GKI), 0/189 bertanda tangan,
  CFI aktif. CVE publik yang cocok ke modulnya sendiri
  hampir nol yang hidup. Nol titik.
- **Platform publik — nol** (brutal21-platform.md):
  sisir live 29 Des ±23:47–23:55 WIB sejak cutoff
  brutal20 tidak menemukan material yang menggerakkan
  vonis. Nol titik.
- **Panel R1+R2+R3 atas brutal21 — titik praktis tetap**
  (brutal21-panel.md): koordinator kontrol K 5,93%
  [2,8–10,1 joint] (naik +0,08pp artefak koreksi
  aritmetika jangkar), unbrick gratis U 0,44%
  [0,1–1,7 joint envelope longgar], persis panel20.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu donor
  segenerasi; satu boot LK baca murni; uji host donor
  TXWIN. Jangan stream ke unit brick. Free unbrick
  BELUM tercapai.

## BRUTAL PUTARAN 22 — k1k2-oracle/kernel-usb/ep0-leak/agent-team/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal22-{k1k2-oracle,
kernel-usb,ep0-leak,agent-team,panel,platform}.md.
Transkrip mentah panel/agent (`panel22-raw/`,
`brutal22-raw/`, `brutal22-work/`) dikecualikan dari
repo. Pemilik unit brick dianonimkan di semua laporan;
binary firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — tidak ada cara unbrick
gratis baru yang terbukti putaran ini; label kunci DA2
terkoreksi, kernel USB mati dua lapis, leak EP0 bukan
oracle K2, second opinion agent mengonfirmasi rantai
TXWIN, panel tidak menggeser titik.

- **K1/K2 oracle — koreksi label brutal21**
  (brutal22-k1k2-oracle.md): K2 hanya hidup di preloader
  P661N; K1 adalah kunci root image Transsion lintas
  chip. Modulus SLA/EMSG DA2 2023 = 2024 byte-identik;
  yang berotasi 2023→2024 adalah modulus OEM cert1-root
  (2023 M23, 2024 = K1), bukan kunci SLA. Satu bit
  tersisa tetap: K2 unit brick sama dengan K2 acuan
  atau tidak.
- **Kernel USB — mati** (brutal22-kernel-usb.md): lead
  composite wIndex mati di Image 5.10.209 (FunctionFS
  tanpa `get_alt`, `ffs_func_set_alt` memask `&0xff`);
  USB-audio CVE kelas OOB-read gerbang host, bukan
  tulis. Nol titik.
- **EP0 leak — bukan oracle K2/seccfg/flag**
  (brutal22-ep0-leak.md): dari 250 kata idx 6–255 hanya
  20 menunjuk image/SRAM, nol menunjuk BSS; K2, seccfg,
  dan flag DA tidak terbaca lewat jalur ini. Nilai
  maksimal fingerprint layout/kode bersyarat. Nol titik.
- **Second opinion agent team — rantai TXWIN utuh**
  (brutal22-agent-team.md): dua agent lokal independen
  mengonfirmasi rantai kode brutal20/21 (DMA RX tanpa
  clamp, penulis tunggal seccfg, flag tanpa clear, nol
  reset/barrier), nol target/konsumen baru; korupsi
  perantara antar-paket + caller IRQ jadi pertanyaan
  terbuka berikutnya. Peluang relatif TETAP.
- **Platform publik — nol** (brutal22-platform.md):
  sisir live 30 Des ±01:21–01:30 WIB sejak cutoff
  brutal21 tidak menemukan material yang menggerakkan
  vonis. Nol titik.
- **Panel R1+R2+R3 atas brutal22 — titik tetap**
  (brutal22-panel.md): koordinator kontrol K 5,93%
  [2,8–10,1 joint], unbrick gratis U 0,44%
  [0,1–1,7 envelope longgar], persis panel21.

## BRUTAL PUTARAN 23 — txwin-perantara/rs4-mt6768/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal23-{txwin-perantara,
rs4-mt6768,panel,platform}.md. Transkrip mentah panel
(`panel23-raw/`) dikecualikan dari repo. Pemilik unit
brick dianonimkan; binary
firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — peluang TXWIN TURUN:
akumulasi antar-paket tidak bertahan di kode acuan;
blob signer RS4 tetap kandidat belum terverifikasi.

- **TXWIN perantara — akumulasi tidak bertahan,
  peluang TURUN** (brutal23-txwin-perantara.md):
  korupsi perantara bukan kendala nilai mustahil, tapi
  di semua fase bulk OUT terbaca konsumen tty/poll-count
  menyalin isi URB RX lalu menolkan offset RX sesudah
  tiap paket; satu-satunya loop poll-tanpa-konsumen
  (enumerasi pra-configured) tidak bisa menemukan
  endpoint bulk. Rantai kode TXWIN→seccfg/flag tetap,
  gerbang menyempit ke mekanisme handler-tanpa-konsumen
  yang tidak ada di kode terbaca; sisa risiko perilaku
  HW (count/FIFO/IRQ) belum uji perangkat. Keyakinan
  sedang-tinggi.
- **RS4/MT6768 — kandidat tetap, peta wrap generik**
  (brutal23-rs4-mt6768.md): blob RS4 `fce5968b…` tetap
  belum terverifikasi signer DA (nol DA MT6789 lokal
  untuk uji PSS penentu); label sah "kandidat modulus
  signer-DA RS4". Peta wrap DA1 MT6768 sekelas MT6833
  (chunk penentu #49971/#49972 sama), relevansi ke
  P661N nol sebagai jalur, tidak menggeser g.
- **Platform publik — nol** (brutal23-platform.md):
  sisir live 30 Des ±01:33–01:40 WIB sejak cutoff
  brutal22 tidak menemukan material yang menggerakkan
  vonis. Nol titik.
- **Panel R1+R2+R3 atas brutal23 — A/K/U turun**
  (brutal23-panel.md): A 1,8% → 0,05% [0,01–0,30],
  koordinator kontrol K 5,93% → 4,26% [1,81–7,58
  joint], unbrick gratis U 0,44% → 0,30% [mekanis
  0,109–0,689; envelope longgar 0,1–1,5]; g, B|DA1,
  L, R tidak bergerak. Sebab tunggal: akumulasi TXWIN
  antar-paket runtuh di kode acuan; sisa A hanya
  mekanisme HW di luar kode terbaca, didominasi count
  paket oversized host-custom belum uji perangkat.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu donor
  segenerasi. Jangan stream ke unit brick. Free
  unbrick BELUM tercapai.

## BRUTAL PUTARAN 24 — wrap-gerbang/otg-host/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal24-{wrap-gerbang,
otg-host,panel,platform}.md. Transkrip mentah panel
(`panel24-raw/`) dikecualikan dari repo.
Pemilik unit brick dianonimkan; binary firmware tidak
masuk repo (hash + metadata saja). **Free unbrick
BELUM tercapai** — gerbang wrap DA1 menyusut dari
empat menjadi satu perilaku HW donor-only; peta
aktivasi host recovery tuntas bersyarat, peluang
unbrick tidak digeser putaran ini.

- **DA1 wrap — empat gerbang jadi satu**
  (brutal24-wrap-gerbang.md): decode DRAM tertutup
  bersyarat varian (semua varian P661N RAM ≥4 GiB);
  I-cache tertutup dua arah (closure recv maks
  1 line/set bila nyala; `ctrl_ram_test` mematikan
  I+D-cache sehingga fetch sesudah timpa membaca byte
  segar — membalik vonis brutal9 yang menutup jalur
  fetch); chunk penyeberang `0xFFFFFFFF` menyatu ke
  gerbang DMA gap. Satu-satunya gerbang HW tersisa:
  perilaku QMU USB menulis ke BootROM/gap
  tak-terpetakan (±32 chunk paparan) — selesai
  done+actual atau hang tanpa done; hanya donor yang
  bisa memutuskan. Keyakinan kontrol bersih naik ke
  penilaian ±15–30% (dari ±5–10% brutal9; penilaian,
  bukan ukur), probabilitas unbrick gratis keseluruhan
  tidak digeser tanpa donor.
- **Recovery OTG host — peta aktivasi tuntas
  bersyarat** (brutal24-otg-host.md): satu-satunya
  penulis `tran_otg_enable=1` tanpa userspace adalah
  `tran_otg_probe`, syarat lengkap node DTBO
  `tran,otg_fun` bind + device `tran,chg_fun`
  ditemukan + kata boot-mode `atag,boot[2] != 0`;
  prop/init/module-param/menu-state negatif tuntas;
  konsumen gerbang hanya `extcon-mtk-usb.ko` dan
  `tcpc_class.ko`. Nilai boot-mode recovery=2 dugaan
  kuat bersyarat (enum MTK), penulis `atag,boot` di LK
  belum ter-xref dan bukti perangkat nol — bukan
  terbukti menyala, peluang unbrick tidak berubah.
- **Platform publik — nol** (brutal24-platform.md):
  sisir live 30 Des ±01:49–01:50 WIB sejak cutoff
  brutal23 tidak menemukan material yang menggerakkan
  vonis. Nol titik.
- **Panel R1+R2+R3 atas brutal24 — B|DA1/K/U naik**
  (brutal24-panel.md): B|DA1 7,5% [5–10] → 20%
  [10–30]; koordinator kontrol K 4,26% → 11,26%
  [3,61–22,13 joint]; unbrick gratis U 0,30% → 0,53%
  [mekanis 0,167–1,160; envelope longgar 0,1–1,9];
  A, g, L, R tidak bergerak, OTG Δ0 numerik. Sebab
  tunggal: gerbang wrap DA1 menyusut empat menjadi
  satu perilaku QMU. Penentu berikutnya: bukti sesi
  berbayar gagal (bit g+R), lalu uji donor segenerasi
  QMU gap/ROM done-vs-hang + sesi ram_test.
- **Lapangan tidak berubah:** bukti sesi berbayar
  gagal (error persis + tahap gagal + identitas DA +
  capture ada/tidak + keadaan HP) langkah pertama;
  lalu donor segenerasi. Jangan stream ke unit brick.
  Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 25 — qmu-decerr/atag-boot/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal25-{qmu-decerr,
atag-boot,panel,platform}.md. Transkrip mentah panel
(`panel25-raw/`) dikecualikan dari repo.
Pemilik unit brick dianonimkan; binary firmware tidak
masuk repo (hash + metadata saja). **Free unbrick
BELUM tercapai** — cabang hang-bus QMU praktis gugur
dan discard+done jadi cabang paling mungkin, tetapi
stop-tanpa-done tetap hidup; rantai boot-mode
recovery→OTG enable tertutup sampai instruksi di
acuan. Keduanya belum bukti perangkat. Panel menaikkan
B|DA1/K/U moderat; platform nol material baru.

- **QMU DECERR — hang bus gugur, discard condong,
  stop tetap hidup** (brutal25-qmu-decerr.md):
  interconnect kelas ini menjawab alamat tak-terdecode
  dengan DECERR (default slave) dan ROM slave terpetakan
  menolak/mengabaikan tulis, jadi "tidak ada yang
  menjawab bus" cabang paling tidak mungkin. Persoalan
  bergeser: QMU mengabaikan BRESP error lalu
  menyelesaikan GPD, atau berhenti seperti error RX yang
  dikenalnya. Taksonomi error QMU driver resmi hanya
  checksum/length/ZLP, nol bit bus-error — bukti publik
  condong abaikan/discard, filosofi stop-bukan-skip
  menjaga cabang stop senyap. Penilaian (bukan ukur):
  done+actual penuh/discard ±55–75%, QMU
  stop/exception tanpa done ±20–40%, done parsial <5%,
  interconnect tanpa respons <5%. Gerbang tidak
  tertutup; penentu tetap donor.
- **Atag boot — rantai recovery→OTG tertutup di
  acuan** (brutal25-atag-boot.md): `atag,boot` ditulis
  LK sebagai `{3, 0x41000802, g_boot_mode, storage_type}`
  ke `/chosen`; recovery partisi (BCB `boot-recovery`,
  tombol, meta-info `PLPL` mode 2) memberi
  `g_boot_mode=2` tiga jalur instruksi, memenuhi syarat
  `tran_otg_probe` menulis `tran_otg_enable=1` asal node
  DTBO bind + `tran,chg_fun` ada. Overlay DTBO acuan
  terverifikasi tuntas (59 fragment, nol label fixup
  hilang, node `tran_battery`/`tran_otg` ada; DTBO a/b
  overlay identik, beda hanya metadata AVB). Nuansa:
  `fastboot boot` image recovery menimpa mode 0, host
  OTG mati di skenario itu. Belum terbukti: kesamaan
  LK/DTBO/BCB unit brick, probe runtime, konflik
  gadget vs host. Peluang unbrick tidak dinaikkan.
- **Platform publik — nol** (brutal25-platform.md):
  sisir live 30 Des ±02:21–02:23 WIB sejak cutoff
  brutal24 tidak menemukan material yang menggerakkan
  vonis. Nol titik.
- **Panel R1+R2+R3 atas brutal25 — B|DA1/K/U naik
  moderat** (brutal25-panel.md): B|DA1 20% [10–30] →
  27% [14–38]; K 11,26% → 15,19% [5,05–27,96 joint];
  U 0,53% → 0,65% [mekanis 0,214–1,349; envelope
  longgar 0,1–2,0]; L 0,13% [0,02–0,40] Δ0. Sebab
  tunggal: p(QMU lolos) 0,30 [0,15–0,45] → 0,40
  [0,22–0,58], kredit parsial atas taksonomi error
  `mtu3_qmu` yang dibaca utuh, bukan adopsi cabang
  discard+done 55–75% secara penuh. A, g, R, S/Q Δ0;
  OTG Δ0 numerik. Penentu berikutnya tetap donor
  segenerasi + bukti sesi berbayar gagal.
- **Lapangan tidak berubah:** bukti sesi berbayar
  gagal (error persis + tahap gagal + identitas DA +
  capture ada/tidak + keadaan HP) langkah pertama;
  lalu donor segenerasi. Jangan stream ke unit brick.
  Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 26 — da2-sisa/emsg-replay/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal26-{da2-sisa,
emsg-replay,panel,platform}.md. Transkrip mentah
panel (`panel26-raw/`) dikecualikan dari repo.
Pemilik unit brick dianonimkan; binary firmware tidak
masuk repo (hash + metadata saja). **Free unbrick
BELUM tercapai** — permukaan DA2 kini tuntas sampai
isi handler sisa dan tidak ada pelemah policy kedua;
syarat replay EMSG terenumerasi tuntas menurut kode,
tetapi bahannya (capture seunit) belum diketahui ada.
Keduanya belum bukti perangkat, peluang tidak
digeser putaran ini.

- **DA2 sisa — registry tuntas, nol handler
  tersembunyi** (brutal26-da2-sisa.md): registrasi
  hanya dari dua registry; pra-SLA persis 7 entri
  (4 devctrl hidup 0x40013/0x2000B/0x2000C/0x40016,
  nol baca/tulis partisi/register pra-SLA);
  pasca-SLA efektif 12 major + 28 devctrl. Isi sisa
  yang di brutal14 hanya nama/kelas kini dibedah.
  Nol penulis global sensitif dari handler mana pun;
  pelemah policy di dalam sesi tetap `set_rsc_info`
  brutal19, tidak ada yang kedua sekelas. Handler
  baca/tulis register dan `set_update_fw` lebih mati
  dari catatan brutal14 (allowlist kosong; validator
  stub selalu gagal).
- **EMSG replay — syarat kode tuntas, bahan belum
  ada** (brutal26-emsg-replay.md): EMSG sah untuk
  HRID[0:8] unit itu, tertangkap utuh byte+panjangnya,
  di sesi DA2 yang belum ter-latch sesudah `0x40013`
  di sesi yang sama, pada DA2 bermodulus SLA yang
  sama — perlu dan (menurut kode) cukup. Random sesi,
  waktu, expiry, counter, model, dan versi DA
  eksplisit bukan syarat; satu percobaan SLA per sesi
  (gagal melatch, ulang sesi dari awal, bukan lockout
  permanen). Belum diketahui ada capture EMSG unit
  target, format sesi berbayar persis belum teramati,
  replay belum diuji di perangkat — R tidak digeser.
  Paket bukti capture minimum + matriks keputusan
  offline dirinci di laporan.
- **Platform publik — nol** (brutal26-platform.md):
  sisir live 30 Des ±02:53–02:55 WIB sejak cutoff
  brutal25 tidak menemukan material yang menggerakkan
  vonis. Nol titik.
- **Panel R1+R2+R3 atas brutal26 — Δsemua 0 persis**
  (brutal26-panel.md): K 15,19% [5,05–27,96 joint]
  Δ0, U 0,65% [mekanis 0,214–1,349; envelope longgar
  0,1–2,0] Δ0, R 0,03% [0–0,15] Δ0; A/g/B|DA1/B/E/L
  Δ0. Brutal26 menutup permukaan DA2 dan menajamkan
  syarat EMSG, bukan menggeser probabilitas; gerbang
  dominan tetap g×QMU dan bahan capture seunit.
- **Lapangan tidak berubah:** bukti sesi berbayar
  gagal (error persis + tahap gagal + identitas DA +
  capture ada/tidak + keadaan HP) langkah pertama;
  lalu donor segenerasi. Jangan stream ke unit brick.
  Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 27 — da1-dispatcher/lk-dump/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal27-{da1-dispatcher,
lk-dump,panel,platform}.md. Pemilik unit brick
dianonimkan; binary firmware tidak masuk repo (hash +
metadata saja). **Free unbrick BELUM tercapai** —
dispatcher/devctrl DA1 tuntas offline dengan satu jebakan
latch error yang mengikat urutan sesi, dan oracle baca LK
locked terpetakan persis termasuk lubangnya. Keduanya
belum bukti perangkat; panel hanya menggeser p(sesi).

- **DA1 dispatcher — tuntas, latch error jebakan sesi**
  (brutal27-da1-dispatcher.md): registry tunggal 22 entri
  (7 major + 15 devctrl termasuk 2 sentinel), nol
  registrasi kondisional/handler tersembunyi. Handler
  yang return status `0xCxxxxxxx` (selain kode tak dikenal
  `0xC0010003/4`) melatch sesi permanen — sesudah itu
  `boot_to`/`ram_test`/`init_dram` ditolak `0xC0010001`
  sebelum handler jalan, nol penulis pembersih latch di
  binary. Jadi ram_test gagal range (`0xC004000B`) atau
  pattern (`0xC004000A`) meracuni sesi, bukan bisa diulang
  di sesi sama; percobaan pertama harus lolos. Syarat
  range bisa dihindari total: `dram_size` masih 0 sebelum
  `cmd_init_dram` sukses dan start=size=0 lolos validasi
  terhadap dram_size berapa pun termasuk 0, pattern
  nol-byte tidak menyentuh DRAM, return 0 — `init_dram`
  bukan syarat ram_test/boot_to dan melewatinya
  menghilangkan satu sumber error pelatch. Cache-off+MMU
  ram_test pertama permanen dalam sesi (cache-on nol
  caller). Usulan masukan panel (penilaian laporan, bukan
  adopsi): p(sesi) 0,90 → 0,95 [0,85–0,99]. Sisa penentu
  jalur B kembali ke QMU gap/ROM dan g signer, bukan
  dispatcher.
- **LK `oem dump` — seccfg utuh bisa, misc/GPT tidak**
  (brutal27-lk-dump.md): allowlist 27 pointer/25 unik
  terdecode ulang cocok brutal11; 24 teresolusi ke entri
  partisi LK (termasuk `preloader` → entri sintetik slot
  aktif), 1 entri mati nama `vendor_bootmd1img` (tidak ada
  di GPT sehat maupun sintetik). Nol bypass allowlist dari
  bentuk argumen (strcmp persis, pemisah tepat 1 char,
  suffix `_a/_b` ditolak, slot nonaktif hanya lewat
  `set_active`+reboot yang menulis misc). `misc` (BCB +
  bootctrl) dan GPT mentah tidak bisa di-dump; `seccfg`
  justru bisa utuh. Alternatif baca di luar dump hanya
  oracle sempit: `getvar` (nama/ukuran/tipe + snapshot
  slot bootctrl + secure/unlocked), `oem lks` (1 bit state
  seccfg), `flashing get_unlock_ability`, `oem
  dump_pllk_log` + dump `expdb` (log parsial tak
  terjamin), `oem get_socid`. Nol alternatif baca mentah
  misc/GPT di 31 command locked; sisa inferensi layout
  stok + oracle sempit itu.
- **Platform publik — nol** (brutal27-platform.md):
  sisir live 30 Des ±03:25–03:27 WIB sejak cutoff
  brutal26 tidak menemukan material yang menggerakkan
  vonis. Nol log BROM 0x0003 MT6833 Transsion, nol PoC
  CVE-2026-68669 bernama repo selain repo riset sendiri.
- **Panel R1+R2+R3 atas brutal27 — p(sesi) naik**
  (brutal27-panel.md): p(sesi) 0,90 → 0,93 [0,85–0,99]
  (adopsi sebagian usul bedah 0,95), B|DA1 27% → 28%
  [14–39], K 15,19% → 15,75% [5,05–28,68 joint],
  U 0,65% → 0,67%. A/g/QMU/kontrol/build/L/R Δ0;
  gerbang dominan tetap g signer DA1 + QMU + capture R.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu donor
  segenerasi. Jangan stream ke unit brick. Free unbrick
  BELUM tercapai.

## BRUTAL PUTARAN 28 — recovery-state/preloader-build/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal28-{recovery-state,
preloader-build,panel,platform}.md. Pemilik unit brick
dianonimkan; binary firmware tidak masuk repo (hash +
metadata saja). **Free unbrick BELUM tercapai** — tidak
ada rantai baru dari recovery/sideload maupun build
preloader lain lokal; panel Δ0 semua, platform nol
material baru.

- **Recovery menu/state + sideload — tertutup, satu
  koreksi** (brutal28-recovery-state.md): tidak ada
  rantai baru ke tulis partisi bebas/bypass signature.
  Koreksi brutal24: menu recovery diam tidak selalu
  `sys.usb.config=none` — bila `ro.debuggable` benar
  atau verifiedbootstate `orange`, gadget `adb` terikat,
  konflik peran FunctionFS vs OTG host pada musb-hdrc
  belum teruji perangkat. Command minadbd 8/9 hanya
  terdaftar pada rescue (`rescue-wipe`/`rescue-getprop`),
  bukan sideload biasa; CNXN tanpa AUTH tapi dispatcher
  tetap allowlist, bukan shell bebas. Socket recovery
  lokal 1 byte `f`/`r` bukan permukaan host USB.
- **Preloader build lain lokal — tuntas, nol jalur baru**
  (brutal28-preloader-build.md): lokal tidak ada build
  preloader Transsion MT6833 lain selain acuan 20250106
  (slot A/B byte-identik di region TXWIN/dispatcher/K2).
  Samsung A146P 2026: TXWIN tanpa clamp cap 0x400 baru
  (patch CVE-2026-68669 belum terlihat), dispatcher
  justru dipangkas keras tinggal 8 cmd. K2 tetap
  eksklusif acuan P661N, nol di semua build lain sesi
  ini. Bit-K2 hanya bisa dijawab bahan Transsion
  pasca-20250106 atau uji perangkat.
- **Platform publik — nol** (brutal28-platform.md):
  sisir live 30 Des ±04:20–04:32 WIB, nol material baru
  penggerak vonis sejak cutoff brutal27.
- **Panel R1+R2+R3 — Δ0 semua** (brutal28-panel.md):
  K 15,75% [5,05–28,68 joint] Δ0, U 0,67% [mekanis
  0,214–1,372; envelope 0,1–2,0] Δ0, A/g/p(sesi)/B|DA1/
  B/E/L/R Δ0.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu donor
  segenerasi. Jangan stream ke unit brick. Free unbrick
  BELUM tercapai.

## BRUTAL PUTARAN 29 — DA generasi diff/Samsung dispatcher/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal29-{da-generasi-diff,
samsung-dispatcher,panel,platform}.md. Pemilik unit brick
dianonimkan; binary firmware tidak masuk repo (hash +
metadata saja). **Free unbrick BELUM tercapai** — pasangan
DA 2023 tidak memberi keunggulan pra-SLA atas 2024, dan
pemangkasan dispatcher Samsung tidak menutup TXWIN.

- **DA 2023 vs 2024 — 2024 hardening, bukan gerbang baru**
  (brutal29-da-generasi-diff.md): latch dispatcher identik
  semantik di keempat binary, tidak bisa dibersihkan
  (brutal27 berlaku persis); wrap `boot_to`/recv identik
  (len host tanpa clamp, tujuan `0x40000000`, chunk DMA
  `0xFC00`, hash DA2 tertanam memaku pasangan segenerasi,
  silang 2023↔2024 gagal hash terukur). Kelebihan 2023
  semua pasca-SLA (4 devctrl efektif ekstra) di balik
  gerbang yang sama; satu-satunya beda wrap-kelas
  pra-SLA (validasi ram_test `S+Z` 64-bit) mensyaratkan
  init_dram sukses + pattern destruktif, bukan primitif
  kontrol. Pasangan utama tetap 2024.
- **Samsung A146P dispatcher — 24→8 cmd, TXWIN tetap**
  (brutal29-samsung-dispatcher.md): pemangkasan
  terkonfirmasi independen (8 cmd unik
  `80/D5/D7/D8/E7/FC/FD/FE`); 16 cmd hilang termasuk
  seluruh permukaan baca/tulis memori/PMIC/storage
  pra-auth selain gerbang DA. Yang tidak berubah justru
  penentu: gerbang `D7→D5`, jalur RX/EP0 TXWIN, cacat
  indeks string GET_DESCRIPTOR — bukan bukti patch
  CVE-2026-68669, tidak menutup lead TXWIN.
- **Platform publik — nol** (brutal29-platform.md):
  sisir live 30 Des ±04:51–04:53 WIB, nol material baru
  penggerak vonis sejak cutoff brutal28.
- **Panel R1+R2+R3 — Δ0 semua** (brutal29-panel.md):
  K 15,75% [5,05–28,68 joint] Δ0, U 0,67% [mekanis
  0,214–1,372; envelope 0,1–2,0] Δ0, A/g/p(sesi)/B|DA1/
  B/E/L/R Δ0.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  langkah pertama; lalu donor segenerasi. Jangan stream
  ke unit brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 30 — adbd recovery/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal30-{adbd-recovery,
panel,platform}.md. Unit brick anonim; binary firmware
tidak masuk repo (hash + metadata saja). **Free unbrick
BELUM tercapai** — tidak ada rantai adbd→tulis partisi
untuk unit locked hijau.

- **adbd recovery — tertutup berlapis**
  (brutal30-adbd-recovery.md): gadget ADB tidak terikat
  di cabang hijau; auth tetap wajib semua cabang acuan
  (`ro.adb.secure=1`); orange ≠ root (drop uid 2000,
  domain adbd/shell; root ditolak non-debuggable).
  Temuan sempit: pola cacat CVE-2026-0073
  (`EVP_PKEY_cmp` bukan-nol dianggap cocok) ada di
  binary acuan, tapi mati dua gerbang sebelum tercapai
  (gadget tak terikat + daftar kunci dikenal tak
  terbaca). jdwp mati compiled-out; service
  remount/backup/disable-verity mati exec (binary absen
  ramdisk); loan/PayJoy bukan gerbang adbd.
- **Platform publik — nol** (brutal30-platform.md):
  sisir live 30 Des ±05:02–05:04 WIB; sudut
  CVE-2026-0073 dicatat, tidak menggerakkan vonis.
- **Panel R1+R2+R3 — Δ0 semua** (brutal30-panel.md):
  K 15,75% Δ0, U 0,67% Δ0, A/g/p(sesi)/B|DA1/B/E/L/R
  Δ0; ekor recovery menyempit kualitatif tanpa massa.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  langkah pertama; lalu donor segenerasi. Jangan stream
  ke unit brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 31 — transport DA1/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal31-{da1-transport,
panel,platform}.md. Unit brick anonim; binary firmware
tidak masuk repo (hash + metadata saja). **Free unbrick
BELUM tercapai** — transport DA1 deterministik tanpa
toleransi kesalahan; p(sesi) naik tipis, K/U Δ0.

- **Transport/sesi DA1 pra-registry — tanpa toleransi**
  (brutal31-da1-transport.md): tidak ada timeout, retry,
  sequence, resync, atau drain; satu-satunya pemulihan
  WDT 10 detik yang hidup selama pra-registry (host
  lambat >±10 detik dari jump D5 = reset ke preloader).
  Framing 12 B: magic salah/payload melebihi kapasitas
  → error `0xC0010005/6`, payload tidak didrain, satu
  desync meracuni aliran. Short-read diterima diam-diam
  tapi priming hanya mereproduksi nilai pilihan host
  sendiri — bukan primitif, hanya jebakan. Sisa p(sesi)
  tinggal init platform/storage keadaan unit + QMU.
- **Platform publik — nol** (brutal31-platform.md):
  sisir live 30 Des ±05:27–05:28 WIB, nol material baru.
- **Panel R1+R2+R3 — p(sesi) naik, K/U Δ0**
  (brutal31-panel.md): p(sesi) 0,93 [0,85–0,99] → 0,94
  [0,88–0,98]; B|DA1 28% [14–39] Δ0 (floor menyerap
  produk), K 15,75% [5,05–28,68 joint] Δ0, U 0,67%
  [mekanis 0,214–1,372; envelope 0,1–2,0] Δ0.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  langkah pertama; lalu donor segenerasi. Jangan stream
  ke unit brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 32 — SELinux avtab/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal32-{selinux-avtab,
panel,platform}.md + brutal32-panel32-manifest.md
(ringkasan/manifest teranonimkan anggota panel32;
transkrip mentah panel32-raw dikecualikan dari repo).
Unit brick anonim; binary firmware tidak masuk repo
(hash + metadata saja). **Free unbrick BELUM tercapai**
— avtab menutup inferensi terakhir rantai brutal30,
bukan membuka jalur.

- **avtab SELinux — shell nol akses block terbukti**
  (brutal32-selinux-avtab.md): parse avtab biner
  langsung (dua parser independen cocok 55.521/55.521
  entri): shell uid 2000 tidak bisa
  open/read/write/ioctl/append/map node block partisi
  mana pun; satu-satunya allow ke target block hanya
  `getattr`. Nol jalan memutar di policy: capability
  shell kosong, nol transisi shell→su/root/recovery/
  fastbootd, permissive_map kosong, bools/conditional
  nol. Pembanding: recovery memang punya tulis semua
  node dev_type, fastbootd subset per-partisi; bahkan
  domain su tidak punya allow blk_file di avtab ini.
- **Platform publik — nol** (brutal32-platform.md):
  sisir live 30 Des ±06:11–06:15 WIB, nol material baru
  penggerak vonis sejak cutoff brutal31.
- **Panel R1+R2+R3 + anggota tambahan — Δ0**
  (brutal32-panel.md, brutal32-panel32-manifest.md):
  K 15,75% [5,05–28,68 joint] Δ0, U 0,67% [mekanis
  0,214–1,372; envelope 0,1–2,0] Δ0, p(sesi) 0,94
  [0,88–0,98] Δ0. Suara tambahan Δ0; satu dissent
  gugur premis; kegagalan anggota tercatat di manifest
  teranonimkan, transkrip mentah dikecualikan.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu donor
  segenerasi. Jangan stream ke unit brick. Free unbrick
  BELUM tercapai.

## BRUTAL PUTARAN 33 — bahan baru signer/SLA/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal33-{bahan-baru,panel,
platform}.md + brutal33-panel33-manifest.md (ringkasan/
manifest teranonimkan anggota panel33; transkrip mentah
panel33-raw dikecualikan dari repo). Unit brick anonim;
binary firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — oracle RS4 tertutup,
rotasi signer/SLA tetangga terbukti tidak terjadi, angka
panel Δ0 semua.

- **Bahan baru — oracle RS4 TERTUTUP, SLA tidak berotasi**
  (brutal33-bahan-baru.md): DA MT6789 Transsion build
  2025-06-13 (X6880, paket RU V1530 250613) diambil via
  range-request publik kecil; DA1+DA2 lolos PSS persis
  blob `fce5968b…` (slot sesudah-K1 preloader RS4 2024 +
  X6880 20250613, byte-identik), gagal K1/K2 — jadi
  `fce5968b…` = modulus signer DA MT6789 Transsion stabil
  2024→2025, bukan K2. Modulus SLA DA2 MT6789 Jun-2025
  byte-identik modulus SLA DA2 MT6833 2023/2024
  (`4f1ef5b4…23937`); OEM cert root DA2 MT6789 = K1.
  DA/preloader MT6833 pasca-20250106: dua kandidat belum
  di tangan saat itu — X6711 `250219V833` (Drive publik,
  kuota intermiten; dilanjut brutal34) dan LI9
  `250805V933` (placeholder/members). Firmware P661N
  pasca-V660: nol. Arah bukti mendukung, bukan
  membuktikan, K2 unit brick = K2 acuan; g tidak digeser
  laporan ini sendiri.
- **Platform publik — nol** (brutal33-platform.md):
  sisir live 30 Des ±06:49–06:51 WIB, nol material baru
  penggerak vonis sejak cutoff brutal32; X6711/LI9/V660
  listing tidak berubah saat itu.
- **Panel R1+R2+R3 + anggota tambahan — Δ0 semua**
  (brutal33-panel.md, brutal33-panel33-manifest.md):
  g 0,561 Δ0, p(sesi) 0,94 [0,88–0,98] Δ0, K 15,75%
  [5,05–28,68 joint] Δ0, U 0,67% [mekanis 0,214–1,372;
  envelope 0,1–2,0] Δ0. Suara tambahan Δ0/gugur premis;
  Qwen web + DeepSeek web belum ada jawaban (menunggu
  browser utama), tidak dikarang; kegagalan anggota
  tercatat di manifest teranonimkan, transkrip mentah
  dikecualikan.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu donor
  segenerasi. Jangan stream ke unit brick. Free unbrick
  BELUM tercapai.

## BRUTAL PUTARAN 34 — IPC avtab residual/X6711/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal34-{ipc-x6711,panel,
platform}.md + brutal34-panel34-manifest.md (ringkasan/
manifest teranonimkan anggota panel34; transkrip mentah
panel34-raw dikecualikan dari repo). Unit brick anonim;
binary firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — residual IPC shell
tertutup, X6711 terkonfirmasi MT6833 tanpa DA, angka
panel Δ0 semua.

- **IPC residual — shell tertutup, adbd hanya 2-char**
  (brutal34-ipc-x6711.md): socket nyata ramdisk recovery
  hanya 4 (recovery/adbd/snapuserd/property_service);
  shell uid2000 ditolak SELinux ke recovery socket
  (nol write/connectto), binder/service_manager find
  tanpa lawan hidup (servicemanager/hwservicemanager/
  vold absen), vold/fastbootd/snapuserd/update_engine
  tak terjangkau shell; property service satu-satunya
  IPC shell hidup penuh, daftar set-prop terbatas tanpa
  pembuka gadget/auth/root/partisi. Satu-satunya allow
  nyata ke layanan recovery hidup milik domain adbd:
  protokol 2-char recovery socket (`r`/`f` → aksi menu),
  di belakang gerbang gadget+auth brutal30 yang sudah
  mati untuk unit locked — bukan tulis partisi/wipe/
  sideload.
- **X6711 V833 — MT6833 terkonfirmasi, nol DA di paket**
  (brutal34-ipc-x6711.md): kuota Drive pulih sebagian,
  central directory + berkas kecil tertarik via
  range-request publik; chip MT6833 fakta isi paket
  (scatter/efuse CRC cocok), keraguan varian lain gugur
  untuk paket ini. 46 entri lengkap: nol download_agent,
  nol MTK_AllInOne_DA, nol *.auth — DA eksternal disebut
  efuse tapi tidak disertakan, jadi paket ini tidak
  memberi DA MT6833 pasca-2025; nilai tinggal preloader
  (uji K2 keluarga) + scatter, isi preloader/scatter
  belum terverifikasi sesi itu (kuota intermiten lagi).
  Modulus sbc-pub-key efuse = K1, konsisten.
- **Platform publik — nol** (brutal34-platform.md):
  sisir live 30 Des ±07:35–07:37 WIB, nol material baru
  penggerak vonis sejak cutoff brutal33; klaim blog UMT
  v4.2 bertanggal 30 Des gugur tanpa log/MT6833.
- **Panel R1+R2+R3 + anggota tambahan — Δ0 semua**
  (brutal34-panel.md, brutal34-panel34-manifest.md):
  g 0,561 Δ0, p(sesi) 0,94 [0,88–0,98] Δ0, K 15,75%
  [5,05–28,68 joint] Δ0, U 0,67% [mekanis 0,214–1,372;
  envelope 0,1–2,0] Δ0. Suara tambahan Δ0/dissent ε
  gugur; Qwen web + DeepSeek web belum ada jawaban
  (menunggu browser utama), tidak dikarang; kegagalan
  anggota tercatat di manifest teranonimkan, transkrip
  mentah dikecualikan.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu donor
  segenerasi. Jangan stream ke unit brick. Free unbrick
  BELUM tercapai.

## BRUTAL PUTARAN 35 — QMU publik imbang/panel turun/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal35-{qmu-publik,panel,
platform}.md + brutal35-panel35-manifest.md (ringkasan/
manifest teranonimkan anggota panel35; transkrip mentah
panel35-raw dikecualikan dari repo). Unit brick anonim;
binary firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — gerbang QMU kini imbang
discard-vs-stop, angka panel turun moderat lewat p(QMU)
saja.

- **QMU publik — discard turun, praktis imbang**
  (brutal35-qmu-publik.md): datasheet MT7623N bab USB2.0/
  QMU (base `0x11200000`, QISAR `0xC00`/QIMR `0xC04` persis
  DA1 MT6833) membuktikan register-level QMU USB2 hanya
  taksonomi error ZLP/HDR/LEN/GPD-checksum + EP-MAC, nol
  bit bus-error, error non-ZLP menghentikan HW. Tetapi
  DMA Mentor MUSB di bawahnya punya bit BUSERR dan PSPG
  eksplisit: bus error AHB = transfer DMA dihentikan
  seketika + interrupt tanpa peduli INTEN — jadi nol bit
  bus-error QMU bisa berarti stop senyap, bukan discard
  sampai done. Penilaian baru (bukan ukur): discard+done
  ±40–60% (dari 55–75%), stop senyap tanpa done ±35–55%
  (dari 20–40%), done+actual parsial <5%, interconnect
  tanpa respons <5%; rentang tumpang tindih = imbang,
  condong discard tipis (ROM/coarse-decode OKAY-discard +
  early-write-response fabric). Gerbang tetap donor-only;
  kontrol bersih brutal24 (±15–30%) tidak digeser.
- **Platform publik — nol** (brutal35-platform.md):
  sisir live 30 Des ±07:48–07:53 WIB, nol material baru
  penggerak vonis sejak cutoff brutal34; koroborasi UMT
  v4.2 gagal (tetap blog tunggal tanpa log/MT6833).
- **Panel R1+R2+R3 + anggota tambahan — turun moderat**
  (brutal35-panel.md, brutal35-panel35-manifest.md):
  p(QMU) 0,40 [0,22–0,58] → 0,35 [0,20–0,52], B|DA1 28%
  → 25% [13–35], K 15,75% → **14,07%** [4,69–25,77 joint]
  Δ−1,68pp, U 0,67% → **0,62%** [mekanis 0,202–1,278;
  envelope 0,1–2,0 Δ0] Δ−0,054pp; A/g 0,561/p(sesi)
  0,94/S/Q/L/R Δ0 persis. Qwen web + DeepSeek web belum
  ada jawaban (menunggu browser utama), tidak dikarang;
  kegagalan anggota tercatat di manifest teranonimkan,
  transkrip mentah dikecualikan.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu donor
  segenerasi diskriminator QISAR/DMA_CNTL. Jangan stream
  ke unit brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 36 — handler QMU tuntas instruksi/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal36-{qmu-handler,panel,
platform}.md + brutal36-panel36-manifest.md (ringkasan/
manifest teranonimkan anggota panel36; transkrip mentah
panel36-raw dikecualikan dari repo). Unit brick anonim;
binary firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — sisi software QMU kini
tertutup sampai instruksi, sisi HW tetap donor-only,
angka panel Δ0 semua.

- **Handler QMU DA1 — error ditelan 3 titik, nol pemulihan**
  (brutal36-qmu-handler.md): dua salinan decode QISAR
  identik (handler spin `0x235E60`, dispatcher `0x236834`).
  Interrupt error ditelan di tiga titik: (1) W1C QISAR
  tanpa syarat sebelum decode; (2) cabang per bit hanya
  menulis balik `indication & ~mask` tanpa resume/stop/
  flag — kecuali bit25 yang menyetel flag `0x277238`, dan
  flag itu terbukti spesifik ZLP (field RQEIR bit24–27),
  bukan disconnect (koreksi label brutal24); (3) gerbang
  keluar hanya menerima bit done {0,1,2,3,8,9,10,11},
  selain itu spin lagi. DMA_CNTL/BUSERR tidak pernah
  dibaca jalur QMU; satu-satunya akses DMA_CNTL (jalur
  HSDMA non-QMU) pun tidak mengecek BUSERR. Konfirmasi
  sisi software brutal24/35 persis, nol bukti HW baru:
  discard+done vs stop senyap tetap imbang donor-only,
  diskriminator menajam (RQEIR field LEN/CS vs ZLP,
  bit26/27/28 tanpa done, BUSERR DMA_CNTL, RQCSR ACTIVE).
- **Platform publik — nol** (brutal36-platform.md):
  sisir live 30 Des ±08:17–08:25 WIB, nol material baru
  penggerak vonis sejak cutoff brutal35; UMT v4.2 di
  Martview/Medium = sindikasi penulis sama, bukan
  koroborasi.
- **Panel R1+R2+R3 + anggota tambahan — Δ0 semua**
  (brutal36-panel.md, brutal36-panel36-manifest.md):
  p(QMU) 0,35 [0,20–0,52] Δ0, B|DA1 25% [13–35] Δ0,
  K 14,07% [4,69–25,77 joint] Δ0, U 0,62% [mekanis
  0,202–1,278; envelope 0,1–2,0] Δ0; A/g 0,561/p(sesi)
  0,94/S/Q/L/R Δ0 persis. Qwen web + DeepSeek web belum
  ada jawaban (menunggu browser utama), tidak dikarang;
  kegagalan anggota tercatat di manifest teranonimkan,
  transkrip mentah dikecualikan.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (error persis + tahap gagal + identitas DA + capture
  ada/tidak + keadaan HP) langkah pertama; lalu donor
  segenerasi diskriminator QISAR/DMA_CNTL. Jangan stream
  ke unit brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 37 — oracle expdb/pllk/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal37-{expdb,panel,
platform}.md + brutal37-panel37-manifest.md (ringkasan/
manifest teranonimkan anggota panel37; transkrip mentah
panel37-raw dikecualikan dari repo). Unit brick anonim;
binary firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — oracle expdb jauh lebih
kaya dari kesan lama, tapi nilai informasi diagnostik
bersyarat LK, bukan massa probabilitas; panel Δ0 semua.

- **expdb/pllk_log — positif menentukan, negatif lemah**
  (brutal37-expdb.md): ring 16 record di 2 MiB ekor
  expdb, tanpa timestamp/checksum. Koreksi brutal27:
  pada sampel sehat baris peta GPT (nama/start/ukuran,
  bukan header/CRC/GUID mentah) muncul 18/18 boot —
  rutin, bukan kebetulan; slot+retry preloader,
  AB_retry_count, lock state versi preloader, hasil
  cert/auth tiap image, jejak tool preloader, dan
  command fastboot yang pernah diterima LK juga
  tercatat. Yang tidak terbukti: isi BCB/bootctrl
  mentah, state recovery userspace, sesi DA/Phoenix
  sebagai peristiwa bernama. Negatif tidak menutup apa
  pun: assert preloader kemungkinan tak berrecord, ring
  menimpa yang lama, kepala record bisa sisa boot
  sebelumnya.
- **Platform publik — nol** (brutal37-platform.md):
  sisir live 30 Des ±08:43–08:44 WIB, nol material baru
  penggerak vonis sejak cutoff brutal36.
- **Panel R1+R2+R3 + anggota tambahan — Δ0 semua**
  (brutal37-panel.md, brutal37-panel37-manifest.md):
  p(QMU) 0,35 Δ0, B|DA1 25% Δ0, K 14,07% Δ0, U 0,62%
  Δ0; A/g/p(sesi)/S/Q/L/R Δ0 persis. Oracle tak memberi
  identitas DA/signer (g diam), bukan capture replay
  (R diam), seluruhnya bersyarat LK fastboot menjawab.
  Qwen web + DeepSeek web belum ada jawaban, tidak
  dikarang; kegagalan anggota di manifest teranonimkan,
  transkrip mentah dikecualikan.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  langkah pertama; lalu donor segenerasi. Jangan stream
  ke unit brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 38 — oracle seccfg self-heal/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal38-{seccfg,panel,
platform}.md + brutal38-panel38-manifest.md (ringkasan/
manifest teranonimkan anggota panel38; transkrip mentah
panel38-raw dikecualikan dari repo). Unit brick anonim;
binary firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — dump seccfg adalah
state pasca-heal, bukan bukti mentah keadaan awal;
panel Δ0 semua.

- **seccfg — 0x78 B diparse, oracle tidak pasif**
  (brutal38-seccfg.md): dump 8 MiB hanya memuat struct
  major 0x3C di +0 + struct bak 0x3C di +0x3C; field
  penentu lock_state +0x0C, dm-verity +0x10; sboot dan
  img_auth BUKAN field seccfg (compiled-in preloader
  `0x11/0x11`), dump tak membuktikan apa pun soal
  keduanya. State 4 bukan "korup" — korup di LK justru
  di-self-heal (restore dari bak / default state 1
  ditulis ke partisi) sebelum host sempat dump; state 4
  hanya dari wrapper seclib belum init atau
  `flashing lock` dari state ≠1. Getter lock LK
  memanggil init yang bisa menulis, di jalur boot/AVB
  sebelum fastboot: dump = pasca-heal + jejak bak.
  Preloader divergen: baca major saja, invalid → default
  RAM state 1 tanpa menulis/tanpa bak. State 1 tidak
  membedakan asli/heal/default; hanya selisih log
  pra-heal vs dump yang membuktikan restore.
- **Platform publik — nol** (brutal38-platform.md):
  sisir live 30 Des ±09:48–09:49 WIB, nol material baru
  penggerak vonis sejak cutoff brutal37.
- **Panel R1+R2+R3 + anggota tambahan — Δ0 semua**
  (brutal38-panel.md, brutal38-panel38-manifest.md):
  p(QMU) 0,35 Δ0, B|DA1 25% Δ0, K 14,07% Δ0, U 0,62%
  Δ0; A/g/p(sesi)/S/Q/L/R Δ0 persis. Tahu state ≠ bisa
  unlock (L diam), seccfg bukan signer/DA (g diam).
  Qwen web + DeepSeek web belum ada jawaban, tidak
  dikarang; kegagalan anggota di manifest teranonimkan,
  transkrip mentah dikecualikan.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  langkah pertama; lalu donor segenerasi. Jangan stream
  ke unit brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 39 — audit ledger 33–38/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal39-{ledger-audit,
panel,platform}.md + brutal39-panel39-manifest.md
(ringkasan/manifest teranonimkan anggota panel39;
transkrip mentah panel39-raw dikecualikan dari repo).
Koreksi staging: panel39 ada — seksi ini sebelumnya
salah tulis tanpa panel. Unit brick
anonim; binary firmware tidak masuk repo (hash +
metadata saja). **Free unbrick BELUM tercapai** — nol
vonis jalur-mati yang hidup lagi, tetapi lima premis/
label lama gugur dan arah inferensi oracle LK berbalik.

- **Audit ledger — 5 label gugur, 0 jalur hidup lagi**
  (brutal39-ledger-audit.md): (1) blob RS4 `fce5968b…`
  = signer DA MT6789 stabil, bukan K2 (brutal33);
  (2) rotasi signer/SLA mati lebih keras; (3) hunt DA
  MT6833 pasca-2025 dari paket scatter = jalur mati
  baru (X6711 nol DA, brutal34); (4) premis QMU
  discard condong terbalik sebagian, imbang (brutal35,
  sudah dihargai panel35); (5) label bit25-disconnect
  gugur, pemulihan software QMU nol tuntas instruksi
  (brutal36); residual IPC shell tertutup (brutal34);
  expdb positif menentukan/negatif lemah (brutal37);
  seccfg state-4/pasif gugur, dump pasca-heal
  (brutal38); sboot dari dump seccfg mati eksplisit.
  Daftar MATI kepala STATUS, force-BROM mati bersyarat,
  BOOT_MISC0 praktis mati, Kamakiri2 syarat BROM, TXWIN,
  adbd/SELinux: premis tidak berubah, tetap mati.
  Satu-satunya gerakan angka 33–38 = panel35 (QMU);
  panel33/34/36/37 Δ0 persis, K 14,07% / U 0,62%
  berdiri.
- **Urutan baca LK dikoreksi wajib:** (1) log pra-heal
  dulu (`oem dump_pllk_log` boot ini; getvar/`oem lks`
  sadar memicu init-heal); (2) `oem dump expdb` utuh
  sebelum command tulis apa pun (printk-ratelimit,
  set_active/reboot); (3) dump seccfg sesudahnya dibaca
  pasca-heal, vonis korup/restore hanya dari selisih
  terhadap log.
- **Panel R1+R2+R3 + anggota tambahan — Δ0 semua**
  (brutal39-panel.md, brutal39-panel39-manifest.md):
  p(sesi) 0,94 Δ0, p(QMU) 0,35 Δ0, B|DA1 25% Δ0,
  K 14,07% Δ0, U 0,62% Δ0; A/g/S/Q/L/R Δ0 persis.
  Audit ledger sintesis bahan 33–38, bukan bukti primer
  baru. Qwen web + DeepSeek web belum ada jawaban,
  tidak dikarang; kegagalan anggota di manifest
  teranonimkan, transkrip mentah dikecualikan.
- **Platform publik — nol** (brutal39-platform.md):
  sisir live 30 Des ±09:59–10:00 WIB, nol material baru
  penggerak vonis sejak cutoff brutal38; +1 visit
  HalabTech V660 (87→88, downloads tetap 1) dan entri
  ledger ART lama bukan material baru.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (tahap gagal + identitas DA + capture) nomor satu;
  LK fastboot menjawab/tidak (urutan baca di atas);
  donor segenerasi diskriminator QMU; preloader X6711
  V833 untuk bit K2 keluarga. Jangan stream ke unit
  brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 40 — DA1 init platform/storage/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal40-{da1-init,panel,
platform}.md + brutal40-panel40-manifest.md (ringkasan/
manifest teranonimkan anggota panel40; transkrip mentah
panel40-raw dikecualikan dari repo). Unit brick anonim;
binary firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — init platform/storage
DA1 bukan tembok sesi; panel Δ0 semua.

- **DA1 init — satu gerbang HW nyata: init UFS**
  (brutal40-da1-init.md): urutan main sesudah hw_init
  timer → PMIC init (hanya boot-arg `+8`==0) → EMI
  release (hanya bit1 `+8`=0) → `platform_init` →
  registry → notify SYNC → dispatcher; return tahap
  init diabaikan main. Di platform_init lima ops
  platform stub `bx lr` kosong, deteksi storage satu
  baca strap MMIO, kerja HW nyata hanya init
  UFS/eMMC + get-info (return diabaikan). Strap tak
  dikenal / init storage gagal → assert-hang permanen
  per sesi sesudah WDT dimatikan (power-cycle = sesi
  baru); strap unit ini UFS dan log sesi DA unit brick
  anonim mencatat UFS terbaca sesudah DA1 sync.
  `ufs_provision` runtime tidak dikonsumsi jalur ini.
  Koreksi brutal27: bila bit1 boot-arg set,
  platform_init sendiri mengisi dram_size stub 4 GiB,
  init_dram bukan syarat. Usulan kondisional
  p(platform/storage lolos | sync/env/hw lolos)
  0,98 [0,94–0,995], bukan ukur.
- **Platform publik — nol** (brutal40-platform.md):
  sisir live 30 Des ±10:13–10:14 WIB, nol material
  baru penggerak vonis sejak cutoff brutal39.
- **Panel R1+R2+R3 + anggota tambahan — Δ0 semua**
  (brutal40-panel.md, brutal40-panel40-manifest.md):
  p(sesi) 0,94 [0,88–0,98] Δ0 (angka kondisional
  0,98 tidak terpetakan tanpa dekomposisi terukur),
  p(QMU) 0,35 Δ0, B|DA1 25% Δ0, K 14,07% Δ0,
  U 0,62% Δ0; A/g/S/Q/L/R Δ0 persis. Qwen web +
  DeepSeek web belum ada jawaban, tidak dikarang;
  kegagalan anggota di manifest teranonimkan,
  transkrip mentah dikecualikan.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (tahap gagal + identitas DA + capture) nomor satu;
  LK fastboot menjawab/tidak (urutan baca brutal39);
  donor segenerasi diskriminator QMU. Jangan stream
  ke unit brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 41 — boot-arg preloader→DA1/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal41-{bootarg,panel,
platform}.md + brutal41-panel41-manifest.md (ringkasan/
manifest teranonimkan anggota panel41; transkrip mentah
panel41-raw dikecualikan dari repo). Unit brick anonim;
binary firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — boot-arg acuan
tertutup dari binary, bukan ledger; panel Δ0 semua.

- **Boot-arg — `{0x58885168, 1, 3}` immediate tetap**
  (brutal41-bootarg.md): handler D5 preloader acuan
  (identik slot A/B) menulis arg dari immediate/literal
  tetap, nol input host/env/hw_init: `+8`=3, bit0+bit1
  set deterministik. Akibat jalur preloader: PMIC init
  dan EMI release dilewati, platform_init mengisi
  dram_size 4 GiB + flag dram sebelum dispatcher tanpa
  init_dram. Klaim lama dram_size=0 / init_dram
  penulis tunggal (brutal27/31) gugur untuk jalur
  preloader, benar hanya entry bit1=0. Sisa
  ketidakpastian: beda build preloader unit vs acuan
  dan D7→D5 itu sendiri (g), bukan nilai arg.
  get_ram_info 4 GiB = keadaan normal jalur D5;
  terbaca 0 = bit1 mati/entry bukan D5 acuan.
- **Platform publik — nol** (brutal41-platform.md):
  sisir live 30 Des ±10:39–10:40 WIB, nol material
  baru penggerak vonis sejak cutoff brutal40.
- **Panel R1+R2+R3 + anggota tambahan — Δ0 semua**
  (brutal41-panel.md, brutal41-panel41-manifest.md):
  p(sesi) 0,94 Δ0, p(QMU) 0,35 Δ0, B|DA1 25% Δ0,
  K 14,07% Δ0, U 0,62% Δ0; A/g/S/Q/L/R Δ0 persis.
  Kepastian boot-arg acuan sudah dihargai kondisional
  panel40, sisa sesi tetap penahan. Qwen web +
  DeepSeek web belum ada jawaban, tidak dikarang;
  kegagalan anggota di manifest teranonimkan,
  transkrip mentah dikecualikan.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  nomor satu; LK fastboot menjawab/tidak; donor
  segenerasi diskriminator QMU. Jangan stream ke unit
  brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 42 — daun UFS link-init/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal42-{ufs-init,panel,
platform}.md + brutal42-panel42-manifest.md
(ringkasan/manifest teranonimkan anggota panel42;
transkrip mentah panel42-raw dikecualikan dari repo).
Koreksi staging: panel42 ada — seksi ini sebelumnya
salah tulis tanpa panel. Unit brick anonim; binary
firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — daun UFS gerbang
terbatas, bukan tembok hang; panel Δ0 semua
(K 14,07% / U 0,62% / p(sesi) 0,94).

- **Daun UFS — timeout/retry semua berangka**
  (brutal42-ufs-init.md): nol poll tak berujung, nol
  assert sendiri; gerbang keras ber-retry terbatas
  lalu return error ke assert-hang platform sesudah
  WDT mati (host-enable ±100 ms, UIC/DME ±500 ms,
  link-startup 4 percobaan, query descriptor/flag/
  attr 55 dtk per perintah, exec-cmd 5 dtk). Assert
  rentang driver hanya dua self-loop null-hba tak
  terjangkau dari init. Strap storage tetap satu baca
  di seluruh DA1; gear/lane dari DME attr dicap
  HS-G3/1 lane. Gerbang + efek samping terbesar:
  config LU dinilai tidak OK → DA1 menulis ulang
  configuration descriptor + reinit host maks 4
  probe, gagal → assert-hang; sesi yang memicu
  configure-LU tidak read-only. Sisanya
  return-diabaikan/ditutupi. Risiko tersisa: link/HW
  mati, LU-cfg buruk berulang, worst-case query
  55 dtk melewati timeout host — host wajib menunggu
  notify SYNC tanpa timeout pendek. Usulan
  p(platform/storage) tetap 0,98 [0,94–0,995].
- **Panel R1+R2+R3 + anggota tambahan — Δ0 semua**
  (brutal42-panel.md, brutal42-panel42-manifest.md):
  p(sesi) 0,94 Δ0, p(QMU) 0,35 Δ0, B|DA1 25% Δ0,
  K 14,07% Δ0, U 0,62% Δ0; A/g/S/Q/L/R Δ0 persis.
  Kondisional 0,98 tidak digeser laporannya sendiri.
  Qwen web + DeepSeek web belum ada jawaban, tidak
  dikarang; kegagalan anggota di manifest
  teranonimkan, transkrip mentah dikecualikan.
- **Platform publik — nol** (brutal42-platform.md):
  sisir live 30 Des 11:08–11:09 WIB, nol material
  baru penggerak vonis sejak cutoff brutal41;
  counter HalabTech V660 tidak terkonfirmasi ulang
  sesi ini (bukan bukti gerakan/ketiadaan).
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (tahap gagal + identitas DA + capture) nomor satu;
  LK fastboot menjawab/tidak (urutan baca brutal39);
  donor segenerasi diskriminator QMU; preloader X6711
  V833 untuk bit K2 keluarga. Jangan stream ke unit
  brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 43 — configure_new_ufs DA1/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal43-{ufs-configure,
panel,platform}.md + brutal43-panel43-manifest.md
(ringkasan/manifest teranonimkan anggota panel43;
transkrip mentah panel43-raw dikecualikan dari repo).
Unit brick anonim; binary firmware tidak masuk repo
(hash + metadata saja). **Free unbrick BELUM
tercapai** — sesi DA1 biasa berpotensi menulis config
LU pra-SLA; panel Δ0 semua.

- **configure_new_ufs — masuk praktis tak bisa dicegah
  host, tulis tanpa gerbang validasi**
  (brutal43-ufs-configure.md): syarat masuk sesi biasa
  `hba+0x56==0` (bBootEnable device-desc +8 = 0 / belum
  terbaca sukses) ATAU `check_lu_cfg==-19` ATAU
  salinan boot-LU tak memenuhi pola LU0/LU1 boot.
  Masuk + geometry descriptor terbaca → configuration
  descriptor disusun tanpa cek kewarasan ukuran/offset
  lalu ditulis apa pun hasil hitungan (termasuk 0/huge/
  sampah). Isi default: boot-enable=1, LU0+LU1 boot
  memory-type 3 ukuran sama, LU2 mati, LU3 user sisa
  kapasitas, LU4–7 mati. Sukses tulis → set atribut 4
  = 1 (inferensi bConfigDescrLock) → return −11 →
  reinit, maks 4 probe = maks 4 tulis; tulis ke-4
  sukses pun hang sesi itu. Efek samping persisten
  pra-SLA, bukan read-only, bukan primitif host;
  pemicu bisa kegagalan baca transient. Jejak log DA
  hanya terlihat host bila log framed/UART2 aktif.
- **Platform publik — nol** (brutal43-platform.md):
  sisir live 30 Des ±11:25–11:28 WIB, nol material
  baru penggerak vonis sejak cutoff brutal42.
- **Panel R1+R2+R3 + anggota tambahan — Δ0 semua**
  (brutal43-panel.md, brutal43-panel43-manifest.md):
  p(sesi) 0,94 Δ0, p(QMU) 0,35 Δ0, B|DA1 25% Δ0,
  K 14,07% Δ0, U 0,62% Δ0; A/g/S/Q/L/R Δ0 persis.
  Severity kondisional tanpa frekuensi terukur tidak
  menggeser titik. Qwen web + DeepSeek web belum ada
  jawaban, tidak dikarang; kegagalan anggota di
  manifest teranonimkan, transkrip mentah dikecualikan.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (tahap gagal + identitas DA + capture) nomor satu;
  sesi DA1 yang direncanakan read-only diperlakukan
  berpotensi menulis sampai log/config unit membuktikan
  sebaliknya; LK fastboot menjawab/tidak (urutan baca
  brutal39); donor segenerasi diskriminator QMU.
  Jangan stream ke unit brick. Free unbrick BELUM
  tercapai.

## BRUTAL PUTARAN 44 — daun PMIC/timer/EMI DA1/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal44-{daun-init,panel,
platform}.md + brutal44-panel44-manifest.md
(ringkasan/manifest teranonimkan anggota panel44;
transkrip mentah panel44-raw dikecualikan dari repo).
Panel44 berjangkar panel42 (panel43 belum final saat
panel44 jalan). Unit brick anonim; binary firmware
tidak masuk repo (hash + metadata saja). **Free
unbrick BELUM tercapai** — satu gerbang permanen
bernama tersisa di daun ini: FSM PWRAP reset-key;
panel Δ0 semua.

- **Daun PMIC/timer/EMI — hanya reset-key PWRAP yang
  bisa hang permanen jalur preloader**
  (brutal44-daun-init.md): timer init tanpa poll,
  delay kalibrasi tak berujung hanya bila GPT beku dan
  itu di bawah WDT (reset, bukan permanen). PMIC init
  + EMI release dilewati penuh jalur boot-arg +8=3;
  EMI-release baca MMIO tunggal tanpa poll. Reset-key
  di platform_init sesudah WDT mati: arg default 0x68
  = 3× read-modify-write register PMIC 0xA12 lewat
  PWRAP MMIO 0x100268xx, tiap RMW poll idle + poll
  selesai-baca tak berujung tanpa timeout/counter;
  return diabaikan, sebagian error ditutupi sukses.
  Nol assert daun timer/PWRAP/reset-key/EMI-release.
  Hang reset-key vs hang storage sama dari host
  (SYNC tak datang); pembeda log `11-1` tanpa `11-2`
  ± `[PWRAP] ERR` bila log channel hidup. Usulan
  p(platform/storage lolos | sync/env/hw lolos) tetap
  0,98 [0,94–0,995], tidak digeser.
- **Platform publik — nol** (brutal44-platform.md):
  sisir live 30 Des ±11:44–11:46 WIB, nol material
  baru penggerak vonis sejak cutoff brutal43.
- **Panel R1+R2+R3 + anggota tambahan — Δ0 semua**
  (brutal44-panel.md, brutal44-panel44-manifest.md):
  p(sesi) 0,94 Δ0, p(QMU) 0,35 Δ0, B|DA1 25% Δ0,
  K 14,07% Δ0, U 0,62% Δ0; A/g/S/Q/L/R Δ0 persis.
  Qwen web + DeepSeek web belum ada jawaban, tidak
  dikarang; kegagalan anggota di manifest
  teranonimkan, transkrip mentah dikecualikan.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  nomor satu; LK fastboot menjawab/tidak (urutan baca
  brutal39); donor segenerasi diskriminator QMU.
  Jangan stream ke unit brick. Free unbrick BELUM
  tercapai.

## BRUTAL PUTARAN 45 — peta platform_init DA1/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal45-{platform-init,
panel,platform}.md + brutal45-panel45-manifest.md
(ringkasan/manifest anggota; transkrip mentah panel
dikecualikan dari repo). Koreksi gap lama: panel45 +
manifest45 kini masuk repo, gap putaran 45 tertutup.
Unit brick anonim; binary firmware tidak masuk repo
(hash + metadata saja). **Free unbrick BELUM
tercapai** — peta call platform_init tuntas jalur
+8=3 + strap UFS; panel45 Δ0 persis, angka berdiri
(K 14,07% / U 0,62% / p(sesi) 0,94, Δ0).

- **platform_init — nol gerbang hang permanen tak
  bernama baru bila log mati host**
  (brutal45-platform-init.md): urutan call langsung
  WDT-off → 5 stub platform → reset-key PWRAP → strap
  → init UFS → get-info UFS → dram stub EMI → return;
  di sela hanya getter/printf log bergerbang level.
  Daun sisa diaudit: WDT-off tanpa poll, dram-size
  konstanta tanpa HW, assert printf lalu loop
  pemanggil. Satu-satunya temuan baru: sink log poll
  tak berujung di UART2 (bit0) dan DMA USB framed
  (bit1) sesudah WDT mati — dikendalikan env host,
  tertutup `log_level>4` atau `log_channel=0`.
  Side-effect pra-SLA terinventaris (WDT/rstmode,
  timpa runtime packet, registrasi blkdev, clear
  write-protect RPMB, get-info struct, dram stub,
  byte log bila aktif); nol tulis persisten lain di
  call langsung ini. Sisa tak diaudit bernama: cabang
  eMMC (tak terjangkau strap UFS), isi vsnprintf,
  struct-escape/blx ops formal. Usulan
  p(platform/storage lolos | sync/env/hw lolos, log
  mati) tetap 0,98 [0,94–0,995].
- **Panel — Δ0 persis** (brutal45-panel.md,
  brutal45-panel45-manifest.md): sink log poll pasca-WDT
  tertutup `log_level>4`/`log_channel=0` tidak
  menurunkan p(sesi); clear write-protect RPMB persisten
  pra-SLA tidak menggeser Q_DA/p(sesi)/U;
  K 14,07% Δ0, U 0,62% Δ0, p(sesi) 0,94 Δ0.
- **Platform publik — nol** (brutal45-platform.md):
  sisir live 30 Des ±11:48–11:50 WIB, nol material
  baru penggerak vonis sejak cutoff brutal44.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (tahap gagal + identitas DA + capture) nomor satu;
  LK fastboot menjawab/tidak (urutan baca brutal39);
  donor segenerasi diskriminator QMU; preloader X6711
  V833 untuk bit K2 keluarga. Jangan stream ke unit
  brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 46 — RPMB pra-SLA DA1/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal46-{rpmb,panel,
platform}.md + brutal46-panel46-manifest.md
(ringkasan/manifest anggota; transkrip mentah panel
dikecualikan dari repo). Unit brick anonim; binary
firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — clear write-protect
RPMB severity sesi, bukan jalur storage/unbrick;
angka berdiri (K 14,07% / U 0,62% / p(sesi) 0,94, Δ0).

- **RPMB — tulis persisten pra-SLA, bukan jalur
  unbrick** (brutal46-rpmb.md): tiap `platform_init`
  DA1 yang lolos init UFS menjalankan clear
  write-protect BOOT1/BOOT2/USER wp_type 4 argumen
  tetap tanpa input host, return ditelan; tulis
  terauntentikasi RPMB counter+1 per partisi sukses,
  diulang tiap sesi (maks 3 DA1 + 3 init DA2), WP
  tertinggal terbuka persisten bila sesi putus.
  Host pra-SLA tidak bisa baca/tulis RPMB lewat
  handler mana pun; kunci turunan seclib label
  "RPMB KEY", bukan host/proinfo/frp; fungsi
  data/program-key RPMB tidak terjangkau.
- **Panel — Δ0 persis** (brutal46-panel.md,
  brutal46-panel46-manifest.md): yang berubah hanya
  label severity/protokol sesi;
  K 14,07% Δ0, U 0,62% Δ0, p(sesi) 0,94 Δ0.
- **Platform publik — nol** (brutal46-platform.md):
  sisir live 30 Des 12:14–12:25 WIB, nol material
  baru penggerak vonis sejak cutoff brutal45.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (tahap gagal + identitas DA + capture) nomor satu;
  LK fastboot menjawab/tidak (urutan baca brutal39);
  donor segenerasi diskriminator QMU; preloader X6711
  V833 untuk bit K2 keluarga. Jangan stream ke unit
  brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 47 — field log +4/+8 DA1/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal47-{logfield,panel,
platform}.md + brutal47-panel47-manifest.md
(ringkasan/manifest anggota; transkrip mentah panel
dikecualikan dari repo). Unit brick anonim; binary
firmware tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — jaminan log mati
host terkonfirmasi by-construction bersyarat payload
env penuh; angka berdiri
(K 14,07% / U 0,62% / p(sesi) 0,94, Δ0).

- **Field log — host bisa memastikan log mati**
  (brutal47-logfield.md): runtime packet `+4`=
  log_level, `+8`=log_channel; penulis hanya
  runtime-init (default level 2/channel 1) + env
  host verbatim tanpa clamp/mask, `hw_init` tidak
  menimpa `+4/+8`; env payload penuh `0x14` dengan
  `log_level>4` + `log_channel=0` bertahan sampai
  `platform_init`. Tanpa readback pra-platform
  (status env sebelum copy); short-read <8 B
  membatalkan jaminan lewat sampah stack; fase
  pra-env log hidup default di bawah WDT.
- **Panel — Δ0 persis bersyarat host patuh**
  (brutal47-panel.md, brutal47-panel47-manifest.md):
  protokol sesi diperketat env penuh `0x14` +
  `log_level>4` + `log_channel=0`;
  K 14,07% Δ0, U 0,62% Δ0, p(sesi) 0,94 Δ0.
- **Platform publik — nol** (brutal47-platform.md):
  sisir live 30 Des 12:30–12:32 WIB, nol material
  baru penggerak vonis sejak cutoff brutal46.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (tahap gagal + identitas DA + capture) nomor satu;
  LK fastboot menjawab/tidak (urutan baca brutal39);
  donor segenerasi diskriminator QMU; preloader X6711
  V833 untuk bit K2 keluarga. Jangan stream ke unit
  brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 48 — DA2 init pra-SLA (30 Des 2026)

Laporan: reports/2026-12-29/brutal48-{da2-init,panel,
platform}.md + brutal48-panel48-manifest.md.
Koreksi gap48: platform48 + panel48 + manifest48
yang belum ada saat staging pertama kini masuk repo,
gap putaran 48 tertutup (transkrip mentah panel
dikecualikan). Unit brick anonim; binary firmware
tidak masuk repo (hash + metadata saja).
**Free unbrick BELUM tercapai** — DA2 init bukan
read-only dan bukan jalur host baru; angka berdiri
(K 14,07% / U 0,62% / p(sesi) 0,94, Δ0,
tidak digeser putaran ini).

- **DA2 init — kernel mini + storage-init ulang +
  security wajib pra-dispatcher**
  (brutal48-da2-init.md): crt0 → pre-main (copy
  boot-arg, runtime default, channel/thread/timer,
  scheduler) → main (magic, copy warisan) →
  platform_init DA2 (packet, registry PMIC, strap,
  storage-init ulang penuh, security) → registry
  pra-SLA → notify SYNC → dispatcher; WDT tetap mati
  warisan DA1, driver WDT DA2 tidak dipanggil init.
  Side-effect persisten selain clear-WP: configure
  UFS bisa jalan lagi di DA2 maks 4 tulis config +
  lock — total sesi DA1+DA2 maks 8 tulis config +
  6 tulis RPMB clear-WP. Hang permanen bernama:
  magic, storage/configure, DA-version (satu-satunya
  gerbang security keras), sink log (log pre-main
  default level 2/channel UART sebelum boot-arg host
  disalin, sebagian di luar saklar host), alloc/
  channel assert praktis mati.
- **Panel — Δ0 persis** (brutal48-panel.md,
  brutal48-panel48-manifest.md): K 14,07% Δ0,
  U 0,62% Δ0, p(sesi) 0,94 Δ0.
- **Platform publik — nol** (brutal48-platform.md):
  sisir live 30 Des ±12:50–12:53 WIB, nol material
  baru penggerak vonis sejak cutoff brutal47.
- **Lapangan tidak berubah:** bukti sesi berbayar gagal
  (tahap gagal + identitas DA + capture) nomor satu;
  LK fastboot menjawab/tidak (urutan baca brutal39);
  donor segenerasi diskriminator QMU; preloader X6711
  V833 untuk bit K2 keluarga. Jangan stream ke unit
  brick. Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 49 — DA-version anti-rollback efuse/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal49-{da-version,panel,
platform}.md + brutal49-panel49-manifest.md
(transkrip mentah panel dikecualikan dari repo).
Unit brick anonim; binary firmware tidak masuk repo
(hash + metadata saja).
**Free unbrick BELUM tercapai** — DA-version hanya
label gerbang sesi, bukan jalur host baru; angka
berdiri (K 14,07% / U 0,62% / p(sesi) 0,94, Δ0).

- **DA-version — anti-rollback efuse murni**
  (brutal49-da-version.md): gerbang keras DA2
  `0x48E48` hanya membaca satu word efuse MMIO
  `0x11C1082C` (index 7); lolos persis popcount
  ≤ da_ver tertanam — pasangan 2024 ≤4 bit,
  pasangan 2023 ≤2 bit, ≥5 bit keduanya mati,
  bypass kode mati di kedua generasi, taint
  host/storage/proinfo/ROM nol ke verdict.
  HACC poll MMIO tak berbatas bisa hang sebelum
  DA-version tercapai (tambahan peta hang).
- **Panel — Δ0 persis** (brutal49-panel.md,
  brutal49-panel49-manifest.md): yang berubah
  hanya label gerbang + label pilihan pasangan DA
  bersyarat; K 14,07% Δ0, U 0,62% Δ0,
  p(sesi) 0,94 Δ0.
- **Platform publik — nol** (brutal49-platform.md):
  sisir live 30 Des ±13:02–13:04 WIB, nol material
  baru penggerak vonis sejak cutoff brutal48.
- **Brutal50 — gap:** investigator gagal file
  kebijakan, belum ada laporan putaran 50
  (gap tercatat, tidak dikarang, tidak ditunggu).
- **Lapangan tidak berubah:** bukti sesi berbayar
  gagal (tahap gagal + identitas DA + capture)
  nomor satu; LK fastboot menjawab/tidak (urutan
  baca brutal39); donor segenerasi diskriminator
  QMU; preloader X6711 V833 untuk bit K2 keluarga.
  Jangan stream ke unit brick.
  Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 50 — platform publik (30 Des 2026)

Laporan: reports/2026-12-29/brutal50-platform.md.
Koreksi gap50 di putaran 49: laporan platform50
kini masuk repo; investigator efuse brutal50 tetap
gagal file kebijakan (gap bedah 50 tercatat, bukan
vonis). Unit brick anonim; binary firmware tidak
masuk repo. **Free unbrick BELUM tercapai** —
platform publik nol material baru penggerak vonis
sejak brutal49 (sisir live 30 Des ±13:16–13:17 WIB);
angka berdiri (K 14,07% / U 0,62% / p(sesi) 0,94, Δ0).

## BRUTAL PUTARAN 51 — daun HACC DA2/panel/platform (30 Des 2026)

Laporan: reports/2026-12-29/brutal51-{hacc,panel,
platform}.md + brutal51-panel51-manifest.md
(salinan manifest anggota dari panel51-raw;
transkrip mentah panel51-raw dikecualikan).
Unit brick anonim; binary firmware tidak masuk
repo (hash + metadata saja). **Free unbrick BELUM
tercapai** — HACC gerbang hang terpisah
hang-atau-sukses; panel51 Δ0 persis, angka berdiri
(K 14,07% / U 0,62% / p(sesi) 0,94, Δ0).

- **HACC — tiga poll MMIO tak berbatas, digerbang
  ROM-info** (brutal51-hacc.md): koreksi brutal49 —
  HACC `0x491C8` hanya dipanggil bila ROM-info
  `0x1778` return 0; ROM gagal → HACC dilewati,
  lanjut custom. Di jalur init HACC tidak bisa
  return error: hang atau sukses. Keterjangkauan
  poll digerbang storage (partisi `preloader`
  terbaca, marker ROM-info + customer `MMM`
  ketemu). Identik 2023/2024 di gerbang ini.
- **Panel — Δ0 persis** (brutal51-panel.md,
  brutal51-panel51-manifest.md): K 14,07% Δ0,
  U 0,62% Δ0, p(sesi) 0,94 Δ0; kegagalan anggota
  (429/kosong/web belum jawab) di manifest, suara
  tidak dikarang.
- **Platform publik — nol** (brutal51-platform.md):
  sisir live 30 Des ±13:19–13:20 WIB, nol material
  baru penggerak vonis sejak cutoff brutal50.
- **Lapangan tidak berubah:** bukti sesi berbayar
  gagal (tahap gagal + identitas DA + capture)
  nomor satu; LK fastboot menjawab/tidak (urutan
  baca brutal39); donor segenerasi diskriminator
  QMU; preloader X6711 V833 untuk bit K2 keluarga.
  Jangan stream ke unit brick.
  Free unbrick BELUM tercapai.

## BRUTAL PUTARAN 52–59 — rominfo/emulasi/fuzz/DA varian/FW/log/BootROM/paket (30 Des 2026)

Laporan: reports/2026-12-29/brutal52-rominfo.md,
brutal53-emulasi-ep0.md, brutal54-fuzz-dispatcher.md,
brutal55-da-varian.md, brutal56-fw-mt6833.md,
brutal57-log-teknisi.md, brutal58-bootrom-hunt.md,
brutal59-paket-lapangan.md + nvidia-katalog-teruji.md
+ brutal18-59-manifest.md (pengganti inventaris
18–49; berkas manifest lama tetap di repo).
Raw panel/katalog, binary bahan, dan harness
emulasi/fuzz dikecualikan dari repo. Unit brick
anonim. **Free unbrick BELUM tercapai** — target
kemungkinan free unbrick ≥60% belum tercapai;
angka berdiri (K 14,07% / U 0,62% / p(sesi) 0,94,
Δ0, tidak digeser putaran 52–59). **Brutal60 —
gap:** investigator gagal file kebijakan, belum
ada laporan putaran 60 (gap tercatat, tidak
dikarang, tidak ditunggu).

- **ROM-info — gerbang HACC asimetris urutan-jendela**
  (brutal52-rominfo.md): return 0 persis bila
  partisi `preloader` + tipe sah, baca jendela
  sampai titik sukses berhasil (maks 54×`0x3000`),
  marker `AND_ROMINFO_v` ketemu di jendela k, dan
  customer `MMM\x01` tipe-8 ketemu di jendela ≤k;
  customer hanya sesudah marker = `0xC0020002`
  seketika; baca gagal/marker absen = `0xC0020001`.
  ROM nonzero menghilangkan hang HACC brutal51,
  tidak menyentuh DA-version brutal49; taint =
  isi partisi+storage, host nol langsung;
  2023/2024 identik.
- **Emulasi EP0/TXWIN — eksekusi fungsi, bukan
  rantai** (brutal53-emulasi-ep0.md): Unicorn
  level-fungsi feasible dan jalan; fungsi RX
  `0x244288` dieksekusi apa adanya — alamat DMA
  bulk = `data+offset` tanpa clamp `0x400`, salin
  CPU EP0 menulis penuh di `data+0x400` bila offset
  di-preset segitu. Yang terbukti hanya aritmetika
  alamat fungsi terisolasi; akumulasi antar-paket
  tetap tertutup konsumen tty/poll-count + reset
  SETUP (brutal23), vonis rantai tidak berubah.
- **Fuzz dispatcher — nol primitif baru**
  (brutal54-fuzz-dispatcher.md): satu-satunya
  kandidat crash OOB terverifikasi tetap indeks
  string EP0 tanpa cek (brutal21); sisanya
  hang/latch/DoS ledger. Emulasi biner handler
  tidak feasible di VM sesi itu tanpa install baru;
  harness model terbatas + verifikasi anchor
  disassembly yang dijalankan. Vonis
  unbrick/SLA/auth/storage tidak berubah.
- **DA varian — nol DA vendor lain gratis-terambil**
  (brutal55-da-varian.md): paket LI9 V1478
  ter-range-extract central-directory-nya dan
  terbukti tidak memuat DA; preloader LI9 memuat
  K1+K2 byte-identik acuan P661N (signer Transsion
  stabil sekurang-kurangnya Des-2023 → Okt-2024
  lintas model). Hanya pasangan Transsion 2023/2024
  yang lolos PSS K2 + memuat modulus SLA +
  getter da_ver; DA vendor lain lokal gagal semua.
- **Firmware MT6833 — nol sampel baru, nol
  pasca-patch** (brutal56-fw-mt6833.md): tidak ada
  preloader MT6833 baru berhasil di-range-extract,
  tidak ada build pasca-patch CVE-2026-68669 /
  ALPS11059162 publik di Transsion/Samsung/Oppo;
  build terbaru tiap vendor semuanya sebelum
  7 Des 2026.
- **Log teknisi — nol log Phoenix/AMT P661N publik**
  (brutal57-log-teknisi.md): nol log PID_0003
  BROM sukses/gagal bererror SLA/DA terbaca; log
  P661N terverifikasi primer hanya Hovatek
  (error DA/SLA preloader) + UnlockTool
  (PRELOADER 0E8D:2000 → META 0E8D:2007, FRP,
  bukan BROM/flash). AMT Transsion MTK Auth
  Offline per mirror (bukan situs resmi) — jangan
  beli kredit AMT untuk jalur ini sekarang.
  MT6833 tidak seragam antar OEM, vonis chip
  brand lain tidak bisa dipinjam.
- **BootROM MT6833 — nol jujur**
  (brutal58-bootrom-hunt.md): dump mask ROM
  MT6833 persis tidak ditemukan publik sesi itu
  (katalog arsip + mirror + fork + search
  GitHub/XDA/web); yang ada hanya payload
  Kamakiri2, log brand lain parkir BROM,
  DA/preloader dump, repo rescue Samsung.
- **Paket lapangan — siap di atas kertas, belum
  eksekusi** (brutal59-paket-lapangan.md):
  capture+form+skrip read-only teruji offline,
  cek LK satu boot read-only terdefinisi, kriteria
  berhenti QMU/DA1/TXWIN eksplisit per gerbang.
  Penghalang lapangan = tiga fakta sesi berbayar
  pertama (capture? error persis? keadaan HP
  sesudahnya?) — tanpa itu langkah berbayar
  berikutnya buta. Nol klaim lapangan baru.
- **Katalog NVIDIA teruji nyata**
  (nvidia-katalog-teruji.md): 28 model dites chat,
  5/28 jalan (14 chat/reasoning → 5 jalan, 9 gagal
  timeout/end-of-life; 14 non-chat → 0 jalan chat
  sesuai kategori). Rotasi panel berikutnya hanya
  5 yang terbukti jalan; raw per model
  dikecualikan dari repo.
- **Lapangan tidak berubah:** bukti sesi berbayar
  gagal (capture + error persis + keadaan HP)
  nomor satu; LK fastboot menjawab/tidak (urutan
  baca brutal39); donor segenerasi diskriminator
  QMU; preloader X6711 V833 untuk bit K2 keluarga.
  Jangan stream ke unit brick.
  Free unbrick BELUM tercapai; target ≥60% belum
  tercapai (K 14,07% / U 0,62%).

## BRUTAL PANEL52 + PLATFORM52 + PUTARAN 61 — panel akselerator/platform/emulasi handler (30 Des 2026, sesudah 028c791a)

Laporan: reports/2026-12-29/brutal52-panel.md +
brutal52-panel52-manifest.md + brutal52-platform.md +
brutal61-emulasi-handler.md + brutal18-61-manifest.md
(pengganti inventaris 18–59; berkas manifest lama
tetap di repo). Raw panel52/panel61, harness emulasi
61 dikecualikan dari repo. Unit brick anonim.
**Free unbrick BELUM tercapai** — target kemungkinan
free unbrick ≥60% belum tercapai; angka berdiri
K 14,07% / **U 0,62%** / p(sesi) 0,94, Δ0.
Brutal60 tetap gap investigator gagal file
kebijakan, belum ada laporan putaran 60.

- **Panel52 akselerator brutal52–59 — Δ0**
  (brutal52-panel.md + manifest52): enam suara Δ0
  (DeepSeek, Groq-qwen kepotong cap, NVIDIA Ultra
  kepotong cap, laguna-xs, OpenHands, MiniMax —
  dua terakhir harness/model DeepSeek sama, bukan
  independen); Horde sampah bobot nol;
  Gemini/Groq-gptoss/OpenRouter 429; NVIDIA
  SuperVL/nano-omni/lightning kosong reasoning
  menelan cap. Qwen web + DeepSeek web BELUM ada
  jawaban (menunggu browser parent, file error di
  manifest, suara tidak dikarang). Titik final =
  baseline panel51 persis K 14,07% / U 0,62%,
  Δ semua 0,00pp. Token DeepSeek tercatat panel
  ini 113.319, kumulatif 8.338.090 + tak tercatat.
- **Platform52 — nol material baru**
  (brutal52-platform.md, cek live 30 Des
  ±13:48–13:50 WIB): nol log BROM 0x0003 MT6833
  Transsion, nol commit/issue TXWIN baru, nol dump
  BootROM MT6833, nol bulletin MediaTek Jan 2027,
  nol PoC/patch-diff CVE-2026-68669 selain repo
  riset sendiri, nol PL-exploit berlog, nol
  DA/auth bocor baru; pembanding Oppo A79/Samsung
  A146P tetap pra-patch-Des 2026, OTA P661N tetap
  nol full OTA. Probabilitas tidak digeser.
- **Emulasi handler61 — vonis bootstrap brutal23
  terkonfirmasi eksekusi** (brutal61-emulasi-
  handler.md): handler/poll/tty dieksekusi
  berurutan (Unicorn, offline); offset RX tidak
  pernah bertahan antar-putaran pada state
  tercapai — pasca-configured konsumen
  tty/poll-count menolkan offset tiap putaran,
  pra-configured DMA bulk tidak pernah
  terprogram. Akumulasi hanya pada kontrol preset
  tak tercapai (configured=0+dev_count=4) dan stub
  count EP0 128 B > maxpacket 64. Peluang rantai
  TXWIN tidak naik; sisa penentu perilaku HW
  brutal23 §5 (count/FIFO/IRQ), bukan kode.
  Koreksi label alamat state EP0 = 0x2759E4.
- **Lapangan tidak berubah:** bukti sesi berbayar
  gagal (capture + error persis + keadaan HP)
  nomor satu; LK fastboot menjawab/tidak (urutan
  baca brutal39); donor segenerasi diskriminator
  QMU; preloader X6711 V833 untuk bit K2 keluarga.
  Jangan stream ke unit brick.
  Free unbrick BELUM tercapai; target ≥60% belum
  tercapai (K 14,07% / U 0,62%).

## BRUTAL PUTARAN 61–68 — panel/platform/X6711/LI9/penentu60/S_DA/Q_DA/B (30 Des 2026, sesudah 028c791a)

Laporan: reports/2026-12-29/brutal61-panel.md +
brutal61-panel61-manifest.md + brutal61-platform.md +
brutal62-{panel,panel62-manifest,platform,x6711-retry}.md +
brutal63-{panel,panel63-manifest,platform,preloader-pasca2025}.md +
brutal64-{penentu60,platform}.md +
brutal65-{jembatan-sda,panel,panel65-manifest}.md +
brutal66-{platform,rubrik-qda}.md +
brutal67-rubrik-skor.md + brutal68-audit-b.md +
brutal18-68-manifest.md (pengganti inventaris 18–61).
Raw panel61/62/63/65/66, harness, binary firmware
dikecualikan dari repo. Unit brick anonim.
**Free unbrick BELUM tercapai** — target kemungkinan
free unbrick ≥60% belum tercapai; angka berdiri
**U 0,6176377227799%**, Δ0. Gap: brutal50 bedah efuse
dan brutal60 investigator gagal file kebijakan;
panel66 belum ada laporan panel/manifest anggota;
brutal64/67/68 tanpa panel.

- **61–63 — Δ0:** panel61 emulasi handler, panel62
  K2 X6711 V833 Feb-2025 byte-identik acuan, panel63
  paket LI9 Jul-2025 nyata tapi AES password berbayar
  (preloader pasca-Feb-2025 tetap nol di tangan);
  platform61/62/63 nol material baru penggerak vonis.
- **64 penentu60:** U≥60% mustahil lewat satu faktor;
  penentu produk B·S_DA·Q_DA, ketiganya harus >0,5993
  sekaligus; plafon S_DA=1 sendiri U 5,20%.
- **65 jembatan S_DA + panel65:** S_DA tetap 0,09,
  Δ0 titik + bendera arah cenderung turun; warisan
  state preloader mati struktural, reachability host
  pra-SLA nol, handler tulis DA2 hanya pasca-SLA.
- **66 rubrik Q_DA:** 0,36 bukan probabilitas
  terukur/severity sah dalam produk — placeholder
  judgment beku kontinuitas ledger. Platform66 nol
  material baru sejak brutal64.
- **67 skor rubrik:** skor G1–G5 atas inventaris
  image lokal + write-set W, ΔU 0.
- **68 audit B:** ΔU eksak 0,00pp, B tetap 0,14025,
  U tetap 0,6176377227799% — bukan karena dekomposisi
  B terbukti benar, faktornya tanpa denominator baru.
  Penentu berikutnya tetap brutal64–68: B, S_DA,
  Q_DA sekaligus, bukan satu faktor tunggal.

## BRUTAL PANEL66 + PUTARAN 69–76 — Q_DA/S_DA garpu-b/ledger/event 0,85/DEVAPC/carveout/EMI MPU/slave gap (30 Des 2026, sesudah 028c791a)

Laporan: reports/2026-12-29/brutal66-panel.md +
brutal66-panel66-manifest.md +
brutal69-sda-garpu-b.md + brutal70-audit-non-da.md +
brutal71-ledger-jujur.md + brutal72-event-085.md +
brutal73-devapc-abort.md + brutal74-dram-carveout.md +
brutal75-emi-mpu.md + brutal76-gap-slave.md +
brutal76-platform.md + brutal18-76-manifest.md
(pengganti inventaris 18–68). Raw panel66, harness,
binary firmware dikecualikan dari repo. Unit brick
anonim.
**Free unbrick BELUM tercapai** — target kemungkinan
free unbrick ≥60% belum tercapai; angka berdiri
**U 0,6176377227799%**, Δ0. Gap: brutal50 bedah efuse
dan brutal60 investigator gagal file kebijakan;
brutal64, 67–76 tanpa panel (audit/sintesis/platform).

- **66 panel Q_DA — Δ0 titik:** sembilan suara sah
  Δ0; 0,36 bukan probabilitas terukur/severity sah,
  hanya placeholder judgment beku; definisi Q_DA/H
  dikunci. Qwen web + DeepSeek web belum ada jawaban
  (file error di manifest, suara tidak dikarang).
- **69 S_DA garpu-b:** jalur tulis storage DA1 ada
  lengkap, tanpa gerbang otorisasi kedua; S_DA 0,09
  tidak defensible sebagai kondisional eksekusi DA1
  (dobel-penalti), tapi S_DA|b tak teridentifikasi
  numerik offline. ΔU eksak 0,00pp.
- **70 audit non-DA:** A 0,05% / L 0,13% / R 0,03%
  tidak digeser, tanpa denominator sah pengganti;
  plafon A sendirian U 8,60%. ΔU eksak 0,00pp.
- **71 ledger jujur:** tidak satu pun titik faktor
  probabilitas terukur berdenominator (kecuali
  L_ota=0); tiga opsi pembukuan, jarak ke 60% jurang
  struktur, batas opsi terlonggar 1,98–5,20%.
- **72 event 0,85:** 0,85 kini placeholder berdaftar
  event, nilai tak teridentifikasi; plateau floor
  bukan identifikasi. ΔU eksak 0,00pp, B 0,14025.
- **73 DEVAPC/abort (E6):** interrupt DEVAPC tertutup
  sebagai pengganggu loop; abort sinkron tanpa handler
  DA1; sisa SEA menyempit. Pengaruh 0,85/p(QMU)/S_b
  nol geser.
- **74 carveout DRAM (E1):** tertutup sebagai
  mekanisme penghuni (penghuni carveout belum dimuat
  tahap DA1); koreksi timing DEVAPC init
  pasca-handshake. Pengaruh 0,85 nol geser.
- **75 EMI MPU:** pemicu SLVERR EMI-MPU-carveout
  tertutup (bank region dinolkan preloader
  pra-handshake, CTRL 0xFFFFFFFE); E4 pemicu lain
  tetap terbuka. Nol geser.
- **76 slave gap + platform:** jendela relevan
  0x0–0x282C00, MMIO ≥0x10000000 tak tercapai stream
  koheren; E5 bentuk langsung tertutup, E7/E8
  menyempit. Platform76 nol material baru sejak
  brutal66. ΔU eksak 0,00pp; U tetap
  0,6176377227799%, target ≥60% belum tercapai.

## BRUTAL PANEL71 + PUTARAN 77–78 — garpu-b terkunci/SRAM 0x110000/TTBR-TLB (30 Des 2026, sesudah 028c791a)

Laporan: reports/2026-12-29/brutal71-panel.md +
brutal71-panel71-manifest.md (manifest anggota
ringkas) + brutal72-event-085.md +
brutal73-devapc-abort.md + brutal74-dram-carveout.md +
brutal75-emi-mpu.md + brutal76-gap-slave.md +
brutal76-platform.md + brutal77-sram-110000.md +
brutal78-ttbr-tlb.md + brutal18-78-manifest.md
(pengganti inventaris 18–76). Raw panel71, harness,
binary firmware dikecualikan dari repo. Unit brick
anonim.
**Free unbrick BELUM tercapai** — target kemungkinan
free unbrick ≥60% belum tercapai. Garpu-b terkunci
panel71: B = kontrol bersih wrap/eksekusi konteks
DA1, opsi garpu-a ditolak diadopsi sekarang, S_DA
0.09 pensiun sebagai kondisional diganti S_b tak
teridentifikasi numerik offline. Angka berdiri dua
lapis: **U kontinuitas 0.6176377227799%** (titik
placeholder warisan, Δ0), laporan utama sensitivitas
kondisional U(S_b), **sensitivitas S_b plafon
5.2048781706700%** pada S_b=1 — bukan posterior,
bukan klaim Δ. Gap: brutal50 bedah efuse dan
brutal60 investigator gagal file kebijakan;
brutal64, 67–70, 72–78 tanpa panel; Qwen web +
DeepSeek web panel71 belum ada jawaban (file error
di manifest, suara tidak dikarang).

- **71 panel garpu — Δ0 semua titik:** sebelas suara
  sah, enam kunci garpu-b, lima opsi titik
  kontinuitas murni, opsi garpu-a nol suara sah;
  11/11 Δ0 dan tidak ada jalan material ke 60%.
  Jarak target ≥60% belum tercapai di bentuk laporan
  mana pun (titik kontinuitas maupun plafon S_b=1).
- **77 SRAM 0x110000 (E7):** tertutup untuk penghuni
  hidup tahap DA1 — heap DA1 berakhir persis di
  0x110000, stack di cache-share, penghuni nyata
  warisan preloader (ram_console/plat-dbg/log-store/
  mrdump) tanpa konsumen dispatcher DA1. Pengaruh
  0.85/p(QMU)/S_b nol geser; ΔU eksak 0.00pp.
- **78 TTBR/TLB/MMU (E15/E9):** E15 tertutup sebagai
  event mandiri rezim B (tabel identitas hanya
  tertimpa chunk sesudah titik fetch kontrol,
  konsekuensi cabang E14, menghargainya terpisah
  dobel); E9 menyusut tertutup kondisional, sisa
  silikon nonstandar kelas E18. Pengaruh
  0.85/p(QMU)/S_b nol geser; ΔU eksak 0.00pp.
- **Angka akhir sesudah 78:** U kontinuitas
  0.6176377227799%, sensitivitas S_b plafon
  5.2048781706700%, target ≥60% belum tercapai.

## BRUTAL PUTARAN 79–82 — koherensi/sisa event/E3-E4-E11/paket donor+platform (30 Des 2026, sesudah 028c791a)

Laporan: reports/2026-12-29/brutal79-koherensi-stream.md +
brutal80-sisa-event.md + brutal81-e3-e4-e11.md +
brutal82-paket-donor.md + brutal82-platform.md +
brutal18-82-manifest.md (pengganti inventaris 18–78).
Raw panel79, harness, binary firmware dikecualikan dari
repo. Unit brick anonim.
**Free unbrick BELUM tercapai** — target kemungkinan
free unbrick ≥60% belum tercapai. Angka berdiri dua
lapis: **U kontinuitas 0.6176377227799%** (titik
placeholder warisan panel71, Δ0), laporan utama
sensitivitas kondisional U(S_b), **sensitivitas S_b
plafon 5.2048781706700%** pada S_b=1 — bukan posterior,
bukan klaim Δ. Gap: brutal50 bedah efuse dan brutal60
investigator gagal file kebijakan; brutal64, 67–70,
72–82 tanpa panel (panel79 raw ada, laporan panel79
belum ada).

- **79 koherensi/stream (E12–E14):** rezim B, E12/E13
  tertutup sebagai event mandiri (anak kegagalan-diversi
  yang sama dengan E14, pola E15); E14 tetap terbuka,
  diversi harus sebelum DMA chunk 49968 menimpa closure
  recv. ΔU eksak 0.00pp.
- **80 sisa event 0,85:** residu terdefinisi, tujuh
  kelas terbuka E2/E3/E4/E8/E11/E14/E18; massa
  kegagalan tidak terbukti kecil, nilai 0,85 tetap tak
  teridentifikasi. ΔU eksak 0.00pp.
- **81 E3/E4/E11:** ketiganya menyempit nyata, tidak
  satu pun tertutup penuh, massa tanpa denominator.
  ΔU eksak 0.00pp.
- **82 paket donor + platform:** tangga ambang donor
  g → sesi/QMU → 0,85-event → S_b → Q dengan
  diskriminator per gerbang; donor membuktikan
  mekanisme/kelas, bukan massa. Platform82 nol material
  baru sejak brutal76. ΔU eksak 0.00pp.
- **Angka akhir sesudah 82:** U kontinuitas
  0.6176377227799%, Δ0, sensitivitas S_b plafon
  5.2048781706700%, target ≥60% belum tercapai.

## BRUTAL PUTARAN 83–86 — audit kelengkapan/korpus era g/DTS-TRM/servis-closure (30 Des 2026, sesudah 028c791a)

Laporan: reports/2026-12-29/brutal83-audit-lengkap.md +
brutal84-korpus-era-g.md + brutal85-dts-trm.md +
brutal86-servis-closure.md + brutal18-86-manifest.md
(pengganti inventaris 18–82). Harness, binary firmware
dikecualikan dari repo. Unit brick anonim.
**Free unbrick BELUM tercapai** — target kemungkinan
free unbrick ≥60% belum tercapai. Angka berdiri dua
lapis: **U kontinuitas 0.6176377227799%** (titik
placeholder warisan panel71, Δ0), laporan utama
sensitivitas kondisional U(S_b), **sensitivitas S_b
plafon 5.2048781706700%** pada S_b=1 — bukan posterior,
bukan klaim Δ. Gap: brutal50 bedah efuse dan brutal60
investigator gagal file kebijakan; brutal64, 67–70,
72–86 tanpa panel (panel79 raw ada, laporan panel79
belum ada).

- **83 audit kelengkapan 18–82:** riset offline mentok
  untuk pertanyaan mengikat U ≥60%, belum mentok untuk
  kebersihan ledger; sudut belum disentuh kelas
  penyempitan/denominator/pembuktian, tak satu pun bisa
  menggerakkan produk pengali yang mengikat. ΔU eksak
  0.00pp.
- **84 korpus era g:** korpus publik bertanggal
  terbangun (25 build/5 model, signer K2 stabil 3/3
  terverifikasi Okt-2024–Feb-2025, nol sampel isi
  pasca-19-Feb-2025), kelas bukti g tidak berubah —
  tanggal build sistem tidak menentukan preloader,
  frekuensi listing bukan distribusi populasi unit.
  ΔU eksak 0.00pp.
- **85 DTS/TRM (E8/E11/E18):** E8/E11 menyempit, E18
  terkupas sebagian, tak satu pun tertutup; default
  DEVAPC tahap DA terbukti tidak terpublikasi (izin
  dipegang TrustZone/ATF), sync/async external abort
  tetap IMPLEMENTATION DEFINED. ΔU eksak 0.00pp.
- **86 servis + closure:** kanal resmi ada, nol
  full-flash gratis terdokumentasi untuk unit brick di
  luar syarat garansi (kelayakan = fakta unit nol
  data), L tetap; penyebut closure terhitung 4/5
  binary, LK paling bersih 360/2.255 = 15,96%,
  recovery persen tidak terdefinisi. ΔU eksak 0.00pp.
- **Angka akhir sesudah 86:** U kontinuitas
  0.6176377227799%, Δ0, sensitivitas S_b plafon
  5.2048781706700%, target ≥60% belum tercapai.

## BRUTAL PUTARAN 87–89 — sertifikat formal/parser diferensial/sintesis mentok (30 Des 2026, sesudah 028c791a)

Laporan: reports/2026-12-29/brutal87-formal-model.md +
brutal88-parser-diferensial.md +
brutal89-sintesis-mentok.md + brutal18-89-manifest.md
(pengganti inventaris 18–86). Harness, binary firmware
dikecualikan dari repo. Unit brick anonim.
**Free unbrick BELUM tercapai** — target kemungkinan
free unbrick ≥60% belum tercapai. Angka berdiri dua
lapis: **U kontinuitas 0.6176377227799%** (titik
placeholder warisan panel71, Δ0), laporan utama
sensitivitas kondisional U(S_b), **sensitivitas S_b
plafon 5.2048781706700%** pada S_b=1 — bukan posterior,
bukan klaim Δ. Jarak ke 60%: 59.3823622772201pp di
titik kontinuitas, 54.79512182933pp di plafon. Gap:
brutal50 bedah efuse dan brutal60 investigator gagal
file kebijakan; brutal64, 67–70, 72–89 tanpa panel
(panel79 raw ada, laporan panel79 belum ada).

- **87 model formal + fuzz antar-generasi:** sertifikat
  bersyarat premis transkripsi — handler pasca-SLA tak
  tercapai pra-auth dalam model (BFS exhaustif +
  invarian induktif), registry DA1 tanpa storage kedua
  generasi; fuzz diferensial parser antar-generasi
  persis divergensi ledger, nol baru. ΔU eksak 0.00pp.
- **88 parser diferensial antar-implementasi:**
  cert/seccfg/GPT — cert beda persis kelas OID.12 DA2,
  seccfg persis kelas brutal38, GPT kernel↔preloader
  beda struktural terkarakterisasi tapi taint storage
  internal terpercaya. Sudut brutal83 §1.5 tertutup.
  ΔU eksak 0.00pp.
- **89 sintesis mentok:** semua sudut offline brutal83
  §1.1–1.7 tertutup/dikerjakan di brutal84–88, §1.8 di
  luar cakupan sah; riset offline mentok penuh, sisa
  yang menentukan massa hanya fakta lapangan (keadaan
  unit, tiga fakta sesi berbayar, kelayakan garansi,
  satu sampel isi pasca-era) dan fakta donor (reaksi
  QMU/S_b, penutup E8/E11, massa E18/E2/E14, w_i).
  Diskriminator termurah: tiga fakta sesi berbayar
  yang sudah terjadi, biaya nol. ΔU eksak 0.00pp.
- **Angka akhir sesudah 89:** U kontinuitas
  0.6176377227799%, Δ0, sensitivitas S_b plafon
  5.2048781706700%, jarak ke 60% 59.3823622772201pp /
  54.79512182933pp di plafon, target ≥60% belum
  tercapai.

## BRUTAL PANEL79 + PUTARAN 90-PLATFORM — event 0,85/platform publik (30 Des 2026, sesudah 028c791a)

Laporan: reports/2026-12-29/brutal79-panel.md +
brutal79-panel79-manifest.md (manifest anggota
ringkas; transkrip mentah panel79 dikecualikan) +
brutal90-platform.md + brutal18-90-manifest.md
(pengganti inventaris 18–89). Harness, binary firmware
dikecualikan dari repo. Unit brick anonim.
**Free unbrick BELUM tercapai** — target kemungkinan
free unbrick ≥60% belum tercapai. Angka berdiri dua
lapis: **U kontinuitas 0.6176377227799%** (titik
placeholder warisan panel71, Δ0), laporan utama
sensitivitas kondisional U(S_b), **sensitivitas S_b
plafon 5.2048781706700%** pada S_b=1 — bukan posterior,
bukan klaim Δ. Jarak ke 60%: 59.3823622772201pp di
titik kontinuitas, 54.79512182933pp di plafon. Gap:
brutal50 bedah efuse dan brutal60 investigator gagal
file kebijakan; brutal64, 67–70, 72–78, 80–89 tanpa
panel; putaran 90 platform saja di staging ini
(laporan panel90 belum masuk staging ini).

- **79 panel event 0,85:** penutupan 73–79 sah hanya
  parsial/mekanisme dan penghapus dobel, bukan
  penutupan probabilistik; 0,85 tetap placeholder
  berdaftar event, nilai tak teridentifikasi
  (11/11 suara berhasil). ΔU eksak 0.00pp.
- **90 platform publik:** nol material baru sejak
  brutal82 — nol commit TXWIN baru, nol mt6833 di
  Zenofex, bulletin Jan 2027 tetap 404, nol
  PoC/patch-diff CVE-2026-68669 pihak lain, nol log
  pid_0003 MT6833 Transsion, nol DA/auth bocor
  terverifikasi. ΔU eksak 0.00pp.
- **Angka akhir sesudah 90:** U kontinuitas
  0.6176377227799%, Δ0, sensitivitas S_b plafon
  5.2048781706700%, jarak ke 60% 59.3823622772201pp /
  54.79512182933pp di plafon, target ≥60% belum
  tercapai.

## BRUTAL90-PANEL FINAL — mentok offline gerbang ≥60% (30 Des 2026, sesudah 028c791a)

Laporan: reports/2026-12-29/brutal90-panel.md +
brutal90-panel90-manifest.md (manifest anggota
ringkas; transkrip mentah panel90 dikecualikan) +
brutal90-platform.md + brutal18-90-manifest.md final
(pengganti inventaris 18–89). Harness, binary firmware
dikecualikan dari repo. Unit brick anonim.
**Free unbrick BELUM tercapai** — target kemungkinan
free unbrick ≥60% belum tercapai. Riset offline
**mentok untuk gerbang ≥60%** di bawah model terkunci
(11/11 suara berhasil panel90, sudut terlewat
pengubah keputusan nol); bukan mentok absolut dan
bukan ledger bersih — "mentok penuh" brutal89 hanya
sah untuk daftar sudut brutal83 yang selesai
dikerjakan. Angka berdiri dua lapis: **U kontinuitas
0.6176377227799%** (titik placeholder warisan panel71,
Δ0), laporan utama sensitivitas kondisional U(S_b),
**sensitivitas S_b plafon 5.2048781706700%** pada
S_b=1 — bukan posterior, bukan klaim Δ. Jarak ke 60%:
59.3823622772201pp di titik kontinuitas,
54.79512182933pp di plafon. Sisa penentu massa hanya
fakta lapangan dan fakta donor. Gap: brutal50 bedah
efuse dan brutal60 investigator gagal file kebijakan;
brutal64, 67–70, 72–78, 80–89 tanpa panel.

- **90 panel mentok offline:** mentok U≥60% sah;
  mentok ledger belum bersih (closure 4/5, numerator
  recovery tak terdefinisi, placeholder tanpa
  denominator massa); mentok absolut tidak terbukti.
  Kandidat data field S_b/massa-event terkurung
  plafon 5.2048781706700%. ΔU eksak 0.00pp.
- **Angka akhir final sesudah 90:** U kontinuitas
  0.6176377227799%, Δ0, sensitivitas S_b plafon
  5.2048781706700%, jarak ke 60% 59.3823622772201pp /
  54.79512182933pp di plafon, mentok offline untuk
  gerbang ≥60%, target ≥60% belum tercapai.
