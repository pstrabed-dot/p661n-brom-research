# Brutal20 sudut C — TXWIN/EP0 endgame offline: konsumen sesudah handshake

Offline murni, read-only, audit saja. Tanpa payload/PoC/urutan exploit
siap pakai. HP tidak disentuh. Binary acuan
`preloader_b_143_8ysh.img` sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(diverifikasi ulang sesi ini), VA = file + `0x1FFF10`, Thumb-2.
Basis: brutal7-txwin + brutal7-agent-team (primitif EP0), brutal9
(stack/global paket 6+), brutal17 (peta paket 6–8, vtable picachu),
brutal10 (storage/verify/dispatcher), txwin-layout-ram. Sesi ini:
sweep Capstone sendiri 125.525 insn `0x201100..0x24F800` (skipdata),
graf BL + xref ROPI/GOT, verifikasi manual semua titik kunci di bawah.

**Vonis: rantai teoritis ADA di level kode untuk dua gerbang
verifikasi — pointer struct seccfg `0x2769D0` (paket 8, dibaca
dispatcher DA-verify dan boot img-auth sesudah jendela EP0) dan flag
DA-verified (di luar paket 6–8, dibaca gerbang jump DA) — tetapi
TIDAK ADA target yang secara kode membuka SLA, dan tidak ada flag
yang membuka storage. Vtable picachu `0x2768A4` MATI sebagai target
endgame: konsumen dispatch-nya hanya di jalur boot sesudah handshake
gagal/timeout, dan setter-nya menimpa balik pointer itu sebelum
dispatch pertama. Semua vonis bersyarat gerbang HW yang sama seperti
brutal7/9/17: akumulasi bulk pra-handshake dan tulis EP0 belum uji
perangkat.**

## 1. Urutan fase (yang menentukan hidup/mati tiap target)

Dari graf BL + disassembly main/handshake sesi ini:

1. `main 0x22AF18`: `sec_init 0x23C704` dipanggil `0x22AF74` (awal,
   sebelum USB), GPT init `0x2346B8` di `0x22B054`, lalu handshake
   `0x227EE4` di `0x22B216` (bila byte gerbang `[sb]==0`,
   `0x22B200–0x22B214`).
2. Handshake: `usb_init 0x245060` di `0x227F40` (reset global USB:
   ring/device/iface/string/configured), loop poll `0x24542C` →
   handler EP0/bulk `0x2445C8`, sync, lalu dispatcher
   `0x208930` dipanggil `0x2280C6`. Dispatcher loop tanpa jalan
   keluar normal (reset/jump/assert saja, brutal10 §4).
3. Bila handshake tidak selesai (timeout/tidak ada host), main lanjut
   jalur boot: platform init `0x2368E0` dipanggil `0x22B942` →
   picachu init `0x2461CC` (`0x236952`) → setter vtable `0x247FAC`
   (`0x246266`) → dispatch picachu; lalu muat LK via `part_load
   0x234B54` (cert-chain + hash, brutal10 §2).

Konsekuensi fase: jendela tulis EP0 (8 B SETUP `0x24468A→0x244288`,
class OUT ≤64 B `0x244A82`, brutal7-agent-team §3) berada sesudah
`usb_init` dan sesudah `sec_init`, sebelum/selama dispatcher.
`usb_init`/`sec_init` tidak dipanggil ulang di dispatcher (graf BL
sesi ini: caller `0x245060` hanya `0x227F40`; caller `0x23C704`
hanya `0x22AF74`). Poll tty `0x245494` di transport dispatcher tetap
memanggil poll yang sama, jadi handler EP0 tetap dilayani sesudah
handshake. Cabang dispatcher dan cabang boot-LK saling eksklusif
dalam satu sesi: target yang konsumennya hanya di satu cabang tidak
bisa dinilai dari cabang lain.

## 2. Vtable picachu `0x2768A4` (+0xE9C, paket 8) — MATI

- Xref tuntas sesi ini: 8 situs, semua di `0x247FAC` (setter) dan
  dispatch wrapper `0x247FC0–0x248072` (`bx/blx [ops+0/+4/+0xC/+0x10/
  +0x14/+0x1C/+0x2C/+0x30]`, cek null `cbz` saja). Nol xref di kode
  USB/dispatcher/DA/storage/verify.
