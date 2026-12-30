# Brutal91 — Gali lebih dalam TXWIN/EP0: koreksi timing 8 detik, tembok akumulasi tetap, ΔU 0 — 30 Des 2026

Offline, tanpa PoC, tanpa sentuh perangkat. Enam sudut:
A DMA/timing/EP, B kontrol aliran, C storage/boot,
D emulasi/fuzz inert, E diff/platform, F panel semua AI.

## Vonis

**Mentok, ΔU eksak 0,00pp.** U kontinuitas tetap
0,6176377227799%, plafon S_b=1 5,2048781706700%, jarak
ke 60% 59,382pp/54,795pp. Satu koreksi material peta,
bukan massa: jendela pra-handshake EP0 **8000 ms**
enumerasi (`0x227F20`, sb=0x1F40), bukan 2500 ms;
2500 ms adalah jendela sync 0xa0 sesudah configured
yang berkonsumen. Stub `0x235A30` return 0 mematikan
jalur timeout-tak-hingga.

## Per gerbang

- **DMA**: HSDMA Mentor per-paket (bukan QMU di
  preloader), DMA_ADDR 0x11200208, count 0x1120020C,
  kontrol (ep<<4)|0x601, BUSERR tak dicek, offset+=count
  tanpa cap 0x400. Tidak ada batas hardware 0x400.
  Gerbang pengikat = akumulasi offset, tertutup kode
  semua fase: pra-config ep1 tak dibaca (FIFO baru
  diprogram SET_CONFIGURATION 0x244C48), pasca-config
  konsumen menolkan offset tiap paket, reset tidak
  menolkan offset/configured, nol deconfigure.
  Sisa pengecualian hardware donor-only: RXCOUNT >
  maxpacket, FIFO >1 paket per DMA, handler luar poll.
- **EP0**: offset reset tiap SETUP (0x24468A), data-OUT
  ≤64B/transaksi; state bertahan mensyaratkan paket
  >64B yang maxpacket EP0 tak berikan. Model inert D:
  2×512 = cap persis, byte OOB pertama = byte pertama
  paket ketiga; satu konsumen di antara paket menghapus
  progres (262.144 urutan exhaustif, 0 pelanggaran).
  Dispatcher pra-handshake hanya EP0 standard
  {0,1,5,6,8,9,10}+CDC {0x20–0x23}, vendor 0/256.
- **Kontrol aliran**: target EP0 terbaik seccfg-pointer
  0x2769D0 (gerbang verifikasi bersih, jendela panjang),
  flag DA 0x272158 bersyarat residensi image, konteks
  recv self-limiting, picachu mati dua arah. Semua
  kondisional-HW di hulu akumulasi; target hilir tidak
  mengangkatnya. A tetap 0,0005 placeholder. DA1
  garpu-b B tetap 0,14025, sisa event E2/E3/E4/E8/E11/
  E14/E18, QMU donor-only.
- **Storage/boot**: kontrol preloader ≠ storage/SLA;
  kontrol DA1 = stack storage hidup tanpa otorisasi
  kedua; DA2 registry hanya lewat SLA. img_auth
  preloader, AVB LK, ARB OTP, RPMB WP, slot misc tetap
  penuh. Kelas boot sah W* tidak berubah; kontrol
  mengubah siapa menulis, bukan apa yang sah.
- **Emulasi/fuzz**: nol kelas divergensi baru; tiga
  premis tak terputuskan model (layout adjacency,
  gerbang ring, sumber baca SETUP) = audit/donor.
- **Diff/platform**: hash semua cocok ledger, nol clamp
  baru Samsung A146P, ALPS11059162/CVE string 0/0,
  TXWIN repo tetap 7 commit, bulletin Jan 2027 404,
  UMT v3.2 test-point+dongle berbayar Oppo saja, nol
  log pid_0003 Transsion MT6833.
- **Panel91**: DeepSeek/Gemini/Groq×2/OpenHands/
  MiniMax Δ0; OpenRouter 429, NVIDIA bergiliran
  410 EOL/timeout (raw tersimpan), Horde bobot nol.
  R2: klaim dwell/konsumen-tak-langsung/re-entry gugur.
  Qwen web + DeepSeek web prompt siap, parent jalankan.

## Sisa diskriminator

Tetap fakta lapangan/donor brutal89 §3: tiga fakta sesi
Phoenix (capture, error persis, keadaan unit), sampel
preloader pasca-19-Feb-2025, boot LK read-only, donor
QMU/S_b. Bedah offline TXWIN/EP0 habis di lapis ini.

Laporan sudut: brutal91-dma-timing-ep.md,
brutal91-kontrol-aliran.md, brutal91-storage-boot.md,
brutal91-emulasi-fuzz.md (+brutal91-work/),
brutal91-diff-platform.md, brutal91-panel.md
(+panel91-raw/ 86 file).
