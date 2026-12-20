# Web sweep report: ways to enter pure BROM PID 0x0003 on the Itel P55 5G P661N MT6833

Sweep date: 21 Dec 2026 WIB.
Question: is there a new or overlooked way that is **proven** to put the Itel P55 5G (P661N, MT6833) into pure BROM `0E8D:0003`?

## Verdict

**There is no new proven way.** As of 21 Dec 2026, not a single piece of public evidence was found that simultaneously shows: the P661N model explicitly, `0E8D:0003` enumeration, a BROM handshake, and then a successful operation/flash. Confidence is **high** for "no indexed public evidence exists" — this is not a claim of hardware impossibility, and not proof that no unpublished private success exists.

Locked context used as the comparison point: the Vol Up+Down combo on the healthy reference unit / the bricked reference unit produces preloader PID `0x2000`, not `0x0003`; crashing the Transsion 2023+ preloader fails/gets stuck; the P661N test point is not public, and the paid Borneo MAIN BITMAP has not been verified for a KCOL0 label; the project owner rejects the hardware route for the bricked reference unit's case, so the test point is recorded only as evidence/availability, not as an execution recommendation. The bricked reference unit: bootloader locked (UBL off), bricked, stuck in preloader `0x2000`.

Three independent paths were examined: (1) GitHub Penumbra/mtkclient, (2) Hovatek/XDA/GSM-Forum/Martview, (3) vendor claims from Cheetah/TSM/UnlockTool/UMT/Infinity/MDMFixTool. All three converge on the same verdict.

## Path 1 — GitHub Penumbra / mtkclient (free)

