# Brutal Mode Putaran 4 — Sintesis Gabungan (29 Des 2026)

Sudut yang menghasilkan laporan: global TXWIN (parsial), keterjangkauan
LK, PMIC rail UFS, permukaan baru N1–N6, web, panel semua AI.
Satu sudut dihentikan pengaman runtime sebelum laporan tersimpan;
isinya tidak dihasilkan putaran ini dan tidak dikarang di sini
(lihat pengecualian). Pemilik unit brick dianonimkan di seluruh
laporan ini. Acuan: brutal2-gabungan-29des.md,
brutal3-gabungan-29des.md (folder ini).

## Temuan baru

1. **Global TXWIN 0x2762c4–0x276324 terpetakan sebagian
   (brutal4-global-txwin.md, parsial).** Rentang itu bukan 25 global
   lepas: 0x2762c4 flag usb_configured (diset handler EP0
   SET_CONFIGURATION, di-polling handshake 0x227f72, gerbang tty
   service), 0x2762cc ring buffer TX tty struct 0x18 (kapasitas
   0x400, base 0x271538), 0x2762e4 buffer string descriptor
   "CDC ACM Communication Interface", 0x276324 buffer string
   "CDC ACM Data Interface". Urutan tertimpa dari data RX 0x275a08:
   interface +0x830, array endpoint +0x84c, configured +0x8bc,
   ring TX +0x8c4, string comm +0x8dc, string data +0x91c,
   TX URB +0x954, pointer TX +0x964. 0x2762c8 belum teridentifikasi
   (GOT ada, xref ROPI nol sejauh scan). Laporan berhenti di tahap
   ini; efek per-global sesudah tertimpa belum divonis tuntas.

2. **Keterjangkauan LK terputuskan bersyarat
   (brutal4-lk-terjangkau.md).** FASTBOOT mudah dipilih host tanpa
   auth dan tanpa cek forbidden (beda cabang meta/factory), tapi
   balasan OBTSAF hanya membuktikan DRAM init + part_init sudah
   dilewati, bukan LK tercapai. Sesudah handshake preloader masih
   memuat SSPM, LK, TEE, MCUPM dengan verifikasi cert/versi/auth
   (img_auth_required=1): lk/sspm/mcupm slot aktif korup atau salah
   cert = assert hang / Load Failed, tanpa fallback slot otomatis.
   Di dalam LK: seccfg/vbmeta/boot korup tidak menggagalkan thread
   fastboot; logo slot aktif unsigned/korup (locked) = panic
   platform_init sebelum fastboot, logo hilang justru aman;
   mblock PL↔LK beda format = halt loop. Peluang thread fastboot:
   tinggi bila lk+sspm+mcupm+logo slot aktif utuh, nol bila
   lk/sspm/mcupm korup, rendah bila logo unsigned. Isi partisi unit
   brick belum diketahui, jadi peluang aktual belum terukur. Tanda
   tercapai = enumerasi USB fastboot LK + `getvar product`, bukan
   OBTSAF. Bila tercapai, nilai brutal3 berdiri: `oem dump`
   25 partisi + `set_active` hidup locked; flash/erase/boot mati.

3. **PMIC power-cycle + rail UFS bersyarat lemah
   (brutal4-pmic-rail-ufs.md, lanjutan brutal3-pmic-0xc7.md).**
   Power-cycle terkendali via cmd 0xc7 hidup keyakinan tinggi
   (retry slot tanpa cabut baterai, tidak mengubah misc/slot).
   Hipotesis rail: register kandidat nyata (VEMC = kandidat VCC
   storage 2,9–3,3 V, VUFS = LDO 1,8 V kandidat VCCQ2; VCCQ 1,2 V
   belum terpetakan) dan 0xc7 bisa menulisnya tanpa whitelist,
   tetapi tiga gerbang belum terbukti: clear EN benar-benar
   memutus rail fisik, setting bertahan melewati reset AP
   (gerbang terlemah; cmd 0x80 bukan reset AP, reset harus lewat
   WDT_SWRST), dan BootROM parkir BROM cmd-enabled saat UFS mati
   total (GFH permanent-disable tidak mengunci bila header
   preloader tak terbaca; efuse BROM cmd-disable statusnya belum
   diketahui). Penilaian laporan 10–25% gabungan; panel menilai
   itu tepi atas (lihat butir 6). Donor sacrificial saja, sesudah
   capture; tidak layak mengorbankan sesi Phoenix unit brick.

