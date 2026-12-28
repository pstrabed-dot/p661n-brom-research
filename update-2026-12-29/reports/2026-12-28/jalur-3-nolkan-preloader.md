# Jalur 3 — Nolkan header preloader lewat sesi DA stok (28 Des 2026)

Offline/read-only. HP tidak disentuh, tidak ada flash/tulis/erase dijalankan.
Semua offset = offset region DA2 (VA = 0x40000000 + offset), kecuali disebut lain.

## Bahan & identitas biner

- DA utuh terbukti P661N: `MT6833_2-DA-TERBUKTI-P661N.bin`, sha256
  `fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`.
- Region DA2 yang dibedah: `~/workspace/rea-cases/da2-sla-re/work/da2_region.bin`,
  421980 byte, sha256
  `484627c1494f98398db156f990f79f83817ea41990aa60c3aa9d9552a753fbb0`
  (identik region DA2 di file utuh, per laporan 24 Des; hash diverifikasi ulang 28 Des).
- Scatter/daftar partisi P661N: **tidak ditemukan di workspace** (yang ada hanya
  scatter RS4 MT6789 + folder scatter-test parser). Nama partisi di bawah dari
  tabel policy DA2 sendiri + catatan lama (preloader_a/b di UFS boot LU terpisah,
  4.194.304 byte). Ukuran/base persis dari GPT perangkat belum terukur di jalur ini.
- Biner di `~/workspace/rea-cases/da-auth-2/` adalah varian DA lain (hash beda-beda,
  mis. MT6833_2025_DA2.bin `a218b7fd…`); **tidak dipakai** — vonis hanya untuk DA
  terbukti di atas.

## Vonis ringkas

1. **Tanpa SLA: tidak ada jalur tulis/erase apa pun.** Handler tulis/erase/format
   hanya terdaftar sesudah `sla_verify` sukses. Keyakinan: **tinggi** (kode + bukti
   perangkat lama `0xC0010003` pra-auth).
2. **Seandainya SLA lolos: DA MENGIZINKAN erase preloader** lewat
   `cmd_format_partition` (0x10006) — tidak ada daftar partisi terlarang yang aktif,
   `dl_forbidden` tidak pernah bernilai 1 untuk partisi mana pun, dan skip-erase
   preloader di lapisan storage dimatikan konstanta 0. Keyakinan: **tinggi untuk
   kode, belum diuji perangkat**.
3. **Tulis image nol/sembarang ke preloader tetap ditolak** walau SLA lolos:
   `cmd_write_data` raw menolak partisi `img_auth_required=1`, dan
   `cmd_download` preloader memverifikasi hash-binding + signature + versi
   **sebelum** erase. Yang terbuka hanya **erase** (format), bukan tulis nol.
   Keyakinan: **tinggi**.
4. **Erase itu membakar jalan pulang, bukan menolong** — kecuali dilakukan dan
   dibatalkan (tulis ulang preloader stok bertanda tangan) dalam sesi SLA yang
   sama sebelum reboot. Sesudah reboot: parkir BROM (belum terbukti, fallback slot
   belum terukur) dengan DA/auth BROM tetap tertutup. Keyakinan: **tinggi** untuk
   "tidak menolong", **sedang** untuk perilaku boot sesudahnya.

## Bukti per pertanyaan

### 1. Urutan terhadap sla_verify: semua handler tulis sesudah SLA

- Pra-auth (`FUN_40011B68`, offset 0x11B68): hanya major 0x10000 (unsupported,
  handler 0x4920), 0x10009 (dispatcher devctrl 0x70B8), devctrl 0x40013
  (get_dev_fw_info), 0x2000B (set_remote_sec_policy = pintu SLA, 0x6950),
  0x2000C (set_all_in_one_signature), 0x40016 (SLA status=1).
- Registrasi besar `FUN_40011888` (0x11888) hanya dipanggil dari
  `devc_set_remote_sec_policy` di 0x69D0 sesudah `sla_verify` (0x10A4C) kembali 0;
  pemanggil kedua 0x11BB0 cabang mati (predikat 0x4A974 konstanta 1).
- Di 0x11888 terdaftar: 0x10001 cmd_download (0x494C), 0x10002 cmd_upload
  (0x4C04), 0x10003 cmd_format (0x5050), 0x10004 cmd_write_data (0x4CFC),
  0x10005 cmd_read_data (0x4EE0), 0x10006 cmd_format_partition (0x5304),
  0x10007 cmd_shutdown (0x540C), dst.
