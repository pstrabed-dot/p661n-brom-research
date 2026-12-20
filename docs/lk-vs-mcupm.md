# LK vs MCUPM: two different walls

An early verdict in this research lumped LK and MCUPM together: "edited images will be rejected by the preloader, so patching must wait for a cert2 hole." That verdict was **wrong for LK** and was withdrawn on 15 December 2026 after device evidence. This page keeps the correction straight, because confusing the two wastes months.

## LK: edited LK boots when unlocked (proven)

- A community ROM for the P661N (AxionOS / Project Infinity X line) ships an **LK patch that hides the Orange State warning**. It ran on a real P661N and the warning disappeared — permanently, because ordinary ROM ZIPs do not overwrite the `lk` partition.
- The changelog evidence is explicit ("added lk patch to remove orange state"), and community testimony matches the device result.
- Conclusion: **when the bootloader is unlocked, edited LK is accepted.** The exact mechanism of why LK passes verification has not been dissected to a verdict yet — that is an open question, not a blocker for using the fact.
- Built on that fact, offline only:
  - An Orange State removal patch from a dumped `lk_b`: display function at `0x4abe0`, 4-byte patch, verified to differ from stock in exactly those 4 bytes. **Not flash-tested.** Flash gates: installed `lk_a`/`lk_b` hashes must match the dump the patch was built from, stock backup stored off-device, fastboot way back ready.
  - A Power + Volume Down → fastboot LK candidate (button-detect strings `0x86174`, `fastboot_init` `0xade1c`, `allow_fastboot` `0xb18e8` in the dump). The full LK dissection was interrupted before a final report; the candidate is **unverified and must not be flashed** as if finished. Even if finished, it is insurance installed while healthy and unlocked — not a cure for an already-bricked, locked unit.

## MCUPM: cert-guarded, loads before LK (the real wall)

- MCUPM is authenticated by the preloader's **cert1/cert2** chain and loaded **before LK**. An LK patch therefore cannot free MCUPM, and fastboot-side tricks arrive too late.
- The cert2 parser weakness (CVE-2025-20730 line) is the only known crack in this wall:
  - Parser behavior **proven offline**: first-OID-wins extraction, data-hash stage at `0x24a14c` computing SHA-256 of data + zero padding, `memcmp` at `0x24a186` against the extracted struct, no extra binding to the verified TBS. Failure path: `img auth fail` + assert `partition.c:284`, no explicit slot fallback.
  - Unicorn emulation of the **actual preloader code** reproduced the mismatch by execution. High confidence in parser behavior.
  - **On-device acceptance of an edited MCUPM: unproven.** The settling test is an identical donor unit (same preloader build) with a proven way back — never a sole daily-driver phone.
- Fenrir/Kaeru do not change this: Fenrir needs unlocked seccfg + `bl2_ext` (absent here); Kaeru injects into an LK image that must already be flashable and executable, which is the unlocked case, not the bricked locked case.

## Why this matters for BROM research

- If your unit is **unlocked and boots to fastboot**, you do not need BROM for LK work. Patch LK, keep a stock backup and a fastboot way back.
- If your unit is **locked and bricked in preloader**, LK facts do not help you. Your options are the ones graded in [Report 07](../reports/07-full-free-unbrick-research.md): coherent stock restore via the stock DA, paid server auth, or a future BROM/preloader entry that does not exist publicly yet.
- Do not update firmware or flash a newer preloader on a research unit: it can close the cert2 parser hole that the MCUPM question depends on.
