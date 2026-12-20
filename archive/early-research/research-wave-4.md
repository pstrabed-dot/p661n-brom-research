> **Archive note:** This is an archived early-research report (27 November 2026), translated in full. Some verdicts here were later superseded. For the current status, see the repository [README](../../README.md).

# RESEARCH WAVE 4 — FOLLOW-UP ON WAVE 3 REMAINDER (a)
### Itel P55 5G (P661N, MT6833 / Dimensity 6080) — for the AIO P661N Brick Rescue App
Research date: 27 November 2026 · Read-only · No downloaded file was executed · No application code was changed

This wave executes the "REMAINDER (a) still excavatable" list from `RISET-GELOMBANG-3-LUAR-TELEGRAM.md`: (1) the contents of the P661N config in transsion-ota-prober, (2) the Wayback CDX API per URL, (3) the HalabTech catalog & paid/freemium DA sources — the hunt for the "Sec-2024-DA", (4) the META mode read-info protocol. Each entry: NEW fact, evidence, verdict, impact on the application.

**Important method note:** the local clone of the `transsion-ota-prober` repository was flagged by this session's runtime execution-risk check, so **no code from any repository was executed** — all code below was read as text (GitHub pages, raw files, and a read-only local copy). The procedure for running the prober is reported in full instead (see §1.4).

---

## 1. transsion-ota-prober — P661N config read, the COMPLETE official P661N OTA chain harvested

### 1.1 Correction to wave 3: the P661N lives in the OLD repository; the NEW repository has dropped it
- **New fact:** The current repository (`ramabondanp/transsion-ota-prober`, the result of the "checkota" rewrite) **no longer tracks the P661N**: the itel list in its README is only A80, A300+, P65, P70, S25/S25 Ultra, Super 26 Ultra, CITY 200 — and its `configs/` directory (100+ files) does not contain `config-P661N.yml`. The DeepWiki quoted in wave 3 is an old snapshot (±300 days).
- P661N tracking is in **`ramabondanp/transsion-ota-prober-old`** (a fork, `master` branch, created 13 Jan 2024, 112 commits, **572 releases / 573 tags**, still releasing findings for other devices up to Nov 2025). The old repository's README explicitly lists "itel P55 5G (P661N)".
- **Evidence:** https://github.com/ramabondanp/transsion-ota-prober-old · the new repository's `configs/` listing read directly from the local clone.
- **Verdict:** The official OTA source remains ALIVE, but its home is the old repository; do not quote the new repository as a P661N tracker (high confidence).

### 1.2 Contents of `configs/config-P661N.yml` — verbatim (old repository)
```yaml
oem: "Itel"
product: "P661N-GL"
device: "itel-P661N"
android_version: "13"
build_tag: "TP1A.220624.014"
incremental: "250723V660"
model: "itel P55 5G"
```
- **The stock fingerprint the prober uses:** `Itel/P661N-GL/itel-P661N:13/TP1A.220624.014/250723V660:user/release-keys` — that is, the **V660 global (GL)** build, Android 13. This means the repository's last probe position is "looking for an OTA *from* V660".
- The new repository's schema (for comparison, from `configs/config-P671L.yml` + `checkota/constants.py`, read): `oem`, `product_base`, `model`, `android_version`, `regions: {<region code>: <incremental>}`; canonical build tag per Android version (13 → `TP1A.220624.014`, matching the P661N); check-in endpoint `https://android.googleapis.com/checkin`; an OTA URL is valid only if it begins with `https://android.googleapis.com/packages/ota` (host/path allowlist enforced in code).

### 1.3 The official P661N OTA chain captured by the prober — COMPLETE (6 releases, all GL)
Harvested by scanning all 58 release pages of the old repository for tags with the P661N prefix (only 6 exist), then reading their release pages one by one:

| # | Transition (GL build) | Size | GitHub release date | Official OTA URL (Google) |
|---|---|---|---|---|
| 1 | `P661N-H334IJKL-T-GL-240516V80` → `…-240716V87` | 423.8 MB | 16 Jul 2024 | https://android.googleapis.com/packages/ota-api/package/932b93e90904411a018d5ba20e0dbb5ea4b79c5f.zip |
| 2 | `…V87` → `P661N-H334IJKLN-T-GL-240911V124` | 1,479.0 MB | 11 Sep 2024 | https://android.googleapis.com/packages/ota-api/package/3ae804af055157b660d37725998f4c1e820282a9.zip |
| 3 | `…V124` → `…-241113V437` | 326.8 MB | 14 Nov 2024 | https://android.googleapis.com/packages/ota-api/package/1c63a9fb501835d393276e5068c18bfe9d3b7ce1.zip |
| 4 | `…V437` → `…-250106V612` | 582.6 MB | 7 Jan 2025 | https://android.googleapis.com/packages/ota-api/package/1ecbbe96c3e3711427da5b7a6073fc80d00658ab.zip |
| 5 | `…V612` → `…-250312V631` | 88.5 MB | 18 Mar 2025 | https://android.googleapis.com/packages/ota-api/package/1f8fc268d788bdb2e775d9eea446a55d1eb37aeb.zip |
| 6 | `…V631` → `…-250514V641` | 99.6 MB | 15 May 2025 | https://android.googleapis.com/packages/ota-api/package/27495b27e7716e9ace3f7faea7eb19863cd53c91.zip |

- URL #6 was tested alive during the research: the server answered `302` (the normal ota-api redirect pattern to Google's delivery host). The sizes in the table are from the release pages.
- **Honest limit:** the captured chain stops at **V641 (May 2025)**. This is the history *captured by the prober*, not proof that there was no OTA after it: the full V660 package (250723) circulates through other channels, and the prober config is indeed set at V660 — but no "from V660" release was ever published by this repository. A V641→V660 OTA (if one exists) was not captured here.
- `output.txt` in the old repository turns out to be only a sample Fairphone FP3 checkin dump (reference material from the fp3_get_ota_url project) — **not** P661N data. Recorded so it is not quoted by mistake.

### 1.4 The OTA-pulling mechanism (read from the code) + how to run it (NOT run in this session)
- **Old repository (`probe.py`, 163 lines, read in full):** builds an `AndroidCheckinRequest` protobuf (gsf/checkin.proto), fills in `build.id` = fingerprint, `build.device`, a **randomly generated** IMEI/serial/MAC (`utils.functions.generateImei/generateSerial/generateMac`), `fetchSystemUpdates = 1`; the payload is gzipped and then `POST https://android.googleapis.com/checkin` with the header `content-type: application/x-protobuffer` and UA `Dalvik/2.1.0 (Linux; U; Android <ver>; <model> Build/<tag>)`. The response is parsed; the URL is taken from the `update_url` setting and the title from `update_title`. If empty: "no OTA for this build / fingerprint not recognized".
- **New repository (`checkota`):** the same flow (protobuf check-in) plus **ZIP metadata retrieval via HTTP Range** (title/size/description/security patch/build date extracted without downloading the full package), host/path allowlist validation, and Telegram notifications; safe read modes: `--dry-run` (still touches the network), `--skip-telegram`, `--gen-fp`.
- **How to run it (ready-to-use procedure, not yet executed):**
  - Old: `pip install -r requirements.txt` then `python probe.py --config configs/config-P661N.yml` (add `--fingerprint <the project owner's unit fp>` for other builds; `--download` to download the package).
  - New: the P661N must first be added as a new-schema config, then `checkota -c P661N --dry-run --skip-telegram`.
- **Why it was not run:** (1) the runtime flagged this repository's clone as an execution risk — running its code is prohibited without the project owner's explicit approval; (2) the repository's own AGENTS.md warns that a normal run can rewrite the config & send notifications; (3) the probe sends a *generated* device identity to Google check-in — a grey-area decision that must be made consciously, not run silently. Its added value is also limited: the captured history was already harvested in full in §1.3 without running anything; a run would only answer "is there an OTA > V641/V660 right now".

