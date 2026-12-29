# Brutal Mode Putaran 6 — Sintesis Gabungan (29 Des 2026)

Fokus user nomor 2,3,5,6: TXWIN, LK tercapai, rail UFS PMIC,
pantau patch, plus panel putaran 5 yang belum tuntas. Sintesis
dari laporan tersimpan + handoff investigator; sudut yang tidak
tuntas dicatat apa adanya, isinya tidak dikarang. Pemilik unit
brick dianonimkan. Acuan: brutal5-gabungan-29des.md,
brutal4-gabungan-29des.md.

Laporan sudut:
- brutal6-lk.md (25.446 B) — TUNTAS
- brutal6-pantau-patch.md (11.483 B) — TUNTAS, cek live 10.42 WIB
- brutal6-txwin.md (1.108 B) — kerangka saja, investigator
  terinterupsi sebelum temuan tersimpan
- brutal6-panel.md (1.081 B) + panel6-raw/ — ping + putaran 1
  mentah (Gemini/Groq/OpenRouter-cadangan menjawab, DeepSeek
  putaran 1 kosong/503), debat silang + verifikasi TIDAK jalan
- Rail UFS: laporan file tidak tertulis (penulisan ditolak
  kebijakan keamanan); vonis investigator disampaikan lewat
  handoff dan diringkas di sini tanpa prosedur operasional

## Vonis utama

**Tidak ada cara unbrick free baru yang bertahan. Ledger tidak
berubah arah.** Nilai putaran ini: urutan cek LK jadi siap
lapangan, rail UFS naik penilaian tapi tetap donor-only,
pantau patch nol perubahan, TXWIN + panel belum tuntas.

## Per sudut

### 3. LK tercapai (brutal6-lk.md) — tuntas, siap lapangan
- Checklist syarat host/preloader/rantai slot/init LK, tiap
  baris dipasangkan bukti realistis. Pra-boot hanya log Phoenix
  yang bisa dinilai (sempat menulis partisi atau tidak).
- Tanda sah: enumerasi fastboot LK DAN getvar
  product=p661n_h334 + is-userspace=no. OBTSAF/PID 0x2000/logo
  = palsu. Tunggu enumerasi ±60 dtk, observasi pola 2–3 menit;
  siklus ±60 dtk vs senyap total beda kesimpulan.
- Urutan read-only: bukti Phoenix dulu, script host armed
  sebelum boot, SATU boot terencana (tiap boot bisa decrement
  retry slot), getvar, oem lks, dump raw. Command terlarang
  terdaftar eksplisit.
- Koreksi: dump = raw chunk tanpa header, fastboot.exe biasa
  gagal, wajib klien raw; misc + GPT tidak ada di allowlist
  dump (koreksi sintesis lama); set_active argumen _a/_b.
  Prioritas dump expdb → dump_pllk_log → seccfg → frp → lk →
  preloader → vbmeta* → sisanya. set_active terakhir sesudah
  dump ter-hash + bukti slot sebelah sehat.

### 6. Pantau patch (brutal6-pantau-patch.md) — nol perubahan
Cek live 29 Des 2026 ±10.42–10.45 WIB: Oppo A79 15.0.0.21xx
belum terindeks (jebakan kode CPH2557 = F25 Pro MT6877 bukan
A79); Samsung A14 P/U/U1 tetap EZK1 patch Nov 2026; bulletin
MediaTek Des 2026 tetap v2.1, CVE-2026-68669 tanpa PoC (dua
klaim PoC agregator dibuka dan gugur, satu ternyata repo
riset ini sendiri); TXWIN beku, nol log pid_0003 Transsion
MT6833. Tidak ada bahan pasca-patch, tidak ada unduhan.

### 5. Rail UFS PMIC — penilaian naik, tetap donor-only
Temuan investigator sesi ini (file laporan tidak tertulis):
- VUFS12 1,2 V terbukti di sub-PMIC I2C kelas MT6360, bukan
  MT6359, tidak terjangkau cmd 0xc7. Pertanyaan VCCQ tertutup.
  Rail penentu VEMC (kandidat VCC), VUFS 1,8 V pendukung.
- pmic_init_setting tidak menulis EN rail mana pun: clear host
  tidak ditimpa firmware selama PMIC tidak re-sequence.
- Persistensi dinilai ulang: reset biasa 20–35% bertahan;
  dengan gerbang reset ke PMIC ditutup host 55–70% bertahan.
  Gabungan sampai BROM cmd-enabled 8–18% (di atas panel
  1–7%, di bawah tepi atas investigator lama), efuse bit8
  pengali terbesar yang tak terukur.
- Vonis: layak donor sacrificial saja, tidak layak unit brick
  (jalur preloader 0x2000 unit brick aset terakhir, risiko
  korupsi FTL). Pertanyaan termurah + kriteria tinggalkan per
  gerbang ada di handoff investigator; prosedur operasional
  tidak ditulis ulang di sini.

### 2. TXWIN — BELUM TUNTAS
brutal6-txwin.md berhenti di kerangka; identifikasi final
global EP0..TX, konsumen pointer, rantai endgame, dan
rancangan uji donor tidak dihasilkan putaran ini. Vonis lama
berdiri: primitif tulis pre-auth hidup, EP0 +0x424 terjangkau,
TX +0x964 butuh paket 4/5 hardware.

### Panel — BELUM TUNTAS
Ping semua hidup (DeepSeek 677 token ping; OpenRouter ultra
404, cadangan lightning hidup). Putaran 1 mentah tersimpan di
panel6-raw/ untuk Gemini, Groq GPT-OSS + Qwen, OpenRouter
cadangan; DeepSeek putaran 1 kosong (503 upstream). Debat
silang + verifikasi klaim TIDAK jalan, usul mentah tidak
disintesis sebagai vonis. Konsensus ±1% tetap warisan brutal4.

## Pengecualian 99% eksplisit
- TXWIN sudut 2 dan panel belum tuntas (di atas).
- Rail UFS tanpa file laporan sudut; ringkasan dari handoff.
- Build/data unit brick nol; log Phoenix, capture, keadaan HP
  sesudah Phoenix gagal belum diketahui; keterjangkauan LK,
  efuse bit8, hardware DMA/persistensi rail belum terukur.

## Langkah lapangan berikutnya
1. Bukti Phoenix gagal: error persis + capture ada/tidak +
   keadaan HP. Jangan jalankan Phoenix lagi sebelum terbaca.
2. Satu boot terencana cek LK sesuai brutal6-lk.md §3.
3. TXWIN + panel dituntaskan putaran berikutnya bila user gas.
4. Rail UFS donor sacrificial saja; pantau Oppo 21xx, Samsung
   ~Feb 2027, bulletin Jan 2027.
