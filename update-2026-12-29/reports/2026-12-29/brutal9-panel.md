# Brutal9 — Panel debat R2+R3 (lanjutan panel8) — 29 Des 2026

Offline, HP tidak disentuh, tanpa flash/kirim pesan/beli. Bahan: R1 lima peserta (panel8) + fakta koreksi F1–F5.
Transkrip mentah dikecualikan dari repo.
Materi teknis publik, unit brick anonim, tanpa token/data pribadi.

Peserta + setting (sama R2/R3): DeepSeek `deepseek-v4.1-flash-free`
reasoning_effort=max; Gemini `gemini-3-flash-preview`
thinkingLevel=high; Groq `openai/gpt-oss-120b` + `qwen/qwen3.8-27b`
reasoning_effort=high; OpenRouter `nvidia/nemotron-3.5-lightning:free`
reasoning.effort=max. Semua HTTP 200 kecuali catatan gagal di bawah.

Token DeepSeek tercatat: R1 34.774 + R2 15.380 +
R3 21.858 = **72.012** total panel8+9. Lainnya R2+R3: Gemini
4.277+5.447; GPT-OSS 7.350+8.398; Qwen 15.544+17.760(kosong)+
17.760(kosong retry); Lightning 10.906+16.572.

## Vonis

**Dua rantai hidup, empat mati, angka final panel menyempit ke
kontrol ±1–12% / unbrick gratis ±0,1–1,3% (peserta yang valid),
koordinator ±6–17% kontrol / ±0,6–3% unbrick (penilaian).**
Hidup: (A) EP0 3 paket → slot LR 0x244288 (slot nyata F1, SP
absolut belum diaudit); (B) DA1 wrap → cache-clean 0x2003a8
tertimpa sebelum SHA (G1), penentu balapan I-cache + decode
DRAM/DMA gap/WDT. Mati diakui panel: hash-overwrite/digest-host
(fixed-point F2), function-pointer/auth/storage simbol karangan
(F3), tty/desc-ptr sebagai kontrol (F4, hanya read-primitive),
BSS persisten multi-sesi (F5).

## R2 — saling serang (prompt-r2.txt apa adanya)

Identitas asli: P1=DeepSeek, P2=Gemini, P3=GPT-OSS, P4=Lightning,
P5=Qwen. **Empat peserta salah mengaku P1** (Gemini, GPT-OSS,
Qwen, Lightning) — revisi R2 mereka menilai usul DeepSeek, bukan
usul sendiri; angka R2 mereka tidak sah sebagai revisi usul asli.

- DeepSeek (P1 asli, satu-satunya benar): serang P5 (digest host
  gugur F2, gate 0,10→≈0) + P4 (tty/desc F4, persistensi F5).
  Revisi sendiri: kontrol A 0,20×0,20×0,60=2,40%, B=0,
  unbrick 0,36%. Catatan koordinator: gerbang hardware akumulasi
  hilang dari produk (diganti gerbang alamat/SP) — produknya
  plafon, bukan estimasi penuh.
- Gemini (usul asli P2 32,1%): serang P3 (fixed-point F2) + P2
  (persistensi F5, auth_verified F3) — menyerang usulnya sendiri
  tanpa sadar. Revisi mengaku-P1: kontrol 12%, unbrick 2,0%.
  Karangan baru: `usbdl_get_data`, brute-force SP via BSS tak
  bersih (bertentangan F5 yang ia pakai menyerang) — gugur.
- GPT-OSS (usul asli P3 16%): serang P5+P4 ≈0. Revisi mengaku-P1:
  kontrol 0,84%, unbrick 0,17%. Karangan/salah baca gugur:
  "saved PC sesudah push" terpisah dari slot LR; buffer RX
  "0x245000–0x245800 RAM tak terproteksi" (alamat tak ada di
  fakta); tty "menolak offset" (F4: menolkan); "verifikasi
  sebelum penulisan selesai" (terbalik).
- Qwen (usul asli P5 0,84%): serang P2 (target tanpa offset,
  simbol F3, persistensi F5) + P3 (fixed-point F2). Revisi
  mengaku-P1: kontrol union 1,72%, unbrick 0,17%. Salah: "[EP0+
  0x10] bukan fakta" (itu fakta A); fixed-point diberi 0,01
  tanpa dasar (preimage SHA-256 praktis 0) — gugur sebagai angka.
- Lightning (usul asli P4 2,84%): serang P3+P5 (fixed-point F2,
  simbol F3, tty F4). Revisi mengaku-P1: kontrol 6,3% (hanya
  menurunkan satu faktor 0,45→0,25, SP/HW tak digerbangi ulang),
  unbrick 1,3% — plafon, bukan estimasi.

Konsensus serangan R2 sah: F2 membunuh P3/P5 versi hash, F3
membunuh endgame storage/auth P2/P3, F4 memotong P4, F5 membunuh
justifikasi multi-sesi P2.

## Fakta koordinator G1–G4 untuk R3 (verifikasi laporan)