- Jadi cek partisi apa pun di handler-handler itu **selalu sesudah SLA**; tidak
  ada cek pra-SLA karena handlernya sendiri belum ada di registry.

### 2. Daftar partisi terlarang/protected: mekanismenya ada, isinya kosong

Tabel policy per nama partisi di offset **0x65FB0**, 104 entri × 0x20 byte
(loop di `FUN_4004A85C` 0x4A85C, `cmp r4,#0x68` di 0x4A890), entri terakhir
"NULL". Struktur entri: +4/+8/+0xC/+0x10 pointer nama+alias, +0x14..+0x17 empat
byte policy, +0x18 pointer hash hex, +0x1C pointer tambahan.

- Getter policy `FUN_40011BEC` (0x11BEC): hash_binding = bit2, img_auth_required
  = bit1 (0x4A90C), **dl_forbidden = bit0** (0x4A918) dari byte terpilih
  `FUN_4004A7BC` (0x4A7BC) menurut sboot_state + lock_state.
- Byte policy semua entri hanya **0x00 atau 0x02** (dump tabel penuh 28 Des).
  Bit0 tidak pernah set → **dl_forbidden = 0 untuk semua partisi, termasuk
  preloader, nvram, seccfg**. Tidak ada daftar terlarang yang aktif.
- Entri preloader (indeks 1, offset tabel 0x65FD0): nama "preloader",
  byte +0x14..+0x17 = `00 00 02 00`, hash-binding hex di 0x64868 =
  `fdd62730afd983f367b267037d1668c164ab51568485ba305621cc28d6268d96`.
  Nilai 2 hanya terpilih bila sboot=1 dan lock_state≠3 (0x4A82C–0x4A840:
  sboot=1, lock=3 → byte+0x17=0; selain itu byte+0x16=2). lock_state 1/2
  dinormalkan ke 4 di 0x4A7D6–0x4A7E2. Inferensi: UBL off (lock≠3) + SBC aktif
  (config 0x5) → img_auth_required preloader = 1, dl_forbidden = 0.
  Keyakinan inferensi: **sedang-tinggi** (pemetaan lock_state dari seccfg di
  0x45D84 belum diuji perangkat; arahnya konsisten dengan img_auth_required=1
  yang sudah dikenal).
- **seccfg tidak ada di tabel** (string "seccfg" 0x634BE hanya untuk anti-clone
  di kode lain) → jatuh ke entri 0 "default" byte `00 00 02 00`, sama seperti
  preloader. nvram (indeks 32) byte semua 0. Nama "preloader_a"/"preloader_b"
  juga tidak ada di tabel (hanya "preloader") → default yang sama.
- partial_protect (lapisan storage): `erase_storage` 0x3F00 dan padanan write
  memeriksa predikat 0xBB86 = `movs r0,#0; bx lr` (konstanta 0) di 0x3F0E →
  partial_protect **mati**, langsung ke labor. Tabelnya di 0x66D30 berisi satu
  entri {storage=1, section=8, addr=0x14800000, len=0x200000} (wilayah logo
  eMMC), tidak relevan UFS dan tidak pernah dievaluasi.

### 3. Handler tulis: preloader diperlakukan beda, tapi bukan dilarang

- `cmd_write_data` (0x4CFC, raw per alamat): sesudah check_parameter (0x47B0),
  bila flag kebijakan sesi aktif, ia enumerasi partisi yang tumpang-tindih
  rentang tulis (`FUN_40007A48` 0x7A48) dan menolak per partisi di
  0x4E32–0x4E7A: dl_forbidden=1 → "cmd_write_data is not allowed(dl forbidden)"
  (string 0x4CE27) error 0xC002000C; img_auth=1 → "(need verification)"
  (0x4CE54); hash_binding=1 → "(hash binding)" (0x4CE86). Untuk preloader
  (img_auth=1 pada kondisi acuan) raw write — termasuk menulis nol ke header —
  **ditolak sebelum data diterima**. Partisi tanpa img_auth (mis. nvram,
  userdata) tidak ditolak jalur ini.
- `cmd_download` (0x494C, per nama partisi): policy dicek di 0x4AB0–0x4AFA;
  dl_forbidden≠0 → error 0xC0020004 (0x4AF2, tidak pernah terjadi, lihat §2).
  Nama mengandung "PRELOADER"/"preloader" (strstr 0x115CC, cabang 0x4B50–0x4B8E)
  masuk `start_download` 0x8D18 yang khusus: header UFS_BOOT/EMMC_BOOT dicek
  (0x8CB4), lalu **sha256 verify (0x8F7A, string 0x4EBE0), hash-binding lawan
  `fdd62730…` (0x8FA0, string 0x4EC12/0x4EC35), image sig check (0x907E, string
  0x4EC58), version check (0x90AA, string 0x4ECA8) — semua sebelum
  "erase preloader before download" (0x9174–0x9194)**. Image nol/header kosong
  gugur di verifikasi; yang bisa ditulis hanya preloader stok sah.
