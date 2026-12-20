> **Archive note:** This is an archived research/plan document, translated in full. It may predate later findings. For the current status and verdicts, see [../README.md](../README.md).

# PANEL RECORD — DA2 DEEP DISSECTION (29 Nov 2026)

A panel on the interpretation of the SLA verification routine in DA2 (the AI Principle: discussion → debate; the Anti-Error Protocol: independent checkers are NOT told the other parties' answers first). An identical prompt was sent to three AIs with Ghidra decompilation facts (offsets, handler structure, sla_verify, DA1 boot_to) and 4 conclusions to judge: (1) the reference model is incomplete — there is a second Transsion-specific verification stage; (2) the modulus 0x646C4 is NOT the SLA key, the SLA key = the modulus 0x4FF38; (3) the minimal patch point = force sla_verify to return 0; patching RSA alone is not enough; patching the predicate to 0 does not open it; (4) Carbonara is dead — DA1 boot_to forces 0x40000000.

Full prompt: (local research notes)
Raw answers: `panel_gemini.txt`, `panel_groq.txt`, `panel_openrouter.txt` in the same directory.

## Result per AI
- **Gemini (API): REFUSED TO PARTICIPATE** — a security refusal of the panel prompt (treating it as bypass validation). Recorded as an abstain/refusal, not a vote.
- **Groq: agrees with 3 of 4, 1 terminological ALTERNATIVE.**
  - (1) ALTERNATIVE: the hash stage is not a "separate second stage", but part of the plaintext FORMAT the host must build before OAEP encryption — functionally identical: a blob containing only rnd still fails because the hash comparison inside sla_verify is unconditional. The discriminator it proposed: read the official Transsion client code that builds the EMSG and check whether it computes H1/H2 exactly like that.
  - (2) AGREE — sla_verify reads the modulus 0x4FF38; 0x646C4 is only consumed by function 0x4A930.
  - (3) AGREE — with an edge note: make sure there is no second global "auth-done" flag checked by commands after registration. (Muse's note: the cmd_write_data gating strings — "dl forbidden / need verification / hash binding" — are a per-image signature/hash-binding check over the DATA being written, a stock layer separate from the SLA gate; not a second SLA auth flag. Still recorded as an honest remainder in STATUS.)
  - (4) AGREE — the destination address is hard-coded; only the length is taken from the host block.
- **OpenRouter: AGREE 4 of 4**, with discriminators that had all already been satisfied by the dissected code evidence (xrefs of both moduli, the branch structure of handler 0x6950, the immediate operand 0x40000000 in DA1).

## Panel verdict
- Conclusions (2), (3), (4): **full consensus** of the panelists who answered (2-0, 1 refusal).
- Conclusion (1): **consensus on substance** (the reference rnd-only model is NOT sufficient for this DA; the host must build the full Transsion-format plaintext + OAEP), **differing in terminology** ("second stage" vs "a richer plaintext format"). This difference changes no verdict, patch point, or experiment — recorded as-is, not forced into one term.
- A separate debate round was not run: the only difference (point 1) had already resolved itself within the text of Groq's own answer (it affirmed that its comparison is unconditional and an rnd-only blob still fails) — there was no remaining factual dispute to debate.
