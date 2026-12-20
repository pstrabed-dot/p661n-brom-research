> **Archive note:** Early research from 27 November 2026, preserved as written at the time. Some verdicts here were later refined or superseded. For the current status, see the [repository README](../../README.md).

# Telegram Group Findings: ITEL P55 5G INDONESIA — Flash Methods, Lock/Unlock BL, FW Upgrades, Rescue

Research on 27 Nov 2026 via Telegram Web, Discussion topic (167k messages) + RECOVERY & FIRMWARE. All keywords searched: full flash, flash fw, lock bl, lock bootloader, relock, SP Flash, mtkclient, seccfg, up fw, V124, V612, V660, disable vbmeta, super.img, flashable firmware, "matot" (hardbrick), red state, hardbrick, test point, DA, auth, ubl. The complete raw report is in the side-chat history "Android tool to fix Itel P55 5G", 27 Nov 18:08.

## Main verdicts
- **SP Flash Tool is DEAD for the P661N** — group consensus (Yoga, John, yesyes, Deleted Account): "cannot / can't / don't use". Full flash is NOT done via BROM/SP Flash.
- **Lock BL does NOT use mtkclient/seccfg** — zero seccfg methods in the group. Lock = `fastboot flashing lock` AFTER a full stock flash.
- **Auth has been mandatory since the v80 update** (ItzRieyu): Transsion MT6833 requires auth; the free BROM route dead-ends at SLA/DA. Paid hardbrick rescue = AMT (account rental + 5 credits < IDR 150k, check the server is on) / CarlCare.

## Full flash fw (group methods)
1. **AUP (Android Utility Pro) — the PC standard:** Xiaomi menu → Flasher → load `MT6833_Android_scatter.txt` (the OUTER scatter, not the Global scatter) → Firmware Update (Fastboot). Preloader is NOT ticked (Rabbids). Auto Reboot is debated (turn it off if you want to continue flashing the Global super; Yoga on 26 Nov turned it on for a recovery case).
2. **Manual per-slot fastboot (Rose's "lock-bootloader" note, Tested by @KlimpLawsen):** flash boot_a/b, vbmeta_a/b, vbmeta_system_a/b, vbmeta_vendor_a/b, lk_a/b, userdata, dtbo_a/b, then the OUTER global super, then the INNER global super, then `fastboot -w`, then `fastboot flashing lock`. The note's warning: flash EVERYTHING, otherwise bootloop. vendor_boot is not in this list (Neko's 5 Nov question went unanswered).
3. **The --slot=all variant (Neko, 6 Nov 2026, reported success):** boot, vendor_boot, vbmeta x3, lk, dtbo all `--slot=all`, super, userdata, `fastboot -w`, reboot to test boot.
4. **VendoraTools.py:** flash tee + recovery, reboot to fastbootd, write AndroidScatter then GlobalScatter (2x flash), set_active a, -w, flashing lock. There is a successful lock report (Miryhyoto, fw612) and a red state report (my name is, Apr 2025 — recovered via force bootloader → UBL again → finally locked via AMT).
5. **fastboot-flasher (transsion-graveyard, GitHub)** — a free AUP alternative; uncheck tkv and tranfs (Sang Ikan). Z reported success after an AUP bootloop.
6. **Flashable firmware via recovery (no PC):** v80 (@goupstream) & V612 (Klow, Tested by @KlimpLawsen). Up FW order V124→V612 (Yoga, 23 Nov 2026): flash the disable-vbmeta flashable → flash the flashable firmware → flash super.img as super (take super.img from inside the zip) → format data. The group also has a pinned message: "Don't Flash in Recovery, kids" + a failed full-flash-in-OFox report (Grox) — the recovery route is not risk-free.
7. **AMT / Phoenix Tool (paid):** AMT can flash scatter, auto-lock BL, and erase the preloader to enter BROM. Phoenix has a failure report (Newzy).
8. **There are TWO super.img files in the stock package:** the outer one (±4 GB) and the one inside the Global folder (±1 GB). For a "real" V612, flash the INNER Global super (jell). Some methods flash both in sequence (outer then inner).

## Lock BL (group method)
- **Absolute requirement:** all partitions stock, BOTH slots clean. A dirty slot B = red state (Neko, Ryo). You cannot lock on a custom ROM / in a rooted state (many red state/bootloop reports: Nurul, Deleted Account, Mpokk, Sanda N).
- **The most complete safe guide (Your My, 24 Mar 2026, tested @sytemGelap):** Reset in OFox → flash full fw (AUP) → BOOT INTO THE SYSTEM first, make sure it is normal stock → Factory Reset in Settings → enter fastboot → check `current-slot` MUST be a → `fastboot flashing lock` (confirm with Volume Up on the phone) → the phone wipes automatically & reboots to initial setup. Sign of success: no Orange/Red State.
- **Arthur's rule (13 Nov 2026):** after a full flash do NOT lock immediately — reboot & test boot first, then go back to fastboot and lock.
- **AUP auto-lock:** a full flash in AUP can lock the BL automatically (Rabbids) — but Alif's worst case (Mar 2025): after an AUP downgrade it locked immediately + fastboot bootloop + could no longer be unlocked. The group's suspicion: lk got hit.
- Lock materials (Arthur): MTK driver, AUP, platform tools, full stock ROM zip.

## Unlock BL (UBL)
- Rose's note: Developer options → OEM Unlocking + USB debugging → `adb reboot bootloader` → `fastboot flashing unlock` → if afraid of bootloop: `fastboot --disable-verity --disable-verification flash vbmeta vbmeta.img`. UBL erases data automatically. Sang Ikan: OEM unlock requires logging into an Itel account (another member, Neko, said it is not needed if the OEM toggle is already on — not yet agreed).

## Up FW
- V124 and below = kernel 4.19, recovery in the boot partition. V612 and above = kernel 5.10, recovery in vendor_boot. Do not flash recovery to the wrong partition.
- V612/V660 are considered the same (same kernel); a flashable V660 DOES NOT EXIST. A phone freshly upgraded to V612 may show "V571" in About phone — that is still genuine V612 (the bricked reference unit).
- The small fw (fw_P661N_V612_250106.zip, 114.5 MB) = a version equalizer for installing custom ROMs, NOT an up-fw / brick-fix tool (miuzukaaaa).

## Rescue brick/mat
...[truncated 1095 chars in the source file]
