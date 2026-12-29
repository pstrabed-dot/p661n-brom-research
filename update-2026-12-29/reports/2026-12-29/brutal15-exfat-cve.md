# Brutal15 — CVE-2025-38206 exFAT double-free vs kernel acuan 5.10.209 P661N

Tanggal bedah: 29 Des 2026. Offline, statis: disassembly Image acuan brutal14 +
sumber primer publik CVE. **Tidak ada PoC, tidak ada eksekusi, tidak ada flash,
tidak ada sentuh HP, tidak ada kirim pesan.** Unit brick anonim.

## 0. Vonis ringkas

1. **Kode rentan terbukti ada di Image acuan, bukan sekadar perbandingan versi.**
   `exfat_free_upcase_table` di Image offset `0x784cf4` melakukan
   `ldr x0,[x0,#0x68]` lalu kvfree, **tanpa** store NULL ke `[sbi,#0x68]`
   sesudahnya — persis pola pra-fix CVE-2025-38206. Backport diam-diam
   **terbantah untuk Image ini** oleh disassembly, bukan dugaan SPL.
2. **Fix primer:** upstream commit `1f3d9724e16d62c7d42c67d6613b8512f2887c22`
   "exfat: fix double free in delayed_free" (Namjae Jeon), satu baris di
   `fs/exfat/nls.c`: `sbi->vol_utbl = NULL;` sesudah `kvfree(sbi->vol_utbl)`.
   Masuk stable 5.10 di **5.10.239** (PATCH 5.10 225/355, review 23 Jun 2025);
   CVE diterbitkan 4 Jul 2025. Acuan 5.10.209 (build 2 Sep 2024, SPL
   `2025-01-05`) jauh di bawahnya. **SPL Android yang memuat fix ini tidak
   ditemukan** di pencarian sesi ini (bulletin Android tidak menyebut
   CVE-2025-38206 dalam hasil yang terjangkau) — tidak dikarang; yang
   menentukan adalah bukti disassembly poin 1.
3. **Reachability mount SD recovery: jalur kode terjangkau, syarat pemicu
   hampir tidak bisa dikendalikan dari kartu.** Mount exFAT SD di recovery
   memang memanggil rantai ini pra-signature (brutal13 §5.1 + brutal14 §3),
   dan isi kartu bisa memaksa free pertama (upcase checksum/count tidak
   cocok). Tetapi double-free hanya terjadi bila sesudah itu
   `exfat_load_default_upcase_table` **gagal** — di build ini kegagalan itu
   praktis hanya alokasi 128 KiB `ENOMEM`, yang tidak dikendalikan isi SD
   dan sangat tidak mungkin di recovery tanpa tekanan memori. Ini sejalan
   penilaian Ubuntu: prioritas Low, "requires ENOMEM … not reliably
   triggerable", mount lokal butuh CAP_SYS_ADMIN (di recovery, mount
   dilakukan proses recovery tepercaya atas pilihan menu, bukan penyerang).
4. **Bahkan bila terpicu, dampak terbukti publik = double-free/DoS kernel.**
   Tidak ada PoC publik yang ditemukan, tidak ada bukti jadi kontrol,
   tulis partisi, atau unbrick. Mitigasi build (CFI/SCS/PAC/BTI, slab
   hardening, KASLR, RWX ketat) menaikkan biaya eksploitasi lebih jauh.
5. **Peluang unbrick gratis tidak berubah** dari brutal12–14. CVE ini
   turun kelas dari "kandidat parser SD terkuat" (brutal14) menjadi
   "bug nyata, pemicu di luar kendali kartu, dampak DoS" — bukan jalur hidup.

## 1. Bahan

Sama dengan brutal14 §1, diverifikasi ulang sesi ini:
boot acuan sha256 `d5aec591…bf2845`, kernel gzip `1b6f5d53…7e92b`,
Image dekompresi 46.848.116 B sha256
`141f88275562c16fa98bdb8567860dc417c4983186db626738fa0059916abe91`.
Semua offset = offset file Image. Config tertanam: `CONFIG_EXFAT_FS=y`,
iocharset `utf8`. String kunci: `fs/exfat/nls.c` `0x2097039`,
`failed to load upcase table` `0x2061a2b`, varian idx/chksum `0x20b614a`,
`failed to recognize exfat type` `0x20fcc56`.

