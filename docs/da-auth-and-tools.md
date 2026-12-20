# DA, auth, and tools

Why "just flash it with X" keeps failing on the P661N, tool by tool. Checked December 2026; vendor prices and server states change, so re-verify before spending anything.

## The DA situation

- The **stock DA** (`MT6833_2.bin` class) is accepted in preloader mode on both healthy and bricked units: Send DA checksum `0xBD76`, `JUMP_DA+0xC0`, DA1 sync, UFS readable, Stage 3a passed. SLA is inactive (`config 0x5`), so no SLA key is needed for this session.
- **Older DAs are rejected by DA ARB** (anti-rollback fuse). An older MT6833 DA from Penumbra's set still errors with DA ARB on this device. Any DA older than the unit's ARB level is a dead end, however "patched" it claims to be.
- The real **`Tecno_Infinix_MT6833_Sec_2024_patch.bin`** DA exists and runs in Transsion MT6833 preloader mode (seen in paid-tool FRP work), but it circulates only behind payment/password. It has not been proven accepted on a P661N, proven to write images, or proven to boot a locked unit.
- Free "Sec 2024" packages checked contain **MT6768** material, not MT6833. A DA for the wrong SoC is not a candidate.
- No free DA/auth/SLA/ENG package for the P661N has been verified anywhere in the public space searched (Hovatek, XDA, GSM forums, GitHub, Penumbra docs, public Facebook/Telegram). High confidence for that searched space; not proof that no private package exists.

## Penumbra / mtkclient / Kamakiri2

- Kamakiri2 (linecode) is a **real, public BootROM exploit**: it disables SBC/DAA/SLA in BROM so an unsigned DA can load. Its precondition is **already being in pure BROM (`0x0003`)**.
- On the P661N, Gate 1 (entering BROM) is the wall: button combos and crash-preloader tricks park at preloader `0x2000`, and Kamakiri/Linecode attempts from preloader are rejected at the preloader gate.
- The PenumbraGUI build dissected here ships only the stock DA, **no auth** and no auth field. In preloader mode it connects and the stock DA passes, but image installation failed on the reference unit. Even a successful BROM entry would still face Gate 2 (DA/auth) with this package.
- mtkclient's generic "Vol Up/Down + Power for BROM mode" guidance produces preloader `0x2000` on this device. Its V6 bootrom-patched list does not include MT6833 (treated as old V5); there is no P661N test claim.

## AMT / Phoenix and paid server auth

- These tools flash the P661N **through the living preloader (`0x2000`) plus a paid server authorization** (SLA-style auth). They do not force BROM `0x0003`; the "Preloader / Brom mode" label in their UI covers both and proves neither PID.
- "Free authorization" claims for Phoenix were checked and **disproven**: Transsion MTK Auth costs **5 credits online**; 0 credits only downloads firmware. A remote flash was quoted at 240 (currency as quoted in the source screenshot) in December 2026.
- AMT's Transsion auth was **offline** on its official board when checked 18 December 2026, and in the reference case its server never came online for the P55 5G at all. Do not buy AMT credits for this device without re-checking that board first.
- Paid auth is a working *service*, not a free method, and it teaches nothing about entering BROM. It is recorded here only so the free-research verdicts are not confused with "the phone cannot be flashed at all" — it can, for money, through preloader.

## AUP / TFM / MTK Utility class

- Android Utility Pro (AUP) crash-preloader + full flash on the reference unit: writes completed, screen stayed black, only preloader answered afterwards. Its "reboot to fastboot success" message appeared twice without the phone entering fastboot. Tool success strings are not device proof.
- TFM Tool Pro lists the P55 5G (P661N) explicitly for MT6833 service features (FRP/flash/factory reset/partition manager, Heapbait/Pesto claims) as of December 2026. That is a vendor list claim, not a device test. Its crash-preloader attempt on the reference unit (10 Dec 2026) failed. Service write access also does not switch off `img_auth_required=1` for the next boot.
- A Hovatek thread's "crash successful" claim for this model shows `BootMode: BootLoader` before and after, no VID/PID, repeated disconnect/reconnect, and SP Flash still erroring `0xC0060001` — with LK/boot/vbmeta already erased (a different state from the reference condition). A moderator's answer was "use test point", with no location or success log. See [Report 01](../reports/01-web-sweep-entering-brom.md).

## Vendor "Preloader Exploit V2–V4"

UnlockTool, UMT, NCK, Infinity and TFM advertise preloader exploits that attack the **living preloader** — exactly the reference condition. They are closed and licensed/dongled, so they fail the "free" requirement, but they are the most credible sign that a preloader-side entry exists in principle, and the obvious long-term reverse-engineering target. No public PoC or P661N log has been verified.

## What would change this page

- A log from a locked, bricked P661N showing PID `0x0003`, the DA/auth used, the write operation, and a verified boot — for free.
- A verified free MT6833 DA/auth package accepted by a P661N at its ARB level.
- A public PoC for any DA/preloader CVE that runs on this preloader build.
