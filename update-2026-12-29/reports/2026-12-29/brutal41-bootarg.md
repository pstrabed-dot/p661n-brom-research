# Brutal41 — Boot-arg preloader→DA1 persis: bit1=1, dram_size 4 GiB sejak platform_init (P661N MT6833)

Offline read-only, 30 Des 2026. HP tidak disentuh, tanpa
PoC/payload/flash/kirim/beli/login, unit brick anonim.
Bahan dihitung ulang run ini: preloader acuan slot B
4.194.304 B sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`,
slot A sha256 `0a8b7957…e40b73`; VA preloader = file +
`0x1FFF10`. DA `MT6833_2.bin` 771.152 B sha256
`fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`,
DA1 file `0x39DC`, VA `0x200000`, len `0x51A18`. Acuan:
brutal40 (init/dram stub), brutal31 (transport/env/hw),
brutal27 (dispatcher), brutal21/11 (D5). Semua offset VA,
disassembly Capstone sendiri run ini.

**VONIS: koreksi brutal40 §5 terkonfirmasi penuh dari
binary preloader acuan, bukan ledger — boot-arg D5 adalah
immediate tetap `{0x58885168, 1, 3}`, jadi `+8`=3,
bit0+bit1 set deterministik, tidak dipengaruhi host,
env, maupun hw_init. Akibatnya di jalur preloader:
timer-ops awal, PMIC init, dan EMI release dilewati,
dan `platform_init` sendiri mengisi `dram_size`
= 4 GiB + flag dram `+0x18`=1 sebelum dispatcher —
tanpa `init_dram`.** Klaim lama "dram_size=0 sejak
dispatcher / satu-satunya penulis init_dram"
(brutal27 §4, brutal31 §8.6) **gugur untuk jalur
preloader**; yang benar hanya untuk entry bit1=0.
Sisa ketidakpastian tinggal beda build preloader unit
vs acuan dan keberhasilan D7→D5 itu sendiri (g),
bukan nilai arg-nya.

## 1. Nilai arg persis di preloader acuan (fakta)

Handler D5 `0x208CE8` (identik slot A/B: literal dan
`stm` di offset sama, scan run ini):

1. Addr host di-recv+echo lalu diabaikan
   (`0x208CE8–CF8`); status awal `0x7024`, diganti 0
   hanya bila flag DA-verified byte `==1`
   (`0x208CFC–D12`, GOT `0x2698A4`→`0x272158`,
   koreksi brutal21 atas brutal11 `0x271958`).
   Gagal → status `0x7024` + assert baris `0x274`
   (`0x208D18–32`), terminal. Sukses → status 0
   dikirim **sebelum** jump (`0x208D0C–16`).
2. Arg dibangun dari immediate/literal tetap, nol
   input host: `r0` = literal pool `0x208DF0` =
   `0x58885168` (`0x208D36`), `r1=1` (`0x208D38`),
   `fp` = literal pool `0x208E50` = `0x401FFFF4`
   (`0x208D3A`), `r3` = literal pool `0x208DEC` =
   `0x40200000` disimpan `[sp+0x18]` (`0x208D3E–40`,
   alamat jump), lalu `r3=3` (`0x208D42`) dan
   `stm fp,{r0,r1,r3}` (`0x208D44`). Hasil persis:
   `[0x401FFFF4]=0x58885168`, `[+4]=1`, `[+8]=3`.
   Literal `0x58885168` dan `0x401FFFF4` masing-masing
   tepat satu site di seluruh image preloader
   (scan run ini) — tidak ada penulis arg alternatif.
3. Cache ops `0x20117C/190/188/1A8` (blx ARM),
   `0x24592C(4)` pet WDT (`0x208D58–5A`), lalu
   `0x22AE30(r0=0x40200000, r1=0x401FFFF4, r2=0xC)`
   (`0x208D5E–64`). Helper log lalu tail
   `0x24EF10` (`bx pc` → ARM `b 0x201170`):
   `r4=r1` (argptr), `r5=r2` (=12), `pc=r0`
   (`0x201170–178`). Jadi DA1 entry menerima
   `r4=0x401FFFF4`, `r5=12` — bukan lewat memori
   yang bisa ditimpa host sesudahnya.

## 2. Penyalinan di DA1: crt0 → main → `0x271310`

1. crt0 ARM `0x200000`: `fp=r4, ip=r5` disimpan
   (`0x200018–1C`) sebelum relokasi image dari
   `0x40200000` ke VA `0x200000` (`0x200020–5C`),
   dipulihkan `r4=fp, r5=ip` (`0x200050–54`);
   pass kedua BSS `0x270000–0x2773D0` dinolkan,
   `push {fp,ip}; pop {r0,r1}` (`0x2000B8–BC`) →
   `main(r0=0x401FFFF4, r1=12)` di `0x2000C0`.
   Relokasi tidak menyentuh arg di `0x401FFFF4`
   (12 B tepat sebelum image DA1).
2. Main `0x201700`: `r1=r0`; cek alignment
   `lsls r4,r1,#30; bne` (`0x201712–14`) — argptr
   `0x401FFFF4` aligned, lolos. `[r1]` dibanding
   magic literal pool `0x2018C4`=`0x58885168`
   (`0x201716–1C`); cocok → `memcpy(0x271310, argptr,
   12)` via `0x200440` (`0x20170C` dst pool
   `0x2018C0`=`0x271310`, `0x20171E–20`). Tidak
   cocok/tak aligned → `memset(0x271310,0,12)` via
   `0x200550` (`0x201726–2A`). Di jalur D5 acuan
   cabang memcpy yang jalan: struct DA1
   `0x271310` = `{0x58885168, 1, 3}` persis.
