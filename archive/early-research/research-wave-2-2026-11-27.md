> Archive note: earlier research, translated in full. Later verdicts may supersede parts of this file; see ../../README.md and ../../docs/results-at-a-glance.md for current status.

# Research Wave 2 — New P661N Sources (27 Nov 2026)
Continuing the Telegram group findings of 27 Nov 2026 and the hard-path research of 27 Nov 2026 (local research notes). Only NEW facts; wave-1 repetitions are not rewritten. All sources were read as text; no downloaded file was executed. The project owner's standing permission applies in full ("don't ask permission, absolute principle").

---

## 1. The local DA zip OPENED — `DA___AUTH_0_zw8i.zip`
File: `DA___AUTH_0_zw8i.zip` (local research notes), 3,180,849 bytes, sha256 `8e79bcb8…e03` (matching wave 1). Extracted and analyzed by header + strings + per-file hash. **Contents: 13 files.**

| File | Size | SHA-256 (first 8) | Build date inside the binary | Note |
|---|---|---|---|---|
| MT6833_DA_File/MTK_AllInOne_DA.bin | 1,530,180 | `c59b5d09` | v3.3001, 2021/02/04 | **Byte-for-byte identical** to the DA the project owner has held since 22 Nov |
| MT6833_DA_File/auth_sv5.auth | 2,256 | `4e5a6ff5` | — (sv5, MMM/FILE_INFO header) | **Identical** to the project owner's auth |
| MT6833_15_2025_DA1.bin | 337,208 | `722bc214` | **9 May 2021** 23:12:51 | Identical to the goal file `MT6833_15_2025_DA1.bin`; the "2025" name lies (wave-1 confirmation) |
| MT6833_15_2025_DA2.bin | 410,108 | `c1591cde` | — | Same as MT6833_Preloader_DA2.bin (same hash) |
| MT6833_2025_DA1.bin | 335,824 | `0f9bda3b` | **19 Dec 2023** 11:00:22 | The "2025" pair is actually a 2023 build; contains the string `DA SLA Customer Disabled.` |
| MT6833_2025_DA2.bin | 419,964 | `a218b7fd` | — | Also contains `DA SLA Customer Disabled.` |
| MT6833_Preloader_DA1.bin | 333,080 | `3b495557` | **1 Apr 2022** 17:36:32 | Contains `DA SLA Customer Disabled.` |
| MT6833_Preloader_DA2.bin | 410,108 | `c1591cde` | — | = 15_2025_DA2 |
| MT6833_DA1.bin | 330,088 | `8a276ace` | **3 Nov 2020** 22:02:48 | Exactly the same date as the DA1 inside the 2021 AllInOne — extracted from that container |
| MT6833_DA1 (1).bin | 335,944 | `dc4460e4` | 8 Mar 2021 | Another extracted variant |
| MT6833_DA1 (2).bin | 338,104 | `dd1c2908` | 3 Mar 2022 (+ a 24 Nov 2021 string) | **From an Oppo build**: contains the string `[oplus] oplus custom version` |
| MT6833_DA2.bin | 411,004 | `9a3a1588` | — | A DA2 variant |
| MT6833_DA2 (1).bin | 410,108 | `c3a3eb7c` | — | Different hash from the other DA2s despite the same size |