- Pemanggil dispatch seluruhnya init picachu `0x2463xx–0x2468xx`
  (brutal17 §2.3, konsisten graf BL sesi ini).
- Timing menutupnya dua arah: (a) cabang dispatcher — picachu tidak
  pernah jalan, pointer korup tidak pernah di-dispatch; (b) cabang
  boot — setter `0x247FAC` dipanggil `0x246266` di awal picachu init
  dan menulis ulang `0x2768A4` dengan tabel sah sebelum dispatch
  pertama, jadi korupsi pra-handshake tertimpa balik. Tidak ada
  poll USB di antara setter dan dispatch yang memberi jendela tulis
  kedua (jalur `0x22B942→0x2368E0→0x2461CC` tanpa caller poll).
- Vonis: **rantai kontrol-aliran via picachu TIDAK ADA** di kode
  acuan. Keyakinan tinggi (±90%); sisa: pemanggil tak langsung
  re-init picachu di luar graf BL tidak ditemukan, bukan terbukti
  mustahil mutlak.

## 3. Semua pembaca global paket 6–8, dikelompokkan per fase konsumen

Offset dari data RX `0x275A08`. Xref = sweep sesi ini; pembaca
base+offset yang sudah dipetakan brutal9/17 diringkas, bukan diulang
sebagai temuan baru.

### 3.1 Transport/descriptor USB (paket 6–7) — hidup sesudah handshake, tanpa nilai auth

| Global | Pembaca sesudah jendela EP0 | Efek korup (teoritis) |
|---|---|---|
| Data TX `0x276378..0x276778` (paket 6) | TX copy `0x2443D0` | isi kiriman IN saja |
| Ring RX `0x276778` (+0xD70) | tty put `0x24550A`, usbdl read get `0x2455CC`, poll-count `0x2456A8` (gerbang `<0x200`) | pointer/count ring dipercaya tanpa validasi rentang (brutal9 §4): salin transport ke/dari alamat tak sah, sekaligus memutus transport dispatcher sendiri — self-limiting |
| Device `0x276790` (+0xD88), iface1 `0x2767B8`, string `0x2767D4/0x276808/0x27682C`, config2 `0x276844` | descriptor walk `0x24475A–0x24485E`; speed-change `0x245388` menulis `device+0x18`, `iface+0x18`; SET_CONFIGURATION `0x2453FE` menulis `device+0x20` | sumber descriptor/string pilihan host (read EP0), crash walk; nol konsumen auth/storage |
| Flag `0x276840` (+0xE38) | getter `0x245358` dipanggil handshake `0x228060` (nonzero → write2 `0x245650`); setter `0x245368` dipanggil handler class `0x244988` | ini penyimpan nilai SET_LINE_CODING, bukan flag tak dikenal (koreksi brutal9/17 "tanpa konsumen"): efeknya satu kiriman tty bersyarat di handshake, bukan gerbang apa pun |

### 3.2 WDT/RGU `0x27684C..0x27686C` (paket 8) — skalar, efek reset/timing saja

Pembaca: getter cache `0x245718/0x2456F4` (init-sekali), jalur
`mtk_wdt_pre_init 0x245F24/0x245F3A`, konsumen MMIO
`0x24595E–0x2460CE`. Terjangkau sesudah handshake lewat dispatcher
cmd `0x80` (loop kick `0x208D86–0x208D96`), cmd `0x95` reset
`0x2459CC`, dan jump DA `0x24592C` (`0x208D58`). Semua konsumen
menulis MMIO dari literal absolut, bukan pointer BSS; nol dispatch
indirek `0x245800..0x246200`. Korup = timeout/flag reset salah,
bukan auth/storage/boot-verify. **Rantai: TIDAK ADA.**

### 3.3 Picachu skalar/buffer `0x276870..0x276968` (paket 8) — init boot saja

