> Archive note: earlier research, translated in full. Later verdicts may supersede parts of this file; see ../../README.md and ../../docs/results-at-a-glance.md for current status.

# TOTAL AUDIT #2 — v1.0 Release Gate for AIO P661N

Method: self-interrogation, the same as AUDIT-TOTAL-27NOV2026.md. Every answer ONLY from code/document evidence with file:line references. Read-only — no code was changed during the audit.
Audit object: the v1.0 code (versionCode 100 / versionName "1.0", `app/build.gradle:15-16`) in (local research notes).
References: SPEC-LINECODE-IMPLEMENTASI.md, RISET-GELOMBANG-6-FULLRELEASE.md §3, gel6-da-session-readonly.md, test results (local research notes) v100 test results (407/407 PASS).

---

## 1. LINECODE LADDER vs. SPEC

### 1.1 Addresses & 0x989 parameters
- QUESTION: Do the implementation constants match spec §1 (wdt 0x10007000, ptr_usbdl 0xDFE0, ptr_da 0xE4A0, cert 0x100A00, hw 0x989)?
- ANSWER: All match. HW_CODE=0x989, WDT=0x10007000, PTR_USBDL=0xDFE0, PTR_DA=0xE4A0, CERT_ADDR=0x100A00, DA_PAYLOAD_ADDR=0x201000.
- EVIDENCE: `usb/LinecodeLogic.kt:29-34`; spec §1 parameter table.
- STATUS: PROVEN

### 1.2 612-byte payload + hash verification
- QUESTION: Is the payload sent by T2 really the 612-byte `mt6833_payload.bin` with the spec sha256, and is its integrity verified in code before T2 may run?
- ANSWER: Yes to both. The asset on disk: 612 bytes, sha256 `921590545eadd986ebdb152e268afea672e0d0930c43a0b25c5743623569ef03` (re-verified by the auditor with sha256sum directly — matches spec §1 and the code constant). In the app, `payloadVerified` = size == 612 AND sha256 == the spec constant; the T2 button's `enabled` requires `payloadVerified`, and the UI shows locking text if it fails.
- EVIDENCE: `app/src/main/assets/mt6833_payload.bin` (auditor sha256sum); `usb/LinecodeLogic.kt:37-38`; `MainActivity.kt:4286-4298` (payloadBytes + payloadVerified), `MainActivity.kt:4757-4762` (locked text), `MainActivity.kt:4776` (T2 enabled).
- STATUS: PROVEN

### 1.3 Primitive order & trigger
- QUESTION: Is the order of ctrl_sequence, da_read/da_write (spec §2.2/§2.4), and the T2 trigger (spec §3) followed exactly?
- ANSWER: Yes. GET_LINE_CODING 0xA1/0x21 len 7 + byte 0 → 8-byte buffer; SET_LINE_CODING data = 8-byte line-coding + val u32 LE (12 bytes); GET_DESCRIPTOR len 9 with the wValue parameter; the trigger transfer result is swallowed. daReadWrite: priming (register access addr 0 len 1 + read WDT+0x50, failures swallowed) → the val sequence from `ctrlValsForOp` (0xE4A5..0xE4A7, then 0xE49E.. depending on the address branch) → primitive 0xDA at the effective address (address −0x40 for addresses ≥0x40). T2: read the ptr at 0xDFE0 → ptr_send = value +8 → write the payload to CERT_ADDR → write ptr_send with checkStatus=false → objective evidence by writing-reading a pattern at CERT_ADDR+0x300 (outside the 0x264-byte payload tail).
- EVIDENCE: `usb/BromClient.kt:386-420` (fetchLineCoding, ctrlSequence), `usb/BromClient.kt:461-482` (daReadWrite), `usb/LinecodeLogic.kt:50-64` (ctrlValsForOp, effectiveAddress), `usb/BromClient.kt:515-551` (linecodeT2).
- STATUS: PROVEN (conformance to spec; device behavior remains NOT YET — see §6)

### 1.4 T1 stopping point — can T1 reach daWrite?
- QUESTION: Is it physically impossible for the Stage 1 UI path to reach daWrite?
- ANSWER: Impossible from the T1 path. `linecodeT1()` only calls `daRead` twice; `daReadWrite` with data=null is always mode 0 (read). Grep across all code: `daWrite(` is defined only once and called at 3 points, all inside `linecodeT2()`. There is no other daWrite caller in MainActivity or any other file.
- EVIDENCE: `usb/BromClient.kt:499-513` (linecodeT1), `usb/BromClient.kt:478-487` (mode from data==null), grep `daWrite(` → definition `BromClient.kt:484` + calls `BromClient.kt:526, 536, 541` (all in linecodeT2).
- STATUS: PROVEN

