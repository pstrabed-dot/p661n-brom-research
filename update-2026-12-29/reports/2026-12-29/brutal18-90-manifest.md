# Manifest ringkas brutal18–90 final — 30 Des 2026

Inventaris laporan putaran 18–90 di folder ini
(`reports/2026-12-29/`), pengganti inventaris 18–89
(berkas manifest lama tetap di repo). Unit brick
anonim; binary firmware tidak masuk repo (hash +
metadata saja); transkrip mentah panel
(`panel*-raw/`) dan raw katalog NVIDIA dikecualikan
dari repo — yang masuk hanya laporan panel +
manifest anggota ringkas bila ada. Harness
emulasi/fuzz dan binary bahan juga dikecualikan,
laporan saja yang masuk.

Gap tercatat, tidak dikarang: putaran 50
investigator efuse gagal file kebijakan (platform
saja); putaran 60 investigator gagal file kebijakan
(belum ada laporan); putaran 64, 67–70, 72–78, 80–89
tanpa panel (69–70, 72–78, 80–89 audit/sintesis/
platform/paket, bukan panel; panel79 keputusan event
0,85 brutal72–79; panel71 keputusan garpu pembukuan
brutal67–71; panel90 keputusan mentok offline
brutal80–90). Putaran 90 final: platform + panel +
manifest anggota ringkas masuk staging ini.
Manifest anggota tersedia untuk putaran 32–49, 51,
52, 61, 62, 63, 65, 66, 71, 79, 90
(`brutalNN-panelNN-manifest.md`); putaran 18–31
bukti anggota diringkas di laporan panel masing-masing.

Penentu brutal64–68: audit penentu 60% (64),
jembatan S_DA + panel65 (65), rubrik Q_DA + panel66
(66), skor rubrik atas inventaris image (67), audit
dekomposisi B (68). Putaran 69–90: S_DA garpu-b,
audit non-DA, ledger jujur + panel71 (garpu-b
terkunci, titik kontinuitas berlabel placeholder),
daftar event 0,85, DEVAPC/abort, carveout DRAM,
EMI MPU, peta slave gap + platform, penghuni SRAM
0x110000 (E7 tertutup), TTBR/TLB/MMU (E15 tertutup
sebagai event mandiri, E9 menyusut kondisional),
koherensi/stream (E12/E13 tertutup sebagai event
mandiri rezim B, E14 terbuka), sintesis sisa event
0,85 (tujuh kelas terbuka E2/E3/E4/E8/E11/E14/E18),
persempitan E3/E4/E11 (menyempit, tak tertutup penuh),
paket donor + platform (nol material baru sejak
brutal76), audit kelengkapan 18–82 (offline mentok
untuk vonis ≥60%, belum mentok kebersihan ledger),
korpus publik bertanggal era g (25 build/5 model,
kelas bukti g tidak berubah), DTS/TRM (E8/E11
menyempit, E18 terkupas sebagian, tak tertutup),
dokumen servis publik + penyebut closure per binary
(L tetap, closure LK 15,96% paling bersih),
sertifikat formal dispatcher/registry + fuzz
diferensial parser antar-generasi (bersyarat premis
transkripsi, nol divergensi baru), fuzz diferensial
parser cert/seccfg/GPT antar-implementasi (persis
divergensi ledger, GPT storage-trusted), sintesis
mentok (semua sudut offline brutal83 tertutup/
dikerjakan, sisa hanya fakta lapangan/donor),
panel79 event 0,85 (penutupan 73–79 sah parsial/
mekanisme, 0,85 tetap tak teridentifikasi, Δ0),
platform90 (nol material baru sejak brutal82),
panel90 mentok offline (mentok untuk gerbang
U≥60% sah 11/11 suara berhasil Δ0; "mentok penuh/
absolut" terlalu kuat, ledger belum bersih,
sudut terlewat pengubah keputusan nol).
Angka berdiri sesudah 90: **U kontinuitas
0.6176377227799%**, Δ0; sensitivitas S_b plafon
5.2048781706700% pada S_b=1; target kemungkinan
free unbrick ≥60% **belum tercapai**.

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
| 53 | `brutal53-emulasi-ep0.md` |
| 54 | `brutal54-fuzz-dispatcher.md` |
| 55 | `brutal55-da-varian.md` |
| 56 | `brutal56-fw-mt6833.md` |
| 57 | `brutal57-log-teknisi.md` |
| 58 | `brutal58-bootrom-hunt.md` |
| 59 | `brutal59-paket-lapangan.md` |
| 60 | gap — investigator gagal file kebijakan, belum ada laporan putaran 60 |
| 61 | `brutal61-emulasi-handler.md`, `brutal61-panel.md`, `brutal61-panel61-manifest.md`, `brutal61-platform.md` |
| 62 | `brutal62-panel.md`, `brutal62-panel62-manifest.md`, `brutal62-platform.md`, `brutal62-x6711-retry.md` |
| 63 | `brutal63-panel.md`, `brutal63-panel63-manifest.md`, `brutal63-platform.md`, `brutal63-preloader-pasca2025.md` |
| 64 | `brutal64-penentu60.md`, `brutal64-platform.md` (tanpa panel) |
| 65 | `brutal65-jembatan-sda.md`, `brutal65-panel.md`, `brutal65-panel65-manifest.md` |
| 66 | `brutal66-panel.md`, `brutal66-panel66-manifest.md`, `brutal66-platform.md`, `brutal66-rubrik-qda.md` |
| 67 | `brutal67-rubrik-skor.md` (tanpa panel) |
| 68 | `brutal68-audit-b.md` (tanpa panel) |

