> **Archive note:** Historical early-research report (5 December 2026), translated in full. Some verdicts here were later superseded. For the current status, see [README](../../README.md).

# Dissection of the Gates After Stage 3a — The Stage 3b/DA2 Dead Point in AIO P661N

Dissection date: 5 Dec 2026. Type: **read-only** (device logs + STATUS.md + current app source). No build, no source edit, no STATUS.md edit from this dissection.

Scope: only the **officially signed DA** path the app already uses (the `MT6833_2.bin` container, stock DA1 → BOOT_TO stock DA2). This report **does not design and does not build any DA/SLA patch bypass whatsoever**. If the verdict is that this official path is stuck at the DA2 SLA gate, that is what is reported as-is.

Primary sources re-read for this report:

- Stage 3a pass log: `aio-p661n-log-20261129-090004_4_bb8l.txt` (428 lines) (local research notes)
- Stage 3b logs: `aio-p661n-log-20261129-103839_0_ov1q.txt` (v1.3.6), `aio-p661n-log-20261129-113356_0_nr3m.txt` (v1.3.7), `aio-p661n-log-20261129-131527_0_qkqn.txt` (v1.3.8), `aio-p661n-log-20261129-142331_0_aud7.txt` (v1.3.9), `aio-p661n-log-20261129-153402_0_6436.txt` (v1.3.10) — all in (local research notes)
- `STATUS.md` (local research notes) — especially sections 33 (BREAKTHROUGH 4), 35–49, 60, 63, 64. Warning: the App section at the head of STATUS.md and the v1.2.4/v1.2.5 sections still contain old status ("Stage 3a not yet proven"); the applicable status is the chronological sections after them.
- (Local research notes) — the entry "STAGE 3a PASSED ON DEVICE (29 Nov 08:58, v1.3.5)", the project owner's 09:22 correction, and the v1.3.6–v1.3.10 release entries.
- Current source: `DaSessionClient.kt`, `DaSessionLogic.kt`, `MainActivity.kt` (local research notes).

**Warning on reading export logs (applies to all logs below):** every export re-includes the previous session's persistent log at the start of the panel (in the 09:00 log, the 07:43–07:45 replay lines appear with a load timestamp of 08:58:01) and the STEP table at the head of the file is cumulative across exports. Raw per-file counts are therefore NOT used as run counts; what is used is the fresh timestamped session inside each file's log panel.

---

## 1. Stage 3a verdict — PASSED ON DEVICE (confidence: HIGH)

Stage 3a passed on **29 Nov 2026 at 08:58:52**, in app **v1.3.5**, log `aio-p661n-log-20261129-090004_4_bb8l.txt`, the fresh session that began being captured at 08:58:48 (not part of the 07:44 replay at lines 164–278 of the same file).

### 1.1 The pass points, per log line

