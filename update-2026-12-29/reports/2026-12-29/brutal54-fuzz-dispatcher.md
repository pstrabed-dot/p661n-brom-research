# Brutal54 — Fuzzing terarah dispatcher preloader/DA: peta permukaan emulasi aman + harness terbatas (P661N MT6833)

Offline murni, anonim, HP tidak disentuh, tanpa flash/kirim/beli/login,
tanpa PoC/payload/urutan host siap pakai. Acuan dibaca ulang sesi ini:
`brutal21-preloader-dispatcher.md`, `brutal27-da1-dispatcher.md`,
`fuzz-da1-semua-handler.md`, `fuzz-da2-praauth.md`,
`fuzz-preloader-protokol.md`, `fuzz-preloader-parser.md`,
`fuzz-kelengkapan-cakupan.md`, `fuzz-rea.md`, `brutal48-da2-init.md`.
Bahan diverifikasi hash sesi ini: preloader slot-B 4.194.304 B sha256
`44a9722d…717d9` (VA=file+`0x1FFF10`), file DA 771.152 B sha256
`fd05df0a…3d02`; region DA1 `0x39DC`/`0x51A18` sha256 `df464021…49c8`
(VA `0x200000`), region DA2 `0x553F4`/`0x6705C` sha256 `484627c1…fbb0`
(VA `0x40000000`). Harness: `brutal54-work/harness.py` (sha256
`f21e0990…078e`), output `brutal54-work/harness-output.txt` (sha256
`b1cb1ddc…81ddb5`), Capstone di pytools, seed tetap 54, jalan ±8 dtk,
exit 0.

## Vonis

1. **Tidak ada crash/primitif baru.** Satu-satunya kandidat crash kelas
   OOB yang terverifikasi disassembly ulang sesi ini tetap temuan
   brutal21: indeks string EP0 tanpa cek (§3.1). Sisanya hang/latch/DoS
   yang sudah di ledger. Fuzz model tidak mengubah vonis
   unbrick/SLA/auth/storage.
2. **Emulasi biner handler TIDAK feasible di VM sesi ini tanpa install
   baru**: `unicorn` tidak ada di pytools maupun python sistem,
   `~/.local/bin/angr` ada tapi modulnya hilang
   (`ModuleNotFoundError: angr`, dites sesi ini), qemu-arm-static ada
   tapi targetnya bare-metal Thumb-2 tanpa syscall/loader — tidak
   menggantikan Unicorn untuk fungsi dispatcher. Jadi yang dijalankan
   adalah **harness model terbatas + verifikasi anchor disassembly**,
   disebut apa adanya; model fuzz membuktikan konsistensi model
   terhadap ledger, **bukan** perilaku biner. Nilai barunya: anchor
   instruksi/byte dicek ulang dari biner, bukan dipercaya dari ledger.
3. Permukaan yang aman diemulasi terpetakan 4 tier (§2). Yang bernilai
   bila Unicorn kelak dipasang (butuh izin install terpisah): leaf
   validator/clamp/latch saja — bukan dispatcher utuh, bukan handler
   MMIO/storage/cache. Ekspektasi temuan dari tier itu rendah karena
   aritmetikanya sudah tuntas statis + model di bawah.

## 1. Harness yang benar-benar jalan (hasil sesi ini)

