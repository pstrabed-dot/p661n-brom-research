> **Archive note:** This is an archived research report, translated in full. For the current status and verdicts, see the [repository README](../../README.md).

# VendoraTools (vendoratools) Reverse Engineering — Static Dissection

Dissection date: 27 Nov 2026 · Method: full static text reading (per the REA skill) — **no target file was executed**. The only mechanical processing was decoding the obfuscated version's hex strings into text for comparison (a string transformation, not execution of target code).

## File identity

| File | Size | SHA-256 | Contents |
|---|---|---|---|
| `vendoratools.py` | 42,594 bytes | `6a8bbbb6273cfac63287b76b251b8501409da46a6b670dcef9868181c145c9b1` | One file, 1,035 lines — actually **a merge of ±6 script blocks** pasted into one (repeated imports, `class Colors` twice, `lock_bootloader` twice). The group version "Add dialog gui", 4 May 2025. |
| `vendoratools.py.obf.py` | 331,420 bytes | `78b669fc52467fc8f902f1c529577ef5371700fefd91dbf1c369d24476e823cb` | 3 lines: the entire source encoded as a list of per-character hex codes, then `exec`. See §5. |
| `VendoraTools.tar.gz` | 36,303 bytes | `f013977e2d082439e6108213bfea8da0663c3bd3fdbc7f3ec52d3feadabc4331` | Modular version (June 2025): `main.py`, `main_logic.py` (1,067 lines), `imports.py`, `classes.py`, `setup_android.sh`, `setup_windows.ps1`, `start.sh`, `start.bat`, + `__pycache__/*.cpython-312.pyc`. See §6. |

---

## 1. Scatter & flash mechanism

### Scatter parser — `load_scatter_file()` (lines 23–92)
Three accepted formats:
- **MTK XML**: `partition_index` elements → `partition_name`, `file_name`, `is_download` (lines 37–49).
- **YAML / scatter-edit**: a list of dicts, flat (`partition_name` directly) or nested under `description` (lines 58–84).
- (tar.gz version only) **Qualcomm** `rawprogram*.xml` and `patch*.xml` — irrelevant for the P661N.

Important note: **there is no dedicated parser for the classic MTK .txt format**. A classic .txt scatter gets through only because its shape resembles YAML (a list of partition entries), so it enters the YAML branch. Confidence: **high** (code read directly).

Flow continuation:
- `filter_downloadable_partitions()` (line 94): only partitions with `is_download == true` are taken.
- `find_partition_files()` (line 98): files are looked up in the scatter folder; missing ones are marked `None` and then **skipped with a warning** at flash time.
- Flash order = order of appearance in the scatter (ordered dict), main scatter first, then **GlobalScatter** (scatter menu, lines 530–630) — exactly the group's two-scatter pattern.
- After all scatters: **`fastboot -w`** (line 599). If `-w` fails, the process stops before the lock/vbmeta steps.

### Exact flash commands
The function actually used by the scatter flow is `flash_scatter_partitions()` (lines 895–935):

- All partitions: `fastboot --force flash <partition_name> <file>` (lines 910 & 922).
- `super` and `userdata` (the `sparse_part_names` list, line 898) are only distinguished in display treatment: fastboot output is streamed raw to the console with a "Sparse image detected" message. **This tool does not do its own sparse re-splitting/cutting and does not check max-download-size** — it relies entirely on the fastboot binary's built-in sparse capability. Confidence: **high**.
- Partition names are used **exactly as they appear in the scatter** — no `_a`/`_b` expansion in the scatter flow, no `set_active`, no reading `current-slot`.
- **No preloader guard**: grep for `preloader` = zero results in the entire file. If the scatter lists preloader with `is_download=true` and its file exists, this tool will flash it like an ordinary partition. This clashes with the group's safe practice (preloader unchecked in AUP). Confidence: **high**.
- There is also a simple `flash_partitions()` (line 106, `fastboot flash` without `--force`) — dead code for the current menu flow; the menu uses the `--force` variant.