4. **Permukaan baru N1–N6 (brutal4-permukaan-baru.md): tidak ada
   permukaan host pra-auth baru yang hidup.** N1 LK `oem usb2jtag`
   + SCP-log-UART bersyarat LK (JTAG HW terbuka keyakinan rendah);
   N2 preloader self-write storage (PL_LOG_STORE/tran_devmsg/
   kalibrasi) mati sebagai jalur host, nilai diagnosis sedang;
   N3 DA efuse/OTP/RPMB mati pra-SLA; N4 persistensi reset
   RTC SPAR/BBPU + PMIC scratch + WDT DDR-reserve bersyarat;
   N5 modem CCCI + consys di LK bersyarat LK/storage; N6
   DFD/kedump/mrdump/ram-console bersyarat fisik/boot-reason.
   Semuanya baris kelengkapan cakupan + diagnosis, bukan jalur.

5. **Web putaran 4: nol material baru hari ini
   (brutal4-web.md).** TXWIN beku commit 6 Des, CVE-2026-68669
   tetap tanpa PoC publik, bulletin MediaTek tetap v2.1, paket
   Oppo A79 15.0.0.21xx belum terindeks, Samsung SM-A146P tetap
   EZK1 patch Nov 2026, nol log PL exploit P661N/MT6833 Transsion
   baru, nol dump BootROM MT6833. Catatan bukan material baru:
   klaim vendor "AntiCrack bypass" Transsion 18 Des tanpa log —
   pantau log SLA:ON sukses, sampai itu ada vonis tidak berubah.

6. **Panel konsensus ±1% (brutal4-panel.md).** Empat AI × dua
   putaran, klaim diverifikasi ke binary/laporan. Tidak ada cara
   baru yang bertahan sebagai jalur software gratis. Peluang
   unbrick gratis: DeepSeek 1%, OpenRouter 1%, Groq 0,4%
   (Gemini r2 35–40% dibuang, goyah kena koreksi) — konsensus ±1%,
   sejalan brutal3 sub-1%–2%. Dua koreksi arah panel: angka rail
   10–25% dinilai tepi atas (DeepSeek r2 3%, OpenRouter 7%,
   Groq 1%); TXWIN punya lubang jangkauan konkret — 3 paket yang
   terbukti kode hanya 0x600, pointer TX +0x964 butuh paket 4/5
   yang bergantung FIFO/DMA hardware + timing, sedangkan pointer
   EP0 +0x424 pasti dalam jangkauan. LK fastboot tercapai
   3–45% menurut asumsi isi partisi (bukan unbrick, hanya
   dump/set_active). Karangan panel yang gugur dicatat di laporan
   panel; transkrip mentah panel4-raw/.

## Vonis berubah / tidak

- **Tidak berubah arah, diperkuat:** unbrick gratis belum
  terbukti, keyakinan tinggi. TXWIN tetap satu-satunya primitif
  tulis pre-auth yang hidup (DA2-FIFO mati koreksi brutal3 atas
  brutal2: flag DMA=1 pra-SLA, keyakinan 99% binary ini).
- **Diperjelas:** TXWIN TX-redirect belum terbukti terjangkau
  (0x600 terbukti kode vs +0x964); EP0 ptr +0x424 dalam jangkauan.
  Global sebelum pointer TX kini terpetakan sebagian (configured
  flag, ring TX, string descriptor) — konsumen/efek tertimpa
  belum divonis tuntas karena laporan parsial.
- **Bersyarat, bukan jalur:** LK fastboot (dump/set_active bila
  lk+sspm+mcupm+logo slot aktif utuh), PMIC power-cycle (retry),
  rail UFS (lemah, donor-only), N1–N6 (cakupan/diagnosis).
