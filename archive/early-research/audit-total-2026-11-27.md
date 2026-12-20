> Archive note: earlier research, translated in full. Later verdicts may supersede parts of this file; see ../../README.md and ../../docs/results-at-a-glance.md for current status.

# TOTAL AUDIT OF AIO P661N v0.26 — Self-Interrogation Method

Date: 27 Nov 2026. Method: every question is answered ONLY from evidence that can be reopened — code in (local research notes), test results in (local research notes), documents in (local research notes), and reverse engineering in (local research notes). No answers from memory or impressions. This audit is read-only; no code was changed.

STATUS means: **PROVEN** (direct evidence in code/test results/documents) · **PARTIAL** (evidence exists but is incomplete) · **NOT YET** (no evidence; claim open) · **FAILED** (evidence shows the opposite).

---

## A. USER SAFETY

### A1. Which buttons/steps can WRITE to the device?
**ANSWER:** Ten write paths identified in the code:
1. Manual Partition Flash — `fb.flash(...)` (MainActivity.kt:3483)
2. Full Firmware Flash — `fb.flash(...)` (:3579)
3. Up FW — `flashVbmetaDisable` (:1804), `fb.flash` (:1836), super sparse/raw (:1894/:1915), optional erase
4. Group Method Full Flash — `flashSparse`/`fb.flash` (:1993/:2009/:2117) + closing erase
5. Scatter Full Flash — `flashSparse`/`fb.flash` (:2234/:2250/:2307) + optional erase
6. Erase Partition — `fb.erase(...)` (:3519), choices limited to userdata/cache/metadata only
7. Commands — `set_active:a/b`, reboot, reboot-bootloader, reboot-recovery (simpleCommand), Power Off via ADB (`shell:reboot -p`)
8. UBL — `flashing unlock` (:2476); Lock BL — erase userdata+metadata then `flashing lock` (:2506–2522)
9. ADB Sideload — `adb.sideload(...)` (.zip package to recovery)
10. BROM — Send DA (`BromClient.sendDa`, BromClient.kt:288) writes the DA to target RAM; Force Fastboot — burst of the string "FASTBOOT" to the preloader port (PreloaderBurst.kt)

**EVIDENCE:** grep `\.flash(|flashSparse(|flashVbmetaDisable(` and reading BromScreen/Commands in MainActivity.kt.
**STATUS: PROVEN** (complete inventory from the code).

### A2. Does every write path have a meaningful gate?
**ANSWER:** Almost all of them. Manual flash: partition-size check first + "FLASH" confirmation dialog. Erase: confirmation dialog. Sideload: confirmation dialog that mentions recovery signature verification. Up FW: staged wizard + dialog per risky step. Group Method: incomplete package rejected before starting. Scatter: dry-run plan screen + mandatory understand-the-risk checkbox. Lock BL: 4 gates (GroupMethodLogic.kt:236–251 `lockBlockers`) + fresh re-verification + dialog. Send DA: confirmation dialog + button only active after handshake (`client != null && handshakeOk && daBytes != null`, BromScreen). **Exception:** the "Slot A"/"Slot B" buttons in the Commands menu fire `set_active:a/b` in ONE tap with no dialog at all (MainActivity.kt:3305/:3310). set_active does not write firmware and can be reversed, but it changes the device's boot state without confirmation.
**EVIDENCE:** MainActivity.kt:3305, :3310; GroupMethodLogic.kt:236–251; BromScreen (MainActivity.kt:4325–4345).
**STATUS: PARTIAL** — the only state-changing path without confirmation is set_active; there is no firmware-write path without a dialog/plan.

