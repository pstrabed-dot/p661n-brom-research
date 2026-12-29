# Brutal11 — Antarmuka kripto seclib preloader (offline)

Offline murni, read-only. Unit anonim, tidak sentuh HP, tidak flash,
tidak PoC/payload/rantai eksploitasi. Binary acuan sama brutal10:
`preloader_b_143_8ysh.img` sha256 `44a9722d…717d9`, VA = file +
`0x1FFF10`, Thumb-2. Disassembly Capstone 5.0.7 sendiri sesi ini dari
entry persis tiap fungsi + scan BL mentah (encoding Thumb) untuk
pemanggil; brutal10 + ledger CVE-2025-20730 titik mulai, bukan bukti
pengganti. Semua offset VA.

**Vonis: satu celah parser nyata di lapis ini — ekstraktor cert2
first-OID-wins tak terjangkar TBS (kelas CVE-2025-20730, §2) — tetapi
taint-nya storage, bukan host: tidak ada satu pun dari lima
antarmuka yang bisa diumpan host pra-auth. Sisanya rapi di
antarmuka: panjang sig DA dipaku `0x100` di dua lapis, total cert
dipaku `≤0x1000` terhadap buffer tetap `0x1000`, padding hash
wrap = gagal tertutup, assert = hang fail-closed. Tiga kandidat
batas kecil (§7.2–7.4) kelas DoS/OOB-read dari image storage
ter-craft, bukan lolos-auth terbukti. Gerbang keputusan
(sec-type/img_auth) tidak bisa disetel host; risiko desainnya
tetap sec-type 0 = verify mati dan indeks policy default 0 untuk
nama tak dikenal.**

## 1. Peta lima antarmuka + pemanggil (scan BL mentah)

| Fungsi | Argumen | Pemanggil BL |
|---|---|---|
| `cert_chain_verify 0x249E8C` | `r0`=nama partisi, `r1`=nama image | `0x234C18` part_load, `0x207EB4` env |
| `img_hash_verify 0x24A14C` | `r0`=addr, `r1`=size | `0x234E0A` part_load, `0x207ED2` env |
| `seclib_verify 0x249AB8` (sig DA) | `r0`=data, `r1`=len, `r2`=sig, `r3`=sig_len | tanpa BL langsung; tail `b.w` dari wrapper `0x23C854` |
| `sec_type 0x249620` | `r0` diabaikan | `0x208C48` dispatcher DA, `0x23C6CC` init |
| `img_auth_required 0x23CBF4` | `r0`=indeks policy (bukan tanpa argumen) | `0x234BB0` part_load, `0x207EA4` env |

Koreksi kecil atas brutal10 §2.1.2: `0x23CBF4` menerima indeks;
kedua pemanggil mengisinya dari lookup nama `0x23CB7C` tepat
sebelumnya (`0x234BAA→0x234BB0`, `0x207EA0→0x207EA4`).

## 2. Cert-chain 0x249E8C + parser GFH 0x228F5C + cert1/cert2

### 2.1 Alur dan batas panjang

1. Nol-kan dua struct cert `0x8C` B + ctx `0x244` B (field sig-len
   `[ctx+0x100]=0x100`, `[ctx+0x204]=0x100`, hash-len
   `[ctx+0x228]=0x20`, `0x249E92–0x249F20`); buffer baca =
   alamat tetap `0x10B034` dari `0x23CD2C`, di-nol-kan `0x1000` B
   (`0x249F22–0x249F2C`, panjang dari `0x23CD44` yang **konstan
   return `0x1000`**, `0x23CD44–0x23CD48`).
2. Loop entri pertama: baca `0x800` B via callback `0x23CD5E`
   (= `partition_read 0x2349E4`, return harus == len diminta,
   selain itu tail error `0x2263F8`; batas partisi brutal10 §1.1),
   parse GFH `0x228F5C`, entri type 1 dicocokkan nama, offset
   maju 64-bit `adds/adc` sebesar `[cert+4]+[cert+0x24]`
   (`0x249FB2–0x249FC6`). Advance minimum `0x200` (lihat §2.2),
   monoton, berhenti di batas partisi — tidak ada loop tak
   berujung dari field ukuran.
3. Hash header entri cocok: `0x249CCC(buf, [cert+4]=0x200, pad 0)`
   → hash simpan stack `0x20` B (`0x249FDC–0x249FEC`).
