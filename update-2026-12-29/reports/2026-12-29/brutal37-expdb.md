# Brutal37 — Struktur expdb/pllk_log LK acuan: apa yang oracle brutal27 benar-benar bisa buktikan

Offline murni. Tidak eksekusi, tidak sentuh HP, tidak flash/kirim/login/beli.
Tanpa PoC. Anonim: tidak ada token, socid, UUID partisi, atau isi data
perangkat di laporan ini.

Bahan: LK `lk_b_135_88ez.img` 2.097.152 B, sha256 dihitung ulang
`a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a`
(offset = offset file, VA = `0x48200000 + offset - 0x200`);
`brutal27-lk-dump.md`, `brutal28-recovery-state.md`,
`handshake-expdb.md`, `brutal11-lk-command.md` §3.3/§6,
`brutal13-lk-closure.md` §7, `brutal18-bcb-bootctrl.md`;
sampel expdb sehat 41.943.040 B sha256
`639087e95135149f5c157295a6df7a87004e2a355cc774cd62ea2cae69f9c281`
(dihitung ulang sesi ini; sampel unit sehat, bukan unit brick).

## Vonis ringkas

**expdb + `oem dump_pllk_log` adalah oracle riwayat boot yang jauh
lebih kaya dari kesan brutal27 §5 ("bocoran log untung-untungan"),
tapi asimetris dan tidak berintegritas.** Koreksi brutal27: pada
sampel sehat, baris `[GPT_LK][i]name=…, start_sect=…, nr_sects=…`
muncul di **18/18 boot** — peta GPT (nama/start/ukuran, bukan
header/CRC/GUID mentah) rutin bocor lewat log, bukan kebetulan.
Begitu juga slot+retry preloader, `AB_retry_count` LK, lock state
seccfg versi preloader, hasil cert/auth tiap image, jejak tool
preloader, dan command fastboot yang pernah diterima LK. Yang
**tidak** bisa dibuktikan oracle ini: isi BCB, bootctrl mentah
(magic/CRC/priority/successful kedua slot), state recovery
(menu/anti-crack/loan/USB — brutal28, itu userspace recovery,
bukan pllk), dan sesi DA/Phoenix sebagai peristiwa bernama.
Negatif tidak menutup apa-apa: boot yang assert di preloader dan
tidak mencapai LK kemungkinan besar tidak meninggalkan record baru
(handshake-expdb §2), record tidak punya timestamp/checksum, ring
16 entri menimpa yang lama, dan kepala record bisa berisi sisa
boot sebelumnya. Positif menentukan, negatif lemah — itu sifat
oracle ini.

## 1. Struktur expdb: ring 2 MiB + config/index di ekor

Dibedah dari `log_store_init` `0x4db18`, `read_emmc_config`
`0x4df6c`, save `0x4e404`, setter `0x4e0dc`/`0x4e210`, dan sampel:

- **Area log pllk = 2 MiB terakhir partisi** (`part_size-0x200000`
  s.d. akhir; sampel 0x2600000–0x2800000). Di luar itu expdb memuat
  wilayah lain (kedump/mrdump/ram_console/pstore, brutal13 §7;
  sampel: data mrdump mulai ±0x2500000, baris log
  `kedump: partiton 8[…-2500000]`). Dump expdb utuh karena itu
  juga membawa sisa crash kernel bila pernah ada — di luar pllk.
- **Config 0x34 B di `part_size-0x1000`** (offset persis =
  `part_size - [[dev+8]+0x14]`, sampel `expdb_write offset
  41938944 size 52`): `+0` magic `0x785690ef`, `+4` kursor tulis
  ring, `+8` 0, `+0xc` indeks entri berikut (0–15), `+0x10/+0x14`
  field `DISA`/`ENAB` printk-ratelimit (brutal11 §6 — menulisnya
  menimpa config ini), `+0x18` riwayat flag boot terkemas nibble
  (setter `0x4e210`: nibble lama digeser, argumen jadi nibble
  rendah; sampel `0x31131113`, baris `get last boot flag= 0x2/3/7`),
  sisanya nol di sampel. Validasi `0x4df28` hanya magic + kursor
  < `0x200000-0x1000`; config invalid → `read_emmc_config`
  **menulis ulang header** nol+magic (indeks/kursor reset, entri
  lama tertinggal yatim).
