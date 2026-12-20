# P661N Preloader Reverse-Engineering Report — The Pure BROM Entry Path, PID 0x0003

> **Editor's note (same day, later finding):** point 5 below — the physical identity of key index 1 — was closed after this report was written. Key 1 is **Volume Down**, proven from the device DTBO. See [Report 04](04-force-brom-key1-identity.md). The rest of this report stands as written.

Date: 21 Dec 2026. Purely offline research. The healthy reference unit was not touched; there was no flashing, rebooting, or partition writing.

Material: `preloader_a_1_trrv.img` (local research notes)
- Size 4,194,304 bytes, SHA-256 `0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73`
- Build string `20250106-150845` (file offset 0x5532c)
- UFS_BOOT header at 0x0, GFH FILE_INFO at file 0x1000, GFH load_addr 0x200f10, file_len 0x6989c, content_offset/jump_offset 0xf0
- **Verified load address: VA = file offset + 0x1FFF10.** Evidence: the ARM entry at file 0x10f4 (VA 0x201004) branches to startup; the Thumb main literal 0x22af19 points to file 0x2b008, which contains `push.w {r4-r7,sb,sl,fp,lr}` at the start of the main function; the scratch literal 0x201000 = file 0x10f0 (the start of the content). Most code is Thumb-2 ROPI (literal `ldr` + `add pc`); strings are referenced relatively, not by absolute pointers.
- All VAs in this report = file offset + 0x1FFF10. File offsets are given where needed.

Method: Ghidra 12.2 headless (ARM:LE:32:Cortex, base 0x1FFF10) + a Capstone Thumb scan for all BL targets and ROPI references to key strings, so that functions not created by auto-analysis were not missed.

## Summary verdict

1. **There is no normal-boot key combination in this preloader that forces BROM.** The string "download keys are pressed" (file 0x545f4, VA 0x254504) **has no xrefs at all** — it is a dead string. The download-key decision is in BROM (before the preloader is loaded), not in this dump; that is an inference from the absence of code, not evidence about the contents of BROM.
2. **The only BROM path inside the preloader is `sec_util_brom_download_recovery_check`** (VA 0x23cd80): it **erases the first 0x800 bytes of the "preloader" partition** (writes zeros), so that on the next boot BROM fails to load the preloader and parks in BROM PID 0x0003. This is destructive and one-way.
3. That path is **only called from the assert/fatal handler** (VA 0x23604c), not from the normal boot flow. A thorough BL scan shows the only caller of the force-BROM function is 0x235df4, inside the assert handler.
4. The conditions stack up: key index 1 pressed when the assert occurs, the USB handshake not yet successful, `is_BR_cmd_disabled()` true, then a release-and-press pattern within two 1500 ms windows.
5. The physical identity of key index 1 (Volume Up or Volume Down) **is not proven from the dump** — only that key indices 0 and 1 are the two volume keys (GPIO79/GPIO80, KROW0/KROW1). Do not claim an exact combination before there is mapping evidence.

Overall confidence: **high** for the code structure (xrefs, callers, and write targets are directly readable); **low** for the physical identity of key 1; **unproven on a device** whether the `is_BR_cmd_disabled` condition is met on the bricked reference unit and whether BROM falls back to another preloader slot after one slot is erased.

## 1. Which keys, and how they are read

### key_pressed — VA 0x229188 (file 0x29278)
Decompile (simplified):
```c
int key_pressed(uint key) {
    if (key < 0x48) {
        if (key == 8) {                       // power key via PMIC
            if (pmic_detect_powerkey() == 1) { print("power key is pressed\n"); return 1; }
        } else if ((*(ushort *)(0x10010004 + (key >> 4) * 4) & (1 << (key & 0xf))) == 0) {
            print("key %d is pressed\n", key); return 1;   // active-low
        }
    }
    return 0;
}
```
- Keypad register base **0x10010000** (KP); status is read at **0x10010004** (KP_STA0), 16 bits per register, active-low.
- Key 8 = power key, read via the PMIC (FUN_00237ad8: reads PMIC register 0x2a, returns 1 - bit).
- String "power key is pressed" file 0x545cb, "key %d is pressed" file 0x545e1, "download keys are pressed" file 0x545f4 (dead, no xrefs).