4. Tahap cert1: baca+parse entri berikut, cek `0x249C30`
   (`[cert]==1`, `[cert+0xC]==0x2000000`, total
   `[cert+4]+[cert+0x24] ≤ 0x1000` else `0x100001`,
   `0x249C38–0x249C64`), baca badan sebesar total ke buffer
   `0x1000` yang sama (`0x24A028–0x24A04C`), verifikasi
   `0x24AA34(buf, total, ctx)`, cek pubk-hash policy
   `0x249C10` (indeks dari `[ctx+0x22C]` vs lookup nama
   partisi `0x23CB7C→0x23CC00`, mismatch `0x101000`).
5. Tahap cert2 pola sama: cek `0x249C7C`
   (`[cert+0xC]==0x2000002`, total `≤0x1000`), verifikasi
   `0x24AD50(buf, total, ctx, struct2)`, lalu banding `0x20` B
   `[struct2+0x24]` vs hash langkah 3 via `0x24AF00`
   (`0x24A0D2–0x24A0E6`, mismatch `0x101003`).
6. Semua gagal return kode ≠ 0; pemanggil assert (§6).

Jadi panjang badan cert dari storage **tidak** bisa melebihi
buffer: total dipaku `0x1000` sebelum baca badan, dan `[cert+4]`
selalu `0x200` dari parser (§2.2), sehingga `[cert+0x24]` efektif
`≤0xE00` atau ditolak — kecuali wrap aritmetika §7.4.

### 2.2 Parser GFH 0x228F5C (struct keluar 0x8C)

- Argumen panjang `r1` **diabaikan** (`movs r1,#0` di
  `0x228F5E`); parser membaca field sampai `[hdr+0x50]`
  tanpa tahu panjang buffer. Di pemanggil saat ini aman
  (buffer tetap `0x1000`, baca `0x800`, field tertinggi
  `+0x50`), tetapi antarmukanya sendiri tanpa batas — latent,
  bukan celah terjangkau.
- Magic `[hdr]==0x58881688` wajib, selain itu `0x101001` +
  `[out]=0` (`0x228F6C–0x228F72`, `0x22900E–0x229014`).
  `[out]=1`, `[out+4]=0x200` selalu (`0x228F74–0x228F84`).
- Cabang cert (`[hdr+0x30]==0x58891789`): salin
  `[hdr+0x3C]→[out+0xC]` (type), `[hdr+0x50]→[out+0x2C]`,
  `[hdr+0x2C]→[out+0x10]`, `[hdr+0x28]→[out+0x14]`,
  `[hdr+0x4C]→[out+0x18]`, `[hdr+0x48]→[out+0x28]`
  (`0x228F88–0x228FA0`); `[out+0x28]==0xFFFFFFFF` → `0x100002`
  (`adds #1; beq`, `0x228FA2–0x228FA4`); alignment
  `r6=[hdr+0x44]`, `r6>0x1000` → `0x100003`
  (`0x228FA6–0x228FAC`). Cabang non-cert: field-field itu 0,
  `r6=0x1000` (`0x228FB0–0x228FC6`).
- `[out+0x24]` (ukuran badan ter-align) =
  `r6 × udiv([hdr+4]−1+r6, r6)` via `0x201300`
  (`0x228FDE–0x228FF4`; `r6=0` → div-by-zero helper
  `0x2012AC`, hasil belum diaudit). Tanpa cek overflow:
  `[hdr+4]` besar membuat `[hdr+4]−1+r6` dan hasil kali wrap
  32-bit, sehingga `[out+0x24]` bisa kecil untuk ukuran
  deklarasi raksasa — inilah yang membuat cek total `≤0x1000`
  §2.1.4 bisa lolos dengan deklarasi tak masuk akal (§7.4).
- Nama: nol-kan `0x20` B di `[out+0x6C]`, salin `0x20` B dari
  `[hdr+8]` (`0x228FF8–0x229006`). Struct tepat `0x8C`, nama
  mengisi sampai byte terakhir: **nama 32 byte tanpa NUL tidak
  ter-NUL-kan**. Bandingkan parser header image `0x234ADC`
  yang memaku `strb 0,[hdr+0x27]` (`0x234AF6`). Konsumen nama
  cert memakai `strlen 0x23DF5C` + `strcmp 0x23DFD2` tanpa
  batas (`0x249F88–0x249FB0`) → overread melewati struct ke
  global sebelahnya (§7.3).

