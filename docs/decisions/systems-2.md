---
owner: chat "Documentazione"
scope: Systems, newer decisions from D-0160 (machines and dialects) moved from docs/DECISIONS.md; older ones are in docs/decisions/systems.md
status: stable
last_review: 2026-12-23
cap: 15 KB
---

D-0160 | 2026-12-11 | Altair | the two tape images of the Altair sources carry author "Micro-Soft (software)" plus the image provider; year 1975 is the year of the software, the date of the image files is to verify (G13) | data/altair.py
D-0162 | 2026-12-12 | Apple I | Replica 1: year 2003, medium of its dialect ROM, no cassette interface and no ACI firmware; its monitor is the same ROM as the Apple-1's (statement of the editor, source not read by Claude) and belongs to the hardware module APPLE1_MONITOR_ROM (kind ROM, built in on both machines); supersedes the "Replica 1 empty" of D-0079 | docs/systems/apple1-hardware.md
D-0163 | 2026-12-12 | Apple I | the ACI storage commands and procedures use TAPE_MEMORY_SAVE and TAPE_MEMORY_LOAD (TAPE_SAVE and TAPE_LOAD are no longer used by Apple I) | docs/systems/apple1.md
D-0164 | 2026-12-12 | Apple I | sources without author or year (ACI disassembly page, disassemblies of BASIC): author "Unknown" and "year not stated" in the notes (G13) | docs/systems/apple1.md
D-0166 | 2026-12-04 | Apple I | the Unicode names of the Apple I glyphs were checked against Unicode 18.0.0: no difference | docs/systems/apple1.md
D-0201 | 2026-12-14 | Dartmouth | examples: every example has a form, captions of one sentence of at most 200 characters without source citations, at most 4 examples per form, examples not run on DTSS-Win or the emulator have verified = 0 (rule A17) | data/dartmouth.py
D-0202 | 2026-12-14 | Dartmouth | entry.no_errors stays 0 for the entries without recorded errors until a test tries to make them fail; six examples removed from the entry pages (ids of the tests <edition>: <entry> #<k> shift) | data/dartmouth.py
D-0205 | 2026-12-14 | Dartmouth | parameter names and descriptions follow docs/schema/formulaic-parameters.md; free names kept for PRINT label/string, RND x, MAT and CHANGE...TO (dossier) | data/dartmouth.py
D-0211 | 2026-12-14 | Dartmouth | PRINT: all items are the parameter item; second form PRINT "text" item for a literal string followed by an expression with no separator (user decision, via Organizzazione) | data/dartmouth.py
D-0223 | 2026-12-14 | GE-235 | owner of docs/systems/ge235*.md, tools/gecos/ and tests/dartmouth/emulator/ is the chat Disassemblatore GE-235 (slug ge235); tests/dartmouth/EMULATOR_COMPARE.md is kept by Test, which receives the emulator log from ge235 | PROJECT.md
D-0254 | 2026-12-18 | Dartmouth | no_errors = 1 for Dartmouth REM and STOP (1st edition REM; 2nd edition and Card STOP; tests of DTSS-Win, INFERRED) | docs/systems/dartmouth.md
D-0263 | 2026-12-18 | COMX-35 | errors observed on the machine are entered as TESTED rows next to the ROM rows; where they disagree both stay and the cause says so | docs/systems/comx35.md
D-0264 | 2026-12-18 | GE-235 | GE-235 emulator, trap off: overflow in multiply gives 0, in add, subtract and divide it leaves the first operand (INFERRED from DTSS-Win T351, T353, T569..T572) | docs/systems/ge235.md
D-0300 | 2026-12-20 | user | existence and behaviour of the unary plus (accepted or not, with strings, precedence) is a mandatory coverage check for every dialect (key mandatory:UNARY_PLUS), because manuals often omit it | docs/rules/test-suites.md
D-0330 | 2026-12-21 | user | a result of an internal emulator, or of an external one that is not the machine's reference, is INFERRED and decides which cases the user runs on the reference emulator; a CPU or device is accepted only when it reproduces a reference trace or a standard CPU test | docs/systems/emulators.md
D-0331 | 2026-12-21 | user | the engine for the bulk tests of a machine (internal or external scriptable emulator) is chosen machine by machine with a five-criteria evaluation card kept in docs/systems/emulators.md section 2; framework phase F0 done, F1 (COMX-35 core on the 1802 emulator, acceptance on trace3.log and trace4.log) next | docs/systems/emulators.md
D-0336 | 2026-12-21 | Apple I | RETYPE LINE (version D) is a WARNING, REPEATS (owner's reading of the manual, to confirm) | data/apple1.py
D-0342 | 2026-12-21 | user | Variable types panel: under the table one sentence per data_type.variable_use that is not SCALAR_AND_INDEXED ("No arrays of String." / "No variables of type Long."); no new column in Data types | docs/site/style-dialect-page.md
D-0356 | 2026-12-22 | FX-700P | PB-100 keys B, N, M are in the standard order; the cap swap in photograph [17] is a defect of that unit | data/fx700p.py
D-0357 | 2026-12-22 | Dartmouth | the ASR-33 keyboard drawing (layout_*, evidence) lives in data/asr33.py, imported by data/dartmouth.py and data/altair.py; positions are read on drawings and photos (approximate, verified = 0) | data/asr33.py
D-0359 | 2026-12-23 | user | the COMX-35 generators carry a three-digit order number (comx35_NNN_topic.py, steps of 10, comx35.py stays first) instead of a growing run of z; sorted names keep the load order of build_database.py | data/comx35_*.py
