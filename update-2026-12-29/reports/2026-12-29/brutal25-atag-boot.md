# Brutal25 B — Penulis `atag,boot` di LK (xref PIC/GOT) + verifikasi overlay DTBO

30 Des 2026. Offline statis bahan lokal. **Tidak PoC, tidak eksekusi binary
perangkat, tidak flash, tidak sentuh HP, tidak kirim pesan.** Unit brick anonim.
Titik berangkat: brutal24 §5/§8 pengecualian #1 (xref `atag,boot` di LK belum
terpecahkan, nilai recovery hanya inferensi enum) dan §6/§8 #2 (DTBO).
Semua offset = offset file LK kecuali disebut VA/offset lain.

## 0. Vonis ringkas

1. **Pengecualian #1 brutal24 TERTUTUP di level instruksi LK acuan.**
   `atag,boot` ditulis LK sebagai 4 kata mentah
   `{3, 0x41000802, g_boot_mode, storage_type}` (16 B) ke `/chosen`
   oleh `target_atag_boot` `0x3df8` + `fdt_setprop` `0x384d0` dari
   `mt_boot` `0x263bc` (call site `0x26a5a`). Jadi kata yang dibaca
   `tran_otg_probe` sebagai `atag,boot[2]` (brutal24 §3) persis
   `g_boot_mode` LK, bukan tebakan enum.
2. **Recovery ⇒ `g_boot_mode = 2`, tiga jalur instruksi terbukti:**
   (a) BCB misc `boot-recovery`/`boot-fastboot` → `str 2` di `0x237c6`;
   (b) tombol cal/recovery di fungsi keputusan boot `0x37a0` →
   `str 2` di `0x380c` (log `Enable recovery mode` `0x84d94`);
   (c) meta-info preloader magic `PLPL` byte mode `2` disalin apa adanya
   di `0x2368c`. Nilai 2 `!= 0`, jadi syarat `tran_otg_probe`
   brutal24 §3 langkah 6 terpenuhi: probe menulis
   `tran_otg_enable=1` + daftar `otg_ftm`, **asal** node DTBO bind dan
   device `tran,chg_fun` ada (syarat brutal24 §3 langkah 5).
3. **Nuansa fastboot:** boot image unduhan fastboot (`cmd_boot`)
   menimpa `g_boot_mode=0` di `0x2aeb8` sebelum lompat kernel.
   Recovery yang diboot lewat `fastboot boot` karena itu mendapat
   `atag,boot[2]=0` dan host OTG mati; recovery dari partisi/BCB/tombol
   mendapat 2. Ini membedakan dua skenario yang di brutal24 masih satu.
4. **Overlay DTBO terverifikasi tuntas terhadap DTB dasar acuan:**
   59 fragment, semua `target=0xffffffff` di-resolve lewat
   `__fixups__` (46 label, 106 entri, **nol** label hilang dari
   `__symbols__` DTB dasar, **nol** entri menunjuk node/properti
   yang tidak ada), 66 sel `__local_fixups__`, 100 phandle overlay
   unik 1–100. Fragment penentu `fragment@23` target label `odm`
   (`/odm` ada di DTB dasar) memuat `tran_battery`
   (`tran,chg_fun`, `status="okay"`, phandle `0x51`,
   `bootmode` fixup ke label `chosen`) dan `tran_otg`
   (`tran,otg_fun`, tanpa `status`, phandle `0x54`, pinctrl-0..3 =
   phandle lokal `0x35..0x38` = `otg_low/high`, `meta_low/high`
   fragment@24 target `pio`). Tidak ada cacat overlay yang
   menggagalkan bind di acuan.
5. **DTBO a vs b: overlay FDT identik byte-per-byte, beda hanya
   metadata AVB.** a = fingerprint `.../250106V571` (Android 12),
   b = `.../250106V612` (Android 13); 75 byte beda semuanya di
   deskriptor hash/fingerprint AVB sesudah `total_size`, nol byte
   beda di header dt_table maupun FDT overlay. `dump_dtbo_22_atqp.img`
   identik penuh dengan dtbo_a. Jadi pilihan slot a/b tidak mengubah
   rantai OTG di acuan.
6. Yang **tetap** belum terbukti tidak berubah: DTBO/LK/BCB unit brick
   sama dengan acuan atau tidak, keberhasilan probe runtime
   (TCPC/charger/pinctrl), konflik gadget-terikat vs role host.
   Peluang unbrick tidak dinaikkan laporan ini; yang ditutup adalah
   nilai boot-mode dan keutuhan overlay, dua pengecualian brutal24.

