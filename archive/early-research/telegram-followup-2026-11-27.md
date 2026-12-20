> **Archive note:** Early research from 27 November 2026, preserved as written at the time. Some verdicts here were later refined or superseded. For the current status, see the [repository README](../../README.md).

# Telegram Follow-up — 27 Nov 2026 (Rose verbatim + second group + Global + Updates + Dump + OC topic)

Source: Telegram Web browser exploration (read-only, joined public groups, DM with the Rose bot). No posting, no file downloads.

## 1. Rose notes from the main group — 36 notes, taken word-for-word via DM @MissRose_bot

### lock-bootloader (IMPORTANT — Rose's partition list includes odm + odm_dlkm)
```
FLASH THIS ON BOOTLOADER:
fastboot flash boot_a boot.img / boot_b
fastboot flash dtbo_a dtbo.img / dtbo_b
fastboot flash odm_a odm.img / odm_b
fastboot flash odm_dlkm_a odm_dlkm.img / odm_dlkm_b
fastboot flash vbmeta_a / vbmeta_b
fastboot flash vbmeta_system_a / _b
fastboot flash vbmeta_vendor_a / _b
RUN AFTER: fastboot -w ; fastboot flashing lock
WARNING: flash everything, otherwise bootloop. Tested By @KlimpLawsen
```
Research note: Rose's list does NOT contain vendor_boot/lk/super — consistent with the "manual subset flash + separate super" pattern. Our Lock BL wizard relies on Full Flash; odm/odm_dlkm are now explicitly documented as part of the lock subset.

### how-to-force-fastboot-via-android-utility-pro
1. install the mtk driver + vivo usb driver (in the group)
2. open AUP v165 (the free version works without internet)
3. choose MediaTek → reboot to fastboot
4. plug in the phone, on or off, wait for it to enter fastboot

### command / cmd-command-locations (telegra.ph/Command-perintah-01-14)
- Bootloader: boot.img, dtbo.img, odm.img, odm_dlkm.img, vbmeta.img, vbmeta_system.img, vbmeta_vendor.img
- Fastbootd: super.img, system.img, system_dlkm.img, system_ext.img, vendor.img, vendor_dlkm.img, product.img

### ubl-pc-tutorial
UBL: OEM unlock + USB debugging → adb reboot bootloader → fastboot flashing unlock. "Afraid of bootloop": fastboot --disable-verity --disable-verification flash vbmeta vbmeta.img

### Other notes (summarized in the source)
- Per-version boot.img files are available in the notes: v53 (4.19.191+.img), v80 (not yet patched), v87, v124, v612.
- flashable_v612: gofile.io/d/EwADMY; installed via TWRP/OFox; a bootloop afterwards is fixed by flashing super from that flashable file itself.
- root-v612: a 2-phone root tutorial via Bugjaeger (patch boot on the second phone) — the same pattern as our app's vision.
- strong_integrity: admin warning NOT to abuse keyboxes (a leaked keybox = dead/revoked; scammers sell fake "private" keyboxes). Credit @TempMeow.
- t-base-to-tgl (telegra.ph, @guren9T): outer super 4GB then Global super 1GB in fastbootd — the page stops at step 3 (it is indeed truncated at the source).
- complete-gsi-tutorial (telegra.ph): vbmeta --disable-verity --disable-verification in fastbootd, flash system, wipe. Back to stock: AMT or fastbootd flash super.
- twrp_v612: TWRP 3.7.1 FIX-V2 (6 Apr 2025, @ProjectKernel3, SourceForge) — known issue: OTG still not working; install: fastboot flash vendor_boot; V612+ FW only.
- Files in the notes: Disable Vbmeta Flashable.zip (65 KB), Minimal_ADB_Fastboot_v1.4.3.zip, platform-tools_r31.0.1-windows.zip, TWRP_12102024.zip (57.4 MB, flasher.bat), AMT driver (Windows 11 Fastboot Drivers droidwin), vbmeta.img 4 KB, GSI OTG module (1.7 KB), Itel_P55_5g_Raw_3.0.zip, ACCA bypass charging APK.
- NOT read: instal-customrom-p55-5g (.txt, needs downloading), the 2:25 Bugjaeger force-fastboot video (no transcript), the remaining steps of the bootloop-recovery tutorial (images, partially read: wipe/format data via recovery → flash boot.img from the flashable recovery).