3. Literal `0x271310` tepat 4 site di DA1 (scan run
   ini): pool main `0x2018C0`, boot_to `0x2024E8`,
   get_connection_agent `0x202CD8`, platform_init
   `0x209FF0`. Selain memcpy/memset main, ketiganya
   pembaca `+8`; tidak ada penulis langsung lain.
   (Alias register/indirect tidak tertutup formal —
   pengecualian §6, sama seperti brutal20/40.)

## 3. Konsumen `+8`=3: semua cabang jalur preloader

| Site | Tes | `+8`=3 → |
|---|---|---|
| main `0x201734–3E` | bit0 `lsl #31; bmi` lewati | ops timer awal `0x238F28[0]` dilewati |
| main `0x201822–2A` | `cbnz` lewati | PMIC init `0x238EE8[0]` dilewati (hang-gate brutal40 §1.2 tidak ada di jalur ini) |
| main `0x201846–50` | bit1 `lsl #30; bmi` lewati | EMI release `0x238F70[+4]` dilewati; DRAM sudah init preloader |
| platform_init `0x209F32–38` | bit1 `lsl #30; bpl` lewati | bit1 set → dram stub §4 jalan |
| boot_to `0x202466–6E` | `ubfx bit1` → boot-arg DA2 `+4` | DA2 menerima flag 1 |
| get_connection_agent `0x202C9C–A6` | `tst #2`, `moveq` bila 0 | bit1 set → string agent jalur preloader dipilih |

Urutan main persis (run ini): boot-arg copy →
heap `0x209788` → runtime default `0x2037DC` →
channel init → `0x209DD4` (dram base) → sync
`0x203758` → env `0x203438` → hw_init `0x203560` →
timer ops+kalibrasi → PMIC (lewat) → EMI release
(lewat) → platform_init `0x209E44` → registry →
notify SYNC → dispatcher. Pembacaan `+8` di
platform_init terjadi **sesudah** env/hw_init,
jadi §5 (env/hw tidak bisa menimpa) adalah syarat
yang membuat nilai 3 tetap berlaku di titik itu.

## 4. dram_size: stub 4 GiB, bukan 0 (koreksi brutal27/31)

1. Default struct DRAM `0x271140` di runtime init
   `0x2037DC`: `[+0]=2`, `[+8]=0x200000`,
   `[+0x10]=0x70000`, `[+0x18]=0` (`0x20380C–1E`,
   pool `0x203840`=`0x271140`); `+0x20` base dan
   `+0x28` size BSS 0. `0x209DD4` pra-sync menulis
   `strd {0x40000000,0}` ke `+0x20` (`0x209E1E–26`,
   pool `0x209E40`=`0x271140`) — base u64 saja,
   size `+0x28` tetap 0 saat itu.
2. platform_init sesudah storage: bit1 set →
   `[0x271140+0x18]=1` (`0x209F48–4C`), lalu EMI
   ops `0x238F70[+8]=0x233E64` dipanggil
   `(base=[+0x20], &size=+0x28)` (`0x209F4E–58`,
   pool `0x209FF8`=`0x271140`, `0x209FFC`=
   `0x238F70`). Isi ops `0x233E64→0x233E48` stub
   murni: return `{r0=0, r1=1}`, `strd` ke dest
   (`0x233E58–6C`) → **size u64 `+0x28` =
   `0x1_00000000` = 4 GiB**, berapa pun RAM fisik,
   tanpa akses HW. Ini penulis dram_size kedua
   selain cmd_init_dram sukses (stub yang sama).