## 1. Bahan dan hash (dihitung ulang sesi ini)

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `lk_b_135_88ez.img` | 2.097.152 | `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a` |
| `dump_lk_23_4hr6.bin` | 2.097.152 | identik penuh dengan lk_b di atas |
| `dtbo_a_128_w7xl.img` | 8.388.608 | `501f6dfe8d55af77f6a3507e44d632bf2b1a59e4bade731cc2525ee7ec21b7cf` |
| `dtbo_b_129_6ygo.img` | 8.388.608 | `be529bf58dfb5c671678d5fdd0d2a8f35223ae4586806925bdd1a299e4fe4fbe` |
| `dump_dtbo_22_atqp.img` | 8.388.608 | identik penuh dengan dtbo_a |
| overlay FDT di dalam kedua DTBO | 48.196 | `c9afc285337ea2dd9cdca60a2aef4596ff07514ed7e13544b6ac92fa23f6636b` |
| `vendor_boot_141_inys.img` (V571) | 67.108.864 | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| DTB dasar (di vendor_boot `0x173e040`) | 191.423 | `55f238f32f945f56408b34a99f61368639c30d3cac90f54fdfb3b3f20a223707` |

Semua hash cocok brutal24 §1. LK: header MTK `0x58881688`,
payload `0x1058b4` B di offset `0x200`, load VA `0x48200000`,
VA = `0x48200000 + offset - 0x200`, kode Thumb sampai ±`0x83564`,
rodata sesudahnya, GOT di file `0x10536c` (VA `0x4830516c`),
cert sesudah payload (`0x105ab4`). Global di VA ≥ `0x483058b4`
adalah BSS (nol-init), bukan isi file.

## 2. Metode xref PIC/GOT (kenapa brutal24 meleset, dan koreksinya)

Brutal24 §5 mencari literal-pool VA absolut string dan tidak menemukan
xref. LK ini PIC Thumb: string/global dijangkau
`ldr rX,[pc,#imm]` (literal = offset relatif) lalu `add rX,pc`.
Scan sesi ini atas disassembly Thumb `0x200–0x84000`
(208.574 instruksi, capstone): pola itu menghasilkan 10.725 xref PIC
ke 5.808 target unik, dan target string terverifikasi masuk akal
(mis. `boot-recovery` `0xab138` ← `0x237a4`). Hasil kunci:

- `atag,boot` (string persis satu-satunya di `0xaccfc`; kemunculan
  kedua di `0xace24` adalah `atag,boot_voltage`):
  **satu xref** `ldr r2,[pc]` `0x26a4a` + `add r2,pc` `0x26a52`,
  literal di `0x27124` bernilai `0x862a6`.
- `[%s] g_boot_mode=%d\n` `0xbfd0c`: satu xref `0x57658`.
- Global `g_boot_mode`: GOT slot file `0x1058cc` (offset GOT `0x560`
  dari basis `0x10536c`) berisi VA `0x4830859c` (BSS). VA absolut itu
  hanya muncul sekali di seluruh file, yaitu di slot GOT itu sendiri;
  tidak ada `movw/movt` pembentuk VA tersebut di disassembly.
  Akses ke global hanya lewat dua pola: PIC langsung ke slot
  `0x1058cc` (**16 situs**) dan basis-GOT + literal offset `0x560`
  (**17 situs**). Kedua pola dienumerasi penuh sesi ini; daftar
  penulis/pembaca §4 berasal dari gabungan keduanya. Pengecualian
  kejujuran: disassembly linear bisa desync di jump-table/literal-pool,
  jadi klaimnya "semua penulis yang terjangkau dua pola akses yang
  ada di binary", bukan bukti formal ketiadaan penulis ketiga.

## 3. Penulis `atag,boot`: `target_atag_boot` + `mt_boot`

`target_atag_boot(buf)` di `0x3df8` (satu-satunya pemanggil `0x26a46`):