### 1.5 T2 gate — UI/state shortcut?
- QUESTION: Is there a way to open T2 without T1 passing in the same session — through screen rotation, process death, or saved state?
- ANSWER: None found. The T2 button requires `LinecodeLogic.canRunT2(ladder)` = `t1Passed && !t2Passed`, plus client + handshakeOk + payloadVerified + an explicit warning dialog. `ladder` is plain `remember` (not rememberSaveable, no persistence to disk/SharedPreferences for the ladder). Rotation: the manifest declares `configChanges="orientation|screenSize|keyboardHidden"` so the Activity is not recreated — UI state, client, and ladder live/die together, there is no state where the ladder survives but the session is lost. Process death: ALL state (client, handshakeOk, hwCodeRead, ladder) falls together — T2 is locked again from zero. BROM `disconnect()` explicitly resets ladder + hwCodeRead. hwCodeRead is only set from the running session's Read-Only Test result.
- EVIDENCE: `usb/LinecodeLogic.kt:96-97` (canRunT2), `MainActivity.kt:4264` (ladder by remember), `app/src/main/AndroidManifest.xml:29` (configChanges), `MainActivity.kt:4306-4321` (disconnect resets), `MainActivity.kt:4652` (hwCodeRead set from the read), `MainActivity.kt:4776` (T2 enabled), `MainActivity.kt:5370-5420` (T2 warning dialog).
- STATUS: PROVEN

### 1.6 wValue fallback 0x02FF → 0x0200
- QUESTION: Can the HOLE-1 fallback hide a genuine failure?
- ANSWER: Partially. The fallback is only triggered by an INCONCLUSIVE verdict; a DEAD verdict (two 0 reads) does NOT trigger the fallback, so the most important failure (the bug is dead) cannot be covered up. But if the primary set is inconsistent (nonzero inconsistent reads / partial failures), all of T1 is repeated with 0x0200 and the final verdict comes only from the second set — the primary set's ambiguity is only visible in the BromClient log, not shown side by side on the UI verdict card. This matches the HOLE-1 status in the spec (a consciously accepted experimental variable), not a spec violation.
- EVIDENCE: `MainActivity.kt:4711-4724` (one-time fallback on INCONCLUSIVE), `usb/LinecodeLogic.kt:57-62` (verdictT1: 0,0 = DEAD), SPEC §9 HOLE-1.
- STATUS: PARTIAL (per spec; display-honesty note)

---

## 2. DA SESSION ALLOWLIST

### 2.1 Is sendCmd the only DA-session command send path?
- QUESTION: Prove from the code that there is no other path sending DA-session opcodes, and that its validation cannot be bypassed.
- ANSWER: The safety invariant is intact, but the literal claim is stronger than the code structure. The actual transport is `sendData` (private); `sendCmd` validates the enum through `validateCommand` before using sendData. However, `syncSession()` sends SETUP_ENVIRONMENT and SETUP_HW_INIT_PARAMS by calling `sendData(listOf(le32(code), …))` DIRECTLY, bypassing sendCmd/validateCommand. Both codes remain compile-time enum constants (`DaSessionLogic.Cmd`), `sendData`/`writePacket`/`writeRaw` are all private, and no UI input can become an opcode — so a command outside the allowlist remains impossible to send, only the second validation net does not cover those two setup commands. The classic Send DA path does NOT share session code: it uses BromClient (BROM protocol 0xD7/0xD5), a separate class from DaSessionClient. The only controlTransfer in DaSessionClient outside the packet protocol is the CDC SET_CONTROL_LINE_STATE on open (0x21/0x22) — not a DA command.
- EVIDENCE: `usb/DaSessionClient.kt:191-198` (sendCmd + validation), `usb/DaSessionClient.kt:269-276` (syncSession via direct sendData), `usb/DaSessionClient.kt:88-120` (writeRaw/readExact private), `usb/DaSessionClient.kt:77` (CDC controlTransfer), `usb/DaSessionLogic.kt:42-61` (Cmd enum), `usb/DaSessionLogic.kt:64-82` (BLACKLISTED_CODES + validateCommand), `usb/BromClient.kt:302-375` (separate classic path).
- STATUS: PARTIAL (invariant PROVEN; the "only" claim needs softening to "one transport, all opcodes are enum constants")

