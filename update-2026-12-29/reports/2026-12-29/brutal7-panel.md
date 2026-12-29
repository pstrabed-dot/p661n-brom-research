# Brutal7 Putaran C — panel debat semua AI saling serang, THINKING MAX (29 Des 2026)

Offline, HP tidak disentuh, tanpa payload/PoC. Unit brick anonim,
materi teknis publik. Bahan: brutal7-{txwin,sisa-binary,lateral,
web,platform}.md. Transkrip: panel7-raw/ (prompt-r1/r2/r3,
r{1,2,3}-*.txt, *.meta.json, run_panel7.py).
Penegasan user diterapkan: sisir 99%, tabel permukaan diperbarui,
belum-tercover = vonis/pengecualian eksplisit, audit kelengkapan
vs ledger sebelum klaim selesai (§6). **Tidak ada penemuan besar
baru dari panel; tidak ada yang perlu dilaporkan segera di luar
vonis ini.**

## 1. Kanal + setting thinking nyata per AI

- **DeepSeek** via router lokal `hms/deepseek-v4.1-flash-free`: percobaan `reasoning_effort=max`
  non-stream = 429 pause akun (upstream: tidak dihitung);
  `max` stream = HTTP 200 tapi konten kosong, reasoning 290.949
  char, usage kosong (token tak tercatat). Jawaban terpakai
  R1/R2/R3: `reasoning_effort=high`, stream, max_tokens 48000.
  Token tercatat (estimated): R1 22.034 (prompt 3.116 +
  completion 18.918), R2 27.066 (3.052+24.014), R3 15.240
  (2.731+12.509) = **64.340 token**. Di luar itu: 2 percobaan
  high gugur parser SSE lokal (IndexError, sudah diperbaiki,
  usage tak tertangkap) + percobaan max kosong di atas — token
  ketiganya tidak diketahui, tidak dikarang.
- **Gemini** `gemini-3-flash-preview`,
  `thinkingConfig.thinkingLevel=high` (level maksimum Gemini 3),
  maxOutputTokens 20000. Thoughts token: R1 1.470, R2 1.566
  (sempat 429 kuota, pulih), R3 2.816.
- **Groq GPT-OSS** `openai/gpt-oss-120b`, `reasoning_effort=high`,
  max_tokens 12000. Reasoning token R1 8.757/R2 2.993/R3 2.628.
- **Groq Qwen** `qwen/qwen3.8-27b`, `reasoning_effort=high`,
  `reasoning_format=hidden`, max_tokens 16384 (batas model).
  Reasoning token R1 6.449/R2 9.775/R3 11.607. R2 prompt
  dipadatkan sesudah 2× reasoning menghabiskan 16384 token tanpa
  konten + 429 OTPM; dicatat apa adanya.
- **OpenRouter** `nvidia/nemotron-3-ultra-550b-a55b:free` 404
  provider Nvidia (sama brutal5/6) → cadangan
  `nvidia/nemotron-3.5-lightning:free`, `reasoning.effort=max`
  diterima HTTP 200, max_tokens 16000. R2 terpotong di batas
  token (reasoning 14.383).

## 2. Putaran 1 — usul/verdict

- **DeepSeek**: DA1 wrap 7% kontrol (produk gerbang
  0,60×0,40×0,35×0,80=6,72%); TXWIN terkuat EP0 URB 3 paket,
  EP array butuh paket5; total unbrick 3,5%.
- **Gemini**: DA1 5–8%; TXWIN EP array primer arbitrary-write +
  descriptor TLV; total 10–15%; falsifikasi gap len 0x120001;
  0xd2 untuk watchdog/PLL.
- **GPT-OSS**: DA1 8±3% (gerbang 5/7/10/8%); TXWIN ring-TX
  overflow ke callback verify_boot/run_payload; total 15%;
  prefix strncmp command injection.
- **Qwen**: DA1 1–2% mati alamiah; TXWIN <1% (wLength
  >0x80000000, MT8xxx terpatch); total 2–4%.
- **OpenRouter**: DA1 6%; TXWIN usb_configured-dulu 2%; LK 3%;
  total 11% dijumlah mentah.

## 3. Putaran 2 — serang terlemah (+ fakta koreksi F1–F5)