## 2. Fix commit dan backport/SPL (sumber primer)

- Lore (patch AUTOSEL, memuat commit upstream + diff):
  `https://lore.kernel.org/linux-fsdevel/20250601232937.3510379-14-sashal@kernel.org/T/`
  — upstream `1f3d9724e16d62c7d42c67d6613b8512f2887c22`, diff satu baris
  `fs/exfat/nls.c` `@@ -801,4 +801,5 @@`, `+ sbi->vol_utbl = NULL;`.
  Rantai menurut commit: `exfat_create_upcase_table()` error →
  `exfat_free_upcase_table()` membebaskan `->vol_utbl` →
  `exfat_load_default_upcase_table` error → `exfat_kill_sb()` →
  `delayed_free()` → `exfat_free_upcase_table()` lagi = double free.
  (Commit menulis `->vol_util`, maksudnya `vol_utbl`.)
- NVD `https://nvd.nist.gov/vuln/detail/cve-2025-38206`: CWE-415,
  terdampak sejak 5.7, tidak terdampak mulai **5.10.239** / 5.15.186 /
  6.1.187; daftar commit stable termasuk upstream di atas.
- Stable 5.10: lore index 23 Jun 2025 memuat
  `[PATCH 5.10 225/355] exfat: fix double free in delayed_free`
  dalam seri 5.10.239-rc1 — jadi fix masuk 5.10.239, 30 rilis di atas acuan.
- Ubuntu `https://ubuntu.com/security/CVE-2025-38206` (terbit 4 Jul 2025,
  prioritas Low): alasan persis syarat ENOMEM + CAP_SYS_ADMIN di atas.
- SPL: acuan `ro.build.version.security_patch=2025-01-05` dan
  `ro.vendor.build.security_patch=2025-01-05` (prop.default ramdisk acuan).
  Pencarian bulletin Android sesi ini **tidak menemukan** CVE-2025-38206;
  SPL fix Android tidak diklaim. Tidak penting untuk vonis: build kernel
  Sep 2024 + disassembly §3 membuktikan fix belum ada di Image acuan,
  apa pun label SPL-nya. `git.kernel.org` commit page menolak fetch
  (403) sesi ini; isi commit diambil dari lore + NVD, bukan ditebak.

## 3. Fungsi di Image (disassembly, offset persis)

Identifikasi fungsi dari xref string + pola prolog PAC/SCS
(`paciasp; str x30,[x18],#8`) + struktur alokasi; nama fungsi built-in
tidak ada sebagai string (kallsyms terkompresi, tidak diekstrak sesi ini),
jadi pemetaan nama↔offset adalah inferensi kuat dari perilaku, diberi
label apa adanya.

| Fungsi (inferensi) | Offset | Bukti |
|---|---|---|
| `exfat_fill_super` | `0x780844` | `sbi=[sb,#0x3c8]` `0x78086c`; panggil create_upcase `bl 0x7846f4` di `0x780e20`; error → `0x781118` xref `failed to load upcase table` `0x2061a2b` |
| `exfat_create_upcase_table` (+`load_default` inline) | `0x7846f4`–`0x784c20` | satu-satunya caller `0x780e20`; detail di bawah |
| `exfat_free_upcase_table` | `0x784cf4`–`0x784d40` | `ldr x0,[x0,#0x68]` `0x784d04`; cek rentang vmalloc; `bl 0x4aa064` (vfree) / `bl 0x4de5d8` (kfree); `ret` — **tidak ada `str xzr,[x?,#0x68]`** |
| `delayed_free` (RCU) | `0x781dc4` | `sbi=arg-0x908` `0x781de0`; `ldr x0,[x19,#0x68]` `0x781e08` kvfree; `kfree(sbi)` `0x781e38`; thunk CFI `0x183579c` (`b 0x781dc4`) |
| `exfat_kill_sb` | `0x781838` | `sbi=[sb,#0x3c8]`; `call_rcu(sbi+0x908, thunk 0x1835798)` `0x7818b4–0x7818bc`; **tanpa NULL-check sbi** |