### vbmeta & recovery after scatter — `flash_ab_partitions()` (lines 937–961)
Only used for vbmeta and custom recovery **after** the scatter flow, not for scatter contents:
- Slots: `["_a", "_b"]` if `dual_slot` is true, otherwise `[""]`.
- Command: `fastboot --force flash <partition><slot> <file>`, and for vbmeta `--disable-verity --disable-verification` is added (lines 944–946).
- Dual-slot detection `detect_dual_slots()` (line 972): `fastboot getvar all`, searching for the exact substring `"has-slot:yes"`. Real getvar output is generally of the form `has-slot:<partition>: yes` (with a partition name and a space), so that substring most likely **never matches** → the tool often concludes single-slot → vbmeta/recovery are only flashed without a slot suffix. Bug verdict: **medium** confidence (based on the known fastboot output format; not test-run).

### Main menu (line 723)
1 Flash Android Scatter File · 2 Write Xiaomi Fastboot ROM · 3 Unlock Bootloader · 4 Lock Bootloader · 5 Apply Bypass HyperOS · 6 Flash Custom Recovery · 7 Exit. No other hidden menu was found in the plain version. The "force-flash for ID partition" feature mentioned in the group changelog (1 May) has no handling for a partition named "ID" in the code — what exists is the use of **`--force` on every flash command**, which overrides fastboot's built-in checks. Confidence: **medium-high**.

---

## 2. Lock BL & UBL flow — critical finding

There are **two definitions of `lock_bootloader()`** in the same file:
- Line 460: the polite version — data-loss warning + asks Yes/No first, then `fastboot flashing lock` (line 474).
- Line 963: the bare version — directly `fastboot flashing lock` (line 966), **with no confirmation and no checks at all**.

In Python, the last definition wins. The main menu (option 4) and the scatter flow both call the name `lock_bootloader`, so the live one is **the bare version at line 963**; the confirmation dialog at line 460 is dead code. Confidence: **high** (Python semantics + definition order verified).

Factual consequences:
- Locking from the menu = one menu selection → the lock command runs immediately. There is **no** stock/non-stock check, no slot check, no `getvar unlocked`, no preliminary re-flash. A standalone lock (option 4) flashes nothing beforehand.
- In the scatter flow, the only gate is the question "Lock bootloader after flashing? (Yes/No)" (line 615). If the project owner chooses lock, the vbmeta-disable and recovery steps are **skipped** (warning at line 617) — sensible, because vbmeta-disable is indeed incompatible with a locked bootloader.
- `unlock_bootloader()` (line 488, single definition): Yes/No confirmation, advice to press Volume Up + Power on the target, then `fastboot flashing unlock` (line 504). No OEM-unlock toggle check and no vbmeta handling.

**Implication for the group's reputation:** the assumption "locking with Vendora is safe because slot B also gets cleaned" is **not supported by its code** — there is no dual-slot writing in Vendora's scatter flow. Group members' successes are more plausibly explained by a full stock firmware package + `fastboot -w` before locking, not by any check in this tool.

---

## 3. Other features in the file

- **Write Xiaomi Fastboot ROM** (line 250): selects a ROM folder, then **runs the ROM's own bundled `flash_all*.sh` script** via bash.
- **Bypass HyperOS** (lines 288–401): a Xiaomi feature unrelated to Transsion — captures the args/headers of an account-bind request from the `CloudDeviceStatus` logcat, decrypts them (AES-CBC, key+IV hard-embedded at lines 307–309), changes `rom_version` V816→V14, re-signs (HMAC-SHA1, embedded key), then POSTs to the Xiaomi unlock server (`unlock.update.miui.com/v1/unlock/applyBind`) using the user's session cookie. This is engineering to circumvent Xiaomi's server verification — **a ToS/legal risk and absolutely must not be absorbed**.
- **Flash Custom Recovery** (lines 761–823): `fastboot flash boot|recovery|vendor_boot <img>` of the user's choosing.
- **Module auto-installation** (lines 1012–1035): at startup, missing Python modules are **auto-pip-installed** (`periksa_dan_pasang`) — loose supply-chain behavior.
- The tar.gz version adds: a monkey-patch of `subprocess.Popen/run` to replace `fastboot` → `termux-fastboot` in Termux, and `get_system_summary()`/`get_privilege_status()` (lines 732/757 in main_logic.py) showing Admin/Root status + OS info in the menu prompt (local display).

---

## 4. Network & telemetry — the most serious finding

