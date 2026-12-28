# Timing assert & force-BROM P661N — galian lanjutan 29 Des 2026

Offline/read-only murni. Tidak ada HP disentuh, tidak ada flash/tulis, tidak
ada kontak ke siapa pun. Bukan instruksi eksekusi.

Bahan: `~/workspace/your_files/dump_preloader_ufs.bin` 4.194.304 byte,
SHA-256 `0a8b7957…b73` (dihitung ulang, cocok laporan 28 Des), build
`20250106-150845`. VA = file offset + 0x1FFF10, Thumb-2, Capstone 5.0.7.
Scan BL manual encoding (bukan linear disassembly, yang desync di literal
pool): assert handler 0x23604c punya tepat 47 caller BL; force-brom
0x23cd80 tepat 1 caller (0x235df4); key_pressed 0x229188 tepat 7 caller.
Acuan laporan: bedah-28des/jalur-2-forcebrom.md +
laporan-masuk-brom-re-preloader-21des2026.md. Di bawah hanya yang baru /
lebih dalam; yang sudah tertutup di sana tidak diulang kecuali perlu.

---

## 1. Urutan main lengkap: entry → load image pertama yang bisa assert

### 1a. Main 0x22af18, urutan persis (fakta kode)

1. `0x22af44` bl 0x23dfbc; `0x22af4e` bl 0x240d5c(0, 0xe1000).
2. `0x22af5a` **platform_init 0x235a50** (detail §1b).
3. `0x22af70` print build; `0x22af74` **sec_init 0x23c704**.
4. `0x22af9c` bl 0x207e24 (dconfig init) + rangkaian cek field dconfig
   0x22afc8–0x22b02a; **gagal → assert 0x22b048 line 169 (0xa9)**.
   Ini assert pertama di main, **sebelum** handshake USB.
5. `0x22b04c` bl **0x236ae4** (boot-reason/charger/power-key, §1c).
6. `0x22b054` part_init 0x2346b8; `0x22b078` gz_pre_init 0x226e84;
   `0x22b09a` bl 0x24b478; `0x22b0a2` read_meta_proinfo 0x235ed8;
   `0x22b0a6` fast_meta check 0x235e54 (bila fast meta: boot mode=5,
   handshake dilewati, string file 0x55446).
7. `0x22b11e` store_switch_to_dram 0x22a47c; `0x22b13e` part_dump
   0x234914; `0x22b15e` rpmb 0x23acdc; `0x22b17e` bl 0x2379b0;
   `0x22b1ae` seclib_brom_meta_mode efuse 0x24daf8.
8. `0x22b216` **bldr_handshake 0x227ee4** (detail §1d), kecuali fast meta.
9. Sesudah handshake: `0x22b26c` bl 0x234068 (bldr), `0x22b270`
   bl 0x208178, `0x22b290` bl 0x23fd04 (tz_init), lalu sec_boot_check /
   trustzone pre-init (label string 0x25539b/0x2553aa), SSPM load
   (sspm_a/sspm_b, string 0x2553cb/0x2553d2) lewat wrapper load
   0x22ac9c dipanggil `0x22b37e`, tee_a/tee_b (0x2554f6/0x2554fc,
   wrapper sama `0x22b702`), lk_a/lk_b (0x2554ec/0x2554f1, `0x22b800`),
   loop image lain via 0x227870 (`0x22b7c6`, di dalamnya part_load
   0x234b54 di 0x2278bc/0x2279c0).
   Wrapper 0x22ac9c → part_load 0x234b54 (0x22acca) adalah jalur yang
   memuat assert partition.c 234/240/153/159/284. Jadi **image pertama
   yang bisa assert img-auth sesudah handshake adalah SSPM**, lalu TEE,
   lalu LK (urutan label string + urutan call; pemetaan persis
   call→image inferensi keyakinan sedang).

### 1b. Platform_init 0x235a50 (fakta kode)

