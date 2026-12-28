# Results at a glance

> **ARSIP — dokumen lama, sudah digantikan.** Isi di bawah adalah keadaan
> sebelum 28 Des 2026 malam dan sebagian vonisnya sudah gugur (termasuk
> Stage 0 readback dan coherent stock restore gratis: baca/tulis partisi
> DA2 hanya terdaftar sesudah sla_verify lolos, baca pra-auth membalas
> 0xC0010003). Acuan terbaru: folder `update-2026-12-29/` (STATUS.md dan
> LAPORAN-GABUNGAN.txt). Jangan kutip dokumen ini tanpa konteks koreksi itu.


Every route tried or investigated for entering BROM (`0x0003`) on the itel P55 5G (P661N, MT6833), and for unbricking a locked unit stuck in preloader (`0x2000`). Status as of 21 December 2026.

## Succeeded / proven

| Route | Result | Evidence |
|---|---|---|
| Stock DA session via preloader | Handshake OK, HW `0x0989`, `config 0x5` (SBC+DAA on, SLA off), stock DA accepted (checksum `0xBD76`), `JUMP_DA+0xC0`, DA1 sync, 128 GB UFS readable, Stage 3a passed — on a healthy unit and on the bricked reference unit | Device logs, 13–14 Dec 2026 |
| PC BROM tool chain on a healthy unit in preloader | Same DA session over COM driver and over WinUSB PID `0x2000` | Device logs, 13 Dec 2026 |
| Read-only preloader dump + offline analysis | `preloader_a`/`preloader_b` dumps obtained; both slots build `20250106-150845`, parser code byte-identical, only 247 tail bytes differ | Dump hashes, 17 & 21 Dec 2026 |
| Cert2 parser behavior (offline) | First-OID-wins extractor + data-hash stage mapped; Unicorn emulation of the real preloader code reproduced the mismatch: extracted hash can originate outside the verified TBS | [Report 06](../reports/06-cert2-hash-data-and-emulation.md) |
| Key index 1 identity | Key 1 = Volume Down (GPIO80/KROW1), from the device DTBO keypad map `<115 114 0 …>` | [Report 04](../reports/04-force-brom-key1-identity.md) |
| Edited LK acceptance (unlocked) | Community ROM LK patch hiding Orange State ran on a real P661N; warning gone | Device + community record, 15 Dec 2026 |
| Orange State patch built offline | 4-byte patch at the display function (`0x4abe0` in the dumped `lk_b`), verified to differ in exactly those 4 bytes. **Not flash-tested** | Offline diff, 15 Dec 2026 |

## Failed / dead

