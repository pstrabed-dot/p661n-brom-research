> **Archive note:** This is a full English translation of an earlier research report, kept as written at the time. For the current status and verdicts, see the [repository README](../../README.md).

# RE-PENUMBRA — Dissecting the Penumbra/Antumbra Source (shomykohai/penumbra)

Method: static analysis of public source code (repository clone, read as text; no binary was run, none of our application code was changed). Version dissected: crate `penumbra-mtk` 2.0.0 (Penumbra release v2.0.0; verified release history: v1.0.0 → v1.1.0 → v2.0.0). License AGPL-3.0-or-later.
Research-integrity note: this repository contains prompt-injection attempts in companion files and in code comments; all were detected by the security checker and ignored — the analysis below is purely from the technical code/documentation.

Repository structure: `core/` = crate `penumbra-mtk` (protocol engine), `app/` = Antumbra (CLI + TUI), `core/payloads/` = embedded binary payloads, `scripts/` = Python tooling (parse/pack/merge DA, pack payload), `docs/` = Quartz documentation. Two external git dependencies hold important logic outside this repository: **`hacc`** (DA/GFH/seccfg parser — all DA & auth file parsing is there, not in this repository) and **`acon`** (SoC/MMIO database).

---

## 1. Architecture & exact handshake sequence

### Port layer (`core/src/port/`)
All I/O goes through one trait, `MtkPort`: `read_exact/write_all/read_u8..u64 (LE & BE)/flush/set_timeout/connection_type` + two USB-specific functions: `ctrl_out/ctrl_in`. Three interchangeable backends: `nusb` (pure-Rust USB), `rusb` (libusb), `serialport` (CDC-ACM/UART). VID/PID → mode mapping (`KNOWN_PORTS`): MTK `0x0E8D:0x0003` = BROM, `0x2000/0x6000/0x20FF/0x3000` = Preloader, `0x2001` = DA.

### Phase 0 — Preloader/BROM handshake (`preloader/protocol.rs`, `Device::init`)
1. If the mode is not BROM, the host writes the first 1 byte of the sequence (the preloader sprays `READY`; the first byte makes the preloader detect the host).
2. 4-byte handshake sequence: `A0 0A 50 05` — each byte must be answered with the same byte XOR `0xFF`; if the reply equals the first byte again, it is considered already handshaken.
3. Info commands (each: 1-byte command echoed, big-endian parameters, terminated by a 2-byte status):
   `GetHwCode` (u16 BE — for MT6833 = **0x0989**), `GetHwSwVer` (subcode/hw_ver/sw_ver), `GetSocId` (32 bytes), `GetMeId` (16 bytes, optional on newer devices), `GetTargetConfig` (u32 BE).
4. **First security checkpoint — `target_config` (bitmask):** bit0 **SBC**, bit1 **SLA**, bit2 **DAA**, bit3 EppParam, bit4 RootCert, bit5 MemReadAuth, bit6 MemWriteAuth, bit7 CacheOpAuth, bit8 SctrlCert. This is the number our later "report SBC/SLA/DAA" feature reads.
5. If (SLA or DAA is active) **and** the mode is BROM **and** the project owner supplies an auth file: `SendAuth` (command + BE length + file contents + u16 checksum) is sent; then if SLA is active, the SLA public key is extracted from that auth file itself (GFH `TOOL_AUTH` → `sla_public_key`) and the BROM SLA challenge is run (see §4).

### Phase 1 — Sending DA1 (same for V5 & V6)
`SendDa`: command + DA1 load address (BE) + DA length (BE) + signature length (BE) → status → the entire DA1 data → u16 BE checksum → status. Then `JumpDa` to the DA1 address.
What is sent is **one DA entry from a multi-entry DA file** (the `hacc::DaEntry` parser selects the entry whose hw_code matches; file format: header `MTK_DOWNLOAD_AGENT`, version at 0x60, SoC count at 0x68, 0xDC-byte entries per SoC starting at 0x6C — verified in `scripts/parse_da.py`). Each entry has a loader region (DA1) + a second region (DA2) + their respective sig lengths.
**This is where DAA bites:** BROM/preloader verifies the DA1 signature against the fused OEM key. A DA1 without a correct signature = rejected before DA1 runs, whatever the host does afterwards (except a BROM exploit, §2).

