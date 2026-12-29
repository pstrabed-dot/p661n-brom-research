# Brutal7 Tim Agent — OpenHands investigator + MiniMax penyerang (29 Des 2026)

Offline murni, read-only. HP tidak disentuh, tidak flash, tidak uji
perangkat, tidak payload/PoC siap pakai. Unit brick anonim, materi
teknis publik/binary acuan saja ke model. Sisir 99%: tabel permukaan
diperbarui §4, belum-tercover/pengecualian eksplisit §5, audit
kelengkapan vs ledger §6. Penemuan besar di baris vonis bawah.

**PENEMUAN BESAR (terverifikasi kode, belum uji perangkat): konsumen
EP0 memberi tulis-what-where 8 byte isi SETUP host ke alamat pilihan
host [EP0+0x10] pada tiap SETUP pra-handshake (0x24468a→0x24468c→
0x244288 jalur EP0), sesudah 3 paket HS menimpa pointer EP0
(+0x424). Ini lebih langsung dari framing lama "EP0 plausibel/
descriptor copy": tidak butuh TX (5 paket), tidak butuh
SET_CONFIGURATION, tidak bergantung offset tertimpa (offset direset
0x24468a). Rantai ke kontrol aliran/storage/verifikasi boot tetap
BELUM terbukti; bukan SLA bypass.**

## 1. Setting tim (persis resep, key tidak dicatat)

- OpenHands Agent Canvas 1.60.0 (start lokal, detail jalur lokal diredaksi dari repo publik).
  Profil LLM `9router-deepseek` (model
  `openai/hms/deepseek-v4.1-flash-free` via router lokal),
  API key lokal tidak dicatat/diredaksi. Reasoning tersimpan profil: `high` +
  extended_thinking_budget 200000; switch effort API menolak
  ("model does not support configurable reasoning effort") untuk
  max/xhigh/high — thinking max yang tersedia = setelan profil itu.
  Jalan ±13.19–13.45 WIB, diinterupsi ±16 mnt untuk memaksa tulis
  laporan; token tercatat server ±3,83 jt prompt (sebagian cache) /
  150 rb completion / 114 rb reasoning pada cek terakhir.
  Laporan mentah agent tidak masuk repo (transkrip mentah dikecualikan).
  (12.440 B, 83 baris) — **berakhir §4.3**, tabel permukaan/audit/
  vonis akhir tidak tertulis (runtime restart ±13.46 WIB memutus
  server OpenHands+9Router; port 8000 terverifikasi mati sesudahnya
  = server sudah mati, hemat RAM terpenuhi, tidak dinyalakan lagi).
- MiniMax Code CLI 0.9.3, provider
  `9router`, model `custom_provider:9router/hms/deepseek-v4.1-flash-free`
  (format `9router/hms/…` ditolak daftar model sesi),
  key provider lokal diambil programatik (nilai tidak dicatat/dicetak).
  `--effort max/xhigh/high` ditolak: custom provider tidak mendukung
  pemilihan reasoning effort — jalan tanpa flag effort (thinking
  default model via 9Router), batas ini dicatat apa adanya.
  9Router dinyalakan ulang sesudah restart runtime
  (router lokal, detail diredaksi) dan dibiarkan
  jalan seperti semula. MiniMax jalan ±13.47–14.05 WIB, timeout
  25 mnt, max-steps 120, permission full (workspace agent-team).
  Laporan mentah agent tidak masuk repo.
  (20.854 B, 103 baris).
- Verifikator: Muse, disassembly Capstone 5.0.7
  Python lokal sendiri ke binary yang sama:
  preloader `preloader_b_143_8ysh.img` sha256 44a9722d…717d9
  VA=file+0x1FFF10; `MT6833_2.bin` sha256 fd05df0a…3d02
  (DA1 file 0x39DC len 0x51A18 VA 0x200000+off; DA2 file 0x553F4
  VA 0x40000000+off). Hash kedua agent cocok hitungan Muse.

