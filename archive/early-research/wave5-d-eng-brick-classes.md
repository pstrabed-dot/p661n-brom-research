> **Archive note:** This is an early-research report, preserved as written at the time. Some verdicts here were later corrected or superseded. For the current status, see the [repository README](../../README.md).

# Wave 5 — Part D: ENG Firmware, Brick-Class Map, and Verification of Free-Unbrick Claims for the P661N

- **Research date:** 27 November 2026 (WIB), read-only, with no login, payment, or paid download of any kind.
- **Device:** Itel P55 5G — P661N, MediaTek MT6833 (Dimensity 6080 / MT6833GP), Transsion (itel/Tecno/Infinix are one group).
- **Method:** multi-source web searches (HalabTech, HiUnlock, Hovatek, XDA, Martview-Forum, ROMProvider, PHCorner, GetDroidTips, technician Facebook pages, YouTube via search results); the HalabTech ENG page was opened directly to verify its metadata.
- **Evidence-status scale used throughout this document:**
  - **Proven on the P661N** = there is a P661N-specific case/success report from a source that can be opened.
  - **Proven on another MT6833 Transsion device** = proven on another MT6833 Transsion device (e.g. Infinix Note 30 5G X6711) or a non-Transsion MT6833 device with an identical mechanism.
  - **Generic MTK** = general MediaTek guidance/mechanism (Hovatek etc.), with no P661N case yet.
  - **Unverified** = a claim with no checkable evidence of the result.

> **Source warning:** The Hovatek page for the P55 5G (`thread-49811`) describes the P661N firmware as ".pac / Research Download / Spreadtrum" — that is a **wrongly pasted Unisoc template**: the P661N is an MT6833 scatter device, not .pac. Do not quote the format/tool part of that page. Other content on that page (the link to signed V680 firmware) remains useful.

---

## 1. P661N ENG FIRMWARE

### 1.1 What is verified about the listings

| Item | Fact | Source |
|---|---|---|
| HalabTech | `Itel P661N ENG Firmware (Engineering Rom).zip`, dated **2024-04-07 19:27:12**, size **2.00 GB**, Visits ±401–402, Downloads **21**, category Itel P661N. The page was opened directly on 27 Nov 2026: **no file list, no description of the contents, no screenshots, no reviews**. Download is behind an account/payment. | https://support.halabtech.com/index.php?a=downloads&b=file&id=847520 |
| HiUnlock | `Itel P661N Engineering ROM HiUnlockSupport.zip`, dated **2024-03-16 20:13:48**, size **2.00 GB** (identical), Visits 272, Downloads **5**. Also no file list. | https://support.hiunlock.com/index.php?a=downloads&b=file&id=16266 |
| Listing conclusion | Two listings, exactly the same size (2.00 GB) and close dates (Mar–Apr 2024) → very likely **the same package** circulating on paid support networks, not two different ENG packages. | Inference from the two sources above |

### 1.2 Sweep for mirrors / file lists — negative result

| Site swept | Result for P661N ENG |
|---|---|
| Needrom | No P661N ENG listing found. Needrom is only referred to (by a PHCorner P661N thread) as a place to obtain the P661N **stock ROM** in order to extract `boot.img`. |
| firmwarefile.com / filefirmware.com / flash-files.net / mobifirmware.com | Only P661N **stock ROMs** (e.g. `Itel_P55_5G_P661N_MT6833_GL_V124_240911.zip`, 5.24 GB, SP Flash Tool). Mobifirmware marks all P661N builds "PREMIUM" but they are still stock, not ENG. No ENG. |
| GSMHosting / Martview-Forum | No thread on the contents of the P661N ENG. Martview only records a HalabTech update (stock V53, 4.95 GB, Apr 2024) and a P661N IMEI thread (see §2j). |
| androidmtk.com | Generic DA/Auth/preloader/FRP catalogue by brand; no page on the contents of the P661N ENG. |
| getdroidtips.com | Only generic MTK state-warning guidance; no P661N ENG. |
| Indonesian technician forums (Indonesian-language search) | No post found that opens or discusses the contents of the P661N ENG. Indonesian technician findings for the P661N were instead other routes: Alifa Flasher = UFS chip-off, DroidFix ID = setup/FRP services. |
| Hovatek | P661N stock ROM collection + a DA request thread; no ENG. |