### 2.3 Cert1 0x24AA34 / cert2 0x24AD50 + ekstraktor OID

Keduanya: cek magic + `[hdr+0x30]==0x58891789`, type
`[hdr+0x3C]` ∈ {`0x2000000`,`0x2000001`} (cert1,
`0x24AA80–0x24AA92`) / `==0x2000002` (cert2,
`0x24ADB4–0x24ADB8`), lalu pointer TBS = `buf + [hdr+0x34]`,
panjang TBS = `total − [hdr+0x34]` (`rsb`, `0x24A996–0x24AAB0`
/ `0x24AD96–0x24ADB2`) **tanpa cek `[hdr+0x34] ≤ total`** —
offset lebih besar dari total membuat panjang wrap raksasa
untuk parser ASN.1 `0x24A784` (§7.4). Field `[hdr+0x34]`
berada di header GFH `0x200` B, bukan di dalam TBS bertanda
tangan yang diverifikasi sesudahnya.

Ekstraktor field `0x24A6A4(out, len, &outlen, type)` — inti
kelas CVE-2025-20730, terverifikasi disassembly sendiri:
loop selama pointer global parser ≠ 0 (`0x24A6E4–0x24A6EC`),
cari OID type `0x24A470`, parse nilai `0x24A2D0/0x24A280`
(type 4/5/0xA) atau `0x24A214` (lainnya); **sukses pertama
langsung keluar loop** (`cmp r0,#0; bne` ulang hanya bila
gagal, `0x24A73E–0x24A742`). Tidak ada cek duplikat, tidak
ada ikatan bahwa field yang diekstrak berasal dari TBS yang
sama dengan yang lolos verifikasi signature `0x24A7E4`
(cert1 `0x24AC30–0x24AC70`, cert2 `0x24AE10–0x24AE2A`).
Cert2 mengekstrak hash image `[struct2+0x24]` type `0xA`,
hash data `[struct2+0]` type 5, dan dua field versi type
6/9 (`0x24AE2C–0x24AE6A`); cert1 mengekstrak pubk-hash
`[ctx+0x208]` type 4 hanya bila type `0x2000001`
(`0x24ACDA–0x24ACF0`).

Kaitan ledger: persis mekanisme yang sudah dibuktikan emulasi
offline 21 Des (first-OID-wins, hash data tanpa ikatan TBS,
parse return 0 dengan TBS stok) dan bulletin MediaTek Nov
2025 mencantumkan MT6833, build acuan sebelum tambalan.
Sesi ini menambah bukti statis loop-nya di binary acuan
brutal10; penerimaan perangkat tetap belum terbukti dan
syaratnya tetap sudah bisa menulis image ke partisi —
preloader bercelah tidak jalan saat unit parkir BROM, jadi
ini bukan pintu unbrick, melainkan asuransi pasca-tulis.

Perbandingan di dalam cert1/cert2 (pubkey/sig vs ctx,
`0x24AB48–0x24AC46`, `0x24ADC6–0x24AE08`) byte-per-byte
early-exit atas data publik (kunci publik/signature), bukan
rahasia — bukan celah timing yang berarti di preloader lokal.

## 3. Hash image 0x24A14C + inti hash 0x249CCC

- `0x24A14C(addr, size)`: padding = `[struct_cert+0x24] −
  size` (`0x24A162–0x24A174`, struct dari GOT `0x269C4C`),
  hash `0x249CCC(addr, size, padding, out32, outlen 0x20)`,
  banding `0x20` B `0x24AF00` terhadap hash tersimpan global
  (GOT `0x269C5C`, `0x24A17C–0x24A18A`), mismatch `0x101004`.
  Hash penentu berasal dari ekstraksi cert2 §2.3, bukan dari
  header image — ikatannya sekuat ekstraktor itu.
- `0x249CCC(buf, len, pad, out, [sp]=outlen)`: `outlen ≤ 0x1F`
  → return −1; `pad > 0xF` → `0x101008`
  (`0x249CDC–0x249CE2`, `0x249D58–0x249D5E`). Maka `size`
  lebih besar dari `[struct+0x24]` membuat padding wrap
  raksasa > `0xF` = **gagal tertutup**, bukan hash parsial.
  `pad==0`: SHA-256 langsung `0x24B99A(buf,len,out)`
  (`0x249CEE–0x249CF8`). `pad 1..15`: jalur blok `0x10`
  (init `0x24B860`, update aligned-down `0x24B87E`, sisa +
  padding `0x24AED4`, final `0x24B944`, `0x249CFA–0x249D46`)
  — hash data + nol sampai alignment, sesuai ledger.
  Sukses diakhiri `0x249AB4(out, 0x20)` (byte-reverse).