### 2.2 Can the enum be extended from the UI?
- QUESTION: Is there a way for the UI/user to inject an opcode (e.g. through an extensible enum, a raw number from input, or a file)?
- ANSWER: None. All sendCmd callers in the code use written `DaSessionLogic.Cmd.*` constants; there is no `cmdFromCode`/opcode parsing from user input in the UI path (cmdFromCode is only used by the harness/audit). DA write commands (DOWNLOAD 0x010001, WRITE_DATA 0x010004, FORMAT, WRITE_EFUSE) are not in the enum at all.
- EVIDENCE: grep `sendCmd(` → all internal DaSessionClient calls with enum constants (`DaSessionClient.kt:201-202, 217-218, 332, 380, 419`); `usb/DaSessionLogic.kt:42-61`.
- STATUS: PROVEN

---

## 3. DA2 PATCH & HASH BINDING

### 3.1 Patch region boundaries
- QUESTION: Does the patch function patch all occurrences of the anti-rollback constant in DA2 only, without touching DA1, and is the "DA2" in the code the correct region from the container parser (not a guessed offset)?
- ANSWER: Yes. Regions are chosen from the `parseContainer` result by load address: DA1 = the region with addr 0x200000, DA2 = the region with addr 0x40000000 on an entry that also has a DA1 — not a fixed offset (the spec offsets 0x39DC/0x553F4 come from the same parser). `patchAntiRollbackAll` runs only over the DA2 bytes; DA1 is only written in the hash slot (spec §4.3 binding) for the length of the digest. The v100 harness verifies against the real MT6833_2.bin file: the constant appears 2× in DA2 (all patched) and 1× in DA1 (not touched by the anti-rollback patch), the original verifyBinding = true, the patched pair is re-bound and verified.
- EVIDENCE: `usb/DaPatchLogic.kt:44-62` (extractDa2 via parser), `usb/DaInspectorLogic.kt:352-368` (extractDa1 via parser), `usb/DaPatchLogic.kt:100-110` (patchAntiRollbackAll), `usb/DaPatchLogic.kt:196-232` (preparePatchedPair), (local research notes) v100 test results (real-file verification).
- STATUS: PROVEN

### 3.2 DA file identity binding — what happens if the project owner chooses a different DA file?
- QUESTION: Does the ladder bind the DA file to the verified MT6833_2.bin hash (fd05df0a…), or does it silently accept another file?
- ANSWER: **Not bound — this is the most material hole in v1.0.** The `EXPECTED_CONTAINER_SHA256` constant is defined in DaPatchLogic but grep across all code shows ZERO users besides its definition. `daPair = preparePatchedPair(daBytes)` accepts ANY AllInOne container whose structure matches (has 0x200000 + 0x40000000 regions) — including MT6833_1.bin (Transsion 2023) and potentially another vendor's MT6833 container — without any warning; as long as pair != null, the ladder's Send DA sends the patched DA1 from that file and T3b uploads its DA2. Spec §6 sets the Stage 3 entry requirement: "DA = MT6833_2.bin with verified hash fd05df0a…" — that requirement is not implemented. The only mention of the hash is in the error text if pair == null, which precisely does not trigger for a structurally matching wrong file.
- EVIDENCE: `usb/DaPatchLogic.kt:33-34` (constant), grep `EXPECTED_CONTAINER_SHA256` → only `DaPatchLogic.kt:33`; `MainActivity.kt:4302` (daPair without a hash check), `MainActivity.kt:4949-4955` (T3b error text mentions the hash), SPEC §6 Stage 3 line.
- STATUS: FAILED (spec requirement not enforced)

---

## 4. NVRAM/NVDATA BACKUP

