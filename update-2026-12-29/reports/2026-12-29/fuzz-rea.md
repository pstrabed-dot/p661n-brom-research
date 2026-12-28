# REA sebagai jalur independen — unbrick gratis P661N (29 Des 2026)

Offline/read-only. HP tidak disentuh, target tidak dijalankan.
Skill dibaca: `~/workspace/custom-skills/reverse-engineer-anything/SKILL.md`
bagian Muse local notes — REA di sini CLI saja, bukan MCP:
`~/workspace/rea-tools/node_modules/.bin/rea` versi **6.10.1**.

Bahan:
- `~/workspace/your_files/dump_preloader_ufs.bin` 4.194.304 B,
  sha256 `0a8b7957…b73` (dihitung ulang, cocok), VA = file + 0x1FFF10.
- `~/workspace/rea-cases/da2-sla-re/work/da1_region.bin` 334.360 B,
  sha256 `df464021…49c8`, muat 0x200000.
- `~/workspace/rea-cases/da2-sla-re/work/da2_region.bin` 421.980 B,
  sha256 `484627c1…bb0`, base RAM 0x40000000.
Output mentah semua perintah: `bedah-29des/rea-out/`.

## Vonis ringkas

REA **bisa dipakai**, tapi di VM ini hanya sebagai pembungkus Rizin +
entropy. Ia **mengkonfirmasi persis** temuan manual (force-brom,
is_BR_cmd_disabled, cmd_init_dram DA1, string SLA DA2) dan **tidak
menemukan apa pun yang terlewat jalur manual**. Engine decompile
native (Ghidra/Hopper/IDA/Kuna/JADX) tidak terkonfigurasi di REA,
jadi pseudocode/xref semantik REA tidak tersedia; analisis fungsi
penuh tetap dari Capstone/Ghidra manual yang sudah ada.

## 1. Kesiapan REA di VM ini

`rea doctor` (exit 0, healthy: false):
- node 24.22.1 ok, host ubuntu 24.04 ok.
- hopper: missing. ghidra: `GHIDRA_INSTALL_DIR is not set`.
  ida: registration tidak ada. jadx: JAR tidak ada.
  kuna: `REA_KUNA_COMMAND` tidak ada.
- Catatan: Ghidra 12.2 manual yang pernah dipakai jalur lain tidak
  terdaftar ke REA; REA tidak menemukannya sendiri.

## 2. Perintah yang benar-benar dijalankan

### Gagal karena batas REA (bukan target)
- `rea inspect-artifact dump_preloader_ufs.bin --detail summary
  --evidence_output …` → exit 1, `unsupported binary format`.
  Dump preloader raw (UFS_BOOT/GFH) bukan format yang dikenali REA.
- `rea inspect-firmware-regions dump_preloader_ufs.bin` → exit 1,
  `capability_unavailable`: butuh `REA_BINWALK_COMMAND` absolut;
  Binwalk tidak terpasang (sesuai TOOLS.md).
- `rea decompile dump_preloader_ufs.bin 0x23cd80` → exit 1,
  unsupported binary format (sama seperti inspect-artifact).
- `rea inspect dump_preloader_ufs.bin --target-format raw-binary
  --architecture arm --entry-point 0x201004` → exit 1,
  `provider_unavailable`: kandidat ghidra/hopper/ida/kuna semua
  not_configured.

### Berhasil
- `rea inspect-byte-entropy dump_preloader_ufs.bin --block-size 65536`
  → exit 0. Entropi file 1,154; blok 0–393216 entropi 4,29–7,13
  (kode+data), mulai offset 458752 seluruhnya 0. Konsisten file_len
  GFH 0x6989c: isi nyata hanya ±448 KB pertama, sisanya padding nol
  boot LU. Tidak ada wilayah terenkripsi/terkompresi tersembunyi
  di luar itu.
- `rea execute-rizin-command <preloader> 'pd 48 @ 0x23cd80'
  --base-address 0x1fff10 --asm-arch arm --asm-bits 16`
  (PATH memuat `~/tools/rizin/bin`) → exit 0. Disassembly force-brom
  identik temuan manual: `movs r0,1; bl 0x229188` (key_pressed(1))
  di 0x23cd82–84, baca byte flag ROPI 0xffecf2a0 di 0x23cd8e–96,
  `bl 0x23c6c4` (is_BR_cmd_disabled) 0x23cd98, `movw r0,0x5dc`
  delay 1500 di 0x23cdae dan 0x23cdcc, key_pressed(1) lagi
  0x23cdb8 dan 0x23cdd6, memset 0x800 dengan r1=r6 (hasil cek
  kedua = 0) di 0x23cdec–f4.
