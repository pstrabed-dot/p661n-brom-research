# Brutal32 — Parse avtab SELinux acuan: shell uid2000 vs node block partisi

30 Des 2026. Offline statis bahan lokal. **Tidak PoC, tidak eksekusi binary
perangkat, tidak flash, tidak sentuh HP, tidak kirim pesan.** Unit brick anonim.
Penentu yang ditinggalkan brutal30 §4/§8.3: avtab belum diparse, klaim
"shell tidak punya allow write block" masih inferensi pola AOSP. Sesi ini
memparse avtab binernya langsung.

## 0. Vonis ringkas

1. **Terbukti dari avtab: shell (uid 2000, `u:r:shell:s0`) TIDAK bisa
   open/read/write/ioctl/append/map node block partisi mana pun** di policy
   acuan, sesudah ekspansi atribut penuh. Satu-satunya allow shell ke
   target block: `shell -> dev_type:blk_file { getattr }` dan
   `shell -> dev_type:chr_file { getattr }`. `dev_type` adalah atribut
   yang memuat semua tipe `*_block_device` per-partisi, jadi getattr itu
   berlaku ke semua node, dan tidak ada izin lain yang menyertainya.
2. **adbd (`u:r:adbd:s0`, uid 2000 di cabang drop) lebih sempit lagi:
   nol allow `blk_file` sama sekali.** Service sync/dev/socket_spec yang
   jalan sebagai adbd (brutal30 §3.3) tidak punya jalur block.
3. **Tidak ada jalan memutar di dalam policy**: shell capability kosong;
   tidak ada transisi/dyntransition/setcurrent shell→su/root/recovery/
   fastbootd; di seluruh avtab tidak ada satu pun type-transition ke
   `su`, `recovery`, `fastbootd`, atau `kernel`; shell/adbd tidak punya
   `security:setenforce/load_policy/setbool`; permissive_map kosong
   (tidak ada domain permissive); bools 0 dan conditional avtab 0 entri,
   jadi tidak ada aturan kondisional yang bisa menyala.
4. **Pembanding membuktikan parser tidak buta**: domain `recovery`
   punya `recovery -> dev_type:blk_file { ioctl read write getattr lock
   append map open watch watch_reads }` — tulis semua node dev_type.
   `fastbootd` punya subset per-partisi. Yang berhak memang tercatat;
   shell/adbd tidak ada di daftar itu untuk partisi sensitif mana pun.
5. Bahkan domain `su` sendiri tidak punya allow blk_file di avtab ini
   (atributnya hanya `domain`+`su`, flags 0, tidak permissive) — cabang
   root adbd pun, kalaupun tercapai, bukan otomatis tulis partisi lewat
   SELinux; ia hanya menang di DAC uid 0, dan tetap kalah di gerbang
   brutal30 (root: ditolak non-debuggable).

Keyakinan: **tinggi** untuk isi avtab acuan (dua parser independen cocok
55.521/55.521 entri, §1). Peluang unbrick **tidak berubah** (U≈0,67%):
ini menutup satu-satunya inferensi yang tersisa di rantai brutal30,
bukan membuka jalur.

## 1. Bahan, rantai ekstrak, metode parse

| Bahan | Ukuran | sha256 |
|---|---:|---|
| `vendor_boot_141_inys.img` (V571) | 67.108.864 | `ba0cd46f04269a4a5dd64933e99fad662059efd3938d8f9015b4cd0dacbd2188` |
| vendor ramdisk fragment 0 (LZ4 legacy, offset 4096, type 1) | 24.367.067 | `8e572b097d6d38d12dca8c6df7e821236c05f529b0a8a93da7cbfd14bfa55a44` |
| ramdisk cpio hasil dekompresi | 61.816.576 | `8eb0765e483c44bc3854ecfc5bc39577b45cdf316ac486b76859e2d99eadb55c` |
| `sepolicy` (root ramdisk, offset cpio 34.967.968) | 1.254.768 | `da6fee85fa749c0243442034a74b30e1368f4cf42e1fa7fcb695b162136d95f9` |
| `plat_file_contexts` | 46.921 | `ee84bdf364f70905145716e9866693585fa9b6e8c693ca0073e830777741b459` |
| `vendor_file_contexts` | 111.242 | `a74bc56f52241a63fc7601a98325966649fe945d80c42860cf570bdb2bd3d790` |
| `system_ext_file_contexts` | 4.309 | `2ff9f0ec4a7676bfb628385d8d571812522394a62566e2e33fd1ab950e4e9fc7` |