### Keypad GPIO configuration — mtk_kpd_gpio_set VA 0x22909c, table VA 0x229060
- ROW_REG[0] = 0x8000004f → **GPIO79**, ROW_REG[1] = 0x80000050 → **GPIO80**, ROW_REG[2] = 0.
- All COL_REG values are 0. Mode nibble 0x10 for both rows.
- So there are only two matrix keys: key indices 0 and 1, corresponding to the two volume keys. There is no index→Volume Up/Down mapping in the dump (no volume strings, no keymap table). The common MTK convention (row0 = Volume Down, row1 = Volume Up) is only a candidate, **not evidence for the P661N**.

### All callers of key_pressed (thorough BL scan)
| Caller VA | Key | Context |
|---|---|---|
| 0x235c12 | 0 (r5=0) | 3keys check in platform init |
| 0x235c26 | 1 | 3keys check, after a 20 ms delay |
| 0x235e02 | 8 | assert handler: wait for the power key to be released |
| 0x236e46 | 8 | power-key check in the boot/charger flow |
| 0x23cd84/0x23cdb8/0x23cdd6 | 1 | force-BROM recovery check |

There are no other callers. That means the preloader does not check download keys in the normal flow.

### 3keys — VA 0x235c04..0x235c58 (in platform init VA 0x235a50)
Conditions: `key_pressed(0)` && 20 ms delay && `key_pressed(1)` && `uuswitch_check()` (VA 0x240da4, manipulates the USB/UART switch GPIO, reads a register, true when `(v & ~0x40) == 0x80`).
If met: global boot mode = 2, `set_flag(1)` (VA 0x23a240), uuswitch GPIO configuration (VA 0x2352ec), print `"%s 3keys pressed: uuswitch working ..."` (file 0x58361, tag [PLFM]).
This is a **meta/UART** path, not BROM. Boot mode 2 is passed on to LK/meta.

## 2. USB/battery/flag/boot-reason conditions

### Force-BROM recovery check — VA 0x23cd80 (file 0x3ce70)
The name comes from old public MTK source with an identical structure: `sec_util_brom_download_recovery_check`, key = `KPD_DL_KEY2`, flag = `bUsbHandshakeSuccess`, gate = `is_BR_cmd_disabled()`. The function name on the P661N is an inference from matching strings and structure; the logic below is purely from the dump.

```c
int brom_download_recovery_check(void) {          // VA 0x23cd80
    if (!key_pressed(1)) return 0;
    if (bUsbHandshakeSuccess != 0) return 0;      // byte at 0x10c034
    if (!is_BR_cmd_disabled()) return 0;          // VA 0x23c6c4
    print("[LIB] Start checking (1500 ms)\n");
    delay(1500);
    if (key_pressed(1)) { print("[LIB] Key is detected\n"); return 0; }
    print("[LIB] Key is not detected, wait for 1500ms \n");
    delay(1500);
    if (!key_pressed(1)) { print("[LIB] Key is not detected\n"); return 0; }
    print("[LIB] Key is detected\n");
    buf = sec_util_get_img_buf();                  // VA 0x23cd2c -> 0x10b034
    memset(buf, 0, 0x800);
    if (part_write("preloader", 0, 0, buf, 0x800) == 0x800
        || sec_error_code() == 0) {                // VA 0x234a60 / 0x2263f8
        print("[LIB] Force brom download recovery success\n");
        return 1;
    }
    print("[LIB] Write image fail for seek offset 0x%x\n", 0);
    return 0;
}
```
Verified strings: tag "LIB" file 0x5b472; "Start checking" file 0x5b453; "Key is not detected, wait" file 0x5b476; "Key is detected" file 0x5b4a2; partition name **"preloader"** file 0x5b352; "Write image fail" file 0x5b4b8; "Force brom download recovery success" file 0x5b4e4 (the full string starts at 0x5b4e4, not 0x5b4e9 — 0x5b4e9 is the middle of the string).

