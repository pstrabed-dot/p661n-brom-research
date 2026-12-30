# Brutal58 — Hunt publik dump BootROM MT6833 persis (30 Des 2026)

Akses 30 Des 2026 ±13.34 WIB. Publik anonim saja: Moli +
browser.search + GitHub API tanpa token. Tanpa login, beli, kirim
pesan, sentuh HP. Unit brick anonim.

Label: [PRIMER] dibuka/diunduh/dibedah sesi ini; [SEARCH] hasil
indeks pencarian; [EKSTRAP] ekstrapolasi ke MT6833.

## Vonis: NOL jujur

**Dump BootROM (mask ROM) MT6833 persis tidak ditemukan publik
sesi ini.** Bukan "tidak ada di dunia" — yang terbukti: tidak ada
di katalog arsip terbesar, mirror-nya, fork terbarunya, hasil
search GitHub/XDA/web dengan nama-nama yang masuk akal, dan repo
dump MediaTek lain yang ketemu. Grup privat / lampiran tak
terindeks / file bernama acak tetap tidak terjangkau — itu sisa
ketidakpastian, bukan lead.

Yang ada publik soal MT6833+BROM hanya: payload Kamakiri2
(`mt6833_payload.bin`, 0x264 byte, bukan ROM), log mtkclient
brand lain yang sudah parkir BROM, DA/preloader dump, dan repo
rescue Samsung. Tidak satu pun mask ROM-nya.

## 1. Zenofex/SoC-BootROMs — katalog + tree penuh [PRIMER]

- Moli fetch https://github.com/Zenofex/SoC-BootROMs (46.191 byte
  markdown): MediaTek **48 image**, MT65xx–MT68xx.
- GitHub API anonim `git/trees/main?recursive=1`: 220 path,
  63 di `mediatek/`, `truncated=false`. Grep `6833` di semua
  path = **0**. Yang segenerasi ada persis:
  `mt6761, mt6765, mt6768, mt6771, mt6789, mt6853, mt6855,
  mt6877, mt6893, mt6895` (+ lama 6572–6753, 8127–8735w,
  7 composite MT65xx/83xx). MT6833/MT6835/MT6873/MT6878/MT688x/
  MT6781/MT6785 absen semua.
- HEAD sesi ini `ee96021b` 2026-12-29T06:25:55Z (merge PR #77,
  katalog MDM9607/Amlogic — bukan MediaTek). `pushed_at`
  2026-12-29T06:25:57Z, forks_count 56.
- Fork: 50 fork terambil API, 12 terbaru di-compare ke upstream
  `main`: teratas `cailuoli520` identical (ahead 0/behind 0),
  11 berikutnya behind 5–43, **ahead 0 semua** — tidak ada fork
  baru yang membawa file ekstra. Sisa fork lama tidak di-compare
  satu-satu (rate limit anonim IP bersama); yang terbaru saja
  yang bisa membawa dump baru dan semuanya bersih.
- Mirror shomy di FrogDepot, Moli fetch
  https://git.kaerulabs.com/shomy/SoC-BootROMs (48.443 byte):
  katalog sama 48 MediaTek, `mt6833` 0 hasil, commit teratas
  folder mediatek "Add MT6853 and MT6737 bootroms".

## 2. GitHub search + repo dump lain [PRIMER API anonim]

- `search/repositories?q=mt6833+bootrom` → total 1:
  `pstrabed-dot/p661n-brom-research` (repo riset sendiri).
- `q=mt6833+brom` → 2: `triath/samsung-mtk-brom-rescue`
  (Galaxy A14 5G MT6833, script mtkclient + write BROM, bukan
  dump ROM) + repo sendiri.
- `q=dimensity+700+bootrom` → 0. `q=mediatek+bootrom+dump` → 3:
  `RuslanZS/MT6261_BootROM` (MT6261 saja),
  `xcacu06/MediaTek-BootROM` (lihat §4), `Elahirad/mtkflash`
  (tool MT6261, tanpa dump).