| 69 | `brutal69-sda-garpu-b.md` (tanpa panel) |
| 70 | `brutal70-audit-non-da.md` (tanpa panel) |
| 71 | `brutal71-ledger-jujur.md`, `brutal71-panel.md`, `brutal71-panel71-manifest.md` |
| 72 | `brutal72-event-085.md` (tanpa panel) |
| 73 | `brutal73-devapc-abort.md` (tanpa panel) |
| 74 | `brutal74-dram-carveout.md` (tanpa panel) |
| 75 | `brutal75-emi-mpu.md` (tanpa panel) |
| 76 | `brutal76-gap-slave.md`, `brutal76-platform.md` (tanpa panel) |
| 77 | `brutal77-sram-110000.md` (tanpa panel) |
| 78 | `brutal78-ttbr-tlb.md` (tanpa panel) |
| 79 | `brutal79-koherensi-stream.md`, `brutal79-panel.md`, `brutal79-panel79-manifest.md` |
| 80 | `brutal80-sisa-event.md` (tanpa panel) |
| 81 | `brutal81-e3-e4-e11.md` (tanpa panel) |
| 82 | `brutal82-paket-donor.md`, `brutal82-platform.md` (tanpa panel) |
| 83 | `brutal83-audit-lengkap.md` (tanpa panel) |
| 84 | `brutal84-korpus-era-g.md` (tanpa panel) |
| 85 | `brutal85-dts-trm.md` (tanpa panel) |
| 86 | `brutal86-servis-closure.md` (tanpa panel) |
| 87 | `brutal87-formal-model.md` (tanpa panel) |
| 88 | `brutal88-parser-diferensial.md` (tanpa panel) |
| 89 | `brutal89-sintesis-mentok.md` (tanpa panel) |
| 90 | `brutal90-panel.md`, `brutal90-panel90-manifest.md`, `brutal90-platform.md` |

Tambahan di luar nomor putaran:
`nvidia-katalog-teruji.md` (raw per model
dikecualikan). Free unbrick BELUM tercapai per
brutal90-panel + brutal90-platform; riset offline
mentok untuk gerbang ≥60% (bukan mentok absolut,
bukan ledger bersih); U kontinuitas
0.6176377227799%, Δ0, sensitivitas S_b plafon
5.2048781706700% pada S_b=1, jarak ke 60%
59.3823622772201pp / 54.79512182933pp di plafon,
target ≥60% belum tercapai.
