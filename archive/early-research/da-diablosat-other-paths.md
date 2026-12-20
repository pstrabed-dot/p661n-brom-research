> **Archive note:** This is an early research document, translated in full. Verdicts here may have been superseded by later findings. See the [repository README](../../README.md) for the current status.

# DA-DIABLOSAT-OTHER-PATHS — Alternative paths to the contents of the amt-dumps archive

Research date: 27 Nov 2026 (WIB). Nature: read-only; the origin site's 403 was **not** circumvented (no proxy/VPN/UA spoofing). What was searched for and found was a **legitimate mirror on GitHub**. This complements [DA-DIABLOSAT.md](da-diablosat.md) (the direct access attempt).

## Verdict summary

| Path | Result |
|---|---|
| Wayback Machine (CDX) | **Completely DEAD** — zero snapshots for the entire domain |
| GitHub mirror `saidanimelek26/DA_mtk_FirehoseLoaders` | **ALIVE** — the amt-dumps structure is mirrored; Transsion-custom MT6833 DAs were successfully downloaded & dissected |
| Other search engines (Drive/Mega/MediaFire/GitLab) | No other openable amt-dumps mirror found |

## 1. Wayback Machine — dead, closed

CDX API queries (27 Nov 2026):
- `url=archive.diablosat.cc/firmwares/amt-dumps*&limit=500` → HTTP 200, **empty result**.
- `url=archive.diablosat.cc*` → empty.
- `url=diablosat.cc*` → explicit `[]`.
- The specific file `.../Infinix_Tool_DA/MT6789_3.bin` → empty.

There is not a single snapshot of a directory listing or file from this domain. The web-archive path for diablosat is **permanently closed** (unless a new crawl happens later).

## 2. The living mirror — GitHub: saidanimelek26/DA_mtk_FirehoseLoaders

URL: https://github.com/saidanimelek26/DA_mtk_FirehoseLoaders

The repo's README states itself: *"The original files included in this repository were primarily extracted from **AMT DUMP**"* and links `https://archive.diablosat.cc/firmwares/amt-dumps/` as the AmtDump source. The repo contents (797 files) include an `Infinix_Tool_DA/` folder with a naming pattern **exactly the same** as the diablosat archive — including the files already verified to exist at diablosat (`MT6789_0.bin`, `MT6789_3.bin`). This is a legitimate, open mirror/derivative deposit of amt-dumps.

### Contents of the Infinix_Tool_DA folder in the mirror (relevant parts)

`DA_Infinix.bin`, MT6739_2, MT6761_2, MT6765_2, MT6768_2, MT6781_2, MT6785_2, **MT6789_0/2/3**, **MT6833_1**, MT6835_1, MT6855, MT6877_2, MT6878, MT6878_0, MT6893_0, MT6895_0/2, MT6897_0, MT6983_0/2, and the subfolder `NEW_LOADER_10_2024/` (MT6765_2, MT6768_2, **MT6833_2**).

Companion folder: `Infinix_Tool_AUTH/` contains **`tecno.auth`** — an auth file with the same name as the one used in the group's command (`antumbra pgpt --da MT6833_2.bin --auth tecno.auth`). There is no Itel-specific folder; there is no P661N/RS4 dump folder in this mirror.

## 3. MT6833 files successfully downloaded & dissected (static, not executed)

Stored in (local research notes) (downloaded via raw.githubusercontent.com from the mirror above):

| File (path in mirror) | Size | SHA-256 | Identity from header/strings |
|---|---|---|---|
| `Infinix_Tool_DA/MT6833_1.bin` | 765,552 bytes | `3d3b463eba3a01d7e97d674c9c5ba25aeebc0331d0d5e65db2a42e4d9e23ad91` | Header `MTK_DOWNLOAD_AGENT`, `MTK_AllInOne_DA_v3.3001.2023/12/19.14:33_629679`; GFH FILE_INFO; hw 0x6833 entry in header; string **"Transsion Customized. 2023-12-11."** |
| `Infinix_Tool_DA/NEW_LOADER_10_2024/MT6833_2.bin` | 771,152 bytes | `fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02` | Same header; `MTK_AllInOne_DA_v3.3001.2025/02/11.11:10_654171`; string **"Transsion Customized.2025-01-16"** + `sla_get_random()` / `sla_verify()` functions labeled "Transsion Customized. 2025-01-16." |
| `Infinix_Tool_AUTH/tecno.auth` | 2,256 bytes | `29ecf8e115cf0984e8b363b9b7418b7d0d089cbfc44d4999f19ddded1a985f5a` | Auth sv5 format (header `MMM` + FILE_INFO) |

