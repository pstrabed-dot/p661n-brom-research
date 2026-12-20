> **Archive note:** This is an archived early-research report (27 November 2026), translated in full. Some verdicts here were later superseded. For the current status, see the repository [README](../../README.md).

# RESEARCH WAVE 3 — SOURCES OUTSIDE TELEGRAM
### Itel P55 5G (P661N, MT6833 / Dimensity 6080) — for the AIO P661N Brick Rescue App
Research date: 27 November 2026 · Read-only · No downloaded file was executed · No application code was changed

This document complements `TEMUAN-GRUP-TELEGRAM-27NOV2026.md` (the group wave) and `RISET-JALUR-SULIT-27NOV2026.md` (wave 1). Wave 3's territory = all public sources outside Telegram that had not yet been touched: GitHub in full, RU/EN forums, firmware/technician sites, web archives, official sources, multilingual variants, and MT6833 sibling devices. Each entry: NEW fact, evidence (link), verdict, impact on the application. Confidence level is stated per claim.

---

## 1. GitHub — full code search

### 1.1 `ramabondanp/transsion-ota-prober` — NEW OFFICIAL FIRMWARE SOURCE (ALIVE)
- **New fact:** There is an open-source tool that actively tracks the **itel P55 5G P661N** via `configs/config-P661N.yml`. This tool pulls official OTA links from Google's servers using a stock *device fingerprint* (the GOTA checkin mechanism). Its old fork (`transsion-ota-prober-old`) has **572 releases** — meaning the P661N OTA history is recorded at length. A limitation acknowledged in the README: generally only *incremental* OTAs, except for large version jumps (major upgrades), which can be full packages.
- **Evidence:** https://github.com/ramabondanp/transsion-ota-prober-old (repository page read directly; DeepWiki confirms the P661N config).
- **Verdict:** ALIVE, the cleanest official firmware source found in any wave (high confidence that the repository and the P661N config exist; the exact contents of `config-P661N.yml` have not yet been read line by line — see REMAINDER).
- **Impact on the application:** Candidate "Official Firmware Source" feature: the application can suggest/verify the firmware version from the device fingerprint (`getprop`) and direct the project owner to the official OTA package, not a random mirror. An incremental OTA ≠ a full-flash package, so this complements firmware curation rather than replacing a complete stock package.

### 1.2 P661N device tree / kernel / recovery on GitHub — NOTHING new
- Searching `site:github.com P661N` produces mostly noise (game ports, unrelated issues). The only relevant development repository besides the already-known ones (Ikanbandengultra — wave 2 territory) is the OTA prober above.
- The **Transsion-Dev** organization on GitHub contains only Tecno/Infinix repositories (CK8n, X6739, KJ7) — **not a single Itel/P661N repository**.
- A distant sibling: `Star-caorui/lineageos-gold` (Xiaomi "gold", MT6833) — its installer writes tee/modem + 7 other partitions and does not touch preloader/lk. Pattern reference only, not for the P661N.
- **Verdict:** DEAD for the hope of an "official/community P661N device tree on GitHub beyond what is already known" (high confidence).

---

## 2. RU/EN forums

### 2.1 4PDA — NO P55 5G thread (DEAD for this device)
- Three Russian-language searches (`прошивка`, `разблокировка`, site query) only found threads for the **itel P55 (4G, Unisoc T606)** and **itel P55+** on 4PDA — completely different devices.
- **Evidence:** https://4pda.to/forum/index.php?showtopic=1083563 (P55 4G), https://4pda.to/forum/index.php?showtopic=1083565 (P55+).
- **Verdict:** DEAD. The RU community does not discuss the P661N; there is no RU-version test point / DA / scatter to harvest.

### 2.2 Hovatek thread-49811 — FACTORY/SIGNED V680 firmware, but its instructions are a WRONG TEMPLATE
- **New fact:** Hovatek hosts a MEGA link for **`P661N-H334IJK-T-GL-231124V680 [Factory / Signed]`** — a signed factory package, the most authoritative stock package candidate for the Full Flash path.
- **Misinformation warning:** The same page contains **Unisoc** template flashing instructions (".pac format", Spreadtrum Research Download) that contradict its own spec table (Dimensity 6080). Those instructions are template garbage — never quote them to the project owner.
- **Evidence:** https://www.hovatek.com/forum/thread-49811.html (read directly); also listed in Hovatek's Itel firmware map (thread-20114).
- **Verdict:** ALIVE as a source for the V680 factory/signed package (medium-high confidence; the MEGA contents were not opened). Its instructions are DEAD/misleading.
- **Impact on the application:** The V680 factory/signed package = a reference package candidate for validating Full Flash Scatter (an authoritative partition list), complementing the package the project owner already has.

