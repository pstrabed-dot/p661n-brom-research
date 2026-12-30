# Brutal61 — Emulasi level-handler EP0/bulk: uji dinamis vonis bootstrap brutal23

Offline murni, scratch, tanpa perangkat. HP tidak disentuh, tidak
flash, tidak kirim/beli/login. Unit anonim. Bukan PoC: isi paket
nol/inert, tidak ada payload bernilai, tidak ada target
kontrol-aliran, tidak ada urutan paket untuk perangkat nyata.
Lanjutan yang disarankan brutal53 §terakhir: handler `0x2445C8` +
poll `0x24542C` + tty `0x245494` (+ poll-count `0x2456A8`)
dieksekusi berurutan dari binary acuan
`preloader_b_143_8ysh.img` sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(diverifikasi ulang sesi ini), VA = file + `0x1FFF10`, Unicorn
2.1.4 Thumb (scratch `brutal61-work/pylibs`, dihapus sesudah uji;
reproduksi: `uv pip install --target
brutal61-work/pylibs unicorn==2.1.4`).

## Vonis

**Vonis bootstrap brutal23 terkonfirmasi secara eksekusi, bukan
hanya disassembly.** Pada semua state yang tercapai dari kode
terbaca, offset RX tidak pernah bertahan antar-putaran: pasca-
configured konsumen tty/poll-count menyalin 512 B ke ring lalu
menolkan offset tiap putaran (DMA selalu terprogram ke `data+0x0`),
dan pra-configured handler tidak pernah menemukan endpoint bulk
(DMA tidak pernah terprogram). Akumulasi hanya muncul pada dua
kontrol yang sengaja melanggar gerbangnya — state preset
`configured=0`+`dev_count=4` (tidak tercapai: SET_CONFIGURATION
`0x2453EC` menyetel keduanya bersama) dan stub count EP0 128 B
(melebihi maxpacket 64) — yang membuktikan gerbangnya adalah
kopling configured/count dan batas count, bukan handler-nya.
Peluang rantai TXWIN: **tidak naik**; sisa penentu tetap perilaku
HW di brutal23 §5 (count/FIFO/IRQ di luar kode), yang emulasi ini
stub, bukan uji.

## Stub/asumsi yang dinyatakan (bukan bukti perangkat)

- IRQ snapshot (INTRIN `0x11200002`/INTROUTE `0x11200004`/INTRUSB
  `0x1120000A`), CSR OUT/EP0 bit0=1, dan count register ditulis
  harness tiap putaran = asumsi "satu paket tiba per putaran".
- DMA: bit0 trigger di-clear harness (model DMA selesai); salin
  DMA tidak diemulasi, hanya alamat tujuan terprogram dicatat
  (code-hook di `0x2442BE`). Byte mendarat sejauh count tetap
  klaim HW.
- State runtime (URB RX/EP0/TX, ep-array `0x276254`, device
  `0x276790`, configured `0x2762C4`, ring RX `0x276778`, state
  EP0) dibangun harness meniru hasil usb_init/SET_CONFIGURATION
  menurut brutal23; usb_init sendiri tidak dieksekusi.
- Fungsi log `0x23A48C`/`0x23A3D6` di-skip (UART tidak
  dimodelkan). Skenario B2 menguras ring antar-putaran sebagai
  asumsi konsumen sync dinyatakan eksplisit.
- Artefak emulator ditemukan dan dihindari: `UC_HOOK_MEM_WRITE`
  merusak blok IT Thumb di loop salin EP0 pada Unicorn 2.1.4
  (repro minimal: hook mem-write saja → `UC_ERR_INSN_INVALID`
  di `0x24430C`; tanpa hook jalan). Bukan perilaku kode acuan.

