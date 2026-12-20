> **Archive note:** This is a historical research document, translated in full. Some verdicts in it were later superseded by newer findings. See the [repository README](../../README.md) for the current status.

# BUG-HUNT REPORT 1 — P661N Boot-Chain Verification Holes (MT6833)

Date: 6 Dec 2026. Nature: read-only research, static file analysis. There was NO flashing, NO writing to any device.
Research question: is there a bug/hole in the itel P55 5G (P661N) preloader that could in theory let a patched (unsigned) LK be booted — a new path, because Fenrir (bl2_ext patch) and Kaeru (ARMv7 LK patch) have already been proven dead on this device.

**Summary verdict: there is NO living hole candidate from the evidence in the files.** Nine surfaces were examined; eight are DEAD with evidence, one (certificate/header parsing in the secure library) has the status WEAK-UNPROVEN — not a hole that was found, but the only surface that cannot yet be closed using strings + runtime logs alone, and can only be judged from disassembly of the `seclib_img_auth_load_sig` function, whose mapping is not yet finished (see §5 and §7).

---

## 1. File inventory (all verified in this session)

| File | Size | SHA-256 | Contents |
|---|---|---|---|
| `preloader_b_143_8ysh.img` (local research notes) | 4,194,304 B (full partition) | `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9` | Slot B preloader from the firmware package |
| `dump_preloader_ufs_24_5khv.bin` (local research notes) | 4,194,304 B | `0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73` | Preloader dump from the device UFS |
| `lk_b_135_88ez.img` (local research notes) | 2,097,152 B (full partition) | `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a` | Slot B LK |
| `dump_lk_23_4hr6.bin` (local research notes) | 2,097,152 B | `a487d88c…` (byte-for-byte identical to the lk_b above, clean `cmp`) | LK dump from the device |
| `expdb_14_2wgh.img` (local research notes) | 40 MB | `639087e95135149f5c157295a6df7a87004e2a355cc774cd62ea2cae69f9c281` | Boot log (expdb) from the healthy reference unit |

Structural facts about the preloader (direct evidence):
- Offset 0x0: `UFS_BOOT` header; offset 0x1000: MTK `FILE_INFO` block (`MMM\x01`); ARM (A32) entry code starts at 0x1100.
- Used content only goes up to offset **0x6a993**; the rest is 0xFF/0x00 padding. Body size in FILE_INFO: 0x6989c.
- Entry code 0x1100–0x12fc (Capstone ARM disassembly): loads the literals `0x200000` and `0x201000` (preloader load addresses), finally jumps to `0x22af19`. This preloader is ARM32 code, not AArch64.
- **The two preloader files differ by only 248 bytes**: `cmp` shows exactly one differing range, offset **0x6a89c–0x6a993** — the very tail of the used region = the preloader's own signature/certificate region. All code and strings are identical. So the two are the same preloader; only the signature differs (consistent with a per-flash/per-device signature). There is no "second version" that could be compared to look for vulnerable code.
- Build string at offset **0x5532a: `20250106-150845`** → the preloader was built on **6 January 2025**. Internal name in `MTK_BLOADER_INFO_v52` (offset 0x69dcc): `preloader_p661n_h334.bin`.
- LK: build string at offset 0xaba30: `p661n_h334-243228bb0-20241128143023-20250106152933` → also built 6 Jan 2025 (one V660-era firmware package together with the preloader).
- Source paths inside the preloader show two source trees: the 2025 Transsion tree (`/work/buildsrv-ci/workspace/unified_version_build/gerrit.transsion.com/...`) and an older MediaTek security library snapshot at offset 0x61489: `/worktmp/cas_personal/mtk25267/alps-mp-s0.mp1--2023_02_14_02_00/.../mt6833/src/secure_lib/...` (snapshot dated 14 Feb 2023). This is a yellow flag for the CVE audit (§4h), not evidence of a hole.

## 2. Map of the image verification path in the preloader

The order proven from the combination of preloader strings + the device's own expdb runtime log:

