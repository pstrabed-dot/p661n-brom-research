> **Archive note:** This is an early-research report, translated in full from the original notes. For the current status and verdicts, see the repository [README](../../README.md).

# Wave 6 — MT6833 Read-Only DA Command Specification (Session After DA1 Is Running)

Date: 27 Nov 2026. Read-only; the only writing from this task is this file.
Purpose: the implementation contract for the **"Device Info via DA" v1.0** feature (read-only) —
which commands may be sent after `JUMP_DA` succeeds, their exact byte/XML formats,
their exact response formats, and the blacklist of commands that must not be touched.

## Sources and how to read the references

All claims are referenced as `file:line` relative to two local repository roots:

- `P/` = the Penumbra source tree (local research notes) (Rust, crate `penumbra-mtk` + CLI app).
  Example: `P/core/src/da/xflash/cmd.rs:39` = that file, line 39.
- `M/` = the mtkclient source tree (local research notes) (Python).
  Example: `M/Library/DA/xflash/xflash_lib.py:448`.
- Context: `references/gel5-C-preloader-da.md` (preloader/BROM path, DAA verdict) and
  `references/RE-PENUMBRA-RINGKAS.md` in the same folder as this file.

Stage abbreviations: **DA1** = the stage-1 Download Agent (sent by `SEND_DA 0xD7` +
`JUMP_DA 0xD5` from preloader/BROM); **DA2** = the stage-2 booted from DA1 via
the `BootTo` command. "DA1 only" in this document means: the session stops after DA1
synchronization, DA2 is **not** uploaded.

---

## 0. Which protocol for MT6833 — verdict from the code

1. mtkclient sets MT6833 (hw_code `0x989`, dacode `0x6833`) to DA mode
   **XFlash (V5)**: `damode=DAmodes.XFLASH`, with `DAmodes.LEGACY=3, XFLASH=5, XML=6`
   — `M/config/brom_config.py:1686-1691` (efuse_addr `0x11C10000` on line 1686,
   damode on 1687) and `M/config/brom_config.py:1-4`.
2. Penumbra does not choose the protocol from the SoC, but from **the version of the DA entry
   inside the supplied DA file**: `DaVersion::V5 → XFlash`, `V6 → Xml`, `V3 → rejected`
   — `P/core/src/device.rs:422-441` (function `init_da_protocol`, mapping on lines 436-440).
3. Practical consequence: for the circulating Transsion MT6833 DA pair, the main path
   v1.0 must implement is **XFlash/V5**; the XML/V6 path is only relevant
   if the DA file supplied by the project owner turns out to be version V6. The Penumbra RE also records the
   P661N DA as "generally V5/XFlash" — `RE-PENUMBRA.md:62` (local research notes).
   The exact version kind of the Transsion 2025-02-11 DA file owned by the project owner **cannot be
   read from the source code of either repository** → see HOLE-1.
4. Unchanged prerequisite from Wave 5: DA1 only runs if it passes DAA
   (Transsion-signed DA); this document assumes DA1 is **already** running.

---

## 1. Shared framing (both protocols ride the same packet)

Both DA protocols use the same 12-byte packet header:

```
[0..4]   magic     u32 LE = 0xFEEEEEEF
[4..8]   data_type u32 LE : 1 = Flow, 2 = Message (DA log)
[8..12]  length    u32 LE = number of payload bytes after the header
```

- Definition + format diagram: `P/core/src/da/protocol.rs:23-24` (MAGIC) and
  `P/core/src/da/protocol.rs:51-68` (PacketHeader). For a `Message` packet, the payload
  begins with 4 priority bytes followed by the log content; `length` includes those 4 bytes
  (`P/core/src/da/protocol.rs:60-62`).
- All XFlash protocol integers are **little-endian fixed-int** (serialization
  configuration `Le` = LittleEndian + FixInt): `P/core/src/traits.rs:16-21`.
  XFlash command codes are also sent LE: `P/core/src/da/xflash/cmd.rs:115-124`.
- mtkclient is identical: header `pack("<III", MAGIC, datatype, length)`, magic checked
  as `0xFEEEEEEF` on read — `M/Library/DA/xflash/xflash_lib.py:102-128`.

---

## 2. Minimal session sequence

### 2A. XFlash (V5) — exact Penumbra `upload_stage1` sequence

Main source: `P/core/src/da/xflash/protocol.rs:215-281` (`upload_stage1`),
cross-checked against mtkclient `M/Library/DA/xflash/xflash_lib.py:952-1000` (`upload_da1`)
and `M/Library/DA/xflash/xflash_lib.py:903-932` (`sync`/`setup_env`/`setup_hw_init`).

| # | Step | Exact bytes / content | Reference |
|---|---------|-------------------|---------|
| 1 | (prerequisite) preloader-stage `SEND_DA` + `JUMP_DA` complete | out of scope for this file; see gel5-C | — |
| 2 | Read **1 sync byte** from DA1; must be `0xC0`, otherwise the session fails (`InvalidSyncByte`) | `sync_byte != 0xC0 → error` | `P/core/src/da/xflash/protocol.rs:234-242`; mtkclient the same: `sync != b"\xC0" → "Error on DA sync"` — `M/Library/DA/xflash/xflash_lib.py:982-985` |
| 3 | Send a Flow packet containing `SYNC_SIGNAL` | Flow header length=4 + u32 LE `0x434E5953` (`SYNC_SIGNAL`, the ASCII spelling "SYNC" byte-reversed) | `P/core/src/da/xflash/protocol.rs:244-246`; value `P/core/src/da/xflash/cmd.rs:22`; mtkclient `M/Library/DA/xflash/xflash_param.py:3` |
| 4 | Send `SETUP_ENVIRONMENT 0x010100` + 20-byte `EnvParams`: 5× u32 LE `{da_log_level, log_channel, system_os, ufs_provision=0, reserved=0}`; log_channel: 1=UART, 2=USB, 3=both; system_os: 0=Windows, 1=Linux | struct `P/core/src/da/xflash/structs.rs:44-51`; sending `P/core/src/da/xflash/protocol.rs:248-261`; mtkclient `pack("<IIIII", …)` — `M/Library/DA/xflash/xflash_lib.py:909-924` |
| 5 | Send `SETUP_HW_INIT_PARAMS 0x010101` + 4 zero bytes | `P/core/src/da/xflash/protocol.rs:263`; mtkclient `M/Library/DA/xflash/xflash_lib.py:926-932` |
| 6 | Read status; accepted if status == `0x434E5953` (SYNC_SIGNAL) | `status_any!(…, Cmd::SyncSignal)` — `P/core/src/da/xflash/protocol.rs:265-267`; mtkclient: `xread() == pack("<I", SYNC_SIGNAL)` — `M/Library/DA/xflash/xflash_lib.py:991-994` |
| 7 | EMI/DRAM: ask `GET_CONNECTION_AGENT` (devctrl `0x04000A`); if the answer is `"preloader"` done; if `"brom"` send `INIT_EXT_RAM 0x01000A` + (u32 LE EMI length + EMI data from the preloader) | `P/core/src/da/xflash/protocol.rs:269, 283-312` |
| 8 | devctrl `SET_CHECKSUM_LEVEL 0x020003` with param u32 LE `0` (NONE) | `P/core/src/da/xflash/protocol.rs:270`; mtkclient `M/Library/DA/xflash/xflash_lib.py:241-244, 1106` |
| 9 | (Penumbra) `GET_PACKET_LENGTH` — see §3.1; mtkclient defers this until the first read/write operation | `P/core/src/da/xflash/protocol.rs:398` |

**"DA1 only" stopping point (XFlash): after step 8/9.** After this point Penumbra
immediately `BootTo`s DA2 (`P/core/src/da/xflash/protocol.rs:400-419`), and so does mtkclient
(`boot_to` DA2 at `M/Library/DA/xflash/xflash_lib.py:1152-1167`).

**Safest first info command after synchronization (XFlash):**
`GET_CONNECTION_AGENT` — it is already step 7 in both implementations, pure
text, touching no storage. After it `GET_PACKET_LENGTH`, then the
`GET_EMMC_INFO`/`GET_UFS_INFO` family (§3.2) — mtkclient proves all three are answered by DA1
because they are used **before** DA2 is uploaded to look for EMI
(`M/Library/DA/xflash/xflash_lib.py:1107, 1111-1120`).

### 2B. XML (V6) — exact Penumbra `upload_stage1` sequence

