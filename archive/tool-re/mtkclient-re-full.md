> **Archive note:** This is a full English translation of an earlier research report, kept as written at the time. For the current status and verdicts, see the [repository README](../../README.md).

# RE mtkclient — specifically MT6833 / Dimensity 6080 / Transsion (Itel P661N)

Method: read-only over a clone of `github.com/bkerler/mtkclient` in this folder. The tool was NOT run.
All claims point to source files/functions. Dissection date: 27 Nov 2026.

---

## 0. Summary verdict

| Topic | Verdict |
|---|---|
| MT6833 support in code | **COMPLETE** — a full chip entry (BROM hwcode 0x989, dacode 0x6833), a dedicated payload `mt6833_payload.bin`, our device platform's preloader `preloader_k6833v1_64.bin` bundled along, DA mode = XFLASH |
| Dimensity 6080 | A marketing rebrand name for the same MT6833 silicon (platform k6833v1_64 = the P661N platform); the code names this entry "MT6833 / Dimensity 700 5G k6833" — the dacode our device uses remains 0x6833 |
| Kamakiri for this SoC | **EXISTS — Kamakiri2**, and it is the default ptype (`MtkConfig.ptype = "kamakiri2"`). All exploit parameters for 0x989 are filled in in chipconfig |
| SLA/DAA | Stops at points precisely identified in code (see §3). The leaked SLA keys in the repository **do not cover dacode 0x6833** |
| Security without an exploit | If `sla/daa/sbc` are active and the exploit fails → `upload_da` fails → the program exits (`Failed to upload da.`, exit 1) |
| seccfg lock/unlock | Fully implemented (V3+V4, SEJ-encrypted SHA-256 hash), **but** it runs ON TOP of a DA session — so it is held by the same SLA/DAA wall; that is the code-level explanation for why this method is not used in the group for the P661N |

---

## 1. MT6833 support in code (evidence)

### 1.1 Chip entry — `mtkclient/config/brom_config.py`, dict `hwconfig`, key `0x989`

The dict key is the **hwcode reported by BROM** (read via the GET_HW_CODE 0xFD command in
`mtkclient/Library/mtk_preloader.py::Preloader.init`, then `MtkConfig.init_hwcode()` maps it to
`hwconfig[hwcode]` in `mtkclient/config/mtk_config.py`). The 0x989 entry:

```
var1=0x73, watchdog=0x10007000, uart=0x11002000,
brom_payload_addr=0x100A00, da_payload_addr=0x201000, pl_payload_addr=0x40200000,
gcpu_base=0x10050000, dxcc_base=0x10210000, sej_base=0x1000A000, cqdma_base=0x10212000,
ap_dma_mem=0x10217A80+0x1A0,
blacklist=[(0x00102844,0x0),(0x00106B54,0x0)], blacklist_count=0xA,
send_ptr=(0x102884,0xDFE0), ctrl_buffer=0x00102AA4, cmd_handler=0x0000EDAD,
brom_register_access=(0xE3E8,0xE4A0),
meid_addr=0x102B98, socid_addr=0x102BA8, prov_addr=0x1066B4, efuse_addr=0x11C10000,
damode=DAmodes.XFLASH, dacode=0x6833,
name="MT6833", description="Dimensity 700 5G k6833", loader="mt6833_payload.bin"
```

Meaning: the BROM payload address, send pointer, command handler, register-access pair, security
blacklist — **all the parameters the exploit path needs are filled in for this chip**
(compare: newer chip entries not yet exploit-supported, e.g. MT6983/MT6855 in the same file,
have their blacklist/send_ptr/cmd_handler commented out).

### 1.2 Bundled payload & preloader

- `mtkclient/payloads/mt6833_payload.bin` — a BROM-stage payload dedicated to this chip (selected automatically:
  `Mtk.bypass_security()` in `mtkclient/Library/mtk_class.py` uses `chipconfig.loader` as the
  default payloadfile).
- `mtkclient/Loader/Preloader/preloader_k6833v1_64.bin` — a preloader for platform **k6833v1_64**,
  the same platform as the P661N firmware. Also `preloader_oppo6833.bin` (another MT6833 device).
