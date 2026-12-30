# Manifest ringkas brutal18–61 — 30 Des 2026

Inventaris laporan putaran 18–61 di folder ini
(`reports/2026-12-29/`). Unit brick anonim; binary
firmware tidak masuk repo (hash + metadata saja);
transkrip mentah panel (`panel*-raw/`, termasuk
`panel51-raw/`, `panel52-raw/`, `panel61-raw/`) dan raw katalog NVIDIA
dikecualikan dari repo — yang masuk hanya laporan
panel + manifest anggota bila ada. Harness emulasi/
fuzz (brutal53/54) dan binary bahan (brutal55/56)
juga dikecualikan, laporan saja yang masuk.
Putaran 50: investigator efuse gagal file
kebijakan, hanya laporan platform yang ada (gap
bedah 50 tercatat, tidak dikarang). Putaran 51
lengkap (hacc + panel + platform + manifest51).
Putaran 52: rominfo + panel akselerator brutal52–59
+ manifest52 + platform. Putaran 53–59: laporan
tunggal per putaran (emulasi EP0, fuzz dispatcher,
DA varian, firmware MT6833, log teknisi, hunt
BootROM, paket lapangan). Putaran 61: emulasi
level-handler EP0/bulk (harness dikecualikan). Tambahan di luar nomor putaran:
`nvidia-katalog-teruji.md` (5/28 model jalan chat,
raw per model dikecualikan). Putaran 60: gap —
investigator gagal file kebijakan, belum ada
laporan putaran 60.

