# brutal57 — Hunt log teknisi publik P661N/MT6833 (Phoenix/AMT/vendor, PID 0003/2000, SLA/DA error)

Tanggal cek: 30 Des 2026 ±13.33 WIB. Metode: browser.search (11 query) + Moli fetch primer
(Hovatek, Penumbra FAQ, Telegram Phoenix, board AMT mirror, PinoyTechnician; Martview+lore.kernel
gagal/kosong via Moli → turun kelas jadi snippet saja). Anonim publik, tanpa login/beli/kirim/sentuh HP.
Aturan: klaim tanpa log = GUGUR sebagai bukti (boleh dicatat sebagai klaim).

## Vonis ringkas
1. **Tidak ditemukan satu pun log publik Phoenix ATAU AMT pada P661N** — apalagi log PID_0003
   (BROM) sukses/gagal dengan error SLA/DA terbaca. Semua klaim "Phoenix support P661N / gratis /
   server selalu online" = changelog/komentar tanpa log → **GUGUR**.
2. Log P661N asli yang terverifikasi primer hanya dua: (a) Hovatek — error DA/SLA beruntun di
   preloader; (b) UnlockTool — PRELOADER 0E8D:2000 → META 0E8D:2007, FRP done, BUKAN BROM/flash.
3. AMT Transsion MTK Auth = **Offline** per board mirror dicek Moli 30 Des 2026 06:13 UTC
   (mirror, bukan situs resmi — label jujur). Konsisten dgn screenshot FB teknisi P55 5G
   "Fail / Server Offline". Jangan beli kredit AMT untuk jalur ini sekarang.
4. MT6833 tidak seragam: log XDA perangkat lain menunjukkan SLA False/DAA True dan SLA True/DAA
   True pada chip sama → target-config per OEM/firmware. **Tidak ada log target-config P661N
   publik**; jangan pinjam vonis chip dari Infinix/Xiaomi/Motorola.

## Log terverifikasi primer (Moli fetch langsung)

### A. Hovatek — P661N bootloop Red State, DA/SLA error (7 Feb 2025)
URL: https://www.hovatek.com/forum/thread-48005.html
- MiFlashPro/SPFT, vol up+down: `ERROR : STATUS_BROM_CMD_SEND_DA_FAIL (0xC0060003)` selalu.
- MTK Auth Bypass V30 "Disable Auth": `Disable SLA and DAA Error`, ulangan:
  `BRom protocol error: ACK a0 != a0`.
- MTK Bypass Utility: `Status is 7024`, lalu stuck di `Found port = COM4`.
- mtkclient `da seccfg unlock`: `Couldn't get device configuration`.
- Crash preloader→BROM (AUP/TFM-class): kadang "USB device not recognized", kadang tidak muncul.
  **Tidak ada PID_0003 tercatat.** Ini log kegagalan paling lengkap P661N yang publik.
- Interpretasi (Penumbra FAQ, primer): 0x7024 = DA gagal verifikasi tanda tangan di preloader
  (DAA on); 0x7017 = BROM butuh auth file; SendDA 0x1D0D = SLA on di BROM, perlu auth berbayar;
  "DA SLA signature rejected (dummy)" = DA SLA, perlu auth berbayar.
  URL: https://penumbra.itssho.my/Penumbra/FAQ

### B. PinoyTechnician — UnlockTool P661N V641, FRP via META (11 Agu 2025)
URL: https://pinoytechnician.com/threads/itel-p661n-p55-5g-password-frp-done-sa-ut-tool.240699/
- Log verbatim terverifikasi Moli: `COM70 [PRELOADER:0E8D:2000]`, `Boot Mode : PRELOADER
  [0E8D:2000]`, `Handshaking... OK`, `Booting META mode... OK`, `Boot Mode : META [0E8D:2007]`,
  `Chip ver : mt6833`, build `P661N-H334IJKLN-T-GL-250514V641`, patch 2025-05-05,
  `Removing FRP... OK`, UNLOCKTOOL 2025.08.08.0.
- Penulis: tab MTK UnlockTool "puro error" v1/v2/v3/v4 (tanpa kode error); jalan lewat tab
  Infinix → Meta Erase FRP, tanpa boot key.
- Nilai: membuktikan jalur preloader→META hidup di V641 untuk FRP pada unit sehat; **bukan**
  bukti BROM 0003, bukan flash, bukan unbrick matot. Jangan digeneralisasi ke donor unit brick.

### C. AMT — status server + screenshot teknisi
- Board mirror (Moli, 30 Des 2026 06:13 UTC): "Infinix / Tecno / Itel Mediatek Auth Offline",
  "Transsion Anti Crack Fix Auth Offline" (5/13 online). Mirror dari board resmi, bukan resmi.
  URL: https://www.androidmultitool.org/server-status
- FB grup AMT (snippet search, foto tidak dibuka primer): AMT v1.3.5.7 flash ITEL P55 5G AUTH,
  PreLoader VCOM COM13, MT6833, progres 100% lalu authorization "Fail" + "Server Offline";
  komentar menyarankan Phoenix "server always online" — komentar tanpa log → GUGUR.
  URL: https://www.facebook.com/groups/amtofficial/permalink/27336711119345693/