Fakta investigator dilempar: F1 hash/memset cmd_boot_to,
F2 urutan offset + ring→string CDC + descriptor=pointer +
wLength 16-bit, F3 prefix/0xd2 whitelist, F4 LK dump saja +
union bukan jumlah, F5 gap butuh stream ~0xC0120000.
Hasil: DeepSeek menyerang 4 panel lain paling rapi, DA1 turun
ke 0,96% (gerbang iii 0,35→0,05), TXWIN 1,5%, total union 2,6%.
Gemini 0,8%, Qwen 2%, GPT-OSS 0,2% (glitch), OpenRouter 0,0%
terpotong. Serangan yang sah bulat: len 0x120001 salah basis,
EP-array-primer mengabaikan EP0 tertimpa duluan + paket5 belum
uji, callback sesudah ring karangan, wLength 32-bit mustahil,
jumlah-mentah 11–15% salah union, 0xd2 bukan register bebas,
prefix bukan injeksi.

## 4. Putaran 3 — revisi (+ koreksi G1–G4)

G1 hash tidak membuat DA1 0 (wrap menimpa verifier sebelum
hash; inti = balapan, bukan preimage); G2 aritmetika produk
6,72% bukan 0, tak ada cap len 0xC000, glitch di luar cakupan;
G3 EP0 URB tanpa handler pointer, TXWIN di preloader bukan DA1;
G4 angka 0 mutlak hanya bila mustahil terbukti.
- **DeepSeek final**: DA1 hidup bersyarat, kontrol 1%,
  unbrick 0,2%; TXWIN kontrol 0,6%, unbrick 0,1%; union
  unbrick **0,3%**.
- **Qwen final**: DA1 kontrol 0,8%, unbrick 0,25%; TXWIN
  kontrol 1,2%, unbrick 0,55%; union **0,8%**.
- **Gemini/GPT-OSS/OpenRouter final: gugur aritmetika/logika**
  (§5), angkanya tidak dipakai.

## 5. Verifikasi investigator (klaim panel vs laporan/binary)

| Klaim | Label | Bukti |
|---|---|---|
| Gemini R1 falsifikasi gap len 0x120001 | GUGUR | Basis 0x40000000; gap 0x120000 sesudah wrap butuh stream ~0xC0120000 (brutal7-sisa §2a) |
| Gemini EP array primer arbitrary-write | GUGUR sbg primer | +0x84c butuh paket5 0xA00 belum uji hardware; EP0 URB +0x414 tertimpa paket3 duluan (brutal7-txwin) |
| Gemini 0xd2 watchdog/PLL; R2 handler-pointer EP0, TXWIN saat DA1; R3 unbrick 6,72%>kontrol 1,5%, union 8,72% dijumlah | GUGUR | 0xd2 alias write16 whitelist WDT+BOOT_MISC0 (brutal7-lateral §1); EP0 field ep/device/setup/data/cap/len tanpa handler; TXWIN pre-handshake preloader; unbrick⊆kontrol, union≠jumlah |
| GPT-OSS callback verify_boot/run_payload sesudah ring; entri descriptor ditimpa; prefix injection | GUGUR | Sesudah ring +0x8c4 = string CDC +0x8dc; +0x8c0 pointer tabel; prefix min-length, F/FA→FACTFACT, M→METAMETA auth (lateral §5) |
| GPT-OSS R2 produk gerbang =0; cap len ≤0xC000; preimage 2^64; R3 menjumlah % antar-model | GUGUR | 0,60×0,40×0,35×0,80=0,0672; tak ada cap di laporan; inti DA1 balapan verifier, bukan preimage; % panel bukan jalur independen |
| Qwen R1 wLength>0x80000000, MT8xxx terpatch, DMA 256MB/s | GUGUR | wLength 16-bit; MT6833 bukan MT8xxx; angka DMA tanpa sumber |
| OpenRouter R1 total 11% jumlah; LK 3% unbrick; R2 hash rahasia; R3 konsumen=Qwen, hidup 35% | GUGUR | Union bukan jumlah; LK dump/set_active locked tak menulis; hash tertanam terbaca binary; R3 salah baca tugas |
| DeepSeek EP0 URB objek host → baca/tulis control | HIPOTESIS bertahan, belum terbukti | Konsumsi URB tertimpa belum dibedah; brutal7-txwin baru Tahap 1 peta, konsumen §2 belum ditulis di file |
| DA1 wrap 5–15% investigator awal | TURUN | F1 hash/memset + balapan verifier belum masuk angka awal; panel kredibel R3: kontrol ~0,8–1% |

