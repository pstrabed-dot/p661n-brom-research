# Brutal5 sudut 3: preloader sebagai pintu reset ke BROM — P661N, 29 Des 2026

Offline saja. HP tidak disentuh, tidak ada uji perangkat. Pemilik unit
brick dianonimkan. Bahan: `preloader_b_143_8ysh.img` 4.194.304 B,
SHA-256 `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(diverifikasi ulang sesi ini), VA = file + 0x1FFF10, Thumb-2 Capstone
sendiri. Acuan ledger: brutal4-gabungan-29des.md,
brutal3-gabungan-29des.md, brutal3-pmic-0xc7.md,
brutal4-pmic-rail-ufs.md, brutal-bootmisc-permanent-disable.md,
gerbang-rstcon-lk.md, timing-assert.md, fuzz-preloader-protokol.md,
alternatif-praauth-slot.md (folder sama).

Ledger mati yang TIDAK dibuka lagi: combo tombol, crash preloader
(assert reboot ke preloader), Force-BROM bersyarat, BOOT_MISC0
praktis mati (dua gerbang), DA2-FIFO mati. Tugas sudut ini: apakah
ada urutan reset+state dari dalam sesi preloader yang membuat
BootROM berikutnya parkir 0x0003 cmd-enabled.

## Vonis ringkas

**Tidak ada urutan baru yang hidup. Keyakinan tinggi (±90%).**
Semua jalur reset preloader terpetakan di bawah bermuara ke salah
satu dari tiga hasil: (1) boot normal ulang → header preloader
terbaca → GFH permanent-disable `0xc975e033` mengunci, flag
BOOT_MISC0 tidak pernah dibaca (brutal-bootmisc) → parkir 0x2000;
(2) power-off PMIC → bangun lagi sebagai charger/pwrkey boot →
hasil (1); (3) hang dengan WDT di-kick terus → tidak reset sama
sekali. Satu-satunya state yang mengubah keputusan BootROM adalah
header preloader tidak terbaca, dan satu-satunya tuas host ke sana
tetap hipotesis rail UFS PMIC (brutal4: lemah, donor-only, panel
1–7%). Reset hanyalah pemicu hipotesis itu, bukan pintu sendiri:
pilihan jenis reset (SWRST vs WDT-timeout vs PWRHOLD) hanya
menentukan apakah setting rail bertahan (gerbang G2 brutal4),
tidak menciptakan BROM.

Temuan pemetaan baru sesi ini (bukan jalur baru):
- Cmd host **0x95 = reset SWRST terkendali** sesudah tulis flag
  dramtest ke proinfo; arg reset=1 menyetel latch bit13
  `0x10007024`. Ini reset host paling bersih yang ada, dan tetap
  bermuara hasil (1).
- Power-off bawaan menulis RTC_BBPU `0x588=0x4301/0x4309(+4)`
  sebelum PWRHOLD=0 — state persistennya klasifikasi boot, bukan
  mode download.
- WDT **dikonfigurasi preloader sendiri** (mode_config + LENGTH
  0x5008), bukan murni warisan BROM; enable-nya bersyarat string
  cmdline. Host bisa menulis seluruh blok WDT via whitelist,
  termasuk EXRST_EN dan latch 0x10007024 — tetapi tidak ada
  kombinasi bit yang menyentuh keputusan USBDL BootROM.
- `mtk_set_boot_mode(0,0)` sebelum jump DA/LK menyetel RST_CON|=1
  dan menulis BOOT_MISC0=0x444CFFFC. Retention jadi aktif hanya
  sesudah serah kendali, saat host sudah kehilangan protokol
  preloader; nilai yang tertahan pun bit0=0 (ditolak BootROM).

## 1. Peta semua jalur reset/power-off/hang preloader

Label: [KODE] disassembly binary ini sesi ini, [LEDGER] laporan
folder ini, [INFER] inferensi.

### 1.1 Reset software SoC (WDT_SWRST) — tiga pemicu host, satu mesin

Mesin reset tunggal `0x245890(arg)` [KODE]: kick RESTART
`0x10007008=0x1971` (0x2458a2), `bl 0x245840`, MODE `0x10007000`
bic 0x58, orr key 0x22000000 **dan bit2 EXRST_EN selalu**
(0x2458c2/0x2458d0), delay 100 (0x2458ec), SWRST
`0x10007014=0x1209` (0x2458f4). Arg≠0: latch `0x10007024|=0x2000`
bit13 ditulis balik (0x2458c6/0x2458e2); arg=0: tanpa latch,
ekstra `bl 0x2399e8`. Wrapper `0x2459cc` print + reset + hang
`b 0x2459de`. Pemanggil BL tunggal wrapper: `0x208922` — handler
cmd 0x95 (scan BL linear sesi ini: tepat 1).

| Pemicu | Bukti | State yang dibawa reset | Hasil BootROM |
|---|---|---|---|
| Cmd **0x95** host | dispatcher cmp 0x95 0x208a48 → 0x2088f4: baca proinfo 0x234 B, byte+0xc=4 ("dram" flag [LEDGER fuzz-protokol §3]), tulis balik proinfo 0x24b06c, `movs r0,#1; bl 0x2459cc` 0x208920 | proinfo dramtest persisten (storage!), latch bit13 0x10007024, EXRST_EN=1 | Header terbaca → 0x2000. Flag dramtest bukan mode download; efek boot berikutnya kelas DRAM test [INFER], bukan BROM |
| Tulis langsung SWRST via whitelist memori (cmd 0xd4/0xa1 ke 0x10007014=0x1209) | whitelist read+write 0x10007000 len 0x1000 [LEDGER §4, tabel file 0x688d0] | Host bebas atur MODE dulu: EXRST_EN 0/1, EN, latch 0x10007024 (di dalam whitelist), LENGTH | Sama 0x2000; EXRST_EN=0 hanya mengubah sinyal ke PMIC (relevan G2 rail, §2) |
| Tulis BOOT_MISC0=0x444CFFFD (whitelist 0x1001a080 len 4) + SWRST di atas | whitelist [LEDGER]; RST_CON 0x1001a108 di luar whitelist | Flag kemungkinan hilang (RST_CON bit0 tak terbukti setel, gerbang-rstcon) | Kalaupun tertahan: permanent-disable melompati pembacaan flag [LEDGER brutal-bootmisc, 4 dump BootROM]. **Mati dua gerbang, tidak dibuka** |

