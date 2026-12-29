# Brutal17 — Diff preloader slot A/B 247 B P661N (29 Des 2026)

Offline murni. HP tidak disentuh, tidak flash, tidak eksekusi ke
perangkat, tidak kirim pesan, tidak beli/login. Unit brick anonim.
Menutup sisa O8 `brutal16-cakupan-sisa.md` (diff slot A/B
`0x6a89c–0x6a993`, "varian build; relevansi brick rendah").
Semua angka di bawah dihitung ulang run ini dari berkas lokal.

## Vonis ringkas

**Slot A dan B adalah image yang sama persis — kode, data, GFH,
build, header UFS_BOOT, dan padding identik byte-per-byte —
kecuali satu ekor 248 B sesudah akhir body yang dideklarasikan
GFH, di dalamnya 247 B berbeda dan 1 B kebetulan sama. Ekor itu
bukan kode, bukan data yang dimuat, dan tidak direferensikan
pointer mana pun di image: ia berada di luar `file_len` GFH,
jadi tidak ikut dimuat BROM ke VA preloader dan tidak pernah
dijalankan/diparse preloader itu sendiri. Bentuknya (panjang
tetap 248 B, entropi ~7,2 bit/B, tanpa string/struktur, menempel
tepat di akhir body, sesudahnya nol sampai 4 MiB) konsisten
dengan material tanda tangan/verifikasi yang ditempel per
instans penandatanganan, bukan dengan varian build atau
konfigurasi slot. Konsekuensi: tidak ada perbedaan perilaku
slot A vs B di permukaan mana pun yang sudah dibedah (USB/TXWIN,
usbdl, parser, seclib, DA verify — semua offset VA laporan
sebelumnya berlaku untuk kedua slot), diff ini tidak menjelaskan
brick, dan tidak membuka/menutup jalur unbrick apa pun. Satu
hal yang tidak bisa diputus offline: apakah ekor itu mengikat
identitas slot/konteks eksternal atau hanya body yang identik
itu (tanda tangan teracak atas body sama) — itu menentukan
apakah ekor A sah di slot B, dan hanya verifikasi BROM/donor
yang bisa memutuskannya (§5).**

## 1. Bahan dan hash (dihitung ulang)

| Berkas | Ukuran | SHA-256 |
|---|---:|---|
| `preloader_a_1_trrv.img` (slot A) | 4.194.304 B | `0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73` |
| `preloader_b_143_8ysh.img` (slot B) | 4.194.304 B | `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9` |
| `dump_preloader_ufs.bin` / `dump_preloader_ufs_24_5khv.bin` | 4.194.304 B | sama persis slot A (`0a8b7957…0b73`) |
| `pre_body.bin` (ekstrak lokal) | 432.284 B = `0x6989c` | `1272682d031309bc1837afb31188892e17c744c90b645408d7b3b28d57e950e6` |

Build string keduanya `20250106-150845` (file `0x5532a`).
`pre_body.bin` identik byte-per-byte dengan potongan
`[0x1000, 0x1000+0x6989c)` kedua slot — body bersama itu nyata,
bukan klaim turunan.

## 2. Byte yang berbeda, persis

Diff byte-per-byte seluruh 4.194.304 B:

- **Jumlah berbeda: tepat 247 B** (0,0059% berkas).
- Rentang: file `0x6a89c–0x6a993` inklusif = rentang 248 B;
  di dalamnya satu byte sama, `0x6a8b8 = 0x6a` di kedua slot,
  sehingga run berbeda terbelah dua: `0x6a89c–0x6a8b7` (28 B)
  dan `0x6a8b9–0x6a993` (219 B). Byte sama tunggal di tengah
  material acak adalah kebetulan statistik biasa (peluang
  ~1/256 per posisi), bukan pemisah struktur: tidak ada
  header/magic/panjang yang terbaca di sekitarnya.
- Di luar rentang itu **nol** perbedaan: header `UFS_BOOT`
  di `0x0`, GFH di `0x1000`, seluruh kode/rodata/data, dan
  padding sesudah `0x6a994` (nol sampai akhir 4 MiB; byte
  nonzero terakhir kedua berkas sama-sama di `0x6a993`).
- Entropi ekor 248 B: A 7,212 bit/B, B 7,147 bit/B — acak
  penuh, tanpa string ASCII ≥5 yang bermakna, tanpa magic
  `MMM`/ASN.1 `30 82`/`30 81`/magic cert seclib di wilayah
  `0x68000–0x6a994`.