`vol_utbl` = field `sbi+0x68`, konsisten di semua situs:
alokasi disk `str x0,[x26,#0x68]` `0x784934`, alokasi default
`str x0,[x19,#0x68]` `0x784b28`, free `0x784c84`/`0x784bb0`/`0x7811ec`/
`0x781e08`/`0x784d04`. Scan seluruh wilayah exfat Image untuk
`str xzr,[xN,#0x68]`: hanya `0x7811c8` dengan basis `sb` (`[x20,#0x68]`,
field super_block lain) — **tidak ada satu pun penulisan NULL ke
`sbi->vol_utbl`**. Itulah bukti pra-fix yang menentukan.

Rantai error di dalam `exfat_create_upcase_table` (`0x7846f4`):

1. Upcase cluster `-1` (`cmn w20,#1` `0x784744`) → langsung load_default
   `0x784af8`. Di jalur ini `vol_utbl` belum dialokasi; kegagalan
   load_default di sini **tidak** meninggalkan dangling pointer.
2. Selain itu: alokasi 128 KiB (`mov w0,#0x20000; mov w1,#0xdc0;
   bl 0x44cc14` kvzalloc) `0x7848f8–0x784904`, simpan `0x784934`,
   baca cluster upcase dari kartu, hitung checksum.
   - Count/checksum tidak cocok → cetak idx/chksum (`0x784c5c–0x784c7c`,
     xref `0x20b614a`), free `vol_utbl` inline `0x784c84–0x784cb0`
     (**tanpa NULL**), `w20=-22` (`-EINVAL`), lanjut load_default
     (`0x784aa4`: bukan `-EIO`, bukan 0 → `0x784af8`).
   - Baca blok gagal → `w20=-5` (`-EIO`) `0x784c50`, free sama,
     lalu return langsung (`cmn w20,#5; b.eq 0x784be4`) — load_default
     **tidak** dicoba, dangling pointer tetap ada di sbi.
3. load_default inline `0x784af8`: alokasi 128 KiB lagi
   `0x784afc–0x784b08`; gagal → `w20=-12` (`-ENOMEM`) `0x784ba8`, return.
   Berhasil → isi dari tabel statis `0x21687fc`, simpan `0x784b28`;
   count `<=0xfffe` → free `0x784bb0`, `w20=-5` — cabang ini ditentukan
   tabel statis kernel, bukan isi kartu, dan pada tabel default yang
   sah tidak diambil (inferensi; tidak diuji perangkat).
4. `exfat_fill_super` menerima error di `0x780e24` → cetak
   `failed to load upcase table` → jalur error `0x781344` membebaskan
   bitmap/nls/sbi (`kfree(sbi)` `0x781374`, `sb->s_fs_info=NULL`
   `0x781370`) **tanpa** membebaskan `vol_utbl` di jalur ini.

Catatan jujur soal free kedua: commit upstream menempatkannya di
`exfat_kill_sb()->delayed_free()`. Di build ini `exfat_kill_sb`
(`0x781838`) tidak mengecek NULL dan fill_super error sudah
mengosongkan `s_fs_info` + membebaskan sbi. Apakah VFS tetap memanggil
kill_sb sesudah fill_super gagal dengan cara yang mencapai
`delayed_free` — atau justru berhenti/bertabrakan lebih dulu — **tidak
terbukti dari bahan statis sesi ini** (pengecualian §6). Yang terbukti:
dangling `vol_utbl` sesudah free pertama + kegagalan load_default,
persis prasyarat CVE; eksekusi free kedua di jalur mount-gagal recovery
belum terpetakan tuntas. Ini menurunkan, bukan menaikkan, reachability.