Catatan latch 0x10007024 bit13: pembacanya `0x245990` — bila
status WDT tersimpan nonzero, bit13 membedakan return 2 vs 1
(0x2459a6 tst 0x2000); konsumen 0x236dfa/0x236e12 mengklasifikasi
boot-reason r5=3 vs 4, print saja sejauh terpetakan [KODE].
Klasifikasi, bukan mode. Host bisa menyetel/menghapus latch ini
via whitelist sebelum reset apa pun — efeknya hanya label
boot-reason boot berikutnya. **Bukan pintu.**

### 1.2 WDT timeout (warisan + konfigurasi preloader)

- Konfigurasi: `0x2457bc(a,b,c)` menulis MODE key 0x22000000;
  c=1 → orr 0x31 (EN bit0 + bit4/5), c≠1 → bic EN orr 0x30;
  b=1 → bic bit1 orr 0xc (EXRST bit2+bit3), b≠1 → bic 0xa orr 4;
  a=1 → orr 0x40, a≠1 → bic 0x40 [KODE 0x2457ca–0x245808].
  Init memanggil (0,0,0) lalu LENGTH `0x5008`, lalu bersyarat
  string cmdline char '1' → (1,1,1)+kick (0x245f02–0x245f7e);
  jalur init lain 0x246080: (0,0,0), LENGTH 0x5000/0x5008,
  (1,1,1)+kick, dan char '0' → disable `0x245940` (bic EN)
  0x2460fa [KODE]. Jadi timeout/enable runtime **ditentukan
  preloader+cmdline**, bukan murni warisan BROM; nilai persis
  detik dari LENGTH 0x5008 tidak didekode sesi ini [INFER: kelas
  puluhan detik dari pola MTK, tidak diklaim].
- Kick: `0x245970` RESTART=0x1971; wrapper 0x2358cc/0x2358d0
  keduanya `b.w 0x245970` [KODE]. Loop enum, loop protokol,
  fatal-handler awal meng-kick; assert handler + hang akhir
  tidak [LEDGER timing-assert §5, diverifikasi fatal 0x235dd4:
  loop 3× delay 0x1388=5000 ms + kick 0x235e08, lalu hang
  0x235e18 tanpa kick].