- `q=mediatek+bootroms` → 11, yang relevan dicek tree-nya:
  `R0rt1z2/mediatek_bootrom` = source MT62XX lama (83 file,
  6833 0), `boardswarm/mediatek-brom` = implementasi protokol
  Rust (16 file, 6833 0), sisanya kamakiri/amonet/tool.
- Catatan batas: GitHub code search butuh login — tidak dipakai
  (aturan anonim). Search repo + tree + fork compare yang jalan.

## 3. XDA + web umum [SEARCH + PRIMER Moli]

Query browser.search sesi ini (13): `MT6833 bootrom dump
brom.bin github`; `"mt6833.bootrom" OR "mt6833_brom"`;
`Zenofex SoC-BootROMs mediatek mt6833`;
`site:xdaforums.com MT6833 bootrom dump BROM`;
`"check_brom_cmd_disabled" MediaTek bootrom`;
`"mt6833" "bootrom.bin" OR "brom.bin" -payload`;
`github "SoC-BootROMs" fork mediatek`;
`"Dimensity 700" bootrom dump mask ROM`;
`site:github.com mt6853 bootrom mt6877 bootrom dump`;
`"mt6833.bootrom.bin" OR "6833.bootrom" OR "BROM-MT6833"`;
`gitlab codeberg mediatek bootrom dump mt6833`;
`"0xc975e033" bootrom`; `archive.org mediatek bootrom dump`.

Hasil yang bukan noise, semuanya BUKAN dump MT6833:
- XDA REVVL 6 Pro 5G MT6833: dump firmware/scatter/preloader/
  boot/seccfg, bukan mask ROM.
  https://xdaforums.com/t/wingtech-t-mobile-revvl-6-pro-5g-128gb-mt6833-us-android-13-firmware.4664987/post-89646709
- XDA log mtkclient MT6833 (target config 0xe / 0xe1, BROM mode
  detected, `mt6833_payload.bin` 0x264) — bukti brand lain bisa
  parkir BROM, bukan dump, bukan Transsion.
  https://xdaforums.com/t/resolved-please-help-me-get-back-to-stock-rom.4504227/
  https://xdaforums.com/t/bricked-cricket-dream-preloader-wiped.4706839/post-89853700
- XDA Tecno Spark 10 5G (MT6833, Transsion): log auth bypass
  "Switch preloader to bootrom...done" lalu dump preloader SRAM
  timeout — bukan mask ROM, bukan parkir 0x0003 terbukti.
  https://xdaforums.com/t/tecno-spark-10-5g-ki8.4694345/
- Jebakan nama di thread auth-bypass XDA: `bootrom_337.bin`
  128 KB — Moli baca halamannya: 0x337 = hw_code **MT6753**,
  bukan MT6833. `bootrom_766.bin` = MT6765/6762.
  https://xdaforums.com/t/mod-dev-mediatek-mtk-auth-bypass-sla-daa-utility.4232377/page-5
- `check_brom_cmd_disabled` / `0xc975e033` di web: satu-satunya
  dekompilasi publik tetap shomy KY-42C **MT6761**
  (https://itssho.my/blog/article/unlocking-kyocera-ky42c,
  terbit 6 Jul 2026). Tidak ada versi MT6833.
- bypass_payloads/DeepWiki: tabel alamat MT6833
  (send_usb_response 0x48f3, usbdl_ptr 0xdfe0, cmd_handler
  0xedad, bladdr 0x102844/0x106b54) — artinya seseorang pernah
  punya offset ROM MT6833 untuk payload, tapi dump-nya sendiri
  tidak diterbitkan di situ. Payload ≠ ROM.
  https://deepwiki.com/chaosmaster/bypass_payloads/6.1-modern-generation-socs
- archive.org/GitLab/Codeberg: nol arsip dump MTK relevan.

## 4. Temuan sampingan baru: xcacu06/MediaTek-BootROM [PRIMER]

Repo dump di luar Zenofex, pushed 2026-12-28T18:08:23Z, tree
6 file: hanya `MT6895-DUMP/BROM-MT6895.bin` +
`MT6983-DUMP/BROM-MT6983.bin`. Bukan MT6833.
https://github.com/xcacu06/MediaTek-BootROM

