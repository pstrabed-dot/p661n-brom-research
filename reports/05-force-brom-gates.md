# P661N force-BROM recovery gates (other than the button identity)

Date: 21 Dec 2026. Purely offline, no phone was touched, this is not an execution instruction.
Material: dump `preloader_a_1_trrv.img` (VA = file offset + 0x1FFF10, build 20250106-150845),
`preloader_b_143_8ysh.img`, `expdb_14_2wgh.img`, the RE report + key1 identity of 21 Dec 2026,
old public MTK source (sec_util.c MT6592, accessed 21 Dec 2026).

The button identity is already closed in a separate report: key 1 = **Volume Down**.
This report assesses the other five gates.

## Summary verdict per gate

| Gate | Verdict |
|---|---|
| 1. `is_BR_cmd_disabled()` | **Passes, high confidence** (code evidence + stock image; the exact value on the bricked reference unit has not been measured directly) |
| 2. img-auth-fail assert path | **Proven to pass in code**; whether the bricked reference unit's boot actually reaches that assert is **unknown** |
| 3. `bUsbHandshakeSuccess` = 0 | **Passes if there is no tool/successful handshake**; no setter was found in the dump, enumeration alone almost certainly does not change it |
| 4. The erased "preloader" partition | Only the **active slot** is erased; the other slot is intact. Cross-slot BROM fallback is **unknown** — this is the largest unclosed risk |
| 5. After BROM 0x0003 | **The DA/auth gate remains closed** for the free route; a way back without auth is **not proven to exist** |

Risk conclusion: gates 1–3 tend to pass, but gates 4–5 make force-BROM
still a one-way gamble: trading "live preloader 0x2000 + stock DA passes" for
"BROM 0x0003 with no proven DA/auth". Do not execute it before there is evidence of BROM DA/auth
or evidence of slot fallback.

---

## 1. `is_BR_cmd_disabled()` VA 0x23c6c4

Function structure (dump disassembly):

- Calls the type checker VA 0x249620(1). The result must be 1, otherwise it returns 0.
- Calls the field getter VA 0x249530(&out). The return must be 0 and `out != 0`.
- If it passes: prints `[SEC] BR cmd is disabled`, returns 1.

### Type checker 0x249620

Reads the first field of the sec-config struct (via GOT 0x269c38):

- `0x11` → true (returns 1), with no efuse requirement.
- `0x22` → true only if the efuse bit from VA 0x24da94 = 1.
  That function reads register `0x11c10060`, taking bit 1 (`ubfx #1,#1`).
- `0` → false.
- Any other value → assert handler VA 0x23604c, line 0x4a (74).

### Field getter 0x249530

- Second struct via GOT 0x269c30. If its first field is nonzero, it immediately
  returns the field at offset `+0x20`.
- If not yet initialized, parser VA 0x249400 scans the MMM records in the preloader
  image: a type 8 record with a u32 field at `+0x2c == 0xc975e033`
  sets struct field `+0x20 = 1`.
- In the project owner's preloader A **and** B dumps: the MMM chain is at file 0x1000,
  the type 8 record is at file 0x10bc, the field at file 0x10e8 = `0xc975e033` exactly.
  So field `+0x20` is set to 1 from the preloader image itself.

### Where the 0x11 value comes from

Sec initialization VA 0x23c704 (called by main VA 0x22af74, very early):

- Branch A (VA 0x2066c4 nonzero): a default struct is built on the stack with
  field[0] = field[1] = `0x11` hardcoded (VA 0x23c768–0x23c76c), then copied
  to the sec-config struct by VA 0x2497b4/0x249758. Type 0x11 → the type
  checker passes without efuse.
- Branch B (VA 0x2066c4 = 0): `is_BR_cmd_disabled()` is called directly at
  VA 0x23c73a; if the result is 0 → assert line 0xc6 (198) at VA 0x23c74c.
  That means a stock unit that boots normally on this branch must already have
  `is_BR_cmd_disabled() == 1`, otherwise boot stops here.

Both branches converge: on a stock image that boots, this gate is true.
This is strong indirect evidence, not a measurement on the bricked reference unit.

### Relation to the bricked reference unit's existing data

BROM target config `0x5` (SBC+DAA active, SLA inactive) and expdb
`sbc_en=1`, `img_auth_required=1` are **not** the values this function reads.
There is no code evidence equating target config with the sec-config field
0x11/0x22 or field `+0x20`. So that data does not prove this gate
passes on the bricked reference unit; what shows it tends to pass is the initialization code
+ the MMM record in the stock image.