- `0x24AF00` memcmp early-exit (`0x24AF04–0x24AF22`): yang
  dibandingkan hash publik dari cert vs hash image; tidak
  ada rahasia, tidak ada oracle jarak-jauh di preloader.
  Bukan celah.

Taint: `addr/size` dari header image storage (brutal10
§2.1.6–7, muat-sebelum-hash tetap catatan desain di sana);
host tidak mengendalikan keduanya.

## 4. Sig DA 0x249AB8 (satu-satunya antarmuka bertaint host)

Wrapper `0x23C854`: `sig_len != 0x100` → −1, selain itu tail
ke `0x249AB8` (`0x23C854–0x23C862`). Pemanggil dispatcher
(brutal10 §3) sudah memaku `len ≤ 0x60000`, `sig_len < len`,
tujuan DRAM tetap. Di dalam `0x249AB8(data, len, sig,
sig_len)`:

1. Buffer stack tetap: hash `0x20` B, salinan sig `0x100` B,
   hasil RSA `0x100` B, frame `0x240` (`0x249AB8–0x249AF4`).
2. Flag kunci-termuat global (GOT `0x269C48`) harus ≠ 0,
   selain itu print + return `0x10100C`
   (`0x249AFC–0x249B18`). Flag hanya disetel `0x249A80`
   sesudah muat kunci `0x100` B persis (len ≠ `0x100` → −1,
   `0x249A80–0x249AA4`).
3. Hash data `0x24B99A(data, len, hash32)` (`0x249B1A–
   0x249B28`, gagal `0x102004`); cek ulang `sig_len == 0x100`
   (`0x249B2A–0x249B2E`, gagal `0x101007`) — paku ganda
   wrapper + inti.
4. Salin sig `0x100` B ke stack, byte-reverse sig + kunci
   publik global `0x24AFD6`, operasi publik `0x24B85C`,
   reverse hasil (`0x249B30–0x249B6A`); verifikasi padding +
   hash `0x24B62A(hash, 0x20, hasil, 0x100, …, eksponen
   `0x800`, &flag)` (`0x249B76–0x249B8A`).
5. Sukses hanya bila return 0 **dan** flag keluar == 1
   (`0x249B90–0x249B98`); flag ≠ 1 → `0x102006`, return ≠ 0
   → `0x102005`. Tidak ada jalur sukses parsial.

Panjang host yang masuk antarmuka ini hanya `len` (sudah
dipaku pemanggil) dan `sig_len` (dipaku dua lapis); tidak ada
salin berpanjang host ke buffer tetap. Isi `0x24B62A/0x24B85C/
0x24B99A` (padding RSA, bignum, SHA-256) tidak diaudit
baris-per-baris sesi ini (§8) — vonis "bukan celah" hanya
untuk antarmuka + gerbangnya.

## 5. Gerbang keputusan: sec-type 0x249620 + img_auth 0x23CBF4

### 5.1 sec_type 0x249620

Baca struct sec global (GOT `0x269C38`, deref ganda
`0x249622–0x24962A`), field `+0`: `0x11` → return 1 (verify
aktif); `0x22` → return 1 iff getter efuse `0x24DA94`
return ≥ 1 (idiom `subs/rsb/adc` `0x24963A–0x249644`);
`0` → return 0 (**verify DA dilewati pemanggil**); nilai
lain → print + assert `sboot_state.c` baris `0x4A`
(`0x249646–0x24965C`). Argumen `r0` diabaikan. Struct belum
diisi (pointer 0) = deref NULL — urutan init pemanggil yang
menjamin, bukan cek di fungsi ini. Taint: seccfg/efuse
storage, bukan host (brutal10 §5). Risiko desain tetap:
tipe 0 dari seccfg korup/ter-craft mematikan verifikasi DA
tanpa gerbang efuse kedua.

