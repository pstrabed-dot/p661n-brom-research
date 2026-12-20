> **Archive note:** This is an early-research document, translated in full from the original working notes. Verdicts here may have been superseded. For the current status, see the repository [README](../../README.md).

# JUMP_DA dissection — final verdict (28 Nov 2026)

Question: after SEND_DA was received in full (final status 0x0000, DAA passed)
in a PRELOADER session with MT6833_2.bin, why was JUMP_DA "not OK status"
according to the app (reply dword=0x00002000, status u16=0x2000), why did
a DA-mode device 0x2001 never appear, and what is the 0xC0 byte that
answered the second SEND_DA attempt in the same session?

**VERDICT: The jump SUCCEEDED on the device and DA1 IS ALIVE on the same
port. There are two chained app defects: (1) `parseJumpDaReply`
reads the JUMP_DA reply dword as LITTLE-endian even though the device
answers BIG-endian — the device reply bytes `00 20 00 00` are the echo
of address 0x00200000, EXACTLY what mtkclient requires, but the LE parse
produces 0x00002000, so the app declares the jump failed and
stops reading; (2) after that the app goes looking for a NEW USB device
with PID 0x2001 for the DA session, even though for this DA (and for
both mtkclient DA families, legacy and xflash alike) DA1 stays on
the same USB connection and sends the 0xC0 sync byte on that port —
the 0xC0 byte that "interfered with" the second SEND_DA attempt at 12:45:17 is
precisely that DA1 sync byte. Confidence: same-connection topology
±95% (two independent reference flows + the usb_ids classification + the device log);
jump succeeded on the device ±90% (the BE address echo matches exactly +
the next byte on that port is exactly the expected sync byte;
the tail status was never read by the app — see §3 — so status==0
is concluded from DA1's behaviour, not read directly).**

---

## 1. JUMP_DA wire format — reference vs app

### Reference: mtkclient `mtk_preloader.py:708` `jump_da(addr)`

```python
if self.echo(self.Cmd.JUMP_DA.value):     # JUMP_DA = 0xD5 (not 0xD8;
                                          # 0xD8 = GET_TARGET_CONFIG)
    self.usbwrite(pack(">I", addr))       # address written BE, WITHOUT reading an echo
    resaddr = self.rdword()               # 4 bytes BIG-endian (devicehandler.py:104
                                          # rdword: little=False -> unpack(">I"))
    if resaddr == addr:
        status = self.rword()             # 2 bytes BIG-endian (devicehandler.py:116)
        time.sleep(0.1)                   # "Do NOT read status after sleep!"
        if status == 0: return True
```

So the valid byte sequence is: `D5` (echoed) → write `00 20 00 00` →
the device replies `00 20 00 00` (address echo, BE) → `00 00` (status, BE).
There is no other interpretation in the reference. (`jump_da64`, 0xDE, is the 64-bit variant
with an additional mode byte — not used for this 32-bit DA1.)

### App: `BromClient.jumpDa` (BromClient.kt:429) + `BromReadOnlyLogic.parseJumpDaReply` (BromReadOnlyLogic.kt:456)

- `sendCmd(0xD5)` — same as the reference (write + read 1 echo byte). ✓
- `write(be32(loadAddress))` — same as the reference. ✓
- `read(4)` then parse: `dword` is assembled **LE** (`reply[i] shl (8*i)`,
  BromReadOnlyLogic.kt:460-461) and `legacyStatusU16` = u16 **LE** from
  the first two bytes. The code comment calls this the "spec §5 interpretation
  (mtk_preloader.py jump_da)" — the function citation is correct, the endianness is
  reversed: the reference `rdword()` is BE.
- Because the parse declares a mismatch, `jumpDa` does `return false` BEFORE
  reading the tail status (F3) — the real status is never consumed.

### Byte-stream arithmetic on the recorded device reply

Device log (two independent sessions, 12:42:54 & 12:44:59, identical):
`reply dword=0x00002000; status u16=0x2000`.

| Device bytes (in order) | `00` | `20` | `00` | `00` |
|---|---|---|---|---|
| BE read (reference) | dword = **0x00200000 == address ✓** | | | |
| LE read (app) | dword = 0x00002000 ✗; u16[0..1] LE = 0x2000 ✗ | | | |

The only byte arrangement that produces both of those log numbers is
`00 20 00 00` — a perfect BE address echo. The device answered exactly
as the reference requires; the app misread it. This pattern
is the twin of the two previous echo bugs (handshake v1.1.0, SEND_DA
v1.2.0): the same defect family — a read assumption diverging from the
MediaTek echo/BE protocol — this time in the parse endianness, not in
echo consumption.

## 2. Topology after the jump — DA1 does NOT re-enumerate; it syncs on the same connection

### Both mtkclient DA families agree

**Legacy** — `dalegacy_lib.py:596-605` (`upload_da1`):

```python
if self.mtk.preloader.send_da(da1address, da1size, da1sig_len, da1):
    if self.mtk.preloader.jump_da(da1address):
        sync = self.usbread(1)              # the SAME connection
        if sync != b"\xC0":
            self.error("Error on DA sync"); return False
        # continue: read NAND_INFO (u32 BE), NAND id, EMMC_INFO, write
        # Rsp.ACK (0x5A, dalegacy_param.py:139), read 3 ack bytes,
        # set_stage2_config(), then brom_send() DA2 THROUGH DA1 —
        # all on the same port.
```

**XFlash** — `xflash_lib.py:981-993` (`upload_da1`): the same sequence —
`jump_da(...)` then `sync = self.usbread(1)`, require `b"\xC0"`, then
`self.sync()` (SYNC_SIGNAL), `setup_env()`, `setup_hw_init()` — also on
the same connection. This is the sequence the app's
`DaSessionClient.syncSession()` imitates (0xC0 → SYNC_SIGNAL → SETUP_ENVIRONMENT → SETUP_HW_INIT_PARAMS);
its session protocol is not wrong — only its transport is (§4).

Family selection in mtkclient (`mtk_daloader.py:243` `set_da`):
default **LEGACY**; XFLASH only if the preloader capability
(PL_CAP0_XFLASH_SUPPORT + blver > 1) or the chipconfig declares it; XML
if loader v6. The family determines the LANGUAGE after the sync byte, not
the topology: in both families the host reads 0xC0 on the old port. (The
XML path is a different boot mechanism and is not this file.)

The only "reconnect" in the legacy flow appears LATER and is an
explicit protocol step: after DA2 is alive, `check_usb_cmd()` can request
USB high-speed (`set_usb_cmd` + close/open the port on the DA's command,
dalegacy_lib.py:660-681) — not a blind PID hunt, and not at the
DA1 stage.

### PID 0x2001 is not "DA mode" in the reference

`mtkclient/config/usb_ids.py:5-9`: 0x2000 AND 0x2001 are both
classified `# MTK Preloader` (identical handling, -1). In mtkclient
0x2001 is merely a preloader-port PID variant on some devices — not
a re-enumerated DA device class. In the healthy reference unit's device log, the target device
NEVER appeared as 0x2001; it stayed enumerated
as 0x2000 until 12:45:19 (after the 12:44:59 jump) and then detached —
consistent with DA1 alive for ±20 seconds on the old port and then exiting
(DA1 timeout/watchdog), followed by a short preloader burst = a normal boot
of the healthy reference unit.

### The 0xC0 byte at 12:45:17 — hypothesis PROVEN (as far as the log evidence allows)

Second-session sequence: jump at 12:44:59 (correct BE echo, misread by the
app) → 12:45:10 the project owner pressed "Connect DA Session" (scan for 0x2001,
nothing) → 12:45:17 the project owner repeated Send DA on the BromClient connection
that was still open: `sendCmd` wrote 0xD7 and read 1 "echo" byte →
**0xC0**. At that point the peer on that port was no longer the preloader
(a still-living preloader would echo 0xD7 with 0xD7, like
every previous command). The first byte waiting on that port
is exactly the byte both reference flows require as the sign that DA1 is alive.
The first session reproduces exactly the same pattern (jump 12:42:54 →
retry 12:43:02 answered 0xC0 → retry 12:43:12 silent → detach 12:43:15).
Conclusion: **DA1 was alive on the same port and its sync byte was never
consumed by the app** — the app abandoned it to hunt for a
device that does not exist.

## 3. What CANNOT be established from the log (recorded honestly)

- **The JUMP_DA tail status was never read.** `BromClient.read()`
  (BromClient.kt:191) reads into a 4096-byte scratch and discards
  the excess bytes from that transfer (`take = minOf(n, count - got)`).
  So two possibilities cannot be distinguished from the log: (a) the preloader
  sent status `00 00` and those bytes were discarded/left
  unread; or (b) this preloader implementation does not send a tail status
  on JUMP_DA. What is certain: the first byte read after that
  on that port is 0xC0, so the status (if any) did not block the
  sync. Fixes J3+J6 close this uncertainty permanently
  (buffered reader + raw-byte log).
- **This file's DA1 family (legacy vs xflash) is not yet proven on
  the device.** The container structure (region[1] DA1 + region[2] DA2) and
  the mtkclient default point to legacy; the post-sync language is completely
  different (legacy: DA1 immediately streams NAND/eMMC info and then waits for
  ACK 0x5A + stage-2 config + DA2 via brom_send; xflash: DA1 waits for
  SYNC_SIGNAL). The raw bytes after 0xC0 on the next test
  will decide it in a single run (J5).
- **BROM status endianness in general**: every status the app has ever
  read was 0x0000 (LE/BE symmetric), so the app's LE choice
  on other commands has never been distinguished by the device. The reference
  reads ALL statuses with BE rword. The fix bundle only
  touches JUMP_DA (J2); the global question is left open and
  recorded, not guessed.

## 4. Map of the app's gaps (Q3)

1. `BromReadOnlyLogic.parseJumpDaReply` (BromReadOnlyLogic.kt:456-464):
   LE dword parse — the root of the failure. `matchesAddress` is the verdict
   `jumpDa` uses.
2. `BromClient.jumpDa` (BromClient.kt:429-458): the tail status (F3) is only
   read if `matchesAddress` — gated behind the wrong
   parse, so it never runs; and its `readStatus()` is LE whereas
   the reference rword is BE.
3. `BromClient.read()` (BromClient.kt:191-205): discards excess bytes
   per transfer — a byte-accounting hazard for ALL commands, and
   the suspect for discarding the tail status/sync in one of the sessions.
4. `MainActivity.kt:5741` actually ALREADY installs the correct
   continuation: if `jumpDa()` is true → `brom.probeDaSync()` (BromClient.kt:712,
   a raw read on the same connection). That path is never reached
   because of item 1. `probeDaSync` itself reads with the same
   scratch-and-discard pattern (item 3) — it must sit on top of the buffered reader
   so DA1's info bytes are not discarded along with it.
5. "Connect DA Session" (MainActivity.kt:5214-5216): scans
   `deviceList` ONLY for VID 0x0E8D / PID 0x2001, opens a
   NEW UsbDeviceConnection, and `DaSessionClient.open()` claims the
   interface on that new connection. The section's explanatory text even
   asserts "the old BROM connection is no longer valid" — a mistaken design
   assumption for this DA (derived from the session spec's connection
   model; this file's reference stays on the old port). For T3a to sync
   with a DA that lives on the BromClient connection: the transport must
   be handable-over — DaSessionClient needs an attach mode to the
   connection+endpoint already claimed (without openDevice/re-claiming;
   two claims on one interface from two connections are not valid on
   Android), and that button must prefer that live transport
   if the jump + 0xC0 are already proven, with the 0x2001 scan
   demoted to an honestly labelled fallback.

## 5. FIX SPECIFICATION (not yet built — next bundle)

**J1 — JUMP_DA parse endianness** (`BromReadOnlyLogic.parseJumpDaReply`):
the dword is read BIG-endian (`00 20 00 00` → 0x00200000); `matchesAddress =
(dwordBE == loadAddress)`. The dual LE interpretation is removed; the "spec
interpretation" comment is corrected. The reply is still required to be a full 4 bytes.

**J2 — jumpDa read order imitates the reference exactly** (`BromClient.jumpDa`):
sendCmd(0xD5) → write(be32(addr)) → read BE dword (require == address) →
read u16 **BE** status (require 0) — the status is read without any other parse
condition and is ALWAYS consumed. Add BE read helpers (rdwordBE/
rwordBE) in BromClient; do NOT change the LE readStatus of other commands
in this bundle (see §3 item 3 — there is no distinguishing evidence yet, the other
paths are proven to work as they are).

**J3 — buffered reader** (`BromClient`): replace the scratch-and-discard pattern
with a persistent byte queue: the single bulkTransfer puller
puts all bytes into a FIFO; `read(n)` serves exactly n bytes from the
FIFO. All existing callers keep their signatures. `probeDaSync`
is rebuilt on top of the FIFO (consuming exactly 1 byte for the sync).

**J4 — consume the sync immediately after the jump** (MainActivity Send DA
path + BromClient): as soon as jumpDa is true, WITHOUT waiting for a tap from the
project owner, read the sync byte from the FIFO (timeout ±4 s, sam
[the original working notes end here, mid-sentence]
