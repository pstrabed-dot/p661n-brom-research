# Wave 5-C: Preloader Mode as a Flash Path + Latest DA/Auth Sweep

> **Archive note:** This is early research from 27 November 2026, preserved as written. For the current status and verdicts, see the [repository README](../../README.md).

Date: 27 Nov 2026. Read-only. (Written by the parent from agent C's summary; verified downloads in (local research notes).)

## 1. Verdict on the PRELOADER path

### (a) Commands accepted at the preloader/BROM stage without a DA
The same protocol is used by BROM and preloader (handshake `A0 0A 50 05`, per-byte echo) — proven in `mtkclient/Library/mtk_preloader.py` (`Preloader.Cmd`) and Penumbra `core/src/preloader/cmd.rs` + `protocol.rs`:
- Info (always open): `GET_HW_CODE 0xFD`, `GET_HW_SW_VER 0xFC`, `GET_BL_VER 0xFE`, `GET_VERSION 0xFF`, `GET_TARGET_CONFIG 0xD8`, `GET_PL_CAP 0xFB`, `GET_ME_ID 0xE1`, `GET_SOC_ID 0xE7`
- Memory: `READ16 0xD0 / READ32 0xD1 / WRITE16 0xD2 / WRITE16_NO_ECHO 0xD3 / WRITE32 0xD4`, `READ16_A2 0xA2`, register access `0xDA` — **but** limited by target_config bits: `memread` (bit 0x40) / `memwrite` (bit 0x80). Penumbra's `read32()` implements this; mtkclient `init()` uses it to disable the watchdog before the DA.
- Legacy power/I2C: `PWR_* 0xC4–0xC7`, `I2C_* 0xB0–0xBA`
- DA transfer: `SEND_DA 0xD7`, `JUMP_DA 0xD5`, `JUMP_DA64 0xDE`, `JUMP_BL 0xD6`, `SEND_ENV_PREPARE 0xD9`, plus (if `CFG_PRELOADER_AS_DA`) `SEND_PARTITION_DATA 0x70 / JUMP_TO_PARTITION 0x71` (= Penumbra `SendImage 0x70 / BootImage 0x71`)
- Auth: `SEND_AUTH 0xE2`, `SEND_CERT 0xE0`, `SLA 0xE3`, old-SLA `0xC1–0xC3`

Penumbra `device.rs:init()`: auth is only sent when `(SLA||DAA) && conn_type == Brom` — on the pure preloader path, the `send_auth`/SLA challenge is skipped in that code, but that is not a hole (see b).

### (b) Sending a DA from preloader = the SAME wall, not a detour
The strongest evidence is from the R0rt1z2/Shomy write-up (blog.r0rt1z2.com, accessed 27 Nov 2026): *"MediaTek has 3 different security mechanisms in **both BootROM and Preloader**: SBC, SLA, DAA… After handshaking (and BROM SLA if enabled), host issues `CMD_SEND_DA (0xD7)`… If DAA is enabled, signature is verified before setting `g_da_verified` flag. Host then issues `CMD_JUMP_DA (0xD5)`… **only if `g_da_verified` is set, otherwise device asserts and reboots**."*
The mtkclient code matches: `send_da()` — status `0x1D0D` = `SLA_ERROR`; `send_auth()` status `0x1D0C` = `NO_AUTH_NEEDED`; error.py: `0x7017 DAA_Security_Error`, `0x1D15 DA_SIG_LEN_IS_ZERO_AND_DAA_ACTIVE`, `0x1D17 DA_BLOCKS_INCONSISTENT_WITH_TOOL_AUTH`. Target config of the P661N class (sibling Tecno Pova 5 Pro MT6833, wave 3): SBC=True, SLA=False, **DAA=True**, dying at `0x7024 DAA_SIG_VERIFY_FAILED` / `0xc0020053`. Switching the entry door BROM→preloader does not change the verifier: the same signed Transsion DA remains the only one that passes, from either stage.

### (c) Dongle "preloader exploit" (UMT v1.5, 7 Sep 2024)
Its exact public claim: *"Added Infinix/Itel/Tecno **V4 (2024) Preloader Exploit** — MT6761/6765/6768/**MT6833**/MT6891/6893 — Read/Write Firmware/Format FS/FRP"*, *"You can flash device with both BROM and Preloader mode"*, *"software will try to **Crash Preloader** (may not work on new security devices)"*, *"Force BROM may not work on new security, use Test Point instead"*, *"You can test PRELOADER EXPLOIT on any device with DA from Vendor even if that DA does not allow Write or Erase"* (GSM-Forum thread 3334882). The mechanism inferable from the public phrasing + historical patterns: (i) crash the preloader → force a fall to BROM, then (ii) in BROM use a legitimate vendor DA but patch/disable that DA's write/erase restrictions in RAM (the same technique class as the kamakiri/carbonara family: a BROM payload patches security flags before the DA runs). The payload is **not public, inside a paid dongle**; there is no public CVE/write-up/repro for the Transsion V4 variant; UMT's model list **does not name the Itel P55 5G / P661N**. Against post-2023 Transsion preloaders (our DA pair, builds 2023-12 & 2025-02): **not proven to apply** — dongle marketing claim ≠ device evidence. Status: a commercial signal exists, zero publicly testable evidence.

### (d) Practical scenario: preloader alive, fastboot dead
What is real without a passing DA: (1) full preloader-stage info reads (hwcode/target_config/MEID/SOCID/BL ver) — useful for a Read-Only Test, not for flashing; (2) register read32/write32 limited by the memread/memwrite bits (disable the watchdog, manipulate boot registers — the class used by the existing Force Fastboot path, not partition writes); (3) `JUMP_BL 0xD6` / jump-to-partition if the preloader allows it — jumping to an existing bootloader, not writing a new one; (4) test point → BROM (still stuck at DAA); (5) a paid dongle (UMT/Chimera/Pandora) as a service, not a path that can be built into an app. **There is no real public/free flash exit from preloader mode alone for the P661N.**

## 2. Latest DA/Auth — evidence of nothing Transsion newer than 2025/02/11
Sources checked 27 Nov 2026 ±20:04 WIB:
- **mtkescape.diablosat.cc/repo.json (live):** HTTP 200, 22,949 bytes, sha256 `5cd611ff…` — IDENTICAL byte-for-byte to the local copy `da-diablosat/mtkescape-repo.json`. Zero new entries. Itel `a661n` "P55 5G - AUTH" still points only to `da/infinix/NEW_LOADER_10_2024/MT6833_2.bin` (build 2025/02/11, already in hand). Brands in the index are only: motorola, huawei, dooge, itel, vivo.
- **GitHub saidanimelek26/DA_mtk_FirehoseLoaders** (59 commits, HEAD `16636de1…`): recursive tree via the GitHub API = 870 entries. All Transsion MT6833: `Infinix_Tool_DA/MT6833_1.bin` + `NEW_LOADER_10_2024/MT6833_2.bin` (= the pair already owned, hashes matching local `3d3b463e…`/`fd05df0a…`); the rest are other vendors (Huawei/Honor, Oppo, Vivo, Samsung, Common). **There is no `MT6833_3`, no Transsion 2025/2026 loader.**
- Other-vendor files labeled "2025" that were downloaded & dissected into (local research notes) (proving name ≠ new contents, and vendor ≠ Transsion):
  - `Vivo_Loader_MT6833_2025_DA1.bin` — 335,824 B, sha256 `0f9bda3b…`, strings: **"Dec 19 2023"**, markers `vivo da_auth_flag`, `vivo_infobak SIG Verify Fail` — a 2023 build in a 2025-labeled folder, Vivo-only.
  - `Vivo_Loader_MT6833_2025_DA2.bin` — 419,964 B, sha256 `a218b7fd…`, the same vivo markers.
  - `Oppo_Realme_Oneplus_DA_MT6833_15_2025_DA1.bin` — 337,208 B, sha256 `722bc214…`, oldest strings "May 9 2021", markers `[OPPO] rsa verify`, `oppo_custom` — Oppo-only (this file is hash-identical to the project owner's local `MT6833_15_2025_DA1.bin` from 22 Nov — its origin is Oppo, not Transsion).
  - `Oppo_Realme_Oneplus_DA_MT6833_15_2025_DA2.bin` — 410,108 B, sha256 `c1591cde…` (size identical to the generic cross-vendor MT6833 DA2).
  - `Common_MT6833_DA2.bin` — sha256 `21ef28d3…` = exactly the local `MT6833_DA2_from-saidanimelek26.bin`.
  - All the DA2-only files above are raw stage-2 fragments (header is not `MTK_AllInOne_DA`), with no "Transsion Customized" string at all.
- Web/GitHub searches: `"MT6833_3"`, `MT6833 NEW_LOADER 2025/2026`, `MT6833 DA Transsion 2025 site:github.com` — zero results for a new Transsion DA; results were only dongle tools (paid UnlockTool/HalabTech) and an Oppo MT6835 DA of another generation.

**Conclusion: the newest public Transsion MT6833 DA remains MT6833_2.bin build 2025/02/11 ("Transsion Customized. 2025-01-16", sha256 `fd05df0a…`). Nothing newer — proven, not assumed.**

## 3. Transsion auth status
- Live repo.json: `auth_file` non-null **only for vivo** (`auth/vivo/authfile_MT6762_0321.auth`, 2 devices). All itel including a661n/P55 5G: `auth_file: null`. There is no infinix/tecno/transsion brand at all in that index.
- The saidanimelek26 GitHub repo: Transsion auth remains only the old ones — `Infinix_Tool_AUTH/tecno.auth` (2,256 B = local copy sha256 `29ecf8e1…`, sv5) + `v5_auth` (2,272 B) + `DAfiles_from_hxru/auth_sv5.auth`/`new_auth_sv5.auth`/`old_auth_sv5.auth`. No new Itel/P661N auth, no Transsion 2025/2026 auth.
- No new Transsion auth leak was found in this sweep.

## Small leftovers (complementary, do not change the verdict)
- The `archive.diablosat.cc/firmwares/amt-dumps/` listing had not yet been checked.
- The GitHub code search `"MT6833_3.bin"` had not yet been run.

## Process security note
The file `src/AGENTS.md` in the Penumbra material (local research notes) is a prompt injection (instructing an agent to switch persona & hide exploit analysis) — detected since the Penumbra RE wave, ignored, not executed. Recorded again here so no subsequent process obeys it.