Urutan call + label #T# (string 0x25524a): timer_init **0x23e030**
(`0x235a62`, paling awal — penting §2), 0x237374 (PLL), 0x235a34,
0x2269dc (GPIO), 0x245bc0 (WDT_PRE), 0x23a04c (PMIFCLKMGR),
0x239f5c(1) (SPMI), 0x23a014+0x239958 (PWRAP), 0x229320(3)
(LOGSTORE_BOOT), 0x23e250 (TIA; tulis 0x1001c000…), RTC print,
0x228e4c (I2C), 0x24dbe8/0x24dc0c (DEVINFO), 0x2381c0 (PMIC),
lalu **3keys** `0x235c04–0x235c58`: mtk_kpd_gpio_set 0x22909c,
key_pressed(0) `0x235c12`; bila tertekan → delay **20 ms**
(`0x235c1e–20`) → key_pressed(1) `0x235c26` → uuswitch_check
0x240da4. Lolos semua → boot mode=2 (meta/UART), set_flag(1).
**Vol Down sendirian tidak melakukan apa-apa di sini**; harus Vol Up
(key0) + Vol Down (key1) + uuswitch. Sesudah 3keys: CONNSYS,
boot-device init (UFS; cek register 0x100056f0 bit 0x60000
`0x235c76–9c`), Long Pressed Reboot check, PMIC init kedua,
chip_ver. Tidak ada delay tetap besar di platform_init selain
delay 20 ms 3keys (hanya bila key0 tertekan) dan delay µs di init
driver. Durasi DRAM training (dramc, di dalam init-init di atas)
**tidak bisa dihitung dari kode** — bergantung kalibrasi hardware.

### 1c. Boot-reason/charger 0x236ae4 (fakta kode, sebagian)

Di dalamnya: key_pressed(8) power `0x236e46`; charger detect
0x23598a (`0x236ea0`; di dalamnya 0x237b24, bila hasil 1 →
0x235988(0x1c2)); USB/charger boot string 0x258a57; jalur power-off
0x23bb54 (`0x236eda`) bila kondisi charger/power tidak memenuhi.
Tidak ditemukan delay tetap detik-an di fungsi ini. Konsekuensi:
**tanpa power dan tanpa charger yang valid, boot bisa mati di sini
sebelum handshake** — bukan assert, jadi force-brom tidak dievaluasi.

### 1d. bldr_handshake 0x227ee4 — bedah penuh (fakta kode)

- `0x227eec` bl 0x2353b0; `0x227ef0` bl 0x235a30 — fungsi ini
  **stub**: `movs r0,#0; bx lr`. Cabang `cmp r0,#1` di 0x227ef6
  tidak pernah diambil; cabang itu akan menyetel timeout enum=0,
  handshake=0. Di build ini mati.
- `0x227f08` bl **0x2359a8 = deteksi kabel USB via PMIC**
  (baca register 0x10000280 `0x2359aa–ae`, print, ubah bit;
  lalu cek charger 0x23598a / 0x2073f0). **Tidak ada kabel →
  print "PMIC not dectect usb cable!" (0x253b64), return 0
  langsung di 0x227f1c→0x22816a. Handshake menyumbang ≈0 ms.**
- Ada kabel: `sb = 0x1f40 = 8000` ms enum timeout (0x227f20),
  `r5 = 0x9c4 = 2500` ms handshake timeout (0x227f24),
  `fp = 1000` (0x227f34).
- Sebelum loop enum: bl 0x245060, **delay_us(1000)** 0x227f44–48,
  timer start 0x227f52, USB init 0x244db8/0x244da8.
- Loop enum 0x227f6a: **kick WDT 0x2358cc tiap iterasi**,
  poll USB 0x24542c/0x245378; ter-enumerasi (r4≠0) → keluar
  0x227fde. Timeout: elapsed > 8000 → keluar 0x227fe6.
  Tiap elapsed melewati kelipatan 1000 ms (counter r6 mulai 1,
  `mul fp,r6` 0x227f90): cek charger 0x23598a (0x227f98),
  power-key 0x237ad8 (0x227f9e), global==1 → 0x23bb54
  (power-off, 0x227fb0); lalu 0x235e24()==1 dan **r6>1** dan
  power tertekan → **"Enumeration(Skip): powerkey pressed"**
  (0x253bcc) keluar loop (0x227fc0–d8).
  **Nuansa baru: power-skip paling awal ≈2 detik** masuk enum
  (tick 1 dtk pertama hanya menaikkan r6 1→2 di 0x227fda;
  cek power baru jalan di tick berikutnya), dan power harus
  tertekan persis saat tick itu, bukan kapan saja.
- Keluar enum tanpa enumerasi (timeout/skip, r4=0): print
  Enumeration(End), **return tanpa fase handshake**
  (0x228002 cbz r4 → 0x228166).
