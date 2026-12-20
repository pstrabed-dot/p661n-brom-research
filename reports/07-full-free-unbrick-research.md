# Full-Free Unbrick Research Report: Itel P55 5G (P661N) — 19 Dec 2026

Instruction from the project owner, 19 Dec 2026: find another way to fix a bricked Itel P55 5G phone that is FULL FREE, exhaustive and multi-angle.
FULL FREE criteria: no credits, license, dongle, tool rental, paid remote service, or paid service.
Hardware/test point/chip-off and warranty/service center options are recorded separately, not as the main answer (the project owner rejects hardware for the case of the bricked reference unit).
Method: 8 parallel research angles (exact P661N evidence; sibling Transsion MT6833 devices; open-source tools/exploits; public DA/auth/ENG; preloader-mode path without auth; free/trial tool claims; official path; hardware), public sources only, with no login/messaging/downloading cracks/paying/flashing. Checked in the early hours of 19 Dec 2026, Western Indonesian Time (WIB).

## FINAL VERDICT

**There is no PROVEN FULL FREE way for the condition of the bricked reference unit** (P661N, MT6833, UBL off, black screen, preloader PID_2000 alive, fastboot does not enter). Confidence: **High** for the public space that was swept; this is not absolute proof that no private/closed way exists.

**The strongest candidate that has never been tried properly and is free:** restore one coherent set of stock images (one complete package, version ≥ the last version that ran, v612+ line) through the stock DA that was **already accepted** in preloader mode (SLA inactive), preceded by read-only readback/expdb to prove whether the current flash contents are a mix of versions/slots. Label: **PLAUSIBLE, UNPROVEN, medium-high confidence (±65–70%)** that the previous failure is better explained by an incoherent set/slot/ARB than by a DA write gate. This is the only free software candidate with a sensible mechanism that has not been eliminated.

**What changed from the previous verdict:**
1. The barrier map has narrowed: it is not the chipset (kamakiri on MT6833 is proven on Xiaomi), it is not SLA (inactive on the bricked reference unit), but rather (a) the BROM entry gate that Transsion closed post-2023, and (b) the unclear question of whether writing a coherent stock image set through the DA that already passed has truly been tried to completion.
2. Official Phoenix verified: Transsion MTK Auth **5 credits, server Online** when checked on 18 Dec 2026 at 22:41 UTC; the 0-credit item is only firmware download. The official V7.0.5 free claim falls.
3. The AMT Transsion server was **Offline** when checked on 18 Dec 2026 at 22:08 UTC — do not buy AMT credits now.
4. The DA `Tecno_Infinix_MT6833_Sec_2024_patch.bin` is proven to exist and to run in Transsion MT6833 preloader (FRP erase), but it only circulates as paid/locked to a tool; the free Sec-2024 package is proven to be MT6768 only.
5. TFM "Pesto" is a paid vendor claim that names the P661N exactly, with an opaque mechanism and no P661N success log; it is not full free.
6. Official path: there is a Carlcare "free software" promo and a Smart Locker "free out-of-warranty service fee" promo until 31 Dec 2026 whose terms are not public — worth asking about directly, recorded separately.

## PROVEN CONTEXT (not a new finding)

The bricked reference unit: UBL off, black screen after a wrong scatter flash to mcupm, preloader PID_2000 handshake OK, HW 0x0989, config 0x5 (SBC+DAA active, SLA inactive), stock DA MT6833_2.bin accepted at Stage 3a, UFS readable, fastboot does not enter. Crash preloader, button combinations, AUP, Penumbra image installation, and TFM crash preloader all failed. The AMT server was never on for the P55 5G in the case of the bricked reference unit. Phoenix requires a minimum of 5 credits; remote service was offered at 240 (group screenshot, 19 Dec 2026). Kamakiri2/AIO is unproven on a bricked P661N. Carbonara is dead on the healthy reference unit. CVE-2025-20730 is plausible in the preloader parser but does not cure a brick.

---

## ANGLE 1 — Exact P661N success evidence

Verdict: no public full-free evidence was found for a UBL-off, preloader-only brick. High confidence. All verified successes fall into these categories: paid auth/remote service, UBL on + fastboot, bootloop/red-state rather than a black-screen brick, or hardware.

