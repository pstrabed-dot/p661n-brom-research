# Brutal22 sudut D — Second opinion independen OpenHands + MiniMax Code: TXWIN/seccfg

Offline murni, read-only, audit saja. Tanpa payload/PoC/urutan exploit.
HP tidak disentuh. Anonim. Binary acuan `preloader_b_143_8ysh.img`
sha256 `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`,
VA = file + `0x1FFF10`, Thumb-2.

Metode: fakta mentah brutal20/21 (rantai TXWIN, seccfg `0x2769D0`,
flag DA byte `0x272158`, D4/lock_state, policy img-auth, D7/D5, SLA
DA2, gerbang HW) diberikan sama ke dua agent lokal independen
(OpenHands Agent Canvas profil `9router-deepseek`, MiniMax Code
`mcode exec` provider 9router, model sama
`hms/deepseek-v4.1-flash-free`), diminta menyerang rantai + sudut
terlewat + verifikasi binary sendiri. Prompt bersama + laporan mentah
+ log usage di `brutal22-raw/` (`prompt-bersama.md`,
`brutal22-openhands-raw.md` 96 baris, `brutal22-mcode-raw.md` 62
baris). Semua klaim kunci mereka diverifikasi ulang sesi ini ke
binary (Capstone sweep 125.525 insn `0x201100..0x24F800`, graf BL,
disassembly titik kunci; skrip `brutal22-raw/verify22*.py`). Klaim
karangan/salah di bawah digugurkan eksplisit.

**Vonis: kedua second opinion mengonfirmasi rantai kode brutal20/21
utuh — DMA RX tanpa clamp, penulis tunggal seccfg, flag byte tanpa
clear, nol reset antara jendela EP0 dan konsumen D7/part_load, nol
barrier cache di jalur RX/EP0 — dan tidak menemukan target/konsumen
baru yang hidup. Dua koreksi arah berlawanan sama-sama gugur
sebagian: OpenHands benar flag `0x272158` tidak terjangkau
forward-overflow (di bawah buffer RX), tetapi melewatkan tahap-2
tulis EP0 ter-redirect yang memang jadi dasar klaim brutal21;
MiniMax benar nilai SETUP/descriptor terikat format, tetapi
melewatkan nilai bulk bebas + redirect yang sama. Sudut yang
benar-benar terlewat dua-duanya: korupsi perantara (EP0/TX/picachu
di jalur menuju seccfg `+0xFC8`) harus selamat dari konsumen IRQ
antar-paket — belum dinilai siapa pun, tetap gerbang HW/timing.
Peluang relatif: TETAP. Gerbang penentu tidak berubah: akumulasi
bulk pra-handshake di perangkat.**

## 1. Yang dikonfirmasi dua-duanya + verifikasi sesi ini

- RX `0x244288` tanpa clamp: tujuan `[urb+0x10]+[urb+0x18]`
  (`0x2442ac/0x2442b2/0x2442ba`), offset += count HW
  (`0x2442de–0x2442e4`), cap `[urb+0x14]` tidak pernah dibaca,
  nol cek `usb_configured`. Init URB buffer inline `+0x1c`, cap
  `0x400` (`0x24503e–0x24504e`). GOT terverifikasi sesi ini:
  `0x269BEC→0x2759EC` RX, `0x269BF0→0x275E1C` EP0,
  `0x269BF4→0x27635C` TX, `0x269C38→0x2769D0` seccfg,
  `0x269C3C→0x2769D4`, `0x269B84→0x2745A4`, `0x2698A4→0x272158`.
- EP0: offset dinolkan `0x24468A`, SETUP 8B disalin ke
  `[EP0+0x10]` (`0x24468C→0x244288` rute EP0 `0x2442EE`,
  dest `[r1+0x10]+[r1+0x18]` di `0x2442F6` dst), parse
  `bmRequestType&0x60==0` (`0x2446A2`), GET_DESCRIPTOR syarat
  cap `>0xFE` (`0x244734`), helper `0x24458C`
  len=min(cap−off, wLength, src_len) ke `[EP0+0x10]+off`,
  `[EP0+0x10]/[+0x14]` tidak direset.
- Seccfg: penulis sah tunggal `str` `0x2497D8`
  (`0x23CD38()+0x3C`), rantai pemanggil tunggal sampai
  `sec_init`←main `0x22AF74` (graf BL sesi ini:
  `0x23C704`←`0x22AF74`, `0x245060`←`0x227F40`,
  `0x208930`←`0x2280C6`). Getter `0x249620/0x249678` semantik
  `0x11→1`, `0x22→`efuse, `0→0`, lain assert terminal;
  pemanggil `+0` hanya `0x208C48` + init `0x23C6CC`
  (graf BL sesi ini), `+4` hanya `0x24970A`. Nol penulis
  kedua/reset ditemukan dua agent + sweep sesi ini.
