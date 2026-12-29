# Brutal-2 sudut 3: sisir ulang cakupan permukaan 99% — P661N, 29 Des 2026

Offline murni, HP tidak disentuh, tanpa PoC/payload/uji perangkat.
Unit acuan: Itel P55 5G P661N MT6833, preloader PID 0x2000 config 0x5,
UBL off, DA2 SLA internal. Bahan: `preloader_b_143_8ysh.img`
(build 20250106-150845, VA=file+0x1FFF10), `MT6833_2.bin`
(DA1 off 14812 len 334360 VA=off+0x200000; DA2 off 349172 len 421980
VA=0x40000000+off). Laporan bedah-29des dibaca ulang; audit cepat baru
di §3 (USB bawah DA2) dengan disassembly Capstone Thumb-2 sendiri.

Status: **TT**=tertutup terbukti (disassembly/enumerasi), **TI**=
tertutup inferensi (parameter tetap/desain/ekstrapolasi), **BT**=
belum tercover, **H**=hidup (cacat/jalur nyata, eksploitasi belum
terbukti penuh). Standar 99%: pengecualian eksplisit di §4, tidak ada
klaim 100%.

Koreksi kronologi penting: `peta-permukaan-final` dan vonis "clamp"
di `audit-usb-endpoint-preloader`/`brutal-preloader-takterpetakan`
sudah **ditimpa** `audit-txwin`+`txwin-layout-ram` (clamp itu jalur
TX 0x2443d0, RX tanpa clamp). Tabel di bawah memakai vonis terbaru.

## 1. Tabel cakupan semua permukaan terjangkau host

### A. Preloader (sebelum DA, tanpa auth apa pun)

| # | Permukaan | Status | Bukti laporan |
|---|---|---|---|
| A1 | Handshake 2500 ms + parser string mode (FASTBOOT/meta) 0x227ee4/0x22a854 | TT (meta digerbang tran_meta_auth; FASTBOOT meneruskan ke LK, lihat E1) | fuzz-preloader-protokol §1–2 |
| A2 | usbdl dispatcher 0x208930, semua cmd terenumerasi rantai cmp | TT | fuzz-preloader-protokol §3 |
| A3 | Validator memori READ/WRITE16/32: whitelist WDT 0x10007000/0x1000 + 0x1001a080/4, SRAM read-only; overflow/alignment dicek | TT (+model Python 10 kasus tepi) | fuzz-preloader-protokol §4–5 |
| A4 | Send DA D7 + verifikasi sig 0x100, alamat/jump tetap 0x40200000, DA-verify aktif tipe sec 0x11 | TT | fuzz-preloader-protokol §6; brutal-preloader §4.2 |
| A5 | **RX bulk/EP0 tanpa clamp kapasitas URB 0x400, offset akumulatif (TXWIN)**; menimpa EP0 +0x424, TX +0x964 (pointer+len) | **H** — tulis terkendali host pre-auth terbukti layout; rantai TX-redirect/kontrol aliran belum terbukti | audit-txwin; txwin-layout-ram |
| A6 | Control-transfer standard+CDC 0x20–0x23, vendor/reserved stall; SET_CONFIGURATION nilai diabaikan; SET_LINE_CODING data tak diparse | TT (di luar A5) | audit-usb-endpoint; brutal-preloader §4.3 |
| A7 | Ring tty USB: write wrap persis end, count bisa >kapasitas (data tertimpa, bukan OOB) | TT | brutal-preloader §4.4 |
| A8 | tran_meta_auth 0x23e4dc: panjang tetap; OOB **read** %s atas buffer host 9B tanpa NUL → log UART saja | TT cacat, dampak rendah, bukan jalur | brutal-preloader §4.1 |
| A9 | **PMIC cmd 0xc6/0xc7: read/write reg PMIC 16-bit apa pun tanpa whitelist** 0x2379f8/0x237a38 | **BT efeknya** — parsing TT, peta reg berbahaya (reset/power/charger/RTC/boot-reason) belum diaudit; laporan protokol sendiri menandai "tidak tahu" | fuzz-preloader-protokol §3, §7 |
| A10 | cmd 0x95 dramtest proinfo (tulis tetap internal+reset), 0x80 reset/WDT, chipid/socid/target-config | TT | fuzz-preloader-protokol §3; brutal-preloader §3 |
| A11 | printf/libc di closure host depth≤3: format internal, panjang konstanta/ter-clamp | TT | brutal-preloader §4.5–4.6 |
| A12 | Closure host depth≥4: 155 fungsi UFS/PMIC/printf/partition di bawah panggilan parameter tetap | TI (tidak baris-per-baris) | brutal-preloader §2–3, §5 |
| A13 | Kode tak-terjangkau descent 1,6% (5.056B): varian PMIC/UFS-LU/efuse tanpa caller | TI (dinilai dead/varian, input host nol) | brutal-preloader §2 |
| A14 | Bignum RSA/HW-SHA internal verifikasi DA (operand tetap 0x100/0x40 word) | TI (tidak instruksi-per-instruksi) | brutal-preloader §4.2, §6 |
| A15 | Controller USB hardware: DMA count dipercaya, perilaku akumulasi >0x400, suspend/resume, clear-halt, HS/FS | BT (di luar binary; penentu A5) | audit-txwin §2–3; txwin-layout §5 |
| A16 | Race IRQ/polling vs reset/WDT/PMIC di tengah transfer; timing jendela pre-handshake vs enumerasi host | BT (hanya uji perangkat; WDT timeout runtime tak terbukti dari dump) | timing-assert §5; txwin-layout §5 |
| A17 | Assert handler 47 caller terklasifikasi; force-BROM dari assert | TT klasifikasi; gerbangnya mati (C3) | timing-assert §4 |