| Rung | Log evidence (file 090004) | Contents |
|---|---|---|
| SEND_DA accepted | lines 363–366, 08:58:51 | DA1 334,360 bytes @0x00200000 from the 771,152-byte file; parameter status=0x0000; final answer checksum=0xBD76, status=0x0000 |
| JUMP_DA proven | lines 367–371, 08:58:51 | raw reply `00 20 00 00`, BE echo = 0x00200000 matches, BE tail status = 0x0000, sync byte **0xC0** read on the same connection |
| Attach without USB control commands | lines 372–373 | only "attached to the same BROM connection" — there are **no** CLEAR_FEATURE/SET_INTERFACE lines in this session. Compare the failed-session replay 07:44:09 in the same file, which contains those three control-command lines right before attach and dies at SETUP_ENVIRONMENT. This is device evidence for the root cause of v1.3.5 F1 (STATUS.md sections 32 & 33; (local research notes), the Stage 3a pass entry) |
| SYNC_SIGNAL | lines 374–375 | TX 4-byte packet prefixed `0x434E5953`, completed in 2 ms |
| SETUP_ENVIRONMENT | lines 376–380 | TX command `0x00010100`, TX 20-byte parameter (prefixed `0x00000002`), RX packet type=1 length=4 prefixed `0x00000000` (status 0) |
| SETUP_HW_INIT_PARAMS | lines 381–386 | TX `0x00010101`, TX 4 zero parameter bytes, RX status 0, then RX packet `0x434E5953` (SYNC_SIGNAL) as the final setup status |
| Connection agent | lines 387–395 | DEVICE_CTRL `0x00010009` → GET_CONNECTION_AGENT `0x0004000A` → RX 9 bytes prefixed `0x6C657270` → log "connection agent = preloader" |
| SET_CHECKSUM_LEVEL=0 | lines 396–404 | TX `0x00010009` → TX `0x00020003` → TX 0 → all RX status 0 |
| GET_PACKET_LENGTH | lines 405–414 | TX `0x00040007` → RX 8 bytes prefixed `0x00008000` → "packet length write=32768 read=32768" → **"DA1 synchronization complete"** |
| Storage info (UFS) | lines 415–420 | "Storage: UFS, block 4096 bytes", LU0 = 4,194,304 bytes, LU1 = 4,194,304 bytes, LU2 read (masked in the export), CID/fwver read (masked) |
| Expire date (tolerated) | line 421 | status `0xC0010004` (UNSUPPORTED_DEVCTRL) on a post-sync devctrl — the session still succeeds; not a failure |
| Final verdict | lines 422–424 | "Stage 3a PASSED (automatic post-jump chain): DA alive, storage info readable." The STEP table at the head of the same file records the only Stage 3a entry with read status: `Stage 3a sync + storage info (automatic)|UFS|1`, all other Stage 3a entries in that table `not read|0` |

The sequence above is exactly the current production sequence: `DaSessionClient.syncSession()` (`DaSessionClient.kt:554`) then `readStorageInfo()`.

### 1.2 Wrinkles that must be recorded too (not a one-press pass)

- In that same fresh session, the **first** Send DA press (lines 309–320, 08:58:26) died at the JUMP_DA tail-status read: the address echo matched but the tail status was `0xFFFFFFFF` after ±6 seconds. The **second** press (08:58:51) passed fully. The project owner's 29 Nov 09:22 correction ((local research notes)) confirms the same thing from the user's side. The valid verdict: **Stage 3a is proven able to pass and proven to pass repeatedly afterwards** (see §2: Stage 3a passed first-try in the v1.3.6, v1.3.7, v1.3.8, v1.3.9, v1.3.10 runs), but that 08:58 run itself was not one-press.
- The synchronized session lived **63 seconds** (USB unplugged 08:59:55, lines 425–428) — the ±20-second lifetime limit only applies pre-sync (STATUS.md section 33).
- After the pass, the Stage 3b button was still greyed out in the classic session (the old Linecode gate) — that was the trigger for v1.3.6 opening the Stage 3b gate (STATUS.md section 34 workstream A).

---

## 2. Stage 3b/DA2 dead-point verdict — DEAD AT THE DA2 SLA GATE, AFTER BOOT_TO SUCCEEDS (confidence: HIGH for the sequence of events; see §4 for the ranking of its causes)

The dead point is **not** at BOOT_TO and no longer at the DA2 transfer. Chronology per version, all from fresh sessions on the same device:

### 2.1 v1.3.6 — dies at BOOT_TO: `0xC0070004` DA_HASH_MISMATCH (log 103839)

- Stage 3a passed first-try (10:36:48, the full chain at lines ~257–310 of that log).
- First Stage 3b press 10:36:52: "status 0xC0070004 (DA_HASH_MISMATCH)" → "BOOT_TO DA2 failed at transfer/status." Repeat presses in the same session (10:37:01, 10:37:02, 10:37:06): generic `0xC0010001` (ERROR).
- The cause is **proven from the files, not a guess** (STATUS.md section 36): the v1.3.6 Stage 3b handler always uploads the **patched** DA2 (SHA-256 `e936c67a…`), while the resident DA1 is the **stock** DA1 whose hash slot at offset 243520 (0x3B740) contains the SHA-256 of the **stock** DA2 truncated-sig 421,724 bytes (`d9556aff…`). The hash does not match → deterministic rejection. This is an app pairing bug, already fixed in v1.3.7 (`da2UploadFor` follows the resident DA1).

### 2.2 v1.3.7 — BOOT_TO PASSES, dies at the first read: `0xC0010003` (log 113356)