Key facts:

1. **Both of these MT6833 DAs are complete AllInOne DAs (DA1+DA2 in one file, ±765–771 KB) customized by Transsion** — not generic MediaTek DAs and not another brand's DA. `MT6833_2.bin` (Feb 2025 build) even contains SLA-handling code labeled Transsion inside its DA.
2. **Neither matches any of the 13 files in our local collection** (table in DA-DIABLOSAT.md §3): all hashes differ, and the format differs too (local = separate DA1/DA2, ±330/410 KB, generic 2020–2023; these = single Transsion AllInOne, 2023 & 2025). So these are **new files we had never had**.
3. The mirror's `tecno.auth` **differs in content** from our local `auth_sv5.auth` (hash `29ecf8e1…` vs `4e5a6ff5…`) even though the size (2,256 bytes) and sv5 format are the same — it is not a copy of the same file.
4. Size note: the group's `MT6833_2.bin` (753 KB, from the wave-2 Penumbra dissection) vs this mirror's `MT6833_2.bin` (771,152 bytes ≈ 753 KiB) — **753 KiB = exactly 771,152 bytes**. Strongly consistent with the group's file and this mirror file being the same file; certainty only awaits the group file's hash (which we do not yet have) to compare against `fd05df0a…`.

## 4. Context answer (careful, per the evidence)

- The gap "does an MT6833 DA from an AMT dump really circulate" is now **closed**: proven to exist, open, and identified as Transsion-customized AllInOne DAs (Dec 2023 & Feb 2025 builds). This is most likely the same DA family that lets the Tecno Pova 5 Pro pass Penumbra in Republic of Root.
- This does **not** change the P661N verdict. A Transsion-custom DA ≠ passing Itel auth: the Pova 5 Pro vs P55 5G difference remains in the device-side BROM SLA/DAA configuration (and the same group states the P55 5G "can't / needs auth"). The final decider remains the v0.26 device test.
- Practical value: our app/inspector now has **real test files of a new class** — `MT6833_2.bin` (fd05df0a…) + `tecno.auth` (29ecf8e1…) are the exact pair circulating for MT6833, suitable as test fixtures for the v0.26 DA/Auth Inspector and as a candidate file pair if the project owner later opens the device-test gate.

## 5. What remains closed

- The authoritative contents of the diablosat archive itself (its original directory listing) — 403, not circumvented; Wayback empty. The GitHub mirror is a third-party derivative: its contents are consistent with all independent references (the MT6789_0/3 names match), but the mirror's completeness relative to the original archive cannot be verified from here.
- No second amt-dumps mirror (GitLab/Drive/Mega/MediaFire) that could be opened was found.
- The hash of the Telegram group's `MT6833_2.bin` version is not yet in hand, so byte-for-byte identity with the mirror file is still "strongly consistent", not "proven".

## 6. Further cross-verification (27 Nov 2026, second session)

Three additional checks on the §3 collection. All static; no files were executed.

### 6.1 `Common/MT6833_DA2.bin` from the same mirror (saidanimelek26)

Downloaded from `raw.githubusercontent.com/saidanimelek26/DA_mtk_FirehoseLoaders` at path `Common/MT6833_DA2.bin`, stored as `MT6833_DA2_from-saidanimelek26.bin` in (local research notes).

| Attribute | Result |
|---|---|
| Size | 416,092 bytes (exactly the API file-tree figure) |
| SHA-256 | `21ef28d3e389bee8458d2a744c3507618e31ddd08e00d1991cf2e535c6f40e0e` |
| Structure | **Not a container** — the file begins directly with ARM code (vector `07 00 00 ea…`), WITHOUT an `MTK_DOWNLOAD_AGENT` header and without a DA1 stage. Inside there is a GFH FILE_INFO (±offset 319,412) and stage-2 DA function strings (`loader_file/commands_preloader_boot.c`, SLA logic `sla_verify`, `DA SLA Customer Disabled.`, `%s: ID:%x is wrong for MT6833`) |
| Build date | **None** — the only date-like string is `2099.12.30` (the typical dummy date in MTK binaries) |
| Origin markers | **No** "Transsion Customized" string; no brand markers at all |
| Content similarity | The file body is **not identical** to the DA2 segment inside `MT6833_1`/`MT6833_2`/`DA_PL_M6833_HONOR` (the only shared part is a 64-byte slice of the generic ARM vector table at the start) |