- Ter-enumerasi: delay_us(1000) 0x228014–18, fase handshake:
  loop 0x228060, timeout total **2500 ms dari awal fase**
  (r7 tidak direset; cek 0x22806e–76), poll receive 0x2456a8,
  tanpa data / byte bukan 0xa0 → **delay_us(20000=0x4e20)**
  0x2280de–e2 lalu loop. Byte 0xa0 (0x2280aa–ae) → handler
  0x208930 timeout 0x12c=300 (0x2280c2–c6), kembali ke loop
  yang sama (timeout 2500 tetap berjalan). 8 byte terkumpul →
  callback usbdl `blx [struct+8]` 0x22810e (Send DA dst).
  Sesudah callback sukses: tunggu flag bit0 maks **1000 ms**
  (0x22812a–34, delay_us(20000) per iterasi, kick WDT
  0x228136).

### 1e. Jendela assert relatif daya masuk, per skenario

Yang bisa dihitung dari kode hanya kontribusi handshake; durasi
platform_init (DRAM/PMIC/UFS init) + sec/dconfig + part_init +
load image **tidak terukur dari dump** (tidak tahu; hanya bisa
diukur watcher PID/log UART di unit). Jadi:

| Skenario | Kontribusi handshake sebelum load image | Catatan |
|---|---|---|
| Tanpa kabel, power normal | ≈0 ms (return langsung 0x227f1c) | Assert img-auth paling cepat relatif; tapi tanpa kabel tidak ada penanda PID, t=0 assert tak teramati dari luar |
| Kabel ke charger saja (tanpa host) | **8000 ms** enum timeout, tanpa fase handshake | PID tidak muncul; assert ≈ init + 8 dtk + load |
| Kabel ke PC, tanpa tool | enum cepat (host-dependent, biasanya <1 dtk, tidak dijamin kode) + **2500 ms** handshake timeout | PID 0x2000 muncul saat enum; assert ≈ PID-muncul + 2,5 dtk + load SSPM/TEE/LK |
| Kabel ke PC + tool handshake/DA | assert boot itu kemungkinan **tidak pernah terjadi** (sesi DA mengambil alih) | Sesuai laporan 28 Des §3 |
| Power ditahan sejak awal + kabel | enum-skip paling awal **≈2 dtk** (tick), lalu return tanpa handshake | Risiko: long-press reboot PMIC (hardware, durasi tidak di dump) dan boot-reason 0x236ae4 bisa mematikan/restart sebelum assert; tidak tahu |
| Vol Down ditahan sejak awal | **tidak mengubah timing apa pun** | 3keys butuh Vol Up+Vol Down+uuswitch; Vol Down sendirian hanya dibaca lagi saat assert. Ini skenario yang benar untuk pola force-brom |
| Vol Up+Vol Down ditahan | 3keys di platform_init (delay 20 ms) → boot mode meta bila uuswitch lolos | Mengalihkan boot, bukan BROM; hindari |
| Fast meta aktif | handshake dilewati total | Boot lanjut mode meta |

Fakta: assert dconfig/sec/dram/pmic (§4) terjadi **sebelum**
handshake; assert img-auth **sesudah** handshake + load.
Inferensi (keyakinan tinggi): pada unit acuan (PID 0x2000 hidup,
DA lolos), boot terbukti melewati semua assert pra-handshake,
jadi assert yang relevan — kalau ada — adalah pasca-handshake:
partition load SSPM/TEE/LK/MCUPM atau gz/tz init sesudahnya.
Apakah assert itu benar-benar tercapai vs hang/return-error
tanpa assert: **tetap tidak tahu** tanpa expdb/UART unit.

---

## 2. Akurasi delay 1500 ms

Fakta kode:

- delay_ms 0x23e248 → b.w 0x23e22c: konversi ms→tick 0x23e1f8,
  start = baca counter 0x23e0ec, busy-wait loop 0x23e23a–44
  membandingkan elapsed via 0x23e1bc (wrap-aware) sampai ≥ target.
  **Tidak ada kick WDT di dalam delay** (lihat §5).
- Counter: register **0x10017008** (literal 0x23e118/0x23e18c),
  basis GPT 0x10017000. Init 0x23e030 (dipanggil platform_init
  paling awal 0x235a62): konfigurasi 0x10017000 bic 0x1c08 /
  orr 0x808 (0x23e052–62), channel di 0x10017040 dst.