### 2.3 Hovatek — secure-boot DA list & old speculation
- Hovatek's Tecno DA thread lists a **"Tecno Infinix Sec 2024 DA"** package (MEGA), but there is **no Itel P661N-specific DA** in any indexed secure-boot DA list.
- Thread-46238 (Oct 2023): Hovatek staff speculated that MTK flashing "should be possible if it enters BROM" — **never confirmed** by anyone to this day.
- **Evidence:** https://www.hovatek.com/forum/thread-23243.html
- **Verdict:** Consistent with wave 1: a public DA that passes P661N auth = DEAD (high confidence).

### 2.4 Martview-Forum — a real P661N META-mode log (NEW NUANCE: META ≠ BROM)
- **New facts from a real device log** (Android Utility v168, thread "IMEI Repair Successfully Done", 11 Mar 2025):
  - The device was read in META mode: Build ID `P661N-H334IJKLN-T-BASE-250106V1597`, security patch 2025-01-05, `VerifiedBootState orange`, `Flash_locked 0`.
  - Key line: **`META_CMD_NOT_ALLOWED … since SLA is not verified`** — the META command was rejected because SLA had not been verified; the tool then performed "Auth disable" in the META context and the IMEI write was reported complete.
  - Another participant: downgraded using `P661N-H334IJKL-T-GL-240716V87.zip` from **HalabTech**; after the IMEI was written, calls/USSD failed until the firmware was updated to the latest version.
  - The forum also confirms: the free Android Utility **cannot** flash stock P661N firmware; the stock path remains paid tools (UAT Pro / UnlockTool).
- **Evidence:** https://www.martview-forum.com/threads/tecno-p55-5g-p661n-imei-repair-successfully-done-by-android-utility-v168-00-6688.132280/
- **Verdict:** Partially ALIVE — the META mode surface is real and some of its commands can be opened by certain tools, but this is **not** a flash/BROM path and does not penetrate SLA for flashing. Do not conflate them.
- **Impact on the application:** META mode is worth recording as a future read-info diagnostic surface (read info is proven to work), but its write commands are SLA-gated — out of the application's reach without a server auth.

### 2.5 XDA — one additional thread, no new method
- Thread `i-want-a-vbmeta-img-and-boot-img-for-itel-p55-5g.4737042`: a poster on build V124 asking for boot/vbmeta for root; a reply claims to have the files + an "English preloader". No DA/auth/test point.
- **Verdict:** NIL new methods. XDA for the P661N remains thin (the weeks-long brick thread with no solution from wave 1 remains the most honest picture).

### 2.6 PHCorner (Philippines) — cross-community echo
- A PHCorner thread (17 Jan 2025) republishes UBL + disable-vbmeta steps identical to Rose's notes in the Telegram group. **Independent confirmation that the group method is the globally circulating method** — not a different second method.

### 2.7 GSM-Hosting / Reddit / unrom — NIL
- A direct search of `forum.gsmhosting.com P661N`: no P661N thread appears (results dominated by other sites). The GSM-Forum from wave 1 (announcement of an MT6833 preloader exploit inside the paid UMT) remains the only GSM-* signal.
- Reddit: no indexed P661N bootloader/unbrick community content.
- unrom.com: the itel P55 5G (itel-P661N) is recorded with **0 ROMs** — an empty ROM compatibility database for this device.

---

## 3. Firmware & technician sites — verifying DA/auth claims

### 3.1 All the big firmware sites sell the same packages, ZERO DA/auth
Read/examined: filefirmware.com, en.flash-files.net, firmwarefile.com, flashfilefirmware.com, mobifirmware, shakeelfile.com, RepairMyMobile (premium), romprovider.com.
- The circulating packages are identical: V124 (5.24 GB), V437, V612, V660; flash-files.net also lists builds V446, V614, V641, V675, V677, V680, V714.
- All of them write the generic boilerplate "flash with SP Flash Tool" — **a claim already proven wrong for the P661N** (group wave: SP Flash is dead; wave 1: auth is mandatory). Not one of these sites provides or proves a P661N DA/auth.
- **Verdict:** The implicit claim "SP Flash Tool can do it" = an UNPROVEN CLAIM that contradicts strong evidence. These sites are only useful as stock package mirrors.
- romprovider states it plainly: official flashing requires an **Official Service Account + Transsion Flash Tool**; UBL devices can use fastboot enhance. This is a third-party admission in line with all findings.

### 3.2 Public "All in One" DA packages stop at old models
- GSM-Tutors "All in One MTK Secure Boot DA & Auth Pack v1.0": its Itel list contains only old models (A15, A45, A62, P13, P32…). **No P661N.**
- The androidmtk.com files catalog (DA/Auth/CERT/preloader/FRP): no P661N-specific DA entry found.
- **Evidence:** https://forum.gsmtutors.com/viewtopic.php?t=973 · https://androidmtk.com/category/files
- **Verdict:** Strengthens wave 1 — the public DA supply chain never reached the P661N generation (high confidence).