**Verdict:** this is **DA2 only** — a generic MT6833 second-stage payload without an AllInOne container, without Transsion customization, without a verifiable build date. A different class from the `MT6833_1/_2` pair in §3: not a complete loader usable on its own, and it carries no evidence of Transsion origin. Its research value is as a catalog complement, not a candidate test pair.

### 6.2 A SECOND mirror for `MT6833_2.bin` — progzone122/mtk-escape

Downloaded from `raw.githubusercontent.com/progzone122/mtk-escape` at path `da/infinix/NEW_LOADER_10_2024/MT6833_2.bin` (exactly the same path as the diablosat/mtkescape structure).

- SHA-256 of the progzone122 copy: `fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02`
- `cmp` against our local copy: **byte-for-byte IDENTICAL** (771,152 bytes, zero differences).

**Verdict:** two independent GitHub mirrors (saidanimelek26 and progzone122) contain exactly the same file. The hash `fd05df0a…` is now cross-source confirmed as the circulating `MT6833_2.bin` — not an artifact of one uploader.

### 6.3 The project's official index: `mtkescape.diablosat.cc/repo.json`

The diablosat project's own endpoint, publicly open (HTTP 200, 22,949 bytes) — stored as `mtkescape-repo.json` in the same case folder. Structure: `devices` per brand — only **motorola, huawei, dooge, itel, vivo**. **There is no separate infinix/tecno section, and there is no Transsion auth file anywhere in the index** (the only non-null `auth_file` in the index is a Vivo MT6762 auth).

Directly related entries:

| Index entry | Contents |
|---|---|
| itel codename **`a661n`**, name **"P55 5G - AUTH"** | `da_files`: `da/infinix/NEW_LOADER_10_2024/MT6833_2.bin` (flags: carbonara=false, only_stage1=false), `auth_file`: null |
| itel `s666l` "RS4" | `da/infinix/MT6789_2.bin` |
| itel `s667ln` "S24" | `da/infinix/MT6768_2.bin` |
| 11 huawei/honor models (lily, bali, clk/rky/crt/lly/jdy, dio…) | `da/huawei/DA_PL_M6833_HONOR.bin` |

Accuracy note: the codename in the index is written **A661N**, whereas the healthy reference unit is a **P661N** — recorded as-is; the name label in the index is indeed "P55 5G - AUTH" and the DA the project pairs with that model is exactly the `fd05df0a…` file we already hold and have now verified in two mirrors. The "- AUTH" in the model label is consistent with all prior evidence that the P55 5G is an auth-bearing variant.

One additional file downloaded (the maximum of 1 allowed): **`DA_PL_M6833_HONOR.bin`** — the only other MT6833 DA in the index that we did not yet have.

| Attribute | Result |
|---|---|
| Size | 763,968 bytes |
| SHA-256 | `2e6baf9685be3a5a57075cccc835f0ab6c27d3a3d3afcb55452be10de450231c` |
| Identity | `MTK_DOWNLOAD_AGENT` container, `MTK_AllInOne_DA_v3.3001.2025/01/01.16:08_458956`; GFH FILE_INFO; component string "Apr 1 2022" |
| Origin markers | **No** "Transsion Customized" — an AllInOne build of the same family, customized by another vendor (served for Honor/Huawei) |

**Comparative value:** the same v3.3001 MT6833 AllInOne family circulates in per-vendor variants — the Honor variant without a single Transsion string, our variant (`_1`/`_2`) with explicit "Transsion Customized" strings. This strengthens the §3 verdict that the Transsion markers in our files are real customization, not generic built-in strings.

### 6.4 Combined cross-verification verdict

1. Our MT6833 DA collection now: `MT6833_1` (Transsion, Dec 2023), `MT6833_2` (Transsion, Feb 2025 — **verified identical in two independent mirrors**), `tecno.auth` sv5, plus two comparators: the generic `MT6833_DA2` (DA2 only, no container/markers) and `DA_PL_M6833_HONOR` (AllInOne Jan 2025, non-Transsion).
2. The mtkescape project's own official index pairs the model labeled "P55 5G - AUTH" with our `MT6833_2.bin` — the chain "group file ↔ mirror file ↔ project index" is closed.
3. **The P661N verdict is unchanged:** there is no Transsion auth in the project's official index, the model label itself carries "- AUTH", and the final decider remains the device-side SLA/DAA configuration + the v0.26 device test — not file availability, which is now fully verified.