| Uji | Cakupan | Hasil |
|---|---|---|
| Anchor cmp dispatcher preloader `0x208A26–0x208B50` | ekstrak semua `cmp r3,#imm` dari biner | 23 kode + `0xFC` via `blo 0x208B42` = **24 cmd**, persis brutal21; nol cmd tersembunyi di rantai ini |
| Anchor EP0 string `0x24486A–0x244884` | disassembly ulang + assert nol `cmp` | `ldr.w r1,[r2,r3,lsl#2]` di `0x244874` lalu `ldrb r2,[r1]` `0x244878`, **tanpa cmp indeks** — brutal21 terkonfirmasi dari biner |
| Tabel string `.data 0x268F70` | baca 256 kata dari biner | idx0–5 sah (`0x268FB8`, BSS `0x27682C/808/7D4`, `0x276324/2E4`); idx6–255: 98 mirip-MMIO, 31 kecil, 20 ptr-image, 14 null, 4 dram-ish, 83 lain (klasifikasi sesi ini; hitungan MMIO/kecil/null sama dengan brutal21, bucket sisa beda definisi) |
| Model copy EP0 | 256 idx × 9 wLength × 6 sisa-cap × 5 bLength = 69.120 | clamp `min(wLength,sisa,bLength)` 0 pelanggaran; 250/256 idx di luar tabel sah. Clamp helper ter-anchor: cmp di `0x244596/0x2445A2/0x2445A6/0x2445AC` |
| Anchor latch DA1 `0x2031FC` + DA2 `0x40007160` | disassembly + pool literal | struktur identik; pool memuat `0xC0010003`, latch `0x273DC8`/`0x400692EC`, `0x10007`, `0x3FFEFFFD`; `and 0xC0000000` + `cmp r2,#1` ada di kedua biner |
| Aritmetika latch | kelas status batas | pengecualian latch persis `0xC0010003/4`; `0xC0010001`, `0xC004000B` melatch; 0 tidak |
| Model transport DA (magic+cap) | 7 cap × 14 len × magic = 196 | read>cap = 0. Anchor DA1: `cmp r3,r1; bhs` di `0x203350–52` sesudah cek magic `0x20333A–3C` |
| Model range ram_test DA1 | 9×9×9 nilai u64 batas = 729 | 0 mismatch vs `S+Z≤D`; `S=Z=0,D=0` lolos. Anchor: tiga cmp64 `0x233FB8/0x233FC0/0x233FD0`, gagal → `0x233FD8`, lolos → cache-off `blx 0x2001B0` `0x233FF2` |
| Model whitelist memori preloader | 13 addr × 8 len = 104 | 0 escape dari {WDT `0x10007000/0x1000`, `0x1001A080/4`}; SRAM `0x11F10000` baca-saja (model dari tabel brutal21, tabelnya tidak dibaca ulang sesi ini) |
| Fuzz sesi preloader (model) | 200.000 sesi × 16 langkah, seed 54 | D5 tercapai dengan flag 4.684, tanpa flag (terminal) 45.894, pelanggaran invarian 0 — invarian model, bukan bukti biner |
| Fuzz sesi DA2 pra-SLA (model) | 200.000 × 16, sukses auth tidak pernah disuplai | handler pasca-SLA tercapai **0**, sesi terlatch 111.756, pelanggaran 0. Konsisten fuzz-da2 lama (200 rb sesi), bukan temuan baru |

Batas jujur: fuzz sesi di atas sirkular sebagian — aturan transisinya
ditranskrip dari ledger, jadi ia hanya menangkap inkonsistensi model,
bukan bug biner. Yang non-sirkular sesi ini adalah anchor instruksi,
isi tabel `.data`, dan aritmetika batas yang dicek terhadap rumus
independen (`S+Z≤D`, clamp, latch).

## 2. Peta permukaan fuzz emulasi aman (tier)

Prinsip: emulasi hanya bernilai bila (a) input host-taint mencapai
kode, (b) dependensi HW bisa di-stub tanpa mengubah semantik yang
diuji, (c) crash di emulator bisa dibedakan dari artefak stub.

**Tier A — model aritmetika/state (sudah jalan, §1).** Dispatcher
preloader 24 cmd + flag tunggal D7→D5 + terminal 0x80/0x95/D5;
registry DA1 20 handler hidup + latch; registry pra-SLA DA2
(2 major + 4 devctrl) + latch; transport magic/cap; range ram_test;
whitelist memori; clamp copy EP0. Cakupan ledger untuk tier ini
sudah tuntas; fuzz tambahan hanya regresi.

**Tier B — leaf biner, layak Unicorn bila dipasang.** Syarat stub
minimal dan titik berhenti wajib:
- Validator kontainmen preloader + helper BE: murni aritmetika,
  tanpa MMIO. Target: wrap addr+len, count overflow.
- Clamp copy EP0 `0x24458C`: stub struct URB (cap/offset/buffer),
  berhenti di memcpy. Target: sisa-cap negatif, wLength ekstrem.
  Jalur indeks string **tidak** perlu diemulasi untuk membuktikan
  OOB — sudah terbukti statis; emulasi hanya akan mengulang fault
  pada alamat stub.
- Prefix validasi ram_test `0x233FA4–0x233FD6`: berhenti sebelum
  `blx 0x2001B0` (cache-off). Target: batas u64.
- Recv inti DA1/DA2: stub channel vtable dengan antrean paket
  sintetis di memori emulator; berhenti di handler. Target:
  magic/len/type, short-read. Ini satu-satunya tier-B yang menyentuh
  parsing paket sungguhan.
- Aritmetika chunk RSA DA2: sudah tuntas model di fuzz-da2
  (`fuzz_model_da2.py`), emulasi tidak menambah.

