> **Archive note:** This is an early-research document, translated in full from the original working notes. Verdicts here may have been superseded. For the current status, see the repository [README](../../README.md).

# Dissection of SEND_DA status 0x2000 — final verdict (28 Nov 2026)

Question: why was the first SEND_DA attempt on the device (v1.2.0, a held
PRELOADER session, the pinned file MT6833_2.bin) "rejected at the parameter
stage, status=0x2000" in two independent sessions — did DAA reject our
Transsion DA?

**VERDICT: The device NEVER rejected anything. The parameters sent by the
app were EXACTLY correct. What was wrong was how the app READ the reply:
`BromClient.sendDaImage` does not consume the echoes of the SEND_DA
parameters, so `readStatus()` reads the first 2 bytes of the LOAD ADDRESS
ECHO as the "status": be32(0x00200000) = bytes `00 20 00 00` → u16 LE =
0x2000. The app then aborted on its own before a single DA byte was sent,
and the device's real status was never read. DAA acceptance on the healthy
reference unit therefore remains UNTESTED — neither failed nor passed.**

---

## 1. The actual runtime path (not some other parser)

The "Send DA + Jump" button (classic, outside the Linecode ladder):

- `MainActivity.kt:5695` — the classic branch (`ladder.t2Passed == false`):
  `brom.sendDa(bytes)` with the bytes of the file chosen by the project owner
  as-is. (The ladder branch at `:5693` calls `sendDaImage` directly — outside
  this test session.)
- `BromClient.kt:388` `sendDa(daBytes, loadAddress = DA_LOAD_ADDR)` —
  `DA_LOAD_ADDR = 0x00200000` (`BromClient.kt:72`).
- `BromClient.kt:391` → `DaInspectorLogic.extractDa1(daBytes, 0x200000)`
  (`DaInspectorLogic.kt:352`): the SAME container parser that produced the
  reference numbers (the first matching region at address 0x00200000).
- `BromClient.kt:409` → `sendDaImage(payload, sigLen, sendAddr)`
  (`BromClient.kt:448`): `sendCmd(0xD7)`, then `write(be32(addr))`,
  `write(be32(payload.size))`, `write(be32(sigLen))` (`:449-452`),
  then `readStatus()` (`:453`, implementation at `:213`).

## 2. Running the real parser on the real file (kotlinc harness, 28 Nov)

The production `DaInspectorLogic.kt` was compiled whole (the same
kotlin-compiler-embeddable 2.0.20 recipe as the project test suite) and run
on `(local research notes)` `MT6833_2.bin`:

```
file size = 771152
file sha256 = fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02
entryHwCode = 0x6833 (26675)
region.offset = 14812
region.length = 334360
region.addr = 0x00200000 (2097152)
region.sigLen = 256
payload.size = 334360
payload sha256 = df4640211d9212131a7fce484c7eb7a4eccbb3c12444b01889e0e34c9e4749c8
code-only (334104 B) sha256 = 134994ed157ee5db7c1c26443e8768ee13eda3920927c15672cdbfd92c6ea27c
```

**The SEND_DA parameter tuple actually sent to the device during the test:
(address 0x00200000, length 334360, sig_len 256)**, payload = file bytes at
offset 14812..349172 (334,360 bytes, sha256 `df464021…`, including the
256-byte signature tail; pure code 334,104 bytes, sha256 `134994ed…`).
This tuple is IDENTICAL to what mtkclient sends for the same file
(see §4). The old figure "DA1 236,724 bytes / hash 1a7c5e0e…" in the old
STATUS.md was WRONG and unsourced (it only ever existed as a single
sentence in STATUS.md itself) — now corrected.

## 3. Decoding the device log line, field by field

Device log line: `DA1 region of HW entry 0x%04X extracted: 26675 bytes
@0x00051A18 (sig 2097152 bytes) from a 256-byte file.`

Its source is `BromClient.kt:397-402`:

```kotlin
"SEND_DA: AllInOne container detected — DA1 region of HW entry 0x%04X extracted: " +
    "%d bytes @0x%08X (sig %d bytes) from a %d-byte file.".format(
        extraction.entryHwCode, payload.size, sendAddr, sigLen, daBytes.size,
    )
```

Two defects in a single expression:

1. `.format(...)` binds only to the literal AFTER the `+` (operator
   precedence), so the `%04X` in the first literal is NEVER substituted — it
   is displayed raw.
2. The second literal has only 4 format specifiers but is given 5 arguments
   → every value is SHIFTED BY ONE, and the last argument (the file size)
   is silently dropped (String.format ignores surplus arguments).

| Text in the log | Should have been | Actual value |
|---|---|---|
| `HW entry 0x%04X` | `HW entry 0x6833` | entryHwCode = 0x6833 |
| `26675 bytes` | `334360 bytes` | 26675 = 0x6833 in decimal (the HW code printed as the "size") |
| `@0x00051A18` | `@0x00200000` | 0x51A18 = 334360 (the size printed as the "address") |
| `sig 2097152 bytes` | `sig 256 bytes` | 2097152 = 0x200000 (the address printed as "sig") |
| `from a 256-byte file` | `from a 771152-byte file` | 256 = sig_len (the sig printed as the "file size") |

The same harness reproduces the device log line EXACTLY from the verbatim
expression above: `… 26675 bytes @0x00051A18 (sig 2097152 bytes) from a
256-byte file.` — proof that this decoding is not an interpretation.

## 4. Reference protocol (mtkclient, local source) — parameters ARE ECHOED

- `Library/Port.py:250` `echo(data)`: an int is packed as `pack(">I", data)`
  (BE), written, then **read back for the same number of bytes and MUST
  match** — the device echoes every parameter.