Ekor 248 B `[0x6a89c, 0x6a994)`, SHA-256 A
`d49e02b6d54738d3045574f118515fbd0c32e2b6c59b02dcf0570784f1f0c839`,
B `36f2036ac1508a4945e9d77b7563990774f5389f27ed989770d537988c574c1c`:

```
A d58b85fcb86e9e0114ada326ad0baee28e63470ba9f790f0f7b1a30f6a4ea257
  66278ba09f1c5acf0499bc7f96eb42b283c15b3fa5205d1fa100976eefda32e7
  fa8366277ff211777d0be91e8db30633422dcfd8d30e12c410af5a040a113ad4
  2fb1e0924794a50b356d0a11bcce3abf92f7bd341779502ad8ae62233621ab73
  7348223a75a732525e46541830616c7316123c6b2a2af17a372342ba6282d28df
  4d8a57e2f9a09d822c636db459775966b92b64639f26b5b3d875d5e0b27c88872
  425a3eb5d6bcde51e59d4a78a864cb100fee68c8cfdfe4ea37b9fc82d7c4266d8
  0cc4388f1db27dca3f9faca20d97016a6f20440e793cd
B f28ebd35e43729c8ae7b4589b08b9f6a1cec2d7e83c9bf8e8d5764f76a0e729f
  8088d10cbe618387120c023f53ccb416e08f7c83b04a6277fc6c2011aafcc101
  3025879729ec5d416f43c63f9493173ca7815056e6956e25a7783bdac4781da7
  d27444bc218ab61af774056b13a5abc9d07f9fa27fd8a580158e6ac6cfc54b12
  4b2cd568b7a83bae6c29cad72bcc5c5a6be6874991cddd2b8f03b67a79b211e2e
  2cb6205e07b1cdad6ace2420b5f0324a73d932a6216da1e5d7627691e6b48e44
  2ddc16325ba6e59dd9e4356b710628771d2149fe3ff3a26160ee8ccc4650b96d
  e128552a483745ddf4d20e589f2bb35f2276959b8666298
```

Hash wilayah bersama, untuk reproduksi: `[0, 0x6a89c)` SHA-256
`a84040aaa7e6ec17cecf331532b1df84f604e777bad4fd96a6dde922927b148f`
di kedua slot; `[0x1000, 0x6a89c)` =
`1272682d…e950e6` (sama dengan `pre_body.bin` di atas).

## 3. Fungsi: ekor di luar body, bukan bagian image yang jalan

GFH `FILE_INFO` di file `0x1000` identik di kedua slot, field
u32 dari `+0x14`: `1, 0x050c0001, 0x200f10 (load_addr),
0x6989c (file_len), 0x80000 (max_size), 0xf0, 0x66c, 0xf0,
0xc2600001`. Rantai GFH berikutnya juga identik: type 1 di
`0x1038` (size `0xc`), type 7 di `0x1044` (size `0x64`),
type 2 di `0x10a8` (size `0x14`), type 8 di `0x10bc`
(size `0x30`, memuat `0xc975e033` di ekornya — record
permanent-disable yang sudah dibedah, sama di kedua slot).

Aritmetika penentu: `0x1000 + file_len 0x6989c = 0x6a89c` —
**persis byte pertama yang berbeda**. Dengan VA = file +
`0x1fff10`, body menempati VA `0x200f10–0x26a7ac` (sesuai peta
`brutal-preloader-takterpetakan.md`: kode `0x201000–0x24f300`,
rodata, lalu data/GOT/template sampai `0x26a7ac`). Ekor diff
mulai tepat di VA akhir body itu. Pencarian literal u32 di
seluruh image untuk setiap VA `0x26a7a0–0x26a9bc` (langkah 4)
dan konstanta `0x6a89c/0x6a994`: **nol referensi** (satu-satunya
kemunculan `0x6989c` adalah field `file_len` GFH itu sendiri
di file `0x1020`). Jadi ekor:

- tidak dimuat sebagai bagian body (di luar `file_len`),
- tidak ditunjuk pointer/GOT/literal mana pun,
- tidak dijalankan dan tidak diparse oleh preloader sendiri.

