# Device and boot chain

Facts this research depends on. Anything not listed here was not assumed.

## Device

- **itel P55 5G**, codename **P661N**, MediaTek **MT6833** (Dimensity 6080 class), HW code `0x0989`.
- Storage: **128 GB UFS** (readable through the stock DA session).
- USB identities that matter:
  - Preloader mode: PID **`0x2000`** — where a bricked unit with a living preloader parks.
  - Pure BootROM (BROM) mode: PID **`0x0003`** — never yet observed on a P661N in this research.
- Security config read from the bricked reference unit: **`config 0x5`** = SBC active, DAA active, **SLA inactive**. SLA being inactive is why the stock DA session works without an SLA key, and why SLA keyrings from mtkclient/Penumbra are irrelevant here.

## Firmware lines

- The **V612 line** is the dividing line: V612 and above share one base. Below V612, recovery lives in `boot`; V612 and above, recovery lives in `vendor_boot`.
- The healthy reference unit runs Android firmware **V660**, while its preloader in both slots is build **`20250106-150845`** (`preloader_p661n_h334.bin`), aligned with the V612 era.
- That preloader build predates the November 2025 MediaTek bulletin that lists MT6833 for CVE-2025-20730 — which is why the cert2 parser research in [Report 06](../reports/06-cert2-hash-data-and-emulation.md) applies to it. Do not update the preloader on a research unit.

## Preloader dumps (read-only)

- Dump size 4,194,304 bytes, `UFS_BOOT` header, active content to about offset `0x6a993`, zero padding after.
- `preloader_a` SHA-256 begins `0a8b7957…` and is byte-identical to an earlier UFS dump of the same unit.
- `preloader_a` vs `preloader_b`: same build string, same 512-byte header, **identical code** (parser, verifier, extractor, data-hash stage); they differ only in 247 bytes of the tail block `0x6a89c`–`0x6a993`.

## Boot chain order (the part that matters)

1. **BootROM (BROM)** — in silicon. Pure BROM is PID `0x0003`. Kamakiri2-class exploits live here, but reaching this stage on a unit with a living preloader is Gate 1.
2. **Preloader** — loaded from the `preloader` partition (A/B slots). Parks at PID `0x2000` in download mode. Verifies the next images with cert1/cert2 (`img_auth_required=1`). Contains the force-BROM recovery path at VA `0x23cd80` (see [Report 03](../reports/03-preloader-reverse-engineering.md)) and the cert2 parser (see [Report 06](../reports/06-cert2-hash-data-and-emulation.md)).
3. **MCUPM** — loaded and guarded by the preloader's cert1/cert2 authentication, **before LK**. This is why an LK patch cannot free MCUPM, and why editing MCUPM needs the parser question answered first. See [lk-vs-mcupm.md](lk-vs-mcupm.md).
4. **LK (Little Kernel / bootloader)** — fastboot lives here. Edited LK is accepted when the bootloader is unlocked (proven). String offsets in the dumped `lk_b`: "Orange State" `0xbb00c`, unlocked warning `0xbb01c`, 5-second countdown `0xab520`, `androidboot.verifiedbootstate=orange` `0xbb150`.
5. **TEE, vbmeta, boot/vendor_boot, Android** — a coherent set across both slots is what the stock-restore candidate in [Report 07](../reports/07-full-free-unbrick-research.md) has to get right; mixed version/slot sets are the leading explanation for "writes fine, boots black".

## The bricked reference condition

The condition every verdict in this repo is graded against:

- Bootloader **locked** (UBL off), black screen, no fastboot, no ADB.
- Preloader alive: PID `0x2000`, handshake OK, stock DA accepted, UFS readable.
- Brick caused by a wrong scatter flash into `mcupm`, followed by full flashes that wrote successfully but never booted.
- Hardware routes (teardown, test point, board short) are out of scope for this case; software only.

A method that needs an unlocked bootloader, working fastboot, a running Android, or a test point does not solve this condition, however well it works elsewhere. Reports grade routes against this condition explicitly.