Source: `P/core/src/da/xml/protocol.rs:281-320`; mtkclient
`M/Library/DA/xmlflash/xml_lib.py:271-327` (`upload_da1`) — the order is the same.

1. `SEND_DA` + `JUMP_DA` (same as XFlash).
2. **There is no `0xC0` byte.** The XML DA1 greets with a packet containing
   `<command>CMD:START</command>`; the host replies `OK\0` (lifetime mechanism in §4.0).
   mtkclient: after `jump_da`, `get_command_result()` must yield
   `CMD:START` — `M/Library/DA/xmlflash/xml_lib.py:308-316`.
3. `CMD:SET-RUNTIME-PARAMETER` (XML version `1.1`): args `checksum_level=NONE`,
   `battery_exist=AUTO-DETECT`, `da_log_level`, `log_channel` (`USB`/`UART`),
   `system_os` (`LINUX`/`WINDOWS`), plus section `adv/initialize_dram=YES`
   — struct `P/core/src/da/xml/cmd.rs:89-104`; mtkclient
   `M/Library/DA/xmlflash/xml_cmd.py:98-136`.
4. `CMD:HOST-SUPPORTED-COMMANDS` with
   `host_capability = "CMD:DOWNLOAD-FILE^1@CMD:FILE-SYS-OPERATION^1@CMD:PROGRESS-REPORT^1@CMD:UPLOAD-FILE^1@"`
   — `P/core/src/da/xml/cmd.rs:106-113`.
5. `CMD:SET-HOST-INFO` (`<info>` = free host string) — `P/core/src/da/xml/cmd.rs:118-122`.
6. `CMD:NOTIFY-INIT-HW` — the host waits for the HW/DRAM initialization progress report to finish
   (`xmlcmd_p!` = command + progress-report + ack CMD:END) — `P/core/src/da/xml/protocol.rs:309-310`,
   macro `P/core/src/da/xml/macros.rs:27-36`.
7. Try handling DA1-stage SLA: `CMD:GET-SYS-PROPERTY` key `DA.SLA`; an
   `ERR!UNSUPPORTED` answer is tolerated — `P/core/src/da/xml/protocol.rs:312-317, 905-918`.

**"DA1 only" stopping point (XML): after step 7.** Penumbra after that
`BootTo`s DA2, then repeats `HOST-SUPPORTED-COMMANDS` + `NOTIFY-INIT-HW` in DA2
— `P/core/src/da/xml/protocol.rs:608-646`.

**Safest first info command (XML):** `CMD:GET-SYS-PROPERTY`
(already step 7). The first "heavy" info command (`CMD:GET-HW-INFO`) in both
implementations is only called **after DA2 is up** — see §5.

### 2C. XFlash status mechanics (applies to all §3 commands)

- Every `send_data` ends with reading a **status packet**: 4-byte u32 LE payload;
  `0` = success; `0x434E5953` is accepted specifically at the synchronization point; other values
  are mapped to the error table in §6 — `P/core/src/da/xflash/protocol.rs:90-106, 465-494`.
- **devctrl** pattern (all `GET_*`/`SET_*` commands): send a `DEVICE_CTRL
  0x010009` packet, send a sub-command-code packet, then (with no param) read one data packet,
  then read status — `P/core/src/da/xflash/protocol.rs:108-126`. mtkclient is exactly
  the same and records `0xC0010004` (unsupported ctrl code) as an answer that
  does **not** need to be reported as an error — `M/Library/DA/xflash/xflash_lib.py:190-204`.
- A data packet from the DA is read as: 12-byte header (skipping `Message`/log packets),
  then `length` payload bytes — `P/core/src/da/xflash/protocol.rs:157-172, 446-459`.
- Large data transfers (upload from the DA): repeatedly read data packets; after each packet
  the host sends a packet containing u32 `0` as an ack, until the requested byte count is
  reached — `P/core/src/da/xflash/protocol.rs:554-602`.
- Long-operation progress codes: `0x40040004` = tick (followed by a u32 percent packet),
  `0x40040005` = done — `P/core/src/da/xflash/protocol.rs:70-72, 604-663`;
  mtkclient uses the same constants on the format path
  `M/Library/DA/xflash/xflash_lib.py:369-376`.

---

## 3. Read-only commands — XFlash (V5, the main MT6833 path)

Complete command codes: `P/core/src/da/xflash/cmd.rs:21-113` and the Python copy
`M/Library/DA/xflash/xflash_param.py:1-74` (values identical).

### 3.1 `GET_PACKET_LENGTH` — devctrl `0x040007` (DA1 ✓)

- Request: devctrl pattern §2C, no param.
- Response: 8 bytes = `{write_pkt_len u32 LE, read_pkt_len u32 LE}`
  — struct `P/core/src/da/xflash/structs.rs:27-32`; parsing
  `P/core/src/da/xflash/protocol.rs:200-213`; mtkclient `unpack("<II", resp)`
  — `M/Library/DA/xflash/xflash_lib.py:623-636`.
- Use: determines the chunk size of all subsequent transfers (host fallback default
  `0x8000` if not yet known — `P/core/src/da/xflash/protocol.rs:476`).

### 3.2 Storage info — devctrl `GET_EMMC_INFO 0x040001` / `GET_UFS_INFO 0x040004` (DA1 ✓)

The host tries eMMC first, then UFS; a response that fails parsing or whose kind does not match
is treated as "not that storage" — `P/core/src/da/xflash/storage.rs:132-153`.

**eMMC response — 96 core bytes, all LE** (struct `EmmcInfo`,
`P/core/src/storage/emmc.rs:12-39`; mtkclient parsing identical per-offset at
`M/Library/DA/xflash/xflash_lib.py:440-458`):

| Offset | Field | Type |
|--------|-------|------|
| 0x00 | `kind` (must be 1=EMMC or 2=SDMMC, otherwise the response is rejected — `P/core/src/storage/emmc.rs:111`) | u32 |
| 0x04 | `block_size` | u32 |
| 0x08 | `boot1_size` | u64 |
| 0x10 | `boot2_size` | u64 |
| 0x18 | `rpmb_size` | u64 |
| 0x20 | `gp1_size` | u64 |
| 0x28 | `gp2_size` | u64 |
| 0x30 | `gp3_size` | u64 |
| 0x38 | `gp4_size` | u64 |
| 0x40 | `user_size` | u64 |
| 0x48 | `cid` | 16 bytes |
| 0x58 | `fwver` | 8 bytes |

Newer DA extensions add 8 bytes of `EmmcInfoExt` {`pre_eol_info u8`,
`life_time_est_a u8`, `life_time_est_b u8`, `reserved u8`, `lifetime_status u32`}
— `P/core/src/storage/emmc.rs:41-50, 115-121`. Total size = sum of all sections
(user+boot1+boot2+rpmb+gp1..gp4) — `P/core/src/storage/emmc.rs:138-147`.

**UFS response:** two variants depending on response length (`P/core/src/storage/ufs.rs:68-87`):
- V1 (56 bytes): `kind u32` (must be `0x30`), `block_size u32`, `lu0_size u64`,
  `lu1_size u64`, `lu2_size u64`, `cid[16]`, `fwver[4]` — `P/core/src/storage/ufs.rs:44-54`.
- V2 (200 bytes): `kind u32`, `block_size u32`, `lu0/lu1/lu2 u64`, `vendor_id u16`,
  `cid[20]`, `fwver[8]`, `serial[132]`, `reserved[8]` — `P/core/src/storage/ufs.rs:12-25`.
  Penumbra requires a payload ≥ `0xC8` (200) bytes to accept UFS
  — `P/core/src/storage/ufs.rs:134-144`.
- ⚠️ **LU order differs between implementations:** mtkclient reads the first three u64s
  as `lu2, lu1, lu0` (reversed from Penumbra) —
  `M/Library/DA/xflash/xflash_lib.py:542-548`. One of the two differs from
  real DA behavior; for MT6833/P661N there is no device evidence yet → HOLE-4.
  The v1.0 implementation must verify this order on the first device log.
- Section codes (used in §3.4): eMMC `Boot1=1, Boot2=2, Rpmb=3, Gp1=4..Gp4=7, User=8`
  — `P/core/src/storage/emmc.rs:53-75`; UFS `Lu0=1, Lu1=2, Lu2=3 (user), Lu3=4 (rpmb)`
  — `P/core/src/storage/ufs.rs:90-109`. Storage type codes: `EMMC=1, SDMMC=2,
  NAND=0x10…, UFS=0x30` — `P/core/src/storage/common.rs:115-128`.

### 3.3 PGPT / partition list (needs DA2 in practice — see §5)