### B. DA1 (pra-auth, sesudah DA1 signed jalan)

| # | Permukaan | Status | Bukti |
|---|---|---|---|
| B1 | 22/22 entry registry (major+devctrl) badan handler diaudit | TT | fuzz-da1-semua-handler §1–2 |
| B2 | Transport recv core: magic+clamp kapasitas sebelum payload | TT | audit-usb-bawah-da1 |
| B3 | USB bawah byte (len≤12) persis panjang; ring DMA prefetch 0x40/0x200 | TT, sisa percaya count HW ≤ terprogram (TI) | audit-usb-bawah-da1 |
| B4 | USB bawah bulk DMA: chunk min(sisa,0xFC00), aktual HW tak di-clamp software | TI (aktual>chunk tak terbukti bisa dipicu host) | audit-usb-bawah-da1 |
| B5 | USB bawah bulk FIFO tanpa clamp count ke sisa | TT cacat laten, **mati**: flag DMA=1 disetel init USB, tak ada penulis pengosong | audit-usb-bawah-da1 |
| B6 | cmd_init_dram/EMI: OOB read parser + malloc-wrap memset sebelum recv | TT bug nyata, vonis DoS <2% bypass | alternatif-da1-emi |
| B7 | Taint per-field apply/init DRAM 0x233ce0→0x230870 (store beralamat dari record?) | BT (scan store kasar saja; kelas konfigurasi-DRAM-sah) | fuzz-da1 §4; alternatif-da1-emi §5 |
| B8 | cmd_boot_to: blob DA2 ke basis tetap + hash; sram_write_test mati ganda; ram_test ter-clamp | TT | fuzz-da1 §2–3 |
| B9 | Heap allocator DA1 internal (selain wrap B6), fault handler memset/boot_to unmapped | BT/TI (dinilai DoS) | fuzz-da1 §4 |
| B10 | UART channel DA1 (probe nol): recv persis panjang | TT kode; terjangkau fisik saja (pin UART), bukan USB host | audit-usb-bawah-da1 |

### C. DA2 pra-auth (gerbang SLA)

| # | Permukaan | Status | Bukti |
|---|---|---|---|
| C1 | Registry pra-auth (2 major+4 devctrl), registry besar hanya sesudah sla_verify; predikat cabang mati konstanta 1; id mentah exact-compare | TT (+fuzz state 200rb sesi 0 tembus) | fuzz-da2-praauth §1–2 |
| C2 | Transport recv inti 0x729C: magic+clamp kapasitas; type tak dibaca (dampak nol); latch satu error | TT | fuzz-da2-praauth §3 |
| C3 | **USB bawah DA2 di bawah recv inti** | **H/BT — lubang baru §3: FIFO bulk tanpa clamp dan flag DMA tampaknya TIDAK disetel di sesi normal (beda DA1 B5)** | audit ini §3 |
| C4 | 4 handler pra-SLA (dev_fw_info/HRID, set_remote_sec_policy, all-in-one, +dispatcher) | TT | fuzz-da2-praauth §4 |
| C5 | sla_verify: dekripsi dulu, ikatan HRID, hex64; random tak dibandingkan → EMSG replay seunit | TT mekanisme; **H bersyarat** hanya bila EMSG sah unit itu pernah tertangkap | fuzz-da2-praauth §5; lead-hrid-emsg |
| C6 | RSA chunk 0x48660 aritmetika len 1..2MB; OAEP wrapper 0x48518+decoder 0x483B0+MGF1 instruksi-per-instruksi (underflow PS tertangkap bhi unsigned) | TT | fuzz-da2 §5; audit-oaep-48518; audit-penutup §1 |
| C7 | Bignum RSA publik 0x434D8 internal (ekor cek *outlen TT, inti TI ukuran tetap) | TI sebagian | audit-oaep-48518 |
| C8 | Heap allocator DA2: alloc 2MB/8MB berulang, fragmentasi, free | BT (dinilai hang/DoS) | fuzz-da2 §6 |
| C9 | Handler pasca-SLA (registry besar 12 major+31 devctrl) | Di luar gerbang: tak terjangkau pra-SLA TT (C1); isinya sendiri BT tapi tak relevan sebelum SLA jebol | fuzz-da2 §1, §6 |
| C10 | UART channel DA2: getc 0x127F8 + loop 0x12828 persis buf..buf+len, timeout [struct+0x28] | TT (diaudit audit ini; fisik saja) | §3.1 |