- `… 'pd 24 @ 0x23c6c4'` → is_BR_cmd_disabled identik manual:
  `bl 0x249620` harus return 1, `bl 0x249530` harus return 0 dan
  out != 0.
- `… 'izz~brom'` → hanya dua string: `seclib_brom_meta_mode`
  (file 0x55403) dan `[%s] Force brom download recovery success`
  (file 0x5b4e4). Mengkonfirmasi tidak ada string BROM lain.
  Catatan: alamat izz adalah offset file, base tidak diterapkan.
- `… 'izz~download'` → `download keys are pressed` file 0x545f4
  (dead string manual), path build download.c, string force-brom.
  Tidak ada string download-key lain.
- `… 'aa; axt 0x23cd80'` → exit 0, stdout kosong. Rizin analysis
  ringan tidak mencatat xref BL ke fungsi itu; ini batas Rizin
  raw Thumb, bukan bukti tidak ada caller (scan BL manual: satu
  caller 0x235df4).
- `… 'aaa; aflc'` pada file utuh 4 MB → timeout deadline REA
  120000 ms, SIGKILL. Diulang pada salinan terpotong
  `rea-cases/rea-p661n/preloader_code_0x70000.bin` (458.752 B,
  sesuai wilayah berentropi) dengan `--command-timeout-ms 240000`
  → exit 0, **1631 fungsi** terdeteksi Rizin, axt 0x23cd80 tetap
  kosong. Inventaris fungsi ada, tapi tanpa nama/semantik;
  tidak ada fungsi mencurigakan yang bisa ditunjuk REA sendiri.
- `rea execute-rizin-command da1_region.bin 'pd 40 @ 0x202744'
  --base-address 0x200000 --asm-arch arm --asm-bits 16` → exit 0.
  cmd_init_dram identik manual: string `cmd_init_dram` dirujuk
  0x202766, alokasi `bl 0x2097b4` di 0x202778, lalu memset
  `blx 0x200550` di 0x202798 dengan r1=0, r2=len — sebelum recv
  blob, persis penghalang wrap-allocator laporan EMI.
- `rea execute-rizin-command da2_region.bin 'izz~sla'
  --base-address 0x40000000 …` → string SLA Transsion persis:
  `sla_verify():Transsion Customized. 2025-01-16.`,
  `SLA EMSG Received.`, `SLA signature invalid.`,
  `devc_get_sla_enabled_status`, `sla_en is enabled.`
  Konsisten registry pra-auth manual; tidak ada string perintah
  tulis pra-auth yang baru.

## 3. Perbandingan dengan temuan manual

| Titik | Manual | REA | Selisih |
|---|---|---|---|
| Force-brom 0x23cd80 pola 1500+1500, flag, is_BR | terbukti Capstone | pd Rizin identik instruksi-per-instruksi | tidak ada |
| is_BR_cmd_disabled 0x23c6c4 | dua gerbang 0x249620/0x249530 | identik | tidak ada |
| String BROM/download | 2 string brom, download keys dead | izz sama persis | tidak ada |
| cmd_init_dram DA1 memset sebelum recv | terbukti + angr | pd identik urutannya | tidak ada |
| SLA DA2 | registry pra-auth 4 devctrl | string SLA sama, tak ada yang baru | tidak ada |
| Caller force-brom | 1 (0x235df4) scan BL | axt kosong (batas Rizin) | REA lebih lemah di sini |
| Wilayah isi dump | file_len 0x6989c | entropy: nol mulai 458752 | saling menguatkan |

## 4. Nilai jujur REA untuk kasus ini

- Yang REA beri: konfirmasi independen murah (disassembly Rizin
  lewat Evidence REA, hash target terverifikasi sebelum/sesudah,
  `artifact_changed: false`), inventaris 1631 fungsi, peta entropi.
- Yang REA tidak bisa beri di VM ini: decompile/pseudocode native,
  xref semantik, firmware-region scan (Binwalk absen), inspect
  format raw MTK. Semua itu butuh engine yang tidak terkonfigurasi;
  memasang/mendaftarkannya di luar cakupan gali ini dan hasilnya
  pun akan menimpa analisis manual yang sudah lebih dalam
  (Capstone scan BL/ROPI menyeluruh, emulasi Unicorn, angr).
- **Tidak ada temuan baru.** REA tidak menemukan handler, string,
  fungsi, atau wilayah tersembunyi yang terlewat jalur manual.
  Vonis jalur gratis tidak berubah oleh REA.