## 2. Kontribusi OpenHands (investigator)

1. Peta GOT/URB terkonfirmasi ulang sendiri: RX 0x2759ec data
   0x275a08, EP0 0x275e1c, TX 0x27635c; EP0 ptr +0x424, TX ptr
   +0x964 dari data RX.
2. **Koreksi hitungan paket ledger**: EP0 header/pointer dicapai
   **3** paket HS 0x200 (2 paket=0x400 berhenti 0x275e08, belum
   EP0 header +0x414), TX pointer **5** paket (4=0x800 hanya
   0x276208 di data EP0). Ledger lama "EP0 cukup 2 paket"
   (txwin-layout-ram §2) **gugur**.
3. Konsumen EP0 0x2445c8→0x24458c tanpa cek usb_configured;
   memcpy descriptor ke [EP0+0x10]+[EP0+0x18], batas
   [EP0+0x14]-offset. Framing ini **sebagian salah** (lihat §3.1).
4. TX 0x2443d0 baca [tx+0x10] ke FIFO, clamp [tx+0x18]-[ep+0x14]
   (melewatkan clamp maxpkt, dikoreksi MiniMax/Muse).
5. tty 0x245494 hanya sesudah usb_configured, menolkan offset RX
   0x245514–18. Xref holder/EP array/ring (hitungan situs sebagian
   tidak dihitung ulang MiniMax; Muse tidak mengandalkan hitungan
   persisnya).
6. DA1 recv 0x237440: chunk min(sisa,0xFC00) 0x237462–70, pointer
   naik, tanpa clamp len/hash di loop, gerbang status=1
   0x237454–5a, polling tanpa timeout terlihat, DMA error tanpa
   branch abort. Basis 0x40000000 **gagal diverifikasi** OpenHands
   (sebenarnya terbukti, §3.3). blx 0x2003a8 belum teridentifikasi
   (teridentifikasi MiniMax/Muse: cache maintenance).
7. Gagal kelengkapan: tidak ada tabel permukaan, audit vs ledger,
   vonis keyakinan akhir di laporannya.

## 3. Kontribusi MiniMax (penyerang + investigator kedua) +
##    verifikasi Muse (karangan digugurkan eksplisit)

### 3.1 Serangan yang BENAR (terverifikasi Muse ke binary)
- **Offset [EP0+0x18] tertimpa TIDAK dipakai di jalur SETUP**:
  0x24468a menolkan offset sebelum bl 0x244288; sesudah copy
  offset=8. Klaim OpenHands "pointer+kapasitas+offset tertimpa
  menjadi kandidat tulis" **gugur untuk offset**; yang dipakai
  host = [EP0+0x10] tujuan + [EP0+0x14] kapasitas (syarat >0xFE
  di GET_DESCRIPTOR 0x244732–36, cap tidak direset).
- **Tulis 8B SETUP**: 0x244288 jalur EP0 (0x2442ee–0x244332)
  menyalin byte SETUP FIFO host ke [EP0+0x10]+0 sebelum parsing;
  lalu memcpy 8B dari [EP0+0x10] ke setup copy EP0+8
  (0x244690–98). Muse verifikasi urutan ini persis. Berulang
  tiap SETUP, isi 8 byte dikendalikan host, alamat dari field
  tertimpa paket ke-3. Keyakinan kode tinggi (±90%); syarat HW:
  paket bulk OUT pra-handshake benar-benar terakumulasi (belum uji).
- **0x24458c terbatas**: len=min(wLength, bLength sumber,
  cap-offset), praktik ≤18B device/9-5-4B config/bLength string;
  bukan tulis panjang bebas. Framing OpenHands tanpa batas ini
  **dikoreksi**.
- **TX clamp persis** min(maxpkt IN [ep+0x10],
  [tx+0x18]-[ep+0x14] sent) 0x2443f4–0x244404; sumber
  [tx+0x10]+sent 0x244428–2a. Tanpa cek usb_configured di handler
  IN 0x244ac4–0x244b34; syarat IN token pra-SET_CONFIGURATION =
  gerbang HW/host belum terputuskan.
