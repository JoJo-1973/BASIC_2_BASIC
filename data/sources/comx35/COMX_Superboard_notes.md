# COMX-35 Superboard V1.2: notes on the manual (2026-12-05)
Source: `Superboard_V1_2_Manual.pdf` (99 pages, text read with pdftotext; (c) Ed Keefe & Marcel van Tongeren 2013-2016; FW build 200, PC software build 91). Nothing was run.

## What it is
A modern hardware add-on for the COMX-35 (an expansion card with USB link to a PC, RTC and NVRAM, EPROM banks, RAM banks, new boot firmware), not a new BASIC written from scratch. It replaces the BASIC ROM at $0000-$3FFF by an "SB BASIC ROM" (COMX BASIC with patches) and adds a `USB` command family (token/entry F816), a screen editor, graphics commands, internet access, and it includes F&M BASIC V2.00, the F&M monitor and COMX DOS support. Memory map: appendix A; the ROM routines are listed in appendix B.

## Facts relevant for the genealogy (all MANUAL, from "Bug fixes", "Extra Features" and appendix E)
- Base: COMX BASIC (token values and jump table of the original ROM, $80-$F0, unchanged; the SB adds addresses in column "Super Board": RUN E36D, PLOAD FCD6, DLOAD FCDC, DEFUS-related, CALL E373, USR E379, RENUMBER E714, EDIT E678, DOS E010, CARD E817, USB F816).
- Patched COMX BASIC bugs: red dot in the "!" shape, temporary stack $4FFF -> $BDFF, `10 TOUT` hanging, `READ x` without DATA crashing, line number 65535, `EDIT (10` crash, error code of SHAPE without parenthesis.
- Language changes: TOUT replaced by USB; every (x) argument may be an expression; every string value may be a string expression; error numbers shown as text (ERR CODE texts, in capitals); EDIT x shows the line number only in screen editor mode; the new RENUMBER start,end[,line]; `CARD Bx`, `CARD Sx`, `CARD Fx` (also as functions); joystick 1 mapped to the keyboard; DOS NEW called at start-up; SB error codes 86-99, 138-192 (appendix D lists COMX BASIC, F&M BASIC V2.00, printer, DOS and SB codes).
- Contains F&M BASIC V2.00 as is (error 146 "F&M BASIC not loaded", 160 "Program cannot be loaded in F&M BASIC"): lineage link to the F&M layer, not a new dialect of it.
- Changed things in start-up and screen: "W" warm start, "C" copyright screen, 80-column auto start, shapes `&` and `#` redrawn, line editor / screen editor selection (USB LINE), settings kept in NVRAM.

## Proposal (the taxonomy chat decides)
- Node "COMX-35 Superboard BASIC (SB BASIC ROM, FW build 200)", child of COMX BASIC V1.00 (probably the latest 1.x, to verify): it changes the language (expressions as arguments, text errors, new commands, patched bugs), so it satisfies the inclusion criterion (real evolution, not a few bytes).
- Relations (not ancestry): F&M BASIC V2.00 is included and usable on top of it; the expansion box ROM and COMX DOS are contained; hardware = COMX-35 + SB card (same hardware family as the expansion box).
- Not done: a layer `COMX35_SUPERBOARD_layer` with the 90+ USB commands (appendix B lists them with their ROM addresses, appendix E the token table). It would be a large job; ask if wanted.

## Open points
- Which COMX BASIC version the SB ROM derives from (V1.00 vs 1.01/1.02...): not stated in the pages read; to verify in appendix B or on the ROM image.
- Appendix E has a typo-like value (`FIXED ... 2EE/`) and no value for some commands: copy with care.
