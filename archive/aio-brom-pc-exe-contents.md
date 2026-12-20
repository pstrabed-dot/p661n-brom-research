> **Archive note:** This is an archived research/plan document, translated in full. It may predate later findings. For the current status and verdicts, see [../README.md](../README.md).

CONTENTS OF AIO-BROM-PC.exe - CHECK RESULT 16 DEC 2026
======================================================

File: AIO-BROM-PC.exe
Size: 1,830,912 bytes
SHA-256: 98f91f0adda29e35db2778702e83a05e07ab0df75f790c2099b6ed4ff36ba92d
Type: a 64-bit Windows program (PE32+ GUI, x86-64, 7 sections)

Its contents, in plain language:
1. A Windows window display (GUI) with action buttons and a log.
   Its source is main.c, 1,499 lines.
2. The DA file MT6833_2.bin embedded inside the exe (771,152 bytes),
   so no separate DA file is needed.
   DA SHA-256: fd05df0a1b8f96b137e886bd84e37ccf9749b562353e04ded316caa4f9153d02
3. The embedded payload mt6833_payload.bin (61,207 bytes).
4. The DA session module (dasession.c, 1,595 lines).
5. The DA patch module (dapatch.c, 917 lines).
6. The offline module (offline.c, 992 lines).
7. assets.c (96,443 lines), whose contents are the binary data above
   turned into code, which is why the exe file is large.

What has been proven:
- On a healthy phone, detected as preloader PID_2000.
What has not been proven:
- Entering BROM PID_0003 on the dead phone of the bricked reference unit.
  Do not claim it can before there is a PID_0003 log.

The simple version for the bricked reference unit is in a separate ZIP
(file name anonymized) - it only checks the PID, read-only,
writes nothing to the phone, one click on MULAI.bat.