Three identical fresh sessions (11:32, 11:33 ×2). The first session's pattern (lines 232–239 of that file):

1. 11:32:25 "uploading stock DA2 without patch (pair of this session's stock DA1) — 421724 bytes."
2. 11:32:25 "DA2 uploaded (421724 bytes @0x40000000) and booted." — **zero DA_HASH_MISMATCH; the hash binding is proven.**
3. Two `0xC0010004` statuses (UNSUPPORTED_DEVCTRL) — per the STATUS.md section 38 P3 dissection, both are answers to the DEVICE_CTRL *prefix* packets from `devctrlGet`, which cancel their subcommands: (1) GET_PACKET_LENGTH at the tail of `bootToDa2`, (2) GET_PARTITION_TBL_CATA in the Stage 3b handler. Neither subcommand was ever sent.
4. UPLOAD "PGPT" → `0xC0010003` (UNSUPPORTED_COMMAND); READ_DATA fallback → `0xC0010003`. Verdict: "PGPT not readable via UPLOAD or READ_DATA."
5. A repeat Stage 3b press in the same session (11:32:46): BOOT_TO is now answered `0xC0010003` — the session is already rejected/poisoned for Stage 3b (this behavior was then locked in honestly by `bootToRejected` in v1.3.7).

An honesty note: v1.3.7 **never called an SLA check at all** — the SLA_ENABLED_STATUS code did not even exist in its allowlist yet (STATUS.md section 38 P2). So this run proves "a direct read after BOOT_TO is rejected", not yet which step is missing.

### 2.3 v1.3.8 — the sync discriminator: DA2 REJECTS DA1-style synchronization; the first SLA=1 datum (log 131527)

Three fresh sessions; the BOOT_TO tail status is now recorded explicitly = **`0x434E5953` (SYNC_SIGNAL)** in all sessions (e.g. 13:13:56) and DA2 is booted. Then the DA2 synchronization probe (DA1-style SYNC + SETUP_ENVIRONMENT + SETUP_HW_INIT_PARAMS):

- Session 1 (13:13:56–13:14:08): the probe fell at SETUP_ENVIRONMENT; the drain recovered exactly 2 packets, both `0xC0010003`; packet accounting provably recovered.
- Sessions 2–3: after SETUP_ENVIRONMENT the OUT endpoint wedged (header write fell at byte 0/12 after ±5 seconds) — the old wedge signature, now at the DA2 stage.
- **New hard datum (13:14:08 and repeated in other sessions): "SLA_ENABLED_STATUS = 1"** — a DA2-stage devctrl that answers coherently, and DA2 reports SLA **active**, even though this unit's BROM target config `0x00000005` says SLA is inactive at the BROM/preloader stage.
- DA2-stage GET_PACKET_LENGTH not readable (the 32768 fallback is kept). The pure reference sequence after the probe in session 1 (SLA → packet length → CATA → UPLOAD → READ_DATA) still produced `0xC0010003` at UPLOAD and READ_DATA.
- STATUS.md section 41 verdict: UNSETTLED-1 is settled — **the reference model is right, DA2 does not demand DA1-style re-synchronization**; the probe was withdrawn in v1.3.9. A warning STATUS.md itself records: a pure-reference-sequence session *without the probe first* had never run on the device at this point.

### 2.4 v1.3.9 — the SLA dummy is answered `0xC002004A` RsaOaepFailed (log 142331)

The new sequence without the probe: BOOT_TO (SYNC_SIGNAL tail) → SLA_ENABLED_STATUS = 1 → SET_REMOTE_SEC_POLICY with a 256-byte zero dummy signature → partition reads. Repeated in fresh sessions 14:22:45, 14:23:04, 14:23:20 in this log (and 15:33:32 in log 153402):

1. "BOOT_TO tail status = 0x434E5953 (SYNC_SIGNAL)" → "DA2 uploaded (421724 bytes @0x40000000) and booted."
2. One tolerated `0xC0010004` (the internal GET_PACKET_LENGTH prefix of `bootToDa2`).
3. "SLA_ENABLED_STATUS = 1".
4. "sending the reference dummy SLA authentication — SET_REMOTE_SEC_POLICY with a 256-byte zero signature" → **"status 0xC002004A"** → "dummy authentication answered with status 0xC002004A".
5. DA2 GET_PACKET_LENGTH not readable (`0xC0010004` again); UPLOAD "PGPT" → `0xC0010003`; READ_DATA → `0xC0010003`; "PGPT not readable via UPLOAD or READ_DATA."

