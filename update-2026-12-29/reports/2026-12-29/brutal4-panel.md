# Brutal4 sudut 7 — Panel semua AI + verifikasi (29 Des 2026)

Status: FINAL 29 Des 2026. Panel 4 AI × 2 putaran selesai,
klaim konkret diverifikasi ke binary/laporan.
Token DeepSeek tercatat: ping 671 + r1 8.211 (prompt 3.051,
completion 5.160) + r2 12.042 (prompt 2.031, completion 10.011)
= 20.924 token sesi ini. Jalur hms sempat 401 (key 9Router dari
config OpenCode), 503 upstream, pause 429 ±57 dtk; lolos dengan
reasoning_effort low + batas 700 kata. oc/deepseek 429 free limit.
Panel: DeepSeek V4.1 Flash (9Router hms), Gemini (konektor), Groq
(gpt-oss-120b default), OpenRouter (nemotron-3-ultra-550b-a55b:free
default, cadangan nemotron-3.5-lightning:free).
Bahan dikirim: fakta mentah brutal4 (LK terjangkau, PMIC rail UFS,
permukaan baru, web, global TXWIN parsial) + vonis brutal3 gabungan.
Unit brick dianonimkan, tanpa data pribadi/token.
Transkrip mentah: panel4-raw/.

## Putaran 1 — serangan awal

Status kirim: Groq gpt-oss-120b jalan (9.026 char); Gemini
gemini-3-flash-preview jalan sesudah 503 (5.207 char); OpenRouter
utama nemotron-3-ultra 404 → cadangan nemotron-3.5-lightning:free
jalan (8.374 char); DeepSeek 9Router awal 401 (butuh key 9Router dari
config OpenCode), kirim ulang berjalan.

### Groq (gpt-oss-120b) — banyak karangan berlabel [FAKTA PUBLIK]
- Serangan: FASTBOOT ditolak tanpa BOOT_MISC0/USBDL (klaim source
  preloader bocor XDA); logo gagal + vbmeta invalid = panic LK;
  0xc7 tidak diekspos preloader, whitelist PMIC 0x01–0x04 (klaim dump
  GitHub 2 Des); BROM tidak bergantung UFS; jendela efuse-write via
  charger/PMIC-watchdog (klaim BlackHat 2024 "MtkPowerExploit");
  TXWIN bisa USB-DMA overwrite ke storage (klaim MT6779).
- Cara baru: USB-PD 9V trigger WDTRSTB; JTAG via register PMIC
  `PMIC_JTAG_CTRL`; `BOOT_MISC1` force-fastboot via overflow;
  CHARGER_BOOT via VUSB + 0xA5.
- Peluang: LK 30%, rail 12%, TXWIN 22%, (d terpotong di output).
- Penilaian awal investigator: mayoritas bertentangan binary kita /
  sumber tak terverifikasi — verifikasi di bawah.

### Gemini (gemini-3-flash-preview)
- Serangan: LK terlalu optimistis (rantai SSPM/GZ wajib, GPT/seccfg
  rusak = hang) — sebagian menyerang hal yang sudah vonis kita;
  rail: PSEQ/UVLO global reset, register PMIC balik default OTP saat
  POR, eFuse SBC_EN aktif = BROM tolak tanpa SLA walau storage mati;
  TXWIN butuh leak alamat SRAM per build, repo beku mungkin karena
  canary/XN patch Des.
- Cara baru: test point fisik short UFS_CLK/DAT0 (hardware, di luar
  jalur software kasus ini); kerentanan DA1 custom cmd; "Kamakiri v3"
  hipotetis.
- Peluang: LK 15%, rail 5%, TXWIN 10%, unbrick gratis 2%.
- Klaim cek: urutan load SSPM/GZ fatal?, whitelist 0xc6/0xc7?,
  0xc975e033 di SEC_CONFIG/eFuse?, cek is_device_unlocked di parser
  FASTBOOT?

### OpenRouter (nemotron-3.5-lightning:free, cadangan)
- Serangan: timing handshake FASTBOOT dinilai sulit di hardware
  standar; logo gate mematikan mode 99 bila logo ada (salah tafsir:
  logo signed utuh lolos); 0xc7 dikira alamat register MT6359;
  perkalian gerbang rail + efuse tak diketahui; TXWIN race diragukan
  (ISR/split-transaction).
- Cara baru: DA1 tulis ulang header GFH (DA1 tidak bisa tulis
  storage — sirkular); zero-logo partition (butuh tulis = SLA);
  USB function reset paksa BROM.