### Phase 2a — V5 / XFlash (`da/xflash/protocol.rs`)
1. The device sends sync byte `0xC0`.
2. All DA packets are wrapped in a 12-byte header: magic `0xFEEEEEEF` + type (1=Flow, 2=Message) + length. The host sends `SyncSignal` (cmd u32 LE), then `SetupEnvironment` (log level, log channel, host OS), `SetupHwInitParams`.
3. `GetConnectionAgent`: if the agent is not "preloader", the host uploads EMI (taken from the device preloader file via the hacc parser) through `InitExtRam` — DRAM initialization.
4. `GetPacketLength` negotiates the read/write packet size.
5. **DA2** is sent with the `BootTo` command (addr+length u64 LE parameters + data). This is where Carbonara attacks (§3).
6. **DA SLA (third security point):** `SlaEnabledStatus`; if active, the device gives challenge data (hrid, rnd, soc_id) through `GetDevFwInfo`; the host signs it (OAEP, §4) and sends it through `SetRemoteSecPolicy`. Without a matching signer, Penumbra tries a **dummy 256-byte all-zero signature** (only in `exploits` feature builds) — accepted only by a DA whose checking is defective.
7. If the DA is patched (exploit succeeded), "DA extensions" (extloader) are booted: this is where the extra capabilities (peek/poke, seccfg, RPMB, SEJ) come from.

### Phase 2b — V6 / XML (`da/xml/protocol.rs`)
The same up to JumpDa, then the protocol is XML documents with `CMD:START`/`CMD:END` lifetime acknowledgements per command: `SetRuntimeParameter` (log/OS), `HostSupportedCommands`, `SetHostInfo`, `NotifyInitHw` (wait for DRAM). DA SLA can appear **already at the DA1 stage** on newer DAs. DA2 still goes through `BootTo`. After DA2: `HostSupportedCommands` + `NotifyInitHw` again, then **HeapBait** (§2c), then DA SLA, then extensions.

### When exploits are tried (automatic, not a user choice)
The `exploit!` macro in `upload_da`: tried in sequence while `patched == false`:
- V5: `Unfused` (if target_config is all zero → patch the DA directly) → `Linecode` (before DA1 is sent, at BROM level) → bring up DA1 → `Carbonara` (before DA2) → DA SLA.
- V6: `Unfused` → bring up DA1 → `Carbonara` → DA2 → `HeapBait` → DA SLA.
There is no CLI switch to choose an exploit; there is only the `exploits` compile feature (active by default).

## 2. Kamakiri2 / "Linecode" (`exploit/linecode.rs`)

Name in code: `Linecode`; release v1.0.0 calls it "Kamakiri2 (linecode exploit)". Code credits: learned from R0rt1z2's kamakiri repository (chaosmaster/xyzz, MIT) and the linecode discovery by the Chimera team; its generic patcher was inspired by mtkclient (bkerler).

**Mechanism (different from classic kamakiri):** classic kamakiri (doc. `Kamakiri.md`) corrupts the `if_info[wIndex]` handler pointer via TX buffer spraying + `SendCert`. The linecode variant here abuses the USB control request **SET_LINE_CODING** (CDC, bmRequestType `0x21`, bRequest `0x20`): the host sends a 12-byte buffer = the device's original line-coding (7 bytes, read first via GET_LINE_CODING `0xA1/0x21`) + one inserted u32 LE. By repeating this transfer while shifting the "pointer" computed from the table entry, this primitive is turned into **BROM system-region access** (`PlProtocol::sys_region_access`, the BROM SysRegionAccess command with region/offset/length attributes) — that is, primitive BROM memory read/write. Exact attack sequence:
1. Requirements: `connection_type == Brom` (ordinary preloader mode is not enough) and the port must be capable of control transfers — a pure serial backend will fail here by design.
2. Read 4 bytes at `wdt_addr + 0x50` (watchdog sanity/trace).
3. Through a series of `ctrl_sequence` calls, read the USB send-buffer pointer (`ptr_usbdl`) → `ptr_send = value + 8`.
4. Write the ARM payload (`brom_defuse.bin`, the same payload for all SoCs) to `cert_addr` (the BROM cert load address — the payload survives in RAM even if cert verification fails).
5. Write `cert_addr` to `ptr_send` → execution switches to the payload → the payload defuses the checks so `patch_da` can run: the uploaded DA is patched host-side (the DA2 hash is rewritten into the hash slot in DA1, `patch_da1`) and the SLA/DA checks are disabled by the payload/extensions.

