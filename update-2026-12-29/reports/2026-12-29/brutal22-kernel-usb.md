# Brutal22 B — Kernel: composite wIndex/FunctionFS + USB-audio CVE, vonis di Image 5.10.209

Tanggal bedah: 30 Des 2026. Offline statis bahan lokal saja.
**Tidak ada PoC, tidak ada eksekusi binary perangkat, tidak ada flash,
tidak ada sentuh HP, tidak ada kirim pesan.** Unit brick anonim.
Titik berangkat: brutal21 §3 (lead patch composite wIndex Des 2026
"belum vonis tanpa disassembly `composite_setup`/f_fs di Image" +
USB-audio CVE-2024-53197/53150 primer built-in), brutal16 (gerbang
host `tran_otg_enable`), brutal14 (parser built-in, hardening).
Brutal22 membedah Image-nya langsung: kallsyms diparse dari Image
(142.102 simbol), lalu `composite_setup`, `ffs_func_set_alt`,
`ffs_alloc`, seluruh `*_get_alt`/`*_set_alt` gadget, dan parser
clock/quirk snd-usb-audio didisassembly (capstone, scratch di
`brutal22-work/`).

## 0. Vonis ringkas

1. **Lead composite wIndex MATI di Image ini — pola forwarding-nya
   ada, konsumen OOB-nya tidak ada.** `composite_setup` memang
   memvalidasi byte rendah wIndex lalu meneruskan wIndex 16-bit penuh
   ke `get_alt`/`set_alt` (§2). Tetapi FunctionFS versi ini **tidak
   punya `get_alt`** (pointer NULL, GET_INTERFACE ditolak composite
   sebelum callback) dan `ffs_func_set_alt` **memask wIndex `&0xff`**
   sebelum memakai, lalu mencari interface di array terbatas count.
   Tidak ada `cur_alt[]` yang diindeks wIndex di f_fs 5.10.209 —
   pola OOB patch Des 2026 lahir dari `get_alt` FunctionFS yang
   ditambahkan sesudah 5.10. Seluruh `get_alt`/`set_alt` gadget lain
   di Image juga compare/mask/ignore, tidak ada yang mengindeks
   array dengan wIndex (§2.3). **Bukan primer, bukan crash, tutup.**
2. **USB-audio: rentan versi terkonfirmasi, pola CVE-2024-53150
   terbukti di binary.** `CONFIG_SND_USB_AUDIO=y`, kernel
   5.10.209 < fix 5.10.231, SPL 2025-01-05 < SPL fix 2025-04-05
   (brutal21). Di `__uac_clock_find_source`/`uac_clock_source_is_valid`
   descriptor clock hanya dicek `bLength>=3` lalu dibaca byte
   `+3` dan `+5..+8` — baca keluar descriptor pendek persis kelas
   53150 (§3.1). CVE-2024-53197 tidak ter-pinpoint ulang barisnya
   sesi ini (§3.2, jujur: vonisnya tetap vonis versi brutal21,
   bukan bukti binary baru).
3. **Taint dua-duanya beda gerbang.** Composite/FunctionFS: setup
   packet host PC, **pasti terjangkau** mode sideload gadget —
   tetapi vonisnya mati (poin 1), jadi kepastian taint tidak
   menghasilkan apa-apa. USB-audio: descriptor perangkat USB,
   hanya bila mode host/OTG menyala — gerbang `tran_otg_enable`
   brutal16 yang **belum terbukti perangkat**. Gadget sideload
   tidak menyentuh parser snd-usb-audio sama sekali.
4. **Rantai tulis partisi: tidak ada.** Crash/OOB-read saja bukan
   rantai; di sini bahkan crash gadget-nya tidak ada, dan primer
   audio-nya OOB-read bersyarat host di belakang hardening
   CFI/PAC/SCS/KASLR/STRICT_KERNEL_RWX + gerbang signature recovery
   + tanpa userspace bebas. Peluang unbrick gratis **tidak berubah**
   dari brutal12/13/14/16/19/21.

## 1. Bahan dan hash (dihitung ulang sesi ini)

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `bootv612_137_q506.img` | 41.943.040 | `d5aec591b6feb410cfcde31186a50b7f1b8ac38fbe4d6d7f842b0729a5bf2845` |
| Image kernel hasil dekompresi (salinan kerja `kernel.raw`) | 46.848.116 | `141f88275562c16fa98bdb8567860dc417c4983186db626738fa0059916abe91` |