- Remote auth flash P661N (11 & 28 May 2026, Facebook): "unbricked via auth flash", "auto-restart issue was fixed via an auth flash" — paid, not a black-screen brick, with no log/PID/UBL. PLAUSIBLE, FALLS for the bricked reference unit. https://www.facebook.com/groups/1442778705795443/permalink/35872944762352064/ ; https://www.facebook.com/groups/779967843500098/permalink/1315563119940565/
- Free AUP flash v124→v612 PROVEN only with UBL on + fastboot: "i successfully flashed v612 firmware on my ITEL P55 5G using android utility pro", with the requirement "unlock bootloader and be on fastboot". FALLS for the bricked reference unit. https://www.hovatek.com/forum/thread-49411-page-6.html
- Exact P661N failures strengthen the verdict: Hovatek thread-46669 (0xC0060003 STATUS_BROM_SEND_DA_FAIL, crash preloader failed), thread-48005 (red-state, bypass failed), thread-48043 (blank detected, crash "successful" but the screen stayed black, never flashed/booted successfully — crash ≠ proven BROM 0003), XDA Sep 2024 ("only AMT Tool can fix it"). PROVEN free failure.
- AMT log for P55 5G, 27 Jun 2026: PreLoader VCOM COM13, MT6833, "Fail / Server Offline". PROVEN server dependency. https://www.facebook.com/groups/amtofficial/permalink/27336711119345693/
- Clickbait claims fall: the old ROM2Box bypass "Don't work on 2024 security patch and above"; the Phoenix video "All Features Are Currently FREE" with no P661N log; firmware pages claiming "unbrick dead issue" with no UBL-off flash log.
- Swept: ID/EN/RU/ES/AR/HI queries, Hovatek, XDA, GSM-Forum, public Telegram, YouTube, GitHub issues, public Facebook.

## ANGLE 2 — Sibling Transsion MT6833 devices

Verdict: there is no proven free unbrick on any Transsion MT6833 device (LH8n, X6711, X6832, P661N). High confidence (85%).

- Xiaomi MT6833 works: Redmi Note 13 5G gold (Dimensity 6080, config 0x7 SBC+SLA+DAA) unlock via kamakiri BROM PROVEN 2026; camellian config 0xe7 flash via mtkclient PROVEN. The absolute requirement is BROM 0003 enumeration. https://droidwin.com/unlock-bootloader-on-xiaomi-via-exploit-no-account-168-hours-wait/ ; https://xdaforums.com/t/solved-no-recovery-no-fastboot-is-there-a-way-back.4506697/
- Tecno Pova 5 Pro LH8n with identical config 0x5: crash failed with `DAA_SIG_VERIFY_FAILED (0x7024)` even with UBL on. PROVEN FAILURE, an exact mirror of the P661N. https://www.hovatek.com/forum/thread-47375.html
- Infinix Note 30 5G X6711: cannot enter BROM, bypass failed, revived only via paid AMT. PROVEN. https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/post-89728075
- Field explanation: "transsion patched device... Brom mode lock... stuck at preloader mode" for post-2023 updates. PLAUSIBLE as a mechanism, consistent with all logs. https://xdaforums.com/t/bricked-infinix-note-30-5g-after-flashing-twrp-and-gsi-cant-install-mtk-drivers.4718286/
- The path vendors claim works: **Preloader Exploit V2/V3/V4** (UnlockTool, UMT, NCK, Infinity, TFM) attacks the live preloader — exactly the condition of the bricked reference unit — but it is closed, licensed/dongle-based. Consistent VENDOR CLAIM, FALLS as full free. A long-term reverse-engineering candidate, not a ready-to-use solution.
- Heapbait/Carbonara fall for Transsion MT6833 (V6 / boot_to patched).

## ANGLE 3 — Open-source/free tools + exploits 2024–2026

Verdict: there is no proven open-source tool for the condition of the bricked reference unit. High confidence.