### 1.5 Impact on the application
- The "Official Firmware Source" feature now has **real data**: 6 official Google OTA URLs + the complete GL version chain V80→V641. The application can (a) display the official version chain and the OTA link matching the project owner's build (read from `getprop ro.build.fingerprint`/incremental), (b) warn that an incremental OTA is **not** a full-flash package and cannot be used for Full Flash Scatter, (c) use the config fingerprint (`…250723V660`) as the last GL build reference known to the prober. Official firmware curation rises in class from "random mirror links" to "verified official chain + full package mirrors".

---

## 2. Wayback Machine CDX API — ALL group file links: ZERO snapshots (archive path DEAD)

Exact CDX queries per URL (`web.archive.org/cdx/search/cdx?url=<url>&output=json&fl=timestamp,original,statuscode`), each repeated until it received a firm HTTP 200 answer:

| URL (source) | CDX result |
|---|---|
| Terabox — Flashable Firmware v80: `terabox.com/s/1j5y7hX5V8m1Nl8Jc5p5nFA` (group doc.) | `[]` — no capture |
| MediaFire R4 V53: `mediafire.com/file/cx5sgv5v8f1l0i3/R4-itel-Power-55-P661N-09.zip/file` (group doc.) | `[]` — no capture |
| MediaFire R5 V612: `mediafire.com/file/fjbf2oxdzn5q7b9/R5-itel-Power-55-P661N-17.rar/file` (group doc.) | `[]` — no capture |
| Google Drive — Flashable V612 (ID from the project owner's screenshot): `drive.google.com/file/d/1ws4U2Oi_rvGIEz_U07TNVm0IHR_G-dli/view` | `[]` — no capture |
| Google Drive — FW V660: `drive.google.com/file/d/1zoLIySqGRbi0emzfFNCtUkvTYhinZQae/view` | `[]` — no capture |
| Pixeldrain — OrangeFox R12.1: `pixeldrain.com/u/hZ3Eo9F1` (group doc.) | `[]` — no capture |

- **Provenance note:** the stored group document does not contain raw URLs; the URLs above were copied from the Telegram sweep report in the project history. One mismatch is recorded: the flashable V612 Drive ID in the sweep report version (`1ws4U2OiP7yY1Rw9q8D5nX2OqT4hP6E`) differs from the ID in the project owner's screenshot context (`1ws4U2Oi_rvGIEz_U07TNVm0IHR_G-dli`); the one queried that produced a firm `[]` is the project owner's ID version. The sweep-report ID version did not obtain a conclusive CDX answer (connection failure) — and in any case it is not a trustworthy ID.
- **Verdict:** DEAD (high confidence). Wayback does not archive any file-host download page from this list — consistent with the nature of the archive (Wayback almost never captures Terabox/MediaFire/Drive/Pixeldrain download pages, and never captures their binary files). **There is no content to be salvaged from this path; item REMAINDER-3(a).2 is CLOSED.**
- **Impact on the application:** zero — except for the certainty that if the group links die, there is no public archive backup; firmware curation must rest on active mirrors + the official OTA chain in §1.

---

## 3. HalabTech catalog & paid/freemium DA sources — the "Sec-2024-DA" as a loose file: NIL

### 3.1 HalabTech Support (support.halabtech.com) — P661N catalog = firmware + ENG ROM, NOT DA
Verified catalogued P661N/MT6833 files:
- **`Itel P661N ENG Firmware (Engineering Rom).zip`** — 2.00 GB, uploaded 2024-04-07, 397 visits / 21 downloads, premium (file id 847520). The same file is catalogued at HiUnlock Support (2024-03-16, 2.00 GB). → The P661N has an **engineering ROM** circulating in paid technician catalogs — a candidate for further research material (engineering builds are usually more permissive), but paid and its contents have never been verified by anyone in this research chain.
- Stock firmware per build (from wave 3 + the Martview case): `P661N-H334IJKL-T-GL-230911V446.zip` (4.61 GB, Oct 2023) and `P661N-H334IJKL-T-GL-240716V87.zip`. The complete build list circulating in similar premium catalogs (mobifirmware, same catalog pattern): V7, V37, V53, V80, V87, V124, V437, V641, V660, V680 (all GL), V614 (IJK), V714SMT (BASE), V311 (BASE) — all firmware packages, **not a single loose DA/auth file**.
- **HalabTech News — "ITEL P55 5G – AUTH" (Feb 2026):** an AMT *server activation service* page for the P661N: Reset FRP, Flash, Factory Reset, Fix DL Image Error, EMMC/UFS Health Check, Fix Auto Fastboot — all operations via a paid server. "AUTH" here = a service, not a file being sold/shared.

### 3.2 Other paid/freemium DA sources — new-generation DAs exist only embedded in dongle tools
- **Hydra Tool** (Jun 2025 changelog, via GSM-Forum): "DA Enhancement — DAs organized per vendor; added various Infinix/Tecno DAs for SLA1 and SLA3; SLA 5.0 beta" + "Infinix/Tecno Auth (All 2025 Latest Security) — FREE, no credits" **but only for dongle holders + PRO PACK activation**. The DA is never released as a file.
- **UMT UltimateMTK2 v1.5** (7 Sep 2024, GSM-Forum): "Infinix/Itel/Tecno V4 (2024) Preloader Exploit" covers **MT6833** — an exploit inside a dongle tool; its official notes: "Force BROM may not work on new security, use Test Point instead" and "if default DA does not work, use own DA" — confirming the DA remains a separate artifact that they do not publish.
- **UnlockTool 2025.06:** "Custom DA MT6833" — **Oppo**-specific (not Transsion).
- **DFT PRO** (via HalabTech News, Feb 2024): "Mediatek V6 protocol for preloader exploit" + "Meta mode Auth" for a list of Infinix/Tecno/Itel models — again a paid tool.
- **advancedsetting.com "MTK DA & Auth Encyclopedia 2026":** an SEO page claiming DAs for all models; its MT6833 table points to "MTK_Auth_Bypass_DA_2026" for the **Redmi Note 13 5G / Galaxy A14 5G** — generic Xiaomi/Samsung, without a single piece of Transsion evidence. **UNPROVEN CLAIM** for the P661N.
- androidmtk.com & GSM-Tutors (from wave 3): their DA catalogs stop at old models; there is no Transsion MT6833 entry.

### 3.3 Item 3 verdict
- **A "Sec-2024-DA" / a DA dated 2024+ for Transsion MT6833 as a publicly/freemium-obtainable file: verified NIL (high confidence).** What is real in the 2024–2025 generation is *exploits + DAs embedded inside paid dongle tools* (Hydra/UMT/UnlockTool/DFT) and *server auth services* (AMT/HalabTech). The only package ever seen named "Sec 2024 DA" remains Hovatek's MEGA package "Tecno Infinix Sec 2024 DA" — its contents have not been verified by eye (still REMAINDER, §5).
- **Impact on the application:** zero new paths. Conversely, it hardens the v0.26 design: the Read-Only BROM Test must not depend on a "new DA" that does not exist; and the application catalog may record the P661N ENG ROM (HalabTech/HiUnlock) as unverified paid material — with exactly that label.

---

## 4. META mode read-info protocol — a real surface, frame specification NOT public

### 4.1 What META is (from leaked/published MediaTek tool documentation)
- META is MTK's factory/diagnostic mode, separate from BROM/preloader. SN Station/SN Writer documentation (internal MediaTek slides): two operating modes — **Meta mode** (the binary META protocol; **must load NVRAM database files** — AP database + modem database) and **AT mode** (AT commands; no database; in SN Station only for feature phones). USB VCOM/UART connection, default UART baud 115200. Entry flow: phone off → tool started → cable plugged in → **the tool commands the preloader to boot the target into META** (CDC driver FAQ, flashtool.org: "the tool will automatically command the preloader to boot the handset into META Mode").
- Its port is **CDC Serial** (USB CDC ACM) — a different driver class from the BROM/preloader VCOM (flashtool.org: CDC = META/AT diagnostic; VCOM = BROM/preloader flashing).
- Two channels inside META: (a) the **binary META protocol** via `META_DLL`/`SP_META.dll` (MediaTek, proprietary) for database/NVRAM operations; (b) the **AT channel (ATCI)** — standard AT + MTK commands (e.g. the `AT+EGMR` family for IMEI: the write `AT+EGMR=1,7,"…"` is documented on XDA; the read is its query form).
- MediaTek's official API for META is the **PASTA Python APIs** (a "Confidential B" document leaked on Scribd): `boot_device(device, port, meta_console)`, `PastaContext.send_command(type, data_buffer, …)`, `get_modem_message(token, confirmation_id)` — proving its protocol is token/confirmation-framed, and remains proprietary.
- Third-party implementations almost all wrap `SP_META.dll` (e.g. the C# project "ISharpMetaMode" on the alephgsm source marketplace: an explicit `SP_META.dll` dependency); "MetaMode Native Protocol" is sold as commercial source. **No complete, open META binary frame specification was found.**

### 4.2 Read-only command classes proven to exist
From the MTK META Utility V92 feature list (a free tool, SourceForge) + the wave 3 real-device log:
- **Read Info** — what Android Utility v168 proved it could read on the P661N via META: Build ID (`P661N-H334IJKLN-T-BASE-250106V1597`), SW Ver, Chip ID MT6833, security patch, `VerifiedBootState: orange`, `Flash_locked: 0`, RNID, BT address. In the same session a *write* command was rejected: **`META_CMD_NOT_ALLOWED … since SLA is not verified`** — direct evidence that on the P661N the META read-info surface is **not gated by the same SLA** as its write commands.
- **Read NVRAM / Dump NV Regions / Read Partition (Meta) / EMMC Health Check (Meta)** — read classes registered as META features in MTK META Utility; on the P661N there is no device evidence yet for these classes (what is proven so far is only Read Info).
- TSM Tool Pro (wave 3): `Removing frp lock [META-TRN] : OK` on the P661N — a *write* operation via META that succeeded in a paid tool (in contrast to Android Utility, which was rejected; the paid tool likely carries its own authorization/meta-auth — DFT PRO does indeed advertise "Meta mode Auth" for Transsion).

### 4.3 Can an Android host do it? — "META Info" feasibility verdict
- **Transport: POSSIBLE in principle.** The META port is USB CDC ACM; our application already speaks CDC ACM to the preloader (Force Fastboot v0.23: SET_LINE_CODING 115200 8N1 + burst). There is no driver-class obstacle in Android USB host.
- **Obstacle 1 — the META entry trigger.** From an Android host, the powered-off target must be commanded into META via the preloader; that trigger command's format is part of the proprietary DLL flow (SN Writer/Maui META) and is not publicly documented. The alternative mtkclient path (`payload --metamode`) needs a DA — dead at DAA for the P661N (waves 1/3).
- **Obstacle 2 — protocol framing.** Android Utility-style Read Info is likely a mixture of AT-channel queries + META commands; the exact read-info-command ↔ frame mapping is not published. Replicating it without a specification = reverse engineering `SP_META.dll` or capturing USB traffic between a Windows tool ↔ P661N — real RE work, not web research.
- **Verdict: MEDIUM–LOW FEASIBILITY for a v1 "META Info" feature (read-info only).** The surface is real and proven on the P661N (the Martview log), its transport fits the application's capabilities, but the trigger + framing are not yet within reach of public evidence. Do not build it from speculation; the next gate is DLL/traffic RE (requiring a Windows PC + a P661N unit + a tool proven able to read its META info).
- **Impact on the application:** "META Info" remains a legitimate future idea — recorded with a clear RE gate, behind v0.25 (Full Flash Scatter) and v0.26 (Read-Only BROM Test + DA/Auth Inspector), whose evidence is already complete.

---

## 5. Wave 4 verdict summary

| REMAINDER-3(a) item | Wave 4 result | Verdict |
|---|---|---|
| 1. P661N config + OTA prober | Config read verbatim (V660 GL fingerprint); **complete official OTA chain of 6 transitions V80→V641 + Google URLs harvested**; the new repository turns out to have dropped the P661N | ALIVE — official firmware curation data; running the prober = a ready procedure, awaiting the project owner's decision |
| 2. Wayback CDX per URL | 6/6 URLs `[]` — zero snapshots | **DEAD — CLOSED** |
| 3. HalabTech & 2024+ DA | HalabTech catalog = firmware + a **2 GB ENG ROM**; new-generation DAs exist only embedded in dongle tools (Hydra/UMT/UnlockTool/DFT) | Loose 2024+ DA file: **verified NIL**; ENG ROM: unverified paid material |
| 4. META read-info | Read Info proven on the P661N & not SLA-gated like writes; protocol framing proprietary (SP_META.dll/PASTA), no open spec | META Info feasibility: **MEDIUM–LOW**, gate = DLL/traffic RE |

**Net impact:** the only real feature harvest of this wave is the **official P661N OTA chain** (§1.3) for the application's firmware curation — six verified Google URLs together with the GL version map. The rest is honest closure: the Wayback archive is dead, a loose new-generation DA does not exist, META awaits RE.

---

## UNEXCAVATED REMAINDER (updated)

### (a) Still excavatable — in exactly this way
1. **Run the prober for the project owner's unit fingerprint** (`python probe.py --fingerprint <the project owner's unit ro.build.fingerprint>` in the old repository, or a V641/V660 config) to answer the one remaining question: whether Google offers any OTA from V641/V660 today. Full procedure in §1.4. **Requires the project owner's decision**: running third-party code flagged by the runtime + sending a generated identity to Google check-in. Value: closing the OTA chain definitively.
2. **The contents of Hovatek's MEGA** (from REMAINDER-3(a).3–4, not yet done by any wave): the `P661N-H334IJK-T-GL-231124V680 [Factory/Signed]` package (thread-49811) and the **"Tecno Infinix Sec 2024 DA"** package (thread-23243) — open the MEGA download page in a browser and verify the table of contents (scatter? preloader? DA?) with one's own eyes before the "no Itel DA" verdict is raised to absolute.
3. **Transsion/MTK Discord communities** (from REMAINDER-3(a).5): not indexed by the web; requires searching inside the Discord application (browser task, public MTK/Transsion-themed servers).
4. **META protocol frame RE**: dissect `SP_META.dll` from the Maui META/SN Writer package, or capture USB traffic from an Android Utility ↔ P661N session in META — the only way to open the "META Info" gate (§4.3). Requires a Windows PC + a P661N unit.
5. **The contents of the P661N ENG ROM** (HalabTech/HiUnlock, 2 GB, paid): if the project owner ever buys it, dissect the scatter/preloader/DA inside it — an engineering build is the most plausible DA-material candidate that this research chain has never examined. Do not buy it in the name of research without the project owner's decision.

### (b) Proven dead — do not re-excavate (wave 4 additions)
1. **Wayback Machine for all group file links** (Terabox v80, MediaFire R4/R5, Drive flashable V612 & FW V660, Pixeldrain OrangeFox R12.1): the CDX API answers `[]` for all of them — zero snapshots, zero salvaged content.
2. **A loose new-generation DA file ("Sec-2024-DA") for Transsion MT6833 in public/freemium catalogs**: nil at HalabTech, androidmtk, GSM-Tutors, and in the Hydra/UMT/UnlockTool/DFT changelogs — the new generation lives only embedded in paid dongle tools or server auth services.
3. (Retained from wave 3) A public DA passing P661N auth; classic mtkclient/kamakiri on Transsion MT6833 (DAA `0x7024`/`0xc0020053`); SP Flash Tool for the P661N; official P661N kernel source; a 4PDA P55 5G thread; public official Itel/CarlCare downloads; a published P661N test point.
