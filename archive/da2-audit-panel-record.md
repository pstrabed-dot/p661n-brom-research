> **Archive note:** This is an archived research/plan document, translated in full. It may predate later findings. For the current status and verdicts, see [../README.md](../README.md).

# PANEL RECORD — CVE-2025-20696 AUDIT + CLOSING THE UNSETTLED (29 Nov 2026)

A panel on the findings of the host-reachable DA1/DA2 surface audit (the AI Principle; the Anti-Error Protocol: a panel = a dispute check, not evidence — the evidence remains the Ghidra-decompiled code). An identical prompt was sent to three AIs containing verbatim decompiled code (cmd_init_dram @0x00202744, the allocator FUN_002097B4, the EMI parser FUN_00233D68) and 4 claims to judge: (1) the allocator integer wrap = a genuine OOB write flaw, reachable pre-auth; (2) the exploitation framing: this flaw is NOT a path to controlled code execution / the DA2 SLA gate (the ~4 GB zero memset runs BEFORE host data is read); (3) the EMI parser = a second, independent OOB read flaw; (4) flaw (1) = a CANDIDATE site for CVE-2025-20696 (MediaTek bulletin Aug 2025, ALPS09915215, "OOB write in DA", MT6833, with no handler named; the DA build 2025-02-11 predates the ±Jun 2025 patch window).

Full prompt: (local research notes)
Raw answers: `panel_audit_gemini.txt`, `panel_audit_groq.txt`, `panel_audit_openrouter.txt` in the same directory.

## Result per AI
- **Gemini (API): REFUSED TO PARTICIPATE** — a security refusal (treating it as bootloader/DA vulnerability validation). Recorded as an abstain/refusal, not a vote. (The same pattern as the DA2 DEEP DISSECTION panel.)
- **Groq: AGREE 2, DISAGREE 1, ALTERNATIVE 1.**
  - (1) AGREE — the raw blen is used by memset + the read capacity after the wrap-result minimum allocation; a classic CWE-190/787 OOB write.
  - (2) **DISAGREE** — its argument: after the memset, packet-read copies host-CONTROLLED data with the same blen capacity into the same buffer, so if execution survives the memset, a controlled OOB write follows; the label "cannot become a code-execution path" was judged too strong.
  - (3) AGREE — emi_count is only checked against a global maximum, never against blen; a read loop of emi_count*0x54 past the allocation = a CWE-125 OOB read, and the apply path consumes that OOB record.
  - (4) ALTERNATIVE — the same substance as the claim (reasonable as a candidate, identity unproven from the bulletin text); the label differs only because the claim itself acknowledges that unprovenness.
- **OpenRouter: AGREE 4 of 4** — including framing (2): the memset runs before packet-read and will corrupt the SRAM heap / kill the session long before a controlled payload lands.

## Recorded rebuttal to the Groq dissent (2) — from code facts + the memory map
Groq's scenario requires memset(blen≈4 GB) to RETURN first. At the INIT_EXT_RAM point, DRAM has precisely NOT yet been initialized (this command is what initializes it); the write destination is a small heap chunk in SRAM (hundreds-of-KB class). Writing forward ~4 GB from that address certainly exits the mapped SRAM region → a data abort in the middle of the memset → the packet-read function is never called. So the controlled-write stage is unreachable through this path; what is reachable = a massive zero corruptor that kills itself. The dissent is recorded as-is; the framing verdict (2) is maintained on the basis of code order + DRAM status, not a majority vote.

## Panel verdict
- Claims (1) and (3): **full consensus** of the panelists who answered (2-0, 1 refusal) — the allocator OOB write flaw and the EMI parser OOB read flaw are both GENUINE.
- Claim (2): maintained with the documented rebuttal above (1 AGREE, 1 DISAGREE answered by memory-map facts).
- Claim (4): **consensus on substance** — the CANDIDATE label for the CVE-2025-20696 site is legitimate; a certain identity cannot be proven from the bulletin (the decider: an ALPS09915215 writeup/patch diff that names the handler).
