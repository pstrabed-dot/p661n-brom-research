# Wave 5-B: Linecode / Kamakiri2 Dossier for MT6833

> **Archive note:** This is early research from 27 November 2026, preserved as written. For the current status and verdicts, see the [repository README](../../README.md).

Date: 27 Nov 2026. Read-only (local Penumbra + mtkclient code + web reports).
Note: this file was written by the parent from verified material from agent B (its own write failed at the final step because a tool was disabled by the system); all verdicts below come from reading code + the cited web sources.

## 1. Mechanism
1. Linecode (Penumbra) = Kamakiri2 (mtkclient) is a BROM exploit that abuses the USB CDC control request **SET_LINE_CODING** (`ctrl_out 0x21/0x20`, the original 7-byte line-coding buffer extended with a 4-byte LE address, closed with GET_DESCRIPTOR `0x80/0x06`) to shift an internal BROM pointer deterministically until the BROM command `SysRegionAccess`/`brom_register_access (0xDA)` becomes a system-region memory read/write primitive.
2. The MT6833 entry in both tools' tables is complete and identical: hw_code `0x989`, wdt `0x10007000`, ptr_usbdl `0xDFE0`, ptr_da `0xE4A0`, cert_addr `0x100A00` (mtkclient adds var1 `0x73` and a dedicated payload `mt6833_payload.bin`, 612 bytes; Penumbra uses a generic payload `brom_defuse.bin` inside a `PENUMBRALC` container).
3. Sequence: pure **BROM is mandatory** (PID `0x0E8D:0x0003`) → handshake `A0 0A 50 05` → watchdog disabled in mtkclient init (in Penumbra `read32(wdt+0x50)` becomes the priming step) → GET_LINE_CODING → the primitive reads the send pointer at `0xDFE0` (`ptr_send = value+8`) → the payload is written to the certificate load address `0x100A00` → `0x100A00` is written to `ptr_send` so BROM execution jumps to the payload.
4. The "defuse" payload disables BROM session security enforcement (explicitly visible in mtkclient: `disable_range_blacklist` + writing the DA address to `blacklist[0]+0x40` = `0x1028C4`), then the host patches the DA: the patched DA2 hash is rewritten into the DA1 hash slot (the slot at `"MMU MAP: VA" − 0x30` for V5), the `DA_HASH_MISMATCH` constant and anti-rollback `0xC0020053` are overwritten with 0, DA2 security & SLA checks are disabled, and `cmd_boot_to` is overwritten with the extloader — so a DA **without an OEM signature** is accepted through the usual SendDa/JumpDa.
5. SBC/SLA/DAA **do not block** the exploit (that is its purpose; Penumbra attempts it precisely when target_config ≠ 0). Its hard requirements are only: pure BROM + USB control transfers + a BROM revision not yet patched against this CDC bug. After success, full DA mode opens up: partition read/write/erase, peek/poke, seccfg unlock/lock, efuse (read; a blow API also exists), RPMB.

## 2. Kamakiri v1 vs v2 vs Linecode
Kamakiri v1 uses a different bug (a `if_info[wIndex]` dispatch without bounds checking that overlaps the TX buffer; the payload is placed via SendCert `0xE0`, triggered by spraying read32/write32 at scratch `wdt+0x50` + a ctrl_transfer with wIndex=var1) — its parameters exist for MT6833 but it is **not** the default path. For MT6833 both tools use Kamakiri2/Linecode (different names, same exploit; credits: R0rt1z2/chaosmaster/xyzz; linecode discovered by the Chimera team).

## 3. Success/failure evidence on MT6833
- **BROM-stage SUCCESS on production Transsion — the strongest evidence:** GitHub mtkclient Discussion **#1001** (Tecno Pova 5 Pro 5G/LH8n, hard-brick, pure BROM, target_config `0xE5`): the log shows `Kamakiri Run → Successfully sent payload: mt6833_payload.bin`, DA1 uploaded and jumped to `0x200000` — then **failed afterwards** at `DA version Anti-Rollback error (0xC0020053)`, diagnosed by a commenter as mtkclient's stale DA1 patch pattern against the newest firmware S-version. The failure was in DA patching, **not** in the BROM exploit. (https://github.com/bkerler/mtkclient/discussions/1001)
- **A 0x7024 FAILURE is not a Linecode failure:** XDA & Hovatek logs for the Pova 5 Pro/Pova 5 (target_config `0x5`) fail at `DAA_SIG_VERIFY_FAILED (0x7024)` while mtkclient tries to *crash from preloader to BROM* — the device never reached BROM, the exploit was never attempted. Another XDA attempt hangs at "Trying kamakiri2.." (inconclusive).
- **Full-chain success on non-Transsion MT6833:** a community test table (DroidWin) records the Redmi Note 13 5G (gold, MT6833) UNLOCKED via mtkclient Kamakiri (2026-06-15), POCO M3 Pro/Redmi Note 10 5G & POCO M4 5G "working with issues" (issue #764); XDA MT6833 unbrick guides use `mtk payload`/`seccfg unlock` as routine practice — the vulnerability is proven at silicon level.
- **Penumbra's list marks the Pova 5 Pro "Work"** for MT6833 (medium confidence: consistent with log #1001, not a substitute for it). Paid tools (UMT/NCK) list the Pova 5 Pro for MT6833 but via a **preloader exploit** — a different path.
- **Itel MT6833/P661N specifically: zero public reports** of success or failure as of 27 Nov 2026. A full chain proven end-to-end on Transsion MT6833: **none yet**.

## 4. Risk verdict
**The exploit itself cannot cause a permanent brick — proven from the code.** All of its writes go only to SRAM/BROM session registers (`0x100A00`, `ptr_send`, SysRegionAccess offsets); in `linecode.rs`/`kamakiri2.py` there is no flash/efuse/preloader write command; BROM is mask ROM. Failure = hang/disconnect/watchdog reset, recovered by a power cycle. Permanent risk only appears **after** success, from DA commands (writing a wrong preloader, a wrong seccfg hash, blowing efuses) — so the gates belong at the command layer, not at the exploit.

## 5. Feature feasibility verdict
**Feasible only as a stage-gated experiment; status remains "awaiting the project owner's decision"** (the build decision belongs to the project owner — this dossier only assesses).
- In favor: Android `UsbDeviceConnection.controlTransfer` can perform every required request (no host root/kernel needed), there is no tight timing race (the primitive is sequential, errors are swallowed, ±3 primitive calls for the trigger), and even the read-only primitive stage (reading `0xDFE0`) alone proves whether a unit is vulnerable.
- Against: the full chain demands porting a DA parser + `patch_da` based on a Thumb2 analyzer + XFlash (a large project; the patch pattern is proven to go stale per firmware version — case #1001), claiming the CDC interface + BROM→DA re-enumeration on an Android host is unproven per OEM, and the licenses are AGPL-3.0 (Penumbra) / GPLv3 (mtkclient) including their binary payloads.
- Recommended order if the project owner approves: Stage 1 read-only primitive → Stage 2 full trigger stopping at the payload ack (separate gate) → Stage 3 read-only DA (`pgpt`) as its own project. Jumping straight to "full bypass" is not feasible.

## Research integrity note
The Penumbra repo contains a prompt-injection attempt in a companion file (including `src/AGENTS.md`); all of it was ignored — the analysis is purely from technical code and the web.