### D. Parser storage/image (input bukan host pra-SLA)

| # | Permukaan | Status | Bukti |
|---|---|---|---|
| D1 | GFH/MMM/sec-config 0x249400-an, cert chain/cert2 parser (first-OID-wins lapis parser CVE-2025-20730) | TT parser; sirkular — butuh tulis storage dulu | fuzz-preloader-parser §2–3 |
| D2 | GPT parser 0x224374: tanpa CRC/sig, stride hardcode 0x80, size wrap u32 | TT cacat, input storage; GPT asli 58 entri tanpa preloader | fuzz-preloader-parser §1 |
| D3 | Konversi nama UTF-16 GPT 0x223ddc | BT (batas belum diaudit; input storage) | fuzz-preloader-parser sisa |
| D4 | part_load/header image SSPM/TEE/LK/MCUPM: load_addr/size unchecked, muat sebelum hash | TT; crash/assert dari image korup saja | fuzz-preloader-parser §4 |
| D5 | misc/bootctrl slot: magic+CRC rapi; retry slot syarat successful=0 | TT kode; **H bersyarat** sisi data unit (misc unit brick tak ada) | fuzz-preloader-parser §5; alternatif-praauth-slot |
| D6 | expdb, boot_para (cert+hash), proinfo offset tetap | TT | fuzz-preloader-parser §6–7 |
| D7 | para/PICACHU parser kalibrasi | BT (belum dipetakan penuh; tak ada bukti input host/auth) | fuzz-preloader-parser §7 |
| D8 | EMI/DRAM init preloader (dramc, 10 assert caller) + parser EMI record image sendiri | TI/BT sebagian: assert terklasifikasi, parser EMI preloader belum diaudit; jalan pra-handshake, PID hidup ⇒ lolos di unit acuan | timing-assert §4; fuzz-kelengkapan §2 |
| D9 | UFS init preloader + LU switch (0x243034/0x2410f0 tak-terjangkau descent) | TI; input storage/HW, bukan host | brutal-preloader §2; fuzz-kelengkapan |
| D10 | TEE/gz, SSPM/SCP/DPM coprocessor image parser (MCUPM cert2 TT) | BT sebagian; permukaan host nol | fuzz-kelengkapan §2 |
| D11 | seccfg/proinfo/boot_para format isi; RPMB/OTP/efuse | BT peta isi (dump tak ada); TI tertutup desain dari host pra-SLA | fuzz-kelengkapan §1–2 |
| D12 | BOOT_MISC0/USBDL + permanent-disable 0xc975e033 mendahului cek USBDL | TI kuat (±90–95%, ekstrapolasi BootROM 4 SoC, dump MT6833 tak ada) — praktis mati | brutal-bootmisc-permanent-disable |
| D13 | Force-BROM (tombol/assert/parkir): GPT tanpa entri preloader, tulis lookup gagal | TT mati bersyarat (GPT unit sehat; GPT unit brick belum dibaca) | peta-lengkap-forcebrom; fuzz-preloader-parser §1 |

### E. Sesudah preloader / bersyarat keterjangkauan