There is no single "give me the partition list" command. The chain:

1. devctrl `GET_PARTITION_TBL_CATA 0x040009` → u32 LE response: `0x64` = GPT,
   `0x65` = PMT — enum `P/core/src/da/xflash/structs.rs:10-18`; usage
   `P/core/src/da/xflash/protocol.rs:782-786`; mtkclient
   `M/Library/DA/xflash/xflash_lib.py:613-621`.
2. If GPT: the host **reads the partition named `PGPT`** (32 KiB) via the by-name §3.4
   (§3.5), on failure tries `SGPT` (the last 32 KiB of the user section), then parses the GPT
   **on the host** — `P/core/src/da/storage.rs:21-63`. Two synthetic entries are added by the
   host from storage info: `preloader` (boot1 size, Boot1 section) and
   `preloader_backup` (boot2) — `P/core/src/da/storage.rs:9-19`.
3. **Host-side GPT structure** (`P/core/src/storage/gpt.rs`):
   - GPT block size read: `GPT_SIZE = 32 KiB`, max 128 entries
     — `P/core/src/storage/gpt.rs:13-17`.
   - 92-byte header at one-sector offset from the block start (PGPT) — signature
     `"EFI PART"`; sector-size detection tries {512, 1024, 2048, 4096, 8192}
     — `P/core/src/storage/gpt.rs:37-56, 168-189`.
   - Header fields (all LE): `signature[8], revision u32, header_size u32,
     header_crc32 u32, reserved u32, current_lba u64, backup_lba u64,
     first_usable_lba u64, last_usable_lba u64, disk_guid[16],
     part_entry_lba u64, num_entries u32, entry_size u32, part_array_crc32 u32`
     — `P/core/src/storage/gpt.rs:37-56`.
   - 128-byte partition entry: `part_type_guid[16], unique_guid[16], start_lba u64,
     end_lba u64, attributes u64, name[36] u16 UTF-16LE` (name NUL-terminated)
     — `P/core/src/storage/gpt.rs:74-92`.
   - Conversion: `address = start_lba × sector_size`;
     `size = (end_lba − start_lba + 1) × sector_size`
     — `P/core/src/storage/gpt.rs:191-219`.
   - Mandatory validation before trusting it: header CRC32 **and** entry-array CRC32 must
     match — `P/core/src/storage/gpt.rs:221-224`.
   - mtkclient's parser is equivalent: header/entry at
     `M/Library/Partitions/gpt.py:42-71` (name = `ustring(72)` = 36 UTF-16);
     its fetch flow goes through the read handler at `M/Library/partition.py:153-188`.

### 3.4 Read flash by address — `READ_DATA 0x010005` ("readoffset")

- Request: command packet `0x010005` (main command, **not** devctrl), then a
  56-byte `FlashOpParams` param packet: `storage_type u32 LE, partition_type u32 LE,
  addr u64 LE, size u64 LE, nand_param[32] = 0` — struct
  `P/core/src/da/xflash/structs.rs:34-42`; flow `P/core/src/da/xflash/flash.rs:29-58`.
  mtkclient: `pack("<IIQQ", storage, parttype, addr, size)` + 32 zero NAND-extension bytes
  — `M/Library/DA/xflash/xflash_lib.py:687-704`.
- Response: status `0`, then data streams following the §2C upload pattern for exactly `size`
  bytes — `P/core/src/da/xflash/flash.rs:51-53`.
- This is the command behind the CLI `readoffset` (section always = user section) —
  `P/app/src/cli/commands/device/readoffset.rs:57-71`.

### 3.5 Read partition by name — `UPLOAD 0x010002` ("readflash"/"readall")

- Request: command packet `0x010002`, then a packet containing **the partition name as raw
  ASCII bytes** (packet length = name length; there is no NUL terminator in the code)
  — `P/core/src/da/xflash/flash.rs:173-203`.
- Response: one data packet containing **the partition size as u64 LE**, status `0`, then the partition
  data streams in the §2C upload pattern — `P/core/src/da/xflash/flash.rs:187-198`.
- The CLI `readflash` actually calls this by-name path (not §3.4) —
  `P/app/src/cli/commands/device/readflash.rs:62`; `readall` repeats it for
  all PGPT entries — `P/app/src/cli/commands/device/readall.rs:65-90`.

### 3.6 Active slot — `getactiveslot` (not a DA command; read `misc`/`para`)

- **There is no slot opcode in either protocol.** The host reads the `misc`
  partition (fallback: `para`) via §3.5, then parses the BootControl structure from its contents
  — `P/core/src/device.rs:643-670`.
- mtkclient gives the concrete numbers: slot suffix = bytes `[0x800..0x802]` of the partition
  contents, UTF-8 decoded (`"_a"`/`"_b"`; two NUL bytes = no slot)
  — `M/Library/DA/mtk_da_handler.py:1195-1205`.
- Penumbra reads `BootControl` starting at offset `OFFSET_SLOT_SUFFIX` from the external
  `hacc` crate, which is not in the local repository → the Penumbra-version offset value cannot
  be verified locally (HOLE-5). For v1.0 use the mtkclient definition (0x800)
  and treat the result as "read, not yet verified on the P661N".

### 3.7 eFuse read — `READ_EFUSE 0x01000F` (main command)

- Request: command packet `0x01000F`, then a **248 zero-byte** packet (`yield_arg`
  `0xF8`) — `P/core/src/da/xflash/protocol.rs:803-807`.
- Response: one data packet = the raw eFuse blob (length determined by the DA), then the host
  sends a u32 `0` packet as the closer — `P/core/src/da/xflash/protocol.rs:809-815`.
- The blob length is not locked by Penumbra's code; the only size hint is the
  write-side buffer of `0x42D4` bytes (§7) — so the exact length = HOLE-6.
- ⚠️ mtkclient does **not** use this opcode on the XFlash path: `readfuses()` for
  XFLASH is `pass` (empty) — `M/Library/DA/mtk_daloader.py:433-439`. mtkclient's
  eFuse-read path is register peeking via the extension (§3.8):
  `efuse_addr = 0x11C10000` for MT6833 (`M/config/brom_config.py:1686`), the register
  offset list for hw_code `0x989` is at
  `M/config/brom_config.py:200-211` (e.g. `+0x20, +0x30, +0x38, +0x40, +0x44, +0x48,
  +0x4C, +0x50, +0x140…, +0x60, +0x130, +0x120, +0x260…`), read 4 bytes per address
  — `M/Library/DA/mtk_da_handler.py:786-797`.
- The bit semantics per eFuse offset (which bit = SBC/anti-rollback/etc.) are **not**
  defined in either repository → do not display interpretation, only raw hex
  (HOLE-7).

### 3.8 Peek / peek32 / keys — ONLY via DA extension (DA2 + extension payload)

These commands are **not** built-in DA commands. Both require: DA2 already
up, then the extension payload `BootTo`'d to `0x68000000`, answered by an extension ack,
then the DA context sent — Penumbra: `P/core/src/da/xflash/exts.rs:29-94`
(`boot_extensions`, extension address line 45); called only after DA2 +
SLA at `P/core/src/da/xflash/protocol.rs:418-424`. Its CLI itself states
"DA Extensions must be loaded" — `P/app/src/cli/commands/device/peek.rs:37-39`,
`P/app/src/cli/commands/device/peek32.rs:31-34`.

**Penumbra (`da_x.bin` payload), all via the devctrl pattern with `0x0Fxxxx` codes**
— `P/core/src/da/xflash/cmd.rs:101-113`:

| Function | Code | Param | Response |
|--------|------|-------|---------|
| ExtAck | `0x0F0000` | — | ack data |
| ExtSetupDaCtx | `0x0F0001` | 32-byte context struct | — |
| ExtReadMem (peek) | `0x0F0002` | 16-byte `AddressLengthParams` {addr u64 LE, length u64 LE} | data streams in the upload pattern, then status — `P/core/src/da/xflash/exts.rs:182-198` |
| ExtReadRegister (peek32) | `0x0F0004` | addr u32 LE | one data packet, first 4 bytes = u32 LE value — `P/core/src/da/xflash/exts.rs:154-165` |
| ExtKeyDerive (keys) | `0x0F0006` | per-id: {key_type u32 LE, key_len u32 LE}; per-input: + {label_len, salt_len, label, salt} | one data packet = raw key, then status — `P/core/src/da/xflash/exts.rs:333-369` |