## 2. Second group @itelp555g (477 members) — 11–27 Nov 2026 history read in full
- **The V124 recovery method is CONFIRMED**: V124 does not use vendor_boot — `fastboot flash boot TWRP_STABLE.img` + vbmeta MUST be disabled. TWRP_STABLE.img = a TWRP 3.7.1 build from 8 Oct 2024 (V124 base) from the Updates channel.
- OFox R11.3 (Ikanbandengultra): GitHub **github.com/rdndds/recovery-device_itel_P661N** (a new account replacing the 404 one) — Fix OTG (@smiley9000), install `fastboot flash vendor_boot ... --slot=all`, V612+.
- A LineageOS 21 (A14) 1.8 GB zip is circulating (nanang), called "anti brick"; fw_P661N_V660 is considered equivalent to V612 by members ("same thing").

## 3. Global group @ItelP555GCommunity (343 members)
- **Skyhawk = SHRP**: SHRP_P661N.img 64 MB (28 Jun 2026, from Kelvin Chinedu) — "torch light working and all partitions present"; no install steps/version in the post.
- Keybox Update topic: EMPTY. The Chat header contains a keybox "STRONG" status + serial + "Fetch unbanned fp from pif module" — no keybox file was posted.
- **#upv612 (Israel) — the MOST COMPLETE manual up-fw recipe in the community** (`fastboot --slot=all flash` for: boot, vendor_boot, super, **preloader_p661n_h334.bin**, dtbo, gz, lk, logo, md1img, pi_img, scp, spmfw, sspm, tee, vbmeta, vbmeta_system, vbmeta_vendor, mcupm, dpm; then `fastboot flash userdata userdata.img`, `fastboot -w`, reboot). Research note: this recipe FLASHES the preloader via fastboot — different from the Discussion consensus (do not touch the preloader on the AUP/scatter route); recorded as a community variant, not our standard.
- #bootloop (Israel): enter fastboot → erase userdata → flash super → -w → reboot; if you cannot enter fastboot, use AUP (password omitted).
- Red State (J A, 23 Nov): "use AUP, and SPAM reboot to fastboot".
- #twrp (Clumsy): a variant flashing TWRP to boot (V124 context).
- GKI kernels: a universal 5.10 forward catalog (SuiKernel, VorteX, Anisphia, Templar, v1llhaze up to 5.10.270, Alice 5.10.269 KSUN 3.4.0 SuSFS 2.3.0, Hinomori); one P661N-relevant entry: Zixine Elysium "fix bootlop itel p55" (source ramabondanp).
- Custom A16 ROMs (V660 base): a complete catalog in the Updates + PORT ROM UPDATES topics (@goupstream); the channel's official flash instructions: telegra.ph/Custom-ROM-Flashing-Instruction-for-itel-P55-5G-P661N-04-06.
- Sang Ikan's latest recovery: github.com/transsion-graveyard/recovery_device_itel_P661N (release for the Sep 2026 beta ROM).

## 4. Updates channel @ItelP555GUpdates (substantive posts only 27–30 Nov 2024)
- AndroidUtility.v160.00.6666.7z (166.5 MB) = the Global #bootloop reference file.
- SHRP Reborn V3.2 (3 Oct 2024, PGYT Project): touchscreen fix from a button combination; MediaFire. PBRP 4.0 (29 Sep & 4 Oct 2024): flashlight fix.
- OFox R12.1 zip (V124 base): bug — cannot boot on GSI (SELinux).
- TWO different vbmeta.img files: 4 KB (general) and 8 KB ("firmware V87 and above").
- Vendor Mod V5 Stable (SourceForge): touch response improvement; back up vendor first; stock requires format data.
- A GSI boot status list (LineageOS TD A14 = Recommended, etc).

## 5. Dump channel @itelp555gdump — 12 posts, only ROM screenshots + 1 unnamed 64 MB recovery.img (3 May 2026). Nothing new.

## 6. The main group's "Overclock CPU & GPU" topic — FINALLY READ (29 messages)
Community file inventory: Rabbids GPU ZIPs (1,300/1,400/1,500/1,650, 3.3 MB), CPU_DVFS.ko by the bricked reference unit's owner (A55 2.00/A76 2.45; 2.10/2.65; 2.40/2.89), combined CPU+GPU ZIPs, mtk_gpufreq_mt6833.ko Jester "1.6Ghz" & the bricked reference unit's owner "1.70Ghz optimal", FKM Premium APK, Scene v8.0.7, Module_Vulkan_1.4.zip, vulkan.mali.so, app-debug-v3/v3.1.apk (the bricked reference unit's owner, 26 Nov). Admin notes: "backup vendor.img" + a heat warning. No written steps besides the path /data/DNA/.../vendor/lib/modules. (Relevant to the project owner's OC project in the main chat; not within the rescue app's scope.)

## Still unexplored from this route
- The @itelp555gcustomrom channel (229 subs) — the forward source for recovery/ROMs, not yet read separately.
- Global Chat's 12,412 messages: only the 20–27 Nov 2026 window + pins so far.
- The instal-customrom .txt file & the 2:25 Bugjaeger video (need downloading/transcribing).
