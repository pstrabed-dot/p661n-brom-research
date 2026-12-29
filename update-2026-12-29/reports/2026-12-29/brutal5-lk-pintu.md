# Brutal5 sudut 4 — LK sebagai pintu ke BROM P661N (29 Des 2026)

Audit kode offline saja. Unit brick anonim, tidak sentuh HP,
tidak ada PoC/uji perangkat. Ditulis bertahap.

## Bahan
- LK `~/workspace/user/files/lk_b_135_88ez.img` 2.097.152 B,
  sha256 `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a`
  (dihitung ulang sesi ini, cocok brutal3/4).
  Payload file `0x200`, Thumb-2, load `0x48200000`.
  Semua offset = offset file LK kecuali disebut lain.
- Acuan: `brutal4-lk-terjangkau.md`, `brutal3-parser-lk.md`,
  `brutal4-gabungan-29des.md`, `gerbang-rstcon-lk.md`,
  `brutal-bootmisc-permanent-disable.md` (folder ini).

## Konteks terkunci (tidak dibuka ulang)
- FASTBOOT dipilih host tanpa auth; LK tercapai bersyarat
  lk+sspm+mcupm+logo slot aktif utuh (brutal4).
- Locked: `oem dump` 25 partisi + `set_active` hidup;
  flash/erase/boot/ultraflash/tran_unlock mati (brutal3).
- BOOT_MISC0 praktis mati: LK tidak menulis
  RST_CON/MISC_LOCK/BOOT_MISC0 sama sekali (gerbang-rstcon),
  dan GFH permanent-disable `0xc975e033` membuat BootROM
  melompati keputusan USBDL selama header preloader utuh
  (brutal-bootmisc). Combo + Force-BROM bersyarat: mati/parkir.
- Pertanyaan sudut ini: semua oem/fastboot command + jalur LK
  yang bisa memicu reset ke state download lain — apakah ada
  yang berujung BootROM parkir 0x0003 atau preloader state
  beda yang berguna?

## Vonis ringkas
LK bukan pintu ke BROM. Semua reset LK = WDT SW reset atau
PMIC full reset; tidak ada penulis BOOT_MISC0/RST_CON di LK,
dan permanent-disable membuat BootROM melompati USBDL selama
header preloader utuh — reset selalu balik ke preloader
normal 0x2000 yang sama. State yang bisa ditulis host locked
(RTC bit13/bit4, misc boot-fastboot, env usb2jtag/off-mode,
bootctrl slot) dikonsumsi LK/recovery, bukan BootROM.
Yang berguna bersyarat LK tercapai: reboot-bootloader
(persistensi fastboot + jendela preloader berulang),
set_active slot sebelah, recovery/fastbootd bila AVB lolos.
Panic/logo/mblock = halt; AVB red = reset loop. Detail +
tabel 31 command di bawah.

## Temuan 1 — Dua mesin reset LK, tidak ada yang menulis state BootROM

Semua reset LK bermuara ke dua fungsi (enumerasi BL/B.W linear
seluruh payload sesi ini):

- `mtk_arch_reset(arg)` file `0x5bd5c`: WDT SW reset.
  `0x10007008=0x1971` (restart), `0x10007000` MODE
  `bic 0x58 / orr 0x22000004`, `0x10007024` bit13 disetel
  bila arg!=0 (semua pemanggil arg=1), `0x10007014=0x1209`
  (SWRST trigger), loop. Pemanggil lengkap: reboot-bootloader
  `0x2abde`, reboot-recovery `0x2a73a`, reboot-fastboot
  `0x2a76e`, usb2jtag `0x2aa54`, AVB/load image gagal
  `0x2863e/0x28662/0x286ca`, fastboot USB timeout `0x2931a`,
  KPOC powerkey `0x282ce`, DRAM-test error
  `0x75c52/0x75db6`. Tidak ada pemanggil lain.
- `mtk_arch_full_reset` file `0x5be6c`: `bl 0x4e404`,
  `bl 0x1bb40` (PMIC full reset), loop. Pemanggil: `reboot`
  `0x2aba6`, kedump abnormal `0x3832/0x383e`, wdt-check
  `0x5beb0`.
- Power-off `0x1bbe0` (KPOC cabut charger dll): mati, bukan
  download state.

Keduanya tidak menyentuh `0x1001a080/0x1001a100/0x1001a108`
(gerbang-rstcon: nol penulis di seluruh LK). Boot berikutnya
selalu BootROM → header preloader utuh terbaca → GFH
permanent-disable `0xc975e033` → keputusan USBDL dilompati
(brutal-bootmisc) → preloader PID 0x2000 normal. Reset LK
secara mekanisme tidak bisa memarkir BROM 0x0003 selama
header preloader utuh, apa pun state yang ditulis sebelum
reset, karena state itu (RTC/misc/env/bootctrl) baru dibaca
LK/recovery sesudah preloader jalan — bukan input BootROM.
Input BootROM yang relevan hanya efuse, GFH header
preloader, dan BOOT_MISC0; ketiganya tidak terjangkau host
locked lewat LK.