Hash cocok brutal14/16/21 persis — acuan tidak bergeser. Offset di
laporan ini = offset file Image. Kallsyms: offsets `0x1dae408`,
relative_base `0xffffffc008000000` di `0x1e39060`, num 142.102,
names `0x1e39070`, token_table `0x202cb48`; dekode terverifikasi
(simbol pertama `T_text`, `t_head`, …). Config tertanam IKCFG
dibaca ulang: `USB_GADGET=y USB_LIBCOMPOSITE=y USB_F_FS=y
USB_CONFIGFS_F_FS=y`, gadget function lain juga `=y` (ACM, NCM,
ECM, EEM, RNDIS, mass-storage, UAC2, UVC, MIDI, HID, ACC,
audio-src), host class `SND_USB_AUDIO=y USB_HID=y
USB_VIDEO_CLASS=y USB_STORAGE=y`. `=y` ≠ terinstansiasi: di
recovery yang terdaftar configfs adalah FunctionFS/minadbd
(brutal13/19); function gadget lain tidak punya jalur instansiasi
dari host.

Simbol kunci (offset, ukuran dari simbol berikut):
`composite_setup 0xed7d58` (7.416), `ffs_alloc 0xf06e74` (180),
`ffs_func_set_alt 0xf08104` (2.132), `ffs_func_setup 0xf08984`
(924), `afunc_get_alt 0xf141b0`, `afunc_set_alt 0xf14080`,
`uvc_function_get_alt 0xf18da8`, `ncm_get_alt 0xef72fc`,
`ecm_get_alt 0xef9b78`, `usb_audio_probe 0x124ada8` (4.208),
`__uac_clock_find_source 0x124d614` (1.204),
`uac_clock_source_is_valid 0x124df84` (960),
`create_composite_quirk 0x126c4f4` (512),
`snd_usb_create_quirk 0x126c430` (180).
**Tidak ada simbol `ffs_func_get_alt`** di 142.102 simbol.

## 2. Composite wIndex → FunctionFS: forwarding ada, OOB tidak

### 2.1 composite_setup meneruskan wIndex penuh (terbukti instruksi)

Prolog: `w26=wLength` (`ldrh [ctrl,#6]` `0xed7d94`),
`w22=wIndex` (`ldrh [ctrl,#4]` `0xed7d98`), `w24=wValue`
(`ldrh [ctrl,#2]` `0xed7d9c`).

GET_INTERFACE (`bRequestType=0x81`, blok `0xed83c4`):
- `tst w22,#0xf0 / b.ne` tolak — bit 4–7 wIndex harus nol,
  **byte tinggi (bit 8–15) tidak dicek**;
- `and w9,w22,#0xff; cmp w9,#0xf; b.hi` UBSAN — interface dipilih
  dari byte rendah saja, `config->interface[w9]` di `+0x60`;
- callback `get_alt` dari `[function,#0x70]`, NULL → tolak
  (`cbz x23,#0xed8430` jalur hasil 0/unknown);
- argumen: `mov w1,w22` (`0xed8420`) — **wIndex 16-bit penuh**,
  lalu `blr x23` (`0xed8424`), hasil ditulis 1 byte ke buffer.

SET_INTERFACE (`bRequestType=0x01`, blok `0xed8448`):
- `tst w22,#0xf0` tolak bit 4–7; byte tinggi lolos lagi;
- `and w9,w22,#0xff; cmp w9,#0x10; b.hi` — byte rendah ≤15,
  interface dari byte rendah;
- callback `set_alt` dari `[function,#0x68]`;
- argumen `mov w1,w22` (`0xed84ec`, wIndex penuh),
  `mov w2,w24` (wValue=alt), `blr x25` (`0xed84f4`).

Jadi separuh pertama lead brutal21 benar persis di binary ini:
validasi byte rendah, forwarding 16-bit. Yang menentukan vonis
adalah konsumennya.

### 2.2 FunctionFS konsumennya aman di versi ini

`ffs_alloc` (`0xf06e74`) mengisi vtable `usb_function` tertanam:
`bind 0x18155d8.cfi_jt` di `+0x48`, `unbind +0x50`, `free_func
+0x58`, **`set_alt` (`ffs_func_set_alt.cfi_jt 0x18156c0`) di
`+0x68`**, lalu lompat: `disable +0x78`, `setup +0x80`,
`req_match +0x88`, `suspend +0x90`, `resume +0x98`.
**`+0x70` (get_alt) tidak pernah ditulis** dan alokasinya
zeroed (`kmem_cache_alloc_trace` flags `0x110`) → `get_alt=NULL`.
Konsekuensi: GET_INTERFACE ke FunctionFS berhenti di cek NULL
composite, callback tidak pernah dipanggil, tidak ada indeks
apa pun. Ini konsisten dengan tidak adanya simbol
`ffs_func_get_alt` dan dengan `Fixes:` patch Des 2026 yang
menunjuk commit penambah `get_alt` FunctionFS (brutal21 §3) —
commit itu di atas 5.10.