- mtkclient is active (crawl 17 Dec 2026), an MT6833 payload exists, protocol V5/XFlash, but the exploit path assumes BROM. FALLS without BROM 0003. https://github.com/bkerler/mtkclient
- Penumbra v2.0.0 (crawl 18 Dec 2026): Kamakiri2, HeapB8 (V6), Carbonara V5+V6, DA anti-rollback patch (only useful after an exploit opens the way). Its V5 exploit is Carbonara, which is dead on the healthy reference unit. https://github.com/shomykohai/penumbra/releases
- Kamakiri2 absolutely requires BROM, proven from the code (`ConnectionType::Brom`); there is no preloader-mode variant. PROVEN.
- HeapBait is V6 only, patched around Nov 2024; MT6833 = V5, so its attack surface does not exist. FALLS. https://penumbra.itssho.my/Mediatek/Exploits/Heapbait
- **Pesto (TFM)**: the v4.2.0 model list includes exactly "P55 5G | P661N | MT6833", "Force Detect Preloader", without authentication — but the free TFM license covers only the Xiaomi brand; Itel requires paid activation. The mechanism is not disclosed; the most economical inference: a vendor label for a V5 path (possibly Carbonara/a variant + their server). VENDOR CLAIM, not full free, with no P661N success log. https://tfmtool.com/downloads ; https://forum.gsmhosting.com/vbb/f1119/tfm-tool-pro-added-4-0-0-mtk-v5-v6-xiaomi-infinix-tecno-oppo-realme-many-models-free-3458123/
- Fenrir is archived/dead, Kaeru is ARMv7, Sprig needs bl2_ext + an LK flash — a chicken-and-egg circle. FALLS.
- ELF-RC cert2 is an offline image-building toolkit; it needs a flash path/UBL. It is not an entry point.
- Other CVEs (CVE-2026-20435 EMFI TEE, CVE-2025-20658 V6) are irrelevant/unusable.

One of three things must appear for the verdict to change: (1) a software way to force BROM 0003, (2) a new DA V5 exploit other than Carbonara from the fused preloader, (3) official Transsion auth/DA usable for free.

## ANGLE 4 — Public DA/auth/ENG

Verdict: there is no new full-free material after 13 Dec 2026. High confidence.

- `Tecno_Infinix_MT6833_Sec_2024_patch.bin` (273 KB): paid listing $2, password-protected (14 Jun 2026); proven used by UnlockTool to erase FRP on an Infinix MT6833 in preloader mode (27 Jun 2026). Not proven to be accepted by the bricked reference unit (ARB), to write images, or to boot with UBL off. FALLS as free. https://support.gsmxbook.com/file/tecno-infinix-mt6833-sec-2024-patch-bin-376 ; https://www.facebook.com/reel/4492516891019700/
- The free Hovatek package "Tecno Infinix Sec 2024 DA" contains MT6768 only, not MT6833 (X6711 request, 8 Nov 2026: "is MT6768 only and does NOT contain an MT6833 DA"; the MT6768 DA passes DAA but fails MT6833 DRAM init; a MediaTek-signed DA is rejected by DAA 0x7024). PROVEN strong negative. https://www.hovatek.com/forum/thread-50420.html
- The CM2 2024-08 set (DA_BR_MT6833, auth_sv5_24.auth) is dongle-locked and its DA is older than the stock DA of the bricked reference unit — likely hitting the same ARB wall.
- Phoenix: the old free claim falls; it is now 5 credits (see angle 6).
- Umbrage-repo: no Itel/Transsion/P661N template found. Worth monitoring. https://github.com/progzone122/umbrage-repo
- AMT dump repo (diablosat): Infinix/Tecno DA/auth folders exist, MT6833 is unverified, and file names are admitted to possibly have the wrong chip.
- The Penumbra/mtkclient SLA keyring is irrelevant: SLA on the bricked reference unit is inactive.
- P661N ENG remains a paid HalabTech listing of 2.00 GB, contents unverified, with no free mirror.
- Stock firmware v612/V641/V660 circulates (partly premium), scatter exists, embedded DA/auth is unproven; public evidence shows auth lives in Transsion's tool/server, not in the package.

## ANGLE 5 — Preloader-mode path without auth (the strongest candidate)

