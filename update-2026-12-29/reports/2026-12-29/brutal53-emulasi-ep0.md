# Brutal53 — Emulasi preloader/DA offline untuk rantai EP0/TXWIN: kelayakan + harness primitif alamat

Offline murni, tanpa perangkat. HP tidak disentuh, tidak flash, tidak
kirim/beli/login. Unit brick anonim. Bukan PoC: tidak ada payload
bernilai, tidak ada target kontrol-aliran, tidak ada urutan paket host;
marker inert `0xAA` hanya penanda alamat tujuan salin.
Bahan: `preloader_b_143_8ysh.img` sha256
`44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9`
(diverifikasi ulang sesi ini, salinan `rea-cases/mcupm-p661n/work/preloader_b.img`),
VA = file + `0x1FFF10`, Thumb-2. Laporan dibaca sesi ini: `audit-txwin`,
`brutal7-txwin`, `brutal17-txwin-paket6-peta`, `brutal20-txwin-endgame`,
`brutal21-txwin-verifikasi`, `brutal22-ep0-leak`, `brutal23-txwin-perantara`,
`txwin-layout-ram`, `brutal4-global-txwin`, `brutal6-txwin`.

## Vonis

1. **Unicorn level-fungsi: FEASIBLE dan sudah jalan sesi ini.**
   Fungsi RX `0x244288` dieksekusi apa adanya dari binary acuan di
   Unicorn 2.1.4 (Thumb), SRAM+MMIO dipetakan, tiga URB di alamat RAM
   aslinya. Hasil mengonfirmasi eksekusi (bukan hanya baca kode):
   alamat DMA bulk = `data+offset` tanpa clamp kapasitas `0x400`,
   offset bertambah count sesudahnya; salin CPU EP0 menulis marker
   penuh di `data+0x400` (di luar cap) bila offset di-preset segitu.
2. **Yang dibuktikan emulasi hanya aritmetika alamat fungsi terisolasi.**
   Offset di-preset harness; harness TIDAK membuktikan offset itu
   tercapai antar-paket di aliran nyata. Justru brutal23 membuktikan
   di kode akumulasi bulk tertutup konsumen tty/poll-count dan
   akumulasi EP0 tertutup reset SETUP — emulasi fungsi ini tidak
   membantah itu, dan tidak bisa: penentu sisanya (DMA HW benar-benar
   menyalin sejauh count, perilaku FIFO, interleaving poll/konsumen,
   timing enumerasi) adalah perilaku hardware yang di harness ini
   di-stub, bukan diuji.
3. **Qiling: tidak layak untuk target ini, tidak dipasang.**
   Qiling adalah emulasi level-OS (rootfs Linux/Windows/UEFI, syscall/
   loader); preloader bare-metal tidak punya OS/loader/syscall, jadi
   seluruh model MUSB/DMA/FIFO tetap harus ditulis sendiri di atas
   Unicorn yang sama — Qiling hanya menambah lapisan. Bukti sesi ini:
   tidak terpasang di VM; `uv pip install --dry-run qiling` me-resolve
   qiling 1.4.6 + belasan dependensi (pyfiglet, urwid, questionary,
   zope, …) tanpa satu pun model MT6833/MUSB. Unicorn sendiri juga
   awalnya tidak terpasang; dipasang sesi ini ke scratch saja
   (`uv pip install --target brutal53-work/pylibs unicorn==2.1.4`,
   56 MB, dihapus sesudah uji; perintah di atas untuk reproduksi).
4. **Emulasi DA tidak menguji rantai EP0/TXWIN.** Bahan lokal
   `MTK_DA_V5.bin` (22 MB) / `MTK_DA_V6.bin` (13 MB) adalah kontainer
   `MTK_DOWNLOAD_AGENT` multi-chip (header diverifikasi sesi ini;
   string `MT6833` muncul 2× di V5). DA berjalan sesudah handshake
   preloader selesai dan DA dimuat; jendela EP0/TXWIN ada di fase
   preloader sebelum itu. Mengemulasi DA (yang butuh ekstrak entri
   chip yang benar, alamat muat, EMI/DRAM, transport USB, rantai
   SLA-nya sendiri) menjawab pertanyaan lain, bukan gerbang ini.
5. **Emulasi boot preloader penuh: tidak feasible secara praktis di
   sini.** Entry mengasumsikan handoff BootROM dan memolling
   PMIC/clock/EMI/UFS/USB-PHY; tanpa model MMIO MT6833, eksekusi akan
   berhenti di poll pertama yang tidak dimodelkan — persis yang
   terlihat di harness kecil ini: tanpa stub "DMA selesai", fungsi RX
   bulk berputar selamanya di poll `0x2442D8` menunggu bit0 trigger
   clear. Tiap stub adalah asumsi HW; boot penuh = ratusan asumsi
   seperti itu, hasilnya membuktikan asumsi, bukan perangkat.

