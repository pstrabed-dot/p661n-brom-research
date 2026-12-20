# Report: P661N cert2 data-hash stage dissection + parser emulation — 21 Dec 2026

## Scope of work

- Purely offline from dumps/files already in the local research notes.
- No phone was touched, no remote phone control, no flashing/partition writing, no setting/prop changes, no module installation, no reboot.
- No flash-ready edited MCUPM image was created and no bypass package was assembled. Synthetic vectors exist only in the emulation process memory to prove parser behavior.
- Version nuance: the healthy reference unit's Android FW is V660 (OTA `250723V660`, security patch 2025-07-05), but the dissected preloader dump is **preloader slot B build `20250106-150845`**, aligned with the V612 build date (`250106V612`), **not** a V660 build. `preloader_a` had not been verified to be the same as `preloader_b` from the available material. The dump material is not a complete V660 firmware package.

## Material and hashes

Preloader VA base: file offset 0 = VA `0x1FFF10`, Thumb-2 code.

| File | Size | SHA-256 |
|---|---:|---|
| `bahan/preloader_b_143_8ysh.img` | 4,194,304 | `44a9722d50699ac4d85fb3d1f83c4a806a7f04059fa84d60d6f526ff906717d9` |
| `bahan/dump_preloader_ufs_24_5khv.bin` | 4,194,304 | `0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73` |
| `mcupm_a_3_9cy0.img` (local research notes) | 1,048,576 | `35edba34433090348b3b2c295cab3189ea364578b0b5a62233cdd75b3f35dd2b` |
| `mcupm_b_2_9pea.img` (local research notes) | 1,048,576 | `35edba34433090348b3b2c295cab3189ea364578b0b5a62233cdd75b3f35dd2b` |

Stock MCUPM layout (a and b identical): image block offset `0x0`, data `0x61c22` bytes starting at `0x200`, aligned end `0x61e30` (14 bytes padding, alignment `0x10`); cert1 block offset `0x61e30` total `0x8d0` (cert data `0x6c5`); cert2 block offset `0x62700` total `0x5e0` (cert data `0x3d6`); end of meaningful content `0x62ce0`.

Recomputed stock hashes:

- SHA-256 of the 512-byte image header: `2e4c6d513afa1bf2717cce59083a040b0aedf41994f91085c19444ef14817b5f`
- SHA-256 of the raw `0x61c22`-byte data without padding: `b390e1e0d5e7eddfb17aa6fbdcd6e535e2ab94566160d14cc6fcccb03fadb929`
- SHA-256 of data + 14 zero bytes (padded to a multiple of 16): `53b8c4c1c5c3a47c5e5e3041bd971defb762a3f245c89861aebdc889ee97df2d` — matches the stock cert2 data hash.

## Global map and output structs

The GOT/relocation base of the chain functions resolves to `0x269cd0`. Important global slots:

| Slot | Contents | Meaning |
|---|---|---|
| `0x269c4c` | `0x276b10` | first image header struct, size `0x8c` |
| `0x269c50` | `0x276b0c` | stored parse counter/remaining |
| `0x269c54` | `0x277100` | cert header struct being parsed, size `0x8c` |
| `0x269c58` | `0x2771e4` | cert1 output struct, size `0x244` |
| `0x269c5c` | `0x27718c` | cert2 output struct, size `0x58` |
| `0x269c60` | `0x276b08` | pointer to the 512-byte header copy buffer |
| `0x269c64` | `0x276cc4` | pointer to remaining parse bytes (remaining) |
| `0x269c68` | `0x276bbc` | parse cursor pointer |

Cert2 out struct `0x27718c` (size `0x58`, ends exactly at cert1 out `0x2771e4`). Initialized by chain function `0x249e8c` (zeroed, then `+0x20=0x20`, `+0x44=0x20`, `+0x4c=4`, `+0x54=4`), filled by `FUN_0024ad50` via extractor `0x24a6a4`:

| Offset | Contents | OID |
|---|---|---|
| `+0x00..+0x1f` | image data hash, 32 bytes | index 5 = `2.16.886.2454.2.1` |
| `+0x20` | data hash length/capacity, init `0x20` | — |
| `+0x24..+0x43` | image header hash, 32 bytes | index 10 = `2.16.886.2454.2.4` |
| `+0x44` | header hash length/capacity, init `0x20` | — |
| `+0x48..+0x4b` | 4-byte field | index 6 |
| `+0x4c` | length of index 6 field, init 4 | — |
| `+0x50..+0x53` | 4-byte field | index 9 |
| `+0x54` | length of index 9 field, init 4 | — |

Extraction order in `0x24ad50`: header hash (index 10) → data hash (index 5) → index 6 → index 9. Extraction is still run even if the earlier signature verification / public key check fails; the final return value prioritizes the verification error. The consumer that breaks the chain is the caller checking the chain function's return, not the extractor.

