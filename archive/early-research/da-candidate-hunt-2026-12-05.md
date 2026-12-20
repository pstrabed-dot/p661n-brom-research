> **Archive note:** Historical early-research report (5 December 2026), translated in full. Some verdicts here were later superseded. For the current status, see [README](../../README.md).

# Alternative DA Candidate Hunt (Step L3) — Independent Re-verification

Date: 5 Dec 2026. Type: **100% offline / read-only**. Nothing was sent to a device, there was no build, no source/STATUS.md/MEMORY.md edit, and this report **does not design any DA/SLA bypass/patch whatsoever** — its scope is only officially signed DAs.

## Method (exactly STATUS.md sections DA2 OPENING DISSECTION / POST-v1.3.9 DISSECTION / INVERSE KEY HUNT)

- The keyring was re-extracted from source: 46 mtkclient moduli from `Library/Auth/sla_keys.py` + 1 Penumbra modulus from `src/core/src/auth/keys.rs` ("Motorola ODMs") = **47 moduli** (the script asserts this count; it fails if ≠47).
- The per-candidate test = mtkclient's own criterion: a keyring modulus (encoding **BE / LE / word-swap**, full pattern ≥100 bytes) is searched for inside the candidate binary. AllInOne containers were parsed (the project parser `test_da.py` in (local research notes), mtkclient daconfig format) so a hit is mapped to its region (DA2 = the 0x40000000 address region).
- Method controls reproduced this session: negative control `MT6833_2.bin` (fd05df0a…) = ZERO matches; our DA's embedded modulus (the tecno.auth pair) appears only in our own DA + its derivative artifacts.
- This session's coverage: **77 files → 42 unique contents (sha256)** from (local research notes) (da-diablosat, da-gelombang5, da-auth-2, authzip-tools, da2-sla-re, mtkclient Loader, penumbra payloads), the goal `files/` + (local research notes) + `references/da-auth-zip`, and the browser-downloaded ZIP `MT6833_DA_File.zip`. This is **broader** than the 29 Nov hunt (26 unique contents): the main addition is the SPFT set dissected in `authzip-tools` (DA_PL/DA_SWSEC + their MT6833 extractions), which was not covered then.
- An honest note on "per-candidate SLA modulus": for candidates with no keyring hit, their own SLA modulus cannot always be pointed to at one exact offset without per-file RE (offsets 0x4FF38 / 0x646C4 are specific to our DA2). What was tested — per the project method — is the presence/absence of a keyring modulus in the whole binary, which is indeed the deciding criterion for handle_sla in both references.

## MT6833 candidate table (relevant unique contents)