### A3. Is preloader truly impossible to flash from ALL fastboot paths?
**ANSWER:** Yes, per path:
- **Manual Partition Flash:** the target list is a fixed constant of 10 partitions — vendor_boot, boot, vendor, super, dtbo, vbmeta, vbmeta_system, vbmeta_vendor, logo, lk (MainActivity.kt:1007–1010). No preloader, no free-text input.
- **Full Firmware Flash:** `FIRMWARE_FILES` is the same 10 partitions, preloader explicitly excluded with a written reason (MainActivity.kt:1093–1104; comment :1085–1089).
- **Up FW:** step 2 only flashes files from the same map; the log states "preloader is NEVER flashed through this path" (:1822) and an additional file filter drops preloader (:2195).
- **Group Method:** fixed slotted list of 7 partitions (GroupMethodLogic.kt:41–43); preloader falls into the `skipped` category — recorded, not flashed (GroupMethodLogic.kt:70–72).
- **Scatter:** ScatterLogic locks preloader as skipped-locked with a reason, with no switch (ScatterLogic.kt:337–341); this case is covered by the 49/49 offline tests.
- **Commands:** there is no flash command at all in this menu.
Second layer: the MTK fastboot bootloader itself does not accept writes to the preloader partition (comment ScatterLogic.kt:19–22; consistent with group practice). BROM Send DA writes to RAM (the DA load address), not to the preloader partition — that is a different path and is labeled experimental.
**EVIDENCE:** file:line above; (local research notes) scatter test results (49/49 PASS).
**STATUS: PROVEN** (for fastboot paths; BROM is a separate path that is indeed designed to touch that stage).

### A4. Does the app verify the target really is a P661N before writing?
**ANSWER:** **No.** There is not a single read of `getvar:product` (or equivalent) anywhere in the code — grep for "product" only finds USB productId/productName for info display. Device classification (`MtkDevices.classify`) only checks the MediaTek fastboot VID/PID. Consequence: P661N stock images can be sent to another MTK device that happens to be plugged in in fastboot mode, without a single identity warning. The only mitigation is user intent and file names.
**EVIDENCE:** grep `product` in MainActivity.kt (only :3878–3879, USB context); usb/MtkDevices.kt (34 lines, VID/PID classification only).
**STATUS: FAILED** — the target identity gate does not exist.

### A5. Does the size check really block an oversized flash?
**ANSWER:** In the wizard and manual paths: yes, with one gap the code itself admits. Manual flash cancels if the file size > the read partition size; **if getvar partition-size fails to read, the flash CONTINUES without a check** and that is recorded in the log ("continue without size check") — it is not rejected. Wizard steps (Scatter/Group Method/Up FW) use `sizeBlocked(...)` per target (MainActivity.kt:1773) and the super-raw branch checks max-download-size + partition-size before sending (:1998–2015, :2240–2260). `FastbootClient.flash()` itself does not check size — it relies on the caller and on FAIL rejection from the device.
**EVIDENCE:** MainActivity.kt:1773, :1904–1920, :1998–2015, :2240–2260; usb/FastbootClient.kt (`flash` function).
**STATUS: PARTIAL** — the "getvar fails → continue" gap is real and documented in the code.

### A6. Does execution stop at the first failure?
**ANSWER:** Yes in all wizards: the `if (!ok) return false`/break pattern is consistent; SparseFlasher returns false on the first failed chunk (usb/SparseFlasher.kt, `flashSparse` function); Lock BL cancels `flashing lock` if erasing userdata/metadata fails, with an explicit "LOCK CANCELLED" log (MainActivity.kt:2506, :2515).
**EVIDENCE:** file:line above.
**STATUS: PROVEN** (at the code level; device behavior on a partial FAIL is untested — see E).

---

## B. LABEL HONESTY