- FB Forum Teknisi Ponsel Indonesia 3 Des 2026 (snippet): P55 5G bootloop root, AMT server
  offline; komentar "itel mah aman bg walau server off" tanpa log → GUGUR.
  URL: https://www.facebook.com/groups/178949479268682/permalink/2646338472529758/

## Log snippet-saja (Moli gagal/kosong — kelas di bawah primer)
- Martview P661N Android Utility META (Moli fetch GAGAL): `META_ERR:145: [META_CMD_NOT_ALLOWED]
  msg id:22 is dropped since SLA is not verified` berulang saat tulis IMEI, build
  `...-250106V1597`, patch 2025-01-05, VerifiedBootState orange. Catatan: ini **META SLA**,
  beda lapisan dari BROM SLA/DA SLA — jangan dicampur. Judul thread "Successfully Done"
  bertentangan isi log (IMEI write ditolak) → judul GUGUR, isi log yang dipakai.
  URL: https://www.martview-forum.com/threads/tecno-p55-5g-p661n-imei-repair-successfully-done-by-android-utility-v168-00-6688.132280/
- lore.kernel.org (Moli kosong): patch cdc-acm menyebut `VID:0x0e8d, PID:0x0003: Mediatek BROM`
  dan `PID:0x2000: Mediatek Preloader` — definisi ID generik, bukan log P661N.
  URL: https://lore.kernel.org/linux-usb/20181220151959.GA17408@kroah.com/T/
- XDA MT6833 perangkat lain (snippet): (i) SLA False/DAA True, crash DA →
  `upload_data failed: DAA_SIG_VERIFY_FAILED (0x7024)`, kamakiri2 stuck;
  https://xdaforums.com/t/unlocking-bootloader-for-all-mtk-devices.4349243/post-89194229
  (ii) REVVL V+ 5G MT6833 SLA True/DAA True, DA xflash jalan lalu
  `DA exceed max num (0xc0070005)`; https://xdaforums.com/t/how-to-unlock-revvl-v-5g-bootloader.4479793/page-3
  (iii) Cricket Dream MT6833 SLA False/DAA False, BROM kamakiri2 payload terkirim (preloader
  terhapus) — membuktikan kamakiri2 MT6833 hanya di unit unprotected yang SUDAH BROM.
  https://xdaforums.com/t/bricked-cricket-dream-preloader-wiped.4706839/post-89853700
- XDA Infinix Note 30 5G MT6833 (snippet): `STATUS_BROM_CMD_SEND_DA_FAIL (0xC0060003)` sama
  persis error Hovatek P661N; saran Carlcare/kredit tool. Pola Transsion MT6833, bukan bukti P661N.
  URL: https://xdaforums.com/t/my-phone-is-brick-after-relocking-the-bootloader.4665438/post-89555353

## Klaim GUGUR (tanpa log)
- Phoenix V7.0.5/V8.1.0: "support Itel P55 5G (P661N)", "Authorization Services no credits",
  "Flashing/FRP/DL Image Fix FREE", "Fixed Invalid SLA Challenge" (model disebut LJ8K, CM7,
  X6870, X678B, X6833B — **P661N tidak disebut**), "DA error hubungi @zfrank1".
  Sumber primer channel resmi ada (t.me/s/PhoenixServiceToolUpdates, Moli terbaca) tapi isinya
  changelog, nol log sesi. Klaim gratis bertentangan pengalaman pemilik unit (kredit terpakai, gagal).
- TFM: daftar model "P661N-Power 55_V2(Auth)/_V3(Auth)" (gsmserver snippet) — label Auth justru
  mengonfirmasi jalur berbayar; nol log publik.
- ROM2Box/SPFT "disable SLA lalu flash" (Hovatek/romprovider): poster sendiri menulis
  "Don't work on 2024 security patch and above". Untuk patch baru GUGUR.
- Hovatek saran member: patch >2024 UnlockTool tak bisa flash, perlu auth server kredit
  TSM/TFM — opini tanpa log, tapi searah bukti A+B; catat sebagai opini, bukan vonis.
- Situs SEO (flashguidehub/gsm6/ncunlock/dll): generik, sebagian salah label chip; tidak dipakai.

## Celah yang tetap terbuka (butuh log, bukan teori)
1. Log Phoenix P661N apa pun (sukses/gagal, PID, error persis) — nol di publik. Capture sesi
   Sesi pemilik unit berikutnya adalah satu-satunya sumber; siapkan, eksekusi menunggu pemilik unit.
2. Target config P661N (SBC/SLA/DAA) dari log mtkclient/Penumbra read-only — nol publik.
3. PID_0003 pada P661N matot mana pun — nol publik; semua log P661N berhenti di 2000/META 2007.
4. AMT P661N log teks — hanya screenshot FB; status server offline saat dicek.

## Implikasi brutal
- Jalur vendor (Phoenix/AMT/TFM/UnlockTool) tidak menyumbang bukti baru untuk free unbrick;
  yang terbukti: preloader 2000 menolak DA generik (0xC0060003/0x7024/ACK a0), META hidup di
  unit sehat, auth Transsion server-side & AMT sedang offline.
- Jangan beli kredit AMT/Phoenix atas dasar klaim support; tanpa log P661N, itu judi.
- Nilai hunt ini = negatif terverifikasi: ketiadaan log 0003/Phoenix bukan karena belum dicari
  (11 query, 6 platform: Hovatek, XDA, Martview, PinoyTechnician, FB, Telegram, + board AMT).