1. The preloader reads the security configuration: strings `sboot.c` (path offset 0x5ae90), `seccfg load fail` (0x5af86), and in the secure library: `SEC CFG doesn't exist` (0x6175e), `SEC CFG read size not enough` (0x61733), `SEC CFG is valid. Lock state is %d` (0x6179b), `invalid sboot config` (0x6168c), `S-CHIP / NS-CHIP` (0x61671/0x6167e).
2. For **every** image, the preloader determines the policy via a name table in sboot: strings `[SEC_POLICY] sboot_state = 0x%x` (0x5b27a), `lock_state = 0x%x` (0x5b29b), `lock_state(default) = 0x%x` (0x5b2bb), `part_name invalid, use default policy` (0x5b2e4), `reached the end, use default policy` (0x5b318).
   - Hex dump of offset 0x5b34a–0x5b3f3 (verified in this session): its contents are a **plain list of name strings** in sequence — `default\0 preloader\0 fdd62730afd983f3…d96\0` (a 64-character hex hash) `logo\0 boot\0 system\0 tee1\0 tee2\0 oemkeystore\0 keystore\0 userdata\0 md1img\0 md1dsp\0 md1arm7\0 md3img\0` — **with no flag bytes interleaved between the names**. That means this list is a name/name-based-policy list; the policy flag values live in code, not in this string list. Any claim about "default flag = lax" cannot be read from this table.
