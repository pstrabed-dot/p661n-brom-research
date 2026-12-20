> **Archive note:** Early research from 27 November 2026, preserved as written at the time. Some verdicts here were later refined or superseded. For the current status, see the [repository README](../../README.md).

# RE Summary — AndroidUtility PRO v165 (27 Nov 2026)

Full report: (local research notes) (+ `inventaris-sha256.txt`, 850 files).
Group zip: sha256 `4a7a7157…`, password omitted. Full static analysis; no binary was executed.

## Core answers

1. **The Xiaomi→Flasher flash engine = AUP's parser + an external fastboot.exe.** AUP extracts `adb.exe`/`fastboot.exe`/DLLs from its resources to `C:\mf_adb\` and then runs them via QProcess. The `SAMPIT::ParseXMFBTFW` parser reads flash_all.bat (the `fastboot %*` token, verbs only `flash`/`erase`/`set_active`) OR an MTK scatter (`partition_name/file_name/is_download/region`, etc.). The worker executes sequentially in exact file order: `flash %part %file`, `erase %part`, `set_active %slot`. (High confidence.)
2. **Slots = verbatim from the scatter.** AUP does not create `_a/_b` itself and does not touch anything unlisted. **super** is handed to fastboot.exe whole (sparse handling = fastboot's business). **vbmeta** gets no disable flags whatsoever. **Preloader** = an ordinary tickable entry — AUP does NOT exclude it; "preloader unticked" is purely user discipline.
3. **The claim "AUP only cleans slot A": true as an effect, wrong as wording.** Slot B is not cleaned — it is not touched at all. The lock risk from a dirty slot B is now mechanistically proven.
4. **Auto-lock in AUP: DOES NOT EXIST** on the v165 flash route. The only `flashing lock` in the main code = a Samsung UniSoC A03x routine. The Rabbids (success) vs Alif (brick) difference = the device state when the manual lock was performed (all slots stock + boot test vs something still non-stock), not a tool feature. Our Lock BL wizard (4 gates) is proven to have no "AUP mechanism" that needs imitating — our design is safer.
5. **AUP carries a generic DA + BROM bypass**: embedded V5/AllInOne DA + a 2024-build v6 DA, sv5 auth only for the Samsung A245F/A156U, and **the mtkclient (bkerler) exploit payload table including an MT6833 entry**. The maker's own log proves the bypass works on MT6768 (SEC ON→OFF). But **there is no Transsion/P661N-specific DA/auth** — the wave 1–3 verdict (public DAs are dead on the P661N) is unchanged.
6. **Network:** functional endpoints only — `mfdl.io` (the maker's site), `tools.aimylogic.com/api/now` (time check), `androidangel.com/api/sprd-blu` (UniSoC unlock token), `i.mi.com` (Mi account status). No license activation for core functions was found, and no VendoraTools-style telemetry was found in the static evidence.
7. **Cleanliness note:** the group zip is the maker's used working folder — it carries along device logs & third-party IMEI backups. Do not imitate this distribution pattern.

## Impact on the build queue

- v0.25 Full Flash Scatter: AUP's parse→plan→execute pattern is confirmed as a legitimate reference; our advantages (locked preloader, two slots, dry-run) are proven to be real improvements over AUP's weaknesses, not showmanship.
- Lock BL: nothing needs changing from the AUP findings — our gates remain the highest standard found in every tool dissected (AUP, Vendora).
- BROM: the mtkclient-style MT6833 payload inside AUP does not change the v0.26 gate (the Read-Only BROM Test remains the only door).