- Host bisa memaksa timeout: tulis LENGTH kecil + MODE EN=1 via
  whitelist lalu berhenti meng-kick — tetapi loop protokol
  meng-kick tiap iterasi (0x2089fc), jadi host harus keluar dari
  loop dulu (disconnect) atau LENGTH lebih pendek dari interval
  kick loop. Hasilnya reset kelas WDT: boot-reason WDT di PMIC
  (TOP_RST_STATUS) + SoC, header terbaca → 0x2000. **Mati
  sebagai pintu; hidup hanya sebagai varian pemicu G2 rail**
  (EXRST_EN bisa di-clear host sebelum timeout — beda dari
  mesin 0x245890 yang selalu menyetelnya).
- Assert/error path: 47 caller assert 0x23604c → fatal 0x235dd4
  → hang → WDT reset (bila enable) → boot ulang → assert lagi.
  Siklus ini persis ledger mati "crash preloader reboot ke
  preloader". State antar-siklus: hanya misc retry (§1.5) dan
  expdb/log. Tidak ada akumulasi menuju BROM: BootROM tidak
  menghitung crash preloader [INFER kuat dari pola 4 dump:
  keputusan hanya efuse+GFH+flag]. **Mati, keyakinan tinggi.**

### 1.3 PMIC: PWRHOLD, cmd 0x80, 0xc6/0xc7, long-press, 2sec, RTC

- Power-off bawaan `0x23bb54` [KODE sesi ini]: tulis RTC_BBPU
  PMIC reg 0x588 = 0x4301 atau 0x4309 (bit3 dari status
  0x237bdc), +4 bila status 0x237be8 nonzero, via pmic write
  0x238f6a (0x23bbb8–0x23bbbe); lalu PWRHOLD(0) `bl 0x237c64`
  0x23bbcc; hang loop. Pemanggil: cmd 0x80 (0x208d92, sesudah
  loop tunggu charger lepas + kick), enum power-key skip
  (0x227fb0), boot-reason path (0x236eda) — scan BL: tepat 3.
  BBPU persisten selama VRTC: klasifikasi/wake, bukan USBDL.
- Cmd **0x80** [KODE 0x208d6a]: send16 0, delay 100, loop
  kick+cek power 0x23598a; charger lepas → power-off di atas;
  charger tetap → loop selamanya (kick terus, tidak reset).
  Bukan reset AP [LEDGER brutal4 koreksi, terkonfirmasi].
- Cmd **0xc6/0xc7** [LEDGER brutal3 §1]: tulis PMIC MT6359 apa
  pun tanpa whitelist. Tuas resetnya: PWRHOLD 0xa08 bit0=0
  (power-cycle penuh, PSEQ ulang, rail pulih → 0x2000),
  TOP_RST_MISC 0x14a/0x14c/0x14e (WDTRSTB_EN/MODE/DEB —
  konfigurasi penerimaan reset AP oleh PMIC), STRUP_CON12
  0xa12 + unlock 0xa3a=0x4729 (long-press/smart-reset),
  SYSTEM_INFO_CON0 0xd9a bit0 (flag 2sec-reboot), RTC
  SPAR/BBPU/alarm 0x588/0x5b8/0x5ba, rail VEMC/VUFS (§2).
  Semua kecuali rail: klasifikasi/konfigurasi reset.
  Boot-reason hasil (2sec/WDT/RTC/charger/pwrkey) dibaca
  check-boot untuk label + keputusan KPOC/power-off, tidak
  ada cabang boot-reason → download/BROM terpetakan di
  preloader [KODE konsumen 0x236d80–0x236ee0 + LEDGER
  brutal3 §3.2]. **Mati sebagai pintu, keyakinan tinggi;
  hidup sebagai retry/power-cycle.**
- Long-press pwrkey hardware PMIC: reset paksa kelas
  PWRHOLD/PSEQ [INFER perilaku keluarga]; hasil 0x2000.
  Mengkonfigurasi ulang long-press via 0xa12/0x14a hanya
  mengubah durasi/mode reset paksa itu.

### 1.4 BOOT_MISC0/RST_CON — satu-satunya penulis, dan jebakan urutan