- `Library/mtk_preloader.py:1090` `send_da(address, size, sig_len, dadata)`:
  echo of command 0xD7, **echo(address), echo(len), echo(sig_len)** — all
  three echoes are consumed — and only THEN `status = self.rword()`. If the
  status is outside 0..0xFF → a named error from the table. The special
  status 0x1D0D → the SLA path.
- `Library/DA/legacy/dalegacy_lib.py:556,565-598` `upload_da1()`: reads
  `region[1]` (m_buf/m_len/m_start_addr/m_sig_len) and calls
  `preloader.send_da(da1address, da1size, da1sig_len, da1)` — exactly the
  same tuple as our app. The same `mtk_preloader` class serves both BROM and
  PRELOADER connections (the preloader port is not a different mode;
  `is_brom` only changes SLA handling and the hash-patch requirement) —
  **there is no special opening command before SEND_DA on the preloader
  port.**
- `Library/error.py:455-456` (the `ErrorCodes` dict, used by
  `ErrorHandler.status`): `0x2000: "AUTH_IMAGE_VERIFY_FAIL"`,
  `0x2001: "DA_IMAGE_SIG_VERIFY_FAIL"`. The name for 0x2000 does exist —
  but in this incident it is IRRELEVANT: the bytes the app read were not a
  status at all (see §5).

The app's own code actually ALREADY knew this echo rule:
`BromClient.kt:544` `writeEcho32` is documented as "BROM parameter
protocol: all parameters are echoed" and is used correctly by the 0xDA path
(`bromRegisterAccess`). The SEND_DA path is the only one that writes its
parameters with plain `write()` and then immediately reads a status.

## 5. The "status 0x2000" mechanism — deterministic, not a device reply

After `write(be32(0x00200000))`, the device echoes `00 20 00 00`.
`readStatus()` (`BromClient.kt:213`) reads the first 2 bytes of that echo
and parses them LE: `0x00 | (0x20 << 8)` = **0x2000**. Simulating this read
in the harness produces exactly `0x2000`. Because the DA1 load address is
indeed 0x00200000, this fake "status" appears on EVERY attempt, in any
session — consistent with the identical reproduction in two device
sessions. The remaining 10 echo bytes (2 address bytes + 4 size + 4 sig_len)
plus the unread real status pollute the stream → a retry in the same
session answers the echo of command 0xD7 with 0x00 (desynchronization),
exactly as in the device log.

Two accompanying protocol conclusions:

- **The parameter-stage status CANNOT be a DAA signature verdict**: at the
  moment that status is read, the device has not yet received a single DA
  byte — there is nothing whose signature could be verified. The
  parameter-stage checks in the mtkclient table are declarative (0x1D14
  sig_len > len, 0x1D15 sig_len zero while DAA is active, 0x1D0D SLA,
  etc.). Real DA signature verification is only possible after the complete
  data transfer — in the tail of the reply (checksum + final status), which
  `sendDaImage` already reads after the transfer; a real signature failure
  would appear THERE (the 0x2001 `DA_IMAGE_SIG_VERIFY_FAIL` family).
- So the 28 Nov device data proves NOTHING about DAA — neither rejection
  nor acceptance. The DAA gate on the healthy reference unit (config
  0x00000005: SBC on, SLA off, DAA on) remains an open question that can
  only be answered by retesting after the fix below.

## 6. A side defect found along the way: JUMP_DA

`mtk_preloader.py:708` `jump_da`: write the address (BE), `rdword()` must
== the address, then the `rword()` status MUST be 0. `BromClient.jumpDa`
(`:421`) only reads the 4-byte dword and interprets dword == address as
success — the u16 status after it is not read (potentially leaving leftover
bytes to pollute the next sync probe, plus a false positive if that dword
was an echo). It enters the fix specification as a secondary item.

## 7. FIX SPECIFICATION (not yet built — next bundle)

**F1 — consume the SEND_DA parameter echoes** (`BromClient.sendDaImage`,
`BromClient.kt:448-456`): replace the three plain `write(be32(...))` calls
with the `writeEcho32(...)` that already exists in the same class (`:544`):

```kotlin
if (!sendCmd(CMD_SEND_DA)) return false
if (!writeEcho32(sendAddr)) { log("SEND_DA: load-address echo mismatch — aborting."); return false }
if (!writeEcho32(payload.size)) { log("SEND_DA: length echo mismatch — aborting."); return false }
if (!writeEcho32(sigLen)) { log("SEND_DA: sig_len echo mismatch — aborting."); return false }
val statusAfterParams = readStatus()
```

After that, `readStatus()` reads the REAL parameter-stage status; if it is
!= 0, log it with the status name (the `BromReadOnlyLogic.statusName` table
/ the ErrorCodes equivalent) and abort — that is the point where a real
device rejection (if any) would first become visible. Special handling for
0x1D0D (SLA) is NOT added in this bundle (SLA off on the healthy reference
unit is proven; adding an SLA path is a different scope).

**F2 — fix the extraction log line** (`BromClient.kt:397-402`): make it ONE
whole format literal with 5 specifiers for 5 arguments:

```kotlin
log("SEND_DA: AllInOne container detected — DA1 region of HW entry 0x%04X extracted: %d bytes @0x%08X (sig %d bytes) from a %d-byte file."
    .format(extraction.entryHwCode, payload.size, sendAddr, sigLen, daBytes.size))
```

Expected result in the log: `HW entry 0x6833 extracted: 334360 bytes
@0x00200000 (sig 256 bytes) from a 771152-byte file.`

**F3 — JUMP_DA reads the tail status** (`BromClient.jumpDa`, `:421`): after
the reply dword == the target address, read `readStatus()` and require 0
(men
...[truncated 2559 chars]