### Penumbra
- Repo created 2025-08-27, AGPL-3.0, README only claims support for the V5 (XFlash) and V6 (XML) protocols, unlock "on vulnerable devices", with no model/chipset list. MT6833 is V5, but is not mentioned explicitly; P661N is not mentioned. https://github.com/shomykohai/penumbra
- Releases v1.0.0–v2.0.0 added BROM setup EMI, Kamakiri2/linecode, HeapB8, the CLI `crash` command, Carbonara, BROM SLA challenge, and Remote Auth Signer. All of them **assume the device is already in BROM** or attack the DA/preloader; none claims to force BROM entry on a device whose USBDL is locked. https://github.com/shomykohai/penumbra/releases
- The v2 `boot-pl` code explicitly refuses to run outside BROM ("You can only run this command in Brom / Please reboot the device into Brom mode") — Penumbra uses BROM, it does not provide the entrance to it. https://git.kaerulabs.com/shomy/penumbra/blame/commit/b8b515babec6229afc24f24730d45ce5fd5970a0/tui/src/cli/commands/device/bootpl.rs
- The official FAQ acknowledges the auth wall: "No signer available" = mostly requires paid auth; BROM error `0x7017` needs an Auth file; SLA `0x1D0D` = needs online auth from paid tools or hope for a future exploit. https://penumbra.itssho.my/Penumbra/FAQ
- The latest indexed issue, 18 Dec 2026 (#180), is about licensing, not P661N BROM. https://github.com/shomykohai/penumbra/issues/180

### mtkclient
- Current README (repo re-created 2026-01-18): generic vol up/down + power instructions for brom mode — exactly the combo that on the healthy reference unit / the bricked reference unit produces preloader `0x2000`. The V6 bootrom-patched chipset list does not include MT6833 (treated as old V5); there is no P661N claim/test. https://github.com/bkerler/mtkclient
- Latest release v2.1.4.1 (18 Mar 2026): fix Carbonara check V6, heapbait 64-bit, fix MT6771. Carbonara/heapbait are DA1 exploits, not a way to force `0x0003` enumeration. No mention of MT6833/P661N/Transsion. https://github.com/bkerler/mtkclient/releases
- The `mtk crash` command ("Crash da in order to enter brom") has existed for a long time, but that is the path whose locked context is that it fails on Transsion 2023+. https://raw.githubusercontent.com/ChalesYu/mtkclient/main/README.md

## Path 2 — Hovatek / XDA / GSM-Forum / Martview forums

All public reports that explicitly mention the P661N/P55 5G are **failures** to enter BROM, with no PID `0x0003` log:

- Hovatek 26 Jan–12 Feb 2024, P55 5G (P661) MT6833 explicit: Vol Down+Power/Vol Down only brings up "Preloader" on COM, SP Flash fails `0xC0060003 STATUS_BROM_SEND_DA_FAIL`, crashing the preloader → "USB not recognized". Free, failed. https://www.hovatek.com/forum/thread-46669.html
- Hovatek 7 Feb 2025, P661N explicit: Vol Up+Down → `STATUS_BROM_CMD_SEND_DA_FAIL (0xC0060003)`; auth bypass → "Disable SLA and DAA Error"; mtkclient `da seccfg unlock` → "Couldn't get device configuration"; crash preloader → USB not recognized. Free, all failed. https://www.hovatek.com/forum/thread-48005.html
- Hovatek 16–20 Feb 2025, P55 5G MT6833: the only "crash successful" claim (MTK Utility). **Not proof of PID 0003**: the log shows `BootMode: BootLoader [COM5]` before and after the crash, with no VID/PID, the device repeatedly disconnecting-reconnecting, SP Flash still `0xC0060001`, and the LK/boot/vbmeta partitions already erased (a different state from the bricked reference unit). A moderator on 5 May 2025 answered "Use test point", with no location/photo/success log. https://www.hovatek.com/forum/thread-48043.html
- XDA Sep 2024: an explicit P661N user states MTK Auth Bypass, SP Flash, MTK Bypass Utility, and MTKClient all cannot fix it; the paid AMT suggestion in that thread was in the context of the Infinix X6711 MT6833, not a P661N success log. https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/post-89728238
- XDA Feb 2025, X6711 MT6833 (same-vendor/same-chipset sibling): a Transsion unit updated after 2023 has "BROM mode lock", stuck in preloader, crash preloader to BROM does not work, no test point guide found. Anecdotal, consistent with the locked context, not P661N evidence. https://xdaforums.com/t/bricked-infinix-note-30-5g-after-flashing-twrp-and-gsi-cant-install-mtk-drivers.4718286/
- Martview 11 Mar 2025, P661N MT6833 explicit but in **META/SP_META** mode on an unlocked unit (orange), not BROM; stock flashing is directed to a paid professional tool. https://www.martview-forum.com/threads/tecno-p55-5g-p661n-imei-repair-successfully-done-by-android-utility-v168-00-6688.132280/
- Martview/Octoplus 20 Mar 2026: "Added Reset FRP — Itel P55 5G (P661N)", mode not mentioned, no log/PID, paid dongle. Support-list marketing, not BROM evidence. https://www.martview-forum.com/threads/octoplus-frp-tool-v-3-0-0-unlock-bootloader-xiaomi-17series-and-reset-frp-meizu-tcl.184872/
- Borneo 18 Oct 2026: ITEL P55 5G (P661N) MAIN BITMAP added, paid access; KCOL0 label/photo of the point/BROM log not verified from the public page. Recorded as availability, not as an execution recommendation. https://www.borneoschematics.in/daily-updates/borneo-schematics-daily-update-october-18-2026

Comparisons that often mislead (not P661N evidence):
- The generic Hovatek force-BROM guide was tested on the LG Stylo 6/X220PM, not Transsion MT6833. https://www.hovatek.com/blog/how-to-force-a-mediatek-device-into-brom-mode/
- An MT6833 PID `0003` + handshake log exists for the Xiaomi Poco M3 Pro 5G (paid Hydra) — a different brand whose USBDL is not locked. https://forum.gsmhosting.com/vbb/f1065/xiaomi-poco-m3-pro-5g-m2103k19pg-frp-remove-hydra-tool-done-3415389/
- MT6833 BROM `0003` logs also exist on the Redmi Note 10 5G (2022) and REVVL 6 Pro 5G (2023) — non-Transsion, old firmware. https://xdaforums.com/t/solved-no-recovery-no-fastboot-is-there-a-way-back.4506697/ ; https://www.hovatek.com/forum/thread-45526.html
- A Transsion PID `0003` log exists for the old MT6761 chipset (Infinix Smart 6, 2023), not 2023+ security MT6833. https://www.martview-forum.com/threads/infinix-smart-6-frp-reset-done.91703/

## Path 3 — Latest vendor claims

Not one of them shows a P661N `0E8D:0003` log, a P661N BROM handshake, or a software way to force preloader `0x2000` → BROM without a test point. The recurring pattern: **MT6833 is mentioned in the Oplus (OPPO/Realme/OnePlus) section, while the Transsion claim is about a different chipset** — combining those two changelog sections is a misreading.

### Cheetah Tool Pro V2026.12.18.107.0 (18 Dec 2026, paid)
- Official changelog: "MediaTek — NEW AntiCrack Bypass Method", "BROM / PRELOADER MODE", brands TECNO/Infinix/itel/VILLAON. Separate section: OPPO/Realme/OnePlus MT6833 & MT6877 Full Support.
- P661N is not mentioned; Transsion/itel MT6833 is not mentioned (MT6833 only Oplus). AntiCrack ≠ BROM entry/auth bypass; a claim of being usable in BROM/preloader mode is not proof of being able to move a unit from preloader to BROM. No PID/test-model log. License $27/3mo–$49/12mo, credit $0.9; it is not yet known whether this operation consumes additional credit.
- https://cheetah-tool.com/forum/thread/200/CHEETAH-TOOL-PRO-V202612181070-NEW-2026-UNISOC-EXPLOIT-EXPANDED-DEVICE-SUPPORT-961 ; https://cheetah-tool.com/buy_license ; AntiCrack explanation: https://isptestpoint.com/how-to-remove-anti-crack-metamode-on-transsion-mtk-spd-devices

### TSM Tool Pro 2026.12.17 — Transsion Preloader AUTH (17 Dec 2026, paid/credit)
- What was added that day: Dimensity 6100+/6300 **MT6835**. Version 2026.12.14: Transsion Preloader AUTH only MT6768 + MT6789. **MT6833 is not mentioned** in either list; P661N is not mentioned. Starting mode is preloader (the AUTH path), not entering BROM. The vendor itself disclaims that not all models/firmwares are verified.
- https://tsmtool.ru/en/updates/ ; https://www.mobilerdx.com/tsm-tool-pro/ ; 14 Dec context: https://mobilforum.uz/threads/tsm-pro-edition-2026-12-14-major-update.9911/

### UnlockTool Preloader Auth V2/V3/V4 (paid)
- 2024.03.18.0: "TECNO/INFINIX Supported Preloader Auth V2, V3", CPUs including **MT6833**, security 2023/2024. https://www.clangsm.com.br/topic/154251-unlocktool-202403180-released-update/
- 2025.01.20.0: Preloader Auth V1–V4 in preloader mode; example log `PRELOADER:0E8D:2000`, `Chip ver: mt6833`, device **Infinix X6832** (FRP). That is evidence of a preloader AUTH log on a different Transsion MT6833 — not BROM, not P661N. https://www.martview-forum.com/threads/unlocktool-2025-01-20-0-tecno-infinix-mtk-v6-add-new-chips.129875/
- The latest indexed version, 2026.12.19.0, discusses OPPO/Realme MT6765/MT6768, not Transsion MT6833/P661N. Example license $20/3mo. https://UnlockTool.me/pricing
- Verdict: a paid preloader AUTH path for other Transsion MT6833 devices; plausibly relevant as a service path via preloader, **not proof the P661N is supported, not a way to enter BROM**.

### UMT / UltimateMTK (paid dongle)
- v1.5, 7 Sep 2024: "Infinix/Itel/Tecno V4 (2024) Preloader Exploit" including MT6833, example model X6711; P661N is not in the readable list. The vendor itself: "Force BROM may not work on new security, use Test Point instead", crash preloader "may not work on new security devices". Starting mode is preloader. https://forum.gsmhosting.com/vbb/f970/07-09-24-umtv2-umtpro-ultimatemtk2-v1-5-infinix-2024-preloader-exploit-more-3334882-print/ ; mirror: https://www.martview-forum.com/threads/07-09-24-umtv2-umtpro-ultimatemtk2-v1-5-infinix-2024-preloader-exploit-and-more.118930/
- v3.2, 3 Mar 2026: "New BROM Exploit" MT6833 + MT6877, requiring **test point** + valid preloader, release the TP immediately after BROM is detected; test models OPPO A79 5G and OPPO F27 Pro+ 5G. P661N/Transsion is not mentioned as a test model; no P661N PID log. This is the most explicit MT6833 BROM exploit claim, but it depends on hardware and its examples are OPPO — clashing with the project owner's rejection of the hardware route. https://telegram.me/s/umtdongle ; https://gsmmeta.com/news/umt-mtk-v32-released-03-03-2026-download-link ; https://www.martview-forum.com/threads/03-03-26-umtv2-umtpro-ultimatemtk-v3-2-new-brom-exploit-for-mt6877-and-mt6833.179788/

### Infinity Box / CM2MT2 (paid dongle/digital)
- CM2MT2 v3.22 dated 13 Dec 2026. Relevant older claim: FireFly DA in preloader mode including MT6833, secure devices must use the matching vendor DA (the package contains Tecno/Infinix DAs). The v2.84 update mentions connection methods for the latest Infinix/Tecno/itel.
- No mention of P661N, no new Dec 2026 Transsion MT6833 exploit, and no BROM `0x0003`/P661N success log was found. A vendor-DA path via preloader, not proof of entering BROM.
- https://infinity-Box.biz/?r=42 ; https://forum.infinity-box.com/viewtopic.php?t=26&start=435&sid=b2d2b5c32232107aa08c9c155ff301f5&view=print ; https://t.me/s/InfinityBox?before=640

### MDMFixTool (paid) — two claims that are often conflated
- 10–11 Dec 2026: Preloader Mode OPPO/Realme/OnePlus including **MT6833** — not Transsion. https://www.facebook.com/groups/799507236218166/permalink/1157498517085701/
- 13–14 Dec 2026: "Preloader Exploit Transsion Tecno Infinix Itel" only **MT6789** new security; the itel models mentioned are RS4 S666LN, VistaTab 30 Pro/30GT. P661N/Transsion MT6833 is not mentioned. Preloader mode, no PID log. https://t.me/s/unlocktruenews
- Verdict: not directly relevant to the P661N MT6833.

### Phoenix Service Tool (channel claim, date unclear)
- The only claim that explicitly mentions the Itel P55 5G (P661N) together with "Preloader / Brom mode" Authorization, claimed free without credit. No log, no PID, unclear whether the starting mode is preloader or BROM, and its free claim contradicts the already-known Phoenix price/auth evidence. Marketing, not proven. https://t.me/s/PhoenixServiceToolUpdates?before=2007

## Strongest candidates (and their limits)

1. **For entering pure BROM in software: there is no proven candidate.** The most explicit MT6833 BROM exploit claim is UMT v3.2, but it requires a test point + OPPO test models — disqualified for the bricked reference unit's case (hardware rejected, P661N unverified).
2. **For reviving a unit via preloader (not BROM):** UnlockTool Preloader Auth V2–V4 is the strongest claim touching Transsion MT6833, with an example `0E8D:2000` log on the Infinix X6832. Its limits: P661N/itel not mentioned, paid, no success log yet for a bricked, bootloader-locked P661N.
3. **The latest claims (Dec 2026) do not change the verdict:** Cheetah AntiCrack is brand-level (MT6833 only Oplus), TSM added MT6835 (MT6833 not yet), MDMFixTool Transsion is only MT6789. Transsion AUTH development is real for MT6768/MT6789/MT6835, but the MT6833 P661N has not joined yet.

## What has not been checked yet

- The paid contents of the Borneo MAIN BITMAP for the P661N — whether there really is a KCOL0/BROM test point label (recorded only, not to be executed in the bricked reference unit's case).
- The internal menus after login/activation of each vendor tool (Cheetah/TSM/UnlockTool/UMT/Infinity/MDMFixTool/Phoenix) and private Telegram/Facebook technician logs; the per-operation credit cost of Cheetah/TSM for Transsion.
- Exhaustive issue/discussion searching inside the Penumbra & mtkclient GitHub repos (this sweep used the web index + repo/release pages; the old mtkclient issue #1224 from before the repo was re-created in Jan 2026 can no longer be opened). The contents of Penumbra's chip database for MT6833 HW code `0x989` and whether Penumbra v1.1.0+'s `crash` command differs in mechanism from mtkclient have not had their diff read. The exact release dates of Penumbra v1.1.0/v2.0.0 are not indexed.
- Log/photo attachments in Hovatek threads whose text could not be read; login-walled/unindexed GSM-Forum/Martview threads; closed Penumbra Telegram/Discord groups and Transsion communities; non-English forums.
- Whether very early / pre-v612 firmware P661N units behave differently — public evidence does not separate firmware versions enough to conclude that.
- Direct testing on a P661N: without a model + PID + operation-result log, all the vendor claims above remain at changelog/marketing level.

## Conclusion for the bricked reference unit's case

The locked verdict does not change. Free Penumbra/mtkclient are actively developed, but what has been added is handling **after** entering BROM/DA (BROM SLA, auth, Carbonara/heapbait), not a BROM entrance for Transsion MT6833 whose USBDL is locked to preloader. Even the paid vendors, in their latest claims, attack via **preloader AUTH/exploit** or **test point**, not by forcing BROM in software — and none has proven the P661N yet. Without a test point (rejected by the project owner) or paid auth/server via preloader, there is no public `PID 0x0003` evidence on the P661N as of 21 Dec 2026.