## Hasil persis (harness `brutal61-work/harness_handler.py`
sha256 `6576958cf1b75e494b707187cd2500dde8d8f1beacfa2ed564477ba3469da3e8`,
keluaran `brutal61-work/hasil-harness.txt` sha256
`f2490b57f7662bec2027c2d2bf8f777495b927c082b5437e8c22b3a5d6c53c6c`, exit 0)

| Skenario | State | Hasil eksekusi |
|---|---|---|
| A. tty ×6 bulk512 | configured=1, dev_count=4 | tiap putaran DMA `data+0x0`, `ring_put_len=[512]`, offset sesudah `0x0`; akhir `0x0`, handler 6× |
| B1. poll-count ×4, ring tak dikuras | configured=1, dev_count=4 | putaran1 sama seperti A; putaran2–4 DMA `-`, handler total 1× (gerbang ring count `≥0x200` melewati poll+Konsumen = macet, bukan akumulasi) |
| B2. poll-count ×4, ring dikuras (asumsi) | configured=1, dev_count=4 | tiap putaran DMA `data+0x0`, ring_put 512, offset `0x0` |
| C. poll saja ×6 bulk512 (enumerasi) | configured=0, dev_count=1 | handler 6×, DMA tidak pernah terprogram, offset tetap `0x0` (find_ep tak menemukan bulk) |
| D. KONTROL tty ×3 bulk512 | preset configured=0, dev_count=4 | offset `0x200→0x400→0x600`, DMA `data+0x0/+0x200/+0x400` melewati cap `0x400` — akumulasi hanya bila kopling configured/count diputus preset, state tak tercapai dari kode terbaca |
| E1. EP0 state=1 preset, data-OUT 64 lalu SETUP 8 nol | maxpacket | sesudah data-OUT offset EP0 `0x40`, state→0; SETUP menolkan offset lalu offset `0x8`, state 0 |
| E2. KONTROL EP0 state=1, count stub 128 ×2 | count > maxpacket | offset `0x80→0x100`, state tetap 1 — akumulasi EP0 hanya bila HW memberi count >64, persis pengecualian brutal23 §5 |

## Koreksi kecil dari eksekusi

Alamat variabel state EP0 yang dibaca handler adalah
**`0x2759E4`** (register `sl` handler saat eksekusi; preset di
sana mengendalikan cabang SETUP/data-OUT), bukan `0x2694F0`
seperti tertulis di brutal23 §1. `0x2759E4` berada tepat di bawah
struct RX `0x2759EC`, jadi di luar jalur overflow maju; vonis
brutal23 tidak berubah, hanya label alamatnya yang dikoreksi.

## Bacaan jujur + keyakinan

- Yang naik tingkat buktinya: urutan poll→handler→konsumen→reset
  offset, gerbang find_ep pra-configured, gerbang ring
  poll-count, dan reset state/offset EP0 sekarang terkonfirmasi
  **eksekusi** fungsi acuan berurutan, melengkapi brutal53 yang
  baru level-fungsi RX terisolasi. Keyakinan tinggi untuk
  perilaku kode pada state yang dinyatakan.
- Yang tidak dibuktikan: kedatangan paket/IRQ nyata, FIFO/NAK
  menahan paket selama konsumen jalan, DMA benar-benar menyalin
  sejauh count, count register tidak melebihi maxpacket, dan
  tidak ada jalur IRQ di luar poll — semuanya stub/asumsi di
  atas, persis daftar pengecualian brutal23 §5. Emulasi
  berikutnya tidak menambah bukti tanpa model HW MUSB yang
  sesungguhnya; penentu berikutnya tetap bukti perangkat
  (donor/capture) atau permukaan lain di luar TXWIN.
- Dampak ledger: gerbang akumulasi TXWIN tetap tertutup di kode
  acuan, sekarang dua lapis bukti (disassembly brutal23 +
  eksekusi brutal61). Kontrol D/E2 menunjukkan dengan tepat
  asumsi HW/state apa yang harus patah agar gerbang terbuka —
  keduanya di luar kode terbaca.