- Lapisan bawah write: `write_labor` 0x4314, gerbang 0x4A9C0 konstanta 1
  (dizinkan; string "storage write operation is forbidden." 0x4C9C1 tidak
  pernah tercapai), UFS storage=0x30 di 0x4352. Tidak ada cek nama/section
  preloader di lapisan ini.

### 4. Erase/format: dua jalur, hasilnya beda untuk boot LU

- `cmd_format` (0x10003, raw per alamat, 0x5050): cek dl_forbidden partisi
  tumpang-tindih di 0x5186–0x51B8 (tidak pernah kena), lalu di 0x521C:
  `bl 0x122A0` membaca register 0x11C10060 bit8. Bila bit set dan target
  storage=1 section 1–3, atau **storage=0x30 (UFS) section 1–2** (0x523C–0x5246),
  erase **dilewati diam-diam** dan status dipaksa 0x40040005 (0x5254) —
  seolah sukses. Bila bit tidak set, predikat 0xBC54 konstanta 0 membuat erase
  tetap jalan (0x5232–0x5248). Inferensi: bit8 itu gerbang secure-boot/SBC
  (predikat yang sama menggerbang registrasi devc_set_ufs_config 0x20011 di
  0x119C4); config 0x5 (SBC aktif) → bit set → **format raw boot LU diblokir**.
  Keyakinan: kode **tinggi**, nilai bit di unit Dani **sedang** (belum diukur).
- `cmd_format_partition` (0x10006, per nama, 0x5304): hanya cek dl_forbidden
  (0x537C–0x53A6, "sgpt"/"SGPT" bahkan dikecualikan dari cek itu; dl_forbidden
  preloader=0 jadi lolos), lalu skip hanya bila **storage=1** section 1–3
  (0x53AE–0x53BC). **UFS (0x30) tidak di-skip di handler ini** → lanjut erase
  vtable storage di 0x53BE–0x53C6.
- Lapisan bawah erase: `erase_storage` 0x3F00 (partial_protect mati, §2) →
  `erase_labor` 0x3DC4: gerbang 0x4AA08 konstanta 1 (erase dizinkan; string
  "storage erase operation is forbidden." 0x4C80D tidak tercapai). Skip
  preloader: storage 1/2 atau 0x30 dengan section 1–2 hanya di-skip bila
  predikat 0x4AA0C = 1 (0x3E02–0x3E24, string "[%s]skip preloader erase."
  0x4C834) — tetapi 0x4AA0C = `movs r0,#0; bx lr` **konstanta 0**, skip tidak
  pernah diambil. Sisa skip: section=3 (0x3E26) dan "#SKIP ERASE BOOT2"
  (0x4C84F) untuk storage 1/2 section 2 + flag — bukan jalur UFS. UFS section
  1/2 jatuh ke erase vtable di 0x3E80–0x3E98.
- Kesimpulan erase: **sesudah SLA, format_partition "preloader_a"/"preloader_b"
  (atau nama apa pun yang pir petakan ke boot LU) akan benar-benar mengerase**,
  sejauh info partisi dari GPT terbaca (pir_get_partition_info 0x74B4; entri
  sintetis hanya PGPT/SGPT di 0x42FE8, preloader dari GPT/PMT). Belum diuji
  perangkat; nama persis entri GPT P661N belum terukur (scatter tidak ada).

### 5. Preloader boot LU vs partisi GPT biasa

Beda di tiga tempat, semuanya sudah di atas: (a) cmd_download punya verifikasi
khusus preloader (hash-binding/sig/ver) yang tidak dimiliki partisi biasa;
(b) cmd_format raw punya skip khusus section boot (UFS 1–2) bila bit SBC set;
(c) erase_labor punya skip preloader yang **dimatikan konstanta**. Di luar itu
preloader diperlakukan seperti partisi lain: policy dari tabel nama yang sama,
dl_forbidden sama-sama 0, format_partition sama-sama jalan.

## Nilai: menolong atau membakar jalan pulang?

Membakar, dengan satu pengecualian sempit:

- Erase preloader tidak membuka apa pun yang belum terbuka: yang menghalangi
  unbrick bukan preloader hidup, melainkan SLA untuk tulis (sudah harus lolos
  dulu untuk bisa erase) dan DA/auth sesudah BROM. Kalau SLA sudah lolos,
  restore stok koheren lewat sesi yang sama jauh lebih masuk akal daripada
  erase preloader.
- Sesudah erase + reboot: harapannya parkir BROM 0x0003, tetapi (i) fallback
  ke slot sebelah belum terukur — erase satu slot bisa saja boot dari slot
  lain atau tetap hitam; erase dua slot menghilangkan keraguan itu sekaligus
  menghilangkan preloader hidup satu-satunya; (ii) di BROM, DAA tetap aktif
  (config 0x5), DA stok yang sekarang lolos di preloader belum tentu diterima
  BROM, dan tidak ada auth/DA BROM gratis terbukti — persis gerbang yang sama
  seperti force-brom, tapi tanpa jalan balik ke sesi DA preloader.
- Pengecualian: dalam sesi SLA yang sama, sebelum reboot, erase bisa dibatalkan
  dengan cmd_download preloader stok sah (verifikasi §3 akan meloloskan image
  stok). Jadi erase-nya sendiri reversibel **hanya selama sesi belum putus dan
  image stok persis tersedia**. Begitu reboot/putus, tidak.
- Risiko tambahan: format_partition mengerase sebesar max_size partisi dari
  GPT; bila pemetaan nama→LU salah (nama belum terverifikasi), yang terhapus
  bisa wilayah lain. Dan status sukses palsu cmd_format raw (0x40040005)
  membuat hasil format raw tidak bisa dipercaya tanpa readback.

## Temuan baru vs lama

Baru (28 Des, bedah ini):
- Tabel policy lengkap 0x65FB0: dl_forbidden tidak pernah 1; seccfg/preloader_a/b
  tidak terdaftar → default; hash-binding preloader `fdd62730…`.
- cmd_format raw vs cmd_format_partition beda nasib untuk UFS boot LU
  (skip bit 0x11C10060[8] hanya di cmd_format; skip storage=1 saja di
  format_partition).
- Skip preloader erase_labor dimatikan konstanta 0 (0x4AA0C); partial_protect
  mati (0xBB86); gerbang write/erase labor konstanta 1 (0x4A9C0/0x4AA08).
- Verifikasi preloader cmd_download urutannya sebelum erase (0x8D18).

Lama yang terkonfirmasi ulang: handler tulis hanya pasca-SLA (laporan 24 Des);
tidak ada primitif tulis pra-auth; AMT erase preloader V612+ "belum terbukti"
kini punya penjelasan kode: memang diizinkan DA sesudah auth server mereka —
klaim vendor itu plausibel secara mekanisme, tetap belum ada log P661N.

## Gerbang tersisa

1. SLA itu sendiri (tanpa itu semua di atas tidak terjangkau) — tidak berubah.
2. Nama/base/ukuran entri preloader di GPT P661N + section LU persisnya
   (scatter tidak ada di workspace; belum readback perangkat).
3. Nilai bit 0x11C10060[8] dan lock_state/sboot_state runtime unit Dani.
4. Perilaku boot sesudah header preloader satu/dua slot hilang (parkir BROM vs
   fallback) + DA/auth BROM sesudahnya.

## Uji termurah (read-only, tanpa risiko)

Dalam sesi DA yang sudah lolos sync (pra-SLA pun handler baca belum terdaftar,
jadi ini sesudah auth bila suatu saat ada, atau di unit donor sehat):
cmd_upload/read_data preloader_a & preloader_b + devc_get_partition_tbl_catagory,
catat storage/section/base/max_size dan hash header; bandingkan dengan tabel
policy di atas. Offline sekarang: cari scatter P661N dari paket firmware resmi
untuk nama partisi persis. **Tidak ada uji erase yang disarankan** — hasilnya
sudah diramalkan kode, dan sekali reboot tidak bisa dibatalkan.

## Risiko bila tetap dieksekusi

Kehilangan preloader hidup (satu-satunya pintu DA stok yang terbukti lolos),
parkir BROM tanpa DA/auth terbukti, kemungkinan fallback slot membuat hasil
tidak deterministik, dan salah petakan nama partisi. Sesuai batasan tugas,
jalur ini **tidak direkomendasikan** untuk unit Dani; nilai bedahnya adalah
menutup pertanyaan "apakah DA mengizinkan" — jawabannya: erase ya (sesudah
SLA), tulis nol tidak, dan izin itu tidak menolong.