**Why "generic":** the only per-SoC part is the **entry table** `{hw_code, wdt_addr, ptr_usbdl, ptr_da, cert_addr}` (20 bytes/entry) inside the `PENUMBRALC\0\0` container (24-byte header: 12-byte magic + entry count + payload offset/length), built by `scripts/pack_kamakiri.py` from `scripts/data/kamakiri.csv`. The payload itself is one ARM binary for all.
**MT6833 specifically — KEY FINDING:** `kamakiri.csv` contains **35 entries and one of them is hw_code `0x989`, exactly MT6833**: `wdt=0x10007000, ptr_usbdl=0xDFE0, ptr_da=0xE4A0, cert_addr=0x100A00`. So Penumbra's Linecode table **explicitly supports MT6833** (high confidence: 0x0989 is the MT6833 hw_code also used by the DA parser & general MTK SoC databases; its neighbor in the table, 0x996 = MT6853, is consistent).
Honest caveat: the file `core/payloads/brom_defuse.bin` in the raw repository is only 878 bytes of ARM payload **without** the container header — the final container is assembled at release packaging time; the CSV numbers above are the data that will go into that assembly.

## 2c. HeapBait / heapb8 (`exploit/heapbait.rs`, official docs)
A DA2-stage exploit for **V6 devices that are already Carbonara-proof** (reverse-engineered from ChimeraTool): a heap overflow in the DA2 file-download handler (`fp_read_host_file`) via the `CMD:SECURITY-SET-ALLINONE-SIGNATURE` command — an ±5 KB XML filename positions the buffer, the advertised size vs `packet_size` 0x20000 spills 0x10 bytes into the next chunk header, and the DA's DPC is hijacked to shellcode (preceded by an ±80 MB NOP sled). V6 path only, run after DA2 is up. For the P661N (whose DA is generally V5/XFlash in the circulating MT6833 packages) this path is probably irrelevant — medium confidence.

## 3. Carbonara (`exploit/carbonara.rs` + official docs)
- **Exact prerequisites:** (a) DA1 **is already running** — meaning DA1 must first pass BROM verification: OEM-signed, OR the device is unfused, OR Linecode already opened the way. The official documentation states it plainly: with DAA active and without a signed DA1, the result is error `0xC0070004` (DA_HASH_MISMATCH). Carbonara does **not** bypass DAA; it only cancels **DA1's verification of DA2**.
- **Vulnerability detection:** DA1 is scanned for 4 "already patched" byte patterns from mtkclient (including the string `"2nd DA address is invalid."`); finding even one → declared not vulnerable.
- **Attack:** the DA2 hash-slot address inside DA1 is found statically: V5 = find the string `"MMU MAP: VA"` in the DA1 data, the 48-byte hash slot sits 0x30 before it; V6 = computed from the end of the DA1 region. Hash type is detected from the effective length (MD5 16 / SHA1 20 / SHA256 32, bounded by 8 zero bytes). The host patches its DA2 (patch_da2), computes the patched DA2's hash, then calls `boot_to(virtual_hash_slot_address, new_hash)` — the vulnerable DA1 BootTo command writes host data to a DA1 address of its own without bounds checking. The device replies DA_HASH_MISMATCH but the hash is already overwritten; a second BootTo loads the patched DA2 and its verification matches the planted hash.
- **Limit:** a MediaTek-fixed DA forces the BootTo address to 0x40000000 → the hash slot (±0x200000) is unreachable → dead. The documentation says pre-2024 devices are generally vulnerable; post-2024 is not guaranteed.

## 4. Auth: three different paths (do not mix them up)
1. **The `--auth` file (DAA + SLA public key):** a standard sv5 GFH file (class `auth_sv5.auth`: MMM/FILE_INFO header, containing a `TOOL_AUTH` block with the RSA modulus of the SLA public key). Used in `Device::init`: sent via `SendAuth` for DAA, and its modulus is used as the `pubk_mod` of the SLA challenge. Penumbra **parses** this format via the `hacc` crate (`GfhFile::try_read`, `GfhType::ToolAuth`) — so the auth format Penumbra expects is exactly that standard sv5 format.
2. **LocalKeyring (offline SLA, `localslakeyring` feature, active by default):** RSA **private** keys embedded in code (`core/src/auth/keys.rs`, `SLA_KEYS`). Current contents on `main`: **exactly 1 key**, named **"Motorola ODMs"** (for Motorola G24/G15/G05/E15/G06/G17) — an RSA-2048 modulus & private exponent in hexadecimal. Mechanism: for an incoming challenge, it looks for a key whose modulus is **contained** in the `pubk_mod` from the device; BROM SLA is signed with RSA PKCS#1 "encrypt" over the raw challenge data, DA SLA is signed with RSA-OAEP over `rnd`. No match → `AuthError::NoMatchingKeyFound`, the path dies there.
   **Firm consequence for Transsion:** in this public repository there is **no Tecno/Infinix/Itel SLA key** — not in the local keyring, not anywhere else in the repository (an exhaustive search returned zero results). The previous wave's claim about "Fidetec/Fenix" was **not found in this repository** (high confidence for the commit dissected).