Verdict: restoring exactly-signed stock images through preloader mode has a real chance and, protocol-wise, is indeed the official path; the evidence from the bricked reference unit is better explained by an incoherent image set (version/slot/ARB/vbmeta) than by a DA write gate. PLAUSIBLE, UNPROVEN, medium-high confidence (±70%).

- SBC/SLA/DAA are separate: SLA inactive = no host server/account challenge; DA accepted = passes DAA; SBC active = the boot chain after flashing is strictly verified (images must be valid + coherent).
- What can be written is determined by DA2, not by the seccfg lock. Evidence from the bricked reference unit (DA sync, UFS readable, AUP once wrote) shows the DA2 write gate is practically open for ordinary partitions. STRONGLY PLAUSIBLE ±75%. Cross-note: the Penumbra image installation failure is not yet explained in detail; the stage 0 readback is what distinguishes it.
- MT6833 = DA V5/XFlash, not V6/XML. STRONGLY PLAUSIBLE ±85%.
- cert1/cert2 + img_auth_required: images from the correct stock package pass; validly signed images from another version can still fail coherence/ARB/vbmeta. A valid signature is not a coherent set.
- ARB is per-partition; specifically for the P661N, flashing V446 over V124 was answered with "if u try u will get blank" (Hovatek, 24 Feb 2026). Model-specific FORUM CLAIM, medium confidence.
- Dead fastboot means damage at/before LK or slot metadata pointing to a damaged set; pure vbmeta usually does not kill fastboot. STRONGLY PLAUSIBLE ±75%.
- Scatter does not automatically write both slots correctly; a full flash can write slot A while the active slot B is damaged. The strongest candidate not yet eliminated.
- Download Only can leave a mixed set; Firmware Upgrade is a candidate that may never have been tried properly; Format All + Download FALLS (erases nvram/IMEI/calibration).
- Explanation ranking: incoherent set ±70%, damaged active slot ±65%, incomplete set ±60%, GPT/PMT mismatch ±55%, pure vbmeta ±30%, DA write gate ±15%, hardware ±10%.

Safest/cheapest test:
- Stage 0, read-only, zero risk: readback+hash of GPT, misc, expdb, seccfg, preloader in both boot regions, mcupm_a/b, lk_a/b, tee_a/b, vbmeta_a/b, boot_a/b through the same DA; compare against one complete package (minimum version = last version that ran, v612+); read expdb img_auth_required/cert verify; parse vbmeta rollback; check the active slot in misc.
- Stage 1, minimal write: only partitions proven to mismatch, same package, both slots, Download Only, preloader unchecked, nvram/nvdata/proinfo/persist untouched, readback hash mandatory. Low risk.
- Stage 2 if PMT/layout is suspected: Firmware Upgrade with the same complete package, not Format All, preloader unchecked on the first attempt.
- Evidence that changes the verdict: readback not equal to what was written means a write/slot gate; expdb cert passes but it stops after that means tee/vbmeta/ARB; ARB reject means only a newer package; coherent contents + correct slot + cert passes yet still black means this path falls.

## ANGLE 6 — Free/trial tool claims, real costs as of 19 Dec 2026

Verdict: there is no proven full-free tool for device auth/flashing a bricked P661N. High confidence.

- Official Phoenix: Transsion MTK Auth 5.00 credits Online, Transsion FW Download 0.00 credits Online (crawl 18 Dec 2026 22:41 UTC); 1x auth is around $4.50-5.00. No P661N success log found. PROVEN paid.
- AMT: P661N is listed, activation $10/3 months + credits; live board 18 Dec 2026 22:08 UTC: Infinix/Tecno/Itel Mediatek Auth Offline. PROVEN paid + offline when checked. One secondary site says online; the official board is more authoritative.
- TFM activation is paid, paid-only with no free trial. UnlockTool $20/3 months, P661N unproven. Chimera $99.9/year, the P661N page only has Factory Reset/FRP/IMEI with no flash, FALLS. DFT/Hydra/UMT/Pandora/CM2 are dongle/license-based, P661N unproven. Trantools flashing is 5 credits per vendor claim. The TSM P661N log is only META FRP on a live device. TFT/Falcon/UST free claims fall.
- If the project owner chooses a paid path: Phoenix is the only one with a clear tariff + server online at the time checked + no activation/dongle. Do not buy AMT before the board is online.

