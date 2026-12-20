> **Archive note:** This is a historical research document, translated in full. Some verdicts in it were later superseded by newer findings. See the [repository README](../../README.md) for the current status.

# STATUS — P661N Boot Chain Bug Hunt (MT6833)

Last update: 8 Dec 2026 02:39 WIB (round 3 finished in Codespace)

## Summary verdict
- Fenrir / Tachikoma / Kaeru: DEAD on the P661N (proven 29 Nov — there is no bl2_ext; the preloader verifies LK even when unlocked, img_auth_required=1, cert vfy lk_b 26 ms; Kaeru is specific to ARMv7 LK).
- The hunt for NEW bugs in the preloader: TOTAL CASE CLOSED after round 3 — 9/9 + 3/3 + 2/2 DEAD.
  - Round 3 (`LAPORAN-BUG-HUNT-3.md`, in Codespace, 37,767 bytes, 516 lines, 8 Dec 02:39 WIB): Target 1 DEAD — the hash length is a constant 0x200 (VA 0x229070/0x229074), not a header field; the hash covers the first 0x200 bytes of a 0x800 buffer, there is no over-read. Target 2 DEAD fail-closed — there is no 32-bit truncation; `FUN_00033a2c` rejects a high word ≠ 0, `umlal` + `FUN_000057e0` + `FUN_00033c44` use the full 64 bits, Offset+len ≥4 GiB is rejected before reading; the §4(c) condition from round 2 is answered, the wrap neutralization is complete. Remaining: the caller's partition-size validation in `FUN_00033c44` is NOT PROVEN (a bounds question, not truncation, does not change the verdict). The AI panel was not run in round 3; the report uses no confidence numbers.
- The hunt for NEW bugs in the preloader (reopened by the project owner on 6 Dec 2026): FINISHED in 2 rounds.
  - Round 1 (`LAPORAN-BUG-HUNT-1.md`): 8/9 surfaces DEAD (SEC_POLICY, USB/DA, seccfg, A/B slots, meta/factory, anti-rollback, the named-CVE window, the 248-byte preloader signature tail). Preloader build 2025-01-06, `preloader_p661n_h334.bin`, ARM32 load 0x200000.
  - Round 2 (`LAPORAN-BUG-HUNT-2.md`): the last surface (the seclib certificate parser) DEAD at 3 points in §7 — length check ≤0x1000 + signature must be 0x100 (exact instructions), total fail-closed, 64-bit offset accounting. Two toolchains (Ghidra + Capstone/rizin) arrived at the same addresses. The Groq/OpenRouter panel claim of "fail-open EXPLOITABLE" was REFUTED by the instructions (textbook memcmp).
  - Independent panel for rounds 1+2: Gemini, Groq (gpt-oss-120b), OpenRouter (nemotron-3-ultra) — raw material, without the analyst's verdict.
- Total: 9/9 surfaces DEAD with evidence. The material hashes were verified identical at the start and the end.

## The remaining 1% — CLOSED 8 Dec 2026 (round 3)
1. `FUN_0002804c` + `FUN_00048dbc`: DEAD (see the summary verdict).
2. `FUN_0003be4e` offset ≥4 GiB: DEAD fail-closed (see the summary verdict).
- Note: the file `LAPORAN-BUG-HUNT-3.md` + `work3/` (108 files) are still only in Codespace, not yet copied to this VM.

## OpenCode path — VM CLOSED, Codespace RUNNING (7–8 Dec 2026)
- The Muse VM remains CLOSED (the project owner's decision on 6 Dec 2026 11:07): 3 runs with 0-byte logs, a trivial test timed out at 110 seconds.
- Codespace RUNNING: OpenCode server 2.4.3 on port 4096 Public, DeepSeek V4.1 model; the round 3 prompt (`PROMPT-BUG-HUNT-3-1PERSEN.md`) was run by the project owner from the phone app, the hashes of the 3 main files matched, and the round 3 report was finished on 8 Dec 02:39 WIB. Uploading material to Codespace via the Muse browser (curl link + unzip) was proven to work on 7 Dec 18:47–18:49 WIB.
- Do not re-run the bug hunt via OpenCode on the VM without first proving that a trivial run completes.

## Standing rules
- Read-only; there was no flashing/writing to any device in this entire hunt.
- seccfg is not in the provided material — do not invent it.
- Material package: `Paket-Bug-Hunt-Bootchain-P661N.zip` (8 files, sha256 8f32def7…) + `paket-kirim-ai-lain/`.