## 4. Reachability mount SD recovery

- Jalur sah: menu SD → `EnsurePathMounted` → helper `libfs_mgr`
  "try mount type exfat" untuk sdcard device (brutal13 §5.1, offset
  string `0x180cf`) → `mount(2)` → `exfat_fill_super` `0x780844` →
  `exfat_create_upcase_table` `0x7846f4`. Semua pra-picker,
  pra-signature paket (brutal14 §3). Tidak ada fsck exFAT userspace
  yang menyaring (brutal13 §5.1). Gerbang loan/anti-crack menu SD
  (brutal13) tetap berlaku sebelum mount.
- Yang dikendalikan kartu: keberadaan/isi dentry upcase, cluster,
  checksum, count — cukup untuk memaksa free pertama (jalur
  `-EINVAL` di atas) secara deterministik secara prinsip.
- Yang **tidak** dikendalikan kartu: kegagalan alokasi 128 KiB
  load_default. kvzalloc sebesar itu punya fallback vmalloc; di
  recovery yang baru boot dengan RAM kelas GB, ENOMEM tanpa tekanan
  memori yang bisa dibuat penyerang (tidak ada userspace bebas,
  brutal13) adalah syarat yang praktis tidak terpenuhi. Mount
  berulang tidak menumpuk tekanan yang terbukti: mount gagal
  membebaskan sbi; kebocoran per percobaan tidak dibuktikan sesi ini.
- USB-OTG dinyatakan `vfat` di fstab (brutal13 §5.1) dan aktivasi
  host belum terbukti (brutal14 §4B); jalur exFAT yang relevan
  hanyalah SD. CAP_SYS_ADMIN tidak jadi penghalang tambahan karena
  yang me-mount adalah recovery sendiri — penghalangnya adalah
  syarat ENOMEM, bukan izin.

Vonis reachability: **kode terjangkau, pemicu double-free tidak
terjangkau secara andal dari isi SD saja** (keyakinan tinggi untuk
syarat ENOMEM dari disassembly + penilaian Ubuntu; medium untuk
detail free kedua §3).

## 5. Mitigasi CFI/SCS/SELinux dan hardening lain

Dari config tertanam Image + prolog fungsi yang dibedah:

- `CONFIG_CFI_CLANG=y` + `CFI_CLANG_SHADOW=y`, permissive tidak set;
  bukti nyata: thunk CFI `0x183579c` untuk `delayed_free`, pemanggilan
  tak langsung lewat jump table. CFI membatasi target panggilan tak
  langsung sesudah korupsi, tidak mencegah double-free itu sendiri.
- `CONFIG_SHADOW_CALL_STACK=y`; bukti nyata di tiap fungsi §3:
  `paciasp; str x30,[x18],#8 … ldr x30,[x18,#-8]!; autiasp; ret`.
  SCS+PAC (`ARM64_PTR_AUTH=y`, `ARM64_BTI=y`+`BTI_KERNEL`) melindungi
  return address; tidak relevan langsung ke korupsi heap 128 KiB,
  relevan ke tahap lanjut eksploitasi. Aktifnya PAC/BTI bergantung CPU.
- Slab/heap: `SLAB_FREELIST_RANDOM=y`, `SLAB_FREELIST_HARDENED=y`,
  `INIT_ON_ALLOC_DEFAULT_ON=y` (init-on-free tidak set),
  `HARDENED_USERCOPY=y` tanpa fallback, `KFENCE=y`,
  `KASAN=y` mode `KASAN_HW_TAGS` (MTE — aktifnya di SoC kelas ini
  diragukan, brutal14 §2.4), `UBSAN=y`+`UBSAN_TRAP=y`+bounds.
  Freelist hardened membuat double-free 128 KiB lebih mungkin
  terdeteksi/berakhir crash daripada jadi primitif tulis terkendali;
  objek sebesar ini juga cenderung jalur vmalloc (cek rentang di
  `0x784d08–0x784d30`), bukan slab cache kecil yang lazim di-spray.
