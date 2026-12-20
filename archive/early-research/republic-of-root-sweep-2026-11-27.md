> **Archive note:** Early research from 27 November 2026, preserved as written at the time. Some verdicts here were later refined or superseded. For the current status, see the [repository README](../../README.md).

# Full Sweep of the Republic of Root Group (@in_root_we_trust) — 27 Nov 2026

Member access confirmed (the project owner had just joined; the project owner's handle appeared in Rose's welcome message). Read-only: keyword searches + the Files list. Limits: the pinned list does not load in Telegram Web; reply threads were generally not opened; the 6 Nov log is a screenshot (partially read).

## Key new findings

1. **Penumbra's target-config readout format confirmed from a real log** (Yaki, 21 Aug 2026, PenumbraGUI v3.0+(4), LJ6/HIOS 16 device, DA MT6789_2.bin): port `USB:0e8d:0003` → "Handshake completed" → **"SBC: true, SLA: false, DAA: true"** → upload XML DA1 to 0x00200000 → **FAILED status 7017 "Protocol Error Failed to upload XML DA1"**. Meaning: (a) the three-bit format our v0.26 BROM Test reads is exactly this format; (b) even an SLA:false device can fail at the DA1 upload stage on the newest firmware (HIOS/XOS 16 is suspected to already be patched — group discussion 23 Jul: XOS 16 cannot be flashed with AMT/Penumbra, a downgrade can).
2. **Admission of the DA's origin** (Klee, 13 Jul 2026): "Because the DA is stolen — from AMT." Fully consistent with the AMT dump → diablosat archive → GitHub mirror chain we verified.
3. **The official #163247 list has not changed since 25 Jul 2026** — no updates, no P661N addition. MT6833 remains ☑️ "Work Pova 5 Pro" only.
4. **The group's Files tab: NOTHING for us** — no MT6833 DA, no DAMT6789.bin as a file, no P55 5G firmware/ROM/recovery. The only DAs ever posted as files: DA_BR_X6871.bin.zip (431.5 KB) and DA_BR_MT6789_transsion.bin.zip (367.7 KB), both forwarded by rama982, 5 Feb 2026.
5. **The P55 5G in this group = a recurring "needs paid AMT" theme**: the AMT server is sometimes on/off specifically for the P55 5G (Neko, 22 Jun); "the phone's preloader auth is insanely expensive" (FINOXD, 3 Sep); the question "is AMT for the P55 5G safe?" (Ibnu, 11 Nov) with no conclusive answer. The only technical trace: rahlay (27 Mar) mentioned the P55 group was "developing an all-slot scatter" — with no file/result in this group.
6. FINOXD's warning (7 Jul): "if the phone has auth, try not to let it hit BROM" + "server off + auth + brick = don't cry, bro" — the hardbrick risk context for auth devices.
7. Penumbra odds and ends: the Feb 2026 release brought an "auth bypass for V6 devices" (forward XTENSEIPrjkt, 5 Feb) + a link to the DA2 "heapb8" exploit (t.me/r0rt1z2_dumpster/69). The 6 Nov log (GT 20 Pro, X6871): per-partition "Success" lines in PenumbraGUI but the phone stayed bricked — the user ended up buying AMT credits. Proof that "Success" in a GUI log is not the same as a recovered device.
8. Red state in this group is consistently = the result of locking the BL over non-stock contents (many reports), in line with our Lock BL wizard verdict.

## Consistency with our knowledge base
- "Transsion DAA on, SLA off" (Klee) = the same mechanism from the Penumbra/mtkclient RE.
- The P55 5G "can't" (Penumbra) has been said repeatedly by this group's admins & influential members (Jul–Nov 2026), without a single recorded rebuttal/success.