- Flag DA byte: tulis `strb` `0x208CE4` hanya di jalur
  `fp==0` (`0x208CB4→0x208CDC`, disassembly sesi ini), baca
  `ldrb` `0x208D02` banding `==1`, nol clear. D7 gerbang
  `0x208C48`, D5 jump tanpa re-verify. SLA tidak disentuh
  (mcode: asumsi dari luar binary ini; OpenHands: tidak
  diuji ulang — keduanya tidak membantah ledger brutal11/14/21).
- Cache/coherency: nol instruksi cache-maintenance/DSB/ISB di
  `0x244288` maupun handler EP0 `0x2445C8` (dua agent;
  konsisten disassembly sesi ini). Keterlihatan korupsi =
  asumsi HW, bukan penghalang kode terbukti. Panggilan
  `0x2011xx` sebelum jump D5 (mcode) identitasnya belum
  diverifikasi — dicatat belum terbukti, bukan klaim.

## 2. Serangan mereka yang bertahan

1. **Flag bukan target forward-overflow (OpenHands, BENAR).**
   Aritmetika terverifikasi sesi ini: buffer RX `0x275A08`,
   flag `0x272158` = `−0x38B0`, lockflag `0x2745A4` = `−0x1464`;
   offset RX hanya bertambah. Seccfg `0x2769D0` = `+0xFC8`
   forward. Jadi narasi "flag ditulis overflow langsung"
   memang mati — tetapi itu bukan klaim brutal21: flag di
   brutal21 adalah target tahap-2 lewat `[EP0+0x10]`
   ter-redirect (di `+0x424`, tertimpa bulk lebih dulu) lalu
   tulis SETUP 8B ke alamat itu, atau konsekuensi kode
   getter `+0==0` → `0x208CE4`. OpenHands tidak menilai
   tahap-2 ini (bagian B-nya mengasumsikan `[EP0+0x10]` tetap
   buffer sah) — koreksinya menyempitkan redaksi, tidak
   membunuh target.
2. **Tiga caller `0x244288` (OpenHands, BENAR).** Graf BL sesi
   ini: `0x24468C` (SETUP), `0x244A9E`, `0x244B72` (IRQ).
   Dua caller IRQ itu jalur masuk DMA yang belum dinilai
   terpisah di brutal20/21 — dicatat sebagai permukaan
   belum dinilai, bukan rantai baru terbukti.
3. **Kendala format SETUP/descriptor (dua-duanya, BENAR
   sebagian).** Nilai descriptor tetap dari tabel, len
   ter-clamp, cap `>0xFE`, `bmRequestType&0x60==0`,
   bRequest ≤10. Salinan descriptor sendiri tidak menembus
   cap dan tidak mencapai seccfg. Yang terlewat: nilai bulk
   OUT bebas (OpenHands mengakui ini jalur nilai bebas;
   mcode tidak) dan redirect `[EP0+0x10]`. Jadi "peluang
   turun karena nilai terkunci kode" (mcode) gugur sebagai
   vonis — penulis logika `0x2497D8/0x208CE4` bukan
   satu-satunya penulis yang relevan bila primitif tulis
   tahap-1/tahap-2 tercapai; itu justru inti rantai TXWIN.

## 3. Karangan/salah — digugurkan

- OpenHands: "pointer seccfg = 0 → getter return 0 → flag=1".
  **Gugur.** Getter deref ganda: `0x249626 ldr r3,[r3]`,
  `0x24962A ldr r2,[r3]` (disassembly sesi ini) — pointer
  nol = load dari alamat 0 (fault/perilaku HW), bukan
  return 0. Yang mematikan verify adalah field terbaca 0,
  bukan pointer 0 (persis brutal21).
- OpenHands: vtable picachu `0x2768A4` (`+0xE9C`) dan struct
  `0x2762C8` (`+0x8C0`) sebagai sudut lebih awal/kuat.
  **Bukan baru, belum hidup.** `0x2762C8` = desc-ptr brutal7
  (read primitive), picachu mati setter-timpa-balik
  brutal20 — OpenHands sendiri mengaku tidak memverifikasi
  setter-nya. Tanpa bukti konsumen hidup, tidak menaikkan
  apa pun.
- mcode: rute `0x2442EE` "count>3 menulis berulang isi [r7]
  tanpa batas". **Salah baca.** `0x2442EE` rute EP0 FIFO
  (dest `[r1+0x10]+[r1+0x18]`, `0x2442F6` dst, disassembly
  sesi ini), bukan rute bulk.
