# Brutal47 — Field log runtime DA1 `+4/+8` pra-`platform_init`: penulis/pembaca, jaminan host, short-read (P661N MT6833)

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/kirim/beli/login, unit brick anonim.
Binary `MT6833_2.bin` 771.152 B, sha256 dihitung ulang
run ini
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`.
DA1 file `0x39DC`, VA `0x200000`, len `0x51A18`. Runtime
packet `0x2713C0`: `+4`=log_level, `+8`=log_channel.
Acuan: brutal45 (sink poll tak berujung sesudah WDT
mati), brutal31 (transport/short-read). Semua offset VA
DA1, disassembly Capstone sendiri run ini + scan literal
seluruh DA1: 23 site literal `0x2713C0`, nol literal
`0x2713C4`/`0x2713C8` (tidak ada akses langsung ke
field tanpa base runtime).

**VONIS: host BISA memastikan log mati sebelum
`platform_init` — dengan syarat payload env PENUH —
dan tidak ada penulis lain yang menimpanya sesudah
env sampai platform_init.** (1) Satu-satunya penulis
`+4` di seluruh DA1 adalah runtime-init (default 2)
dan env (nilai host verbatim); penulis `+8` hanya
runtime-init (default 1), env, dan satu handler terdaftar
pasca-dispatcher (`0x202546`, tak terjangkau
pra-platform). (2) `hw_init` TIDAK menimpa `+4/+8`:
tulis runtime-nya hanya `+0x28` (project) dan `+0x2C`
(skip_erase). (3) Env menyalin tanpa validasi/clamp/
mask: `log_level>4` + `log_channel=0` dari host
bertahan apa adanya melewati hw_init, log main, timer
ops, sampai printf pertama `platform_init`. (4) Jaminan
ini by-construction, bukan terverifikasi di kawat:
status 0 env dikirim SEBELUM copy, tidak ada readback
pra-platform; bukti lolos pertama tetap notify SYNC.
(5) Short-read env merusak jaminan secara terukur
(§4): payload <8 B = salah satu field sampah stack;
payload penuh `0x14` wajib protokol. Pengecualian
99%: pra-env log masih hidup default (level 2,
channel 1=UART2) — sink poll di fase itu di bawah WDT
hidup, bukan permanen; host tidak bisa mematikannya
lebih awal dari env.

## 1. Penulis `+4/+8` — urut eksekusi crt0 → platform_init

| Tahap | Site | Tulis |
|---|---|---|
| crt0 | `0x2000A0–B4` | BSS `0x270000–0x2773D0` dinolkan (pool `0x2000D4/D8`); `0x2713C4/C8` ikut 0 |
| main `0x201700` | `0x201704–24` | boot-arg struct `0x271310` (12 B, terpisah dari runtime), heap init `0x209788`; tidak menyentuh runtime log |
| runtime-init `0x2037DC` (main `0x201740`) | `0x2037F2` `str r0(=1),[r3,#8]`; `0x203800` `str r1(=2),[r3,#4]` | **default log_channel=1 (UART2), log_level=2**; juga `+0`=2 checksum, `+0x10/+0x14=0x1000`, `+0x24=0x68`, dst |
| channel-init `0x203030` (main `0x201744–48` via ops) | — | menulis channel-ops `0x238E98`, bukan runtime; nol akses `0x2713C0` |
| `0x209DD4` dram-base (main `0x20174A`) | `0x209E26` `strd [0x271140+0x20]` | struct dram, bukan runtime |
| sync `0x203758` (main `0x20174E`) | — | nol tulis runtime; log gagalnya membaca default level 2/channel 1 |
| **env `0x203438` (main `0x201752`)** | `0x2034CC` `str [r5+0x40]→[r4,#4]`; `0x2034D0` `str [r5+0x44]→[r4,#8]` | **log_level/log_channel = payload host verbatim**, tanpa cmp/clamp/mask (beda `ufs_provision` `0x2034D6–DE` di-`&3`); sekalian `+0xC`=system_os, `+0x34`=ufs&3 |
| hw_init `0x203560` (main `0x201756`) | `0x20366C` `str [r3,#0x28]`; `0x2036C8` `str.w [fp,#0x2C]` | hanya project/skip_erase — §3 |
| main pasca-hw `0x20175A–86E` | — | log gated, timer ops `0x238ED8[0]/[+0xC]` (`0x2017FA–802`), PMIC hanya boot-arg `+8`==0, EMI-release hanya bit1=0 (jalur `+8`=3 melewati keduanya); nol tulis `+4/+8` |
| platform_init `0x209E44` | `0x209E88–96` | menimpa runtime `+0x10/+0x14=0x8000`, `+0x1C=0` saja (brutal45); `+4/+8` tidak disentuh |

Scan literal seluruh DA1 menutup sisanya: 23 pool
`0x2713C0`, semua ref terklasifikasi — getter `+4`
(`0x201D68`), sink/framing `+8`, env, hw `+0x28/+0x2C`,
runtime-init, platform `+0x24` baca, setter pasca-
dispatcher (`+0` `0x2029A0/0x202EEE`, `+0x20`
`0x2028A2`, `+0x24` `0x2029F8`), copy-out runtime→stack
(`0x202478` ldm/stm, baca), pembaca `+0x10/+0x1C/+0x30/
+0x28`. **Satu-satunya penulis `+8` di luar
runtime-init+env adalah `0x202546` `str #1,[r3,#8]`**
di handler `0x2024F0` (terdaftar di tabel registry
`0x20A0E8`, pasca-dispatcher, sesudah recv struct
`0x1C`); tidak ada `bl` langsung ke `0x2024F0` dan ia
tidak terjangkau sebelum dispatcher.
Penulis `+4` di luar runtime-init+env: nol.

## 2. Pembaca `+4/+8` pra-platform_init

**log_level `+4`**: satu-satunya pembaca langsung
getter `0x201D68` (`ldr r3,[pc,#4]` pool `0x201D70`;
`ldr r0,[r3,#4]`; `bx lr`). Semua gerbang printf di
jalur ini pola sama: `bl getter; cmp r0,#N; bhi skip`
(unsigned) — N=2 info, N=4 error, N=1 sebagian dram.
Site di jalur: `0x209DD4` pra-env (`0x209DE2/0x209DFC/
0x209E08`, default), sync gagal `0x203796`, env gagal
`0x203478/0x203498/0x2034B0` (default, sebelum copy)
+ env trailing `0x2034E0–514` (nilai host baru), hw_init
belasan site (`0x203592–0x2036EE`, nilai host), main
pasca-hw (`0x20175A–0x20186A`), platform_init
(brutal45 §1). Pengecualian: arg printf env trailing
membaca langsung `[r4,#4]`/`[r4,#8]` (`0x2034EA/FA`)
untuk dicetak — tetap di dalam gerbang getter ≤2.
Assert `0x2095C0` TIDAK bergerbang level: selalu
vsnprintf lalu sink; hanya `log_channel=0` yang
mematikannya.

**log_channel `+8`**: tiga pembaca. (a) Sink
`0x201D74`: `ldr [r3,#8]` `0x201D7A`; bit1 (`lsl #30;
bpl`) → framed type-2 kanal data; else bit0
(`lsl #31; bpl 0x201D9E` return 0) → UART2 raw; channel
0 → return 0 nol kirim, nol poll (brutal45 §2.2).
(b) Framing recv `0x20330C` (`0x20331E/33E/354/36A`)
dan send `0x20339C` (`0x2033B0/D0`): bit1 saja, untuk
IRQ-mask refcount `0x201328/0x2013C4` selama raw
transfer; channel 0/1 = tidak ada masking, transport
tetap jalan. (c) Print arg env `0x2034FA` di atas.
Tidak ada pembaca yang membandingkan channel secara
utuh (==) pra-platform: hanya bit0/bit1 yang berarti;
bit lain diabaikan semua pembaca jalur ini.

Urutan paparan sink: sebelum env, default
level 2/channel 1 berarti printf `0x209DD4`/sync-gagal/
env-gagal benar-benar masuk sink UART2 (poll THR
`0x20A5C0` tanpa batas, brutal45) — tapi fase ini WDT
warisan masih hidup (brutal31 §2.3), macet = reset ke
preloader, sesi ulang. **Copy env adalah titik balik**:
printf pertama yang membaca nilai host adalah env
trailing sendiri (`0x2034E0` dst), lalu hw_init, main,
platform_init — semuanya sesudah copy, tidak ada
printf di antara status-send dan copy.

## 3. hw_init tidak menimpa — bukti per tipe parameter

hw_init menulis runtime tepat dua kali, keduanya dari
pool `0x203738`=`0x2713C0`: tipe 2 project
`0x20366A–6C` → `+0x28`; tipe 4 setting `0x2036C4–C8`
→ `+0x2C` skip_erase. Tipe lain tidak menyentuh
runtime: tipe 1 charger menyimpan pointer param ke
global `0x271170` (`0x2035FA–FC`); tipe 3 dram `strd`
ke `0x271078` (`0x203694–98`); sebelum loop
`str #1,[0x271008+0x14]` (`0x2035C2–CA`, struct
project, bukan runtime) dan memcpy tipe 2 `0x18` B ke
`0x271008` (`0x203658–62`). Param heap: alloc
`malloc(len_byte)` (`0x203628–2C`), memset nol
len_byte (`0x2035D4–DA`), recv kapasitas len_byte —
payload lebih besar ditolak framing (`0xC0010006`,
tidak didrain), jadi tidak ada heap-overflow tulis dari
payload; len_byte kecil hanya OOB-baca field param
(`+8/+0x14/+0x18`) yang hasilnya tetap ditulis ke
offset tetap `+0x28/+0x2C`/global di atas. Count/tipe
berapa pun, `+4/+8` tidak terjangkau hw_init. Short-
read hw_init (count/len/param sampah, brutal31 §2.3)
karenanya tidak bisa menghidupkan lagi log; risikonya
tetap di project/skip_erase/dram/charger, bukan log.

## 4. Short-read env: pengaruh persis ke jaminan

Env: magic recv kapasitas 4 ke buffer stack `r5`
(`0x203446–68`), payload recv kapasitas `0x14` ke
`r5+0x40` (`0x203484–92`), return recv dicek
(`0x203494–96` cbz) tapi **payload_len hasil di
`[r7,#4]` tidak pernah dibaca lagi**. Buffer tidak
dinolkan (nol memset di env): byte di luar payload =
sisa stack panggilan sebelumnya (channel-init/
`0x209DD4`/sync/printf), bukan nol BSS, dan tidak ada
jalur priming host yang teridentifikasi (buffer sync
beda frame, magic env di `r5` berjarak `0x40` dari
payload). Copy `0x2034C8–DE` selalu membaca 4 word
penuh dari `r5+0x40` apa pun payload_len-nya:

| payload_len | log_level `+4` | log_channel `+8` | Jaminan log mati |
|---|---|---|---|
| 0 | sampah penuh | sampah penuh | tidak ada |
| 1–3 | byte rendah host, sisa sampah | sampah penuh | tidak ada (channel bisa bit0/bit1=1) |
| 4 | eksak host | sampah penuh | level saja; assert/sink tetap judi |
| 5–7 | eksak host | byte rendah host, byte atas sampah | **bit0/bit1 ditentukan byte payload `+4`** — semua pembaca hanya tes bit0/bit1 (§2), jadi byte itu 0 = sink mati terjamin walau byte atas sampah |
| ≥8 | eksak | eksak | penuh untuk log |
| 13–`0x14` | eksak | eksak | + system_os eksak (≥12), ufs byte eksak (≥13) |

Catatan baris 1–3: log_level parsial dengan byte
rendah >4 memang selalu >4 unsigned apa pun sampah di
atasnya, tapi channel sampah membatalkan jaminan
sink/assert. Jadi ambang teknis jaminan log = payload
≥5 B dengan `[0..3]`>4 dan `[4]` bit0=bit1=0; ambang
protokol tetap **penuh `0x14`** karena system_os
`+0xC` dan ufs_provision `+0x34` ikut sampah di bawah
13 B (brutal31 §8 sudah mensyaratkan penuh).
Payload >`0x14`: error kapasitas, status+hang sebelum
copy, default level 2/channel 1 bertahan (WDT reset).
Magic short-read (<4 B): word magic parsial sampah →
hampir pasti mismatch → status+hang pra-copy; log
tetap default.

## 5. Bisakah host memastikan? Syarat persis

Ya, by-construction, dengan empat syarat yang semuanya
di tangan host: (1) env payload **penuh `0x14`** (bukan
short-read §4); (2) `+0` log_level **>4** unsigned
(mis. 5 — mematikan gerbang N=1/2/4 sekaligus; nilai
huge/negatif juga >4 unsigned tapi tidak perlu);
(3) `+4` log_channel **=0** persis (mematikan sink
termasuk assert tak bergerbang, dan menghilangkan
framed type-2 + IRQ-mask bit1); (4) env lolos magic +
cek versi DA `0x237F2C` — gagal di sini = hang
pra-copy dengan default hidup, diselamatkan WDT.
Sesudah copy, tidak ada penulis lain sampai
platform_init (§1–3), jadi nilai itu yang dibaca
env-trailing/hw/main/platform. Dua-duanya sekaligus
lebih kuat dari salah satu: level>4 saja menyisakan
assert→sink; channel=0 saja menyisakan vsnprintf
printf gated yang jalan tapi sink-nya diam (aman dari
poll, tetap kerja CPU terbatas buffer `0x200`).

Batas jaminan, eksplisit: (a) **tidak ada readback** —
status 0 env dikirim `0x2034BC–C6` SEBELUM copy
`0x2034C8` dst, return send diabaikan, copy jalan apa
pun hasil send; status 0 membuktikan magic+versi+
recv lolos, bukan nilai field. Keheningan log sesudah
env konsisten dengan log mati tapi juga dengan hang;
bukti positif pertama tetap notify SYNC pasca-registry.
(b) Framing tanpa checksum (brutal31 §3): byte yang
berubah di kawat = nilai yang disalin; jaminan berlaku
atas byte yang diterima DA1, integritasnya milik USB.
(c) Pra-env tidak bisa dimatikan host: default
level 2/channel 1 aktif sejak runtime-init, sink UART2
bisa poll di `0x209DD4`/sync/env-gagal — di bawah WDT
hidup, jadi kelas reset-sesi-ulang, bukan hang
permanen brutal45. (d) Jaminan berhenti di
dispatcher: handler `0x2024F0` menulis `+8`=1
(`0x202546`), setter lain menulis field runtime lain;
log bisa hidup lagi hanya lewat perintah host sendiri
sesudah platform_init, di luar cakupan ini.

## 6. Pengecualian eksplisit (99%)

- Nol uji perangkat; keadaan UART2/DMA/WDT unit brick
  anonim tidak dibaca offline. Yang fakta: offset,
  urutan copy, bit yang dites, ada/tidaknya penulis.
- Scan penulis = literal-base `0x2713C0` seluruh DA1
  (23 pool) + klasifikasi ref; penimpaan lewat pointer
  hasil hitungan/DMA/struct-escape tidak ditutup formal
  (pengecualian sama brutal20/40/45). Di jalur
  pra-platform tidak ditemukan base runtime diteruskan
  sebagai argumen ke fungsi tak dikenal; copy-out
  `0x202478` pasca-dispatcher.
- Isi sampah stack short-read tidak diprediksi; yang
  dibuktikan hanya buffer tak dinolkan + copy word
  penuh tanpa cek payload_len.
- Build DA1 unit bisa beda dari acuan `fd05df0a…`;
  offset/nilai milik build ini. Nilai boot-arg `+8`=3
  dari brutal41, bukan bacaan run ini.

**Vonis akhir brutal47: field log runtime bersih dari
penimpa tersembunyi — crt0 menolkan, runtime-init
default level 2/channel 1, env satu-satunya penulis
host (verbatim, tanpa clamp), hw_init hanya
`+0x28/+0x2C`, main/platform tidak menyentuh `+4/+8`,
penulis `+8` lain hanya handler pasca-dispatcher.
Host yang mengirim env payload penuh `0x14` dengan
log_level>4 dan log_channel=0 memastikan — secara
konstruksi kode, tanpa readback — sink poll brutal45
mati sejak env trailing sampai platform_init selesai;
short-read <8 B membatalkan jaminan itu lewat sampah
stack, dan fase pra-env tetap log hidup default di
bawah perlindungan WDT. Syarat sesi brutal31/45
(log mati) terkonfirmasi bisa dipenuhi host dan tidak
digeser audit ini.**
