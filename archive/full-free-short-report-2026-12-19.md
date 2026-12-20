> **Archive note:** This is an archived research report, preserved as written at the time. For the current status and final verdicts, see the repository [README](../README.md).

# Itel P55 5G (P661N) — Proven completely free revival?

Date read: 2026-12-19 WIB. Index search/page opens only; no sign-in, no crack downloads, no contact.
Premise (mission): MT6833/UFS, locked, V612+, black screen, no fastboot, preloader 0E8D:2000, stock signed DA accepted, SBC+DAA on, SLA off (0x5). Full free = no credits/licence/dongle/rental/paid remote/paid centre.

## Summary
No proven completely free method found (confidence high ~90%). Documented P661N revivals are paid remote auth flash or vendor list claims inside paid tools. No public log shows BROM PID 0003 + DA + writes + boot via free route.
Strongest unproven: Penumbra/Antumbra preloader + stock signed DA1, plain exact signed writes or Carbonara DA2 patch if DA-SLA blocks. See section 8 test.

Classification: SPFT+old bypass ruled out 2024+ (high); mtkclient Kamakiri from preloader-only ruled out as-is (high); stock-DA exact signed flash plausible unproven (medium); Carbonara plausible unproven strongest (medium-low); Kamakiri2 only if BROM via testpoint, unproven (low); Heapbait/Pesto ruled out V6-only/no public Pesto (high); Fenrir/Kaeru ruled out locked (high); CVE-2025-20730 ruled out needs System priv (high); public Sec2024 MT6833 DA/auth/ENG not found free (high); Phoenix/TFM/AMT/UnlockTool/Chimera vendor claim + paid (high); TFT/TF vendor claim, no MT6833 profile (med-high); Carlcare warranty only if covered; testpoint no P661N source.

## 1. Free success specifically P661N?
None. Paid remote: Facebook 2026-05-28 "REMOTE SERVICE COMPLETED SUCCESSFULLY! ITEL P55 5G (P661N)" auth flash, photos only https://www.facebook.com/groups/779967843500098/permalink/1315563119940565/
Free failures verbatim Hovatek 2025-02-07 thread-48005: STATUS_BROM_CMD_SEND_DA_FAIL (0xC0060003); Auth Bypass "Disable SLA and DAA Error"; Bypass Utility "Status is 7024"; MTKClient "Couldn't get device configuration" https://www.hovatek.com/forum/thread-48005.html
XDA: same P661N user "did everything from MTK Auth Bypass tool and SP Flash Tool to MTK Bypass Utility and MTKClient. All of them can't fix"; reply paid rent tool under $5; X6711 MT6833 unbricked via AMT https://xdaforums.com/t/it-is-my-phone-brick-after-relock-bootloader.4694239/post-89728238
Vendor lists not successes: AMT P55 5G AUTH P661N Flash/Fix DL Image https://www.androidmultitool.org/supported-models/itel ; HalabTech says sourced from tool site, not personal experience https://news.halabtech.com/itel-p55-5g-auth-p661n-en-2026-02/ ; TFM V4.0 2026-12-08 lists P55 5G P661N MT6833 Heapbait/Pesto https://forum.gsmhosting.com/vbb/f1119/tfm-tool-pro-added-4-0-0-mtk-v5-v6-xiaomi-infinix-tecno-oppo-realme-many-models-free-3458123/
Firmware SEO pages list V612/V641 generic steps, some premium, no log https://repairmymobile.co/page/386/?attachment_id=lfccobspruvtooje

## 2. Open-source tools
MT6833 Transsion scatter/XFlash V5; Heapbait V6 only https://penumbra.itssho.my/Mediatek/Exploits/Heapbait
mtkclient Kamakiri needs BROM. X6711: "transsion patched... stuck at preloader mode! MTK Client exploitation fails... need signed DA and Auth... crashing preloader to brom didn't work" https://xdaforums.com/t/bricked-infinix-note-30-5g-after-flashing-twrp-and-gsi-cant-install-mtk-drivers.4718286/ Xiaomi MT6833 Kamakiri works, different OEM policy https://github.com/jz8root/xiaomi-hyperos-bootloader-unlock/blob/HEAD/README.md
Penumbra=library, Antumbra=CLI. FAQ: no signer = paid auth; 0x7024 DAA, only official DA; DA-SLA rejection = paid auth https://penumbra.itssho.my/Penumbra/FAQ
Kamakiri2/linecode BootROM exploit, needs BROM 0003, unit only 2000 https://git.kaerulabs.com/shomy/penumbra
Carbonara V5+V6 DA1 boot_to hash overwrite. Needs signed DA1, unpatched DA; pre-2024 vulnerable, 2024+ not guaranteed https://penumbra.itssho.my/Mediatek/Exploits/Carbonara V612 DA likely patched/anti-rollback; no Transsion MT6833 log.
Heapbait DA2 heap overflow V6/XML, patched Nov 2024 https://blog.r0rt1z2.com/posts/exploiting-mediatek-datwo/ Pesto only TFM dropdown name, no public code.
Fenrir needs seccfg unlocked (Nothing 2a/CMF) https://cybersecuritynews.com/nothing-phone-code-execution-vulnerability/amp/ Kaeru patched LK needs unlocked https://github.com/zenfyrdev/bootloader-unlock-wall-of-shame
CVE-2025-20730 2025-11-04 MT6833, preloader insecure default, requires already System privilege, no USB unbrick PoC https://echelongraph.io/pulse/CVE-2025-20730 DA heap CVEs Apr2025 list MT6835+ not MT6833 https://www.mediatek.com/product-security-bulletin/april-2025