- **Mati tetap mati:** DA2-FIFO, auth/storage via PMIC, N2/N3
  sebagai jalur host/pra-SLA, dan seluruh daftar mati
  brutal2/brutal3 tidak dibuka lagi putaran ini.

## Tabel ringkas per sudut

| Sudut | Laporan | Vonis |
|---|---|---|
| 1 Global TXWIN | brutal4-global-txwin.md (parsial) | Terpetakan sebagian; efek tertimpa belum tuntas |
| 2 — | tidak ada laporan | Dihentikan pengaman runtime sebelum laporan; isi tidak dikarang |
| 3 LK terjangkau | brutal4-lk-terjangkau.md | Bersyarat isi partisi; OBTSAF ≠ LK tercapai |
| 4 PMIC rail UFS | brutal4-pmic-rail-ufs.md | Power-cycle hidup; rail lemah donor-only, panel: 10–25% tepi atas |
| 5 Permukaan baru | brutal4-permukaan-baru.md | N1–N6 bersyarat/mati; nol permukaan pra-auth hidup |
| 6 Web | brutal4-web.md | Nol material baru 29 Des |
| 7 Panel | brutal4-panel.md | Konsensus unbrick gratis ±1%; TX-redirect lubang 0x600 vs +0x964 |

## Pengecualian 99% eksplisit

- **Global TXWIN parsial:** brutal4-global-txwin.md berhenti di
  tahap peta wilayah; 0x2762c8 belum teridentifikasi dan efek
  per-global sesudah tertimpa (termasuk apakah configured flag /
  ring TX yang tertimpa membantu atau menggagalkan rantai)
  belum divonis.
- **Satu sudut dihentikan pengaman runtime sebelum laporan
  tersimpan.** Tidak ada laporan sudut itu putaran ini; sintesis
  ini tidak mengarang isinya dan vonis apa pun dari sudut itu
  tidak dihasilkan.
- Build preloader/LK unit brick belum diverifikasi (semua vonis
  binary unit sehat build 20250106-150845 dan LK yang dibedah);
  data unit brick nol (GPT/misc/expdb/log Phoenix belum ada);
  isi partisi slot aktif unit brick belum diketahui.
- Hardware tak terputuskan offline: DMA/FIFO EP OUT paket 4/5,
  persistensi rail PMIC melewati reset, fallback BROM MT6833,
  efuse BROM cmd-disable, nilai fuse JTAG/SPAR/sec_usbdl.
  BootROM MT6833 tanpa dump publik.
- Web: grup privat, menu vendor sesudah login, dan log tak
  terindeks tidak terjangkau; ketiadaan publik ≠ bukti mutlak.
- Transkrip mentah panel (panel4-raw/) tidak diringkas baris per
  baris di sini; vonis panel + klaim gugur ada di brutal4-panel.md.

## Langkah lapangan berikutnya

1. **Capture Phoenix unit brick dulu — prioritas nomor satu,**
   sebelum kredit terpakai dan sebelum uji apa pun; jangan
   dikorbankan untuk TXWIN/PMIC/LK.
2. Sesudah capture aman: cek LK fastboot tercapai atau tidak
   (tanda: enumerasi fastboot + `getvar product`, bukan OBTSAF);
   bila ya, `oem dump` expdb/seccfg/misc/preloader/lk +
   `set_active` bila slot sebelah utuh.
3. PMIC power-cycle untuk retry slot sesudah capture; rail UFS
   hanya donor sacrificial, mulai dari pertanyaan termurah
   (clear EN mengubah MON dan sesi tetap hidup?).
4. Uji donor TXWIN sesudah capture, fokus akumulasi paket 4/5 +
   pointer EP0; kriteria tinggalkan eksplisit (ambang EP0 tanpa
   deviasi = hardware clamp, tinggalkan).
5. Pantau: log SLA:ON sukses MT6833 Transsion dari gelombang
   vendor, paket Oppo A79 15.0.0.21xx, build Samsung A14 5G
   pasca-patch ~Feb 2027, PoC CVE-2026-68669.
