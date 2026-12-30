---
owner: chat "Documentazione"
scope: screening of every external emulator before it enters the repertoire in external/, and how Test and Emulatori share the findings
status: draft
last_review: 2026-12-29
cap: 15 KB
---

# Screening of the external emulators (user directive 2026-12-29)

Every time a new external emulator is proposed and possibly added to the repertoire in `tools/emulators/external/`, it gets a complete, detailed screening of its capabilities. The result goes in the emulator dossier (`docs/systems/emulators.md` and its results files).

## The six points

1. Which machines it can emulate.
2. How it is configured (command line, configuration file, XML, and so on).
3. What can be initialised: exact cycles, contended memory, external peripherals, interaction with the video and audio chips, memory banks, RAM content at start-up.
4. Scriptability.
5. How data are sent to it: emulated save and load, injection of keys or other signals and by which mechanism, remote debugging.
6. How data are extracted: memory dump, TCP/IP or telnet interface, screenshot, dump of the serial or parallel port or plotter, output redirection, state files.

## Test and Emulatori work together

- Test designs the suites in the most efficient way, without wasting time, tokens and resources on false leads and without ignoring profitable investigation techniques.
- Emulatori tells Test how and where to investigate: from its internal model when it can, from the external emulator when it cannot. The aim is not an internal model better or more realistic than the external emulator, but one that complements and helps Test.
- Both share and synchronise evidence and findings.

The goal is not to find the limits of the external emulator but the limits of the BASIC dialect, and to test and verify them. A limit of the emulator that lowers the ceiling of the evidence of a machine goes in `test_limit` (`docs/schema/evidence-ceiling.md`).

First step: an assessment of the external emulators already available, kept by Emulatori in [emulators-screening](../systems/emulators-screening.md).