3. **RemoteSigner (`app/src/auth/remote.rs`):** a client to **an online signing server operated by whoever configures it** — endpoint from the Antumbra config file (`auth.endpoint`, username/password, login → Bearer token; API `/api/auth/login|refresh|me`, `/api/v1/can-sign`, `/api/v1/is-authorized`, `/api/v1/sign`; there is a per-signing-purpose permission system: brom_sla/pl_sla/meta_sla/da_sla). The repository contains only the client, not the server, and there is no built-in endpoint. This is the same class of "auth server" architecture as paid tools: the private key is never shared, only its signing service.

Complete SLA sequence: BROM SLA is answered at `init` (from auth file + signer), DA SLA is answered inside DA2 (challenge data from the DA itself; the signer is matched against the **DA2 code** as pubk_mod), and DA1-stage SLA exists on newer V6 DAs.

## 5. Antumbra command inventory (from `app/src/cli/commands/`)
Global arguments: `--da`, `--auth`, `--preloader`, `--usb-log`, `-v/-l`.
**Pure read-only (does not write device flash/memory):**
`pgpt` (alias `gpt`; displays the GPT from the DA — **requires the DA to already be up**), `read`/`upload` (dump a partition), `read-flash`, `read-all`, `read-offset`, `peek`, `peek32` (read memory/registers via extensions), `storageinfo`, `getactiveslot`, `keys` (RPMB key info?), `efuse` (read mode), `xflash` (session info), `patchda` (local, patches a DA file on the host).
**Write/dangerous (firm list):**
`write`/`download`, `write-flash`, `write-all`, `write-offset`, `erase`, `format`, `scatter` (scatter flash), `seccfg unlock|lock`, `rpmb` (read/write/erase/auth), `poke`, `poke32`, `efuse` (write mode), `setactiveslot`, `crash` (force a crash to BROM), `boot-pl` (boot a preloader file), `reboot`, `shutdown`.
Note: even "read-only" commands like `pgpt` require the entire DA load chain to succeed first — there is no Penumbra command that works from the BROM handshake alone without a DA, other than the handshake info itself (hw code, target config, soc id) that is read at `init`.

## 6. Portability to an Android host (our application)
**Pure protocol (portable 1:1):** the entire `PlProtocol` (handshake, echo, info commands, SendDa/SendAuth, SysRegionAccess), both DA protocols (XFlash & XML framing), the DA/GFH parser (hacc), the Linecode/Carbonara/HeapBait exploit logic, and RSA SLA — all operations over a byte stream + USB control transfers. There is no desktop-specific syscall in this logic.
**OS/driver-dependent:**
- The desktop USB backends use `nusb`/`rusb` (libusb)/`serialport` — on Android they must be replaced with an `MtkPort` implementation on top of the **USB Host API** (`UsbDeviceConnection.bulkTransfer/controlTransfer`). Android **supports** the control transfers Linecode needs (SET_LINE_CODING etc.) — there is no API obstacle.
- **Real Android obstacle #1 — claiming the CDC interface:** for BROM PID `0x0003`, Android can claim the interface through the USB Host API as long as no kernel driver seizes it; on a non-root host phone this is generally possible, but behavior differs per host OEM — medium confidence, only provable on a device.
- **Real Android obstacle #2 — re-enumeration:** the device changes PID (BROM 0x0003 → DA 0x2001, or preloader 0x2000) and the host must release, wait, and re-claim — the pattern we already know from Force Fastboot; desktop Penumbra handles it with `reenumerate()`, on Android this means a detach/attach cycle + USB permission again (per-device permission, may need the project owner to tap again).
- **Timing:** desktop port timeouts of 1–10 s and the handshake drain loop are easy to replicate; there is no sub-millisecond timing dependency besides the handshake sequence.
- **What is technically impossible from Android:** nothing. No step needs host kernel access, a WinUSB/Zadig driver (that is a Windows requirement), or special host memory. What exists are practical risks (interface claiming + permission again on re-enumeration), not impossibility.
- Release v2.0.0 even records "build: Allow to build for android" on the Antumbra side — Android portability was indeed designed for by its author, though not as a USB-host application for rescuing another phone.

