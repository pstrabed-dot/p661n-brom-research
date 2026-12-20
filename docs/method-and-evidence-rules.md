# Method and evidence rules

This research kept producing confident-sounding wrong answers until the rules below were locked. They are part of the results: most dead ends in this repo were killed by these rules, not by new tools.

## Proof standards

- **BROM entry is proven by a USB PID in a log** (`0x0003`), never by a tool's mode label, a "crash successful" message, or a combo that "should" work. "Preloader / Brom mode" in a UI proves neither.
- **Recovery is proven by verified boot.** A flash that writes 100% and boots to a black screen is a failed recovery with extra steps.
- **Code claims cite byte offsets, disassembly, or a dumpsys/log line.** "The parser probably…" is a hypothesis and is labeled one.
- **Every verdict carries a confidence level** and separates what a source literally says from inference drawn from it.
- **Vendor claims are claims.** A model appearing in a paid tool's feature list, a channel saying "free authorization", or a forum post saying "crash successful" without VID/PID is marketing-grade evidence until a device log backs it. Two verdicts in this repo (Phoenix "free", edited-LK "will be rejected") were reversed when device evidence contradicted the claim — the correction is recorded where the claim was made, with credit to the evidence.

## Source discipline

- CVE and bug claims are checked against **primary sources opened directly** (MediaTek security bulletins, the PoC/write-up repo), not remembered IDs or aggregator summaries. Where a primary page could not be opened, the gap is written down as a coverage hole and the claim is labeled aggregator-sourced. See [Report 02](../reports/02-cve-and-bug-sweep.md).
- Search results are discovery, not verification. Prices, credit costs, and server states (auth online/offline) are checked live on the vendor's own page before being stated, with the check date recorded — they change.
- A failed search or an unopened page proves nothing about absence. Coverage holes are listed in each report.
- Two independent paths where the stakes justify it: the full-free verdict ([Report 07](../reports/07-full-free-unbrick-research.md)) was reached by two separate sweeps (eight angles) agreeing, and is still stated as "high confidence for the public space searched", not as proof that no private method exists.

## Device-test discipline

- **One variable at a time, with a way back.** Backup first, verified revert path, then the test. First reports after a flash can reverse within minutes; judge the settled state.
- **Never test a destructive or one-way step on a sole daily-driver phone.** Edited MCUPM, force-BROM recovery, and preloader writes are donor-unit work.
- **Read-only before read-write.** Stage 0 readback/hash exists precisely so the strongest candidate can be graded before anything is written.
- **Do not close a gate you still need.** Updating firmware / flashing a newer preloader can patch the cert2 parser hole mid-research.
- **A closed verdict stays closed** until new evidence reopens it — and then the new evidence is named. Re-asking settled gates (button combos, crash-preloader variants, older DAs) is how research time dies.

## Grading language used in this repo

- **Proven** — device log, byte-level diff, or execution (emulation of real code) backs it.
- **Plausible, unproven** — mechanism is mapped and consistent with all evidence, but the settling device test has not run. A percentage is given where the evidence supports one.
- **Dead / falls** — tested and failed on this device, or its preconditions provably do not exist here (wrong SoC, wrong architecture, locked precondition).
- **Vendor claim** — asserted by a tool maker or seller, no independent device evidence.
- **Coverage hole** — a source that could not be checked; absence of evidence is not recorded as evidence of absence.
