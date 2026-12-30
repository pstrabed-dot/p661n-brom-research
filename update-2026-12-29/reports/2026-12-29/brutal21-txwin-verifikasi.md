# Brutal21 sudut A — Verifikasi independen rantai teoritis TXWIN seccfg/flag DA (brutal20)

Offline murni, read-only, audit saja. Tanpa payload/PoC/urutan exploit.
HP tidak disentuh. Binary acuan `preloader_b_143_8ysh.img` sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(diverifikasi ulang sesi ini), VA = file + `0x1FFF10`, Thumb-2.
Basis yang diaudit: brutal20-txwin-endgame, brutal7-txwin,
brutal17-txwin-paket6-peta. Metode sesi ini: sweep Capstone sendiri
125.525 insn `0x201100..0x24F800` (skipdata), graf BL, pelacak
ROPI/GOT (`ldr [pc]` → `add pc` → deref GOT) untuk
`0x2769D0/0x2769D4/0x272158/0x2745A4`, disassembly manual semua
titik kunci, dump tabel policy `.data`, scan string SLA.

**Vonis: rantai brutal20 untuk pointer seccfg `0x2769D0` dan flag DA
`0x272158` TERKONFIRMASI di level kode, dengan tiga koreksi material:
(1) `0x2769D4` BUKAN penentu img-auth — lock_state-nya hanya
dinormalisasi/di-log, tidak dipakai memilih policy; rantai keputusan
D4 brutal20 gugur, sisa risiko deref-crash saja. (2) Kondisi di
`0x24971C` bukan `[0x2769D0]==0` melainkan flag global lain
`0x2745A4`. (3) Flag DA adalah BYTE (`strb/ldrb`), bukan word.
Semantik field terbukti persis: nilai `0` di field `+0` mematikan
verify DA cmd `0xD7` seluruhnya (string `usbdl_vfy_da:disabled`),
nilai `0` di field `+4` mematikan cert+hash img-auth `part_load`
(termasuk LK) lewat tabel policy. SLA DA2 tidak disentuh gerbang
preloader mana pun: DA1 asli yang diterima tanpa verify tetap
menjalankan rantai DA2/SLA-nya sendiri. Semua tetap bersyarat
gerbang HW TXWIN/EP0 yang belum uji perangkat (brutal7/17).**

## 1. Koreksi atas brutal20 (yang berubah)

| Klaim brutal20 | Hasil audit ulang sesi ini |
|---|---|
| `0x24971C`: bila `[0x2769D0]==0` hasil 1, selain itu field `+0xC` dari `[0x2769D4]`, masuk img-auth boot | Salah global pertama. `0x24971C` ROPI → GOT `0x269B84` → **`0x2745A4`**; `ldr r3,[r3]` di `0x249722`, `cbz` → lock_state=1. Baru cabang nonzero membaca `[0x2769D4]+0xC` (`0x249726–0x24972E`, GOT `0x269C3C`). `0x2745A4` di-nol-kan `sec_init` (`0x23C720`), di-set 1 hanya bila load lock seccfg sukses (`0x23C7D8`). |
| `0x2769D4` ikut menentukan img-auth LK (rantai ADA cabang boot) | **Gugur sebagai rantai keputusan.** Satu-satunya pemanggil `0x24971C` adalah `0x23CAF8` di `0x23CAE0` (sec_policy). Di sana lock_state dinormalisasi (`0,1,2,≥5→4; 3→3; 4→4`, `0x23CB02–0x23CB1A`) dan di-print (`[SEC_POLICY] lock_state`, `0x25B1AB/0x25B1CB`), tetapi byte policy dipilih hanya oleh hasil field `+4` dan indeks partisi (`0x23CB38–0x23CB62`). Lock_state tidak masuk pilihan. D4 korup = deref tanpa validasi di `0x24972E` (crash) bila `0x2745A4==1`; bukan pengubah keputusan. |
| Flag DA `0x272158` dibaca/ditulis gerbang D7/D5 | Terkonfirmasi alamat + GOT `0x2698A4`, ditambah presisi: **byte**. Tulis `strb` `0x208CE4`, baca `ldrb` `0x208D02`, banding `==1` persis. Dua situs ROPI itu satu-satunya di sweep; flag tidak pernah di-clear ulang di dispatcher. |
| Field seccfg "sah-tapi-salah-tipe mengubah keputusan"; nilai tak sah = assert | Dipertajam §2: hanya `0` yang mematikan, `0x11` memaksa verify, `0x22` mendelegasikan ke bit efuse, nilai lain assert terminal. Tidak ada tipe keempat yang sah. |
| Perilaku assert `0x23604C` belum uji (hang vs reset) | Di level kode **terbukti non-return**: `0x23604C` print → `0x236038` → tail `0x235DD4` → loop tak berujung `b 0x235E18`. Cabang sesudah assert (mis. tulis flag sesudah D7 gagal `0x208CDC`, jump sesudah D5 gagal `0x208D36`) tidak terjangkau di kode. Reset oleh WDT selama hang adalah soal HW, tetap belum uji. |
| `0x249704` meneruskan field `+4` ke img-auth | Terkonfirmasi, dengan arah persis §3: idiom `subs/rsbs/adcs` di `0x24970E–0x249712` adalah booleanize `==1`, bukan inversi. |

