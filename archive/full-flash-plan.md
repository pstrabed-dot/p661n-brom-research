> **Archive note:** This is an archived research/plan document, translated in full. It may predate later findings. For the current status and verdicts, see [../README.md](../README.md).

# PLAN — Full Flash Becomes One, Truly Like AUP (approved by the project owner 6 Dec 2026, DO NOT BUILD YET)

Status: PLAN ONLY. No build yet, no source edits yet. Build only after the project owner says build.
Baseline read: VM source v1.4.13 (versionCode 134) in (local research notes) — ScatterLogic.kt + FullFlashMethodLogic.kt + MainActivity.kt, Full Flash section.
Baseline note: the GitHub repo head is now v1.4.14 (built by the phone agent). Before a real build, the baseline MUST be reconfirmed with the project owner (v1.4.13 VM vs v1.4.14 repo) — do not build from a guess.

## The AUP mechanism proven from its source (RE-AUP-V165-FULL.md §3.1)
Object: AndroidUtility.exe v165, read-only dissection, strings + disassembly + xref.
1. Xiaomi tab → Firmware Update (Fastboot). Totally generic: the string "P661N" has 0 hits in the binary — the fit to the P55 comes from the scatter + its own firmware package, not from a special profile.
2. The user loads a scatter file (MT6833_Android_scatter.txt). The internal parser SAMPIT::ParseXMFBTFW reads per entry: partition_name (0x16A2F94), file_name (0x16A2FA5), is_download (0x16A2FB1), linear_start_addr (0x16A2FBF), partition_size (0x16A2FD3), region (0x16A2FE4; EMMC_BOOT1_BOOT2 / UFS_LU0 / UFS_LU2). The parser also knows flash_all.bat (0x16A2EEB).
3. Runner: an external fastboot.exe is extracted to C:\mf_adb\ (cluster 0x169E0DC–0x169E158), called with the pattern "%1 %2 %3" with the token "flash" (0x169E1D2/0x169E1DB), waiting for "Waiting for fastboot device..." (0x169E1E8).
4. The generic worker executes sequentially: fastboot flash <partition_name> <file_name> per checked entry (worker "flash %0 %1" 0x16A19DF; neighbors: EraseByID 0x16A3167, SetActiveSlot 0x16A317A).
5. Preloader is NOT a coded exception in AUP: in the Xiaomi worker cluster there is no "preloader" literal — it is a generic scatter entry that can be checked; "not checking it" is purely user UI discipline. Checking it has been proven to hard-brick in the P55 group, and fastboot indeed cannot write preloader.

## Mapping to AIO — the Scatter engine that ALREADY exists (ScatterLogic.kt, since v0.25)
Already equivalent to AUP: a scatter parser in the same format (partition_name/file_name/is_download/region/linear_start_addr/partition_size/is_reserved), a plan from the user's own package scatter, super via fastbootd (SparseFlasher), a closing erase of userdata+metadata (= fastboot -w) if the user chooses format data.

## THE PROJECT OWNER'S FINAL DIRECTION (6 Dec 2026 07:53, replacing the earlier built-in safeguard design)
"Pokoknya buat kayak AUP lah. User bebas centang atau gak, mau flash mana dll gitu. Pokoknya kayak AUP 99%, kecuali preloader."
[Translation: "Just make it like AUP. The user is free to check or not, whichever they want to flash, and so on. Just make it 99% like AUP, except preloader."]
Meaning the usage experience must be exactly the user using AUP:
- Scatter loaded → ALL scatter entries appear as a list of rows: partition name, file, size — each with its own CHECKBOX.
- The user is free to check / uncheck any partition, flash everything, part of it, or just one partition from that list. What is not checked = not flashed, period. No partition is forced in and none is hidden behind another method.
- Default when a scatter is newly loaded: all entries with is_download=true + file present = CHECKED (exactly the AUP list), EXCEPT preloader.
- tkv / tranfs / persist are NO LONGER default-off the AIO way — they are ordinary rows checked like the other entries; the user unchecks them themselves if they do not want them. A warning may appear as info text on the row, but it does NOT change the checkbox and does NOT block.
- Missing file: only that entry's row is inactive/fails — it does NOT fail the whole plan (the old total-plan-rejection behavior is REVOKED for this mode). A plan is valid as long as at least 1 checked row has its file present.
- A lopsided-slot package NO LONGER rejects the plan — the user decides through their checkboxes.
- Format data = a separate checkbox, the user's choice, not an automatic closer.
- Slotted partitions: checkbox per base partition (boot, vendor_boot, etc., as named in the scatter); execution still goes to slots A+B like the current Scatter engine (that is how base scatter names land on an A/B P661N device; AUP on PC faces the same device partition names through its fastboot — this point is recorded as a phone-to-phone platform adjustment, not a choice taken from the user).
- Package model check + size pre-flight: shown as a WARNING only in this mode, not blocking a flash on the user's decision (except an image size > partition, which the device's own fastboot will indeed reject — even that is reported, not an app verdict).

The one and only exception from 99% AUP (the project owner's own order: "except preloader"):
- Preloader: its row APPEARS in the list (the user sees it exists, exactly like AUP), but its checkbox is LOCKED off and cannot be turned on. The reason written on its row: fastboot cannot write preloader + checking it has been proven to hard-brick in the group. This is the 1% difference.

## Planned changes (UI/doors only, the flash engine is NOT rewritten)
1. Full Flash section: DELETE the 3-method selector (SingleChoiceSegmentedButtonRow Scatter / Lock BL Prep / Vbmeta Off in MainActivity + FullFlashMethods.ALL). What appears is one flow exactly like AUP: pick a firmware folder → scatter is read → a CHECKBOX LIST per partition (all checked by default except preloader locked off; the user is free to uncheck/check, partial flashing allowed) → one Full Flash button that executes ONLY what is checked, sequentially in scatter order. ScatterLogic needs a new plan mode: the plan is built from the user's checkbox set (not the current total valid/invalid gate); missing-file rows are inactive per row.
2. Full Flash info text rewritten as one method (delete the "three methods" explanation); an honest sentence: the same pattern as AUP (scatter → sequential fastboot), preloader the only one locked.
3. Lock BL Prep (the GroupMethodLogic engine): LEAVES Full Flash; its only door is from the Lock BL gate in the Bootloader section as a preparation step. Engine + Lock BL gate: zero change.
4. Vbmeta Off (the UpFwLogic engine): LEAVES Full Flash; its only door is from the post-UBL bridge in Bootloader (that bridge has existed since v1.4.13). Engine: zero change.
5. FullFlashMethodLogic: the enum/selector is retired from the Full Flash UI (the logic file may remain for the two Bootloader doors, or be split — decided at build time, not now).
6. Harness: old pins about the 3 methods are updated with a disclosure comment (the previous release pattern); add checks: there is no method selector in Full Flash, the Scatter plan is identical before/after (zero engine change proven by a step-list diff on the dummy package CONTOH-FullFlash-DUMMY-P661N.zip).
7. Version: follows the release order in force when the build is approved (do not use a number from this plan).

## What does NOT change
The ScatterLogic, GroupMethodLogic, and UpFwLogic engines, the Lock BL/UBL gates, Force Fastboot, BROM, and the project owner's other locked texts/features.

## Gates before building
- The project owner confirms the baseline (v1.4.13 VM vs v1.4.14 GitHub repo).
- The project owner says "build" explicitly.