**Analysis:**
- All the DA1/DA2 files are raw stage binaries (starting with ARM code, without an `MTK_DOWNLOAD_AGENT` container) = extracted DA1+DA2 pairs from various 2020–2023-generation MediaTek AllInOne DA containers. Not one carries a Transsion/Itel/P661N identity inside its binary (the brand string search was clean; an "iteL" hit proved to be a false positive from "WriteLatency").
- Three files carry the string `DA SLA Customer Disabled.` (the 2025/2023-build pair and the 2022-build Preloader_DA1): the *DA-side* SLA check is disabled in that DA build. **This does NOT break through BROM/preloader-side DAA** — the DA still has to be accepted & pass signature verification before its code runs at all. This string explains why this collection circulates as a "modified/bypass DA" in tool communities, but it is not proof of passing on the P661N.
- **The group's MT6833_2.bin (753 KB) is NOT in this zip** — there is no 753 KB file; the largest DA2 is 419,964 bytes. So the group's Penumbra DA is a different file we do not yet have.
- **Verdict:** this zip = a cross-generation collection of generic MediaTek MT6833 DAs (one of them from Oppo), NOT a Transsion-signed P661N DA. Wave 1's suspicion that this is a group member's "DA & AUTH.zip" remains consistent (contents & size match the "many DAs" description), and now its contents are proven generic. The most interesting candidate for a Penumbra-style read-only test = the Dec 2023 build pair (the youngest + SLA-customer-disabled), but the chance of passing P661N DAA remains low-medium. **App impact:** the DA Inspector (wave 1's proposed feature) now has 13 real samples + a per-file verdict to use as test data; never offer this zip to the project owner as a "P661N DA".

## 2. The Ikanbandengultra GitHub — PROVEN DEAD; the recovery catalog moved to SourceForge
- The `github.com/Ikanbandengultra` account = **404** (web), the `Ikanbandengultra/P661N-CUSTOM-ROM` repo = **404** (API), a git clone failed authentication (the repo is not public/does not exist). The account likely changed its name or was deleted. The TWRP 3.7.1_12 / OrangeFox R11.3 "Fix OTG" releases formerly referenced by telegra.ph ("Custom Recovery — Download Here → github.com") **can no longer be fetched from GitHub**.
- Its verified replacement: the SourceForge **itel-p55-5g** project (see §4) archives the same recovery catalog (TWRP 3.7.1, OFox R11.3 & R12.1, PBRP 4.0, SHRP) — so the release catalog can still be built from SF.
- The reachable **LH8n device tree** belongs to the **Tecno Pova 5 Pro (TECNO-LH8n)** — a sibling device, also MT6833 — from twrpdtgen (`github.com/twrpdtgen/android_device_tecno_TECNO-LH8n`, read as text). Facts borrowable as an MT6833 pattern reference (NOT P661N facts): platform `mt6833`, boot header v4, A/B partitions (system, system_ext, vendor, product, boot, vbmeta, vbmeta_system, vbmeta_vendor), a complete by-name list in recovery.fstab (lk/lk2, tee1/tee2, scp1/2, sspm_1/2, mcupm_1/2, md1img, md1dsp, gz1/2, spmfw, dtbo, seccfg, nvram, proinfo, frp→persistent, tranfs, tkv), `BOARD_AVB_MAKE_VBMETA_IMAGE_ARGS += --flags 3`. An important difference: the LH8n is recovery-as-boot; the P661N V612+ has recovery in vendor_boot — do not mix them.
- **App impact:** the partition catalog for the scatter feature can be enriched with this MT6833-pattern by-name list as a cross-check against the project owner's scatter (not a replacement). GitHub links in P661N community material are declared dead in our data catalog; SourceForge becomes the recovery catalog source.

## 3. The community's official telegra.ph document — the exact steps
Source: https://telegra.ph/Custom-ROM-Flashing-Instruction-for-itel-P55-5G-P661N-04-06 (read in full, 27 Nov 2026). Its procedural contents, exactly:
- Prerequisites: bootloader already unlocked; vbmeta already disabled.
- What is needed: (1) an itel P55 5G with an unlocked bootloader and disabled vbmeta, (2) a flashable ROM .zip of choice, (3) a Custom Recovery.
- Steps: 1. Reboot to Custom Recovery. 2. Flash the flashable ROM .zip. 3. Format Data. 4. Reboot to system.
- The author's note: its ROM installer is **not** a conventional A/B payload — "you don't need to stress over A/B slots"; tested back and forth between ROMs.
- Gapps: a vanilla-only ROM can be given MindTheGapps from recovery; if already rebooted into the vanilla ROM, return to recovery → wipe data → flash Gapps → reboot (app data is lost, internal storage stays).
- The vbmeta warning (exact): disabling vbmeta must be flashed at least once after unlocking the bootloader, otherwise bootloop. Two ways: (1) flash a flashable vbmeta disabler in Custom Recovery, or (2) fastboot: `fastboot flash --disable-verity --disable-verification vbmeta vbmeta.img --slot=all` (the flag order exactly as written in the document). Safe to repeat.
- **App impact:** confirms from the all-ROM reference document that (a) the recovery path is indeed slot-agnostic for ported ROMs, (b) the document's vbmeta-disable command puts the flags after `flash` — a syntax variant fastboot accepts; our Up FW gate (patching the AVB flags = a permanent equivalent) remains cleaner. There is no new rescue step in this document.

## 4. SourceForge — the P661N file catalog (the `itel-p55-5g` project)
The list from the project's official RSS feed (read 27 Nov 2026; name + date = fact; the RSS size column is inconsistent — example: README.md is recorded at ±55 MB and a firmware RAR at ±55 MB, so the sizes below from RSS are only indicative for recovery files and marked ~):

**CustomRecovery/**
- `TWRP_P661N_NEW-FIX.img` — 31 Jul 2024
- `TWRP_V3.7.1_P661N.img` — 26 Aug 2024
- `TWRP_LATEST.img` — 9 Sep 2024
- `OrangeFox-R12.1-Unofficial-P661N.zip` — 29 Sep 2024
- `PBRP-P661N-4.0-20240929-0417-UNOFFICIAL.zip` — 29 Sep 2024
- `SHRP-Reborn_v3.2_Stable-Unofficial_P661N-28.09.24.zip` — 29 Sep 2024
- `Firmware_P661N/P661N_V612/R5-itel-Power-55-P661N-17.rar` — 1 Mar 2025 (V612 firmware, Itel OS version)
- `SHRP/20250302/SHRP-Reborn_v3.2_Stable-Unofficial_P661N-02.03.25.zip` — 2 Mar 2025
- `OFOX/10032025/`, `17032025/`, `19032025/` — OrangeFox-R12.1-Stable-Unofficial-P661N.zip (three March 2025 builds)
- `TWRP/20250219/TWRP_3.7.1-FW_V612.img` — 20 Feb 2025
- `TWRP/20250406/TWRP_V612_FIX-V2.img` — 7 Apr 2025
- `OFOX/08042025/OrangeFox-R11.3-Stable-Unofficial-P661N.img` — 9 Apr 2025 (~56 MB)
- `PBRP/PBRP-P661N-4.0-20250909-1446-UNOFFICIAL.zip` — 11 Sep 2025 (the newest PBRP build)

**"ProjectKernel / projectkernel3 / PGYT":** a SourceForge search for those names **produced no P661N project** — the canonical project is `itel-p55-5g` above. The ProjectKernel name is likely a Telegram channel/group, not an SF project; no public trace of it was found on SF.
**App impact:** the recovery catalog for an "Install Recovery" feature / version reference now has a verifiable date source; the newest build per family: TWRP V612 FIX-V2 (Apr 2025), OFox R11.3 (Apr 2025), PBRP 4.0 (Sep 2025).

## 7. Firmware sites & forums
- **Hovatek thread-49811** (the Itel P55 5G firmware page): lists only one package — **Itel P55 (P661N-H334IJK-T-GL-231124V680) [Factory / Signed]** with a MEGA link. (The ".pac/ResearchDownload" flashing text on that page is a Hovatek template pasted in wrongly for an MTK device — ignore it, it is not a P661N procedure.) The V680 build is dated 24 Nov 2023 = an early factory build.
- **romprovider** (firmware/itel/P55): indexes V124 (P661N_MT6833_GL_V124_240911) and V680 (P661N-H334IJKL-T-GL-231124V680) for the P661N; its install guide: the official path = Transsion Flash Tool with an official service account; the BL-unlocked path = a "fastboot enhance tool". Wave 1's "userdebug" name does not appear in the index readable this time — what is confirmed across two sources: **V680 is a Factory/Signed package**.
- **What is special about the Factory/Signed V680 package for us:** (a) it is the only public package explicitly labeled *signed factory* — the most reasonable candidate as a source of an authoritative scatter + complete signed images; (b) a Transsion factory package is the most likely place for an official DA/auth to be bundled — **unverified** (the package is on MEGA, not downloaded in this research); (c) its build is the oldest (Nov 2023, before the 2024 security patch Hovatek mentioned in wave 1) — consistent with the "below the 2024 patch tools can still do it without a server" theory.
- **Needrom:** no publicly open P661N page from searching; the PHCorner forum (thread 2196565, Jan 2025) confirms P661N firmware exists on Needrom behind registration, and echoes a note for UBL + Magisk root (patch boot.img, UBL mandatory, vbmeta disable with the same command). The Needrom package/scatter contents cannot be verified without an account.
- **GSM-Forum:** no new MT6833/Transsion thread beyond what wave 1 covered (the UMT preloader exploit) that produces a new public method.

## 8. Penumbra deep-dive (the shomykohai/penumbra repo, cloned & read as text)
- **The exact CLI device command list (antumbra) from the code:** Download, Upload, Format, WriteFlash, ReadFlash, WriteOffset, ReadOffset, Erase, WriteAll, ReadAll, Scatter, Seccfg, **Pgpt**, Peek, Poke, Peek32, Poke32, Rpmb, Shutdown, Reboot, XFlash, **StorageInfo**, **SetActiveSlot**, **GetActiveSlot**, **Keys**, Efuse, Crash, BootPl; plus the local CLI command **PatchDa**. Global arguments: `--da`, `--auth` ("The auth file required for DAA and SLA when connecting in bootrom mode"), `--preloader`, `--usb-log`.
- **Pure read-only commands** (safe for our test gate): `pgpt` (alias `gpt` — "Display the partition table", its implementation: enter_da_mode → read the GPT → print name/address/size/section), `storageinfo`, `getactiveslot`, `peek/peek32`, `readflash/readoffset/readall`, `efuse` (read), `keys` (read). The rest are write/risky (write/erase/format/seccfg/poke/rpmb/crash) — still outside the v1 gate.
- **The local auth keyring format (from `core/src/auth/local_keyring.rs` + `keys.rs`):** the SLA keys are **embedded inside the code** — `SLA_KEYS` contains **2 RSA private keys** (hexadecimal n, d) compiled into the binary. Matching: the host looks for a key whose modulus is contained in the `pubk_mod` sent by the device; signing: BROM SLA = RSA PKCS#1 encrypt, DA SLA = RSA-OAEP encrypt. Meaning Penumbra's "local auth" is NOT a file the project owner supplies — the `--auth` file is a standard sv5 auth for DAA, and its SLA keys are already inside the tool. If the device uses an SLA key outside those 2 keys → `NoMatchingKeyFound`, done.
- **Group file compatibility:** (a) `tecno.auth` (2.2 KB) is in the same format as the sv5 auth the `--auth` flag expects — and the copy in the §1 zip (`auth_sv5.auth`, `MMM`+`FILE_INFO` header verified) proves the format is exactly that class; (b) `MT6833_2.bin` (753 KB) is **not in** the Penumbra repo (the repo only carries generic payloads: da_x.bin, da_xml.bin, extloader_v5/v6, brom_defuse, sla_xml, hakujoudai) and not in the §1 zip — that DA is an external file whose source & contents are unverified; its size (753 KB) matches none of the DA2s in our zip (410–420 KB), so it is likely a trimmed AllInOne DA / another modified DA, not one of these raw DA2s.
- **App impact (provisions for the v0.26 BROM Test):** the read-only gate design now has an exact specification: handshake → load a DA (candidate try order: the Dec-2023 SLA-disabled pair from §1, then the 2021 AllInOne) + sv5 auth → run the equivalent of `pgpt` + `storageinfo` + `getactiveslot` ONLY. The honest expectation: if the P661N's SLA uses a key outside Penumbra's 2 embedded keys, this path dies at `NoMatchingKeyFound` — and even that is a result that proves something (its death proven, not assumed).

---

## 5. YouTube (transcripts via yt-dlp; 5 queries, 3 transcripts succeeded)
- **Retrieval conditions:** 2 videos have no id/en subtitles at all; 2 other videos (BJ Software Solution "Fastboot Mode Fix… Flash With AMT", Armada Phone Repair "restart terus menerus") have subtitles but their downloads hit **HTTP 429** — per the rules, that is a hard stop; their contents are NOT claimed. Both are candidates for re-retrieval next session.
- **Video 1 — a repair channel, "Flash ITEL P55 5G kondisi Restart terus" (15 Jan 2026, 3,197 views, https://www.youtube.com/watch?v=XERILBvWf9w):** a logo-loop case caused by a failed root + failed TWRP, rescued by AMT. NEW details: (a) check the AMT auth server status ("itel/Tecno/Infinix MediaTek") is ONLINE before renting; (b) the account rental lasts **2 hours**, flashing cuts **10 credits**, total operation **±Rp200,000**, bought via Shopee; (c) in AMT: brand itel → model P55 5G/P661N → Flash → load the firmware → **uncheck "repartition"** → Flash; (d) connection: **remove-refit the battery, plug in USB with NO buttons at all**, the phone is read by itself; (e) post-flash the phone briefly looped + Orange State → Factory Reset from stock recovery → normal boot; FRP was bypassed along the way; IMEI safe (*#06#).
- **Video 2 — BK DGTL Software (10 Oct 2025, https://www.youtube.com/watch?v=fqzWlIcMi1w):** the auto-translate transcript is garbled (low confidence). One practical addition: **turn off Windows real-time antivirus before running AMT** (otherwise the tool files vanish, detected).
- **Video 3 — Ahmadsoft (28 Aug 2024, https://www.youtube.com/watch?v=oEpQ-_CAm8Y):** turns out to be a customer-unit intro video, not a tutorial. The recorded brick condition: dm-verity "your device has failed verification", cannot enter fastboot/recovery. Its claim: it must be "flashing full, format all, firmware upgrade + repartition" using a rented paid tool.
- **An open contradiction:** repartition unchecked & proven to boot (Video 1) vs repartition mandatory (Video 3, a claim without step evidence). Not decided — recorded as unverified.
- **YouTube verdict:** of the top 40 results, there is **not a single** P661N-specific UBL video, V124→V612 up-fw, lock BL, manual two-slot fastboot, or AUP scatter video. The P661N video ecosystem is totally dominated by paid AMT — strengthening wave 1's verdict from 3 more independent sources. App impact: AMT's operational numbers (10 credits/±Rp200k/2 hours) enter the data catalog as an honest cost comparison of the paid path vs our app.

## 6. Facebook (facebook_cli NOT connected — proven stuck; fallback path: the public index)
- **Exactly where it is proven stuck:** `facebook-cli me` → `{}` (no connected account); `groups search` → the error `facebook connector is not connected; reconnect required`, exit code 3. So private groups & group details (public/private/members) are **unreachable** this wave. What follows is from the public FB content index (social.search/browser), index summaries — not full text.
- **Indexed P55 5G unbrick evidence — all of it server/paid paths:** (a) a technician, 11 May 2026 & 28 May 2026 — two P55 5G unbrick/bootloop cases finished remotely, the method written explicitly as **"unbricked via auth flash"** + stock firmware, with photo/video + customer chat evidence; (b) a technician, 13 Oct 2026 — Android Multi Tool v1.3.6.5 writing boot_a/super/vbmeta_a finished, Pandora Tool v9.25 [ONLINE] MT6833, plus UFS hardware work; (c) TSM TOOL PRO & UnlockTool (a mobile shop, 25 Nov 2026) — P661N operations in **META** mode only (FRP/reset), not BROM flashing.
- **The specific "flash without a server" target (a group member's claim): NO TRACE FOUND on public FB.** Two search rounds (8 query variations) came up empty; the only "free" claim in the surrounding ecosystem (Scorpion Tool for the Itel RS4) was refuted by its own commenters as paid ($23). Assessment: the group member's claim is **unverified, low credibility** — with no name/link/log/method; contradicting all public FB evidence. An honest note: private groups are not visible from outside; the burden of proof remains empty.
- **App impact:** wave 1's hypothesis (the FB person = Penumbra) weakens — there is no FB artifact supporting it; the no-server claim is declared **unproven** and must not be used as a feature basis. The private FB path goes into remainder (a): it can only be dug again after the project owner's account is connected to facebook_cli.

## REMAINDER NOT YET DUG
### (a) Can be dug again by:
- The contents of the **V680 Factory/Signed package on MEGA** (Hovatek thread-49811): download & check whether an official Transsion DA/auth is bundled + take its authoritative scatter. Method: download the package (±GB) then dissect its contents list like §1.
- **The group's MT6833_2.bin (753 KB)**: request/take the file from the Telegram group (the ROM builder, 23 Jul 2026) then dissect its header/hash like §1 to confirm what kind of DA it is.
- **Needrom P661N**: verified package & scatter contents if there is a Needrom account (registration) — an account path, not a public path.
- **The SourceForge recovery READMEs** (the OFOX/TWRP/SHRP README.md files in the itel-p55-5g project): small text, readable for the per-release "Fix OTG" notes not yet taken this wave.
- **Private Facebook groups** of Itel/Transsion technicians: only reachable after the project owner's FB account is connected to facebook_cli (see §6).
- A device test for the Penumbra-style gate (no longer research — awaiting the project owner's flash/test decision under the don't-brick principle).
- **The 429-deferred YouTube transcripts**: BJ Software Solution (QzV53hDwYDY, "Fastboot Mode Fix") & Armada Phone Repair (bOinifIXJIk) — re-retrieve after the rate limit recovers.
- **Private Facebook groups**: connect the project owner's account to facebook_cli then repeat the group/post search from inside.

### (b) Proven dead:
- The **Ikanbandengultra** GitHub account + the P661N-CUSTOM-ROM repo: 404 on web & API, clone failed — its GitHub release source is dead; the catalog moved to SourceForge.
- A group member's DA zip (§1): proven a generic 2020–2023 DA collection (one from Oppo) — dead as a "P661N DA", alive only as test material.
- The SourceForge project names "ProjectKernel/projectkernel3/PGYT" for the P661N: do not exist; the canonical project = itel-p55-5g.
