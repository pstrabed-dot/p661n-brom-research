# Audit kode preloader tak-terpetakan P661N — permukaan host sebelum DA/SLA

29 Des 2026. Murni offline, HP tidak disentuh, tidak ada flash/eksekusi ke
perangkat. Bahan: `preloader_b_143_8ysh.img` 4.194.304 byte, SHA-256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`,
build `20250106-150845`, GFH di file 0x1000, VA = file + 0x1FFF10,
kode Thumb-2. Laporan yang sudah tertutup dan tidak diulang:
`fuzz-preloader-protokol.md` (usbdl dispatcher + whitelist),
`audit-usb-endpoint-preloader.md` (control-transfer),
`fuzz-preloader-parser.md` (parser storage), OAEP DA2, USB bawah DA1.

## Vonis

**Tidak ada kandidat OOB write / copy tanpa clamp kelas CVE-2026-68669
yang terjangkau host sebelum DA/SLA di kode preloader ini.** Satu-satunya
cacat batas baru yang terbukti di kode adalah **OOB read** kecil di
`tran_meta_auth` (`%s` atas buffer host 9 byte tanpa NUL terjamin, §4.1)
— dampaknya baca-lewat ke log UART/buffer log, bukan tulis, bukan
kontrol, dan byte sesudah buffer adalah konstanta yang sudah ada di
image. Lokasi CVE-2026-68669 tetap tidak teridentifikasi; hasil ini
menyempitkan tempatnya: bukan di fungsi host preloader yang terpetakan
di sini (sisa kemungkinan di §6). Keyakinan tinggi untuk permukaan
depth ≤3 closure host; sedang untuk depth ≥4 (parameter tetap, §3).

## 1. Metode

1. **Layout dari binary**: GFH `FILE_INFO` file 0x1000, payload len
   0x6989c (akhir file 0x6a89c, VA 0x26a7ac), entry ARM stub VA
   0x201000 → Thumb main 0x22af18. Densitas string/pointer per bucket:
   **kode VA 0x201000–0x24f300** (320.256 byte gross), rodata/string
   ±0x24f300–0x266000, data/GOT/template descriptor 0x266000–0x26a7ac.
2. **Ghidra headless dicoba dan ditolak sebagai peta batas fungsi**:
   auto-analysis ARM-mode menemukan 764 fungsi dengan batas meleset
   (usbdl/handshake/memcpy tidak ketemu persis); dengan TMode dipaksa
   1.344 fungsi/276 KB tapi batas tetap kotor — literal pool inline
   ROPI disassembly jadi fungsi semu (mis. 0x23966c, 0x221d3c) dan
   klaster libc tergabung jadi satu fungsi 1.376 byte di 0x23df18.
   Ini juga menjelaskan kenapa diff Samsung hanya memetakan ±148 KB:
   itu ±separuh byte instruksi sebenarnya, bukan separuh payload saja.
3. **Recursive-descent Capstone 5.0.7 sendiri**: seed = 815 target BL
   berprologue (dari 1.315 target BL / 10.582 site di region kode) +
   54 target pointer ganjil berprologue (dari 88 target / 103 site) +
   alamat ledger dikenal = 874 seed; ikuti branch kondisional/
   tak-kondisional, BL/BLX-imm (target jadi fungsi baru), TBB/TBH
   (tabel ditandai data), literal pool `ldr [pc,#imm]` ditandai data,
   berhenti di `bx lr`/`pop {pc}`/tail-call ke seed lain.
4. **Closure host**: BFS call-graph BL dari akar host
   {handshake 0x227ee4, usbdl 0x208930, parser mode 0x22a854, IRQ USB
   0x2445c8, polling 0x24542c, init USB 0x245060} + callback
   read/write/flush (0x245588/0x2455e4/0x245538, terdaftar di struct,
   bukan BL). Semua site `blx` register di closure diinventaris
   (49 site) dan diresolusi manual ke callback struct yang sama.
5. **Sweep copy**: semua call site memcpy/memset/memmove/ring-buffer
   di closure depth ≤3 dienumerasi dan sumber panjangnya dibaca satu
   per satu; fungsi parser host-data yang belum dibedah internal
   (meta-auth, verifikasi DA, printf, PMIC, line-coding,
   set-configuration) didisassembly penuh.

## 2. Cakupan peta kode

| Ukuran | Nilai |
|---|---|
| Region kode gross | 320.256 B (VA 0x201000–0x24f300) |
| Byte instruksi tercover descent | 283.372 B (88,5%) |
| Literal pool + jump table | 31.828 B (9,9%) |
| Tak terjangkau descent | 5.056 B (1,6%), 20 rentang ≥32 B |
| Fungsi diproses | 1.368 (banding 656 di diff Samsung) |
| Terjangkau BL dari main 0x22af18 | 1.299 fungsi |
| Closure host (akar §1.4) | **325 fungsi**, 19.352 alamat instruksi |
| Closure host depth ≤3 / ≥4 | 170 / 155 fungsi |

Rentang tak-terjangkau yang tampak kode nyata (tanpa caller BL/pointer,
diidentifikasi dari string yang direferensinya): 0x22ded4 (SD/MMC),
0x248478 (efuse), 0x231348 + 0x232204 (PMIC MT6315/MT6359),
0x231ea8 (PMIC write), 0x243034 + 0x2410f0 (UFS LU switch),
0x226b18, 0x22d52c, 0x239d60. Sisanya stub ARM entry
(0x201000–0x20159c, mode ARM bukan Thumb), tabel data 0x24f1f0,
tabel pointer 0x2277f8. **Tidak satu pun menerima input host**;
kemungkinan besar varian ops-table/dead code untuk PMIC lain.
70 fungsi tidak terjangkau dari main maupun host (kelompok yang sama).

Catatan kejujuran peta: descent dari semua seed adalah batas atas
cakupan (seed dari BL semu di literal pool bisa ikut), dan batas
fungsi hasil descent bisa tumpang tindih (helper fallthrough).
Angka instruksi tercover tidak bergantung pada batas fungsi.

## 3. Closure host: apa yang sebenarnya makan data host

Dari 325 fungsi closure, yang menerima **isi/panjang dari host**
hanya kelompok berikut; sisanya (printf, assert, PMIC PWRAP, storage
proinfo, timer, GPIO) dipicu host dengan parameter tetap/internal:

| Permukaan | Fungsi | Status audit ini |
|---|---|---|
| usbdl dispatcher + helper + validator | 0x208930, 0x208718–0x2088f4, 0x23cca8 | tertutup laporan protokol; sweep copy ulang: semua memset/memcpy panjang tetap (0x10/0x14/0x20) |
| Parser string mode + DISCONNECT check | 0x22a854, 0x22a7ec (recv 10 B, memcmp 10 B) | tetap, tertutup |
| **tran_meta_auth** | 0x23e4dc + MD5 0x23f9a8/0x23f9d4/0x23fa4c | **baru dibedah penuh, §4.1** |
| **Verifikasi DA (isi DA dari host)** | 0x23c854 → 0x249ab8 → SHA 0x24cac0, RSA 0x24cae8, PSS 0x24b62a | **baru dibedah, §4.2** |
| Control-transfer + descriptor | 0x2445c8, 0x24458c | tertutup laporan endpoint; dua celah catatannya ditutup §4.3 |
| Ring buffer USB tty | 0x2076d8/0x20770c, 0x245588/0x2455e4/0x245650 | §4.4 |
| printf/puts/putc | 0x23a48c/0x23a37c/0x23a2e4/0x23a258 | §4.5 |
| PMIC r/w | 0x2379f8/0x237a38 → 0x238f5c/0x238f6a → 0x238e18 | reg host masuk register perintah MMIO PWRAP, tanpa indeks tabel; tertutup |
| chipid/socid | 0x24919c/0x2491cc | panjang argumen dicek `>0xf`/`>0x1f`, copy tetap 0x10/0x20; tertutup |
| dramtest proinfo (cmd 0x95) | 0x2088f4 → 0x24b334/0x24b06c | baca/tulis tetap 0x234 B, memcpy 8 B; stack storage di bawahnya parameter tetap |
| Assert terjangkau host (D7 len, verify gagal) | 0x23604c → 0x235dd4 | print + dead loop `b .` di 0x235e18; DoS saja, sudah dikenal |
| Persiapan download | 0x240d5c(0xe1000), 0x23a304, 0x23a22c, 0x235850 | argumen konstanta; 0x235850 menulis addr/len/siglen DA ke offset tetap DRAM+0x81000+0x978..0x988 |
| Deteksi kabel FTDI/UART | 0x240da0-an, xref string 0x25ca61/0x257cc3 | cek register PHY/GPIO, flag saja; tidak ada parse data host. Tidak ada kanal UART-RX yang diparse preloader (string uart hanya log/mux) |

Depth ≥4 (155 fungsi) adalah stack UFS/partition/printf/PMIC di bawah
panggilan berparameter tetap di atas; inputnya respons storage/PMIC,
bukan host. Tidak diaudit baris-per-baris — ini batas keyakinan
sedang di vonis.

## 4. Hasil bedah per permukaan baru

### 4.1 tran_meta_auth 0x23e4dc (file 0x3e5cc) — satu OOB read kecil

Alur (semua panjang tetap): kirim `METASLA`, recv **9 byte** ke buffer
stack `sp+8` (di-memset 0 sepanjang 9 dulu, 0x23e4e6–0x23e4f0),
memcmp 8 byte lawan `SLASTART`; kirim 0x16 byte (`RANDOM` + timestamp
4 B + kunci 12 B dari rodata 0x24f3c0), recv 0x10 byte, MD5 atas
kunci+timestamp+salt, memcmp 0x10. Copy lain: memcpy 0xc/4/0xc,
memset 0x16 — semua konstanta, buffer stack cukup
(`sub sp,#0xb4`).

**Kandidat (terbukti di kode, keyakinan tinggi; dampak rendah):**
jalur ack-gagal mencetak buffer host sebagai string C:

```
0x23e526  mov r0, r7          ; r7 = sp+8, buffer recv 9 byte
0x23e528  movs r1, #9
0x23e52e  blx r3              ; recv(r7, 9, 2000) — mengisi penuh 9 byte
...
0x23e552  ldr r0, [pc,#0xcc]  ; "ack fail!receive=%s\n" (0x25bd4b)
0x23e554  mov r1, r7
0x23e558  bl 0x23a48c         ; printf
```

Memset nol hanya 9 byte dan recv mengisi 9 byte, jadi host yang
mengirim 9 byte non-NUL yang tidak cocok `SLASTART` membuat `%s`
(puts 0x23a2e4, loop sampai NUL tanpa batas) membaca melewati buffer:
3 byte gap stack, lalu kunci meta 12 byte di `sp+0x14`, lalu sisa
stack sampai NUL pertama. Ini OOB **read**, bukan write; tujuan
printf adalah UART + buffer log berbatas (putc 0x23a258 cek
`ptr < end`, kelebihan dibuang), bukan USB ke host; kunci yang
terbaca adalah konstanta rodata yang sama di semua unit dan sudah
ada di image ini. Tidak membuka auth/slot/storage. Kelasnya
"missing NUL/bounds" tapi bukan CWE-787 dan hampir pasti bukan
CVE-2026-68669.

### 4.2 Verifikasi DA — isi DA host, semua panjang terikat konstanta

`0x23c854`: sig_len harus persis 0x100. `0x249ab8`: stack 0x240;
hash `sp+0x20` (0x20), sig `sp+0x40` (0x100), hasil RSA `sp+0x140`
(0x100); memcpy sig 0x100 sesudah cek ulang `cmp r4,#0x100`
(0x249b2a). SHA-256 0x24cac0 atas data DA (panjang dari host tapi
sudah dibatasi dispatcher ≤0x60000 dan sig_len < da_len). RSA
0x24cae8: operand tetap 0x100 byte / 0x40 word, kunci internal.
PSS verify 0x24b62a: alokasi 4×0x100 (0x24997c, cek kapasitas arena),
cek berurutan `emLen(0x100) ≤ 0x100`, `hashLen(0x20)+0x22 ≤ emLen`,
`sigLen == emLen`, byte terakhir 0xbc, memcpy maskedDB 0xdf, H 0x20,
scan padding nol dibatasi 0xbe, salt 0x20 dari offset ≤0xbf
(≤0xdf < 0x100). Byte-reverse 0x24afd6 dibatasi `len>1` dan titik
tengah. **Tidak ada field panjang dari dalam DA/sig yang dipakai
sebagai panjang copy** — sig adalah blob RSA mentah 0x100, bukan
cert/ASN.1 yang diparse. Tertutup, keyakinan tinggi (internal
bignum/HW-SHA ukuran tetap, tidak dibedah instruksi-per-instruksi).

### 4.3 Dua catatan terbuka laporan endpoint — tertutup

- **SET_CONFIGURATION nilai tak divalidasi**: 0x2453ec mengabaikan
  argumennya sama sekali; loop tetap 4 endpoint
  (`r5 = 0..0x70 step 0x1c`, panggil 0x244c48). Nilai host tidak
  jadi indeks apa pun.
- **SET_LINE_CODING**: 0x245368 hanya menyimpan satu word ke global;
  data-stage di handler (0x244a82) hanya flush FIFO/status, isi
  tidak diparse. GET_LINE_CODING memcpy tetap 7 byte (0x244996).

### 4.4 Ring buffer tty 0x2076d8/0x20770c

Read: panjang di-clamp ke count tersedia (`movhs r2,r4`), wrap di
end-pointer. Write 0x20770c **tidak** clamp ke ruang bebas — count
bisa melebihi kapasitas dan data lama tertimpa — tapi pointer tulis
wrap persis di end (`cmp r4,r5; moveq r4,base`, naik 1 byte per
iterasi), jadi tidak pernah menulis di luar buffer ring. Caller
meng-chunk ≤0x200 (0x2455e4) / clamp min(sisa,kapasitas)
(0x245650, 0x245588). Hasil terburuk: data tty korup/tertimpah,
bukan OOB write. Bukan kandidat.

### 4.5 printf

Format selalu string internal; `%s` di closure argumennya nama
internal, kecuali §4.1. putc berbatas (§4.1), puts tanpa batas tapi
hanya dipanggil atas string internal + kasus §4.1. `%d/%x/%llx`
membaca argumen stack tetap. Tidak ada format dari host.

### 4.6 libc

memcpy 0x23dfbc, memset 0x23dfac, strncmp 0x23df86, memcmp
0x23dfd2, strlen 0x23df5c, memmove 0x23dff6: loop end-pointer
equality, aman untuk len 0, tapi len negatif/raksasa membungkus end
pointer dan loop ~4 GB — jadi keamanan sepenuhnya di caller.
Sweep §1.5: semua caller depth ≤3 memakai panjang konstanta atau
yang sudah di-clamp (descriptor 0x24458c, chipid/socid, PSS,
meta-auth, proinfo). Tidak ada caller host-length tanpa clamp.

## 5. Terbukti vs inferensi vs tidak tahu

- **Terbukti (disassembly + enumerasi)**: peta cakupan §2; daftar
  closure host dan site blx; panjang tetap/clamp di §3–4.6; OOB read
  §4.1; SET_CONFIGURATION mengabaikan nilai; tidak ada kanal
  host lain (string usbdl/download/uart/tool hanya menunjuk
  permukaan di atas).
- **Inferensi**: nama fungsi (meta-auth, PSS, ring tty) dari string
  + perilaku; fungsi tak-terjangkau = varian PMIC/ops-table;
  depth ≥4 aman karena parameter tetap di batas depth 3.
- **Tidak tahu**: internal bignum RSA/HW-SHA instruksi-per-instruksi;
  perilaku controller USB hardware; isi stack persis sesudah buffer
  §4.1 di perangkat; build preloader unit brick bisa beda dari
  build 20250106 ini.

## 6. Kesimpulan untuk misi gratis + lokasi CVE

Kode preloader yang tak-terpetakan oleh diff Samsung sekarang
terpetakan 88,5% byte instruksi, dan **seluruh permukaan yang makan
data host sebelum DA/SLA bersih dari OOB write/copy tanpa clamp**,
kecuali OOB read log §4.1 yang tidak berguna untuk unbrick. Kalau
CVE-2026-68669 memang di preloader MT6833, sisa tempat yang belum
tertutup audit ini: (a) internal bignum/HW-crypto ukuran tetap
(kecil kemungkinannya kelas missing-bounds), (b) stack depth ≥4
yang dipicu parameter tetap, (c) hardware USB controller,
(d) build preloader lain dari build ini, atau (e) komponen yang
disebut "preloader" di bulletin tapi sebenarnya DA/LK. Jalur gratis
tidak bertambah dari sudut ini; vonis ledger tidak berubah.