```
0x3dfa  movw r2,#0x802 ; 0x3e00 movt r2,#0x4100   ; r2=0x41000802
0x3e04  movs r1,#3
0x3e06  str  r2,[r0,#4]        ; buf[1]=0x41000802 (tag)
0x3e0c  str  r1,[r0]           ; buf[0]=3
0x3dfe  ldr  r3,[pc,#0x44]     ; PIC -> GOT slot 0x1058cc
0x3e08  add  r3,pc ; 0x3e0a ldr r3,[r3]   ; r3=&g_boot_mode (0x4830859c)
0x3e10  ldr  r3,[r3]           ; r3=g_boot_mode
0x3e12  str  r3,[r0,#8]        ; buf[2]=g_boot_mode
0x3e14  bl   0x6413c           ; struct info storage
0x3e18  ldr  r2,[r0,#8] ; 0x3e1a ldrb r3,[r2,#0xb]  ; byte tipe storage
0x3e1c  cmp r3,#1 ; 0x3e20 cmp r3,#2   ; selain 1/2 -> buf[3]=0 (0x3e24-0x3e2a)
0x3e3c  str  r3,[r4,#0xc]      ; buf[3]=storage_type
        return buf+0x10        ; panjang 16 B
```

Pemanggil di `mt_boot` `0x263bc` (satu-satunya pemanggil `boot_linux`
`0x28364`, call `0x2836e`; assert file `app/mt_boot/mt_boot.c`):

```
0x2662c ldr r1,="/chosen" (0x83b70) ; 0x26634 bl 0x37dcc (fdt_path_offset)
0x2663a str r3,[sp,#0x20]            ; offset node /chosen
0x26a42 ldr r5,[sp,#0x4c]            ; buffer atag (sp+0xa50, disiapkan 0x264b2)
0x26a46 bl  0x3df8                   ; target_atag_boot -> ujung buffer
0x26a4a ldr r2,="atag,boot" ; 0x26a52 add r2,pc
0x26a54 subs r0,r0,r5                ; panjang = 16
0x26a58 mov r0,fp (fdt) ; r1=[sp,#0x20] ; r3=r5 ; [sp]=16
0x26a5a bl  0x384d0                  ; fdt_setprop(fdt, chosen, "atag,boot", buf, 16)
0x26a5e cmp r0,#0 ; bne 0x26af8       ; gagal -> assert baris 0x4df
```

Catatan byte-order: `fdt_setprop` menyalin 16 B mentah little-endian
(tidak ada byteswap seperti pada `linux,initrd-start` `0x266ae`).
Kernel ARM64 little-endian membaca kata ketiga apa adanya, persis
`ldr w8,[x0,#8]` di `tran_otg_probe` brutal24 §3 — nilainya
`g_boot_mode` tanpa transformasi. Di DTB dasar acuan `/chosen` hanya
berisi `bootargs`, `kaslr-seed`, `phandle`; `atag,boot` memang hanya
ada sesudah LK menulisnya, konsisten brutal24 §6.

## 4. Penulis `g_boot_mode` (VA `0x4830859c`, GOT slot `0x1058cc`)

Fungsi keputusan boot `0x37a0` memegang `r5=&g_boot_mode`
(GOT-offset di `0x37cc`, literal `0x395c`= `0x560`). Sentinel belum
diputuskan = `99` (`0x63`): ditulis `0x38ec`/`0x38fa`, dicek
`0x37e2`/`0x381c`/`0x38c2`/`0x5beac`. Penulis yang ditemukan:

| Nilai | Situs `str` | Konteks terbukti |
|---:|---|---|
| **2** | `0x237c6` | BCB misc: `strcmp "boot-recovery"` (`0x237a4`) atau `"boot-fastboot"` (`0x237b0`) cocok → mode 2, return 1. Fungsi `0x23774`, pemanggil tunggal wrapper `0x4e00`, dipanggil keputusan boot `0x384c`; bila cocok keputusan selesai di situ. |
| **2** | `0x380c` | Keputusan boot: `bl 0x1d474` (deteksi tombol) ≠0, atau jalur cal-key log `[FACTORY] Enable recovery mode` (`0x392e`) lompat ke sini. |
| **2** (atau 1,4,5,6,7,99) | `0x2368c` | Meta-info preloader `0x23638`: magic `0x504c504c` ("PLPL") dan byte mode ∈ {1,2,4,5,6,7,0x63} disalin apa adanya; log `[META] Check meta info from pre-loader` `0xab0b0`. Pemanggil `0x37bc`. |
| 0 | `0x1fd2c` | `is_force_boot` `0x1fcdc`: bypass KPOC → Normal Boot. |
| 0 | `0x1fdc4`, `0x1fdf0` | Deteksi KPOC `0x1fd78`: off-mode-charge mati / age-flag normal. |
| 0 | `0x2a4ee`, `0x2aeb8` | Jalur fastboot (`cmd_boot`/continue, string `[FASTBOOT]` di fungsi yang sama): boot image unduhan = mode normal. |
| 0/1 | `0x394e` | Keputusan boot: factory dimatikan, `str r6` (r6∈{0,1}). |
| 3 | `0x2882e` | SW-reboot (GOT-offset, sesudah cek `g_boot_mode==99` `0x287ec`). |
| 4 | `0x38b4` | Factory key, log `Enable factory mode` `0x84d4c`. |
| 7 | `0x1d272` | Alarm RTC (perbandingan waktu power-on di fungsi yang sama). |
| 8 | `0x1fe06` | KPOC: age-flag power-off charge, log `[tran] check age flag enter poweroff charge boot` `0xa8478`. |
| 9 | `0x576a8` | `check_low_battery` `0x57640`: bila mode ∈ {8,2} dan baterai ≤ CLV → LPOC 9, log `Kernel Low Battery Power Off Charging Mode` `0xbfd24`. Tetap `!=0`. |
| 90/91 | `0x76338`, `0x76374` | Mode test `0x5a`/`0x5b` (setter kecil di `0x76320`/`0x7635c`, ikut menulis byte flag struct lain). |
| 99 | `0x38ec`, `0x38fa` | Sentinel belum diputuskan (lihat atas). |