Pembanding lemah searah: preloader vendor lain yang ada lokal
(`paket-b-fw/preloader_a146p_ezk1.img`, pola field GFH sama
`0xf0/0x66c/0xf0`, `file_len 0x6775c`) tidak punya ekor nonzero
tepat sesudah `0x1000+file_len` (nol di 320 B pertama sesudahnya)
— ekor 248 B bukan bagian wajib body GFH. Label lemah karena
provenans berkas pembanding (paket firmware) beda dari dump
boot-LU slot A/B.

## 4. Makna

1. **Bukan varian build, bukan konfigurasi slot.** Build, kode,
   data, GFH, dan semua tabel (DRAM part-number, template
   descriptor, material kunci di data) identik. Label "slot
   A/B" pada kedua berkas adalah provenans (boot LU mana),
   bukan isi: tidak ada byte konfigurasi slot di mana pun.
   Vonis brutal16 O8 "varian build" terkoreksi menjadi
   "instans penandatanganan".
2. **Konsisten dengan material tanda tangan teracak per
   instans.** Body yang ditandatangani identik, ekor berbeda
   total, panjang tetap, entropi penuh: pola tanda tangan
   skema teracak (kelas RSA-PSS/ECDSA) yang dihasilkan dua
   kali atas body sama, atau tanda tangan atas body + konteks
   eksternal yang beda per slot. Data offline tidak membedakan
   dua kemungkinan itu, dan panjang 248 B tidak cocok bersih
   ke satu skema baku tunggal (RSA-2048 = 256 B) tanpa asumsi
   format tambahan — jadi identitas kriptografis persisnya
   **tidak diklaim**; yang terbukti adalah posisi, panjang,
   dan sifat acaknya.
3. **Nol dampak ke permukaan yang sudah dibedah.** Semua
   offset VA laporan brutal/audit sebelumnya (TXWIN/EP0, usbdl,
   parser storage, seclib, verify DA `sig_len 0x100`, GFH
   type 7/8) berlaku identik untuk slot A dan B, karena
   byte-byte itu sama. Diff ini tidak memberi primitif,
   tidak menutup primitif, dan tidak mengubah angka panel
   mana pun.
4. **Nol nilai diagnosis brick.** Ekor beda adalah keadaan
   normal dua instans bertanda tangan; ia bukan tanda korupsi,
   bukan tanda slot rusak, dan hash berkas utuh yang beda
   antar-slot tidak boleh dibaca sebagai "slot B berubah".
   Perbandingan antar-slot yang sah adalah body
   `[0x1000, 0x6a89c)` / hash `1272682d…e950e6`.

## 5. Pengecualian eksplisit (1% + di luar cakupan)

Vonis di atas berlaku untuk dua berkas lokal di §1 (hash
tercantum) dan pembanding lokal §3. Di luarnya, tidak diputus
run ini: (a) identitas kriptografis persis ekor 248 B dan
apakah ia mengikat slot/konteks eksternal — penentunya
verifikasi BROM atas ekor tertukar atau donor, bukan offline,
dan **tidak** boleh diuji dengan flash ke unit mana pun dari
laporan ini; (b) apakah BROM unit brick membaca/memverifikasi
ekor ini sama sekali (perilaku BROM tidak ada di bahan lokal);
(c) isi/state boot LU unit brick — nol data, ekor slot unit
itu bisa apa saja; (d) preloader build lain (V660/V680, OTA
region lain) — diff ini hanya pasangan build
`20250106-150845`; (e) provenans persis kedua berkas di luar
yang tercatat ledger (dump = slot A terbukti hash; asal slot B
diambil apa adanya dari label berkas). Tidak ada
eksekusi/flash/sentuh HP/kirim pesan/beli/login dalam run ini.

**Vonis akhir brutal17: sisa O8 brutal16 tertutup. Diff
247 B adalah ekor 248 B di luar `file_len` GFH
(`0x6a89c–0x6a993`, 1 B sama kebetulan di `0x6a8b8`), acak
penuh, tanpa referensi dari image, konsisten material tanda
tangan per instans atas body yang identik
(`1272682d…e950e6`). Slot A dan B berperilaku identik di semua
permukaan terbedah; diff ini tidak menjelaskan brick dan tidak
menggerakkan unbrick. Satu-satunya pertanyaan tersisa —
ikatan slot pada ekor — adalah pertanyaan donor/BROM, bukan
offline, dan bukan alasan menyentuh unit.**
