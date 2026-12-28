# Completeness index

> **ARSIP — dokumen lama, sudah digantikan.** Isi di bawah adalah keadaan
> sebelum 28 Des 2026 malam dan sebagian vonisnya sudah gugur (termasuk
> Stage 0 readback dan coherent stock restore gratis: baca/tulis partisi
> DA2 hanya terdaftar sesudah sla_verify lolos, baca pra-auth membalas
> 0xC0010003). Acuan terbaru: folder `update-2026-12-29/` (STATUS.md dan
> LAPORAN-GABUNGAN.txt). Jangan kutip dokumen ini tanpa konteks koreksi itu.


Audit performed 21 December 2026 against the project workspace, after the owner asked whether *everything* was really in this repository. The first push was **not** complete: it held the seven latest reports plus synthesis docs. This index records what was then added, what lives elsewhere by design, and the few items that are genuinely missing — so the claim "everything is here" can be checked instead of trusted.

## Scope

"In scope" = research reports, verdicts, test results and raw evidence about **entering BROM, preloader/DA/auth, cert verification, and unbricking the locked P661N**, from 27 November to 21 December 2026.

Out of scope (listed below so nothing is silently dropped): app UI/design plans, build logs, tuning/overclock research, firmware binaries and partition dumps, multi-megabyte string dumps, and daily project journals that mix app development with research (already public in the AIO repository).

## Included in this repository

### Current reports (`reports/`, full English translations)
1. Web sweep for entering BROM — 21 Dec 2026
2. CVE and bug sweep — 21 Dec 2026
3. Preloader reverse engineering (dead download-keys string, force-BROM path) — 21 Dec 2026
4. Force-BROM key 1 identity (Volume Down) — 21 Dec 2026
5. Force-BROM gates — 21 Dec 2026
6. Cert2 data-hash stage + Unicorn emulation — 21 Dec 2026
7. Full-free unbrick research — 19 Dec 2026

### Synthesis (`docs/`)
Results at a glance (succeeded / failed / unproven + timeline), device and boot chain, DA/auth and tools, LK vs MCUPM, open gates and next tests, method and evidence rules, sources, and this index.

### Early research archive (`archive/early-research/`, full English translations)
Total audits (27 Nov + v1.0), hard-path research, research waves 2–6, wave-5 linecode dossier / preloader-DA / ENG brick classes, wave-6 DA-session read-only dissection and remaining-web sweep, gates after Stage 3a, DA candidate hunt, 5 Dec evening findings, Send DA and Jump DA dissections, DA Diablosat (both parts), Telegram group findings and follow-up, Republic of Root sweep, AUP v1.65 RE summary, vendor-tools RE summary.

### Bootchain bug hunt (`archive/bootchain-bug-hunt/`)
Status file plus rounds 1 and 2, translated in full. **Round 3 is missing** — see "Genuinely missing" below.

### Tool reverse engineering (`archive/tool-re/`)
Full RE reports for Penumbra, mtkclient, vendor tools and AUP v1.65, translated in full (the short summaries are in `archive/early-research/`).

### Logs, plans and test records (`archive/`)
- Preloader verification research log, 13–20 Dec 2026 (the full dated sweep log behind the cert2 verdicts)
- MTK BROM read-only rescue report, 2 Dec 2026
- Full-free short report, 19 Dec 2026
- BROM test protocol, full-flash plan, BROM offline test results
- DA2 audit and RE panel records
- LK Orange State patch README, AIO BROM PC exe contents report

### Raw evidence (`archive/raw-evidence/`)
Cert parser hunt/chain/path/callers dumps, security-library decompilation dump, DA2/SLA handler dumps, authzip DA analysis, and bootchain disassembly/hash working files. These are machine output, kept verbatim (local paths scrubbed).

## Included by link (already public in the AIO repository)

These four early files are **not duplicated here**; the originals are public in [aio-p661n-rescue](https://github.com/pstrabed-dot/aio-p661n-rescue) and are linked so the record is complete without a second copy drifting out of sync:

- Wave-5A BROM + test point — [`referensi/gel5-A-brom-testpoint.md`](https://github.com/pstrabed-dot/aio-p661n-rescue/blob/main/referensi/gel5-A-brom-testpoint.md)
- Penumbra RE summary — [`referensi/RE-PENUMBRA-RINGKAS.md`](https://github.com/pstrabed-dot/aio-p661n-rescue/blob/main/referensi/RE-PENUMBRA-RINGKAS.md) (full report is in `archive/tool-re/` here)
- Penumbra on YouTube — [`referensi/PENUMBRA-YOUTUBE.md`](https://github.com/pstrabed-dot/aio-p661n-rescue/blob/main/referensi/PENUMBRA-YOUTUBE.md)
- Linecode implementation spec — [`referensi/SPEC-LINECODE-IMPLEMENTASI.md`](https://github.com/pstrabed-dot/aio-p661n-rescue/blob/main/referensi/SPEC-LINECODE-IMPLEMENTASI.md)

Also already public there, and therefore linked rather than copied: daily project journals (27 Nov–5 Dec 2026), device logs, app source and binaries, and the binary inventory. Start at the [AIO repository root](https://github.com/pstrabed-dot/aio-p661n-rescue).

## Genuinely missing / known gaps

- **Bootchain bug-hunt round 3 report** (`LAPORAN-BUG-HUNT-3.md`, 37,767 bytes, 8 Dec 2026) exists only in the owner's GitHub Codespace; it was never copied to the workspace this audit ran on. Its verdicts are summarized in `archive/bootchain-bug-hunt/status.md`. Anyone continuing this research should retrieve it from Codespace and add it here.
- **Truncated source files.** Four early source files end mid-sentence in the originals (wave-6 remaining-web §e, Telegram group findings, Send DA dissection F3, Jump DA dissection J4). The translations preserve those endings and mark them; the missing tails do not exist in the workspace.
- **No device log of PID `0x0003` exists** — because BROM entry has never been achieved on this device in this research. That absence is the central result, not a filing gap.
- **Reference-unit Stage 0 readback** has not been run yet, so there is nothing to file. It is the top open gate in [open-gates-and-next-tests.md](open-gates-and-next-tests.md).

## Deliberately excluded

- Firmware images, partition dumps (preloader/LK/expdb), DA binaries and tool ZIPs — hashes and findings are in the reports; the binaries themselves are not redistributed here.
- Multi-megabyte string dumps and decompiler listings from tool RE (tens of MB) — the RE reports cite what matters.
- MCUPM overclock/tuning research — a different project that shares only the partition name.
- App design plans, build logs and offline test suites for the rescue app — they live with the app in the AIO repository.
- Personal data: names of private individuals, account identifiers, tokens and local filesystem paths were scrubbed from every file before publication. The bricked unit's owner is "the bricked reference unit" throughout.
