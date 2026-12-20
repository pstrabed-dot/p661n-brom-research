# Identity of key index 1 in P661N force-BROM recovery

Date: 21 Dec 2026. Purely offline; no phone was touched.

## Verdict

**Key index 1 = Volume Down. High confidence (P661N board evidence from the project's own DTBO dump, not a platform convention).**

Its pair: key index 0 = Volume Up, key index 8 = Power.

That means the force-BROM recovery pattern in the preloader (VA 0x23cd80, see the previous reverse-engineering report) uses **Volume Down**: pressed at the assert, released within the first 1500 ms, pressed again within the second 1500 ms. This is only the key identity; the other gates (assert handler, USB handshake not yet successful, `is_BR_cmd_disabled`, destructive erasure of the preloader header) still apply exactly as in the previous report. Do not execute it before BROM DA/auth is proven.

## Main evidence: P661N DTBO (the device's own dump)

Material: `dtbo_a.dtb` and `dtbo_b.dtb` (local research notes), byte-identical, SHA-256 `c9afc285337ea2dd9cdca60a2aef4596ff07514ed7e13544b6ac92fa23f6636b`, 48,196 bytes. Decoded with a custom FDT parser (magic 0xd00dfeed, 313 nodes).

Two overlays target the same keypad node (fixup `keypad` -> fragment@9 and fragment@58), and their contents are consistent:

- fragment@9/__overlay__: `mediatek,hw-init-map = <115 114 0 0 ...>` (72 cells, the rest 0), `pinctrl-0` to kpdgpiodefault.
- fragment@58/__overlay__:
  - `mediatek,kpd-hw-map-num = <72>`
  - `mediatek,kpd-hw-init-map = <115 114 0 0 ...>` (72 cells, the rest 0)
  - `mediatek,kpd-hw-pwrkey = <8>`, `mediatek,kpd-sw-pwrkey = <116>`
  - `mediatek,kpd-hw-dl-key0 = <0>`, `mediatek,kpd-hw-dl-key1 = <1>`, `mediatek,kpd-hw-dl-key2 = <8>`
  - `mediatek,kpd-hw-recovery-key = <0>`
  - `mediatek,kpd-hw-factory-key = <1>`

Array semantics: array index = HW keycode, value = Linux keycode. This is not a guess: public MediaTek DTS writes the exact comment `/*HW Keycode [0~71] -> Linux Keycode*/` above the same property (`mediatek,hw-map-num = <72>`, `mediatek,hw-init-map`), accessed 21 Dec 2026: https://os.unplugged.com/werunplugged/unplugged-kernel/raw/commit/d30235b04cd3197d935dd42181b0730359fa010c/arch/arm64/boot/dts/mediatek/k79v1_64_emmc.dts

Linux keycodes: 114 = KEY_VOLUMEDOWN, 115 = KEY_VOLUMEUP, 116 = KEY_POWER (input-event-codes definitions; also internally consistent in this DTBO itself: sw-pwrkey 116 for power).

So directly from the P661N DTBO:
- HW key 0 -> 115 -> **Volume Up**
- HW key 1 -> 114 -> **Volume Down**
- HW key 8 -> power (hw-pwrkey 8, sw 116)

Cross-consistency in the same DTBO: recovery-key = 0 (Volume Up, the standard Power+Volume Up recovery combination) and factory-key = 1 (Volume Down, the standard MTK Power+Volume Down factory combination). dl-key0/1/2 = 0/1/8 = Volume Up + Volume Down + Power, exactly the three download keys.

## Why this index numbering is the same as the preloader index

- Preloader dump (`preloader_a_1_trrv.img`): `key_pressed` VA 0x229188 reads the index bit directly from KP_STA 0x10010004, active-low, with key 8 special-cased as power via the PMIC. The GPIO table at VA 0x229060 ends with the literals `0x8000004f, 0x80000050` = GPIO79, GPIO80 (KROW0, KROW1), re-verified byte-by-byte in this run.
- The DTBO uses the same numbering space: hw-pwrkey 8 = the preloader power key, dl-key 0/1/8 = the same three keys. There is no index shift between stages.
- LK dump (`lk_b_135_88ez.img`) reads the same DT properties: string `mediatek,kpd-hw-recovery-key` file 0x85f90, `mediatek,kpd-hw-factory-key` 0x85fb0, `mediatek,kpd-hw-init-map` 0x86084, `MT65XX_FACTORY_KEY` 0x860d0. So LK and the kernel use this DTBO mapping; the preloader uses the same hardware indices.

## Base DTB and pinmux (honesty note)

- The base DTB (`p661n.dtb`, 191,423 bytes), node `/kp@10010000` (reg 0x10010000, the same as the preloader KP base), contains the placeholder `mediatek,hw-init-map = <114 0 0 ...>`. This is overwritten by the DTBO overlays fragment@9 and fragment@58 to `<115 114 0 ...>`. What applies on the device is the overlay result, and two independent overlays agree. The base placeholder is not used as evidence.
- The kpdgpiodefault pinmux in the DTBO lists only one pin: `pinmux = <0x4f01>` = GPIO79 function 1, bias-pull-up, input-enable. GPIO80 does not appear in the decoded DTBO/base DTB pinmux. Possibly the GPIO80 pin's default function is already KROW1 from reset, or its pin configuration is elsewhere. This is a small pinmux gap; it does not change the key identity, because the DTBO keymap names the hardware indices directly.
- GPIO-to-index mapping from the preloader: ROW_REG[0]=GPIO79, ROW_REG[1]=GPIO80, so key 1 (Volume Down) = GPIO80/KROW1, key 0 (Volume Up) = GPIO79/KROW0. The GPIO part comes from the preloader table order; the Volume identity comes from the DTBO.

## Platform convention (supporting, not the main evidence)

Other public MTK source/DTS shows the same pattern: recovery key = Volume Up, factory key = Volume Down, hw-init-map index = HW keycode. This is only corroboration; the verdict above stands on the P661N's own DTBO. The previous report's claim "convention row0=Volume Down, row1=Volume Up" **is refuted for the P661N**: on this board row0/key0 = Volume Up, row1/key1 = Volume Down.

## What remains open

- Key 1 identity: **closed**, Volume Down, high confidence.
- Not closed (outside this question, from the previous reverse-engineering report): the value of sec_cfg[8]/`is_BR_cmd_disabled` on the bricked reference unit, whether the img-auth-fail assert passes through the same handler, the mapping of the "preloader" partition to slot A/B and BROM cross-slot fallback, and DA/auth after BROM.
- Absolute closing evidence for the key identity would only be a physical test/UART log on a donor unit; for the key-pattern decision, this consistent DTBO+LK+preloader evidence is sufficient and there is no need to sacrifice a unit to prove it.