Parsed header struct `0x228f5c` (size `0x8c`), offsets that determine the data-hash stage: `+0x1c` = raw data size (raw header `+0x04`), `+0x24` = aligned data size `align_up(raw_size, alignment)` (alignment from raw header `+0x44` if extended header, otherwise forced to `0x1000`; stock MCUPM `0x10`), `+0x6c..+0x8b` = 32-byte image name. The exact meaning of `+0x20/+0x28` has not been finally concluded and does not determine the verdict.

## Call chain of the data-hash stage

A direct Thumb BL scan finds exactly two caller pairs of chain function `0x249e8c` and data-hash stage `0x24a14c` (indirect calls via pointer have not been absolutely ruled out):

1. `0x207eb4` → chain `0x249e8c`, then `0x207ed2` → data hash `0x24a14c` (another special path; the exact identity of function `0x207e26` has not been finally concluded).
2. `0x234c18` → chain `0x249e8c`, then `0x234e0a` → data hash `0x24a14c` inside the generic partition load function `0x234b54` (`partition.c`).

Flow of `part_load` `0x234b54` when `img_auth_required != 0`:

- `0x234c18`: chain `0x249e8c(partition_name, image_name)` — find the image block by name, hash the 512-byte header, parse cert1 `0x24aa34`, check version, parse cert2 `0x24ad50`, memcmp the extracted header hash vs the computed one at `0x24a0da` (32 bytes, cert2 struct `+0x24`). Chain fails → log cert chain verify fail → assert `partition.c:234`.
- Separate image version check fails → assert `partition.c:240`.
- Image data is loaded to the destination address; raw size at `[sp+0x3c]`, destination at `[sp+0x40]`; log load speed.
- `0x234e0a`: data hash `0x24a14c(dest_addr, raw_size)`. Fails → log fail + assert `partition.c:284` (`0x11c`).
- Log `[%s] part: %s img: %s vfy(%d ms)`.
- If a certain output argument is nonzero, `0x234e4e` calls `0x249d6c(partition, image_name, out_offset)`. Dissection of this function: it rescans the header blocks in the partition (reads a `0x800`-byte header via `0x23cd5e`, parses `0x228f5c`), looks for a matching image name, then walks to the following blocks while accumulating the total offset (`header_size + aligned_size`) into `*out` as long as the block is valid and the block type has a nonzero top bit (`0x24afd0`: `type & 0xff000000`). It stops and returns 0 when a block is invalid / the type does not qualify; an error return comes only from an initial read/parse failure. **This is a total image+cert offset/size counter, not an additional authentication check**: it does not read the cert2 struct, does not memcmp a hash, does not bind anything to the TBS. Its failure in `part_load` is only logged and becomes the function return, with no assert.

Assert `0x23604c` prints file/line, calls `0x236038`, then goes to the limited recovery/reset path `0x235dd4` which ends in an endless loop if it does not recover. In the `part_load` path that was read there is **no explicit automatic slot fallback** when the chain/data hash fails. It is not yet proven whether a watchdog/reset after the assert can make the next boot choose another slot via metadata outside this function.

Mapping of `part_load` callers per image (MCUPM/SSPM/LK/TEE/ATF) has not been mapped one by one from disassembly; what binds MCUPM to this path is the healthy reference unit's expdb: identical sequence for sspm, lk, atf, tee, gz, **mcupm** (`part=mcupm_b`, `img=tinysys-mcupm-RV33_A`), pi_img — `img_auth_required=1` → cert verify ok → version ok → `cert vfy` → `[SBC] img auth ok` → `vfy` → `MCUPM start with normal boot`. The strings `mcupm_a`/`mcupm_b`/`%s MCUPM part. load fail` are present in this preloader dump.

## Data-hash stage `0x24a14c` — disassembly evidence

Arguments: `r0` = pointer to the loaded image data, `r1` = raw data size.

1. The 32-byte hash buffer on the stack is zeroed (`0x23dfac`).
2. `0x24a162–0x24a16c`: reads slot `0x269c4c` → image header struct `0x276b10`, takes `+0x24` (aligned size). `padding = aligned_size - raw_size`.
3. `0x24a174`: calls hash `0x249ccc(data, raw_size, padding, out, 0x20)`.
4. Hash error → that error immediately becomes the return.
5. `0x24a17c–0x24a186`: reads slot `0x269c5c` → cert2 struct `0x27718c`, memcmp `0x24af00` at **`0x24a186`** with `r0 = cert2_out + 0x00` (the data hash extracted from OID index 5), `r1` = the computed hash, `r2 = 0x20`.
6. Match → log `[SBC] img auth ok` (`0x261816`), return 0. No match → return **`0x101004`**, log `[SBC] img auth fail(0x%x)` (`0x2617fc`).