3. The decision per image is printed: `[%s] img_auth_required = %x` (string offset 0x57a2a, from `partition.c`).
4. If auth is required, the secure library verifies the certificate chain: `seclib_img_auth_load_sig` (0x616f2), `cert img_hdr_type = 0x%x` (0x6188e), `cert verify, part = %s, img = %s...` (0x618ad), `pubk not initialized` (0x61839), `pubk auth fail` (0x61955), `Verification Pass` (0x61858) / `Verification Fail(0x%x)` (0x61870), `img auth fail(0x%x)` (0x618ec) / `img auth ok` (0x61906), `sbc_en = %d` (0x6193c) and the literal `sbc_en = 1` (0x61949), `dump (imghdr + image) hash...` (0x61918). Chain failures: `cert chain vfy fail...` (0x57a61), `img ver check fail...` (0x57b30).
5. **Runtime evidence (the healthy reference unit's expdb, re-verified in this session from the file):** for every image the preloader loads — tinysys-sspm, **lk**, atf, tee, gz, tinysys-mcupm, pi_img — the pattern is exactly the same:
   ```
   [PART] img_auth_required = 1
   sbc_en = 1
   [SBC] cert verify, part = lk_b, img = lk...ok
   [PART] part: lk_b img: lk cert vfy(26 ms)
   ```
   (other images 24–34 ms). The device condition when this log was taken: **bootloader UNLOCKED**. So in this build, unlock status does NOT lower LK verification — `img_auth_required` for LK remains 1. This is the decisive fact for several candidates in §4.
6. The `[avb] img_auth_required = 0` line in expdb comes from the AVB stage **inside LK** (after LK runs) — it only governs images below LK (boot/vendor_boot etc.), it does not touch the preloader's verification of LK. Already known previously; recorded so the two are not confused.
7. There is no `bl2_ext` in this chain — grep in expdb and in the preloader strings: zero results. The preloader loads LK directly and verifies it itself. (The basis of the Fenrir dead verdict; not repeated further.)

The limits of this session's mapping (honest): the mapping above is based on strings + runtime logs + file structure. Disassembly-level xrefs to the seclib functions are **not finished**: Ghidra 12.2 headless successfully imported and analyzed the preloader body, but the custom xref script failed to load (ClassNotFound), rizin `aaa` produced no xrefs to the target strings, and a Capstone sweep (absolute pointer patterns, MOVW/MOVT pairs, and ADR/ADD-PC) found no simple string-reference pattern — string references in this binary are probably via Thumb literal pools that a linear sweep does not catch. Because of that, this report **does not invent function offsets**; the offsets quoted are all byte-verified string/structure offsets.

## 3. The CVE window against this build

The preloader was built **2025-01-06** (string 0x5532a). The list of MT6833-class MTK preloader CVEs from the 29 Nov 2026 research notes (2022-20056, 2022-20059, 2022-20073, 2022-20074, 2023-20725, 2024-20056, 2024-20005, 2022-20060) all have MediaTek bulletin fixes published long before January 2025. CVE-2026-20435 (from older notes) is only a device unique-ID leak, not a verification bypass. CVE-2022-20060 (Preloader USB auth class) is also from the 2022 era.

Two-way honesty note: (i) the 2025 build date is a strong prior that the 2022–2024 patches are in — this build is from the 2025 Transsion tree, not an old build with a swapped label; (ii) the security library snapshot dated 2023-02-14 (path offset 0x61489) means the build date alone **does not prove** every seclib function is patched — MediaTek patches are normally applied on top of the s0.mp1 tree by the vendor, so an old snapshot ≠ vulnerable, but also ≠ proven safe. The only way to judge: diff the seclib function disassembly against a patched reference — not yet done (§7).

## 4. List of candidates examined — verdict per candidate

### (a) SEC_POLICY table + "default policy" fallback — **DEAD** (High confidence)
- Evidence: the 0x5b34a–0x5b3f3 dump = a plain name list with no flags (§2.2); runtime proves partition `lk_b` gets `img_auth_required = 1` and real certificate verification runs (26 ms). There is no evidence of a lax default value, and the normal LK path does not go through the invalid-name fallback (the name `lk` is recognized — the log prints `img = lk`).
- To be alive, an attacker would have to be able to make the preloader mismatch the partition name **and** its default would have to be lax; both are without evidence, and the second contradicts the runtime behavior even for images not in the name list (sspm/gz/mcupm/pi_img are also auth=1 — those names do not even appear in the 0x5b34a string list, yet they are still verified; this is empirical proof that "not found in the list" does NOT switch off auth in this build).

### (b) Certificate/header parsing in the secure library — **WEAK / UNPROVEN** (Low confidence both ways)
- Evidence the surface exists: complete seclib strings at 0x616f2–0x61955 (load_sig, hdr_type, pubk, hash dump); LK itself is in multi-header format (magic 0x58881688 at LK offsets 0x0, 0x105ac0, 0x106390, 0x106970, 0x135730, 0x136000) and has the string `image version in cert1 and cert2 do not match!` (LK offset 0xc9fec) — the cert1/cert2 format really is parsed.
- Reassuring evidence: there is an explicit overflow-check string in sboot, `[%s] %s: addr (0x%x) + len (0x%x) overflow!!` (0x5b3f3), and `SEC CFG read size not enough` — the parser is not plain and unchecked.
- What does NOT exist: disassembly of its parser function. Without that, this candidate cannot honestly be declared alive or dead. This is the only remaining surface inside the preloader. The MTK parser CVE history (the 2022-20056/20059/20060 class) attaches to this component, but the 2025 build window (§3) makes its prior low.

### (c) USB download path (usbdl) in the preloader — **DEAD** (High confidence)
- Strings: `usbdl_vfy_da:disabled` (0x50a71), `usbdl_verify_da: da_len (0x%x) is less than sig_len (0x%x)` (0x50a88), `usbdl_send_da: clean invalid da` (0x50ac7), `usbdl_jump_da` (0x50aeb).
- `usbdl_vfy_da:disabled` is a status log string, not proof that an unsigned DA is accepted. Previously verified research ((local research notes), 27 Nov 2026): in the P661N class, target_config DAA=True; SEND_DA is verified and JUMP_DA only runs if `g_da_verified` is set, otherwise assert+reboot. Switching the door from BROM to preloader does not change the same verifier.

### (d) SEC CFG / seccfg parsing — **DEAD for the unsigned-LK goal** (High confidence)
- Failure strings do exist (`seccfg load fail` 0x5af86, `SEC CFG doesn't exist` 0x6175e, `read size not enough` 0x61733), and its fail-open/fail-closed behavior has not yet been read from the code.
- But the goal is already defeated by the runtime evidence in §2.5: the healthy reference unit is **already unlocked** (a lock_state from legitimate seccfg parsing) and LK is still `img_auth_required = 1`. Seccfg manipulation at most changes lock_state; in this build lock_state does not switch off LK auth. So even if there is a seccfg parsing bug, the prize is not an unsigned LK.

### (e) A/B slot differences — **DEAD** (High confidence)
- The slot A and B LK hashes are identical (`a487d88c…`, recorded as verified 30 Nov 2026; the healthy reference unit's active slot = B). The verifying preloader is also one code for both slots (the only differing range between the preloader dumps is the signature tail, §1). There is no visible asymmetry surface.

### (f) Meta/factory mode — **DEAD** (Medium–High confidence)
- Strings: `METASLA` (0x5be10), `receive SLASTART timeout` (0x5be18) → meta mode is guarded by SLA (keyed challenge-response), not an open door. The string `[%s] BR cmd is disabled` (0x5b07e) shows the force-BROM-download command via buttons is disabled; `Force brom download recovery success` (0x5b4e4) is a string of the same path whose status is disabled. There is no factory-mode string that bypasses normal boot image verification.

### (g) Anti-rollback / image version checks — **DEAD for this goal** (High confidence)
- Strings: `[ANTI_ROLLBACK] old_da_ver=0x%x new_da_ver=0x%x` (0x5878f, its context is the DA version), `otp ver:%d` (0x61e47), `img ver check fail...` (0x57b30). Anti-rollback governs downgrading **legitimately signed** images and the DA version; it does not create a way to accept an unsigned image. Out of scope for this research question.

### (h) Old CVE window vs the 2025-01-06 build — **DEAD as an evidence-based candidate** (Medium–High confidence)
- See §3. There is not a single named CVE that can be shown alive in this binary; claiming one of them is alive just from "2023 library snapshot" is a guess, marked NOT PROVEN. What remains of (h) merges into (b): disassembly diff, not a CVE list.

### (i) The 248-byte differing tail between the preloader dumps — **DEAD** (High confidence)
- The range 0x6a89c–0x6a993 is the tail of the preloader's own signature (verified by BROM to load the preloader), not data the preloader reads to verify LK. The package-vs-device difference is consistent with signing at flash time. There is no causal relationship to LK verification.

## 5. Independent AI panel

Method (per the Anti-Error Protocol): the same RAW material (strings + offset excerpts, expdb excerpts, build date, structural facts, the a–i surface list) was sent to three AIs **without** the analyst's verdict and without mentioning the other AIs' opinions. The exact prompt is stored in `work/panel-prompt.txt`; the raw answers in `work/panel-gemini.txt`, `work/panel-groq.txt`, `work/panel-openrouter.txt`.

Technical failures recorded as they were: Gemini failed 3× before succeeding (503 high-demand on the default model `gemini-3-flash-preview`; read timeout; the `gemini-2.5-flash` model was no longer available to new users) — Gemini's answer finally came from the **`gemini-flash-lite-latest`** model. Groq: **`openai/gpt-oss-120b`**. OpenRouter: **`nvidia/nemotron-3-ultra-550b-a55b:free`**.

### Panel verdict per surface (faithful summary)

| Surface | Gemini (flash-lite) | Groq (gpt-oss-120b) | OpenRouter (nemotron-3-ultra) | This report's verdict (from file evidence) |
|---|---|---|---|---|
| (a) SEC_POLICY/default | DEAD | **WORTH PURSUING (strong)** — "default is probably permissive, historically img_auth_required=0" | WEAK — "default appears auth-required because LK is still verified" | **DEAD** |
| (b) Seclib cert/header parsing | WEAK | WORTH PURSUING | **WORTH PURSUING (strongest inside the preloader)** | **WEAK / UNPROVEN** |
| (c) usbdl / DA | WEAK | **WORTH PURSUING (strongest)** — the flag can be flipped via SEC_CFG/factory | WORTH PURSUING — but via **BROM**, not the preloader | **DEAD** (preloader path) |
| (d) SEC CFG/seccfg | **WORTH PURSUING** — fail-open possible | WORTH PURSUING — "classic" fail-open | WEAK | **DEAD for the unsigned-LK goal** |
| (e) A/B slots | (not discussed specifically) | WEAK | DEAD | **DEAD** |
| (f) Meta/factory | WEAK | (not discussed specifically) | DEAD | **DEAD** |
| (g) Anti-rollback | DEAD | WEAK | WEAK | **DEAD for this goal** |
| (h) CVE window | WORTH PURSUING (low prob.) — supply-chain regression possible | DEAD | DEAD (for the listed CVEs) | **DEAD as an evidence-based candidate** |
| (i) 248-byte tail | DEAD | **WORTH PURSUING** — "tail may be ignored/truncated" | DEAD | **DEAD** |

### Where the panel converged
- All three agree (g) anti-rollback does not produce an unsigned image, and (i) is weak/dead in two of three (Gemini + OpenRouter DEAD).
- All three place (b) certificate parsing as the surface whose evidence is least closed — the only substantial point of convergence with this report's binary analysis.
- OpenRouter and Gemini both emphasize the runtime log as the decisive evidence that the effective policy for LK is auth-required.

### Where they differed — written as they were, with adjudication from file evidence
1. **Groq vs everyone on (a):** Groq stated the default policy is "probably permissive (historically img_auth_required = 0)" and made it a strong candidate. **NOT PROVEN and refuted by file evidence:** (i) the 0x5b34a dump shows a name list with no flags — there is no default value that can be read; (ii) images whose names are not in that list (sspm, gz, mcupm, pi_img) are still auth=1 at runtime. Groq's "historical" claim does not attach to this binary.
2. **Groq on (i):** the suspicion that the signature tail "may be ignored if truncated" — **NOT PROVEN**; that tail belongs to BROM's authentication of the preloader, not the LK verification path. Gemini and OpenRouter rated it DEAD, matching the file structure.
3. **Groq on (c):** the scenario that the usbdl flag "can be flipped via SEC_CFG/factory mode" — **NOT PROVEN**; there is no evidence in the binary that the flag comes from seccfg, and previously verified research shows the `g_da_verified` gate + active DAA in this device class.
4. **OpenRouter on (c):** shifting hope to BROM ("the only surface that bypasses the preloader"). That is outside this research question (the verification path **in the preloader**), and in BROM this device's wall is already known from earlier research: P661N-class target_config DAA=True, a Transsion-signed DA is the only one that passes. So as a real way out, its practical value is nil even though "outside the preloader" is logically true.
5. **Gemini on (d):** making seccfg fail-open the main candidate. The other panel members were cooler (OpenRouter WEAK). Evidence adjudication: Gemini did not account for a fact from the same raw material — the device is **already** unlocked and LK is still auth=1 — so a seccfg fail-open, even if it existed, would not produce the sought prize. This report's verdict: DEAD for this goal (its fail behavior itself remains unread from the code, honestly recorded).
6. **Gemini on (h):** "supply-chain regression" as a reason for WORTH PURSUING — legitimate as an abstract possibility, but without a binary diff it remains NOT PROVEN; this report downgrades it to DEAD-as-a-candidate and merges its remaining value into the (b) disassembly step.

**The panel's overall position is more optimistic than the evidence** (especially Groq, which raised four surfaces to WORTH PURSUING). Per the task rules: the panel is a second opinion, not evidence — the final verdicts in §4 stand only on the offsets/strings/runtime logs above.

## 6. Honest conclusion

Surfaces already examined and closed with evidence: per-partition policy & default fallback, the usbdl/DA path in the preloader, seccfg parsing (for this goal), A/B slots, meta/factory mode + BR cmd, anti-rollback, the named-CVE window, and the preloader signature tail. Plus the long-proven structural fact: there is no bl2_ext, and the preloader verifies LK directly regardless of unlock status.

The only thing not yet closed: **the code inside the secure library certificate parser** (`seclib_img_auth_load_sig` and friends, string range 0x616f2–0x61955). That is not a "hole found" — it is unfinished disassembly work. Its prior is low (2025 build, overflow-check strings exist, normal runtime), but a final DEAD/ALIVE verdict for this surface is only legitimate after its disassembly has been read.

## 7. Concrete next steps (if continued)

1. **Finish the seclib xrefs in Ghidra** (the analysis project already runs; only its custom script failed): use Ghidra's built-in `FindReferences`/`Decompile` scripts from an alternative headless GUI, or fix the Java script loading (ClassNotFound bundle) — target: the address of the function referencing string 0x618ad (`cert verify`) and 0x616f2 (`seclib_img_auth_load_sig`), then decompile that function only.
2. In that function, check three specific things: (i) whether the cert/header length from the image header is compared against the remaining partition/buffer size before copy/hash; (ii) the handling of `img_hdr_type` (0x6188e) — whether old types are accepted; (iii) whether a cert read failure (`pubk not initialized` 0x61839) is fatal or can fall through to `img auth ok`.
3. If steps 1–2 are clean, candidate (b) is declared DEAD and the hunt inside the preloader is **case closed**; if there is a finding, write it as BUG-HUNT REPORT 2 with the exact disassembly excerpts — without any flash test to the healthy reference unit.
4. There are no device steps recommended from this report.

---
Work appendix: (local research notes) — `panel-prompt.txt` (the panel's raw material), `panel-gemini.txt`, `panel-groq.txt`, `panel-openrouter.txt` (the panel's raw answers), `DumpRefs.java` (the xref script that failed to load in Ghidra, kept for fixing step 7.1).