- **Index 16 entri × 12 B** sesudah config (`+0x34` di blok 4 KiB
  terakhir): `{type, start, end}` offset relatif ring. Type 1 =
  record pllk, type 5 = record lain (sampel: log GZ/kernel,
  ukuran halaman 0xa000). Entri berurutan kontigu; record yang
  melewati ujung ring **terbelah dua tulis** (ekor ring lalu awal
  ring, `end < start`), sampel entri 14 persis begitu. Indeks
  berikut di config+0xc menunjuk entri tertua berikutnya ditimpa;
  kronologi = mulai dari indeks itu **bila** ring penuh dan tidak
  ada tulis terputus. Tidak ada timestamp, checksum, atau nomor
  urut di entri/config/record — tulis terputus di tengah (data,
  lalu entri, lalu config: tiga `partition_write` terpisah di
  `0x4e404`) tidak terdeteksi kecuali dari rantai start/end yang
  tidak kontigu atau teks terpotong.
- **Pemicu save LK sempit**: caller langsung `0x4e404` hanya
  `mt_power_off` (`0x1bc0e`) dan `mtk_arch_full_reset`
  (`0x5be6e`). Record type-1 sampel ada dua rupa: ukuran persis
  align-4 (tulis LK) dan ukuran kelipatan halaman berpadding nol
  (diduga tulis kernel/AEE sesudah boot normal; keyakinan sedang).
  Jadi record per boot normal bukan jaminan dari LK sendiri.
- Record bukan "18 boot utuh" (koreksi kesan handshake-expdb):
  sampel 16 entri = 12 type-1 + 4 type-5, boot yang lebih lama
  sudah tertimpa, dan sebagian record type-1 adalah sesi fastboot
  (ada baris command), bukan boot normal.

## 2. Format pllk_log: snapshot buffer RAM, bukan transkrip bersih

- Buffer DRAM 0x40000 (`0x7ffbf000` sampel), header SRAM
  `0x11df00` sig `0xabcd1234`, header log berjalan `+0x34` sig
  `0xcdab3412`: `+8` off_pl (0x400), `+0xc` pl_size, `+0x14`
  off_lk, `+0x18` lk_size. Init LK (`0x4db18`) mensyaratkan kedua
  sig + buff_size 0x40000 + flag sram; gagal → status error
  (0x40/0x80/0x10), log tidak siap. Sukses: `off_lk =
  off_pl+pl_size`, `lk_size=0`, putchar LK (`0x4dda8`) meng-append
  sesudah log preloader sampai buffer penuh (status full, log LK
  berhenti tumbuh — bukan ring di dalam buffer).
- Save/dump mengambil **dari `buf_addr` sepanjang `pl_size+lk_size`**
  (align-4 saat save, cap 0x80000 tak pernah tercapai dari buffer
  0x40000). Kepala record sampel berisi baris LK boot sebelumnya
  (`LK_LOG_STORE:…start save pllk log`) **sebelum** `Preloader
  Start` boot ini, dan record tulis-LK berakhir terpotong di
  tengah baris. Kesimpulan aman: record = snapshot mentah buffer
  yang bisa memuat sisa stale di kepala dan kehilangan ekor;
  segmentasi wajib pakai penanda (`Preloader Start`, `boot to LK`,
  `welcome to lk`, timestamp `[ms]` LK) — urutan byte ≠ kronologi
  murni, baris terakhir hilang ≠ tahap itu gagal.
- **`oem dump_pllk_log` `0x2a54c`** (brutal11 §3.3, diverifikasi):
  ptr dari getter `0x4dee8` (`buf_addr`), panjang getter `0x4df14`
  (`lk_size+pl_size`), kirim INFO per chunk 0x14 B. Dua cacat
  format yang menentukan cara baca host: (1) hanya
  `floor(len/20)*20` byte terkirim — **sisa <20 B ekor dibuang**;
  (2) INFO adalah `snprintf("INFO%s")` (`0x290f4`) — chunk yang
  memuat NUL terpotong di NUL itu. Handler tidak memvalidasi
  ptr/panjang (wrapper log `0x193bc` memvalidasi, handler tidak).
  Ini log **boot yang sedang berjalan** (preloader boot ini + LK
  sampai saat command), beda dari expdb yang isinya record boot
  lampau. Suffix command diabaikan; hidup locked.
- Log preloader tanpa timestamp, log LK berprefix `[ms]` sejak
  start LK. Tidak ada tanggal/jam di record pllk (baris
  `kedump: current time` hanya kadang, dari RTC); urutan antar
  record hanya dari indeks ring.