`ffs_func_set_alt` (`0xf08104`), argumen `w1`=wIndex penuh,
`w2`=alt:
- `0xf08150: and w10,w1,#0xff` — **byte tinggi dibuang di pintu**;
- loop atas array s16 interface (`[func-0x38+0x30]`, `ldrsh
  w11,[x9,x19,lsl#1]`) dibatasi count `ldrh [ffs,#0x146]`
  (`cmp w8,w19 / b.eq` keluar -33 `0xf0820c` bila tidak ketemu);
- yang cocok hanya posisi `x19` hasil pencarian, bukan wIndex
  mentah; sisa fungsi enable/disable endpoint + eventfd.
- Tidak ada array `cur_alt` tetap yang diindeks interface di
  fungsi ini (2.132 B dibaca; store yang ada ke state/event,
  bukan `cur_alt[intf]`).

Maka wIndex `0xXXyy` dengan byte tinggi nonzero berperilaku
identik dengan `0x00yy` di FunctionFS acuan. **Lead mati,
keyakinan tinggi** (bukti instruksi dua sisi: pengirim dan
penerima).

### 2.3 Konsumen gadget lain di Image: tidak ada pengindeks wIndex

Seluruh `*_get_alt`/`*_set_alt` built-in didisassembly/diperiksa
pemakaian `w1`-nya:

| Fungsi | Pemakaian wIndex |
|---|---|
| `afunc_get_alt/set_alt` (UAC2) | compare penuh vs byte interface `+0x190/191/192`; byte tinggi → mismatch → -EINVAL |
| `uvc_function_get_alt/set_alt` | compare penuh vs `+0x570/590`; mismatch → -EINVAL |
| `ncm_get_alt`, `ecm_get_alt` | compare vs byte `+0x128`; mismatch → baca alt dari descriptor, tanpa indeks |
| `acm/gser/ncm/ecm/eem/rndis/f_midi_set_alt` | compare vs nomor interface tersimpan |
| `fsg_set_alt` | `cbnz w1` — nonzero ditolak |
| `hidg_set_alt`, `acc_function_set_alt`, `audio_set_alt` | wIndex diabaikan |
| `ffs_func_set_alt` | mask `&0xff` + pencarian terbatas (§2.2) |

Tidak satu pun mengindeks array dengan wIndex. Dan kalaupun ada,
function selain FunctionFS tidak terinstansiasi configfs recovery
(§1) — host tidak bisa memilih function yang tidak didaftarkan
userspace recovery. Dua lapis mati.

Catatan jujur batas: audit konsumen ini = semua simbol
`*_get_alt/*_set_alt` di kallsyms; callback `set_alt` yang
dipasang dinamis dari modul vendor tidak ada di 189 modul
(brutal21: modul USB hanya controller/phy/role, `meta.ko` tidak
terinstansiasi). Di luar itu tidak diklaim.

## 3. USB-audio (snd-usb-audio built-in)

### 3.1 CVE-2024-53150: pola OOB-read terbukti di binary

`__uac_clock_find_source` (`0x124d614`) dan
`uac_clock_source_is_valid` (`0x124df84`) berjalan atas buffer
extra descriptor interface (`[chip,#0x160]` → ptr `+0x10`,
panjang `+0xc`). Walk-nya sendiri rapi: `bLength>=2`
(`cmp x13,#2 / b.lo` keluar), `next=desc+bLength<=end`
(`cmp x14,x11 / b.hi` keluar). Tetapi sesudah subtype cocok,
cek panjangnya kurang:

- subtype `0x0a` (clock source): `cmp w13,#3 / b.lo` lewati —
  jadi `bLength==3` lolos; lalu `ldrb w12,[desc,#2]`,
  **`ldrb w10,[desc,#3]`** (`0x124d714` / `0x124e0fc`) — byte
  ke-4 dari descriptor 3-byte;
- di `uac_clock_source_is_valid` sesudah ID cocok:
  **`ldrb w8,[desc,#5]`** (`0x124e108`, jalur UAC2) dan
  **`ldur w8,[desc,#5]`** 4-byte (`0x124e068`, jalur UAC3
  selector `0x0b`) — baca sampai byte ke-9 descriptor yang
  hanya dijamin ≥3;