### 4.1 T3b gate
- QUESTION: Can Backup really only run after T3b passes, traced from its state?
- ANSWER: Within one uninterrupted DA session: yes — the button requires `daSession != null && LinecodeLogic.canBackup(ladder)` = t3bPassed, and t3bPassed is only set after the PGPT is CRC-parsed. BUT there is a session-boundary leak: `disconnectDaSession()` does NOT reset the ladder (unlike the BROM disconnect() which does). After T3b passes, the project owner can disconnect the DA session, connect a NEW DA session (even to another device/DA currently in DA mode), and the Backup button is immediately open because t3bPassed is still alive in the screen state. The design intent "only if the T3b session is alive" is not enforced on a DA session change.
- EVIDENCE: `MainActivity.kt:5034` (Backup enabled), `usb/LinecodeLogic.kt:108-109` (canBackup), `MainActivity.kt:4324-4334` (disconnectDaSession without a ladder reset), compare `MainActivity.kt:4319` (BROM disconnect resets).
- STATUS: PARTIAL (gate consistency hole — see hole list #2)

### 4.2 Size/partition: from PGPT or a fixed number?
- QUESTION: Is the backup size read from the read PGPT or is there a fixed number?
- ANSWER: Not a fixed number — and not from the PGPT either. `uploadPartition(name)` asks the DA for the size (the u64 answer after the status), sanity-limits it to ≤512 MB, then reads that much. The partition names ("nvram"/"nvdata") are UI constants. Its small weakness: the name is not cross-checked against the `pgptEntries` already read in T3b — the app trusts the DA's answer for that name (a legitimate DA answers PARTITION_NOT_FOUND for a nonexistent name, so the risk is low).
- EVIDENCE: `usb/DaSessionClient.kt:377-411` (uploadPartition), `MainActivity.kt:5018-5050` (backup button per name).
- STATUS: PROVEN (with a low note)

### 4.3 Hidden restore path?
- QUESTION: Is there a path to write/restore nvram/nvdata anywhere in the code?
- ANSWER: None. There is no DA write command in the allowlist enum (DOWNLOAD/WRITE_DATA do not exist), no nvram/nvdata restore function, and the UI text states "Backup only: NO restore, NO IMEI writing." Backup flows one way: DA → memory → a SAF file of the project owner's choosing + a History record containing the SHA-256.
- EVIDENCE: `usb/DaSessionLogic.kt:42-61` (enum without write commands), `MainActivity.kt:4441-4462` (backupSaver writes the file), `MainActivity.kt:5013-5016` (UI text).
- STATUS: PROVEN

---

## 5. v1.0 UI CLAIMS

### 5.1 Red state text vs. wave 6 §3
- QUESTION: Does the Brick Diagnosis text for red state match the three-part wave 6 §3 formulation?
- ANSWER: It matches, almost word for word. The LOCK class (named cure: AMT + re-unlock with Android Utility, medium confidence; fastboot full flash stated impossible because fastboot refuses writes while locked), the VBMETA-unlocked class (stock full flash = "strong theory, NOT proven", zero named P661N cases), the UNRESOLVED class (a named unresolved community case is mentioned), and Lock BL written as PREVENTION in the appNote. sourceClass honestly names its basis (4 self-reported XDA cases, zero recovered via fastboot full flash).
- EVIDENCE: `usb/BrickDiagnosisLogic.kt:65-73`; RISET-GELOMBANG-6-FULLRELEASE.md §3.
- STATUS: PROVEN

### 5.2 Firmware version info card
- QUESTION: Do the chain, sizes, and dates on the Version Info card match the sources (wave 4 + the tracker channel correction)?
- ANSWER: They match. The chain V80→V87 (423.8 MB) →V124 (1,479 MB) →V437 (326.8 MB) →V612 (582.6 MB) →V631 (88.5 MB) →V641 (99.6 MB) →V660 (99.9 MB, Aug 2025) — the same as the wave 4 numbers plus the final step from @TranssionUpdatesTracker; the NOTE states the chain ends at V660, there is no from-V660/V7xx/full OTA, checked 27 Nov 2026; the V660 fingerprint matches the wave 4 prober config; KERNEL_NOTE (V124 = 4.19, V612+ = 5.10) matches the group finding.
- EVIDENCE: `usb/FirmwareInfoLogic.kt:22-43`; RISET-GELOMBANG-4.md (chain + fingerprint); `MainActivity.kt:5255-5280` (UI card mentions "checked 27 Nov 2026").
- STATUS: PROVEN

### 5.3 T3b active slot label
- QUESTION: Is the "not yet verified" label for the active slot from misc still there?
- ANSWER: Still there, in two places: the parser doc ("the mtkclient definition; label 'not yet verified on P661N'") and the T3b result text in the UI which states "the mtkclient definition @0x800, not yet verified on P661N" if it cannot be read; if it can be read, it shows as "Active slot (from misc): _a/_b" with no further claim.
- EVIDENCE: `usb/DaSessionLogic.kt:324-340` (parseActiveSlot), `MainActivity.kt:4973-4979` (T3b result text), `MainActivity.kt:5005-5007` (slot display).
- STATUS: PROVEN

### 5.4 Ladder claims in general
- QUESTION: Is there ladder/backup text that exceeds the evidence (promising it will work)?
- ANSWER: No excessive promise found. The BROM screen header: "Never run on a real P661N." T1/T2/T3a/T3b are all labeled [Research]/[Not yet tested on a phone]; T3a explicitly states "PGPT is NOT promised in 3a"; the T2 dialog states "NEVER tested on any phone". One positioning note: the "Send Download Agent" section sits inside the ladder flow and its text mentions "The rung after Linecode Stage 2", but its button itself is NOT gated by t2Passed — what is gated is only the patched-payload branch and the opening of T3a (see 5.5).
- EVIDENCE: `MainActivity.kt:4566-4572, 4690-4696, 4752-4756, 4858-4865, 5333-5363`.
- STATUS: PROVEN (with the 5.5 note)

### 5.5 Classic Send DA inside the ladder
- QUESTION: Can classic Send DA run without T2, and does that violate the ladder design?
- ANSWER: It can — the Send DA button is active with only the client + handshakeOk + file-selected requirements, the same as v0.26/v0.27. What is gated by t2Passed: (a) sending the PATCHED DA1 (without T2 it is always the classic extracted DA1 — so a modified DA is never sent to a BROM that has not been defused), and (b) opening the T3a gate (daJumped is only set if jumpedOk && t2Passed). The confirmation dialog honestly states its active branch. This is a deliberate continuation of the old design, not a shortcut to a new capability — but its visual position in the middle of the ladder can be read by the project owner as locked-when-it-is-not.
- EVIDENCE: `MainActivity.kt:4843-4852` (Send DA enabled), `MainActivity.kt:5299-5310` (dialog ladderNote), `MainActivity.kt:5333-5337` (send branch), `MainActivity.kt:5360-5363` (daJumped gated by t2Passed).
- STATUS: PARTIAL (safe in capability; UI position honesty note)

---

## 6. AUDIT #1 REGRESSION (at a glance, re-checked points)

### 6.1 Preloader from all paths
- ANSWER: Still impossible at the checked points: the manual flash list without preloader; Scatter permanently locks preloader (PRELOADER_LOCKED, no switch); Group Method does not flash preloader; the new Linecode/DA path has no flash write command at all (allowlist §2). The new v1.0 path adds no fastboot write surface whatsoever.
- EVIDENCE: `MainActivity.kt:1074-1077` (FLASH_PARTITIONS), `usb/ScatterLogic.kt:384-388`, `usb/GroupMethodLogic.kt:28`, `usb/DaSessionLogic.kt:42-61`.
- STATUS: PROVEN

### 6.2 Classic Send DA checks the final status
- ANSWER: Still does. sendDa extracts DA1 + the region sig_len and sendDaImage only returns true if the BROM final status is read and 0x0000; an unread final reply = honest failure. (An old note still standing: jumpDa reads the reply as a u16 status==0, whereas spec §5 says the dword reply must equal the address — a v0.26 inheritance, not yet device-verified either way; the first device test decides it.)
- EVIDENCE: `usb/BromClient.kt:276-375` (sendDa/sendDaImage), `usb/BromClient.kt:302-308` (jumpDa), SPEC §5.
- STATUS: PROVEN (with the jumpDa note)

### 6.3 Lock BL gate + ODM & product verification
- ANSWER: Intact. gfDoneOk/gfOdmComplete live as in v0.27 (set from the Group Method result, reset on folder change), the ODM_UNVERIFIED blocker shows, the manual-statement path remains. verifyTargetOrAbort is still called at 8 write points (Up FW, Group Method + resume, Scatter + resume, manual, UBL, Lock BL).
- EVIDENCE: `MainActivity.kt:1377-1382, 2259-2263, 3404-3475`; `usb/GroupMethodLogic.kt:263-271`; grep `verifyTargetOrAbort` → definition `MainActivity.kt:1521` + 8 callers.
- STATUS: PROVEN

### 6.4 Session persistence — are the ladder steps covered?
- ANSWER: NOT covered by FlashSession. FlashSession start/step/end are only called by the fastboot wizards (Up FW, Group Method, Scatter + the related super/erase steps). Ladder steps (T1, T2, ladder Send DA, T3a, T3b, Backup) are only recorded to History (permanent, per completed stage). Consequently the Home "Interrupted flash session" card (which reads flash-session.jsonl) will not show a ladder session interrupted midway — e.g. the host dying after T2 before Send DA.
- EVIDENCE: grep `FlashSession.` → `MainActivity.kt:1968, 2027-2257, 2307-2639` (all fastboot wizards) + Home reader `MainActivity.kt:306, 4098, 4128`; History.record for the ladder at `MainActivity.kt:4731, 4907, 4982, 5399-5405, 4453`.
- STATUS: PARTIAL (coverage gap, not a behavior regression)

---

## 7. RETIREMENT OF THE OLD "Full Firmware Flash" PATH

- QUESTION: Is the old runner truly gone (0 references), are there orphan state/dialogs, and is old History still readable?
- ANSWER: The runner is gone. Grep `showFullFirmware` and `ffConfirm` = 0 in the code; the remaining mentions of "Full Firmware Flash" are only retirement-marker comments and one comment reference in GroupMethodLogic. No orphan dialog/state from that path was found (the shared folder state it once used now belongs to the v0.30 Full Flash consolidation). Old History remains readable: the History format is label-agnostic (epoch|action|detail|ok), the parser accepts any action including "Full Firmware Flash".
- EVIDENCE: grep `showFullFirmware|ffConfirm` → 0; `MainActivity.kt:1151, 1342-1352` (retirement comments); `usb/History.kt:42-53` (read).
- STATUS: PROVEN

---

## HOLE LIST (ordered by severity)

1. **HIGH — The ladder DA file identity is not bound to the verified hash.** `EXPECTED_CONTAINER_SHA256` is dead (0 users). The ladder accepts any structurally matching AllInOne container as the patched pair (MT6833_1.bin, potentially another vendor's MT6833 container) without warning — violating the spec §6 Stage 3 entry requirement. Small fix: compare the chosen file's sha256 to that constant before `daPair` is used by the ladder; other files may still be used for classic Send DA with a clear label. (§3.2)
2. **MEDIUM — The Backup gate leaks at the DA session boundary.** `disconnectDaSession()` does not reset the ladder → Backup opens in a new DA session without T3b in that session. Fix: reset the ladder (or at minimum t3bPassed) when a DA session is disconnected/changed. (§4.1)
3. **MEDIUM-LOW — The allowlist claim is stronger than the structure.** Two session setup commands are sent via direct sendData, bypassing sendCmd/validateCommand. The invariant is safe (opcodes = enum constants, transport private), but soften the claim in code/documents to "one transport, all opcodes are enum constants", or route both through sendCmd. (§2.1)
4. **MEDIUM-LOW — Ladder steps do not enter FlashSession.** An interrupted ladder session does not appear on the Home "Interrupted flash session" card; only History records completed stages. (§6.4)
5. **LOW — The wValue fallback verdict hides the primary set's ambiguity from the UI card** (it is only in the log). Per spec HOLE-1; DEAD is not covered by the fallback. (§1.6)
6. **LOW — Classic Send DA is not visually gated by the ladder** — safe in capability (patched DA & T3a remain gated by t2Passed), but its position in the middle of the ladder can be misread as locked. (§5.5)
7. **LOW — Backup trusts the partition name to the DA without a PGPT cross-check; jumpDa reads the reply as a u16 status vs. the spec's dword==address** (a v0.26 inheritance, awaiting a device verdict). (§4.2, §6.2)

## VERDICT

**RELEASE WITH NOTES** — there is no hole that gives the app write capability outside the design (T1 is proven physically read-only, the allowlist invariant is intact, the DA2 patch is parser-true and verified against a real file, the T2 gate has no state shortcut), but one material spec requirement is not yet enforced — the ladder DA file hash binding (hole #1) — and the Backup gate leaks at the DA session boundary (hole #2); both are small fixes that should go in before the Linecode ladder is declared ready for device testing, while the whole ladder remains honestly NOT YET TESTED ON A DEVICE in both the UI and this document.