## 3. Field penentu: apa yang terbukti bila barisnya ada

| Pertanyaan | Baris/field | Membuktikan | Tidak membuktikan |
|---|---|---|---|
| Slot aktif boot itu | `[AB] Current boot: Preloader_a/b`, `ab_suffix`, cert `part = lk_b` dst; LK `p_AB_suffix` | Slot preloader+image yang dimuat boot itu | Slot sekarang (bisa berubah sesudahnya), slot nonaktif sehat |
| Retry/successful | `[AB] ab_retry: N`, `boot_success is 1!`; LK `AB_retry_count: N` (`get_AB_OTA_param`, string `0xad784`) | Retry slot aktif saat boot itu, successful menurut preloader | Priority/successful/retry slot lawan, CRC/magic bootctrl, nilai misc mentah (brutal18: LK baca bootctrl hanya cek magic) |
| Bootctrl korup | String LK `[LK] boot_ctrl magic number is not match`, `skip bootctrl write because it's not inited`, `get_retry_count failed` | Magic bootctrl tak cocok saat LK init boot itu | Isi/CRC persis; absennya baris ≠ bootctrl sehat (level log) |
| Assert/auth gagal | Preloader `<ASSERT> %s:line %d`, `ASSERT FAIL at`, `[SBC] img auth fail(0x…)`, `cert verify …fail, ret =`, `Verification Fail`; LK `ASSERT at (%s:%d): %s` (`0x839f4`) | Tahap+image+line persis boot yang tercatat | Assert boot terakhir bila tak tercatat (§4); sampel sehat nol baris ini |
| Image dimuat | `[PART] Image with header, name/size/magic`, `img_auth_required`, `cert vfy`, `img auth ok` per image (sspm/lk/tee/gz/mcupm/pi_img) | Urutan muat + verifikasi lolos per image boot itu | Isi image sekarang; hash (tidak dicetak) |
| GPT | `[GPT_LK][i]name/start_sect/nr_sects` 18/18 sampel, `Parsing Primary GPT` | Peta nama/start/ukuran tabel yang diparse LK boot itu, primer vs sekunder | Header/entri mentah, CRC, GUID (ada di baris, jangan sebar), atribut; GPT sekarang bila berubah sesudah record |
| Lock state | `[SEC] SEC CFG is valid. Lock state is N`, `BR cmd is disabled`, `unlock is allow!`, env `unlock_erase` | State seccfg menurut preloader boot itu (sampel sehat state 3) | State sekarang; beda dengan dump seccfg brutal27 yang membaca isi kini |
| Tool/DA jejak | `[TOOL] USB enum timeout (Yes/No), handshake timeout(Yes/No)`, `Enumeration(End)`, `0xa0 sync time`, `ignore N bytes garbage`, `usb receive timeout`, `#T#bldr_handshake=`, `Tool connection is unlocked`, `[Tran] set da ver` | Ada/tidak host tool yang menyelesaikan enum+sync 0xa0 pada boot yang tercatat; handshake timeout = tidak ada tool boot itu | Nama tool (Phoenix tak pernah disebut), auth SLA, perintah DA, hasil flash; sesi DA yang mengambil alih boot itu tidak menghasilkan record LK boot itu |
| Fastboot sesi lampau | `[fastboot: command buf]-[…]-[len=…]` (sampel: getvar berulang) | Command persis yang diterima LK sesi itu | Respons/nilai getvar (tidak dicetak), hasil flash/erase |
| Boot reason/mode | `boot to LK by ATAG reason=N`, `kedump: boot_reason(N)`, `get last boot flag`, config+0x18 nibble | Kode reason boot itu + riwayat flag terkemas | Arti semantik penuh tiap kode di luar pemetaan brutal lain; isi BCB (LK hanya log `Load 'misc' … 6144 bytes`, bukan isinya) |
| Recovery (brutal28) | — | Hampir tidak ada: menu/anti-crack/loan/USB config adalah state recovery userspace, bukan pllk | Tidak bisa membuktikan unit pernah masuk recovery/menu/anti-crack dari expdb/pllk saja; paling jauh boot mode/reason LK yang mengarah ke sana |

## 4. Batas inferensi (yang paling sering disalahbaca)

1. **Asimetri penulis** (handshake-expdb, diperkuat §1): fatal
   handler preloader tidak flush expdb; save LK hanya di
   power-off/full-reset; record boot normal diduga dari kernel.
   Boot assert/tidak mencapai LK/kekurangan daya = kemungkinan
   tidak ada record baru. Record terakhir yang sehat **bukan**
   bukti boot sesudahnya sehat — bisa jadi boot sehat terakhir
   sebelum kerusakan.