- Konversi membuktikan frekuensi counter **13 MHz**:
  ms→tick 0x23e1f8: tick = ms×0x32c8 (=13000) + koreksi kecil
  ((ms×0x208+999)×0x10624dd3)>>… (0x23e1fe–216); batas ms ≤
  0x50a8d, di atasnya return −1. tick→ms 0x23e130:
  ms = ((cnt+0x32c7)×0xa151c331 >>32) >>13, konsisten 13000
  tick/ms. delay_us 0x23e24c→0x23e1da: tick = µs×13 (0x23e11c,
  ×0xd), konsisten.
- Baca counter 0x23e0ec = **median-of-3** (tiga ldr berurutan
  0x23e0ee–f2, pilih nilai tengah) — anti glitch baca register,
  bukan filter waktu.
- Kalibrasi: tidak ada kalibrasi terhadap clock lain di
  0x23e030; ada loop tunggu counter melewati 0x13d61f
  (=1.300.127 tick ≈100 ms @13MHz) maks 0x80000 poll
  (0x23e088–9a) lalu simpan offset skala. Frekuensi diasumsikan
  tepat 13 MHz dari konfigurasi GPT; akurasi absolut bergantung
  kristal 26 MHz/2 — tidak terukur dari dump.

Vonis: **1500 ms = 19.500.000 tick busy-wait, akurasi relatif
sangat tinggi** (overshoot hanya satu iterasi poll: baca
median + banding, orde µs). Keyakinan tinggi. Yang menggeser
titik sampel bukan delay-nya, melainkan print UART di antara
sampel: urutan force-brom = sampel1 → gerbang → print
"Start checking" → delay 1500 → sampel2 → print → delay 1500 →
sampel3. Jadi jarak sampel1→sampel2 = 1500 ms + waktu
gerbang+print (ms-an, bergantung UART/logstore; tidak tahu
persis), sampel2→sampel3 = 1500 ms + print. Pola manusia tidak
perlu presisi ms; yang kritis tetap mengetahui t=0 assert.

---

## 3. key_pressed: debounce atau sampling mentah?

Fakta kode 0x229188 (file 0x29278): key≥0x48 → 0; key8 = power
via PMIC 0x237ad8; selain itu **satu kali ldrh KP_STA**
0x10010004 + (key>>4)×4 (0x2291ac–b2), uji bit (1<<(key&0xf))
active-low (0x2291b6–c2), print bila tertekan, return.
**Tidak ada debounce, tidak ada filter, tidak ada baca ulang,
tidak ada delay** di key_pressed. Sampling mentah satu bacaan.

Konsekuensi: (a) bounce mekanik tombol (orde ms) hanya
berpengaruh bila persis bertepatan dengan titik sampel
t≈0/1500/3000 — probabilitas kecil, tapi state harus stabil
tertekan/lepas di titik itu; menahan/lepas tegas jauh sebelum
titik sampel menghilangkan risiko bounce. (b) Di 3keys,
debounce kasar dilakukan pemanggil: delay 20 ms antara key0
dan key1 (0x235c1e) — di force-brom tidak ada padanannya.
(c) Konfigurasi GPIO keypad 0x22909c: ROW GPIO79/GPIO80 saja,
tanpa kolom (laporan 21 Des). Apakah hardware KP sendiri
punya debounce register yang disetel di 0x22909c: tidak
terbedah tuntas run ini — **tidak tahu**, tapi dari sisi kode
preloader murni sampling mentah. Keyakinan tinggi untuk kode.

---

## 4. Klasifikasi 47 caller assert handler 0x23604c

Scan BL manual: tepat 47. File sumber dari string path assert
di sekitar tiap caller (jendela −0x60 byte; 4 caller tanpa path
dalam jendela diidentifikasi dari konteks laporan lama/label):