Diunduh + di-hash sesi ini:
- MT6895 versi xcacu: 262.144 byte, sha256
  `d3e12ff5ee197c3f4d098d9aff1f290c191587e6e25223c400ee3e7972c4d7f2`.
  **128 KiB pertamanya identik byte-per-byte** dengan
  `mt6895.bootrom.bin` Zenofex; ekor 128 KiB berikutnya
  32.768 byte non-nol (wilayah SRAM/DA, composite). Jadi bukan
  ROM baru, cuma dump lebih lebar dari ROM yang sama.
- MT6983: 262.144 byte, sha256
  `15b25076dd2437b3a78ef6f13aadfaaacba38f1c920984a1090750e71eee76c7`,
  AArch64 (bukan Thumb), konstanta `0xc975e033` **0 hasil**,
  `0x1c00b080` ada 2. Generasi V6+ yang beda arsitektur —
  tidak dipakai ekstrapolasi ke MT6833, dicatat saja supaya
  tidak ada yang mengklaim "semua dump MTK ada konstantanya".

## 5. Diff check_brom_cmd_disabled saudara terdekat [PRIMER bedah ulang]

10 dump Zenofex diunduh ulang sesi ini, sha256 cocok laporan
brutal5/bootmisc (6761 `7edbaadf…`, 6765 `102847bb…`,
6768 `557da6f0…`, 6771 `133ff750…`, 6789 `fa847757…`,
6853 `30743107…`, 6855 `16a3ddb7…`, 6877 `c92d848d…`,
6893 `27481e78…`, 6895 `c924bff1…`). Bedah Thumb Capstone
sesi ini, bukan kutipan: scan BL mandiri + normalisasi
mnemonik (alamat dibuang) → **3 varian, inti identik**.

| SoC | check_brom | caller tunggal | len | varian | pool 0xc975e033 | BOOT_MISC0 |
|---|---|---|---|---|---|---|
| MT6761 | 0xbca8 | 0xb474 | 148 | A | 0xbd3c | 0x1001a080 |
| MT6765 | 0xbddc | 0xb5a8 | 148 | A | 0xbe70 | 0x1001a080 |
| MT6771 | 0xded8 | 0xd6a2 | 148 | A | 0xdf6c | 0x1001a080 |
| MT6768 | 0xc1ac | 0xb9c4 | 136 | B | 0xc234 | 0x1001a080 |
| MT6853 | 0xea80 | 0xe296 | 136 | B | 0xeb08 | 0x1001a080 |
| MT6877 | 0xe8ec | 0xe102 | 136 | B | 0xe974 | 0x1001a080 |
| MT6893 | 0xe7b8 | 0xdfce | 136 | B | 0xe840 | 0x1001a080 |
| MT6789 | 0xf574 | 0xe8ac | 148 | C | 0xf608 | 0x1001a080 |
| MT6855 | 0xf6e0 | 0xea1c | 148 | C | 0xf774 | 0x1c00b080 |
| MT6895 | 0xddac | 0xd596 | 148 | C | 0xde40 | 0x1c00b080 |

Inti yang sama persis di 10/10 (urutan instruksi, bukan cuma
makna): `efuse_is_brom_cmd_disabled()` !=0 → code|=0x8000,
locked=1; `get_bl_gfh(8)`, NULL → lewati; `ldr [gfh,#0x2c]`
vs pool `0xc975e033`, sama → code|=0x4000, locked=1;
`get_bl_gfh(7)`, byte+0x53=='R' (0x52) → code|=1,
byte+0x54=='U' (0x55) → code|=2; helper USB-disable ==1 →
r5=2; gabung ke cmd_dis_bitfield; (bitfield & ~0xc000)==3 →
bit0 dibersihkan; log kode 6/7; return locked.
Konstanta `0xc975e033` muncul **tepat 1×** per dump.

