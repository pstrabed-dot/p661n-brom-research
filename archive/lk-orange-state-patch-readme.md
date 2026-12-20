> **Archive note:** This is an archived research/plan document, translated in full. It may predate later findings. For the current status and verdicts, see [../README.md](../README.md).

LK patch to remove the Orange State - Itel P55 5G (P661N)
NOT YET FLASH-TESTED. Do not flash before the hash of the lk currently on the phone matches the source dump.

Base: the project owner's own lk_b dump (25 Nov 2026)
Size: 2097152 bytes
Original SHA-256: a487d88c0735ef8d599ff6aaa7726bd97a2a079b63ac6b418a29d3f68daa068a
Patched SHA-256 : d6ad0ff94734e8cc53acdabcf19b1b4b31d6cf6a43cf4f0cb634c31d410e0266

The patch is only 4 bytes at offset 0x4abe0:
  original: 08 b5 ea f7  (push {r3,lr} ; bl ...)
  patched : 00 20 70 47  (movs r0,#0 ; bx lr)

Reason: the function at 0x4abe0 is the Orange State display.
Its contents print "Orange State" (0xbb00c), "Your device has been unlocked..."
(0xbb01c), "Your device will boot in 5 seconds" (0xab520),
then a 5000 ms delay (movw r0,#0x1388 at 0x4ac12), then return 0.
Its only caller is the boot_state==2 (orange) branch at 0x4ad26.
Return 0 is preserved, so the subsequent boot flow is exactly the same.
Red State (function 0x4ac30, return -1) is not touched.
androidboot.verifiedbootstate=orange is also not touched:
what disappears is only the text + the 5-second delay; the orange status to Android remains.

Before flashing, it is MANDATORY to:
1. Check the hashes of the currently installed lk_a and lk_b; they must be the same as the original SHA above.
   If they differ, do not use this patch; dissect again from a new dump.
2. Back up the original lk_a + lk_b off the phone.
3. Prepare the way back (fastboot flash lk_a/lk_b with the original files) before starting.