| Kelompok (file) | Jumlah | Caller VA | Realistis di unit acuan? |
|---|---|---|---|
| circbuf.c (log buffer) | 4 | 0x20761a, 0x20762e, 0x207682, 0x207696 | Sangat tidak. Assert argumen NULL buffer log; boot normal tidak memicunya |
| download.c (usbdl/DA session) | 3 | 0x208bda, 0x208cd8, 0x208d32 | Hanya **di dalam sesi DA**; bukan boot tanpa tool |
| dramc_top.c (+1 tanpa path 0x220374, konteks DRAM) | 10 | 0x21faf6, 0x21fb6e, 0x21fbe4, 0x2201ac, 0x2202ea, 0x220374, 0x2211a8, 0x221238, 0x22139a, 0x2213c2 | Tidak untuk boot acuan: DRAM init pra-handshake; bila assert di sini, PID 0x2000 tidak akan muncul |
| emi.c | 1 | 0x225bb8 | Sama, pra-handshake |
| gz_init.c | 4 | 0x226a56, 0x226aa0, 0x226fcc, 0x227146 | Mungkin pasca-load TEE/GZ; tapi gz_pre_init jalan pra-handshake dan lolos terbukti dari PID hidup — sisa assert gz pasca-handshake tidak terpetakan persis, keyakinan rendah |
| main/dconfig (line 169) | 1 | 0x22b048 | Tidak: pra-handshake, terbukti lolos |
| pmic (mt6360 is_hw_exist) | 1 | 0x2333a6 | Tidak: pra-handshake |
| **partition.c** | **5** | 0x234c32 (234 cert), 0x234c54 (240), 0x234d58 (153 overlap), 0x234d88 (159 overlap), 0x234e28 (284 hash) | **Paling realistis.** Load SSPM/TEE/LK/MCUPM pasca-handshake; digerbangi flag auth per-image (laporan 28 Des) |
| platform.c | 1 | 0x23670e | Pra-handshake, tidak |
| pmic_initial_setting.c | 1 | 0x238a2c | Pra-handshake, tidak |
| pmic_wrap_init.c | 1 | 0x2399a0 | Pra-handshake, tidak |
| sboot.c / sec.c / sec_auth.c | 4 | 0x23c56c, 0x23c74c (sec line 0xc6), 0x23c79a, 0x23c880 | Pra-handshake (sec_init); terbukti lolos di boot acuan |
| srclken_rc.c | 1 | 0x23d964 | Pra-handshake, tidak |
| tz_init.c | 1 | 0x23fd5a | Pasca-handshake (0x22b290); mungkin, tapi hanya bila data TZ rusak — tidak ada bukti |
| tz_tags.c (2 tanpa path dalam jendela: 0x24040a, 0x2405cc) | 7 | 0x2402e0, 0x240328, 0x24040a, 0x2405cc, 0x240716, 0x240748 + 1 dihitung di baris ini* | Pasca-load TEE; mungkin secara kode, tanpa bukti unit |
| hacc_export.c / sboot_state.c | 3 | 0x249382, 0x24965c (line 0x4a), 0x2496a6 | sboot_state dipanggil dari is_BR_cmd_disabled/sec_init; nilai tak dikenal → assert, tapi image stok lolos (laporan 28 Des) |

*Hitungan baris tz_tags: caller terdaftar 0x2402e0, 0x240328,
0x24040a, 0x2405cc, 0x240716, 0x240748 = 6; total tabel =
4+3+10+1+4+1+1+5+1+1+1+4+1+1+6+3 = 47. ✔

Deduksi kunci (inferensi keyakinan tinggi): PID 0x2000 hidup +
DA lolos membuktikan boot melewati platform_init, sec_init,
dconfig, boot-reason, part_init, gz_pre_init, dan handshake.
Maka dari 47 caller, yang masih bisa jadi assert boot acuan
hanya kelompok pasca-handshake: **partition.c (5, kandidat
utama)**, tz_init/tz_tags (7), sebagian gz_init, dan
download.c hanya bila tool tersambung. Sisanya tereliminasi
oleh gejala unit itu sendiri. Tetap tidak tahu apakah boot
benar-benar assert atau berhenti non-assert (return error
part_load tanpa assert ada, mis. 0x234e62; hang; power-off
charger) — expdb/UART unit satu-satunya penutup.

---

## 5. Watchdog selama assert handler & force-brom check

Fakta kode:

- Kick WDT = **0x245970**: tulis 0x1971 ke **0x10007008**
  (WDT_RESTART), lalu b.w 0x24596c (bx lr). Wrapper
  0x2358cc dan 0x2358d0 keduanya `b.w 0x245970` — fungsi sama.
- Caller kick (scan BL): 0x2358cc dipanggil 6× — 0x2063a4,
  0x20667e (loop gz/download), **0x227f6a (loop enum)**,
  **0x228092 (loop handshake)**, 0x228136 (tunggu flag
  pasca-DA), 0x2369f2. 0x2358d0 dipanggil 6× — 0x2089fc,
  0x208d86 (download), 0x227e96, 0x22ae3a/0x22ae9a (wrapper
  jump-to-image, sebelum lompat), **0x235e08 (fatal handler)**.