Beda antar varian hanya ekor sesudah GFH7, tidak menyentuh
locked dari GFH8/efuse:
- **A** (6761/6765/6771): helper kedua, ==1 → code|=1
  (jalur UART-disable register).
- **B** (6768/6853/6877/6893 — saudara terdekat MT6833):
  tidak ada helper kedua, langsung gabung bitfield.
- **C** (6789/6855/6895): `efuse_is_brom_cmd_disabled()`
  dipanggil **lagi** di ekor, !=0 → code|=0x8000, locked=1
  (cek ulang anti-glitch; cocok dekompilasi shomy MT6761
  yang juga memanggil efuse dua kali, walau MT6761 di sini
  varian A — helper keduanya beda target).

Caller: tepat **1 pemanggil** per dump (scan BL seluruh ROM).
Pola caller terdekat dibaca ulang sesi ini, contoh MT6853:
`0xe296 bl 0xea80; 0xe29a cbnz r0, 0xe2e0` → `b 0xe328`
jalur muat preloader; keputusan USBDL `bl 0x40b0` di 0xe2ce
hanya tercapai bila locked==0 dan bit1 USB-disable mati.
MT6877 sama bentuk: `0xe102 bl 0xe8ec; cbnz -> 0xe14c ->
b 0xe194`, USBDL `bl 0x3ea8` di 0xe13a. MT6768: `0xb9c4 bl
0xc1ac; cbnz -> 0xba0e -> b 0xba56`, USBDL `bl 0x1d18` 0xb9fc.
MT6855/MT6789 cabang magic SRAM-nya juga sesudah cek locked
(`cmp r0,#0; bne` / `cbnz` sebelum cabang magic) — bukan
penembus.

## 6. Arti buat MT6833 [EKSTRAP, keyakinan ±95%]

- Saudara terdekat yang ada dump-nya (MT6853/MT6877/MT6768,
  varian B) dan semua 10 SoC: locked (efuse ATAU GFH8
  permanent-disable `0xc975e033`) melompati seluruh keputusan
  UART+USBDL. Tidak ada varian yang membaca BOOT_MISC0/key/
  auto sebelum atau melawan locked.
- Jadi hunt ini **tidak mengubah vonis ledger**: selama header
  preloader unit terbaca + record permanent-disable ada,
  BOOT_MISC0/USBDL praktis mati; celah mekanisme satu-satunya
  tetap header tak terbaca → GFH NULL → tidak locked
  (force-BROM mati bersyarat, bukan jalur baru).
- Sisa ±5%: dump MT6833 persis tetap tidak ada publik per
  hunt ini, jadi bentuk persisnya (varian A/B/C, alamat
  BOOT_MISC0, helper ekor) tidak terbukti untuk MT6833 —
  hanya intinya yang diekstrapolasi dari 10/10 saudara.
  Alamat payload MT6833 yang publik (cmd_handler 0xedad dll)
  tidak menjawab urutan cek ini.

## Sumber primer sesi ini (akses 30 Des 2026)

1. Zenofex/SoC-BootROMs — Moli + API tree/fork/compare anonim
   https://github.com/Zenofex/SoC-BootROMs
2. Mirror shomy — Moli https://git.kaerulabs.com/shomy/SoC-BootROMs
3. xcacu06/MediaTek-BootROM — API tree + unduh 2 dump, hash §4
   https://github.com/xcacu06/MediaTek-BootROM
4. 10 dump saudara Zenofex — unduh ulang, sha256 §5, bedah
   Thumb Capstone sesi ini (scan BL + normalisasi mnemonik).
5. XDA thread auth-bypass hal.5 — Moli, jebakan bootrom_337
   https://xdaforums.com/t/mod-dev-mediatek-mtk-auth-bypass-sla-daa-utility.4232377/page-5
6. shomy KY-42C MT6761 — dekompilasi check_brom satu-satunya
   https://itssho.my/blog/article/unlocking-kyocera-ky42c
7. Lokal: brutal5-bootrom.md, brutal-bootmisc-permanent-disable.md
   (folder ini) — hash/alamat cocok, bedah §5 diulang mandiri.