Hash function `0x249ccc(data, raw_len, padding, out, out_size)`:

- `out_size <= 0x1f` → return `-1`. `padding > 0xf` → return `0x101008`.
- `padding = 0`: hashes exactly `raw_len` bytes once (SHA-256 thunk `0x24b99a`). The header path uses this: `0x249ccc(buffer, 0x200, 0, out, 0x20)` = SHA-256 of exactly the 512-byte header.
- `padding 1–15`: initializes context `0x24b860`, updates the first `floor16(raw_len)` bytes `0x24b87e`, the remaining bytes are copied to a zeroed 16-byte buffer, updates exactly 16 bytes, final `0x24b944`. The effect is SHA-256 over the raw data zero-padded to a multiple of 16, as long as the padding passed really is `align16(raw_len) - raw_len`. Edge note: if raw_len is already a multiple of 16 but nonzero padding is passed, an extra 16-byte zero block is hashed; for stock MCUPM this does not occur (padding 14).
- After success it calls `0x249ab4(out, 0x20)` whose contents are `bx lr` (a no-op in this build).

Conclusion for this stage: the hashed range is **data only** (not header+data), zero-padded to the alignment; the comparison value comes from cert2 struct `+0x00` filled by the same first-OID-wins extractor (`0x24a6a4`, index 5). In function `0x24a14c` there is **no additional check** binding the extracted data hash to the verified cert2 TBS, and the cert2 length field `+0x20` is not read — the memcmp is always exactly 32 bytes. This function trusts the contents of the global cert2 struct and the global image header struct from the earlier chain stage; in the normal flow both do belong to the same image because the chain fills the globals and then the data hash is called after load, but this global dependency is real.

## Offline parser emulation (Unicorn, original code from the dump)

Method: Unicorn 2.1.4 ARM Thumb runs the original functions from the slot B preloader dump mapped at their original VA. Run as original: parse cert1 `0x24aa34`, parse cert2 `0x24ad50`, signature verification `0x24a7e4`, OID finder `0x24a470`, extractor `0x24a6a4`, `asn1_get_next_obj` `0x24a2d0`, PSS verify `0x24b62a`. Stubbed because of hardware/environment, stated explicitly:

- Hardware GCPU SHA-256 (`0x24b99a` one-shot, `0x24b860/0x24b87e/0x24b944` init/update/final) → `hashlib.sha256`.
- Hardware RSA public operation (`0x24b85c`→`0x24cae8`) → Python `pow(sig, 65537, n)`; exponent 65537 was read from the cert SPKI, the modulus/signature buffers are indeed in the little-endian format resulting from reverse `0x24a764` in the verifier.
- `printf` `0x23a48c` and timer-diff `0x23e1a8` → return 0. `malloc` `0x24997c`/`free` `0x249a7c` → a simple bump allocator (the preloader heap is not initialized in emulation; without this stub PSS verify fails allocation).
- eFuse MMIO `0x11c10060` set with bit `sbc_en=1`; the eFuse public key hash at `0x11c10090` was simulated as equal to the SHA-256 of the stock cert1 public key blob extracted by the parser itself (`c6d0ea0b…f5e03`, 524-byte input at `0x276cc8`). This simulates a device eFuse that does match the stock cert1; the real device eFuse value was not read.

Stock input: the cert1 and cert2 blocks exactly from `mcupm_b` above. Result:

```
STOCK cert1 ret 0x0
STOCK cert2 ret 0x0
STOCK hash_data 53b8c4c1c5c3a47c5e5e3041bd971defb762a3f245c89861aebdc889ee97df2d len 32
STOCK hash_hdr  2e4c6d513afa1bf2717cce59083a040b0aedf41994f91085c19444ef14817b5f len 32
STOCK idx6 01000000 idx9 01000000
SHA stock: pubkey-blob 524B c6d0ea0b…; TBS cert1 1396B cf2a7d4f…; TBS cert2 645B fef64087…
```

The extracted data hash and header hash match the manual recomputation above exactly. The cert2 TBS hashed by the verifier is the stock 645-byte SEQUENCE, SHA-256 `fef64087b79898a695da9753c735c0815d07b628c72b26a47ff5210d58c5f46e`, and the stock RSA-PSS signature passes.

Minimal synthetic vector (only in emulation memory, not an image/partition): the same stock cert2 blob, preceded by one constructed object containing duplicate OID fields for indexes 5 and 10 with marker hash values `aa…aa` and `bb…bb` before the stock DER; the data size in the block header was adjusted in memory. Result:

```
SYNTH cert1 ret 0x0
SYNTH cert2 ret 0x0
SYNTH hash_data aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa len 32
SYNTH hash_hdr  bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb len 32
SYNTH idx6 01000000 idx9 01000000
SHA synth: TBS cert2 still 645B fef64087… (address shifted +90 bytes, contents identical)
```

That means on the same input: the **verifier** still chooses and verifies the same stock TBS (identical TBS hash, return 0), while the **extractor** takes the first OID occurrence (`aa…`/`bb…`) which lies outside the verified TBS. This proves the parser mismatch behavior by execution of the original code, not only by reading decompilation. Honest note: this emulation calls parse cert1/cert2 directly, not the whole chain function `0x249e8c` and not `part_load`; the chain stage (header hash memcmp at `0x24a0da`) and the data-hash stage (`0x24a14c`) are proven from disassembly, and both compare exactly against the struct fields that in this emulation are proven to be filled with the marker values.

## Separate verdicts

**(a) Parser behavior — proven in emulation of the original code, high confidence.**
The field extractor (`0x24a6a4`→`0x24a470`) scans the cert blob from the start and takes the first OID occurrence that passes the copy/length check, with no anchor to the TBS verified by `0x24a7e4`. On the minimal synthetic vector, parse cert2 returns 0 with the verified hash still belonging to the stock TBS, while the extracted hash is the marker value outside the TBS.

**(b) Data-hash stage — fully mapped from disassembly, high confidence.**
The data hash is computed at `0x24a14c` via `0x249ccc` over the raw data + zero padding to the alignment (stock MCUPM: `0x61c22` + 14 zero bytes), compared at exactly 32 bytes in the memcmp at `0x24a186` against cert2 struct `+0x00` from the same extractor. There is no additional binding to the TBS, the length field is not read, and the following function `0x249d6c` is only an offset counter, not an authentication check. Failure enters assert `partition.c:284`, with no explicit slot fallback in the path that was read. The old knowledge gap about this stage is closed.

**(c) Device acceptance — still unproven.**
There has been no donor unit test, no evidence of an edited MCUPM booting on a P661N, the official mapping of CVE-2025-20730 to this parser mismatch is still an inference (the official description does not reveal the mechanism), `preloader_a` had not been verified to be the same as `preloader_b`, reset/watchdog behavior after the assert up to the next boot is unproven, and the mapping of the MCUPM-specific `part_load` caller from disassembly is not yet one-by-one (its binder is the expdb). The emulation proves parser behavior on the slot B dump build `20250106-150845`, not device acceptance.

## Remaining unclosed gates

1. A controlled physical test only on an identical P661N donor unit (same preloader hash/build, `sbc_en=1`, `img_auth_required=1`, same stock MCUPM layout/hash) with a proven way back first (hash-verified backup + BROM/DA-auth that can truly restore stock). A stock active slot alone is not enough to count as rescue.
2. Read-only verification of `preloader_a` vs `preloader_b` (hash/build) — missing read-only data; recorded as a need, not accessed from this research pass.
3. Behavior after assert `partition.c:284`: whether the next reset chooses another slot or halts permanently.
4. Mapping of the MCUPM-specific `part_load` caller and the identity of the first caller function `0x207e26` from disassembly (reinforcing, not verdict-determining).
5. Meaning of the cert2 index 6/9 fields and header struct offsets `+0x20/+0x28` — not yet concluded, does not determine the verdict.
6. Do not update firmware/flash a new preloader (it may close the hole under research) and do not flash an edited MCUPM to the project owner's only phone.

## Addendum 21 Dec 2026 05:19 WIB — preloader_a verified read-only

The project owner took `preloader_a` read-only (`dd` from `/dev/block/by-name/preloader_a` -> `/dev/block/mmcblk0boot0`) and sent the file. Offline comparison result:

- `preloader_a` 4,194,304 bytes, SHA-256 `0a8b79574967e7cc4639db1011749bd19717998801e322fb817142b656e40b73` — byte-for-byte identical to the existing `dump_preloader_ufs_24_5khv.bin`.
- Build time exactly the same as slot B: `20250106-150845`, string `preloader_p661n_h334.bin` the same.
- A vs B differ only by 247 bytes in the offset range `0x6a89c`–`0x6a993` (a 248-byte tail block at the end of the meaningful content, all zeros after that). All content before `0x6a89c` is identical, including the 512-byte header and all the dissected parser/verifier/data-hash code (`0x249e8c`, `0x24a14c`, `0x24a186`, `0x24a2d0`, `0x24a470`, `0x24a6a4`, `0x24a7e4`, `0x24ad50`).
- Verdict: the `preloader_a` vs `preloader_b` verification gate is closed — the parsers of both slots are identical. The remaining device-acceptance gate is still a physical donor test.