Hipotesis tandingan + falsifikasi eksplisit yang bertahan:
- **DA1**: tandingan = CPU fault/reset saat kode recv tertimpa
  sebelum datum kontrol dikonsumsi, atau DMA gap/ROM
  bus-error. Falsifikasi donor termurah: diskriminator
  brutal7-sisa §2a (len sedikit di atas batas DRAM fisik donor,
  amati DMA error vs lanjut, tanpa payload) lalu gerbang gap;
  emulasi sparse DeepSeek R3 sebagai pra-cek offline.
- **TXWIN**: tandingan = paket4/5 tak pernah mendarat (clamp
  FIFO/flow) dan EP0 URB tak dikonsumsi ulang → DoS saja.
  Falsifikasi donor: uji paket4/5 + konsumsi EP0 URB sesudah
  3 paket, variabel full-speed (lateral §7) ikut dicatat.

## 6. Tabel permukaan diperbarui + audit kelengkapan vs ledger

| Permukaan | Status sesudah brutal7+panel | Sisa/pengecualian eksplisit |
|---|---|---|
| TXWIN peta global EP0..TX | TT peta (usb_configured +0x8bc, descriptor ptr 0x2762c8, ring TX +0x8c4, EP array +0x84c, TX URB +0x954) | Rantai endgame BELUM dihasilkan; brutal7-txwin hanya Tahap 1, konsumen EP0/TX + timing paket4/5 belum tuntas offline; hardware paket4/5 + FS/HS donor-only |
| DA1 cmd_boot_to wrap | Kandidat bersyarat lemah, kontrol ~0,8–1% (panel kredibel), turun dari 5–15% | Gerbang decode DRAM/DMA gap/balapan verifier belum terputuskan offline; donor-only, jangan unit brick |
| Primitif kedua lain (depth≥4 pre/DA1/DA2, memset wrap) | MATI terenumerasi (sisa-binary §3–§5) | DRAMC/PHY d8–12 + ops varian sampling, bukan baris-per-baris; fault handler/MMU DA1 belum dibedah |
| Dispatcher preloader 24 cmd, 0xd2 alias, prefix mode | TT mati sbg celah (lateral §1,§5) | Build unit brick bisa beda; offset TXWIN hanya sekuat asumsi build sama |
| GFH Samsung dipinjam, force-BROM, BOOT_MISC0/USBDL, Kamakiri2, MCUPM editan | MATI/bersyarat ledger lama, tak dibuka panel | GPT/state unit brick tak terbaca; bit8 efuse tak terukur pra-auth |
| DA2 pra-SLA, OAEP, endpoint, USB bawah DA1 | MATI ledger (audit penutup) | Pasca-SLA tidak diaudit (gerbang SLA) |
| LK/recovery, slot/misc/GPT | Bersyarat dump/set_active saja | State slot/misc/GPT/successful unit tak terukur; isi meta/recovery userspace tak diaudit |
| PMIC 0xc6/0xc7, rail UFS, tahan sesi | Preservasi/diagnosis; rail donor-only berisiko | Arus cas saat tahan sesi + timeout recv belum terpetakan |
| Web/platform/vendor/CVE/BootROM dump | Nol material baru (brutal7-web/platform) | Grup privat/berbayar/OTA tak terindeks tak terjangkau; pantau daftar brutal7-web |
| Phoenix/capture unit brick | Belum diketahui | Kill-criterion termurah tetap bukti sesi Phoenix; panel tidak menggantikannya |

Audit: panel menutup debat atas 2 kandidat hidup, TIDAK
menambah permukaan baru dan TIDAK menutup sisa di kolom kanan.
Klaim 99% hanya sah sebagai gabungan ledger brutal2–7 +
pengecualian tabel ini, bukan dari panel sendiri.

## 7. Vonis panel

**Tidak ada jalur baru. DA1 wrap + TXWIN sama-sama hidup
bersyarat lemah, bukan mati, bukan siap.** Angka kredibel
R3 (DeepSeek/Qwen): DA1 kontrol 0,8–1%, TXWIN kontrol
0,6–1,2%, union unbrick dua jalur 0,3–0,8%. Ditambah residual
ledger lama (LK bersyarat, rail donor) total unbrick gratis
**tetap ±1% (rentang penilaian 0,5–2%)**, tidak naik dari
konsensus lama; angka R1 10–15% ditarik/gugur. Urutan
lapangan tidak berubah: bukti Phoenix dulu → cek LK tercapai
→ donor TXWIN (paket4/5, EP0 URB, FS/HS) + diskriminator
DA1 wrap donor → rail hanya donor sacrificial. Jangan stream
3GiB ke unit brick.