| # | Permukaan | Status | Bukti |
|---|---|---|---|
| E1 | **LK fastboot + meta (METAMETA) + AVB/dtbo parser** — mode bisa dipilih host via A1, tapi butuh LK jalan; gejala unit berhenti sebelum/saat LK belum terukur | **BT, nilai bersyarat tertinggi di kelompok ini** (lk_b ada, vbmeta cuma 4KB) | fuzz-kelengkapan §2–3 |
| E2 | Charger/PMIC boot-reason branch 0x236ae4, power-key skip enum, long-press PMIC | TI sebagian; input fisik, parser register belum tuntas | timing-assert §1c; fuzz-kelengkapan |
| E3 | WDT/RTC flag: kick terpetakan, timeout/enable runtime tak terbukti, RTC flag BROM tak ditemukan | TI | timing-assert §5 |
| E4 | Android layer (FRP/metadata/super) | Tak terjangkau kondisi matot (TT sebagai vonis keterjangkauan) | fuzz-kelengkapan |
| E5 | Host-side Phoenix/protocol capture, EMSG sah | BT bahan (log Phoenix unit brick nol); prioritas lapangan | brutal-gabungan; paket-a |
| E6 | CVE publik/kunci bocor/free auth tool/PL-exploit vendor | TT nol log P661N; mekanisme PL=exploit DA1 di RAM nempel build DA, bug persis tak terbit | fuzz-web-cve-kunci; brutal-pl-exploit-web |

## 2. Lubang cakupan nyata, urut nilai

1. **C3 USB bawah DA2** — satu-satunya permukaan pra-auth yang
   diklaim "habis" (`audit-penutup` vonis gabungan) padahal yang
   diaudit DA1+endpoint+OAEP; DA2-nya tidak. Audit cepat §3
   menemukan pola FIFO tanpa clamp yang sama dengan B5, tetapi
   **tanpa bukti flag DMA disetel** di DA2. Ini lubang paling
   menjanjikan dan sudah digali sejauh offline bisa.
2. **A9 PMIC 0xc7 tanpa whitelist** — primitif tulis register
   perangkat keras yang sah dari protokol; efek per-reg belum
   dipetakan. Nilai: reset/power-cycle terkendali (slot retry D5
   tanpa cabut baterai?), charger/RTC/boot-reason. Bukan bypass
   SLA secara langsung, tapi satu-satunya tulis HW bebas yang
   tersisa di preloader selain A5.
3. **E1 parser LK** — besar, tapi gerbang keterjangkauan (LK jalan
   di unit brick?) belum lolos; audit tanpa bukti itu nilai
   bersyarat.
4. **A12 depth≥4 + A14/C7 bignum internal** — TI murni; tempat
   sisa CVE-2026-68669 bila bukan A5. Audit baris-per-baris mahal,
   hasil harap rendah (parameter tetap di batas depth 3).
5. **B7 taint init DRAM DA1, C8/B9 heap allocator, D3/D7/D8/D10
   parser storage** — BT nyata tapi input bukan host pra-SLA atau
   kelas DoS; menutupnya menaikkan angka cakupan, bukan peluang.
6. **A15/A16 hardware USB + race** — tidak bisa ditutup offline;
   ini penentu A5 dan C3 sekaligus.

## 3. Audit cepat lubang C3: USB bawah DA2 (baru, disassembly sendiri)

Offset = offset region DA2, VA=0x40000000+off.

### 3.1 Peta channel (menutup "0x127F8 belum diaudit" fuzz-da2 §6)

Struct channel 0x40064C00: init 0x6F95, probe 0x42CD5, recv/send/
flush diisi init 0x6F94. Probe nonzero (USB): recv=[0x40064CA0+8]=
**0x42CB5**, send=0x42C95. Probe nol (UART): recv dari struct
0x40064C20. Yang selama ini disebut "low-level 0x127F8" ternyata
**UART getc**: status [MMIO+0x14], baca 1 byte, timeout
[struct+0x28]; wrapper 0x12828 loop persis `buf..buf+len`. Bersih,
dan hanya fisik. Jalur USB DA2 belum pernah disentuh laporan mana
pun — vonis "sisa USB bawah habis" di audit-penutup terlalu luas.

### 3.2 Recv USB DA2 0x42CB4 — pola sama persis DA1

```
042cb4 cmp r1,#0xc        ; len<=12 byte-loop getc 0x425bc, strb persis len
042cba bhi 0x42604        ; len>12 bulk
```
Bulk 0x42604: flag DMA getter 0x4118C (global **0x4006C7F0**),
`cmp r0,#1; bne 0x426c2` → FIFO. Mode DMA: chunk=min(sisa,0xFC00)
(0x42626–34), setup 0x411B8, aktual halfword 0x41158, `sisa-=aktual`
tanpa clamp aktual (kepercayaan HW sama B4). Mode FIFO 0x42690:
tunggu ready 0x41970, count halfword register 0x4198C **tanpa cap**,
copy 0x41780(ep,count,buf) **tanpa clamp count ke sisa**
(0x426AA–B2), `sisa-=count; buf+=count` (0x426B8–BA), loop selama
sisa≠0. Paket lebih besar dari sisa ⇒ tulis melewati buffer +
sisa underflow ⇒ loop terus mengonsumsi paket host berikutnya
menulis sekuensial. Identik cacat laten B5.