Sisanya dari brutal20 yang disentuh audit ini (fase main/handshake/
dispatcher vs boot, kematian picachu, SLA/storage tidak dibuka
target preloader) konsisten dengan graf BL sesi ini; tidak diulang.

## 2. Pointer seccfg `0x2769D0` — konsumen dan semantik field

- GOT `0x269C38`. Penulis sah satu-satunya `str` di `0x2497D8`
  (`seclib_img_auth_init 0x2497B4`): pointer = `0x23CD38()+0x3C`.
  Pemanggil tunggal `0x2497B4` adalah `sec_init 0x23C704` di
  `0x23C77E`; `sec_init` pemanggil tunggal `main 0x22AF74`, sebelum
  USB/handshake. Tidak ada penulis ulang di dispatcher (graf BL +
  ROPI sweep sesi ini).
- Isi struct diisi default dari stack `sec_init`: `0x249758`
  memcpy `0x38` B ke `[0x2769D0]` (`0x249784–0x249786`), field
  `+0=+4=0x11` (`0x23C768–0x23C76E`), `+0x28` salinan string
  `1A52A367CB12C458`. Jadi keadaan normal kedua field = `0x11`.
- Konsumen sesudah jendela EP0 (ROPI tuntas sesi ini):
  `0x249620` field `+0`, `0x249678` field `+4`, `0x249744`
  field `+0x28` (hanya dipanggil init `0x2497E8`), `0x249784/0x24978A`
  (init). Nol validasi rentang/identitas pointer; nol cek null —
  pointer null = deref fault di `0x24962A/0x249684`, perilaku
  exception-nya HW.
- Semantik kedua getter identik bentuknya (`sboot_state.c`):

  | Nilai field | `0x249620` (+0, DA) | `0x249678` (+4, img) |
  |---|---|---|
  | `0x11` | return 1 (verify wajib) | return 1 |
  | `0x22` | return booleanize bit efuse `0x24DA94` (MMIO `0x11C10060` bit 1) | sama; argumen hanya memilih log |
  | `0` | return 0 (verify mati) | return 0 |
  | lain | print + assert terminal `0x24965C/0x2496A6` | sama |

- Pemanggil `0x249620`: hanya `0x208C48` (cmd `0xD7`) dan
  `0x23C6CC` (cek SBC `0x23C6C4`, jalur init: field `+0==1` +
  config `0x249530` nonzero → 1). Sesudah handshake, satu-satunya
  konsumen field `+0` adalah D7.
- Pemanggil `0x249678`: hanya `0x24970A` di wrapper `0x249704`;
  pemanggil wrapper hanya `0x23CAEC` di sec_policy `0x23CAE0`;
  pemanggil sec_policy via `0x23CBF4` hanya `part_load 0x234BB0`
  dan jalur env `0x207EA4`. Jadi field `+4` sesudah handshake
  hanya hidup di `part_load`.

## 3. Img-auth boot/LK — tabel policy yang menentukan

`0x23CAE0` (sec_policy) + `0x23CBF4` + `part_load 0x234B54`,
dibaca ulang penuh sesi ini:

1. `sp0 = booleanize(0x249678(1)==1)` dari field `+4`;
   `sp4 = lock_state` dari `0x24971C` (D4, §1 — log saja).
2. Tabel policy `.data 0x2685E8`, 15 entri × `0x1C`
   (default, preloader, **lk idx 2**, logo, boot, system, tee1/2,
   oemkeystore, keystore, userdata, md1img, md1dsp, md1arm7,
   md3img). Semua entri byte `+0x14=0x01`, byte `+0x16=0x03`
   (dump sesi ini).