- **Paket 5 menimpa sebelum TX**: EP array 0x276254 (+0x84c),
  usb_configured 0x2762c4 (+0x8bc), desc ptr 0x2762c8 (+0x8c0),
  ring TX 0x2762cc (+0x8c4), baru TX +0x954/+0x964 — satu burst
  0x200 yang sama, konsumen hanya jalan antar-paket (polling),
  jadi keadaan sesudah paket 5 yang menentukan. EP array
  tertimpa = URB IN/maxpkt/sent bisa dialihkan tanpa TX ptr.
  desc ptr tertimpa = sumber string GET_DESCRIPTOR
  (0x24486a–78: entry=[nilai 0x2762c8 + idx*4], len=byte pertama)
  diarahkan host = read primitive kedua via EP0. usb_configured
  nonzero tertimpa membuka gerbang tty tanpa SET_CONFIGURATION
  nyata (tetap butuh ring/EP konsisten); nol = konsumen RX mati,
  akumulasi lanjut.
- **blx 0x2003a8 = D-cache clean+invalidate by MVA** ARM:
  Muse verifikasi `mcr p15,0,r0,c7,c14,#1` loop 64B + DSB
  0x2003a8–0x2003d0. Bukan memcpy/transfer. Konsisten DMA recv +
  cache maintenance per chunk.
- Kelengkapan OpenHands gagal (§2.7) — benar.

### 3.2 Tambahan Muse yang terlewat kedua agent
- **EP0 OUT data stage host-data**: request class CDC
  (bmRequestType&0x60=0x20, 0x24496c; bRequest 0x20
  SET_LINE_CODING → state [sl]=1 0x244982) lalu data OUT
  0x244a82 bl 0x244288 menyalin paket EP0 OUT (≤0x40, cmp
  0x244aa2) ke [EP0+0x10]+offset (offset=8 sesudah SETUP).
  Jadi selain 8B SETUP ada tulis host-data sampai ±64B di
  ptr+8 per transfer class OUT, pra-config. MiniMax salah label
  0x244a82 sebagai "EP0 IN data stage" — **gugur**, itu OUT.
  Syarat persis wLength/state sesudahnya belum baris-per-baris
  penuh (pengecualian §5), arah+dest+count terbukti kode.
- **SET_CONFIGURATION tidak mereset offset URB**: 0x2453ec
  usb_configured=1, loop EP array bl 0x244c48 konfigurasi HW,
  nol reset [rx+0x18]/EP0/TX. Urutan sah secara kode:
  SET_CONFIGURATION dulu (endpoint bulk aktif HW) → overflow
  bulk OUT (tty belum mengonsumsi, hanya usbdl read pasca-
  handshake yang memanggil tty) → IN TX read. Ini menjawab
  sebagian syarat IN pra-config: tidak perlu pra-config, cukup
  pra-handshake sesudah config. Perilaku HW tetap belum uji.
- GET_LINE_CODING (class 0x21): memcpy 7B ke [EP0+0x10],
  [EP0+0x18]=7, state=2 (0x24498e–0x2449a0) — tulis kecil lain
  ke alamat host, isi tetap internal.

### 3.3 Yang GUGUR dari MiniMax (dan OpenHands)
- **"Basis boot_to 0x40000000 tidak terbukti" — GUGUR.**
  Handler cmd_boot_to 0x20233c (ledger fuzz-da1 major 0x10008):
  header 0x10 recv via vtable [r6] (0x202362–6c), len=[sp+0x18]
  header+8, `mov.w r0,#0x40000000` 0x202370, recv(0x40000000,len)
  blx [r6] 0x202378–7a, tanpa clamp len. Sesudah recv: SHA
  0x237fa4 (0x2023ac–b6), banding hash, mismatch → memset nol
  0x40000000 len (0x20240a–16), cocok → lompat 0x40000000
  (0x20248e–9c). Basis+len-host terbukti kode; kedua agent
  berhenti di wrapper/vtable dan tidak sampai handler.
  Konsekuensi wrap tetap: len≥0xC0000000 membungkus pointer
  recv 0x237440; SHA/jump hanya jalan bila recv selesai utuh —
  bila wrap menimpa kode DA1/recv loop, tahap itu sendiri yang
  jadi balapan. Vonis tidak naik dari bersyarat lemah.