- DA: there is no per-chip DA file; `mtkclient/Library/DA/daconfig.py::DAconfig` scans the
  `mtkclient/Loader/` folder for `MTK_AllInOne_DA*`/`MTK_DA*` (bundled:
  `MTK_AllInOne_DA_2625.bin`, `MTK_DA_V5.bin`, `MTK_DA_V6.bin`), parses each DA entry header
  (class `DA`: hw_code/hw_sub_code/hw_version/sw_version + DA1/DA2 regions with their `m_sig_len`),
  and selects the entry whose dacode matches (0x6833) with the device's hw_version/sw_version
  (the selection pattern is visible in `mtkclient/Library/Exploit/carbonara.py::patchda1_and_upload_da2`:
  filter `vloader.hw_version <= config.hwver` and `sw_version <= config.swver`).
- The DA mode for this chip is XFLASH → implementation `mtkclient/Library/DA/xflash/xflash_lib.py::DAXFlash`
  + extension `mtkclient/Library/DA/xflash/extension/xflash.py::XFlashExt`. That extension even
  contains a dedicated binary pattern with the comment `# 6833 -> ufshcd_probe_hba` in `XFlashExt.patch()`
  — MT6833 support in the DA2 patch path is no accident.

### 1.3 Connection flow (the part relevant to our read-only test)

`Preloader.init()` (`mtkclient/Library/mtk_preloader.py`): handshake → GET_HW_CODE (0xFD) →
disable watchdog → **GET_TARGET_CONFIG (0xD8)** → GET_BL_VER/MEID (0xE1)/SOC_ID (0xE7).
`get_target_config()` parses the bitmask:

```
bit0 SBC, bit1 SLA, bit2 DAA, bit3 SWJTAG, bit4 EPP, bit5 root-cert,
bit6 mem-read-auth, bit7 mem-write-auth, bit8 cmd-0xC8-blocked
```

All steps up to this point are **pure read-only** — this is the blueprint of our v0.26 read-only test:
connect BROM, read hwcode + target_config, report SBC/SLA/DAA, stop.

---

## 2. Security decision path — `mtk_da_handler.py::DaHandler.configure_da()`

Exact order before `upload_da()`:

1. `sbc && !is_brom && loader is None` → `mtk.bypass_security()`.
2. In BROM: `hassecurity = sla || daa || sbc` (from target_config).
   - No security → `daloader.patch = True` ("Unprotected device, we assume we can patch
     directly!").
   - Security present → `bypass_security()`, **except** `--stock` mode (skip the exploit, use a
     signed DA as-is) or `ptype == "carbonara"` ("Using signed DA1 for an explicit
     Carbonara attempt. Skipping BROM exploitation!").
3. `bypass_security()` (`mtk_class.py`): `crasher()` (force back to BROM if still in DA) →
   `PLTools.runpayload(mt6833_payload.bin)` → on success `daloader.patch = True`.
4. `upload_da()` fails → `error("Failed to upload da.")` + `sys.exit(1)`.

`Exploitation.da_payload()` (`mtkclient/Library/exploit_handler.py`) states the same thing at the
payload level: if `sla||daa||sbc` are active (or forced), the payload **must** go through the exploit path;
the "insecure da" path (plain SEND_DA) is only for devices without security.

---

## 3. SLA/DAA — exactly where it stops (for an auth-bearing device like the P661N)

### Stop point 1 — DAA at init (auth file)
`Preloader.init()`: if `target_config["daa"] && is_brom`:
- `--auth` present → `send_auth(authdata)` (SEND_AUTH command 0xE2, `Preloader.send_auth()`),
- absent → only the warning `"Auth file is required. Use --auth option."` and init continues —
  the failure appears later at SEND_DA. (There is also `send_root_cert()` 0xE0 if `--cert` is given
  and the cert bit is active.)

### Stop point 2 — SLA at SEND_DA (this is what kills the DA upload)
`Preloader.send_da()` (SEND_DA command 0xD7, send address/size/sig_len, then read status):

```python
if status == 0x1D0D:
    self.info("SLA required ...")
    if not self.handle_sla(func=None, isbrom=self.config.is_brom):
        self.info("Bad sla challenge :(")
        return False
```

`Preloader.handle_sla()` (SLA command 0xE3): reads the random challenge from BROM, then **tries one
by one all the keys in `brom_sla_keys`** (`mtkclient/Library/Auth/sla_keys.py`), signing
with `generate_brom_sla_challenge()` (`mtkclient/Library/Auth/sla.py`: a custom RSA PKCS#1 v1.5,
per-word byte-swap). Status 0x7017 from the device means SLA is not demanded → passes.
Contents of `brom_sla_keys`: MediaTek test/generic keys and other vendors' leaked keys
(IMG_AUTH_KEY, ROWAN/sla_prvk V5, oemkey MT6781 V6, Alcatel, etc.) — **there is no Transsion
production key**. For a P661N whose SLA is active with a production key: all keys fail →
`handle_sla` returns False → SEND_DA aborts → no DA → done.

### Stop point 3 — DA-stage SLA (per-dacode keys)
For SLA demanded by the DA (not BROM), `mtkclient/Library/Auth/sla.py::generate_da_sla_signature()`
(RSA-OAEP/SHA-256) uses `da_sla_keys` in `sla_keys.py`, matched through the `da_codes` field.
The only Transsion entry: `vendor="Tecno/Infinix", da_codes=[0x1208, 0x0907]` (MT6789 and
MT6983). Other entries: KaiOS, Rowan, IOT, Generic (CodeSigKey/SecureROSigKey, empty da_codes),
Motorola, Xiaomi, Alcatel (0x6577). **There is no entry with da_codes 0x6833** → for MT6833 this
leaked-key path is closed too, even though Itel is in the same corporate group as Tecno/Infinix (the keys are
per-SoC, not per-group).

### Stop point 4 — SBC (DA signature)
With SBC active, BROM/preloader verifies the DA signature; a modified DA is rejected.
mtkclient's answer is not a key, but an exploit (§4) + DA2 patch (§5): the payload disables the
security blacklist/range list (`Exploitation.payload()` in kamakiri2:
`hwcrypto.disable_range_blacklist(...)`), then the patched DA2 is accepted by DA1 because its hash
was fixed.

---

## 4. Kamakiri for MT6833 — EXISTS (Kamakiri2), the default

- `MtkConfig.ptype = "kamakiri2"` is the default (`mtkclient/config/mtk_config.py`);
  `PLTools.__init__` (`mtkclient/Library/pltools.py`) maps ptype to an exploit class:
  kamakiri / kamakiri2 / amonet / hashimoto / carbonara.
- The `Kamakiri2` mechanism (`mtkclient/Library/Exploit/kamakiri2.py`):
  - `kamakiri2(addr)`: CDC ACM abuse — a SET_LINE_CODING `ctrl_transfer` (0x21/0x20) with
    a line-coding buffer **extended by a 4-byte target address** → an out-of-bounds write in the
    BROM USB stack.
  - `da_read_write()`: uses the `brom_register_access` command (0xDA) with a function pointer
    already shifted by the bug above (`chipconfig.brom_register_access = (0xE3E8, 0xE4A0)` for
    0x989; status 0x1A1D from this command is reported as "Kamakiri2 failed, cache issue :("
    in `Preloader.brom_register_access()`).
  - `exploit(payload)`: read `send_ptr` (0x102884/0xDFE0), write the payload to `brom_payload_addr`
    (0x100A00), overwrite the send pointer → the payload runs with BROM privileges.
  - `payload()`: after running, `disable_range_blacklist` turns off the security range checks
    and writes the DA address to `blacklist[0][0]+0x40`.
- So for MT6833, mtkclient does **not** stop at SLA/DAA by design — it intends to
  go around them through a BROM bug. Whether this CDC bug still exists in the production P661N BROM revision and
  whether SLA is enforced before the exploit point on a real unit **cannot be decided from
  code**; that is exactly the device-test gate (read-only first: hwcode + target_config) that has never
  been run for this device. What can be decided from code: there is no code branch
  that excludes MT6833/Transsion from the kamakiri2 path.

### Carbonara (alternative path, needs a signed DA1)
`mtkclient/Library/Exploit/carbonara.py::Carbonara.patchda1_and_upload_da2()` +
`Kamakiri2.patchda1_and_da2()` + `DAloader.compute_hash_pos()/fix_hash()`
(`mtkclient/Library/DA/mtk_daloader.py`): take a **stock** DA2 from `MTK_DA_V5.bin`/`MTK_DA_V6.bin`
matching the dacode, patch DA2 (via `DAloader.patch_da2()` → `XFlashExt.patch_da2()` for
XFLASH), compute the patched DA2's hash (MD5/SHA-1/SHA-256 — `calc_da_hash()` searches for the DA2 digest
inside DA1), write that new hash to the same position in DA1. DA1 remains validly signed
because what changed is only the DA2 hash contents in its data region... and DA1 then accepts the patched DA2.
`Carbonara.check_for_carbonara_patched()` scans DA1 for vendor fix patterns
(5 binary patterns + the string "2nd DA address is invalid") and gives up if DA1 is already immune.
Its hard prerequisite: **a signed DA1 that the device accepts** — for Transsion that means
a DA from the official auth package; without it carbonara does not start. This is consistent with the group's finding:
what circulates and works for the P661N is paid DA+auth (AMT), not a public DA.

---

## 5. seccfg lock/unlock — how the state is stored & written

Implementation: `mtkclient/Library/Hardware/seccfg.py` (`SecCfgV4`, `SecCfgV3`); user command
`mtk.py da seccfg unlock|lock` (this repository's README-USAGE.md, "Unlock bootloader" section).

### V4 format
A 7-dword little-endian header (`SecCfgV4.parse/create`):
`magic 0x4D4D4D4D ("MMMM")`, `seccfg_ver`, `seccfg_size`, **`lock_state`**, `dm_verity_state`,
`sboot_runtime`, `endflag 0x45454545 ("EEEE")`; at the partition tail (offset `seccfg_size-0x20`)
are stored 32 bytes of **hash = SEJ encryption over the SHA-256 of the 7-dword header**.
lock_state values (code comments): LKS_DEFAULT=1, LKS_MP_DEFAULT=2, **LKS_UNLOCK=3**,
LKS_LOCK=4, LKS_VERIFIED=5, LKS_CUSTOM=6. `create("unlock")` writes lock_state=3;
`create("lock")` writes **lock_state=1** (and dm_verity_state is also set if `critical`).
Hash-encryption variants tried at parse time: SW (`sej_sec_cfg_sw`), HW, HWXOR, V2, V3, V4
(`sej_sec_cfg_hw*` in `mtkclient/Library/Hardware/hwcrypto_sej.py`) — parsing **fails completely**
("hwtype not supported") if none of the variants produces a matching hash.

### V3 format
A text header `AND_SECCFG_v\0...`, the same magic/endflag, the whole data body SEJ-encrypted
(SW/V2/V3/V4). The lock state is in `seccfg_attr` inside the encrypted body:
ATTR_UNLOCK=0x44444444, ATTR_DEFAULT=0x33333333, ATTR_LOCK=0x6000, ATTR_VERIFIED=0x6001,
ATTR_CUSTOM=0x6002, ATTR_MP_DEFAULT=0x6003; plus `seccfg_enc_len` 0x01000000 (locked) vs
0x07F20000 (open). `SecCfgV3.setotp()` takes 32 bytes of OTP from the preloader image
(pattern `4D 4D 4D 01 30` + 0xC) to feed the SEJ.

### How it is written
The flow: an active DA session → read the `seccfg` partition → parse (verify the hash via SEJ, which runs
through the payload/DA on the device) → `create(lockflag)` rebuilds the partition with the new lock_state/
attr + a re-encrypted hash → write it back to the seccfg partition. There is no fastboot path
here; everything goes through the DA.

### Why the group does not use this for the P661N (explanation from code)
1. **It is a passenger, not a door-opener.** seccfg can only be touched after a DA session is alive —
   and a DA session for the P661N is held at §3 (SLA/DAA/SBC). The group's method (`flashing lock` after
   a stock full flash) works from a fastboot that can actually be reached; seccfg adds no
   capability whatsoever before that wall falls.
2. **Its hash is device-bound.** The tail hash must be SEJ-encrypted with the variant that exactly
   matches the device (`hwtype` SW/HW/HWXOR/V2/V3/V4); a parse that fails the variant = the operation
   stops. Writing seccfg with a wrong hash = an invalid security partition in the bootloader's eyes.
3. **mtkclient-style lock ≠ full factory lock.** `create("lock")` only flips lock_state to 1
   (LKS_DEFAULT); it does not clean modified slots/partitions — whereas the group's finding is: locking on
   top of non-stock partitions/slots = red state. A stock full flash + `flashing lock` cleans
   and locks at the same time; seccfg alone does not.

---

## 6. Safe read-only commands (from this repository's README-USAGE.md + handler)

All still require a session (BROM/preloader, and for those marked DA: the DA must be up first):

- Pure BROM stage (without a DA, without writing): handshake, GET_HW_CODE, GET_TARGET_CONFIG
  (SBC/SLA/DAA flags), GET_ME_ID, GET_SOC_ID — used by `Preloader.init()` for all sessions.
- `mtk.py printgpt` — print the GPT partition table (read). (DA)
- `mtk.py r <partition> <file>` / `rl` — read a partition to a file; including
  `r preloader preloader.bin --parttype boot1|boot2`. (DA)
- `mtk.py dumppreloader`, BROM dump via payload (`PLTools.run_dump_brom`,
  ack 0xC1C2C3C4) — read, but uses the exploit path.
- `peek` (DAloader.peek → the `custom_read`/`custom_read_reg` extensions) — read memory/registers. (DA)
- `mtk.py da efuse` — read efuse. (DA)
- What is NOT read-only (avoid in a safe test): `w` (write a partition), `e` (erase),
  `da seccfg unlock/lock` (write seccfg), `da vbmeta 3` (write vbmeta), `flash`/`wl`.

---

## 7. Implications for AIO P661N

1. **v0.26 Read-Only BROM Test** — imitate `Preloader.init()` only up to target_config: report
   hwcode (expected 0x989), SBC/SLA/DAA, MEID/SOCID. Zero SEND_DA, zero writes. This proves
   detection & flags without touching the wall.
2. **DA+auth test using the project owner's files** — imitate the code sequence: if DAA is active → SEND_AUTH (0xE2)
   with an sv5 auth file first, then SEND_DA (0xD7) DA1; watch for status **0x1D0D** (= SLA
   demanded; without a matching key it stops here, exactly as `send_da()` does), then only a
   GPT-read command (the `printgpt` equivalent). The generic-vs-specific verdict on our DA/auth can be mapped to
   this stop point: failing at SEND_AUTH = auth rejected; 0x1D0D = SLA after auth partially passes;
   DA up but GPT unreadable = DA does not match the device.
3. **Do not imitate kamakiri2/carbonara in the application** without a separate device gate: the code
   proves the path exists for MT6833, but success on a production P661N unit is proven nowhere
   in this material.
4. **Lock BL stays on the group path** (stock full flash → normal boot → slot a → `flashing lock`).
   mtkclient-style seccfg is not a shortcut: it needs a DA (the same wall) and does not
   clean partitions.

---

## Appendix — map of files read

- `mtkclient/config/brom_config.py` — `hwconfig[0x989]` (MT6833), `DAmodes`, `Efuse`.
- `mtkclient/config/mtk_config.py` — `MtkConfig` (`ptype="kamakiri2"`, `init_hwcode`).
- `mtkclient/config/payloads.py` (referenced), folder `mtkclient/payloads/` (`mt6833_payload.bin`),
  folder `mtkclient/Loader/` + `Loader/Preloader/preloader_k6833v1_64.bin`.
- `mtkclient/Library/mtk_preloader.py` — `Preloader.init/get_target_config/send_auth/send_da/
  handle_sla/brom_register_access`, enum `Cmd` (0xD7/0xD8/0xDA/0xE0/0xE2/0xE3).
- `mtkclient/Library/Auth/sla.py` — `generate_brom_sla_challenge`, `generate_da_sla_signature`.
- `mtkclient/Library/Auth/sla_keys.py` — `da_sla_keys` (Tecno/Infinix only 0x1208/0x0907),
  `brom_sla_keys` (generic test keys).
- `mtkclient/Library/mtk_class.py` — `Mtk.bypass_security/crasher`, preloader security patch.
- `mtkclient/Library/pltools.py` — exploit class selection from `ptype`.
- `mtkclient/Library/exploit_handler.py` — `Exploitation.da_payload` (sla/daa/sbc gate).
- `mtkclient/Library/Exploit/kamakiri2.py` — CDC mechanism + `patchda1_and_da2`.
- `mtkclient/Library/Exploit/carbonara.py` — `patchda1_and_upload_da2`,
  `check_for_carbonara_patched`.
- `mtkclient/Library/DA/mtk_daloader.py` — `upload_da`, `compute_hash_pos`, `calc_da_hash`,
  `fix_hash`, `patch_da2`, `peek/poke`.
- `mtkclient/Library/DA/daconfig.py` — DA parsing & selection from the Loader folder.
- `mtkclient/Library/DA/mtk_da_handler.py` — `DaHandler.configure_da` (security decision tree).
- `mtkclient/Library/DA/xflash/extension/xflash.py` — `XFlashExt.patch` (dedicated 6833 pattern).
- `mtkclient/Library/Hardware/seccfg.py` — `SecCfgV4`, `SecCfgV3` (format, lock_state, SEJ hash).
- `README-USAGE.md` — command surface (`printgpt`, `r`, `da seccfg unlock/lock`, `da efuse`).