**mtkclient (its own extension payload) — DIFFERENT codes, do not mix:**
`CUSTOM_ACK 0x0F0000, CUSTOM_READMEM 0x0F0001, CUSTOM_READREGISTER 0x0F0002,
CUSTOM_WRITEMEM 0x0F0003, CUSTOM_WRITEREGISTER 0x0F0004, CUSTOM_SET_STORAGE 0x0F0005,
CUSTOM_RPMB_SET_KEY 0x0F0006, CUSTOM_RPMB_PROG_KEY 0x0F0007, CUSTOM_RPMB_INIT 0x0F0008,
CUSTOM_RPMB_READ 0x0F0009, CUSTOM_RPMB_WRITE 0x0F000A, CUSTOM_SEJ_HW 0x0F000B`
— `M/Library/DA/xflash/extension/xflash.py:21-33`. Its `custom_read` protocol:
after the devctrl handshake, send addr as u64, send length u32, read data, read
status; max chunk `0x10000` — `M/Library/DA/xflash/extension/xflash.py:372-386`.
`custom_readregister`: send addr u32 + dword count u32, read LE data
— `M/Library/DA/xflash/extension/xflash.py:400-411`.

> Meaning: the number `0x0F0002` means ExtReadMem in the Penumbra world but
> CUSTOM_READREGISTER in the mtkclient world. v1.0 **must not** implement
> peek at all (§5/§8 decision), so this conflict is recorded so nobody
> copies the wrong table in the future.

**The `keys` command (composite, all via the extension):** peek 32 bytes at
`efuse_base+0x90` (pubk), peek 16 bytes at `efuse_base+0x140` (HRID),
read-register at `efuse_base+0x60` (SEC fuse), then derive-key RPMB (256-bit),
FDE (128-bit), TEE (256-bit), ROT (256-bit) — `P/app/src/cli/commands/device/keys.rs:35-64`.
v1.0 classification: **outside read-only v1.0** — it extracts the device's cryptographic keys;
that is not "device info" (§8).

### 3.9 Other read-only devctrl info (all §2C pattern)

From `P/core/src/da/xflash/cmd.rs:65-86` / `M/Library/DA/xflash/xflash_param.py:41-62`,
whose formats are readable in mtkclient:

| Command | Code | Response |
|----------|------|---------|
| `GET_DA_VERSION` | `0x040005` | DA version UTF-8 string — `M/Library/DA/xflash/xflash_lib.py:383-394` |
| `GET_PACKET_LENGTH` | `0x040007` | §3.1 |
| `GET_RANDOM_ID` | `0x040008` | raw bytes — `M/Library/DA/xflash/xflash_lib.py:580-587` |
| `GET_PARTITION_TBL_CATA` | `0x040009` | §3.3 |
| `GET_CONNECTION_AGENT` | `0x04000A` | byte string `"brom"` / `"preloader"` — `M/Library/DA/xflash/xflash_lib.py:330-338`; Penumbra compares exactly `b"preloader"` — `P/core/src/da/xflash/protocol.rs:284-291` |
| `GET_USB_SPEED` | `0x04000B` | byte string (`full-speed`/`high-speed`/…) — `M/Library/DA/xflash/xflash_lib.py:647-655` |
| `GET_RAM_INFO` | `0x04000C` | 24 bytes (6× u32 LE: sram{type,base,size}, dram{type,base,size}) or 48 bytes (6× u64 LE) — `M/Library/DA/xflash/xflash_lib.py:421-438` |
| `GET_CHIP_ID` | `0x04000D` | 10 bytes = 5× u16 LE {hw_code, hw_sub_code, hw_version, sw_version, chip_evolution} — `M/Library/DA/xflash/xflash_lib.py:396-419` |
| `GET_RPMB_STATUS` | `0x040010` | raw bytes (internal format parsed by neither repository) — `M/Library/DA/xflash/xflash_lib.py:510-517` |
| `GET_EXPIRE_DATE` | `0x040011` | raw bytes — `M/Library/DA/xflash/xflash_lib.py:571-578` |
| `GET_DEV_FW_INFO` | `0x040013` | SLA challenge blob: Penumbra parses {version u32, rnd[16], hrid[16], soc_id[32]} from the blob start — struct `P/core/src/da/xflash/structs.rs:73-80`, usage `P/core/src/da/xflash/protocol.rs:879-887` |
| `GET_HRID` | `0x040014` | raw bytes — `M/Library/DA/xflash/xflash_lib.py:589-596` |
| `SLA_ENABLED_STATUS` | `0x040016` | u32 LE; leading `1` = SLA active — `P/core/src/da/xflash/protocol.rs:845-855`; mtkclient `int.from_bytes(resp,'little')` — `M/Library/DA/xflash/xflash_lib.py:638-645` |
| `DA_STOR_LIFE_CYCLE_CHECK` | `0x080007` (Action group, still devctrl) | u32 LE — `M/Library/DA/xflash/xflash_lib.py:607-611` |
| `GET_OTP_LOCK_STATUS 0x04000E`, `GET_BATTERY_VOLTAGE 0x04000F`, `GET_EXPIRE_DATA 0x040006`, `GET_DRAM_TYPE 0x040012`, `GET_ERROR_DETAIL 0x040015` | — | present in both repositories' enums, but **no parser** on the paths read → response format = HOLE-8 |

Stage note: in mtkclient, this whole info family (ram/emmc/nand/nor/ufs/
chip-id/da-version/random-id/usb-speed) is called from `reinit()`, which runs
**after DA2 is up** — `M/Library/DA/xflash/xflash_lib.py:1002-1035, 1177`.
The only ones proven answered by DA1 are those named in §2A steps 7-9 + §3.2. The rest are
"possibly answered by DA1, not proven from the code" → §5.

---

## 4. Read-only commands — XML (V6)

### 4.0 XML session mechanics (mandatory before any command)

- The host command document is formed exactly as:
  `<?xml version="1.0" encoding="utf-8"?><da><version>{1.0|1.1}</version><command>CMD:{NAME}</command><arg>…</arg></da>` + a NUL byte
  — its builder `P/core/src/da/xml/cmd.rs:261-295`; the command name is derived from the
  CamelCase struct name → UPPER-KEBAB (`ReadPartition` → `READ-PARTITION`,
  `GetHwInfo` → `GET-HW-INFO`) by the macro `P/core/penumbra-macros/src/xml_cmd.rs`
  (function `to_cmd_name` at the end of that file); default version `1.0`.
  mtkclient is identical: `M/Library/DA/xmlflash/xml_cmd.py:17-27` (no explicit NUL
  in `create_cmd`; the NUL appears in its raw-string variants, e.g.
  `M/Library/DA/xmlflash/xml_cmd.py:115`).
- Every document is still wrapped in the same **§1 Flow packet** (magic header) —
  `P/core/src/da/xml/protocol.rs:657-698`.
- Per-command handshake (`send_cmd`): (1) wait for a packet containing
  `<command>CMD:START</command>`, reply `OK\0`; (2) send the command document;
  (3) read the ack: exactly `OK\0` or `OK@0x0\0` = accepted; containing
  `ERR!UNSUPPORTED` = command not supported by the DA — `P/core/src/da/xml/protocol.rs:187-279`.
- Per-command closer: wait for a packet containing `<command>CMD:END</command>`, reply
  `OK\0`. If the closing packet contains `<result>ERR</result>`, the message in
  `<arg><message>` is mapped to an error — `P/core/src/da/xml/protocol.rs:198-215`.
  The success-closer variant on write commands contains `<arg><result>OK</result></arg>`
  — `P/core/src/da/xml/flash.rs:158-172`.
- Valued ack: `OK@{value}\0` (decimal in Penumbra) —
  `P/core/src/da/xml/protocol.rs:218-227`. On the upload flow, the DA sends the size
  as `OK@0x{hex}` — `P/core/src/da/xml/protocol.rs:471-481`.
- **Upload-file flow** (all XML read commands end up here): the DA replies with a
  `<command>CMD:UPLOAD-FILE</command>` document containing
  `<arg><checksum>…</checksum><info>…</info><target_file>…</target_file><packet_length>0x…</packet_length></arg>`;
  the host acks `OK\0`; the DA sends `OK@0x{size-hex}`; the host acks; then data streams
  per packet of `packet_length` size with an ack/`OK` handshake around each packet
  — `P/core/src/da/xml/protocol.rs:446-522`; the same structure is parsed by mtkclient
  at `M/Library/DA/xmlflash/xml_lib.py:425-450` and `369-389`.