## Temuan 2 — State yang bisa ditulis host locked + konsumennya

| Command (locked) | State ditulis | Reset? | Boot berikutnya |
|---|---|---|---|
| `reboot-bootloader` `0x2abb4` | RTC reg `0x5b4` bit13=1 via `0x1d410(1)` | arch_reset(1) | preloader normal; LK `boot_mode_select` `0x37a0`: PLPL mode-0 tidak valid → baca RTC bit13 `0x1d450` @`0x37c8` → mode 99, bit dibersihkan `0x38f4–0x38fc`. LK fastboot lagi tanpa perlu string FASTBOOT host |
| `reboot-recovery` `0x2a71c` | RTC `0x5b4` bit4=1 via `0x1d4d0(1)` (log "Set_RTC_Fastboot_Mode", nama menyesatkan) | arch_reset(1) | LK baca `0x1d474` (bits 0x30==0x10) @`0x3806` → mode 2 recovery |
| `reboot-fastboot` `0x2a758` | misc BCB command `boot-fastboot` via `0x236a0` (tulis 0x800 B ke misc) | arch_reset(1) | mode recovery; recovery userspace masuk fastbootd bila chain AVB lolos |
| `reboot` `0x2ab84` | — | full PMIC reset | boot normal (mode dari PLPL/tombol/misc) |
| `continue` `0x2a4dc` | flag fastboot RAM=0 | tidak | boot linux in-place `0x28438`, AVB menentukan |
| `oem usb2jtag` `0x2a9ec` | env `usb2jtag`=0/1 via `0x1fbb0`/`set_env 0x550fc` | arch_reset(1) | hw_init `0x1fb10` (mux GPIO/PHY `0x11e403xx`, `0x10001f00\|=0x4030`) hanya bila env=1 DAN mode != 99 (platform_init `0x2be8` cmp 0x63 lewati `bl 0x1fc34`). Jadi aktif di boot normal/recovery, TIDAK di LK fastboot |
| `oem off-mode-charge` `0x2a7dc` | env `off-mode-charge` via `0x2a788`+`0x1fc48` | tidak | KPOC kernel charging bila charger; mati bila sec_usbdl aktif (r2=0, dugaan kuat aktif) |
| `set_active:` `0x2afe0` | bootctrl slot a/b via `0x4b490` | tidak | reset berikutnya preloader muat lk/sspm/mcupm slot terpilih |
| `flashing unlock/lock` | seccfg lock state via `0x6f358` HANYA bila frp unlock_allowed + auth `0x5ac1c` lolos | tidak (delay 3 dtk, balik thread fastboot `0x33b02–0x33b16`) | unlock sukses = flash/boot hidup di sesi yang sama (is_unlocked dibaca ulang per command); gerbang frp+auth tidak berubah |
| `oem scp_status/scp_log_thru_ap_uart/printk-ratelimit/p2u` | env/flag cmdline (`0x2a840/0x2a918/0x2a5c8/0x2a680`), "Plz reboot" | tidak | efek kernel/SCP boot berikutnya saja |
| `oem key/tran_skip_confirm_key` | RAM saja | tidak | hilang saat reset |
| `download:/oem dump/getvar:/oem lks/get_socid/dump_pllk_log/get_unlock_ability` | RAM/baca saja | tidak | — |
| flash/erase/boot/ultraflash/tran_unlock/signature | mati locked (dispatcher r3=1 / r2=0) | — | tran_unlock hanya set allow_fastboot RAM sesudah unlock |

Prefix-match dispatcher `0x29254` (list urutan terbalik
registrasi, jadi reboot-bootloader menang atas reboot):
suffix bebas diabaikan handler reboot* — tidak ada
subcommand tersembunyi. 31 command brutal3 terklasifikasi
semua di tabel ini + baris mati; tidak ada command reset
lain.

## Temuan 3 — Jalur LK non-command ke reset/state lain

- **AVB/vbmeta gagal (red state)**: wrapper `0x62cbc`
  return !=0 di boot normal/recovery/factory →
  arch_reset(1) `0x2863c/0x28662/0x286ca`, assert sesudahnya
  tak tercapai. Loop reset→preloader→LK→AVB gagal. Bukan
  fallback fastboot, bukan BROM. Orange (unlocked) = boot
  dengan peringatan; seccfg korup = locked (brutal4).
- **Panic/assert** `0x35f14` (logo verify `0x32f8`, logo
  size `0x3226`, kernel_target_addr, dll): print →
  halt loop `0x35d8c`. mblock mismatch halt `0x3cd5c`
  (brutal4). Keluar hanya WDT timeout/PMIC long-press
  (fisik) → preloader normal. Tidak ada state download.
- **Fastboot tanpa host**: thread tunggu event USB
  timeout `0xea60` @`0x291e8`, return -13 → arch_reset(1)
  `0x29318`. Siklus reset membuka lagi jendela handshake
  preloader tiap putaran — berguna untuk retry timing,
  state-nya tetap preloader normal yang sama.