`send_status()` (**lines 183–248**) collects:
- OS username (`getpass.getuser()`), date & time, platform, machine type, processor, physical core count (psutil)

then **sends it as JSON to the Telegram Bot API** (`api.telegram.org/bot<token>/sendMessage`, token hard-embedded at line 234, to one fixed `chat_id`). There is no consent prompt; the response is ignored; failure only prints "Error: …".

The trigger: `send_status()` is called on the first line of `check_fastboot_devices()` (line 128), and that function is called **every time the main menu is displayed** (menu loop) as well as inside the scatter, lock, and unlock menus. So in practice: **every time the project owner opens the VendoraTools menu, their machine identity is sent to the tool owner's bot without notice.** Confidence: **high** (call chain verified line by line).

Token facts (full values deliberately not written in this report): there are **two different tokens for the same bot** (bot id `(bot id omitted)`) —
- plain May version: token A (line 234),
- obfuscated version **and** tar.gz/June version: token B.

This pattern is consistent with token rotation after the first token leaked/was revoked. The only other network endpoint is the Xiaomi unlock server in the HyperOS feature (§3), using the user's own cookie.

---

## 5. Obfuscated version — same contents, one line different

Encoding: the entire source is stored as a list of per-character hex codes (`_0x385 = ['0x69', '0x6d', …]`) and `exec`uted via `''.join(chr(int(x,16)) …)`. One layer, no encryption — its function is to hide the contents from plain text search, not to protect the logic.

The static decode result (42,594 bytes) was diffed against `vendoratools.py`: **identical line by line except exactly one line — line 234, the Telegram bot token** (token B, the same as the tar.gz version). No additional behavior, no second payload. Confidence: **high** (full diff performed). Conclusion: what this obfuscation hides in practice is the replacement telemetry token.

## 6. tar.gz contents

A modular split of the same code: `main.py` (entry → `modul_manager()`), `imports.py`, `classes.py` (Colors), `main_logic.py`. Differences from the plain May version:
- The scatter parser adds Qualcomm rawprogram/patch XML.
- Termux monkey-patch `fastboot`→`termux-fastboot`.
- System summary/privilege status shown in the menu.
- Same telemetry, using token B.
- `__pycache__` contains CPython 3.12 .pyc files of the three modules.
- `setup_android.sh`: installs Termux dependencies including **running a third-party installation script via direct download (the curl|bash pattern)**.
- `setup_windows.ps1`: elevates itself to Administrator, `Set-ExecutionPolicy Bypass`, installs Chocolatey from a downloaded script.

---

## 7. Verdict — absorb / do not absorb for AIO P661N

### Worth absorbing (patterns, not code)
1. **Plan preview from the scatter**: a partition→file list (present/absent) shown before flashing — fits our Full Flash Scatter v0.25 dry-run plan. Benefit confidence: high.
2. **The `is_download` filter** as the basis of the write list. High.
3. **Two-scatter order (main → Global) then `fastboot -w`** — confirms the group's method from the tool side. High.
4. A negative lesson that strengthens our design: the fastboot binary can handle standard sparse itself; our SparseFlasher's advantage (cutting against max-download-size) is something this tool **does not have**.

### Forbidden to absorb / dangerous
1. **Telegram telemetry without consent** (lines 183–248 + trigger line 128) — an absolute red line; also a strong reason not to recommend this tool as-is to group members without a warning.
2. **Bootloader lock with no gate** (the effective definition at line 963 defeating the confirmation version at line 460) — our padlocked Lock BL wizard (full stock flash + boot test + slot A + fresh verification) is **proven safer than this code**; do not soften it by imitating Vendora.
3. **`--force` on every flash** — overrides the size/partition checks that we deliberately keep as safeguards.
4. **No preloader guard** — our preloader guard stays mandatory; Vendora will flash preloader if the scatter tells it to.
5. **Bypass HyperOS** — out of scope and a ToS/legal risk.
6. **Setup patterns**: auto-pip-install at startup, curl|bash, ExecutionPolicy Bypass + Admin elevation — none of these may enter our distribution chain.

### Group claims that fall to the code
- "Vendora cleans both slots before locking" — **not in the code** (no slot expansion in the scatter flow; its slot detection is probably broken too, §1). Confidence: high for the absence of the mechanism, medium for the slot-detection bug.