## Harness (bukti file)

`brutal53-work/harness_ep0_addr.py` (sha256
`2143b7a3d9e016f0ec0a903c2693eb3abe6374a3cad8c80d20d83f3d8791661b`),
keluaran `brutal53-work/hasil-harness.txt` (sha256
`6b73bce37144446d357448c1232702eb62e099ba22b9d53bcc0ce209c41efb76`),
exit 0, jalan dengan `~/tools/pytools/bin/python` (Capstone ada di
sana; Unicorn dari `pylibs/` scratch). Pemetaan: SRAM
`0x1F0000..0x280000` isi image di VA aslinya, MMIO `0x11200000`,
URB RX `0x2759EC` / EP0 `0x275E1C` / TX `0x27635C` (field
`+0x10`=data, `+0x14`=cap `0x400`, `+0x18`=offset preset), global
pointer EP0 `[0x2759D8]=0x275E1C`. Stub HW eksplisit: count register
diisi harness; bit0 trigger DMA di-clear saat poll (model "DMA
selesai"); FIFO EP0 berisi `0xAA` berulang.

Hasil persis:

```
== A. Jalur bulk OUT (DMA): alamat terprogram, salin = HW (tidak diemulasi)
preset_offset=0x0000 count_reg=512 ret=512 DMA_dest=0x275a08 (data+0x0, cap=0x400) DMA_count=512 offset_sesudah=0x200
preset_offset=0x0200 count_reg=512 ret=512 DMA_dest=0x275c08 (data+0x200, cap=0x400) DMA_count=512 offset_sesudah=0x400
preset_offset=0x0400 count_reg=512 ret=512 DMA_dest=0x275e08 (data+0x400, cap=0x400) DMA_count=512 offset_sesudah=0x600
preset_offset=0x0600 count_reg=512 ret=512 DMA_dest=0x276008 (data+0x600, cap=0x400) DMA_count=512 offset_sesudah=0x800
== B. Jalur EP0 (salin CPU dari FIFO): marker inert 0xAA, count=64
preset_offset=0x0000 ret=64 dest=0x275e38 marker_AA=64/64 offset_sesudah=0x40
preset_offset=0x0400 ret=64 dest=0x276238 marker_AA=64/64 offset_sesudah=0x440
== C. Kontrol: cap field dibaca fungsi? cap diubah 0x10, preset 0x400
cap=0x10 preset=0x400 DMA_dest=0x275e08 (data+0x400) -> cap tidak meng-clamp
```

Bacaan jujur per jalur:

- **Bulk:** yang terbukti adalah CPU memprogram DMA ke
  `data+offset` dengan count register apa adanya, cap tidak dibaca
  sebagai clamp (kontrol C: cap `0x10` tidak mengubah tujuan), dan
  offset += count. Salinnya sendiri dilakukan DMA hardware — di
  emulasi tidak terjadi, jadi "byte benar-benar mendarat sejauh itu"
  tetap klaim HW, bukan hasil harness.
- **EP0:** salin CPU benar-benar dieksekusi: 64/64 marker mendarat di
  `0x276238` (= data EP0 + `0x400`, persis akhir cap) dan offset
  menjadi `0x440`. Ini membuktikan rutin salinnya tidak meng-clamp;
  tidak membuktikan state offset `0x400` tercapai lewat SETUP/data-OUT
  nyata (brutal23: SETUP menolkan offset, data-OUT ≤64 B menutup
  state).

## Nilai untuk ledger + langkah offline berikutnya yang masuk akal

- Naik satu tingkat bukti: cacat tanpa-clamp sekarang terkonfirmasi
  **eksekusi** fungsi acuan, bukan hanya disassembly. Vonis rantai
  tidak berubah: gerbang akumulasi (brutal23) dan perilaku HW tetap
  penentu, keduanya di luar jangkauan emulasi fungsi.
- Emulasi berikutnya yang benar-benar menambah bukti (offline,
  feasible dengan harness yang sama): level-handler — eksekusi
  handler `0x2445C8` + poll `0x24542C` + konsumen tty `0x245494`
  berurutan dengan register IRQ/CSR di-stub, untuk menguji di
  eksekusi apakah ada urutan state kode yang membiarkan offset RX
  bertahan antar-paket (menguji vonis bootstrap brutal23 secara
  dinamis, termasuk cabang configured/belum). Hasilnya tetap
  bersyarat stub CSR/IRQ = asumsi HW yang dinyatakan eksplisit.
- Yang tidak usah dikerjakan: Qiling, boot preloader penuh, emulasi
  DA untuk pertanyaan EP0 ini — ketiganya tidak menyentuh gerbang
  penentu dan hanya menumpuk asumsi stub.