2. **Record terakhir ≠ boot terakhir.** Urutan hanya indeks ring
   16; type-5 kernel menyela; record bisa terbelah wrap; kepala
   stale; ekor terpotong (save) atau <20 B dibuang + NUL memotong
   chunk (dump_pllk). "Terpotong di tengah log preloader tanpa
   `boot to LK`" hanya bukti kuat bila potongan itu bukan ekor
   record yang memang terpotong format.
3. **Semua field adalah snapshot boot yang tercatat**, bukan state
   kini: slot/retry/lock/GPT bisa berubah oleh sesi sesudahnya
   (termasuk sesi DA/Phoenix yang justru tidak tercatat).
   Membandingkan record terakhir vs oracle kini brutal27
   (getvar slot, `oem lks`, dump seccfg/preloader) adalah cara
   sah mendeteksi perubahan antarwaktu; menyamakan keduanya tidak.
4. **Tidak ada integritas**: tanpa CRC/timestamp/nomor urut,
   record bisa tertimpa sebagian, config bisa ter-reset oleh
   `read_emmc_config`/`oem printk-ratelimit`, dan teks log adalah
   keluaran printf firmware — baris absen bisa berarti level log,
   buffer penuh, atau tahap tak tercapai. Tiga sebab itu tidak
   terbedakan dari absennya saja.
5. **DA/Phoenix**: yang terbukti hanya "tool menyelesaikan
   enum+sync pada boot tercatat" atau "handshake timeout".
   Sesi yang sukses mengambil alih (DA jalan, LK tidak) secara
   struktural tidak meninggalkan record LK; jejaknya hanya tidak
   langsung di record berikutnya (image/slot/lock berubah,
   cert/auth hasil baru). Klaim "Phoenix pernah/sudah flash X"
   tidak bisa ditutup dari expdb/pllk saja.
6. Sampel acuan sehat+unlocked; unit brick locked bisa beda level
   log, isi buffer, dan apakah LK tercapai sama sekali. Semua
   vonis di atas bersyarat LK fastboot menjawab (brutal27 §7)
   atau expdb terbaca lewat jalur lain yang sah.

## 5. Urutan baca bila LK tercapai (locked, baca murni)

1. `oem dump_pllk_log` dulu (log boot ini; rakit INFO, sadari
   ekor <20 B + potongan NUL), lalu getvar slot/secure/unlocked
   + `oem lks` (snapshot kini pembanding record).
2. `oem dump expdb` utuh sebelum command tulis apa pun —
   terutama **sebelum** `oem printk-ratelimit` (menulis config
   expdb) dan sebelum `set_active`/`reboot-fastboot` (menulis
   misc, brutal27 §7). Parse: config → indeks → entri kronologis
   → segmentasi record per penanda → field §3.
3. Dump `seccfg`/`preloader`/`lk` aktif (brutal27) untuk state
   kini; selisih terhadap record terakhir = perubahan antar sesi.
4. Jangan probe tulis untuk "memancing log": save hanya di
   power-off/full-reset, dan reboot menghancurkan buffer boot ini
   yang belum tersimpan.

## Pengecualian eksplisit

(a) Arti kode boot_reason/last-boot-flag dan penulis record
type-5/kernel tidak ditutup byte-per-byte sesi ini. (b) Layout
expdb di luar ring 2 MiB (kedump/mrdump) hanya dipetakan kasar.
(c) Isi expdb/pllk unit brick, slotnya, dan apakah LK-nya
tercapai tidak diketahui offline. (d) LK slot/build lain bisa
beda string/level log.

**Vonis akhir brutal37: expdb adalah ring 16 record tanpa
integritas di 2 MiB ekor partisi (config 0x34 + index 12 B/entri),
pllk_log adalah snapshot buffer RAM 0x40000 yang dikirim
dump_pllk_log dengan ekor <20 B dibuang; bila LK tercapai,
keduanya membuktikan slot+retry, lock state, hasil cert/auth,
peta GPT, jejak tool preloader, dan command fastboot dari boot
yang tercatat — tapi tidak membuktikan BCB/bootctrl mentah,
state recovery, sesi DA/Phoenix bernama, maupun state kini, dan
ketiadaan record assert tidak membuktikan assert tidak terjadi.**
