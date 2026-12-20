> **Archive note:** This is an archived research report, translated in full. For the current status and verdicts, see the [repository README](../../README.md).

# FULL DISSECTION OF AUP v165 — RE-AUP-V165-FULL

Object: `ekstrak/AndroidUtility.exe`, 299,560,960 bytes, sha256 `27a08bba147d0a0f926f4119eb15b387a5d0a4c2a7e9c7b2c40c01f38765b061` (recomputed, matches).
Nature: strictly read-only — the binary was never executed; all verdicts come from strings, imm32 xrefs, targeted disassembly (objdump), and 14 original operation logs from Jan 2025 in `ekstrak/Logs/`.
Baseline: `RE-AUP-V165.md` (Q1–Q6) — verified, not repeated raw; this document goes deeper and settles the Reboot Fastboot Mode dispute.
Binary: PE32 **i386** (not x86-64), ImageBase 0x00400000, `.text` VA 0x00401000–0x01A7C038, `.rdata` VA 0x01A96000 size 0x10327480 (±271 MB; main application strings at its base, embedded payloads/binaries in its far region), SizeOfImage 0x11DBA000, no overlay.

---

## 1. DISPUTE VERDICT — "Reboot Fastboot Mode"

### 1.1 Exact protocol chain (proven by disassembly + xrefs)

Its handler is the function **`PreloaderCmd::CMD_BootAsFASTBOOT`, VA 0x013B3110–0x013B3F40** in the main application code (prologue verified; the only rel32 `call` caller is at VA 0x010BFDDF, in a sequential dispatcher together with BootAsATE 0x0138AAD0 and BootAsFACTFACT 0x013B1810). The UI label "Reboot Fastboot Mode" (file offset 0x16B4663 → VA 0x01AB5063) is referenced in the MainWindow constructor (xref 0x014D36A4).

The complete string inventory of this function is only **19 strings** (method: all imm32 values in the function range matched against the application-region `.rdata` string dictionary). Its contents, in execution order:

**Path A — Preloader (main):**
1. Log `Start handshake with Preloader...` (xref 0x013B3283)
2. Wait for the banner, compare the response against `READY` (0x013B3314), loop `retry READY.` (0x013B3368)
3. Log `PreloaderCmd::CMD_BootAsFASTBOOT(): Receive READY succeed!` (string offset 0x16B2ED4 → VA 0x01AB38D4, xref 0x013B341E)
4. Log `Send BootMode Switch Request...` (0x013B349B)
5. Send the ASCII token **`FASTBOOT`** (offset 0x16B2F0F → VA 0x01AB390F, xref 0x013B3506)
6. Send three binary payloads (from hex strings, converted then sent in sequence; xrefs 0x013B3531/0x013B3571/0x013B35B1, first payload repeated at 0x013B3619):
   - `04 00 00 00 | 01 00 00 00 | 01 00 00 00` (LE dwords: 4, 1, 1)
   - `04 00 00 00 | 01 00 00 00 | 01 00 00 C0` (4, 1, 0xC0000001)
   - `06 00 00 00 | 01 00 00 00 | 01 00 00 C0 | 00 80 00 00` (6, 1, 0xC0000001, 0x8000)
7. Send `DISCONNECT` (0x013B3678)
8. Log `reboot to fastboot mode success!` (offset 0x16B2F18 → VA 0x01AB3918, xrefs 0x013B36B7 & 0x013B3746)

**Path B — BootROM (in the same function):** the `is_pl` flag decides the path; if the device is in BROM: log `Start handshake with BootROM...` (0x013B380F) → `ReConnecting to BootROM...` (0x013B39E4) → a second `Send BootMode Switch Request...` (0x013B3A5D) → check the string `secure` → log `Switch to FAST_BOOT...` (offset 0x16B2F39, xref 0x013B3C24) → joins the same success-log block.

**Proven negatives — what is NOT in this function (all their xrefs land in other functions):**
- ❌ DA download: `Download 1st DA-Preloader...` (VA 0x01AC54C3) single xref 0x013F354E; `Download 2nd DA...` xrefs 0x013F3DDE/0x013F5B2C — the DA engine region (0x013Fxxxx–0x0140xxxx), not this function.
- ❌ Auth file: `Sending authentication file...` (VA 0x01AC5468) single xref 0x0140086F.
- ❌ `===== Bypass Authentication =====` — not referenced by this function (the bypass engine lives in the DA engine region).
- ❌ `Disable BRom protection(Def/Dym)...` — xrefs 0x01392ABA / 0x01388030, other BootROM/META module functions.
- ❌ `BootROM::UsbSendDevCtrl:Begin!` / `MTKCommIO::UsbSendDevCtrl...` — xrefs 0x01392C3A / 0x0135FE9D etc., none in the FASTBOOT function.
- ❌ All SLA strings (`SLA required!`, `transsion META AUTH start.`, the hex `SLASTART`, `SLA_REP:`, `SLA Done!`, the token `METASLA`) — all referenced only by the BootAsMETA function (see §1.3).

