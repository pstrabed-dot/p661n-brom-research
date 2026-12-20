> **Archive note:** This is an archived research report, preserved as written at the time. For the current status and final verdicts, see the repository [README](../../README.md).

# BUG-HUNT REPORT 2 — Final Verdict on the seclib Surface (P661N Preloader Certificate Parser)

Date: 6 Dec 2026. Nature: read-only research, static file analysis. There was NO flashing, NO writing to any device.
Mandatory continuation of BUG-HUNT REPORT 1 §7: settling the only surface that was then WEAK / UNPROVEN — the contents of the secure library certificate parser code (`seclib_img_auth_load_sig` and its verification chain) in the Itel P55 5G preloader (P661N, MT6833, build 2025-01-06).

This round's standard (the project owner's instruction): all principles multiplied by a million — every claim proven with TWO different toolchains, negative results must also have artifacts, material hashes verified at start & end, a three-AI panel for new material, tool failures recorded + another path must be tried, and the report must have an audit table. An audit row that is incomplete automatically drops to UNPROVEN.

**Summary verdict: the seclib surface for the three §7 audit points = DEAD — book closed, with instruction-level evidence.**
(a) Certificate/header length checks against the buffer: PRESENT and proven in the instructions (hard cap 0x1000 + signature length exactly 0x100 + fixed buffers).
(b) Error handling: fail-closed on every audited path — there is no continue path after a failed verification.
(c) Cert1/cert2 multi-header accounting: 64-bit offset addition with carry, read through a read function whose return value is checked at every step.
One real theoretical defect was found and recorded as-is (the 32-bit addition in the per-header check can wrap), but proven neutral in this chain — the reasons are written exactly in §4(c), including one prerequisite not audited to the bottom (the partition read function's behavior toward offsets ≥4 GB), which goes on the remaining-1% list in §7 together with one other point from the panel.

---

## 1. Material integrity (initial hash = final hash)

| File | SHA-256 (initial, `work2/hash-awal.txt`) | SHA-256 (final, `work2/hash-akhir.txt`) |
|---|---|---|
| `preloader_b_143_8ysh.img` | `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9` | identical (`diff` clean, printed `HASH_AWAL_AKHIR_IDENTIK`) |
| `lk_b_135_88ez.img` | `a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a` | identical |
| `expdb_14_2wgh.img` | `639087e95135149f5c157295a6df7a87004e2a355cc774cd62ea2cae69f9c281` | identical |

What was analyzed: preloader body = file offset 0x1000, length 0x6989c (`work2/preloader-body.bin`, extracted this session). Addresses: Ghidra was imported at base 0x0, so **Ghidra address = body offset**; **real VA = Ghidra address + 0x201000**; **file offset = body offset + 0x1000**.

## 2. Why round 1 failed at xrefs — the root cause was found (two failures, both documented)

1. **The round-1 Ghidra script really did have an API defect, not a "mysterious ClassNotFound".** This round's headless log reproduces the error exactly first (`work2/ghidra-headless.log` line 217): `DumpRefs.java:42: error: incompatible types: ReferenceIterator cannot be converted to Reference[]` — in Ghidra 12.2, `ReferenceManager.getReferencesTo()` returns a `ReferenceIterator`, not a `Reference[]`. A script that fails to compile was reported as "class could not be found". The round-1 script (`work/DumpRefs.java`) used exactly the same API → that was the root of its failure. Fixed in `work2/scripts/DumpRefs2.java`; the same script then RAN (evidence `work2/ghidra-script2.log`: `DumpRefs2 done: funcs=1340 insns=105491 decompiled=17`). Intermediate failures also recorded: (i) the `-postScript` argument quoted into a single token → "Script not found"; (ii) the project folder did not exist yet → "Directory not found". All three have artifacts in the logs.
2. **The round-1 sweep (and the start of this round) searched for the wrong reference mechanism.** This binary does NOT use absolute pointers to strings, does NOT use movw/movt for string addresses, and does NOT store raw offsets — all three zero-hit and their artifacts are saved: `work2/ptr-to-strings.txt`, `work2/ptr-histogram.txt` (989 pointer-like words across the whole body, not one pointing at a seclib string), `work2/movw-movt-sweep.txt` (THUMB and ARM, zero hits). The actual mechanism: **PC-relative offsets** — `ldr rX,[pc,#imm]` loads a 32-bit OFFSET, then `add rX,pc` computes the string address. Proven numerically (`work2/rel-offset-verify.txt`): the literal at VA 0x249a40 = 0x17da6; 0x24994c + 0x17da6 = **0x2616f2** = the string `[%s] seclib_img_auth_load_sig` exactly. Rizin independently confirms the same pattern (its comments in `work2/jalurB-rizin-48d20-48ba8.txt`: literals like `[0x249d64:4]=0x17b58` are offsets, not addresses).

## 3. Certificate parser function map (addresses from xrefs, two paths agree)

Path A (Ghidra): import + full analysis (1,340 functions, 105,491 instructions — evidence at the head of `work2/ghidra-refs.txt`), xrefs to all seclib strings came out, 17 functions decompiled (`work2/decomp_*.c`).
Path B (Capstone + rizin, independent): raw disassembly at the same xref points (`work2/xref-sites-disasm.txt`, `work2/jalurB-*.txt`) — function addresses and instruction contents match Path A.

| Function (body offset / VA) | Role (from xref evidence + contents) | Referenced strings (file offset) |
|---|---|---|
| `FUN_00048f7c` / VA 0x249f7c | Certificate verification orchestrator: reads the image in 0x800-byte chunks into a 0x1000 scratch buffer, parses two cert headers, calls all the checks below | `cert verify, part = %s, img = %s...` (0x618ad) from VA 0x24a1e0 |
| `FUN_0004892c` / VA 0x24992c | SEC CFG loader (its log tag is `seclib_img_auth_load_sig`, string 0x616f2, xref from VA 0x249948): reads exactly 0x3c bytes, rejects sizes ≤ 0x3b, checks magic 0x4d4d4d4d, compares a 0x20-byte hash | SEC CFG strings 0x61733/0x6175e/0x61780/0x6179b |
| `FUN_00048d20` / VA 0x249d20 | Cert1 header check | `cert img_hdr_type = 0x%x` (0x6188e) |
| `FUN_00048d6c` / VA 0x249d6c | Cert2 header check (structurally identical twin; its field[3] magic comes from a literal = 0x02000002) | same |
| `FUN_00048ba8` / VA 0x249ba8 | RSA signature verification: 0x20-byte hash, signature exactly 0x100 bytes, fixed stack buffers 0x20/0x100/0x100 | `pubk not initialized` (0x61839), `Verification Pass` (0x61858), `Verification Fail(0x%x)` (0x61870) |
| `FUN_0004923c` / VA 0x24a23c | img_auth wrapper: hash + verification; prints `img auth ok` (0x61906) only if everything returns 0 | `img auth fail(0x%x)` (0x618ec), `img auth ok` (0x61906) |
| `FUN_000494b0` / VA 0x24a4b0 | pubk/sbc path: prints `sbc_en = %d`, handles `pubk auth fail` (0x61955) | 0x6193c, 0x61949, 0x61955 |
| `FUN_00049ff0` / VA 0x24aff0 | **memcmp** (byte loop, returns 0 if equal, −1/+1 if different) — its identity matters for the panel adjudication in §6 | — |
| `FUN_0003be34` / VA 0x23ce34 | `mov.w r0, #0x1000; bx lr` — returns the CONSTANT 0x1000 (scratch buffer size), not the partition size | — |

Correction to round 1's initial §7 guess: the length check in this parser is not "cert length vs remaining partition size" — the comparator is the constant 0x1000 (the size of the scratch buffer where the cert is parsed). Tighter, not looser.

## 4. Audit of the three §7 points

### (a) Length field vs buffer — bounds check PRESENT, proven in the instructions
In `FUN_00048d20` (twin in `FUN_00048d6c`), raw disassembly VA 0x249d28–0x249d54 (Capstone `work2/jalurB-capstone-48d20-48ba8.txt`; rizin `work2/jalurB-rizin-48d20-48ba8.txt`, byte-for-byte the same):
```
ldr r2,[r4]          ; field[0]
cmp r2,#1            ; header type must be exactly 1
beq 0x249d3c         ; otherwise: print hdr_type, return error
ldr r3,[r4,#0xc]     ; field[3]
cmp.w r3,#0x2000000  ; magic must be exactly 0x2000000
bne 0x249d56         ; otherwise: return error (constant at [pc,#8])
ldr r3,[r4,#0x24]    ; field[9] = cert length
ldr r2,[r4,#4]       ; field[1] = image length
add r2,r3            ; r2 = field[1]+field[9]
cmp r0,r2            ; r0 = 0x1000 (from FUN_0003be34)
ite lo / movlo r0,r3(=0x100001) / movhs r0,#0
```
Meaning: it returns 0 **only if** field[1]+field[9] ≤ 0x1000. In `FUN_00048ba8`: `cmp.w r4,#0x100; bne 0x249cc2` (VA 0x249c1a) — the signature length must be **exactly** 0x100, otherwise it returns an error; all copies use fixed sizes (0x20/0x100) into stack buffers of exactly the same size (decompile `work2/decomp_00048ba8.c`, the memset lines). In `FUN_0004892c`: `cmp r4,#0x3b; bhi ...` on two branches (VA 0x249960 and 0x249972, Capstone `work2/jalurB-capstone-4892c-head.txt`) — input sizes ≤ 0x3b are rejected before the 0x3c-byte read.

### (b) Error handling — fail-closed, proven in the instructions
- Orchestrator `FUN_00048f7c`: its raw tail (Capstone `work2/adjudikasi-49ff0.txt`) shows the same pattern after EVERY call: `cbnz r0, 0x24a1da` (exit carrying the error code in r7) at VA 0x24a18a, 0x24a194, 0x24a1ac, 0x24a1c0. The decompilation (`work2/decomp_00048f7c.c`) is consistent: `if (iVar4 != 0) return iVar4;` at every stage, including storage read failure and allocation failure (`*piVar8 == 0` → error code 0x100006, literal word at VA 0x24a20c).
- Point §7(iii) answered exactly: `pubk not initialized` is FATAL. In raw `FUN_00048ba8`: the pubk flag byte is checked `ldrb r3,[r3]; cbnz r3, 0x249c0a` (VA 0x249bf6–f8); if 0 → print that string (xref VA 0x249bfe) then `ldr r0,[pc,#0xc4]` = **0x10100c** (rizin confirms the literal value: `[0x249ccc:4]=0x10100c`) and return. It does not fall through to `img auth ok`.
- The only return-0 path in `FUN_00048ba8`: RSA result `FUN_0004a71a` == 0 **and** result flag == 1 (the `Verification Pass` print path); every other exit loads a non-zero constant (0x10100c / 0x102004 / 0x102005 / 0x102006 / 0x101007 — literal words at VA 0x249ccc–0x249cdc).
- Wrapper `FUN_0004923c` (decompile): `img auth ok` is printed and 0 returned only if the hash (`FUN_00048dbc`) and the verification (`FUN_00049ff0`) are both 0; otherwise the error code is propagated.

### (c) Cert1/cert2 multi-header accounting — 64-bit with carry; one theoretical defect that is neutralized
- The orchestrator accumulates the next read offset as 64-bit: in the raw tail VA 0x24a164–0x24a172 the `adds/adc` and `ldrd/strd` pairs are visible (Capstone, `work2/adjudikasi-49ff0.txt`); the decompilation shows the same thing as `local_60/iStack_5c` + `CARRY4(field[1],field[9])`. So the field addition is NOT left to wrap in the offset accounting.
- Every read at that accumulated offset goes through `FUN_0003be4e` (partition read) whose return value is checked (`cmp r0,#0; bne exit-with-error`) — an offset outside the partition stops the process with an error, not continued parsing.
- **The real theoretical defect (recorded, not covered up):** the per-header check in (a) adds field[1]+field[9] in 32-bit (`add r2,r3` at VA 0x249d48). A value pair ≥ 4 GiB that wraps to ≤ 0x1000 would pass that check. Why it does not become a hole in this chain, from the same evidence: (i) the downstream length consumers use the SAME 32-bit value (the same wrapped result, ≤ 0x1000) as the hash/copy length against the 0x1000 scratch buffer — no consumer uses the "true size" ≥ 4 GiB against a buffer; (ii) the offset consumer uses the CORRECT 64-bit sum (with carry) → the next read lands ≥ 4 GiB outside the partition → the read function returns an error → the process stops (fail-closed). Prerequisite (ii) depends on `FUN_0003be4e`'s behavior toward offsets ≥ 4 GiB — see remaining 1% §7 item 2.

## 5. Audit table (mandatory — every verdict two paths + panel + confidence)

| # | Verdict | Path 1 evidence (Ghidra decompile) | Path 2 evidence (raw Capstone/rizin disassembly) | Panel opinion (same raw material, without the analyst's conclusions) | Confidence |
|---|---|---|---|---|---|
| 1 | seclib xrefs complete; parser functions identified (§3) | `work2/ghidra-refs.txt`: xrefs for all seclib strings + 17 decompiles; 1,340 functions / 105,491 instructions | `work2/xref-sites-disasm.txt` + numeric PC-relative offset verification `work2/rel-offset-verify.txt` (0x24994c+0x17da6=0x2616f2 exactly); rizin matches | Not asked for a verdict on addresses (the panel received the map as material) | **High** |
| 2 | (a) Cert/header length check vs buffer: PRESENT & tight → surface DEAD | `decomp_00048d20.c`, `decomp_00048d6c.c`: `(uint)(f[1]+f[9]) <= 0x1000`; `decomp_00048ba8.c`: `param_4 != 0x100` → error | Capstone VA 0x249d2a `cmp r2,#1`, 0x249d3e `cmp.w r3,#0x2000000`, 0x249d4c `cmp r0,r2; ite lo; movhs r0,#0`; 0x249c1a `cmp.w r4,#0x100; bne` — rizin identical (`jalurB-rizin-48d20-48ba8.txt`) | Gemini: WEAK (about the wrap, see row 4). Groq: EXPLOITABLE (wrap). OpenRouter: EXPLOITABLE (wrap + first header, see §7.1) | **High** (the check exists & is proven; the wrap question is judged separately in row 4) |
| 3 | (b) Error handling fail-closed, including `pubk not initialized` fatal → surface DEAD | `decomp_00048f7c.c`: return-error at every stage; `decomp_00048ba8.c`: return 0 only on the Pass path; `decomp_0004923c.c`: ok only if both checks are 0 | Capstone 48f7c tail: `cbnz r0,0x24a1da` ×4 (0x24a18a/194/1ac/1c0); 48ba8: `cbnz r3,0x249c0a` + return literal 0x10100c (rizin: `[0x249ccc:4]=0x10100c`) | Gemini: SOUND (agrees). Groq: EXPLOITABLE (fail-open claim — REFUTED, §6). OpenRouter: EXPLOITABLE (the same claim — REFUTED, §6) | **High** |
| 4 | (c) Cert1/cert2 accounting: 64-bit offset + checked reads; the 32-bit wrap in the per-header check EXISTS but is neutralized in this chain → DEAD conditionally (condition in §7.2) | `decomp_00048f7c.c`: 64-bit `CARRY4` accumulation; hash length uses the same 32-bit sum vs the 0x1000 buffer | Capstone VA 0x24a164–172: `adds/adc/ldrd/strd`; VA 0x249d48: 32-bit `add r2,r3` (the evidence of the wrap itself) | Gemini: EXPLOITABLE. Groq: WEAK (accounting correct, check wraps). OpenRouter: EXPLOITABLE (32/64 mismatch claim) — adjudication §6 | **Medium–High** (lowered from High because the §7.2 prerequisite was not audited to the bottom) |
| 5 | Panel claim "reversed memcmp → fail-open at the end of cert2" | The Ghidra decompilation really does DISPLAY a pattern that invites that reading (`iVar7 != 0` then `iVar4 = DAT_00049208`) | Capstone refutes it: VA 0x24a1ce `ldr r3,[pc,#0x38]` = **0x101003**; 0x24a1d0 `cmp r0,#0; it ne; movne r7,r3` — the error code is loaded only if memcmp DIFFERS; `cbz r7,0x24a1f8` selects the string suffix `ok\n` (bytes at body 0x608e8, `work2/string-suffix-check.txt`) vs `fail, ret = 0x%x\n` (0x2618d6) | Gemini, Groq, OpenRouter ALL raised this (Gemini as a Q3 doubt, Groq & OpenRouter as an EXPLOITABLE verdict) — all three read a decompilation artifact, not the instructions | **High** (panel claim UNPROVEN / refuted by the instructions) |
| 6 | First header (piVar6) before the `FUN_00048dbc` hash: no explicit size check visible yet in the orchestrator | `decomp_00048f7c.c`: the first-header parse loop indeed has no visible size cmp before `FUN_00048dbc(uVar3, piVar6[1], ...)` | No Path 2 yet for this point (the semantics of `FUN_0002804c` header parser + `FUN_00048dbc` have not been dissected) | OpenRouter: EXPLOITABLE (hash over-read). Gemini/Groq: did not raise it | **UNPROVEN** (automatically, per the audit-table rule — goes to §7.1) |

## 6. Independent AI panel — opinions as-is + adjudication from the instructions

Identical raw material (`work2/panel-prompt2.txt`: instruction excerpts + verbatim decompiles, WITHOUT the analyst's conclusions, without the other AIs' opinions) was sent to three AIs. Raw answers: `work2/panel2-gemini.txt` (Gemini, `gemini-flash-lite-latest`), `work2/panel2-groq.txt` (Groq, `openai/gpt-oss-120b`), `work2/panel2-openrouter.txt` (OpenRouter, `nvidia/nemotron-3-ultra-550b-a55b:free`).

- **Panel point of agreement:** all three pointed at the 32-bit addition in the per-header check as the weakest point (Gemini WEAK; Groq & OpenRouter EXPLOITABLE). That point is CORRECT as an arithmetic fact (the `add r2,r3` instruction really is 32-bit) — what differs is the assessment of its consequences; the consequence adjudication is in §4(c): the panel did not account for the fact that the length consumers use the same wrapped value against the 0x1000 buffer and the offset consumer uses the correct 64-bit sum toward a checked read.
- **The biggest point of divergence — and the panel loses to the instructions:** Groq and OpenRouter both stated there is a fail-open in the final cert2 hash comparison, with exactly the same premise: "FUN_00049ff0 returns 0 if the hash does NOT match" (Groq) — that premise is **reversed**. The raw listing of `FUN_00049ff0` (`work2/adjudikasi-49ff0.txt`, VA 0x24aff0) is a textbook memcmp: `ldrb/cmp/beq` loop, returns **0 if equal**, −1/+1 if different. And at its use site (VA 0x24a1ce–0x24a1d4) error code 0x101003 is loaded only if the memcmp result is **≠ 0** (different). So the actual chain: hash differs → error 0x101003 → print `fail, ret = 0x%x` → return non-zero. Fail-closed. The panel's fail-open claim: **REFUTED by instruction evidence** (audit row 5). Gemini was more careful (marking it as a "semantic inconsistency" inside its EXPLOITABLE Q3 verdict) but still wrong in direction for the same reason.
- **Small correction to Gemini:** its "signed field" framing in Q1 does not match the instructions — the comparison is unsigned (`ite lo/movhs`). A negative number reads as a giant unsigned number and fails the check, except via a wrap pair — which was already assessed in §4(c).
- **One legitimate panel contribution not yet closed:** OpenRouter raised the first header (audit row 6). That is not a decompilation artifact — in the orchestrator decompilation there really is no visible size check on the first header's field before that field is used as a hash length. Its status is UNPROVEN in both directions (the header parser `FUN_0002804c` itself may bound it, or `FUN_00048dbc` may read from storage, not from the buffer) — it goes to the remaining 1%, not to a verdict.

The panel's overall position was far more optimistic than the evidence (two of three gave EXPLOITABLE on two questions) — the same pattern as round 1. Per the rule: the panel is a second opinion; what wins is still the instructions.

## 7. Remaining 1% — what remains UNPROVEN after every path was tried (written explicitly, not polished)

1. **The semantics of two helper functions have not been dissected:** the first-header parser `FUN_0002804c` (VA 0x22904c) and the hash function `FUN_00048dbc` (VA 0x249dbc). Without reading both, the "first header without a size check" point (audit row 6) cannot be declared alive or dead. This is a DIFFERENT surface from the certificate parser audited in §4 — not a hole in the §4 verdict, but two neighboring functions not yet opened. The concrete closing step: decompile + raw listing of those two functions, look for a cmp against 0x800/0x1000 on the first header's field[1] and the data source that `FUN_00048dbc` hashes (buffer vs storage).
2. **`FUN_0003be4e`'s (partition read) behavior toward offsets ≥ 4 GiB has not been audited to the bottom.** Row 4's verdict is conditional on this: if that read function rejects offsets outside the partition (consistent with all its return values being checked by the caller), the wrap neutralization is complete; if it TRUNCATES the offset to 32-bit, the panel's wrap theory comes back to life and row 4 must be reopened. Closing step: trace the thunk at VA 0x23ce4e to the actual partition read function (the `FUN_00033c44` family, partition.c) and inspect its 64-bit offset handling.
3. Beyond those two items, there is no remainder: round 1's three §7 points (a, b, c) are closed by the instructions, and round 1's nine surfaces remain dead.

## 8. Final conclusion

The seclib surface — the only remainder of the boot-chain hunt inside the preloader — is **DEAD for the three points ordered by §7**, proven with two toolchains (Ghidra decompile + raw Capstone/rizin) and having survived debate with three AIs, including refuting two panel EXPLOITABLE claims with the exact instructions. The bug hunt inside the preloader is hereby **closed-book**, leaving exactly two unopened neighboring functions (§7.1–7.2) as an honest remaining 1% — both named, addressed, and with a concrete closing step if the project owner wants to open the next round. No device step is recommended; no flashing/writing of any kind was done this session.

---
This round's working appendix: (local research notes) — `scripts/` (SeedEntry.java + the fixed DumpRefs2.java), `ghidra-refs.txt` + `decomp_*.c` (Path A), `jalurB-capstone-*.txt` + `jalurB-rizin-48d20-48ba8.txt` + `xref-sites-disasm.txt` (Path B), `adjudikasi-49ff0.txt` + `adjudikasi-tail-strings.txt` + `string-suffix-check.txt` (panel adjudication), `panel-prompt2.txt` + `panel2-*.txt` (raw panel), `ptr-histogram.txt` + `ptr-to-strings.txt` + `movw-movt-sweep.txt` + `sweep-region-seclib.txt` (NEGATIVE-result artifacts), `ghidra-headless*.log` + `ghidra-script*.log` (tool logs including all failures), `hash-awal.txt` + `hash-akhir.txt` (material integrity), `preloader-body.bin` (the analyzed body).