| Route | Why it fails on P661N | Evidence |
|---|---|---|
| Button combos (Vol Up+Down+USB etc.) | Parks in preloader `0x2000`. The `download keys are pressed` string is dead code with no references | Device tests + [Report 03](../reports/03-preloader-reverse-engineering.md) |
| Crash preloader → BROM (AUP, TFM, MTK Utility variants) | Post-2023 Transsion MT6833 does not fall to BROM; unit returns to `0x2000`. Tool "crash successful" messages show no PID `0x0003` | Device logs + [Report 01](../reports/01-web-sweep-entering-brom.md) |
| Kamakiri2 / Linecode from preloader | Rejected at the preloader gate; Kamakiri2's precondition is already being in BROM | Device logs, 13–14 Dec 2026 |
| Carbonara (CVE-2023-32871) | DA1 `boot_to` discards host address, forces `0x40000000`; DA2 hash slot not overwritable | Local DA1 dissection, 29 Nov 2026 |
| Heapbait | V6/XML only; P661N is V5; patched Nov 2024 | [Report 02](../reports/02-cve-and-bug-sweep.md) |
| Fenrir | Needs unlocked seccfg + `bl2_ext`; neither exists here | [Report 02](../reports/02-cve-and-bug-sweep.md) |
| Kaeru | Needs flashable, executable patched LK; locked bricked unit cannot | [Report 02](../reports/02-cve-and-bug-sweep.md) |
| Pesto | Paid-tool feature name only; no public P661N success log | [Report 07](../reports/07-full-free-unbrick-research.md) |
| CVE-2025-20730 as brick cure / BROM entry | Cert2 verification issue needing a running privileged system; does not create BROM entry or revive a parked brick | [Report 02](../reports/02-cve-and-bug-sweep.md) |
| Older / alternative DAs | Rejected by DA ARB fuse (e.g. Penumbra's older MT6833 DA still errors DA ARB) | Community + device record, 14 Dec 2026 |
| PenumbraGUI image install in preloader | Connects, stock DA passes, image install fails; ships no auth | Device record |
| "Free" Phoenix / AMT authorization | Transsion MTK Auth is paid (5 credits online; 0 credits = firmware download only). AMT Transsion auth was offline when checked 18 Dec 2026 | Vendor pages + screenshots, 18–19 Dec 2026 |
| Free DA/auth/SLA/ENG package for P661N | None verified. Real Sec-2024 MT6833 DA is paid-only; free "Sec 2024" pack is MT6768 | [Report 07](../reports/07-full-free-unbrick-research.md) |
| Public test point | No location/photo/schematic found publicly for P661N | [Report 01](../reports/01-web-sweep-entering-brom.md) |
| Full flash that writes but does not boot | Writes completing ≠ recovery. Mixed version/slot image sets boot to black screen | Reference unit history |

## Plausible, unproven

| Route | State | What settles it |
|---|---|---|
| Coherent stock restore via accepted stock DA (~65–70%) | Strongest free candidate. Complete ≥V612-line set to both slots, preloader/nvram untouched, no Format All. Never tried in complete form | Read-only Stage 0 readback/hash first, then the restore; verified boot |
| Force-BROM recovery in preloader (`0x23cd80`) | Mechanism mapped gate-by-gate; could zero the active preloader header so next boot parks in BROM. Destructive, one-way, no DA/auth waiting on the other side | Donor unit + a proven BROM DA/auth path first. **Do not execute** before that |
| Edited MCUPM via cert2 parser mismatch | Parser behavior proven offline + emulation; on-device acceptance unproven | Identical donor unit with proven way back |
| V5 DA CVE cluster (Feb 2025 bulletin), CVE-2026-68669, CVE-2025-20696 | MT6833 listed; no verified PoC, no P661N result; some may be host-side | Offline mapping against the local DA, then donor test |
| Vendor "Preloader Exploit V2–V4" (UnlockTool/UMT/NCK/Infinity/TFM) | Attacks the living preloader — exactly this condition — but closed and licensed | Reverse-engineering candidate only; not a free solution |
| LK Power+Vol Down → fastboot patch | Plausible because edited LK is accepted when unlocked; candidate built offline, unverified, unflashed | Full LK dissection + flash test on an unlocked unit with fastboot way back |

## Timeline

- **27–29 Nov 2026** — BROM/test-point/DA research waves; Carbonara dissected and ruled dead on this DA1; design rule locked: a written flash is not a recovery, only verified boot counts.
- **1 Dec 2026** — Reference unit bricked by a wrong scatter flash into `mcupm`; full flashes write but the screen stays black; only preloader answers.
- **5 Dec 2026** — Mission set: free, open-source software to beat P661N hardbrick via BROM. A specific attempt failing does not close the mission.
- **10 Dec 2026** — TFM crash-preloader attempt fails on the reference unit.
- **13 Dec 2026** — PC tool chain proven on a healthy unit in preloader (COM + WinUSB). CVE-2025-20730 identified as plausible for this preloader build (6 Jan 2025, pre-patch); cert2/MCUPM research starts.
- **14 Dec 2026** — Reference unit log: preloader `0x2000`, `config 0x5`, stock DA accepted, Stage 3a passed, boot still dead. Crash → still `0x2000`. DA ARB confirmed blocking older DAs. Hardware route ruled out for this case; software research continues.
- **15 Dec 2026** — Correction: edited LK *is* accepted when unlocked (Orange State patch proof). MCUPM remains cert-guarded and loads before LK, so LK patches cannot free MCUPM.
- **16 Dec 2026** — Read-only PID detector delivered (reports PRELOADER `0x2000` vs BROM `0x0003`, writes nothing). Detector result from the reference unit still outstanding.
- **18 Dec 2026** — TFM lists P661N explicitly (vendor claim, not device proof). AMT Transsion auth found offline; Phoenix "free" claim disproven.
- **19 Dec 2026** — Full-free research (two independent paths, eight angles): no proven free method for this condition, high confidence for the public space searched. Coherent stock restore via stock DA left as the one uneliminated candidate. See [Report 07](../reports/07-full-free-unbrick-research.md).
- **20 Dec 2026** — Scheduled preloader research sweeps close with no verdict change.
- **21 Dec 2026** — BROM-entry web sweep + CVE/bug sweep: no public proven software entry to `0x0003`. Preloader dissection finds the dead download-keys string and the force-BROM recovery path; key 1 proven = Volume Down; force-BROM gates analyzed (mechanism plausible, execution still forbidden). Cert2 data-hash stage mapped and parser mismatch proven by emulation; both preloader slots confirmed identical in code. See [Reports 01–06](../reports/01-web-sweep-entering-brom.md).
