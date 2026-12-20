> **Archive note:** This is an archived research/plan document, translated in full. It may predate later findings. For the current status and verdicts, see [../README.md](../README.md).

# BROM Test Protocol — The Bricked Reference Unit (Guided Remotely)

Prepared 3 Dec 2026. Goal of the session: the FIRST device evidence of the AIO BROM chain on a genuinely hard-bricked unit (P661N, the bricked reference unit, parked in BROM 0x0003, preloader damaged when AUP crashed it).
Model: the owner of the bricked reference unit installs the app on their daily phone, plugs the dead unit in via OTG, and is guided step by step by the project owner; the log is exported back to the project owner.

## Nature of the session
- READ-ONLY from start to finish. There is NO write step in this session.
- Pass/fail at each step is determined from the log, not from guessing.

## What is sent to the owner of the bricked reference unit before the session
1. The AIO v1.4.12 APK (the running release).
2. The verified DA file: `MT6833_2-DA-TERBUKTI-P661N.bin` (from the project's files/ folder).
3. An OTG cable + a healthy data cable (prepared by the owner of the bricked reference unit themselves).

## Session steps (sequential, one at a time)
0. The owner of the bricked reference unit installs AIO v1.4.12 on their daily phone; opens the BROM tab once so the USB permission is ready.
1. Send the DA file to the daily phone of the owner of the bricked reference unit (stored, selectable from the app).
2. On the BROM screen: turn on Auto-Detect / press Detect, then plug in the dead unit following the Enter BROM Guide in the app.
   - PASS: the unit is detected as BROM (0x0003).
3. Press Connect — handshake.
   - PASS: the hardware code is read, the connection status is alive.
4. Open Read-Only Test, run the configuration-read probe.
   - PASS: the configuration value comes back readable (not empty/timeout).
5. Send DA: select the DA file (its hash is checked by the app), press Send DA + Jump.
   - PASS: the DA answers in sync (the DA session opens).
6. DA Session — read-only commands, in order:
   a. Read storage info. PASS: storage data comes back.
   b. Read the partition map (PGPT). PASS: the partition list comes back.
   c. Back up ONE small partition. PASS: the backup file is saved on the daily phone.
7. Press Disconnect until the session closes cleanly.
8. About → Export Session Log → send the log file to the project owner.

## Stop rules
- One step fails TWICE → stop, do not repeat blindly; go straight to step 8 (export the log) and the session is over. Analyze from the log, not from trial and error.
- The unit is not detected at all after 3 replugs → stop, export the log.
- There is NO improvisation outside this list of steps during the session.

## Definition of passing the gate
Steps 2–6 passing on this bricked unit = the first device evidence of the BROM chain.
After that (not in this session): discussion of the write layer is opened, based on this session's log.