- jalur ketiga di fungsi yang sama (`0x124e1ec` dst) mengulang
  pola: `bLength>=3`, baca `+3`, lalu `ldrb [desc,#4]`.

Descriptor pendek di ujung buffer extra → baca melewati akhir
buffer; descriptor pendek di tengah → baca byte descriptor
berikutnya sebagai field clock. Persis kelas fix 53150
(bLength pendek, OOB read clock descriptor, brutal21 §7).
**Rentan di binary, bukan cuma rentan versi.** Dampak publiknya
OOB read/leak-crash; tidak ada store yang dikendalikan nilai
bacaan ini di fungsi-fungsi tersebut (nilai dipakai compare
ID/bit valid, lalu control transfer) — bukan primitif tulis.

Reachability: `usb_audio_probe` (`0x124ada8`) → create stream/
mixer → parser clock, saat enumerasi/probe interface audio.
Tanpa menu, tanpa signature — **bila** host menyala. Gerbangnya
tetap `tran_otg_enable` brutal16 §4.2: default 0, hanya
dinyalakan probe bila boot mode ≠0 atau sysfs yang tidak ditulis
init recovery; nilai boot mode recovery belum ada di bahan.
Di mode gadget sideload (jalur pasti), parser ini tidak pernah
jalan — perangkat di seberang kabel adalah host PC, bukan
perangkat audio yang dienumerasi HP.

### 3.2 CVE-2024-53197: vonis versi bertahan, pinpoint tidak diulang

`create_composite_quirk` (`0x126c4f4`) didisassembly: ia mencari
interface quirk di `actconfig` (`[usbdev,#0x448]`, NULL → lewati),
loop dibatasi `bNumInterfaces` (`ldrb [actconfig,#4]`) dengan
UBSAN trap di indeks 32 (`cmp x10,#0x100 / brk`), compare
`bInterfaceNumber`, lalu dispatch `quirk_funcs[type]` terbatas
`type<=0x16` + CFI. `snd_usb_create_quirk` (`0x126c430`) pola
dispatch yang sama. Di dua fungsi ini tidak ditemukan akses
`dev->config[bNumConfigurations]` seperti ringkasan brutal21 §7;
kemungkinan baris rentannya di helper quirk lain yang tidak
ter-pinpoint sesi ini. **Jadi: 53197 tetap "rentan versi/SPL,
bersyarat host + quirk interface" persis brutal21, tanpa bukti
binary tambahan dan tanpa bantahan.** Mengklaim lebih dari itu
dari sesi ini adalah mengarang.

### 3.3 Bukan rantai

Primer audio = OOB read descriptor (53150 terbukti pola) +
OOB access quirk (53197 versi). Mengubahnya jadi tulis partisi
butuh kontrol aliran/primitif tulis yang tidak ditunjukkan
keduanya, di build dengan `CFI_CLANG=y`, PAC (`paciasp/autiasp`
di tiap fungsi yang dibedah), shadow call stack (`x18`),
`RANDOMIZE_BASE=y`, `STRICT_KERNEL_RWX=y`,
`INIT_ON_ALLOC_DEFAULT_ON=y` (brutal14/21), konteks recovery
tanpa userspace bebas, dan gerbang whole-file signature sesudah
semua parser ini (brutal13/19). Crash kernel di recovery =
reboot ke preloader, bukan tulis. **Crash bukan rantai, dan di
sini rantainya tidak ada.**

## 4. Penutup ledger

- Lead composite wIndex brutal21 §3: **DITUTUP — mati di
  5.10.209** (forwarding ada, `get_alt` FunctionFS belum ada,
  `set_alt` memask; semua konsumen lain compare/ignore).
  Jangan dibuka lagi tanpa Image/kernel lain.
- USB-audio 53150: naik kelas dari "rentan versi" jadi
  **"pola rentan terbukti di binary, bersyarat gerbang host
  brutal16"**, sejajar UVC brutal16 sebagai primer
  plug-and-parse; 53197 tetap vonis versi.
- Tidak ada jalur baru ke BROM/SLA/tulis bebas. Penentu
  termurah tidak berubah sejak brutal12: tahap gagal Phoenix +
  nilai boot mode/`tran_otg_enable` di recovery perangkat nyata.
  Tanpa data lapangan itu, putaran berikutnya hanya menutup
  peta lebih rapat.

Batasan: statis offline satu Image acuan (hash §1); perilaku
musb ep0 fork MTK di modul tidak dibedah ulang (brutal21);
reachability host adalah pertanyaan perangkat, bukan binary;
tidak ada PoC yang dibuat atau diuji.