- `RANDOMIZE_BASE=y` (KASLR), `STRICT_KERNEL_RWX=y`,
  `STACKPROTECTOR_STRONG=y`, `VMAP_STACK=y`, `KEXEC`/`PROC_KCORE`
  tidak set (brutal14 §2.4).
- SELinux: `SECURITY_SELINUX=y`, `DEFAULT_SECURITY_SELINUX=y`,
  bootparam/disable tidak set, `SELINUX_DEVELOP=y`;
  `CONFIG_LSM="lockdown,yama,loadpin,safesetid,integrity,selinux,…"`.
  Tetapi prop ramdisk acuan memuat `ro.vendor.tran_disable_selinux=851`
  yang maknanya tidak dibedah; mode enforcing sesungguhnya di recovery
  unit **tidak diklaim** (pengecualian §6). SELinux pun tidak mencegah
  double-free di dalam mount kernel; ia hanya membatasi tahap lanjut
  userspace, yang di recovery memang tidak bebas.

## 6. Cakupan 99% dan pengecualian eksplisit

Klaim yang sah: **99% pertanyaan brutal15** — fix commit, status
backport di Image acuan, offset fungsi rantai upcase/delayed_free/
kill_sb, syarat pemicu, reachability mount SD, mitigasi config —
terjawab dengan bukti primer (lore/NVD/Ubuntu) + disassembly offset.
Bukan 99% kernel, bukan 99% state unit, bukan bukti eksploitasi.

Pengecualian:

1. Nama fungsi↔offset inferensi perilaku/xref; tabel kallsyms tidak
   diekstrak, jadi label nama tidak sekuat offset-nya.
2. Free kedua (`kill_sb`/`delayed_free`) sesudah mount gagal belum
   terpetakan tuntas di build ini (§3 catatan); rantai commit
   upstream diterima sebagai pernyataan primer, eksekusinya di jalur
   recovery ini tidak dibuktikan.
3. SPL Android untuk fix tidak ditemukan; tidak diklaim. Build unit
   brick bisa beda dari acuan v612/V571 (brutal14 §8) — kernel unit
   bisa lebih baru/ter-patch; vonis hanya untuk Image acuan.
4. Mode SELinux enforcing di recovery dan makna
   `ro.vendor.tran_disable_selinux=851` tidak dibedah; PAC/BTI/MTE
   aktif-tidaknya di CPU unit tidak dibuktikan.
5. Tidak ada PoC/uji perangkat/crash reproduksi, sesuai batas tugas.
   Dampak di luar DoS (kontrol/tulis/unbrick) tidak terbukti dan
   tidak diklaim; tidak ada PoC publik ditemukan sesi ini.
6. Cabang count tabel default (`0x784b94`) dinilai deterministik dari
   tabel statis; isi tabel tidak dihitung ulang sesi ini.
7. Peluang unbrick gratis tidak berubah dari brutal12–14
   (±0,1–1,8%, tengah ±0,5%). Brutal15 justru **menurunkan** nilai
   kandidat exFAT brutal14: bug-nya nyata dan terbukti pra-fix di
   Image, tetapi pemicunya ENOMEM di luar kendali kartu.

## 7. Kesimpulan ledger

- CVE-2025-38206: **terkonfirmasi rentan di Image acuan 5.10.209**
  (free tanpa NULL di `0x784cf4`/`0x784c84`), fix upstream
  `1f3d9724…` masuk 5.10.239, sesudah SPL acuan 2025-01-05.
- Reachability SD recovery ada di level kode, gugur di level syarat:
  isi kartu bisa memaksa free pertama, tidak bisa memaksa ENOMEM
  load_default. Double-free andal dari SD saja: **tidak terbukti,
  dinilai tidak praktis**.
- Kandidat parser SD terkuat brutal14 resmi turun kelas; vonis
  brutal10/13/14 ("tidak ada jalur recovery membuka BROM/SLA/tulis
  bebas") bertahan, diperkuat.
