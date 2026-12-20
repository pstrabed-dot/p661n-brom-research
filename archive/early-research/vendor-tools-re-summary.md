> **Archive note:** Early research from 27 November 2026, preserved as written at the time. Some verdicts here were later refined or superseded. For the current status, see the [repository README](../../README.md).

# VendoraTools RE Summary — for AIO P661N

Full report: (local research notes) (static dissection, no file was executed).
Files dissected: `vendoratools.py` 42,594 B (sha256 `6a8bbbb6…`, "Add dialog gui" version, 4 May 2025), `vendoratools.py.obf.py` 331,420 B (`78b669fc…`), `VendoraTools.tar.gz` 36,303 B (`f013977e…`, modular version, June 2025).

## Core mechanism
- The scatter parser accepts MTK XML + YAML/scatter-edit (a classic .txt scatter passes through the YAML branch); filter `is_download=true`; a missing file = skipped. Order: main scatter → GlobalScatter → `fastboot -w`.
- Scatter flash: `fastboot --force flash <partition> <file>` for everything; super/userdata get no special treatment besides displaying output — **no resparse/sparse splitting, no max-download-size check**. Partition names as-is (no slot expansion), no `set_active`.
- **No preloader guard** — the preloader gets flashed too if the scatter lists it.
- Post-scatter vbmeta/recovery via an A/B helper (`--disable-verity --disable-verification` for vbmeta), but `detect_dual_slots()` searches for the substring `"has-slot:yes"`, which likely does not match real getvar output → prone to wrongly concluding a single slot.

## Critical findings
1. **Lock BL with no gates.** There are two `lock_bootloader()` definitions; the effective one (the second definition, line 963) runs `fastboot flashing lock` directly with no confirmation/check — the confirmation version (line 460) is dead code. The group's claim that "Vendora cleans slot B before lock" **does not exist in the code**.
2. **Silent telemetry.** `send_status()` (lines 183–248) sends the OS username, time, platform, processor, and core count to the Telegram Bot API (a hardcoded token, a fixed chat_id), triggered every time the main menu is displayed. There are **two different tokens** between versions (token rotation). The obfuscated version, once statically decoded, turned out **identical to the plain version except for that token line** — its obfuscation practically hides the telemetry token.
3. The tar.gz contents = the same code modularized + a Qualcomm rawprogram/patch parser + fastboot→termux-fastboot substitution + system info display; the same telemetry (the second token). Its setup uses loose patterns: auto-pip-install at start, download-and-run third-party scripts (Android), Admin elevation + ExecutionPolicy Bypass (Windows).
4. An irrelevant bonus: a Xiaomi HyperOS Bypass feature (logcat decryption, re-signing, POST to Xiaomi's unlock server) — do not absorb it, it carries ToS/legal risk.

## Verdict for our app
- **Absorb only the pattern**: a partition→file plan preview from the scatter (dry-run v0.25), the `is_download` filter, the two-scatter + `-w` order.
- **Do not imitate**: telemetry (a red line), gateless lock (our Lock BL wizard is proven safer than this code), `--force` on every flash, the absence of a preloader guard.
- Confidence: high for the flash/lock/telemetry mechanisms (code + full diff verified); medium for the slot-detection bug (an inference from the fastboot output format, not tested by running it).