Hash vendor_boot dan sepolicy sama persis dengan brutal28/30; hash cpio
sama dengan brutal28. Di ramdisk recovery tidak ada file bernama
`precompiled_sepolicy` — policy biner tunggalnya adalah `/sepolicy`
di root ramdisk, yang dimuat init recovery. Tidak ada
`plat_sepolicy_vers.txt` atau `*_sepolicy.cil` di ramdisk.

Metode, dua jalur independen:

- **libsepol sistem** (header `/usr/include/sepol/policydb/`, static
  `libsepol.a`): program C sendiri memanggil `policydb_read` atas buffer
  sepolicy. Hasil `rc=0`, field sisa panjang buffer habis tepat 0 —
  seluruh 1.254.768 byte terkonsumsi sebagai satu policydb sah.
- **Parser avtab Python sendiri**: header avtab `nel=55521` di offset
  file `0x3b70e`, entri mulai `0x3b712`; entri biasa 12 byte
  (src/tgt/class/spec u16 LE + data u32), entri xperm 42 byte
  (key 8 + xspec/driver 2 + perms 8×u32). Parse 55.521 entri berakhir
  di `0xe3928`. Himpunan entri hasil parser sendiri **identik
  55.521/55.521** dengan dump libsepol (selisih dua arah 0).

Ekspansi atribut memakai `type_attr_map` dari policydb (atribut yang
memuat suatu tipe, termasuk dirinya) untuk sisi source maupun target —
semantik cek kernel: allow berlaku bila src avtab ∈ atribut(domain)
dan tgt avtab ∈ atribut(tipe target). Query tanpa ekspansi akan
melewatkan allow lewat atribut seperti `domain`/`dev_type`; semua
hasil di bawah sudah diekspansi.

## 2. Profil policy

- Policy version **30** (XPERMS_IOCTL), MLS aktif, `handle_unknown=0`
  (deny unknown), policycaps bit {0,1,2,5}, **permissive_map kosong**.
- Symtab: commons 5, classes 102, roles 2 (`object_r`, `r`), types
  nprim 3.978 / nel 3.980 (481 di antaranya atribut), users 1 (`u`),
  **bools 0**, levels 1, cats 1.024.
- Avtab: **55.521 entri** — allowed 52.713, type-transition 1.175,
  auditdeny 872, xperms-allowed 744, auditallow 14,
  xperms-dontaudit 3. Conditional avtab **0 entri**.
- **Neverallow tidak ada di biner ini**: tidak ada entri spec `0x80`
  (AVTAB_NEVERALLOW) maupun `0x800` (xperms-neverallow). Itu normal —
  neverallow adalah asersi waktu kompilasi CIL, tidak disimpan di
  kernel policy. Jadi "neverallow relevan" tidak terbaca dari bahan
  ini; yang terbaca adalah hasil akhirnya: allow yang dicari memang
  tidak ada. Auditdeny (spec `0x4`) bukan grant — itu daftar izin yang
  penolakannya tidak diaudit; mis. `shell -> vendor_shell:process`
  auditdeny memuat dyntransition/setcurrent, artinya penolakan izin
  itu senyap, bukan diizinkan.
- Constraint kelas `blk_file`/`chr_file`/`file`/`process` terbaca dan
  isinya constraint MLS baku (mlstrustedsubject/mlstrustedobject +
  dominasi level). Shell dan adbd keduanya anggota
  `mlstrustedsubject`, jadi MLS bukan gerbang tambahan untuk mereka;
  gerbangnya murni ketiadaan allow. Constraint tidak pernah memberi
  izin, hanya membatasi allow yang ada.

Plat vs vendor: biner `/sepolicy` adalah policy **tergabung**
(plat+system_ext+vendor) hasil precompile; dari biner saja satu allow
tidak bisa diatribusikan ke file .te plat atau vendor secara pasti.
Yang terpisah di ramdisk hanya file_contexts: plat 708 baris (7 baris
`/dev/block`, generik `block_device`/`dm_device`/`loop_device` dll),
system_ext 65 baris (2 baris mtd), vendor 1.341 baris (126 baris
`/dev/block`, semua label per-partisi MTK/Transsion). Mapping version
tidak terbaca dari ramdisk; SDK 31 pada fingerprint acuan mengarah ke
mapping 31.0 sebagai inferensi, bukan fakta bahan, dan tidak relevan
di recovery karena policy sudah tergabung.

