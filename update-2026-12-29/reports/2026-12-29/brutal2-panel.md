# Panel debat AI sudut 6 — P661N, 29 Des 2026

Metode: tiap AI diberi prompt identik berisi fakta mentah saja (tanpa
kesimpulan Muse selain vonis yang diminta diserang di Q1), independen,
tidak saling lihat jawaban. Materi teknis publik/anonim saja ("bricked
unit"), tanpa data pribadi/token. DeepSeek tidak disentuh (investigator
lain). HP tidak disentuh. Semua klaim konkret panel diverifikasi
investigator ke laporan lokal (`brutal-gabungan-29des.md`,
`audit-txwin.md`, `txwin-layout-ram.md`, `audit-usb-endpoint-preloader.md`,
`brutal-preloader-takterpetakan.md`, `fuzz-da2-praauth.md`,
`lead-hrid-emsg.md`) + satu pencarian web primer repo TXWIN.

## Status kanal (ping 29 Des 2026 ±07.47 WIB, "Reply with exactly: PING-OK")

| Kanal / model | Ping | Debat |
|---|---|---|
| Gemini API `gemini-3-flash-preview` (custom.google-gemini) | ✅ PING-OK | ✅ jawab penuh (5.328 B) |
| Groq `openai/gpt-oss-120b` (custom.groq) | ✅ PING-OK | ⚠️ jawab 12.350 B, **terpotong di awal Q4** (batas output) — Q4-nya tidak ada, tidak dikarang |
| Groq `qwen/qwen3.8-27b` (custom.groq) | ✅ PING-OK | ✅ jawab penuh (8.194 B, ekor safety note terpotong) |
| OpenRouter `nvidia/nemotron-3-ultra-550b-a55b:free` | ❌ HTTP 404 provider Nvidia ("Function … Not found for account") | tidak dipakai |
| OpenRouter `google/gemma-4-31b-it:free` (cadangan) | ❌ HTTP 429 rate-limit upstream Google AI Studio | tidak dipakai, tidak di-retry (429 = stop) |

Jadi panel efektif = 3 suara dari 3 keluarga (Gemini, GPT-OSS, Qwen).
OpenRouter mati hari ini di kedua model yang ditugaskan — dicatat apa
adanya, bukan diganti model lain diam-diam.

## Kontribusi tiap AI (ringkas, bukan kutipan utuh)

### Gemini
- Q1: lead overstated karena asumsi DMA lanjut menulis lewat 0x400;
  hardware bisa saja membatasi/STALL. Understated: akumulasi tanpa
  konsumen itu cacat arsitektural. "Wrong": unbrick tak harus dari
  preloader, PL vendor menyerang DA1.
- Q2: (1) DA1 rekonfigurasi MPU untuk matikan DAA/SLA DA2 — plausibilitas
  tinggi menurutnya; (2) oracle SLA di `tran_meta_auth`; (3) short
  test-point KCOLO/TP ke GND paksa BROM.
- Q3: putus di gerbang Secure Boot: TX overwrite = read primitive,
  EP0 overwrite = write primitive, tapi DA tetap diverifikasi;
  harus timpa function pointer/return address atau boolean
  "SLA_passed" di BSS. Global tak dikenal bisa crash-kan stack USB
  sebelum TX tercapai.
- Q4: uji donor 3 paket bulk OUT pra-handshake lalu GET_DESCRIPTOR;
  descriptor korup/disconnect = overflow nyata; paket diabaikan lewat
  1024 B / offset wrap di 0x400 = tinggalkan lead.

### GPT-OSS 120B
- Q1: "belum terbukti" overstated — write primitive + TX read-back
  menurutnya sudah jalur unbrick kredibel, mengklaim primitif serupa
  TXWIN MT6779/MT6985 terbukti read-only unbrick. Understated: sisi
  EP0 + jendela 2,5 dtk cukup bahkan di stack USB Windows/Linux.
  Incomplete: gerbang SLA/DA signature sesudah overflow tak disebut.
- Q2: (1) abuse control-request SET_CONFIGURATION/GET_DESCRIPTOR
  pra-handshake; (2) global tak dikenal 0x2762c4–0x276324 mungkin
  flag/pointer verifikasi; (3) DMA wrap-around; (4) flag `sla_verify`
  di BSS yang sama; (5) paksa TTY consumer jalan dini.
- Q3: mata rantai terlemah = gerbang SLA; juga reachability
  pra-konfigurasi, cap paket IN 512 B membatasi leak, verifikasi DA2
  dari ROM BROM.
