# Brutal12 — Audit cakupan 99% ledger brutal7–11 P661N (29 Des 2026)

Offline murni. HP tidak disentuh, tidak flash, tidak kirim pesan,
tidak beli/login. Unit brick anonim. Bahan: 23 berkas
`brutal7*.md` (7) + `brutal8*.md` (2) + `brutal9*.md` (5) +
`brutal10*.md` (4) + `brutal11*.md` (5) = 6.434 baris di folder ini,
dibaca vonis/pengecualiannya satu-satu; hitungan fungsi diverifikasi
ulang dari binary acuan (hash di §3). Ini audit kelengkapan, bukan
putaran exploit baru: tidak ada permukaan yang dibuka ulang tanpa
bukti baru, dan klaim basi antar-putaran ditandai eksplisit (§5).

## Vonis ringkas

**Klaim "99%" sah hanya dengan penyebut yang sempit, dan ledger
sendiri yang membuktikannya.** Yang benar-benar tuntas 99% adalah
*permukaan yang terjangkau host pra-auth pada binary acuan*:
dispatcher preloader 24/24, mode-string lengkap, closure depth≥4
preloader/DA1/DA2 terenumerasi, command LK 31/31, menu recovery
12/12, command fastbootd 18/18, antarmuka seclib 5/5, rantai OTA
publik 10/10. Yang **tidak** 99%: total fungsi binary mana pun
(closure host preloader = 327 dari 1.331 target BL; LK dan recovery
tidak punya hitungan closure sama sekali di brutal7–11), isi
pasca-gerbang (DA2 pasca-SLA 458 fungsi di luar closure, meta/
factory/kernel userspace), state unit brick (build, slot, misc,
efuse, loan, tahap gagal Phoenix — semuanya nol data), dan material
privat/berbayar. Jadi vonis yang jujur: **99% permukaan pra-auth
acuan, bukan 99% masalah.** Sisa hidup tidak berubah bentuknya:
dua primitif bersyarat (TXWIN/EP0, DA1 boot_to wrap), satu jalur sah
bersyarat berlapis (LK → set_active/recovery full-OTA), diagnosis
oracle, dan bukti Phoenix sebagai penentu termurah. Probabilitas
unbrick gratis terakhir yang terhitung panel11: **±0,1–1,8%
(tengah ±0,5%, penilaian)** — dengan catatan §5 bahwa bahan
brutal11 (gerbang DA1, LK command, seclib, full-OTA) belum masuk
panel mana pun, jadi angka itu belum tentu final, hanya terakhir.

## 1. Tabel permukaan final

Status: **HIDUP** = permukaan terbukti ada/jalan sebagai
diagnosis/tanda/jalur sah (bukan berarti unbrick); **BERSYARAT** =
hidup hanya bila gerbang yang disebut lolos; **MATI** = tertutup
oleh bukti kode/log publik. Bukti = laporan terkuat di brutal7–11.