Pembaca penegas semantik: `0x26b8` mode 1 → log `=> META MODE`;
`0x27b6` mode 8/9 → `kernel_charging_boot`; `0x3784` mode ∈ {1,4,5,6}
→ return 1 (kelas factory/meta, cocok mask brutal24 §5);
`0x4474` switch `mode-1` untuk string `androidboot.mode`;
`0x57648` cetak `g_boot_mode=%d` lalu cek {8,2};
`0x26500` di `mt_boot` sendiri membaca mode untuk jalur OTA
(`[SEC] OTA Boot Success In Boot Mode %d` `0x26ad0`, mode 2 diperlakukan
khusus `0x269dc`). Enum brutal24 §5 (0 normal, 1 meta, 2 recovery,
3 sw-reboot, 4 factory, 5 advmeta, 6 ate, 7 alarm, 8 KPOC, 9 LPOC)
kini terbukti dari penulis LK-nya sendiri untuk 0,2,3,4,7,8,9;
1/5/6 hanya terbukti sebagai nilai meta-info yang diterima dan kelas
pembaca di atas.

Urutan: keputusan `0x37a0` (termasuk BCB/tombol/meta/KPOC `0x390e`)
berjalan jauh sebelum `boot_linux` `0x28364` → `mt_boot` `0x263bc` →
tulis `atag,boot` `0x26a5a`. Tidak ada penulis 0 di jalur boot partisi
recovery; penulis 0 hanya di jalur fastboot/KPOC-bypass/normal di atas.

## 5. Verifikasi overlay DTBO terhadap DTB dasar

Header dt_table kedua DTBO identik: magic `0xd7b7ab1e`,
`total_size=48260`, header 32, 1 entry (ukuran 32, offset 32),
entry `dt_size=48196`, `dt_offset=64`, `id=rev=custom=0`,
`page_size=2048`, `version=0`. Sesudah `total_size` ada cert MTK +
deskriptor AVB hash (string `avbtool 1.2.0` a / `1.3.0` b di
`0xd080`, fingerprint di `0xd20b`, footer AVB di ujung partisi
`0x7fffe3`). Beda a–b = 75 byte, semuanya di wilayah AVB itu;
header + FDT overlay nol beda.

FDT overlay: magic `0xd00dfeed`, `totalsize=48196` (= `dt_size`
persis), struct `56+39792`, strings `39848+8348`, versi 17/16,
313 node, parse berakhir persis di ujung struct block.
DTB dasar vendor_boot: wrapper dt_table `total=191487`, entry
`dt_size=191423` di `+0x40`; FDT `totalsize=191423`, 934 node,
`model="MT6833"`, 495 simbol, 495 phandle (1–`0x1ef`).

Hasil cek silang overlay↔dasar (parser FDT sesi ini):

- 59 fragment (`fragment@0..58`), semua `target=<0xffffffff>`
  placeholder yang diisi `__fixups__`; tidak ada `target-path`.
- `__fixups__`: 46 label, 106 entri `path:prop:offset`. Semua 46
  label ada di `__symbols__` DTB dasar; semua 106 entri menunjuk
  node+properti overlay yang ada dan offset di dalam properti itu.
  Nol fixup yatim.