### B1. What text claims appear in the UI, and do any exceed the evidence?
**ANSWER:** The strongest claim in the UI is the section title **"Scatter Full Flash (equivalent to AUP)"** (MainActivity.kt:2938). The AUP dissection (RINGKASAN-RE-AUP-V165.md) proves AUP executes the scatter as-is through an external fastboot.exe — one slot per the list, preloader can be checked. Our app reads the same scatter but adds two-slot synthesis and a preloader lock: its partition coverage is equivalent, its behavior is NOT identical (safer, but different). The word "equivalent" can be defended as equivalence of coverage, not equivalence of behavior — and that section itself displays a NOT YET TESTED warning (:2944). No words "proven", "guaranteed", "100%", or "will definitely succeed" were found claiming an untested feature; the word "proven" that does appear is a requirement placed on the user ("already proven to boot normally", :3795) in the Lock BL gate.
**EVIDENCE:** grep for the equivalent/proven/guaranteed/100% wording in MainActivity.kt; RINGKASAN-RE-AUP-V165.md.
**STATUS: PARTIAL** — labels are honest overall; "equivalent to AUP" is the only phrase looser than its literal evidence.

### B2. Does the NOT YET TESTED status appear in the right places?
**ANSWER:** Yes — on every new write surface: Up FW (:2731, dialog :3646, super-step log :1854, closing log :1960), Group Method (:2833), Scatter (:2944, plan dialog :3677, understand checkbox :3741), Lock BL (:3160, dialog :3790). The BROM section is labeled "Status: EXPERIMENTAL" (:4134) and BromClient is headed EXPERIMENTAL (BromClient.kt:12).
**EVIDENCE:** grep for the NOT YET TESTED / EXPERIMENTAL labels in MainActivity.kt (14+ points).
**STATUS: PROVEN.**