3. Akibat yang mengikat sesi:
   - `get_ram_info 0x4000C` (`0x202AD8`, kirim
     struct `0x30` B dari pool `0x202B48`=
     `0x271140`) di jalur preloader membaca
     flag `+0x18`=1, base `0x40000000`, size 4 GiB
     **sebelum init_dram apa pun**. Brutal31 §8.6
     ("dram_size terbaca 0 sebelum init_dram")
     terbalik: terbaca 0 justru berarti bit1 mati /
     entry bukan D5 acuan. Ini pembeda diagnostik
     donor yang sah dan tidak melatch.
   - ram_test validasi `S+Z ≤ D` dengan D=4 GiB
     (brutal27 §5): `0/0` tetap lolos; range kecil
     nonzero **tidak** ditolak `0xC004000B` dan
     pattern-nya destruktif nyata — jangan dipakai
     sebagai probe.
   - cmd_init_dram tetap bukan syarat dan tetap
     risiko latch; sekarang juga tidak menambah
     apa pun (size hasil stub sama persis 4 GiB).
   - Boot-arg DA2 menyalin struct dram `0x18` B
     dari `0x271158` (`0x202470–7A`) termasuk
     flag/base/size ini.

## 5. Env/hw_init tidak bisa mengubah arg maupun dram stub

Urutan §3 membuat ini pertanyaan nyata; jawabannya
tidak, untuk penulis langsung (disassembly run ini):

- **Env `0x203438`**: satu-satunya dest global
  runtime `0x2713C0` (pool `0x203548`): `+4`
  log_level (`0x2034CC`), `+8` log_channel
  (`0x2034D0`), `+0xC` system_os (`0x2034D4`),
  `+0x34` ufs_provision byte `&3` (`0x2034D6–DE`).
  Payload stack `0x14` B; tidak ada literal
  `0x271310`/`0x271140` di fungsi/pool-nya.
- **Hw_init `0x203560`**: dest tetap per tipe —
  charger ptr → `[0x271170]` (`0x2035FA–FC`, pool
  `0x203728`); project memcpy `0x18` → `0x271008`
  (`0x203658–62`, pool `0x203720`) + runtime `+0x28`;
  dram u64 payload `+0x18` → `[0x271078]`
  (`0x203690–98`, pool `0x203754`) — ini global
  bug-fix terpisah, **bukan** struct DRAM
  `0x271140` dan bukan dram_size `+0x28`;
  skip_erase → runtime `+0x2C` (`0x2036C2–C8`).
  Tidak ada literal `0x271310`/`0x271140` di
  fungsi/pool-nya; dest tidak pernah berasal dari
  payload, jadi short-read/len kecil (brutal31 §5)
  hanya mengotori field yang memang sah diisi host
  atau membaca heap tetangga — tidak menulis
  boot-arg/dram struct.
- Maka nilai `+8`=3 yang dibaca platform_init
  sesudah env/hw adalah nilai D5 yang sama, dan
  dram stub §4 tidak bisa dimatikan/dinaikkan
  host lewat env/hw. Satu-satunya jalan host
  mengubah dram_size sesudahnya adalah
  cmd_init_dram (hasil stub sama) — di luar
  pra-registry dan tidak perlu.

## 6. Pengecualian eksplisit (99%)

- Nol uji perangkat run ini. Nilai arg terbukti
  untuk preloader acuan slot A/B; build preloader
  unit brick bisa beda generasi (g brutal11) —
  bila D7→D5 lolos di unit dengan DA pasangan,
  arg-nya mengikuti build unit itu, yang tidak
  dibaca offline di sini.
- Scan literal linear; penulis via alias
  register/pointer tak langsung ke `0x271310+8`
  atau `0x271140+0x28` tidak tertutup formal
  (pengecualian sama brutal20/27/40). Klaim
  "tidak ada penulis lain" = tidak ada penulis
  langsung/literal.
- Arti semantik bit0/bit1 di luar cabang yang
  dibaca (nama flag resmi) tidak diklaim; yang
  terbukti hanya perilaku cabang §3.
- Build DA1 unit bisa beda dari acuan
  `fd05df0a…`; offset/nilai milik build ini.

**Vonis akhir brutal41: pertanyaan brutal40 §7
"nilai boot-arg unit tidak dibaca offline" kini
tertutup untuk acuan — D5 menulis immediate tetap
`{0x58885168,1,3}` di `0x401FFFF4`, trampoline
menyerahkannya sebagai `r4/r5` ke crt0, main
menyalinnya ke `0x271310`, env/hw_init tidak bisa
menimpanya, dan bit1=1 membuat platform_init
mengisi dram_size stub 4 GiB + flag `+0x18`=1
sebelum dispatcher. Koreksi brutal27 §4/brutal31
§8.6 berlaku penuh di jalur preloader: dram_size
bukan 0, init_dram bukan penulis tunggal dan
makin tidak perlu, get_ram_info 4 GiB adalah
keadaan normal jalur D5. Sisa penentu tetap g
(D7 signer unit) dan QMU, bukan boot-arg.**