## ANGLE 7 — Official free path (separate)

- There is no official Transsion/itel/Carlcare public free rescue/flash tool for the general public; Transsion Flash Tool/SWD needs a service account. SP Flash Tool is not a public MediaTek release; auth files are allocated to service centers. PROVEN.
- Free third-party P661N stock firmware is not official itel, and downloadable does not mean flashable with UBL off; the barrier is auth.
- Standard warranty is 12 months; a wrong flash = human error/modification, outside warranty even if the period has not expired. Official Carlcare policy PROVEN.
- Carlcare plausibly can auth-flash without replacing the board (service account holder, preloader alive), but counter price classification is not guaranteed; the risk of being directed to a mainboard replacement is real. Ask for a written estimate + approval for software flash only first.
- Official promos worth asking about: Carlcare free software (OSC/ASC-E, 12 Jan 2026) and Smart Locker free out-of-warranty service fee until 31 Dec 2026; whether they cover a bricked auth-flash is not written publicly. PLAUSIBLE, UNPROVEN.

## ANGLE 8 — Hardware (separate; the project owner rejects it for the bricked reference unit)

- No new evidence after 14 Dec 2026. A verified P661N test point is not yet public; Borneo MAIN BITMAP P661N (18 Oct 2026) is a paid vendor claim, contents/KCOL0 unverified; P611N material is not P661N, do not transfer it.
- The KCOL0-to-GND principle is real on MediaTek; the location is per board. UMT vendor: Force BROM may not work on new security, use Test Point instead; a valid preloader file is still needed.
- Config 0x5: SLA off, DAA remains; the stock DA has a chance of being accepted in BROM without an SLA server, PLAUSIBLE UNPROVEN (there is no test point → 0003 → DA accepted log for the P661N yet).
- ISP/chip-off UFS: the P661N pinout is not public, it needs a programmer + board-level technician, RPMB/encryption limits apply, and it carries the highest permanent risk. Not the main answer.

## SYNTHESIS & CROSS-VERIFICATION

Consistent across angles: the BROM gate is closed on post-2023 Transsion (angles 1, 2, 3), public exploits have no entry point in the fused V5 preloader (angle 3), free DA/auth has not leaked (angle 4), all auth tools are paid (angle 6). The only logical gap not closed by evidence is angle 5: the DA already passed and SLA is off on the bricked reference unit, so the question of whether a coherent stock set has truly been written correctly to the active slot has never been answered by readback/expdb. That is not a claim that it will certainly work; it is a free read-only test that decides it.

Resolved conflicts: AMT status (the official Offline board beats the secondary site); the Phoenix free claim (the official site's 5 credits beats old posts); the claim that the Pova 5 Pro works (the LH8n config 0x5 log failing with 0x7024 beats the group claim); crash successful (the screen stayed black, not proof of BROM 0003).

Full-free candidates ranked by plausibility:
1. Restore a coherent stock set via the preloader DA that already passed, starting with stage 0 readback/expdb. PLAUSIBLE, UNPROVEN, ±65-70%. Free, stage 0 risk is zero.
2. Reverse-engineer the Transsion PL Exploit V2-V4 into open source. PLAUSIBLE long-term, a large research effort.
3. Monitor: the Itel template in umbrage-repo, the Hovatek X6711 thread, a return of the Phoenix free promo, PoCs for CVE-2025-20730/2026-68669.

FALLEN, do not repeat without new evidence: mtkclient payload/crash, bypass_utility, MTK Auth Bypass, ROM2Box, button combinations, HeapBait, Carbonara, Fenrir/Kaeru/Sprig, random sibling DAs, the free Sec-2024 package (MT6768), Phoenix/TFM/TFT/Falcon/UST free claims, Format All + Download.

Evidence that changes the verdict: a UBL-off bricked P661N log containing mode/PID, the DA/auth used, the write operation, and the boot result, free with no credits/license/dongle. Or stage 0 results from the bricked reference unit proving a mixed set/wrong slot followed by a stage 1 boot, or conversely a coherent set still rejected so that the angle 5 path falls.