The code name: **`0xC002004A` = `RsaOaepFailed` ("SEC: RSA OAEP failed")** — from the Penumbra error table `src/core/src/error.rs:466`, recorded in STATUS.md section 45. The meaning proven by that name + behavior: DA2 really runs an RSA-OAEP operation over the dummy blob and its check fails — genuine cryptographic verification, not a command-presence formality. Its neighbor `0xC0020049` (RemoteSecurityPolicyDisabled) was NEVER returned — the remote-sec-policy path is active, its RSA step is what fails.

A current-source note: `DaSessionLogic.statusName()` (`DaSessionLogic.kt:438`) does **not yet** contain `0xC002004A`, so the app log prints only its raw code; the RsaOaepFailed name comes from the reference, not from the app.

### 2.5 v1.3.10 — the DA1-stage detour is also dead (log 153402)

- The "Partition Table via DA1" probe was run **11× in 2 fresh sessions** (STATUS.md section 64): every GET_PARTITION_TBL_CATA / UPLOAD "PGPT" / READ_DATA press at the DA1 stage was answered `0xC0010003`, the app verdict consistently REJECTED (example log lines 15:33:04, 15:33:12, 15:33:30, 15:33:31). **The read-partition-via-DA1 hypothesis is dead — proven on device.** The session stayed healthy after the probes (no wedge).
- The Stage 3b press afterwards in the same log (15:33:32) repeats the §2.4 pattern exactly: SYNC_SIGNAL tail → SLA=1 → dummy → `0xC002004A` → UPLOAD/READ_DATA `0xC0010003`.

### 2.6 Current source state (v1.4.2+ inside v1.4.13) — NO DEVICE LOG FOR IT YET

- `DaSessionClient.bootToDa2(addr, data)` (`DaSessionClient.kt:697`): BOOT_TO → 16-byte AddressLengthParams param + data as one `sendData` → transfer status → a **second tail status** that must be 0 or SYNC_SIGNAL (two reads, per both references) → the tail value is recorded → `da2Stage = true` → one internal GET_PACKET_LENGTH (the source of the first `0xC0010004` in the v1.3.7+ logs). Any failure sets the sticky `bootToRejected`.
- The Stage 3b handler sequence (`MainActivity.kt:7203–7262`): pick DA2 via `da2UploadFor` following the resident DA1 → `bootToDa2` → `readSlaEnabledStatus()` (`DaSessionClient.kt:950`, SLA_ENABLED_STATUS `0x040016`) → if non-zero: `attemptDa2SlaDummyAuth()` (`DaSessionClient.kt:984`, SET_REMOTE_SEC_POLICY `0x02000B`, 256 zero bytes, the result does not abort the flow) → `refreshPacketLength()` → **`runDa2ReinitReads()` (new in v1.4.2)** → `readPartitionTblCata()` → `uploadPartition("PGPT")` → fallback `readData(0, GPT_READ_SIZE)` → parse GPT + read "misc".
- Two source divergences recorded as-is:
  1. The constant `DaSessionLogic.DA2_POST_BOOT_STEPS` (`DaSessionLogic.kt:193`) still contains 7 steps without REINIT, while the real handler inserts `runDa2ReinitReads()` between PACKET_LENGTH and PARTITION_TBL_CATA. That constant is sequence documentation, not the handler's driving engine.
  2. GET_DEV_FW_INFO (`0x040013`) **does not exist** in the `Cmd` enum (`DaSessionLogic.kt:73–120`) — it is only mentioned in comments. The real-signature path (fetch challenge → answer) is therefore not connected at all; the only auth step in the app is the dummy.
- In (local research notes) there is **no device log after 29 Nov 2026** for the Stage 3b path. So the current handler sequence (with the v1.4.2 reinit reads) and the "Partition Table via DA1 v2" probe (CATA as the major command `0x00040009`, `DaSessionClient.kt:761`) **have not been tested on a device at all**. STATUS.md section 60 records the same thing for all five v1.4.2 probes ("Device evidence for the five new probes awaits the project owner's test"), and the v1.4.2 App section summarizes the still-applicable gate: "Stage 3a PROVEN; Stage 3b blocked by the DA2 SLA gate (0xC002004A RsaOaepFailed, proven on device)".

