# Update 29 Desember 2026

Acuan terbaru repo ini. Baca `STATUS.md` dulu, lalu laporan di
`reports/2026-12-29/`. Folder `docs/` dan `reports/` di root adalah
arsip pra-28 Desember; sebagian kesimpulannya sudah digantikan
(terutama Stage 0/coherent restore gratis yang gugur).

Sorotan 29 Des 2026:
- TXWIN: cacat RX bulk USB preloader tanpa clamp 0x400 terbukti,
  layout RAM RX 0x2759ec / EP0 0x275e1c / TX 0x27635c, lead hidup
  nomor satu (audit-txwin.md, txwin-layout-ram.md).
- BOOT_MISC0 praktis mati dua gerbang (gerbang-rstcon-lk.md,
  brutal-bootmisc-permanent-disable.md).
- Diff preloader Samsung SM-A146P EZK1 vs P661N: nol bounds check
  baru, patch ALPS11059162 belum masuk build itu; belum ada firmware
  MT6833 pasca-patch publik (diff-preloader-samsung-p661n.md,
  pembanding-pasca-patch.md).
- Paket A siap lapangan di reports/2026-12-29/paket-a/.
- Brutal putaran 2–4 (brutal2-*.md, brutal3-*.md, brutal4-*.md):
  DA2-FIFO mati koreksi brutal3, TXWIN satu-satunya primitif
  pre-auth hidup (TX-redirect belum terbukti terjangkau), PMIC
  power-cycle hidup + rail UFS bersyarat lemah, LK fastboot
  bersyarat isi partisi (oem dump/set_active bila tercapai),
  permukaan baru N1–N6 bersyarat/mati, panel konsensus unbrick
  gratis ±1%, web nol material baru. Transkrip mentah panel
  dikecualikan dari repo.
- Capture Phoenix unit brick prioritas nomor satu, hasil belum
  diketahui.
- Brutal putaran 6 (brutal6-*.md): LK siap lapangan (tanda sah
  fastboot LK + getvar product=p661n_h334; koreksi dump raw
  chunk, misc+GPT di luar allowlist dump), pantau patch nol
  perubahan, rail UFS 8–18% donor-only (VUFS12 di sub-PMIC
  kelas MT6360, tanpa file laporan, vonis di sintesis gabungan),
  TXWIN + panel belum tuntas. Transkrip mentah panel6-raw
  dikecualikan dari repo.
