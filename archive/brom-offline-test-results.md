> **Archive note:** This is an archived research/plan document, translated in full. It may predate later findings. For the current status and verdicts, see [../README.md](../README.md).

Offline test v0.26 — Read-Only BROM Test (Penumbra style) + DA/Auth Inspector — 27 Nov 2026
Harness: TestMain.kt (in this folder) compiled together with the same PRODUCTION BromReadOnlyLogic.kt
+ DaInspectorLogic.kt (not an imitation) with
kotlin-compiler-embeddable 2.0.20 (JVM, without Android), then run
as TestMainKt.
Result: 57/57 PASS, "SEMUA UJI LULUS" ["ALL TESTS PASSED"].

Part A — BromReadOnlyLogic (synthetic byte vectors):
- detectStage: (0x0E8D,0x0003)=BROM, (0x0E8D,0x2000)=PRELOADER,
  (0x0E8D,0x2001)=DA_MODE, (0x0E8D,0x201C)=MTK_OTHER, (0x18D1,0xD00D)=NOT_MTK
- parseHwCodeResponse: "09 89 00 00" -> hw 0x0989 status 0 OK and
  describeHwCode names MT6833; status 0x1D0D is read big-endian;
  a response <4 bytes -> null
- parseTargetConfigResponse (u32 BE + status u16 BE): 0x07 -> SBC+SLA+DAA
  all active; 0x00 -> all inactive; 0x02 -> SLA only; 0x04 -> DAA only;
  bit8 is recorded as an extra bit; a short response -> null
- parseIdResponse (u32 BE length + data + status u16 LE): a 32-byte SOC ID
  with status 0 OK (full hex); an ME ID with LE status 0x7024 is read as
  0x7024 (not 0x2470); length 1000 (>64) is rejected with value=null;
  a response <4 bytes -> null
- Status table: 0x0000=OK; 0x1D0D names SLA; 0x7024 =
  DAA_SIG_VERIFY_FAILED; an unknown code -> null; DA stage
  0xC0070004 = DA_HASH_MISMATCH
- buildReport: config SLA+DAA -> lines "SLA: AKTIF" ["SLA: ACTIVE"], "DAA: AKTIF" ["DAA: ACTIVE"], verdict
  "tertutup" ["closed"], the SOC ID hex is shown, the last line = the stop note
  ("Tidak ada SEND_AUTH, tidak ada SEND_DA" ["There is no SEND_AUTH, there is no SEND_DA"]); config 0 -> verdict "semua
  nonaktif" ["all inactive"]; all arguments null -> "vonis keamanan tidak bisa diberikan" ["a security verdict cannot be given"]
  and there is NO "Vonis terbaca:" ["Verdict read:"] line

Part B — DaInspectorLogic (REAL FILE fixtures, not synthetic):
Fixtures: references/da-auth-zip/ (the extracted group DA zip) +
(local research notes) (the project owner's upload of 22 Nov).
- MT6833_DA_File/MTK_AllInOne_DA.bin (zip): DA_CONTAINER, version 4, name
  "MTK_AllInOne_DA_v3.3001.2021/02/04.13:36_536568", HW entries
  [0x6833, 0x6853]; the 0x6833 entry = 3 regions, DA1 region @0x200000
  length 330088 sig 256 (exactly the size of the loose MT6833_DA1.bin);
  verdict GENERIC_INDICATED; dates read "2021/02/04" + "Nov  3 2020"
- user/files/MTK_AllInOne_DA_1_33jr.bin: identical result (the same container)
- auth_sv5.auth (zip) + auth_sv5_0_m4wa.auth (the project owner's): AUTH_SV5; GFH blocks
  = [FILE_INFO @0 size 56 type 0, TOOL_AUTH @56 size 1944 type 5];
  the size declared by FILE_INFO = 2256 (= the real file size);
  verdict INFO (an SLA public key, not private)
- MT6833_DA1.bin: DA_RAW_IMAGE; date "Nov  3 2020"; MT6833 is named;
  verdict NO_EVIDENCE (the inspector does not invent an origin)
- MT6833_DA1 (2).bin: DA_RAW_IMAGE; the markers "[oplus]" + "oppo_custom"
  are read; verdict GENERIC_INDICATED (Oppo origin, not P661N)
- MT6833_15_2025_DA1.bin: date "May  9 2021" (the file name deceives:
  "2025" but the build is 2021); marker [OPPO]; verdict GENERIC_INDICATED
- MT6833_2025_DA1.bin: date "Dec 19 2023"; the important string
  "DA SLA Customer Disabled." is recorded in notableStrings
- A synthetic random 4 KB file: UNKNOWN + NO_EVIDENCE
- An incomplete sample (complete=false): the limitation "hanya sebagian
  yang dipindai" ["only part was scanned"] is stated in the evidence list

Limit: this test proves the parser & inspector against real bytes/files
on the JVM. The physical BROM protocol (handshake over a USB cable to a P661N)
has NOT yet been tested on a device — see the v0.26 release report.
