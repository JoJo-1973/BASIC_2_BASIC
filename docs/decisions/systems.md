---
owner: chat "Documentazione"
scope: Systems: decisions and facts of each machine and dialect (decisions D-0020 to D-0223 moved from docs/DECISIONS.md, one line each)
status: stable
last_review: 2026-12-12
cap: 15 KB
---

# Decisions: Systems: decisions and facts of each machine and dialect

Format as in `docs/DECISIONS.md`. Newer decisions (those still in `docs/DECISIONS.md`) win over these.

D-0020 | 2026-11-28 | user | ASR-33: ESC ($1B) and ALT MODE ($7D) are two distinct keys; the Teletype manual is authoritative | docs/systems/dartmouth-asr33-keyboard.md
D-0021 | 2026-11-28 | user | the ZX80 ROM listing is the final proof where it disagrees with data entered by the editor; ZX80 key planes K mode, L mode, SHIFT | docs/systems/zx80.md
D-0023 | 2026-11-29 | user | Dartmouth terminal commands (HELLO, OLD, NEW, BYE...) are firmware of the machines, not entries | docs/schema/entry-usage-and-implementation.md
D-0028 | 2026-12-06 | docs | DATA limit stated as 64 values on DTSS-Win and 1280 in the object (5120 dropped); DIM about 2060; GOSUB 161 levels; FOR 13 compile / 26 run | docs/systems/dartmouth.md
D-0044 | 2026-12-05 | user | machine facts of ZX80 and FX-700P: TEXT_ONLY for pseudo-graphic characters; FX-700P, PB-100 and PC-4 are identical except the RAM (video, sound, peripherals) | docs/systems/fx700p.md
D-0053 | 2026-12-06 | user + COMX-35 | dialect COMX-35 Superboard BASIC (id 550001): core + Superboard layer required, DOS / printer / 80 columns optional, no box layer | docs/systems/comx35.md
D-0054 | 2026-12-06 | COMX-35 | DOS ROM: 52 directory entries, 6 open files, error 133 "not yet open"; the handler at $B600/$B700 is not in the dump fdc.bin | docs/systems/comx35.md
D-0055 | 2026-12-06 | COMX-35 | bit 0 of the video command OUT 5 = access to character memory (CDP1869 datasheet) | docs/systems/comx35.md
D-0056 | 2026-12-01 | Dartmouth | GE-235 suite on the emulator with --dtss-win: LOG_EMU_T001_T243.TXT (md5 fd08b4e0), 227 of 243 identical to DTSS-Win | docs/systems/ge235.md
D-0057 | 2026-12-01 | Dartmouth | programs without END: the rule "last line without its first character" does not reproduce on the object; known difference; noend_fill stays off | docs/systems/ge235.md
D-0058 | 2026-12-01 | Dartmouth | DATA over 64 values: hypothesis (not proved) of a restart at 0o20001 at the first disk call; closes 21 tests and T039 | docs/systems/ge235.md
D-0059 | 2026-12-05 | Dartmouth | RELATIONAL_COMPOUND/RELATIONAL_REVERSED, type features and machine data entered in dartmouth.py, verified 0 | docs/systems/dartmouth.md
D-0060 | 2026-12-06 | Dartmouth | the emulator rule for numbers below 0.1 is not confirmed (DTSS-Win prints 4.12519 E-2, 1.00000 E-7, 1000000 for 1E6); LOG(0) and 0 to a negative power give -/+5.78960 E 76 | docs/systems/ge235.md
D-0066 | 2026-12-05 | Altair | machine video TELEPRINTER / TEXT_ONLY / EXPANSION; modules ALTAIR_88_SIO and ALTAIR_88_2SIO without layer | docs/systems/altair.md
D-0067 | 2026-12-05 | Altair | RELATIONAL_COMPOUND = sequence of tokens, RELATIONAL_REVERSED = Yes, DEFAULT_NUMERIC_TYPE = Floating point, TYPE_DECLARATION = None, MIXED_NUMERIC_MODES = Not applicable (verified 0); no &H or &O constants | docs/systems/altair.md
D-0068 | 2026-12-06 | Altair | CONTROL codes checked, no corrections; the actions OUT, INP, WAIT, NULL, FRE are linked to entries | docs/systems/altair.md
D-0075 | 2026-12-04 | Apple I | RELATIONAL_COMPOUND, RELATIONAL_REVERSED and the type features entered for Apple I (verified 0); no rows in type_declaration | docs/systems/apple1.md
D-0076 | 2026-12-05 | Apple I | forms with no effect have the action SYS_NO_EFFECT; USR MEM_CALL, ^ OP_POWER, HIMEM/LOMEM MEM_GET_*; per-layer notes only where versions differ (form_action_note for OFF in Huston) | docs/systems/apple1.md
D-0077 | 2026-12-05 | Apple I | entries that depend on uninitialised RAM (HIMEM in D, PLOT and OFF in Huston) are described as such; the emulator keeps RAM at zero | docs/systems/apple1.md
D-0079 | 2026-12-05 | Apple I | Apple-1 machine data: native video, text only, black and white (inferred from the signal), no sound, cassette on expansion (ACI); the ACI stays firmware, no hardware module; Replica 1 empty | docs/systems/apple1.md
D-0080 | 2026-12-06 | Apple I | character_code.kind follows the ROM: $DF is CONTROL (backspace) | docs/systems/apple1.md
D-0093 | 2026-12-04 | Apple I | verified = 1 only on what the passed POM1 cases cover in full (8 features, 22 entry errors); user decision; POM1 results: C 62, D 61, H 58, N 60 PASS | docs/systems/apple1.md
D-0094 | 2026-11-29 | Altair | BASIC 1.0 is the core layer and 8K 2.0 a layer on top (two dialects); the console is a Teletype ASR-33, the machine has no video | docs/systems/altair.md
D-0099 | 2026-12-06 | user | ZX81 is not added yet: announced with its own generator and id block 600000, work not started | docs/systems/zx80.md
D-0105 | 2026-12-06 | Casio FX-700P | FX-700P dossier and generator checked against the sources now in data/sources/fx700p/ (additions only: sources 100012-100015, five fixed memory addresses, peripheral notes); a rebuild is needed for the new rows to reach the database | docs/systems/fx700p.md
D-0107 | 2026-12-06 | Casio FX-700P | the Tandy PC-4 Programming Guide confirms the character arrays K$(0)-K$(9) (memories K-T; A(0)-A(9) are A-J); recorded in source 100008 and the dossier; not tested on the FX-700P | docs/systems/fx700p.md
D-0108 | 2026-12-06 | Dartmouth | DIM limit measured on DTSS-Win (cases T244-T290): a short program accepts 2063 elements and refuses 2064; with 40 more lines the limit is 1946; the limit is on (rows+1)*(columns+1) and agrees with (8190 - ploc)/2; D-0092 and D-0102 are superseded | docs/systems/dartmouth-limits-and-errors.md
D-0116 | 2026-12-06 | COMX-35 | Superboard screen-editor keys use the keyboard codes: CNTL-R $8C, CNTL-S $87 (manual A.2), not letter minus 64 | docs/systems/comx35.md
D-0117 | 2026-12-06 | Casio FX-700P | rule G7 of STYLE_SITE applied to the FX-700P data: keys to press are written [[KEY]], typed commands in backticks (12 rows of data/fx700p.py); no value changed; a rebuild is needed | docs/systems/fx700p.md
D-0122 | 2026-12-06 | Casio FX-700P | rule G10 of STYLE_SITE applied to the FX-700P data: what the computer displays or answers is written between double braces ({{ERR 2}}, {{42}}, ...), 15 texts of data/fx700p.py; no value changed; a rebuild is needed | docs/systems/fx700p.md
D-0123 | 2026-12-06 | Dartmouth | rules G7 and G10 applied to the firmware texts of the GE-225/235/635; S is a reserved character only in the Datanet-30 executive of 1965 (listing [12] line 1310); in the October 1964 executive and the GE-635 it is only a key pressed while the computer types (a line with S alone not verified) | data/dartmouth.py
D-0135 | 2026-12-11 | Dartmouth | dialect names follow M20: Dartmouth BASIC (1st Edition) to (4th Edition), firmware Datanet-30 Executive (1965); the layer names are not renamed until Interfaccia says they are shown; authors added to three sources (G13) | data/dartmouth.py
D-0153 | 2026-12-12 | COMX-35 | POUT and TOUT are official entries of COMX BASIC V1.00: POUT searches a printer ROM card (action SYS_CARD_START, error 62 tested), TOUT has no visible effect as a direct command and hangs in a program line (tested) | docs/systems/comx35.md
D-0154 | 2026-12-13 | COMX-35 | new dialect COMX35_BASIC_V104 (COMX BASIC V1.04, High Speed Direct Connect) in data/comx35_v104.py: BAUD replaces TOUT, serial PSAVE/PLOAD/DSAVE/DLOAD (inferred); the four COMX-35 dialect names follow the name + version rule; V1.01-V1.03 are versions of V1.00 | docs/systems/comx35.md
D-0155 | 2026-12-12 | user | the title of the ZX80 dialect is "Sinclair ZX80 BASIC (4K)" (source: Appendix II "4K BASIC FOR ZX-80" of the ZX80 Operating Manual; "4K ROM" dropped, rule of docs/schema/levels-and-dialects.md) | docs/systems/zx80.md
D-0156 | 2026-12-12 | Dartmouth | firmware storage commands use DISK_PROG_SAVE, DISK_PROG_LOAD, DOS_DELETE, DOS_DIRECTORY and DOS_RENAME; the TAPE command of the GE-635 (paper tape, not disk) uses TAPE_PROG_LOAD | docs/systems/dartmouth-actions.md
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