### 3.3 Bedanya dengan DA1: flag DMA tidak terbukti disetel

Di DA1 flag disetel=1 oleh init USB sehingga FIFO mati (B5). Di
DA2: literal alamat flag 0x4006C7F0 hanya muncul 3× di seluruh
region — getter 0x41194, setter 0x41480 (di fungsi 0x41428:
setup endpoint lalu `str 1,[flag]` 0x4147C), dan 0x42C58 (usb-init
0x42C18 jalur r0≠0: `str 0,[flag]` lalu panggil 0x41428).
Caller BL 0x41428 hanya 0x42C40 dan 0x42C86 (jalur r0≠0 usb-init
dan fungsi kontrol/switch-speed 0x42C5C, yang tak punya caller BL
— dipanggil via pointer, kelas handler switch_usb_speed registry
besar pasca-SLA). Jalur sesi normal: chan-init 0x6F94 probe-USB
memanggil usb-init 0x42C18 dengan **r0=0** (0x6FBA) → 0x422E8
(init controller/endpoint, cek maxpacket 0x40/0x200) yang **tidak**
memanggil 0x41428 dan tidak menulis flag (literal flag tak ada di
rantainya; cek 0x41C34/0x415B4 juga bersih). Flag di BSS
(0x4006C7F0 di luar region file 0x6705C) ⇒ nilai awal 0 dengan
asumsi BSS di-nol-kan crt0/DA1 (inferensi standar, belum dibuktikan
dari entry DA2).

**Vonis C3: hidup bersyarat, keyakinan sedang-tinggi untuk
cacat+jalur, sedang untuk nilai flag runtime.** Bila flag=0
pra-auth seperti kode menyiratkan, host yang mendeklarasikan
length kecil (>12, ≤kapasitas handler: EMSG 2MB / all-in-one 8MB)
lalu mengirim paket bulk lebih besar dari sisa mendapat tulis
sekuensial terkendali-byte melewati buffer heap DA2 pra-SLA —
kelas primitif yang sama dengan yang dicari di DA1/preloader,
tanpa perlu SLA. Yang belum terbukti offline: (a) flag runtime
benar 0 (BSS/entry/switch-speed internal tool sebelum DA2),
(b) count register = panjang paket host apa adanya di HS,
(c) layout heap sesudah buffer 2MB/8MB dan target timpa berguna
(registry/latch/pointer), (d) fault/restart perilaku. Ini juga
kandidat mekanisme kelas PL-exploit vendor (exploit sesudah DA
sync, nempel build DA) — tapi laporan PL menunjuk DA1, jadi
label itu inferensi lemah, jangan diklaim.

Penutup termurah: (1) offline — resolve entry/crt0 DA2 (BSS zero?)
+ layout heap allocator DA2 sesudah alloc 2MB + siapa memanggil
0x42C5C via pointer; (2) perangkat donor saja, bukan unit brick/HP
user, dan hanya sesudah capture Phoenix aman — satu variabel,
length deklarasi vs paket, amati crash/hang/sesi. Keputusan user.

## 4. Pengecualian eksplisit (sisa 1% yang tidak diklaim)

- Build preloader/DA unit brick bisa beda dari build yang dibedah;
  data unit brick nol (expdb/GPT/misc/log Phoenix/timing).
- Hardware: controller USB/DMA count, PMIC register semantics,
  WDT timeout runtime, race IRQ vs reset — tak terputuskan offline.
- BootROM MT6833 persis tak ada dump publik (D12 ekstrapolasi).
- Depth≥4, bignum internal, heap allocator, parser LK/storage
  kelompok BT di tabel — belum baris-per-baris.
- Nilai flag DMA DA2 runtime (C3) dan layout heap DA2.
- Kunci privat, grup privat teknisi, log sesi SLA sah: bahan tak
  bisa ada dari sini.

## 5. Vonis cakupan

Permukaan host pra-SLA sekarang terpetakan hampir utuh dengan dua
cacat tulis nyata yang hidup: **A5 TXWIN preloader** (terbukti
layout) dan **C3 FIFO DA2** (baru, bersyarat flag). Sisanya TT,
TI yang dinyatakan, atau BT berkelas DoS/storage/bersyarat-LK.
Klaim "tidak ada permukaan" dari peta final sudah tidak berlaku;
klaim yang jujur: dua primitif tulis pre-auth terbukti di kode,
rantai eksploitasi penuh keduanya belum terbukti, Phoenix+capture
tetap prioritas lapangan dan tidak boleh dikorbankan untuk uji
keduanya.