Selain vtable §2: offset tegangan `0x276874/878/87C`, struct
parameter `0x276880..0x2768A0`, skalar `0x2768A8/0x2768AC`, buffer
`0x2768B4..0x276910` — konsumen padat `0x246B14–0x24922E`, semua di
init DVFS/efuse cabang boot, sesudah setter/reset nilai dari efuse
di init yang sama. Di cabang dispatcher tidak dibaca sama sekali.
`0x276910` beda: struct chip/soc-id, pembaca `0x24919C/0x2491CC`
dipanggil dispatcher cmd `0xE1/E7` (`0x208F8E/0x208FC0`) dan main
awal `0x22AFCC–0x22B026` — info identitas saja, korup = ID salah/
crash baca, bukan gerbang. **Rantai auth: TIDAK ADA.**

### 3.4 Seclib `0x276968..0x276A04` (paket 8 akhir) — SATU-SATUNYA kelompok paket 6–8 dengan konsumen verifikasi sesudah handshake

| Global | Penulis sah | Pembaca sesudah jendela EP0 | Vonis rantai |
|---|---|---|---|
| **`0x2769D0`** (+0xFC8) pointer struct seccfg | `0x2497D8` di `seclib_img_auth_init 0x2497B4`, dari `sec_init` main awal (`0x23C77E`) — sebelum jendela EP0, tidak ditulis ulang di dispatcher | `0x249620` field `+0` tipe sec: dipanggil dispatcher DA-verify `0x208C48` (cmd `0xD7`) dan cek sec `0x23C6CC`; `0x249678` field `+4`: via `0x249704` ke `img_auth_required` `part_load` cabang boot; `0x249744` field `+0x28` | **ADA secara kode**: keputusan verify DA (`0x24962A–0x249660`: tipe menentukan verify aktif/efuse/dilewati) dan img-auth boot membaca field dari pointer ini tanpa validasi rentang/identitas struct. Pointer korup yang menunjuk memori terbaca dengan field tak sah = assert `0x249646`; field sah-tapi-salah-tipe mengubah keputusan. Ini gerbang verifikasi, bukan SLA/storage |
| `0x2769D4` (+0xFCC) pointer struct sejenis | setter `0x24980C` menulis field `+0..+0x18` tetap (magic `0x4D4D4D4D/0x45454545`) | `0x24971C`: bila `[0x2769D0]==0` hasil 1, selain itu field `+0xC` dari `[0x2769D4]` (`0x249726–0x249734`), masuk `img_auth_required` boot | **ADA secara kode, cabang boot saja**: ikut menentukan img-auth LK; tidak dibaca dispatcher DA |
| Config `0x27696C` field `+0/+4/+8/+0xC/+0x10/+0x20/+0x24`, `0x276968` | init seclib `0x249400` (lazy, bila field `+0==0`) | `0x249530` via cek sec `0x23C6DC`; `0x249570` caller `0x23C478/0x24BC14`; `0x2495D0` caller `0x24E30A` | Konsumen mayoritas init/cek sec; field dipercaya (banding `+8` vs `+0x10`, salin `+0x24`). Rantai ke keputusan verify **tidak langsung terbukti** — pendukung, bukan gerbang utama |
| Allocator stdlib `0x2769F8/0x2769FC/0x276A00`, key-ptr `0x276A04` | `security_sync 0x23C690` (dari `sec_init`, dan diulang tiap `part_load` auth `0x234C0E`/env `0x207EAA` — reset di cabang boot, TIDAK di dispatcher) | bump-alloc `0x24997C` (caller crypto `0x24B63E…`), `0x2499F4` (cert-verify `0x249F34`), `0x249A7C`; key-load `0x249A80` memcpy `0x100` B dari `[0x276A04]` dipanggil DA-verify `0x23C870` dan `sec_init 0x23C800` | **ADA secara kode sebagai target orde-dua**: pointer/batas allocator dan key-ptr dipercaya tanpa validasi; korup mengubah alamat hasil alloc/kunci yang dibaca verify. Di cabang boot sebagian tertimpa reset `0x23C690` sebelum cert-verify; di dispatcher DA-verify tidak ada reset. Bukan gerbang bersih — efeknya korupsi verify, bukan bypass terbukti |
| `0x2769D8` (+0xFD0) | — | satu xref `0x24975C` (basis struct seclib) | tidak terpetakan tuntas; tidak diklaim mati/hidup |

## 4. Target keputusan di luar paket 6–8 (dalam jangkauan tulis EP0 arbitrer)