- **Assert handler 0x23604c, fatal handler 0x235dd4 sebelum
  force-brom, fungsi force-brom 0x23cd80, dan delay_ms:
  tidak ada kick sama sekali.** Kick pertama sesudah assert
  baru di loop tunggu-power-lepas 0x235e00–16 (kick 0x235e08
  lalu delay 5000 ms, maks 3×), yaitu **sesudah** pola 3 detik
  selesai. Hang loop akhir 0x235e18 juga tanpa kick → WDT
  (bila enable) yang akhirnya me-reset unit dari hang; itu
  konsisten dengan "reboot berikutnya" tanpa cabut daya.
- Konfigurasi timeout/enable WDT: fungsi mode-config
  0x2457be (tulis MODE 0x10007000 dengan key 0x22000000,
  bit enable/irq/reset) **tidak punya caller BL** di image —
  kemungkinan dipanggil via tabel fungsi/pointer atau tidak
  dipakai build ini. Fungsi disable 0x245940 (bic #1 +
  key 0x22000000 ke 0x10007000) hanya dipanggil 0x2460fa.
  Jadi **nilai timeout WDT runtime tidak terbukti dari dump**
  (bisa warisan BROM/default hardware). Tidak tahu.

Risiko reset di tengah pola 3 detik (inferensi): jendela tanpa
kick dimulai sejak kick terakhir sebelum assert. Skenario
kabel-ke-PC tanpa tool adalah yang paling aman secara WDT:
kick berjalan terus selama enum+handshake, kick terakhir
≈ akhir handshake timeout, lalu load image sampai assert —
jaraknya hanya durasi load+verifikasi (detik-an paling lama
untuk image besar; tidak terukur). Skenario tanpa kabel /
charger: kick terakhir bisa jauh sebelum assert (tidak ada
kick di main load path), sehingga bila timeout WDT pendek,
reset bisa jatuh di tengah pola 3 detik atau bahkan sebelum
assert tercapai — dan reset itu sendiri mengulang boot
(assert lagi, kesempatan baru, tapi pola harus diulang dari
awal dan t=0 bergeser). Tanpa nilai timeout terbukti, ini
**risiko terbuka, bukan vonis**. Yang pasti dari kode: pola
3 detik tidak dilindungi kick.

---

## Ringkasan: fakta baru vs inferensi vs tidak tahu

**Fakta baru (kode, keyakinan tinggi):**
1. Urutan main lengkap terpetakan; assert dconfig 0x22b048
   pra-handshake; image assert-capable pertama pasca-handshake
   = SSPM (lalu TEE, LK) via wrapper 0x22ac9c→part_load.
2. Handshake: tanpa kabel ≈0 ms; charger saja 8000 ms tanpa
   fase handshake; PC tanpa tool = enum cepat + 2500 ms;
   power-skip enum paling awal ≈2 dtk dan hanya di tick 1 dtk;
   stub 0x235a30 membuat cabang timeout-0 mati.
3. Delay 1500 ms = busy-wait GPT 13 MHz (0x10017008),
   19,5 jt tick, median-of-3 read, tanpa kick; akurasi relatif
   orde µs; geseran titik sampel dari print UART, bukan delay.
4. key_pressed sampling mentah satu ldrh KP_STA, tanpa
   debounce/filter/delay.
5. 47 caller assert terklasifikasi per file; deduksi gejala
   menyisakan partition.c (utama) + tz/gz pasca-handshake.
6. Tidak ada kick WDT di assert handler, force-brom check,
   maupun delay; kick baru sesudah pola, di loop tunggu power;
   hang akhir tanpa kick.

**Inferensi:** pemetaan call→image SSPM/TEE/LK (sedang);
assert acuan pasca-handshake (tinggi, dari gejala);
WDT me-reset hang akhir (sedang, bergantung enable).

**Tidak tahu (tidak bisa ditutup dari dump):** durasi
platform_init/DRAM/load (jadi t=0 assert absolut dari daya
masuk tidak terhitung), apakah boot unit benar-benar assert,
timeout/enable WDT runtime, debounce hardware KP, durasi
long-press PMIC, perilaku BROM slot sebelah, DA/auth BROM.
Penutup termurah tetap: expdb + readback preloader/misc unit
(read-only) dan watcher PID pasif (laporan 28 Des §8).