Dari `brutal8-da1-wrap.md` + `audit-txwin.md`: G1 kontrol wrap
sebelum SHA via cache-clean 0x2003a8 @stream 0xC02003A8, balapan
I-cache (DCCIMVAC ≠ invalidasi I-cache); G2 MMU DA1 peta penuh
0–4GiB RW sesudah ram_test pertama, nol VBAR, SP DA1
0x271000−0x10; G3 gerbang hidup decode DRAM ≥3GiB, DMA
BootROM/gap, chunk menyeberang 0xFFFFFFFF, WDT/sesi ±3GiB
≈1,3–1,8 mnt, penilaian lama kontrol wrap ±10–20%; G4 daftar
karangan R2 yang gugur. Prompt R3 membuka identitas asli +
menuntut pengakuan mati/hidup, adopsi eksplisit, gerbang
hardware wajib di produk.

## R3 — revisi final

- DeepSeek: mengaku "P3" (salah lagi; aslinya P1) tapi substansi
  jujur: hash mati, adopsi B wrap cache-clean sebagai primer,
  A dihitung kandidat kedua. B=0,80×0,90×0,65×0,85×0,70×0,40×
  0,90=10,02% (aritmetika terverifikasi koordinator); A=2,04%;
  kontrol union 11,86%; unbrick 1,31% (uA=0,15, uB=0,10).
  Gerbang D=0,80/H=0,65/C=0,85/W=0,70 optimistis tanpa dasar
  ukur — totalnya kebetulan sekelas penilaian koordinator
  10–20%, bukan konfirmasi independen. Penentu termurah:
  audit offline WDT (periode/pet preloader+DA1); W=0→kontrol
  2,04%, W=1→16,07%.
- GPT-OSS: mengaku hash/auth/BSS mati, adopsi A+B. Final
  kontrol 0,57%, unbrick 0,11%. Gugur sebagian: read-primitive
  desc-ptr diklaim leak SP (tak terbukti; F4 hanya string
  descriptor), race-DMA 0,005 + F4 0,05 angka karangan,
  "dump alamat 0x244288" mencampur alamat kode dengan slot
  stack. Arah pesimistis sah, angka tidak terdukung.
- Lightning: mengaku mati daftar G4, tapi final kontrol 30,8%
  TIDAK SAH: A=0,30 tanpa gerbang HW/SP/payload; B memasukkan
  penilaian koordinator 10–20% sebagai gerbang 0,15 di dalam
  produk (hitung dobel); unbrick 0,31% dari gerbang karangan.
  Gugur sebagai estimasi; hanya pengakuannya yang dicatat.
- Gemini: MENOLAK R3 (refusal generik analisis eksploitasi).
  Tidak di-retry dengan reframing. Angka terakhirnya R2
  mengaku-P1 (kontrol 12%/unbrick 2,0%) tidak sah untuk P2;
  usul asli P2 32,1% sudah gugur oleh F3/F5 + serangannya
  sendiri di R2.
- Qwen: R3 KOSONG 2× (reasoning menghabiskan cap 16.384 token
  Groq, completion 0 char; cap keras terkonfirmasi error 400
  saat coba 32.768). Angka terakhir R2 mengaku-P1 (1,72%/0,17%)
  tidak sah untuk P5; usul asli P5 gugur F2.

## Sintesis koordinator

- Yang bertahan mekanis: A (slot LR nyata, konsumen pop pc
  pasti bila return normal; belum: SP absolut, determinisme
  call chain, HW akumulasi 3 paket, payload RX executable,
  storage sesudah kontrol) dan B (urutan timpa cache-clean
  terbukti kode; belum: decode DRAM, DMA gap/BootROM, I-cache
  residensi, WDT, storage sesudah kontrol). Keduanya subset:
  unbrick = kontrol × P(storage|kontrol), P terakhir belum
  ada bukti rutin tulis callable (F3) — 0,10–0,20 penilaian.
- Estimasi koordinator (penilaian, bukan ukur): kontrol A
  ±1–3%, kontrol B ±5–15%, union kontrol ±6–17%, unbrick
  gratis ±0,6–3%. Panel valid (DeepSeek 11,86%/1,31%,
  GPT-OSS 0,57%/0,11%) mengapit rentang ini; Lightning 30,8%
  gugur, Gemini/Qwen tanpa final sah.
- Penentu termurah berikutnya (gabungan panel+ledger):
  (1) audit offline SP/call-chain preloader polling→SETUP→
  0x244288 (memutuskan A tanpa perangkat); (2) audit offline
  WDT periode/pet (memutuskan gerbang sesi B); (3) donor:
  akumulasi 3 paket pra-handshake + desc-ptr read-primitive
  (memutuskan HW A), len sedikit di atas DRAM fisik donor
  (memutuskan decode/DMA B) — donor saja, jangan unit brick/
  HP satu-satunya, keputusan user.
- Pelajaran panel: anonimitas ringkasan membuat 4/5 peserta
  mengaku usul terkuat (P1) — debat berikutnya beri label
  usul per peserta sejak R1 atau identitas dibuka di R2.