### B3. Is the Send DA result reported as honestly as reality?
**ANSWER:** Not fully yet. `BromClient.sendDa()` returns `true` as soon as all bytes are sent, **without checking the final status** in the 4 tail bytes of the BROM reply — those bytes are only printed to the log as raw hex (BromClient.kt:288–316). The UI layer partially fixes this: the success wording only appears if the DA answers with the synchronization byte after JUMP_DA (MainActivity.kt, Send DA dialog: outcome "DA JUMPED and answered the synchronization byte … strong evidence the DA is alive"). But the "DA sent" level log/history can still be recorded for a send that BROM actually rejected at the final stage.
**EVIDENCE:** usb/BromClient.kt:288–316; MainActivity.kt:4342–4378.
**STATUS: PARTIAL** — a concrete technical honesty hole (see Hole #1).

### B4. Does the DA/Auth Inspector dare to say "don't know"?
**ANSWER:** Yes. Its pure logic has a `NO_EVIDENCE` verdict type and offline tests against real files prove the path: AllInOne → GENERIC, auth → AUTH_SV5, a DA marked [oplus] → not-P661N, a plain DA → NO_EVIDENCE ("the inspector does not make things up").
**EVIDENCE:** usb/DaInspectorLogic.kt; (local research notes) brom test results (57/57 PASS, Part B).
**STATUS: PROVEN** (offline; the parser has never read a file through the UI on a device — see E).

---

## C. DEAD CODE & CONSISTENCY

### C1. Did removing the manual console leave dead references?
**ANSWER:** No. Searching `ConsoleScreen`, `executeConsoleCommand`, `CONSOLE_HELP`, `USB_PERMISSION_CONSOLE`, `showConsole` across all of `app/src` yields **0 results**. The shared engine (FastbootClient/AdbClient/runFastbootCommand) is intact and still used by other menus.
**EVIDENCE:** grep in MainActivity.kt + usb/*.kt (0 hits).
**STATUS: PROVEN.**

### C2. Are there orphan functions / dead code?
**ANSWER:** A little, not dangerous: `BromClient.read32()` (BromClient.kt:267) has no caller from the UI; the old wrappers `getHwCode()`/`getTargetConfig()` (:186/:211) remain alongside the `*Full` variants actually used by the Read-Only Test (:4218–4221). There is no TODO/FIXME anywhere in the source (grep = 0).
**EVIDENCE:** usage grep in MainActivity.kt; grep `TODO|FIXME` = 0.
**STATUS: PARTIAL** — small dead code exists; no dead button was found (every section checked has a real handler; this check was thorough per-section sampling, not a mechanical enumeration of every button).

### C3. Is there duplicated logic that could produce different results — especially the super path?
**ANSWER:** The sparse sender is ONE: the same `SparseFlasher` class is used by Up FW, Group Method, and Scatter (MainActivity.kt:1892, :1991, :2232). But the "super RAW" branch is written separately in three places (:1904–1920, :1998–2015, :2240–2260). The audit read all three: **all three check max-download-size and partition-size before sending** — so today their behavior is consistent; the risk is a maintenance risk (a fix in one branch could be left behind in the other two), not a difference in current results.
**EVIDENCE:** file:line above; usb/SparseFlasher.kt.
**STATUS: PARTIAL** — verified consistent today; the duplicated structure remains a debt.

### C4. Are there two scatter parsers / two partition-list truths?
**ANSWER:** There is only one scatter parser (usb/ScatterLogic.kt). Fixed partition lists exist in three different features (Manual Flash/Full Firmware, Group Method, Up FW) because all three are genuinely different features with different sources of truth (fixed list vs. the user's scatter) — not accidental duplication. However, see Hole #2: the Group Method fixed list turns out to be less complete than the community-tested procedure.
**STATUS: PROVEN** (structure is deliberate), with the Hole #2 note.

---

## D. BRICK COVERAGE — per class

### D1. Bootloop, still able to enter fastboot (bootloader)
**ANSWER:** Relevant paths: Partition Flash, Full Firmware, Up FW, Group Method, Scatter. Community evidence: the group method tested by members, community procedure notes (TEMUAN-GRUP-TELEGRAM-27NOV2026.md; TELEGRAM-LANJUTAN-27NOV2026.md). App test status: **NEVER on a device** for all v0.20+ wizards.
**STATUS: PARTIAL** (method proven in the community; our implementation is not).

### D2. Bootloop, only fastbootd reachable
**ANSWER:** Relevant paths: flash super from fastbootd via SparseFlasher + the Continue mechanism after reboot-fastboot (Up FW step 3, MainActivity.kt:1872–1898); Force Fastboot to force entry into fastboot from a preloader cycle. Community evidence: super is indeed flashed in fastbootd in group practice; the burst mechanism from the open-source R0rt1z2 reference ((local research notes) force-fastboot-android; RE v0.23). Test status: **NOT YET** — burst and fastbootd super both have zero device evidence.
**STATUS: PARTIAL.**

### D3. Red State
**ANSWER:** There is no "fix red state" button — and that is correct by mechanism: red state is a consequence of lock/verification over non-stock contents (the group's slot-B case; the Republic of Root sweep: red state consistently = a consequence of BL lock). The cure in the app = full stock flash then, if needed, gated Lock BL. Community evidence is strong (TELEGRAM-LANJUTAN-27NOV2026.md; REPUBLIC-OF-ROOT-SAPUAN-27NOV2026.md). Test status: **NOT YET**.
**STATUS: PARTIAL.**

### D4. Orange State
**ANSWER:** Not a brick — the normal state after UBL. The app treats it correctly: the sign of Lock BL success according to the group is the *absence* of Orange/Red State after lock (MainActivity.kt:2521, :3251). No feature is needed.
**STATUS: PROVEN** (conceptual handling is correct).

### D5. Hard brick — only BROM answers (no fastboot)
**ANSWER:** The app's only surfaces: BROM Read-Only Test (v0.26, reads the SBC/SLA/DAA configuration then stops) and EXPERIMENTAL Send DA. Research evidence closes almost every door: a public DA passing P661N auth is **DEAD** (high confidence, RISET-JALUR-SULIT-27NOV2026.md); the Penumbra keyring contains only Motorola keys — no Transsion (RE-PENUMBRA-RINGKAS.md); mtkclient stops at SLA 0x1D0D without a Transsion key ((local research notes) RE-MTKCLIENT.md); Republic of Root states explicitly that the Itel P55 5G cannot (Penumbra) and that the P55 needs auth. **The app currently has NO proven hard-brick rescue path** — and it says so (EXPERIMENTAL label), it does not hide it.
**STATUS: FAILED for coverage** (the path does not exist yet), **PROVEN for label honesty**.

### D6. Brick after a failed lock (a failed-lock case: fastboot loop, cannot unlock again)
**ANSWER:** If fastboot still answers, the app's UBL button is the way out. In that failed-lock case fastboot could no longer be used to unlock — its community recovery was paid AMT. The app has no answer for that variant (same as D5).
**STATUS: PARTIAL.**

---

## E. EVIDENCE GAPS — not yet tested on a device, ordered by most decisive

All existing offline tests: **186/186 PASS** (upfw 25, lockbl 36, forcefastboot 19, scatter 49, brom 57 — (local research notes) test results). All of those tests are pure logic on the JVM. What is not yet tested on a device, from most decisive for the project verdict:

1. **BROM Read-Only Test on a real P661N** — reading the SBC/SLA/DAA bits of the healthy reference unit. Determines the entire hard-brick direction. Minimal test: port detection + handshake + read config (purely reading). Test risk: low — but its own prerequisite has never been achieved: entering BROM on the P661N failed 2× in the v0.18 attempts (the button combination does not hold the device in BROM).
2. **Sparse super flash on a device** — the backbone of Up FW + Group Method + Scatter at once. Minimal test: one super flash to a unit with a rescue path (stock firmware + PC/AMT) ready. Risk: medium–high; failure midway = corrupt super = bootloop (can be retried from fastbootd).
3. **Send DA** — in its current code form this test is *meaningless*: `sendDa` sends the raw file, whereas the community DA (MT6833_2.bin) is an AllInOne container whose DA1 region must be extracted first (its parser exists in DaInspectorLogic, not used by sendDa), and there is no SEND_AUTH handling at all (sig len = 0, BromClient.kt:296). Fix the code first (v0.27 #1), then test. Test risk after the fix: low–medium (BROM rejection is the expected safe outcome).
4. **Force Fastboot burst on a real bootlooping unit** — minimal test: a bootlooping unit + Force Fastboot Mode. Risk: low (only a string to the preloader port).
5. **One full wizard end-to-end** (Group Method or Scatter) on a unit — medium risk; prerequisite #2.
6. **Lock BL end-to-end** — HIGHEST risk (red state whose recovery can cost money). Do not test before #2 and #5 are proven and the stock package's hashes are verified.
7. **The app as host on another device** (OPPO A37f, Android 5.1.1/API 22) — zero evidence; the API-range claim is completely untested (see F4).

Precision note: older features (fastboot detection/monitoring, Standby Mode) did run on the healthy reference unit in the v0.18–v0.19 era (the 24 Nov BROM attempts used the app). What has zero evidence is **all v0.20–v0.26 write capability**.

---

## F. TECHNICAL DEBT & RISK

### F1. R8 release build (v0.24+) — what risk?
**ANSWER:** `proguard-rules.pro` contains only a comment ("the libraries' default rules are enough") — there are no special keep rules. The app code uses no reflection/serialization (v0.24 report check), vital lint passes, and R8 builds succeeded repeatedly v0.24–v0.26. But **not a single R8 build has ever run on a device** — the risk of different runtime behavior (stripped classes, etc.) can only fall through a device test. Second debt: the release is signed with the **debug key** (app/build.gradle.kts, `signingConfig = signingConfigs.getByName("debug")`) — deliberate so it can be install-overwritten, but it is not a private release key; not fit for wide public distribution.
**EVIDENCE:** app/build.gradle.kts; app/proguard-rules.pro (1 comment line).
**STATUS: PARTIAL.**

### F2. Dependencies & offline build
**ANSWER:** All dependencies (Compose BOM 2024.09.00, core-ktx 1.13.1, activity-compose 1.9.2, coroutines 1.8.1) are registered in app/build.gradle.kts and `--offline` builds succeeded repeatedly (v0.20–v0.26). The debt: there is no dependency-update path without manual downloads into the local repo.
**STATUS: PROVEN** (for building), debt recorded.

### F3. APK size
**ANSWER:** v0.26 release = **11,363,422 bytes** (vs. ±19.3 MB in the v0.20–v0.23 debug era), verified hash `18a07bad…95be4`.
**EVIDENCE:** `ls -la` + sha256sum over (local research notes) AIO-P661N-v0.26.apk.
**STATUS: PROVEN.**

### F4. API 21–37 compatibility claim
**ANSWER:** Configuration: minSdk 21, targetSdk 34, compileSdk 34 (app/build.gradle.kts). So "API 21" is correct as a declared floor, but targetSdk 34 means behavior is targeted at Android 14 — the "up to API 37" claim is supported by neither configuration nor any test; and there is no test on an API 21/22 device at all.
**STATUS: PARTIAL** — declaration correct, full-range claim NOT YET proven.

### F5. What happens if USB disconnects in the middle of a super flash?
**ANSWER:** Within the same process: state is consistent — SparseFlasher stops, the log honestly states "previous chunks are already written; repeat the super step from the beginning", and the wizard saves the remaining steps for the Continue button (MainActivity.kt:2263–2327 for Scatter; same pattern in the other wizards). **Across processes: nothing.** All wizard state is plain `remember` — `rememberSaveable` appears **0 times** in MainActivity.kt. If the app dies (OOM, host reboot) in the middle of a full flash, there is no resume and no record of which steps were already written; the device is left half-flashed and recovery is rerunning the wizard from the beginning. History only records completed actions.
**EVIDENCE:** usb/SparseFlasher.kt; grep `rememberSaveable` = 0; usb/History.kt.
**STATUS: PARTIAL** — consistent in-process, fragile across processes (Hole #5).

### F6. Privacy & permissions
**ANSWER:** The manifest does **not** contain the INTERNET permission — the app structurally cannot do telemetry (a direct contrast with VendoraTools, proven to send data to a Telegram Bot, RINGKASAN-RE-VENDORATOOLS.md). But the manifest requests the broad `MANAGE_EXTERNAL_STORAGE` (AndroidManifest.xml:13), even though file access runs through SAF (folder/file picker) — an excessive permission that deserves to be revoked or justified in writing.
**EVIDENCE:** app/src/main/AndroidManifest.xml:10–13.
**STATUS: PROVEN** (no INTERNET), **PARTIAL** (excessive storage permission).

---

## G. KNOWLEDGE — research questions still open

**Answerable from disk/already-reachable sources:**
- (Nothing large — the disk questions have been dug dry: 13 DA files catalogued by hash, the official OTA chain V80→V641 mapped, all tool reverse engineering finished.)

**Needs external sources not yet reached:**
- The hash of the group's `MT6833_2.bin` file vs. the GitHub mirror (`fd05df0a…`) — identical size 753 KiB, the group's hash has never been obtained. (DA-DIABLOSAT-JALUR-LAIN.md)
- The contents of the MEGA V680 [Factory/Signed] package — MEGA refuses access from every browser path tried; the contents list is unverified.
- The contents of the P661N ENG ROM on HalabTech (2 GB, paid) — a candidate source of an official DA/auth; verified by no one yet.
- The authoritative contents list of archive.diablosat.cc — the 403 was not circumvented; the completeness of the GitHub mirror is unverified.
- Running the OTA prober with the healthy reference unit's fingerprint (the chain after V660) — awaiting the project owner's decision because it impersonates their device to Google's server.

**Needs a device (cannot be answered by research):**
- The production P661N BROM SLA/DAA/SBC bits (gate E#1).
- Whether the Linecode/Kamakiri2 exploit is still alive in the P661N BROM revision — the mtkclient/Penumbra code does not exclude MT6833 (RE-MTKCLIENT.md; RE-PENUMBRA-RINGKAS.md); this is a device question, and its path is a memory-write exploit (not read-only) — the project owner's decision.
- The P661N test point location — not published anywhere reachable (RISET-JALUR-SULIT-27NOV2026.md); it can only be answered from a board photo of a donor unit.

---

## 1. THE FIVE MOST DANGEROUS HOLES

1. **Send DA is design-defective for the actual test.** `sendDa` sends the raw file without extracting the DA1 region from the AllInOne container (even though its parser already exists in DaInspectorLogic), without SEND_AUTH (signature length pinned to 0), and returns `true` without checking the BROM final status (BromClient.kt:288–316). A DA test today will almost certainly fail *and* its failure could be recorded misleadingly.
2. **The Lock BL premise leaks at odm/odm_dlkm.** The community-tested lock procedure flashes odm + odm_dlkm to both slots before lock (TELEGRAM-LANJUTAN-27NOV2026.md:12–13), but the word "odm" appears **0 times** in the entire app code: the Group Method — which serves as the "full flash finished" evidence for the Lock BL gate — does not flash either of them, and neither does Full Firmware. The gate can pass while odm is still non-stock → red state, exactly the accident this wizard was built to prevent.
3. **No target identity verification.** `getvar:product` is never read (A4). The only thing standing between the user and sending P661N images to the wrong MTK device is the user's own attention.
4. **A shared, untested backbone.** One mechanism (SparseFlasher) supports the super step in three wizards; all v0.20–v0.26 write capability has zero device evidence. One failure of the super mechanism brings down three features at once — and it is the step least able to be tested partially.
5. **Flash state lives only in process memory.** `rememberSaveable` = 0; the host process dying in the middle of a full flash = no resume, no record of written steps, the device left half-done with no map (F5).

## 2. CONCRETE v0.27 FIXES (in priority order)

1. **Fix Send DA before any test:** extract the DA1 region from the container using the DaInspectorLogic parser; check the final status from the tail bytes and never report "sent" without an OK status; show the target-config result (SLA/DAA) in the Send DA dialog and warn explicitly if SLA/DAA are active.
2. **Close the odm gap:** add odm + odm_dlkm to `GROUP_SLOTTED_PARTITIONS` and `GROUP_IMAGE_NAMES` per the community procedure notes; make the Lock BL gate reject (or warn loudly, by name) if the full-flash package does not contain both.
3. **Verify target identity:** read `getvar:product` on Connect, show it on the status card, and block write wizards with a hard warning if the product read is not P661N (with a recorded, risk-aware proceed path in History).
4. **Flash session persistence:** write the plan + completed-step index to a file in filesDir at every executed step; when the app opens with an interrupted session, offer "Continue" / "Start over" along with the list of what was already written.
5. **Unify the three wizards' super-raw branches** into one shared function (sparse → SparseFlasher; raw → check maxDl + partition-size → send), and route the "super" choice in Manual Partition Flash to SparseFlasher so a large sparse image does not fail without explanation.
6. **Light confirmation for set_active:a/b** in the Commands menu (one combined dialog), so no boot-state changer runs in one tap.
7. **Release hygiene:** revoke `MANAGE_EXTERNAL_STORAGE` if SAF proves sufficient (test the picker), clean up the dead `read32`/old-wrapper code, and schedule one device smoke test for the R8 build (install + open all tabs + detection) before v0.27 is declared finished.

## 3. VERDICT

**This app is honest and neatly gated on code evidence — every claim is labeled and almost every write path is fenced — but all of its write capability still has zero evidence on a real device, so its status is a tool ready to be tested in stages, not a tool already proven to rescue.**