## 3. Tipe, kelas, izin persis

Definisi tipe di file (offset entri symtab types; format
len/value/properties/bounds/nama, properties 1=primary type,
3=primary attribute):

| Tipe | Value | Offset definisi | Atribut yang memuatnya |
|---|---:|---:|---|
| `shell` | 3359 | `0x32193` | appdomain, coredomain, domain, hal_display_iris(_client), hal_feature_irisfeature(_client), mlstrustedsubject, netdomain |
| `adbd` | 628 | `0x1b1c7` | coredomain, domain, mlstrustedsubject, netdomain |
| `su` | 2588 | `0x2b8cb` | domain |
| `recovery` | 852 | `0x1cf25` | coredomain, domain, update_engine_common |
| `fastbootd` | 629 | — | coredomain, domain |
| `dev_type` (atribut, 435 anggota) | 889 | `0x1d445` | — |
| `domain` (atribut, 442 anggota) | 3965 | `0x3735b` | — |
| `block_device` | 3530 | — | bdev_type, dev_type |
| `userdata_block_device` | 3092 | `0x2fd5f` | bdev_type, dev_type |
| `frp_block_device` | 3580 | `0x33f78` | bdev_type, dev_type |
| `misc_block_device` | 3349 | `0x3200b` | bdev_type, dev_type |
| `seccfg_block_device` | 1940 | `0x262f3` | dev_type |
| `boot_block_device` | 3299 | `0x31992` | bdev_type, dev_type |
| `lk_block_device` | 3536 | `0x33979` | dev_type |
| `mcupmfw_block_device` | 3798 | — | dev_type |
| `super_block_device` | 1142 | — | bdev_type, dev_type, super_block_device_type |
| `vbmeta_block_device` | 3147 | — | dev_type |
| `metadata_block_device` | 3407 | — | bdev_type, dev_type |
| `preloader_block_device` | 2734 | — | dev_type |
| `nvram_device` (proinfo/nvram) | 161 | — | dev_type |
| `nvdata_device` | 2477 | — | dev_type |

72 tipe target `/dev/block` dari gabungan file_contexts, semuanya ada
di policy (nol yang hilang); total target block yang diquery 79 tipe
(termasuk semua `*_block_device` di policy). Label per-partisi persis
seperti brutal30: frp→`frp_block_device`, misc→`misc_block_device`,
seccfg→`seccfg_block_device`, proinfo→`nvram_device`, dst di
vendor_file_contexts; `/dev/block(/.*)?` generik→`block_device` di
plat_file_contexts.

Kelas: `blk_file` value 12, common `file` (25 izin, nol izin khusus
kelas); `chr_file` value 11, common `file` + execute_no_trans/
entrypoint. Bit izin common file: ioctl 1, read 2, write 3, create 4,
getattr 5, setattr 6, lock 7, relabelfrom 8, relabelto 9, append 10,
map 11, unlink 12, link 13, rename 14, execute 15, quotaon 16,
mounton 17, audit_access 18, open 19, execmod 20, watch 21, dst.
Mask izin = bit (value−1); getattr = `0x10`.

## 4. Hasil query shell/adbd → block

Sesudah ekspansi atribut source (shell: 9 atribut + dirinya; adbd:
4 atribut + dirinya) dan target (tipe partisi + `dev_type`/
`bdev_type`/`super_block_device_type`):

| Query | Hasil |
|---|---|
| shell → 79 target block, `blk_file`/`chr_file`, allowed | **1 entri**: `shell -> dev_type:blk_file {getattr}` offset avtab `0x7a5fe`; plus `shell -> dev_type:chr_file {getattr}` offset `0x3ef82` |
| shell → target block, semua kelas | tambahan hanya: `domain -> dev_type:lnk_file {ioctl read getattr lock map open watch watch_reads}` (readlink by-name), `shell -> dev_type:dir {ioctl read getattr lock open watch watch_reads search}`, xperm §5 |
| adbd → 79 target block, `blk_file`/`chr_file`, allowed | **0 entri blk_file**; chr_file hanya lewat `domain` ke device char umum, bukan partisi |
| adbd → target block, semua kelas | hanya lnk_file/dir generik `domain` yang sama |
| shell/adbd relabelto/relabelfrom/mounton/create/write/open ke tipe block | **tidak ada** |
| shell capability/capability2 | **kosong** (nol entri) |
| adbd capability | 1 entri offset `0xb8386`: `adbd -> adbd:capability {setgid setuid setpcap sys_nice}` mask `0x8001c0`; tidak ada dac_override/dac_read_search/sys_rawio/sys_admin |
| su → block | sama seperti adbd: nol allow blk_file |
| recovery → block (pembanding) | `recovery -> dev_type:blk_file {ioctl read write getattr lock append map open watch watch_reads}` mask `0x1140657` offset `0xc7aac`, + bootdevice/system/boot/super/misc via update_engine_common |
| fastbootd → block (pembanding) | 9 entri per-partisi: para, super, misc, userdata (write tanpa read), metadata, cache, bootdevice, boot, system |