Exact key pattern: **key 1 pressed when the check starts → released within the first 1500 ms → pressed again within the second 1500 ms.** Holding it continuously = failure ("Key is detected" at the first check, return 0). Not pressing it at all = failure at the first gate.

### The is_BR_cmd_disabled gate — VA 0x23c6c4 (file 0x3c7b4)
```c
int is_BR_cmd_disabled(void) {
    int v = 0;
    if (sec_config_type_ok() == 1            // VA 0x249620
        && sec_get_field(&v) == 0            // VA 0x249530, v = sec_cfg[8]
        && v != 0) {
        print("[SEC] BR cmd is disabled\n"); // file 0x5b07e, tag SEC file 0x5af61
        return 1;
    }
    return 0;
}
```
- `sec_config_type_ok` (VA 0x249620): sec config type field == 0x11 → true; == 0x22 → true only if the efuse bit (VA 0x24da94: `(*reg & 3) >> 1`) == 1; == 0 → false; otherwise assert.
- The value of `sec_cfg[8]` on the bricked reference unit is not known from the dump. This is a gate that is not proven to be satisfied.

### bUsbHandshakeSuccess — byte 0x10c034
It is only read in the force-BROM function (an ROPI + movw/movt scan found no other setter in the dump; the setter is probably inlined in the handshake path, or it simply always stays 0 until a DA handshake succeeds). Practical condition: **the preloader USB handshake must not succeed before the assert** — meaning a tool on the PC must not already be connected and have completed the PID 0x2000 handshake.

### Assert/fatal handler — VA 0x23604c (file 0x3613c), the only caller
```c
void assert_handler(file, line, msg) {
    print("<ASSERT> %s:line %d %s\n", ...);   // file 0x585a5
    ... disable cache/MMU if needed ...
    print("PL fatal error...\n");            // file 0x583f7
    brom_download_recovery_check();          // VA 0x23cd80, result ignored
    print("PL delay for Long Press Reboot\n"); // file 0x5840a
    for (i = 3; i != 0; i--) {               // wait for the power key to be released
        if (!key_pressed(8)) break;
        wdt_kick(); delay(5000);
    }
    while (1) {}                             // hang
}
```
Consequence: the force-BROM path is only live **at the moment the preloader asserts/fatals**. On a healthy boot, the same key pattern does nothing. After a successful preloader erase, the handler still hangs; BROM only appears after the next reboot (long-press power / battery disconnect / WDT).

Relevance to the bricked case: an earlier dissection found that image verification failure ends in `img auth fail` + an assert at partition.c:284. If that assert passes through the same handler (not verified caller-by-caller in this report), then the force-BROM window opens exactly on that failing boot, provided key 1 is already pressed before the assert is reached. This is a reasoned inference, not device evidence.

## 3. After detection: stay at 0x2000, reset to 0x0003, or hand over to LK/meta?

Three different paths — do not mix them up:

1. **Preloader download mode (PID 0x2000)** — the normal main flow (VA 0x22af18): after init, `bldr_handshake` (VA 0x227ee4) checks for a USB cable; if present, enumeration timeout 8000 ms, handshake timeout 2500 ms, then the DA is received/run via usbdl (strings "usbdl_send_da" file 0x50a7d, "usbdl_jump_da" file 0x50aeb, "usbdl_vfy_da:disabled" file 0x50a71; ROPI xrefs at VA 0x208c50/0x208cb6/0x208d18). A pressed power key causes enumeration to be skipped ("Enumeration(Skip): powerkey pressed" file 0x53cbc, xref VA 0x227fc6). This is still the preloader, not BROM, and there is no download-key check here.
2. **Meta mode** — from fast_meta/proinfo (read_meta_proinfo VA 0x235ed8, fastmeta pin check VA 0x235e54: GPIO 0x3f read 16 times, all 0 = fast meta) or from 3keys+uuswitch above. In main: `seclib_brom_meta_mode` (file 0x55403) is only a `#T#%s=%d` timing log label; the function at VA 0x24daf8 returns the efuse bit `(*reg & 0xf) >> 3`, and if it is 1 it prints "[BLDR] %s META DIS" (file 0x55419) and meta is disabled. If fast meta is active, the USB handshake is skipped ("In fast meta, bypass usb handshake." file 0x55446) and boot continues, handing over to LK in meta mode. **Not BROM.**
3. **Force BROM** — only the erase-the-preloader path above. There is no direct reset into BROM from the preloader; BROM PID 0x0003 appears on the next boot because the preloader is no longer valid. Whether BROM then falls back to another preloader slot (A/B UFS boot LU) cannot be answered from this dump — the partition written is named "preloader" (partition table lookup VA 0x2347e8/0x23493c, write via VA 0x234a60 with write flag=1, offset 0), and its slot mapping has not been fully dissected.

