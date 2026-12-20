> **Archive note:** This is an early research report (27 November 2026), preserved as written at the time. Some verdicts here were later superseded by device tests and deeper reverse engineering. For the current status, read the [repository README](../../README.md) first.

# RESEARCH WAVE 6 — Final Sweep before the FULL RELEASE v1.0
Date: 27 Nov 2026 (night) · Principle: the absolute principle — every dead end is proven from a primary source; no "not yet tried" remains that could actually be tried from this seat.
Companion documents: [SPEC-LINECODE-IMPLEMENTASI.md](https://github.com/pstrabed-dot/aio-p661n-rescue/blob/main/referensi/SPEC-LINECODE-IMPLEMENTASI.md) · [gel6-da-session-readonly.md](wave6-da-session-readonly.md) · [gel6-sisa-web.md](wave6-remaining-web.md)

Process notes that must be on record: (1) the first draft of the Linecode SPEC was lost because an agent's writing was interrupted (status unknown) — the spec was rewritten by the parent from the code and all of its key claims were re-checked from disk; no result is treated as existing before it is verified. (2) The file `penumbra/src/AGENTS.md` is a prompt injection already detected since the Penumbra RE wave — ignored by every agent in this wave, not executed, and it did not influence a single verdict.

---

## 1. LINECODE — implementation specification finished (SPEC-LINECODE-IMPLEMENTASI.md)

The exact extraction from mtkclient + Penumbra for hw_code `0x989` is now documented per byte/command: the line-coding sequence (GET_LINE_CODING 0xA1/0x21 → SET_LINE_CODING 12 bytes → the triggering GET_DESCRIPTOR), the 0xDA register-access primitive (u32 big-endian, 2-byte LE status, 0x1A1D = cache issue), the pointer-shifting dance per operation (exact val 0xE4A5–0xE4A7 then 0xE49E…), the full trigger (read ptr_send at 0xDFE0 +8 → write the payload to 0x100A00 → write ptr_send), and the complete DA patch list for XFLASH mode.

Decisions & findings binding on the v1.0 builder:
- **Chosen payload: mtkclient's `mt6833_payload.bin`** (612 B, sha256 `92159054…`) — the one proven delivered in log #1001; Penumbra's `brom_defuse.bin` payload (878 B, sha256 `7f14688e…`) is raw code needing PENUMBRALC container packaging by `pack_kamakiri.py` before Penumbra's logic can use it — the mtkclient route is more direct for a single target.
- **The #1001 anti-rollback risk is NOT closed by local code — now measured exactly:** mtkclient's patch patches the *first* occurrence of the constant `0xC0020053`; in our `MT6833_2.bin` file that constant appears **2× in DA2 and 1× in DA1**, and the DA1 patch does not touch it at all. The spec establishes a deliberate, measured deviation: patch all occurrences in DA2 (one variable changes), DA1 untouched on the first attempt.
- **Stage 3 ladder correction (from the DA-session research, §4 below):** PGPT does not exist in DA1. Stage 3 is officially split into **3a** (DA1 runs → storage info) and **3b** (patched DA2 uploaded → PGPT/active slot). The spec has been updated.
- 6 HOLES are explicitly recorded in the spec (the trigger wValue difference 0x02FF vs 0x0200; two ways of fetching line-coding; patch-pattern age vs #1001; 0xDA error-code endianness; Android re-enumeration; DA1 sig_len taken from the DA2 region in mtkclient's code) — all become device-test variables, none filled in with guesses.

## 2. Leftovers from earlier waves — closed one by one (detail: gel6-sisa-web.md)

| Leftover | Final status | Evidence |
|---|---|---|
| (a) The @itelp555gcustomrom channel | **STUCK-WITH-EVIDENCE** | The public t.me/s preview only returns a contact stub; zero readable posts. The login route was not tried (outside the public read-only mandate). The channel's contents cannot be verified from outside — closed from this seat. |
| (b) A community member's "instal-customrom" .txt file | **CLOSED-FROM-THIS-SEAT** | The file sits in the Telegram group's files; no copy exists in the workspace (searched thoroughly) and the discussion group has no public preview. The member's own 36 notes were already retrieved verbatim in an earlier wave — the only unread thing is this .txt attachment. The only remaining route = the parent's Telegram Web session; recorded as a parent-session debt, NOT as something triable from the research seat. |
| (c) The Bugjaeger force-fastboot video at ±2:25 | **CLOSED-DEAD as a public video** | 6 YouTube query variations (EN+ID): zero matches. Technical reinforcement: Bugjaeger has no force-fastboot-from-a-dead-device function — that function belongs to Android Utility on a PC via preloader. Verdict: a non-public Telegram video file or a wrong label (Android Utility, not Bugjaeger). |
| (d) MEGA V680 [Factory/Signed] | **Metadata PROVEN; contents CLOSED-BY-DESIGN** | The Hovatek link decoded from the redirect: `mega.nz/file/BspWSS4C#…` (a single file, not a folder). MEGA's public API: size **4,409,916,421 bytes**; attributes decrypted locally from the link key: the exact name `[Hovatek] Itel Power 55 (P661N-H334IJK-T-GL-231124V680).7z`. The .7z contents (scatter/DA?) cannot be peeked at without a full 4.4 GB download — not done; package status: the most authoritative V680 factory stock source whose existence is verified, contents unverified. |
| (e) The global P55 group — unread window | **CLOSED-FROM-THIS-SEAT** | Telegram discussion groups do not publish a public preview (a platform property, consistent with the stub finding in (a)). Already covered in earlier waves: the 20–27 Nov 2026 window + pins + the community member's 36 notes + the #upv612 topic. Older windows can only be swept via the parent's Telegram Web session — a parent-session debt, same as (b). |
| (f) OTA prober — repo status | **PROVEN negative: nothing new** | The old repo's releases filtered to P661N = exactly the same 6 releases (last V631→V641, 15 May 2025); **there is no "from V660" release**; the old repo's newest release overall is 31 Oct 2025. `config-P661N.yml` is unchanged (`incremental: 250723V660`). The new repo: zero releases, configs without P661N. The prober was NOT run (per the decision: it uses the project owner's device identity). The official OTA chain still ends at **V641**. |

## 3. RED STATE — final cross-verification + an explicit CORRECTION for Brick Diagnosis

This wave's question: is a full stock flash via fastboot (two slots + super + stock vbmeta) proven to recover red state on the P661N/MT6833 from named cases?

**Answer: NOT proven. The named evidence base for Transsion MT6833 turns out to be thin — only 4 cases, all self-reports on XDA, without log/video verification, and ZERO of them recovered via a fastboot full flash:**

1. **Infinix Note 30 5G (X6711, MT6833)** — red state after relocking following a boot+super flash via fastboot; re-unlock refused (`Unlock operation is not allowed`); **recovered via AMT** by a technician. (xdaforums.com/t/…4694239)
2. **Infinix Note 30 5G (MT6833)** — the reporter claims recovery via **Android Utility force-fastboot + re-unlock** (not a full flash; SP Flash failed `0xC0060003`). Medium confidence — a reporter's claim, mechanistically plausible (lock-class red state is resolved by restoring unlock status, not by replacing partition contents). (xdaforums.com/t/…4665438)
3. **P661N (a named owner)** — red state after toggling OEM unlocking; Auth Bypass/SP Flash/Bypass Utility/MTKClient **all failed**; unresolved.
4. **P661N V660 (bomi.gg, Oct 2025)** — states it recovered, **the method is not mentioned at all**; cannot be used as evidence for anything.

The class distinction proven to be decisive: **lock-class red state** (arising after a relock/lock with contents that no longer match) has *lock status* as its enemy — the named recovery routes are AMT or re-unlocking; **vbmeta-class red state on a device that stays unlocked** is the class that can mechanistically be recovered via fastboot — and for that class, the MT6833 evidence that exists is from a non-Transsion device (Revvl 6 5G). General AVB theory may no longer be written up as P661N evidence.

**MANDATORY CORRECTION for Brick Diagnosis (v0.28 wrote red state as "only AMT is proven"):** the correct formulation has three parts —
- Red state after lock/relock: the named proven routes = **AMT** (1 case) and **re-unlock via Android Utility force-fastboot** (1 case, medium confidence). A fastboot full flash on a locked device **cannot run** (fastboot refuses writes while locked) — so "flash stock first, then lock" is *prevention*, not a *cure*.
- Red state on a device that is **still unlocked**: a two-slot full stock flash + super + stock vbmeta is the mechanistically sensible route and is what the app's wizard contains — its evidence status for the P661N: **no named case yet; labeled strong-theory, not proven**.
- An unresolved P661N red state also has its case (case 3) — the app must not promise certainty for this class.

Consequence for v1.0: the Brick Diagnosis text for red state is replaced with the three-part formulation above; the Lock BL wizard remains correct as prevention (its gates precisely prevent the lock class), and no app text may call a full flash the cure for locked red state.

## 4. Read-only DA session — specification finished (gel6-da-session-readonly.md)

- MT6833 = **XFLASH/V5** mode (mtkclient's brom_config; Penumbra picks the protocol from the DA file version). The minimal XFlash session is documented per byte: sync `0xC0` → SYNC_SIGNAL `0x434E5953` → SETUP_ENVIRONMENT + SETUP_HW_INIT_PARAMS → EMI → SET_CHECKSUM_LEVEL=0.
- **Final read-only allowlist** (from code, not memory): in DA1 — GET_CONNECTION_AGENT, GET_PACKET_LENGTH, GET_EMMC_INFO, GET_UFS_INFO, GET_EXPIRE_DATE. After DA2 — GET_PARTITION_TBL_CATA + reading PGPT/SGPT 32 KiB then parsing GPT on the host (92B header, 128B entries, CRC32 mandatory), READ_DATA/UPLOAD (per-partition reading), READ_EFUSE, the devctrl GET info family. The active slot = derived by reading the `misc`/`para` partition (suffix at offset 0x800), not a standalone opcode.
- **Explicit denylist** for the read-only feature: DOWNLOAD/FORMAT/WRITE_DATA/WRITE_EFUSE (blow)/the SET group/seccfg & rpmb lock-state (its route is read-modify-write)/the keys & key-derive extensions (device keys — forbidden by policy)/extension peek-poke. The v1.0 feature must use the **allowlist**; the denylist is only an audit net.
- peek/peek32/keys turn out not to be built-in DA commands but extensions needing an extra payload at 0x68000000, and their extension command numbers differ between tools — an additional reason the v1.0 feature does not touch them.
- 11 HOLES recorded (including: the exact version of the project owner's Transsion DA file determines XFlash-vs-XML on the Penumbra route — on the mtkclient route it is certainly XFLASH from config 0x989).

## 5. Final gap inventory for v1.0

| Item | Evidence | Risk | Verdict |
|---|---|---|---|
| Back up one's own NVRAM/NVDATA via DA (read-only) | readflash exists in both tools; the Republic of Root community demonstrates Smart Backup NVRAM as a standard step (an Itel RS4 case) | Low for backup; misuse only if cross-device restore is opened | **WORTHY OF v1.0** — backup only, conditional on a DA session; restore deferred to a separate gate; IMEI writing is not built at all; an "own device only" label is mandatory in the UI |
| Session log export (share-ready .txt) | Sessions have been persistent since v0.27 (flash-session.jsonl + History); the project owner's way of asking for help in groups = pasting logs | Very low; MEID/identity masked (last 4 digits) | **WORTHY OF v1.0** |
| Firmware version-chain info (static) | The official OTA chain V80→…→V641 + the P661N-GL fingerprint (wave 4, refreshed in §2f) | Zero (static data labeled with its date) | **WORTHY OF v1.0** as an info page |
| Firmware package match checker (dry-run strengthening) | Real verified traps: two super.img files (foreign ±4 GB vs Global ±1 GB), the small 114.5 MB fw = a version matcher, not a flash package | Low (read-only toward files) | **WORTHY OF v1.0** as a strengthening of the existing Scatter/Full Flash dry-run |
| Reading META mode info | Wave 4: the transport matches, the frame protocol is unpublished; the gate = RE of SP_META.dll | Small info value vs the getvar + BROM Test that already exist | **NOT WORTHY — parked with the reason recorded** |
| Erase the preloader to force BROM | Rejected by dossier gel5-A (one-way, destructive; the BROM door is not yet proven useful) | High | **NOT INCLUDED — the rejection stands** |
| Cross-device NVRAM restore / IMEI writing | Outside legitimate bounds | High | **NOT INCLUDED** |
| Manual terminal | Removed on the project owner's order (v0.24) | — | **Not revived** |

## 6. DEFINITIVE v1.0 TABLE OF CONTENTS (what gets built in ONE large build)

Evidence status: **[P]** device-proven (none yet — honest) · **[K]** code/offline-test proven · **[R]** research/primary-source proven · **[U]** awaiting the project owner's device test.

### A. Existing core — retained, with no claim upgrades
1. Complete fastboot flasher (Flash Partition, Commands, Erase, ADB Sideload, Force Fastboot) — [K][U]. Gate: v0.27 product verification remains.
2. One-door Full Flash (Scatter = the default recommendation; Group Method; Upgrade Firmware) — [K][U]. Per-method gates unchanged; Lock BL only accepts a Group Method session.
3. Gated UBL & Lock BL wizards (including the v0.27 ODM gate) — [K][U]. Prevention text strengthened per §3: locking is red-state prevention, not its cure.
4. Brick Diagnosis — [R], with **the red-state text replaced by the §3 three-part formulation** (this wave's correction must go in).
5. BROM Entry Guide + BROM Auto-Detect — [R][U]. The first candidate remains Volume Down alone.
6. DA & Auth Check + the known-hash database (8 entries) — [K][R].
7. Flash-session persistence + the interrupted-session card — [K][U].

### B. New in v1.0 — the BROM/DA route (from the Linecode SPEC + the DA-session spec)
8. **Read-Only BROM Test** (already exists in v0.26) — retained as the entry gate for every BROM feature. [K][U]
9. **Linecode Stage 1 — Read-Only Primitive** — [K from spec §2/§6]. Gate: this stage's code physically contains no da_write; success/failure evidence = the 0xDFE0 reading (spec §6). A "unit not vulnerable" verdict is a legitimate result.
10. **Linecode Stage 2 — Trigger** — [K from spec §3/§6]. Gate: the project owner's per-stage approval (27 Nov decision) + Stage 1 success on the same unit.
11. **Linecode Stage 3a — DA1 + Storage Info** — [K from spec §5 + the DA session]. Gate: the DA is only MT6833_2.bin hash fd05df0a…; host patching follows spec §4 including the measured anti-rollback deviation (all occurrences in DA2); commands are only the DA1 allowlist.
12. **Linecode Stage 3b — DA2 + Device Info via DA** — [K from the DA session]. Contents: PGPT (partition names/addresses/sizes), storage info, the active slot from misc. The allowlist is mandatory; the DA-session denylist applies as an audit.
13. **Experimental Send DA** (v0.27) — its position is affirmed as a rung after Stage 2, not a standalone route separate from the Linecode chain.

### C. New in v1.0 — cheap, low-risk complements
14. **NVRAM/NVDATA Backup (read-only, via DA session)** — [R][K]. Condition: a DA session from feature 11/12 is active. Backup only; no restore; own-device label.
15. **Session log export** (.txt, identity masked) — [K].
16. **Firmware version info** (the static V80→V641 chain labeled with its source date) — [R].
17. **Package match checker** in the dry-run (the two-super warning + small-fw detection) — [K][R].

### D. Deliberately NOT in v1.0 (with reasons, so it is not asked about again as "not yet tried")
Erase-preloader-to-force-BROM (rejected, destructive) · META mode (parked, protocol unpublished) · cross-device NVRAM restore & IMEI writing (outside legitimate bounds) · any DA write command on the Linecode route (a separate command gate after read-only is device-proven) · manual terminal (the project owner's order).

### v1.0 release gate (the "99%" definition applying to this build)
All A–C features pass the offline tests from their respective specs; the Diagnosis text matches the §3 correction; no feature promises PGPT in DA1; no "device-proven" claim for any write/BROM feature before the project owner's test — the per-feature status labels ([K]/[R]/[U]) appear as-is in the release document. Device proof remains the same ladder: Read-Only Test → Linecode S1 → S2 → S3a → S3b, one rung, one verdict.