---

## 3. Separation of evidence levels

### Proven on device

- Preloader capture, handshake, Read-Only Test (HW 0x0989, config 0x00000005: SBC active, SLA inactive at the BROM stage, DAA active).
- SEND_DA of the stock DA1 accepted + DAA passed (checksum 0xBD76, final status 0x0000), JUMP_DA + 0xC0.
- **Full Stage 3a** (§1): DA1 XFlash sync, agent "preloader", packet length 32768, UFS storage readable. Repeated across versions (v1.3.5–v1.3.10).
- The old Stage 3a root cause = the v1.2.5 attach-time USB control commands (gone in v1.3.5 → the conversation runs directly; the log-line contrast in the same file, §1.1).
- BOOT_TO of the **stock** DA2 succeeds: DA2 421,724 bytes @0x40000000 booted, SYNC_SIGNAL tail status (v1.3.7–v1.3.10, many fresh sessions).
- The v1.3.6 DA_HASH_MISMATCH and its file cause (the patched pairing vs the stock DA1).
- DA2 rejects DA1-style re-synchronization (v1.3.8, 3 sessions).
- **DA2-stage SLA_ENABLED_STATUS = 1** (v1.3.8, v1.3.9, v1.3.10 — consistent).
- **The dummy SET_REMOTE_SEC_POLICY is answered `0xC002004A`** (v1.3.9 & v1.3.10, repeated fresh sessions).
- After BOOT_TO, UPLOAD/READ_DATA are always answered `0xC0010003` in every sequence variant ever tried on the device (direct v1.3.7; post-probe v1.3.8; post-dummy v1.3.9/v1.3.10).
- DA1-stage partition reads are rejected with `0xC0010003` (the v1.3.10 probe, 11×).

### Proven offline only (source/files/harness, not device)

- The DA1 hash slot → stock DA2 `d9556aff…` @ offset 243520, SHA-256 mode (the production `computeHashBinding`/`verifyBinding` functions, STATUS.md section 36).
- The full offline suites of the related releases (v1.3.7: 1248/1248; v1.3.8: 1293/1293; v1.3.9: 1301/1301; v1.3.10: 1348/1348; v1.4.2: 1486/1486) — they prove the app logic against reference fixtures, not device answers.
- The DA2 code dissection (STATUS.md section 63, Ghidra RE over the `MT6833_2.bin` DA2 region): the protected command set (UPLOAD, READ_DATA, CATA, GET_PACKET_LENGTH, ±30 devctrls, 12 major commands) is **only registered after `sla_verify` returns 0**; the DA2-stage base set is only 4 devctrls (GET_DEV_FW_INFO, SET_REMOTE_SEC_POLICY, SET_ALL_IN_ONE_SIGNATURE, SLA_ENABLED_STATUS); an unregistered code hits the sentinel → `0xC0010003`; the SLA predicate is a compile-time constant `movs r0,#1; bx lr`; `sla_verify` is two-stage (RSA-OAEP-SHA256 over the modulus embedded at DA2 file offset 0x4FF38, failure → `0xC002004A`; then a Transsion-specific hash layer). This is evidence from the same DA binary that is booted on the device, but it is still *offline* evidence — its device execution is only visible through the statuses in §2.
- The private key pairing with the DA2 SLA modulus **does not exist** in: the 47 public keyring moduli (46 mtkclient + 1 Penumbra, BE/LE/word-swap inverse test, STATUS.md sections 42/45/46), the `tecno.auth` or `auth_sv5.auth` files (RSA test: both files are only public material + issuer signatures), or the DA/auth ZIP packages available in the workspace.
- The DA write-protocol layer (WRITE_DATA/FORMAT) has been built + tested offline since v1.3.0, deliberately not connected to a button (`DaSessionClient.kt` block "v1.3.0: DA WRITE operations"; the `writeGateOrLog` gate demands `sessionSynced && da2Stage`).

### Not tested at all