3. `sp0==0` → byte `+0x14=1`; `sp0==1` → byte `+0x16=3`;
   `0x23CBF4` ambil bit 1: `1→0`, `3→1`. Hasilnya
   `img_auth_required` (string `0x25793A` di `part_load`).
   Partisi tak dikenal → entri default, byte sama.
4. `part_load`: bila required (`0x234C0C` nonzero) →
   `security_sync 0x23C690`, cert-verify `0x249E8C`, hash
   `0x24BA28(0)`; gagal salah satu = assert terminal
   (`0x234C32/0x234C54`). Bila tidak required, **kedua verify
   dilewati utuh** (`0x234C0C cbz 0x234C58`).

Dampak boot LK bila field `+4` terbaca `0` (syarat cabang brutal20
tetap: handshake tidak selesai, korupsi sudah terjadi saat
enumerasi, `sec_init` tidak jalan ulang): preloader menerima image
LK dari partisi tanpa cert-chain dan tanpa hash. Yang **tidak**
dilewati: baca storage, parse header image `0x234ADC`, cek tumpang
tindih region (`0x234D2E–0x234D90`, assert), dan seluruh verifikasi
milik LK sendiri sesudah jump (AVB dsb. — di luar binary ini, tidak
dibuktikan audit ini). Jadi "LK tak bertanda tangan diterima
preloader" terbukti kode; "boot Android tak terverifikasi" tidak.

## 4. Flag DA `0x272158` + syarat residensi DA

Cmd `0xD7` (`0x208B8E–0x208CE6`) dan `0xD5` (`0x208CE8–0x208D68`)
dibaca ulang penuh:

- D7 menerima tiga nilai, echo tiap nilai; ukuran image
  `>0x400000` = assert (`0x208BBC`). Image diterima ke DRAM
  `0x40200000` lewat konteks recv `[0x27215C]+8 → vtable+4`
  (`0x208BFC–0x208C0E`); checksum XOR dikirim balik, tidak
  dibandingkan preloader. **Tidak ada cek header/magic/entry DA**
  di D7 maupun D5.
- Gerbang verify sesudah recv: `0x249620()` di `0x208C48`.
  Return 0 → print `usbdl_vfy_da:disabled` (`0x250981`), status 0,
  lompat ke akhir: flag byte `0x272158=1` (`0x208CDC–0x208CE4`).
  Return nonzero → muat kunci `0x23C864→0x249A80`, syarat
  ukuran `≤0x60000` dan `> sig_size`, verify ekor `0x23C854`
  (sig_size wajib `0x100`, selain itu -1) → `0x249AB8`.
  Gagal → memset image sebesar ukuran terima + assert terminal;
  tulis flag sesudah assert tidak terjangkau (§1).
- D5: status awal `0x7024`; flag byte `==1` → status 0
  (`0x208CFC–0x208D08`). Gagal = assert terminal. Lolos → blok
  argumen di `0x401FFFF4` (`0x58885168, 1, 3`), operasi cache,
  `0x24592C(4)`, jump `0x22AE30(0x40200000, 0x401FFFF4, 0xC)`
  tail `0x24EF10`. **Tidak ada re-verify hash, tidak ada cek
  ukuran/magic image resident.**
- Syarat residensi persisnya: isi DRAM `0x40200000` yang bisa
  dieksekusi sebagai DA1 + blok argumen itu. Flag saja tanpa image
  resident yang sah hanya melompat ke isi DRAM apa adanya
  (brutal20 §4 terkonfirmasi). Flag tidak di-clear saat D7 mulai,
  jadi secara kode D5 tidak membedakan "flag dari D7 sesi ini"
  vs "flag sudah 1 sebelum D7" — pembeda itu tidak ada di binary.

## 5. Bila verify dilewati — DA unsigned dan SLA DA2

Tiga hal yang wajib dibedakan:

1. **DA tak bertanda tangan jalan (level kode): YA, bersyarat.**
   Bila field `+0` terbaca `0`, D7 menerima image terima apa
   adanya (≤`0x400000`, tanpa syarat `0x60000`/`sig_size` jalur
   verify), set flag, dan D5 melompat ke `0x40200000`. Ini
   terbukti dari disassembly §4. Yang belum terbukti adalah
   TXWIN/EP0 benar-benar bisa membuat field itu terbaca `0` di
   perangkat (gerbang HW §6) — audit ini tidak menaikkan itu.