Traversal direktori memang terbuka untuk shell (`device:dir search`
lewat domain, `dev_type:dir search`), jadi shell bisa melihat daftar
`/dev/block/by-name` dan readlink-nya, lalu mentok di open node:
tidak ada `open`, tidak ada `read`/`write`, tidak ada `ioctl` pada
`blk_file`. DAC menutup lapis kedua: `ueventd.rc` ramdisk tidak punya
aturan `/dev/block`, jadi node jatuh ke default ueventd (root:root
0600 — default AOSP, inferensi), uid 2000 tanpa capability
dac_override tidak lolos DAC kalaupun SELinux mengizinkan.

Siapa yang boleh tulis partisi sensitif (blk_file write/open/ioctl/
append, source diekspansi dari atribut), ringkas: userdata 14 entri
(recovery, fastbootd, vold, init, fsck, e2fs, resize, factory, dll),
frp 3 (system_server, recovery, init-read), misc 10 (recovery,
fastbootd, hal_bootctl_default, update_engine_common, vendor_misc_writer,
dll), seccfg 2 (recovery tulis, init read), boot 5, lk 3, mcupmfw 3,
super 6, vbmeta 3, preloader 4, metadata 7, persist 5, expdb 9,
para 17, misc2 6, nvram_device 20, nvdata_device 11. **Shell dan adbd
tidak muncul di satu pun daftar itu.** Init umumnya hanya
ioctl/read/open (labeling), recovery yang memegang tulis lewat
`dev_type`.

## 5. Xperm ioctl domain — bukan grant

Dua entri xperms-allowed menyentuh shell/adbd lewat atribut `domain`:
`domain -> dev_type:blk_file` xspec=1 (ioctlfunction) driver 18
offset `0x40c38`, perms[3]=`0x00040100`; dan driver 84 offset
`0x40c62`, perms[2]=`0x00030000`. Driver 0x12 dengan fungsi 104/114
adalah BLKSSZGET/BLKGETSIZE64 — allowxperm baku AOSP agar domain
boleh menanyakan ukuran block device. **Allowxperm bukan izin ioctl**:
kernel mensyaratkan allow `blk_file:ioctl` biasa dulu, xperm hanya
menyempitkan nomor ioctl yang boleh dipakai. Shell/adbd tidak punya
allow ioctl blk_file, jadi kedua entri ini mati untuk mereka.
Driver 84 (0x54) fungsi 80/81 adalah xperm generik kelas file/dir/
lnk/sock/fifo yang sama untuk semua domain, bukan jalur block.

## 6. Transisi, setcon, capability, security class

- **adbd→shell**: satu-satunya dyntransition adbd, entri
  `adbd -> shell:process {transition signal noatsecure siginh
  rlimitinh dyntransition}` mask `0xd80042` offset `0x651e4`, plus
  type-transition `adbd -> shell_exec:process => shell`. Ini persis
  mekanisme setcon brutal30 §3.2. Tidak ada adbd→su/recovery/
  fastbootd dalam bentuk apa pun.
- **Shell transitions** (8 process + 1 file): vendor_shell, perfetto,
  runas, incident, stats, simpleperf_app_runner, irisdbgc,
  crash_dump, dan file tmpfs→appdomain_tmpfs. Kedelapan domain tujuan
  diquery satu-satu: **semuanya nol allow blk/chr ke target block**;
  capability hanya runas {setgid,setuid}. Binary exec kedelapannya
  (run-as, perfetto, incident, stats, simpleperf, irisdbgc,
  crash_dump, vendor_shell) **tidak ada di ramdisk recovery** —
  transisi itu permukaan Android normal, bukan recovery. Toybox
  `dd`/`blockdev`/`setenforce` ada di ramdisk tetapi jalan sebagai
  shell uid 2000 domain shell, mentok di §4.