- Hitungan xref holder persis OpenHands: tidak terverifikasi
  penuh, tidak dipakai vonis. Label "PENEMUAN BESAR" OpenHands
  untuk 0x24458c: diturunkan jadi terbatas; penemuan besar
  sebenarnya 8B SETUP + class OUT (§3.1/3.2).
- MiniMax "SET_CONFIGURATION mati pra-auth (tak ada jalur)":
  **gugur sebagian** — SET_CONFIGURATION adalah request standar
  EP0 pra-handshake yang sah (0x2448e0→0x2453ec), justru urutan
  yang membuka bulk IN/OUT HW. Yang mati adalah konsumen tty
  sebelum configured/handshake, bukan SET_CONFIGURATION-nya.

## 4. Tabel permukaan diperbarui (sisir 99% sudut ini)

| Permukaan | Status | Bukti kunci |
|---|---|---|
| RX bulk DMA tanpa clamp | HIDUP kode, tinggi | 0x2442ac–e4, dest [rx+0x10]+[rx+0x18], count HW, tanpa cek cap 0x400/configured |
| EP0 ptr+cap tertimpa (3 pkt HS) | HIDUP kode | +0x424/+0x428; 2 pkt belum sampai, 3 pkt 0x600 |
| Tulis 8B SETUP ke [EP0+0x10] | HIDUP kode, ±90% | 0x24468a reset off, 0x24468c→0x2442ee copy FIFO, parse dari copy EP0+8 |
| Tulis class OUT ≤64B ke ptr+8 | HIDUP kode, syarat state belum penuh | 0x24496c/0x244982 state1, 0x244a82→0x244288, cmp 0x40 |
| Descriptor/string copy 0x24458c | HIDUP terbatas | cap>0xFE, len min(wLength,bLength,cap-off), ≤18B/len string |
| EP0 offset tertimpa | MATI di jalur SETUP | direset 0x24468a; jalur lain belum tuntas §5 |
| EP array/configured/desc ptr/ring TX (pkt5) | HIDUP kode | +0x84c/+0x8bc/+0x8c0/+0x8c4 sebelum TX +0x954 |
| TX read [tx+0x10]+sent | HIDUP kode, eksekusi HW bersyarat | clamp min(maxpkt,sisa) 0x2443f4–404; urutan config→overflow→IN sah kode, SET_CONFIG tanpa reset offset 0x2453ec |
| desc ptr string read | HIDUP kode (pkt5) | 0x24486a–78, len byte pertama sumber host |
| tty konsumen RX | Gerbang configured+usbdl read | 0x245494, nolkan offset 0x245514–18; configured bisa ditimpa pkt5 |
| Rantai kontrol aliran/storage/boot verify | BELUM TERBUKTI, rendah 10–20% | tak ada target function-pointer/stack teridentifikasi di layout .bss ini; klaim TXWIN penulis belum terbukti P661N |
| Endgame = SLA bypass? | BUKAN nilai ulang | primitif memori pre-auth ≠ bukti lewati SLA/DAA |
| DA1 boot_to wrap | HIDUP BERSYARAT LEMAH 5–15% | basis 0x40000000+len host 0x202370–7a, chunk 0xFC00 0x237462–70, cache clean 0x2003a8, tanpa clamp/timeout/error-abort di loop; gerbang decode DRAM/DMA gap/balapan/SHA sesudah recv |
| DA1 init_dram memset wrap | MATI bersyarat peta (warisan) | brutal7-sisa-binary §2b, tidak dibuka ulang |
| Jalur mati ledger lain | MATI, tidak didaur | BOOT_MISC0/USBDL, force-BROM, DA2-FIFO flag=1, OAEP, endpoint, depth≥4 sisa binary |

