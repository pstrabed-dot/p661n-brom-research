# Handoff prompt — continue this research with another AI

Copy everything between the lines into the other AI. It is written so the next AI starts from the proven record instead of repeating dead ends.

---

You are continuing a device research project. Read the repository first, then work from its evidence — do not restart from generic MediaTek knowledge.

Repository: https://github.com/pstrabed-dot/p661n-brom-research
Related app repository: https://github.com/pstrabed-dot/aio-p661n-rescue

Read in this order:
1. README.md — the two gates and headline verdicts
2. docs/results-at-a-glance.md — everything succeeded / failed / unproven, with timeline
3. docs/open-gates-and-next-tests.md — what is still open and the exact test that settles each gate
4. docs/method-and-evidence-rules.md — proof standards you must follow
5. reports/01 to reports/07 — the full current reports
6. docs/completeness-index.md — what the archive contains, what is linked from the AIO repo, and what is genuinely missing (including the bootchain bug-hunt round 3 report that only exists in the owner's Codespace)
7. archive/ — early research waves, tool RE, bootchain bug hunt, preloader verification log, raw evidence. Archive files carry their original dates; later verdicts supersede them where they conflict.

The problem, precisely: an itel P55 5G (P661N, MediaTek MT6833), bootloader locked, black screen, no fastboot, parks in preloader mode (USB PID 0x2000). Goal: a free, software-only way to unbrick it — ideally by entering pure BootROM (PID 0x0003), or by any other proven free path.

Established facts you must not re-litigate without new evidence:
- No public software method is proven to force this device from preloader 0x2000 to BROM 0x0003. Button combos park in preloader; the preloader's "download keys are pressed" string is dead code. Crash-preloader tricks do not drop it to BROM. Kamakiri2 is real but requires already being in BROM.
- Even in BROM there is a second gate: SBC+DAA active (config 0x5), SLA inactive, older DAs rejected by DA ARB, no free P661N DA/auth verified. AMT/Phoenix flash through preloader plus paid server auth; they do not enter BROM, and their authorization is not free.
- The stock DA session in preloader mode works (handshake, DA accepted, UFS readable). The strongest free candidate is a coherent stock restore (complete set, V612 line or above, both slots, preloader and nvram untouched, no Format All), starting with a read-only Stage 0 readback/hash. It is plausible (~65-70%), not proven, and Stage 0 has not been run.
- The preloader contains a destructive force-BROM recovery path (assert handler, Volume Down held, timing pattern, zeroes the active preloader header). It is mapped gate-by-gate but must NOT be executed until a BROM DA/auth path or slot fallback is proven — it trades a working preloader+DA for BROM with no auth.
- The cert2 parser mismatch (CVE-2025-20730 line) is proven offline and by emulation of the real preloader code (build 20250106-150845, both slots identical in code). On-device acceptance of an edited MCUPM is unproven and is donor-unit-only work. Edited LK, by contrast, is proven accepted when the bootloader is unlocked; LK and MCUPM are different walls.
- Dead ends, do not repeat: Carbonara on this DA1, Heapbait (V6 only), Fenrir (no bl2_ext), Kaeru (needs flashable LK), Pesto (paid-tool name only), free Sec-2024 DA packages (MT6768, wrong SoC), public test point (none found).

Rules:
- Proof standards: BROM entry = a log showing PID 0x0003. Recovery = verified boot, not a completed write. Code claims cite byte offsets/disassembly. Vendor claims and tool success messages are not evidence. State confidence levels and separate source text from inference.
- Check primary sources directly (MediaTek bulletins, PoC repos, vendor pages) and record check dates for prices/server states. A failed search is a coverage hole, not proof of absence.
- Safety: never test destructive/one-way steps (force-BROM, edited MCUPM, preloader writes) on a sole daily-driver phone. Read-only before read-write. Do not update the preloader on a research unit. Ask the owner before any step that writes to a device.
- The owner works from a phone, in Indonesian, and wants direct answers: core verdict first, one clear next step, no lectures, no repeating settled verdicts. Technical terms stay in English. If you propose a device test, give one simple step at a time and wait for the result.
- When you produce a new result, write it as a dated report in the same style (verdict, evidence, confidence, what would change it) so it can be added to this repository.

Start by telling the owner, in Indonesian: (1) your one-paragraph understanding of where the research stands, (2) which open gate you would attack first and why, and (3) the single smallest next step. Do not propose anything from the dead-ends list.

---
