# Brutal23-B — Blob signer RS4 `fce5968b` + peta wrap/boot_to DA1 MT6768 vs MT6833

Offline read-only, 30 Des 2026. Tidak ada unduhan, PoC/payload/
flash/pesan, HP tidak disentuh. Acuan `brutal22-k1k2-oracle.md`,
`brutal8-da1-wrap.md`, `brutal9-da1-sisa.md`, `brutal12-da2023.md`.
Semua hash/offset/PSS/disassembly dihitung ulang run ini dari
berkas lokal (Capstone 5.0.7 pytools). PSS manual MGF1-SHA256,
e=65537, salt 32 B, trailer `0xBC`, DB[0] `0x00/0x80` diterima
(brutal22).

**VONIS: (1) Blob RS4 `fce5968b…` TETAP belum terverifikasi
signer DA — dan sekarang batasnya persis: tidak ada satu pun
region DA lokal yang ditandatanganinya, dan tidak ada DA
MT6789 (chip RS4/G99) sama sekali di bahan lokal, jadi uji
penentunya memang belum bisa dijalankan offline. Layout-nya
sekuat analogi bisa: slot persis K2, dua salinan, identik di
semua varian preloader RS4 lokal. Label yang sah tetap
"kandidat modulus signer-DA RS4", bukan K2-RS4 terbukti.
(2) Peta wrap DA1 MT6768 Sec-2024 adalah peta yang sama
kelasnya dengan MT6833: boot_to/framing/recv-DMA chunk
`0xFC00`/cache-clean/MMU/stack/jendela stack→flag identik
semantik, nomor chunk penentu (stack #49971, flag/ctx/TTBR
#49972) tidak berubah karena stack/BSS-base sama. Yang
bergeser hanya isi kode: recv-loop+literal-pool tertimpa
lebih awal (#49965 vs #49968) dan urutan di dalam chunk
#49972 (status-gate dulu). Tidak ada gerbang wrap yang
membaik/memburuk material, dan DA MT6768 bukan jalur baru
untuk P661N — nilainya bukti signer K2 lintas chip +
generiknya layout wrap lineage DA1 Transsion.**

## 1. Blob RS4: identitas + layout (terverifikasi run ini)

- Sumber: `rs4-g99-bug-check/fw/preloader.img` 370.796 B
  sha256 `affd561c…8d63`; raw `preloader_raw.img` 366.700 B
  `ea660b46…679`; v1248 raw `26049a8e…e53`.
- K1 compiled-in file `0x59770` (.img; raw `0x58770`), blob
  256 B tepat sesudahnya file `0x59870` (raw `0x58870`):
  sha256 penuh
  `fce5968b598ee65eb5e9323d6a5aa6def8b6c14ec44a8844e6a6a26d41f20fb0`,
  head `bc205d71…`, tail `…1c52515`, bitlen 2048, ganjil,
  tanpa faktor kecil ≤37 — bentuk modulus RSA sah, sama
  kelas K1/K2. K2 P661N nol kemunculan di preloader RS4.
- **Baru vs brutal22: blob ada DUA salinan** per preloader
  RS4, bukan satu: file `0x54C50` dan `0x59870` (.img;
  raw `0x53C50`/`0x58870`; varian RPMB_KEY bergeser
  `0x55378`/`0x59FB8`). Identik di semua varian lokal:
  fw, fw-v1248, UFS/eMMC, SBOOT_DIS, RPMB_KEY. Jadi blob
  bukan artefak satu build/varian — kunci tertanam stabil
  lintas versi RS4 yang ada.
- Slot sesudah-K1 persis slot K2 di P661N: di kedua
  preloader urutannya K1 → blob/K2 → tabel cert
  (`0, ptr, 0,0,0, 0x30001, …` pola u32 sama persis,
  hanya nilai ptr beda). Ini analogi layout terkuat yang
  bisa didapat tanpa DA RS4 — tetap analogi, bukan bukti
  peran. Salinan pertama `0x54C50` konteksnya tidak
  teridentifikasi run ini (didahului tabel kecil
  `…0x05500AA0`, diikuti data entropi tinggi); tidak
  diklaim cert/key-table tertentu.

## 2. PSS oracle blob: nol hit, nol bahan penentu

Cakupan run ini: **28 kontainer DA lokal** (magic
`MTK_DOWNLOAD_AGENT`; rea-cases da-*/authzip/mtkclient-Loader,
kandidat-da-luar, files/references/bug-hunt-matot) diparse
entri stride `0xDC` (loader lama `0xD8`), region
buf/len/addr/offset/siglen per entri → **579 region unik**;
ditambah **24 berkas DA standalone unik** (DA1/DA2 lepas).
Yang diuji PSS: **485 region/berkas unik >10 KiB**,
msg = isi minus tail sig `0x100`, sig = tail `0x100`.

| Uji | Hit |
|---|---|
| Blob PSS-SHA256 e=65537 | **0 / 485** |
| Blob terbalik (modulus rev) | 0 |
| Blob, sig terbalik | 0 |
| Blob PSS e=3 | 0 |
| Blob PSS-SHA1 / PSS-SHA384 | 0 / 0 |
| Blob PKCS#1 v1.5 SHA256 | 0 |
| K1 PSS-SHA256 (kontrol negatif) | 0 |
| **K2 PSS-SHA256 (kontrol positif)** | **tepat 5** |

Kontrol positif persis brutal22: DA1/DA2 MT6833 2023
(`e3b53693…`/`aa612896…`), DA1/DA2 MT6833 2024
(`df464021…`/`484627c1…`), DA1 MT6768 Sec-2024
(`6df2a303…`, salt `3195ebc7…`). Metode valid; nol-nya
blob bukan artefak pemeriksa.

Sebab nol-nya struktural, bukan vonis negatif: **entri
chip `0x6789` = 0** di 28 kontainer itu (MT6768 5 entri,
MT6833 18, sisanya chip lain/loader lama/V6). Kontainer
besar lokal (SPFT `MTK_AllInOne_DA.bin`/`DA_PL.bin` 2021,
`MTK_DA_V5.bin` 2023, `MTK_DA_V6.bin`) semuanya berhenti
sebelum/tanpa MT6789. Tidak ada DA RS4 kandidat lokal
dalam arti apa pun — bukan "DA RS4 gagal PSS", melainkan
bahannya tidak ada. Satu region DA1/DA2 MT6789 Transsion
saja cukup memutusnya dengan oracle yang sama; mengambilnya
di luar tugas run ini (tanpa unduh).

Uji ekor image RS4 (lk/mcupm/preloader/vbmeta, tail `0x100`
sebagai sig atas sisanya): blob gagal semua — tapi uji ini
tidak menentukan, karena image cert MTK tidak berbentuk
code‖sig DA (kontrolnya: K1 pun gagal bentuk yang sama,
preloader RS4 malah lolos struktur PSS lalu H-mismatch).
Tidak dipakai sebagai bukti peran/bukan-peran.

Konsekuensi: sebaran signer yang terbukti tetap brutal22 —
K2 = signer DA Transsion MT6833+MT6768; K1 = root image
lintas MT6833/MT6789/MT6768-DA2. Apakah RS4 memakai signer
DA sendiri (`fce5968b…`) atau K2 juga, **tidak terputus
offline**; dua-duanya konsisten dengan semua bahan lokal.
Untuk P661N tidak ada yang berubah: blob RS4 tidak
menandatangani DA mana pun yang bisa dipakai/dibuktikan
di sini.

## 3. DA1 MT6768: identitas

Kontainer `Tecno_Infinix_Da_MT6768_Sec_2024_patch.bin`
635.520 B sha256 `d4064ad2…`, versi kontainer
`MTK_AllInOne_DA_v3.3001.2020/12/09.10:12_536568`
(string kontainer lama; isinya patch Sec-2024).

| Region | File | Len | VA | sha256 |
|---|---|---|---|---|
| DA1 | `0x39DC` | `0x3F208` (258.568) | `0x200000` | `6df2a3036287a36a…cc5d6` |
| DA2 | `0x42BE4` | `0x5869C` (362.140) | `0x40000000` | `feee888e…f760` (code-only, siglen 0) |

- DA1 build string `Dec 6 2023` (file `0x2E1B9`) — hari
  yang sama dengan DA1 MT6833 2023 (brutal12 §1). Satu
  lineage build Dec-2023, beda chip. DA2 string
  `Transsion Customized. 2023-12-11.` (file region
  `0x46EA9`), K1 di kontainer file `0x99034` (region
  `0x56450`) — OEM-custom DA2 = K1 seperti MT6833-2024
  (brutal22 §4), bukan M23.
- DA1 lolos PSS K2 (salt di §2); DA2 code-only tanpa sig
  (patch), hash tertanam di DA1 file `0x2DF84`
  (VA `0x22DF84`) = SHA256(DA2 code utuh 362.140 B)
  `feee888e…` terverifikasi hitung — persis pola MT6833
  (hash code DA2 saja, sig di luar hash).
- crt0 identik bentuk MT6833: SCTLR `orr #0x1800`
  `0x20006C–74` (I-cache selalu nyala), IRQ/FIQ dimask,
  literal image `0x200000–0x23F110`, stack-top `0x271000`,
  BSS `0x270000–0x278C30`, main `0x201500`. Image lebih
  kecil (end `0x23F110` vs `0x251920` MT6833-2024), BSS
  lebih panjang, stack/BSS-base sama persis.
- Registrasi handler `0x204510`: **22 perintah**, termasuk
  ekstra `0x40010` (seperti MT6833-2023, dihapus di 2024),
  tanpa `0x80007`. `cmd_boot_to` major `0x10008` →
  handler `0x202149` (impl `0x202148`).

## 4. boot_to + framing + recv: semantik sama

- Handler `0x202148`: push {r4–r7,lr}, sub sp `#0x54`,
  lokal sama persis offset MT6833 ([sp+4] status, [sp+8]
  len, [sp+0x10] header `0x10`, len di [sp+0x18], hashbuf
  [sp+0x20] `0x30`). Urutan sama: recv header via vtable
  [ctx] `0x202176–78`, len=[sp+0x18] `0x20217A`, tujuan
  tetap `mov.w r0,#0x40000000` `0x20217C`, recv blob
  `0x202184–86`, **nol clamp len/alamat**. SHA wrapper
  `0x22C800` (outlen dipaksa `0x20`), banding byte-per-byte
  lawan hash `0x22DF84`, literal hash-ptr pool `0x2022D0`
  dimuat ulang tiap iterasi `0x2021E2`. Mismatch ⇒
  `0xC0070004` + memset CPU `0x40000000` sepanjang len
  (`blx 0x200538` `0x20221A`, memset MT6768 `0x200538`
  vs MT6833 `0x200550`) — ikut membungkus. Cocok ⇒
  boot-arg global sama persis VA `0x271020` (magic
  `0xFE4A4D42`)/`0x271158`/`0x271310`/`0x2713C0`, jump
  `0x40000000` `0x2022A6`.
- Error SHA: jalur 2023, bukan 2024 — SHA return ≠0 hanya
  log lalu jatuh ke banding hashbuf yang sama
  (`0x2021C8–DA`), bukan bypass (brutal12 §2.2 berlaku
  apa adanya).
- Framing paket 12 B `0x2030A4`: push8+sub`0x80`, header
  recv via vtable+8 `0x2030CA–CC`, magic `0xFEEEEEEF`
  cmp `0x2030CE–D4`, `*len` vs header[8] `0x2030E2–EA`,
  `*len=header[8]` `0x2030F8`, recv payload `0x2030FC–100`.
  Len efektif tetap field payload header kedua,
  host-controlled 32-bit, nol clamp (brutal9 §7).
- Transport wrapper recv `0x207098`: len>`0xC` → DMA
  `0x2069E8`, len≤`0xC` → PIO byte `0x2069A0`. Recv DMA
  `0x2069E8` push8: status gate `bl 0x205564; cmp #1`
  `0x2069FC–206A02` (≠1 → PIO `0x206A74`), chunk
  `sb=min(sisa,0xFC00)` `0x206A0A–18`, setup endpoint
  `bl 0x205590` `0x206A30`, **cache-clean
  `blx 0x2003A8(buf,sb)` `0x206A3A` sebelum start**
  `bl 0x205550` `0x206A42`, poll flag done `[0x277E44]`
  `0x206A46–4E`, IRQ-status `bl 0x205408` `0x206A50`
  (spin MMIO `0x11200C00`, nol timeout), aktual
  `bl 0x205530` (ldrh [desc+0xC]), `sisa-=aktual;
  buf+=aktual` 32-bit membungkus `0x206A6E–70`, nol clamp,
  nol cek aktual≤chunk. Send DMA `0x2067C4` chunk
  `0xFC00` yang sama. Cache-clean ARM `0x2003A8`
  (DCCIMVAC `0x2003B0` per 64 B) dan ICIALLU tepat 3 situs
  `0x200200/0x20024C/0x20040C` — VA sama persis MT6833,
  nol ICIMVAU, nol tulis VBAR di jalur ini.
- MMU: builder `0x200EE4`, init `0x201050`, map VA `0x0`
  ukuran `0x40000000` attr 0 + VA `0x40000000` ukuran
  `0xC0000000` attr `0x1C` (`0x20105A–78`) — **seluruh
  0–4 GiB RW+exec, tidak ada lubang VA**, sama brutal8 §2.
  TTBR tabel `0x277B80` (vs `0x273BC0`). Syarat sama:
  init hanya dari ram_test (`bl 0x201050` `0x2132AA`),
  flag `.data` `0x22D990` init 1, dibersihkan sesudah
  enable; boot_to tanpa ram_test = MMU warisan preloader.
- WDT pet `0x20FD34` (`str 0x1971 → [0x10007008]`),
  caller BL tunggal `0x22A960` (kelas EMI/training),
  **nol pet di closure recv** (status/setup/cache/start/
  IRQ/actual/checksum) — gerbang WDT/sesi ±3 GiB tanpa pet
  sama persis brutal9 §4.

## 5. Urutan timpa wrap MT6768 vs MT6833 (chunk `0xFC00`, 0-based)

| Chunk# | MT6768 | MT6833-2024 (brutal9 §3) |
|---|---|---|
| #49932 | menyeberang `0xFFFFFFFF`, BootROM `0x0` @off `0x3000` | sama |
| #49964 | crt0, cache-clean `0x2003A8`, memset, handler `0x202148`, literal hash-ptr `0x2022D0` | sama kelas (handler `0x20233C`) |
| **#49965** | **recv DMA `0x2069E8` + literal pool `0x206AB8`** (ctx `0x27709C`/status `0x27664C`/done `0x277E44`) | masih kode tengah |
| #49967 | hash const `0x22DF84` | — |
| #49968 | akhir image `0x23F110` | recv loop+pool+hash `0x23B740` |
| #49969–70 | gap (image sudah habis) | akhir image/gap |
| **#49971** | **BSS `0x270000`, stack aktif, boot-arg** | **sama** |
| **#49972** | status `0x27664C` @off `0x364C` → ctx `0x27709C` @`0x409C` → deskriptor `0x277644` @`0x4644` → TTBR `0x277B80` @`0x4B80` → done `0x277E44` @`0x4E44` | ctx `0x2735B4` @`0x5B4` → TTBR @`0xBC0` → done/status @`0x4230` |

Konsekuensi, persis:

1. **Jendela urutan bersih tidak berubah**: berhenti
   sesudah #49971 (stack/saved-LR tertimpa), sebelum
   derail flag/ctx #49972. Ini sifat layout stack/BSS
   bersama (`0x270000/0x271000`), bukan kebetulan MT6833.
2. Recv-loop+pool tertimpa 3 chunk lebih awal tidak
   mengubah balapan: I-cache resident untuk closure recv
   (working set sekelas <1 KiB: recv ~`0xC8` B, setup
   `0x205590`, IRQ `0x205408`, cache-clean set sendirian
   seperti brutal9 §1) — fetch byte host di cache-clean
   tetap praktis tidak terjadi; yang dibaca segar adalah
   data (literal pool tiap iterasi, flag/ctx/stack).
   Pool tertimpa lebih awal hanya berarti nilai pointer
   host-controlled lebih lama — urutan gerbang sama.
3. Di dalam #49972, status-gate MT6768 (`0x27664C`)
   tertimpa **sebelum** ctx/deskriptor/TTBR/done, urutan
   terbalik dari MT6833. Derail pertama yang mungkin
   tetap di chunk yang sama: poll done / status cmp #1
   iterasi berikut / ctx endpoint. Kelas crash/hang
   default bila stream diteruskan jauh: sama.
4. SHA/hash di belakang semuanya, sama: hash const dan
   literalnya tertimpa (#49967/#49964) sebelum SHA bisa
   jalan; inti SHA HW alamat-64-bit (wrapper `0x22C800`
   → core `0x22C784`) — fixed-point mati dua arah seperti
   brutal9 §6, kelasnya tidak diaudit ulang bit-per-bit
   di MT6768.
5. Gerbang donor yang menentukan identik daftarnya:
   decode DRAM ≥3 GiB, DMA BootROM/gap `0x120000–0x200000`,
   cabang chunk #49932, WDT tanpa pet, I-cache
   associativity, isi dinamis #49972. Tidak satu pun
   terjawab oleh peta MT6768 untuk MT6833 — HW beda chip.

Relevansi ke P661N: nol sebagai jalur. DA1 MT6768 memang
ditandatangani K2 dan VA load sama `0x200000`, tapi isi
EMI/DRAM/USB-init-nya chip MT6768; signer lolos ≠ DA jalan
di MT6833, dan gerbang D7/chip preloader P661N tidak
diuji di sini. Nilai buktinya dua: (a) signer K2 lintas
chip terkonfirmasi lagi dari sisi struktur DA (build
Dec-2023 yang sama), (b) wrap adalah sifat generik
lineage DA1 Transsion, bukan cacat khusus satu build
MT6833 — peta brutal8/9 tidak perlu digambar ulang untuk
generasi/chip tetangga, cukup tabel geser seperti §5.

## 6. Pengecualian eksplisit (99%)

- Peran blob RS4: layout + bentuk modulus saja; peran
  signer-DA belum uji PSS karena DA MT6789 lokal tidak
  ada. Salinan pertama `0x54C50` konteksnya tidak
  teridentifikasi. Scan PSS cakupan 28 kontainer + 24
  standalone di §2, bukan seluruh workspace; region
  terkompresi/terenkripsi di arsip besar tidak terlihat.
- MT6768: absolut stack bersyarat frame transport/vtable
  runtime (sama brutal9 §9); ukuran/associativity L1I,
  keadaan MMU/D-cache/VBAR/WDT warisan, decode DRAM,
  perilaku DMA BootROM/gap/chunk penyeberang — donor-only,
  tidak ada di binary ini. Inti SHA 64-bit dinilai sekelas
  dari wrapper, tidak di-disassembly penuh. Isi handler
  selain boot_to/registrasi tidak diaudit baris-per-baris.
- Nol eksekusi perangkat. Laporan ini tidak menggeser g,
  probabilitas wrap/unbrick, atau urutan kandidat DA
  P661N (utama tetap pasangan MT6833 terbukti, brutal12 §6).