## 7. Group files: MT6833_2.bin & tecno.auth vs what Penumbra expects
- **tecno.auth:** a verified local copy of its class — (local research notes), 2,256 bytes, MMM/FILE_INFO header, **hash-identical to the auth the project owner uploaded on 22 Nov** (`4e5a6ff5…`). That is exactly the format Penumbra's `--auth` flag accepts (GFH sv5 with TOOL_AUTH). So its *format* matches 100% (high confidence). Whether its contents grant anything on the P661N is another matter: this generic sv5 file carries no SLA private key (only a public key), and P661N DAA still demands a Transsion-signed DA1 — an auth file alone does not change that.
- **MT6833_2.bin (753 KB, from the group):** it is not in the Penumbra repository and not in our local DA zip. Penumbra expects `--da` to be a **standard multi-entry DA file** (header `MTK_DOWNLOAD_AGENT`, per-SoC entries of 0xDC bytes, DA1+DA2 regions). 753 KB matches none of the local DA2s (410–420 KB) nor DA1s (330–338 KB); it is most consistent with **one whole DA entry (DA1+DA2+sig in a single-entry file)** or a modified DA — exactly the class of file the group's `antumbra pgpt --da MT6833_2.bin --auth tecno.auth` command needs. Without the file in hand, no verdict on its contents can be given (low confidence on its origin; high confidence on whether the format will be accepted by the hacc parser — testable offline as soon as the file exists: the parser only reads the header).
- The youngest local DA pair in our zip (DA1 337,208 B, 2021 build according to the wave-2 dissection, for `MT6833_15_2025_DA1.bin`) are all generic — none of them is a verified Transsion P661N-signed DA.

## Final verdict — for our Read-Only BROM Test feature
**Can be a feature (high confidence):**
1. **Detection & info stage (without a DA):** port the `PlProtocol` handshake + `GetHwCode/GetTargetConfig/GetSocId` → the application reports the hw_code (0x0989), the SBC/SLA/DAA status exactly from the target_config bitmask, and the SoC ID. This is pure read-only, touches no exploit, and is the evidence gate this project has been looking for all along.
2. **Offline file inspector:** a DA header parser (hacc format: version, SoC count, hw_code list per entry, DA1-DA2 addresses/lengths/sigs) + a GFH auth parser (whether TOOL_AUTH is present) — can deliver a verdict on a file like MT6833_2.bin in seconds as soon as the project owner supplies the file, without a device.
3. **Read-only DA load test (conditional):** if the project owner supplies a DA+auth, the sequence `SendAuth → SendDa → JumpDa → pgpt` is the exact equivalent of the group's command; stopping at pgpt/storageinfo = zero write commands. This is worth building **after** stage 1 is proven on a device.

**Cannot / must not be claimed (high confidence):**
- Penumbra's local keyring does **not** open Transsion SLA — its key is only Motorola ODM. Relying on Penumbra for P661N auth = a dead end now proven from code, not a guess.
- Carbonara does not help without a Transsion-signed DA1 (or a Linecode that succeeded first).
- Linecode is the **only** Penumbra path that could theoretically bypass P661N DAA (its table has a 0x0989 entry), but it is a BROM memory-write exploit — **not** read-only, and its success on a P661N unit (the BROM revision/patch level of the healthy reference unit) cannot be known without a risky device test. It is not part of a read-only feature; it is a separate research candidate with its own decision gate for the project owner.
- No part is technically impossible from Android (§6) — the limits are practical: interface claiming & USB permission on re-enumeration.

**Summary confidence levels:** architecture & protocol sequence — high (read directly from code). Linecode MT6833 0x0989 entry — high (repository CSV). Keyring contents (1 Motorola key) — high (read directly). Absence of a Transsion key & a Fidetec/Fenix server in the repository — high for this commit. The fate of MT6833_2.bin — low (file not in hand). HeapBait irrelevant for the P661N — medium.