| # | Permukaan | Status | Bukti | Pengecualian / gerbang |
|---|---|---|---|---|
| 1 | BootROM BROM `0x0003` (force-BROM, Kamakiri2, download-key) | MATI | Nol log `pid_0003` MT6833 Transsion di 4 sapuan platform/web (brutal7-web/platform, 8, 10); download-key dead string tanpa xref, 3keys justru mode meta/UART (brutal9-lateral2 §3) | Dump BootROM MT6833 tidak ada publik (Zenofex 0 hasil); grup privat tak terjangkau |
| 2 | TXWIN overflow RX pra-handshake (tanpa clamp `0x400`) | BERSYARAT | Primitif tulis terbukti kode; peta global EP0 `+0x424`/TX `+0x964`/configured `+0x8bc`/desc-ptr/ring/EP-array (brutal7-txwin tahap1, brutal7-agent-team §4) | Akumulasi paket 4/5 + konsumsi ulang di hardware belum uji; FS vs HS + polling host variabel donor |
| 3 | Konsumen EP0: tulis 8B SETUP + class OUT ≤64B ke alamat pilihan host | BERSYARAT | Terverifikasi kode `0x24468a→0x244288`, offset direset, tanpa SET_CONFIGURATION (brutal7-agent-team, penemuan besar putaran 7) | Rantai ke kontrol aliran/storage/verifikasi belum terbukti; bukan SLA bypass |
| 4 | TX read-primitive + forge EP/configured/ring (5 paket) | BERSYARAT | Peta brutal7-txwin/agent-team; tty/desc-ptr hanya read (panel9 F4) | Sama gerbang HW #2; paket 6+ target function-pointer global belum diaudit (§4) |
| 5 | Pointer-redirect ke slot LR stack (`0x200A98`, SP handler `0x200A9C`) | BERSYARAT lemah | Stack `0x200000..0x200C00` deterministik, LR persis (brutal9-stack-peta); tapi overflow linear menjauhi stack | Konsumen pointer→stack belum terbukti; flag `0x276840` tanpa konsumen ditemukan |
| 6 | Dispatcher preloader 24 perintah | MATI sebagai celah | Enumerasi cmp-per-cmp 23+`0xFC`, `0xd2` alias `0xa1`, nol `0xd6/0xe2/0xe3`; whitelist memori sempit, satu-satunya tulis storage `0x95` isi tetap (brutal7-lateral §1, brutal10-storage §4) | Build unit bisa beda; `0xc7` PMIC tanpa whitelist = tulis daya saja (baris 24) |
| 7 | Mode-string: FASTBOOT 99 / METAMETA 1 / FACTFACT 4 / ADVEMETA 5 / FACTORYM 6 / AT+ | BERSYARAT/MATI | Enumerasi string lengkap, nol token ATE tersembunyi; prefix strncmp perilaku nyata bukan celah (brutal9-lateral2 §2, brutal7-lateral §5) | FACTORYM tanpa forbidden tapi butuh LK+kernel+factory userspace tak diaudit; label mode 2 (recovery vs meta/UART) belum disamakan dari PLPL |
| 8 | Tombol (3keys, recovery/factory key DT), KPOC/charger, RTC alarm | MATI sebagai tuas, HIDUP sebagai tanda | KPOC butuh LK+kernel; charger PL hanya deteksi+arus awal (brutal9-lateral2 §1,§3) | Ambang baterai persis belum terpetakan; ikon cas bukan bukti LK |
| 9 | USB descriptor/class lain, PID LK `0x201c`, FS/HS | BERSYARAT | PL hanya CDC ACM `0e8d:2000`; `0x201c` di wilayah DT LK (brutal9-lateral2 §4) | `0x201c` belum terbukti enumerasi nyata; efek FS/HS ke akumulasi tak terputuskan offline |
| 10 | Gerbang masuk DA1 (g = D7 verify → D5 jump flag `0x271958` → DA1 init) | BERSYARAT deterministik | g fungsi generasi signer, bukan undian; tepat satu pasangan Transsion terbukti P661N lokal; DA vendor/splice g=0 pada sec `0x11` (brutal11-gerbang-da1) | Generasi signer unit tak diketahui; diputus tahap gagal Phoenix (`0x7024` vs SLA), data belum ada |
| 11 | DA1 `cmd_boot_to` wrap (kontrol saved-LR chunk #49971, derail #49972) | BERSYARAT | Urutan timpa + jendela persis; MMU peta penuh 0–4GiB; fetch cache-clean gugur I-cache resident, loop justru bertahan (brutal8, brutal9-da1-sisa) | Decode DRAM ≥3GiB, DMA BootROM/gap, chunk penyeberang `0xFFFFFFFF`, WDT tanpa pet, isi dinamis flag — donor-only; kontrol ±5–10% bersyarat DA1 jalan (penilaian) |
| 12 | DA1 handler lain + depth≥4 (EMI/DRAMC 273/301, printf, SHA, malloc) | MATI | Closure 371 fungsi, 1.573 situs accessor DRAMC terenumerasi, memset wrap mati gap SRAM (brutal7-sisa §4, brutal8 §6) | Descent tumpang tindih = batas atas; fault handler warisan tak terputuskan |
| 13 | DA2 pra-SLA (4 handler, OAEP/MGF1, bignum, FIFO flag) | MATI | Closure 181, depth≥4 101 mati (brutal7-sisa §5); OAEP/endpoint/USB-bawah-DA1 audit penutup lama tak dibuka | EMSG replay seunit bersyarat capture (panel11 R ±0–0,15%) — capture belum ada |
| 14 | DA2 pasca-SLA (registry + storage/filesystem driver) | MATI oleh gerbang, isi TAK DIAUDIT | 458 BL-target + 129 pointer-tabel di luar closure pra-SLA (brutal7-sisa §6) | Ini lubang cakupan terbesar yang disengaja: mati hanya sekuat gerbang SLA |
| 15 | Seclib: cert-chain/GFH/cert1/cert2, hash, sig DA, sec-type, img_auth | BERSYARAT storage-taint, MATI host | 5 antarmuka terpetakan; celah parser first-OID-wins cert2 nyata (kelas CVE-2025-20730) tapi taint storage; sig DA dipaku `0x100`, cert ≤`0x1000` (brutal11-seclib) | Internal RSA/SHA/ASN.1 tidak baris-per-baris; penerimaan perangkat belum terbukti; sec-type 0 = verify mati (desain) |
| 16 | Storage preloader: partition_read/write→op→raw LU→blkdev vtable, GPT | MATI dari host | Satu jalur bernama, cek batas satu titik percaya GPT, nol perintah partisi/slot/misc di dispatcher (brutal10-storage §1) | Rutin tulis resident = nilai S_pre bila kontrol tercapai; state init vtable/BSS tak diketahui; RPMB internal tak dibedah (§4) |
| 17 | LK fastboot locked 31 command | HIDUP baca / BERSYARAT tulis kecil / MATI tulis bebas | 31/31 situs registrasi di init, nol command tersembunyi; 6 baca murni; 8 mati need-unlock; flag "ringan" ternyata tulis para/expdb, `oem usb2jtag` query pun reboot (brutal11-lk-command) | Registrasi tak langsung via pointer runtime tak bisa disingkirkan 100%; leaf USB `0x528e4`/kripto auth `0x5ab24`/bit RTC tak sampai daun |
| 18 | LK `oem dump` allowlist + `getvar` | HIDUP bersyarat LK tercapai | Allowlist 27 pointer/25 unik (sspm ada; misc/GPT/mcupm/vendor_boot tidak); getvar snapshot init + 128 entri GPT (brutal11 §3) | Baca storage sensitif (seccfg/frp/nvram…) — nilai diagnosis, bukan tulis; rantai slot aktif harus utuh (brutal9-oracle §1) |
| 19 | LK `set_active` / reboot-recovery / reboot-fastboot | BERSYARAT | Hidup locked, tulis misc bootctrl, argumen `_a/_b`; slot tetap di-AVB saat boot (brutal11 §6) | Hanya berguna bila slot lain terbukti sehat dari dump; keputusan tulis terpisah |
| 20 | Recovery: menu 12, SD-card update, rescue/minadbd sideload | BERSYARAT berlapis | Menu persis, nol "Apply from ADB", gerbang loan/PayJoy memblokir update+wipe (brutal10-recovery §1) | Recovery tercapai + tidak loan + paket full resmi — tiga-tiganya belum terbukti di unit |
| 21 | OTA: incremental exact-source / full OTA / prober | MATI / MATI sebagai rencana | Incremental ditolak `update_engine_sideload` (snapshot); rantai publik 10 paket semua incremental, nol full terindeks, distribusi resmi incremental-only (brutal10 §2, brutal11-full-ota) | Full OTA internal servis/Carlcare tak terbukti publik; varian region selain GL tak dijamin |
| 22 | fastbootd locked 18 command | HIDUP diagnosis / BERSYARAT snapshot-cancel / MATI flash | getvar kaya (fingerprint/SPL/snapshot-status); flash/erase/set_active ditolak locked eksplisit (brutal10 §5) | Snapshot-cancel hanya berguna bila snapshot menggantung terbukti getvar |
| 23 | META `0x2007` | MATI tuas, HIDUP tanda | Butuh auth PL + LK mode 1 + kernel + meta userspace; tak ada di binary PL/LK (brutal9-oracle §4, brutal9-lateral2 §4) | Meta userspace tak diaudit; ketiadaan `0x2007` tak membuktikan apa-apa |
| 24 | PMIC `0xc6/0xc7`, rail UFS, tahan sesi protokol | BERSYARAT donor/diagnosis | `0xc7` tulis reg 16-bit tanpa whitelist, konsumen daya/reset saja (brutal10 §4); tahan sesi preservasi (brutal7-lateral) | Rail donor sacrificial saja, berisiko; arus cas + timeout recv belum terpetakan |
| 25 | Efuse / sec-type / img_auth / JTAG fuse | MATI disetel host | Keputusan verifikasi dari seccfg/efuse, nol penulis sah di dispatcher (brutal10 §5, brutal11-seclib §5) | Nilai fuse unit (bit8, JTAG, META DIS) tak terukur pra-auth; efek fisik usb2jtag sesudah reboot tak terbukti |
| 26 | Slot/misc/GPT/bootctrl/successful/retry | BERSYARAT state unit | Mekanisme terpetakan (brutal7-lateral §4, brutal9-oracle §1, brutal10 §1.3) | Isi unit nol data; boot berulang menghabiskan retry tanpa data = terlarang di rancangan |
| 27 | Phoenix / SLA server / scatter-auth vendor | BERSYARAT berbayar/capture | Tahap gagal membedakan g persis (brutal11-gerbang §7); error 4032/8038/`0x7024` oracle tahap (brutal9-lateral2 §9) | Error/capture/keadaan unit sesudah Phoenix belum diketahui — data termurah yang hilang |
| 28 | Web/platform/vendor tool/CVE-2026-68669/BootROM dump/patch-diff | MATI material baru (publik) | 4 sapuan bertimestamp, nol log/PoC/patch-diff/DA bocor; klaim agregator gugur satu-satu sesudah dibuka primer (brutal7-web/platform, 8, 10) | Grup privat, menu login/kredit, komentar tak terindeks, OTA tak terindeks di luar cakupan; pantau daftar brutal10-platform |
| 29 | MCUPM editan / parser cert pasca-tulis | BERSYARAT asuransi | Celah parser terbukti lapis kode (brutal11-seclib 7.1), penerimaan/boot belum terbukti | Hanya donor identik + jalan balik terbukti; jangan HP satu-satunya (gerbang ledger lama) |
| 30 | Pinjaman vendor lain: GFH type8 Samsung, config `0xe7/0xe5/0xe1`, DA/preloader/scatter vendor | MATI | Tiga cara pinjam, tiga gerbang signer/efuse (brutal7-lateral §3,§11; brutal9-lateral2 §8) | Yang hidup hanya pengetahuan: diff pasca-patch vendor lain untuk lokalisasi CVE |
| 31 | Kombinasi primitif lemah (oracle+LK+recovery, sideload+set_active, TXWIN+polling) | MATI/BERSYARAT diagnosis | Eksklusif per boot; tanpa paket exact-source/full kombinasi kosong (brutal8 §9.5, brutal9-lateral2 §7) | Oracle bundle hidup diagnosis tapi memakan boot yang sama dengan cek LK |

## 2. Hitungan fungsi: penyebut yang sebenarnya

Binary acuan terverifikasi ulang sesi ini: preloader
`44a9722d…717d9` (4.194.304 B), LK `a487d88c…068a` (2.097.152 B),
DA pasangan `fd05df0a…3d02` (771.152 B). Scan BL Thumb sendiri
(skipdata) pada preloader `0x201000–0x24F700` memberi **1.331 target
BL** — persis angka brutal10-storage (125.512 insn mereka vs
124.837 hitungan sesi ini, beda metode, target sama).

| Binary | Closure host pra-auth (ledger) | Depth≥4 | Di luar closure | Yang tuntas 99% | Yang tidak |
|---|---|---|---|---|---|
| Preloader | 327 fungsi / 20.859 insn unik | 149 (d4–d12) | 2 BL-target berprologue + 40 pointer-ops varian (PMIC/charger/efuse/UFS/secure); descent tumpang tindih mengembang ke 1.317 (batas atas semu) | Dispatcher 24/24, mode-string, stack/frame, storage+verify peta, seclib 5 antarmuka | 327/1.331 = ±25% target BL masuk closure host; DRAMC/UFS-PHY d8–12 + ops varian sampling pola, bukan baris-per-baris |
| DA1 | 371 fungsi / 42.827 insn | 301 (273 EMI/DRAMC) | 228 BL-target + 76 pointer-tabel (storage/PMIC/USB pasca-init, handler tak terdaftar) | 21 handler hidup depth0 + closure depth≥4 terenumerasi; wrap aritmetika persis | Isi 228 fungsi luar tidak diaudit; fault/MMU warisan, decode DRAM HW |
| DA2 | 181 fungsi / 7.551 insn | 101 | **458 BL-target + 129 pointer-tabel pasca-SLA** | 4 handler pra-SLA + sentinel + 2 dispatcher | Seluruh registry pasca-SLA — lubang terbesar, mati hanya oleh gerbang |
| LK | **tidak ada hitungan closure di brutal7–11** | — | — | Command 31/31, publish getvar 30 situs, dump allowlist 27, dispatcher gerbang persis | Total fungsi LK tak pernah dienumerasi; parser non-fastboot (§4) belum disentuh; scan BL payload mentah tak sah jadi penyebut (DT/string ikut terdecode) |
| Recovery/fastbootd/update_engine | tidak ada hitungan closure | — | — | Menu 12/12, fastbootd 18/18, gerbang paket (sig/metadata/SPL/payload) | Parser internal payload/proto, minadbd, filesystem SD, input UI (§4) |

Kesimpulan hitungan: cakupan 99% adalah cakupan *akar host*,
bukan cakupan *binary*. Itu pilihan yang benar untuk unbrick
(fungsi yang tak terjangkau host tak bisa diumpan), tapi harus
disebut apa adanya: vonis MATI untuk 458+228+40 fungsi di luar
closure bertumpu pada gerbang keterjangkauan (registry/dispatcher/
SLA), bukan pada isi fungsi-fungsi itu.

## 3. Sudut yang belum disentuh sama sekali di brutal7–11

Dicari dengan grep istilah atas 23 berkas + cek string binary acuan.
"Belum disentuh" = nol sebutan di brutal7–11, bukan sekadar belum
tuntas. Diurut relevansi pra-auth/brick, bukan abjad.

1. **Sakelar USB↔UART preloader.** String `Switch to UART mode!!`
   (file `0x57dc4`), `Prolific/FTDI UART cable inserted!`
   (`0x5cb67`), `UART META Connected, Switch log port to UART2`
   (`0x586f1`) ada di preloader acuan; nol sebutan Prolific/FTDI/
   UART-cable di brutal7–11. Ini satu-satunya permukaan mode
   fisik yang belum dipetakan xref-nya: kabel UART khusus bisa
   mengubah jalur log/mode sebelum handshake. Relevansi belum
   diketahui — justru karena belum dibedah, tidak bisa divonis
   mati. **Celah nyata nomor satu.**
2. **Pemuatan modem/CCCI + SCP/SSPM/GZ/DPM/SPM di LK.** String
   `load modem image`, `ccci,modem_info_v2`, `load scp/spm`,
   `md1img` ada di LK; brutal11 hanya menyentuh `md1img` sebagai
   nama di allowlist dump dan scp sebagai env flag. Parser image
   modem/scp/sspm/gz (selain cert/hash generik) dan jalur
   `version-baseband` belum dibedah. Taint storage, hanya relevan
   bila LK tercapai — tapi LK adalah cek pertama, jadi parser
   yang jalan otomatis di fastboot_init itu bagian dari rantai.
3. **LK non-fastboot lain:** hibboot/resume, DFD, thermal,
   charger LK, display/logo parser di luar verify, FDT/DT parser,
   parser env `para`, USB stack leaf `0x528e4`, kripto auth
   `0x5ab24`. Semua nol/sepintas di brutal7–11 (brutal11 §9
   mengakui tiga terakhir). Taint storage/DT, bukan host.
4. **Recovery userspace dalam:** protokol minadbd, parser
   payload/proto update_engine, parser filesystem SD
   (FAT/exFAT), input sentuh/tombol librecovery_ui, auth adbd,
   merge snapshot internal. Brutal10 memetakan gerbangnya,
   bukan parsernya. Relevan hanya bila recovery tercapai +
   paket full ada — dua gerbang yang sama-sama belum lolos.
5. **Isi pasca-gerbang:** DA2 pasca-SLA 458 fungsi, DA1
   pasca-init 228, meta/factory/kernel userspace, TEE/ATF/GZ
   image. Disengaja mati oleh gerbang; dicatat di sini supaya
   "99%" tidak dibaca menutupnya.
6. **Protokol hardware di bawah USB:** Type-C CC/PD, BC1.2/QC
   charger negotiation, fuel gauge, thermal, EINT/keypad
   matrix, parser I2C/SPI periferal, protokol RPMB internal,
   SPMI/PMIC ops varian (40 fungsi pointer-tabel). Nol sebutan
   modem/NFC/Type-C/thermal/touch sebagai permukaan di
   brutal7–11; string binary kebanyakan nama partisi/DT/regulator.
   Relevansi brick rendah (tak ada input host), kecuali
   charger/PD sebagai variabel daya/timing donor.
7. **Varian build:** diff preloader slot A vs B (247 B di
   `0x6a89c–0x6a993`, di luar wilayah bedah), isi scatter
   V660/V680, OTA region selain `P661N-GL`, DA generasi lebih
   baru dari pasangan terbukti. Semua tercatat pengecualian,
   belum satu pun diverifikasi isinya.
8. **Kanal tertutup:** grup privat, menu vendor login/kredit,
   full OTA internal Carlcare/Transsion, log teknisi tak
   terpublikasi. Di luar cakupan semua sapuan platform.

Yang **bukan** celah (sudah disentuh, jangan daur ulang): mode
ATE/factory/meta, kombinasi tombol, KPOC, descriptor/class,
oracle signer, scatter error, vendor MT6833 longgar, kombinasi
primitif lemah — brutal7-lateral + brutal8 §9 + brutal9-lateral2
menutupnya dengan bukti, bukan brainstorming.

## 4. Klaim basi / bertentangan antar-putaran (audit)

- `brutal7-txwin.md` **tidak selesai**: 47 baris, hanya Tahap 1
  peta global, kerangka §2–5 tak pernah ditulis. Isinya
  dilampaui brutal7-agent-team (konsumen EP0) + brutal9-stack.
  Jangan kutip sebagai vonis TXWIN.
- Laporan OpenHands brutal7 berakhir §4.3 (runtime restart),
  tabel/vonisnya tak ada; kontribusi MiniMax sebagian karangan
  dan digugurkan eksplisit di brutal7-agent-team §3.3. Panel
  adalah satu-satunya sintesis tim yang utuh.
- DA1 wrap: brutal8 "kontrol via fetch cache-clean, ±10–20%"
  **gugur** oleh brutal9 (I-cache resident; kontrol pindah
  saved-LR, ±5–10%). Angka brutal8 jangan dipakai lagi.
- Sideload: brutal9 "exact-source HIDUP bersyarat" **dikoreksi**
  brutal10 (incremental MATI, hanya full OTA) lalu brutal11
  (full nol publik, 10 incremental). Frasa "exact-source" di
  panel10/11 sudah basi.
- OTA: brutal10-platform "nol paket OTA terindeks" dikoreksi
  brutal11-full-ota: yang nol adalah full; incremental ada 10.
- Panel tertinggal bahannya sendiri: panel10 berbahan brutal9,
  panel11 berbahan brutal10. Temuan brutal11 (gerbang g
  deterministik, LK 31 command, seclib, full-OTA nol) **belum
  pernah didebat panel**. Akibatnya g panel11 (±0,25–0,65)
  bertabrakan dengan brutal11-gerbang (g deterministik,
  rentang koordinator panel10 ±0,5–0,8 berdiri tanpa bukti
  Phoenix), dan L panel11 belum memasukkan nol-full-OTA.
  Dua arah berlawanan (g naik, L turun) — net tak terhitung
  ulang, jangan anggap ±0,5% tengah itu final.
- Probabilitas menyusut konsisten tiap panel (panel7 unbrick
  0,5–2% → panel9 koord 0,6–3% → panel10 0,3–2,8% → panel11
  0,1–1,8%): penyusutan karena gerbang makin persis, bukan
  karena jalur mati. Peserta tanpa final sah berulang
  (Groq cap/429, Lightning karangan) — angka mereka jangan
  dirata-rata.

## 5. Vonis sisa: offline vs donor vs lapangan

### Masih bisa diputus offline (tanpa perangkat, urut nilai)
1. Xref sakelar USB↔UART preloader (§3.1): siapa memanggil,
   syarat kabel/ID, mode apa yang berubah. Satu-satunya
   permukaan mode yang belum divonis.
2. Target function-pointer global paket 6+ sesudah TX
   (ring RX `0x276778`, device `0x276790`, flag `0x276840`,
   config2 `0x276844`) sebagai target tulis 8B/64B — celah
   yang diakui brutal7-agent-team §5, belum ditutup brutal8–11.
3. Closure LK: enumerasi fungsi + parser modem/scp/sspm/gz,
   FDT, env para, hibboot (§3.2–3.3) — menutup penyebut LK
   yang sekarang kosong.
4. Label mode 2 dari PLPL (recovery vs meta/UART) dan periode
   WDT/pet preloader+DA1 dari binary — dua gerbang sesi yang
   masih penilaian.
5. Internal seclib ASN.1/RSA/SHA baris-per-baris; registry
   DA2 pasca-SLA dipetakan (gerbang tetap, isi diketahui).
6. Diff slot A/B preloader 247 B; inventaris DA generasi
   lebih baru bila berkas sah diperoleh.

### Hanya donor yang memutuskan (jangan unit brick/HP satu-satunya)
- TXWIN: akumulasi paket pra-handshake di HW, konsumsi EP0
  URB sesudah 3 paket, variabel FS/HS + polling host,
  pointer-redirect ke stack.
- DA1 wrap: diskriminator len sedikit di atas DRAM fisik
  donor (DMA error vs lanjut), lalu decode ≥3GiB, DMA
  BootROM/gap, chunk penyeberang, WDT/sesi ±3GiB, I-cache.
- Rail UFS/PMIC: donor sacrificial saja.

### Hanya lapangan unit yang memutuskan (keputusan pemilik unit)
1. **Bukti Phoenix persis** (error + tahap + identitas DA +
   keadaan unit sesudahnya): memutuskan g tanpa boot baru,
   menghidupkan/mematikan replay EMSG. Penentu termurah,
   masih hilang.
2. Satu boot LK terencana (brutal9-oracle §6, hindari
   VolUp+VolDown): getvar sah memutuskan L, dump memutuskan
   set_active; catat fingerprint/SPL/snapshot/loan bila
   recovery/fastbootd tercapai.
3. Oracle PL/DA-signer hanya cadangan sesudah LK gagal,
   satu boot per kandidat, gagal = assert hang.
4. Carlcare sebagai kanal servis resmi tersisa untuk
   software — layanan di tempat, bukan berkas.

## Pengecualian eksplisit (1% + di luar cakupan)

Audit ini berlaku untuk ledger brutal7–11 + binary acuan di atas.
Di luarnya: build/state/efuse/loan/slot/misc unit brick (nol
data), tahap gagal Phoenix, isi V660/V680 dan OTA region lain,
material privat/berbayar, isi pasca-SLA/meta/factory/kernel,
parser §3 yang belum dibedah, perilaku HW (USB FIFO/flow, DMA,
WDT, PMIC, UFS PHY). Tidak ada eksekusi/flash/sentuh HP/kirim
pesan/beli dalam putaran ini; §5 donor/lapangan adalah rancangan
keputusan pemilik unit, bukan instruksi yang dijalankan.

**Vonis akhir brutal12: ledger brutal7–11 lengkap 99% untuk
permukaan pra-auth binary acuan, dengan tiga lubang bernama —
sakelar USB↔UART belum dibedah, closure LK/recovery tak punya
penyebut, isi pasca-gerbang mati hanya oleh gerbangnya — dan
satu data lapangan yang menggerakkan semuanya masih hilang:
tahap gagal Phoenix. Tanpa data itu, tidak ada putaran offline
berikutnya yang menaikkan unbrick; yang tersisa offline hanya
menutup lubang peta, donor memutuskan dua primitif, lapangan
memutuskan sisanya.**