- **WDT boot-reason ke mode 99: mati di kode.**
  `0x5b928` memetakan reason boot-arg ke {0,1,2} saja,
  tapi `0x5bbc0` mengecek ==3 dan `0x5bbd4` ==4 — tidak
  pernah benar. Jalur reason→fastboot di boot_mode_select
  `0x37d6` tidak bisa terpicu.
- **Kedump abnormal**: full PMIC reset `0x3814–0x383e`,
  kecuali mode 99. Sesudahnya boot normal.
- **KPOC**: powerkey → arch_reset(1) `0x282ce`; cabut
  charger → power off `0x282ee`. Bukan download.
- **Meta/factory**: mode 1/4/5/6/7 hanya dari PLPL
  preloader (auth+forbidden di preloader) atau tombol;
  tidak ada command LK yang menulis mode meta/factory ke
  state persisten. RTC hanya bit13 (99) dan bit4 (2);
  env tidak punya variabel mode meta yang dibaca
  boot_mode_select.

## Temuan 4 — State beda yang berguna (bukan BROM)

1. **reboot-bootloader = persistensi LK fastboot** tanpa
   jendela handshake 2,5 dtk, plus tiap reset membuka
   jendela preloader (host bisa pilih DA/FASTBOOT di
   tahap preloader). Nilai: retry/diagnosis. Privilege
   sama persis: locked, dump/set_active saja.
2. **set_active + reboot-bootloader** = rantai slot
   sebelah (lk/sspm/mcupm/logo slot lain). Satu-satunya
   cara LK mengganti chain yang dimuat preloader.
3. **reboot-recovery / reboot-fastboot** = recovery /
   fastbootd userspace, bersyarat AVB chain slot aktif
   lolos. Permukaan beda dari LK (sideload paket
   bertanda tangan, fastbootd locked) tapi tetap locked;
   userspace-nya tidak diaudit sudut ini. Bila boot/
   vendor_boot korup: AVB red → reset loop, tidak sampai.
4. **usb2jtag + boot normal/recovery** = mux JTAG-USB
   aktif selama kernel/recovery jalan. Terbuka/tidaknya
   JTAG di hardware secured (fuse) tidak terbukti
   offline — keyakinan rendah, wilayah fisik/debug,
   bukan download state software.
5. **flashing unlock sukses** = satu-satunya perubahan
   privilege, gerbang frp+auth tetap; bukan pintu BROM
   (sesudah unlock pun LK tidak menulis BOOT_MISC0 —
   penulisnya tidak ada di binary, bukan sekadar digerbang).

## Vonis

| Pertanyaan | Vonis | Keyakinan |
|---|---|---|
| Command/jalur LK → BootROM parkir 0x0003 | **Mati** — semua reset WDT/PMIC, nol penulis BOOT_MISC0/RST_CON di LK, permanent-disable melompati USBDL selama header preloader utuh | Tinggi (enumerasi pemanggil reset lengkap + gerbang-rstcon + brutal-bootmisc; sisa: dump BootROM MT6833 persis tidak ada) |
| LK → preloader state beda/lebih kuat | **Mati** — reset selalu kembali ke preloader normal yang sama; state RTC/misc/env/bootctrl dikonsumsi LK/recovery, bukan preloader/BootROM | Tinggi |
| LK → state berguna lain | **Hidup bersyarat LK tercapai**: reboot-bootloader (persistensi+retry), set_active slot sebelah, recovery/fastbootd bila AVB lolos, usb2jtag mux di kernel/recovery (fuse belum terbukti) | Tinggi untuk mekanisme; rendah untuk JTAG terbuka |
| Panic/logo/mblock/AVB-red sebagai pintu | **Mati** — halt loop atau reset loop ke preloader normal | Tinggi |
| Meta/factory dari LK | **Mati** — tidak ada penulis state mode meta/factory di LK | Tinggi-sedang (enumerasi command + boot_mode_select) |

Bukti kunci: arch_reset `0x5bd5c`, full_reset `0x5be6c`,
RTC setter `0x1d410/0x1d4d0` + reader `0x1d450/0x1d474`,
boot_mode_select `0x37a0`, misc writer `0x236a0`,
usb2jtag env `0x1fbb0` + hw_init `0x1fb10` + skip mode-99
`0x2be8`, off-mode env `0x1fc48`, AVB-fail reset
`0x2863c`, panic halt `0x35d8c`, fastboot timeout reset
`0x29318`, WDT-reason mati `0x5b928` vs `0x5bbc0`.

## Lubang cakupan
- Recovery/fastbootd userspace tidak diaudit (di luar LK).
- Fuse JTAG + nilai runtime sec_usbdl tidak terbaca offline.
- Setter slot `0x4b490` rincian byte bootctrl tidak dibedah
  ulang (warisan brutal3).
- BootROM MT6833 tanpa dump publik; vonis BROM ekstrapolasi
  4 SoC saudara (brutal-bootmisc), bukan bukti perangkat.
- Semua "hidup" bersyarat LK fastboot tercapai (brutal4);
  isi partisi unit brick belum diketahui.