### 3.3 Paid tools add P661N support — still paid, still server/dongle
- **Octoplus FRP Tool v3.0.0** (Spanish-language source, gsmserver.es): adds **FRP removal for the Itel P55 5G (P661N)**. Paid dongle, FRP scope only.
  Evidence: https://gsmserver.es/updates/octoplus-frp-tool-v-3-0-0-is-out/
- **TSM Tool Pro**: an official FB log shows a P661N (patch 2024-09-05) succeeding at `Removing frp lock [META-TRN] : OK` + factory reset via META. Paid.
- **GetDroidTips** "Unbrick Any MediaTek Without Auth File": a generic guide based on the old kamakiri bypass; its supported SoC list stops at the generation before MT6833 — **does not apply to the P661N** (recorded so it is not quoted as hope).
- **Verdict:** The paid ecosystem is alive and growing, but none of it turns into a free/application path. Consistent pattern: META/FRP works, full BROM flashing remains server-auth.

### 3.4 The last hardware path: UFS chip-off ("congkel UFS")
- FB technician **Alifa Flasher** repaired a bootlooping P55 5G by **removing & directly flashing the UFS chip** (chip-off). Hazetech disassembled a P661N unit for TSM service.
- An Instagram photo (Dec 2024) shows a P55 5G stuck on a **"Download error"** screen (DL image error) — a real download-failure mode on this device.
- **Verdict:** ALIVE as a technician's last resort (hardware, out of reach of any Android application). Worth stating honestly in the application/documentation as the "absolute limit of the software path".

### 3.5 HalabTech — paid technician catalog
- Hosts `P661N-H334IJKL-T-GL-230911V446.zip` (4.61 GB, Oct 2023) and is the source of the V87 firmware used in the Martview case. Paid catalog; no public DA.

---

## 4. Web archives (Wayback Machine / archive.org)

- A snapshot search for the **Terabox flashable v80** link (from the Telegram group) and the old MediaFire links (R4 V53 / R5 V612): **no indexed/found snapshot via web search** in this wave.
- **Verdict:** UNPROVEN either way — not "dead". A further excavation path (direct CDX API query per URL) is recorded in REMAINDER (a); the original Terabox URL itself is in the group document and must not be guessed/reconstructed.

---

## 5. Official sources — documented absence

### 5.1 Official P661N kernel source: NEVER RELEASED (DEAD, strongly sourced)
- DeepWiki's "Bootloader Unlock Wall of Shame" (zenfyrdev) documents: Itel unlock requires an **Itel ID + a ±2-week waiting period**; Itel used to allow unlock without online verification; and **all Transsion brands fail to release kernel source (GPL violation)** — Itel is named explicitly. An LKML post (Jun 2026) discusses Transsion's GPL violations and Google's refusal to enforce them.
- **Verdict:** DEAD (high confidence). There is no Transsion/Itel open-source site providing P661N source. This also closes the hope of "building recovery/kernel from official source".

### 5.2 CarlCare / official Itel
- The official CarlCare page ("How to flash or root itel phone", carlcare.com): the official position = flashing is official service-center work (free under warranty, paid otherwise); the project owner is **not** given public firmware/DA/tool downloads.
  Evidence: https://carlcare.com/gh/tips-detail/how-to-flash-itel-phone/
- **Verdict:** The public official path for self-unbricking = DEAD as a matter of policy. Paid CarlCare (already recorded in the group) is the only official face of the BROM path.

---

## 6. MT6833 sibling devices — evidence hardening the mtkclient verdict

### 6.1 Tecno Pova 5 Pro (MT6833) in mtkclient — dies at DAA, with exact error codes
- GitHub discussion bkerler/mtkclient #1001: a hard-bricked Pova 5 Pro is detected in BROM by mtkclient; target config reads **SBC=True, SLA=False, DAA=True**; writing preloader fails: **`DA version Anti-Rollback error (0xc0020053)`**.
- A Hovatek Pova 5 Pro case: `python mtk.py payload` (kamakiri-style DA crash) ends in **`DAA_SIG_VERIFY_FAILED (0x7024)`**.
- **Evidence:** https://github.com/bkerler/mtkclient/discussions/1001 · https://www.hovatek.com/forum/thread-47392-post-243986.html
- **Verdict:** On the same SoC and the same sibling brand, the classic mtkclient DA path dies at DAA signature verification — not at the initial handshake. This **hardens** the wave 1 verdict (classic mtkclient DEAD for the P661N, high confidence).
- **Honest note:** configuration flags differ between brands (Tecno reads SLA=False; the P661N group reports an SLA challenge since the v80 update). So the P661N's own flag values can only be confirmed by the **read-only BROM test on the device** that is already planned (feature v0.26) — the expected error codes if it fails: 0x7024 / 0xc0020053.