| # | Candidate (rep. path) | Size | sha256 (prefix) | Identity | Keyring modulus? | Plausibly passes DAA on a Transsion unit? |
|---|---|---|---|---|---|---|
| 1 | `MT6833_2.bin` (control; goal files/your_files/da-diablosat) | 771,152 | fd05df0a… | "Transsion Customized. 2025-01-16" | **NO** (negative control) | **PROVEN on device** (the only one) |
| 2 | `MT6833_1.bin` (da-diablosat) | 765,552 | 3d3b463e… | "Transsion Customized. 2023-12-11"; MT6833 entry: DA2 @ file 348,372, 417,180 bytes | **NO** (its DA2 aa612896… also NO MATCH; the 2025 DA's embedded modulus is also absent from the 2023 DA2) | Plausible (Transsion-signed, same family) — **untested**; STATUS note: anti-rollback/ARB not yet verdicted for the 2023 DA on a V660 unit |
| 3 | `MTK_AllInOne_DA_1_33jr.bin` = `MTK_AllInOne_DA.bin` from the DA___AUTH package (user/files; +4 dup) | 1,530,180 | c59b5d09… | Generic AllInOne 2023; MT6833 entry: DA1 330,088 @14,812, DA2 407,964 @344,900 | **NO** | No (generic MediaTek, not a Transsion customization) |
| 4 | Oppo-package DA2 (`MT6833_15_2025_DA2.bin` = Preloader_DA2; da-auth-2 etc.) | 410,108 | c1591cde… | Pair of the Oppo-build DA1 2021 (722bc214… proven in STATUS) | **MATCH — "KaiOS" BE @ file 0x62124** | No (Oppo OEM signature; Transsion DAA rejects non-Transsion DAs — cf. the Hovatek 0x7024 evidence in STATUS) |
| 5 | DA2 (1) ZIP (`MT6833_DA2 (1).bin`) | 410,108 | c3a3eb7c… | Oppo family, no brand string | **MATCH — "KaiOS" BE @ 0x62124** | No (same as above) |
| 6 | Vivo 2025 DA2 (`MT6833_2025_DA2.bin` = Vivo_Loader_MT6833_2025_DA2) | 419,964 | a218b7fd… | Vivo ("VIVO", "DA SLA Customer Disabled.") | **MATCH — "Generic" (oemkey.h V6) BE @ 0x4FA7D** | No (Vivo OEM) |
| 7 | Another Vivo DA2 (`MT6833_DA2.bin` da-auth-2) | 411,004 | 9a3a1588… | Vivo_Loader_MT6833_DA2 | **NO** | No (Vivo OEM) |
| 8 | Common/saidanimelek26 DA2 (`MT6833_DA2_from-saidanimelek26.bin` = Common_MT6833_DA2) | 416,092 | 21ef28d3… | Common/generic | **MATCH ×2 — "KaiOS" BE @ 0x63774 + "Generic" BE @ 0x4F185** | No (generic) |
| 9 | `DA_PL_M6833_HONOR.bin` (da-diablosat) | 763,968 | 2e6baf96… | AllInOne v3.3001 2025/01/01, Honor; DA2 region @347,892, 416,076 bytes; string "DA SLA Customer Disabled." | **MATCH — "Generic" BE @ file 0xA4031 (inside its DA2 region)** | No (Honor OEM) |
| 10 | **NEW — MT6833 DA2 from SPFT** (`authzip-tools/extracted-da/DA_PL_MT6833_DA2.bin`, same contents in the DA_PL_CRYPTO20_ & MTK_AllInOne_DA_ extractions) | 407,644 | eb228146… / 25ce482f… / 3beba4cf… (3 extraction copies, same DA2 contents) | MT6833 region extraction from the generic SP Flash Tool DA_PL ("Modified With Auth Bypass" package); also embedded as the e29r2 region in SPFT container faa046b6… | **MATCH — "KaiOS" BE @ 0x61680** | No (generic MediaTek PL) |
| 11 | Large SPFT containers (`DA_PL.bin` b0671c48…, `DA_PL_CRYPTO20.bin` 0cc3236b…, `MTK_AllInOne_DA.bin` faa046b6…) | 18,207,900 / 18,273,732 | — | Multi-SoC; 28–32 KaiOS/Rowan hits in many SoCs' DA2 regions (including MT6833 = contents #10) | MATCH (many regions, not Transsion) | No (generic) |
| 12 | mtkclient generic loaders (`MTK_DA_V5` aef23419…, `MTK_DA_V6` c4052322…, `MTK_AllInOne_DA_mt6590` 49a14137…) | 22.5 million / 13.5 million / 7.6 million | — | Generic MediaTek; repeated KaiOS/Rowan hits (platform library pattern) | MATCH (not MT6833-Transsion) | No |
| 13 | All standalone DA1s (722bc214… Oppo, 0f9bda3b…, dc4460e4…, dd1c2908…, 8a276ace…, 3b495557…, ead5d16b…, 61fd500e…, a89152d0…) + DA1 regions (df464021… = our DA1) | 330–338 thousand | — | Mixed OEM/generic | NO (expected: the SLA modulus lives in DA2) | — |
| 14 | Project derivative artifacts — **not official candidates, recorded for completeness**: `DA1-spliced.bin` 2e6406aa…, `DA2-patched-nosig.bin` c2d31685…, the pairs in your_files/goal files | 334,360 / 421,724 | — | Patched derivatives of fd05df0a…; the stock embedded modulus is still present @ DA2-rel 0x646C4 | NO (its stock contents indeed do not match) | Not an officially signed DA — outside the task criteria |
| 15 | Non-MT6833 / not parseable as a candidate: `DA_BR.bin` c4201a85…, `da_xml.bin` 38c1a93c…, carved AUP d60103a5…, DA_SWSEC ×2, Loader 2625/7687/iot | — | — | Not MT6833 / not an XFlash DA container | NO | — |

## Verdict

1. **Zero Transsion candidates match the keyring.** Only 2 Transsion DAs exist on the machine (2025 fd05df0a… and 2023 3d3b463e…) — both NO MATCH, independently reproduced this session. The L3 premise ("another Transsion candidate might embed a platform key") remains **unsupported by any sample**: 2/2 Transsion DAs use a per-DA modulus.
2. **Everything that MATCHES the keyring is non-Transsion** (Oppo ×2 contents, Vivo, Common, Honor, generic SPFT/mtkclient). A matching modulus opens handle_sla *inside that DA2*, but its DA1 will not pass DAA on a Transsion BROM unit (DAA active proven on device; the only one that has ever passed = a Transsion DA). **There is no candidate that meets both requirements at once.**
3. **The only new finding this session** = DA2 contents #10 (407,644 bytes, SPFT): matches "KaiOS" — but generic, so it does not change the map; it only closes the authzip-tools coverage gap that the 29 Nov hunt had not tested.

## Feasibility ranking for a future device test (the send decision = the project owner's hands)

- **Rank #1 — MT6833_1.bin (3d3b463e…, Transsion 2023):** the only candidate that *might* pass DAA (Transsion-signed). But honestly: its modulus does NOT match the keyring, so its DA2 SLA gate is expected to be exactly the same — a device test of it would only verdict DAA + anti-rollback of the 2023 DA on a V660 unit, **not** open SLA. Its information value is real but limited.
- **Not recommended:** all non-Transsion keyring-matching candidates (#4–#12) — their DAA verdict can already be predicted from the existing evidence; sending them to the healthy reference unit adds no evidence commensurate with the risk.

## DA sources NOT yet on the machine (from project notes; NOT downloaded this session)

- **Per-model firmware packages — NOT worth hunting again for DA purposes:** the 29 Nov firmware hunt proved from direct listings that the Tecno Pova 5 Pro LH8n GL V2760 package (5.7 GB zip) and the factory Itel P661N V680 package (4.4 GB 7z) **contain no DA/auth at all** (the DA lives on the tool side, not in firmware). The remaining similar packages not reachable by fetch (P661N V124/V437/V612/V660 on romprovider/filefirmware/firmwarebd; LH8n V1721/V2130 Drive = 404; mobifirmware = premium) are expected to have the same layout — low information value.
- **The combined "Tecno Infinix Sec 2024 DA" package** (Hovatek Tecno DA thread thread-23243) — its Mega link was dead (API −9) when swept; that is the only public Transsion DA package whose contents have never been tested. If the project owner someday obtains it from their own source, this session's test method can simply be run over its contents.
- **Official Transsion tool bundles (SWD)** and **paid dongle-tool DA packages (UMT/Infinity)** — closed binaries / outside the project's public-source scope; recorded as existing, not as a download queue.
- **Infinix Hot 20 5G X666B V1348 "Pure"** — firmware inside a seller-passworded RAR; cannot be opened and (per the structural finding) almost certainly has no DA either.

## One-line summary

42 unique contents re-checked with the project method: **there is no alternative Transsion DA whose SLA modulus matches the 47 public keyring moduli** — everything that matches is another OEM's/generic DA that will not pass DAA on the healthy reference unit; the rank-#1 candidate for a future test is MT6833_1 (Transsion 2023), with the note that it does not change the SLA map.