- Peluang: LK 20%, rail 12%, TXWIN 8%, unbrick 1,5% (dihitung AND
  antar-jalur, metodologi salah: jalur alternatif = OR).
- Klaim cek: GFH tak terbaca → BROM aktif?; akses 0xc7; timing TXWIN;
  script FASTBOOT; leak SLA.

### DeepSeek (hms/deepseek-v4.1-flash-free) — terbersih, tanpa karangan
- Serangan: A terlalu optimistis untuk "salah-flash generik"
  (TINGGI hanya bila slot aktif utuh + logo aman); B perkalian
  gerbang sendiri 10–27% lalu masih dikali rail-benar/dua-rail-
  cukup/efuse/enumerasi → realistis 5–12%; C "nol primitif"
  terlalu mutlak (DA1 parser pra-SLA); TXWIN: 3 paket HS × 512 =
  0x600 < TX ptr +0x964, jadi TX ptr tak tercapai bila batas
  3 paket keras — hanya EP0 ptr +0x424.
- Cara baru: audit handler DA1 lupa-SLA; fault injection tegangan
  via 0xc7 saat verifikasi cert (donor, risiko brick); EP0 ptr
  sebagai info-leak pre-auth; set_active slot pasangan.
- Peluang r1: LK 35–40%, rail 5–10%, TXWIN 3–5%, unbrick 2%.

## Putaran 2 — debat silang

Klaim 1–7 (Groq/Gemini/OpenRouter) + klaim 8 (DeepSeek) dilempar
ke semua + fakta koreksi binary. Hasil per AI:

- **DeepSeek**: gugurkan 1,2,3,5,7; klaim 4 inti bertahan (efuse
  cmd-disable terpisah, GFH NULL hanya menghilangkan satu sumber
  disable; nama SBC_EN/"tanpa SLA" dugaan); klaim 6 gugur sebagai
  "paling valid" (TP P661N tak terbukti, risiko M-PHY, tak
  menembus efuse); klaim 8 sendiri gugur sebagai absolut (paket
  4/5 belum uji), EP0-leak bertahan lemah, DA1-lupa-SLA gugur
  sesudah fakta 22/22. Revisi: LK 45% (40–50), rail 3% (2–5),
  TXWIN 1%, unbrick 1% (0,5–2).
- **Gemini**: gugurkan 1,2,3,5,7; klaim 4 bertahan sebagian
  (lalu menarik "PMIC balik default"); klaim 6 test point
  bertahan. Tapi BERBALIK optimistis liar sesudah fakta koreksi:
  LK 65%, rail 40%, TXWIN 5%, unbrick 35% + usul "stack pivot ke
  0x2ac58" dan salah baca logo (korup = return 0). Angka r2
  Gemini tidak dipakai: goyah, bertentangan gerbang G2/G3 yang
  ia sendiri akui di r1.
- **Groq**: menarik semua klaim sendiri (1,2,3 gugur) tapi dengan
  alasan sebagian salah (mengira overflow TXWIN tidak ada;
  mengira GFH NULL = BROM menolak, kebalik dari pola dump).
  Test point bertahan. Revisi: LK 3%, rail 1%, TXWIN <1%,
  unbrick 0,4%.
- **OpenRouter**: gugurkan semua 1–7 termasuk test point (salah:
  mekanisme TP publik sah, hanya di luar jalur software kasus
  ini) dan klaim sendiri. Revisi: LK 18%, rail 7%, TXWIN 3%,
  unbrick 1%.

Konsensus silang r2 (di luar Gemini yang goyah): klaim Groq
1–3 mati, klaim Gemini 5 mati, logo/timing OpenRouter mati,
inti klaim 4 (efuse terpisah) hidup, test point hidup sebagai
mekanisme hardware bukan software.

## Verifikasi klaim panel (investigator, ke binary/laporan)

Dicek sesi ini langsung di binary: string `BOOT_MISC`,
`PMIC_JTAG`, `JTAG_CTRL`, `CHARGER_BOOT` = nol hasil di
preloader + LK; `FASTBOOT` PL file 0x54feb, `OBTSAF` 0x54ff6;
`usb2jtag` hanya LK; `VUFS12` PL 0x575e4/0x5925d;
`0xc975e033` (LE) PL file 0x10e8 + 0x49604; `load_sspm`,
`is_device_unlocked` nol string. Aritmetika: 3×512=0x600,
EP0 +0x424 < 0x600, TX +0x964 > 0x600.