What is unknown: the exact preloader version/build on the bricked reference unit and whether
its type 8 MMM record is the same. A readback of the bricked reference unit's preloader (read-only via the DA that
already passes) would close this with no write risk.

**Gate 1 verdict: passes, high confidence; not yet measured directly on the bricked reference unit.**

---

## 2. Assert path

- Single assert handler VA 0x23604c: prints file/line, calls VA 0x236038,
  then tail-calls VA 0x235dd4.
- VA 0x235dd4 is the only caller of the force-BROM check VA 0x23cd80
  (BL at 0x235df4, BL scan of the whole image: only one caller). After the check,
  the handler waits for the power key then hangs in a loop.
- BL scan: 47 assert handler callers in the image, including the partition path.

Image verification path (load partition function VA 0x234b54):

- Cert chain fails → assert `partition.c` line 234 (0xea) at VA 0x234c32.
- Follow-up check fails → assert line 240 (0xf0) at VA 0x234c54.
- Data hash fails (VA 0x24a14c) → prints `img auth fail` then asserts
  `partition.c` line **284** (0x11c) at VA 0x234e28.
- All three call the same handler VA 0x23604c → force-BROM check.

So image verification failure is **proven in code** to go through the handler that
calls the force-BROM check. Not a different handler.

What is unknown: whether the bricked reference unit's boot actually reaches that verification assert.
The bricked reference unit's symptoms (black screen, live preloader 0x2000, DA passes)
are consistent with a failure after the preloader runs, but without UART log/
expdb from the bricked reference unit it cannot be confirmed which assert is reached, or whether
boot stops on a non-assert path (e.g. hang/retry without assert). If the bricked reference unit's boot
never asserts, the button pattern will never be checked.

The main order also matters: sec init (0x22af74) → `bldr_handshake` VA 0x227ee4
(called at 0x22b216) → image load/verification after that. So the img-auth assert
occurs **after** the USB handshake window. The consequence is in gate 3.

**Gate 2 verdict: the code path is proven to pass; reaching the assert on the bricked reference unit is unknown.**

---

## 3. `bUsbHandshakeSuccess` byte 0x10c034

- In the dump, this byte is only read once: force-BROM check VA 0x23cd8e
  (ROPI literal 0xffecf2a0 + PC = 0x10c034). A ROPI scan of the whole image for
  targets 0x10c000–0x10c0ff only finds that reader. A scan for `movw/movt`
  0xc034/0x10c0 and `strb [reg,#0x34]` finds no plausible setter
  (the only `strb.w sb,[r4,#0x34]` at 0x24052a is filling a USB descriptor struct,
  not this flag).
- Old public MTK source (sec_util.c MT6592): the same flag is set via
  `sec_set_usb_handshake_status(BOOL)`. In the P661N dump a separate setter function
  was not found; it may be inlined in the DA handshake path or may indeed
  never be set in this build. The two cannot be distinguished from the
  dump alone.
- In plain terms: the requirement is that **no preloader protocol handshake has
  succeeded** before the assert. Ordinary USB enumeration (cable plugged in, COM port
  appearing on the PC) is not a protocol handshake; there is no evidence enumeration alone
  changes this byte. What risks changing it is a tool that completes the
  PID 0x2000 handshake (and especially Send DA) before the assert occurs.
- Because the img-auth assert is after the `bldr_handshake` window, a scenario
  with no cable/tool at all keeps the flag at 0 with high confidence.
  Scenario cable plugged in without a tool: almost certainly still 0. Scenario tool
  connected and handshake successful: unknown, do not rely on it.

**Gate 3 verdict: passes if there is no successful handshake; the exact setter has not been found.**

---

## 4. The erased "preloader" partition, 0x800 bytes

The force-BROM check writes 0x800 zero bytes to the partition named `"preloader"`
at offset 0 via VA 0x234a60 → lookup VA 0x2347e8 → write VA 0x23493c.

Name lookup (VA 0x2347e8) appends a slot suffix:

- Strings `"_a"` VA 0x24f762 and `"_b"` VA 0x24f741; log strings
  `Current boot: Preloader_a/b` VA 0x24f723/0x24f744.
- The active suffix is read from AB metadata (VA 0x207068, reading misc).
- With the flag used by this write path (r6=0), the suffix appended is the
  **currently active slot** suffix. So what has its header erased is
  `preloader_<active slot>` only; the other slot is untouched.