- Q4: terpotong, tidak ada.

### Qwen3.8-27B
- Q1: "lead nomor satu" overstated (layout beda model TXWIN generik,
  global tak dikenal bisa rusak duluan, tak ada stack/return);
  alternatif EMSG/PL-DA1 kurang ditimbang; risiko donor permanen
  diabaikan vonis.
- Q2: (1) korupsi descriptor DMA/controller; (2) patch CVE hanya clamp
  satu jalur, RX tak cek `sla_verify`; (3) BootROM USB Mass Storage /
  mode CDC/MTP lain.
- Q3: putus paling mungkin di perilaku DMA (hardware stop di 0x400),
  lalu utilitas primitif (TX=read saja; EP0 write 512 B tak cukup;
  DA2 mungkin read-only), lalu flag SLA.
- Q4: 5 paket pra-handshake pola 0xAA lalu control read; READY/
  descriptor normal = hardware clamp, tinggalkan; garbage pola/hang
  = lead hidup. Kriteria tinggalkan: 2 paket pertama tanpa deviasi
  apa pun.

## Tabel klaim panel + verifikasi investigator

| # | Klaim (sumber) | Vonis | Bukti |
|---|---|---|---|
| 1 | DMA/controller mungkin berhenti/STALL di batas 0x400 walau kode tak clamp (ketiganya) | **Tidak bisa dicek offline — sah sebagai gerbang** | `audit-txwin.md`: tujuan DMA ditulis ke register 0x11200208, count 0x1120020c, trigger 0x11200204 per paket; "apakah DMA berhenti di batas tertentu tidak terdokumentasi lokal". `txwin-layout-ram.md` §5(a) sama. Ini memang lubang nomor satu. |
| 2 | Global tak dikenal 0x2762c4–0x276324 bisa crash-kan USB sebelum TX tercapai / mungkin flag verifikasi (ketiganya) | **Sebagian terverifikasi, peran tidak bisa dicek dari laporan ada** | Layout: global itu di +0x830.. jalur overflow ke TX (+0x964), jadi pasti tertimpa sebelum pointer TX — fakta aritmetika. Perannya belum diidentifikasi di laporan mana pun (grep hanya `txwin-layout-ram.md`). Bisa diselesaikan offline dari binary — antrean baru yang sah. |
| 3 | TX pointer overwrite = read primitive keluar USB; EP0 pointer = write destination transfer berikutnya (ketiganya) | **Terverifikasi** | `txwin-layout-ram.md` §3: TX 0x2443d0 salin dari `[tx+0x10]` ke FIFO, panjang `[tx+0x18]`; EP0 copy manual 0x2442ee tujuan `[urb+0x10]+[urb+0x18]`. |
| 4 | Sesudah primitif masih ada gerbang verifikasi DA + SLA DA2 (ketiganya) | **Terverifikasi, tapi mekanismenya dikoreksi panel** | Verifikasi DA di preloader itu software: 0x23c854 sig_len persis 0x100 → SHA-256/RSA/PSS (`brutal-preloader-takterpetakan.md` §4.2), bukan "hardware crypto engine" (Gemini) dan bukan "dari ROM BROM" (GPT-OSS). SLA bukan boolean preloader: `sla_verify` ada di DA2 (0x10A4C), registry tulis DA2 hanya terdaftar sesudahnya (`fuzz-da2-praauth.md` §1). Jadi "flip flag SLA_passed di BSS preloader" (Gemini/GPT-OSS/Qwen) **salah arsitektur** — yang harus dikalahkan rantai TXWIN adalah verifikasi DA preloader (Secure Boot State versi penulis repo) supaya DA arbitrer jalan, dan DA arbitrer itu sendiri yang melewati SLA DA2. |
| 5 | Primitif serupa TXWIN MT6779/MT6985 terbukti read-only unbrick + reflash via DA2 (GPT-OSS) | **Salah / tidak ditemukan** | Pencarian web 29 Des 2026: repo kasnria001 hanya deskripsi mekanisme + zip bocoran mt6899, tanpa PoC MT6779/MT6985; tak ada log unbrick read-only. Klaim karangan panel. |
| 6 | "Belum terbukti" overstated, primitif sudah kredibel unbrick (GPT-OSS) | **Gugur sebagai serangan** | Primitif terbukti sebatas layout; DMA, timing, rantai ke DA arbitrer belum uji perangkat. Kredibel ≠ terbukti; vonis asli memang membedakan itu. |
| 7 | Bulk OUT pra-konfigurasi diterima stack host umum (GPT-OSS) vs mungkin ditolak (Qwen/Gemini ragu) | **Tidak bisa dicek offline** | Descriptor CDC ACM, EP1 bulk; SET_CONFIGURATION 0x2448e0 mengonfigurasi 4 endpoint, nilai host diabaikan (`audit-usb-endpoint-preloader.md` §2, `brutal-preloader` §4.3). Apakah endpoint bulk menerima data sebelum SET_CONFIGURATION dan apakah host OS mau mengirimnya = perilaku perangkat/host, hanya uji donor yang menjawab. Repo TXWIN sendiri mensyaratkan HS 512 B dan menyebut clear tak jalan sebelum SET_CONFIGURATION untuk paket 64 B — jadi urutan enumerasi memang variabel nyata, bukan detail. |
| 8 | Abuse SET_CONFIGURATION untuk keluar jendela pra-handshake dini (GPT-OSS Q2#1) | **Sebagian gugur** | Handler control hanya state enumerasi USB; daftar BL lengkap tanpa callback boot/storage/usbdl (`audit-usb-endpoint` §3); nilai konfigurasi diabaikan. Yang tersisa sah: SET_CONFIGURATION mengaktifkan endpoint — itu prasyarat enumerasi normal, bukan permukaan baru. Tak ada bukti ia mengakhiri loop handshake. |
| 9 | DA1 bisa rekonfigurasi MPU matikan DAA/SLA (Gemini Q2#1, "tinggi") | **Tidak bisa dicek, plausibilitas diturunkan** | Tak ada bukti MPU/MMU preloader/DA1 MT6833 di laporan lokal; DA1 vendor bertanda tangan dan mekanisme PL vendor memang menyerang DA1 di RAM (`brutal-gabungan` sudut 3) — itu sudah di ledger, bukan temuan baru. Label "tinggi" tak berdasar dari fakta yang diberi. |
| 10 | Oracle SLA / leak kunci via `tran_meta_auth` printf (Gemini Q2#2) | **Gugur** | OOB read hanya ke UART + buffer log berbatas, bukan USB; kunci yang terbaca konstanta rodata sama semua unit, sudah ada di image (`brutal-preloader` §4.1). Bukan oracle, bukan leak material per-unit. |
| 11 | Short KCOLO/TP paksa BROM 0x0003 (Gemini Q2#3) | **Di luar batas + gugur untuk kasus ini** | Jalur hardware sudah ditolak untuk unit ini; kalaupun parkir BROM, permanent-disable 0xc975e033 membuat cmd BROM mati (`brutal-gabungan` sudut 4). |
| 12 | Korupsi descriptor DMA di .bss yang sama (Qwen Q2#1) | **Gugur sebagian** | DMA diprogram per transfer lewat register MMIO 0x11200204/08/0c dengan tujuan+count dari kode (`audit-txwin.md` §2); tak ada descriptor ring .bss di jalur ini yang terpetakan. Yang tertimpa tetap struct EP0/TX + global tak dikenal, bukan descriptor. |
| 13 | RX copy mungkin tak cek `sla_verify` / patch CVE clamp satu jalur (Qwen Q2#2) | **Salah premis** | RX preloader memang pra-auth secara desain; `sla_verify` itu DA2, bukan gerbang RX. Patch ALPS11059162 belum publik, isi tak bisa dicek. |
| 14 | BootROM USB Mass Storage / mode lain MT6833 (Qwen Q2#3) | **Gugur untuk preloader; tak terbukti untuk BROM** | Descriptor preloader murni CDC ACM (class 0x02, 2 interface, EP1 bulk + EP3 interrupt), vendor request stall (`audit-usb-endpoint` §1–2). Tak ada mode mass-storage di permukaan yang terpetakan. |
| 15 | EP0 write 512 B tak cukup ganti DA/signature; DA2 mungkin read-only (Qwen Q3) | **Lemah / sebagian salah** | Batas 512 B itu per paket, bukan total primitif; dan target rantai penulis repo bukan menimpa DA2 melainkan Secure Boot State preloader sebelum DA dikirim. Writability region DA tak relevan ke rantai itu. Tetap sah: lokasi Secure Boot State di build ini belum terpetakan. |
| 16 | Cap IN 512 B membatasi leak TX jadi parsial (GPT-OSS Q3) | **Tidak bisa dicek, nilai rendah** | Panjang TX dari `[tx+0x18]-[ep+0x14]` ter-clamp nilai itu sendiri (`txwin-layout` §3); perilaku multi-paket IN belum diuji. Leak parsial pun cukup untuk bukti primitif. |
| 17 | Risiko donor brick permanen / DFU lock HRID (Qwen Q1) | **Sebagian karangan** | Tulis overflow hanya RAM sesi preloader, bukan storage (`txwin-layout` §5: hang pulih power-cycle). "Permanent DFU lock" tak ada di fakta/laporan. Risiko realistis donor = hang sesi. |
| 18 | Dump HRID/EMSG material via TX read (Gemini Q3) | **Tidak terbukti** | HRID/EMSG hidup di tahap DA2; tak ada bukti material itu ada di RAM preloader pra-handshake. |
| 19 | CVE-2026-68669 = jalur ini (Gemini, "strongly suggests") | **Kandidat, belum terbukti** | Sama seperti vonis lokal: kandidat terkuat, sumber resmi tak mengonfirmasi (`audit-txwin.md` §3). Panel tak menambah bukti. |
| 20 | Uji donor: paket pra-handshake pola penanda → GET_DESCRIPTOR/READY korup atau hang = hidup; normal = hardware clamp, tinggalkan (Gemini+Qwen, konvergen) | **Sah, selaras rancangan lokal** | `txwin-layout-ram.md` §5 sudah merancang uji yang sama mulai ambang terkecil +0x400..+0x430. Panel menambah kriteria tinggalkan eksplisit dan observasi descriptor sebagai pembaca murah. Catatan investigator: mulai dari ambang EP0 (2 paket, +0x424) lebih murah/aman daripada langsung 5 paket ke TX (Qwen), dan satu variabel per run. |

## Klaim panel yang gugur (ringkas)

1. GPT-OSS: TXWIN MT6779/MT6985 terbukti unbrick read-only — karangan,
   tak ada di repo/sumber publik yang dicek.
2. Ketiganya: flag/boolean `sla_verify` di BSS preloader yang bisa
   di-flip — salah arsitektur; SLA di DA2, gerbang preloader adalah
   verifikasi DA software SHA/RSA/PSS.
3. Gemini: verifikasi DA oleh "HACC/CAAM" hardware (CAAM itu NXP);
   GPT-OSS: verifikasi dari ROM BROM. Keduanya salah; software di
   preloader 0x23c854.
4. Gemini: oracle SLA `tran_meta_auth`; KCOLO paksa BROM.
5. Qwen: descriptor DMA .bss, mass-storage BootROM, DFU lock permanen,
   RX harusnya cek sla_verify.
6. GPT-OSS: EP0 overwrite memberi read primitive (arah terbalik —
   EP0 = write destination, TX = read source).

## Yang panel tambahkan dan selamat verifikasi

1. **Konvergensi 3/3**: titik putus rantai paling mungkin urutannya
   (a) perilaku DMA/controller lewat 0x400, (b) global tak dikenal
   0x2762c4–0x276324 tertimpa sebelum TX, (c) gerbang verifikasi DA/
   Secure Boot State sesudah primitif. Tak satu pun panel menemukan
   permukaan baru yang selamat sebagai lead tandingan; Q2 mereka semua
   gugur atau sudah di ledger (PL-DA1). Ini memperkuat, bukan
   melemahkan, "TXWIN lead nomor satu, belum terbukti".
2. **Antrean offline baru yang murah**: identifikasi peran global
   0x2762c4/0x2762c8/0x2762e4/0x276324 dari binary sebelum uji donor —
   menentukan apakah jalur ke TX (+0x964) melewati state USB kritis
   atau global jinak. Juga petakan lokasi Secure Boot State build ini
   bila bisa dari binary.
3. **Kriteria tinggalkan eksplisit** untuk uji donor: ambang EP0
   tercapai tanpa deviasi perilaku USB apa pun (descriptor/READY
   normal, tak ada hang) → hardware clamp, lead ditinggalkan.
   Sebaliknya descriptor korup/hang di ambang EP0 saja sudah bukti
   overflow nyata tanpa perlu mencapai TX.
4. **Variabel enumerasi** ditegaskan panel: urutan SET_CONFIGURATION
   vs jendela pra-handshake adalah variabel uji donor yang harus
   dicatat, bukan diasumsikan.

## Vonis investigator sesudah panel

Vonis tidak berubah: unbrick gratis belum terbukti, TXWIN lead nomor
satu. Panel tidak membawa bukti baru yang menggesernya; nilai panel
ada di konvergensi titik-putus + kriteria tinggalkan + antrean offline
global tak dikenal. OpenRouter mati hari ini (404 + 429) sehingga
suara Nemotron/Gemma tidak ada — jangan dianggap panel 5 suara.