## 5. Belum-tercover / pengecualian eksplisit

- HW USB: akumulasi 3/5 paket OUT HS pra-handshake tanpa
  NAK/halt/STALL, DMA lanjut melewati 0x400 persis kode, IN bulk
  sesudah SET_CONFIGURATION pra-handshake, FS 64B vs HS 512B.
  Hanya donor yang memutuskan; rancangan uji ambang terkecil
  ledger lama tetap berlaku, tidak dieksekusi di sini.
- EP0 class OUT: syarat wLength/state/reset offset antar-transfer
  belum baris-per-baris; EP0 IN data stage 0x24445c/0x244a6e
  pemakaian offset belum tuntas.
- Target kontrol aliran: function-pointer global di luar peta
  EP0..TX+tetangga (0x276778 ring RX, 0x276790 device, string,
  flag 0x276840, config2 0x276844; paket 6+) belum diaudit
  sebagai target tulis 8B/64B — ini celah nyata berikutnya,
  bukan klaim mati.
- DA1: sumber nilai gerbang status 0x235fbc, isi 0x235e60
  (timeout internal?), MMU/TTBR/fault handler, decode DRAM
  ≥3GiB vs fault gap 0x120000–0x200000, DMA bus-error, sesi
  ±3GiB, balapan timpa kode recv/SHA. Donor-only.
- Build unit brick bisa beda dari acuan; data/log Phoenix unit
  brick nol di tugas ini. Pasca-SLA DA2/LK tidak diaudit ulang.
- OpenHands laporan tak lengkap (§2.7); MiniMax effort max tidak
  bisa dipasang di custom provider; OpenHands effort switch
  ditolak model. Token OpenHands besar karena konteks berulang —
  tugas berikutnya batasi iterasi/konteks sejak awal.

## 6. Audit kelengkapan vs ledger

- KONFIRMASI: cacat RX tanpa clamp; layout RX→EP0→TX; tty
  gerbang configured; TX read; EP array/configured/desc/ring
  tertimpa paket 5; boot_to chunk/wrap bentuk; depth≥4 mati
  tidak dibuka ulang tanpa bukti baru.
- BANTAH/KOREKSI: EP0 "2 paket" → 3; offset EP0 tertimpa dipakai
  → direset; descriptor copy panjang bebas → terbatas;
  SET_CONFIGURATION mati → sah pra-handshake tanpa reset offset;
  basis boot_to tak terbukti (kedua agent) → terbukti 0x202370.
- BARU: tulis 8B SETUP what-where; class OUT ≤64B ptr+8;
  cap gate >0xFE; blx 0x2003a8 cache maintenance; urutan
  config→overflow→IN.
- TAK TERPUTUSKAN: semua gerbang HW §5, rantai endgame,
  probabilitas unbrick gratis keseluruhan tidak digeser angka
  panel lama hanya dari offline ini — yang naik adalah kualitas
  primitif terbukti kode, bukan bukti unbrick.

## 7. Vonis

TXWIN di P661N bukan sekadar overflow crash: sesudah 3 paket HS,
EP0 memberi tulis berulang isi host (8B SETUP, ±64B class OUT) ke
alamat pilihan host pra-handshake, dan sesudah 5 paket ada read
TX/desc-ptr + forge EP/configured/ring. Keyakinan kode tinggi,
eksekusi HW belum uji. boot_to wrap tetap kandidat kedua lemah
bersyarat HW. Langkah berikut tetap keputusan user: bukti
Phoenix dulu, uji TXWIN hanya donor ambang terkecil, jangan unit
brick/HP satu-satunya.