- mcode: hit xref literal GOT seccfg 15 / lockst 13 /
  lockflag 9 tapak. **Tidak terkonfirmasi** — metode literal
  scan-nya menghasilkan false positive yang dia sendiri
  akui di kandidat flag; OpenHands (add-pc+GOT) dapat 5 ref
  slot seccfg, 2 situs flag, konsisten brutal21. Angka
  mcode tidak dipakai.
- mcode: "EP0 tidak dapat menulis pointer seccfg/flag karena
  ditulis kode logika" + peluang turun 88%/45%. **Gugur**
  (§2.3). OpenHands keyakinan 85% kode / 55% eksekusi /
  30% narasi dua-target: angka HW-nya tanpa dasar ukur,
  tidak diadopsi; yang diadopsi hanya fakta kodenya.
- Dua-duanya tidak memverifikasi penuh: tabel policy/lock_state
  baris-per-baris (OpenHands sebagian), fase main (diterima
  dari laporan lalu), SLA, identitas `0x2011xx`, konsumen
  caller IRQ `0x244A9E/0x244B72`. Pengecualian dicatat,
  bukan dianggap konfirmasi.

## 4. Sudut terlewat yang tersisa (hasil serangan + verifikasi)

- **Korupsi perantara antar-paket.** Menuju seccfg `+0xFC8`
  forward, bulk melewati EP0 URB (`+0x414`), EP array/desc-ptr
  (`+0x84C/+0x8C0`), TX (`+0x954`), picachu (`+0xE9C`) lebih
  dulu; handler IRQ/poll di antara paket membaca sebagian
  field itu. Apakah nilai perantara yang dibutuhkan target
  akhir tetap membuat handler selamat sampai paket terakhir
  belum dinilai brutal20/21 maupun dua agent ini. Ini
  kendala kode/timing nyata di atas gerbang HW akumulasi —
  kandidat audit berikutnya, bukan bukti rantai putus.
- Caller IRQ `0x244A9E/0x244B72` ke `0x244288`: syarat masuk
  dan URB mana yang dipakai belum dibedah.
- Selain itu: tidak ada target function-pointer/vtable hidup,
  penulis kedua, atau reset pembunuh yang ditemukan dua
  agent independen + sweep sesi ini.

## 5. Token DeepSeek (usage tercatat, 100M sekali pakai)

- OpenHands: prompt 3.077.308 + completion 167.536
  = **3.244.844** (cache_read 492.928 dilaporkan terpisah,
  tidak dijumlah dobel; reasoning 136.998 di dalam
  completion). Laporan tertulis; conversation di-interrupt
  sesudahnya, Canvas dimatikan (port 8000 tidak menjawab).
- MiniMax Code 4 run: 16.405 (berhenti di rencana) +
  1.560.585 (gagal upstream konteks 0,3 MB, laporan belum
  tertulis) + 14.121 (berhenti di rencana) + 867.617
  (sukses, laporan tertulis) = **2.458.728**.
- Total brutal22: **5.703.572**. Kumulatif tercatat:
  907.456 + 5.703.572 = **6.611.028** (+ tak tercatat
  panel19-R3/panel20-R2-kosong dari brutal21).
- Catatan hemat: loop agent mengulang konteks ~100K token
  per turn; dua run mcode terbuang di rencana dan satu run
  gagal konteks besar. Tugas agent berikutnya wajib batas
  langkah/output tool lebih ketat sejak awal.

## 6. Vonis + keyakinan

- Rantai kode TXWIN→seccfg/flag utuh, nol penulis kedua/reset,
  nol barrier cache: **tinggi (±90%)** — dua agent independen
  + verifikasi binary sesi ini.
- Flag forward-overflow mati, flag tahap-2/konsekuensi getter
  tetap: **tinggi** (aritmetika + disassembly).
- Target/konsumen baru hidup: **tidak ditemukan** (cakupan:
  sweep dua agent + sesi ini; caller IRQ dan korupsi
  perantara pengecualian terbuka).
- Peluang relatif vs brutal21: **TETAP**. Penentu tetap
  gerbang HW akumulasi bulk pra-handshake + bukti lapangan,
  ditambah pertanyaan korupsi perantara §4.
- Mitigasi vendor terkuat (gabungan, konsisten brutal21):
  clamp RX di `0x244288` terhadap cap, validasi identitas
  pointer seccfg sebelum getter, pisahkan flag DA/konteks
  recv dari arena buffer USB + re-verify hash di D5,
  reset ptr/cap/off EP0 tiap SETUP.