Saudaranya `0x249678` field `+4` pola sama untuk jalur image
(argumen membedakan print), dipakai `0x249704` (flag sboot);
`0x24971C` lock state (pointer global 0 → nilai default 1,
selain itu `[struct+0xC]`, `0x24971C–0x249738`).

### 5.2 img_auth_required 0x23CBF4 → 0x23CAE0(indeks)

`0x23CBF4` = bit1 dari `0x23CAE0(indeks)` (`ubfx #1,#1`,
`0x23CBF6–0x23CBFE`). `0x23CAE0`: sboot `0x249704`, lock
`0x24971C` dinormalisasi (1,2→4; 3,4 tetap; lain→4,
`0x23CB02–0x23CB1A`), lalu byte policy tabel 18 entri
stride `0x1C` (GOT `0x269B90`): `[tabel + indeks×0x1C +
0x14]` bila sboot 0, `+0x16` bila sboot 1, 0 bila sboot
lain (`0x23CB38–0x23CB62`). **Indeks tidak dibatasi di dalam
kedua fungsi**; kedua pemanggil mengisinya dari lookup
`0x23CB7C` yang mengembalikan 0..17 atau **0 untuk nama tak
dikenal/NULL** (`0x23CB80–0x23CBE4`, cocok persis salah satu
dari 4 nama per entri via `0x23DF6C`). Konsekuensi: image
bernama tak dikenal memakai policy entri 0 — permisif atau
tidak bergantung isi tabel runtime dari sec config, tidak
terbaca offline (§8). Ini pertanyaan terbuka, bukan vonis
celah. Taint nama: header image/partisi storage; host tidak
mengendalikan.

## 6. Kegagalan assert (semua jalur di atas)

`assert 0x23604C(file, line, …)`: print, panggil
`0x236038` (dump tambahan hanya bila byte global GOT
`0x269B50` ≠ 0, `0x236028–0x236044`), lalu **selalu** tail
`0x235DD4`: print, jeda, `0x235E18: b 0x235E18` loop tak
berujung (`0x235DD4–0x235E18`). Tidak ada return ke pemanggil
di jalur mana pun — kegagalan cert/hash/sec-type =
hang fail-closed (reset hanya dari WDT/power, belum uji
perangkat). Menguatkan asumsi brutal10 §6 dari disassembly
langsung.

## 7. Vonis per kandidat

| # | Kandidat | Vonis | Bukti kunci |
|---|---|---|---|
| 7.1 | Cert2 first-OID-wins, hash tak terjangkar TBS (CVE-2025-20730) | **Celah parser nyata** (taint storage; syarat tulis partisi; bukan pintu host/BROM) | Loop ekstraktor `0x24A6E4–0x24A742`; ekstraksi cert2 `0x24AE2C–0x24AE6A`; ledger emulasi 21 Des + bulletin MT6833 |
| 7.2 | GFH `0x228F5C` abaikan argumen panjang | Bukan celah terjangkau; latent antarmuka | `0x228F5E`; pemanggil buffer `0x1000`/baca `0x800`, field ≤ `+0x50` |
| 7.3 | Nama cert 32 B tanpa NUL → strlen/strcmp overread | Celah batas kecil (DoS/OOB-read storage), bukan lolos-auth terbukti | Salin `0x20` ke `[out+0x6C]` struct `0x8C` `0x228FF8–0x229006`; konsumen `0x249F88–0x249FB0`; kontras `0x234AF6` |
| 7.4 | Wrap ukuran ter-align + `[hdr+0x34]` TBS offset tanpa cek ≤ total | Kandidat OOB-read parser ASN.1, belum terbukti eksploitasi | Wrap `0x228FDE–0x228FF4`; cek total hanya `0x249C54–0x249C64`/`0x249CA0–0x249CAE`; ptr/len `0x24A996–0x24AAB0`, `0x24AD96–0x24ADB2` |
| 7.5 | Total cert melebihi buffer baca | Bukan celah | Total `≤0x1000` dipaku `0x249C30/0x249C7C`; buffer tetap `0x1000` `0x23CD2C/0x23CD44` |
| 7.6 | Loop entri cert tak berujung | Bukan celah | Advance 64-bit ≥ `0x200` `0x249FB2–0x249FC6`; batas partisi `0x23CD5E→0x2349E4` |
| 7.7 | Padding hash wrap (size > deklarasi cert) | Bukan celah, gagal tertutup | `pad>0xF` → `0x101008` `0x249CE0–0x249CE2` |
| 7.8 | Memcmp hash early-exit | Bukan celah | `0x24AF04–0x24AF22`, data publik, tanpa oracle |
| 7.9 | Panjang sig DA dari host | Bukan celah antarmuka | `0x100` dipaku `0x23C854` + `0x249B2A`; flag kunci `0x249B08`; sukses flag==1 `0x249B94–0x249B98` |
| 7.10 | Sec-type 0 = verify DA mati | Risiko desain, bukan host-reachable | `0x249634–0x249638`; taint seccfg/efuse |
| 7.11 | Indeks policy img_auth tak dibatasi / default 0 | Terbuka: pemanggil membatasi 0..17; policy entri 0 tak terbaca offline | `0x23CAE0` tanpa cek; `0x23CB7C` default 0 `0x23CBD6–0x23CBE0` |
| 7.12 | Assert bisa kembali / lanjut tanpa verifikasi | Bukan celah | Hang `0x235E18`, tanpa return path `0x23604C–0x236068` |