`mtk_set_boot_mode(mode,timeout)` 0x2358d4 [KODE]: timeout=0 →
field 0x3fff; nilai = 0x444C0000 | (field<<2 & 0xfffc) |
(mode?1:0); unlock MISC_LOCK 0x1001a100=0xad98, RST_CON
0x1001a108|=1, relock, tulis BOOT_MISC0 0x1001a080. Scan BL
sesi ini: tepat 3 pemanggil — jump DA 0x22ae48 (mode 0),
jump LK 0x22aeaa (mode 0), 0x23c99a di wrapper 0x23c996
(set_boot_mode(x,x) + print + pmic_write_field reg 0xa0a;
wrapper ini nol pemanggil BL — mungkin tabel pointer,
tidak terjangkau host sejauh terpetakan). Konsekuensi urutan yang belum
dinyatakan eksplisit di ledger:

1. Selama sesi protokol host, RST_CON belum disetel siapa pun
   (init tidak memanggilnya) → tulis flag host tidak tertahan
   [LEDGER gerbang a, condong gagal].
2. Sesudah jump DA/LK, RST_CON=1 tertahan tetapi BOOT_MISC0=
   0x444CFFFC (bit0=0, ditolak BootROM) dan protokol preloader
   sudah serah kendali — host tidak bisa lagi menulis flag
   lewat whitelist preloader. DA pra-SLA tidak memberi tulis
   bebas [LEDGER DA2-FIFO mati]; LK tidak menulis
   BOOT_MISC0/RST_CON sama sekali [LEDGER gerbang-rstcon,
   scan LK nol penulis].
3. Kalaupun flag tertahan sempurna: gerbang b permanent-
   disable membuat BootROM tidak membacanya selama header
   terbaca. **Urutan reset+flag tidak ada yang lolos dua
   gerbang sekaligus. Mati, keyakinan tinggi ±90–95%**
   (sisa: dump BootROM MT6833 tidak ada).

### 1.5 Misc/slot retry — satu-satunya state storage yang berubah sendiri