## 4. A software/register/flag path from a healthy preloader to force BROM on the next boot?

- **No** RTC register/flag/boot-reason "enter BROM" mechanism was found in this dump. The string "brom" appears only twice: the `seclib_brom_meta_mode` log label and the force-BROM string. BOOT_REASON (file 0x57e36, xref VA 0x23545a) is only printed; there is no branch to BROM.
- The only persistent mechanism is **erasing the preloader header itself** (0x800 zero bytes at offset 0 of the "preloader" partition). That is not a flag; it is deliberate, one-way destruction from the preloader side.
- From a healthy Android/root environment, writing zeros to preloader_a/b would in theory produce the same effect, but that is outside this dump, destructive, and **not recommended** — especially since the DA/auth gate after BROM still exists, so entering BROM alone does not solve unbricking and it removes the preloader 0x2000 path that is still alive now.

## 5. Code evidence vs. inference

**Direct code evidence (high confidence):**
- Load base VA = file + 0x1FFF10; entry, main, and ROPI are consistent.
- key_pressed VA 0x229188: key 8 = PMIC power; other keys = KP_STA 0x10010004 bits, active-low.
- Keypad GPIOs are only GPIO79/GPIO80 (KROW0/KROW1), with no columns.
- "download keys are pressed" has no xrefs (dead string).
- Force-BROM VA 0x23cd80: press-release-press pattern, 1500+1500 ms, gates bUsbHandshakeSuccess=0 and is_BR_cmd_disabled, writes 0x800 zero bytes to the "preloader" partition at offset 0.
- The only caller of force-BROM is the assert handler VA 0x23604c; afterwards it hangs, it does not reset.
- 3keys (key0+key1+uuswitch) = meta/UART, boot mode 2.
- bldr_handshake VA 0x227ee4 = preloader download PID 0x2000, enumeration timeout 8 seconds / handshake 2.5 seconds, power key skips enumeration.
- seclib_brom_meta_mode is only a log label; META DIS comes from the efuse bit at VA 0x24daf8.

**Inference (medium confidence):**
- The MTK function names (sec_util_brom_download_recovery_check, KPD_DL_KEY2, is_BR_cmd_disabled, bUsbHandshakeSuccess) come from old public MT6592 source whose strings and structure are identical. The P661N logic does not depend on these names.
- The download-key decision for BROM is in BootROM, because the preloader does not check it.
- The img-auth-fail assert on the bricked reference unit passes through the same handler, so the force-BROM window opens on the failing boot.

**Unproven (low confidence / unknown):**
- Whether key index 1 = Volume Up or Volume Down.
- The value of sec_cfg[8] and the sec config type on the bricked reference unit → whether is_BR_cmd_disabled is true or not.
- The mapping of the "preloader" partition to slot A/B and BROM's cross-slot fallback behaviour.
- Whether the key pattern can practically be executed by a human exactly in the assert window without a UART log.

## Risk that must be stated before anyone tries this

Erasing the preloader is one-way: afterwards there is no more PID 0x2000, no stock DA that has already been proven to pass, and the only remaining door is BROM 0x0003, whose DA/auth gate (DAA/SBC, DA ARB, non-public private key) **remains unsolved**. This path trades the problem "stuck at preloader" for "stuck at BROM without a DA" and burns the candidate of a coherent stock restore via the preloader DA. Do not execute it on any unit before there is a proven working BROM DA/auth, or a conscious decision that the unit is being sacrificed for PID 0x0003 evidence.
