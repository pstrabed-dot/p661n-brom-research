# Open gates and next tests

> **ARSIP — dokumen lama, sudah digantikan.** Isi di bawah adalah keadaan
> sebelum 28 Des 2026 malam dan sebagian vonisnya sudah gugur (termasuk
> Stage 0 readback dan coherent stock restore gratis: baca/tulis partisi
> DA2 hanya terdaftar sesudah sla_verify lolos, baca pra-auth membalas
> 0xC0010003). Acuan terbaru: folder `update-2026-12-29/` (STATUS.md dan
> LAPORAN-GABUNGAN.txt). Jangan kutip dokumen ini tanpa konteks koreksi itu.


Everything still open, in the order it should be attacked, with the exact evidence that closes each gate. Nothing on this page is a recommendation to flash a sole daily-driver phone.

## 1. Stage 0 read-only readback (the free test that decides the strongest candidate)

**Question:** Is the bricked unit's image set mixed-version / wrong-slot, or is a coherent set being rejected?

**Test (read-only, zero write risk):** Through the stock DA session that already works, read back and hash GPT, misc, expdb, seccfg, `mcupm_a/b`, `lk_a/b`, `tee_a/b`, `vbmeta_a/b`, `boot_a/b`; read the active-slot metadata; check expdb for `img_auth_required` / cert-verify records; compare against a coherent ≥V612-line stock package.

**Outcomes:**
- Mixed set found → the coherent-restore candidate (below) is alive and targeted: write only the mismatched partitions, both slots.
- Coherent set already present and still black → the restore candidate falls, and the problem is elsewhere (auth state, ARB, hardware).

Status: designed, not yet run on the reference unit.

## 2. Coherent stock restore via the accepted stock DA

**Question:** Can a complete, coherent stock set (≥V612 line) written to **both slots** through the preloader DA session boot a locked bricked unit?

**Rules learned the hard way:**
- One complete package, one version line — no mixing.
- Both slots, correct slot metadata, readback hash verification after writing.
- **Preloader not selected. nvram/nvdata/tranfs/tkv untouched. No Format All.**
- A completed write is not success; **verified boot** is success.

Plausibility ~65–70% before Stage 0; Stage 0 moves that number decisively in one direction or the other.

## 3. Force-BROM recovery — mapped, gated, do not execute yet

**Question:** Does the preloader's force-BROM path (VA `0x23cd80`) actually park the next boot in BROM `0x0003` on this device?

**What is known:** Gate analysis ([Report 05](../reports/05-force-brom-gates.md)) — `is_BR_cmd_disabled` likely passes for stock images (high confidence, not measured on the bricked unit); the img-auth-fail assert path reaches the handler in code; the USB-handshake flag is safe if no tool is attached; only the active slot's preloader header (`0x800` bytes) is zeroed. Key 1 = Volume Down is proven ([Report 04](../reports/04-force-brom-key1-identity.md)). Note: [Report 03](../reports/03-preloader-reverse-engineering.md) was written before the key-1 identity was closed and calls it unknown; Report 04 supersedes that point.

**What is unknown:** whether the bricked unit's boot even reaches that assert; whether BROM then parks at `0x0003` or falls back to the other slot; and — decisively — what DA/auth would flash it once in BROM.

**Gate:** Do not execute until a BROM DA/auth path is proven on a donor. Executing early trades "preloader + working stock DA" for "BROM + nothing", with no proven way back.

## 4. Edited MCUPM acceptance (cert2 parser mismatch)

**Question:** Does the device accept an MCUPM image built around the proven parser mismatch?

**Known:** Parser + data-hash behavior proven offline and by emulation of real code ([Report 06](../reports/06-cert2-hash-data-and-emulation.md)); both preloader slots identical in code; failure = `img auth fail` + assert, no explicit slot fallback.

**Gate:** Identical donor unit, same preloader build, proven recovery path first. Never the only phone. Do not update the preloader — a newer build can close the hole before the question is answered.

## 5. DA-side CVE mapping

**Question:** Do the V5 DA CVE cluster (CVE-2024-20141/20142, CVE-2025-20639/20641/20642), CVE-2026-68669, or CVE-2025-20696 correspond to reachable code in the local P661N DA?

**Next step:** Offline mapping of the bulletin descriptions against the local DA binary — which functions exist, which are host-side Flash Tool issues, which are device-side. Only a device-side, reachable hit earns a donor test. See [Report 02](../reports/02-cve-and-bug-sweep.md) for coverage limits (NVD/CVE.org pages could not be opened directly in that run; aggregator-sourced prerequisites are labeled as such).

## 6. Why does edited LK pass when unlocked?

**Question:** What exactly lets patched LK boot on an unlocked P661N, and does that mechanism generalize to any other partition?

**Next step:** Byte-diff a patched community LK against stock LK, then trace the preloader's LK verification path against the MCUPM path. Blocked earlier on downloading the ROMs; the diff has not been run. See [lk-vs-mcupm.md](lk-vs-mcupm.md).

## 7. Vendor preloader exploits (long-term)

UnlockTool/UMT-class "Preloader Exploit V2–V4" attacks the living preloader — this exact condition — behind licenses. A public, free equivalent would close Gate 1 without BROM at all. No public PoC exists; this is a reverse-engineering research direction, not a pending solution.

## Evidence that changes any verdict here

- A free-method log from a locked bricked P661N: USB VID/PID, DA/auth used, operation, verified boot.
- Stage 0 readback hashes from the reference unit.
- A donor-unit log showing PID `0x0003` reached by software, or an edited MCUPM booting.
- A byte-level LK diff plus the verification-path trace.