Pemilih slot 0x205fc8 tiap boot sebelum handshake [LEDGER
alternatif-praauth-slot §3]: successful=1 → retry tidak pernah
berkurang; successful=0 & retry>0 → decrement + tulis misc,
slot sama; successful=0 & retry=0 → mark unbootable, pindah
slot sebelah boot ini juga; kedua prioritas 0 → boot_mode=2
(meta). Jadi reset berulang (jenis apa pun: 0x95, PWRHOLD,
WDT, long-press) **hanya** berguna bila successful slot aktif
=0 dan slot sebelah sehat — jumlah boot = retry+1. Ini jalur
slot, bukan BROM: slot sebelah pun boot lewat preloader LU
yang sama (bBootLunEn tidak berubah oleh retry misc [LEDGER
brom-fallback]), header tetap terbaca, permanent-disable tetap
mengunci. Koreksi atas brutal3 §vonis-1 ("retry hanya berkurang
bila LK jalan"): decrement terjadi di preloader platform_init
sebelum handshake, LK tidak perlu jalan — power-cycle preloader
saja cukup menghabiskan retry. Syarat successful=0 tetap
gerbangnya dan belum terukur di unit brick.

### 1.6 Mode download lain: META/FACTORY/FASTBOOT/fast_meta/3keys

Parser string 0x22a854 dalam jendela handshake [LEDGER
fuzz-protokol §2]: METAMETA→mode 1 (tran_meta_auth +
forbidden), FACTFACT→4, ADVEMETA/AT+NBOOT→5, FACTORYM→6,
FASTBOOT→99 tanpa auth/forbidden. Semua hanya menulis global
boot-mode untuk LK (GOT 0x26988c→0x2744e8), lalu handshake
tunggu disconnect maks 1000 ms, main lanjut memuat
SSPM/TEE/LK. Tidak ada reset di jalur ini; mode tidak
persisten melewati reset (global SRAM, ditulis ulang tiap
boot; fast_meta proinfo/efuse dan 3keys GPIO adalah input
fisik/proinfo, bukan state reset). Bila LK tidak tercapai
(lk/sspm/mcupm/logo slot aktif korup [LEDGER brutal4 sudut 3])
mode apa pun mati di assert/hang §1.2. **Tidak ada mode yang
berujung BROM; META/FACTORY bukan download BROM.** DA1
cmd_shutdown fastboot = reboot ke LK fastboot [LEDGER
alternatif-praauth-slot], kelas hasil (1).

### 1.7 USB disconnect / timeout 2500 ms / enum 8000 ms

- Enum 8000 ms (0x227f20) + handshake 2500 ms (0x227f24)
  [KODE]: timeout → return ke main → load SSPM/TEE/LK →
  assert/hang/WDT §1.2. Disconnect selama enum: cek
  charger/pwrkey tiap detik (0x227f98–0x227fb4) → power-off
  §1.3 atau lanjut enum. Tidak ada reset khusus disconnect.
- Di dalam loop protokol: **tidak ada timeout**, kick tiap
  iterasi (0x2089fc), byte tak dikenal diabaikan, gagal baca
  = nilai 0 [LEDGER fuzz-protokol §3]. Disconnect host di
  tengah sesi → parkir loop kick selamanya (atau blokir di
  recv USB stack [INFER]), WDT tidak pernah timeout karena
  di-kick. Ini anti-reset: sesi yang ditinggal tidak
  mengembalikan unit ke boot normal tanpa power-cycle fisik/
  PMIC dari sesi lain — dan tidak menuju BROM.
- Sesudah callback mode sukses: tunggu disconnect maks
  1000 ms lalu boot lanjut [LEDGER]. Disconnect adalah
  syarat lanjut boot, bukan pemicu reset.

### 1.8 DA jump gagal / DA crash

- D7 send DA: len>0x400000 assert download.c:0x22a
  (0x208bda); verifikasi gagal → memset DA 0 + assert
  0x257 → fatal §1.2 → WDT reset → 0x2000 [LEDGER
  fuzz-protokol §3/§6]. Assert di dalam sesi host adalah
  satu-satunya cara host memicu siklus assert-reset, dan
  hasilnya ledger mati yang sama.
- D5 jump tanpa flag verified: status 0x7024, tanpa reset,
  sesi lanjut. D5 sukses: set_boot_mode(0,0) + jump tetap
  0x40200000 (0x22ae30) — sesudah ini reset apa pun dari DA
  (cmd_shutdown, WDT, crash DA) bermuara boot normal 0x2000
  dengan BOOT_MISC0=0x444CFFFC tertahan (§1.4 butir 2).
  Crash DA tidak menulis state BootROM apa pun [INFER:
  DA berjalan di DRAM, storage hanya lewat SLA].

## 2. Satu-satunya urutan reset+state yang belum mati: rail UFS

Reset menjadi relevan hanya sebagai pemicu hipotesis rail
brutal4 (VEMC 0x1cb8 + VUFS 0x1d98 clear EN via 0xc7, lalu
reset AP tanpa PSEQ PMIC, header tak terbaca, GFH NULL,
parkir BROM bila efuse cmd-disable tidak mengunci). Sudut ini
menambah pemetaan pemicu resetnya, tanpa mengubah vonis
lemah donor-only (panel 1–7%, bukan 10–25%):

| Pemicu reset sesudah rail dimatikan | EXRST ke PMIC | Persistensi rail (G2) |
|---|---|---|
| PWRHOLD=0 / cmd 0x80 / long-press | PSEQ penuh | Mati: rail pulih, 0x2000 [LEDGER brutal4 G2] |
| Cmd 0x95 / mesin 0x245890 | EXRST_EN=1 selalu + latch bit13 | Terlemah: reset memang dirancang memberi sinyal eksternal ke PMIC; WDTRSTB_EN PMIC (0x14a bit0, diset pmic_wdt_set) menerima-nya |
| SWRST langsung via whitelist, MODE EXRST_EN di-clear host dulu, + clear WDTRSTB_EN via 0x14e=0x0001 | Dinetralkan sejauh bit terpetakan | Kandidat terbaik di kertas; tetap belum terbukti SYSRSTB/PSEQ tidak jalan [LEDGER brutal4 §4 butir 4] |
| WDT timeout host-atur (LENGTH pendek, EXRST_EN=0) | Sama seperti di atas | Sama; tambahan risiko kick loop protokol (§1.2) |
| Assert paksa via D7 gagal | MODE apa adanya saat itu (EXRST dari init (1,1,1) bila enable) | Buruk + tak terkendali; jangan |

Tidak ada pemicu kelima. Perbedaan antar-pemicu hanya di G2;
G1 (clear EN memutus rail fisik) dan G3 (BootROM parkir
cmd-enabled, efuse) tidak disentuh pilihan reset.

## 3. Tabel vonis per jalur

| Jalur | Vonis ke BROM 0x0003 | Keyakinan | Bukti kunci |
|---|---|---|---|
| Cmd 0x95 SWRST + proinfo dramtest | Mati (reset bersih, hasil 0x2000) | Tinggi | 0x2088f4, 0x245890, latch 0x10007024 bit13 |
| SWRST/WDT-timeout via whitelist WDT | Mati sendiri; varian pemicu rail terbaik | Tinggi / G2 belum terbukti | whitelist 0x10007000+0x1000; MODE 0x2457bc |
| WDT timeout warisan/assert/hang | Mati (siklus preloader) | Tinggi | fatal 0x235dd4, hang 0x235e18, 47 assert |
| PMIC PWRHOLD/cmd 0x80/power-off BBPU | Mati (power-cycle) | Tinggi | 0x23bb54 BBPU 0x588, 0x237c64 |
| PMIC 0xc7 boot-reason/2sec/RTC/long-press | Mati (klasifikasi) | Tinggi | brutal3 §3; konsumen 0x236dfa |
| BOOT_MISC0 flag + reset urutan apa pun | Mati dua gerbang | Tinggi ±90–95% | 0x2358d4 pemanggil 3; permanent-disable |
| Misc retry reset berulang | Bukan BROM; slot bersyarat successful=0 | Tinggi kode, data unit tak tahu | 0x205fc8 [LEDGER]; koreksi LK-tak-perlu-jalan |
| META/FACTORY/FASTBOOT/fast_meta/3keys | Mati (mode LK, tak persisten) | Tinggi | 0x22a854 mode 1/4/5/6/99 |
| USB disconnect/timeout 2500/8000 | Mati (lanjut boot / parkir kick) | Tinggi | 0x227ee4; loop 0x2089fc tanpa timeout |
| DA jump/verifikasi gagal, crash DA | Mati (assert-siklus / status) | Tinggi | D7 assert 0x208bda; D5 0x22ae30 |
| Rail UFS + reset AP tanpa EXRST | Bersyarat lemah, donor-only | Panel 1–7% gabungan | brutal4 G1–G3; §2 tabel pemicu |

## 4. Pengecualian / belum terpetakan

- Dump BootROM MT6833 tidak ada: gerbang permanent-disable
  dan fallback header-hilang adalah ekstrapolasi 4 SoC
  [LEDGER]. Efuse BROM cmd-disable P661N tak diketahui.
- Nilai detik LENGTH WDT 0x5008 dan syarat cmdline char
  '1'/'0' di unit brick tidak terukur; enable WDT runtime
  unit brick belum terbukti (assert-hang bisa parkir
  selamanya bila disable).
- Arti bit13 latch 0x10007024 dan bit4/5/6 MODE WDT di luar
  EN/EXRST tidak dinamai datasheet publik sesi ini; hanya
  perilaku kode yang diklaim.
- Build preloader unit brick belum diverifikasi; misc/
  proinfo/expdb unit brick nol data. Successful/retry slot
  aktif belum terukur — satu-satunya angka yang bisa
  mengubah nilai reset-berulang (§1.5).
- Perilaku recv USB stack saat disconnect di tengah protokol
  (blokir vs return 0) tidak dibedah; dua-duanya anti-reset.

## 5. Akibat praktis

1. Jangan korbankan sesi Phoenix untuk uji reset: semua reset
   yang bisa dipicu host (0x95, SWRST whitelist, 0x80,
   PWRHOLD via 0xc7) diramalkan kode kembali 0x2000 atau mati
   sampai charger/pwrkey. Nilai informasinya nol kecuali
   sebagai pemicu rail donor.
2. Reset berulang untuk retry slot hanya masuk akal sesudah
   capture, dan hanya bila ada bukti successful=0; tanpa itu
   ia menghabiskan sesi tanpa mengubah state.
3. Bila donor rail diuji kelak: pemicu yang benar di kertas
   adalah SWRST whitelist dengan EXRST_EN + WDTRSTB_EN
   di-clear, bukan cmd 0x95/PWRHOLD/assert. Urutan lengkap
   dan risiko tetap milik brutal4-pmic-rail-ufs.md §6–7.
