# Brutal21 B — Dispatcher preloader 24 cmd tuntas + USB gadget descriptor handler sisa

Offline murni, read-only, audit saja. Tanpa PoC/urutan exploit siap pakai,
HP tidak disentuh. Bahan `preloader_b_143_8ysh.img` 4.194.304 B,
sha256 `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(diverifikasi ulang sesi ini), VA = file + `0x1FFF10`, Thumb-2.
Basis ledger: `fuzz-preloader-protokol.md`, `audit-usb-endpoint-preloader.md`,
`brutal-preloader-takterpetakan.md`, brutal10 (dispatcher 24 cmd),
brutal20-txwin-endgame (fase/konsumen), ledger aio-hardbrick.
Sesi ini: disassembly ulang sendiri dispatcher `0x208930–0x208FF4` +
helper `0x208718–0x20892A`, handler EP0 `0x2445C8–0x244B82`, descriptor
walk, usb_init `0x245060`, poll/tty `0x24542C–0x2456E0`, handshake
`0x227EE4`, validator `0x23CC14–0x23CDA`.

## Vonis

1. **Satu primitif BARU di luar ledger, pra-auth, tanpa TXWIN:**
   `GET_DESCRIPTOR` tipe string **tidak mengecek indeks string sama
   sekali** (§4.1). Indeks host 0–255 dipakai langsung sebagai
   `r1 = tabel[idx]`, `len = [r1]`, lalu copy ter-clamp
   `min(wLength, len, sisa cap EP0)` dari `r1` ke buffer EP0 dan
   dikirim IN. Tabel sah hanya 6 entri (idx 0–5); idx ≥6 membaca kata
   .data/GOT sesudah tabel sebagai pointer sumber. Ini **OOB read /
   crash** kelas descriptor — laporan endpoint lama yang mengklaim
   "index dicek terhadap jumlah string di 0x244874" **salah**: di
   `0x244874` tidak ada cmp, itu `ldr r1,[r2,r3,lsl#2]`. Brutal7 hanya
   mencatat jalur ini sebagai target sesudah pointer tabel ditimpa
   TXWIN; indeks tak-terceknya sendiri belum pernah dicatat.
   Dampak: baca memori terbatas (≤255 B per request, dibatasi byte
   pertama sumber + wLength) dari alamat yang ditentukan isi .data
   sesudah tabel, atau fault/hang untuk entri tak-valid. **Bukan**
   tulis, bukan auth/SLA/storage, tidak membuka DA. Nilai utamanya:
   koreksi ledger + permukaan info-leak/DoS pra-handshake yang sah
   secara protokol standar.
2. Dispatcher 24 cmd terkonfirmasi lengkap (23 cmp + `0xFC` via
   `blo`); tidak ada cmd tersembunyi. State antar-cmd hanya **satu**:
   flag DA-verified `0x272158` (D7 sukses → D5). Sisanya terminal
   (0x80/0x95/D5/D7-gagal assert), info, whitelist memori sempit,
   PMIC tanpa whitelist. Beberapa framing ledger lama dikoreksi (§2).
3. Descriptor/config handler sisa: tidak ada primitif tulis baru
   selain yang sudah di ledger (EP0 class-OUT/TXWIN). Temuan sisa
   bersifat state/DoS: SET_CONFIGURATION nilai 0 tetap
   mengonfigurasi + alokasi FIFO HW maju tiap pengulangan tanpa
   reset, wLength/direction class diabaikan, descriptor >64 B
   terpotong satu chunk EP0 (inferensi), GET_STATUS recipient aneh.

## 1. Gerbang masuk + state machine sesi

- Handshake `0x227EE4`: usb_init → poll EP0/bulk `0x24542C` sampai
  configured (timeout enumerasi 8000 ms) → jendela 2500 ms baca
  maks 8 B dari ring tty. Byte pertama `0xA0` → dispatcher
  `0x208930` (timeout arg 300 ms); selain itu akumulasi 8 B →
  parser mode tool. Dispatcher hanya keluar normal lewat sync-gagal
  (return −1); sesudah itu handshake loop lagi selama jendela belum
  habis — **dispatcher bisa dimasuki ulang dalam jendela yang sama**,
  dan flag DA-verified tidak direset di antara masuk-ulang itu.
- Byte yang sudah terlanjur dibaca handshake (s/d 8 B) tidak
  diteruskan ke dispatcher: sync harus dikirim ulang byte-per-byte
  sesudah `0xA0` pertama; pipeline sync dalam satu paket akan desync.
- Sync `a0 0a 50 05` (`0x208962–0x2089C0`): tiap byte dibalas
  komplemennya; byte `0xA0` di tengah me-reset progres ke 1
  (overlap-resync); mismatch lain progres 0, balasan byte+1.
  **Timeout 300 ms hanya dicek antar-byte** — recv tty `0x245588`
  memblokir poll tanpa timeout, jadi host yang berhenti di tengah
  sync/argumen menggantung sesi selamanya (bukan overflow).
- Loop cmd `0x2089FC`: baca 1 B, echo kecuali `0xFE`, dispatch
  rantai cmp `0x208A26–0x208B4A`, **tanpa timeout, tanpa framing/
  panjang**. Cmd tak dikenal diabaikan tanpa mengonsumsi argumen —
  byte argumen berikutnya ditafsir sebagai cmd (desync adalah
  state machine-nya). Tidak ada cmd exit/resync/keluar.
- Helper BE: send16 `0x208718`, send32 `0x208740`, recv16
  `0x208774`, recv32 `0x2087A4`, semua lewat konteks global
  `0x27215C` yang diset sekali di entry dispatcher (`0x2089F2`).
  Recv gagal (callback return ≠0) tidak menulis tujuan; semua
  pemanggil menginisialisasi tujuan 0, jadi gagal-baca = nilai 0.
  Echo argumen terjadi **sebelum** validasi di hampir semua cmd.

## 2. Tabel 24 cmd — host-taint, len, framing persis

Kolom framing = sesudah echo byte cmd (kecuali FE tanpa echo).
Koreksi atas brutal10/fuzz-protokol ditandai †.

| Cmd | Arg host (taint) | Len/batas | Balasan + efek state |
|---|---|---|---|
| `80` | — | — | send16 0, delay 100, loop kick WDT + cek power `0x208D86`; **terminal**, tidak kembali |
| `95` | — | tetap 0x234 B | proinfo baca→tulis `"dram"`+4 di +8/+0xC→tulis balik→reset `0x2459CC`; satu-satunya tulis storage, isi tetap; terminal |
| `A1`/`D2` | addr32,count32, lalu count×BE16 | addr genap, count≠0, count×2 tak-overflow, validator tulis | echo addr+count, send16 0 awal, **echo tiap kata** (r0=1), send16 status akhir † |
| `D3` | sama | sama | echo addr+count, send16 0 awal, **tanpa echo kata** (r0=0), send16 status akhir † |
| `A2` | addr32,count32 | addr bit31=0, count≠0, overflow dicek, validator baca | echo addr+count, **tanpa status awal/akhir** (r0=1), count×BE16 data † |
| `D0` | sama | sama | echo, send16 0 awal, data, send16 status akhir (r0=0) † |
| `C4` | 2×BE32 | tetap | echo keduanya, send16 0; tanpa efek |
| `C5`/`DB` | — | — | send16 0 (nop) |
| `C6` | reg16 PMIC | tetap | echo reg, send16 0, send16 status, **nilai BE16 hanya bila status 0**; reg apa pun, mask 0xFFFF |
| `C7` | reg16,val16 PMIC | tetap | echo reg+val, send16 0, tulis `0x237A38`, send16 status; **tanpa whitelist reg** |
| `D1` | addr32,count32 | addr %4=0, count≠0, count×4 overflow dicek, validator baca | echo, send16 0 awal, count×BE32, send16 status |
| `D4` | addr32,count32, count×BE32 | sama, validator tulis | echo addr+count, send16 0 awal, echo tiap kata, send16 status |
| `D5` | addr32 (di-echo, **diabaikan**) | tetap | send16 0 bila flag DA-verified==1 else 0x7024 **+ assert hang**; sukses: arg `{0x58885168,1,3}` di `0x401FFFF4`, jump tetap `0x40200000`; terminal dua arah |
| `D7` | addr32 (diabaikan), len32, sig_len32, len byte payload | len>0x400000 assert **sebelum** payload; verify: len≤0x60000, sig_len<len, sig_len==0x100 persis | echo 3 arg, send16 0 **sebelum** payload, recv ke `0x40200000` tetap, checksum XOR16, send16 hasil; gagal: memset DA + assert hang; sukses: **flag `0x272158`=1** |
| `D8` | — | — | send32 config efuse (bit0/1/2), send16 0 † |
| `E1` | — | tetap 0x10 | send32 0x10 + 16 B chip-id (nol bila gagal), send16 0 † |
| `E7` | — | tetap 0x20 | send32 0x20 + 32 B soc-id, send16 0 † |
| `F0` | BE32 | tetap | **tanpa echo arg** †; send16 0 bila ==`0x08825252` else 0xFFFF |
| `FB` | — | — | **send32 7, send32 0** (bukan send16 †), tanpa status |
| `FC` | — | — | 3×send16 `[0x8000004/8/C]`, send16 0 † |
| `FD` | — | — | send16 `[0x8000000]`, send16 0 † |
| `FE` | — | — | tanpa echo cmd, balas 1 byte `3`, tanpa status |

Validator memori `0x23CCA8/0x23CC38` + kontainmen `0x23CC14`:
wrap addr+len ditolak; tulis hanya {`0x10007000` len 0x1000 WDT,
`0x1001A080` len 4}; baca dua range itu + {`0x11F10000` len 0x1000
SRAM} (tabel `0x2687E0/0x2687F0` dibaca ulang sesi ini). DRAM DA,
image preloader, BSS, misc/bootctrl di luar whitelist dua arah.
Count raksasa yang lolos cek overflow (mis. count 0x40000000 pada
16-bit) tetap gugur di kontainmen — tidak ada len membungkus
validator. Baca/tulis hanya berjalan sesudah validator lolos;
gagal validator = status 0x1000 (baca)/0x1001 (tulis) atau
0xFFFF/0xFFFE/0xFFFD untuk align/count/overflow, tanpa data.

## 3. State antar-cmd: urutan membuka apa

- **Satu-satunya gerbang urutan: D7 sukses → D5.** Flag byte
  `0x272158` (GOT `0x2698A4`; koreksi brutal10 `0x271958` sudah di
  brutal20, terverifikasi ulang) diset hanya di `0x208CE4`, dibaca
  hanya gerbang D5 `0x208D02`, **tidak pernah direset dispatcher**
  — termasuk masuk-ulang dispatcher dalam jendela handshake yang
  sama, dan cmd apa pun di antaranya (info/PMIC/whitelist tidak
  menyentuhnya). D7 kedua menimpa DA di DRAM; bila gagal assert
  hang sehingga flag lama tidak bisa dipakai lagi dalam sesi itu.
- D5 sebelum D7, D7 gagal, D7 len>0x400000: **assert hang terminal**
  — tidak ada retry dalam sesi; probing gerbang menghancurkan sesi.
- Tidak ada cmd yang membuka cmd lain: tidak ada auth/SLA cmd
  (D6/E2/E3 jatuh ke abaikan), tidak ada unlock whitelist, tidak
  ada baca/tulis partisi/slot/misc selain 0x95 isi-tetap.
- Efek samping lintas-cmd yang nyata tapi bukan gerbang: tulis
  WDT via whitelist (kick/konfigurasi timer → memengaruhi lama
  hang assert & loop 0x80), tulis PMIC reg bebas (daya/reset →
  enumerasi ulang, state BSS segar), 0x95 menulis flag dramtest
  proinfo yang bertahan melewati reset. Baca SRAM/WDT/efuse/ID
  murni info.
- Persiapan download sekali di entry sesudah sync bila struct==1:
  `0x240D5C(0xE1000)` + `0x23A304(1)`; D7 menulis addr/len/siglen
  ke header DRAM+0x81000+0x978..0x988 via `0x235850` sebelum recv.

## 4. USB gadget descriptor handler — sisa pra/post handshake

Handler EP0 `0x2445C8` dipanggil poll `0x24542C`. Kapan hidup:
loop enumerasi handshake (langsung), jendela 2500 ms dan selama
dispatcher lewat tty poll `0x245494`/`0x2456A8` — **hanya bila ring
RX <0x200 dan configured**; saat ring penuh atau saat CPU sibuk
verify/PMIC/storage/assert, SETUP menunggu di HW FIFO. Jadi
descriptor handler hidup pra-handshake, selama dispatcher, dan
di sela D7 payload recv; mati selama komputasi verify D7.
State EP0 global: 0=setup, 1=data-OUT, 2=data-IN/status.
Setup 8 B di-copy dari URB EP0 (`0x24468A–0x244698`, offset URB
direset 0 lalu RX copy append 8 — jalur TXWIN ledger).
Dispatch `bmRequestType & 0x60`: standard/class/vendor/reserved.

### 4.1 BARU: indeks string GET_DESCRIPTOR tak dicek

`0x244714`: sb=wLength, r3=indeks (byte rendah wValue), tipe =
byte tinggi; tipe−1 ≤5 (tbh `0x24474A`): 1=device len tetap 0x12
(indeks diabaikan), 2=config (indeks 0 dan 1 sama-sama config0;
indeks−1 ≥ jumlah config ditolak signed `0x244776–0x24477E`),
3=string, 4/5=unsupported, 6=qualifier len 9 (indeks diabaikan).
Syarat awal: cap URB EP0 `[urb+0x14] > 0xFE` else unsupported.

Jalur string `0x24486A–0x24487C` persis:

```
r2 = [GOT 0x269ABC]        ; variabel ptr tabel, diisi usb_init 0x24513A = 0x268F70
r2 = [r2]                  ; basis tabel
r1 = [r2 + indeks*4]       ; TANPA cmp indeks vs 6
r2 = [r1] byte             ; bLength sumber
bl 0x24458C                ; copy min(sisa cap, wLength, bLength)
```

Tabel sah `0x268F70`: idx0 langid `0x268FB8`, idx1–5 buffer string
BSS `0x27682C/0x276808/0x2767D4/0x276324/0x2762E4`. Kata sesudahnya
di .data (dibaca sesi ini, idx 6–255 = `0x268F88–0x26936C`):
98 kata mirip MMIO (mis. idx6 `0x10002405`, idx74+ `0x10210A64`,
`0x1001A204`…), 39 DRAM-ish, 31 kecil (<0x10000, idx7=1), 19 ptr
payload (idx8/9/16/17 descriptor template; idx43–50 ptr kode
`0x248C05`…), 14 null, 49 lain. Konsekuensi per kelas: ptr payload
= leak byte kode/rodata/template s/d min(wLength, byte pertama);
ptr BSS/data dari GOT lanjutan = leak isi variabel; MMIO/kecil/
null = baca register tak dikenal atau fault/hang (perilaku HW
tidak diketahui offline). Copy helper `0x24458C` sendiri ter-clamp
benar (signed, ≤0 sisa = no-op) — cacatnya murni indeks tabel.
Tidak ada konsumen auth/storage dari hasil baca ini; ini
info-leak/DoS, bukan jalan unbrick. Mitigasi vendor: cek
`indeks < 6` sebelum deref tabel.

### 4.2 Standard request sisa

- GET_STATUS (0): recipient 0 → byte 1; recipient 3 → len 0;
  recipient 1/2 (interface/endpoint, yang sah menurut USB) →
  jalur unsupported/stall. Terbalik dari spesifikasi, dampak nol.
- GET_CONFIGURATION/GET_INTERFACE (8/10): 1 B dari struct device
  +0x15/+0x17. SET_INTERFACE (11) dan SET_FEATURE (3) unsupported.
- SET_ADDRESS (5): addr = wValue&0x7F disimpan, state=1,
  diterapkan ke MMIO `0x11200000` pada SETUP berikutnya
  (`0x244646–0x244662`). State 1 yang sama dipakai data-OUT class.
- SET_CONFIGURATION (9): nilai &0x7F disimpan +0x15, +0x16/+0x17
  dinolkan, lalu `0x2453EC` **selalu** set configured=1 dan
  konfigurasi 4 endpoint — termasuk nilai 0 (deconfigure tidak
  ada) dan nilai tak dikenal. Tiap pengulangan, `0x244C48`
  memajukan pointer alokasi FIFO HW sebesar maxpkt×2 per endpoint
  non-EP0 tanpa reset di jalur ini (reset hanya usb_init/reset-bus
  `0x2444D0` yang tidak menyentuh pointer itu) — pengulangan
  SET_CONFIGURATION menggerus ruang FIFO HW; batas/efek persisnya
  semantik HW, kelas DoS enumerasi, inferensi.
- CLEAR_FEATURE (1): recipient endpoint hanya log, selain itu log
  unsupported; keduanya ACK, tidak ada clear-halt nyata.
- Unsupported standard: log 5 field setup + stall EP0
  (CSR |= 0x48 state0 / 0x40 state1-2, flush bila state2).

### 4.3 Class/vendor/reserved + data stage

- Class CDC 0x20–0x23 saja; **direction dan recipient diabaikan**
  (GET_LINE_CODING arah OUT tetap menjawab 7 B template 921600
  8N1; SET_LINE_CODING arah IN tetap masuk state data-OUT).
  SET_CONTROL_LINE_STATE menyimpan wValue global; SEND_BREAK no-op.
- SET_LINE_CODING: **wLength tidak dicek**. State1 data stage
  `0x244A82` mengonsumsi satu paket EP0 OUT via RX copy `0x244288`
  append di offset URB (8 sesudah SETUP); total ≤0x40 → state0,
  lebih → state tetap 1 dan paket berikut append terus tanpa clamp
  cap — ini jalur tulis EP0 class-OUT yang sudah di ledger
  brutal7, di sini ditegaskan syarat wLength-nya: tidak ada.
  Isi line-coding tidak diparse; satu word disimpan global
  (getter dipakai handshake untuk satu kiriman tty bersyarat,
  brutal20 §3.1).
- Vendor (0x40) log eksplisit + stall; reserved (0x60) stall.
  Tidak ada vendor request tersembunyi.
- Descriptor copy satu tembak ke URB EP0 (offset direset tiap
  GET_DESCRIPTOR, tanpa state continuation); TX `0x2443D0`
  ter-clamp min(maxpkt, sisa) per chunk, tapi flush `0x24445C`
  mereset offset/len/state sesudah chunk pertama — descriptor
  config 0x46 B tampaknya terpotong di 64 B chunk EP0 pertama
  (inferensi dari kode; perilaku host/HW tidak diuji). wLength=0
  = copy 0, state2, flush kosong.
- Bulk: EP1 OUT DMA RX tanpa clamp cap 0x400 (TXWIN, ledger),
  EP1 IN TX ter-clamp, EP3 interrupt tidak pernah diberi data.
  Reset-bus IRQ → reset endpoint + rewrite maxpkt menurut speed
  `0x245388`; suspend bit dimask di poll. Tidak ada callback dari
  handler EP0 ke storage/boot-mode/slot (daftar BL §3 laporan
  endpoint terverifikasi ulang: FIFO/endpoint/print/memcpy saja).

## 5. Terbukti vs inferensi vs tidak tahu

- **Terbukti (disassembly sesi ini):** daftar+framing 24 cmd;
  satu-satunya state antar-cmd flag DA; terminalitas
  80/95/D5/D7-gagal; timeout sync tak berlaku saat recv blokir;
  indeks string tanpa cek + isi kata idx≥6 di .data; SET_CONFIG 0
  tetap configured; wLength/direction class diabaikan; koreksi
  framing † §2 dan klaim cek-indeks laporan endpoint.
- **Inferensi:** nama cmd/request dari perilaku+standar USB/CDC;
  efek pengulangan SET_CONFIGURATION ke FIFO HW; pemotongan
  descriptor >64 B; fault vs baca-MMIO untuk indeks string
  tak-valid.
- **Tidak tahu:** semantik bit CSR/FIFO controller USB, perilaku
  fault baca alamat tak-valid di perangkat, build preloader unit
  brick bisa beda. Tidak satu pun membuka auth/SLA/storage.

## 6. Dampak ke ledger

- Tambah: **GET_DESCRIPTOR string idx>5 = OOB read/crash pra-auth
  tanpa TXWIN** (koreksi `audit-usb-endpoint-preloader.md` §2 +
  `audit-penutup-oaep-usb.md`). Kelas info-leak/DoS; tidak mengubah
  vonis unbrick/SLA, tidak menggantikan TXWIN sebagai lead tulis.
- Koreksi framing dispatcher §2 menggantikan tabel
  `fuzz-preloader-protokol.md` §3 / brutal10 §4 untuk
  A1/D2/D3/A2/D0/F0/FB dan status akhir D8/E1/E7/FC/FD.
- Selebihnya vonis ledger utuh: dispatcher tertutup, satu gerbang
  D7→D5, descriptor handler tanpa primitif tulis baru di luar
  EP0 class-OUT/TXWIN yang sudah tercatat.
