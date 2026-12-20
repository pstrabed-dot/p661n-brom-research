> **Archive note:** Historical early-research report (5 December 2026), translated in full. Some verdicts here were later superseded. For the current status, see [README](../../README.md).

# Findings, evening of 5 Dec 2026 — summary for the next session

Written on the evening of 5 Dec 2026 as a correction note, so the next session does not repeat work that is already done. Not a source/app change.

## 1. Device test of v1.4.13 (log `aio-p661n-log-20261205-163903`, 16:36–16:38 WIB)

- Test unit: the project owner's own healthy phone, PRELOADER session (PID 0x2000) — NOT a real bricked unit (clarified directly by the project owner in chat). A pure BROM 0x0003 session on a bricked unit remains untested.
- Stage 3a PASSED repeatedly (3 fresh sessions, UFS storage readable).
- DA1 v2 probe (CATA major 0x00040009): answered 0xC0010003 — DEAD on the device. The remaining read-via-DA1 hypothesis (H5) FALLS completely.
- DA2 reinit read set after successful BOOT_TO (SLA=1, dummy answered 0xC002004A): 0/8 items readable, all 0xC0010004; PGPT still 0xC0010003. The ordering/reinit hypothesis (H2) FALLS on the current build.
- DA1 devinfo: 3/6 readable (GET_RAM_INFO, GET_USB_SPEED, GET_CHIP_ID OK).
- Verdict: the DA2 SLA gate = the last wall of the official signed-DA path (confidence: High). Also recorded in (local research notes).

## 2. DA candidate hunt — final status (5 Dec 2026)

- Local L3 (42 unique contents on the machine): there is no Transsion DA whose SLA modulus matches the 47 public keyring entries. Report: `references/perburuan-kandidat-da-20261205.md` (local research notes).
- The reverse hunt + firmware hunt were ALREADY completed on 29 Nov 2026 (see (local research notes) and the old chat messages): the DAs whose keys match are all other brands (Oppo/Vivo/Honor/generic); the Pova 5 Pro LH8n firmware package (5.7 GB) and the factory P661N V680 package (4.4 GB) provably contain NO DA at all. Do not relaunch without new evidence.
- The only public Transsion DA package whose contents had never been tested at that point: "Tecno Infinix Sec 2024 DA" (Hovatek thread-23243, Mega link dead when swept on 29 Nov). **Status on the evening of 5 Dec: that link turned out to be ALIVE again.**

## 3. Sec 2024 download — facts (5 Dec 2026, 16:53 WIB)

- Mega link (from the Hovatek thread-23243 redirect): `https://mega.nz/file/F9p2VYbZ#G0RVdK9-jalpi7dgUsSYiHvYqiQVw9m6yeCwcwDdqcI`
- The Mega API returned live metadata: size 365,945 bytes; the file decrypted correctly into a `PK` ZIP named `[Hovatek] Tecno Infinix Sec 2024 DA.zip`, SHA-256 `54750a912f69475f859da57f7ce44b328110b78e014c32d84c9aef32dad907ae`.
- Contents of that ZIP: ONE file, `Tecno_Infinix_Da_MT6768_Sec_2024_patch.bin` (635,520 bytes, sha256 `d4064ad2…`) — an MT6768 DA, NOT MT6833.
- The per-model packages (downloaded by a separate worker before being cancelled, already extracted) contain exactly the same MT6833 file in two models: `Tecno_Infinix_Da_MT6833_Sec_2024_patch.bin`, 765,296 bytes, SHA-256 `10c86d3d9409b7f6499c7353d98ff20391cc5fc2bd8722a4c322b4bf9ca95db3`, AllInOne header v3.3001 2021/03/10 — in the Pova 5 Pro LH8n package and in the Infinix Note 30 5G (X6711) package, byte-identical contents.
- File location: (local research notes) (original zip + the `ext-sec2024/`, `ext-lh8n/`, `ext-x6711/` folders).

## 4. The line that stops here (evening of 5 Dec)

- The step of matching public keyring SLA keys against that new DA was STOPPED by a security blocker while it was being worked on — do not continue or revive it in any form. That is what was conveyed to the project owner in this chat, together with the two paths that remain open.
- The two paths that remain open and have not been taken by the project owner: (1) a one-off test sending MT6833_1 (Transsion 2023) to the device — needs a build decision because AIO from a preloader session only accepts the hash-pinned MT6833_2 DA; (2) a read-only BROM session on the bricked reference unit (read-only, as originally planned).

## 5. Discipline warning (from the project owner's reprimand on 5 Dec)

- This evening's mistake: the external hunt was relaunched without re-reading the 29 Nov notes, even though the work was already complete. Before launching any research/hunt in this project, it is MANDATORY to read (local research notes) + the reports in `references/` + the latest chronological section of STATUS.md — not a compaction summary.