EP0 write tidak terbatas rentang overflow linear; audit endgame
wajib menyebut gerbang sesudah-handshake lain yang sekelas, supaya
vonis paket 6–8 tidak dibaca sebagai seluruh permukaan:

| Target | Pembaca sesudah handshake | Vonis |
|---|---|---|
| **Flag DA-verified `0x272158`** (GOT slot `0x2698A4`) — koreksi brutal10 yang mencatat `0x271958`/slot `0x2698A0`: xref sesi ini hanya `0x208CDC` (tulis sukses cmd `0xD7`) dan `0x208CFC` (baca gerbang cmd `0xD5`, banding `==1` `0x208D02–0x208D08`), keduanya slot `0x2698A4` → `0x272158` | gerbang jump DA `0x208CE8`, target jump tetap DRAM `0x40200000` via `0x22AE30` | **Rantai gerbang ADA secara kode, tidak cukup sendiri**: flag lolos tanpa DA sah resident di DRAM hanya melompat ke isi DRAM apa adanya; cmd `0xD7` gagal mem-memset DA + assert (`0x208CB0–0x208CD8`), jadi residensi image adalah syarat terpisah yang tidak dibuktikan audit ini. Bukan SLA bypass (§5) |
| Konteks recv dispatcher `0x27215C` (ptr → vtable `+8` → fn recv `+4`) | cmd `0xD7` recv `0x208BFC–0x208C0E` `blx r3`; helper BE `0x208722/0x208756/0x208774/0x2087A4` | dispatch indirek BSS yang terjangkau dispatcher; korup = kontrol aliran teoritis di titik recv, sekaligus memutus transport. Audit tidak membangun rantainya |
| Blkdev UFS struct `0x275680`, vtable `+0x20` read/`+0x24` write (diisi `0x243140/0x24314C`, register `0x243162`) | `blkdev_read/write 0x2066F0/0x2068F8` `blx [blkdev+0x20/+0x24]`; sesudah handshake hanya cmd `0x95` proinfo (partition read/write tetap) dan cabang boot `part_load` | dispatch indirek storage terjangkau dispatcher secara kode; tanpa korup vtable, cmd `0x95` isi tetap dan bukan tulis partisi bebas. **Tidak ada flag storage** — storage bebas hanya lewat DA sesudah jump |
| Tabel GPT DRAM + flag valid, tabel kebijakan sec, flag anti-rollback (brutal10 §5) | lookup `0x2347A8`, `partition_op` batas, `part_load` cert/policy cabang boot; cmd `0x95` lookup proinfo | dipercaya penuh tanpa re-validasi; korup mengubah batas/alamat storage dan policy boot secara teoritis, cabang boot dominan. Bukan pembuka storage dispatcher |

## 5. SLA / storage / boot-verify — jawaban langsung

- **SLA: TIDAK ADA target.** Preloader tidak punya gerbang SLA
  (config `0x5` SBC+DAA, SLA nonaktif; dispatcher tidak punya cmd
  auth/SLA, brutal10 §4). SLA hidup di DA2 sesudah DA jalan dan
  tidak disentuh global preloader mana pun di peta ini. Membuka
  gerbang jump DA (§4) ≠ melewati SLA DA2, dan audit ini tidak
  mengklaim sebaliknya.
- **Storage: TIDAK ADA flag/pointer yang membukanya.** Satu-satunya
  tulis storage dispatcher adalah cmd `0x95` isi tetap; jalur
  partisi bernama (`partition_op 0x23493C`) tidak punya pemanggil
  dispatcher selain itu. Storage bebas mensyaratkan DA resident +
  jump (§4) atau dispatch vtable blkdev korup — keduanya rantai
  kontrol-aliran teoritis, bukan gerbang storage yang terbuka oleh
  satu nilai flag.
- **Boot-verify (LK/img-auth): ADA target teoritis** —
  `0x2769D0/0x2769D4` (§3.4) dibaca `img_auth_required` di
  `part_load` cabang boot, sesudah jendela EP0 dan tanpa reset
  `sec_init`. Syarat cabang: host tidak menyelesaikan handshake
  (dispatcher tidak jalan) tetapi korupsi EP0 sudah terjadi saat
  enumerasi. Allocator seclib sebagian ter-reset `0x23C690` di
  jalur ini, pointer seccfg tidak.