- **Download-file flow** (host→DA direction, used by write commands & BootTo): a
  `CMD:DOWNLOAD-FILE` document with `packet_length`, host ack, host size ack, etc.
  — `P/core/src/da/xml/protocol.rs:367-444`.

### 4.1 Storage info — `CMD:GET-HW-INFO` (needs DA2 in practice)

- Penumbra request: `GetHwInfo` with no value args — `<target_file>MEM://0x0:0x200000</target_file>`
  — `P/core/src/da/xml/cmd.rs:152-156`.
- Flow: command → upload-file flow → `<da_hw_info>` document → ack CMD:END.
  Penumbra's storage detection reads the `<storage>` tag, then parses per kind
  — `P/core/src/da/xml/storage.rs:13-40`.
- Response document format (real example from the mtkclient docstring,
  `M/Library/DA/xmlflash/xml_lib.py:783-801`):

```xml
<?xml version="1.0" encoding="utf-8"?>
<da_hw_info>
<version>1.2</version>
<ram_size>0x100000000</ram_size>
<battery_voltage>3810</battery_voltage>
<random_id>4340bfebf6ace4e325f71f7d37ab15aa</random_id>
<storage>UFS</storage>
<ufs>
    <block_size>0x1000</block_size>
    <lua0_size>0x400000</lua0_size>
    <lua1_size>0x400000</lua1_size>
    <lua2_size>0xee5800000</lua2_size>
    <lua3_size>0</lua3_size>
    <id>4D54303634474153414F32553231202000000000</id>
</ufs>
<product_id></product_id>
</da_hw_info>
```

- The official per-kind templates are at `M/Library/DA/xmlflash/xml_cmd.py:334-355`:
  eMMC: `<emmc><block_size>0x…</block_size><boot1_size>…</boot1_size><boot2_size>…</boot2_size><rpmb_size>…</rpmb_size><user_size>…</user_size><gp1_size>0</gp1_size>…<id>…</id></emmc>`;
  UFS: `<ufs><block_size>…</block_size><lua0_size>…</lua0_size><lua1_size>…</lua1_size><lua2_size>…</lua2_size><lua3_size>0</lua3_size><id>…</id><ufs_vendor_id>0x…</ufs_vendor_id><ufs_cid>…</ufs_cid><ufs_fwver>…</ufs_fwver></ufs>`;
  all numbers are **hexadecimal with an `0x` prefix** except `battery_voltage` (decimal mV)
  and `version`.
- Penumbra parsing: eMMC reads the tags `emmc/block_size` (hex), `emmc/boot1_size`,
  `boot2_size`, `rpmb_size`, `gp1..gp4_size`, `user_size` (all `get_tag_u64` =
  decimal? — see note), `emmc/id` (hex → 16-byte CID)
  — `P/core/src/storage/emmc.rs:178-212`. UFS reads `ufs/block_size` (hex),
  `ufs/lua0_size`, `lua1_size`, `lua2_size`, `lua3_size` (optional, default 0)
  — `P/core/src/storage/ufs.rs:213-241`. mtkclient parses its numbers with
  `int(field, 16)` explicitly — `M/Library/DA/xmlflash/xml_lib.py:809-846`.
  The parse base of Penumbra's `get_tag_u64` was not verified in this task → HOLE-9
  (risk of misinterpretation if the DA sends decimal; the real example above is hexadecimal).

### 4.2 XML partition list — two different paths

- **Penumbra:** does not use a special table command; same as XFlash —
  read the `PGPT`/`SGPT` partition via `CMD:READ-PARTITION`, then parse the GPT on the host
  (§3.3 applies in full) — `P/core/src/da/xml/protocol.rs:867-884` +
  `P/core/src/da/storage.rs:21-63`.
- **mtkclient:** a dedicated DA2 command `CMD:READ-PARTITION-TABLE` with
  `<target_file>MEM://0x…:0x200000</target_file>` — given a `# DA2` section comment
  at `M/Library/DA/xmlflash/xml_cmd.py:197-216`. Response (real example from the code,
  `M/Library/DA/xmlflash/xml_cmd.py:217-241`):

```xml
<?xml version="1.0" encoding="utf-8"?>
<partition_table version="1.0">
<pt>
    <name>proinfo</name>
    <start>0x8000</start>
    <size>0x300000</size>
</pt>
<pt>
    <name>misc</name>
    <start>0x308000</start>
    <size>0x80000</size>
</pt>
<pt>
    <name>para</name>
    <start>0x388000</start>
    <size>0x80000</size>
</pt>
<pt>
    <name>expdb</name>
    <start>0x408000</start>
    <size>0x8000000</size>
</pt>
</partition_table>
```

  `start`/`size` are hexadecimal **bytes**; mtkclient converts them to sectors
  by dividing by `pagesize` — `M/Library/DA/xmlflash/xml_lib.py:891-924`
  (on line 917 there is a copy bug: what is checked is `size == ""`, not `rsize`).

### 4.3 XML partition read / flash read

- `CMD:READ-PARTITION`: args `<partition>{name}</partition><target_file>{name}.bin</target_file>`
  (Penumbra, `P/core/src/da/xml/cmd.rs:158-165`); mtkclient uses
  `<target_file>"C:/file.bin"</target_file>` literally — `M/Library/DA/xmlflash/xml_cmd.py:464-472`.
  After the command: the §4.0 upload-file flow, then ack CMD:END
  — `P/core/src/da/xml/flash.rs:118-139`.
- `CMD:READ-FLASH` (by address/offset, the XML version of "readoffset"): args
  `<partition>{section-string}</partition><target_file>{section}</target_file><length>0x{HEX}</length><offset>0x{HEX}</offset>`
  — struct `P/core/src/da/xml/cmd.rs:167-178`; flow `P/core/src/da/xml/flash.rs:43-66`.
  Example section-strings: `EMMC-USER`, `UFS-LUA2` (mapping at
  `M/Library/DA/storage.py:235-318`). mtkclient: `<target_file>ROM_0</target_file>`
  — `M/Library/DA/xmlflash/xml_cmd.py:474-484`.
- XML active slot: same as §3.6 — read `misc`/`para` via READ-PARTITION,
  parse on the host. There is no XML slot command.

### 4.4 XML eFuse read — `CMD:READ-EFUSE`

- Penumbra request: `<target_file>MEM://0x0:0x200000</target_file>`
  — `P/core/src/da/xml/cmd.rs:233-238`; flow: command → upload-file with a nominal
  `0x5000`-byte buffer → ack CMD:END — `P/core/src/da/xml/protocol.rs:886-892`.
- mtkclient: `<target_file>ms-appdata:///local/efuse.xml</target_file>`; the DA replies
  `CMD:UPLOAD-FILE` — `M/Library/DA/xmlflash/xml_cmd.py:272-286`,
  `M/Library/DA/xmlflash/xml_lib.py:341-352`.
- The XML eFuse blob content (XML text `efuse.xml`?) is not exemplified in either repository →
  content format = HOLE-6 (same as XFlash: display it raw only).
- mtkclient's XML-path `readfuses()` is actually extension register peeking
  (the §3.7 offset list), not this command — `M/Library/DA/xmlflash/extension/v6.py:1249-1261`.

### 4.5 Other XML info & extensions

- `CMD:GET-SYS-PROPERTY` `<key>…</key><target_file>MEM://0x0:0x200000</target_file>`:
  the only usage read is key `DA.SLA` (answer containing
  `ENABLED`/`DISABLED`) — `P/core/src/da/xml/cmd.rs:124-131`,
  `P/core/src/da/xml/protocol.rs:905-918`; mtkclient parses `<item key=…>`
  — `M/Library/DA/xmlflash/xml_lib.py:852-884`. Other valid keys = HOLE-10.
- `CMD:SECURITY-GET-DEV-FW-INFO` `<target_file>MEM://0x0:0x200000</target_file>`:
  upload-file response containing the document `<sla><rnd>hex</rnd><hrid>hex</hrid><socid>hex</socid></sla>`
  — `P/core/src/da/xml/cmd.rs:133-138`, parsing `P/core/src/da/xml/protocol.rs:949-973`;
  mtkclient template `M/Library/DA/xmlflash/xml_cmd.py:288-314`.
- `CMD:GET-DA-INFO` (mtkclient only): response `<da_info><version>1.0</version><da_version>2021</da_version><build>…</build></da_info>`
  — `M/Library/DA/xmlflash/xml_cmd.py:560-577`. Penumbra does not implement it.