---

## 7. Wave 3 verdict summary

| Path / source | Verdict | Confidence |
|---|---|---|
| transsion-ota-prober (official OTA via fingerprint) | ALIVE — new firmware curation source | High (config contents not yet read) |
| Public DA/auth passing P661N (all sites & DA packages) | DEAD | High |
| Classic mtkclient on Transsion MT6833 | DEAD at DAA (0x7024 / 0xc0020053) | High |
| 4PDA for the P55 5G | DEAD (only P55 4G Unisoc) | High |
| Official P661N kernel source | DEAD (GPL unfulfilled, documented) | High |
| Public CarlCare (firmware/DA downloads) | DEAD as a matter of policy | High |
| Hovatek V680 factory/signed (MEGA) | ALIVE as a package source | Medium–high |
| META mode (read info; some commands) | Partially ALIVE, writes SLA-gated | Medium–high |
| Paid tools (Octoplus FRP, TSM META, UMT, AMT) | ALIVE but paid/server | High |
| UFS chip-off | ALIVE, hardware, outside the application | Medium |
| "SP Flash Tool" instructions on firmware sites | MISLEADING CLAIM (generic template) | High |
| Wayback for Terabox v80 | UNPROVEN | — |

**Net impact on the application:** no new free BROM path was found anywhere on the public web outside Telegram — what changed is (1) one additional official firmware source (the OTA prober), (2) one V680 factory/signed package for scatter reference, (3) the DAA error codes now known exactly, to be read by the v0.26 Read-Only BROM Test, and (4) certainty that the META surface is read-info only. The feature priorities from wave 1 **do not change**: Full Flash Scatter (v0.25) and Read-Only BROM Test + DA/Auth Inspector (v0.26) remain the correct queue.

---

## UNEXCAVATED REMAINDER

### (a) Still excavatable — in exactly this way
1. **The contents of `configs/config-P661N.yml`** in the transsion-ota-prober repository (fingerprint + tracked version history) — open its file page on GitHub; then **run the prober with the fingerprint from the project owner's phone** (`adb getprop ro.build.fingerprint`, read-only) to harvest the official OTA URL that actually applies to the project owner's unit.
2. **Wayback CDX API per exact URL**: query `web.archive.org/cdx/search/cdx?url=<Terabox v80 URL from the group document>&output=json` and the same for the MediaFire R4/R5 links — the URLs must be copied from the group document, not guessed. Requires a direct browser/API session.
3. **The contents of Hovatek's MEGA** (thread-49811) and the neighboring thread **49816** from Hovatek's Itel firmware map, which has not been opened — verify the package's table of contents (scatter? preloader? DA?) via the MEGA download page in a browser.
4. **The contents of the MEGA "Tecno Infinix Sec 2024 DA"** (Hovatek thread-23243) — confirm with one's own eyes that there is no Itel/P661N entry in it before the "does not exist" verdict is raised from high confidence to absolute.
5. **Discord** — Transsion/Itel communities on Discord are not indexed by web search engines; excavation requires searching inside the Discord application (browser task, joining public MTK/Transsion-themed servers). Public WhatsApp: the same, only invite links circulating in the Telegram group (Telegram wave territory).
6. **The complete HalabTech & firmwareworld catalogs** (paid/premium): their complete P661N build lists have not been harvested; only to confirm there is no engineering/userdebug build besides the V680 userdebug already recorded in wave 1 (romprovider).
7. **The META read-info surface**: whether the META read-info commands proven to work in Martview/TSM can be replicated by the application via USB serial (without SLA-gated write commands) — protocol research, not yet tested.

### (b) Proven dead — do not re-excavate
1. A public DA that passes P661N auth — nil at Hovatek, GSM-Tutors, androidmtk, all firmware sites, and all-in-one DA packages; consistent with XDA & the group.
2. Classic mtkclient/kamakiri on Transsion MT6833 — dies at DAA (`0x7024`, `0xc0020053`) on a same-SoC sibling device.
3. SP Flash Tool for the P661N — refuted by the group, technicians, and romprovider; firmware-site boilerplate is a wrong generic template.
4. Official P661N kernel source from Transsion/Itel — never released; GPL violation documented.
5. A 4PDA thread for the P55 5G — does not exist; only the P55 4G (Unisoc) exists.
6. Public official firmware/DA downloads from Itel/CarlCare — official policy directs to service centers.
7. A published P661N test point — still not found in any wave 3 source (web, RU/EN forums, technician sites); its status is "never published anywhere publicly reachable", not "does not physically exist".