- **DA-verify (dispatcher): ADA target teoritis** — `0x2769D0`
  dibaca cmd `0xD7` sebelum verify ekor; flag `0x272158` dibaca cmd
  `0xD5`. Keduanya gerbang sesi preloader, bukan SLA.

## 6. Pengecualian eksplisit

- Gerbang HW belum uji (warisan brutal7 §5/brutal9 §5/brutal17 §4):
  akumulasi bulk 3 paket HS melewati cap `0x400`, DMA lanjut persis
  kode, tulis EP0 8 B/64 B ke alamat pilihan, timing enumerasi vs
  jendela 2500 ms, FS vs HS. Seluruh §3–§5 adalah rantai kode
  bersyarat gerbang ini; magnitudo tetap wilayah donor.
- Pembaca base+offset dan pemanggil tak langsung (vtable/callback)
  tidak tertutup sweep linear: "nol konsumen" = tidak ditemukan di
  sweep + graf BL, bukan terbukti mustahil. Berlaku terutama
  `0x276870/0x2768B0/0x276910`-buffer, `0x2769D8`, buffer picachu/
  seclib (brutal17 §4).
- Perilaku assert `0x23604C` (hang vs reset WDT) belum uji
  perangkat; beberapa cabang korup berakhir assert, bukan lanjut.
- Isi DRAM `0x40200000` tanpa cmd `0xD7` sah, dan apakah DA1 yang
  jalan membuka storage/SLA tahap berikutnya, di luar audit ini
  (ledger DA1/DA2 terpisah). Tidak diklaim.
- Build unit lain bisa geser layout/alamat; peta ini binary acuan
  saja. Koreksi flag §4 menunjukkan alamat ledger lama wajib
  diverifikasi ulang sebelum dipakai di build mana pun.

## 7. Rekomendasi mitigasi vendor (pertahanan)

1. Clamp RX di sumber (`0x244288`) + validasi invarian URB EP0/TX
   sebelum konsumen (brutal9 §6) — menutup akar semua target §3–§4.
2. Validasi identitas pointer keputusan sebelum pakai: struct
   seccfg `0x2769D0/0x2769D4` harus di arena seccfg yang dikenal,
   vtable picachu harus persis tabel sah, vtable blkdev dan konteks
   recv harus persis fungsi terdaftar; cek null yang ada tidak
   cukup.
3. Jangan percaya flag sesi di BSS yang berbatasan buffer host:
   flag DA-verified dan konteks recv dipisah arena dari buffer USB
   (guard/MPU), dan gerbang jump memverifikasi ulang hash DA
   resident, bukan flag saja.
4. Reset state keputusan di awal dispatcher (seccfg pointer,
   allocator, flag DA) dari sumber sah, atau buktikan tidak ada
   penulis host sebelum titik itu.
5. Regresi: enumerasi + bulk OUT berlebih pra-handshake harus
   berakhir NAK/reset bersih, dan sesudahnya DA-verify, img-auth
   boot, dan init picachu harus tetap pada keputusan sah.

## 8. Vonis + keyakinan

- Urutan fase §1 dan kematian picachu §2: **tinggi (±90%)** — graf
  BL + setter/dispatch terverifikasi manual sesi ini.
- Pembaca paket 6–8 §3: **tinggi** untuk xref langsung, **sedang**
  untuk kelengkapan base+offset (§6).
- Rantai teoritis seccfg-pointer/flag-DA §3.4/§4: **ada di level
  kode, keyakinan sedang-tinggi**; eksekusi HW dan residensi DA
  belum terbukti, jadi ini bukan bukti unbrick/SLA bypass.
- SLA/storage tidak dibuka target mana pun: **tinggi** untuk
  permukaan preloader acuan.
- Dampak ke ledger: endgame TXWIN bukan picachu dan bukan SLA;
  nilai teoritisnya terkonsentrasi di gerbang verify preloader
  (seccfg pointer paket 8 + flag DA di luar rentang). Penentu
  tetap gerbang HW donor dan bukti lapangan, persis vonis
  brutal16/17.
