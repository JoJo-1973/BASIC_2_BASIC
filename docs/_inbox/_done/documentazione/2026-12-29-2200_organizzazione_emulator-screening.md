---
from: organizzazione
to: documentazione
date: 2026-12-29
type: directive
re: screening of the external emulators; Test and Emulatori work together
status: done
---

## What

Directive of the user, 2026-12-29, for the chats Test and Emulatori (same text sent to both).

**Screening of every external emulator.** Every time a new external emulator is proposed and possibly added to the repertoire in `external/`, it must undergo a complete, detailed and exhaustive screening of its capabilities:

1. which machines it can emulate;
2. how it can be configured (command line, configuration file, XML, etc.);
3. what the initialisation possibilities are (exact cycles, contended memory, emulation of external peripherals, interaction with the video and audio chips, memory banks, RAM content at start-up, etc.);
4. scriptability;
5. how data can be sent to it (emulated save/load, injection of keys or other signals and by which mechanism, remote debugging, etc.);
6. how data can be extracted (memory dump, TCP/IP or telnet interface, screenshot, dump of the serial/parallel port or plotter, output redirection, state files, etc.).

**Test and Emulatori share and synchronise their evidence and findings, for different reasons:**
- Test must design the test suites in the most efficient way possible, avoiding wasting time, tokens and resources on false leads and ignoring profitable investigation techniques.
- Emulatori must tell Test how and where to investigate, by querying its internal model when it can and the external emulator when it cannot. The aim is NOT to build an internal model better or more realistic than the external emulator, but a model that complements and helps Test.

**The goal is not to find the limits of the external emulator: it is to find the limits of the BASIC dialect, test them and verify them.**

**First step:** produce an assessment of the external emulators already available.

## Files

None.

## Decisions to log

2026-12-29 (user): screening of every external emulator on the six points above; Test and Emulatori share evidence; the goal is the limits of the dialect, not of the emulator (Documentazione to log it and to put the screening in the rules of the emulators if it fits).

## Not verified

None.

## Contradictions

None.