| Putaran | Berkas di repo |
|---|---|
| 18 | `brutal18-avb-lk.md`, `brutal18-bcb-bootctrl.md`, `brutal18-init-fsmgr.md`, `brutal18-panel.md`, `brutal18-platform.md` |
| 19 | `brutal19-da1-da2-sisa.md`, `brutal19-lateral.md`, `brutal19-panel.md`, `brutal19-platform.md`, `brutal19-recovery-vendor.md`, `brutal19-seclib-asn1.md` |
| 20 | `brutal20-hwinit-konsumen.md`, `brutal20-lk-sisa.md`, `brutal20-panel.md`, `brutal20-platform.md`, `brutal20-seclib-isi.md`, `brutal20-txwin-endgame.md` |
| 21 | `brutal21-da-generasi.md`, `brutal21-kernel-modul.md`, `brutal21-panel.md`, `brutal21-platform.md`, `brutal21-preloader-dispatcher.md`, `brutal21-txwin-verifikasi.md` |
| 22 | `brutal22-agent-team.md`, `brutal22-ep0-leak.md`, `brutal22-k1k2-oracle.md`, `brutal22-kernel-usb.md`, `brutal22-panel.md`, `brutal22-platform.md` |
| 23 | `brutal23-panel.md`, `brutal23-platform.md`, `brutal23-rs4-mt6768.md`, `brutal23-txwin-perantara.md` |
| 24 | `brutal24-otg-host.md`, `brutal24-panel.md`, `brutal24-platform.md`, `brutal24-wrap-gerbang.md` |
| 25 | `brutal25-atag-boot.md`, `brutal25-panel.md`, `brutal25-platform.md`, `brutal25-qmu-decerr.md` |
| 26 | `brutal26-da2-sisa.md`, `brutal26-emsg-replay.md`, `brutal26-panel.md`, `brutal26-platform.md` |
| 27 | `brutal27-da1-dispatcher.md`, `brutal27-lk-dump.md`, `brutal27-panel.md`, `brutal27-platform.md` |
| 28 | `brutal28-panel.md`, `brutal28-platform.md`, `brutal28-preloader-build.md`, `brutal28-recovery-state.md` |
| 29 | `brutal29-da-generasi-diff.md`, `brutal29-panel.md`, `brutal29-platform.md`, `brutal29-samsung-dispatcher.md` |
| 30 | `brutal30-adbd-recovery.md`, `brutal30-panel.md`, `brutal30-platform.md` |
| 31 | `brutal31-da1-transport.md`, `brutal31-panel.md`, `brutal31-platform.md` |
| 32 | `brutal32-panel.md`, `brutal32-panel32-manifest.md`, `brutal32-platform.md`, `brutal32-selinux-avtab.md` |
| 33 | `brutal33-bahan-baru.md`, `brutal33-panel.md`, `brutal33-panel33-manifest.md`, `brutal33-platform.md` |
| 34 | `brutal34-ipc-x6711.md`, `brutal34-panel.md`, `brutal34-panel34-manifest.md`, `brutal34-platform.md` |
| 35 | `brutal35-panel.md`, `brutal35-panel35-manifest.md`, `brutal35-platform.md`, `brutal35-qmu-publik.md` |
| 36 | `brutal36-panel.md`, `brutal36-panel36-manifest.md`, `brutal36-platform.md`, `brutal36-qmu-handler.md` |
| 37 | `brutal37-expdb.md`, `brutal37-panel.md`, `brutal37-panel37-manifest.md`, `brutal37-platform.md` |
| 38 | `brutal38-panel.md`, `brutal38-panel38-manifest.md`, `brutal38-platform.md`, `brutal38-seccfg.md` |
| 39 | `brutal39-ledger-audit.md`, `brutal39-panel.md`, `brutal39-panel39-manifest.md`, `brutal39-platform.md` |
| 40 | `brutal40-da1-init.md`, `brutal40-panel.md`, `brutal40-panel40-manifest.md`, `brutal40-platform.md` |
| 41 | `brutal41-bootarg.md`, `brutal41-panel.md`, `brutal41-panel41-manifest.md`, `brutal41-platform.md` |
| 42 | `brutal42-panel.md`, `brutal42-panel42-manifest.md`, `brutal42-platform.md`, `brutal42-ufs-init.md` |
| 43 | `brutal43-panel.md`, `brutal43-panel43-manifest.md`, `brutal43-platform.md`, `brutal43-ufs-configure.md` |
| 44 | `brutal44-daun-init.md`, `brutal44-panel.md`, `brutal44-panel44-manifest.md`, `brutal44-platform.md` |
| 45 | `brutal45-panel.md`, `brutal45-panel45-manifest.md`, `brutal45-platform-init.md`, `brutal45-platform.md` |
| 46 | `brutal46-panel.md`, `brutal46-panel46-manifest.md`, `brutal46-platform.md`, `brutal46-rpmb.md` |
| 47 | `brutal47-logfield.md`, `brutal47-panel.md`, `brutal47-panel47-manifest.md`, `brutal47-platform.md` |
| 48 | `brutal48-da2-init.md`, `brutal48-panel.md`, `brutal48-panel48-manifest.md`, `brutal48-platform.md` |
| 49 | `brutal49-da-version.md`, `brutal49-panel.md`, `brutal49-panel49-manifest.md`, `brutal49-platform.md` |
| 50 | `brutal50-platform.md` (investigator efuse gagal file kebijakan; platform saja, gap bedah 50 tercatat) |
| 51 | `brutal51-hacc.md`, `brutal51-panel.md`, `brutal51-panel51-manifest.md`, `brutal51-platform.md` |
| 52 | `brutal52-panel.md`, `brutal52-panel52-manifest.md`, `brutal52-platform.md`, `brutal52-rominfo.md` |
| 53 | `brutal53-emulasi-ep0.md` (harness/binary dikecualikan) |
| 54 | `brutal54-fuzz-dispatcher.md` (harness dikecualikan) |
| 55 | `brutal55-da-varian.md` (binary dikecualikan) |
| 56 | `brutal56-fw-mt6833.md` (binary dikecualikan) |
| 57 | `brutal57-log-teknisi.md` |
| 58 | `brutal58-bootrom-hunt.md` |
| 59 | `brutal59-paket-lapangan.md` |
| 60 | gap — investigator gagal file kebijakan, belum ada laporan putaran 60 |
| 61 | `brutal61-emulasi-handler.md` (harness dikecualikan) |

Manifest anggota panel terpisah tersedia untuk
putaran 32–49, 51, dan 52 (`brutalNN-panelNN-manifest.md`);
putaran 18–31 bukti anggota diringkas di laporan panel
masing-masing; putaran 50 dan 53–61 tanpa panel
(panel52 = panel akselerator atas brutal52–59;
Qwen/DeepSeek web belum ada jawaban, file error
di manifest52, suara tidak dikarang).
Gap bedah putaran 50 (efuse) dan putaran 60
(investigator gagal file kebijakan) tercatat, belum
ada laporan. Free unbrick BELUM tercapai per
brutal61; target kemungkinan free unbrick ≥60%
belum tercapai. Angka berdiri: K 14,07%, U 0,62%,
p(sesi) 0,94, Δ0 (panel52 + emulasi61 tidak
menggeser angka).