## 8. Pengecualian eksplisit (sisir 99% sudut ini)

- Isi kripto internal `0x24B99A` (SHA-256), `0x24B85C`
  (bignum/RSA), `0x24B62A` (padding), jalur pad
  `0x24B860/0x24B87E/0x24B944`, dan parser ASN.1
  `0x24A470/0x24A2D0/0x24A280/0x24A214/0x24A784/0x24A5D8`
  dipetakan antarmuka + loop ekstraktor saja; kebenaran
  internalnya tidak diaudit baris-per-baris. Vonis 7.1
  bertumpu pada loop ekstraktor sesi ini + emulasi ledger,
  bukan audit ASN.1 penuh.
- Nilai runtime: isi tabel policy 18 entri, struct sec,
  lock state, global sebelah struct cert (dampak 7.3),
  dan perilaku div-by-zero `0x2012AC` (`r6=0`) tidak
  diketahui offline.
- Binary acuan brutal10 ≠ dump unit mana pun; build lain
  bisa geser offset/layout. Penerimaan perangkat atas 7.1
  belum terbukti (gerbang donor identik ledger tetap).
- Pemanggil tak langsung (vtable/callback) di luar scan BL
  mentah tidak tertutup; hitungan pemanggil = BL langsung
  (+ satu tail `b.w` sig DA yang terlihat).
- Perilaku hang assert vs WDT reset, dan storage korup
  nyata, belum uji perangkat — donor-only, tidak
  dieksekusi di sini. Tidak ada PoC dibuat.

## 9. Rekomendasi mitigasi vendor (pertahanan, bukan PoC)

1. Ekstraktor OID: tolak field duplikat dan ikat setiap
   field terekstrak ke TBS yang lolos signature (perbaikan
   kelas CVE-2025-20730) — satu-satunya celah nyata §7.1.
2. Parser GFH: hormati argumen panjang, cek overflow
   `[hdr+4]−1+r6` dan hasil kali alignment, tolak `r6=0`,
   NUL-kan nama cert di `[out+0x8B]` atau salin `0x1F`.
3. Cek `[hdr+0x34] ≤ total` (dan offset+panjang TBS dalam
   buffer) sebelum parser ASN.1 di cert1/cert2.
4. Sec-type 0 (verify mati) gerbang efuse permanen, bukan
   hanya field seccfg; nama image tak dikenal harus policy
   paling ketat, bukan entri 0.
5. Batas indeks di dalam `0x23CAE0` sendiri (defense in
   depth), bukan hanya di pemanggil.

## 10. Keyakinan

- Antarmuka + batas panjang lima fungsi (§1–§6): **tinggi
  (±90%)**, disassembly entry-persis + scan BL mentah.
- 7.1 celah parser: **tinggi** di lapis parser (loop
  statis sesi ini + emulasi ledger), **belum terbukti** di
  perangkat; bukan jalur host/BROM — keyakinan tinggi.
- 7.3/7.4: **sedang** sebagai cacat batas kode; dampak
  nyata (global sebelah, perilaku ASN.1 atas panjang wrap)
  pengecualian §8.
- Dampak keseluruhan: sudut seclib tidak memberi permukaan
  host baru. Yang hidup hanya 7.1 sebagai asuransi
  pasca-tulis sesuai ledger, plus catatan desain 7.10/7.11.