- `__local_fixups__`: 66 sel di 28 node, termasuk
  `fragment@23/__overlay__/tran_otg` `pinctrl-0..3` offset 0.
- 100 phandle overlay unik (1–100, nol duplikat); tumpang tindih
  nilai dengan phandle dasar memang normal — `ufdt_apply_overlay`
  LK (string/xref `0xb413c`, pemakai `dtb_overlay` `0x2c166`,
  `prepare_kernel_dtb` `0xafa20`, `parse_dtbo_tbl` `0x2c58e`,
  `load_dtbo_buffer_by_name` `0x2c6fa`, nama `dtbo_a`/`dtbo_b`
  `0xaf484`/`0xaf9d0`) menggeser phandle lokal via local-fixups.
- Fragment penentu OTG: `fragment@23` target label `odm` → `/odm`;
  isinya `tran_battery` (`tran,chg_fun`, `status="okay"`,
  phandle `0x51`, `bootmode` fixup label `chosen`),
  `tran_battery_aging`, `pd_adapter`, `tran_otg` (`tran,otg_fun`,
  tanpa `status` = okay, phandle `0x54`, hanya properti fitur
  `support_otg_dcp`, `pinctrl-names` 4 nama),
  `tran_auto_test`. `fragment@24` target `pio` → `/pinctrl`
  menyediakan `otg_low/high` (phandle `0x35`/`0x36`) dan
  `meta_low/high` (`0x37`/`0x38`) yang dirujuk pinctrl tran_otg.
  `fragment@25` target `extcon_usb` → `/extcon_usb` menimpa
  `compatible/status` dan menambah `charger`+`bootmode` fixup.
  `fragment@0` target `chosen` overlay-nya kosong — tidak
  menimpa/menghapus apa pun di `/chosen`, jadi `atag,boot` yang
  ditulis LK sesudah overlay tidak konflik dengan overlay.
- Simbol overlay relevan ada: `tran_battery`, `tran_otg`,
  `gpio_otg_low/high`, `gpio_meta_low/high` di `__symbols__` overlay.

Kesimpulan DTBO: di acuan V571 (vendor_boot+dtbo_a) maupun campuran
V612 (dtbo_b, overlay sama), overlay utuh dan semua rujukan
ter-resolve; kedua node penentu probe brutal24 §3 ada, berstatus
okay, dan pinctrl-nya terhubung. Kegagalan bind hanya bisa datang
dari DTBO unit yang beda/rusak atau `ufdt_apply_overlay` gagal di
perangkat — bukan dari cacat bahan acuan.

## 6. Vonis akhir dan pengecualian

Klaim sah: **rantai `g_boot_mode → atag,boot[2] → tran_otg_enable`
tertutup sampai instruksi pada acuan LK+DTBO+vendor_boot di §1.**
Recovery partisi (BCB/tombol/meta) memberi `atag,boot[2]=2`,
`tran_otg_probe` menulis `enable=1` bila DTBO bind dan
`tran,chg_fun` ditemukan; overlay acuan terbukti menyediakan
keduanya dan ter-resolve penuh terhadap DTB dasar acuan.
Brutal24 pengecualian #1 gugur; #2 menyempit jadi soal kesamaan
unit, bukan keutuhan bahan.

Pengecualian eksplisit yang bertahan:

1. Kesamaan LK/DTBO/BCB unit brick dengan acuan tidak diketahui;
   BCB `boot-recovery` di unit adalah state, bukan bahan.
2. `fastboot boot` image recovery memberi mode 0 (`0x2aeb8`) —
   host mati di skenario itu, terbukti instruksi, jangan dicampur
   dengan boot recovery partisi.
3. Probe runtime (TCPC, charger psy, pinctrl), perilaku CC/ID,
   dan konflik gadget-terikat vs role host belum diuji perangkat
   (brutal24 §8 #3–4 bertahan utuh).
4. Enumerasi penulis `g_boot_mode` berbasis dua pola akses yang ada
   di binary (PIC slot GOT + basis-GOT offset `0x560`); penulis
   lewat pointer terhitung tidak teramati dan VA absolut global
   hanya ada di slot GOT, tetapi itu bukan bukti formal ketiadaan.
5. Laporan ini tidak menaikkan peluang unbrick dan tidak menyusun
   langkah eksploitasi; penentu berikutnya tetap observasi
   perangkat nyata (log `chg_commn boot mode = 2` /
   `otg enabled,turn on vbus when boot on!`) atau state unit brick.
