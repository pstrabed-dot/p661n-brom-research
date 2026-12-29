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
- Capture Phoenix unit brick prioritas nomor satu, hasil belum
  diketahui.