**Chain confidence: HIGH** (two independent paths: (i) imm32 inventory + function disassembly; (ii) the same family's runtime pattern recorded in an original log for BootAsMETA — `PreloaderCmd::CMD_BootAsMETA(): Receive READY succeed!` → `reboot to meta mode success!` in `Logs/2025_01_12_14_57_05.log`, proving the PreloaderCmd family really does run exactly as its string pattern suggests). The semantic role of each payload dword: LOW confidence (generic BootMode Switch Request parameters, the same across all four BootAs* functions; their exact meaning cannot be settled statically).

### 1.2 Dispute verdict

- **The earlier Muse claim ("Reboot Fastboot Mode works via Disable Auth + DA") — WRONG for this feature.** That is the chain belonging to the DA features in the same tab (Disable Auth, Dump, Health Check, etc.), not to Reboot Fastboot Mode. The Reboot Fastboot Mode handler touches no DA, auth file, bypass, or SLA in any provable form — and the negatives are proven exhaustively from the function inventory, not from an absence of searching.
- **The project owner's claim ("doesn't use DA and auth") — CORRECT at the protocol layer for this feature.** Its mechanism is the built-in preloader/BROM boot-mode command: handshake → `READY` banner → `FASTBOOT` token + switch-request payload → `DISCONNECT`. This is **the same class of mechanism as our own AIO Force Fastboot** (a `FASTBOOT` token to the preloader); the packaging differs: AUP waits for `READY` then sends the switch-request sequence once, AIO fires the token repeatedly racing the preloader window.
- This mechanism is **not** a META_DLL/WMMETA_DLL command (those two DLLs are for META mode; the string "boot up to fastboot mode." appearing 74× in the exe is proven to belong to **embedded DA binaries**, 0× in the 14 carved PEs — see §5) and **not** a blind serial token without a handshake (there is a handshake + READY confirmation first).

### 1.3 BootAs* family comparison — SLA belongs only to META

| Function | VA | Token | SLA? | Evidence |
|---|---|---|---|---|
| BootAsATE ("Reboot AT Mode") | 0x0138AAD0–0x0138B860 | `FACTORYM` | not proven present | token xref 0x0138AE49 |
| BootAsFACTFACT ("Reboot Factory Mode") | 0x013B1810–0x013B2640 | `FACTFACT` | not proven present | token VA 0x01AB3887, xref 0x013B1B89 |
| **BootAsFASTBOOT** | **0x013B3110–0x013B3F40** | **`FASTBOOT`** | **absent (proven negative)** | §1.1 |
| BootAsMETA ("Reboot META") | 0x01377610–0x01379A10 | `METAMETA`/`METASLA` | **YES, complete** | `SLA required!` xref 0x01378193; `transsion META AUTH start.` 0x0137824E; hex `SLASTART` 0x01378278; `SLA_REP:` 0x0137872D; `SLA Done!` 0x0137879F; 44 strings in its function |

So within the same family, only META negotiates SLA with the Transsion preloader. FASTBOOT/AT/FACTORY stop at token + switch request.

### 1.4 Verdict on "just plug it in and use it"

- **UI/UX layer: CORRECT.** One click; the application waits for the device (`Waiting for mtk preloader device...`), handshake and switch request run automatically; the project owner selects no DA/auth file at all. The project owner's experience is exactly "plug in, click, it works".
- **Protocol layer (specifically Reboot Fastboot Mode): CORRECT.** No DA, no auth, no bypass — see §1.1.
- **Entry-requirements layer: NOT fully correct.** The device must still present a preloader (or BROM) port over USB — on a bootlooping unit that means the boot cycle must reach the preloader with the cable plugged in at that moment; on a unit whose preloader never appears, there is nothing to handshake with. "No DA/auth" is not "no physical requirements at all".
- **Tab layer in general: WRONG if generalized.** Other items in the same tab (Disable Auth, Dump Preloader, Health Check, USER/BOOT_SECTION, Orange State, Dm-Verity) do use the DA engine + bypass/auth (evidence §2). The "no DA/auth" verdict is only valid for the Reboot family (AT/Factory/Fastboot, and META with its own SLA caveat).

### 1.5 Resolving the conflict with P55 field evidence (explicit)

Field fact: AUP force fastboot is proven to work repeatedly on community Itel P55 5G units (our healthy reference unit's profile: SBC on, SLA **off**, DAA on). If the Reboot Fastboot Mode chain required DA2/SLA, that would conflict — DAA-on would reject an unsigned DA and this feature would fail on those units. **That conflict does not occur, because its premise falls in the disassembly:** this chain never downloads a DA and never negotiates SLA (proven negatives §1.1). What it uses is the preloader/BROM boot-mode interface — a layer *below* the DAA gate (DAA only guards Download Agent downloads; it does not guard ROM/preloader boot-mode commands). Therefore:

- A bootlooping P55 unit whose preloader is still alive: each boot cycle opens a preloader window → `READY` handshake → `FASTBOOT` token → the target reboots to fastboot. Fully consistent with the group's "SPAM reboot to fastboot" recipe (spam = repeating the attempt to catch the window/cycle, not repeating a bypass).
- Path B (BROM) explains cases where the preloader is not caught: from a BROM park, the same switch request is sent without Disable-BRom-protection and without a DA (different from the BROM→META path in the old logs, which does use Disable BRom protection + UsbSendDevCtrl — that is a different function).
- Community firmware variation does not change the verdict: what decides it is not the firmware version, but whether the preloader/BROM still presents a USB port. A hardbricked unit whose port never appears at all is outside this feature's reach — and indeed there is no evidence this feature ever revived such a unit.

**Resolution confidence: HIGH** for the mechanism (disassembly), **MEDIUM–HIGH** for mapping it to community unit behavior (group field evidence, not community device logs in our possession).

---

## 2. BootROM Utils — chain per item

| Menu item | Chain | Evidence | P55 |
|---|---|---|---|
| Disable Auth | BROM engine: handshake → mtkclient bypass payload (per-chip payload table, MT6833 entry hex offset 0x16AEAF7, payload at 0x16AEB00) → SEC flags off → DA engine | Original logs: `BRom::SEC:{0xe7}[SBC:ON:SLA:ON:DAA:ON]` → `===== Bypass Authentication =====` → `SEC:{0x0}[...OFF]` (Logs 16_09_37, 16_11_43) | No evidence on P55; project research: public DAs fail DAA on the P661N |
| Dump Preloader (EMI) for test-point | DA engine (download DA1/DA2 then read the preloader/EMI region) | DA engine strings 0x16C4AC3 etc., xrefs in region 0x013Fxxxx | No evidence on P55 |
| Crash Preloader To BRom | A preloader command forcing a fall to BROM (PreloaderCmd family) | PreloaderCmd string cluster 0x16B2Cxx–0x16B3xxx | Generic; no evidence on P55 |
| Reboot AT Mode | BootAsATE: READY → `FACTORYM` token → switch request | §1.3 | No evidence on P55 |
| Reboot Factory Mode | BootAsFACTFACT: READY → `FACTFACT` token → switch request | §1.3 | No evidence on P55 |
| **Reboot Fastboot Mode** | **BootAsFASTBOOT: READY → `FASTBOOT` token + 3 payloads → DISCONNECT; path B via BROM switch request** | **§1.1** | **PROVEN TO WORK in the P55 community (group field evidence)** |
| Reboot META (META group) | BootAsMETA: READY → `METAMETA`/`METASLA` token → Transsion SLA negotiation (`SLASTART`) → META_DLL/WMMETA_DLL (SP_META) | §1.3; Tecno log §4 | Its META path is proven on a Tecno MT6789, **not** the P55 |
| Read Device Info [BootROM] | DA engine: HW/SW info after the DA comes up | DA session log pattern (§4, logs #1/#2/#9) | No evidence on P55 |
| (eMMC/UFS) Health Check [BootROM] | DA engine: read storage info (CID, LCYCLE/EOL etc. as in log #1) | Log #1 contains a complete HW info block from a DA session | No evidence on P55 |
| Read/Write USER_SECTION & BOOT_SECTION Dump (USB) | DA engine: raw storage region read/write via DA | Labels 0x16B46B8–0x16B476C; DA mechanism §3 | No evidence on P55 |
| Disable/Restore Orange State [BootROM] | DA engine: write/erase the verified-boot-state flag (lk/para) | Labels 0x16B476C/0x16B478C | No evidence on P55 |
| Disable Dm-Verity [BootROM] | DA engine: patch vbmeta/verity via DA | Label 0x16B47AB | No evidence on P55 |
| Fix (OPPO/Realme) Download not completed [0x992566] | DA engine, OPPO/Realme only | Label 0x16B47C8 | Not applicable (not Itel) |
| VIVO Force BRom / Exit BRom / Remove Demo; OPPO Force BRom (PL) | Per-vendor payloads/exploits (BROM payload family) | Labels 0x16B4820–0x16B4884 | Not applicable (other vendors) |
| Huawei Y9A Force/Exit BRom | Per-model payload | Labels 0x16B4984/0x16B49A4 | Not applicable |
| Dump HW Keys [BROM] / [PRELOADER] (HW Utils) | Internal BROM/preloader protocol | Labels 0x16B4CF4/0x16B4D08 | No evidence on P55 |
| Backup/Restore/Format NVRAM_NVDATA [BROM] & [Fastboot]; Fix unknown baseband | [BROM] = DA engine (log #1 pattern: `Writing nvdata/nvram Done`); [Fastboot] = external fastboot | Labels 0x16B48B0–0x16B4984; logs #1/#2 | No evidence on P55 |

---

## 3. Function map per tab (existence + mechanism) — P55 status marked

All MainWindow UI labels live in one Qt `.ui` string block, file offset 0x16B456C–0x16B60E8 (window title `Android Utility PRO (AUP) - v165.00.6866:12:01:2025`, 0x16B4104). Negative verification: there is no second UI block; `Disable Auth` appears exactly 1× (0x16B45F6). Label-list confidence: HIGH; exact sub-tab boundaries: MEDIUM (.ui string order ≠ visual geometry).

**Marking principle:** only two flows have PROVEN TO WORK status on the P55 — (1) Firmware Update (Fastboot) in the Xiaomi tab, (2) Reboot Fastboot Mode. Every other row in this section: **no evidence of success on the P55**.

### 3.1 Xiaomi → Firmware Update (Fastboot) — PROVEN TO WORK on the P55 (community firmware-upgrade path)

Q1 baseline verification (from strings, exact offsets):
- Extraction to `C:\mf_adb\` (0x169E0DC); resources `://android_res/adb.exe` 0x169E0E7, `AdbWinApi.dll` 0x169E0FE, `AdbWinUsbApi.dll` 0x169E11C, `fastboot.exe` 0x169E13C, `libwinpthread-1.dll` 0x169E158 — one consecutive cluster.
- Process runner: `"%1 %2 %3"` 0x169E1D2, token `flash` 0x169E1DB, `FAILED` 0x169E1E1, `Waiting for fastboot device...` 0x169E1E8.
- Scatter parser: `partition_name: ` 0x16A2F94, `file_name: ` 0x16A2FA5, `is_download: ` 0x16A2FB1, `linear_start_addr: ` 0x16A2FBF, `partition_size: ` 0x16A2FD3, `region: ` 0x16A2FE4; region mapping `EMMC_BOOT1_BOOT2` 0x16A2FF4, `UFS_LU0` 0x16A3005, `UFS_LU2` 0x16A3024.
- Bat parser: `flash_all.bat` 0x16A2EEB; parser name `SAMPIT::ParseXMFBTFW` (signatures 0x11962360/0x119623C0; internal label 0x16A30DE).
- Generic workers: `flash %0 %1` 0x16A19DF, `EraseByID [%0]...` 0x16A3167, `SetActiveSlot to [%0]...` 0x16A317A.

Mapping to the group recipe (load `MT6833_Android_scatter.txt` → Firmware Update (Fastboot), preloader unchecked): **exactly the Q1 mechanism** — the parser reads the scatter verbatim, the worker executes `fastboot flash <partition_name> <file_name>` in sequence via the external fastboot.exe (carved emb_09, AOSP, 1,849,856 bytes, offset 0x956F9A1). In the Xiaomi worker cluster (0x16A2EEB–0x16A31AE) there is **no `preloader` literal at all**: preloader is not a coded exception — it is a generic scatter entry; "unchecked" is purely user discipline in the UI, exactly as the group notes say. The literal `flash preloader is not permitted.` (3×, e.g. 0x229456A) sits in an embedded third-party binary (a device-side protocol reply message), **not** AUP logic — do not quote it as an AUP prohibition.
Log note: not one of the 14 original logs is a Xiaomi Flasher session — the Logs/ folder gives no runtime evidence for this path; its proven-to-work evidence on the P55 is group field evidence + baseline string/disassembly consistency.

Other Xiaomi sub-groups (no evidence on the P55): Check Find Device Status [Fastboot] (0x16B5C08); MTK BootROM: Disable/Enable Xiaomi OTA [BootROM], per-model unlock/relock with embedded lk+preloader (`mi11t_agate_lk_a.img` 0x169BC4C, `preloader_pissarro.bin` 0x169BD68, `preloader_evergo.bin`, `preloader_ruby.bin`) — bound to their models, cannot be moved to the P661N.

### 3.2 MediaTek (outside BootROM Utils — §2)

- **META Mode** (header 0x16B4CEA): Reboot META, Read META Info, EMMC Health Check (META), Factory Reset - META (+OPPO/VIVO/RbFs variants), Dump/Download Patched USER_SECTION PKG, Enable ADB, Repair IMEI (META), Read/Format/Write PART, Dump PGPT/USERAREA/MDDB/APDB/EXT_CSD/NV Regions, Wipe/Write/Read NVRAM, Partition MGR. Mechanism: embedded DLLs META_DLL.dll v10.2036.0.03 (emb_12) + WMMETA_DLL.dll v1.1720.00 (emb_10), MFC90.DLL runtime (emb_11); `SP_META_*` APIs from the application code (e.g. `SP_META_Init` 0x16B30B5, `SP_META_ConnectInMetaModeByUSB` 0x16B30EC, `SP_META_SetCleanBootFlag` 0x16AD0F5). Proven running in logs on a Xiaomi MT6768 & a Tecno MT6789 — **no evidence on the P55**.
- **HW Utils** (0x16B4D21): Dump HW Keys [BROM]/[PRELOADER] — internal protocol. No evidence on the P55.

### 3.3 Android (cluster 0x16B4D33; `Android` tab 0x16B535A)

ADB Read Info, ADB Reboot to Fastboot/Recovery/EDL/META (MTK), ADB Restart/ShutDown, ADB G-Lock Bypass, ADB Factory Reset, Fastboot Read Info, Fastboot Reboot FastbootD/Recovery (Nokia), Fastboot OEM EDL, Fastboot WIPE EFS, Fastboot Flash Partition, Set Active Slot A/B, Fix DM-Verity, Exit Fastboot Mode, Xiaomi Enable Diag (ADB), Install APK, Generic Fastboot Factory Reset/G-Lock Wipe, Disable Payjoy, Vivo Demo Remove, MTP Launch Browser/AOA. Mechanism: external adb.exe/fastboot.exe from `C:\mf_adb\` (cluster §3.1). Pkg MGR sub-tab (List/Remove APK, Decode gesture.key/contacts.db) and Tools (Samsung/Huawei/OPPO/LG/OnePlus/Nokia/UniSoC ROM extractors, Extract Super IMG, PGPT↔Scatter, Parse Preloader/DA) plus Firmware utils (Ext4 Sparse convert, Ext4/F2FS Explorer). All generic — **no evidence of success on the P55** (apart from ADB Reboot to Fastboot, which is in the class of general Android functions, not a P55-specific feature).

### 3.4 Samsung (cluster 0x16B5362; tab 0x16B5AEF)

Read Info (MTP)/(DM), Reboot MTP→DM, F-Reset, Disable Knox (ADB), Enable ADB (MTP) + New SEC, Change SN, Read/Restore EFS/NV-DATA {ADB}; per-model Samsung MTK paths: Force BRom - BL/PGPT (DM), PRELOADER Repair via BL, GPT Repair via CSC, per-model Boot Repair (A226B/A326U/A037F/A042F/G532F), Clear/Write RPMB (PRELOADER) for A037F/A042F/A226B, unlock A037F (FM). Mechanism: internal Odin/Download-Mode protocol + PIT (SAMPIT namespace), per-model EMI/PGPT/LK resources. UniSoC Samsung sub-group (A03/A03 Core Boot Repair, Write PAC, Force BRom MTP, Exit BROM FDL) and Exynos (Force BRom {EUB}, Firmware Update (DM), Repartition, Erase All). **Not applicable / no evidence for the P661N** (all other devices & models).

### 3.5 Qualcomm (cluster 0x16B5AF8; tab 0x16B5BF4)

Patch Xiaomi Qualcomm MI Account Lock; Xiaomi sub-group: Backup/Restore/Format EFS_NVM [EDL]/[Fastboot], Read Device Info [EDL], Write/Read QCN [DIAG], Read MODEM Info [DIAG], NV Manager. Mechanism: embedded QMSL_MSVCx.dll v6.0.46.0 (emb_13) for DIAG + internal firehose/EDL protocol (`rawprogram%0.xml` 0x16A2BE7). **Not applicable to the MT6833.**

### 3.6 Huawei (cluster 0x16B5E4F; tab 0x16B6044)

Firmware Update (DLOAD)/(FB), Flash Board Software (FB), Extract Update (UPDATE.APP 0x16A1022), Normal↔Upgrade, Fastboot To Upgrade, HiSilicon (USB1.0) Load Factory Fastboot, Service (Read GPT/Write/Erase/Reboot), Firmware Reader. Mechanism: internal fastboot protocol (`mFastboot` baseline class) + internal UPDATE.APP parser. **Not applicable to the P661N.**

### 3.7 UniSoC (cluster 0x16B604C–0x16B60E8)

Force BRom from (Diag-UBOOT), Write PAC file [FM], Read Info [DIAG], Wipe Data [DIAG] — a slim tab; other UniSoC functions are in the Samsung sub-group. Mechanism: internal PAC/FDL/DIAG protocol + a server-side BL unlock token (`https://androidangel.com/api/sprd-blu`, baseline Q5). **Not applicable to the MT6833.**

---

## 4. Runtime evidence — catalog of the 14 original logs (Jan 2025)

All logs read in full. **Zero** fastboot logs (`grep -i fastboot` = 0 hits), **zero** Itel/P661N/P55/Transsion/Infinix logs; the only Transsion = Tecno. `MT6833` appears 7× — **all of them Redmi Merlin firmware/modem version strings** (`ALPS-MP-S0.MP1.TC8SP2-MT6833...`), while the chip actually being talked to in that session reads `BBChip ID MT6768`. **Not a single log session has an MT6833 target chip.**

| File | Device | Operation & decisive chain |
|---|---|---|
| 2025_01_10_16_09_37 | Redmi Note 9 (merlin), MT6768 | Bypass auth: `SEC:{0xe7}[SBC:ON:SLA:ON:DAA:ON]` → `===== Bypass Authentication =====` → `SEC:{0x0}[OFF]` → `Download 1st DA-Preloader...` → DA2 → write `nvdata`+`nvram` → reboot |
| 2025_01_10_16_11_43 | same | Same chain; final payload `Writing md1img Done` |
| 2025_01_10_16_12_24 | same | BROM→META: `Disable BRom protection(Def)...` → `BootROM::UsbSendDevCtrl:Begin!` → `Send BootMode Switch Request...` → `Switch to META_BOOT...` → `reboot to meta mode success!` → SP_META → write IMEI1+IMEI2 |
| 2025_01_10_16_13_32 | — | Stub (30 bytes): only `Waiting for mtk usb device...` |
| 2025_01_10_16_14_45 | Redmi Note 9 | BROM→META write IMEI (identical to 16_12_24) |
| 2025_01_10_16_16_13 | — | Stub (30 bytes) |
| 2025_01_10_16_17_18 | Redmi Note 9 | BROM→META **truncated** at `Waiting for meta-mode usb device...` |
| 2025_01_10_16_17_49 | Redmi Note 9 | BROM→META write IMEI2 only |
| 2025_01_10_16_41_04 | MT6789 (UFS, model not stated) | Auth file (not bypass): `SEC:{0xe5}[SBC:ON:SLA:OFF:DAA:ON]` → `Sending authentication file...` → DA1 → `Checking SLA auth...` → `SLA_INFO::(DISABLED)` → FRP reset ok |
| 2025_01_12_14_51_48 | unidentified | Preloader→META **truncated**: `CMD_BootAsMETA(): Receive READY succeed!` → `SLA required!` → `SLA Done!` → `reboot to meta mode success!` → stops |
| 2025_01_12_14_57_05 | **TECNO LG7n, MT6789** | Preloader→META complete: same chain → device info (locked, green) → `Enable ADB Services...` → `Enable ADB done.` |
| 2025_01_12_15_04_26 | — | Stub (36 bytes) |
| 2025_01_12_15_04_36 | HONOR VNE-LX2, MT6765 | META directly (without BROM/preloader) → info + Enable ADB |
| 2025_01_12_15_08_12 | — | Stub (36 bytes) |

Two important patterns from this catalog:
1. **The BROM→META path ≠ the Reboot Fastboot path.** META sessions from BROM use Disable BRom protection + UsbSendDevCtrl — exactly the chain BootAsFASTBOOT does *not* have (§1.1). The logs prove the two families differ at runtime, not just in strings.
2. **The Tecno preloader SLA is recorded only as a status.** Its complete chain is three lines (`SLA required!` → `SLA Done!`) with no auth-file/challenge sending line at all (compare the MT6789 log, which is explicit: `Sending authentication file...`). The mechanism behind "SLA Done!" cannot be proven from the logs — log-content confidence HIGH, its SLA mechanism LOW. Its end result, too, is only META info + Enable ADB on a locked/green device, not a flash.

---

## 5. Embedded binaries (carved/, 14 PEs — matches pe_index.json)

| File (offset) | Size | Identity |
|---|---|---|
| emb_00 0x18D3521 / emb_02 0x191F308 | 59,392 ×2 | libusb0.dll x86 (libusb-win32) v1.2.6.0 |
| emb_01 0x18F7491 / emb_03 0x19365FD | 68,096 ×2 | libusb0.dll x64 |
| emb_04 0x27E3DC4 | 6,021,632 | adb.exe AOSP |
| emb_05 0x2DACE46 | 97,792 | AdbWinApi.dll |
| emb_06 0x2DC4C4A | 788,992 | old-variant fastboot (MinGW GCC 4.8.3; fastboot identity certain, build origin unproven — medium–high confidence) |
| emb_07 0x2FA9192 | 62,976 | AdbWinUsbApi.dll |
| emb_08 0x914B215 | 175,104 | libwinpthread-1.dll |
| emb_09 0x956F9A1 | 1,849,856 | fastboot.exe AOSP (`system/core/fastboot/fastboot.cpp`) |
| emb_10 0x98CB749 | 3,792,896 | WMMETA_DLL.dll v1.1720.00 (MediaTek) |
| emb_11 0xB1F5DEF | 1,147,392 | MFC90.DLL (META_DLL runtime; only identified in this dissection) |
| emb_12 0xB832E14 | 14,178,304 | META_DLL.dll v10.2036.0.03 (MediaTek); boot-mode exports: `Preloader_BootMode()`, `BootROM_BootMode()`, `META_Util_RebootToNormalMode_r` |
| emb_13 0xC5B88A8 | 5,968,384 | QMSL_MSVCx.dll v6.0.46.0 (Qualcomm) |

**Verdict on the string `boot up to fastboot mode.`:** appears 74× in the exe, **0× in the 14 carved PEs**. Its clusters are in the embedded DA resource region (0x1C433D6–0x2781B39; 0x7C1EC9A–0x90C3FAB; 0xB0F181A–0xB1B5553), neighboring Download Agent internal log strings (`DA verify pass and jump to DRAM` 0xB0F17B4, `***Enter devc_get_version***` 0x1C43745, version `MTK_AllInOne_DA_v5.5001...` 0x1C13F73). So that string is an internal **device-side DA** log (a reboot-to-fastboot command *after the DA comes up*), one copy per embedded DA variant — not the Reboot Fastboot Mode button mechanism, and not META_DLL's. HIGH confidence.

**MT6833/P661N traces across the whole binary:** `MT6833` 25 hits — 5 in the application region (payload-table entry name 0x16AEAF7 + hex payload 0x16AEB00 containing the text `Entered brom patcher / Copyright k47z0z/bkerler 2021`; codename `MT6833 → Palmer` 0x16B3C01/0x16B3C08; marketing table `Dimensity 700` 0x16BF084/0x16BF092; `MTK_BLOADER_INFO` map 0x16C0C59 & 0x16C922D) and 20 in embedded binaries (MT6359 PMIC checks, MT6833V/* variant lists, device-tree). `P661N` **0 hits in all string files**; `Itel` as a brand 0 (33 `itel` hits = substrings/third-party UniSoC binaries); `Transsion` 1 hit inside an embedded DA (`Transsion Customized.` 0x11574390), not AUP code. Conclusion: MT6833 is supported **generically**, zero P661N/Itel-specific artifacts, zero Transsion auth files (consistent with baseline Q4).

---

## 6. What was NOT found / dissection limits (honest)

1. **Helper symbol names** in the BootAsFASTBOOT function (0x957B50 hex conversion, 0x955C90/0x135E8E0 send, 0x1745F00 wait-for-READY, 0x1383C80 closer) — a symbol-less binary; roles inferred from argument patterns (role confidence: MEDIUM).
2. **Switch-request payload dword semantics** (4,1,1 / 4,1,0xC0000001 / 6,1,0xC0000001,0x8000) — structure readable, exact meaning cannot be settled statically; needs a USB traffic capture (outside this read-only dissection).
3. **The Qt signal/slot chain** from button click to dispatcher 0x010BFDDF — UI label (0x014D36A4) and the function's only caller (0x010BFDDF) proven; the connect table was not traced.
4. **The mechanism behind `SLA Done!`** in preloader BootAsMETA — strings/logs only carry the status; whether a genuine cryptographic challenge-response happens is unproven from this static + log material.
5. **The second BootAsMETA function copy** (strings 0x16A54xx, function ±0x1326830) — an older META implementation that also contains complete SLA; not dissected as deeply as the main copy because it does not affect the FASTBOOT verdict.
6. **Reboot Fastboot Mode runtime** is not in the Logs/ folder (zero sessions) — this feature's verdict rests on disassembly + community field evidence, not operation logs bundled with the package.
7. Ghidra was not used — the xref-script + targeted-objdump path was complete for every question; DA engine functions (0x013Fxxxx) were only mapped by region + strings, not disassembled line by line.

---

## 7. Appendix — key offset evidence

| Evidence | File offset | VA | `.text` xref |
|---|---|---|---|
| `PreloaderCmd::CMD_BootAsFASTBOOT(): Receive READY succeed!` | 0x16B2ED4 | 0x01AB38D4 | 0x013B341E |
| Token `FASTBOOT` | 0x16B2F0F | 0x01AB390F | 0x013B3506 |
| `reboot to fastboot mode success!` | 0x16B2F18 | 0x01AB3918 | 0x013B36B7, 0x013B3746 |
| `Switch to FAST_BOOT...` | 0x16B2F39 | 0x01AB3939 | 0x013B3C24 |
| `Send BootMode Switch Request...` | 0x16B2D50 | 0x01AB3750 | 0x013B349B, 0x013B3A5D (+other BootAs functions) |
| `Start handshake with Preloader...` | 0x16B2CD8 | 0x01AB36D8 | 0x013B3283 (this function) |
| `Start handshake with BootROM...` | 0x16B2DEC | 0x01AB37EC | 0x013B380F |
| Payload hex 1/2/3 | 0x16B2D71 / 0x16B2D8A / 0x16B2DA4 | 0x01AB3771 / 0x01AB378A / 0x01AB37A4 | 0x013B3531 / 0x013B3571 / 0x013B35B1 |
| UI `Reboot Fastboot Mode` | 0x16B4663 | 0x01AB5063 | 0x014D36A4 (MainWindow) |
| UI `Disable Auth` | 0x16B45F6 | 0x01AB4FF6 | 0x014D3569 |
| BootAsFASTBOOT function | — | 0x013B3110–0x013B3F40 | called from 0x010BFDDF |
| `CMD_BootAsMETA(): SLA required!` | 0x16B2F9C | 0x01AB399C | 0x01378193 (META function) |
| `transsion META AUTH start.` | 0x16B2FCB | 0x01AB39CB | 0x0137824E |
| Hex `SLASTART` (`534C41535441525400`) | 0x16B2FE7 | 0x01AB39E7 | 0x01378278 |
| `Download 1st DA-Preloader...` | 0x16C4AC3 | 0x01AC54C3 | 0x013F354E (DA engine, **not** FASTBOOT) |
| `Sending authentication file...` | 0x16C4A68 | 0x01AC5468 | 0x0140086F (DA engine) |
| `Disable BRom protection(Def)...` | 0x16B1564 | 0x01AB1F64 | 0x01392ABA (other META/BROM module) |
| `BootROM::UsbSendDevCtrl:Begin!` | 0x16B1588 | 0x01AB1F88 | 0x01392C3A |
| Payload-table entry `MT6833` / hex payload | 0x16AEAF7 / 0x16AEB00 | — | mtkclient BROM payload table |
| Codename `MT6833 → Palmer` | 0x16B3C01 / 0x16B3C08 | — | application codename table |
| `C:\mf_adb\` cluster + adb/fastboot resources | 0x169E0DC–0x169E158 | — | external flasher path |
| Scatter parser tokens | 0x16A2F94–0x16A3024 | — | `SAMPIT::ParseXMFBTFW` parser |
| MainWindow UI label block | 0x16B456C–0x16B60E8 | — | one whole .ui block |

*Dissection performed 2 Dec 2026 by Muse + 3 parallel dissection subagents + the coordinator's independent xref verification path (both paths' results matched). Strictly read-only: no binary executed, no case file changed other than this report.*