- **Seluruh avtab**: nol type-transition ke `su`, `recovery`,
  `fastbootd`, `kernel`. Transisi ke shell hanya dari adbd; ke adbd
  hanya dari init; ke update_engine/vold/factory/meta_tst hanya dari
  init. Domain recovery/fastbootd/adbd/ueventd/charger di recovery
  masuk lewat seclabel init.rc, bukan transisi yang bisa dipicu shell.
- **Dyntransition** di seluruh policy hanya 44 entri: runas→domain
  aplikasi + shell, zygote/app_zygote/webview_zygote, simpleperf,
  system_server_startup, dan adbd→shell. **Setcurrent** hanya 6 entri
  self (runas, zygote, app_zygote, webview_zygote,
  simpleperf_app_runner, system_server_startup). Shell/adbd tidak
  punya keduanya ke mana pun.
- **Security class**: shell hanya `kernel:security {compute_av
  check_context}`; adbd hanya `{read_policy}`. Tidak ada
  setenforce/load_policy/setbool/setsecparam untuk keduanya.
  `setenforce` toybox akan ditolak SELinux enforcing.
- **Property/binder**: shell boleh set beberapa prop (ctl_dumpstate,
  ctl_bugreport, ctl_gsid, ctl_snapuserd, powerctl, dll) dan find
  banyak service_manager, tetapi init recovery hanya menjalankan
  ueventd, charger, recovery, adbd, fastbootd — tidak ada
  servicemanager/system_server/gsid/snapuserd/dumpstate di ramdisk,
  jadi permukaan itu tidak punya lawan bicara di recovery. Adbd prop
  set terbatas adbd/powerctl/mdnsd/ffs/shell.
- Role/user: satu user `u`, role `r` memuat tipe-tipe domain;
  role_trans/role_allow kosong di dump. Tidak ada jalur RBAC memutar.

## 7. Dampak ke rantai brutal30

Gerbang SELinux di brutal30 §4 yang tadinya "inferensi pola AOSP +
label, avtab tidak diparse" sekarang **fakta parse**: andaikan cabang
orange dan kunci dikenal lolos sekalipun, shell uid 2000 berhenti di
getattr node block; adbd berhenti sebelum itu; tidak ada transisi
policy ke domain yang berhak tulis (recovery/fastbootd/update_engine)
dan tidak ada capability/security-class untuk memutar. Rantai tetap
mati berlapis persis seperti brutal30: gadget hijau → auth → uid/
SELinux. Laporan ini tidak menaikkan peluang unbrick dan tidak membuka
vonis tertutup mana pun.

## 8. Pengecualian eksplisit (99%)

1. Kesamaan build/state unit brick dengan acuan V571 tidak diketahui
   (verifiedbootstate, build, isi userdata) — sama seperti brutal30.
   Vonis berlaku untuk policy acuan ini.
2. Label runtime node diasumsikan mengikuti file_contexts acuan
   (ueventd restorecon). Bila node di unit nyata berlabel lain
   (mis. `block_device` generik atau `device`), hasilnya sama:
   shell→block_device/dev_type tetap hanya getattr, adbd nol.
   Node tanpa label sama sekali jatuh ke `unlabeled`, yang juga tidak
   punya allow shell/adbd blk_file di avtab ini (query semua blk_file
   shell hanya 1 entri getattr dev_type; adbd 0).
3. Enforcing diasumsikan dari brutal18 (init memaksa enforcing);
   avtab sendiri tidak membuktikan mode runtime. Permissive_map
   kosong membuktikan tidak ada domain permissive di policy, bukan
   mode global perangkat.
4. Atribusi plat-vs-vendor per allow adalah inferensi nama tipe/
   file_contexts, bukan fakta biner tergabung. Mapping version
   tidak terbaca dari ramdisk.
5. Neverallow sumber (.te/CIL) tidak ada di bahan; ketiadaannya di
   biner adalah sifat format, bukan bukti tidak pernah ada asersi.
6. DAC default node block (0600 root) adalah inferensi default
   ueventd AOSP dari ketiadaan aturan di ueventd.rc acuan, bukan
   observasi perangkat.
7. Semantik xperm (butuh allow ioctl dulu) dan ekspansi atribut
   adalah semantik kernel SELinux baku yang dipakai untuk menafsir
   entri; entri mentahnya sendiri fakta parse dua parser.
