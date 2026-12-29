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