2. **SLA DA2 tetap: YA untuk rantai DA asli.** Preloader acuan
   tidak punya gerbang SLA: scan string sesi ini nol `SLA`,
   dispatcher tidak punya cmd auth/SLA, dan tidak ada global
   preloader di peta ini yang dibaca DA2. SLA hidup di dalam DA2
   sesudah DA1 jalan (ledger brutal11/14 — di luar disassembly
   preloader sesi ini, dilabeli sebagai ledger). Melewati verify
   D7 tidak mengubah isi DA1/DA2 asli; DA1 asli yang diterima
   tanpa verify tetap memverifikasi DA2 dan tetap menuntut SLA
   sebelum permukaan flash. Membuka gerbang jump ≠ melewati SLA,
   persis brutal20 §5, terkonfirmasi.
3. **Kode arbitrer sebagai DA1: jump terbukti, sisanya tidak.**
   Secara kode D5 melompat ke isi DRAM tanpa cek identitas,
   jadi batas "SLA tetap" di poin 2 hanya berlaku selama DA yang
   jalan adalah DA asli. Apakah image non-asli bisa berfungsi
   (init HW, protokol, storage) dan apa dampaknya ke SLA adalah
   di luar bukti offline ini dan tidak diklaim. Audit ini tidak
   menyusun rantai ke sana.

## 6. Kode terbukti vs asumsi HW

| Terbukti dari binary acuan (sesi ini) | Asumsi/HW belum uji |
|---|---|
| Semantik field `+0/+4` (`0/0x11/0x22`/assert), default `0x11/0x11`, penulis tunggal pra-USB | Akumulasi bulk pra-handshake melewati cap `0x400` (paket 6–8, brutal7/17) |
| D4/lock_state tidak menentukan img-auth; kondisi `0x2745A4` | Tulis EP0 benar-benar mencapai `0x2769D0`/flag dengan nilai terkendali |
| Tabel policy: field `+4=0` → img_auth 0 semua partisi termasuk lk; cert+hash dilewati, parse header tetap | Timing enumerasi vs jendela handshake; cabang boot tercapai sesudah korupsi |
| Flag DA byte, `==1`, tanpa clear, D5 tanpa re-verify/cek header | Isi DRAM `0x40200000` persisten & sah saat D5 tanpa D7 sah |
| D7 verify-mati menerima ≤`0x400000`, flag=1; gagal verify = memset + assert non-return | Nilai bit efuse `0x11C10060` bit 1 di unit target (menentukan jalur `0x22`) |
| Assert `0x23604C` non-return di kode (loop `0x235E18`) | WDT me-reset selama hang assert; perilaku deref pointer null/korup |
| Nol SLA/cmd auth di preloader acuan | DA1 non-asli berfungsi; verifikasi LK/AVB sesudah jump LK |

## 7. Mitigasi vendor (pertahanan, ringkas)

1. Clamp RX di sumber + validasi invarian URB (akar, brutal9/17/20).
2. Validasi identitas pointer `0x2769D0` (arena seccfg dikenal)
   sebelum `0x249620/0x249678`; cek null saja tidak cukup karena
   struct nol = kedua verify mati.
3. Pisahkan arena flag DA/konteks recv dari buffer USB; D5
   verifikasi ulang hash image resident, bukan flag byte saja;
   clear flag di awal D7.
4. Reset state keputusan (pointer seccfg, flag DA) di awal
   dispatcher dari sumber sah, atau buktikan tak ada penulis host
   sebelum titik itu.
5. Regresi: bulk OUT berlebih pra-handshake → NAK/reset bersih,
   sesudahnya D7-verify, img-auth boot, dan lock_state tetap sah.

## 8. Vonis + keyakinan

- Semantik seccfg `0x2769D0`, tabel policy img-auth, flag DA byte,
  residensi D7/D5, assert non-return: **tinggi (±90%)** —
  disassembly + ROPI/GOT + dump tabel sesi ini.
- Koreksi D4 (bukan penentu img-auth) dan global `0x2745A4`:
  **tinggi** — pemanggil tunggal + alur `0x23CAE0` tuntas.
- DA unsigned diterima bila field `+0=0`: **tinggi di level kode**;
  tercapainya keadaan itu via TXWIN: **belum terbukti** (HW).
- SLA DA2 tetap untuk rantai DA asli: **tinggi** untuk permukaan
  preloader acuan; isi DA2 sendiri dari ledger brutal11/14.
- Dampak ledger: endgame TXWIN menyempit ke **satu pointer**
  (`0x2769D0`, dua field) + **satu flag byte** (`0x272158`).
  D4 keluar dari daftar target keputusan. Penentu tetap gerbang
  HW donor dan bukti lapangan, persis brutal16/17/20.