**Tier C — handler dengan stub berat, nilai rendah.** Get-info DA1/
DA2 (kirim struct tetap), setter (simpan word + vtable), dispatch
linked-list unknown-code. Semua sudah diaudit per-handler di ledger;
crash di tier ini hampir pasti artefak stub (heap node, channel,
log). Hanya layak sebagai regresi sesudah ada perubahan biner.

**Tier D — jangan diemulasi untuk vonis.** PMIC/WDT/USB-FIFO MMIO
preloader, SET_CONFIGURATION/FIFO HW, storage/UFS/RPMB DA,
cache-off/MMU ram_test penuh, jump DA1→DA2 / D5, assert-hang loop,
DMA/QMU, timing enumerasi. Semantik HW-nya tidak ada di emulator;
fault/hang di sini tidak membuktikan apa pun soal perangkat, dan
sebaliknya lolos emulator tidak membuktikan aman.

## 3. Kandidat crash — verifikasi disassembly

### 3.1 EP0 indeks string (satu-satunya OOB terverifikasi, bukan baru)
Bukti sesi ini §1: tidak ada `cmp` antara muat tabel dan deref;
250/256 nilai indeks membaca kata `.data` sesudah 6 entri sah sebagai
pointer sumber, lalu byte pertama di alamat itu dibaca sebelum clamp
copy berjalan. Kelas: OOB read terbatas / fault-hang, pra-handshake,
tanpa tulis, tanpa konsumen auth/storage. Perilaku alamat tak-valid
di HW (fault vs baca register) tetap tidak tahu offline. Mitigasi
vendor: cek indeks < jumlah string sebelum deref. Ini koreksi/
konfirmasi brutal21, **bukan** lead unbrick dan bukan alasan uji
perangkat.

### 3.2 Hang/latch yang disengaja desain (bukan bug baru)
D5 tanpa flag, D7 gagal/terlalu besar, ram_test gagal range/pattern,
init_dram gagal, sram_write_test, auth DA2 gagal: semuanya assert-
hang atau latch permanen sesi menurut ledger, dan rumus latch +
prefix ram_test ter-anchor ulang sesi ini. Kelas DoS sesi; probing
gerbang menghancurkan sesi — fakta deskriptif untuk perencanaan,
bukan anjuran probe.

### 3.3 Ledger lama, tidak diverifikasi ulang sesi ini
Wrap allocator + OOB parser EMI pada init_dram DA1, len boot_to
melewati DRAM, EP0 class-OUT/TXWIN, SET_CONFIGURATION berulang
menggerus FIFO HW: statusnya tetap seperti ledger (DoS/lead lama).
Sesi ini tidak membuka ulang buktinya, jadi tidak dinaikkan/
diturunkan kelasnya di sini. Khusus TXWIN tetap lead tulis nomor
satu di ledger dan tidak disentuh harness ini.

## 4. Terbukti vs inferensi vs tidak tahu

- **Terbukti sesi ini (biner+hash di atas):** 24 cmd preloader dari
  rantai cmp; EP0 string tanpa cmp + isi tabel idx0–255; clamp copy
  EP0; latch DA1=DA2 struktur+pool+rumus; clamp recv DA1; tiga
  cmp64 ram_test dan titik cache-off sesudahnya; unicorn/angr tidak
  jalan di VM ini; hasil harness §1.
- **Inferensi:** klasifikasi kata tabel idx≥6; tiering §2; ekspektasi
  nilai rendah tier B/C.
- **Tidak tahu:** perilaku fault HW untuk pointer tak-valid EP0,
  semantik FIFO/CSR USB, build unit brick bisa beda dari acuan,
  apakah leaf tier-B menyimpan bug yang lolos audit statis (hanya
  emulasi biner sungguhan yang bisa menjawab, dan itu belum jalan).

## 5. Dampak ke ledger

- Tidak ada entri baru, tidak ada vonis yang berubah. brutal21
  (EP0 OOB, 24 cmd), brutal27 (latch DA1, ram_test), fuzz-da1/da2
  (registry/transport tertutup) terkonfirmasi anchor-nya dari biner.
- Satu-satunya langkah fuzz lanjutan yang masuk akal, bila user
  mengizinkan install Unicorn: tier-B recv inti DA + validator
  preloader dengan stub channel/struct, crash wajib diverifikasi
  disassembly sebelum dicatat, tetap offline. Tanpa itu, permukaan
  dispatcher preloader/DA dinyatakan **tuntas di tingkat model +
  statis**; sisa penentu unbrick tetap di luar dispatcher
  (auth/SLA, TXWIN, data unit), bukan di fuzz dispatcher.