Physical mapping: P661N preloader A/B are on separate UFS boot LUs
(dumps A and B are each 4,194,304 bytes, `UFS_BOOT` header, identical code,
differing only in a 247-byte tail block). There is no P661N scatter/GPT in the local research notes that
maps this partition name further than that; the exact boot LU mapping
(LU0/LU1) is an inference from MTK UFS convention, not local file evidence.

The deciding question that is **not yet closed**: if the active slot preloader header
is damaged, does the MT6833 BROM try the other slot's boot LU, or park directly at
PID 0x0003?

- If the BROM falls back: the next boot loads the intact other-slot preloader,
  the unit returns to preloader 0x2000, force-BROM fails completely but does not
  permanently damage anything (the active slot header stays damaged until rewritten,
  and the active slot metadata may become inconsistent).
- If the BROM does not fall back: the next boot parks at BROM 0x0003 exactly as
  this feature is designed, and the only still-intact preloader in the other slot
  is unreachable without DA/auth or a boot LU change.
- The design of this MTK feature itself (erasing the header to enter BROM) implies
  that on the original platform there is no fallback that cancels its effect; but that is
  a design inference, not evidence of MT6833 BROM behavior with two boot LUs.
  No public P661N/MT6833 evidence was found that closes this.

**Gate 4 verdict: erasure of only the active slot is proven in code; cross-slot BROM fallback is unknown. This is the largest uncertainty.**

---

## 5. After BROM 0x0003

Risk assessment, not an execution plan:

- Kamakiri2 needs pure BROM PID 0x0003 and a USB path capable of control
  transfers. MT6833 has a public kamakiri payload (mtkclient
  `mt6833_payload.bin`), and there are public logs of MT6833 BROM + kamakiri2 working.
  But those logs are not P661N/Transsion with target config 0x5; on the P661N
  there is no public evidence kamakiri2 gets through to a DA that can write.
- Gates after BROM that still stand: SBC active, DAA active (the DA must
  be signed with the correct vendor key), DA ARB blocks old DAs, the Itel P661N private key
  does not circulate publicly, the dissected stock DA is only
  `MT6833_2.bin` without auth. SLA inactive is the only good news and
  that already applies now in preloader.
- A way back to rewrite the preloader header from BROM without auth:
  **not proven to exist** for the P661N. In theory, if kamakiri2 + a generic DA
  truly worked, writing a boot LU is an ordinary DA operation
  (public examples on other MTK chipsets write boot1/boot2 via mtkclient).
  But that chain on the P661N breaks at the same DA/auth gate that has
  blocked things all along. Without that chain, the remaining recovery is paid auth proven
  for this model, a service center, or the hardware route already
  rejected for the bricked reference unit's case.
- Comparison with the current condition: today the bricked reference unit still has a
  live preloader 0x2000, stock DA passes, UFS is readable, and the coherent stock set restore
  candidate (±65–70%, unproven) is still open. A force-BROM that succeeds in entering 0x0003 but fails at DA/auth closes that candidate and
  leaves a unit harder than it is now.

**Gate 5 verdict: the DA/auth gate after BROM is proven to fail for known free routes; a way back without auth is unknown/not proven.**

---

## Risk summary for the bricked reference unit

- The button gate (Volume Down), `is_BR_cmd_disabled`, the assert path, and the handshake
  flag all tend to pass on paper. That makes force-BROM
  **mechanically possible**, not safe.
- The two things that decide the unit's fate are precisely the ones not yet closed: (a) whether the BROM
  falls back to the other preloader slot, (b) whether there is a DA/auth that works
  after 0x0003. The realistic worst outcome: the unit moves from "stuck in
  preloader, DA passes, restore candidate open" to "stuck in BROM,
  without DA/auth, restore candidate closed".
- The sensible order remains: first close the coherent stock set restore candidate via
  the DA that already passes (starting read-only), and/or prove BROM DA/auth on an
  identical donor unit. Force-BROM is only worth considering after one
  of those changes, not before.
- Read-only readbacks that close gaps with no risk: both preloader slots of
  the bricked reference unit (type 8 MMM record + build), the bricked reference unit's expdb (last assert/img-auth),
  and active slot metadata. That closes gates 1 and 2 directly
  on its unit.

Public sources accessed 21 Dec 2026:
- https://git.kaerulabs.com/mediatek-stuff/proprietary_bootable_bootloader_preloader_mt6592/raw/branch/master/src/security/sec_util.c
- https://github.com/bkerler/mtkclient/blob/HEAD/README-USAGE.md
