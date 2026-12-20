> **Archive note:** This is an archived research report, preserved as written at the time. For the current status and final verdicts, see the repository [README](../README.md).

# MTK BROM Read-Only Rescue — Latest 2024–2026 System Implementations
Date of research: 2026-12-02. Scope: strictly SAFE READ-ONLY design input. No write/flash procedure is recommended. Exploit mentions are only where a payload is the gate to *read* access on one's own device; the proposed app must allow-list read commands and physically exclude write/erase/format code paths.

## Summary — (a) Executive summary: what's genuinely new in 2024–2026

**Verified, high confidence:**

1. **The centre of gravity moved from BROM → DA.** Classic flow (kamakiri/kamakiri2 in BROM → patched DA) is increasingly unavailable: BROM is patched on V6 SoCs, BROM USBDL is disabled by many OEMs, and new exploits target **DA1/DA2 itself** — Carbonara (DA1 `boot_to` hash overwrite, V5+V6) and **heapb8/Heapbait** (DA2 heap overflow in V6, published by R0rt1z2 + shomy after Chimera's Sept 2025 “world-first” Dimensity 9400/8400 support). That is the main 2025 novelty.
2. **V6 / XML DA is now the modern protocol**, not XFlash: Legacy V3 (`himalaya`, MT65xx), XFlash V5 (`raphael`, ~2016–2022), XML V6 (`chimaera`, modern Dimensity + newer Helio). SP Flash Tool split confirms it: v5.2404 = scatter.txt, v6.2404 = `flash.xml`/`download_agent/`, files dated 29 Jan 2024, no newer public build found as of Nov 2026.
3. **Penumbra (Rust, shomy, very active Nov 2025–Jan 2026)** is the newest open implementation differing from mtkclient: pure-Rust `nusb` backend (also rusb/libusb), unified Kamakiri2 payload, Carbonara + Heapbait, preliminary XML protocol (~80% Dec 2025), XFlash, DA patching, AuthManager for DA SLA.
4. **mtkclient is not dead — refactored v2.1.x in 2025/2026** (header `V2.1.4 (c) B.Kerler 2018-2026`, `--ptype amonet,kamakiri,kamakiri2,carbonara`). But its own README states the hard ceiling for V6 (see §1).
5. **No general public bypass for fused DAA+SLA+Remote-Auth.** Repeated in mtkclient README and Penumbra/R0rt1z2 work: a valid, OEM-signed DA / auth is required there.
6. **Two unrelated 2025/2026 disclosures must not be conflated:** (i) Ledger Donjon **EMFI** on MT6878/Dimensity 7300 — hardware fault injection, lab-only, MediaTek says out-of-scope, unpatchable in silicon; (ii) **CVE-2026-20435** (many low-quality blogs mislabel it CVE-2025-20435) — a *preloader logic error*, fix supplied to OEMs 5 Jan 2026, March 2026 bulletin. Neither is a USB-only read-only rescue path. A third ID, CVE-2025-20658 for DA2 heap overflow, appeared only in a single secondary blog (CypherByte) matching heapb8's description; Penumbra itself says for heapb8 “exact date and CVE ID are unknown” — treat that mapping as **unverified**.

**Design implication:** A read-only app in 2026 must be **protocol- and generation-aware, capability-probing, and honest-failing** — not “try kamakiri and flash”. On a large and growing share of dead modern phones it will be able to do Tier-0 identification only (or nothing), and that is a correct, safe result.

## Findings

### 1. Current state 2025–2026: BROM on MT67xx/MT68xx, Dimensity — SLA, DAA, SBC, secure boot, DA signing/auth

Definitions (R0rt1z2, Penumbra DA page, mtkclient DeepWiki — concordant):
- **SBC — Secure Boot Control:** whether current stage verifies next stage. For BROM: verifies Preloader. For Preloader: verifies LK/bl2_ext per policy.
- **SLA — Serial Link Authentication/Authorization:** host must answer a challenge before operations. **BROM SLA:** BROM sends challenge signed with OEM-held key; MediaTek swaps RSA public/private exponents vs standard RSA. **DA SLA** (introduced V5): if DA compiled `DA_ENABLE_SECURITY`, most DA commands locked until host gets device FW info (`CMD_SECURITY_GET_DEV_FW_INFO`), signs it, returns it (`CMD_SECURITY_SET_FLASH_POLICY` in V6 / SLA challenge in XFlash). Penumbra added XFlash DA-SLA handling Dec 2025 (e.g. Moto E15) and an AuthManager; key material is often in `SLA_Challenge.dll` shipped for SP Flash Tool — i.e. not public/generic.
- **DAA — Download Agent Authentication:** DA signature appended to DA region verified against a trusted key in **efuses** before execution. Flow: handshake (+BROM SLA if on) → `CMD_SEND_DA (0xD7)` uploads DA1 → if DAA on, signature verified, `g_da_verified` set → `CMD_JUMP_DA (0xD5)` only if verified, else assert/reboot. DA1 then repeats verification for DA2 via `CMD_BOOT_TO`.
- **Auth files:** SP Flash / stock flow uses `auth_sv5.auth` (mtkclient `--auth`, `SEND_AUTH 0xE2`; SLA via `0xE3`) and an OEM-signed DA. Error `STATUS_SEC_AUTH_FILE_NEEDED 0xC0020004` is the canonical “no auth” stop. These are OEM/service-account artefacts, not generatable by an app.
- **Target Config** is the machine-readable summary: `GET_TARGET_CONFIG (0xD8)` returns u32 bitmask — DeepWiki/mtkclient: **SBC=0x1, SLA=0x2, DAA=0x4** (plus other bits in some trees). A rescue app must parse and log it before any DA decision.

Chipset/generation split (mtkclient README, verified primary):
> MT6781, MT6789, MT6855, MT6886, MT6895, MT6983, MT8985 — “use a new protocol called V6 and the bootrom is patched, thus you need a valid da via --loader option. On some devices, preloader is deactivated, but you still use it by running `adb reboot edl`. This only works with UNFUSED devices currently. For all devices with DAA, SLA and Remote-Auth activated no public solution currently exists.”

Further hardening, concordant sources:
- **BROM USBDL disabled:** R0rt1z2: “MediaTek patched most [BROM USB] vulnerabilities in newer SoCs, and … a lot of OEMs opted to disable BootROM USBDL entirely, leaving Preloader USBDL as the only option.” Nura wiki (MT6768 family): “Since around 2023, most new devices ship with BootROM download interface disabled, which makes it impossible to use exploits like kamakiri2. However, if device released prior to 2024, there's a chance its DA is vulnerable to carbonara.” Penumbra/moto-penangf doc: some devices have BROM “disabled by efuse, so it cannot be triggered with testpoint, too”, and patched Preloaders hang in Preloader instead of crashing to BROM. Chimera help (commercial, 2025/26): “manufacturers started to close Bootrom mode with their recent updates” → fallback is Preloader mode.
- **Ledger MT6878 baseline:** BROM is first code, EL3, loads/verifies Preloader from flash; **only if no valid Preloader is found does BROM expose its USB/UART command handler**. Its READ/WRITE commands are whitelist-filtered by address. So even a “dead” phone with a valid-but-broken Android may never expose BROM — it hands off to Preloader, which may then fail later.
- **Dimensity 9400/8400 (MT6991/MT6989-class) reality:** Sept 2025 Chimera claimed support on DAs compiled *months after* Carbonara was patched — that claim is what led researchers to heapb8. Secondary guides for MT6991 (Redmi K80 Ultra) consistently say BROM handshake requires authorised service account / OEM-signed DA. Do **not** promise BROM reads on 9300/9400-class fused devices.
- **DA2 hardening in 2024:** Penumbra: “Before some still unknown time in 2024, DA2 also implemented `boot_to`, which allowed DA Extensions to be arbitrarily loaded” — removed, so even with a patched DA2 you may not get extensions. RPMB read/write via DA2 is described as “before 2024”. Carbonara fix: patched DA1 ignores user load address and forces DA2 to `0x40000000`, so DA1-resident hash (~0x200000) is unreachable. Heapb8 fix (~Nov 2024, Penumbra): `fp_read_host_file` now caps read to remaining capacity.

### 2. Read-only operations actually possible — (b) Capability matrix

Legend: Tier 0 = pure BROM/Preloader, no DA, no exploit. Tier 1 = after a *signed/stock* DA or after a successful security-patcher payload that only disables SLA/DAA/SBC checks in RAM. “Write” notes flag hidden writes: a payload/DA upload writes **SRAM/DRAM only (volatile)**, never flash — a rescue app must disclose this distinction, and must never follow it with a flash write.

| Operation | Tier / protocol | Preconditions | Limits / notes |
|---|---|---|---|
| USB enumeration, VID/PID classification | Host only | Device powered off / testpoint / key combo; host permission granted *fast* (Preloader window ~2–3 s) | BROM `0E8D:0003`, Preloader `0E8D:2000`, DA `0E8D:2001`; also `0E8D:20FF/2001` variants and vendor VIDs (Sony/OPPO/LG etc. — Penumbra added many Nov 2025, list taken from mtkclient). Enumeration alone proves only PMIC/SoC/USB alive. |
| Handshake (sync) | BROM & Preloader | Correct port claimed before timeout/watchdog | Host spams `0xA0` until device echoes `0x5F`, then sends `0x0A 0x50 0x05` (da-boot/mtkclient concordant). Failure = cable/driver/timing, not proof of dead SoC. |
| `GET_HW_CODE 0xFD`, HW subcode, HW/SW version | Tier 0 | Handshake OK | Returns hwcode (upper 16) + hwver. Identifies SoC family + which DA/payload table (if any) applies. Read-only, always safe. |
| `GET_TARGET_CONFIG 0xD8` | Tier 0 | Handshake OK | SBC/SLA/DAA bitmask above. **Decision gate** for everything else. Safe. |
| `GET_ME_ID / MEID`, `GET_SOC_ID` (mtkclient `--socid`, `GET_SOC_ID`) | Tier 0, where supported | Handshake OK; some BROMs don't support it | Penumbra commit Nov 2025: “Don't hang if MEID/SOCID aren't supported” — must be optional, timeout-guarded. Unique IDs: log hashed/redacted by default (privacy). |
| BROM `READ32 0xD1` / `READ16` memory read | Tier 0, filtered | Handshake OK; address in BROM whitelist (e.g. watchdog/scratch, some registers) | Ledger: strict whitelist, error `0x1D08` outside it. Useful for registers/watchdog, **not** arbitrary RAM/flash. `peek` for arbitrary memory requires patched Preloader/DA mode in mtkclient. |
| Disable watchdog, security patcher payload (Kamakiri/Kamakiri2/Carbonara-patcher) | Tier 0→1 gate | Vulnerable BROM/DA1; SoC-specific or Penumbra dynamic-search payload; in old Kamakiri, patched host kernel / control-transfer quirks | Volatile RAM only. This is the *only* step that is not “pure read” — classify it in UI as “RAM-only security bypass, no flash write”, require explicit user consent, log payload hash. Fails outright on patched V6 BROM / disabled USBDL. |
| `SEND_DA 0xD7` + `JUMP_DA 0xD5` — load DA1 | Tier 1 | Either (a) DAA off, (b) patcher succeeded, or (c) valid OEM-signed DA + auth file / SLA answer | DA1 inits PLL/PMIC/DRAM/storage. Needs correct **EMI settings**: in Preloader mode EMI comes from Preloader; in BROM mode Penumbra (Dec 2025) requires passing a Preloader file to parse EMI, else DRAM won't come up and storage reads fail. Wrong EMI = hang, not data loss if no write follows. |
| DA1 → DA2 via `BOOT_TO` | Tier 1 | DA2 hash/signature passes, or Carbonara-vulnerable DA1 (pre-patch), or heapb8-vulnerable V6 DA2 (pre-~Nov 2024 fix) for *unsigned extension* code | On patched DAs with no signed DA2: stop here. Report “DA1 OK, DA2 blocked by hash/DAA”. |
| DA devinfo: chip ID, MEID, OTP, storage info, DA version, SLA state | DA (XFlash/XML) | DA2 running; DA SLA satisfied if present | Penumbra `devinfo` getter + target-config override Dec 2025. This is the richest safe diagnostic. |
| Storage detection: eMMC vs UFS, LUs, block/sector size, size | DA | DA2 + DRAM init OK | XFlash `detect_storage`; XML protocol parses eMMC/UFS XML responses (Penumbra Dec 2025). Failure here with DRAM OK strongly suggests storage/power fault (see §4 health). |
| Read GPT: `printgpt`, `gpt`, PGPT parse | DA | Storage detected | mtkclient `printgpt/gpt`; Penumbra TUI `pgpt` Nov 2025. Read LBA0/1 + entries from each UFS LU / eMMC user area. Corrupt/absent GPT is a *finding*, not a reason to write a new one. |
| Read individual partitions `r`, sectors `rs`, offset `ro`, full flash `rf`, all `rl` | DA | GPT known (or explicit offset+length), DA read command exists for protocol | XML DA in Penumbra Dec 2025: partition RW via download/upload exists, but `readflash/writeflash` were “still yet to be added” (~80% protocol) — capability must be probed per-DA, not assumed. Encrypted userdata will read as ciphertext (FBE/FDE + TEE keys) — reading ≠ decrypting. |
| Read preloader (boot1/boot2), `dumppreloader`, dump SRAM/BROM (`dumpsram/dumpbrom`) | DA / patcher | Parttype boot1/boot2; BROM dump needs exploit | Diagnostic gold: compare preloader hash/version vs expected for model. BROM dump is research-only, not needed for rescue. |
| Read crypto footer, efuse read, RPMB read | DA, restricted | `da efuse`, `da rpmb r` (XFlash only in mtkclient) | Efuse read is diagnostic (fused/unfused, test mode). **RPMB write, efuse write, seccfg unlock/lock are WRITES — excluded** from a read-only build even though upstream tools expose them. RPMB reads may require authenticated key — often will fail on modern devices; report, don't retry with writes. |
| Device logs `logs`, UART log capture | Tier 0/DA | — | mtkclient `logs`. Preloader log buffer / UART (115200 BROM, 921600 later) can reveal DRAM/storage init failure stage. Safe. |
| FUSE mount `fs` | DA | Host FUSE support | mtkclient mounts flash read via FUSE — a rescue app should mount **read-only explicitly** (`ro`) if it offers this at all. |

**Not read-only, must be blocked (upstream names):** `w/wf/wl/wo`, `e/es/ess`, format, `poke`, `write32 (0xDA/0x7B except patcher-internal)`, `da seccfg unlock/lock`, `da rpmb w`, efuse write, `flash`, `set` RPMB key, any XML `CMD:DOWNLOAD-FILE` that targets flash, `CMD:SET-…` except runtime-parameter/log-level needed to talk to DA, and `crash` (crashing Preloader to force BROM — destructive-adjacent, can hang a patched Preloader; if offered at all, gate it separately with a warning, default OFF).

### 3. Newest implementations / projects 2024–2026 vs classic SP Flash Tool + classic mtkclient

| Project | Status / dates verified | What's different |
|---|---|---|
| **SP Flash Tool v5.2404 / v6.2404** (MediaTek, closed) | Files Jan 2024; still latest public Nov 2026 per archive check | v6 = XML DA + `flash.xml`, DA taken from firmware package, no bundled DA. Still requires auth file / authorised account on protected devices. No read-only mode as a product concept — Readback is a tab, flashing is the purpose. Baseline to *not* copy. |
| **bkerler/mtkclient** (Python, GPL-3, libusb/UsbDk + pyserial) | Refactored v2.1.2 Jan 2026, v2.1.4 in tree 2026; active | Still the reference implementation and payload/DA database. New: Carbonara in `--ptype`, V6 loader handling, GUI dark-mode/stability (fork mirrors). Architecture unchanged: PC host, per-SoC payloads, full read/write/erase tool — a rescue app should import its *protocol knowledge*, not its command surface. |
| **Penumbra — shomy (Rust, AGPL-3)** | Commits Nov 2025–Jan 2026 at git.kaerulabs.com/shomy/penumbra; docs penumbra.itssho.my | **The genuinely new open design.** Pure-Rust async `nusb` backend (thinner than libusb, no wrapper) + rusb fallback; single smaller Kamakiri2 payload with **dynamic search + custom header for SoC values** instead of many per-SoC payloads; Kamakiri (SendCert/TX-buffer) + Kamakiri2 (linecode, Chimera) + Carbonara + Heapbait in one exploit interface; DA patching utilities; XFlash split into modules; XML V6 support added Dec 2025; TUI/CLI with `pgpt`. Still a full RW tool upstream — read-only use is a downstream restriction. |
| **Carbonara** (DA1 exploit) | Public via mtkclient PR + Penumbra docs 2025 | Abuses DA1 `boot_to`: crafted address/length overwrites stored DA2 SHA-256 hash in DA1 RAM (~0x22dea4 example), first attempt returns `DA_HASH_MISMATCH 0xC0070004` but hash is planted, second `boot_to` loads arbitrary DA2. Checkable offline by scanning DA1 for patterns (mtkclient `Tools/da_parser.py`). Patched in newer DAs (forced DA2 address). |
| **Heapb8 / Heapbait** (DA2 exploit, R0rt1z2 + shomy; orig. Chimera) | Blog + Penumbra docs, research Sept–late 2025 | Heap overflow in V6 DA2 `fp_read_host_file` via `CMD:SECURITY-SET-ALLINONE-SIGNATURE`: host advertises size, DA allocates +4, read loop uses `packet_size 0x20000` unclamped → overflow corrupts next chunk header → hijack DPC → shellcode. Penumbra uses ~80 MB NOP sled to avoid predicting heap address. Targets Dimensity 9400/8400-class devices with Carbonara-patched DAs. Patched ~Nov 2024 in DA source, so only older DA builds are vulnerable — DA *build date*, not just SoC, decides. |
| **Kamakiri / Kamakiri2 lineage** | Kamakiri 2019 (k4y0z/xyz, Fire TV Stick mantis); Kamakiri2 = linecode variant (Chimera) | Kamakiri: no bounds check on USB EP0 `wIndex` into `if_info[]`, overlap with `usbacm_tx_buf`, payload planted via `SendCert 0xE0` (data stays in RAM after cert verify fails), spray via read32/write32 echo. Still the BROM entry for older MT67xx. Successors differ mainly in delivery (linecode control transfers `0x21/0x20`) and in Penumbra's dynamic payload. No new *generic* BROM exploit for patched V6 BROMs was published 2024–2026 in open sources found. |
| **Commercial: ChimeraTool** | Sept 2025 Dimensity 9400/8400 announcement; help docs current | Closed, licence + anti-analysis (VM/USB-capture detection — researchers needed a hardware USB sniffer). Its existence proves a DA2 exploit existed before heapb8 was open; a rescue app cannot depend on it. Also documents OEM BROM closure trend. |
| **Ledger Donjon EMFI** | Disclosed to MediaTek May 2025, published Dec 2025 (MT6878) | Not software: EM pulses at ~1 s intervals, 0.1–1% success, bypass READ/WRITE whitelist, dump BROM, ROP to EL3. **Exclude from app design** except as a limits note: it shows BROM whitelist is the barrier, and lab hardware attacks don't translate to a phone app. |
| **Android-host / phone-to-phone** | Only one concrete repo found: MTKClient-NoRoot-Termux, created 2026-04-10, BETA | Termux + Termux:API + libusb on an *unrooted* host phone, OTG to target, “sniper” polling loop, user must tap USB permission popup within ~3 s before Preloader times out. No verified production native Android (UsbManager) or WebUSB BROM implementation was found in 2024–2026 sources. See §4 for why this is hard. |
| **da-boot (mt6572-mainline, Rust)** | DeepWiki-indexed, small | Useful as a *minimal readable reference* for handshake/command opcodes and VID/PID state machine for old SoCs; not a modern Dimensity solution. |

### 4. Proposed SAFE READ-ONLY architecture / state machine — (c) probing sequence + (d) app architecture

#### (c) Step-by-step safe probing sequence / state machine

States are monotonic: you may abort to `DONE/REPORT` from any state; you never go “backwards” to try a stronger exploit after a weaker path succeeded; every transition is logged with timestamp, raw status code, and protocol bytes (redacted IDs).

```
S0 LISTEN ──no device (timeout, user-set, e.g. 60–120 s)──► DONE: "no enumeration"
  │  Poll USB (PC: libusb/nusb hotplug + poll; Android: UsbManager attach broadcast + poll)
  │  Match VID 0x0E8D (and vendor VID allow-list) 
  ▼
S1 CLASSIFY ── PID 0x0003 ─► mode=BROM
             ├─ PID 0x2000 ─► mode=PRELOADER (start 2–3 s urgency timer)
             ├─ PID 0x2001 ─► mode=DA_ALREADY_RUNNING (skip to S7, do NOT send DA again)
             └─ other PID ─► DONE: "not an MTK download port" (log VID/PID)
  ▼
S2 CLAIM+HANDSHAKE ── claim interface, detach kernel driver (PC) / request permission (Android)
  │  Spam 0xA0 (short interval, bounded, e.g. ≤3 s / N tries) until 0x5F, send 0x0A 0x50 0x05, echo-check each byte
  │  Fail ► retry once after re-enumeration ► DONE: HANDSHAKE_FAIL (cable/driver/watchdog/PL timeout differential)
  ▼
S3 IDENTIFY (Tier-0 reads only)
  │  GET_HW_CODE 0xFD → hwcode/subcode/hwver/swver; GET_TARGET_CONFIG 0xD8 → SBC/SLA/DAA bits
  │  Optional, timeout-guarded: MEID, SOC_ID (skip silently if unsupported — Penumbra lesson)
  │  Optional: READ32 whitelist probes (watchdog reg) to confirm live BROM vs stub
  ▼
S4 DECIDE (pure decision tree, no I/O beyond S3)
  ├─ DAA=0 & SLA=0 ─► S5 with stock/matching DA (still verify DA hwcode matches S3)
  ├─ SLA/DAA on, user supplied OEM auth file + signed DA for this hwcode ─► S5 (SEND_AUTH/SLA answer)
  ├─ SLA/DAA on, SoC+DA in known-vulnerable table (kamakiri2/carbonara/heapb8 by hwcode AND DA build)
  │    ─► explicit consent screen: "RAM-only patcher, no flash write in this app" ─► S4a PATCH (RAM only) ─► S5
  └─ DAA+SLA+Remote-Auth, OR fused, OR BROM patched + no valid DA, OR DA build patched & no signed DA
       ─► DONE: BLOCKED_AUTH (this is a successful diagnostic outcome — see §5 wording)
  ▼
S5 DA1 LOAD ── SEND_DA 0xD7 (DA1 region only, hwcode-checked, hash logged), JUMP_DA 0xD5
  │  EMI: Preloader mode → EMI from live Preloader; BROM mode → EMI parsed from user-supplied Preloader file for this exact model
  │  DA1 sync (expect 0xC0 / DA START), SET-RUNTIME-PARAMETER log level only
  │  Fail codes mapped: DA_HASH_MISMATCH 0xC0070004, Write not allowed 0xC002000C, AUTH_NEEDED 0xC0020004
  ▼
S6 DA2 LOAD ── BOOT_TO DA2 (signed/stock, or patched only if S4a path), DA SLA challenge if DA.SLA set
  │  Fail ► DONE: BLOCKED_DA2 (report DA1-OK/DA2-blocked distinctly — very informative for repair)
  ▼
S7 DA READ SESSION (allow-list only)
  │  devinfo → storage detect (eMMC/UFS, LU count, block size, capacity) → GPT read (all LUs)
  │  → health checks (§ below) → optional user-selected partition reads (size-capped, hashed, resumable log)
  │  Session watchdog: any timeout ► one resync attempt ► abort session, keep partial log; NEVER auto-retry with a different exploit
  ▼
S8 CLOSE ── send only session-end / reset-to-boot if user chooses "reboot device" (labelled as a state change, not a write)
     Otherwise: instruct user to unplug + long-press power. Emit signed/structured report (JSON + human text).
```

Timeout/retry rules (design values, *speculation — tune on bench, not sourced constants*): Preloader claim must be pre-armed before plugging in (listen first, like mtkclient/SP Flash: start tool, then connect). Handshake spam bounded; DA transfers chunked with per-chunk ACK + overall deadline scaled by size; GPT/storage reads retry ≤2 with backoff; exploit paths retry **0** times automatically (a failed patcher attempt can leave RAM in unknown state — require unplug/replug and fresh S0).

#### Health classification purely from reads

| Evidence pattern | Likely cause (report as *likelihood*, not certainty) |
|---|---|
| No enumeration at all, on known-good cable/port/host | Battery deeply discharged / PMIC / board / USB port damage. App cannot distinguish these — say so. Try (user action, not app write): charge 15–30 min, different cable/port, testpoint only by a technician. |
| Enumerates BROM only when Preloader is invalid/absent; GPT shows preloader partition zeroed/corrupt; storage otherwise reads fine | Preloader corrupt/missing — classic software brick, *most rescuable* class (by an authorised flasher, not by this read-only app). |
| Preloader enumerates (2000) briefly, never BROM, handshake in Preloader OK, DA reads OK, but boot partitions (boot/lk/vbmeta) hash/read mismatch or GPT entry corrupt | Later boot-chain / partition corruption, storage likely healthy. |
| DA loads, DRAM init fails / EMI mismatch, or storage detect returns 0 capacity / no LUs / persistent read errors across LUs at same offsets | DRAM/EMI mismatch (wrong DA/Preloader supplied) **or** eMMC/UFS failure. Re-test with model-exact Preloader/DA before declaring storage dead. |
| Storage reads OK, GPT intact, all key partitions read + hash stable on re-read, target config normal | Storage + boot chain look healthy from BROM view → cause is likely *above* this layer (kernel/Android data, battery gauge, display, PMIC rails) — BROM rescue cannot see it. |
| Repeated disconnect at same transfer offset, worsening with heat/time | Marginal storage / power / cable — flag “unstable reads, hashes unreliable”, do not present dumps as verified. |
| Target config shows fused + remote-auth, DA rejected | Not a “dead phone” fault at all — security policy working as designed. |

#### (d) App architecture

- **Layers:** (1) `UsbTransport` — PC: Rust `nusb` (Penumbra model) or libusb-1.0/UsbDk on Windows, udev on Linux; Android: `UsbManager` + `UsbDeviceConnection.bulkTransfer/controlTransfer`, claiming CDC/ACM-like interface. One transport interface, per-OS backends, all transfers timeout-parameterised. (2) `BromProtocol` — handshake, Tier-0 commands only. (3) `DaProtocol` — three separate modules `Legacy/XFlash/XML`, selected by DA header (`MTK_AllInOne_DA_v3` vs `MTK_DA_v6`), never by guess. (4) `DaParser` — offline parsing of DA files (magic `MTK_DOWNLOAD_AGENT`, entries, regions, hwcode, sig lengths) *before* any device connection, so a wrong DA is rejected on the host. (5) `PolicyEngine` — the S4 decision tree + allow-list enforcer (below). (6) `Diagnostics` — GPT parser, hash/stable-re-read checker, health classifier, structured logger.
- **Android-host vs PC — honest assessment:** PC is the reference platform (drivers, libusb control transfers for Kamakiri2 linecode, kernel-detach, long transfers, power). Android host adds: USB permission dialog per enumeration (device re-enumerates BROM→DA, so permission must be re-requested — the Termux fork's ~3 s popup race is the symptom), OTG power limits (host phone must power a dead phone's SoC), no driver/filter control, `controlTransfer` quirks for linecode exploit, and background-kill risk during long reads. **Recommendation (design proposal):** ship PC first; Android-host as “Tier-0 probe only” (enumerate + handshake + hwcode/target-config if permission lands in time) until a native UsbManager implementation is bench-proven per SoC — do not port the Termux polling hack as the architecture. WebUSB/WebSerial: no BROM implementation verified; Chrome-Android WebUSB exists but CDC/permission/re-enumeration behaviour for MTK download ports is unproven — classify as speculation/R&D.
- **Hard safeguards (defence in depth, all four required):**
  1. **Compile-time exclusion:** write/erase/format/poke/seccfg/rpmb-write/efuse-write command encoders are *not in the binary* — not just disabled in UI. Separate `mtk-readonly` crate/binary from any full tool; CI grep for forbidden opcodes/XML command strings (`CMD:DOWNLOAD-FILE` to flash, `WRITE`, `ERASE`, `FORMAT`).
  2. **Runtime allow-list firewall:** every outbound DA/BROM packet passes a single `PolicyEngine::authorize(cmd)` that defaults to deny; allowed set = §2 Tier-0 + DA read/devinfo/storage/GPT commands for the negotiated protocol version. Log every denied attempt (bug or attack).
  3. **DA provenance:** only load DAs whose hwcode matches S3, whose signature/hash is logged, and that come from a user-supplied firmware package or a pinned, hash-verified bundle. Never download a DA at runtime. Patcher payloads likewise pinned + hash-shown on the consent screen.
  4. **No persistence of secrets/IDs:** MEID/SOCID/serial hashed in logs by default; partition dumps encrypted-at-rest option + explicit user-chosen destination; no network calls in the rescue session (airplane-safe by design).
- **Logging/report:** append-only session log: host OS/backend, VID/PID sequence with timestamps, handshake result, hwcode/target-config raw + decoded, DA file hash + build identifier, each command + status code, GPT dump, per-partition SHA-256, health verdict with evidence links. Export JSON + PDF/text. This log *is* the product when reads are blocked (§5).

### 5. Hard limits and failure cases — (e) Limits/blockers table

| Blocker | How detected (read-only) | Honest report wording / next step | Workaround in a read-only app? |
|---|---|---|---|
| Fused DAA+SLA+Remote-Auth (server-side auth) | Target config bits + `0xC0020004`, DA rejected; mtkclient: “no public solution” | “Security policy (DAA+SLA+remote auth) requires OEM authorised service. No read beyond identification is possible with public tools.” → OEM service centre | **None** |
| BROM USBDL disabled by OEM / efuse | No `0003` ever; only Preloader `2000`, or nothing; testpoint also fails (efuse case documented) | “BootROM download interface is disabled on this unit (efuse/OEM policy).” → try Preloader path if available; else OEM | Preloader-mode DA with signed DA only |
| Patched V6 BROM (MT6781/6789/6855/6886/6895/6983/8985, MT8985…) + no valid DA | Hwcode in V6 list + patcher fails / no DA entry for hwcode | “This SoC's BootROM is patched; a model-exact signed DA is required and was not supplied/found.” | Signed DA via `--loader`-equivalent only; unfused units only per mtkclient |
| Carbonara-patched DA + heapb8-patched DA (DA built after ~Nov 2024 fix) | DA build scan (hash-offset pattern absent / boot_to forces `0x40000000`); heapb8 pattern patched | “Supplied DA is patched against all public DA exploits and is not signed for this device.” → obtain older/signed DA from exact firmware, or OEM | None with that DA |
| DA SLA with key in OEM `SLA_Challenge.dll` / service tool only | DA2 up, commands locked, SLA challenge unanswered | “Download Agent requires its own SLA authentication (separate from BROM SLA).” | Only if legitimate key/auth bundle supplied |
| No valid Preloader in flash + BROM locked | BROM handler may appear (Ledger condition) but auth blocks DA; or no port | Distinguish “BROM visible, DA blocked” from “no BROM” in report | None |
| Wrong/missing EMI (DRAM) config | DA1 up, DRAM init fail, storage never detected | “DRAM initialisation failed — likely wrong Preloader/DA for this exact model, not yet proof of hardware failure.” Re-test with exact firmware | Model-exact Preloader file |
| Dead eMMC/UFS, PMIC, battery, board, USB port | No enumeration, or storage detect/read fails consistently across DAs/cables | “No evidence of a software-only fault; hardware diagnosis (power rails, storage) required.” Never recommend a flash as a test | None — flashing a dead-storage phone destroys remaining evidence |
| Encrypted userdata (FBE + TEE) | Partitions read fine, contents are ciphertext; CVE-2026-20435 class issues are in Preloader/TEE, patched Jan 2026 | “Partitions were read, but userdata is encrypted and cannot be interpreted by BROM reads.” Reading ≠ recovery of photos/data | None in scope |
| Samsung/Oppo/Vivo etc. BROM closed by OTA update | History + Preloader-only access (Chimera docs trend) | Note update-closed BROM; use Preloader path, report reduced confidence | Preloader signed-DA path |
| Host-side failures: Windows driver/UsbDk, Linux udev, Android permission race, USB hub/cable, Preloader 2–3 s window | Handshake fail with enumeration present | Report as *host* failure, distinct from target failure; instruct pre-arm + direct port + known-good cable | Retry UX, not exploits |
| EMFI-only bypass (MT6878 etc.) | Whitelist blocks reads, no software exploit known | “Only published bypass for this configuration requires laboratory fault-injection equipment — out of scope for software rescue.” | None (software) |

**Anti-pattern to explicitly forbid in product copy and in code:** if reads are blocked, do **not** escalate to “try Format All + Download / write a donor preloader / erase seccfg” as a diagnostic. Every such step destroys the very evidence (GPT, NVRAM/NVDATA with IMEI/calibration, RPMB state) needed for a later authorised repair, and on fused devices it still won't succeed.

## Could not verify
- CVE mapping for heapb8: Penumbra says CVE unknown; single-source CypherByte claim of CVE-2025-20658 for DA2 heap overflow was not corroborated by Penumbra/R0rt1z2/MediaTek bulletin in sources opened — flagged unverified, not used as a load-bearing fact.
- CVE year for Ledger's *second* (Mar 2026, Trustonic TEE/preloader) disclosure: most blogs say CVE-2025-20435, Android Authority + Vulners say CVE-2026-20435 with 5 Jan 2026 OEM fix — report follows the latter and notes the conflict. This is distinct from Ledger's Dec 2025 EMFI work on MT6878, which has no CVE as a hardware attack.
- No production native-Android (UsbManager) or WebUSB BROM read tool was found; only the BETA Termux fork. Absence of evidence, searched 2026-12-02 — not proof none exists in closed/commercial tools (Chimera is PC/closed).
- Exact Penumbra release versioning: project is commit-driven (git.kaerulabs.com) with no tagged “release” found; dates given are commit dates.
- SP Flash Tool “latest” is based on archive/mirror checks (MediaTek has no public download page).

## Sources
All read/searched 2026-12-02 via web index / page fetch; “verified” = page text opened, others = search-result text from the same session.
- mtkclient README (mirror of github.com/bkerler/mtkclient) — https://awesome.ecosyste.ms/projects/github.com%2Fbkerler%2Fmtkclient — V6 SoC list, patched BROM, valid DA, UNFUSED only, no public DAA+SLA+Remote-Auth solution.
- mtkclient mtk.py v2.1.4 (2018–2026) — https://raw.githubusercontent.com/bkerler/mtkclient/main/mtk.py — command surface, gettargetconfig, ptypes, auth file.
- Penumbra DA docs — https://penumbra.itssho.my/Mediatek/Common/DA/Download-Agent — protocols V3/V5/V6, DA1/DA2, boot_to/Carbonara, DA SLA, DAA efuse.
- Penumbra XML protocol — https://penumbra.itssho.my/Mediatek/Common/DA/XML-DA-Protocol — V6 XML, 0xFEEEEEEF header, CMD:START / READ-PARTITION / UPLOAD-FILE.
- Penumbra Kamakiri — https://penumbra.itssho.my/Mediatek/Exploits/Kamakiri ; Heapbait — https://penumbra.itssho.my/Mediatek/Exploits/Heapbait — heapb8 stages, ~Nov 2024 fix, CVE unknown.
- Penumbra git commits Nov 2025–Jan 2026 — https://git.kaerulabs.com/shomy/penumbra/commits/commit/afa0ac563dec748208e8f69f25fef6b1153e1071/core/src — Kamakiri2 dynamic payload 2025-12-01, XML support 2025-12-07, XFlash BROM/EMI 2025-12-10, nusb backend.
- R0rt1z2, Exploiting MediaTek's Download Agent (heapb8) — https://blog.r0rt1z2.com/posts/exploiting-mediatek-datwo/ — Chimera Sept 2025 Dimensity 9400/8400, SBC/SLA/DAA definitions, SEND_DA 0xD7/JUMP_DA 0xD5, BROM USBDL disabled by OEMs.
- Ledger Donjon, Is Your Smartphone's Hardware Safe? — https://www.ledger.com/blog-is-your-smartphones-hardware-safe — MT6878, BROM EL3, valid-Preloader condition, READ/WRITE whitelist, EMFI 0.1–1%.
- mtkclient protocol DeepWiki — https://deepwiki.com/bkerler/mtkclient/4.2-internationalization and https://deepwiki.com/mt6572-mainline/da-boot/2.1-cli-and-device-detection — GET_HW_CODE 0xFD, GET_TARGET_CONFIG 0xD8 bits 0x1/0x2/0x4, handshake 0xA0→0x5F + 0x0A 0x50 0x05, VID/PID 0003/2000.
- VID/PID + timing — https://www.techeia.com/blog/download-mtk-usb-vcom-driver-windows-11 and https://frpb.in/blog/mediatek-brom-mode-drivers-flash-tool — 0E8D:0003 BROM, 0E8D:2000 Preloader, 2–3 s Preloader window, DA 2001.
- MT6768 / BROM disabled since ~2023 — https://wiki.nura.eco/wiki/MediaTek_Helio_P65_(MT6768)
- Chimera BootROM/Preloader help — https://chimeratool.com/en/docs/mediatek-bootrom-mode — OEMs closing BROM via updates, Preloader fallback.
- SP Flash Tool versions — https://xiaomifirmware.com/downloads/download-sp-flash-tool-5-1648-00-000/ — v6.2404/v5.2404, Jan 2024 files, flash.xml vs scatter.
- Android Authority on CVE-2026-20435 — https://www.androidauthority.com/mediatek-chip-vulnerability-3648555/ — Jan 5 2026 OEM fix, March bulletin (secondary; CVE-year conflict noted above).
- MTKClient-NoRoot-Termux — https://github.com/itz-termux-dev/MTKClient-NoRoot-Termux — created 2026-04-10, BETA, OTG, ~3 s permission popup.
