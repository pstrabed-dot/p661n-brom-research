# P661N BROM Research

> **Update 29 December 2026 — start here:** the newest verdicts live in
> [`update-2026-12-29/`](update-2026-12-29/) (STATUS.md +
> LAPORAN-GABUNGAN.txt). The `docs/` and `reports/` folders below are the
> pre-28-December archive; some of their conclusions are superseded, most
> importantly the free Stage 0 readback / coherent stock restore candidate
> (DA2 partition read/write commands only register after `sla_verify`
> passes; pre-auth reads answer `0xC0010003`). Force-BROM is classified
> **dead-conditional** (the bricked unit's own GPT has never been read),
> with a very low chance of being alive. Do not execute it.
>
> **Later on 29 December 2026:** BOOT_MISC0/USBDL_FLAG is now
> **practically dead** (RST_CON retention gate leaning failed, and
> BootROM dumps from 4 MediaTek SoCs show the permanent-disable check
> runs before the USBDL decision). New lead #1 is **TXWIN**: a proven
> unclamped USB bulk RX buffer (capacity 0x400) in this preloader,
> pre-handshake window 2500 ms, RAM layout RX 0x2759ec / EP0 0x275e1c
> / TX 0x27635c — host-controlled pre-auth write proven by layout,
> control flow plausible but unproven. A Samsung SM-A146P preloader
> (build 20261117-103315) was diffed against the P661N preloader: no
> new bounds check, that build does not carry patch ALPS11059162, and
> no post-patch MT6833 firmware is public yet. Phoenix capture on the
> bricked unit remains field priority #1, result unknown. Details:
> update-2026-12-29/STATUS.md and reports/2026-12-29/.
>
> **Brutal rounds 2–4, also 29 December 2026:** the DA2 FIFO lead
> from round 2 is dead (DMA flag = 1 pre-SLA, round-3 correction),
> leaving TXWIN as the only live pre-auth write primitive — with a
> concrete reach gap (3 code-proven packets = 0x600 vs TX pointer
> at +0x964). PMIC power-cycle via cmd 0xc7 is live, the UFS-rail
> hypothesis is weak and donor-only, LK fastboot is conditional on
> intact lk/sspm/mcupm/logo (oem dump + set_active if reached),
> new surfaces N1–N6 are conditional/dead, panel consensus for a
> free unbrick is ~1%, and web sweeps found nothing new. Raw panel
> transcripts are excluded from this repo. Reports:
> update-2026-12-29/reports/2026-12-29/brutal{2,3,4}-*.md.
>
> **Brutal round 5, BROM entry focus, also 29 December 2026:** no new
> way into BROM 0x0003 survived. Six more sibling BootROM dumps
> (10 SoCs total, zero exceptions) show permanent-disable/efuse
> lock skipping the whole UART+USBDL decision; config 0x5 is not
> the cmd-disable determinant (GFH permanent-disable is a vendor
> build choice — the local Samsung SM-A146P preloader carries
> none); no preloader or LK reset sequence parks BROM; zero public
> logs of a successful Transsion MT6833 BROM session exist, the
> closest logs are failures. The all-AI panel round did not finish
> (ping only), so the ~1% consensus remains round 4's. Phoenix on
> the bricked unit was run, failed (suspected wrong step), credit
> spent; capture/error unknown. Reports:
> update-2026-12-29/reports/2026-12-29/brutal5-*.md.
>
> **Brutal round 6, also 29 December 2026:** no new free unbrick
> survived; the ledger did not change direction. The LK-reach
> checklist is now field-ready (genuine sign: LK fastboot
> enumeration + `getvar product=p661n_h334`, `is-userspace=no`;
> one planned boot, read-only order, raw-chunk dump client
> required — misc and GPT are not in the dump allowlist,
> correcting the older synthesis). Patch watch found zero change
> (Oppo A79 21xx unindexed, Samsung A14 still EZK1, MediaTek
> bulletin still v2.1, CVE-2026-68669 still no PoC). The UFS-rail
> estimate rose to 8–18% to cmd-enabled BROM but stays
> sacrificial-donor-only (VUFS12 1.2 V sits on an MT6360-class
> sub-PMIC, unreachable via cmd 0xc7; no angle report file, the
> verdict is summarized in the round-6 synthesis). TXWIN and the
> all-AI panel did not finish this round (framework/partial
> only; raw panel6 transcripts excluded), so the ~1% consensus
> remains round 4's. Reports:
> update-2026-12-29/reports/2026-12-29/brutal6-*.md.


**Entering BootROM (BROM) on the itel P55 5G (P661N, MediaTek MT6833) — everything we tried, everything that failed, everything that worked, and everything that is still unproven.**

Built by @Evenimaycry7

Last updated: 29 December 2026

This repository is the dedicated research archive for one question:

> A bricked itel P55 5G (P661N) with a locked bootloader sits in **preloader mode, USB PID `0x2000`**, with a black screen and no fastboot. Can it be forced into **pure BootROM mode, USB PID `0x0003`**, by software alone — and if it gets there, can anything actually flash it for free?

Short answer as of 21 December 2026: **no proven software-only way to force PID `0x0003` has been found, and no free DA/auth path for this device has been verified.** But the search produced hard results along the way — including the only BROM path that exists inside the device's own preloader code, a fully mapped certificate-parser weakness, and a precise list of what is dead, what is plausible, and what single test would settle each open question. All of it is documented here, failures included, so nobody has to repeat the dead ends.

---

## The two gates

Every "just use Penumbra / mtkclient / Kamakiri" suggestion runs into the same two gates on this device:

1. **Gate 1 — entering BROM.** Penumbra, mtkclient and Kamakiri2 need the phone to already be in pure BROM (`0x0003`). A bricked P661N with a living preloader parks at preloader (`0x2000`) instead. Button combinations, crash-preloader tricks and every public CVE/bug checked so far do **not** force it down to BROM. See [reports/01](reports/01-web-sweep-entering-brom.md), [reports/02](reports/02-cve-and-bug-sweep.md) and [reports/03](reports/03-preloader-reverse-engineering.md).

2. **Gate 2 — DA/auth after BROM.** Even if BROM were reached, SBC and DAA are active (`config 0x5`), older DAs are rejected by **DA ARB**, and no private key or free auth for the itel P661N has surfaced publicly. The PenumbraGUI build we dissected ships only the stock DA with no auth. See [docs/da-auth-and-tools.md](docs/da-auth-and-tools.md).

Tools that do flash this phone today (AMT, Phoenix and similar) do **not** pass Gate 1. They work through the living preloader (`0x2000`) plus a **paid server authorization**. Their "Preloader / Brom mode" label is marketing, not PID `0x0003`. See [reports/07](reports/07-full-free-unbrick-research.md).

---

## Headline results

### Proven / working

- **Stock DA session in preloader mode works.** On both a healthy unit and the bricked reference unit: handshake OK, HW code `0x0989` (MT6833), `config 0x5` (SBC + DAA active, **SLA inactive**), stock DA accepted (checksum `0xBD76`), `JUMP_DA+0xC0`, DA1 sync, 128 GB UFS readable, Stage 3a passed. The write gate is not the main problem; the image set and the boot chain are.
- **Edited LK is accepted when the bootloader is unlocked.** A community ROM's LK patch that hides the Orange State warning ran on a real P661N and the warning disappeared. LK is *not* guarded as strictly as MCUPM. See [docs/lk-vs-mcupm.md](docs/lk-vs-mcupm.md).
- **The cert2 parser mismatch is real in code and in emulation.** Offline reverse engineering plus Unicorn emulation of the actual preloader code (build `20250106-150845`) proved the parser behavior behind the CVE-2025-20730 line: the extracted data hash can come from outside the verified TBS, and the data-hash stage (`0x24a14c`, `memcmp` at `0x24a186`) has no extra binding to the TBS. Parser behavior: high confidence. On-device acceptance of an edited MCUPM: **still unproven**. See [reports/06](reports/06-cert2-hash-data-and-emulation.md).
- **Both preloader slots carry identical parser code.** Read-only dumps of `preloader_a` and `preloader_b` (same build `20250106-150845`) differ only in a 247-byte tail block (`0x6a89c`–`0x6a993`). Every parser, verifier and extractor byte is identical.
- **Key index 1 is Volume Down**, proven from the device's own DTBO keypad map (`kpd-hw-init-map = <115 114 0 …>`), not from platform convention. See [reports/04](reports/04-force-brom-key1-identity.md).

### Failed / dead ends (do not repeat)

- **Button combinations** (Vol Up + Vol Down + USB, and variants): result is preloader `0x2000`, never `0x0003`. The preloader string `download keys are pressed` is a **dead string** with no code referencing it — there is no normal-boot button combo that forces BROM in this preloader.
- **Crash preloader → BROM**: public variants (AUP, TFM, MTK Utility style) do not drop a post-2023 Transsion MT6833 into BROM. The unit returns to preloader `0x2000`. "Crash successful" tool messages are not evidence of PID `0x0003`.
- **Kamakiri2 / Linecode from preloader**: rejected at the preloader gate. Kamakiri2 is a real, public BROM exploit — its precondition is already being in BROM.
- **Carbonara (CVE-2023-32871)**: dead on this device's DA1. `boot_to` discards the host address and forces `0x40000000`; the DA2 hash slot cannot be overwritten. Verified by local DA1 dissection.
- **Heapbait**: V6/XML only; P661N is V5. Patched November 2024.
- **Fenrir**: needs unlocked seccfg and a `bl2_ext` architecture this device does not have.
- **Kaeru**: needs a patched LK image that can be flashed and executed — useless on a locked, bricked unit, and not a BROM entry method.
- **Pesto**: a name in paid-tool feature lists; no public P661N success log.
- **CVE-2025-20730 as a brick cure**: it concerns cert2 verification and requires an already-running system with privilege. A bricked phone parked in preloader/BROM is not running the vulnerable parser as a service. It does not create BROM entry.
- **"Free" Phoenix/AMT authorization**: disproven. Transsion MTK Auth costs credits (5 credits online at last check; 0 credits only downloads firmware). AMT's Transsion auth board was offline when checked on 18 December 2026.
- **Free DA/auth/SLA/ENG packages for P661N**: none verified. The real `Tecno_Infinix_MT6833_Sec_2024_patch.bin` DA circulates only behind payment; the free "Sec 2024" package contains MT6768 material, not MT6833.
- **Test point**: no public location, photo or schematic for the P661N was found, and the hardware route is out of scope for the reference case anyway.

### Plausible but unproven

- **Force-BROM recovery inside the preloader** (VA `0x23cd80`): the only BROM path in the dump. It is not a clean entry — under a narrow set of conditions (assert/fatal handler reached, Volume Down held, USB handshake not yet successful, `is_BR_cmd_disabled` passing, a release-press timing pattern) it zeroes the first `0x800` bytes of the active preloader partition so the *next* boot parks in BROM `0x0003`. Gate-by-gate analysis says the mechanism could work, but it is **destructive and one-way**, and it trades "stuck in preloader with a working stock DA" for "stuck in BROM with no DA/auth and no proven way back". **Do not execute it** until a BROM DA/auth path is proven. See [reports/03](reports/03-preloader-reverse-engineering.md) and [reports/05](reports/05-force-brom-gates.md).
- **Coherent stock restore through the accepted stock DA** (~65–70% plausible): write one complete, coherent stock image set (≥ the V612 firmware line) to both slots through the DA session that already works, starting with a read-only Stage 0 (readback + hash of GPT, misc, expdb, seccfg, mcupm, lk, tee, vbmeta, boot on both slots; check the active slot). Preloader untouched, nvram/nvdata untouched, no Format All. This is the strongest remaining free candidate and it has never been tried in its complete form. See [reports/07](reports/07-full-free-unbrick-research.md) and [docs/open-gates-and-next-tests.md](docs/open-gates-and-next-tests.md).
- **Edited MCUPM acceptance via the cert2 parser mismatch**: parser behavior proven offline; device acceptance needs a donor-unit test with the same preloader build and a proven way back. Never test this on a sole daily-driver phone.
- **DA-side CVE clusters** (V5 DA CVEs from the February 2025 MediaTek bulletin; CVE-2026-68669; CVE-2025-20696): MT6833 is listed, but no verified PoC and no P661N result. Next step is mapping them against the local DA offline. See [reports/02](reports/02-cve-and-bug-sweep.md).

---

## Repository map

| Path | What it is |
|---|---|
| [docs/results-at-a-glance.md](docs/results-at-a-glance.md) | Every attempt in one table: succeeded, failed, unproven — plus the dated timeline |
| [docs/device-and-boot-chain.md](docs/device-and-boot-chain.md) | Device facts, firmware lines, partition/boot-chain layout that the research depends on |
| [docs/da-auth-and-tools.md](docs/da-auth-and-tools.md) | DA/auth reality: Penumbra, mtkclient, AMT, Phoenix, TFM, AUP, DA ARB, SLA |
| [docs/lk-vs-mcupm.md](docs/lk-vs-mcupm.md) | Why edited LK boots when unlocked but edited MCUPM is a different wall |
| [docs/open-gates-and-next-tests.md](docs/open-gates-and-next-tests.md) | The remaining open gates and the exact test that settles each one |
| [docs/method-and-evidence-rules.md](docs/method-and-evidence-rules.md) | How verdicts in this repo are graded, and what counts as proof |
| [docs/sources.md](docs/sources.md) | External sources cited across the reports |
| [reports/01-web-sweep-entering-brom.md](reports/01-web-sweep-entering-brom.md) | Web/community/vendor sweep for entering BROM (21 Dec 2026) |
| [reports/02-cve-and-bug-sweep.md](reports/02-cve-and-bug-sweep.md) | CVE and bug sweep, primary sources opened directly (21 Dec 2026) |
| [reports/03-preloader-reverse-engineering.md](reports/03-preloader-reverse-engineering.md) | Preloader code dissection: dead download-keys string, force-BROM recovery (21 Dec 2026) |
| [reports/04-force-brom-key1-identity.md](reports/04-force-brom-key1-identity.md) | Proving key index 1 = Volume Down from the device DTBO (21 Dec 2026) |
| [reports/05-force-brom-gates.md](reports/05-force-brom-gates.md) | Force-BROM gate-by-gate analysis and risk verdict (21 Dec 2026) |
| [reports/06-cert2-hash-data-and-emulation.md](reports/06-cert2-hash-data-and-emulation.md) | Cert2 data-hash stage mapping + Unicorn emulation of real preloader code (21 Dec 2026) |
| [reports/07-full-free-unbrick-research.md](reports/07-full-free-unbrick-research.md) | Full-free unbrick research, two independent paths / eight angles (19 Dec 2026) |
| [docs/completeness-index.md](docs/completeness-index.md) | Audit of what is in this repo, what is linked from the AIO repo, and what is genuinely missing |
| [archive/](archive/) | Everything earlier, translated in full: research waves 2–6, total audits, DA dissections, tool RE (Penumbra/mtkclient/vendor/AUP), bootchain bug hunt rounds 1–2, preloader verification log, test protocols/results, raw evidence dumps |
| [HANDOFF-PROMPT.md](HANDOFF-PROMPT.md) | Ready-to-paste prompt to continue this research with another AI without repeating dead ends |

Related project: [AIO P661N Rescue](https://github.com/pstrabed-dot/aio-p661n-rescue) — the free, open-source rescue app and PC tool built on top of this research.

---

## Safety rules that came out of this research

- Do not update firmware or flash a newer preloader on a research unit — it can close the cert2 parser hole.
- Do not flash an edited MCUPM to a sole daily-driver phone. Donor unit only, with a proven way back.
- Do not trigger force-BROM recovery until a BROM DA/auth path is proven. It destroys the active preloader header.
- A tool saying "crash successful", "Brom mode" or "reboot to fastboot success" is not proof. Proof is a USB PID in a log: `0x0003` for BROM, and a verified boot for recovery. A fully written flash that does not boot is not a recovery.
- Never Format All, and never touch nvram/nvdata/tranfs/tkv in a restore attempt.

## Contributing

Evidence beats opinion. A claim that changes a verdict here needs a log with USB VID/PID, the DA/auth used, the exact operation, and the boot result — or a byte offset / disassembly / dumpsys line for code claims. See [docs/method-and-evidence-rules.md](docs/method-and-evidence-rules.md).

## License

MIT — see [LICENSE](LICENSE). Research findings, verdicts and reports are free to reuse with attribution to @Evenimaycry7.
