> **Archive note:** This is an early-research report, preserved as written at the time. Some verdicts here were later corrected or superseded. For the current status, see the [repository README](../../README.md).

# RESEARCH WAVE 6 — REMAINING WEB RESEARCH (CLOSING THE OLD QUEUE)
### Itel P55 5G (P661N, MT6833 / Dimensity 6080) — for the AIO P661N Brick Rescue App
Access date for all sources: **27 November 2026** (approx. 21.03–21.10 WIB) · Read-only · The prober was NOT run · No firmware was downloaded · No login route was attempted

This wave closes five remaining queue items from waves 3–4: (a) the latest status of transsion-ota-prober, (b) named evidence of RED STATE on Transsion MT6833, (c) the Telegram channel @itelp555gcustomrom, (d) the contents of the Hovatek MEGA V680 package, (e) the Bugjaeger force-fastboot video of approx. 2:25. Each item ends with a status: **PROVEN** / **CLOSED-DEAD** / **DEAD-END-WITH-EVIDENCE**.

---

## (a) OTA PROBER — no "from V660" release, no new P661N entry — **PROVEN (negative)**

Checked on the night of 27 Nov 2026 via three independent routes (the public GitHub API, the GitHub releases page with the `?q=P661N` filter, and the raw config file):

1. **Old repo `ramabondanp/transsion-ota-prober-old`:**
   - The P661N-filtered releases page (https://github.com/ramabondanp/transsion-ota-prober-old/releases?q=P661N) shows **exactly the same 6 P661N releases** harvested in Wave 4 — the last of them is the V631 → **V641** transition (15 May 2025). **There is no "from V660" release and no seventh P661N release.**
   - The repo's newest release overall (API `releases?per_page=15`, descending order) is dated **31 October 2025** (devices X6861/X6838/etc.) — meaning the old repo **has published no release at all since 31 Oct 2025**, so there is also nothing new "since the afternoon of 27 Nov".
   - `configs/config-P661N.yml` was re-read raw (raw.githubusercontent.com, 27 Nov 2026): **unchanged** — `incremental: "250723V660"`, `product: "P661N-GL"` — the probe position is still "looking for an OTA from V660", exactly as in Wave 4.
2. **New repo `ramabondanp/transsion-ota-prober`:**
   - Its releases page (https://github.com/ramabondanp/transsion-ota-prober/releases) answers: **"There aren't any releases here"** — the new repo indeed does not use GitHub Releases at all.
   - The new repo's `configs/` directory (contents API) still **contains no P661N entry** (the P661N filter result = `[]`), consistent with Wave 4.
3. **Method note:** the public GitHub API several times answered `API rate limit exceeded` (the shared-IP anonymous quota was exhausted) for the commits endpoint — so the verdict above rests on the releases endpoint that did read successfully + the filtered releases HTML page + the raw config, three mutually reinforcing sources. The prober was **not run** (per the task instruction).

**Verdict (a): PROVEN — the state is unchanged since Wave 4.** The captured OTA chain still stops at V641; the config still points at V660; there is no new P661N release/entry as of 27 Nov 2026. Impact on the app: zero changes — the curated official-firmware data of Wave 4 §1.3 remains the latest.

---

## (b) RED STATE on Transsion MT6833 — named evidence: 4 cases, ZERO recovered via a fastboot full flash — **PROVEN (with a nuance correction for Brick Diagnosis v0.28)**

The question tested: is there a **named** case of a Transsion MT6833 device (P661N / Infinix Note 30 5G / peer Tecno) that hit RED STATE and then **recovered via a stock full flash over fastboot** (both slots + super + stock vbmeta)? **Answer: not a single one was found.** What was found is the opposite pattern, plus a second recovery route that is neither AMT nor a full flash.

### Case 1 — Infinix Note 30 5G (X6711, MT6833) — recovered via AMT, fastboot PROVEN dead
- **Source:** XDA thread-4694239, OP **C4huz_0**, Sep 2024 — https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/
- **Cause:** root → unroot by flashing `boot.img` + `super.img` via fastboot (following a YouTube video on flashing stock via fastboot) → **relock the bootloader** → RED STATE + bootloop.
- **Why fastboot could not help:** fastboot could still be entered, but the device was in a **locked** state — the unlock command was rejected: `FAILED (remote: 'Unlock operation is not allowed')`. Any flashing from fastboot was impossible. An unlock attempt via mtkclient was discussed at length in the thread (moderator alecxs: *"red state is caused by locked bootloader. if you unlock it, it's gone"*) but produced no reported result.
- **Final outcome:** the OP edited their post: *"@TechySkills — He is the one who helps. Unbrick my device. He helped me with the AMT tool."* → **recovered via AMT** (a paid server-auth tool), not fastboot.

### Case 2 — Infinix Note 30 5G (MT6833) — claimed recovery via FORCE-FASTBOOT + RE-UNLOCK (not a full flash)
- **Source:** XDA thread-4665438, OP **SnowwyXD**, Apr 2024 — https://xdaforums.com/t/my-phone-is-brick-after-relocking-the-bootloader.4665438/
- **Cause:** relock the bootloader (after having run a custom ROM/root, then returning to the stock ROM for a security-patch update) → RED STATE, bootloop every 5 seconds, buttons could not enter fastboot/recovery, USB kept reconfiguring.
- **What failed:** SP Flash Tool — `STATUS_BROM_CMD_SEND_DA_FAIL (0xC0060003)`.
- **Final outcome (the OP's claim in their first post, as edited):** *"NOW I CAN FIX IT WITH 'ANDROID UTILITY FORCE TO FASTBOOT MODE AND UNLOCK BOOTLOADER AGAIN'"* — that is: the device was forced into fastboot from preloader mode by Android Utility (PC), then the **bootloader was unlocked again**; the red state disappeared because its cause was indeed the lock status over partitions that failed verification. **No full flash was performed.**
- **Evidence class:** one person's self-report, with no log/screenshot of the final result on the page that could be read — confidence **medium**. But the mechanism is coherent with the moderator's statement in Case 1 (this kind of red state = a function of lock status; re-unlocking removes it).

### Case 3 — itel P55 5G (P661N) — RED STATE, all free tools FAILED, unresolved in the thread
- **Source:** a comment by a commenter in XDA thread-4694239 (the same thread as Case 1).
- **Cause:** accidentally **re-enabling OEM unlocking** in Developer Settings (and being unable to turn it off again) → after a restart: RED STATE.
- **What was tried and all failed:** MTK Auth Bypass Tool, SP Flash Tool, MTK Bypass Utility, MTKClient — *"All of them can't fix."* Weeks without a solution in the thread; no report of a fastboot full flash (the device was locked, so that route could not even be attempted).
- **Final outcome:** unresolved in the sources that could be read.

### Case 4 — itel P55 5G (P661N, build V660) — RED STATE reported recovered, METHOD NOT STATED
- **Source:** XDA, a thread by **bomi.gg**, 29 Oct 2025, **0 replies** — title: *"I want to root my itel P55 5G (P661N-H334IJKLN-T-GL-250723V660) again after it got a red state"* (indexed at https://xdaforums.com/tags/red-state/ ; the direct thread URL was not captured by the search results — only the tag/listing page quoting it).
- **Cause:** **turning OEM unlocking off while the device was in a rooted state** → hard-brick red state.
- **Final outcome:** the OP stated their device *"got it back fixed"* and was stable (no sign of a DL image fail) — **but did not mention the method at all**, and not a single reply asked about/confirmed it.
- **Evidence class:** the thinnest — one self-report, no method, no witness. This is the only P661N red-state case that "recovered" outside AMT, and it **cannot be used** to conclude any route.

### Supporting cases (outside MT6833, pattern only — NOT counted as MT6833 evidence)
- **Tecno Camon 20 (CK6, MT6768)** — XDA, sdsboot, Jun 2024: red state + bootloop, locked fastboot could not unlock, SP Flash blocked by SLA/DAA, unlock via mtkclient failed. Identical pattern, different SoC.
- **MTK Revvl 6 5G (MT6833, T-Mobile — not Transsion)** — Hovatek thread-31664, user NinjaAdmin: dm-verity/red state fixed with `fastboot oem cdms` + flashing vbmeta `--disable-verity --disable-verification`. **Its context differs decisively:** that device could boot to ADB/fastboot in an **unlocked** state — this is the "red state due to vbmeta on an unlocked device" class, not the relock class.

### Distinguishing two red-state classes (answer to the task's sub-question)
- **Class A — red state due to lock status (relock / OEM-unlock turned off over modified partitions):** the real enemy is the **lock**, not the partition contents. The documented named recoveries: (i) **AMT** (Case 1), (ii) **force-fastboot + re-unlock** (Case 2, medium confidence). A fastboot full flash has **never** been the way out in this class because flashing is rejected while locked.
- **Class B — red state/verity due to vbmeta on a device that is STILL unlocked:** can recover via fastboot (flash stock vbmeta / disable-verification) — but its named MT6833 evidence comes from a non-Transsion device (Revvl 6 5G); for Transsion MT6833 no named Class B case separate from Class A was found.
- **Class C — red state resolved via BROM/signed DA (SP Flash/AMT):** Case 1 (AMT) is the only named BROM resolution on Transsion MT6833; SP Flash is in fact recorded as **failing** in Case 2 (`0xC0060003`) and Case 3 — consistent with all previous waves (public DAs are dead at DAA).

### Verdict (b) & correction for Brick Diagnosis v0.28
- **How thin the evidence is — stated explicitly:** the total named evidence base for Transsion MT6833 red state across the reachable web = **4 cases** (2× Infinix Note 30 5G, 2× P661N), all **self-reports on one forum (XDA)**, without a single tool log, process video, or third-party verification. There is no case from Hovatek/GSMForum/technician blogs/YouTube meeting the "named + exact flash sequence + final outcome" requirement for this device.
- **The v0.28 claim "red state can only be fixed by AMT" — its direction is RIGHT but it is too absolute.** The evidence-supported correction: (1) there is not a single Transsion MT6833 red-state case that recovered via a **fastboot full flash** — that part is safe to keep, and is even strengthened (in Case 1, fastboot flashing was the *cause* of the relock trap); (2) but there is **one named second route**: force-fastboot from preloader + **re-unlock** (Case 2) for lock-class red state — directly relevant to our app's Force Fastboot feature; (3) there is one P661N case that recovered by a method **not disclosed** (Case 4), so the word "only" should be replaced: *"red state (lock class) is proven to recover via AMT; one report claims recovery via force-fastboot + re-unlock; it has never been proven to recover via a fastboot full flash."*

---

## (c) The @itelp555gcustomrom channel — public preview DOES NOT EXIST — **DEAD-END-WITH-EVIDENCE**

- URL tried (27 Nov 2026): https://t.me/s/itelp555gcustomrom — Telegram's official web-preview endpoint.
- **What the page returned, exactly:** only a contact stub page — title *"Telegram: Contact @itelp555gcustomrom"* and one line of text: *"If you have **Telegram**, you can contact @itelp555gcustomrom right away."* **Zero posts, zero table of contents, zero file links.**
- Meaning: this channel provides no public web preview (a private channel, or preview disabled). An inventory of its contents (recovery/ROM/DA/firmware) **cannot be done** from the public web.
- Per the task instruction: stop here — **no login route was attempted.**

**Verdict (c): DEAD-END-WITH-EVIDENCE.** The channel's contents can only be seen from inside Telegram by members — outside the reach of read-only web research.

---

## (d) Hovatek MEGA V680 — metadata PROVEN readable via the public API; archive contents remain closed WITHOUT a download — **PROVEN (metadata) / CLOSED by design (contents)**

### Step 1 — the real link turned out to be masked by Hovatek, and the mask was successfully removed
- The thread-49811 page (https://www.hovatek.com/forum/thread-49811.html) displays the link as truncated text: `https://mega.nz/file/BspWSS4C#HEINknZ_0M...mbT_jsCLFY` — both in the page text and in its raw HTML, the key is shown with an ellipsis.
- But that link's `href` attribute is a Hovatek redirect URL carrying the target in **base64**: `hovatek.com/redirectcode.php?link=aHR0cHM6Ly9tZWdhLm56L2ZpbGUvQnNwV1NTNEMjSEVJTmtuWl8wTWlrOEFJZU9ydTRQeWtNT1lzY29YZ0NobWJUX2pzQ0xGWQ==` — decoded, it becomes the complete MEGA link:
  **`https://mega.nz/file/BspWSS4C#HEINknZ_0Mik8AIeOru4PykMOYscoXgChmbT_jsCLFY`**
- Important: this is a **`/file/` link (a single file)**, not `/folder/` — so the concept of a "folder table of contents" does not apply; all that can be read without downloading is the file's metadata.

### Step 2 — MEGA's public API answered (without downloading a single byte of content)
- Request: `POST https://g.api.mega.co.nz/cs` with `[{"a":"g","g":1,"p":"BspWSS4C"}]`.
- Exact response (truncated at its temporary download URL — deliberately NOT used):
  `[{"s":4409916421,"at":"whDYJ2z6xURSvFDL59iF3SwKnQU7XLlsthDHIkmNThez5j4f0-…","msd":1,"g":"http://gfs270n486.userstorage.mega.co.nz/dl/…","fh":"i0GP53Oixx8"}]`
  → the file is **alive**, size **`s` = 4,409,916,421 bytes (approx. 4.41 GB / 4.11 GiB)**.
- The encrypted attribute `at` was decrypted locally using the key from the link fragment (the standard MEGA scheme: attribute key = XOR of the file-key halves, AES-128-CBC) — the exact decryption result:
  **`MEGA{"n":"[Hovatek] Itel Power 55 (P661N-H334IJK-T-GL-231124V680).7z"}`**
  → file name: **`[Hovatek] Itel Power 55 (P661N-H334IJK-T-GL-231124V680).7z`**
- A folder-style request (`{"a":"f",…}` with no folder context) was answered by MEGA with **`[-15]`** (error — there is no folder to list), reinforcing that this object is a single file.

### Honest limits
- What is **PROVEN**: the V680 factory/signed package is real, alive, and is **a single approx. 4.41 GB .7z archive** with the exact name above.
- What **cannot be proven without downloading**: the table of contents inside the .7z (whether it contains a scatter, preloader, DA, auth). MEGA provides no archive-content peek; the API only gives file metadata. Downloading was prohibited by the task — so the question "is there a DA inside it" remains **open**, the same as the Wave 3 verdict, but now with certainty that the package exists and is fully identified.
- Side note: the same Hovatek page still carries Unisoc template flash instructions (".pac format", Research Download) that are wrong for this MTK device — the Wave 3 warning still applies: **do not quote those instructions.**

**Verdict (d): PROVEN for the package's identity & size; the archive contents are CLOSED by design (they can only be opened with a full download, outside this task's permission).**

---

## (e) The Bugjaeger force-fastboot video of approx. 2:25 — NOT FOUND on the public web — **CLOSED-DEAD (as a public YouTube video)**

### Queries tried (27 Nov 2026, browser.search)
1. `Bugjaeger force fastboot itel P55 5G video`
2. `youtube Bugjaeger "force fastboot" MTK preloader mode`
3. `Bugjaeger paksa fastboot itel P55 5G tanpa PC OTG` (in Indonesian)
4. `"Bugjaeger" fastboot bricked phone dead boot force fastboot mode tutorial youtube`
5. (related search wave) `Bugjaeger force-fastboot` in a P55/MTK context via three additional variations in the same session.

### What was found — all of it NOT the video being sought
- Video/guid
...[truncated 1862 chars]