**Verdict 1.2: There is NOT a single public page that specifically states the contents of the P661N ENG package.** There is no file list, no leaked ENG scatter, and nobody claiming to have opened it on an indexed open forum. The package contents = **not yet reached / unverified** (paid, and not purchased under the limits of this task).

### 1.3 What Transsion ENG packages *generally* contain — from documented ENG/engineering-build patterns

No file-by-file leak of another Transsion model's ENG contents was found in the open sources swept; what is documented is **the nature of the `eng` build variant in AOSP** and **the nature of Engineering ROMs in general**, plus Transsion tooling context. Keep a strict separation between general facts and guesses:

**General facts (open sources, not P661N-specific):**
- The `eng` build variant in AOSP: `ro.secure=0`, `ro.debuggable=1`, `checkjni=1`, adb active by default, installs modules tagged `eng/debug/development`, user optimizations disabled. `userdebug` sits in between (debuggable, without built-in root by default in the AOSP explanation; some summaries describe eng = built-in root). Source: AOSP build-variant documentation as quoted by ExchangeTuts/Packt.
- Engineering ROMs in general (Xiaomiui's explanation, applicable across brands as a concept): factory ROMs for hardware verification — containing hardware test apps (display, camera, sensors, Bluetooth, Wi‑Fi, speaker, vibrator, RAM/storage speed), based on the device's release Android version, used by the factory/service technicians, not for daily use.
- Transsion MTK-format firmware in general: a scatter package (`MTxxxx_Android_scatter.txt`) + per-partition images (preloader, boot, lk, vbmeta, super, etc.) — the same pattern is visible in Hovatek's component list for an Infinix model (boot/recovery/dtb/lk/logo/MD/scatter/preloader/APDB listed separately). Source: Hovatek Infinix X688C component list.
- The official Transsion tool (Software Download / SWD / Aftersale Tool) is indeed designed for secure-boot Transsion devices and carries internal authentication routines, unlike plain SP Flash Tool, which stops at `STATUS_SEC_AUTH_FILE_NEEDED`. Sources: Hovatek SoftwareDownload tutorial; FlashGuideHub Transsion SWD guide. **This is a fact about the tool, not evidence about the ENG contents.**

**Guesses OFTEN claimed in the community but NOT proven for this package (do not treat as facts):**
- "The ENG contains a different DA / an engineering DA" — **unverified** for the P661N and for other Transsion ENG packages in the open sources swept. A DA is a tool/SPFT component, not normally a ROM component; there is no evidence an ENG ROM carries a special DA.
- "An engineering preloader does not check signatures" — **unverified, and conceptually doubtful**: the preloader signature check is performed by the BROM against the preloader; an ENG that passes on a retail device is more likely to do so because its ENG preloader is **still factory-signed** (signed with the OEM key) — a documented analogy from the Samsung world: *engboot* is an **official** engineering bootloader that passes checks precisely because it is official/signed, not because checking is disabled (XDA, engboot discussion). For the P661N: there is no evidence either way yet.
- "A different scatter" — partly plausible (a 2.00 GB package vs ±5 GB stock shows the ENG is **smaller** → most likely not a full stock image set; it could be a subset of partitions / an eng build without a full super), but its scatter layout is **unknown**. The size difference is the only hard clue available.
- "An internal tool is included in the package" — unverified; no listing mentions a companion tool.

**Part 1 verdict:** The P661N ENG = a real package (two independent paid listings, consistent metadata), contents **unknown and not yet reached**. Its strategic value for the AIO project **cannot be assessed** until somebody opens it; any claim that the ENG = a "free BROM key" is speculation without evidence as of 27 Nov 2026. Confidence: high for the existence of the listings; **low/none** for all claims about the contents.

---

## 2. BRICK-CLASS MAP FOR THE P661N / MT6833 TRANSSION

### Summary table

| # | Class | Key symptoms | Mode still alive | Proven solution (route) | Evidence status |
|---|---|---|---|---|---|
| a | dm-verity corruption / "Your device is corrupt" | Corrupt warning screen, press power to continue / powers off after 5 seconds, bootloop | Fastboot (if lk is intact), sometimes only BROM | Flash stock vbmeta / vbmeta with `--disable-verity --disable-verification` in fastboot; if fastboot is gone → full signed flash via an auth tool | Proven on MT6833 (Hovatek P661N case for the symptoms; generic MT6833 fix) |
| b | "The system has been destroyed" | Destroyed text, bootloop into fastboot | Fastboot | Flash disable-verity vbmeta + matching stock images; on Xiaomi-MTK: unlock again + clean flash | Generic MTK (a characteristically Xiaomi term; **no P661N case with exactly this text found**) |
| c | Orange State | "unlocked and can't be trusted… boot in 5 seconds", **still boots normally** | All | Not a brick: leave it, or hide the text via an lk edit (cosmetic, risky), or relock under full-stock conditions | Proven on the P661N (community: Orange = a normal UBL sign) |
| d | Red State | "failed verification… reboot in 5 seconds", bootloop, does not enter the system | Fastboot sometimes present but **cannot unlock if already locked**; BROM rejects the DA | Flash **full factory-signed firmware** via an auth tool (paid AMT in the proven case); free routes (SPFT/mtkclient) fail on a secure MT6833 | **Proven on the P661N** (an XDA case by a P661N owner + a twin X6711 MT6833 case) |
| e | Yellow State | Boot image verified with an alternate key (custom keystore), usually still boots | All | Flash back OEM-signed stock boot/vbmeta, or accept it as an effect of a non-OEM-signed custom kernel/recovery | Generic MTK (no indexed P661N case) |
| f | Bootloop after flashing lock | After locking → fastboot bootloop, `flashing unlock` rejected | Fastboot (limited) | Prevention = the community safe-lock protocol; proven recovery only via an auth tool (AMT) / service route; **the community member's case: no public follow-up found** | Proven on the P661N as an occurrence; free solution **unverified** |
| g | Only fastbootd, fastboot (bootloader) dead | `adb reboot fastboot` enters, `reboot bootloader` fails/loops | fastbootd (userspace) | Flash logical partitions (super etc.) via fastbootd; restore boot/vendor_boot/lk from stock so bootloader fastboot returns; if lk is damaged → BROM/auth | Generic MTK/Android (no specific indexed P661N case) |
| h | Only recovery | Always enters recovery, the system never boots | Recovery (stock/custom), often also fastboot | Wipe data; sideload/flash stock super; from custom recovery flash full firmware; P661N community: boot to fastboot → erase userdata → flash super → `-w` | Partly proven on the P661N (Telegram community recipe, summarized in the previous research wave) + generic |
| i | Dead after flashing the wrong preloader | Completely dead: no charging, no vibration, PC sometimes only sees a brief BROM port / does not detect it at all | BROM (if it still appears) / test-point | Flash the **correct preloader for that model/build** first via SPFT/an auth tool, then full signed firmware; if the PC does not detect it at all → solder/test-point to force BROM (Hovatek) / chip-off (Indonesian technician case) | Generic MTK (Hovatek mechanism) + proven on the P661N for chip-off as a paid/technician last resort |
| j | NVRAM/IMEI lost after a format | IMEI null/invalid, `*#06#` empty/FFFF, baseband unknown, SIM not detected | System boots normally | Restore **that device's own NVRAM/NVDATA backup**; baseband unknown → flash stock (secro) first; rewrite **its own original IMEI** via Modem META / SN Writer / Android Utility (P661N case: Android Utility v168 + paid UAT Pro) | **Proven on the P661N** (Martview: P661N IMEI repair "Successfully Done", IMEI read as `FFFFFFFFFFFFFFF`) |
| k | FRP after a reset without the account | Wizard stops at old Google account verification | Recovery/wizard; META/BROM for tools | Legitimate: sign in with the owner's own Google account / proof of ownership at an official service center. Technicians: Remove FRP via a tool (paid TSM proven in a P661N log; HalabTech sells "FRP Unlock Android 15 Free 2025 Solution" 339.87 KB — contents unverified) | Proven on the P661N for the paid-tool route (TSM log); HalabTech "free" route **unverified** |

### Detail per class

**(a) dm-verity corruption / "Your device is corrupt"**
- Exact symptoms (P661N case, Hovatek thread-46669, reported by a forum user): flashing the wrong vbmeta → bootloop + "dm-verity corruption" text, can no longer enter fastboot/bootloader, SP Flash Tool stops at `0xC0060003 STATUS_BROM_SEND_DA_FAIL`, mtkclient struggles to enter Preloader/BROM. That thread **records no successful resolution** — the last update (Feb 2026) was still asking for news. This is important evidence: variant (a) that has already lost fastboot on the P661N **has no documented free solution yet**.
- If fastboot is still present: a generic fix proven on other MT6833 devices (Hovatek thread-31664, success report on an MT6833 Revvl 6 5G): `fastboot oem cdms`, and/or `fastboot --disable-verity --disable-verification flash vbmeta vbmeta.img` from the stock ROM, then reboot.
- Cause: vbmeta/boot not matching the AVB chain (vbmeta damaged/wrong/partially written — the same pattern documented in detail in the MT6765 Rabbit R1 case: partially written vbmeta + relock = total rejection).

**(b) "The system has been destroyed"**
- This is **Xiaomi terminology** (it appears as a fastboot/AVB error on Redmi/Mi). On Xiaomi MT6833 (Redmi 10 5G, same SoC): cause = flash_all_lock on different-region firmware / vbmeta signature failure; solution = force fastboot (Vol Down+Power), unlock again, clean flash. For the **P661N/Transsion not a single report with exactly this text was found** — its Transsion counterparts are Red State (d) and dm-verity corruption (a). Status: Generic MTK, **do not map it 1:1 onto the P661N**.

**(c) Orange State**
- Hovatek/GetDroidTips definition: the device is unlocked, verification is skipped, text "Your device has been unlocked and can't be trusted… Your device will boot in 5 seconds" — **the device still boots normally; this is not a brick.**
- In the P661N community, Orange State is a normal marker after UBL. "Removing" its text (hex-editing lk.bin, zeroing the string, patching the 5-second delay) is cosmetic and has been reported to be able to fail hash checks/fail to boot if flashed via certain tools — not recommended as a "solution".

**(d) Red State — the most documented class on the P661N**
- Definition: the device is in a locked/verified state but the boot image fails verification → "Your device has failed verification and may not work properly… Please download image with correct signature or disable verified boot… Your device will reboot in 5 seconds", bootloop.
- P661N case (XDA, a P661N owner): after tinkering with OEM unlocking, a restart → Red State; tried MTK Auth Bypass, SP Flash Tool, MTK Bypass Utility, mtkclient — **all of them failed**, unresolved for weeks in that thread.
- Twin MT6833 Transsion case (Infinix Note 30 5G X6711, the same XDA thread): root → flash boot/super via fastboot → **relock** → Red State + bootloop, fastboot present but cannot unlock (already locked). **Resolved with the AMT tool (paid)** with a technician's help. Recorded free-route error: `STATUS_BROM_CMD_SEND_DA_FAIL (0xC0060003)`; thread note: Dimensity 6080/MT6833 "doesn't have a DA file" publicly (referring to mtkclient issue #1224), DA/auth only available in AMT/UnlockTool etc.
- Hovatek guidance aligns: Red State → flash **factory-signed firmware** (mtkclient+SPFT are mentioned for models whose DA is available — that condition is what fails on the P661N).
- P661N Telegram community (previous research wave): Red State → "use AUP, and SPAM reboot to fastboot" — AUP works here because fastboot can still be coaxed out, not because BROM is free.

**(e) Yellow State**
- Hovatek/GetDroidTips definition: the boot image is verified with an **alternate keystore** (a non-OEM key, e.g. a custom key/custom AVB). The device usually still boots with a warning. There is no indexed P661N case on the open web; on the P661N this class is practically rare because its custom kernel/recovery ecosystem uses the disable-verification route (→ Orange/dm-verity), not a custom keystore. Generic solution: restore OEM-signed stock boot/vbmeta, or keep it if intentional. Status: Generic MTK.

**(f) Bootloop after flashing lock — a community member's case (Mar 2025)**
- Occurrence (from Telegram community notes already researched in the previous wave, not the open web): the member downgraded via AUP → the bootloader **locked immediately (auto-lock)** → fastboot bootloop → **could no longer unlock**. Group suspicion: lk was hit / there was a non-stock partition at lock time. A code audit of AUP v165 (this project's internal research) proved AUP **does not have** an auto-lock feature in its flash path; the difference in fate between another member (success) and this member (brick) = **the device's condition when the manual lock was performed** (all slots stock + boot test first vs not yet clean).
- The safe-lock protocol published by the community (a community member, 24 Mar 2026, "tested"): reset in custom recovery → flash full firmware (AUP) → **boot into the system first and make sure stock is normal** → factory reset from Settings → enter fastboot → check `current-slot` must be `a` → `fastboot flashing lock` → automatic wipe → initial setup; success sign = no Orange/Red State.
- **Follow-up on this member's case: NOT FOUND on the open web** (indexed XDA/GSMHosting/Hovatek/Facebook do not contain its continuation). Whether that phone eventually came back to life and how = **unknown from public sources as of 27 Nov 2026** — do not make it up. What is proven from the parallel case (X6711 on XDA): a similar post-relock brick **came back to life via paid AMT**. For this member personally the status is: **unverified / no public follow-up**.

**(g) Only fastbootd works, bootloader fastboot is dead**
- Generic mechanism: fastbootd runs from recovery/userspace (it can flash logical partitions inside super), bootloader fastboot runs from lk. If lk/boot/vendor_boot is damaged, the device may only reach fastbootd. Fastbootd **cannot** flash physical boot-critical partitions (lk, preloader, vbmeta outside certain logical ones, etc.) and cannot unlock.
- Generic handling: use fastbootd to restore super + boot + vendor_boot from one whole stock build, reboot, then try entering bootloader fastboot; if lk is the damaged part, fastbootd is not enough → BROM/auth route.
- **There is no specific indexed P661N case** for exactly this pattern. Status: Generic MTK/Android. (Project note: this is an important design gap for AIO — fastbootd alive ≠ the device can be fully rescued phone-to-phone.)

**(h) Only recovery**
- Symptoms: every power-on enters recovery (stock/custom), the system never boots — generally after a wipe/failed super flash/corrupt userdata.
- P661N community recipe (Telegram, previous wave): from fastboot erase userdata → flash super → `fastboot -w` → reboot; Hovatek thread-49411 variant (a real P661N case, 2026 discussion): "boot to fastboot and flash only super inside Global using fastboot" or TWRP v612, which can decrypt data, to flash super.img. The P661N firmware structure does indeed have two scatters (the outer one + one inside the Global folder, super is in Global) — confusion about this is documented in the same thread.
- From stock recovery alone (without fastboot/custom): the only legitimate options are wipe data/factory reset; official Transsion OTA sideload is not published for the P661N. Status: partly proven on the P661N (community recipe + Hovatek discussion), not one complete named case report.

**(i) Dead after flashing the wrong preloader**
- Hovatek mechanism (the "revive a totally dead Mediatek device" guide): a corrupt/wrong preloader = a completely dead device (does not boot, does not charge, power does not react). A secure-boot device can also die if flashed with an **unsigned** file — even a backup from a unit of the same model — and only recovers with **factory-signed** firmware.
- Generic MTK solution ladder: (1) false empty battery → charge for a long time; (2) flash the correct preloader first via SPFT, the device should at least vibrate, then flash the rest; (3) interrupted flashing = stuck flash mode, there is a battery-removal/button-press procedure; (4) **extreme dead boot** (PC does not detect it at all) → solder/test-point to force BROM detection.
- On the P661N, ladder step (2) is blocked by the same DA/auth as class (d): the correct preloader alone is not enough without a DA that the BROM accepts. The last resort **proven on the P661N**: chip-off — Alifa Flasher (FB, Indonesian technician) brought a bootlooping P55 5G back to life by disassembling it and flashing the UFS chip directly, the device shown alive and normal in the video (About phone P55 5G/Android 13/Dimensity 6080). That is a paid technician service + UFS tooling, not a free software route.

**(j) NVRAM / IMEI lost after a format**
- Symptoms & cause (Hovatek thread-116 + thread-49301): `Format All + Download`/formatting the NV partitions erases Secro/NVRAM/NVDATA → IMEI null/invalid, baseband unknown, SIM/network dead. Hovatek in 2026 reaffirmed: avoid format all, back up NVRAM/NVDATA first, use the correct firmware build.
- Proven P661N case (Martview-Forum, "Solved — Tecno P55 5G (P661N) Imei Repair Successfully Done by Android-utility-v168.00.6688"): the log reads a P661N MT6833 with **IMEI1 `FFFFFFFFFFFFFFF`** (IMEI lost), the repair is declared successful with Android Utility v168; the follow-up discussion: stock flashing uses **UAT Pro (paid)**; Android Utility **cannot** flash P661N stock; the question "free tool to flash the P661N?" was answered only with "Try [SP Flash Tool]" with no success report.
- Legitimate ladder: (1) baseband unknown → flash stock (secro) to restore the baseband; (2) restore **that device's own nvram.bin/nvdata.img backup** (Hovatek thread-23412 pattern); (3) rewrite **that device's original IMEI** via Modem META / SN Writer / an official tool.
- **Legal/ethical boundary (recorded as tasked):** the only legitimate thing is restoring the identity **belonging to that device itself** (the IMEI printed on its unit/box). Changing, inventing, or cloning another device's IMEI is prohibited in many jurisdictions (including Indonesia) and is **not** discussed as a solution here. A donor NVRAM backup from another unit also risks overwriting unique calibration/identity — do not use it as a generic "fix file".

**(k) FRP after a reset without the account**
- Symptoms: after a factory reset (recovery/Settings), the setup wizard stops at "Verify your account" — the previously synced Google account is required.
- Legitimate route (the only one recommended for the owner): sign in with the owner's own Google account; if forgotten, recover the account via Google Account Recovery; if that fails, official Transsion/itel service with proof of ownership.
- Evidence of the technician route on the P661N: a TSM Tool Pro log (official TSM FB) shows a P661N on Android 13 detected via MediaTek USB VCOM and **`Removing frp lock [META-TRN] : OK`** + META factory reset OK — **proven for a paid tool (TSM)** in META mode, not BROM. Octoplus FRP Tool v3.0.0 (Mar 2026) also added Reset FRP support for the Itel P55 5G (P661N) — a paid dongle.
- "Free" claim: HalabTech sells a listing `Itel P661N FRP Unlock Android 15 Free 2025 Solution` (339.87 KB, 26 Oct 2025, visits 58) — the word "Free" is in the file title on a **paid** site, the contents cannot be checked → **unverified**. A video/FB post on an Android 13 wizard bypass (Quick Share → Settings → Accessibility route, 17 Apr 2025) shows the process through to the home screen for **Android 13**; its applicability on the latest security patch/Android 15 is not proven (wizard holes are generally closed per patch). This document does not contain its bypass steps — only the evidence verdict.

---

## 3. FREE-UNBRICK CLAIMS — SWEEP & VERIFICATION

### 3.1 List of claims found

| # | Claim / source | Claim content | Evidence of result? | Verdict |
|---|---|---|---|---|
| 1 | **XDA — X6711 case (MT6833 Transsion) + P661N comment** | The asker looks for a free way; community answer: a "professional paid tool (rent tool… under $5)" is needed; a P661N user reports all free tools failing for weeks | The evidence is actually **negative**: free routes failed, a paid one (AMT) completed it (for the X6711) | **Free claim: REFUTED for secure MT6833 Red State.** This is the strongest anti-clickbait source. |
| 2 | **Hovatek thread-46669 (P661N, dm-verity)** | Suggestion "Use MTK Utility to crash preloader to BROM" | The reporter replied it still failed ("USB not recognized", BROM error persisted); the thread hangs without success (Feb 2026 update asking for news) | **Unverified** (the suggestion was never proven in that case) |
| 3 | **Hovatek thread-49411 (P661N, stock flashing)** | Discussion of flashing via fastboot/Global super; a member's warning: above the 2024 security patch "even unlock tool will not be able to flash… you will need auth from server… tool with credit like TSM or TFM" | This is a discussion about a device **still alive/unlocked**, not a hardbrick; and its content actually affirms server auth for new builds | **Not evidence of a free hardbrick unbrick.** Supporting evidence that builds ≥2025 are increasingly closed |
| 4 | **YouTube "iTEL P55 P661N Flash File … flashing AMT Tool hang on logo fixed"** (Ck mobile care) & **"P661N Fastboot Mode Fix, Hang on Logo Fix, Flash With AMT Tool"** (BJ Software) | Successful P661N flashing | The tool used is **AMT (paid)** per their own titles | **Proven — but PAID.** Not a free claim; strengthens the AMT route |
| 5 | **YouTube "ITEL P55 5G ARRIVAL UNBRICK …"** (Ahmadsoft, online root/flashing service) | Title uses the word "UNBRICK" | A **paid service** channel (online root/flashing service); no free file shared in the indexed description; "arrival unbrick" = a service advertisement | **Unverified as free** — a service advertisement, not a free tutorial |
| 6 | **YouTube Phoenix Service Tool V7.0.5 (2025)** | "Now supports Itel P55 5G (P661N)… All Features Are Currently FREE, No credits required", link via bit.ly, RAR password "watch in the video" | Model-support + free claim **from a tool promo video**; no independently verifiable complete demonstration of a hardbricked P661N coming back to life; the distribution pattern (shortlink + password in the video) is characteristic of download monetization | **Unverified.** "Free" here = a third-party tool's marketing claim, not evidence of a P661N unbrick |
| 7 | **YouTube "Infinix \| Tecno \| Itel MTK Flashing By Phoenix Service Tool"** | Transsion Preloader/BROM flashing "safely", MTK V5/V6, Android 12–15 | General Transsion, **not a P661N hardbrick demonstration** | **Unverified for the P661N** |
| 8 | **YouTube hard-reset/FRP P661N** (Jahid Frp Unlock, JAVED-MOBILE, etc.) | "Hard reset" / "FRP bypass" P661N | This is **not an unbrick** — a live device being reset / the FRP wizard. It often appears in "hard brick" searches because of SEO | **Not an unbrick claim** (wrong category, do not quote as evidence) |
| 9 | **ISP/UFI/EasyJTAG "Dead Boot Repair" P55 5G** (Hardware ISP Solution BD, GSM Sanjoy, etc.) | Dead boot repair via ISP pinout | A **paid hardware** route (UFI/JTAG box, device disassembly); some videos even mislabel the model ("P611N") and only show a pinout/schematic, not a live unit | **Paid/hardware; weak evidence of result** (mostly schematic content) |
| 10 | **Alifa Flasher (FB, Indonesian technician)** | Bootlooping P55 5G "done flashing by prying off the UFS" | **There is evidence of the result**: the video shows the unit alive and normal (About phone + app drawer) after UFS chip-off | **Proven — but a paid technician service (chip-off)**, not free software |
| 11 | **HardReset.info / Dr.Fone-style "unbrick" pages** | Generic "How to unbrick ITEL P55 5G": charge, wipe cache, hard reset, restore Nandroid | Generic template content; does not touch hardbrick/BROM at all | **Category clickbait** — not a hardbrick solution, **unverified** for any brick beyond a light soft-brick |
| 12 | **ROMProvider / filefirmware etc. "unbrick" stock ROM pages** | Stock ROM "can be used to cleanly unbrick" | The same pages honestly split it: bootloader-unlocked → fastboot; locked/BROM → **official service account** / third-party tool. The stock file is free, **the hardbrick flash route is not free** | **Partly true (soft-brick/UBL), misleading if read as a free hardbrick route** |
| 13 | **A Facebook claimant — "flash without server, 2 people, AI help"** | A verbal/community claim from the task context | This wave's web sweep **found no trace at all**: no matching post, file, video, or thread | **Unverified, low credibility** — consistent with the initial assessment; do not repeat as fact |
| 14 | **4PDA / GSMHosting** | — | Indexed searches surfaced no P661N unbrick thread on either site (GSMHosting practically has no P661N results; 4PDA has no indexed thread for this model) | **Negative result** — no claim to verify there |

### 3.2 Consistent pattern across sources (high confidence)

1. **Not a single** P661N hardbrick case (Red State / completely dead / BROM) was found that is **proven** to have recovered via a free route (plain SP Flash Tool / mtkclient / MTK Bypass) — zero, from XDA + Hovatek + YouTube + Facebook combined.
2. Free failures always stop at the same point: DA rejected / `STATUS_BROM_CMD_SEND_DA_FAIL (0xC0060003)` / no public DA for the Dimensity 6080 (mtkclient issue #1224 referred to on XDA).
3. Everything **proven** to complete it is paid or physical: **AMT** (XDA X6711; P661N hang-logo/fastboot-fix videos), **TSM** (META FRP, P661N log), **UAT Pro / UnlockTool** (flashing/IMEI, Martview), **server-auth service** (Hovatek warning for patch builds ≥2025), **UFS chip-off** (Alifa, video evidence of a live unit).
4. The **free route genuinely proven on the P661N only applies while fastboot is still alive and the bootloader is unlocked**: two-slot fastboot full flash / the AUP scatter pattern (Telegram community, previous wave) and flashing Global super via fastboot (Hovatek thread-49411). Once fastboot is dead or the bootloader is locked in a corrupt state, the free door is closed according to all available evidence.
5. The word "FREE" in video/listing titles (Phoenix, HalabTech FRP) was **never** accompanied by independent evidence of a hardbricked P661N coming back to life.

### 3.3 YouTube method note

The YouTube sweep was done via two routes: (1) web search results (indexed titles/descriptions/channels), and (2) **direct yt-dlp** (`ytsearch8:` per query, 27 Nov 2026) for the queries `itel p55 5g hard brick`, the Indonesian dead-phone query for the P55 5G, `p661n unbrick`, and `itel p55 5g dead boot flash` — the top 32 videos were checked by title/channel/views:

- `hard brick`: Gadget Lover (hard reset, 43k views), Jahid/JAVED (FRP), NC TECH (restart problem), Technobuzznet (**generic** MTK unbrick, not P661N) — no P661N BROM tutorial.
- The Indonesian dead-phone query: Indonesian results were instead hardware — display, constant restarting (Armada Phone Repair, 3.6k views), "Itel phone completely dead, brought back to life" (TEKNISI NDESO, 12k views — **generic Itel, not P55 5G**), Minang Flasher (a P55 NFC completely dead after falling in a river = water/hardware damage). No software flashing of a dead P661N.
- `p661n unbrick`: two AMT videos (Ck mobile care 5.4k views; BJ Software) — paid per their titles; Ahmadsoft "ARRIVAL UNBRICK" (online service); Al fatah aja "Flash ITEL P55 5G in a constantly restarting condition" (3.1k views — a restart/soft-brick case, not a BROM hardbrick).
- `dead boot flash`: entirely ISP pinout/UFI/EasyJTAG hardware (some mislabeled "P611N"), with no software demonstration.

The yt-dlp conclusion **strengthens** the web search: dominated by hard reset, FRP, paid AMT, ISP hardware, and tool promotion — **there is no** free P661N BROM tutorial video with a dead-unit → live-unit demonstration. Transcripts were not downloaded because no specific free-claim candidate passed the title filter for deeper checking; if a candidate appears later (video ID), transcript verification remains mandatory before quoting it.

---

## 4. IMPLICATIONS FOR THE AIO APPLICATION (summary)

- The class map above affirms the application's honest limits: class (c) is not a brick; (a)/(h) can be helped **if fastboot is alive**; (g) fastbootd alone = partial help (logical partitions); (d)/(f)/(i) without fastboot = **beyond the proven reach** of any free application today — the market's proven answers are AMT/service/chip-off.
- ENG firmware is **not** a shortcut that can be promised: its contents are unknown, and there is no evidence it carries a permissive DA/preloader.
- Every new "free unbrick" claim for the P661N must pass the same test: evidence of a live unit + shared files + independent reproduction. Until that exists, its status is "unverified".

## 5. MAIN SOURCES

- HalabTech ENG P661N: https://support.halabtech.com/index.php?a=downloads&b=file&id=847520
- HiUnlock ENG P661N: https://support.hiunlock.com/index.php?a=downloads&b=file&id=16266
- HalabTech FRP P661N: https://support.halabtech.com/index.php?a=downloads&b=file&id=1010510
- Hovatek state warnings (Orange/Yellow/Red, dm-verity): https://www.hovatek.com/forum/thread-31664.html
- Hovatek DA request P661N / dm-verity corruption: https://www.hovatek.com/forum/thread-46669-post-241437.html
- Hovatek flashing stock ROM P55 5G (2026 discussion, two scatters, server auth): https://www.hovatek.com/forum/thread-49411.html
- Hovatek stock ROM P55 5G: https://www.hovatek.com/forum/thread-49811.html
- Hovatek revive dead MTK / preloader: https://www.hovatek.com/forum/thread-286-post-592.html
- Hovatek IMEI repair MTK: https://www.hovatek.com/forum/thread-116.html
- XDA relock → Red State, AMT fix (X6711) + P661N case: https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/post-89728233
- Martview IMEI repair P661N (Android Utility v168, UAT Pro): https://www.martview-forum.com/threads/tecno-p55-5g-p661n-imei-repair-successfully-done-by-android-utility-v168-00.6688.132280/
- GetDroidTips state warnings MTK: https://www.getdroidtips.com/orange-yellow-red-state-warnings-mediatek/
- ROMProvider P661N (service-account vs fastboot route split): https://romprovider.com/firmware/itel/P661N/
- PHCorner P661N (UBL, vbmeta disable-verity, Needrom for stock): https://phcorner.org/threads/2196565/
- YouTube Phoenix "free" P661N: https://www.youtube.com/watch?v=udbR-kZXrAs
- YouTube AMT P661N: https://www.youtube.com/watch?v=30EEi376j24 and https://www.youtube.com/watch?v=QzV53hDwYDY

*Honesty note: some search-engine crawl dates show the year 2026 (an index artifact); the dates quoted in the body of the document are the dates stated on the page/thread itself where available. The community member's case and the safe-lock protocol come from this project's Telegram community research (previous wave), not the open web — marked as such where they appear.*