- The current Stage 3b handler sequence (with `runDa2ReinitReads()` v1.4.2) on a device — zero logs.
- The "Partition Table via DA1 v2" probe (CATA major `0x00040009`) on a device — zero logs.
- DA2-stage GET_USB_SPEED as the discriminator for the mtkclient full-speed reconnect branch (the old UNSETTLED-2) — its read code now exists in the reinit set, but it has never been read on a device.
- A genuinely open DA2 session (PGPT readable) — has never happened on any device in this project.
- NVRAM/NVDATA backup and the DA write layer on a device — gated behind Stage 3b, never run.
- This whole chain on a **pure-BROM bricked unit (PID 0x0003)** — all the evidence above comes from a PRELOADER session on a healthy unit; the bricked reference unit BROM test is still a planned read-only session (STATUS.md App section v1.4.13).

---

## 4. Ranking of the DA2-gate cause hypotheses

### H1 — DA2's protected command set is not yet registered because `sla_verify` never passes; the gate is per-DA SLA cryptography whose private key is unavailable. **Confidence: HIGH. Rank #1.**

Supporting evidence, all verified above:

1. Device: DA2-stage SLA_ENABLED_STATUS = **1** repeatedly across versions, while BROM-stage SLA = inactive — the gate is specific to the DA2 stage.
2. Device: the only auth step the official path can send (a 256-byte zero dummy, exactly the path both references take when no key exists) is answered **`0xC002004A` RsaOaepFailed** repeatedly — DA2 runs genuine RSA-OAEP verification and the dummy is indeed not a valid answer.
3. Device: after that (and also with no auth step at all, v1.3.7) the protected read commands are always `0xC0010003` — the "command not registered" pattern, not "command rejected after evaluation".
4. Files (offline): the DA2 code dissection shows its registration mechanism produces exactly patterns 1–3 — the protected set is only registered after `sla_verify == 0`, the SLA predicate is constant 1, and its stage-1 verification is RSA-OAEP whose failure status is indeed `0xC002004A`, plus a Transsion-specific stage-2 hash that does not exist in either reference's model.
5. Files (offline): the private key for this DA2 SLA modulus was not found in any available source (public keyring, auth files, workspace packages) — so within the scope of the **officially signed DA path**, there is no next legitimate step the app can send.

The consequence reported as-is: **on this officially signed DA, the app path is stuck at the DA2 SLA gate.** That is a verdict on the available DA/keys, not a claim that no licensed tool in the world holds that key.

### H2 — The host opening sequence is still missing one non-auth step (full reinit / GET_DEV_FW_INFO / packet-length) before the reads. **Confidence: LOW–MEDIUM. Rank #2.**

- What supports it: v1.3.7 jumped straight to the reads; DA2-stage GET_PACKET_LENGTH has never been read successfully (its devctrl prefix is answered `0xC0010004`); the current sequence with reinit reads has never been tested on a device, so this sequence variant literally has not fallen on a device yet.
- What weakens it: the DA2 code dissection places CATA/GET_PACKET_LENGTH/UPLOAD/READ_DATA **inside the protected set itself** — if H1 is right, those reinit steps will be answered the same (`0xC0010003`/`0xC0010004`) because their handlers are not yet registered; and GET_DEV_FW_INFO is a *challenge-fetch step for auth*, not an independent opener — without a key, calling it changes no registration. H2 cannot explain `0xC002004A`.

### H3 — DA2 demands DA1-style session synchronization. **Confidence: FALLEN (proven wrong on device).**

The v1.3.8 probe was rejected in 3 sessions (drain `0xC0010003`; 2 wedge sessions). Closed; do not revive it.

### H4 — The uploaded DA2 is wrong / the hash binding is broken. **Confidence: FALLEN for the stock path.**

That was the v1.3.6 cause (`0xC0070004`, proven from the files), and after the v1.3.7 fix the stock DA2 boots repeatedly with a SYNC_SIGNAL tail. The dead point now sits *after* a successful boot.

### H5 — Partition reads can go through the DA1 stage, avoiding DA2. **Confidence: FALLEN for the devctrl variant (proven on device); the major variant is untested.**

The v1.3.10 probe: 11× `0xC0010003`. The remaining v1.4.2 major-command variant has no log yet (see dissection step L2 in §5) — its prior odds are low because the rejection pattern is identical, but evidentially it has not fallen.

