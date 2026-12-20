> **Archive note:** This is an early research document, translated in full. Verdicts here may have been superseded by later findings. See the [repository README](../../README.md) for the current status.

# DA-DIABLOSAT — AMT DA dump archive at archive.diablosat.cc

Research date: 27 Nov 2026 (WIB). Nature: read-only. Final status: **ACCESS BLOCKED — the archive's contents listing was NOT obtained; no files were downloaded.** This report deliberately contains only what was actually verified, and strictly separates facts, third-party references, and what could not be determined.

## 1. Access attempts (facts, from tools)

| Attempt | Exact result |
|---|---|
| `browser.open` → `https://archive.diablosat.cc/firmwares/amt-dumps/` | Failed on the fetcher side: "The request was refused or the site could not be reached" (upstream_fetch_failed, no HTTP status from the source). |
| `browser.open` → `https://archive.diablosat.cc/firmwares/amt-dumps/Infinix_Tool_DA/` | **HTTP 403 — access denied** (upstream_access_rejected). The site refused access from this fetcher path. |

After that 403 refusal, an alternative path (curl from the VM) was **not used**: an access refusal must not be circumvented through another tool/endpoint. As a result:

- The directory listing of `amt-dumps/` and its subfolders (Infinix_Tool_DA, Tecno/Itel/Transsion if any) was **not verified from our side**.
- The existence of an **MT6833** DA file in this archive was **neither confirmed nor refuted**.
- No Transsion auth file (.auth), and no Itel/P661N/RS4 dump folder, could be recorded — because no contents listing was ever successfully read.
- There was no DA download for static inspection (step 2 of the task was not carried out because its prerequisite — the contents listing — was not obtained).

## 2. What was verified from independent sources

1. **The URL pattern and folder are real.** The example given by the task assigner was verified in format: `https://archive.diablosat.cc/firmwares/amt-dumps/Infinix_Tool_DA/MT6789_3.bin` (an MT6789 DA from an Infinix/AMT tool dump).
2. **A second independent reference to the same folder.** Web search results found a quoted GitHub issue from the Penumbra project (Tecno Pova 4 context) linking another file from the same folder: `https://archive.diablosat.cc/firmwares/amt-dumps/Infinix_Tool_DA/MT6789_0.bin`, with the quoting commenter noting that even that DA did not work for their case and that "the Pova 4 only accepts a very old DA". This strengthens two things: (a) the `Infinix_Tool_DA` folder does contain a series of `MT6789_<n>.bin` files from AMT dumps; (b) even within the Tecno/Infinix ecosystem itself, DA compatibility is per-device and version-sensitive — not "one DA per chipset always works".
3. **General Penumbra context.** Fidetec's page on Penumbra (fidetec.com/penumbra-mediatek) states that Penumbra can bypass auth on some MTK V6 devices branded Infinix/Tecno/Itel/Motorola, and that some models require modified DA files circulating on GitHub. This statement is generic per brand, **not** a P661N-specific claim, and does not mention archive.diablosat.cc.

## 3. Local comparison baseline (ready to use if a DA from this archive is ever obtained)

The MT6833 DA collection we already have (`references/da-auth-zip/`, from dissecting the wave-2 DA zip) — all generic/2021, none Itel-specific:

| File | Size (bytes) | SHA-256 |
|---|---|---|
| MT6833_DA1.bin | 330,088 | 8a276acefb99ca79961851b24d9a984586bd231fd5f80c09655b89b50deaa61d |
| MT6833_DA1 (1).bin | 335,944 | dc4460e4636acc3ac2c551a237e75ccd5178f050c38cfcefb8b2cdf8858750f7 |
| MT6833_DA1 (2).bin | 338,104 | dd1c29086ade21bd31c35728c613291da76d402bde73919489c550b117a4f022 |
| MT6833_2025_DA1.bin | 335,824 | 0f9bda3b66df63b1ebc1696830435f70a0fb96e3af5c73f442c769906313aa72 |
| MT6833_15_2025_DA1.bin | 337,208 | 722bc21475bca1a6794ae0a703808d148b457768ee1258ca3532a758408b61b9 |
| MT6833_Preloader_DA1.bin | 333,080 | 3b49555700eeeb39e62a8d643c6a47dfdc3e31981dfc2264044a2c7ec93e5263 |
| MT6833_DA2.bin | 411,004 | 9a3a1588676587c71423e989bd539029c1436adc2b9c4b781a0df7b34fd377dd |
| MT6833_DA2 (1).bin | 410,108 | c3a3eb7c2a7cf542979f3ae2394cd02cc82545083ec6b74963acb86fd33666d1 |
| MT6833_2025_DA2.bin | 419,964 | a218b7fdc2d808e2638ab8bd3de12292fa8d1acc1d25d25bee44998159792f6a |
| MT6833_15_2025_DA2.bin | 410,108 | c1591cdedb858c9640d64f27935254a521bc8eb9eecbc071676018994b0392c6 |
| MT6833_Preloader_DA2.bin | 410,108 | c1591cdedb858c9640d64f27935254a521bc8eb9eecbc071676018994b0392c6 (identical to 15_2025_DA2) |
| MT6833_DA_File/MTK_AllInOne_DA.bin | (in subfolder) | c59b5d096ffc5465ab092ca58574836a126dd0dc23444c104c102f5871be6f28 |
| MT6833_DA_File/auth_sv5.auth | (in subfolder) | 4e5a6ff51d131ab7cf1020751633b77d964110179fcba8b1f36703b5618356e6 |

Note: AMT dump file naming in the diablosat archive follows the pattern `MT<chipset>_<index>.bin` (e.g. MT6789_0/3.bin) — a different pattern from our local collection's naming, so any future comparison must be based on hash + GFH header + build strings, not names.

## 4. Context answer (careful, per the evidence)

The Republic of Root group's claim: the Tecno Pova 5 Pro (MT6833) WORKS in Penumbra with an "MT6833 DA" from this archive, while the Itel P55 5G is stated to not work and to need auth.

- What we can say now: **this archive is proven (from two independent references) to be a source of MT6789-series AMT dump DAs for Tecno/Infinix devices**, and it is pattern-plausible that a similar series for other chipsets — including MT6833 — is stored under the same naming pattern. However, **the existence, count, size, and dates of MT6833 files in this archive have not been verified by us** because access was refused with 403.
- Even if an MT6833 DA from this archive were later identified and downloaded, the valid conclusion would stop at: "an AMT-dump MT6833 DA circulates and can be obtained". That does **not** change the P661N verdict: the Pova 5 Pro vs P55 5G difference is not DA file availability, but the device-side security configuration (SLA/DAA on the P661N BROM and Transsion's auth policy for the Itel line). The same DA that passes on a Pova 5 Pro can still be stopped at the P661N's SLA/DAA gate — exactly the pattern we already proved with mtkclient in the previous wave (DAA_SIG_VERIFY_FAILED error 0x7024 / anti-rollback 0xc0020053 on an MT6833 target with DAA active).
- So: a finding from this archive (if later confirmed) closes the "no MT6833 DA circulates" gap, but does **not** open the P661N gate. The deciding gate remains a device test (Read-Only BROM Test v0.26) that reads the real unit's SBC/SLA/DAA configuration.

## 5. Limits & remainder

- **Hard limit:** archive.diablosat.cc refuses access (HTTP 403) from the fetcher path available to this agent; circumvention via other paths was not performed. Completing this task would require another legitimate access path — for example the project owner's live browser (a session that can pass the site's protection) or a manual download by the project owner of one exact URL, which we would then dissect statically in the VM.
- What remains unexplored because of that limit: the complete per-chipset DA listing in the archive; whether MT6833_*.bin exists; whether a Transsion .auth file exists; whether an Itel/P661N/RS4 dump folder exists.