- XML peek/peek32/keys = extensions again, same pattern as §3.8 but the commands are
  `CMD:EXT-READ-MEM` {address `0xHEX` (u32), length `0xHEX`},
  `CMD:EXT-READ-REG` {address} → upload-file response containing a `<value>` tag,
  `CMD:EXT-KEY-DERIVE` → response `<result>` tag containing the hex key
  — struct `P/core/src/da/xml/exts.rs:62-102`, implementation
  `P/core/src/da/xml/exts.rs:285-376`. mtkclient uses yet other names:
  `CMD:CUSTOMMEMR` / `CMD:CUSTOMREGR` with binary addr/length after `OK`
  — `M/Library/DA/xmlflash/extension/v6.py:883-928`. Still outside v1.0.

---

## 5. DA1 only vs needs DA2 — the matrix that determines the v1.0 feature

Stage evidence is taken from **the call order in the code**, not from command names.

| Capability | XFlash: DA1 only | XFlash: needs DA2 | XML: DA1 only | XML: needs DA2 |
|-----------|------------------|-------------------|---------------|----------------|
| Synchronization + session setup (§2) | ✓ (it is the DA1 stage) | — | ✓ | — |
| `GET_CONNECTION_AGENT` | ✓ proven — used in the middle of `upload_stage1` before BootTo (`P/core/src/da/xflash/protocol.rs:284`) and by mtkclient before DA2 (`M/…/xflash_lib.py:1107`) | | n/a | n/a |
| `GET_PACKET_LENGTH` | ✓ proven — Penumbra calls it between DA1 and DA2 (`P/core/src/da/xflash/protocol.rs:398`) | | n/a | n/a |
| `GET_EMMC_INFO` / `GET_UFS_INFO` (storage info) | ✓ proven — mtkclient calls it at DA1 to look for EMI, before DA2 (`M/…/xflash_lib.py:1111-1120`) | | ✗ — `GET-HW-INFO` is first called from `reinit()` after DA2 (`M/…/xml_lib.py:703, 1012-1022`) | ✓ |
| `GET_EXPIRE_DATE`, `SET_RESET_KEY`, `SET_CHECKSUM_LEVEL` | ✓ (mtkclient, right after `upload_da1`, before BootTo DA2 — `M/…/xflash_lib.py:1102-1106`) | | n/a | n/a |
| `GET-SYS-PROPERTY DA.SLA` | n/a (the XFlash counterpart `SLA_ENABLED_STATUS` is called by Penumbra **after** DA2 — `P/core/src/da/xflash/protocol.rs:418, 845`) | | ✓ proven — tried at the DA1 stage (`P/core/src/da/xml/protocol.rs:312-317`) | |
| Other devctrl info (§3.9: chip-id, ram-info, da-version, random-id, hrid, dev-fw-info, usb-speed) | ? never called before DA2 in either repository; mtkclient calls it from post-DA2 `reinit()` (`M/…/xflash_lib.py:1002-1035`) → **HOLE-2** | (safe path: assume DA2) | ? | (assume DA2) |
| PGPT / partition list (§3.3 / §4.2) | ✗ never tried on DA1; Penumbra's `partitions()` only runs after a full `upload_da` (`P/core/src/device.rs:379-399`) | ✓ | ✗ | ✓ |
| Partition read / flash read (§3.4-3.5 / §4.3) | ✗ (no DA1 evidence; EMI/DRAM for storage access is prepared by DA1, read execution is DA2's work in both flows) | ✓ | ✗ | ✓ |
| Active slot (§3.6) | ✗ (derived from partition read) | ✓ | ✗ | ✓ |
| eFuse read (§3.7 / §4.4) | ? the opcode exists in the DA enum (main group), but no implementation calls it at the DA1 stage → **HOLE-3** | (assume DA2) | ? | (assume DA2) |
| Peek/peek32/keys/RPMB/SEJ (§3.8) | ✗✗ — needs DA2 **and** a third-party extension payload booted to `0x68000000` | ✓+extension | ✗✗ | ✓+extension |

**Consequences for the "Device Info via DA" v1.0 feature promise:**

1. If v1.0 truly stops at DA1 (without uploading DA2), the data **proven
   from the code** that can be displayed is only:
   - XFlash: connection agent (`brom`/`preloader`), packet length, **complete
     eMMC/UFS storage info** (type, block size, boot1/boot2/rpmb/gp/user sizes, CID,
     fwver), expire date.
   - XML: `DA.SLA` status (ENABLED/DISABLED) only.
   - Plus the preloader-stage info already held from Wave 5 (hw_code,
     target_config SBC/SLA/DAA, SOC ID, MEID) — that is not a DA command.
2. **The partition list (PGPT), active slot, eFuse contents, and any partition read MUST NOT
   be promised in DA1-only mode.** All of them require DA2 fully uploaded
   (and for XML, DA2 is also what answers `GET-HW-INFO`).
3. So there are two code-honest feature variants:
   - **v1.0-DA1**: "Device Info (DA1)" = storage info + connection agent +
     packet length (XFlash). Small, but entirely read-only and proven.
   - **v1.0-DA2-readonly**: upload DA2 as well, then only the read-only §3/§4
     commands may run (PGPT, storage info, slot, read PGPT/misc only).
     This is still read-only by command, but no longer "DA1 only" — give the two
     distinguishing names in the UI/docs so the promise does not shift silently.
4. Peek/peek32/keys enter **neither** variant in v1.0: both require an
   extension payload (third-party code booted into device RAM) — that
   changes the session's risk class, and `keys` extracts cryptographic keys.

---

## 6. Status codes

### 6A. XFlash (u32 LE in the status packet)

- `0x00000000` — success (the only value `status_ok!` accepts)
  — `P/core/src/da/xflash/protocol.rs:90-106`.
- `0x434E5953` — SYNC_SIGNAL; valid only at the §2A synchronization point and as the
  `BootTo` answer — `P/core/src/da/xflash/protocol.rs:101-105, 439`;
  mtkclient `M/Library/DA/xflash/xflash_lib.py:315`.
- `0x40040004` / `0x40040005` — progress tick / done (§2C).
- MTK error-code scheme: bits 30-31 = level (0 success, 1 info `0x40000000`,
  2 warning `0x80000000`, 3 error `0xC0000000`), bits 16-29 = domain, the rest = code
  — explained at `P/core/src/error.rs:271-290`.
- The codes most relevant to read-only commands (Penumbra definitions
  `P/core/src/error.rs`, identical to mtkclient's table `M/Library/error.py:552-718`):

| Code | Meaning | Penumbra line |
|------|------|---------------|
| `0xC0010003` | Unsupported command | `error.rs:299-300` |
| `0xC0010004` | Unsupported devctrl code | `error.rs:301-302` |
| `0xC0010005` | Protocol error | `error.rs:304` |
| `0xC0020004` | DL forbidden | `error.rs:338` |
| `0xC002000C` | Write data not allowed | `error.rs:354` |
| `0xC002000D` | Format not allowed | `error.rs:356` |
| `0xC0020052` | Invalid partition name | `error.rs:482` |
| `0xC0020053` | DA version anti-rollback error | `error.rs:484` |
| `0xC0030008` | Invalid GPT | `error.rs:524` |
| `0xC003000E` | Partition table doesn't exist | `error.rs:536` |
| `0xC0040006` | Partition not found | `error.rs:570` |
| `0xC0040007` | Read partition table failed | `error.rs:572` |
| `0xC0040009` | Unknown storage type | `error.rs:576` |
| `0xC0040050` | EMI setting version error (this status is **tolerated** by mtkclient on `send_param` — `M/…/xflash_lib.py:180`) | `error.rs:598` |
| `0xC0040200`–`0xC004020E` | eFuse error family (unknown, blown, revert bit, partly blown, invalid argument, value not zero, …) | `error.rs:606-634` |
| `0xC0070004` | DA hash mismatch (DA2 hash ≠ hash in DA1) — appears on the BootTo path | `error.rs:685-686` |

### 6B. XML

There are no numeric codes; status is text inside the §4.0 flow:

- `OK\0` / `OK@0x0\0` — command accepted (`P/core/src/da/xml/protocol.rs:230-243`).
- `ERR!UNSUPPORTED` — command not supported by this DA (counterpart of `0xC0010003/04`)
  — `P/core/src/da/xml/protocol.rs:238-240, 270-276`; name mapping
  `P/core/src/error.rs:775`.
- A CMD:END packet with `<result>ERR</result>` + `<arg><message>…</message></arg>`;
  messages Penumbra recognizes include `"Server is not authenticated.
  Locked."` (SLA rejected) and `"Invalid DA Version"` (anti-rollback)
  — `P/core/src/error.rs:764-795`.
- `OK!PROGRESS@…` / `OK!EOT` — progress-report flow — `P/core/src/da/xml/protocol.rs:524-589`.
- mtkclient treats a reply starting with `ERR!` as a command failure
  — `M/Library/DA/xmlflash/xml_lib.py:188-220`.

---

## 7. BLACKLIST — commands FORBIDDEN for the read-only feature

This list is extracted from both repositories' command inventories. The "Device Info via
DA" feature (both §5 variants) **must not** send any of these, not even
"just to try". XFlash numbering groups: `0x010000` main, `0x020000` set,
`0x030000` security, `0x040000` get, `0x080000` action, `0x0E0000` test,
`0x0F0000` extension — `P/core/src/da/xflash/cmd.rs:13-19`.

### 7A. XFlash — forbidden main & devctrl commands

| Command | Code | Reason | Reference |
|----------|------|--------|---------|
| `DOWNLOAD` | `0x010001` | write partition by name | `cmd.rs:25`; write flow `flash.rs:127-171` |
| `FORMAT` | `0x010003` | format an entire section | `cmd.rs:27`; flow `P/core/src/da/xflash/protocol.rs:1041-1068` |
| `WRITE_DATA` | `0x010004` | write flash by address | `cmd.rs:28`; `flash.rs:60-101` |
| `FORMAT_PARTITION` | `0x010006` | format one partition (same params as read, erasing effect) | `cmd.rs:30`; `flash.rs:205-241` |
| `SHUTDOWN` | `0x010007` | shuts down the session/device — not info | `cmd.rs:31` |
| `BOOT_TO` | `0x010008` | **session machinery**, not a feature: writes+runs code in RAM. May only be used by the session layer (upload DA2/extension), never as an "info" action | `cmd.rs:32`; `protocol.rs:431-444` |
| `INIT_EXT_RAM` | `0x01000A` | session machinery (EMI) — only §2A step 7 | `cmd.rs:34` |
| `WRITE_OTP_ZONE` | `0x01000D` | write OTP (permanent) | `cmd.rs:38` |
| `WRITE_EFUSE` | `0x01000E` | **blow eFuse** — Penumbra sends a 0x42D4-byte buffer; its CLI requires the `--confirm --iamawareoftherisks` flags | `cmd.rs:39`; `protocol.rs:818-843`; `P/app/src/cli/commands/efuse.rs:71-93` |
| `NAND_BMT_REMARK` | `0x010010` | rewrites the NAND bad-block table | `cmd.rs:41` |
| `SRAM_WRITE_TEST` | `0x010011` | memory write test | `cmd.rs:42` |
| The entire SET group `0x020001`–`0x020012` (`SET_EMMC_PARAM`, `SET_UFS_PARAM`, `SET_REGISTER_VALUE 0x020009`, `SET_REMOTE_SEC_POLICY 0x02000B`, `SET_ALL_IN_ONE_SIG 0x02000C`, `SET_CHECKSUM_LEVEL`, `SET_UFS_CONFIG`, `SET_DYNAMIC_PART_MAP`, …) | | changes DA/device state. Session-machinery exceptions already listed in §2A: only `SET_CHECKSUM_LEVEL=0` at step 8 and the SLA `SET_REMOTE_SEC_POLICY` reply if SLA is active | `cmd.rs:44-63` |
| `ACT_SET_META_BOOT_MODE` | `0x080001` | changes the next boot mode | `cmd.rs:88` |
| `ACT_LOCK_OTP_ZONE` | `0x080003` | locks OTP (permanent) | `cmd.rs:90` |
| `CTRL_STORAGE_TEST` | `0x0E0001` | potentially destructive storage test | `cmd.rs:97` |
| `CTRL_RAM_TEST` | `0x0E0002` | destructive RAM test | `cmd.rs:98` |
| Extensions: `ExtWriteMem 0x0F0003`, `ExtWriteRegister 0x0F0005`, `ExtSej 0x0F0007`, `ExtRpmbInit 0x0F0008`, `ExtRpmbWrite 0x0F000A` | | write memory/register, SEJ crypto operations, RPMB initialization & write | `cmd.rs:101-113` |
| Extensions: `ExtKeyDerive 0x0F0006` + the CLI `keys` command | | technically read-only, but **extracts the device's cryptographic keys** → forbidden by feature policy (§5 point 4) | `cmd.rs:108`; `P/app/src/cli/commands/device/keys.rs:35-64` |
| Extensions: `ExtReadMem`/`ExtReadRegister` (peek/peek32) | | forbidden in v1.0 because their prerequisite (booting an extension payload) is itself outside the read-only class; arbitrary memory reading is also not "device info" | §3.8 |

Forbidden composite functions (XFlash, Penumbra):
- `set_seccfg_lock_state` — reads seccfg, then **writes it back** with a new lock
  state; present in both protocols — XFlash `P/core/src/da/xflash/protocol.rs:905-1014`,
  XML `P/core/src/da/xml/protocol.rs:996-1088`.
- `set_rpmb_lock_state` — same pattern for RPMB —
  `P/core/src/da/xflash/protocol.rs:1016-1039`.
- CLI: `writeflash`, `writeall`, `writeoffset`, `eraseflash`, `formatpartition`,
  `scatter`, `setslot` (writes the `misc` partition back —
  `P/app/src/cli/commands/device/setslot.rs:61-75`), write `poke`/`poke32`
  (`P/core/src/da/xflash/exts.rs:200-216`), `crash`, `boot-pl` — inventory
  `references/RE-PENUMBRA-RINGKAS.md`.

### 7B. XML — forbidden commands

| XML command | Reason | Struct reference |
|--------------|--------|----------------|
| `CMD:WRITE-PARTITION` | write partition | `P/core/src/da/xml/cmd.rs:180-187` |
| `CMD:WRITE-FLASH` | write by address | `cmd.rs:189-198` |
| `CMD:ERASE-PARTITION` | erase partition | `cmd.rs:206-211` |
| `CMD:ERASE-FLASH` | erase by address | `cmd.rs:213-220` |
| `CMD:FLASH-UPDATE` | firmware update (mass write) | `cmd.rs:200-204` |
| `CMD:WRITE-EFUSE` | **blow eFuse** | `cmd.rs:240-246` |
| `CMD:SECURITY-SET-FLASH-POLICY` | changes the flash security policy | `cmd.rs:140-144` |
| `CMD:SECURITY-SET-ALLINONE-SIGNATURE` | installs the host SLA signature | `cmd.rs:146-150` (SLA session machinery, not a feature) |
| `CMD:SET-BOOT-MODE` | changes the boot mode | `cmd.rs:248-252` |
| `CMD:REBOOT` | ends the session | `cmd.rs:254-258` |
| `CMD:EXT-WRITE-MEM`, `CMD:EXT-WRITE-REG`, `CMD:EXT-KEY-DERIVE`, `CMD:EXT-RPMB-INIT-FOR-READ-WRITE`, `CMD:EXT-RPMB-WRITE`, `CMD:EXT-SEJ-*` | §7A extension equivalents | `P/core/src/da/xml/exts.rs:70-102` |
| Session commands `CMD:SET-RUNTIME-PARAMETER`, `CMD:SET-HOST-INFO`, `CMD:HOST-SUPPORTED-COMMANDS`, `CMD:NOTIFY-INIT-HW`, `CMD:BOOT-TO` | §2B/§4.0 session machinery — may be used by the session layer, never as a feature action | `cmd.rs:89-122, 222-231` |

Equally forbidden mtkclient counterparts (for cross-auditing):
`da_write`, `da_erase`, `da_write_partition` (`M/Library/DA/mtk_da_handler.py:313, 540, 654`);
eFuse-blow functions `efuse_blow_protect` / `efuse_write_macro` /
`efuse_runtime_blow_main_handler` (`mtk_da_handler.py:808, 1052, 1059`);
RPMB write sub-commands in the `rpmb` dispatch (`mtk_da_handler.py:1595-1607` —
only sub `r` reads); `seccfg` lock/unlock (`mtk_da_handler.py:1467`);
mtkclient extensions `CUSTOM_WRITEMEM 0x0F0003`, `CUSTOM_WRITEREGISTER 0x0F0004`,
`CUSTOM_RPMB_SET_KEY 0x0F0006`, `CUSTOM_RPMB_PROG_KEY 0x0F0007`,
`CUSTOM_RPMB_WRITE 0x0F000A`, `CUSTOM_SEJ_HW 0x0F000B`
(`M/Library/DA/xflash/extension/xflash.py:21-33`).

### 7C. Guard rules for the v1.0 builder

1. **Allowlist, not blocklist, in code:** the feature may only call commands
   listed in §3/§4 as read-only and matching the §5 stage. The §7 blacklist
   is an audit safety net, not the main mechanism.
2. Similarly named commands with different effects (`READ_DATA 0x010005` vs
   `WRITE_DATA 0x010004`; `READ_EFUSE 0x01000F` vs `WRITE_EFUSE 0x01000E`;
   `FORMAT_PARTITION` uses params identical to read) must be distinguished via
   enum constants, not free strings.
3. There is no "read seccfg to display lock status" path in v1.0: the only
   seccfg function in both implementations is the read-**write-back** pair
   (§7A), so seccfg status does not enter the §8 output.

---

## 8. "Device Info via DA" feature output specification

### 8.1 What is displayed — DA1 variant (XFlash), all proven from the code

| UI block | Field | Source |
|---------|-------|--------|
| Session | Connection agent: `brom` / `preloader` | §3.9 `GET_CONNECTION_AGENT` |
| Session | Write/read packet length (u32) | §3.1 |
| Storage | Type: `EMMC` / `SDMMC` / `UFS` (+ raw kind code) | §3.2 |
| Storage | Block size (bytes) | §3.2 |
| Storage | Sizes: boot1, boot2, rpmb, user; eMMC adds gp1-gp4; UFS adds LU0-LU2 (+LU serial/fwver on V2) — display hex + human-readable | §3.2 |
| Storage | CID (16/20-byte hex), fwver (hex) | §3.2 |
| Storage | Total = sum of all sections | `P/core/src/storage/emmc.rs:138-147` |
| Session | Expire date (raw bytes → hex; its date format is parsed by neither repository) | §3.9 |

Reference text format (Penumbra `storageinfo` CLI): prints exactly the fields above
with labels `Storage Type`, `Number of Partitions`, `Total Size`, `Block Size`,
`Boot1/Boot2/User/RPMB Size` in hex + human-readable in parentheses, plus GP1-4 and CID
for eMMC — `P/app/src/cli/commands/device/storageinfo.rs:48-79`.

### 8.2 Additions — DA2-readonly variant (XFlash & XML)

| UI block | Field | Source |
|---------|-------|--------|
| Partitions | Table: name, hex address, hex size (+human), section (`EMMC-USER`, `UFS-LUA2`, …) for all PGPT entries + the synthetic `preloader`/`preloader_backup` | §3.3; reference line format from the CLI: `Name: {name:<25} Addr: 0x{addr:016X} Size: 0x{size:016X} ({human}) Section: {section}` — `P/app/src/cli/commands/device/pgpt.rs:42-52` |
| Partitions | Table category: `GPT` / `PMT` (if PMT: empty list — Penumbra does not parse PMT, `P/core/src/da/xflash/protocol.rs:797`) | §3.3 step 1 |
| Slot | Active slot: `_a` / `_b` / `(no slot)` from `misc`@0x800 | §3.6 — label it "not yet verified on the P661N" |
| DA | DA version (string), chip id {hw_code, hw_sub_code, hw_version, sw_version, chip_evolution}, RAM {sram/dram type+base+size}, USB speed, random id (hex), HRID (hex) | §3.9 |
| eFuse | Raw hex blob (XFlash) / raw document (XML) + per-offset register value list if the register path is used in the future — **without bit interpretation** | §3.7, §4.4, HOLE-7 |
| SLA | SLA status: XFlash u32 (1 = active) / XML `DA.SLA` ENABLED/DISABLED | §3.9, §4.5 |

Real response examples for parser testing are embedded in §4.1 (a complete
UFS `<da_hw_info>` document) and §4.2 (a `<partition_table>` document with 4
hexadecimal-numbered entries) — both copied verbatim from source code, not invented.

### 8.3 What is NOT displayed (and why)

- seccfg lock status / RPMB lock state — only obtainable via functions that
  write back (§7C point 3); displaying bootloader status from the preloader path
  (`target_config`) is Wave 5's business, not the DA session's.
- eFuse bit interpretation (SBC on/off, anti-rollback index, etc.) — there is no semantic
  table in either repository (HOLE-7).
- Derived keys / pubk / raw HRID from the `keys` command — forbidden by §7A
  (HRID from `GET_HRID` §3.9 may be displayed as an ordinary device identifier;
  distinguish the two).

---

## 9. HOLES — unanswered from the code, do not guess

- **HOLE-1.** The protocol version of the project owner's Transsion MT6833 DA file (V5/XFlash or
  V6/XML): Penumbra reads the version from the DA file itself
  (`P/core/src/device.rs:422-441`); the file's contents were not examined in this task.
  Implication: implement XFlash first (mtkclient indication `damode=XFLASH`,
  `M/config/brom_config.py:1687`), but do not lock the UI to one protocol.
- **HOLE-2.** Whether the stock Transsion DA1 answers the §3.9 devctrl info family beyond
  what is proven in §5: both implementations only call it post-DA2. Needs a
  device test (safe: all of them are read-only; worst answer `0xC0010004`).
- **HOLE-3.** Whether `READ_EFUSE 0x01000F` and PGPT/partition-read are answered by DA1:
  there is no DA1-stage call in either repository.
- **HOLE-4.** LU order in the `GET_UFS_INFO` response: Penumbra `lu0,lu1,lu2`
  (`P/core/src/storage/ufs.rs:44-54`) vs mtkclient `lu2,lu1,lu0`
  (`M/Library/DA/xflash/xflash_lib.py:542-548`). The P661N uses eMMC according to project
  context, so this hole does not block v1.0, but the UFS parser must not be
  considered correct before there is a real UFS log.
- **HOLE-5.** The Penumbra-version `OFFSET_SLOT_SUFFIX` value lives in the external
  `hacc` crate, not in the local repository. The numbers used in this document (0x800, 2 bytes)
  come from mtkclient (`M/Library/DA/mtk_da_handler.py:1195-1205`).
- **HOLE-6.** eFuse blob length & content format: XFlash is not locked by the code
  (the 0x42D4 write buffer is only a hint); the XML eFuse document content is not exemplified
  in either repository.
- **HOLE-7.** MT6833 eFuse bit/field semantics (the register offsets exist —
  `M/config/brom_config.py:200-211` — their meanings do not). Without a Transsion datasheet/manual,
  eFuse output = raw hex only.
- **HOLE-8.** Response formats of `GET_OTP_LOCK_STATUS`, `GET_BATTERY_VOLTAGE`,
  `GET_EXPIRE_DATA`, `GET_DRAM_TYPE`, `GET_ERROR_DETAIL`, `GET_NAND_INFO`,
  `GET_NOR_INFO`: the opcodes exist, parsers do not on the code paths read.
- **HOLE-9.** The number base of Penumbra's `get_tag_u64` for size tags in
  `<da_hw_info>` (decimal vs hexadecimal) was not verified in this task;
  mtkclient uses explicit `int(…, 16)` and the real example is in `0x…` format.
- **HOLE-10.** Other valid keys for `CMD:GET-SYS-PROPERTY` besides `DA.SLA`.
- **HOLE-11.** Whether the Transsion XML DA supports `CMD:READ-PARTITION-TABLE`
  (the mtkclient §4.2 path) — Penumbra does not use it at all; the safe XML path
  is Penumbra-style PGPT-via-READ-PARTITION.

---

## 10. Decision summary for the v1.0 builder

1. Implement **XFlash/V5** as the main path; XML/V6 as the second path
   chosen from the DA file version (§0).
2. Minimal XFlash session: `0xC0` byte → `SYNC_SIGNAL 0x434E5953` → `SETUP_ENVIRONMENT`
   → `SETUP_HW_INIT_PARAMS` → `SYNC_SIGNAL` status → `GET_CONNECTION_AGENT`/EMI →
   `SET_CHECKSUM_LEVEL 0` (§2A). First info command: `GET_CONNECTION_AGENT`,
   then `GET_EMMC_INFO`/`GET_UFS_INFO`.
3. The honest feature promise: **DA1-only = storage info only**; PGPT/slot/eFuse-read
   require the separately named DA2-readonly variant (§5).
4. The feature uses the §3/§4 **allowlist** + §5 stage; the §7 blacklist is for audit.
   Peek/peek32/keys do not enter v1.0 in any form.
5. Output follows §8; every §9 hole is labeled in the UI/release notes, not
   patched over with guesses.