### H6 — The mtkclient full-speed reconnect branch (UNSETTLED-2). **Confidence: LOW, untested.**

The link negotiates 32768 packets (high-speed behavior) at the DA1 stage; there is no device evidence that the DA2 stage falls to full-speed. Its discriminator is cheap and already built (GET_USB_SPEED is in the current reinit set), so it is closed automatically by step L1 below.

---

## 5. Next read-only dissection steps (cheapest first; without designing/building any bypass whatsoever)

**L1 — One read-only device run on the current build (v1.4.13) with a complete log.** Send DA once → Stage 3a passes → press "Upload DA2 + Partition Table" once → export the log.
What it verdicts: (a) the per-item pattern of `runDa2ReinitReads()` — if SLA stays 1, the dummy stays `0xC002004A`, and the GET reinit items also get `0xC0010003`/`0xC0010004`, the H1 registration model is confirmed on the current build and H2 falls for this sequence; (b) GET_USB_SPEED in the same set closes H6 with no extra run. Cost: one read-only device session on a healthy unit, zero code changes. This is the only evidence gate that has never been taken since v1.3.9.

**L2 — In the same session or the next fresh session, press "Partition Table via DA1 v2" BEFORE any BOOT_TO.** Closes the remainder of H5 (CATA major `0x00040009`): READ ⇒ the map changes and the dissection continues into that DA1 handler; `0xC0010003` ⇒ H5 falls completely. Read-only, zero new code.

**L3 — Pure file dissection (no device) if there is another Transsion MT6833 DA candidate from the project owner's own firmware files:** run the existing inverse method (search for a public keyring modulus inside the candidate DA2 — the offline scanner in the app's DA & Auth Check + the STATUS.md section 46 method) **before** any candidate is sent to a device. A candidate whose modulus is in the keyring is the only form of candidate that changes the H1 map; another per-DA candidate only repeats §2. A boundary note from section 46: a foreign candidate must also pass DAA on the healthy reference unit — not proven for any other DA, and testing its sending is a separate device decision, not part of this dissection.

**L4 — Log-honesty cosmetics (a note only, not a build proposed here):** add the name `0xC002004A` = RsaOaepFailed to `statusName()` in the next build bundle that is already approved anyway — so the next device log names the gate instead of a raw code. It changes no behavior whatsoever.

What is **deliberately not** proposed: repeating the DA2 sync probe (H3 has fallen), repeating the dummy with content variations (its cryptographic answer is already proven), and any form of patch on DA/SLA — outside this dissection's scope.

---

## 6. Verdict summary

- **Stage 3a: PASSED on device** — 29 Nov 2026 08:58:52, v1.3.5, log `aio-p661n-log-20261129-090004_4_bb8l.txt` lines 363–424 (SYNC, SETUP_ENVIRONMENT, SETUP_HW_INIT_PARAMS, agent "preloader", SET_CHECKSUM_LEVEL, packet length 32768, UFS storage). Confidence HIGH. Wrinkle: that first run needed two Send DA presses (JUMP tail status `0xFFFFFFFF` on the first press).
- **The current Stage 3b dead point: after BOOT_TO of the stock DA2 succeeds** (SYNC_SIGNAL tail), at **the DA2 SLA gate** — SLA_ENABLED_STATUS = 1, the dummy SET_REMOTE_SEC_POLICY is answered **`0xC002004A` (RsaOaepFailed)**, and all protected reads (CATA/UPLOAD/READ_DATA) are answered `0xC0010003` (command not registered). Repeated consistently in logs 113356 (v1.3.7, without an SLA step), 131527 (v1.3.8), 142331 (v1.3.9), 153402 (v1.3.10).
- **Hypothesis #1:** DA2's protected command set is only registered after `sla_verify` passes; that verification is RSA-OAEP cryptography + a Transsion-specific hash layer whose private key exists in no available source — the officially signed DA path the app uses is **stuck at this gate** (confidence HIGH, combined device evidence + DA2 code dissection).
- **The only evidence not yet taken:** one read-only run of the current build (the v1.4.2 reinit reads + the DA1 v2 probe) — steps L1/L2 in §5.