| Klaim | Label | Bukti |
|---|---|---|
| Groq FASTBOOT butuh BOOT_MISC0; whitelist PMIC 0x01–0x04 | GUGUR | parser 0x2ac58 tanpa cek (brutal4-lk); dispatcher 0xc7 mask 0xffff tanpa whitelist (brutal4-pmic) |
| Groq vbmeta invalid = panic LK pra-fastboot | GUGUR | vbmeta tak disentuh platform_init/fastboot_init (brutal4-lk) |
| Groq MtkPowerExploit/BlackHat 2024/PD 9V/PMIC_JTAG_CTRL/BOOT_MISC1/CHARGER_BOOT | GUGUR | string nol di PL+LK; sumber tak terverifikasi; 0xc7 = field MT6359, bukan efuse SoC |
| Groq TXWIN USB-DMA tulis langsung UFS 22% | GUGUR | DMA USB ke RAM, tulis UFS butuh stack controller; MT6779 tak transferable (DeepSeek+Gemini sepakat) |
| Gemini SBC_EN = BROM tolak tanpa SLA walau storage mati | SEBAGIAN | yang bertahan: efuse cmd-disable terpisah bisa mengunci walau GFH NULL (sudah di ledger brutal4-pmic G3); nama SBC_EN + "tanpa SLA" salah campur — SLA itu gerbang DA2, bukan koneksi BROM |
| Gemini register PMIC balik default OTP saat POR | BERTAHAN sbg risiko G2 | konsisten brutal4-pmic: PWRHOLD/PSEQ ulang menghidupkan rail; bukan fakta baru |
| Gemini TXWIN butuh leak per build, canary/XN patch Des | GUGUR | build 20250106, layout statis binary sama |
| Gemini/Groq test point short UFS_CLK/DAT0 | BERTAHAN mekanisme, di luar jalur | header tak terbaca = GFH NULL (pola 4 dump); hardware ditolak untuk kasus unit ini, TP P661N spesifik tak terpetakan |
| OpenRouter timing FASTBOOT sangat sulit; logo ada = mode 99 mati; 0xc7 alamat register | GUGUR | jendela 2,5 dtk/8 dtk longgar untuk script host; logo signed utuh lolos, hilang aman; 0xc7 = cmd dispatcher |
| OpenRouter perkalian gerbang + efuse 0,5 | BERTAHAN sbg metode | sejalan koreksi DeepSeek: 10–25% brutal4-pmic di tepi atas |
| DeepSeek 3 paket = 0x600 < TX ptr +0x964 | BERTAHAN sbg lubang terbuka | aritmetika benar; paket 4/5 bergantung FIFO/DMA + timing, belum uji (ledger: penentu hardware) — bukan gugur vonis, tapi TX-redirect belum terbukti terjangkau |
| DeepSeek DA1 handler lupa SLA | GUGUR | registry DA1 22/22 terenumerasi, heap mati bypass (brutal3) |
| DeepSeek fault injection 0xc7 saat cert verify | BERTAHAN sbg dugaan donor | mekanisme glitch tegangan masuk akal umum, nol bukti MT6833, risiko brick; bukan jalur bersih |
| DeepSeek EP0 ptr info-leak | BERTAHAN lemah | EP0 +0x424 dalam jangkauan 0x600; leak belum dibuktikan, lanjutan TXWIN |
| Gemini r2 rail 40% / unbrick 35% / stack pivot | GUGUR | goyah kena koreksi; bertentangan G2/G3 r1-nya sendiri; salah baca logo |

## Vonis panel

Tidak ada cara baru yang bertahan sebagai jalur software gratis.
Panel memperkuat vonis brutal3/4, dengan dua koreksi arah:
(1) angka rail 10–25% brutal4-pmic dinilai panel tepi atas —
DeepSeek r2 3%, OpenRouter 7%, Groq 1% (Gemini 40% dibuang,
goyah); (2) TXWIN TX-redirect punya lubang jangkauan konkret:
3 paket terbukti kode hanya 0x600, TX ptr +0x964 butuh paket
4/5 yang bergantung hardware — EP0 ptr +0x424 yang pasti dalam
jangkauan. Peluang unbrick gratis panel (tanpa Gemini r2):
DeepSeek 1%, OpenRouter 1%, Groq 0,4% — konsensus ±1%,
sejalan brutal3 sub-1%–2%. LK fastboot tercapai: 3–45%
(tergantung asumsi isi partisi unit; bukan unbrick, hanya
dump/set_active). Urutan lapangan tidak berubah: capture
Phoenix dulu, cek LK tercapai, donor TXWIN (uji akumulasi
paket 4/5 + EP0), rail hanya donor sacrificial.
