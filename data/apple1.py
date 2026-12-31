"""BASIC 2 BASIC - data source for Apple I BASIC (1976-1980): versions C, D, Huston and Nelson's patch.

Generates data/apple1.sql:   python data/apple1.py

Four layers, one dialect each (decision of the chat "Apple I", 2026-11-28):
    APPLE1_C_core        C, 1976       the earliest copy known (INP, OUT...TO, SIGN; numeric INPUT does not work)
    APPLE1_D_layer       D, late 1976  the version of the Preliminary Apple BASIC Users Manual (October 1976)
    APPLE1_HUSTON_layer  Huston        D + 69 bytes: the operator ^ works (branch of D)
    APPLE1_NELSON_layer  Nelson        D + 68 bytes: HIMEM= and LOMEM= keep the program (branch of D, ~1980)
Dialects: C = core; D = core + D; Huston = core + D + Huston; Nelson = core + D + Nelson (a branch of the stack, as
Card BASIC in data/dartmouth.py: the generator keeps the state of each layer and starts every layer from the state of
the one it is based on).
Sources A and B (W. Sander's testimony, no known copy) are lineage nodes only (data/lineage.py).

Nothing here was tested on a real Apple I. Facts come from: the manual [1], the Apple-1 operation manual [2], the
disassemblies [3] and a 6502 emulator written in the chat for this analysis [8]; what only the code or the emulator
says is INFERRED (`ev="INFERRED"`), what the manual says is MANUAL. Examples, errors and features are all to verify.
The tokens, layouts and differences between versions are in the database tables below (analysis of 27/11/2026).

Tokens: the token of a keyword depends on the context (Apple I: "=" has five tokens, "(" seven, "," fifteen, PRINT
three): `token.context` says which, and a KEYWORD node of a syntax tree names its token with `ctx=` when the form
fixes it. Every explicit id is ID + n (zx80: 1..; fx700p: 100000 + n; dartmouth: 200000 + n).
"""

import unicodedata
import copy
import os
import re

ID = 300000                       # offset of every explicit id of this dialect

# ---------------------------------------------------------------------
# References to the base data (data/base.sql)
# ---------------------------------------------------------------------
TYPE_CLASS = {"NUMERIC": 1, "INTEGER": 2, "REAL": 3, "STRING": 4, "ANY": 5, "BOOLEAN": 6}
CATEGORY = {"STATEMENT": 1, "FUNCTION": 3, "OPERATOR": 4, "SYSTEM_VARIABLE": 5, "RESERVED_VARIABLE": 6}
OPERATOR_CLASS = {"ARITHMETIC": 1, "BITWISE": 2, "CONDITIONAL": 3, "LOGICAL": 4, "INDIRECTION": 5,
                  "RELATIONAL": 6, "STRING": 7, "GROUPING": 8, "UNARY_ARITHMETIC": 9, "FUNCTION_CALL": 10}


def category_id(cat):
    return CATEGORY[cat]


def usage_mode(e):
    """entry.usage_mode: written for every entry (key `usage`). The parser itself decides it in the Apple I
    (syntax table): LIST, RUN, DEL, SCR, CLR, AUTO, HIMEM=, LOMEM= are direct only; FOR, NEXT, GOSUB, RETURN, INPUT,
    END program only; the others both. Functions and operators work anywhere an expression does."""
    return e["usage"]


# ---------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------
(SRC_MANUAL, SRC_OPMAN, SRC_DISASM, SRC_SANDER, SRC_HOWELL, SRC_HUSTON, SRC_FORUM, SRC_ANALYSIS,
 SRC_WILLEGAL, SRC_MM5740, SRC_CHARSET, SRC_2513, SRC_PAGETABLE, SRC_WOZ, SRC_ACI, SRC_REPLICA_WIKI, SRC_BRIEL, SRC_EDITOR, SRC_REPLICA_KBD, SRC_REVB_PHOTO, SRC_BUILD_GUIDE, SRC_REVB_GERBER, SRC_MM5740_DS, SRC_REPLICA_REVC, SRC_REPLICA_SE, SRC_APPLE2_REF, SRC_APPLE2_PHOTO, SRC_R1_FIRMWARE, SRC_SBPROJECTS, SRC_RIGHTO, SRC_PS2, SRC_POM1) = (ID + k for k in range(1, 33))
SOURCES = [
    (SRC_MANUAL, "Preliminary Apple BASIC Users Manual", "Apple Computer Company", "Apple Computer Company", 1976,
     "MANUAL", None,
     "October 1976, 14 numbered pages (scan supplied by the editor in the chat \"Apple I\": apple1_basic_manual.pdf, "
     "in data/sources/). It describes version D without Nelson's patch. The pages cited are the printed ones. "
     "Where it disagrees with the code the notes say so (undimensioned string, padding with blanks, error names)."),
    (SRC_OPMAN, "Apple-1 Operation Manual", "Apple Computer Company", "Apple Computer Company", 1976, "MANUAL", None,
     "Hardware manual with the system monitor listing (WozMon). Local copy: data/sources/apple1/apple.applei.1976.102646518.pdf "
     "(Computer History Museum 102646518; the OCR text is poor)."),
    (SRC_DISASM, "Disassemblies of Apple I BASIC (versions C, D, Huston, Pagetable/Nelson, Briel, Pom1) and a1basic.s",
     "Eric Smith (2003), Jeff Tranter (a1basic.s), W. Gayler and others", None, None, "OTHER", None,
     "Six listings 01_a1_basic_c_incomplete ... 06_a1_basic_pom1 and a1basic.s (ca65), supplied by the editor. "
     "03 Briel = 06 Pom1 = a1basic.s byte for byte (Nelson's patch with the display port at $D012). Year not stated: the listings are of different dates (year not stated for the source as a whole)."),
    (SRC_SANDER, "Apple I BASIC versions", "W. Sander", "apple1notes.com", None, "WEB",
     "https://apple1notes.com/?page_id=42",
     "Versions A to D, the Huston copy, Larry Nelson's patch; page read in full. A and B: testimony only, no known copy."),
    (SRC_HOWELL, "Apple I BASIC versions: Larry Nelson's and Achim Breidenbach's copy, it seems, have an early patch",
     "C. Howell and others", "Applefritter", 2017, "WEB",
     "https://www.applefritter.com/content/apple-i-basic-versions-larry-nelsons-and-achim-breidenbachs-copy-it-seems-have-early-patch-l",
     "Thread of 21-22 May 2017: the three zones changed by the patch ($EE53-$EE62, $EEA6-$EEC7, $EF86-$EFB2), the letters of "
     "Larry Nelson (1980, 1981), the Huston copy."),
    (SRC_HUSTON, "Apple I BASIC (Huston)", None, "apple1software.com", None, "WEB",
     "https://apple1software.com/programming/basic/huston/",
     "The copy obtained from the Huston brothers, Apple employees, with the working power operator."),
    (SRC_FORUM, "Apple BASIC", None, "6502.org forum", 2005, "WEB", "https://6502.org/forum/viewtopic.php?t=726",
     "Thread \"Apple BASIC\" (2005-06) on the disassembly of Apple I BASIC. Consulted; no fact cites it."),
    (SRC_ANALYSIS, "Apple I BASIC: versions, tokens and memory layout (analysis of 27/11/2026)", "chat \"Apple I\"", None, 2026,
     "OTHER", None,
     "Analysis of the chat \"Apple I\": byte comparison of the six images, token table $00-$77, "
     "layouts, run-time results obtained with a 6502 emulator written for the purpose (not independent: to be "
     "checked on POM1, MAME or a Replica 1). Tools: tools/6502/ (on disk)."),
    (SRC_WILLEGAL, "Datanetics Rev B Keyboard (page, schematic and blog)", "M. Willegal", "willegal.net", 2010, "WEB",
     "https://www.willegal.net/appleii/apple1-datanetics.htm",
     "Page of the reproduction of the Datanetics Rev B keyboard; its schematic (reverse engineered, second draft, 2010: "
     "https://www.willegal.net/appleii/images/datanetics-rev-B.jpg) gives the matrix wiring (X1-X9, Y1-Y10), the shift, control "
     "and repeat circuits and the connector; the blog (category 13) explains that a blank key at X4/Y3 gives the backspace $5F; the page \"The History of Early Apple Keyboards\" (https://www.willegal.net/appleii/early-a2-keyboards.htm) says that the Datanetics Rev B was probably the most common keyboard of the Apple-1, that four blank keys can be wired to any character through the matrix or to the edge connector, and that the clear-screen input of the board is activated by pulling it to +5 V (for instance with a blank key)."),
    (SRC_MM5740, "MM5740/AAE keyboard encoder: contents of the code ROM", "editor of the project (decoded from the National "
     "Semiconductor MOS/LSI data book)", "National Semiconductor", None, "OTHER", None,
     "Local copy data/sources/apple1/MM5740AAE.xlsx: for each of the 9 x 10 matrix positions the outputs B1-B8 without modifier, with "
     "Shift, with Control and with both, decoded by the editor because the data book scan is hard to read. Compared with the code assignment charts of the "
     "data sheet [23]: the 90 rows x (B1-B4 and the four planes B5-B8) agree (read by eye on the scan, by Claude, 2026-12-23)."),
    (SRC_MM5740_DS, "MM5740 keyboard encoder: data sheet with the code assignment charts of the MM5740AAE and MM5740AAF (pages 10-8 and 10-9)", None,
     "National Semiconductor (per the note of [10]; the pages read do not say it)", None, "OTHER", None,
     "Local copy data/sources/datasheets/MM5740.pdf (8 pages, scan without text layer; the charts are the last two pages, the second ends with the "
     "typical keyboard arrangement of the ASR 33). Columns: matrix address X, Y; common B1-B4 and B9 (selective repeat); the four planes B5-B8; the "
     "characters (hard to read, not transcribed). Read by eye on the images: the printed values are used as they are (the note says negative true logic; "
     "B8 is even parity on B1-B7). All 90 positions agree with [10], including X3/Y3: $50, $40, $10, $00. X6/Y6 has B8 = 0 with Control and with "
     "Shift + Control where even parity gives 1: the printed table is inconsistent there (and [10] repeats it); no effect on the Apple-1, which forces "
     "bit 7 to 1."),
    (SRC_CHARSET, "Apple-1 character set: screenshot of a program that prints the 256 codes", "editor of the project", None, None,
     "OTHER", None,
     "Local copy data/sources/apple1/apple1_charset.png (280 x 24 pixels = 3 lines of 40 characters, cells of 7 x 8 pixels, 1 pixel per "
     "dot). The first cell is the space ($20). Produced with the POM1 emulator (information of the editor), not with a real Apple-1: only the codes that print are used; the shapes of the glyphs in it are obsolete (decision of the editor) and are discarded. The editor states that the Replica 1 uses the same glyphs."),
    (SRC_2513, "Signetics 2513 character generator, version CM2140: glyph page of the datasheet", "Signetics", "Signetics", None,
     "OTHER", None,
     "Local copy data/sources/apple1/apple1_2513_cm2140.png (image supplied by the editor, 401 x 604 pixels): the 64 glyphs in grids of "
     "5 columns x 8 rows, in the order of the chip ($40-$5F, then $20-$3F). Per the editor the Apple-1 hardware adds a blank column "
     "on each side, which gives cells of 7 x 8 pixels; the top row of every glyph is blank. The editor says that the Apple-1 glyphs "
     "come from this version of the chip and that the other versions of the datasheet show different glyphs: the chip is also made as CM4800, with the glyphs of the Katakana syllabary (not entered: as far as the editor knows no Apple-1 was ever made with it; kept in mind for other machines that use the chip). The editor says that glyphs read from the datasheet are to be treated as tested. Checksums: the driver apple1 of MAME (src/mame/apple/apple1.cpp) asks for the character ROM s2513.d2, CRC32 a7e567fc, SHA1 b18aae0a2d4f92f5a7e22640719bbc4652f3f4ee; the two values were read from the records inside mame.exe (tools/emulators/external/MAME), not from a dump file (no apple1.zip in the project). The 64 glyphs of the table, in the order of the chip, 8 rows of 5 bits, give exactly that CRC32 and SHA1 (tools/6502/glyph_mame_check.py): by user decision of 2026-12-28 the bitmaps of the Apple-1 are MANUAL on this match, an exception to the rule that a dump with its md5 is needed."),
    (SRC_PAGETABLE, "Apple I BASIC: the cassette dump (Pagetable, post 28)", "M. Steil", "pagetable.com", 2008, "WEB",
     "https://www.pagetable.com/28",
     "Larry Nelson supplied an MP3 recording of an original Apple I BASIC cassette; A. Breidenbach decoded it in 2002 "
     "(his dump was later edited by others), and in 2008 M. Steil decoded the audio again byte by byte (Audacity, WAV, "
     "pulse-width decoder), obtaining what he calls the first confirmed perfect dump of the 4096 bytes. The page does "
     "not name the version (C or D) and does not mention a patch by Nelson: that identification is ours (byte "
     "comparison with D) and Howell's (letters). The dump is authoritative for the content of the tape. Image: "
     "02_a1_basic_c_pagetable.asm."),
    (SRC_WOZ, "Apple-1 monitor ROM (WozMon), commented disassembly", None, None, None, "OTHER", None,
     "Local copy data/sources/apple1/apple1-rom.txt: the 256 bytes at $FF00-$FFFF with names for variables and routines and comments "
     "on the commands (author not stated in the file). Assembled with the tools of tools/6502/ (it starts D8 58 A0 7F, as in "
     "the comments) and run in the emulator to check the commands."),
    (SRC_ACI, "The Apple-1 Cassette Interface PROM, disassembled", "Unknown", None, None, "OTHER", None,
     "Local copy data/sources/apple1/acidisassemble1.jpg ... acidisassemble4.jpg (images of a web page; author, year and address not stated in the images: year not stated): the 256 "
     "bytes at $C100-$C1FF with comments on the hardware, on the command parser and on the tape format. Read by eye, not run."),
    (SRC_REPLICA_WIKI, "Replica 1", "Wikipedia contributors", "Wikipedia", None, "WEB", "https://en.wikipedia.org/wiki/Replica_1",
     "Page of the Replica 1 (Briel Computers, 2003): the Woz monitor and Apple I BASIC are in ROM, there is no other means of "
     "program storage (no cassette interface; the first commercial revision used a separate serial I/O card to save programs to a PC)."),
    (SRC_BRIEL, "Briel Computers, Replica 1 pages (copy of the Internet Archive, 27 November 2012)", "Briel Computers",
     "Briel Computers", None, "WEB", "https://web.archive.org/web/20121127022249/http://www.brielcomputers.com/wordpress/?cat=17",
     "Source named by the editor for the statement that the firmware of the Replica 1 (the monitor) is the same as that of the "
     "Apple-1. Not read by Claude: the site was not reachable (blocked) from the session."),
    (SRC_EDITOR, "Statements of the editor of the project", "editor of the project", None, None, "OTHER", None,
     "Facts stated by the editor in the chat \"Apple I\" and not read in a document: CALL -256 from BASIC invokes the "
     "monitor (2026-12-14) and works on the Replica 1 too; the editor states that it was tested on POM1 for the Apple-1 and verified for the Replica 1."),
    (SRC_REVB_PHOTO, "Photograph of an original Datanetics Rev B keyboard", "J. Calande (credit given on the page of M. Willegal)", "willegal.net", None, "WEB",
     "https://www.willegal.net/appleii/apple1-datanetics.htm",
     "Local copy data/sources/apple1/dataneticsrevb_original.jpg, saved by the editor; the page of [9] credits a photograph of an original Rev B "
     "to John Calande (the page was read through a summary, which does not say that this file is the one shown there). It shows 56 keys, "
     "five of them blank (end of the first three rows and the two sides of the space bar). Consulted; no fact cites it: the scheme of the keys comes from the Gerber files [22]."),
    (SRC_BUILD_GUIDE, "Datanetics Keyboard Reproduction - Build Guide (Draft-4)", None, "applefritter.com", None, "WEB",
     "https://www.applefritter.com/files/Datanetics_Build.pdf",
     "Guide to build the reproduction of [9] and to make its cable to the Apple-1; read through a summary. Gives two assignments of reset and "
     "clear screen to the keys outside the matrix, the way to add a true underscore (blank key switch on X4 and Y3, Shift held) and a trace "
     "of the reproduction to cut. The author is not stated in the part read."),
    (SRC_REVB_GERBER, "Datanetics Rev B reproduction: design files (Gerber, drill, outline)", "M. Willegal (per the page of [9])", "willegal.net", None, "WEB",
     "https://www.willegal.net/appleii/apple1-datanetics.htm",
     "Local copy data/sources/apple1/dc-6e.zip, saved by the editor (the page was not checked for the file name): LAYER1.GBR front, LAYER2.GBR back, AUX1.GBR outline "
     "(11.75 x 5.5 in), DRILL.TXT, dc-revb-v6e.osm. Design of the reproduction, not a scan of an original board. Read in this project by rebuilding the nets "
     "from the copper: the MM5740 pin map, the 47 key switches of the matrix (all agree with [9]), the five keys outside it with their connector pins, and the contact "
     "between the X2 trace and the pin-14 trace of BL2 (checked on the files, not on a board). Third-party file: not to be published."),
    (SRC_REPLICA_REVC, "Replica I Setup and Users Manual, Revision C", "Briel Computers", "Briel Computers", 2005, "MANUAL",
     "https://www.applefritter.com/files/revcmanual.pdf",
     "Local copy data/sources/apple1/revcmanual.pdf (22 pages, January 2005), saved by the editor. Read: the Replica 1 takes a PS/2 keyboard or the ASCII keyboard of an Apple II / "
     "II plus, never both; chapter 6 gives NO table of the codes: only the standard keys of the PS/2 keyboard are programmed (no function or arrow keys), the numeric keypad "
     "works from Rev C, END clears the screen and HOME puts the cursor at the top, the Replica 1 has only the underscore for a backspace, and a reset button was added "
     "to the board because a PS/2 keyboard has no RESET. Third-party file: not to be published."),
    (SRC_REPLICA_SE, "Replica 1 SE Setup and Users Manual", "Briel Computers", "Briel Computers", 2006, "MANUAL",
     "https://mirror.informatik.hs-fulda.de/apple2/mirrors.apple2.org.za/Apple%20II%20Documentation%20Project/Computers/Apple-1/Replica%201/Manuals/Replica%201%20SE%20-%20Setup%20and%20Users%20Manual.pdf",
     "Local copy data/sources/apple1/Replica 1 SE - Setup and Users Manual.pdf (26 pages, July 2006), saved by the editor (the address is that of the copy found; not fetched by Claude). "
     "Read: PS/2 keyboard (controller on an ATmega8) or a 7-bit parallel ASCII keyboard; the jumper JP4 disables the PS/2 controller when the ASCII keyboard is used; "
     "appendix A is the pin out of the ASCII keyboard port, with no table of codes. Third-party file: not to be published."),
    (SRC_APPLE2_REF, "Apple II Reference Manual", "Apple Computer Inc. (written by Christopher Espinosa)", "Apple Computer Inc.", 1979, "MANUAL",
     "https://archive.org/details/Apple_II_Reference_Manual_1979_Apple",
     "Local copies data/sources/apple2/Apple_II_Reference_Manual_1979_Apple.pdf (image scan, 120 ppi) and Apple_II_Reference_Manual_1979_Apple_text.pdf (with a text layer, "
     "garbled), saved by the editor. Table 2, Keys and Their Associated ASCII Codes (page 7, page 18 of the PDF), was read by eye on the first scan: 47 keys with four planes "
     "(alone, CTRL, SHIFT, both), plus CTRL, two SHIFT, REPT and RESET without a code. In the table the glyphs of the two arrow rows look reversed with respect to the text, which "
     "calls the key of $88 the backspace key and that of $95 the retype key. Third-party file: not to be published."),
    (SRC_APPLE2_PHOTO, "Photograph of the keyboard of an Apple II", None, None, None, "OTHER", None,
     "Local copy data/sources/apple2/Apple-II-keyboard.webp (768 x 307), saved by the editor; author, year and address not stated. Read by eye: 52 keys in five rows "
     "(digits and RESET; ESC, Q-P, REPT, RETURN; CTRL, A-L, the semicolon key, the two arrow keys; two SHIFT, Z-M, three punctuation keys; the space bar), plus the POWER lamp at the "
     "bottom left, which is not a key. Used for the scheme of the Apple II keyboard (keyboard.layout_notes). The caps show: ! \" # $ % & ' ( ) on the digits, * and = above the colon and "
     "the minus, @ above P, + above the semicolon, BELL above G, ^ above N, < > ? above the three punctuation keys; no cap shows a bracket above M. Third-party file: not to be published."),
    (SRC_R1_FIRMWARE, "Replica 1 firmware sources: keyboard encoder Rev C, video Rev C, serial I/O", "Vincent Briel; Greg Glawitsch (video)", "Briel Computers", 2004, "LISTING", None,
     "Local copies in data/sources/apple1/replica1_firmware/ (r1_keyboard_encoder_rev_c.asm: ATmega8515, 2004; r1_video_rev_c.asm: ATmega8, 2004, written by Greg Glawitsch and modified by Vince Briel; "
     "r1_serial_io.asm: 2005; the licence text LICENSE_GPL2.txt), supplied by the editor, who found the firmware; the original names have spaces (R1 keyboard encoder revision C.asm, R1 Video Rev C.asm, "
     "REPLICA I SERIAL I_O.asm) and the folder was called replica 1 firmware. The headers say GNU General Public License version 2 and add: Commercial use of this software code without permission is prohibited. "
     "Read: the keyboard encoder translates the scan codes of a PS/2 keyboard (table chardata, 256 bytes) into 7-bit ASCII with a strobe on port C; the video firmware holds eight tables of 256 bytes, one per "
     "row of a character, with the bitmaps of the glyphs, and handles the codes $01 (clear screen), $02 (home), $0D (new line). Third-party file: not to be published until github-sql decides on the licence."),
    (SRC_SBPROJECTS, "The Apple 1 Video Terminal (sbprojects.net)", None, "sbprojects.net", None, "WEB",
     "https://sbprojects.net/projects/apple1/terminal.php",
     "Description of the video terminal of the Apple-1 from its schematic, read through a summary of the page (the page itself was not read in full). "
     "It says: the display memory is six 2504 shift registers with 6-bit characters (1024 positions, 960 visible) and a seventh for the cursor; "
     "a write is enabled only when bit 5 or bit 6 of the code is 1, so the codes below $20 are never written; the carriage return is fully decoded; "
     "bit 5 is ignored and bit 6 inverted so that $60-$7F show the glyphs of $40-$5F; the cursor alternates a space and an @; "
     "the clear-screen switch erases the screen. It does not say how bit 7 is handled and does not discuss $7F. "
     "It rests on the schematic sheets 1/3 and 2/3, which are not in our copy of the operation manual."),
    (SRC_PS2, "PS/2 Keyboard (OSDev Wiki), table Scan Code Set 2", None, "wiki.osdev.org", None, "WEB",
     "https://wiki.osdev.org/PS/2_Keyboard",
     "Read through a summary of the page, not in full: the table Scan Code Set 2 (make codes; the break code has the prefix F0, the extended keys the prefix E0). Used only to name the key of each scan code "
     "that the keyboard encoder of the Replica 1 translates [28]; the firmware does not name the keys."),
    (SRC_POM1, "POM1 1.9.8, Apple-1 emulator (documentation of the Windows package)", "A. Verhille", "github.com/habib256/POM1", 2026, "MANUAL",
     "https://github.com/habib256/POM1",
     "README.txt, roms/README.md, sketchs/doc/APPLE1DEV.md and the texts of POM1.exe (tools/emulators/external/POM1/, local), read in December 2026; the emulator is not run for these statements. "
     "It states: the 13 presets (two of them Replica 1 with 8 KB of RAM), the Apple-1 glyph set charmap.rom (2513) or the host font, optional noise in RAM at power-on (default zeroed), "
     "optional out-of-range RAM (reads $FF), optional DRAM refresh stall, an emulated cassette interface; it does not say that it reproduces the 6x8 video or the PS/2 keyboard of the Replica 1."),
    (SRC_RIGHTO, "Inside the Apple-1's shift-register memory (Ken Shirriff)", "K. Shirriff", "righto.com", 2022, "WEB",
     "https://www.righto.com/2022/04/inside-apple-1s-shift-register-memory.html",
     "Read through a search extract, not in full. The Apple-1 stores characters, not pixels, in 1024-bit shift registers (six for the 6-bit characters, "
     "a seventh for the cursor), a character ROM turns each character into a 5 x 7 matrix, and the schematic is in the operation manual. "
     "Used only for the kind of display memory."),
    (SRC_REPLICA_KBD, "replica-datanetics: a modern replica of the Datanetics ASCII keyboard", "schlae (GitHub user)", "GitHub", None, "WEB",
     "https://github.com/schlae/replica-datanetics",
     "README of the replica, based on the replica of M. Willegal, read through a summary (the tree of the repository could not be fetched). "
     "The firmware file main.c, saved by the editor, was read: 359 of the 360 codes of its key_rom array equal the table of MM5740AAE.xlsx "
     "(the one difference is Ctrl-P at X3/Y3, an apparent slip of the replica). The photograph replica-datanetics.jpg, saved by the editor, "
     "gives the scheme of the keys. CC BY-SA 4.0. Uses an ATMega644P in place of the MM5740: it is not the original circuit."),
]

# ---------------------------------------------------------------------
# Machines, layers, dialects
# ---------------------------------------------------------------------
APPLE1, REPLICA1 = ID + 1, ID + 2
MACHINES = [
    dict(id=APPLE1, code="APPLE1", name="Apple-1", test_means="EMULATOR", manufacturer="Apple Computer Company", year=1976,
         char_encoding="ASCII_BIT7",
         # Basic facts for the machine page: the video terminal is on the board (composite video, 40 x 24, hardware manual [2]);
         # no chrominance in that signal, so black and white (deduced from the signal; the manual does not say it);
         # nothing in the manual makes sound.
         video_kind="TERMINAL_BW", video_graphics="TEXT_ONLY", video_provided="NATIVE", sound_kind="NONE",
         cpu="MOS Technology 6502 (1.023 MHz)",
         notes="Sold as a board (keyboard and video terminal to add): 4K of RAM supplied, 8K on the board, 40 x 24 "
               "characters on the video output [2]. BASIC is not in ROM: it is loaded from a cassette tape with the "
               "cassette interface (ACI) into $E000-$EFFF (4 KB) and started with E000R from the monitor (WozMon, "
               "$FF00) [1]."),
    dict(id=REPLICA1, code="REPLICA1", name="Replica 1", test_means="EMULATOR", manufacturer="Briel Computers", year=2003,
         char_encoding="ASCII_BIT7",
         cpu="MOS Technology 6502",
         keyboard_description="Apple II / II plus ASCII keyboard. [26] p. 7; Tab. 2. Or a PS/2 keyboard, whose scan codes the firmware of the keyboard controller "
                              "(an ATmega8515) translates to 7-bit ASCII with a strobe, one table for the plain keys and one for Shift. [28]",
         notes="A clone of the Apple-1. The BASIC image of Nelson's patch with the display port at $D012 instead of "
               "$D0F2 (2 bytes) is the one of the files named Briel and Pom1 (the POM1 emulator) [3]. The ROM holds the "
               "Woz monitor, the same firmware as the Apple-1's (statement of the editor [17]), and Apple I BASIC; it does not hold the cassette interface firmware (ACI) and the machine has no cassette "
               "interface: programs are not stored on tape [16]."),
]
# Peripherals of the machine page (machine_peripheral): machine, kind, provided, notes. The cassette interface is a card that
# stays as a firmware of the machine (the ACI PROM): no hardware module.
MACHINE_PERIPHERALS = [
    (APPLE1, "CASSETTE", "EXPANSION", "Apple Cassette Interface (ACI): BASIC is loaded from tape with it [1]."),
]
L_C, L_D, L_H, L_N = ID + 1, ID + 2, ID + 3, ID + 4
# Parties of the layers (table layer_party, party codes of the table party kept by Tassonomia; replaces the free-text layer.author).
# The Huston layer has no author in the sources read. The party rows are written by data/lineage.sql, loaded last: the INSERT ... SELECT
# are at the end of the generated file after the marker -- AFTER_LINEAGE (build_database.py runs what follows it after lineage.sql).
LAYER_PARTIES = {L_C: [("P_STEVE_WOZNIAK", "DEVELOPER")], L_D: [("P_STEVE_WOZNIAK", "DEVELOPER")], L_N: [("P_LARRY_NELSON", "DEVELOPER")]}
LAYERS = [
    dict(id=L_C, code="APPLE1_C_core", name="Apple I BASIC C", kind="CORE", year=1976,
         control_name_fallback="ASCII_ABBREVIATION",   # user decision 2026-12-24: codes 0-31 have no name in the sources, the site shows the ASCII abbreviation; D, Huston and Nelson inherit it
         notes="Revision C, the earliest known copy: INP, OUT and SIGN in place of PEEK, POKE and SGN; numeric INPUT fails."),
    dict(id=L_D, code="APPLE1_D_layer", name="Apple I BASIC D", kind="LAYER", year=1976,
         notes="Revision D, the version of the October 1976 manual: PEEK, POKE, SGN and numeric INPUT with RETYPE LINE."),
    dict(id=L_H, code="APPLE1_HUSTON_layer", name="Apple I BASIC D (Huston Version)", kind="LAYER", year=1977,
         notes="Version D plus 69 bytes (late 1977): the operator ^ works."),
    dict(id=L_N, code="APPLE1_NELSON_layer", name="Apple I BASIC D (Nelson's Patch)", kind="LAYER",
         year=1980,
         notes="Version D plus 68 bytes (about 1980): HIMEM= and LOMEM= keep the program."),
]
DIALECTS = [
    # dialect, layers of its stack, machines (machine_id, is_default, medium)
    (dict(id=ID + 1, code="APPLE1_BASIC_C", description='The BASIC of the Apple-1 in its earliest known copy, 1976: numeric INPUT and the operator ^ do not work.', name="Apple I BASIC", version="C", author="Steve Wozniak", year=1976,
          notes="Revision C of the Apple I BASIC; revisions A and B are known only from the notes of W. Sander [4] and no copy survives; revision D follows. Earliest known copy; numeric INPUT and the operator ^ do not work."),
     [L_C], [(APPLE1, 1, "TAPE")]),
    (dict(id=ID + 2, code="APPLE1_BASIC_D", description='The BASIC of the Apple-1 described by the Preliminary Apple BASIC Users Manual of October 1976: PEEK, POKE, SGN and numeric INPUT with RETYPE LINE.', name="Apple I BASIC", version="D", author="Steve Wozniak", year=1976,
          notes="Revision D of the Apple I BASIC; it follows revision C. The version of the October 1976 manual."),
     [L_C, L_D], [(APPLE1, 1, "TAPE")]),
    (dict(id=ID + 3, code="APPLE1_BASIC_HUSTON", description='The BASIC of the Apple-1 as circulated about 1977-1978: version D with a working ^ operator.', name="Apple I BASIC", version="D (Huston Version)", author=None, year=1977,
          notes="Version D with a working ^ operator."),
     [L_C, L_D, L_H], [(APPLE1, 1, "TAPE")]),
    (dict(id=ID + 4, code="APPLE1_BASIC_NELSON", description='A private patch of version D, about 1980, in which HIMEM= and LOMEM= keep the program; the image used by the Replica 1.', name="Apple I BASIC", version="D (Nelson's Patch)",
          author="Larry Nelson", year=1980,
          notes="Version D patched so that HIMEM= and LOMEM= keep the program; the image used by Pagetable, the "
                "Replica 1 and POM1 (with the display port at $D012)."),
     [L_C, L_D, L_N], [(APPLE1, 1, "TAPE"), (REPLICA1, 0, "ROM")]),
]

# ---------------------------------------------------------------------
# Small language for the syntax trees (same as zx80.py, fx700p.py, dartmouth.py) + K(ctx=...)
# ---------------------------------------------------------------------
def _n(kind, children=(), **o):
    return dict(kind=kind, children=list(children), **o)


def S(*c, **o): return _n("SEQUENCE", c, **o)
def C(*c, **o): return _n("CHOICE", c, **o)
def O(x, **o): return _n("OPTIONAL", [x], **o)
def R(x, sep=None, min=1, max=None, **o): return _n("REPEAT", [x], separator=sep, min_occ=min, max_occ=max, **o)
def L(t, **o): return _n("LITERAL", text=t, **o)
def P(name, kind="NUM_EXPR", **o): return _n("PARAMETER", name=name, pkind=kind, **o)


def K(t, ctx=None, **o):
    """Keyword node. ctx = the context of the token this node uses (token.context); without ctx the node does not say
    which token: the keyword's only token if it has one, otherwise none (a keyword with several tokens)."""
    return _n("KEYWORD", text=t, ctx=ctx, **o)


def fn(name, arg="expr", kind="NUM_EXPR"):
    """Function written NAME(arg): the "(" has the token $3F (after a function name)."""
    return S(K(name), K("(", ctx="after a function name", att=True), P(arg, kind, att=True), K(")", att=True))


def E(name, cat, descr, forms, notes=None, page=None, diff=None, usage="BOTH", implemented=1, where=None, source=None, no_errors=0):
    """implemented = 0: the keyword has a token but the entry does nothing useful (no effect, error, crash...)."""
    return dict(name=name, cat=cat, descr=descr, forms=forms, notes=notes, page=page, diff=diff, usage=usage,
                remove=False, implemented=implemented, where=where, source=source, no_errors=no_errors)


def REMOVE(name, cat, diff, where=None, source=None):
    return dict(name=name, cat=cat, descr=None, forms=[], notes=None, page=None, diff=diff, usage=None, remove=True, where=where, source=source)


def F(tree, par=None, actions=(), orig=None, title=None, ret=None, descr=None, prec=None, op=None, assoc=None,
      ev=None, page=None):
    return dict(tree=tree, par=par or {}, actions=list(actions), orig=orig, title=title, ret=ret, descr=descr,
                prec=prec, op=op, assoc=assoc, ev=ev, page=page)


def EE(code, cause=None, verified=False, form=None, par=None, remove=False):
    return dict(code=code, cause=cause, verified=verified, form=form, par=par, remove=remove)


def X(title, code, expected=None, description=None, form=None, manual=False, page=None, verified=False):
    """Usage example. manual=True: taken from the manual (always to verify)."""
    return dict(title=title, code=code, expected=expected, description=description, form=form, manual=manual,
                page=page, verified=verified, src=None)


def redo(entry, diff, **changes):
    e = copy.deepcopy(entry)
    e.update(changes)
    e["diff"] = diff
    return e


def find(entries, name, cat):
    for e in entries:
        if e["name"] == name and e["cat"] == cat:
            return e


# ---------------------------------------------------------------------
# Keywords and tokens ($00-$77 of the syntax table; analysis [8], section 9)
#   (text, hex, context, notes)  -  context None = the only token of the keyword
# ---------------------------------------------------------------------
TOKENS_C = [
    (":", "03", None, "Statement separator."),
    ("LIST", "06", "no argument", None), ("LIST", "04", "with line numbers", None),
    (",", "05", "in LIST", None),
    ("RUN", "08", "no argument", None), ("RUN", "07", "with a line number", None),
    ("DEL", "09", None, None), (",", "0A", "in DEL", None),
    ("SCR", "0B", None, None), ("CLR", "0C", None, None),
    ("AUTO", "0D", None, None), (",", "0E", "in AUTO", None),
    ("OFF", "0F", None, "Not in the manual [1]: turns AUTO off, but is refused while AUTO is on."),
    ("HIMEM=", "10", None, None), ("LOMEM=", "11", None, None),
    ("+", "12", "binary", None), ("-", "13", "binary", None), ("*", "14", None, None), ("/", "15", None, None),
    ("=", "16", "numeric comparison", None),
    ("#", "17", "numeric not-equal", "Same handler and precedence as <> ($1B): the two keywords are aliases."),
    (">=", "18", None, None), (">", "19", None, None), ("<=", "1A", None, None),
    ("<>", "1B", "numeric not-equal", "Same handler and precedence as # ($17)."),
    ("<", "1C", None, None), ("AND", "1D", None, None), ("OR", "1E", None, None), ("MOD", "1F", None, None),
    ("^", "20", None, "The handler is $0000 in C, D and Nelson (the program crashes); it works in the Huston copy."),
    ("(", "22", "after a string name in DIM", None),
    (",", "23", "between the substring limits", None),
    ("THEN", "24", "line number", None), ("THEN", "25", "statement", None),
    (",", "26", "in INPUT before a string", None), (",", "27", "in INPUT before a number", None),
    ("\"", "28", "opening quote", None), ("\"", "29", "closing quote", None),
    ("(", "2A", "substring source", None), ("(", "2D", "numeric array subscript", None),
    ("INP", "2E", None, "Version C only (PEEK in D): same token, same code."),
    ("RND", "2F", None, None),
    ("SIGN", "30", None, "Version C only (SGN in D): same token, same code."),
    ("ABS", "31", None, None),
    ("USR", "32", None, "Not in the manual [1]: parsed, then the program crashes (handler $0000)."),
    ("INPX", "33", None, "Not in the manual [1]: every use is rejected (RNDX in D: same token, same code)."),
    ("(", "34", "after a numeric array name in DIM", None),
    ("+", "35", "unary", None), ("-", "36", "unary", None), ("NOT", "37", None, None),
    ("(", "38", "in a numeric expression", None),
    ("=", "39", "string comparison", None), ("#", "3A", "string not-equal", "There is no <> for strings."),
    ("LEN(", "3B", None, "The keyword includes the parenthesis."),
    ("COLOR", "3C", None, "Undocumented function, no argument: a garbage value, 0 or a crash, depending on the version."),
    ("HIMEM", "3D", None, "Undocumented function: works only in C."),
    ("LOMEM", "3E", None, "Undocumented function: works only in C."),
    ("(", "3F", "after a function name", "After PEEK/INP, RND, SGN/SIGN, ABS and USR."),
    ("$", "40", None, "The $ of a string variable name."),
    ("(", "42", "substring destination", None),
    (",", "43", "in DIM before a string", None), (",", "44", "in DIM before a numeric array", None),
    (";", "45", "in PRINT before a string", None), (";", "46", "in PRINT before a number", None),
    (";", "47", "at the end of PRINT", None),
    (",", "48", "in PRINT before a string", None), (",", "49", "in PRINT before a number", None),
    ("CALL", "4D", None, None),
    ("DIM", "4E", "first a string", None), ("DIM", "4F", "first a numeric array", None),
    ("TAB", "50", None, None), ("END", "51", None, None),
    ("INPUT", "52", "first a string variable",
     "The token $74 has no keyword: it is an internal marker that INPUT writes in the input buffer (emulator [8])."),
    ("INPUT", "53", "with a prompt", None),
    ("INPUT", "54", "first a numeric variable", None),
    ("FOR", "55", None, None), ("=", "56", "in FOR", None), ("TO", "57", None, None), ("STEP", "58", None, None),
    ("NEXT", "59", None, None), (",", "5A", "in NEXT", None),
    ("RETURN", "5B", None, None), ("GOSUB", "5C", None, None), ("REM", "5D", None, None), ("LET", "5E", None, None),
    ("GOTO", "5F", None, None), ("IF", "60", None, None),
    ("PRINT", "61", "first item a string", None), ("PRINT", "62", "first item a number", None),
    ("PRINT", "63", "no items", None),
    ("OUT", "64", None, "Version C only (POKE in D)."), ("TO", "65", "in OUT", "Version C only: the , of POKE in D."),
    ("COLOR=", "66", None, "Undocumented, no effect."), ("PLOT", "67", None, "Undocumented, no effect."),
    (",", "68", "in PLOT", None),
    ("HLIN", "69", None, "Not in the manual [1]: the arguments are checked, nothing is drawn (erratic in D, a crash in Huston)."), (",", "6A", "in HLIN", None),
    ("AT", "6B", "in HLIN", None),
    ("VLIN", "6C", None, "Not in the manual [1]: accepted in C, rejected by the syntax table in D."), (",", "6D", "in VLIN", None),
    ("AT", "6E", "in VLIN", None),
    ("VTAB", "6F", None, "Not in the manual [1]: accepted in C, rejected by the syntax table in D."),
    ("=", "70", "string assignment", None), ("=", "71", "numeric assignment", None),
    (")", "72", None, None),
]
# Layer D: INP, SIGN and OUT go away (same tokens, new words); "," and TO are redefined, AT loses the VLIN token.
TOKENS_D_NEW = [
    ("PEEK", "2E", None, "Version C: INP. Same token, same code."),
    ("SGN", "30", None, "Version C: SIGN. Same token, same code."),
    ("RNDX", "33", None, "Version C: INPX. Same token, same code."),
    ("POKE", "64", None, "Version C: OUT."),
]
D_REMOVED_KEYWORDS = ["INP", "SIGN", "OUT", "VLIN", "VTAB", "INPX"]


def tokens_of(text, tokens):
    return [(h, c, n) for t, h, c, n in tokens if t == text]


def d_replaced_tokens():
    """Complete token lists of the keywords "," , TO and AT in D (a REPLACE copies the whole keyword)."""
    comma = [(h, c, n) for t, h, c, n in TOKENS_C if t == ","
             if c != "in VLIN"] + [("65", "in POKE", "Version C: the TO of OUT.")]
    to = [(h, c, n) for t, h, c, n in TOKENS_C if t == "TO" and c != "in OUT"]
    at = [(h, c, n) for t, h, c, n in TOKENS_C if t == "AT" and c != "in VLIN"]
    return {",": comma, "TO": to, "AT": at}


# ---------------------------------------------------------------------
# Data types, variable types, parameter types, memory
# ---------------------------------------------------------------------
INT16 = "INT16"
# Formal model of types (rule of 2026-12-14): INT16 is the INTEGER standard type, binary, signed as the manual gives -32767 to 32767
# [1] p. 4; the string has its maximum length declared with DIM [1] p. 6: STRING_FIXED. is_signed is only recorded as stated.
DATA_TYPE_FORMAL = {INT16: dict(standard_type_id=3, is_bcd=0, is_signed=1, signed_evidence="MANUAL"),
                    "STRING": dict(standard_type_id=8, variable_use="SCALAR_ONLY")}
DATA_TYPES_C = [
    # code, name, suffix, class, min, max, max_length, precision, bytes, notes
    (INT16, "Integer", None, "INTEGER", -32767, 32767, None, "16 bits, signed", 2,
     "The only number type. Range -32767 to 32767 [1] p. 4; a result outside gives >32767 ERR. "
     "Division truncates. Stored in two bytes, little endian."),
    ("STRING", "String", "$", "STRING", None, None, 255, None, None,
     "A sequence of characters except the quotation mark, with a maximum length set by DIM (1 to 255) and a length that "
     "varies up to it (LEN). A string needs n + 1 bytes in memory. Without DIM the maximum length is 0 according to "
     "the manual [1] p. 6, 1 character in the code (emulator [8])."),
]
VARIABLE_KINDS_C = [
    # code, name, data type, dimensions, name rule, pattern, max name length, significant, examples, notes
    ("NUMERIC", "Numeric variable", INT16, 0, "One letter, or a letter followed by a digit", "^[A-Z][0-9]?$", 2, 2,
     "A, N, A1, T6", "[1] p. 4. A and A(1) are the same variable."),
    ("NUMERIC_ARRAY", "Numeric array", INT16, 1, "One letter, or a letter followed by a digit", "^[A-Z][0-9]?$", 2, 2,
     "N, B1", "[1] pp. 4-5."),
    ("STRING", "String variable", "STRING", 0, "One letter followed by $", "^[A-Z]\\$$", 1, 1, "A$, N$",
     "[1] p. 4 [1] p. 6."),
]
# memory layout of the variables: (name, offset, size, order, description)
VARIABLE_LAYOUTS = {
    "NUMERIC": [
        ("name 1", 0, 1, None, "The letter's high ASCII code shifted left by one bit (A $C1 -> $82 ... Z $DA -> $B4)."),
        ("name 2", 1, 1, None, "$00 for a one-letter name, else the digit in high ASCII ($B0-$B9)."),
        ("next", 2, 2, "LITTLE", "Address of the next record (the variables form a chained list)."),
        ("value", 4, 2, "LITTLE", "Signed 16-bit integer."),
    ],
    "NUMERIC_ARRAY": [
        ("name 1", 0, 1, None, "As for the numeric variable."),
        ("name 2", 1, 1, None, "As for the numeric variable."),
        ("next", 2, 2, "LITTLE", "Address of the next record."),
        ("elements", 4, None, "LITTLE", "n elements of 2 bytes, element 1 first: element 1 is the variable of the same name."),
    ],
    "STRING": [
        ("name 1", 0, 1, None, "As for the numeric variable."),
        ("name 2", 1, 1, None, "$40, the token of $."),
        ("next", 2, 2, "LITTLE", "Address of the next record."),
        ("characters", 4, None, None, "The characters in high ASCII, up to the maximum length given by DIM."),
        ("terminator", None, 1, None, "A byte with bit 7 clear after the last character (its value is arbitrary): n + 1 bytes in all."),
    ],
}
VARIABLE_LAYOUT_EVIDENCE = "INFERRED"
MEMORY_AREAS = [
    # area, prologue, epilogue, notes
    ("PROGRAM", "", "",
     "The program is at the top of the user memory: from the pointer PP ($CA/$CB) up to HIMEM ($4C/$4D), lines in ascending "
     "order, nothing before or after (the pointers are the limits). It grows downwards. HIMEM is 4096 and LOMEM 2048 "
     "after E000R. This is why a program is saved with the monitor as `4A.00FFW 800.FFFW` [1] p. 2."),
    ("VARIABLES", "", "",
     "From LOMEM ($4A/$4B) up to the end-of-variables pointer PV ($CC/$CD), in the order the variables are created "
     "while the program runs. Nothing before or after."),
]
MEMORY_AREAS_EVIDENCE = "INFERRED"
PROGRAM_LAYOUT = [
    ("length", 0, 1, None, "The length of the whole line in bytes, this byte included."),
    ("line number", 1, 2, "LITTLE", "Binary."),
    ("tokens and text", 3, None, None,
     "Tokens $00-$7F; variable names in high ASCII; the $ of a string name is the token $40; strings between the tokens "
     "$28 and $29 and the text of a REM after $5D in high ASCII; a numeric constant is its first digit in high ASCII "
     "(the marker) followed by the value in 2 bytes, little endian (12345 -> B1 39 30); the sign is the unary-minus token."),
    ("end of line", None, 1, None, "$01 after every line."),
]
PROGRAM_LAYOUT_EVIDENCE = "INFERRED"
# Example: 10 PRINT "HI";A,B$ = 0E 0A 00 61 28 C8 C9 29 46 C1 48 C2 40 01

PARAMETER_KINDS_C = [
    # code, name, nature, type class, variable type, notes
    ("NUM_EXPR", "Numeric expression", "EXPRESSION", "NUMERIC", None, "Subexpressions in parentheses nest at most to a limit (TOO MANY PARENS)."),
    ("NUM_LITERAL", "Number (value)", "LITERAL", "NUMERIC", None, None),
    ("LINE_NUMBER", "Line number", "LITERAL", "NUMERIC", None, "Typed in digits; the largest number the tests accepted is 32767 (an error follows above it). Stored in two bytes, little endian (emulator [8])."),
    ("STR_EXPR", "String expression", "EXPRESSION", "STRING", None,
     "A string variable, a substring or a literal: there is no concatenation operator."),
    ("STR_LITERAL", "String literal", "LITERAL", "STRING", None, "Between quotation marks; the string cannot contain one."),
    ("NUM_VAR", "Numeric variable name", "VARIABLE", None, "NUMERIC", None),
    ("STR_VAR", "String variable name", "VARIABLE", None, "STRING", None),
    ("NUM_ARRAY_NAME", "Numeric array name", "ARRAY_NAME", None, "NUMERIC_ARRAY", None),
    ("NUM_ARRAY_ELEMENT", "Numeric array element", "ARRAY_ELEMENT", None, "NUMERIC_ARRAY", None),
    ("CONDITION", "Condition", "CONDITION", "NUMERIC", None, "[1] p. 12."),
    ("STATEMENT", "Statement", "STATEMENT", None, None, None),
    ("FREE_TEXT", "Free text", "FREE_TEXT", None, None, "The text of a REM, kept literally, spaces included."),
]

# Closed lists of the values of the features (user decisions 2026-12-27): the CODE goes in feature.value.
FEATURE_CODES = {
    ("MULTIPLE_STATEMENTS", "Yes"): "YES", ("STATEMENT_SEPARATOR", ":"): "COLON", ("LET", "Optional"): "OPTIONAL",
    ("MODAL_KEYBOARD", "No"): "TYPED_IN_FULL", ("VARIABLE_TAB_STOPS", "No"): "NO", ("STRING_STORAGE", "Declared"): "DECLARED",
    ("NEXT_VARIABLE", "Required"): "REQUIRED", ("FOR_LIMIT_EVALUATED", "Once, at FOR"): "ONCE_AT_FOR",
    ("FOR_VALUE_AFTER_LOOP", "The first value past the limit (limit + step: 4 after FOR I=1 TO 3)"): "FIRST_PAST_LIMIT",
    ("FOR_STEP", "Yes"): "YES", ("FOR_NESTING_CHECK", "Yes"): "YES", ("FOR_REENTRY", "Opens a nested loop"): "NESTED",
    ("GOSUB_NESTING", "Yes"): "YES", ("GOSUB_RECURSION", "Yes"): "YES", ("RELATIONAL_COMPOUND", "One token each"): "ONE_TOKEN",
    ("RELATIONAL_REVERSED", "No"): "NO", ("DEFAULT_NUMERIC_TYPE", "16-bit integer"): "INTEGER_16", ("TYPE_DECLARATION", "None"): "NONE",
    ("MIXED_NUMERIC_MODES", "Not applicable"): "NOT_APPLICABLE", ("DIM_REQUIREMENT", "Only above a size"): "ABOVE_SIZE",
    ("SHARED_NAME_SPACE", "Yes"): "YES",
}

FEATURES_C = [
    # code, value, verified, notes
    ("MULTIPLE_STATEMENTS", "Yes", False, "[1] p. 13."),
    ("STATEMENT_SEPARATOR", ":", False, "[1] p. 13."),
    ("LET", "Optional", False, "[1] p. 10."),
    ("TRUE_VALUE", "1", False, "AND, OR and NOT give 0 or 1 (emulator [8]). [1] p. 5."),
    ("FALSE_VALUE", "0", False, "[1] p. 5."),
    ("TRUTH_TEST", "NONZERO", False, "The statement after THEN is executed if the value is one; zero stops it. [1] p. 12."),
    # INTEGER_CONVERSION is what happens to a floating-point value given where a command asks for an integer: the only numeric type of
    # this BASIC is the 16-bit integer, so no source states it (the division of integers is not that case).
    ("INTEGER_CONVERSION", "NOT_STATED", False,
     "The only numeric type is the 16-bit integer [1] p. 4: no source states what happens to a value that is not an integer. "
     "The result of an integer division is not that case; its direction for negative results was not tested. To verify."),
    ("LINE_NUMBERS", "0-32767", False,
     "On the emulator: 0, 1 and 32767 are accepted as line numbers and 32768 gives >32767 ERR, in C, D, Huston and Nelson. "
     "No source states the range; not tested on a real machine."),
    ("MODAL_KEYBOARD", "No", False, "A plain ASCII keyboard: keywords are typed letter by letter."),
    ("TAB_ZONE_WIDTH", "8 columns", False, "Five zones; the comma moves to the next one. [1] p. 11."),
    ("VARIABLE_TAB_STOPS", "No", False, "TAB n prints n spaces (modulo 256); it does not set tab stops."),
    ("ARRAY_BASE", "1", False,
     "Element 0 or a negative subscript is a RANGE ERR. [1] pp. 5-6."),
    ("STRING_STORAGE", "Declared", False,
     "The length varies up to the maximum (LEN). [1] p. 6. Without DIM the maximum is 0 in the manual and 1 in the code "
     "(emulator [8]); a longer string gives STR OVFL ERR. The code does not pad a shorter source with blanks, as documented [1]."),
]

# ---------------------------------------------------------------------
# Errors (messages decoded from the ROM images: "*** " + text + " ERR"; [1] p. 14 lists them with other names)
# ---------------------------------------------------------------------
ERRORS_C = [
    # code, message, description, operation
    ("SYNTAX", "SYNTAX", "A syntactic or typing error [1] p. 14.", None),
    ("GT_32767", ">32767", "A value entered or calculated was less than -32767 or greater than 32767 [1] p. 14.", None),
    ("GT_255", ">256",
     "A value restricted to the range 0 to 255 was outside it [1] p. 14. In this version the message says >256 "
     "(corrected to >255 in D).", None),
    ("BAD_BRANCH", "BAD BRANCH", "An attempt to branch to a non-existent line number [1] p. 14.", None),
    ("BAD_RETURN", "BAD RETURN", "An attempt to execute more RETURNs than previously executed GOSUBs [1] p. 14.", None),
    ("BAD_NEXT", "BAD NEXT", "A NEXT with no corresponding FOR [1] p. 14.", None),
    ("GT_8_GOSUBS", ">8 GOSUBS", "More than 8 nested GOSUBs [1] p. 14.", None),
    ("GT_8_FORS", ">8 FORS", "More than 8 nested FOR loops [1] p. 14.", None),
    ("NO_END", "NO END",
     "The last statement executed was not an END [1] p. 14. Documented as END ERR; in this version the message is "
     "NO END ERR (LDY #$31 at $E89E, emulator [8]); corrected to END ERR in D.", None),
    ("MEM_FULL", "MEM FULL", "The memory needed for the program has exceeded the memory allotted [1] p. 14.", None),
    ("TOO_LONG", "TOO LONG",
     "The manual [1] p. 14 says: too many nested parentheses. The code has this message next to TOO MANY PARENS: which "
     "condition gives which was not tested.", None),
    ("TOO_MANY_PARENS", "TOO MANY PARENS",
     "In the code of every version, not in the manual. Assumed to be the nested-parentheses error (not tested).", None),
    ("DIM", "DIM", "An attempt to dimension a string or array that has been previously dimensioned [1] p. 14.", None),
    ("RANGE", "RANGE",
     "An array or string subscript larger than the dimensioned value or smaller than 1 [1] p. 14.", None),
    ("STR_OVFL", "STR OVFL",
     "The number of characters assigned to a string exceeded the dimensioned value [1] p. 14.", None),
    ("STRING", "STRING", "An illegal string operation [1] p. 14 (e.g. A$(start) = ... with start beyond the length plus one: "
                                  "emulator [8]).", None),
    ("STOPPED", "STOPPED AT n",
     "Not an error: printed when a running program is interrupted by pressing a key; n is the line [1] p. 2. The program is "
     "interrupted only at the end of a line. GOTO n resumes it without clearing the variables.", None),
]
ERRORS_D = [
    ("GT_255", ">255", "A value restricted to the range 0 to 255 was outside it [1] p. 14.", "REPLACE"),
    ("NO_END", "END",
     "The last statement executed was not an END [1] p. 14. The message table still holds NO END, but the code enters it "
     "three characters later (LDY #$34 at $E89E): END ERR, as in the manual (emulator [8]).", "REPLACE"),
    ("RETYPE_LINE", "RETYPE LINE",
     "Illegal data typed in answer to an INPUT: the message asks for the item to be typed again [1] p. 14. Not in C, whose numeric "
     "INPUT does not work.", None),
]
ERROR_RULES_C = [
    ("PARAMETER_KIND", "NUM_EXPR", "GT_32767", "A numeric expression whose value or intermediate result is outside -32767..32767.", False),
    ("OPERATOR_CLASS", "ARITHMETIC", "GT_32767", "The result of the operation is outside -32767..32767.", False),
]

ERROR_RULES_C += [
    ("PARAMETER_KIND", "NUM_LITERAL", "GT_32767",
     "A number typed above 32767 (tested in LIST, DEL, AUTO and RUN). A negative number is not accepted at all: SYNTAX ERR.", False),
    ("PARAMETER_KIND", "LINE_NUMBER", "GT_32767",
     "A line number typed above 32767 (tested in LIST, DEL, AUTO and RUN). "
     "A negative number is not accepted at all: SYNTAX ERR.", False),
    ("PARAMETER_KIND", "NUM_ARRAY_ELEMENT", "RANGE",
     "A subscript of 0, negative or larger than the dimensioned size; an array that was never dimensioned has one element "
     "(tested, in reading and in writing).", False),
    ("ACTION", "STR_SUBSTRING", "STRING",
     "The first position is 0 or beyond the current length, or the last one is beyond the current length. A last position "
     "smaller than the first gives an empty string, with no error (tested).", False),
]

# Loops and subroutines in memory (listing a1basic.s [8]: FOR, NEXT, GOSUB, RETURN; tests on the emulator).
# kind, storage, location, frame_size, depth_limit, max_depth, overflow, underflow, variable_kind, description, fields
CONTROL_STRUCTURES = [
    ("FOR", "FIXED_TABLE",
     "Page 1: ten arrays of 8 bytes, $0120-$016F (frame n is byte n-1 of each array, the high bytes in the array 8 bytes after "
     "the low ones). The number of open loops is in the zero-page byte $FB.", 10, "FIXED", 8, "GT_8_FORS", "BAD_NEXT", None,
     "There is no loop stack in the 6502 sense: each part of the frame is a byte array indexed by the count of open loops. "
     "The loop variable is an ordinary numeric variable: the frame holds its address, not its value. FOR evaluates the start "
     "value, the limit and the step once, stores the limit and the step in the frame and opens a new frame even if the "
     "same variable already has one (the ninth open loop gives >8 FORS ERR). NEXT looks for the frame of its variable from the "
     "innermost outwards and discards the frames above it; if there is none it gives BAD NEXT ERR. The body always runs at least once.",
     [("Variable", 0, 2, "LITTLE", "Address of the loop variable ($0120 low bytes, $0128 high bytes)."),
      ("Step", 2, 2, "LITTLE", "The step ($0130 and $0138)."),
      ("Line", 4, 2, "LITTLE", "Saved pline: the line the loop goes back to ($0140 and $0148)."),
      ("Verb", 6, 2, "LITTLE", "Saved pverb: the statement the loop goes back to ($0150 and $0158)."),
      ("Limit", 8, 2, "LITTLE", "The limit after TO ($0160 and $0168).")]),
    ("GOSUB", "FIXED_TABLE",
     "Page 1: four arrays of 8 bytes, $0100-$011F (frame n is byte n-1 of each array, the high bytes 8 bytes after the low ones). "
     "The number of active subroutines is in the zero-page byte $FC.", 4, "FIXED", 8, "GT_8_GOSUBS", "BAD_RETURN", None,
     "GOSUB saves the line and the statement that follow it and goes to the line; the ninth nested GOSUB gives >8 GOSUBS ERR. "
     "RETURN restores the last frame, or gives BAD RETURN ERR when the count is 0. A subroutine can call itself within the 8 levels.",
     [("Verb", 0, 2, "LITTLE", "Saved pverb: the statement to go back to ($0100 and $0108)."),
      ("Line", 2, 2, "LITTLE", "Saved pline: the line to go back to ($0110 and $0118).")]),
]
FEATURES_C += [
    # code, value, verified, notes
    ("DIM_REQUIREMENT", "Only above a size", False,
     "A never dimensioned array has one element (emulator [8]). [1] pp. 4-5."),
    ("MAX_ARRAY_DIMENSIONS", "1", False, "DIM has one subscript. [1] pp. 4-5."),
    ("SHARED_NAME_SPACE", "Yes", False, "[1] p. 4."),
    ("LINE_MAX_CHARS", "127 characters", False,
     "The line number is counted; the line is cancelled when the 128th character is typed (listings [3]: same routine in the six listings; not tested)."),
    ("DEFAULT_NUMERIC_TYPE", "16-bit integer", False,
     "[1] p. 4."),
    ("TYPE_DECLARATION", "None", False,
     "The suffix $ makes a string. [1] p. 4 [1] p. 6. No keyword of the syntax table declares a type (emulator [8])."),
    ("MIXED_NUMERIC_MODES", "Not applicable", False, None),
    ("RELATIONAL_COMPOUND", "One token each", False,
     "Tokens $1A, $18 and $1B; the same in C, D, Huston and Nelson (listings [3])."),
    ("RELATIONAL_REVERSED", "No", False,
     "A space between the two characters of <=, >= and <> is accepted; a space inside the reversed forms does not help "
     "(emulator [8]; not tested on a real machine)."),
    ("FOR_STEP", "Yes", False, "STEP 0 gives an endless loop, with no error (emulator). [1] p. 11."),
    ("NEXT_VARIABLE", "Required", False,
     "NEXT I,J closes two loops. [1] p. 11. A NEXT with no variable is accepted but does not repeat the loop "
     "(emulator [8])."),
    ("FOR_LIMIT_EVALUATED", "Once, at FOR", False,
     "The limit is copied into the frame by FOR: changing the variable it came from inside the loop has no effect (emulator)."),
    ("FOR_VALUE_AFTER_LOOP", "The first value past the limit (limit + step: 4 after FOR I=1 TO 3)", False,
     "Emulator: 3 TO 1 STEP -1 gives 0, 1 TO 100 STEP 60 gives 121, 1 TO 0 runs the body once. "
     "The test follows the addition: FOR I=32767 TO 32767 gives >32767 ERR at the NEXT."),
    ("FOR_NESTING_CHECK", "Yes", False,
     "A NEXT of an outer loop closes the loops inside it: the NEXT of the inner one then gives BAD NEXT ERR (emulator)."),
    ("FOR_REENTRY", "Opens a nested loop", False,
     "A FOR on a variable whose loop is still open (reached by a GOTO) opens a new frame: after 8 of them, >8 FORS ERR (emulator)."),
    ("GOSUB_NESTING", "Yes", False, "Up to 8 levels. [1] p. 14; tested on the emulator."),
    ("GOSUB_RECURSION", "Yes", False, "A subroutine can call itself while the depth stays within 8 levels (emulator)."),
]

# Zero-page pointers of the interpreter (a1basic.s [8]).
# area, name, kind, address, size, order, fixed value, points to, notes
POINTERS_EVIDENCE = "INFERRED"
MEMORY_POINTERS = [
    ("PROGRAM", "PP", "START", 0xCA, 2, "LITTLE", None, "First byte of the first program line (the lowest address).",
     "The program grows downwards from HIMEM; the name used in the listing is end of program."),
    ("PROGRAM", "HIMEM", "END", 0x4C, 2, "LITTLE", None, "First byte above the last program line: the top of the memory used by BASIC.",
     "It is the limit set by HIMEM=."),
    ("PROGRAM", "PLINE", "CURRENT", 0xDC, 2, "LITTLE", None, "Address of the line being executed.", None),
    ("PROGRAM", "PVERB", "CURRENT", 0xE0, 2, "LITTLE", None, "Address of the statement being executed.", None),
    ("VARIABLES", "LOMEM", "START", 0x4A, 2, "LITTLE", None, "First byte of the variables area.", "It is the limit set by LOMEM=."),
    ("VARIABLES", "PV", "END", 0xCC, 2, "LITTLE", None, "First byte after the last variable.", None),
    ("VARIABLES", "PP", "LIMIT", 0xCA, 2, "LITTLE", None, "The variables cannot grow up to the program.",
     "A DIM that would reach PP gives MEM FULL ERR."),
    ("OTHER", "RND", "OTHER", 0x4E, 2, "LITTLE", None, "The last random number (seed of the next).", None),
    ("OTHER", "FOR_COUNT", "OTHER", 0xFB, 1, None, None, "Number of open FOR loops.", "Index of the last frame of the FOR table."),
    ("OTHER", "GOSUB_COUNT", "OTHER", 0xFC, 1, None, None, "Number of active GOSUBs.", "Index of the last frame of the GOSUB table."),
    ("OTHER", "INPUT_BUFFER", "START", None, None, None, 0x0200, "The line being typed or read by INPUT.",
     "Fixed: page 2. The buffer size is that of the firmware that reads the line."),
]

KEYWORDS_C = []
for _t, _h, _c, _n2 in TOKENS_C:
    if _t not in [k["text"] for k in KEYWORDS_C]:
        KEYWORDS_C.append(dict(text=_t, notes=None, op=None, tokens=[]))
    [k for k in KEYWORDS_C if k["text"] == _t][0]["tokens"].append((_h, _c, _n2))
KEYWORDS_D = ([dict(text=t, notes=None, op="REMOVE", tokens=[]) for t in D_REMOVED_KEYWORDS]
              + [dict(text=t, notes=None, op=None, tokens=[(h, c, n)]) for t, h, c, n in TOKENS_D_NEW]
              + [dict(text=t, notes=None, op="REPLACE", tokens=v) for t, v in d_replaced_tokens().items()])

# ---------------------------------------------------------------------
# Entries of the core (version C). Pages are the printed pages of the manual [1].
# ---------------------------------------------------------------------
def item():
    return C(P("item", "NUM_EXPR"), P("item", "STR_EXPR"), P("item", "STR_LITERAL"))


def line2(cmd_ctx, comma_ctx):
    return S(K(cmd_ctx[0], ctx=cmd_ctx[1]), P("first", "LINE_NUMBER"), O(S(K(",", ctx=comma_ctx), P("last", "LINE_NUMBER"))))


VAL = dict(descr="A line number.")
ENTRIES_C = [
    # ---- commands (direct mode only)
    E("LIST", "STATEMENT",
      "Displays the program lines from first to last, one line if last is omitted, the whole program if both are.",
      [F(S(K("LIST", ctx="no argument")), actions=[("PROG_LIST", "FULL", None)], title="Whole program", orig="LIST val1, val2"),
       F(S(K("LIST", ctx="with line numbers"), P("first", "LINE_NUMBER"),
           O(S(K(",", ctx="in LIST"), P("last", "LINE_NUMBER")))),
         par=dict(first=dict(descr="First line of the range."), last=dict(descr="Last line of the range.")), actions=[("PROG_LIST", "FULL", None)], title="From line to line",
         orig="LIST val1, val2")],
      page="10", usage="DIRECT"),
    E("RUN", "STATEMENT",
      "Does a CLR, then runs the program from the given line, or from the lowest line if it is omitted.",
      [F(S(K("RUN", ctx="no argument")), actions=[("PROG_RUN", "FULL", None)], title="From the first line", orig="RUN val1"),
       F(S(K("RUN", ctx="with a line number"), P("line", "LINE_NUMBER")), par=dict(line=dict(descr="Target line number.", error="BAD_BRANCH", missing_line="ERROR")),
         actions=[("PROG_RUN", "FULL", None)], title="From a line", orig="RUN val1")],
      notes="After an interruption GOTO n resumes the program without clearing the variables; RUN clears everything [1] p. 3.",
      page="10", usage="DIRECT"),
    E("DEL", "STATEMENT", "Erases the program lines numbered from first to last inclusive, one line if last is omitted.",
      [F(S(K("DEL"), P("first", "LINE_NUMBER"), O(S(K(",", ctx="in DEL"), P("last", "LINE_NUMBER")))),
         par=dict(first=dict(descr="First line of the range."), last=dict(descr="Last line of the range.")), actions=[("PROG_DELETE", "FULL", None)], orig="DEL val1, val2")],
      page="10", usage="DIRECT"),
    E("SCR", "STATEMENT", "SCRatches (DELetes) the entire program: nothing is saved. There is no NEW.",
      [F(S(K("SCR")), actions=[("PROG_NEW", "FULL", None)], orig="SCR")], page="10", usage="DIRECT"),
    E("CLR", "STATEMENT",
      "Sets all variables to zero, cancels any pending FORs and GOSUBs and undimensions every array and string variable.",
      [F(S(K("CLR")), actions=[("VAR_CLEAR", "FULL", None)], orig="CLR")], page="9", usage="DIRECT"),
    E("AUTO", "STATEMENT",
      "Starts supplying line numbers automatically: val1 is the first line number, val2 the increment (ten if omitted). "
      "[[CTRL]] + [[D]] ends AUTO.",
      [F(S(K("AUTO"), P("val1", "LINE_NUMBER"), O(S(K(",", ctx="in AUTO"), P("val2", "NUM_LITERAL")))),
         par=dict(val1=dict(descr="The first line number."), val2=dict(descr="The increment between lines; ten if omitted.")),
         actions=[("PROG_AUTO", "FULL", None)], orig="AUTO val1, val2")],
      notes="The undocumented command OFF also turns AUTO off, but is refused while AUTO is on (emulator [8]).",
      page="9", usage="DIRECT"),
    E("HIMEM=", "STATEMENT",
      "Sets the high memory boundary for user programs (decimal). It initializes to 4096.",
      [F(S(K("HIMEM="), P("address", "NUM_EXPR")), par=dict(address=dict(descr="Memory address.")),
         actions=[("MEM_SET_HIMEM", "FULL", None)], orig="HIMEM = (expr)")],
      notes="It destroys any current user program [1] p. 10 (emulator [8]: it erases it).", page="10", usage="DIRECT"),
    E("LOMEM=", "STATEMENT",
      "Sets the low memory boundary for user programs (decimal). It initializes to 2048.",
      [F(S(K("LOMEM="), P("address", "NUM_EXPR")), par=dict(address=dict(descr="Memory address.")),
         actions=[("MEM_SET_LOMEM", "FULL", None)], orig="LOMEM = (expr)")],
      notes="It destroys any current user program [1] p. 10 (emulator [8]: it erases it).", page="10", usage="DIRECT"),
    # ---- statements usable both ways
    E("LET", "STATEMENT",
      "Evaluates the expression and assigns the value to the variable. The word LET is optional. The variable may be of any "
      "type: numeric, array element or string.",
      [F(S(O(K("LET")),
           C(P("variable", "NUM_VAR"),
             S(P("variable", "NUM_ARRAY_NAME"), K("(", ctx="numeric array subscript", att=True),
               P("subscript", "NUM_EXPR", att=True), K(")", att=True))),
           K("=", ctx="numeric assignment"), P("expression", "NUM_EXPR")),
         par=dict(variable=dict(descr="Variable that receives the value."), subscript=dict(descr="Subscript of the array element."),
                  expression=dict(descr="Value assigned.")),
         actions=[("VAR_LET", "FULL", None)], title="Numeric", orig="LET var = expr   or   var = expr (Implied LET)"),
       F(S(O(K("LET")), P("variable", "STR_VAR"), K("=", ctx="string assignment"), P("expression", "STR_EXPR")),
         par=dict(variable=dict(descr="Variable that receives the value."),
                  expression=dict(descr="Value assigned.", ev="INFERRED")),
         actions=[("VAR_LET", "FULL", None)], title="String", orig="LET var = expr   or   var = expr (Implied LET)"),
       F(S(O(K("LET")), P("variable", "STR_VAR"), K("(", ctx="substring destination", att=True), P("start", "NUM_EXPR", att=True),
           K(")", att=True), K("=", ctx="string assignment"), P("expression", "STR_EXPR")),
         par=dict(variable=dict(descr="Variable that receives the value."),
                  start=dict(descr="Position of the first character, counted from 1."),
                  expression=dict(descr="Value assigned.")),
         actions=[("STR_ASSIGN_FROM", "FULL", "from position start to the end of the source")],
         title="From a position of a string", orig="A$(5) = B$ ([1] p. 7 rule 3)")],
      notes="Only one subscript is allowed for the destination: A$(3,5) = ... is a syntax error [1] p. 8 rule 4. The "
            "destination must be large enough for the source (STR OVFL ERR). Strings are joined with "
            "`B$(LEN(B$)+1) = A$`: the characters of A$ go just after the last one of B$ [1] p. 8. A subscript beyond the "
            "length plus one gives STRING ERR (emulator [8]). Documented: a shorter source is padded with blanks: the "
            "code does not do it, LEN stays the length assigned.",
      page="10"),
    E("PRINT", "STATEMENT",
      "Prints the items: variables, expressions or messages in quotation marks. Semicolons print with no space between; "
      "commas move to the next of the five columns of eight characters. A semicolon at the end keeps the cursor for the next PRINT; a "
      "terminating comma is illegal.",
      [F(S(K("PRINT"), O(S(item(), R(S(C(K(";"), K(",")), item()), min=0), O(K(";"))))),
         par=dict(item=dict(descr="Value or text to print; repeatable.")),
         actions=[("IO_PRINT", "FULL", None)], orig="PRINT item(s)")],
      notes="A semicolon or a comma may follow each item; a semicolon at the end of the list suppresses the line feed (emulator [8]).",
      page="11"),
    E("TAB", "STATEMENT", "Prints a number of spaces equal to the value of the expression (modulo 256).",
      [F(S(K("TAB"), P("expr", "NUM_EXPR")), par=dict(expr=dict(descr="The number of spaces, modulo 256.")),
         actions=[("IO_POSITION", "PARTIAL", "prints spaces from the current position")], orig="TAB (expr)")],
      notes="A statement, not a function of PRINT: `PRINT A;:TAB 20:PRINT B` [1] p. 11.", page="11"),
    E("IF...THEN", "STATEMENT",
      "If the value of the expression is zero nothing happens and execution goes on with the next statement; if it is one the statement "
      "after THEN is executed, or a jump is made to the line number.",
      [F(S(K("IF"), P("condition", "CONDITION"), K("THEN", ctx="statement"), P("statement", "STATEMENT")),
         par=dict(condition=dict(descr="Expression tested."),
                  statement=dict(descr="Statement run when the condition is true.")),
         actions=[("FLOW_IF", "FULL", None)], title="THEN a statement", orig="IF (expr) THEN statement"),
       F(S(K("IF"), P("condition", "CONDITION"), K("THEN", ctx="line number"), P("line", "LINE_NUMBER")),
         par=dict(condition=dict(descr="Expression tested."),
                  line=dict(descr="Line to jump to when the condition is true.", error="BAD_BRANCH", missing_line="ERROR")),
         actions=[("FLOW_IF", "FULL", None)], title="THEN a line number", orig="IF (expr) THEN line number")],
      notes="Used as a command only if the instructions after THEN are commands too. A string comparison uses only = and #; "
            "strings are compared character by character by their ASCII value; the left operand cannot be a literal [1] p. 8.",
      page="12"),
    E("GOTO", "STATEMENT", "Branches to the line whose number equals the expression.",
      [F(S(K("GOTO"), P("line", "NUM_EXPR")),
         par=dict(line=dict(descr="Target line number.", error="BAD_BRANCH", missing_line="ERROR")),
         actions=[("FLOW_GOTO", "FULL", None)], orig="GOTO expr")],
      notes="After a program is interrupted, GOTO n resumes it where it stopped, without clearing the variables.", page="12"),
    E("DIM", "STATEMENT",
      "Dimensions an array or a string: the array named var1 to the value of expr1, var2 to expr2, and so on. Strings and arrays "
      "can be mixed. An array or string can be dimensioned only once in a program.",
      [F(S(K("DIM"), R(C(S(P("string", "STR_VAR"), K("(", ctx="after a string name in DIM", att=True),
                          P("length", "NUM_EXPR", att=True), K(")", att=True)),
                        S(P("array", "NUM_ARRAY_NAME"), K("(", ctx="after a numeric array name in DIM", att=True),
                          P("size", "NUM_EXPR", att=True), K(")", att=True))), sep=",")),
         par=dict(string=dict(descr="A string variable."), array=dict(descr="Name of the array."),
                  size=dict(descr="Highest subscript of the dimension."),
                  length=dict(descr="Maximum length of the string.", limit=(1, 255, "for a string: [1] p. 6 rule 2"))),
         actions=[("VAR_DIM", "FULL", None)], orig="DIM var1 (expr1), var2 (expr2) ...")],
      notes="Array variables are not "
            "initialized. Memory limits give MEM FULL ERR. A string size outside 1-255: the manual [1] says RANGE ERR, the code "
            "gives >255 ERR (emulator [8]). A string not dimensioned has a maximum length of 0 according to the manual [1] (1 in "
            "the code).",
      page="12"),
    E("REM", "STATEMENT",
      "Lets the user insert comments in a program without affecting its execution. The text follows immediately and is kept "
      "literally, spaces included; it is printed by LIST.",
      [F(S(K("REM"), P("text", "FREE_TEXT")), par=dict(text=dict(descr="Comment ignored by the interpreter.")), actions=[("PROG_REM", "FULL", None)],
         orig="REM text")], page="12", no_errors=1,
      notes="It cannot cause an error: the text after REM is skipped whatever it holds (run on the four versions, emulator [8])."),
    E("OUT", "STATEMENT",
      "Version C only: puts a value in a memory location, written OUT value TO address (POKE address,value in D).",
      [F(S(K("OUT"), P("value", "NUM_EXPR"), K("TO", ctx="in OUT"), P("address", "NUM_EXPR")),
         par=dict(value=dict(descr="Byte to store.", ev="INFERRED", error="GT_255", limit=(0, 255)),
                  address=dict(descr="Memory address.", ev="INFERRED")),
         actions=[("MEM_POKE", "FULL", None)], orig=None, ev="INFERRED")],
      notes="Documented only in [3]: it does the same as POKE in D, with another syntax.", page=None, source=SRC_DISASM),
    E("POKE", "STATEMENT", None, [], page=None) if False else None,
    E("CALL", "STATEMENT",
      "Does a JSR to the memory location whose decimal address equals the expression. The assembly routine returns with RTS "
      "and BASIC executes the next statement.",
      [F(S(K("CALL"), P("address", "NUM_EXPR")), par=dict(address=dict(descr="Address of the machine-code routine.")),
         actions=[("MEM_CALL", "FULL", None)], orig="CALL expr")], page="13"),
    # ---- statements in programs only
    E("FOR...TO...STEP", "STATEMENT",
      "Sets a numeric variable to expr1; execution goes on until NEXT var, which adds expr3 (+1 if STEP is omitted) and "
      "repeats unless var exceeds expr2.",
      [F(S(K("FOR"), P("var", "NUM_VAR"), K("=", ctx="in FOR"), P("start", "NUM_EXPR"), K("TO"), P("limit", "NUM_EXPR"),
           O(S(K("STEP"), P("incr", "NUM_EXPR")))),
         par=dict(var=dict(descr="Loop control variable."), start=dict(descr="Initial value."),
                  limit=dict(descr="Final value."), incr=dict(descr="Increment; defaults to 1 if STEP is omitted.")),
         actions=[("FLOW_FOR", "FULL", None)], orig="FOR var = expr1 TO expr2 STEP expr3")],
      notes="At most 8 nested loops (>8 FORS ERR). A program is interrupted only at the end of a line, so "
            "`10 FOR I=1 TO 10 STEP0: NEXT I` cannot be interrupted [1] p. 3.", page="11", usage="PROGRAM"),
    E("NEXT", "STATEMENT", "Ends the loop of the FOR with the same variable; NEXT I,J closes two loops.",
      [F(S(K("NEXT"), R(P("var", "NUM_VAR"), sep=",")), par=dict(var=dict(descr="Loop control variable.", error="BAD_NEXT")),
         actions=[("FLOW_NEXT", "FULL", None)], orig="NEXT var")], page="11", usage="PROGRAM"),
    E("GOSUB", "STATEMENT", "Branches to the line whose number equals the expression, after saving the return point.",
      [F(S(K("GOSUB"), P("line", "NUM_EXPR")),
         par=dict(line=dict(descr="Target line number.", error="BAD_BRANCH", missing_line="ERROR")),
         actions=[("FLOW_GOSUB", "FULL", None)], orig="GOSUB expr")],
      notes="At most 8 nested subroutines (>8 GOSUBS ERR).", page="12", usage="PROGRAM"),
    E("RETURN", "STATEMENT",
      "Returns to the line following the most recently executed GOSUB. There may be several conditional RETURNs in a subroutine.",
      [F(S(K("RETURN")), actions=[("FLOW_RETURN", "FULL", None)], orig="RETURN")], page="12", usage="PROGRAM"),
    E("INPUT", "STATEMENT",
      "Prints a question mark and waits for a value for each item. A message in quotes followed by a comma may come before the "
      "list. Items may be string, array or numeric variables; the answers are separated by a comma or by [[RETURN]], but if "
      "one item is a string they must be separated by [[RETURN]] (no commas).",
      [F(S(K("INPUT"), O(S(P("prompt", "STR_LITERAL"), K(","))),
           R(C(P("variable", "NUM_VAR"), P("variable", "NUM_ARRAY_ELEMENT"), P("variable", "STR_VAR")), sep=",")),
         par=dict(prompt=dict(descr="A message between quotes, printed instead of the question mark."),
                  variable=dict(descr="Variable that receives the typed value; repeatable.")),
         actions=[("IO_INPUT", "FULL", None)], orig="INPUT item")],
      notes="Version C: a numeric item is accepted but the program crashes; only string items work (emulator [8]).",
      page="10", usage="PROGRAM"),
    E("END", "STATEMENT", "Stops execution of the program.",
      [F(S(K("END")), actions=[("FLOW_END", "FULL", None)], orig="END")],
      notes="The last statement executed must be an END: otherwise the run ends with NO END ERR (END ERR from D).", page="13", usage="PROGRAM"),
]
ENTRIES_C = [e for e in ENTRIES_C if e]

TWO = dict(left=dict(descr="Left operand."), right=dict(descr="Right operand."))
INT_RET = (INT16, -32767, 32767)
BOOL_RET = (INT16, 0, 1)


def binop(name, descr, ctx, action, prec, op="ARITHMETIC", ret=INT_RET, title=None, notes=None, kind="NUM_EXPR", page="4"):
    return E(name, "OPERATOR", descr,
             [F(S(P("left", kind), K(name, ctx=ctx), P("right", kind)), par=TWO, actions=[(action, "FULL", None)], title=title,
                ret=ret, prec=prec, op=op, assoc=None, orig=f"expr {name} expr")], notes=notes, page=page)


def relation(name, ctx, num_action, str_action, descr, notes=None, str_ctx=None):
    forms = [F(S(P("left", "NUM_EXPR"), K(name, ctx=ctx), P("right", "NUM_EXPR")), par=TWO, actions=[(num_action, "FULL", None)],
               title="Between numbers", ret=BOOL_RET, prec=3, op="RELATIONAL", assoc=None, orig=f"expr {name} expr")]
    if str_action:
        forms.append(F(S(P("left", "STR_VAR"), K(name, ctx=str_ctx), P("right", "STR_EXPR")),
                       par=dict(left=dict(descr="A string variable or substring (not a literal: emulator [8]).", ev="INFERRED"),
                                right=dict(descr="A string expression.")),
                       actions=[(str_action, "FULL", None)], title="Between strings", ret=BOOL_RET, prec=3, op="RELATIONAL",
                       assoc=None, orig="IF A$(3,7) = B$(4,8) THEN ... ([1] p. 8)", page="8"))
    return E(name, "OPERATOR", descr, forms, notes=notes, page="5")


POWER_BROKEN = F(S(P("left", "NUM_EXPR"), K("^"), P("right", "NUM_EXPR")), par=TWO, prec=7,
                 actions=[("OP_POWER", "PARTIAL", "Does not work: the handler is $0000 and the program crashes (emulator)")], op="ARITHMETIC", assoc=None,
                 ret=INT_RET, ev="INFERRED", title="Power (does not work)")
ENTRIES_C += [
    # ---- functions
    E("ABS", "FUNCTION", "The value of the expression when it is zero or positive, minus the expression when negative.",
      [F(fn("ABS"), par=dict(expr=dict(descr="Numeric expression the function is applied to.")), actions=[("MATH_ABS", "FULL", None)],
         ret=(INT16, 0, 32767), orig="ABS (expr)")], page="5"),
    E("SIGN", "FUNCTION", "Version C only: 0 if the expression is zero, 1 if positive, -1 if negative (SGN in D).",
      [F(fn("SIGN"), par=dict(expr=dict(descr="Numeric expression the function is applied to.")), actions=[("MATH_SGN", "FULL", None)],
         ret=(INT16, -1, 1), orig=None, ev="INFERRED")],
      notes="Documented only in [3]: it does the same as SGN in D.", page=None, source=SRC_DISASM),
    E("INP", "FUNCTION", "Version C only: the value (0-255) of the memory location whose decimal address is the expression "
                         "(PEEK in D).",
      [F(fn("INP", "address"), par=dict(address=dict(descr="Memory address read.")),
         actions=[("MEM_PEEK", "FULL", None)], ret=(INT16, 0, 255), orig=None, ev="INFERRED")],
      notes="Documented only in [3]: it does the same as PEEK in D.", page=None, source=SRC_DISASM),
    E("RND", "FUNCTION",
      "If the expression is positive, a random integer between 0 and expr-1. If it is negative, a random integer "
      "between 0 and expr+1.",
      [F(fn("RND"), par=dict(expr=dict(descr="Numeric expression the function is applied to.")),
         actions=[("RND_VALUE", "FULL", None)], ret=(INT16, None, None), orig="RND (expr)")],
      notes="The behaviour with a negative or zero argument was not tested.", page="5"),
    E("LEN", "FUNCTION", "The number of characters currently assigned to the string variable.",
      [F(S(K("LEN("), P("string", "STR_VAR"), K(")")), par=dict(string=dict(descr="String to examine.")),
         actions=[("STR_LEN", "FULL", None)], ret=(INT16, 0, 255), orig="LEN (var$)")],
      notes="Used to join strings: `B$(LEN(B$)+1) = A$` [1] p. 8. The keyword includes the opening parenthesis.",
      page="5"),
    # ---- operators
    E("+", "OPERATOR", "Addition (the sum of the two expressions) and unary plus.",
      [F(S(P("left", "NUM_EXPR"), K("+", ctx="binary"), P("right", "NUM_EXPR")), par=TWO, actions=[("OP_ADD", "FULL", None)],
         title="Addition", ret=INT_RET, prec=4, op="ARITHMETIC", assoc=None, orig="expr + expr"),
       F(S(K("+", ctx="unary"), P("operand", "NUM_EXPR")), par=dict(operand=dict(descr="Operand of a unary operator.")),
         actions=[("OP_POS", "FULL", None)], title="Unary plus", ret=INT_RET, prec=6, op="UNARY_ARITHMETIC", assoc="NONE", orig=None,
         ev="INFERRED")],
      notes="Precedences [8]: or 1, and 2, relations 3, + - 4, * / MOD 5, unary operators and NOT 6. Equal precedences go left to right (emulator [8]).", page="4"),
    E("-", "OPERATOR", "Subtraction, and the negative of the expression (minus one times).",
      [F(S(P("left", "NUM_EXPR"), K("-", ctx="binary"), P("right", "NUM_EXPR")), par=TWO, actions=[("OP_SUB", "FULL", None)],
         title="Subtraction", ret=INT_RET, prec=4, op="ARITHMETIC", assoc=None, orig="expr - expr"),
       F(S(K("-", ctx="unary"), P("operand", "NUM_EXPR")), par=dict(operand=dict(descr="Operand of a unary operator.")),
         actions=[("OP_NEG", "FULL", None)], title="Negation", ret=INT_RET, prec=6, op="UNARY_ARITHMETIC", assoc="NONE", orig="-expr")],
      page="4"),
    binop("*", "The product of the two expressions.", None, "OP_MUL", 5, title="Multiplication", page="4"),
    binop("/", "The quotient, truncated to an integer.", None, "OP_DIV", 5, title="Division", page="4",
          notes="What happens when dividing by zero was not tested."),
    binop("MOD", "The remainder left after dividing the first expression by the second.", None, "OP_MOD", 5,
          title="Remainder", page="5"),
    E("^", "OPERATOR",
      "The power operator is accepted, but using it crashes the program. "
      "It works only in the Huston copy.",
      [POWER_BROKEN], notes="Not in the manual [1]. [3] [8]", page=None, source=SRC_DISASM),
    relation("=", "numeric comparison", "OP_EQ", "OP_STR_EQ", "1 if the expressions are equal, else 0.",
             notes="Works between numbers and between strings.", str_ctx="string comparison"),
    relation("#", "numeric not-equal", "OP_NE", "OP_STR_NE", "1 if the expressions are unequal, same as <>.",
             notes="An alias of <>, with the same precedence. Between strings "
                   "# is the only way: <> is a syntax error there [1] p. 8.", str_ctx="string not-equal"),
    relation("<>", "numeric not-equal", "OP_NE", None, "1 if the expressions are unequal, same as #.",
             notes="Only between numbers. Also accepted with a space between the characters (< >); >< is a syntax error "
                   "(emulator [8])."),
    relation("<", None, "OP_LT", None, "1 if the first expression is less than the second."),
    relation(">", None, "OP_GT", None, "1 if the first expression is greater than the second."),
    relation("<=", None, "OP_LE", None, "1 if the first expression is less than or equal to the second.",
             notes="Also accepted with a space between the characters (< =); =< is a syntax error (emulator [8])."),
    relation(">=", None, "OP_GE", None, "1 if the first expression is greater than or equal to the second.",
             notes="Also accepted with a space between the characters (> =); => is a syntax error (emulator [8])."),
    E("AND", "OPERATOR", "1 if neither expression equals zero, else 0.",
      [F(S(P("left", "NUM_EXPR"), K("AND"), P("right", "NUM_EXPR")), par=TWO, actions=[("OP_AND", "FULL", None)], ret=BOOL_RET, prec=2,
         op="LOGICAL", assoc=None, orig="expr AND expr")], page="5"),
    E("OR", "OPERATOR", "1 unless both expressions equal zero.",
      [F(S(P("left", "NUM_EXPR"), K("OR"), P("right", "NUM_EXPR")), par=TWO, actions=[("OP_OR", "FULL", None)], ret=BOOL_RET, prec=1,
         op="LOGICAL", assoc=None, orig="expr OR expr")], page="5"),
    E("NOT", "OPERATOR", "0 if the expression is non-zero, 1 if it is zero.",
      [F(S(K("NOT"), P("operand", "NUM_EXPR")), par=dict(operand=dict(descr="Operand of a unary operator.")), actions=[("OP_NOT", "FULL", None)],
         ret=BOOL_RET, prec=6, op="LOGICAL", assoc="NONE", orig="NOT expr")],
      notes="NOT binds tighter than a comparison: write NOT (A>4) [1] p. 12.", page="4"),
    E("( )", "OPERATOR", "Operations inside a pair of parentheses are performed before any outside.",
      [F(S(K("(", ctx="in a numeric expression"), P("expr", "NUM_EXPR"), K(")")), par=dict(expr=dict(descr="Expression evaluated first.")),
         actions=[("OP_GROUP", "FULL", None)], op="GROUPING", assoc="NONE", orig=None, ret=INT_RET)],
      notes="Too many nested parentheses give an error (TOO LONG ERR in the manual [1]).", page="4"),
    E("Substring", "OPERATOR",
      "Part of a string variable: A$(start) is the characters from the start-th to the last, A$(start,end) those from start to end inclusive. "
      "Any numeric expression may be a subscript; start must not be greater than end. Without a subscript the whole string is meant.",
      [F(S(P("string", "STR_VAR"), K("(", ctx="substring source", att=True), P("start", "NUM_EXPR", att=True), K(")", att=True)),
         par=dict(string=dict(descr="A string variable."), start=dict(descr="Position of the first character, counted from 1.")),
         actions=[("STR_SUBSTRING", "FULL", None)], title="From a position", ev="MANUAL", op="STRING", prec=7, ret=("STRING", None, 255),
         orig="A$(5), with A$=\"ABCDEFG\": EFG ([1] p. 7)"),
       F(S(P("string", "STR_VAR"), K("(", ctx="substring source", att=True), P("start", "NUM_EXPR", att=True),
           K(",", ctx="between the substring limits"), P("end", "NUM_EXPR"), K(")", att=True)),
         par=dict(string=dict(descr="A string variable."), start=dict(descr="Position of the first character, counted from 1."),
                  end=dict(descr="Position of the last character.")),
         actions=[("STR_SUBSTRING", "FULL", None)], title="Between two positions", ev="MANUAL", op="STRING", prec=7, ret=("STRING", None, 255),
         orig="A$(2,6), with A$=\"ABCDEFG\": BCDEF ([1] p. 7)")],
      notes="The destination of an assignment is different: only A$(start) = ... is allowed (see LET). The string concatenation is a "
            "procedure, not an operator. Precedence 7, the highest of the table: the subscript binds tighter than any operator, it applies to the string variable "
            "before an operator sees it (deduced from the behaviour, not stated by a source).", page="7"),
]

# Layer D: the words that change, numeric INPUT that works, the message >255
POKE_D = E("POKE", "STATEMENT",
           "Puts the value of expr2 (decimal, between zero and 255 inclusive) into the memory location (decimal) whose value "
           "is expr1.",
           [F(S(K("POKE"), P("address", "NUM_EXPR"), K(",", ctx="in POKE"), P("value", "NUM_EXPR")),
              par=dict(address=dict(descr="Memory address."),
                       value=dict(descr="Byte to store.", limit=(0, 255), error="GT_255")),
              actions=[("MEM_POKE", "FULL", None)], orig="POKE expr1, expr2")],
           notes="Examples: POKE 4,64 stores 64 in location 4; POKE -2048,55 stores 55 at the address -2048 [1] p. 13. In version C the "
                 "statement is OUT value TO address.", page="13")
PEEK_D = E("PEEK", "FUNCTION",
           "The value (decimal, between 0 and 255 inclusive) of the memory location whose decimal address is the expression.",
           [F(fn("PEEK", "address"), par=dict(address=dict(descr="Memory address read.")),
              actions=[("MEM_PEEK", "FULL", None)], ret=(INT16, 0, 255), orig="PEEK (expr)")],
           notes="In version C the function is INP.", page="5")
SGN_D = E("SGN", "FUNCTION", "0 if the expression is zero, 1 if it is positive, -1 if it is negative.",
          [F(fn("SGN"), par=dict(expr=dict(descr="Numeric expression the function is applied to.")), actions=[("MATH_SGN", "FULL", None)],
             ret=(INT16, -1, 1), orig="SGN (expr)")],
          notes="In version C the function is SIGN.", page="5")

# ---------------------------------------------------------------------
# Entries of keywords that the syntax table knows but that do nothing useful (implemented = 0), from the tokens
# $0F, $32, $33, $3C-$3E, $66-$6F [8] (emulator). "Unused" slots of the table are not entries (layer notes).
# ---------------------------------------------------------------------
UNDOC = ""
UNDOC_STMT_PAR = dict(expr=dict(descr="A numeric expression."))
COLOR_PAR = dict(color=dict(descr="Color code from the color table of the machine."))
VTAB_PAR = dict(row=dict(descr="Row of the text cursor position."))


def _undoc(name, cat, descr, tree, effect, par=None, forms_title=None, implemented=0, ret=None, actions=None, no_errors=0):
    if actions is None:
        actions = [("SYS_NO_EFFECT", "FULL", effect)]
    return E(name, cat, descr,
             [F(tree, par=par or {}, actions=actions, orig=None, ev="INFERRED", title=forms_title, ret=ret)],
             notes="Not in the manual [1]. " + effect + " (emulator [8]).", usage="BOTH", implemented=implemented, where="section 9", source=SRC_ANALYSIS, no_errors=no_errors)


ENTRIES_C += [
    _undoc("OFF", "STATEMENT", "The syntax table accepts OFF (token $0F), but nothing useful happens.",
           S(K("OFF")), "Version C: accepted, no useful effect. It looks like an attempt to turn AUTO off: it is refused while "
                        "AUTO is on"),
    _undoc("COLOR=", "STATEMENT", "COLOR= (token $66) with a numeric expression: parsed, no effect.",
           S(K("COLOR="), P("color", "NUM_EXPR")), "Version C: no effect", par=COLOR_PAR),
    _undoc("PLOT", "STATEMENT", "PLOT x,y (tokens $67 and $68): parsed, no effect.",
           S(K("PLOT"), P("x", "NUM_EXPR"), K(",", ctx="in PLOT"), P("y", "NUM_EXPR")), "Version C: no effect",
           par=dict(x=dict(descr="Horizontal coordinate."), y=dict(descr="Vertical coordinate."))),
    _undoc("HLIN...AT", "STATEMENT", "HLIN x1,x2 AT y (tokens $69, $6A and $6B): parsed; the arguments are checked, nothing is drawn.",
           S(K("HLIN"), P("x1", "NUM_EXPR"), K(",", ctx="in HLIN"), P("x2", "NUM_EXPR"), K("AT", ctx="in HLIN"),
             P("y", "NUM_EXPR")), "Version C: the arguments are checked (>256 ERR above 255, RANGE ERR if y is 48 or more), nothing is drawn",
           par=dict(x1=dict(descr="A numeric expression."), x2=dict(descr="A numeric expression."),
                    y=dict(descr="A numeric expression."))),
    _undoc("VLIN...AT", "STATEMENT", "VLIN y1,y2 AT x (tokens $6C, $6D and $6E): accepted; the arguments are checked, nothing is drawn.",
           S(K("VLIN"), P("y1", "NUM_EXPR"), K(",", ctx="in VLIN"), P("y2", "NUM_EXPR"), K("AT", ctx="in VLIN"),
             P("x", "NUM_EXPR")), "Version C: accepted, the arguments are checked (>256 ERR above 255, RANGE ERR if x is 48 or more), nothing is drawn; D, Huston and Nelson reject it",
           par=dict(y1=dict(descr="A numeric expression."), y2=dict(descr="A numeric expression."),
                    x=dict(descr="A numeric expression."))),
    _undoc("VTAB", "STATEMENT", "VTAB (token $6F) with a numeric expression: accepted, no effect.",
           S(K("VTAB"), P("row", "NUM_EXPR")), "Version C: accepted, no effect; D, Huston and Nelson reject it",
           par=VTAB_PAR),
    _undoc("USR", "FUNCTION", "USR (token $32) with an argument in parentheses: the argument is parsed and the "
                              "program then crashes (the handler is $0000).",
           fn("USR", "argument"), "All versions: the program crashes", par=dict(argument=dict(descr="Value passed to the routine.")),
           ret=(INT16, None, None),
           actions=[("MEM_CALL", "PARTIAL", "Token parsed; the handler is $0000 and the program crashes (emulator)")]),
    _undoc("INPX", "FUNCTION", "The keyword INPX (token $33) is in the syntax table, but every use is rejected "
                               "(RNDX in D: same token).",
           S(K("INPX")), "Version C: rejected", ret=(INT16, None, None)),
    _undoc("COLOR", "FUNCTION", "COLOR without an argument (token $3C) as a function: the value is garbage.",
           S(K("COLOR")), "Version C: a garbage value (the code reaches no error but the noun stack overflow common to every function; code read)", ret=(INT16, None, None), no_errors=1),
    _undoc("HIMEM", "FUNCTION", "The current high memory limit (4096 at start-up). It works only in version C.",
           S(K("HIMEM")), "Version C: works and returns the value of HIMEM", implemented=1, ret=(INT16, None, None),
           actions=[("MEM_GET_HIMEM", "FULL", None)], no_errors=1),
    _undoc("LOMEM", "FUNCTION", "The current low memory limit (2048 at start-up). It works only in version C.",
           S(K("LOMEM")), "Version C: works and returns the value of LOMEM", implemented=1, ret=(INT16, None, None),
           actions=[("MEM_GET_LOMEM", "FULL", None)], no_errors=1),
]

ENTRIES_D = [
    REMOVE("INP", "FUNCTION", "Replaced by PEEK (same token $2E, same code).", source=SRC_DISASM),
    REMOVE("SIGN", "FUNCTION", "Replaced by SGN (same token $30, same code).", source=SRC_DISASM),
    REMOVE("OUT", "STATEMENT", "Replaced by POKE address,value (tokens $64 and $65, now a comma).", source=SRC_DISASM),
    PEEK_D, SGN_D, POKE_D,
    redo(find(ENTRIES_C, "INPUT", "STATEMENT"),
         "Numeric items work: a bad value is refused with RETYPE LINE and asked for again.",
         notes="The token is $52 if the first item is a string, $53 with a prompt, $54 if the first item is numeric. Bad data: "
               "`*** SYNTAX ERR` and RETYPE LINE (emulator [8]). Answers are separated by a comma or RETURN; if an item is a "
               "string they must be separated by [[RETURN]] [1] p. 10."),
]
_NOTE_D = " (emulator [8])."
ENTRIES_D += [
    REMOVE("INPX", "FUNCTION", "Renamed RNDX in D (same token $33, same code).", where="section 9", source=SRC_ANALYSIS),
    _undoc("RNDX", "FUNCTION", "The keyword RNDX (token $33) is in the syntax table, but every use is rejected "
                               "(INPX in C: same token).",
           S(K("RNDX")), "All versions from D: rejected", ret=(INT16, None, None)),
    REMOVE("VLIN...AT", "STATEMENT", "Rejected by the syntax table in D (accepted in C).", where="section 9", source=SRC_ANALYSIS),
    REMOVE("VTAB", "STATEMENT", "Rejected by the syntax table in D (accepted without effect in C).", where="section 9", source=SRC_ANALYSIS),
    redo(find(ENTRIES_C, "HLIN...AT", "STATEMENT"), "Erratic: RANGE ERR or >255 ERR whatever the arguments, or a crash.",
         descr="HLIN x1,x2 AT y (tokens $69, $6A and $6B): parsed, then RANGE ERR, >255 ERR or a crash.",
         notes="Version D: in direct mode HLIN 1,5 AT 5 gives RANGE ERR and a value above 255 gives >255 ERR; some arguments and every program line with HLIN crash (emulator [8])."),
    redo(find(ENTRIES_C, "COLOR", "FUNCTION"), "It returns 0 (on POM1 with the default RAM) instead of a garbage value; a RANGE ERR is possible.",
         descr="COLOR without an argument (token $3C) as a function: it returns 0 (tested on the emulator); with other contents of "
               "memory it can give RANGE ERR.", no_errors=0,
         notes="Version D: PRINT COLOR prints 0, with no error, with the default RAM of POM1; the result depends on the contents "
               "of memory (tested on the emulator)."),
    redo(find(ENTRIES_C, "HIMEM", "FUNCTION"), "No longer works: it returns a value read from RAM that nothing has set.", implemented=0,
         descr="HIMEM without an argument (token $3D) as a function: it no longer returns the limit but a value that "
                       "depends on the contents of RAM above $0FFF: 0 when that RAM is zero (our emulator), -1 on POM1.",
         notes="Version D: seen on POM1 (-1); on our emulator with RAM filled with $FF the result is -1 too, with zeroed RAM it "
               "is 0 (emulator [8]). It depends on RAM that a 4 KB Apple I does not have."),
    redo(find(ENTRIES_C, "LOMEM", "FUNCTION"), "No longer works: garbage or a crash.", implemented=0,
         descr="LOMEM without an argument (token $3E) as a function: a garbage value or a crash.",
         notes="Version D: garbage or a crash (emulator [8])."),
]

POWER_OK = F(S(P("left", "NUM_EXPR"), K("^"), P("right", "NUM_EXPR")), par=TWO, actions=[("OP_POWER", "FULL", None)], prec=6, op="ARITHMETIC",
             assoc=None, ret=INT_RET, ev="INFERRED", title="Power")
ENTRIES_H = [
    redo(find(ENTRIES_C, "^", "OPERATOR"),
         "The operator works: new code at $EEA6 for the token $20.",
         descr="Raises the first expression to the power of the second.",
         forms=[POWER_OK],
         notes="Not in the manual [1]. Evaluated left to right and with the same precedence as the unary operators, so it binds tighter "
               "than * (2*3^2 = 18) but a minus sign binds tighter than it (-2^2 = 4, 2^3^2 = 64) and 2^-1 = -1 (emulator [8]). "
               "The author of the change is not stated."),
]
ENTRIES_H += [
    redo(find(ENTRIES_C, "PLOT", "STATEMENT"), "No range check: the result depends on the contents of zero page.",
         descr="PLOT x,y (tokens $67 and $68): parsed, nothing is drawn and the arguments are not checked; the "
                       "result depends on the contents of zero page.",
         notes="Huston copy: there is no RANGE ERR for y of 48 or more. With zeroed "
               "memory nothing is printed; on POM1 PLOT gives *** >32767 ERR (emulator [8])."),
    redo(find(ENTRIES_C, "COLOR=", "STATEMENT"), "The program crashes instead of doing nothing.",
         descr="COLOR= (token $66) with a numeric expression: the program crashes.",
         notes="Huston copy: the program crashes (emulator [8])."),
    redo(find(ENTRIES_C, "HLIN...AT", "STATEMENT"), "The program crashes instead of the erratic errors of D.",
         descr="HLIN x1,x2 AT y (tokens $69, $6A and $6B): the program crashes.",
         notes="Huston copy: the program crashes (emulator [8])."),
    redo(find(ENTRIES_C, "COLOR", "FUNCTION"), "It returns 0 instead of crashing.",
         descr="COLOR without an argument (token $3C) as a function: it returns 0.",
         notes="Huston copy: returns 0 (emulator [8]). The code reaches no error but the noun stack overflow common to every function (code read)."),
    redo(find(ENTRIES_C, "LOMEM", "FUNCTION"), "A garbage value instead of garbage or a crash.", implemented=0,
         descr="LOMEM without an argument (token $3E) as a function: a garbage value.",
         notes="Huston copy: a garbage value (emulator [8])."),
]
ENTRIES_N = [
    redo(find(ENTRIES_C, "HIMEM=", "STATEMENT"),
         "The program is kept: it is moved up to the new limit; a lower value is refused.",
         descr="Sets the high memory boundary for user programs (decimal). It initializes to 4096. The current program is moved up "
               "to the new limit instead of being destroyed.",
         notes="Nelson's patch (C. Howell [5]); behaviour from the code and the emulator [8], not tested on a real machine. "
               "The patch breaks the undocumented keywords OFF, VTAB, HLIN, VLIN and the functions HIMEM, LOMEM and COLOR: using them damages the program."),
    redo(find(ENTRIES_C, "LOMEM=", "STATEMENT"),
         "The program is kept; the variables are cleared.",
         descr="Sets the low memory boundary for user programs (decimal). It initializes to 2048. The program is not destroyed; the "
               "variables are cleared.",
         notes="Nelson's patch (C. Howell [5]); behaviour from the code and the emulator [8]."),
]

_PTR = "Using it damages the program in memory"
ENTRIES_N += [
    redo(find(ENTRIES_C, "OFF", "STATEMENT"), "Corrupts the program pointers.", implemented=0,
         descr="OFF (token $0F): the patch overwrites its dead handler and using it corrupts the program pointers.",
         notes=_PTR + " (emulator [8]; Nelson's patch, C. Howell [5])."),
    redo(find(ENTRIES_C, "HLIN...AT", "STATEMENT"), "Back to doing nothing: no argument is checked (D is erratic).",
         descr="HLIN x1,x2 AT y (tokens $69, $6A and $6B): parsed, no error and no effect.",
         notes="Nelson's patch: no error and no effect, even with values above 255 (emulator [8])."),
    redo(find(ENTRIES_C, "COLOR", "FUNCTION"), "Corrupts the program pointers.",
         descr="COLOR (token $3C) as a function: the patch overwrites its dead handler and using it corrupts the "
                       "program pointers.",
         notes=_PTR + " (emulator [8]; Nelson's patch, C. Howell [5]). The code reaches no error at all (code read)."),
    redo(find(ENTRIES_C, "HIMEM", "FUNCTION"), "Corrupts the program pointers.", implemented=0,
         descr="HIMEM (token $3D) as a function: the patch overwrites its dead handler and using it corrupts the "
                       "program pointers.",
         notes=_PTR + " (emulator [8]; Nelson's patch, C. Howell [5])."),
    redo(find(ENTRIES_C, "LOMEM", "FUNCTION"), "Corrupts the program pointers.", implemented=0,
         descr="LOMEM (token $3E) as a function: the patch overwrites its dead handler and using it corrupts the "
                       "program pointers.",
         notes=_PTR + " (emulator [8]; Nelson's patch, C. Howell [5])."),
]

# Notes of the actions. form_action.notes holds only what is true in every layer where the form is visible (no version is
# named); a form that a layer redefines carries the note of that layer. The layers do not share a form with different
# behaviour, so no row of form_action_note is needed (a form can carry f["action_notes"] if that changes).
NE = "SYS_NO_EFFECT"
LAYER_ACTIONS = [
    (ENTRIES_C, "OFF", "STATEMENT", (NE, "FULL", "Accepted, no useful effect: it is refused while AUTO is on")),
    (ENTRIES_C, "COLOR=", "STATEMENT", (NE, "FULL", "No effect")),
    (ENTRIES_C, "PLOT", "STATEMENT", (NE, "FULL", "No effect")),
    (ENTRIES_C, "HLIN...AT", "STATEMENT", (NE, "FULL", "The arguments are checked (>256 ERR above 255, RANGE ERR if y is 48 or more), nothing is drawn")),
    (ENTRIES_C, "VLIN...AT", "STATEMENT", (NE, "FULL", "The arguments are checked (>256 ERR above 255, RANGE ERR if x is 48 or more), nothing is drawn")),
    (ENTRIES_C, "VTAB", "STATEMENT", (NE, "FULL", "Accepted, no effect")),
    (ENTRIES_C, "INPX", "FUNCTION", (NE, "FULL", "Every use is rejected")),
    (ENTRIES_C, "COLOR", "FUNCTION", (NE, "FULL", "A garbage value")),
    (ENTRIES_D, "RNDX", "FUNCTION", (NE, "FULL", "Every use is rejected")),
    (ENTRIES_D, "HLIN...AT", "STATEMENT", (NE, "FULL", "Erratic: RANGE ERR or >255 ERR whatever the arguments, or a crash")),
    (ENTRIES_D, "COLOR", "FUNCTION", (NE, "FULL", "It returns 0 (POM1, default RAM); RANGE ERR is possible")),
    (ENTRIES_D, "HIMEM", "FUNCTION", (NE, "FULL", "Not implemented: it returns a value read from RAM above $0FFF (-1 on POM1, 0 with zeroed RAM)")),
    (ENTRIES_D, "LOMEM", "FUNCTION", (NE, "FULL", "Not implemented: a garbage value or a crash")),
    (ENTRIES_H, "PLOT", "STATEMENT", (NE, "FULL", "No effect, no check; the result depends on the contents of zero page: nothing with zeroed memory, *** >32767 ERR on POM1")),
    (ENTRIES_H, "COLOR=", "STATEMENT", (NE, "FULL", "The program crashes")),
    (ENTRIES_H, "HLIN...AT", "STATEMENT", (NE, "FULL", "The program crashes")),
    (ENTRIES_H, "COLOR", "FUNCTION", (NE, "FULL", "It returns 0")),
    (ENTRIES_H, "LOMEM", "FUNCTION", (NE, "FULL", "Not implemented: a garbage value")),
    (ENTRIES_N, "OFF", "STATEMENT", (NE, "FULL", "The dead handler is overwritten: it corrupts the program pointers")),
    (ENTRIES_N, "HLIN...AT", "STATEMENT", (NE, "FULL", "No error and no effect")),
    (ENTRIES_N, "COLOR", "FUNCTION", (NE, "FULL", "The dead handler is overwritten: it corrupts the program pointers")),
    (ENTRIES_N, "HIMEM", "FUNCTION", (NE, "FULL", "Not implemented: it corrupts the program pointers")),
    (ENTRIES_N, "LOMEM", "FUNCTION", (NE, "FULL", "Not implemented: it corrupts the program pointers")),
]
# OFF is inherited by D, Huston and Nelson (Nelson redefines it); only the Huston copy shows junk on POM1.
find(ENTRIES_C, "OFF", "STATEMENT")["forms"][0]["action_notes"] = [(LAYERS[2]["id"], "SYS_NO_EFFECT",
    "Accepted, no useful effect. In the Huston copy the result depends on the contents of zero page: nothing with zeroed "
    "memory, *** >32767 ERR on POM1")]
for _layer, _name, _cat, _act in LAYER_ACTIONS:
    _e = find(_layer, _name, _cat)
    assert _e is not None, (_name, _cat)
    _e["forms"][0]["actions"] = [_act]

# ---------------------------------------------------------------------
# Errors of each entry, examples, references, open questions, tables
# ---------------------------------------------------------------------
ENTRY_ERRORS_C = {
    "GOTO": [EE("BAD_BRANCH", "The line does not exist.", par="line")],
    "GOSUB": [EE("BAD_BRANCH", "The line does not exist.", par="line"),
              EE("GT_8_GOSUBS", "A ninth subroutine is called while 8 are active.")],
    "RETURN": [EE("BAD_RETURN", "There is no GOSUB to return to.")],
    "FOR...TO...STEP": [EE("GT_8_FORS", "A ninth loop is opened while 8 are open. A FOR on a variable whose loop is still "
                                        "open counts as a new loop (tested on the emulator).")],
    "NEXT": [EE("BAD_NEXT", "The variable has no open loop: never opened, finished, or closed by the NEXT of an outer loop "
                            "(tested on the emulator).", par="var")],
    "END": [EE("NO_END", "The program ran off its last line without executing an END.")],
    "IF...THEN": [EE("BAD_BRANCH", "The line after THEN does not exist (tested on the emulator).", form=2, par="line")],
    "RUN": [EE("BAD_BRANCH", "The line does not exist (tested on the emulator).", form=2, par="line"),
            EE("SYNTAX", "A negative number (tested on the emulator).", form=2, par="line")],
    "LIST": [EE("SYNTAX", "Typed in a program line: direct mode only (emulator [8])."),
             EE("SYNTAX", "A negative number (tested on the emulator).", form=2)],
    "DEL": [EE("SYNTAX", "A negative number (tested on the emulator).")],
    "CLR": [EE("SYNTAX", "Followed by anything, or typed in a program line: direct mode only (emulator [8]).")],
    "SCR": [EE("SYNTAX", "Followed by anything, or typed in a program line: direct mode only (emulator [8]).")],
    "LEN": [EE("SYNTAX", "The argument is not a string variable (a number, for instance), or the parenthesis is missing (emulator [8]).")],
    "INPX": [EE("SYNTAX", "Every use is rejected (emulator [8]).")],
    "OFF": [EE("SYNTAX", "Typed in a program line (emulator [8]).")],
    "AUTO": [EE("SYNTAX", "A negative number (tested on the emulator).")],
    "LOMEM=": [EE("RANGE", "The value is not below HIMEM (equal fails too); a negative value fails, because it is compared "
                           "as unsigned (tested on the emulator in C, D and Huston).", par="address")],
    "DIM": [EE("DIM", "The array or string already exists and is not the last variable created. The last one created can be "
                      "dimensioned again, with no error, for an array and for a string (tested on the emulator).", par="size"),
            EE("MEM_FULL", "The array or string would reach the program (tested: DIM D(2000) with the default memory).", par="size"),
            EE("RANGE", "A numeric array of size 0 or negative, or too large to be computed (DIM A(32767) in the emulator).",
               par="size"),
            EE("STRING", "A string of size 0 (tested on the emulator).", par="length"),
            EE("GT_255", "A string of size above 255 (tested on the emulator: >256 ERR in C, >255 ERR from D).", par="length")],
    "LET": [EE("STR_OVFL", "The source has more characters than the maximum length of the destination.", form=2),
            EE("STRING", "m is 0 or beyond the current length plus one (tested on the emulator).", form=3),
            EE("STR_OVFL", "m is the current length plus one but beyond the maximum length, or the characters do not fit "
                           "(tested on the emulator).", form=3)],
    "INPUT": [EE("SYNTAX", "Version D: bad data typed for a numeric item (followed by RETYPE LINE: emulator [8]).")],
    "COLOR=": [EE("GT_255", "The value is outside 0-255, negative values included (tested on the emulator).", par="color")],
    "PLOT": [EE("GT_255", "A value outside 0-255, negative values included (tested on the emulator).", par="x"),
             EE("GT_255", "A value outside 0-255, negative values included (tested on the emulator).", par="y"),
             EE("RANGE", "y is 48 or more (tested on the emulator).", par="y"),
             EE("RANGE", "x is 40 or more (tested on the emulator in C; in D, PLOT 50,10 gave no error: to verify).", par="x")],
    "HLIN...AT": [EE("GT_255", "A value above 255 (tested on the emulator: >256 ERR in C).", par="x1"),
                  EE("GT_255", "A value above 255 (tested on the emulator: >256 ERR in C).", par="x2"),
                  EE("GT_255", "A value above 255 (tested on the emulator: >256 ERR in C).", par="y"),
                  EE("RANGE", "y is 48 or more (tested on the emulator).", par="y")],
    "VLIN...AT": [EE("GT_255", "A value above 255 (tested on the emulator: >256 ERR in C).", par="y1"),
                  EE("GT_255", "A value above 255 (tested on the emulator: >256 ERR in C).", par="y2"),
                  EE("GT_255", "A value above 255 (tested on the emulator: >256 ERR in C).", par="x"),
                  EE("RANGE", "x is 48 or more (tested on the emulator).", par="x")],
    "/": [EE("GT_32767", "Division by zero (tested on the emulator).")],
    "MOD": [EE("GT_32767", "The divisor is 0 (tested on the emulator).")],
    "RND": [EE("GT_32767", "The argument is 0 (tested on the emulator).", par="expr")],
    "( )": [EE("TOO_LONG", "Parentheses nested too deeply: in PRINT, 18 levels in C (17 accepted) and 14 in D and later (13 "
                           "accepted). The limit comes from the syntax stack, so it depends on the rest of the expression "
                           "(tested on the emulator).")],
    "OUT": [],
}
ENTRY_ERRORS_D = {
    "COLOR": [EE("RANGE", "With some contents of memory the function gives RANGE ERR (read from the code, not seen in the POM1 run, which printed 0).")],
    "RNDX": [EE("SYNTAX", "Every use is rejected (emulator [8]).")],
    "INPUT": [EE("RETYPE_LINE", "Illegal data typed for a numeric item.")],
    "HLIN...AT": [EE("RANGE", "Erratic: raised in direct mode even with small values, whatever the arguments; some arguments and "
                              "program lines crash (tested on the emulator).", par="y"),
                  EE("GT_255", "A value above 255, in direct mode (tested on the emulator).", par="x2")],
    "POKE": [EE("GT_255", "The value is outside 0-255, negative values included (tested on the emulator).", par="value")],
}
ENTRY_ERRORS_H = {
    "COLOR": [],   # not the handler of D: no error of its own (code read)
    "HLIN...AT": [],   # the program crashes: no error is raised (tested on the emulator)
    "PLOT": [],   # no range check in the Huston copy; any error seen comes from stray memory (POM1)
}
ENTRY_ERRORS_N = {
    "COLOR": [],   # the patch replaced the handler: no error reachable (code read)
    "HLIN...AT": [],   # no argument is checked (tested on the emulator)
    "LOMEM=": [],   # no RANGE ERR: the patched routine does not compare with HIMEM (tested on the emulator)
}
# Verified on POM1 (5/12/2026, user's decision): the cases of tests/apple1/tests.json that passed on the real emulator POM1 in every
# version where the item is visible (reports in tests/apple1/pom1/*_report.md). Only the items whose whole text is covered by a
# passing case are marked. Not marked, because POM1 did not cover the whole claim: the three rules of ERROR_RULES_C, the
# parameter errors of PLOT (x), COLOR=, HLIN, VLIN, IF...THEN, DEL, AUTO, LOMEM=, the RANGE of DIM and the STRING of LET form 3.
_VERIFIED_FEATURES_POM1 = {"FOR_STEP", "NEXT_VARIABLE", "FOR_LIMIT_EVALUATED", "FOR_VALUE_AFTER_LOOP", "FOR_NESTING_CHECK",
                           "FOR_REENTRY", "GOSUB_NESTING", "GOSUB_RECURSION"}
_VERIFIED_ERRORS_POM1 = [   # (table, entry, code, form, parameter)
    (ENTRY_ERRORS_C, "GOTO", "BAD_BRANCH", None, "line"),
    (ENTRY_ERRORS_C, "GOSUB", "BAD_BRANCH", None, "line"),
    (ENTRY_ERRORS_C, "GOSUB", "GT_8_GOSUBS", None, None),
    (ENTRY_ERRORS_C, "RETURN", "BAD_RETURN", None, None),
    (ENTRY_ERRORS_C, "FOR...TO...STEP", "GT_8_FORS", None, None),
    (ENTRY_ERRORS_C, "NEXT", "BAD_NEXT", None, "var"),
    (ENTRY_ERRORS_C, "END", "NO_END", None, None),
    (ENTRY_ERRORS_C, "RUN", "BAD_BRANCH", 2, "line"),
    (ENTRY_ERRORS_C, "RUN", "SYNTAX", 2, "line"),
    (ENTRY_ERRORS_C, "LIST", "SYNTAX", 2, None),
    (ENTRY_ERRORS_C, "DIM", "DIM", None, "size"),
    (ENTRY_ERRORS_C, "DIM", "MEM_FULL", None, "size"),
    (ENTRY_ERRORS_C, "DIM", "STRING", None, "length"),
    (ENTRY_ERRORS_C, "DIM", "GT_255", None, "length"),
    (ENTRY_ERRORS_C, "LET", "STR_OVFL", 2, None),
    (ENTRY_ERRORS_C, "LET", "STR_OVFL", 3, None),
    (ENTRY_ERRORS_C, "PLOT", "RANGE", None, "y"),
    (ENTRY_ERRORS_C, "/", "GT_32767", None, None),
    (ENTRY_ERRORS_C, "MOD", "GT_32767", None, None),
    (ENTRY_ERRORS_C, "RND", "GT_32767", None, "expr"),
    (ENTRY_ERRORS_C, "( )", "TOO_LONG", None, None),
    (ENTRY_ERRORS_D, "POKE", "GT_255", None, "value"),
]
FEATURES_C[:] = [(c, v, True if c in _VERIFIED_FEATURES_POM1 else ver, n) for c, v, ver, n in FEATURES_C]
for _tab, _name, _code, _form, _par in _VERIFIED_ERRORS_POM1:
    _hit = [e for e in _tab[_name] if e["code"] == _code and e["form"] == _form and e["par"] == _par
            and not (_name == "PLOT" and "x is" in (e["cause"] or "")) and not (_name == "LET" and _form == 3 and _code == "STRING")]
    assert len(_hit) == 1, (_name, _code, _form, _par, len(_hit))
    _hit[0]["verified"] = True

EXAMPLES_C = {
    "LET": [X("Numeric assignment", "A = 100\nPRINT A", "100", "Assigns the value 100 to A. [1] p. 3.", manual=True, page="3", form=1),
            X("A string and its substrings", "DIM A$(7)\nA$=\"ABCDEFG\"\nPRINT A$(2,6)", "BCDEF",
              "The manual's example of substrings: A$(2,6) gives BCDEF. [1] p. 7.", manual=True, page="7", form=2),
            X("Joining two strings", "DIM A$(10),B$(20)\nA$=\"AB\"\nB$=\"CD\"\nB$(LEN(B$)+1)=A$\nPRINT B$", "CDAB",
              "The characters of A$ go just after the last one of B$. [1] p. 8.", manual=True, page="8", form=3)],
    "PRINT": [X("Several items", "PRINT A,C$,D(2)", None, "Prints three items in one statement. [1] p. 11.", manual=True, page="11"),
              X("Messages and variables", "PRINT \"A$=\";A$;\"--END\"", None, "Prints a message, a variable and another message. [1] p. 11.", manual=True, page="11"),
              X("Print here, then there", "10 PRINT 1;\n20 PRINT 2\n30 END\nRUN", "12", "A semicolon at the end keeps the cursor, in a program: typed as two direct commands, the prompt starts a new line.")],
    "TAB": [X("Spaces then text", "TAB 20: PRINT \"Hello\"", None, "Skips 20 spaces, then prints Hello. [1] p. 11.", manual=True, page="11"),
            X("Between two PRINTs", "PRINT A;:TAB 20:PRINT B", None, "Prints A, skips 20 spaces and prints B on the same line. [1] p. 11.", manual=True, page="11")],
    "INPUT": [X("One variable", "INPUT A", None, "Waits for a value for A. [1] p. 11.", manual=True, page="11"),
              X("With a prompt", "INPUT \"ENTER A,A$,B(3)\", A,A$,B(3)", None, "Prints the message, then waits for values for A, A$ and B(3); the prompt is followed by a comma. [1] p. 11.",
                manual=True, page="11")],
    "FOR...TO...STEP": [X("Counting down", "FOR A= 100 TO 1 STEP -5", None, "The loop runs A from 100 down to 1 in steps of -5. [1] p. 11.", manual=True, page="11"),
                        X("A loop of three", "10 FOR I=1 TO 3\n20 PRINT I\n30 NEXT I\n40 END\nRUN", "1\n2\n3", "A loop that prints 1, 2 and 3.")],
    "NEXT": [X("Two loops closed at once", "NEXT I,J", None, "Closes the loops of I and J with one statement. [1] p. 11.", manual=True, page="11")],
    "IF...THEN": [X("A statement after THEN", "IF A=B THEN C=1", None, "If A equals B, C is set to 1. [1] p. 12.", manual=True, page="12", form=1),
                  X("A line number", "IF (A=B AND C=D) THEN 50", None, "If A equals B and C equals D, execution jumps to line 50. [1] p. 12.", manual=True, page="12", form=2),
                  X("NOT", "IF NOT (A>4) THEN END", None, "If A is not greater than 4, the program ends. [1] p. 12.", manual=True, page="12", form=1)],
    "GOTO": [X("A computed line", "GOTO (A+B/2)", None, "Jumps to the line given by the expression A+B/2. [1] p. 12.", manual=True, page="12")],
    "GOSUB": [X("A subroutine", "GOSUB 100", None, "Calls the subroutine that starts at line 100. [1] p. 12.", manual=True, page="12")],
    "DIM": [X("An array", "DIM A(100)", None, "Dimensions the array A with 100 elements. [1] p. 12.", manual=True, page="12"),
            X("Strings and an array", "DIM A$(20),B$(10),C(50)", None, "Dimensions two strings of 20 and 10 characters and an array of 50 elements. [1] p. 12.", manual=True, page="12")],
    "REM": [X("A comment", "REM THIS IS A REMARK", None, "A remark is kept in the program and ignored when it runs. [1] p. 12.", manual=True, page="12")],
    "CALL": [X("Machine code", "CALL 64", None, "Calls the machine-code routine at address 64. [1] p. 13.", manual=True, page="13")],
    "LIST": [X("The whole program", "10 PRINT 1\n20 PRINT 2\nLIST", "   10 PRINT 1\n   20 PRINT 2", "Lists every line of the program.", form=1),
             X("A range", "LIST 10,50", None, "Lists the lines 10 to 50.", form=2)],
    "RUN": [X("From the first line", "10 PRINT 1\n20 END\nRUN", "1", "Clears the variables and starts at the lowest line.", form=1),
            X("From a line", "RUN 100", None, "Clears the variables and starts at line 100.", form=2)],
    "DEL": [X("A range", "DEL 10,20", None, "Erases lines 10 to 20.")],
    "AUTO": [X("Numbering by fives", "AUTO 100,5", None, "Lines 100, 105, 110 ... until [[CTRL]] + [[D]].")],
    "ABS": [X("Absolute value", "PRINT ABS(-5)", "5", "The absolute value of a negative number.")],
    "LEN": [X("Length", "DIM A$(10)\nA$=\"ABC\"\nPRINT LEN(A$)", "3", "The length of the string currently stored in A$.")],
    "MOD": [X("Remainder", "PRINT 17 MOD 5", "2", "17 divided by 5 leaves a remainder of 2.")],
    "/": [X("Truncating division", "PRINT 7/2", "3", "The quotient is truncated. [1] p. 4.")],
    "=": [X("Comparison", "PRINT 3=3", "1", "A true relation gives 1. [1] p. 5.", form=1),
          X("Strings equal", "DIM A$(3),B$(3)\nA$=\"X\"\nB$=\"X\"\nIF A$=B$ THEN PRINT 9", "9",
            "Strings are compared only with = and #.", form=2)],
    "AND": [X("Both non-zero", "PRINT 3 AND 4", "1", "Not a bit-by-bit AND: the result is 0 or 1.")],
    "Substring": [X("From the 5th character", "DIM A$(7)\nA$=\"ABCDEFG\"\nPRINT A$(5)", "EFG", "Prints the characters of A$ from the 5th to the last. [1] p. 7.", manual=True, page="7", form=1),
                  X("Between two positions", "DIM A$(7)\nA$=\"ABCDEFG\"\nPRINT A$(2,6)", "BCDEF", "Prints the characters from the 2nd to the 6th. [1] p. 7.", manual=True, page="7", form=2),
                  X("One character", "DIM A$(7)\nA$=\"ABCDEFG\"\nPRINT A$(1,1)", "A", "Prints only the first character. [1] p. 7.", manual=True, page="7", form=2)],
    "#": [X("Numbers not equal", "PRINT 3#4", "1", "Same as <>: 3 and 4 are not equal. [1] p. 5.", form=1),
          X("Strings not equal", "DIM A$(3),B$(3)\nA$=\"X\"\nB$=\"Y\"\nIF A$#B$ THEN PRINT 9", "9",
            "Strings are compared only with = and # (<> is rejected).", form=2)],
    "( )": [X("Parentheses first", "IF (A=B AND C=D) THEN 50", None, "The condition in parentheses is evaluated before THEN. [1] p. 12.", manual=True, page="12"),
            X("Order of the operations", "PRINT (2+3)*4", "20", "The operations inside parentheses come first. [1] p. 3.")],
    "*": [X("Product", "PRINT 6*7", "42", "Multiplies two numbers. [1] p. 4.")],
    "+": [X("Sum", "PRINT 2+3", "5", "Adds two numbers. [1] p. 4.", form=1),
          X("Unary plus", "PRINT +5", "5", "The value is unchanged.", form=2)],
    "-": [X("Difference", "PRINT 7-9", "-2", "Subtracts 9 from 7. [1] p. 4.", form=1),
          X("Negative", "PRINT -(3)", "-3", "Gives minus one times the value. [1] p. 4.", form=2)],
    "<": [X("Less than", "PRINT 2<3", "1", "2 is less than 3, so the result is 1. [1] p. 5.")],
    "<=": [X("Less than or equal", "PRINT 3<=3", "1", "3 is equal to 3, so the result is 1. [1] p. 5.")],
    "<>": [X("Unequal", "PRINT 3<>3", "0", "A false relation gives 0. [1] p. 5.")],
    ">": [X("Greater than", "PRINT 4>5", "0", "4 is not greater than 5, so the result is 0. [1] p. 5.")],
    ">=": [X("Greater than or equal", "PRINT 4>=4", "1", "4 is equal to 4, so the result is 1. [1] p. 5.")],
    "^": [X("A power", "PRINT 2^3", "The interpreter crashes", "The operator is accepted but the program crashes; it works only in the Huston copy.")],
    "NOT": [X("Logical negation", "PRINT NOT 0", "1", "Gives 1 if the expression is zero, otherwise 0. [1] p. 4."),
            X("In a condition", "IF NOT (A>4) THEN END", None, "If A is not greater than 4, the program ends. [1] p. 12.", manual=True, page="12")],
    "OR": [X("One is enough", "PRINT 0 OR 5", "1", "One non-zero operand is enough: the result is 1 unless both are zero. [1] p. 5.")],
    "CLR": [X("Variables to zero", "A=5\nCLR\nPRINT A", "0", "CLR sets all the variables to zero. [1] p. 9.")],
    "SCR": [X("Erase the program", "10 PRINT 1\nSCR\nLIST", "Nothing is listed", "The whole program is deleted. [1] p. 10.")],
    "END": [X("Stop the program", "IF NOT (A>4) THEN END", None, "Ends the program when A is not greater than 4. [1] p. 12.", manual=True, page="12"),
            X("Lines after END", "10 PRINT 1\n20 END\n30 PRINT 2\nRUN", "1", "Line 30 is not executed.")],
    "RETURN": [X("End of a subroutine", "RETURN", None, "Ends a subroutine and goes back to the line after the GOSUB. [1] p. 12.", manual=True, page="12"),
               X("Call and return", "10 GOSUB 100\n20 PRINT 2\n30 END\n100 PRINT 1\n110 RETURN\nRUN", "1\n2", "The subroutine prints 1, then the program goes on with line 20 and prints 2.")],
    "RND": [X("A random number", "PRINT RND(10)", None, "A random integer from 0 to 9; the value changes at every run. [1] p. 5.")],
    "HIMEM=": [X("The initial value", "HIMEM= 4096", None, "Sets the high memory boundary (4096 at start) and destroys the current program. [1] p. 10.")],
    "LOMEM=": [X("The initial value", "LOMEM= 2048", None, "Sets the low memory boundary (2048 at start) and destroys the current program. [1] p. 10.")],
    "HIMEM": [X("Read the limit", "PRINT HIMEM", "4096", "Version C: the value of the limit.")],
    "LOMEM": [X("Read the limit", "PRINT LOMEM", "2048", "Version C: the value of the limit.")],
    "COLOR": [X("A garbage value", "PRINT COLOR", None, "No argument; version C prints a garbage value, 15360 in the emulator (emulator [8]).")],
    "COLOR=": [X("Set the colour", "COLOR= 5", None, "Accepted, no effect: the Apple-1 has no graphics.")],
    "PLOT": [X("A point", "PLOT 10,20", None, "Accepted, nothing is drawn.")],
    "HLIN...AT": [X("A horizontal line", "HLIN 1,10 AT 5", None, "Accepted, nothing is drawn.")],
    "VLIN...AT": [X("A vertical line", "VLIN 1,10 AT 5", None, "Accepted in C, nothing is drawn.")],
    "VTAB": [X("Move the cursor", "VTAB 5", None, "Accepted in C, no effect.")],
    "USR": [X("A call", "PRINT USR(0)", "The interpreter crashes", "The argument is accepted, then the interpreter crashes.")],
    "OFF": [X("Leave AUTO", "OFF", None, "Accepted but useless: it is rejected while AUTO is on.")],
    "INP": [X("Read a byte", "OUT 55 TO 4\nPRINT INP(4)", "55", "Version C: the PEEK of D (same token).")],
    "OUT": [X("Write a byte", "OUT 55 TO 4", None, "Version C: OUT value TO address, the POKE of D (same tokens). Stores 55 in location 4.")],
    "SIGN": [X("Sign", "PRINT SIGN(-9)", "-1", "Version C: the SGN of D (same token).")],
    "INPX": [X("Rejected", "PRINT INPX", "*** SYNTAX ERR", "The syntax table rejects it.")],
}
EXAMPLES_D = {
    "RNDX": [X("Rejected", "PRINT RNDX", "*** SYNTAX ERR", "Undocumented token, the INPX of C; the syntax table rejects it (emulator [8]).")],
    "HLIN...AT": [X("Erratic", "HLIN 1,5 AT 5", "*** RANGE ERR", "RANGE ERR in direct mode; a crash in a program (emulator [8]).")],
    "COLOR": [X("It returns 0", "PRINT COLOR", "0", "Version D prints 0 on POM1 with the default RAM (tested on the emulator).")],
    "HIMEM": [X("A value from the RAM", "PRINT HIMEM", None, "In D it returns a value read from RAM, not the limit: -1 on POM1, 0 with zeroed RAM.")],
    "LOMEM": [X("Garbage or a crash", "PRINT LOMEM", None, "In D it gives a wrong value or crashes (emulator [8]).")],
    "POKE": [X("A byte in memory", "POKE 4,64", None, "Stores 64 in location 4. [1] p. 13.", manual=True, page="13"),
             X("A negative address", "POKE -2048,55", None, "Stores 55 at the address -2048. [1] p. 13.", manual=True, page="13")],
    "PEEK": [X("A byte of memory", "PRINT PEEK(-2048)", None, "The value of the location at the address -2048.")],
    "SGN": [X("Sign", "PRINT SGN(-9)", "-1", "The sign of a negative number is -1.")],
}
EXAMPLES_H = {
    "^": [X("A power", "PRINT 2^3", "8", "Huston copy: the operator works (new code at $EEA6)."),
          X("Left to right", "PRINT 2*3^2", "18", "Huston copy: ^ binds tighter than * but chains from left to right (emulator [8]).")],
    "COLOR=": [X("Set the colour", "COLOR= 5", "The interpreter crashes", "The Huston copy crashes (emulator [8]).")],
    "HLIN...AT": [X("A horizontal line", "HLIN 1,10 AT 5", "The interpreter crashes", "The Huston copy crashes (emulator [8]).")],
    "COLOR": [X("It returns 0", "PRINT COLOR", "0", "The Huston copy returns 0 (emulator [8]).")],
    "LOMEM": [X("A garbage value", "PRINT LOMEM", None, "The Huston copy returns a garbage value (emulator [8]).")],
}
EXAMPLES_N = {
    "HIMEM=": [X("Keeps the program", "10 PRINT 1\nHIMEM= 3500\nLIST", "   10 PRINT 1", "Nelson's patch: the program is moved up and kept (emulator [8]).")],
    "LOMEM=": [X("Keeps the program", "10 PRINT 1\nLOMEM= 2100\nLIST", "   10 PRINT 1", "Nelson's patch: the program is kept, the variables are cleared (emulator [8]).")],
    "OFF": [X("Corrupts the pointers", "OFF", None, "With the patch, using it damages the program (emulator [8]).")],
    "HLIN...AT": [X("A horizontal line", "HLIN 1,10 AT 5", None, "No error and no effect (emulator [8]).")],
    "COLOR": [X("Corrupts the pointers", "PRINT COLOR", "0", "With the patch, using it damages the program (emulator [8]).")],
    "HIMEM": [X("Corrupts the pointers", "PRINT HIMEM", "0", "With the patch, using it damages the program (emulator [8]).")],
    "LOMEM": [X("Corrupts the pointers", "PRINT LOMEM", "0", "With the patch, using it damages the program (emulator [8]).")],
}
# Block structures of the core layer (docs/schema/control-structures.md): code, name, control_structure_kind, opener, closer.
# IF...THEN has one line only: no structure.
STRUCTURE_DESCRIPTIONS = {"FOR_NEXT": "Counted loop with a control variable.",
                          "GOSUB_RETURN": "Subroutine call: jumps to a routine and comes back after the call."}
STRUCTURES_C = [("FOR_NEXT", "FOR...NEXT loop", "FOR", "FOR...TO...STEP", "NEXT"),
                ("GOSUB_RETURN", "GOSUB...RETURN subroutine call", "GOSUB", "GOSUB", "RETURN")]
REFERENCES_C = [("LET", "Substring", "SEE_ALSO"),
                ("LET", "DIM", "SEE_ALSO"), ("=", "#", "SEE_ALSO"), ("#", "<>", "SEE_ALSO"), ("PRINT", "TAB", "SEE_ALSO"),
                ("RUN", "GOTO", "SEE_ALSO"), ("LIST", "DEL", "SEE_ALSO"), ("HIMEM=", "LOMEM=", "SEE_ALSO"),
                ("OUT", "INP", "SEE_ALSO"), ("LEN", "LET", "SEE_ALSO")]
REFERENCES_D = [("PEEK", "POKE", "SEE_ALSO")]
OPEN_QUESTIONS_C = [
    "Check on a real Apple I or an independent emulator (POM1, MAME, a Replica 1) every fact not stated by a source: the run-time "
    "results come from an emulator written for this analysis [8], which is not independent. POM1 has covered the cases of "
    "tests/apple1/tests.json (8 features and 22 entry errors are verified); the examples, the other errors and features are "
    "still to verify.",
    "Not tested: the range of the program line numbers, whether the loop variable can be changed, the rounding of a negative "
    "quotient, RND with a negative argument, the range of the line numbers of DEL and AUTO, the limits of VTAB, USR and INPUT, "
    "MEM FULL when variables are created.",
    "The manual [1] differs from the code on: a string not dimensioned (0 characters against 1), padding with blanks (not done), "
    "the error for DIM out of range (RANGE against >255), TOO LONG ERR for nested parentheses (the code has "
    "also TOO MANY PARENS). Decide which messages the site shows first.",
    "The tokens $00-$77 are in the database (keywords and tokens); the behaviour of the undocumented ones in each version is in "
    "the entries marked as not implemented (OFF, USR, INPX/RNDX, COLOR=, PLOT, HLIN...AT, VLIN...AT, VTAB and the functions "
    "COLOR, HIMEM, LOMEM). The tokens that have no keyword are unused slots of the syntax table (see the notes of the layer).",
]
OPEN_QUESTIONS_D = [
    "Documented: \"HIMEM and LOMEM destroy any current user programs\"; confirmed in the code (the program is erased), "
    "but only seen on the emulator [8].",
]
OPEN_QUESTIONS_H = [
    "Who wrote the working operator ^ of the Huston copy is not stated [4][6]. The checksum program at $0300-$035F mentioned "
    "with the copy is not in the image.",
]
OPEN_QUESTIONS_N = [
    "Larry Nelson's patch is attributed on the strength of C. Howell's thread [5]; check against Nelson's letters. Check on the "
    "Replica 1 that the same image is used (display port at $D012).",
]
TABLES_C = [
    ("CHARACTER_CODES", "COMPLETE", "All 256 codes, from the screenshot [11]: the display shows 64 glyphs ($20-$5F) and ignores bit 7 (and bit 5 above $5F), so "
                                    "$60-$7E and $A0-$FE repeat $40-$5E; $7F (RUBOUT) and $FF print the underscore [29] (the POM1 screenshot shows nothing for $7F: the emulator); "
                                    "$0D and $8D are the carriage return. The keyboard always gives bit 7 set: the codes it can give are the real ones, "
                                    "the others are duplicates (the Datanetics Rev B gives $80-$9F with [[CTRL]], and $FF with [[RUBOUT]]; the screenshot is from the POM1 emulator, not from a real machine). "
                                    "High ASCII: the keyboard sends ASCII with bit 7 set and the display ignores it. Exceptions: "
                                 "the tokens, the name bytes in the variables, the string terminator, the numeric constants, "
                                 "the keywords of the syntax table and the end of the error messages (project doc, section 5)."),
    ("KEYBOARD_CODES", "PARTIAL", "The Apple-1 has no standard keyboard: the codes entered are those of the Datanetics Rev B "
                                  "keyboard, the de facto standard ([9], [10]); other keyboards (the Replica 1 takes a PS/2 keyboard, whose codes are in the firmware of its controller [28], entered as the second keyboard of the machine, "
                                  "or the ASCII keyboard of the Apple II, entered for the Replica 1 [26]) can give other codes. The keys are read through the port `KBD` ($D010), "
                                  "which gives the 7-bit ASCII code with bit 7 set ([2][8]): the codes entered include "
                                  "that bit. No BASIC function reads a key: the interpreter reads the port itself."),
    ("ERRORS", "COMPLETE", "The 17 messages of the ROM, printed as `*** text ERR` (STOPPED AT n and RETYPE LINE are not errors). "
                           "Their names in the manual differ in part. No statement traps errors (from the list of statements [3])."),
    ("OPERATOR_PRECEDENCE", "COMPLETE", "From the table of the interpreter: or 1, and 2, relations 3, + - 4, * / MOD 5, unary + - NOT 6 "
                                        "(and ^ in the Huston copy), all left to right (emulator [8])."),
    ("VARIABLE_LAYOUT", "COMPLETE", "Chained records from LOMEM to PV (emulator [8])."),
    ("PROGRAM_LAYOUT", "COMPLETE", "Length, line number, tokens, $01 (emulator [8])."),
    ("CONTROL_STRUCTURES", "COMPLETE", "FOR and GOSUB only: the interpreter has no other loops or user functions. From the listing "
                                       "[8] (frames in page 1, counts in $FB and $FC) and tests on the emulator."),
    ("MUSICAL_NOTES", "NOT_APPLICABLE", "No sound."),
    ("DEVICE_CODES", "NOT_APPLICABLE", "The BASIC addresses no device: it has no statement for a printer, a tape or a disk; programs are saved and loaded with the monitor [1] pp. 1-2."),
]
MACHINE_TABLES = {
    APPLE1: [("GLYPHS", "COMPLETE", "The 64 glyphs of the Signetics 2513 CM2140 [12], 7 x 8 cells (blank column on each side); the shapes of the POM1 screenshot are obsolete and are not used. Read from the datasheet of the chip (editor). The CM4800 version (Katakana glyphs) is not entered."),
             ("SCREEN_CODES", "COMPLETE", "The 128 codes of the display port: the display takes the seven low bits ([2], the high bit of the port is the display-ready input), $20-$7F show a glyph, "
                                          "$0D moves to the next line, the others print nothing [11]; the display memory is made of shift registers [30]. The folding of $60-$7F onto $40-$5F, the "
                                          "ban on writing the codes below $20 and the carriage return are also described by [29] from the schematic, which is not in our copy of the manual."),
             ("COLORS", "NOT_APPLICABLE", "Black and white video."),
             ("FIRMWARE_COMMANDS", "PARTIAL", "The commands needed to load BASIC and to save programs [1] pp. 1-2 and the monitor "
                                              "commands shown in [2]; the other commands of the monitor are not entered.")],
    REPLICA1: [("GLYPHS", "COMPLETE", "The 64 glyphs of the Replica 1 are those of its video firmware [28] (bitmaps written in the listing: MANUAL by user decision of 2026-12-28): equal in shape to the Apple-1 in 56 of 64, different in : @ G J R W Y _; the firmware has no blank top row. The firmware has shapes also for $60, $6D and $7B-$7E (entered); $61-$7A, $7F are blank; the $80-$FF entries of the tables are the full block of the cursor, which the firmware keeps as code $80 and no character can reach."),
             ("SCREEN_CODES", "COMPLETE", "From the video firmware [28]: it keeps 7 bits of the character (bit 7 of its port is the data-available flag), 128 codes, ignores the codes below $20 except $01 (clear screen), $02 (home) and $0D (new line), does NOT fold lower case onto upper case (the codes $61-$7A and $7F show a blank cell), and prints every code from $20 up; the codes with bit 7 set are not rows: as on the Apple-1 the display takes the seven low bits (not read in the firmware for the PIA path)."),
               ("COLORS", "NOT_APPLICABLE", None),
               ("FIRMWARE_COMMANDS", "PARTIAL", "The monitor is the same firmware as the Apple-1's (statement of the editor [17]), entered once through the module Apple-1 Monitor ROM; there is no cassette interface firmware (ACI) [16].")],
}

# ---------------------------------------------------------------------
# Keyboard codes: the Datanetics Rev B keyboard (MM5740/AAE encoder)
# ---------------------------------------------------------------------
# MM5740/AAE code ROM [10]: (X, Y) -> outputs B8..B1 as a byte (bit 7 = B8) without modifier, with Shift, with Control,
# with Shift and Control. B1-B7 are the ASCII code; B8 is an even-parity bit (not used by the Apple-1).
MM5740_ROM = {
    (1, 1): (0xb8, 0xb8, 0xb8, 0xb8),
    (2, 1): (0x0c, 0x0c, 0x0c, 0x0c),
    (3, 1): (0x30, 0x30, 0x30, 0x30),
    (4, 1): (0x39, 0xa9, 0x39, 0xa9),
    (5, 1): (0x36, 0xa6, 0x36, 0xa6),
    (6, 1): (0x35, 0xa5, 0x35, 0xa5),
    (7, 1): (0x12, 0x12, 0x12, 0x12),
    (8, 1): (0x05, 0x05, 0x05, 0x05),
    (9, 1): (0x00, 0x00, 0x00, 0x00),
    (1, 2): (0xb4, 0xb4, 0xb4, 0xb4),
    (2, 2): (0x8d, 0x8d, 0x8d, 0x8d),
    (3, 2): (0x0a, 0x0a, 0x0a, 0x0a),
    (4, 2): (0xc9, 0xc9, 0x09, 0x09),
    (5, 2): (0x55, 0x55, 0x95, 0x95),
    (6, 2): (0xd2, 0xd2, 0x12, 0x12),
    (7, 2): (0xc5, 0xc5, 0x05, 0x05),
    (8, 2): (0xd7, 0xd7, 0x17, 0x17),
    (9, 2): (0xd1, 0xd1, 0x11, 0x11),
    (1, 3): (0x35, 0x35, 0x35, 0x35),
    (2, 3): (0x9c, 0x9c, 0x9c, 0x9c),
    (3, 3): (0x50, 0xc0, 0x90, 0x00),
    (4, 3): (0xcf, 0x5f, 0x0f, 0x9f),
    (5, 3): (0x59, 0x59, 0x99, 0x99),
    (6, 3): (0xd4, 0xd4, 0x14, 0x14),
    (7, 3): (0x93, 0x93, 0x93, 0x93),
    (8, 3): (0x06, 0x06, 0x06, 0x06),
    (9, 3): (0x1b, 0x1b, 0x1b, 0x1b),
    (1, 4): (0xb1, 0xb1, 0xb1, 0xb1),
    (2, 4): (0x1d, 0x1d, 0x1d, 0x1d),
    (3, 4): (0xff, 0xff, 0xff, 0xff),
    (4, 4): (0x4b, 0xdb, 0x8b, 0x1b),
    (5, 4): (0xca, 0xca, 0x0a, 0x0a),
    (6, 4): (0xc6, 0xc6, 0x06, 0x06),
    (7, 4): (0x44, 0x44, 0x84, 0x84),
    (8, 4): (0x53, 0x53, 0x93, 0x93),
    (9, 4): (0x41, 0x41, 0x81, 0x81),
    (1, 5): (0xb2, 0xb2, 0xb2, 0xb2),
    (2, 5): (0x8b, 0x8b, 0x8b, 0x8b),
    (3, 5): (0xbb, 0x2b, 0xbb, 0x2b),
    (4, 5): (0xcc, 0x5c, 0x0c, 0x9c),
    (5, 5): (0x48, 0x48, 0x88, 0x88),
    (6, 5): (0x47, 0x47, 0x87, 0x87),
    (7, 5): (0x14, 0x14, 0x14, 0x14),
    (8, 5): (0x87, 0x87, 0x87, 0x87),
    (9, 5): (0x81, 0x81, 0x81, 0x81),
    (1, 6): (0x33, 0x33, 0x33, 0x33),
    (2, 6): (0x8e, 0x8e, 0x8e, 0x8e),
    (3, 6): (0x2e, 0x2e, 0x2e, 0x2e),
    (4, 6): (0xac, 0x3c, 0xac, 0x3c),
    (5, 6): (0x4d, 0xdd, 0x8d, 0x1d),
    (6, 6): (0x56, 0x56, 0x16, 0x16),
    (7, 6): (0xc3, 0xc3, 0x03, 0x03),
    (8, 6): (0xd8, 0xd8, 0x18, 0x18),
    (9, 6): (0x5a, 0x5a, 0x9a, 0x9a),
    (1, 7): (0x30, 0x30, 0x30, 0x30),
    (2, 7): (0xa0, 0xa0, 0xa0, 0xa0),
    (3, 7): (0xaf, 0x3f, 0xaf, 0x3f),
    (4, 7): (0x2e, 0xbe, 0x2e, 0xbe),
    (5, 7): (0x4e, 0xde, 0x8e, 0x1e),
    (6, 7): (0x42, 0x42, 0x82, 0x82),
    (7, 7): (0x95, 0x95, 0x95, 0x95),
    (8, 7): (0x0f, 0x0f, 0x0f, 0x0f),
    (9, 7): (0x82, 0x82, 0x82, 0x82),
    (1, 8): (0x36, 0x36, 0x36, 0x36),
    (2, 8): (0x09, 0x09, 0x09, 0x09),
    (3, 8): (0x50, 0x50, 0x90, 0x90),
    (4, 8): (0xcc, 0xcc, 0x0c, 0x0c),
    (5, 8): (0x4d, 0x4d, 0x8d, 0x8d),
    (6, 8): (0x18, 0x18, 0x18, 0x18),
    (7, 8): (0x96, 0x96, 0x96, 0x96),
    (8, 8): (0x90, 0x90, 0x90, 0x90),
    (9, 8): (0x03, 0x03, 0x03, 0x03),
    (1, 9): (0x39, 0x39, 0x39, 0x39),
    (2, 9): (0x88, 0x88, 0x88, 0x88),
    (3, 9): (0xcf, 0xcf, 0x0f, 0x0f),
    (4, 9): (0x4b, 0x4b, 0x8b, 0x8b),
    (5, 9): (0x4e, 0x4e, 0x8e, 0x8e),
    (6, 9): (0x99, 0x99, 0x99, 0x99),
    (7, 9): (0x17, 0x17, 0x17, 0x17),
    (8, 9): (0x11, 0x11, 0x11, 0x11),
    (9, 9): (0x84, 0x84, 0x84, 0x84),
    (1, 10): (0xb7, 0xb7, 0xb7, 0xb7),
    (2, 10): (0x2d, 0xbd, 0x2d, 0xbd),
    (3, 10): (0x3a, 0xaa, 0x3a, 0xaa),
    (4, 10): (0xb8, 0x28, 0xb8, 0x28),
    (5, 10): (0xb7, 0x27, 0xb7, 0x27),
    (6, 10): (0xb4, 0x24, 0xb4, 0x24),
    (7, 10): (0x33, 0xa3, 0x33, 0xa3),
    (8, 10): (0xb2, 0x22, 0xb2, 0x22),
    (9, 10): (0xb1, 0x21, 0xb1, 0x21),
}
# Matrix positions that have a key switch on the Datanetics Rev B board [9]: (X, Y) -> (key, legend on the keycap).
KEY_SWITCHES = {
    (4, 1): ("9", ") over 9"), (5, 1): ("6", "& over 6"), (6, 1): ("5", "% over 5"),
    (2, 2): ("RETURN", "CR on the schematic"), (3, 2): ("LINE FEED", "LF"), (4, 2): ("I", None), (5, 2): ("U", None),
    (6, 2): ("R", None), (7, 2): ("E", None), (8, 2): ("W", None), (9, 2): ("Q", None),
    (3, 3): ("P", None), (5, 3): ("Y", None), (6, 3): ("T", None), (9, 3): ("ESC", None),
    (3, 4): ("RUBOUT", "RO on the schematic"), (5, 4): ("J", None), (6, 4): ("F", None), (7, 4): ("D", None),
    (8, 4): ("S", None), (9, 4): ("A", None),
    (3, 5): (";", "+ over ;"), (5, 5): ("H", None), (6, 5): ("G", None),
    (4, 6): (",", "< over ,"), (5, 6): ("M", None), (6, 6): ("V", None), (7, 6): ("C", None), (8, 6): ("X", None),
    (9, 6): ("Z", None),
    (1, 7): ("0", None), (2, 7): ("SPACE", "SP on the schematic"), (3, 7): ("/", "? over /"), (4, 7): (".", "> over ."),
    (5, 7): ("N", None), (6, 7): ("B", None),
    (4, 8): ("L", None), (3, 9): ("O", None), (4, 9): ("K", None),
    (2, 10): ("-", "= over -"), (3, 10): (":", "* over :"), (4, 10): ("8", "( over 8"), (5, 10): ("7", "' over 7"),
    (6, 10): ("4", "$ over 4"), (7, 10): ("3", "# over 3"), (8, 10): ("2", "\" over 2"), (9, 10): ("1", "! over 1"),
}
ASCII_NAMES = ["NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT", "FF", "CR", "SO", "SI", "DLE",
               "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB", "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US"]
KEY_STATES = [None, "SHIFT", "CTRL", "SHIFT + CTRL"]
KEY_READ = "KBD ($D010)"
# What BASIC does with some codes (the read-line routine at $E280: `CMP #$84`, `$DF`, `$9B`, `$8D`) [3]
KEY_BASIC = {
    0x84: "[[CTRL]] + [[D]] ends AUTO (listings [3]).",
    0x9B: "[[ESC]] cancels the line being typed (listings [3]).",
    0x8D: "[[RETURN]] ends the line (listings [3]).",
    0xDF: "In BASIC and in the monitor this code is the backspace: it erases the last character.",
    0xFF: "The display prints an underscore, but the monitor and BASIC do not treat it as a backspace: only $DF does, so the [[RUBOUT]] key of this keyboard cannot delete (confirmed by the editor; see also the page [9]).",
}


def ascii_name(c):
    if c < 32:
        return ASCII_NAMES[c]
    return "SPACE" if c == 32 else "DEL" if c == 127 else chr(c)


def key_value(raw):
    """Value read in $D010: the code B1-B7 with bit 7 set."""
    return 0x80 | (raw & 0x7F)


KEY_EXTRA_NOTES = {
    ("P", "CTRL"): "The firmware of the replica [19] gives $50 (P) here and $10 at X3/Y8, a position without a key that has the same codes as "
                   "X3/Y3: apparently a slip of the replica, whose Shift + Control gives $00 as the table does. The data sheet [23] and [10] both give $10 here "
                   "(stated by the datasheet); that the replica's value is a slip is deduced, it was not tried on the chip.",
}


def key_rows():
    """(key, modifier, code, notes, hw_x, hw_y, is_modifier) for each key of the board. hw_x, hw_y: position in the matrix of the
    MM5740, the same in every plane. A key whose four planes give the same code has one row (modifier NULL)."""
    rows = []
    for (x, y), (key, cap) in sorted(KEY_SWITCHES.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        vals = [key_value(r) for r in MM5740_ROM[(x, y)]]
        where = (f"Keycap {cap}. " if cap else "") + "[9] [10] [23]."
        if len(set(vals)) == 1:
            states = [(None, vals[0])]
        else:
            states = list(zip([s or None for s in KEY_STATES], vals))
        for k, (mod, v) in enumerate(states):
            note = f"ASCII ${v & 0x7F:02X} {ascii_name(v & 0x7F)}."
            if len(states) == 1:
                note += " Shift and Control have no effect."
            if v in KEY_BASIC:
                note += " " + KEY_BASIC[v]
            if k == 0:
                note = where + " " + note
            if (key, mod) in KEY_EXTRA_NOTES:
                note += " " + KEY_EXTRA_NOTES[(key, mod)]
            rows.append((key, mod, v, note, x, y, 0))
    return rows


# Scheme of the keyboard (key_code.layout_*): the pads of the key switches on the Gerber files of the Rev B reproduction [22] (pitch of exactly 0.75 in,
# offsets of the rows measured in units of one key, quarter steps), whose order and legends were read on the photograph of an original Rev B [20]
# (data/sources/apple1/dataneticsrevb_original.jpg) and checked on the one of the replica of [19]: the two have the same grid. x to the right and y downwards in units of
# one key; staggered rows: digits +0.5, ESC row 0, CTRL row +0.25, bottom letter row +0.75 (Shift keys 0.75 and 11.75), bottom row: BL1 at 1.75, space bar from 2.75 (width 8),
# BL2 at 10.75. The pads give the position of the switches, not the size of the caps. The three blank keys BL1-BL3 have a row each.
LAYOUT = {}
for _k, _name in enumerate("1234567890:-"):
    LAYOUT[_name] = (0.5 + _k, 0)
LAYOUT["RESET"] = (12.5, 0)
for _k, _name in enumerate(["ESC", "Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P", "LINE FEED", "RETURN", "CLEAR SCREEN"]):
    LAYOUT[_name] = (_k, 1)
for _k, _name in enumerate(["CTRL", "A", "S", "D", "F", "G", "H", "J", "K", "L", ";", "RUBOUT", "REPT"]):
    LAYOUT[_name] = (0.25 + _k, 2)
for _k, _name in enumerate("ZXCVBNM,./"):
    LAYOUT[_name] = (1.75 + _k, 3)
LAYOUT["SPACE"] = (2.75, 4, 8)
LAYOUT["BL1"] = (1.75, 4)
LAYOUT["BL2"] = (10.75, 4)
LAYOUT["BL3"] = (13.25, 2)
SHIFT_LAYOUT = {"LEFT": (0.75, 3), "RIGHT": (11.75, 3)}


UNWIRED_NOTE = ("A key switch fitted at X4/Y3 gives $5F (underscore) with Shift: the Datanetics Rev B has no key for it, "
                "so the backspace of the monitor and of BASIC cannot be typed without this change (blog [9]; build guide [21], which says that Shift must be held). It is a free position of the matrix, not one of the blank keys BL1-BL4 outside it.")


KEY_ROWS = key_rows() + [
    ("SHIFT", None, None,
     "Two keys in parallel, wired to pin 21 (SHFT) of the MM5740 [9]. Changes the code of the keys marked "
     "in the table; the shift lock input (pin 20) is not connected.", None, None, 1),
    ("SHIFT", None, None, "In parallel with the left key.", None, None, 1),
    ("CTRL", None, None, "Wired to pin 19 (CNTRL) of the MM5740 [9]. With a letter it gives the code of the letter minus $40.", None, None, 1),
    ("BL1", None, None,
     "Blank key outside the matrix, at the bottom left of the board (blank cap on the original; HERE IS or a logo on the replica [19]). Its two pins are 12 and 13 of the rear connector "
     "(blog [9]; pads read on the Gerber of the Rev B reproduction); it can be wired to any one X row and one Y column through the non-plated vias, or to a line of the connector. "
     "It has no function on the original. Like BL2-BL4 it could be wired to a free position of the matrix: the only codes that no key of the board gives are $9C "
     "(X2/Y3 in every plane, X4/Y5 with Shift and Control) and $9F (X4/Y3 with Shift and Control).", None, None, 0),
    ("BL2", None, None,
     "Blank key outside the matrix, at the bottom right (right of the space bar). Pins 14 and 15 of the rear connector. In the Byte Shop layout of the build guide [21] it is the clear-screen key. "
     "On the Gerber of the Rev B reproduction the pin-14 trace crosses the vertical trace of the matrix row X2 near the lower left of the board, which is why the guide asks to score "
     "the trace on both sides and to add a jumper (the netlist shows the contact, the effect was not tested).", None, None, 0),
    ("BL3", None, None,
     "Blank key outside the matrix, at the end of the third row (right of REPT). Pins 10 and 11 of the rear connector. In the Byte Shop layout of the build guide [21] it is the reset key.",
     None, None, 0),
    ("REPT", None, None,
     "Repeat key: while it is held the character of the key pressed is generated again and again; it feeds the repeat clock "
     "input of the encoder (RPT CLK, pin 16) from a second 555 timer at about 2.43 Hz ([9]).", None, None, 0),
    ("Underscore key (to fit)", None, 0xCF, "Not on the board: the codes of the key if somebody fits it at X4/Y3 (code ROM [10]). Without Shift or Control it gives ASCII $4F, "
     "the letter O, the same as the O key; only with Shift does it give the underscore.", 4, 3, 0),
    ("Underscore key (to fit)", "SHIFT", 0xDF, "The key at X4/Y3 is not on the board: " + UNWIRED_NOTE + " The ROM gives ASCII $5F with Shift.", 4, 3, 0),
    ("Underscore key (to fit)", "CTRL", 0x8F, "Fitted at X4/Y3 (see the Shift plane): ASCII $0F with Control.", 4, 3, 0),
    ("Underscore key (to fit)", "SHIFT + CTRL", 0x9F, "Fitted at X4/Y3: ASCII $1F with Shift and Control (Ctrl + underscore). No key of the board gives $9F; "
     "the code ROM [10] has it only at this position.", 4, 3, 0),
    ("CLEAR SCREEN", None, None,
     "Not a code and not in the matrix: the board has a clear-screen line on the connector, active when pulled to +5 V; it can be wired "
     "to one of the four blank keys of the board ([9]). The Apple-1 video then clears the screen without any character. "
     "On the board of the original (Gerber of the Rev B reproduction, netlist read in this project) this key is BL4 of the blog [9], at the end of the second row, "
     "on pins 8 and 9 of the rear connector. The replica [19] brings four keys outside the matrix to the connector and uses the extra key 4 (pins 8 and 9) for it. The original has no legend on "
     "these keys and each user assigned reset and clear screen to them at will: the build guide [21] gives two assignments (Apple II: clear screen below "
     "and to the right of reset; Byte Shop: reset right of REPT, i.e. BL3, clear screen right of the space bar, i.e. BL2). The scheme draws the key where the replica has it.", None, None, 0),
    ("RESET", None, None,
     "Not a code: it joins the connector lines RSTA and RSTB and resets the 6502; the monitor prints a backslash [2][9]. Its place on the board "
     "is the choice of the user (see CLEAR SCREEN); the scheme draws it where the replica has it [19]. It is the fifth key outside the matrix: the board of the Rev B has "
     "a dedicated pair of pads for it (RSTa/RSTb of the blog [9], front fingers J and K) at the end of the first row, while BL1-BL4 are the four blank keys on the rear connector; "
     "the blog does not call it BL5. In the Byte Shop layout reset is on BL3 instead.", None, None, 0),
]




# ---------------------------------------------------------------------
# Character set of the Apple-1 display: glyphs, screen codes, character codes
# ---------------------------------------------------------------------
# Source [12] (glyph page of the datasheet of the Signetics 2513, version CM2140), read cell by cell: 5 x 8 grids, to which the hardware
# adds a blank column on each side (7 x 8). Source [11] (POM1 screenshot) is used only for the codes written to the display, not for the shape of the glyphs. The display shows 64
# glyphs, the ASCII characters $20-$5F (glyph number = that code). Bitmap: 8 rows of one byte, bit 7 = leftmost pixel, 7 pixels per row
# (pixel 0 and pixel 6 are the blank columns, row 0 is blank).
CHARSET = dict(id=ID + 1, code="APPLE1_DISPLAY", name="Apple-1 display character set", width=7, height=8,
               description="64 glyphs of the Signetics 2513 (CM2140), 5 x 7 dots in cells of 7 x 8 pixels (blank column on each side, blank top row), ASCII $20-$5F [12].")
APPLE1_GLYPHS = [
    "0000000000000000", "0010101010100010", "0028282800000000", "0028287C287C2828",
    "00103C5038147810", "0060640810204C0C", "0020505020544834", "0010101000000000",
    "0010204040402010", "0010080404040810", "0010543810385410", "000010107C101000",
    "0000000000101020", "000000007C000000", "0000000000000010", "0000040810204000",
    "0038444C54644438", "0010301010101038", "003844041820407C", "007C040818044438",
    "00081828487C0808", "007C407804044438", "001C204078444438", "007C040810202020",
    "0038444438444438", "003844443C040870", "0000001000100000", "0000001000101020",
    "0008102040201008", "0000007C007C0000", "0020100804081020", "0038440810100010",
    "003844545C58403C", "00102844447C4444", "0078444478444478", "0038444040404438",
    "0078444444444478", "007C40407840407C", "007C404078404040", "003C4040404C443C",
    "004444447C444444", "0038101010101038", "0004040404044438", "0044485060504844",
    "004040404040407C", "00446C5454444444", "00444464544C4444", "0038444444444438",
    "0078444478404040", "0038444444544834", "0078444478504844", "0038444038044438",
    "007C101010101010", "0044444444444438", "0044444444442810", "0044444454546C44",
    "0044442810284444", "0044442810101010", "007C04081020407C", "007C60606060607C",
    "0000402010080400", "007C0C0C0C0C0C7C", "0000001028440000", "000000000000007C",
]


def glyph_of(code):
    """Glyph number shown for a code written to the display (None = nothing is printed).
    The display takes the seven low bits and ignores bit 5 for $60-$7F [29], so $7F and $FF print the underscore: the POM1 screenshot [11]
    shows nothing for $7F (RUBOUT), which the hardware does not do."""
    c = code & 0x7F
    if c < 0x20:
        return None
    return c - 0x20 if c >= 0x60 else c


# Glyphs of the Replica 1: the video firmware [28], tables line1data..line8data (one byte per row of the character, 8 rows from the top, no blank
# top row). The cell has 6 pixels: bit 0 of the byte is the first pixel out of the shift register (the blank left margin), bits 1-5 the glyph from left
# to right; here bit 7 = leftmost pixel, 6 pixels per row. Codes $20-$5F. The shapes equal those of the Apple-1 in 56 glyphs of 64 (placed one row higher);
# different: : @ G J R W Y _ (the underscore is on the eighth row).
REPLICA1_GLYPHS = [
    "0000000000000000", "1010101010001000", "2828280000000000", "28287C287C282800",
    "103C503814781000", "60640810204C0C00", "2050502054483400", "1010100000000000",
    "1020404040201000", "1008040404081000", "1054381038541000", "0010107C10100000",
    "0000000010102000", "0000007C00000000", "0000000000001000", "0004081020400000",
    "38444C5464443800", "1030101010103800", "3844041820407C00", "7C04081804443800",
    "081828487C080800", "7C40780404443800", "1C20407844443800", "7C04081020202000",
    "3844443844443800", "3844443C04087000", "0010100000101000", "0000100010102000",
    "0810204020100800", "00007C007C000000", "2010080408102000", "3844081010001000",
    "3844345454543800", "102844447C444400", "7844447844447800", "3844404040443800",
    "7844444444447800", "7C40407840407C00", "7C40407840404000", "3844405C44443800",
    "4444447C44444400", "3810101010103800", "1C08080808483000", "4448506050484400",
    "4040404040407C00", "446C545444444400", "444464544C444400", "3844444444443800",
    "7844447840404000", "3844444454483400", "7844447844444400", "3844403804443800",
    "7C10101010101000", "4444444444443800", "4444444444281000", "4444445454542800",
    "4444281028444400", "4444442810101000", "7C04081020407C00", "7C60606060607C00",
    "0040201008040000", "7C0C0C0C0C0C7C00", "0000102844000000", "000000000000007C",
]

# Further codes of the video firmware of the Replica 1 that show a shape (the other codes $60-$7F are blank cells): $60 grave accent, $6D one dot,
# $7B-$7E the shapes of { | } ~. They reach the tables because the firmware does not fold lower case onto upper case.
REPLICA1_EXTRA_GLYPHS = {
    0x60: "1008040000000000",
    0x6D: "0000000004000000",
    0x7B: "0408081008080400",
    0x7C: "1010101010101000",
    0x7D: "4020201020204000",
    0x7E: "2850000000000000",
}


def apple1_charset(machine_id):
    """Each machine has its own copy of the character set (same glyphs)."""
    if machine_id == APPLE1:
        return CHARSET
    return dict(CHARSET, id=CHARSET["id"] + 1, code="APPLE1_DISPLAY_REPLICA1", name="Replica 1 display character set", width=6,
                description="64 glyphs of the video firmware of the Replica 1 (ATmega8, Rev C), 5 x 7 dots in cells of 6 x 8 pixels (blank left column), ASCII $20-$5F [28].")


def apple1_glyphs(machine_id):
    cs = apple1_charset(machine_id)
    for k, bm in enumerate(APPLE1_GLYPHS if machine_id == APPLE1 else REPLICA1_GLYPHS):
        code = 0x20 + k
        ch = chr(code)
        yield dict(charset_id=cs["id"], code=code, bitmap=bm, unicode=ch,
                   unicode_name=unicodedata.name(ch), unicode_evidence="INFERRED", name="Space" if code == 0x20 else ch,
                   notes=None)
    if machine_id == REPLICA1:
        for code, bm in REPLICA1_EXTRA_GLYPHS.items():
            ch = chr(code)
            if code == 0x6D:
                # a single dot on the sixth row: no match with a character, left to the owner of the Unicode matches
                yield dict(charset_id=cs["id"], code=code, bitmap=bm, unicode=None, unicode_name=None, unicode_evidence="INFERRED", no_unicode=1,
                           unicode_pua=chr(0xF0077), pua_name="B2B RIGHT MIDDLE DOT", name="Dot",
                           notes="One pixel in the video firmware, in the last column of the glyph; the code $6D is the letter m in ASCII.")
            else:
                yield dict(charset_id=cs["id"], code=code, bitmap=bm, unicode=ch, unicode_name=unicodedata.name(ch),
                           unicode_evidence="INFERRED", name=ch, notes=None)


def replica1_screen_codes(machine_id):
    """Screen codes of the Replica 1 from its video firmware [28]: the firmware keeps 7 bits, bit 7 of the port is the data-available flag."""
    shaped = set(range(0x20, 0x60)) | set(REPLICA1_EXTRA_GLYPHS)
    for code in range(128):
        c = code
        ev = "MANUAL"
        if c == 0x0D:
            yield dict(machine_id=machine_id, code=code, glyph_code=None, hw_interpreted=1, evidence=ev, name="RETURN", notes=None,
                       hw_effect="The video firmware moves the cursor to the beginning of the next line, scrolling at the last line.")
        elif c == 0x01:
            yield dict(machine_id=machine_id, code=code, glyph_code=None, hw_interpreted=1, evidence=ev, name="CLEAR SCREEN", notes=None,
                       hw_effect="The video firmware restarts: it clears the screen and puts the cursor at the top left.")
        elif c == 0x02:
            yield dict(machine_id=machine_id, code=code, glyph_code=None, hw_interpreted=1, evidence=ev, name="HOME", notes=None,
                       hw_effect="The video firmware puts the cursor at the top left; the screen is not cleared.")
        elif c >= 0x20:
            yield dict(machine_id=machine_id, code=code, glyph_code=c if c in shaped else 0x20, evidence=ev, notes=(
                ("No folding of lower case: the cell is blank." if (0x61 <= c <= 0x7A and c != 0x6D) or c == 0x7F else
                 "The video firmware has a shape for this code, not the letter m: one pixel in the rightmost column of the cell (no folding of lower case)." if c == 0x6D else None)))


def apple1_screen_codes(machine_id):
    if machine_id == REPLICA1:
        yield from replica1_screen_codes(machine_id)
        return
    for code in range(128):
        g = glyph_of(code)
        if code == 0x0D:
            yield dict(machine_id=machine_id, code=code, glyph_code=None, hw_interpreted=1,
                       hw_effect="The video terminal moves the cursor to the beginning of the next line.", name="RETURN", notes=None)
        elif g is not None:
            yield dict(machine_id=machine_id, code=code, glyph_code=g,
                       notes=None)


# Keyboard of the Apple II / II plus on the ASCII port of the Replica 1 [24][25]: Table 2 of the Apple II Reference Manual [26] (page 7), read on the images.
# (key, code alone, with CTRL, with SHIFT, with both). The hardware side (matrix, positions) is not stated: no hw_* and no layout.
def _apple2_keys():
    keys = [("SPACE", 0xA0, 0xA0, 0xA0, 0xA0)]
    for d in range(10):
        shifted = 0xA0 + d if d else 0xB0
        keys.append((str(d), 0xB0 + d, 0xB0 + d, shifted, shifted))
    for ch, plain, shifted in ((":", 0xBA, 0xAA), (";", 0xBB, 0xAB), (",", 0xAC, 0xBC), ("-", 0xAD, 0xBD), (".", 0xAE, 0xBE), ("/", 0xAF, 0xBF)):
        keys.append((ch, plain, plain, shifted, shifted))
    for i, ch in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        alone, ctrl = 0xC1 + i, 0x81 + i
        shift, both = alone, ctrl
        if ch == "M":
            shift, both = 0xDD, 0x9D
        elif ch == "N":
            shift, both = 0xDE, 0x9E
        elif ch == "P":
            shift, both = 0xC0, 0x80
        keys.append((ch, alone, ctrl, shift, both))
    for name, code in (("RETURN", 0x8D), ("BACKSPACE", 0x88), ("RETYPE", 0x95), ("ESC", 0x9B)):
        keys.append((name, code, code, code, code))
    return keys


APPLE2_NOTE = ("Keyboard of the Apple II / II plus on the ASCII keyboard port of the Replica 1. [24] [25] [26] p. 7; Tab. 2.")


APPLE2_PHOTO_NOTES = {"G": "BELL is printed above the G on the cap [27].", "N": "The cap shows a circumflex above the N [27].",
                      "P": "The cap shows an at sign above the P [27].", "M": "The cap shows no bracket above the M [27], although SHIFT gives $DD (]) in Table 2.",
                      "0": "The cap shows a slashed zero [27].", "BACKSPACE": "On the photograph [27] the left arrow key (the position given here is inferred from the function).",
                      "RETYPE": "On the photograph [27] the right arrow key (the position is inferred from the function)."}


def replica1_key_rows():
    """(key, modifier, code, notes, instance, is_modifier, is_special) of the Apple II keyboard. A key whose four planes agree has one row."""
    rows = []
    for key, a, c, sh, b in _apple2_keys():
        vals = [a, sh, c, b]                       # order of KEY_STATES: none, SHIFT, CTRL, both
        states = [(None, vals[0])] if len(set(vals)) == 1 else list(zip(KEY_STATES, vals))
        for k, (mod, v) in enumerate(states):
            note = f"ASCII ${v & 0x7F:02X} {ascii_name(v & 0x7F)}."
            if k == 0:
                note = APPLE2_NOTE + " " + note
            if key in APPLE2_PHOTO_NOTES and k == 0:
                note += " " + APPLE2_PHOTO_NOTES[key]
            if key in ("BACKSPACE", "RETYPE") and k == 0:
                note += (" The name is that of the manual's text (the backspace key, the retype key); the caps carry arrows, and the arrow glyphs of the two rows of Table 2 look "
                         "reversed with respect to the text: to check on a photograph of the keyboard.")
            rows.append((key, mod, v | 0x80, note, None, 0, 0))
    rows.append(("CTRL", None, None, APPLE2_NOTE + " Gives no code alone: it changes the codes of the other keys [26].", None, 1, 0))
    rows.append(("SHIFT", None, None, APPLE2_NOTE + " Gives no code alone; two keys [26].", "LEFT", 1, 0))
    rows.append(("SHIFT", None, None, APPLE2_NOTE + " Gives no code alone; two keys [26].", "RIGHT", 1, 0))
    rows.append(("REPT", None, None, APPLE2_NOTE + " Alone it gives again the last code; held with a character key it repeats it about ten times a second [26].", None, 0, 1))
    rows.append(("RESET", None, None, APPLE2_NOTE + " Gives no ASCII code: on the Apple II it is wired to the microprocessor [26]; on the Replica 1 a reset button is on the board [24] "
                 "(whether this key is connected to it is not stated).", None, 0, 1))
    return rows


REPLICA1_KEY_ROWS = replica1_key_rows()

# ---------------------------------------------------------------------
# PS/2 keyboard of the Replica 1: scan code set 2 -> ASCII, as the keyboard encoder (ATmega8515) translates it [28]
# ---------------------------------------------------------------------
# The 256 bytes of the table `chardata` (flash address $200): index = scan code + 1 (below $7C: the carry of the routine is undone),
# or scan code + $80 with Shift. 0 = the key gives nothing.
PS2_CHARDATA = bytes.fromhex(
    "00000000000000000000000000096000000000000051310000005A5341573200"
    "00435844453433000020564654523500004E42484759360000004D4A55373800"
    "002C4B494F303900002E2F4C3B502D00000027005B3D000000000D5D005C0000"
    "00000000000008000031003437000000302E323536381B00002B332D2A2A3900"
    "0000000000001B000000000000097E00000000000051210000005A5341574000"
    "00435844452423000020564654522500004E424847595E0000004D4A55262A00"
    "003C4B494F292800003E3F4C3A505F00000022007B2B000000000D7D007C0000"
    "00000000000008000031003437000000302E323536381B00002B332D2A393900"
)
PS2_EXTENDED = {0x2E: 0x08, 0x34: 0x08, 0x37: 0x02, 0x31: 0x01, 0x36: 0x20, 0x32: 0x0D, 0x38: 0x02, 0x30: 0x10, 0x39: 0x02, 0x33: 0x03}
PS2_LOC = "[28] Ln. 46-175; Ln. 232-382."


def ps2_value(sc, ext, shift, ctrl):
    """Code the keyboard encoder sends (bit 7 = strobe set) for a scan code, or None when it sends nothing [28]."""
    a = sc + 0x80 if shift else sc + 1 - (1 if sc < 0x7C else 0)
    if a >= len(PS2_CHARDATA) or PS2_CHARDATA[a] == 0:
        return None
    v = PS2_CHARDATA[a]
    if ctrl and v >= 0x40:
        v -= 0x40
        if v == 0:
            return None
    if ext:
        v = PS2_EXTENDED.get(v, v)
    return v | 0x80


def _ps2_keys():
    """(label, scan code, extended, instance) of the keys of Scan Code Set 2 of the OSDev table [31] (Print Screen and Pause send several codes and are left out)."""
    keys = []
    for ch, sc in zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", [0x1C, 0x32, 0x21, 0x23, 0x24, 0x2B, 0x34, 0x33, 0x43, 0x3B, 0x42, 0x4B, 0x3A, 0x31, 0x44, 0x4D, 0x15, 0x2D, 0x1B, 0x2C, 0x3C, 0x2A, 0x1D, 0x22, 0x35, 0x1A]):
        keys.append((ch, sc, 0, None))
    for ch, sc in zip("1234567890", [0x16, 0x1E, 0x26, 0x25, 0x2E, 0x36, 0x3D, 0x3E, 0x46, 0x45]):
        keys.append((ch, sc, 0, None))
    for ch, sc in zip("`-=[]\\;',./", [0x0E, 0x4E, 0x55, 0x54, 0x5B, 0x5D, 0x4C, 0x52, 0x41, 0x49, 0x4A]):
        keys.append((ch, sc, 0, None))
    keys += [("ESC", 0x76, 0, None), ("TAB", 0x0D, 0, None), ("CAPS LOCK", 0x58, 0, None), ("SPACE", 0x29, 0, None), ("ENTER", 0x5A, 0, None),
             ("BACKSPACE", 0x66, 0, None), ("NUM LOCK", 0x77, 0, None), ("SCROLL LOCK", 0x7E, 0, None),
             ("SHIFT", 0x12, 0, "LEFT"), ("SHIFT", 0x59, 0, "RIGHT"), ("CTRL", 0x14, 0, "LEFT"), ("CTRL", 0x14, 1, "RIGHT"),
             ("ALT", 0x11, 0, "LEFT"), ("ALT", 0x11, 1, "RIGHT"), ("GUI", 0x1F, 1, "LEFT"), ("GUI", 0x27, 1, "RIGHT"), ("APPS", 0x2F, 1, None)]
    for n, sc in enumerate([0x05, 0x06, 0x04, 0x0C, 0x03, 0x0B, 0x83, 0x0A, 0x01, 0x09, 0x78, 0x07], start=1):
        keys.append((f"F{n}", sc, 0, None))
    for ch, sc in zip("0123456789", [0x70, 0x69, 0x72, 0x7A, 0x6B, 0x73, 0x74, 0x6C, 0x75, 0x7D]):
        keys.append((f"KEYPAD {ch}", sc, 0, None))
    keys += [("KEYPAD .", 0x71, 0, None), ("KEYPAD +", 0x79, 0, None), ("KEYPAD -", 0x7B, 0, None), ("KEYPAD *", 0x7C, 0, None),
             ("KEYPAD /", 0x4A, 1, None), ("KEYPAD ENTER", 0x5A, 1, None), ("INSERT", 0x70, 1, None), ("HOME", 0x6C, 1, None), ("PAGE UP", 0x7D, 1, None),
             ("DELETE", 0x71, 1, None), ("END", 0x69, 1, None), ("PAGE DOWN", 0x7A, 1, None), ("UP", 0x75, 1, None), ("LEFT", 0x6B, 1, None),
             ("DOWN", 0x72, 1, None), ("RIGHT", 0x74, 1, None)]
    return keys


def ps2_key_rows():
    """(key, modifier, code, hw_code, note, instance, is_modifier, is_special) of the PS/2 keyboard of the Replica 1."""
    rows = []
    for key, sc, ext, inst in _ps2_keys():
        hw = (0xE000 | sc) if ext else sc
        name = f"PS/2 set 2 scan code ${hw:02X}" if not ext else f"PS/2 set 2 scan code E0 {sc:02X}"
        first = f"{name} [31]. The code is the one of the table of the keyboard encoder. {PS2_LOC}"
        if key in ("SHIFT", "CTRL"):
            rows.append((key, None, None, hw, f"{name} [31]. Gives no code alone: the keyboard encoder uses it as a modifier. {PS2_LOC}", inst, 1, 0))
            continue
        vals = [ps2_value(sc, ext, False, False), ps2_value(sc, ext, True, False), ps2_value(sc, ext, False, True), ps2_value(sc, ext, True, True)]
        if all(v is None for v in vals):
            rows.append((key, None, None, hw, f"{name} [31]. The keyboard encoder sends nothing for this key, with or without SHIFT and CTRL. {PS2_LOC}", inst, 0, 1))
            continue
        present = [(mod, v) for mod, v in zip(KEY_STATES, vals) if v is not None]
        if len(set(vals)) == 1:
            present = [(None, vals[0])]
        for k, (mod, v) in enumerate(present):
            note = first if k == 0 else None
            if note is not None:
                note += f" ASCII ${v & 0x7F:02X} {ascii_name(v & 0x7F)}."
            rows.append((key, mod, v, hw, note, inst, 0, 0))
    return rows


# Generic scheme of a PC keyboard (ANSI, 104 keys without Print Screen and Pause): drawn by the project from the usual geometry, not from a source or a photograph
# (user decision 2026-12-28: a generic layout). x to the right, y downwards, in units of one key (quarter steps).
# Generic ANSI scheme (104 keys without Print Screen and Pause): positions proposed by the chat "Interfaccia" (message 2026-12-28 18:45), usual geometry, not read on a source
PS2_LAYOUT = {
    ('ESC', None): (0, 0, None),
    ('F1', None): (2, 0, None),
    ('F2', None): (3, 0, None),
    ('F3', None): (4, 0, None),
    ('F4', None): (5, 0, None),
    ('F5', None): (6.5, 0, None),
    ('F6', None): (7.5, 0, None),
    ('F7', None): (8.5, 0, None),
    ('F8', None): (9.5, 0, None),
    ('F9', None): (11, 0, None),
    ('F10', None): (12, 0, None),
    ('F11', None): (13, 0, None),
    ('F12', None): (14, 0, None),
    ('SCROLL LOCK', None): (15.5, 0, None),
    ('`', None): (0, 1.5, None),
    ('1', None): (1, 1.5, None),
    ('2', None): (2, 1.5, None),
    ('3', None): (3, 1.5, None),
    ('4', None): (4, 1.5, None),
    ('5', None): (5, 1.5, None),
    ('6', None): (6, 1.5, None),
    ('7', None): (7, 1.5, None),
    ('8', None): (8, 1.5, None),
    ('9', None): (9, 1.5, None),
    ('0', None): (10, 1.5, None),
    ('-', None): (11, 1.5, None),
    ('=', None): (12, 1.5, None),
    ('BACKSPACE', None): (13, 1.5, 2),
    ('INSERT', None): (15, 1.5, None),
    ('HOME', None): (16, 1.5, None),
    ('PAGE UP', None): (17, 1.5, None),
    ('NUM LOCK', None): (18.5, 1.5, None),
    ('KEYPAD /', None): (19.5, 1.5, None),
    ('KEYPAD *', None): (20.5, 1.5, None),
    ('KEYPAD -', None): (21.5, 1.5, None),
    ('TAB', None): (0, 2.5, 1.5),
    ('Q', None): (1.5, 2.5, None),
    ('W', None): (2.5, 2.5, None),
    ('E', None): (3.5, 2.5, None),
    ('R', None): (4.5, 2.5, None),
    ('T', None): (5.5, 2.5, None),
    ('Y', None): (6.5, 2.5, None),
    ('U', None): (7.5, 2.5, None),
    ('I', None): (8.5, 2.5, None),
    ('O', None): (9.5, 2.5, None),
    ('P', None): (10.5, 2.5, None),
    ('[', None): (11.5, 2.5, None),
    (']', None): (12.5, 2.5, None),
    ('\\', None): (13.5, 2.5, 1.5),
    ('DELETE', None): (15, 2.5, None),
    ('END', None): (16, 2.5, None),
    ('PAGE DOWN', None): (17, 2.5, None),
    ('KEYPAD 7', None): (18.5, 2.5, None),
    ('KEYPAD 8', None): (19.5, 2.5, None),
    ('KEYPAD 9', None): (20.5, 2.5, None),
    ('KEYPAD +', None): (21.5, 2.5, None),
    ('CAPS LOCK', None): (0, 3.5, 1.75),
    ('A', None): (1.75, 3.5, None),
    ('S', None): (2.75, 3.5, None),
    ('D', None): (3.75, 3.5, None),
    ('F', None): (4.75, 3.5, None),
    ('G', None): (5.75, 3.5, None),
    ('H', None): (6.75, 3.5, None),
    ('J', None): (7.75, 3.5, None),
    ('K', None): (8.75, 3.5, None),
    ('L', None): (9.75, 3.5, None),
    (';', None): (10.75, 3.5, None),
    ("'", None): (11.75, 3.5, None),
    ('ENTER', None): (12.75, 3.5, 2.25),
    ('KEYPAD 4', None): (18.5, 3.5, None),
    ('KEYPAD 5', None): (19.5, 3.5, None),
    ('KEYPAD 6', None): (20.5, 3.5, None),
    ('SHIFT', 'LEFT'): (0, 4.5, 2.25),
    ('Z', None): (2.25, 4.5, None),
    ('X', None): (3.25, 4.5, None),
    ('C', None): (4.25, 4.5, None),
    ('V', None): (5.25, 4.5, None),
    ('B', None): (6.25, 4.5, None),
    ('N', None): (7.25, 4.5, None),
    ('M', None): (8.25, 4.5, None),
    (',', None): (9.25, 4.5, None),
    ('.', None): (10.25, 4.5, None),
    ('/', None): (11.25, 4.5, None),
    ('SHIFT', 'RIGHT'): (12.25, 4.5, 2.75),
    ('UP', None): (16, 4.5, None),
    ('KEYPAD 1', None): (18.5, 4.5, None),
    ('KEYPAD 2', None): (19.5, 4.5, None),
    ('KEYPAD 3', None): (20.5, 4.5, None),
    ('KEYPAD ENTER', None): (21.5, 4.5, None),
    ('CTRL', 'LEFT'): (0, 5.5, 1.25),
    ('GUI', 'LEFT'): (1.25, 5.5, 1.25),
    ('ALT', 'LEFT'): (2.5, 5.5, 1.25),
    ('SPACE', None): (3.75, 5.5, 6.25),
    ('ALT', 'RIGHT'): (10, 5.5, 1.25),
    ('GUI', 'RIGHT'): (11.25, 5.5, 1.25),
    ('APPS', None): (12.5, 5.5, 1.25),
    ('CTRL', 'RIGHT'): (13.75, 5.5, 1.25),
    ('LEFT', None): (15, 5.5, None),
    ('DOWN', None): (16, 5.5, None),
    ('RIGHT', None): (17, 5.5, None),
    ('KEYPAD 0', None): (18.5, 5.5, 2),
    ('KEYPAD .', None): (20.5, 5.5, None),
}
PS2_KEY_ROWS = ps2_key_rows()

# Scheme of the Apple II keyboard (key_code.layout_*), read on the photograph [27]: pitch of one key, quarter steps like the Apple-1; the rows are staggered by 0.5 (digits),
# 0 (ESC), 0.25 (CTRL) and 0.25 (SHIFT row, letters at 1.75). The sizes of the caps are measured on the photograph (RETURN and the two SHIFT 1.5, the space bar 8). The POWER lamp is not a key.
APPLE2_LAYOUT = {}
for _k, _n in enumerate("1234567890:-"):
    APPLE2_LAYOUT[_n] = (0.5 + _k, 0)
APPLE2_LAYOUT["RESET"] = (12.5, 0)
for _k, _n in enumerate(["ESC", "Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P", "REPT"]):
    APPLE2_LAYOUT[_n] = (_k, 1)
APPLE2_LAYOUT["RETURN"] = (12, 1, 1.5)
for _k, _n in enumerate(["CTRL", "A", "S", "D", "F", "G", "H", "J", "K", "L", ";", "BACKSPACE", "RETYPE"]):
    APPLE2_LAYOUT[_n] = (0.25 + _k, 2)
for _k, _n in enumerate("ZXCVBNM,./"):
    APPLE2_LAYOUT[_n] = (1.75 + _k, 3)
APPLE2_LAYOUT["SPACE"] = (2.75, 4, 8)
APPLE2_SHIFT_LAYOUT = {"LEFT": (0.25, 3, 1.5), "RIGHT": (11.75, 3, 1.5)}



def keyboard_codes():
    """code -> list of "KEY" / "MODIFIER + KEY" that give it on the Datanetics Rev B (from KEY_ROWS, bit 7 always set)."""
    keys = {}
    for key, mod, code, _note, _x, _y, _m in KEY_ROWS:
        if code is not None and not key.startswith("("):
            keys.setdefault(code, []).append(key if mod is None else f"{mod} + {key}")
    return keys


def apple1_character_codes():
    """The 256 codes. The law code -> screen is made by the video terminal and by the monitor (ignore bit 7, bit 5 above $5F, carriage
    return): the rows belong to the firmware WozMon, one for both machines. The codes that BASIC itself interprets ($84, $9B, $DF) are
    rows of the dialect. The standard names of the control codes come from the table ascii_control, on code & $7F. The keys that give a
    code are derived from key_code, not written here."""
    key_names = keyboard_codes()
    for code in range(256):
        r = dict(code=code, evidence="INFERRED")
        if code in (0x84, 0x9B, 0xDF):
            r["layer_id"] = L_C
        else:
            r["firmware_id"] = ID + 1
        if code in (0x0D, 0x8D):
            r.update(kind="CONTROL", action="Moves the cursor to the beginning of the next line", screen_code=code & 0x7F)
            if code == 0x8D:
                r["name"] = "RETURN"   # the keycap
        elif code == 0x84:
            r.update(kind="CONTROL", action="BASIC: ends AUTO (listings [3])")
        elif code == 0x9B:
            r.update(kind="CONTROL", name="ESC", action="BASIC: cancels the line being typed (listings [3])")
        elif glyph_of(code) is not None:
            r.update(kind="PRINTABLE", screen_code=code & 0x7F)
            if code == 0x7F:
                r.update(name="_", notes="ASCII RUBOUT. The display prints the underscore, as for $FF; the POM1 screenshot [11] shows nothing for this code, which comes from the emulator [29].")
            elif code == 0xFF:
                r.update(name="_", notes="The code the RUBOUT key gives; the display prints the same underscore as for $7F.")
            elif code == 0xDF:
                # The manual shows it as the underscore, but BASIC and the monitor run it as the backspace: the kind follows the code.
                r.pop("screen_code", None)
                r.update(kind="CONTROL", name="BACKSPACE", action="Backspace: erases the last character typed (BASIC and the monitor)",
                         notes="The name is the label of the monitor routine in the listing of the operation manual [2] (BACKSPACE); the comment of the "
                               "monitor source says that Woz treated the underscore as a backspace. The display prints an underscore for it "
                               "(screen code $5F), but BASIC and the monitor do not store it.")
        else:
            r.update(kind="UNUSED", unused_behaviour="NOTHING")
        if 0x80 <= code <= 0x9F:
            # Names (user rule 2026-12-24): a code with no glyph is named after the key that gives it: the keycap when it has one (RETURN, ESC,
            # LINE FEED), else CTRL (or SHIFT + CTRL) + the key. The codes 0-31 have no name (the site shows the ASCII abbreviation); the
            # keys "to fit" and the codes no key gives ($9C, $9F) stay without a name.
            names = [k for k in key_names.get(code, []) if "(to fit)" not in k]
            if names:
                r["name"] = names[0]
            if code == 0x9F:
                r["name"] = "SHIFT + CTRL + Underscore"   # the key to fit at X4/Y3 (user decision 2026-12-24)
        yield r


# ---------------------------------------------------------------------
# Firmware and procedures
# ---------------------------------------------------------------------
# The monitor ROM is the same on the Apple-1 and on the Replica 1 (statement of the editor [17]): a hardware module of kind ROM,
# built in on both machines; the firmware of the monitor belongs to the module, so it is written once.
MONITOR_ROM = ID + 950
HARDWARE_MODULES = [
    dict(id=MONITOR_ROM, code="APPLE1_MONITOR_ROM", name="Apple-1 Monitor ROM", kind="ROM",
         description="The 256-byte ROM with the resident monitor (WozMon) of the Apple-1 [2], carried unchanged by the Replica 1.",
         evidence="MANUAL", source_id=SRC_OPMAN,
         notes="That the Replica 1 carries the same monitor is a statement of the editor [17], not read by Claude."),
]
MACHINE_MODULES = [
    (APPLE1, MONITOR_ROM, "BUILT_IN", None),
    (REPLICA1, MONITOR_ROM, "BUILT_IN", "Same firmware as the Apple-1 (statement of the editor [17])."),
]
FIRMWARE = [
    dict(id=ID + 1, machine=None, module=MONITOR_ROM, code="APPLE1_WOZ_MONITOR", name="System Monitor (WozMon)", kind="MONITOR",
         rom_range="$FF00-$FFFF (WozMon, the resident monitor)", parse_mode="IMMEDIATE",
         error_effect="Stops the line: prints a backslash and a carriage return (the prompt). The commands recognized before "
                      "the error have already been executed and the two addresses are unchanged.",
         prompt="a backslash and a carriage return", input_buffer_size=128,
         overflow_effect="When the line reaches 128 characters it is aborted, as for an error (backslash and carriage return).",
         description="The resident monitor of the Apple-1 [2]: the [[RESET]] key enters it. From it you examine and change "
                     "memory, run programs, start BASIC and start the cassette interface firmware.",
         state_description="A command that reads, writes or runs memory needs an address, and you do not have to type it every time. "
                           "Typing an address *opens* that location; a command that follows without an address acts on the open "
                           "location: `.` shows bytes starting from it, `:` stores bytes starting from it, `R` runs the program "
                           "stored there. The monitor keeps two open locations, one for examining and running and one for storing. "
                           "They are equal right after an address is typed and move apart later: `.` moves the first to the last "
                           "byte shown, `:` moves the second past the last byte stored.",
         notes="The resident monitor of the Apple-1 [2]: the [[RESET]] key enters it. BASIC is started from it (`E000R`, or `E2B3R` to "
               "keep the program) and programs are saved and loaded with the cassette firmware that it starts (`C100R`) [1] pp. 1-2. "
               "A line is typed first and analyzed after [[RETURN]], from left to right; each command is executed as soon as it is "
               "recognized, without checking the rest of the line. The characters of the line are numbers (digits 0-9 and A-F, "
               "ended by any other character) and three reserved characters: `.`, `:` and `R`; the codes it ignores are in "
               "the table of ignored codes. Of a number only the last four digits typed count for an address and the last two "
               "for a byte. Any other character, or a `.` `:` `R` without what it needs, is an error. The grammar is a "
               "state machine (from the listing and an emulator run [14]): a number is an examination in the normal "
               "mode, the end of a range after `.`, and a byte after `:`; the monitor keeps an examine/run address and a store "
               "address between lines, and the mode within a line."),
    dict(id=ID + 2, machine=APPLE1, module=None, code="APPLE1_ACI", name="Cassette Interface (ACI) Firmware", kind="LOADER",
         rom_range="$C100-$C1FF (ACI, the cassette interface PROM)", parse_mode="IMMEDIATE",
         error_effect="A bad command cancels the rest of the line and prints the asterisk prompt again; the commands run before "
                      "it stay run.",
         prompt="an asterisk and a carriage return", input_buffer_size=256,
         overflow_effect="Not checked: more than 256 characters overwrite the start of the line.",
         description="The firmware of the cassette interface board [15], in a 256-byte PROM: it saves ranges of memory to a "
                     "cassette tape and loads them back. The monitor starts it.",
         notes="The 256-byte PROM of the cassette interface board [15]. It is started from the monitor with `C100R` and has its "
               "own command line, not the one of the monitor. The commands are `start.endR` and `start.endW`, which "
               "can be chained on one line and are run in order; [[RETURN]] ends the line and the control goes back to the "
               "monitor (backslash prompt). Format of the tape: a header of about 10 seconds (8192 half-cycle pairs and a "
               "sync bit), then the bytes from the low to the high address, most significant bit first; a 0 bit is about 2050 "
               "Hz and a 1 bit about 1034 Hz at an effective clock of 980 kHz [15]. There is no name, no check sum and no "
               "error message."),
]
FIRMWARE_COMMANDS = [
    # firmware, position, name, syntax, action, coverage, description, evidence, source, page
    (ID + 1, 1, "Examine a location", "address", None, "FULL",
     "In the normal mode, prints a line with the address and the byte stored there; the address becomes both the examine/run "
     "address and the store address. Example: `300` shows `0300: 00`. After a `.` the number is the end of a range (see "
     "`.address`), after a `:` it is a byte.", "INFERRED", SRC_WOZ, None),
    (ID + 1, 2, "Show up to an address", ".address", None, "FULL",
     "Prints the bytes that follow the examine/run address, up to the address typed, eight to a line, each line starting with "
     "its address (a new line is started at every address that is a multiple of 8); that address becomes the last byte shown. "
     "If the address is not greater than the examine/run address nothing more is shown. `300.310` is `300` (it shows $0300) "
     "followed by `.310` (it shows $0301-$0310); after it, `.320` shows $0311-$0320. The store address is not changed.",
     "INFERRED", SRC_WOZ, None),
    (ID + 1, 3, "Store bytes", ":byte [byte]...", None, "FULL",
     "Stores the numbers that follow, up to the end of the line (or a `.`, `:` or `R`), at the store address and the ones "
     "after it, one byte each: only the last two digits count, and a number that looks like an address is a byte too. The store "
     "address becomes the address after the last byte written; the examine/run address is not changed. Examples: `300: A9` is "
     "`300` (it shows the byte that was there) followed by `: A9`, which stores $A9 in $0300; then `: 01 02 03` stores "
     "$01 $02 $03 in $0301-$0303; then `: 010203` stores $03 in $0304; `300: 01 02 400: 03` stores 01 02 00 03 in $0300-$0303. "
     "The test program of [2] is entered this way.", "INFERRED", SRC_WOZ, None),
    (ID + 1, 4, "Run", "R", None, "FULL",
     "Runs the program at the examine/run address (the last address typed alone or before a `:`, or the end of the last range "
     "shown). `300R` is `300` (it shows the byte there) followed by `R`. `E000R` starts BASIC with a clean program; `E2B3R` "
     "re-enters BASIC without losing the program (for instance after pressing [[RESET]] by mistake); `C100R` starts the cassette "
     "firmware [1] pp. 1-2. `FF00R` restarts the monitor.", "MANUAL", SRC_MANUAL, "1"),
    (ID + 1, 5, "Line", "line", None, "FULL",
     "What is typed before [[RETURN]]: any number of the four commands, one after the other. The commands are executed as they "
     "are recognized; an error stops the line. The ignored codes are not part of the grammar.", "INFERRED", SRC_WOZ, None),
    (ID + 2, 1, "Read a range from tape", "start.endR", "TAPE_MEMORY_LOAD", "PARTIAL",
     "Reads a memory range, not a named program: the line is entered (nothing happens before [[RETURN]]), the tape is played, "
     "and the interface waits for the header of the tape. `E000.EFFFR` loads BASIC in about 30 seconds; a BASIC program is "
     "read with `4A.00FFR 800.FFFR` [1] p. 2.", "MANUAL", SRC_MANUAL, "1"),
    (ID + 2, 2, "Write a range to tape", "start.endW", "TAPE_MEMORY_SAVE", "PARTIAL",
     "Writes a memory range: start the recording, then press [[RETURN]]. A backslash is printed when finished (the control is back "
     "in the monitor). `E000.EFFFW` copies BASIC; a BASIC program is written with `4A.00FFW 800.FFFW` [1] p. 2.",
     "MANUAL", SRC_MANUAL, "2"),
    (ID + 2, 3, "Line", "line", None, "FULL",
     "What is typed before [[RETURN]]: any number of reads and writes, one after the other, run in order as soon as each is "
     "recognized: `4A.00FFR 800.FFFR` reads two ranges. The space is the only ignored code (the comma is an error). [[ESC]] cancels "
     "the line and [[RETURN]] ends it and returns to the monitor.", "INFERRED", SRC_ACI, None),
]

# Parameter kinds of the firmware (not of a dialect): number typed in hexadecimal without a mark, only the last digits count.
FW_PARAMETER_KINDS = [
    # id, firmware, code, name, digits_kept, notes
    (ID + 901, ID + 1, "ADDRESS", "Address (monitor)", 4, "Unsigned 16-bit integer literal, hexadecimal, no mark; only the last four digits typed count."),
    (ID + 902, ID + 1, "BYTE", "Byte (monitor)", 2, "Unsigned 8-bit integer literal, hexadecimal, no mark; only the last two digits typed count."),
    (ID + 903, ID + 2, "ADDRESS", "Address (cassette interface)", 4, "Unsigned 16-bit integer literal, hexadecimal, no mark; only the last four digits typed count."),
]
FW_IGNORED = [
    (ID + 1, 0x20, 0x2D, "Every code below `.`: the space and `! \" # $ % & ' ( ) * + , -`. They separate two numbers."),
    (ID + 2, 0x20, 0x20, "Only the space; any other character that is not a digit, `.`, `R`, `W` or [[RETURN]] is a bad command."),
]
FW_KEYS = [
    (ID + 1, 0xDF, "Erases the previous character (the underscore stays on the screen: RUM_N means RUN); erasing more than "
                   "typed cancels the line and prints the prompt again."),
    (ID + 1, 0x9B, "Cancels the line: prints a backslash and a carriage return."),
    (ID + 1, 0x8D, "Ends the line and executes it."),
    (ID + 2, 0x9B, "Cancels the line and prints the asterisk prompt again."),
    (ID + 2, 0x8D, "Ends the line: the commands on it are run and the control returns to the monitor."),
]
FW_STATES = [
    # firmware, code, name, description, lifetime, initial value
    (ID + 1, "EXAMINE_ADDRESS", "Examine/run address", "Where `.address` goes on from and what `R` runs (zero-page $24-$25).",
     "PERSISTENT", "not initialized"),
    (ID + 1, "STORE_ADDRESS", "Store address", "Where `:` writes the next byte (zero-page $26-$27).", "PERSISTENT",
     "not initialized"),
    (ID + 1, "MODE", "Mode of the line", "Normal, after `.` (the next number ends a range) or after `:` (the numbers are bytes).",
     "LINE", "normal at the start of every line"),
]
FW_COMMAND_STATES = [
    # (firmware, position), state code, access, effect
    ((ID + 1, 1), "MODE", "READS", "Only in the normal mode a number is an examination."),
    ((ID + 1, 1), "EXAMINE_ADDRESS", "WRITES", "Becomes the address typed."),
    ((ID + 1, 1), "STORE_ADDRESS", "WRITES", "Becomes the address typed."),
    ((ID + 1, 2), "MODE", "WRITES", "Dot mode until the range has been shown."),
    ((ID + 1, 2), "EXAMINE_ADDRESS", "READS_WRITES", "Where it starts from; becomes the last byte shown."),
    ((ID + 1, 3), "MODE", "WRITES", "Colon mode up to the end of the line or a `.` `:`."),
    ((ID + 1, 3), "STORE_ADDRESS", "READS_WRITES", "Where it starts; becomes the address after the last byte written."),
    ((ID + 1, 4), "EXAMINE_ADDRESS", "READS", "The address of the program to run."),
]
# Syntax trees of the commands. Node: kind, children, text (LITERAL), name+pkind (PARAMETER), cmd (COMMAND), min/max, notes.
def _n(kind, *children, **kw):
    return dict(kind=kind, children=list(children), **kw)


FW_TREES = {
    (ID + 1, 1): ([("address", "ADDRESS", "An address, in hexadecimal.")],
                  _n("SEQUENCE", _n("PARAMETER", name="address", pkind="ADDRESS"))),
    (ID + 1, 2): ([("address", "ADDRESS", "The last address to show.")],
                  _n("SEQUENCE", _n("LITERAL", text="."), _n("PARAMETER", name="address", pkind="ADDRESS"))),
    (ID + 1, 3): ([("byte", "BYTE", "A byte, in hexadecimal.")],
                  _n("SEQUENCE", _n("LITERAL", text=":"),
                     _n("REPEAT", _n("PARAMETER", name="byte", pkind="BYTE"), min_occ=1, max_occ=None,
                        notes="Greedy: every number up to the end of the line, or a `.` or `:`, is a byte even if it looks "
                              "like an address (`300: 01 02 400: 03` stores 01 02 00 03)."))),
    (ID + 1, 4): ([], _n("SEQUENCE", _n("LITERAL", text="R"))),
    (ID + 1, 5): ([], _n("REPEAT", _n("CHOICE", _n("COMMAND", cmd=(ID + 1, 1)), _n("COMMAND", cmd=(ID + 1, 2)),
                                      _n("COMMAND", cmd=(ID + 1, 3)), _n("COMMAND", cmd=(ID + 1, 4))),
                         min_occ=0, max_occ=None,
                         notes="A number alone is an examination, `300.310` is two commands (`300` and `.310`) and `300R` "
                               "is two (`300` and `R`). The codes in firmware_ignored_code may come between any two items.")),
    (ID + 2, 1): ([("start", "ADDRESS", "The first address."), ("end", "ADDRESS", "The last address, included.")],
                  _n("SEQUENCE", _n("PARAMETER", name="start", pkind="ADDRESS"), _n("LITERAL", text="."),
                     _n("PARAMETER", name="end", pkind="ADDRESS"), _n("LITERAL", text="R"))),
    (ID + 2, 2): ([("start", "ADDRESS", "The first address."), ("end", "ADDRESS", "The last address, included.")],
                  _n("SEQUENCE", _n("PARAMETER", name="start", pkind="ADDRESS"), _n("LITERAL", text="."),
                     _n("PARAMETER", name="end", pkind="ADDRESS"), _n("LITERAL", text="W"))),
    (ID + 2, 3): ([], _n("REPEAT", _n("CHOICE", _n("COMMAND", cmd=(ID + 2, 1)), _n("COMMAND", cmd=(ID + 2, 2))),
                         min_occ=0, max_occ=None)),
}
PROCEDURES = [
    # code, name, dialect, machine, detail, description, source, page, steps [(kind, text, fw (firmware, position), entry, expected)], actions
    dict(code="APPLE1_LOAD_BASIC", name="Load BASIC from tape", machine=APPLE1, source=SRC_MANUAL, page="1",
         description="BASIC is read from a cassette into $E000-$EFFF in about 30 seconds [1] p. 1: press [[CLEAR SCREEN]] and [[RESET]], "
                     "put the tape in, then:",
         steps=[("FIRMWARE", "C100R", (ID + 1, 4), None, "It starts the ACI firmware."),
                ("FIRMWARE", "E000.EFFFR (do not press [[RETURN]] yet)", (ID + 2, 1), None, None),
                ("KEYS", "Start the tape, then press [[RETURN]]. A backslash is printed when BASIC is loaded.", None, None, "\\ (the backslash shows that the control is back in the WozMon)"),
                ("FIRMWARE", "E000R", (ID + 1, 4), None, "> (the BASIC prompt)")], actions=[]),
    dict(code="APPLE1_SAVE_BASIC", name="Copy BASIC to another tape", machine=APPLE1, source=SRC_MANUAL, page="2",
         description="[1] p. 2: exit BASIC with RESET, then:",
         steps=[("FIRMWARE", "C100R", (ID + 1, 4), None, "It starts the ACI firmware."),
                ("FIRMWARE", "E000.EFFFW (do not press [[RETURN]] yet)", (ID + 2, 2), None, None),
                ("KEYS", "Start the recording, then press [[RETURN]]. A backslash is printed when finished.", None, None, "\\ (back in the WozMon)")],
         actions=[]),
    dict(code="APPLE1_SAVE_PROGRAM", name="Save a BASIC program on tape", machine=APPLE1, source=SRC_MANUAL, page="2",
         description="[1] p. 2: BASIC has no SAVE. The program lies between LOMEM-related pointers: the zero page range 4A-FF "
                     "holds the BASIC pointers and 0800-0FFF the program and variables. Exit BASIC with RESET, then:",
         steps=[("FIRMWARE", "C100R", (ID + 1, 4), None, "It starts the ACI firmware."),
                ("FIRMWARE", "4A.00FFW 800.FFFW (do not press [[RETURN]] yet)", (ID + 2, 2), None, None),
                ("KEYS", "Start the recording, then press [[RETURN]]. A backslash is printed when finished.", None, None, "\\ (back in the WozMon)"),
                ("FIRMWARE", "E2B3R", (ID + 1, 4), None, "> (back in BASIC, the program is kept)")],
         actions=[("TAPE_MEMORY_SAVE", "FULL", "the whole program and its variables")]),
    dict(code="APPLE1_LOAD_PROGRAM", name="Load a BASIC program from tape", machine=APPLE1, source=SRC_MANUAL, page="2",
         description="The same as saving, with R in place of each W and the tape playing; it can be done before loading BASIC "
                     "or later, by exiting BASIC, loading and re-entering it at E2B3 [1] p. 2.",
         steps=[("FIRMWARE", "C100R", (ID + 1, 4), None, "It starts the ACI firmware."),
                ("FIRMWARE", "4A.00FFR 800.FFFR (do not press [[RETURN]] yet)", (ID + 2, 1), None, None),
                ("KEYS", "Start the tape, then press [[RETURN]]. A backslash is printed when finished.", None, None, "\\ (back in the WozMon)"),
                ("FIRMWARE", "E2B3R", (ID + 1, 4), None, "> (the program is loaded)")],
         actions=[("TAPE_MEMORY_LOAD", "FULL", "the whole program and its variables")]),
    dict(code="APPLE1_REENTER_BASIC", name="Re-enter BASIC without losing the program", machine=APPLE1, source=SRC_MANUAL, page="1",
         description="After hitting RESET by mistake: enter BASIC at E2B3 instead of E000, which clears any previous program [1] p. 1.",
         steps=[("FIRMWARE", "E2B3R", (ID + 1, 4), None, "> (the prompt: the program is intact)")], actions=[]),
    dict(code="APPLE1_CALL_MONITOR", name="Enter the monitor from BASIC", machine=APPLE1, source=SRC_EDITOR, page=None,
         description="From BASIC, `CALL -256` invokes the system monitor (WozMon) [18]: the negative address counts from the top "
                     "of memory [1] p. 13, and -256 is $FF00, where the monitor starts. It works in every version of the "
                     "BASIC (C, D, Huston, Nelson).",
         steps=[("BASIC", "CALL -256", None, ("CALL", "STATEMENT"), "\\ (the monitor prompt)")],
         actions=[("SYS_MONITOR", "FULL", "CALL -256 jumps to the monitor")], verified=1),
    dict(code="REPLICA1_CALL_MONITOR", name="Enter the monitor from BASIC", machine=REPLICA1, source=SRC_EDITOR, page=None,
         description="Same as on the Apple-1: from BASIC, `CALL -256` invokes the system monitor (WozMon) [18], which is the "
                     "same firmware [17].",
         steps=[("BASIC", "CALL -256", None, ("CALL", "STATEMENT"), "\\ (the monitor prompt)")],
         actions=[("SYS_MONITOR", "FULL", "CALL -256 jumps to the monitor")], verified=1),
    dict(code="APPLE1_CONCAT_STRINGS", name="Join two strings", machine=APPLE1, source=SRC_MANUAL, page="8",
         description="There is no concatenation operator: the characters of A$ are assigned to the positions that follow the "
                     "last character of B$ [1] p. 8. B$ must have room for both.",
         steps=[("BASIC", "B$(LEN(B$)+1) = A$", None, ("LET", "STATEMENT"), None)],
         actions=[("STR_CONCAT", "FULL", "B$ receives the characters of A$ after its own")]),
    dict(code="APPLE1_CONTINUE", name="Resume an interrupted program", machine=APPLE1, source=SRC_MANUAL, page="3",
         description="A running program can be interrupted by pressing any key, but only at the end of a line: BASIC prints "
                     "STOPPED AT X. Variables can be examined or changed with immediate commands; to resume, type GOTO X "
                     "(RUN would clear the variables) [1] p. 3.",
         steps=[("BASIC", "GOTO X", None, ("GOTO", "STATEMENT"), "execution goes on at line X, variables kept")],
         actions=[("FLOW_CONTINUE", "FULL", None)]),
    dict(code="APPLE1_READ_KEY", name="Read a key without waiting", machine=APPLE1, source=SRC_EDITOR, page=None,
         description="The BASIC has no INKEY$: the keyboard port of the PIA is read directly, as the monitor does [14]. $D011 is -12271 and $D010 is -12272 "
                     "(negative addresses count from the top of memory [1] p. 13). Bit 7 of $D011 is set when a key is waiting; the other bits are control "
                     "bits of the PIA (the monitor writes $A7 to it), so the value is tested with `> 127`, never against zero. As on the Apple II, where "
                     "`PEEK(-16384)` is above 127 when a key was pressed, the code is kept as it is read, with bit 7 set: 193 for A, 141 for [[RETURN]], "
                     "and 0 means no key (user decision, 2026-12-24; the Integer BASIC of the Apple II is not in the encyclopedia yet and its behaviour is to be checked). "
                     "Difference from the Apple II: there the program clears the strobe with `POKE -16368,0`; here reading $D010 clears the flag. "
                     "The key [[CTRL]] + [[SHIFT]] + [[P]] gives 128, so it is told from `no key`. Tried on our emulator only.",
         steps=[("BASIC", "K = 0", None, ("LET", "STATEMENT"), "0 means no key"),
                ("BASIC", "IF PEEK(-12271) > 127 THEN K = PEEK(-12272)", None, ("IF...THEN", "STATEMENT"),
                 "K is the code of the key with bit 7 set (128 to 255) if one was waiting, 0 if not; the key is consumed")],
         actions=[("IO_KEY", "FULL", "the program goes on when no key was pressed")]),
    dict(code="APPLE1_PRINT_CODE", name="Print a character from its code", machine=APPLE1, source=SRC_EDITOR, page=None,
         description="The BASIC has no CHR$: the code is written to the display port of the PIA, $D012 = -12270. Bit 7 of the port is 1 while the display "
                     "is busy: the monitor routine ECHO waits for it to be 0 before writing [14]. As on the Apple II, where a character in NORMAL mode "
                     "has the code of its ASCII plus 128, the code is written with bit 7 set: 193 prints A, 141 goes to the next line (user decision, 2026-12-24). "
                     "The display of the Apple I ignores bit 7, so 65 and 193 print the same A; the codes with bit 7 set are those that the keyboard gives, "
                     "and the value read by the procedure Read a key without waiting can be written back as it is. Tried on our emulator only; the wait cannot be shown there, "
                     "the display is always ready.",
         steps=[("BASIC", "IF PEEK(-12270) > 127 THEN GOTO the same line", None, ("IF...THEN", "STATEMENT"),
                 "the program goes on when the display is ready (bit 7 = 0)"),
                ("BASIC", "POKE -12270, C", None, ("POKE", "STATEMENT"), "the character of code C (128 to 255, e.g. 193) is printed")],
         actions=[("STR_CHR", "PARTIAL", "the character is printed, it cannot be stored in a string"),
                  ("IO_PRINT", "PARTIAL", "one character from its code")]),
]

# ---------------------------------------------------------------------
# What each layer adds
# ---------------------------------------------------------------------
def _layer(layer, base, **kw):
    d = dict(layer=layer, base=base, character_codes=[], data_types=[], variable_kinds=[], parameter_kinds=[], features=[],
             errors=[], error_rules=[], keywords=[], entries=[], entry_errors={}, examples={}, references=[],
             open_questions=[], tables=[])
    d.update(kw)
    return d


LAYER_DATA = [
    _layer(LAYERS[0], None, src=SRC_MANUAL, data_types=DATA_TYPES_C, variable_kinds=VARIABLE_KINDS_C,
           parameter_kinds=PARAMETER_KINDS_C, features=FEATURES_C, errors=ERRORS_C, error_rules=ERROR_RULES_C,
           keywords=KEYWORDS_C, entries=ENTRIES_C, entry_errors=ENTRY_ERRORS_C, examples=EXAMPLES_C, references=REFERENCES_C, structures=STRUCTURES_C,
           open_questions=OPEN_QUESTIONS_C, tables=TABLES_C, core=True),
    _layer(LAYERS[1], L_C, src=SRC_MANUAL, errors=ERRORS_D, keywords=KEYWORDS_D, entries=ENTRIES_D, entry_errors=ENTRY_ERRORS_D, examples=EXAMPLES_D,
           references=REFERENCES_D, open_questions=OPEN_QUESTIONS_D),
    _layer(LAYERS[2], L_D, src=SRC_HUSTON, entries=ENTRIES_H, entry_errors=ENTRY_ERRORS_H, examples=EXAMPLES_H, open_questions=OPEN_QUESTIONS_H),
    _layer(LAYERS[3], L_D, src=SRC_HOWELL, entries=ENTRIES_N, entry_errors=ENTRY_ERRORS_N, examples=EXAMPLES_N, open_questions=OPEN_QUESTIONS_N),
]


# ---------------------------------------------------------------------
# SQL generation
# ---------------------------------------------------------------------
def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, (int, float)):
        return repr(v) if isinstance(v, float) else str(v)
    return "'" + str(v).replace("'", "''") + "'"


# Free texts carry no source name or section (docs/rules/extraction-checklist.md point 4, docs/rules/data-generators.md): the columns source, page and
# location say it. The generator still writes the references in the texts it holds ("[1] p. 14", "[8]") for the editor; they are dropped here, where the
# row is written. Columns that hold what a source says (original_syntax, code) and the table source are not touched.
_TEXT_COLUMNS = {"notes", "description", "cause", "action", "difference_notes", "expected_result", "question", "effect", "hw_effect", "behaviour",
                 "keyboard_description", "title", "original_syntax"}
_REF = r"(?:\[\d+\])+(?:,? ?pp?\. ?\d+(?:[-\u2013,] ?\d+)*(?: rule \d+)?)?"


STRIP_REFS = False   # True: drop source names and sections from free texts (kept off until the schema has source/page/location columns for them)


def clean_text(v):
    if not STRIP_REFS or not isinstance(v, str) or "[" not in v:
        return v
    v = re.sub(r"\s*\((?:see )?" + _REF + r"\)", "", v)                      # "([8])", "([1] p. 7 rule 3)"
    v = re.sub(r"([.!?:])\s+" + _REF + r"\.?", r"\1", v)                     # ". [1] p. 14."  ->  "."
    v = re.sub(r"\s*" + _REF, "", v)                                          # "text [1] p. 4"  ->  "text"
    v = re.sub(r"\(\s*[;,:]?\s*\)", "", v)
    v = re.sub(r"^\s*[:;,]\s*", "", v)
    v = re.sub(r"[ ]{2,}", " ", v).strip()
    return v if re.search(r"\w", v) else None


def clean_row_values(table, values):
    if table == "source":
        return values
    return {k: (clean_text(v) if k in _TEXT_COLUMNS else v) for k, v in values.items()}


def split_place(where):
    """Place in a source -> columns page (number as printed) and location (everything else, canonical abbreviation: sec., ch., ...)."""
    if not where:
        return dict(page=None)
    if where.lower().startswith("section "):
        return dict(page=None, location="sec. " + where[8:])
    return dict(page=where)


def _pk_evidence(v):
    text = " ".join(str(x) for x in v.values() if isinstance(x, str))
    return "INFERRED" if ("INFERRED" in text or "emulator" in text or "tests" in text or "[1]" not in text) else "MANUAL"


# Evidence of the rows of the tables that carry the column and are written without it (rule of 2026-12-26/27): where the fact comes from.
# MANUAL = a source states it; INFERRED = read only in a listing, deduced, or written by the editor from conventions (never TESTED here).
EVIDENCE_RULES = {
    "procedure": lambda v: "MANUAL" if (v["source_id"] in (ID + 1, ID + 18) and v["code"] not in ("APPLE1_READ_KEY", "APPLE1_PRINT_CODE")) else "INFERRED",
    "machine": lambda v: "MANUAL", "machine_peripheral": lambda v: "MANUAL", "machine_hardware_module": lambda v: "MANUAL",
    "machine_dialect": lambda v: "MANUAL" if (v["machine_id"] == APPLE1 and v["dialect_id"] == ID + 2) else "INFERRED",
    "data_type": lambda v: "MANUAL", "variable_kind": lambda v: "MANUAL", "parameter_kind": _pk_evidence,
    "firmware": lambda v: "MANUAL", "firmware_ignored_code": lambda v: "INFERRED", "firmware_input_key": lambda v: "INFERRED",
    "firmware_state": lambda v: "INFERRED", "procedure_step": lambda v: "INFERRED", "error_rule": lambda v: "INFERRED",
    "entry_error": lambda v: "MANUAL" if "[1]" in (v.get("cause") or "") else "INFERRED",
}


# --- fact_source: the source of a row (docs/schema/source-references.md) ---------------------------------------------------
# A reference in a free text is "[N] LOCATOR" (N = number of the source in the block of this system). Every such reference of a row
# of a table that fact_source lists is also written as a fact_source row (INSERT OR IGNORE: the unique index and the build step that
# reads the texts give the same rows). Rows with no text to carry the reference get their rows from FACT_SOURCE_SQL.
_LBL = r"[A-Za-z0-9]+(?:\.[A-Za-z0-9]+)*"
_PG = r"(?:\d+[A-Za-z]?|[ivxlcIVXLC]+|[A-Z]-\d+)"
_PART = (rf"(?:pp\. {_PG}-{_PG}|p\. {_PG}|(?:ch|sec|App|Tab|Fig|Pt|Sh|Col|Fn|Ex|Ln)\. {_LBL}(?:-{_LBL})?"
         r"|@ \$[0-9A-Fa-f]+(?:-\$[0-9A-Fa-f]+)?)")
_REF = re.compile(rf"(?<!\[)\[(\d{{1,3}})\](?!\])(?: ({_PART}(?:; {_PART})*))?")


def _fs_tables():
    sql = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "schema.sql"), encoding="utf-8").read()
    m = re.search(r"CREATE TABLE fact_source \(.*?table_name\s+TEXT\s+NOT NULL CHECK \(table_name IN \((.*?)\)\)", sql, re.S)
    return set(re.findall(r"'(\w+)'", m.group(1))) if m else set()


FS_TABLES = _fs_tables()
FS_PENDING = []          # (table, row id, source id, page, location)
DEFER_ERR = []
DEFER_ERR_NAMES = {"CLR", "SCR", "LEN", "INPX", "RNDX", "OFF", "COLOR"}
FS_LATE = []             # statements for rows with no explicit id, written after the sources


def _split_locator(loc):
    page, rest = None, []
    for part in (loc or "").split("; "):
        if part.startswith("pp. "):
            page = page or part[4:]
        elif part.startswith("p. "):
            page = page or part[3:]
        elif part:
            rest.append(part)
    return page, ("; ".join(rest) or None)


def _refs_of(texts):
    for t in texts:
        if isinstance(t, str):
            for m in _REF.finditer(t):
                n = int(m.group(1))
                if 1 <= n < 33:
                    page, loc = _split_locator(m.group(2))
                    yield 300000 + n, page, loc


def note_refs(table, rid, *texts):
    if table in FS_TABLES and isinstance(rid, int):
        for sid, page, loc in _refs_of(texts):
            FS_PENDING.append((table, rid, sid, page, loc))


def fs_insert(table, row_id, sid, page=None, loc=None):
    if isinstance(row_id, str):           # tables with a composite key: row_key = the key columns in primary-key order joined by "/"
        return (f"INSERT OR IGNORE INTO fact_source (table_name, row_key, source_id, page, location) "
                f"VALUES ({q(table)}, {q(row_id)}, {sid}, {q(page)}, {q(loc)});")
    return (f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id, page, location) "
            f"VALUES ({q(table)}, {row_id}, {sid}, {q(page)}, {q(loc)});")


# The old source columns (source_id, page, location) are no longer written: the source of the row goes to fact_source.
OLD_SOURCE_TABLES = {"syntax_form", "example", "editor_row", "firmware_command", "firmware_access", "firmware_language_command",
                     "hardware_module", "palette", "procedure", "color_space", "device_code", "function_call_precedence",
                     "key_position_evidence", "firmware_command_state"}


def _row_key(table, values):
    if table == "key_position_evidence":
        return str(values["machine_id"])
    if table == "firmware_command_state":
        return f"{values['firmware_command_id']}/{values['state_id']}"
    return values.get("id")


# Why the manual syntax of a form differs from the one rebuilt from the tree (table syntax_difference): only where the difference is plain
# in the manual text and in the tree; no row where the reason is not known. The source is that of the form (fact_source).
SYNTAX_DIFFERENCE = {
    300018: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (GOTO expr); the tree names the role of each parameter (GOTO line).'),
    300022: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (CALL expr); the tree names the role of each parameter (CALL address).'),
    300025: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (GOSUB expr); the tree names the role of each parameter (GOSUB line).'),
    300068: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (PEEK (expr)); the tree names the role of each parameter (PEEK(address)).'),
    300069: ('NOTATION', 'Same syntax: the original syntax has a space before the parenthesis (SGN (expr)), the tree does not (SGN(expr)).'),
    300070: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (POKE expr1, expr2); the tree names the role of each parameter (POKE address, value).'),
    300032: ('NOTATION', 'Same syntax: the original syntax has a space before the parenthesis (RND (expr)), the tree does not (RND(expr)).'),
    300033: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (LEN (var$)); the tree names the role of each parameter (LEN(string)).'),
    300029: ('NOTATION', 'Same syntax: the original syntax has a space before the parenthesis (ABS (expr)), the tree does not (ABS(expr)).'),
    300034: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr + expr); the tree names the role of each parameter (left + right).'),
    300036: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr - expr); the tree names the role of each parameter (left - right).'),
    300037: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (-expr); the tree names the role of each parameter (- operand).'),
    300038: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr * expr); the tree names the role of each parameter (left * right).'),
    300039: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr / expr); the tree names the role of each parameter (left / right).'),
    300040: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr MOD expr); the tree names the role of each parameter (left MOD right).'),
    300042: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr = expr); the tree names the role of each parameter (left = right).'),
    300044: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr # expr); the tree names the role of each parameter (left # right).'),
    300046: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr <> expr); the tree names the role of each parameter (left <> right).'),
    300047: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr < expr); the tree names the role of each parameter (left < right).'),
    300048: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr > expr); the tree names the role of each parameter (left > right).'),
    300049: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr <= expr); the tree names the role of each parameter (left <= right).'),
    300050: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr >= expr); the tree names the role of each parameter (left >= right).'),
    300051: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr AND expr); the tree names the role of each parameter (left AND right).'),
    300052: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (expr OR expr); the tree names the role of each parameter (left OR right).'),
    300053: ('NOTATION', 'Same syntax: the manual uses the generic placeholders of its notation (NOT expr); the tree names the role of each parameter (NOT operand).'),
    300013: ('EXAMPLE', 'The original syntax of the form is a worked example (A$(5) = B$), not a general syntax; the tree holds the general form ([LET] variable(start) = expression).'),
    300043: ('EXAMPLE', 'The original syntax of the form is a worked example (IF A$(3,7) = B$(4,8) THEN ...), not a general syntax; the tree holds the general form (left = right).'),
    300045: ('EXAMPLE', 'The original syntax of the form is a worked example (IF A$(3,7) = B$(4,8) THEN ...), not a general syntax; the tree holds the general form (left # right).'),
    300055: ('EXAMPLE', 'The original syntax of the form is a worked example (A$(5), with A$="ABCDEFG": EFG), not a general syntax; the tree holds the general form (string(start)).'),
    300056: ('EXAMPLE', 'The original syntax of the form is a worked example (A$(2,6), with A$="ABCDEFG": BCDEF), not a general syntax; the tree holds the general form (string(start, end)).'),
}

# (machine, table, area, reason): the ceiling is MANUAL for all of them (what the sources say is the most that can be known)
TEST_LIMITS = [
    (REPLICA1, None, "Glyphs", "POM1 draws the text with the glyphs of the Apple-1 character generator (charmap.rom) or with the font of the host [32]; it does not draw the 6 x 8 cells of the "
                              "video firmware of the Replica 1 [28], so the glyphs of this machine cannot be tested on it."),
    (REPLICA1, None, "Character codes", "The screen codes of the Replica 1 (128 codes; $01 clears the screen, $02 homes the cursor, $6D and other codes have a shape) come from its video firmware [28]; "
                                        "POM1 has the video of the Apple-1, so the effect of these codes on the screen cannot be tested on it [32]."),
    (REPLICA1, None, "Keyboard", "POM1 documents no keyboard encoder of the Replica 1 and no PS/2 keyboard [32]; the codes that the PS/2 keys give come from the firmware of the encoder [28], "
                                 "so they cannot be tested on it."),
    (APPLE1, "glyph", None, "The bitmaps of the glyphs are not tested on POM1: its charmap.rom differs from the 2513 character ROM of MAME [12] (the bitmaps come from the datasheet and from that ROM)."),
    (APPLE1, "screen_code", None, "What the display shows for a code is not tested on POM1: it shows nothing for $7F, which the hardware prints as the underscore [29][30]; the screenshot [11] is used "
                                  "only for the codes written to the port [32]."),
]
TEST_LIMIT_SOURCES = [(ID + 32, ID + 28), (ID + 32, ID + 28), (ID + 32, ID + 28), (ID + 32, ID + 12), (ID + 32, ID + 11, ID + 29, ID + 30)]


def row(table, values):
    values = clean_row_values(table, values)
    if isinstance(values.get('id'), int):
        note_refs(table, values['id'], *[v for k, v in values.items() if k != 'name'])
    if table == "example" and "id" not in values and "entry_id" in values:   # no explicit id: the references of its texts, found by entry and position
        for sid, page, loc in _refs_of([v for v in values.values() if isinstance(v, str)]):
            FS_LATE.append(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id, page, location) "
                           f"SELECT 'example', id, {sid}, {q(page)}, {q(loc)} FROM example "
                           f"WHERE entry_id = {values['entry_id']} AND position = {values['position']};")
    rule = EVIDENCE_RULES.get(table)
    if rule and "evidence" not in values:
        values = dict(values, evidence=rule(values))
    if table == "entry_source":
        FS_PENDING.append(("entry", values["entry_id"], values["source_id"], values.get("page"), values.get("location")))
        return ""
    if table in OLD_SOURCE_TABLES and "source_id" in values:
        sid = values.pop("source_id")
        page, loc = values.pop("page", None), values.pop("location", None)
        if sid:
            key = _row_key(table, values)
            if key is not None:
                FS_PENDING.append((table, key, sid, page, loc))
            elif table == "example":      # no explicit id: found by its entry and position
                FS_LATE.append(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id, page, location) "
                               f"SELECT 'example', id, {sid}, {q(page)}, {q(loc)} FROM example "
                               f"WHERE entry_id = {values['entry_id']} AND position = {values['position']};")
            else:
                raise ValueError(f"{table}: no key for the fact_source row")
    columns = ", ".join(values)
    return f"INSERT INTO {table} ({columns}) VALUES ({', '.join(q(v) for v in values.values())});"


def generate():
    deferred_chars = []
    out = ["-- " + "=" * 69,
           "--  BASIC 2 BASIC - Apple I BASIC (versions C, D, Huston, Nelson's patch)",
           "--  GENERATED FILE from data/apple1.py: edit that file and regenerate.",
           "-- " + "=" * 69, "", "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append

    for m in MACHINES:
        w(row("machine", m))
        for kind, status, notes in MACHINE_TABLES[m["id"]]:
            w(f"INSERT INTO table_status (table_kind_id, machine_id, status, notes) "
              f"SELECT id, {m['id']}, {q(status)}, {q(clean_text(notes))} FROM table_kind WHERE code = {q(kind)};")
    for mid, kind, provided, notes in MACHINE_PERIPHERALS:
        w(row("machine_peripheral", dict(machine_id=mid, kind=kind, provided=provided, notes=notes)))
        for sid_, page_, loc_ in _refs_of([notes]):
            FS_LATE.append(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id, page, location) "
              f"SELECT 'machine_peripheral', id, {sid_}, {q(page_)}, {q(loc_)} FROM machine_peripheral "
              f"WHERE machine_id = {mid} AND kind = {q(kind)};")
    for lay in LAYERS:
        w(row("layer", lay))

    for d, stack, machines in DIALECTS:
        w(row("dialect", d))
        for pos, lid in enumerate(stack, start=1):
            w(row("dialect_layer", dict(dialect_id=d["id"], layer_id=lid, position=pos)))
        for mid, default, medium in machines:
            w(row("machine_dialect", dict(machine_id=mid, dialect_id=d["id"], medium=medium, is_default=default)))
    for mid in (APPLE1, REPLICA1):
        w(row("charset", dict(machine_id=mid, **apple1_charset(mid))))
        for g in apple1_glyphs(mid):
            # bitmap evidence (docs/schema/character-model.md): Apple-1 MANUAL by user decision 2026-12-28 (the 64 glyphs reproduce CRC32 a7e567fc and SHA1 b18aae0a2d4f92f5a7e22640719bbc4652f3f4ee of the 2513 image s2513.d2 of MAME, tools/6502/glyph_mame_check.py); Replica 1 INFERRED (datasheet image, no dump of its own video ROM/PIC)
            w(row("glyph", dict(g, evidence="MANUAL")))
        for sc in apple1_screen_codes(mid):
            w(row("screen_code", dict({"evidence": "MANUAL"}, **sc)))
    # what POM1 (the reference means of both machines) cannot show: rows of test_limit (user decision 2026-12-29); the source of each row is in TEST_LIMIT_SOURCES
    for k_, (mach_, tab_, area_, why_) in enumerate(TEST_LIMITS, start=1):
        w(row("test_limit", dict(id=ID + k_, machine_id=mach_, table_name=tab_, area=area_, ceiling="MANUAL", reason=why_, evidence="MANUAL")))
        for src_ in TEST_LIMIT_SOURCES[k_ - 1]:
            FS_LATE.append(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id) VALUES ('test_limit', {ID + k_}, {src_});")
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    w("")

    type_id, vkind_id, pkind_id, feature_id, error_id, error_msg, keyword_id, token_map = {}, {}, {}, {}, {}, {}, {}, {}
    entry_latest = {}
    first_entry_id = {}
    counter = dict(dt=ID, vk=ID, pk=ID, kw=ID, tok=ID, entry=ID, form=ID, par=ID, node=ID * 10, err=ID)

    def token_for(text, ctx):
        toks = token_map[text]
        if ctx is not None:
            hit = [t for c, t in toks if c == ctx]
            assert hit, (text, ctx, [c for c, _ in toks])
            return hit[0]
        plain = [t for c, t in toks if c is None]
        if plain:
            return plain[0]
        return toks[0][1] if len(toks) == 1 else None

    def node(n, form_id, parent, position, par_ids):
        counter["node"] += 1
        nid = counter["node"]
        kind = n["kind"]
        r = dict(id=nid, form_id=form_id, parent_id=parent, position=position, kind=kind,
                 attached=1 if n.get("att") else 0, meaning=n.get("meaning"))
        if kind == "LITERAL":
            r["text"] = n["text"]
        elif kind == "KEYWORD":
            r["keyword_id"] = keyword_id[n["text"]]
            r["token_id"] = token_for(n["text"], n.get("ctx"))
        elif kind == "PARAMETER":
            r["parameter_id"] = par_ids[n["name"]]
            r["parameter_kind_id"] = pkind_id[n["pkind"]]
        elif kind == "REPEAT":
            r.update(separator=n["separator"], min_occ=n["min_occ"], max_occ=n["max_occ"])
        w(row("syntax_node", r))
        for k, c in enumerate(n["children"], start=1):
            node(c, form_id, nid, k, par_ids)

    def parameter_names(n, acc):
        if n["kind"] == "PARAMETER" and n["name"] not in acc:
            acc.append(n["name"])
        for c in n["children"]:
            parameter_names(c, acc)
        return acc

    snapshots = {}
    for ld in LAYER_DATA:
        lid = ld["layer"]["id"]
        if ld["base"] is None:
            type_id, vkind_id, pkind_id, feature_id, error_id, error_msg, keyword_id, token_map = {}, {}, {}, {}, {}, {}, {}, {}
            entry_latest = {}
        else:
            (type_id, vkind_id, pkind_id, feature_id, error_id, error_msg, keyword_id, token_map,
             entry_latest) = copy.deepcopy(snapshots[ld["base"]])
        w(f"-- ================= layer {ld['layer']['code']}")
        for kind, status, notes in ld["tables"]:
            w(f"INSERT INTO table_status (table_kind_id, layer_id, status, notes) "
              f"SELECT id, {lid}, {q(status)}, {q(clean_text(notes))} FROM table_kind WHERE code = {q(kind)};")
        for code, name, suffix, cls, mn, mx, maxlen, prec, nbytes, notes in ld["data_types"]:
            counter["dt"] += 1
            old = type_id.get(code)
            w(row("data_type", dict(id=counter["dt"], layer_id=lid, code=code, name=name, suffix=suffix,
                                    type_class_id=TYPE_CLASS[cls], minimum=mn, maximum=mx, max_length=maxlen, precision=prec,
                                    bytes=nbytes, operation="REPLACE" if old else "ADD", redefines_id=old, notes=notes,
                                    **DATA_TYPE_FORMAL.get(code, {}))))
            type_id[code] = counter["dt"]
        for code, name, dtype, dims, rule, pattern, maxlen, sig, examples, notes in ld["variable_kinds"]:
            counter["vk"] += 1
            old = vkind_id.get(code)
            w(row("variable_kind", dict(id=counter["vk"], layer_id=lid, code=code, name=name, data_type_id=type_id[dtype],
                                        dimensions=dims, name_rule=rule, name_pattern=pattern, max_name_length=maxlen,
                                        significant_chars=sig, examples=examples, notes=notes,
                                        operation="REPLACE" if old else "ADD", redefines_id=old)))
            vkind_id[code] = counter["vk"]
            for k, (fname, offset, size, order, descr) in enumerate(VARIABLE_LAYOUTS.get(code, []), start=1) if ld.get("core") else []:
                w(row("variable_layout_field", dict(variable_kind_id=counter["vk"], position=k, name=fname, offset=offset,
                                                    size=size, byte_order=order, description=descr,
                                                    evidence=VARIABLE_LAYOUT_EVIDENCE)))
        if ld.get("core"):
            for area, prologue, epilogue, notes in MEMORY_AREAS:
                w(row("memory_area", dict(layer_id=lid, area=area, prologue=prologue, epilogue=epilogue, notes=notes,
                                          evidence=MEMORY_AREAS_EVIDENCE)))
            for k, (fname, offset, size, order, descr) in enumerate(PROGRAM_LAYOUT, start=1):
                w(row("program_layout_field", dict(layer_id=lid, position=k, name=fname, offset=offset, size=size,
                                                   byte_order=order, description=descr, evidence=PROGRAM_LAYOUT_EVIDENCE)))
            for area, name, kind, addr, size, order, fixed, points, notes in MEMORY_POINTERS:
                w(row("memory_pointer", dict(layer_id=lid, area=area, name=name, kind=kind, address=addr, size=size,
                                             byte_order=order, fixed_value=fixed, points_to=points, notes=notes,
                                             evidence=POINTERS_EVIDENCE)))
            for (kcode, storage, loc, fsize, dlimit, maxd, ovf, unf, vk, descr, fields) in CONTROL_STRUCTURES:
                w(f"INSERT INTO control_structure (layer_id, kind_id, storage, location, frame_size, depth_limit, max_depth, "
                  f"overflow_error, underflow_error, variable_kind_id, description, evidence) "
                  f"SELECT {lid}, id, {q(storage)}, {q(loc)}, {fsize}, {q(dlimit)}, {q(maxd)}, {q(ovf)}, {q(unf)}, NULL, "
                  f"{q(descr)}, 'INFERRED' FROM control_structure_kind WHERE code = {q(kcode)};")
                for k, (fname, off, size, order, fdescr) in enumerate(fields, start=1):
                    w(f"INSERT INTO control_structure_field (control_structure_id, position, name, offset, size, byte_order, "
                      f"description, evidence) SELECT cs.id, {k}, {q(fname)}, {off}, {size}, {q(order)}, {q(fdescr)}, 'INFERRED' "
                      f"FROM control_structure cs JOIN control_structure_kind sk ON sk.id = cs.kind_id "
                      f"WHERE cs.layer_id = {lid} AND sk.code = {q(kcode)};")
        for code, name, nature, cls, vkind, notes in ld["parameter_kinds"]:
            counter["pk"] += 1
            old = pkind_id.get(code)
            w(row("parameter_kind", dict(id=counter["pk"], layer_id=lid, code=code, name=name, nature=nature,
                                         type_class_id=TYPE_CLASS[cls] if cls else None,
                                         variable_kind_id=vkind_id[vkind] if vkind else None, notes=notes,
                                         is_line_number=1 if code == "LINE_NUMBER" else 0,
                                         minimum=0 if code == "LINE_NUMBER" else None,
                                         maximum=32767 if code == "LINE_NUMBER" else None,
                                         condition_value="NUMERIC" if code == "CONDITION" else None,
                                         operation="REPLACE" if old else "ADD", redefines_id=old)))
            pkind_id[code] = counter["pk"]
        for code, value, verified, notes in ld["features"]:
            old = feature_id.get(code)
            value = FEATURE_CODES.get((code, value), value)
            fev = "MANUAL" if (notes and re.search(r"\[1\] pp?\.", notes) and "INFERRED" not in notes) else "INFERRED"
            w(f"INSERT INTO feature (layer_id, feature_kind_id, value, verified, notes, operation, redefines_id, evidence) "
              f"SELECT {lid}, id, {q(value)}, 0, {q(clean_text(notes))}, {q('REPLACE' if old else 'ADD')}, "
              f"{old or 'NULL'}, {q(fev)} FROM feature_kind WHERE code = {q(code)};")
            for sid_, page_, loc_ in _refs_of([notes]):
                FS_LATE.append(f"INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id, page, location) "
                  f"SELECT 'feature', f.id, {sid_}, {q(page_)}, {q(loc_)} FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id "
                  f"WHERE f.layer_id = {lid} AND k.code = {q(code)};")
            feature_id[code] = (f"(SELECT f.id FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id "
                                f"WHERE f.layer_id = {lid} AND k.code = {q(code)})")
        for code, message, descr, op in ld["errors"]:
            counter["err"] += 1
            old = error_id.get(code)
            assert (op == "REPLACE") == bool(old), (code, op)
            w(row("error", dict(id=counter["err"], layer_id=lid, code=code, message=message, trappable=None,
                                severity="WARNING" if code == "RETYPE_LINE" else "ERROR",
                                behaviour="REPEATS" if code == "RETYPE_LINE" else None,
                                operation="REPLACE" if old else "ADD", redefines_id=old, description=descr, evidence="INFERRED")))
            error_id[code], error_msg[code] = counter["err"], message
        for selector, value, code, cause, verified in ld["error_rules"]:
            assert code in error_id, code
            w(row("error_rule", dict(layer_id=lid, selector=selector, selector_value=value, error_code=code, cause=cause,
                                     verified=0)))
        for kw in ld["keywords"]:
            counter["kw"] += 1
            text, op = kw["text"], kw["op"]
            old = keyword_id.get(text)
            assert (op in ("REPLACE", "REMOVE")) == bool(old), (text, op)
            w(row("keyword", dict(id=counter["kw"], layer_id=lid, text=text, operation=op or "ADD", redefines_id=old,
                                  notes=kw["notes"], evidence="INFERRED")))
            if op == "REMOVE":
                del keyword_id[text], token_map[text]
                continue
            keyword_id[text] = counter["kw"]
            token_map[text] = []
            for h, c, n in kw["tokens"]:
                counter["tok"] += 1
                w(row("token", dict(id=counter["tok"], keyword_id=counter["kw"], machine_id=None, hex_value=h.upper(),
                                    context=c, notes=n, evidence="INFERRED")))
                token_map[text].append((c, counter["tok"]))
        w("")

        names = [(e["name"], e["cat"]) for e in ld["entries"]]
        assert len(names) == len(set(names)), "duplicate entry"
        layer_names = {e["name"] for e in ld["entries"]}
        assert set(ld["entry_errors"]) <= layer_names, set(ld["entry_errors"]) - layer_names
        assert set(ld["examples"]) <= layer_names, set(ld["examples"]) - layer_names
        layer_entry_ids = {}
        for e in ld["entries"]:
            key = (e["name"], e["cat"])
            prev = entry_latest.get(key)
            counter["entry"] += 1
            eid = counter["entry"]
            layer_entry_ids.setdefault(e["name"], eid)
            first_entry_id.setdefault(key, eid)
            src = ld["src"]
            if e["remove"]:
                assert prev, key
                w(row("entry", dict(id=eid, layer_id=lid, name=e["name"], category_id=category_id(e["cat"]),
                                    operation="REMOVE", redefines_id=prev["id"], description=e["diff"], difference_notes=e["diff"],
                                    usage_mode="BOTH", evidence="INFERRED")))
                w(row("entry_source", dict(entry_id=eid, source_id=e.get("source") or src, **split_place(e.get("where")))))
                del entry_latest[key]
                continue
            assert (prev is None) == (e["diff"] is None), (key, "REPLACE needs diff, ADD must not have it")
            w(f"-- {e['name']} ({e['cat']})")
            w(row("entry", dict(id=eid, layer_id=lid, name=e["name"], category_id=category_id(e["cat"]),
                                operation="REPLACE" if prev else "ADD", redefines_id=prev["id"] if prev else None,
                                description=e["descr"], difference_notes=e["diff"], notes=e["notes"],
                                usage_mode=usage_mode(e), implemented=e.get("implemented", 1), no_errors=e.get("no_errors", 0),
                                evidence="MANUAL" if e["page"] else "INFERRED")))
            w(row("entry_source", dict(entry_id=eid, source_id=SRC_MANUAL if e["page"] else (e.get("source") or src),
                                      **({"page": e["page"]} if e["page"] else split_place(e.get("where"))))))
            entry_par_ids, form_ids = {}, {}
            for k, f in enumerate(e["forms"], start=1):
                counter["form"] += 1
                fid = counter["form"]
                form_ids[k] = fid
                ret = f["ret"]
                fev = f["ev"] or ("MANUAL" if (f["orig"] or (ret and (ret[1] is not None or ret[2] is not None))) else "INFERRED")
                w(row("syntax_form", dict(
                    id=fid, entry_id=eid, position=k, title=f["title"], description=f["descr"], original_syntax=f["orig"],
                    source_id=(SRC_MANUAL if f["orig"] else src), page=f["page"] or e["page"],
                    return_type_id=type_id[ret[0]] if ret else None,
                    return_min=ret[1] if ret else None, return_max=ret[2] if ret else None,
                    precedence=f["prec"], associativity=f["assoc"],
                    operator_class_id=OPERATOR_CLASS[f["op"]] if f["op"] else None,
                    evidence=fev)))
                if fid in SYNTAX_DIFFERENCE:
                    w(row("syntax_difference", dict(id=fid, form_id=fid, kind=SYNTAX_DIFFERENCE[fid][0], description=SYNTAX_DIFFERENCE[fid][1], evidence="MANUAL")))
                par_ids = {}
                for name in parameter_names(f["tree"], []):
                    d = f["par"].get(name, {})
                    pev = d.get("ev", "MANUAL" if d else None)
                    counter["par"] += 1
                    par_ids[name] = counter["par"]
                    assert d.get("error") is None or d["error"] in error_id, d.get("error")
                    w(row("parameter", dict(id=counter["par"], form_id=fid, name=name, conversion=d.get("conversion", "NONE"),
                                            error_code=d.get("error"), missing_line=d.get("missing_line"),
                                            description=d.get("descr"), evidence=pev)))
                    if "limit" in d:
                        lim = d["limit"]
                        w(row("parameter_limit", dict(parameter_id=counter["par"], minimum=lim[0], maximum=lim[1],
                                                      notes=lim[2] if len(lim) > 2 else None, evidence=pev)))
                    for value, meaning in d.get("allowed", []):
                        w(row("allowed_value", dict(parameter_id=counter["par"], value=value, meaning=meaning, evidence=pev)))
                node(f["tree"], fid, None, 1, par_ids)
                entry_par_ids.update({(k, name): pid for name, pid in par_ids.items()})
                for code, coverage, note in f["actions"]:
                    w(f"INSERT INTO form_action (form_id, action_id, coverage, notes, evidence) "
                      f"SELECT {fid}, id, {q(coverage)}, {q(clean_text(note))}, {q(fev)} FROM action WHERE code = {q(code)};")
                # A note that differs per layer when a form is inherited unchanged: f["action_notes"] = [(layer_id, action, note)]
                for note_layer, code, note in f.get("action_notes", []):
                    w(f"INSERT INTO form_action_note (form_id, action_id, layer_id, notes) "
                      f"SELECT {fid}, id, {note_layer}, {q(note)} FROM action WHERE code = {q(code)};")
            own_err = ld["entry_errors"].get(e["name"])
            own_ex = ld["examples"].get(e["name"])
            errors = own_err if own_err is not None else (prev["errors"] if prev else [])
            examples = own_ex if own_ex is not None else (prev["examples"] if prev else [])
            for k, x in enumerate(errors, start=1):
                if x["code"] not in error_id:
                    continue
                targets = ([(x["form"], entry_par_ids[(x["form"], x["par"])])] if x["form"] and x["par"] else
                           [(x["form"], None)] if not x["par"] else
                           [(fk, pid) for (fk, name), pid in entry_par_ids.items() if name == x["par"]])
                if not targets:
                    continue
                for fk, pid in targets:
                    if fk and fk not in form_ids:
                        continue
                    # The error rows added on 2026-12-30 (check A11) go last: the ids of the rows verified before are kept
                    # (verified.csv is keyed by id).
                    (DEFER_ERR.append if e["name"] in DEFER_ERR_NAMES else w)(
                        row("entry_error", dict(entry_id=eid, form_id=form_ids[fk] if fk else None, parameter_id=pid,
                                                error_code=x["code"], operation="REMOVE" if x["remove"] else "ADD",
                                                cause=x["cause"], verified=0, position=k)))
            for k, x in enumerate(examples, start=1):
                w(row("example", dict(entry_id=eid, form_id=form_ids.get(x["form"]) if x["form"] else (form_ids[1] if len(e["forms"]) == 1 else None), position=k,
                                      title=x["title"], description=x["description"], code=x["code"],
                                      expected_result=x["expected"], verified=0,
                                      source_id=SRC_MANUAL if x["manual"] else None, page=x["page"] if x["manual"] else None,
                                      evidence="MANUAL" if x["manual"] else "INFERRED")))
            entry_latest[key] = dict(id=eid, errors=errors, examples=examples)
            w("")

        for a, b, kind in ld["references"]:
            ida = layer_entry_ids.get(a) or next(v["id"] for (n, c), v in entry_latest.items() if n == a)
            idb = layer_entry_ids.get(b) or next(v["id"] for (n, c), v in entry_latest.items() if n == b)
            w(row("reference", dict(entry_id=ida, related_entry_id=idb, kind=kind)))
        for k, (scode, sname, kcode, oname, cname) in enumerate(ld.get("structures", []), start=1):
            sid = ID + k
            ida = layer_entry_ids.get(oname) or next(v["id"] for (n, c), v in entry_latest.items() if n == oname)
            idb = layer_entry_ids.get(cname) or next(v["id"] for (n, c), v in entry_latest.items() if n == cname)
            w(f"INSERT INTO block_structure (id, layer_id, code, name, kind_id, description, evidence) SELECT {sid}, {lid}, {q(scode)}, "
              f"{q(sname)}, id, {q(STRUCTURE_DESCRIPTIONS[scode])}, 'INFERRED' FROM control_structure_kind WHERE code = {q(kcode)};")
            w(row("block_structure_part", dict(id=ID + 2 * k - 1, structure_id=sid, position=1, role="OPEN", entry_id=ida, evidence="INFERRED")))
            w(row("block_structure_part", dict(id=ID + 2 * k, structure_id=sid, position=2, role="CLOSE", entry_id=idb, evidence="INFERRED")))
        for k, text in enumerate(ld["open_questions"], start=1):
            w(row("open_question", dict(layer_id=lid, position=k, question=text)))
        if ld.get("core"):
            for cc in apple1_character_codes():
                if "firmware_id" in cc:
                    deferred_chars.append(cc)
                else:
                    w(row("character_code", cc))
            shift_idx = [i for i, r in enumerate(KEY_ROWS, start=1) if r[0] == "SHIFT" and r[2] is None]
            shift_instance = dict(zip(shift_idx, ("LEFT", "RIGHT")))
            for kk, (key, mod, code, note, hx, hy, ismod) in enumerate(KEY_ROWS, start=1):
                w(row("key_code", dict(id=ID * 10 + 700000 + kk, layer_id=lid, machine_id=APPLE1, key=key, modifier=mod, code=code,
                                       hw_x=hx, hw_y=hy, is_keycap=1 if (mod is None and code is not None and not key.endswith("(to fit)")) else 0,
                                       layout_x=(SHIFT_LAYOUT[shift_instance[kk]] if kk in shift_instance else LAYOUT.get(key, (None, None)))[0],
                                       layout_y=(SHIFT_LAYOUT[shift_instance[kk]] if kk in shift_instance else LAYOUT.get(key, (None, None)))[1],
                                       layout_width=None if kk in shift_instance else (LAYOUT[key][2] if len(LAYOUT.get(key, ())) > 2 else None),
                                       evidence="INFERRED" if "(to fit)" in key else "MANUAL",
                                       key_instance=shift_instance.get(kk), is_modifier=ismod, is_special=1 if (code is None and not ismod) else 0, decoded_by="HARDWARE",
                                       notes=note, operation="ADD")))
            # primary character code of a screen code (rule A62, Organizzazione 2026-12-29): only when several character codes print it. The primary is the code
            # that a key alone gives; else the one whose key needs the fewest modifiers (SHIFT before CTRL, one before two); a tie or no key at all: no row
            rank_ = {None: 0, "SHIFT": 1, "CTRL": 2, "SHIFT + CTRL": 3}
            printers_ = {}
            for cc_ in apple1_character_codes():
                if cc_.get("screen_code") is not None and "code" in cc_:
                    printers_.setdefault(cc_["screen_code"], set()).add(cc_["code"])
            for mach_, krows_ in ((APPLE1, [(r[0], r[1], r[2]) for r in KEY_ROWS if "(to fit)" not in r[0]]),
                                  (REPLICA1, [(r[0], r[1], r[2]) for r in REPLICA1_KEY_ROWS])):
                best_ = {}
                for key_, mod_, code_ in krows_:
                    if code_ is not None:
                        best_[code_] = min(best_.get(code_, 9), rank_[mod_])
                for sc_, chs_ in sorted(printers_.items()):
                    if len(chs_) < 2:
                        continue
                    typable_ = {c_: best_[c_] for c_ in chs_ if c_ in best_}
                    if not typable_:
                        continue
                    low_ = min(typable_.values())
                    top_ = [c_ for c_, r_ in typable_.items() if r_ == low_]
                    if len(top_) == 1:
                        w(f"UPDATE screen_code SET primary_character_code = {top_[0]} WHERE machine_id = {mach_} AND code = {sc_};")
            w(row("key_position_evidence", dict(machine_id=APPLE1, evidence="DIAGRAM", source_id=SRC_REVB_GERBER,
                                                notes="Positions of the switches from the pads of the copper drawing of the Rev B reproduction [22] (pitch 0.75 in, quarter steps); "
                                                      "order and legends from a photograph of an original Rev B [20], and the replica of [19] has the same grid. The sizes of the caps are not "
                                                      "measured (width 1, except the space bar). The five keys outside the matrix are blank on the original: RESET and CLEAR SCREEN "
                                                      "are drawn where the replica has them (any other assignment would do); BL1-BL3 have a row each.")))
            K_APPLE2, K_PS2 = ID * 10 + 720001, ID * 10 + 720002
            w(row("keyboard", dict(id=K_APPLE2, machine_id=REPLICA1, code="APPLE2", name="Apple II / II plus ASCII keyboard", hw_encoding="PORT_CODE", is_default=1,
                                   description="The ASCII keyboard of an Apple II or II plus on the ASCII keyboard port of the board [24] [25].",
                                   notes="One at a time with the PS/2 keyboard (jumper JP4 of the board).", evidence="MANUAL", layout_evidence="PHOTO",
                                   layout_notes="Positions read on a photograph of an Apple II keyboard [27] (pitch of one key, quarter steps); the sizes of the caps are measured on the "
                                                "photograph (RETURN and the two SHIFT 1.5, the space bar 8, the others 1). The POWER lamp is not a key. The positions of BACKSPACE and RETYPE "
                                                "(left and right arrow) follow the function, not the glyphs of Table 2 of [26].")))
            w(row("keyboard", dict(id=K_PS2, machine_id=REPLICA1, code="PS2", name="PS/2 keyboard", hw_encoding="PS2_SET2", is_default=0,
                                   description="A PC keyboard on the PS/2 port: the keyboard encoder of the board translates its scan codes (set 2) to ASCII [28] [24].",
                                   notes="One at a time with the ASCII keyboard. Keys named after the table Scan Code Set 2 of [31]. The positions are a generic ANSI scheme drawn by the project (not from a source or a photograph): it is a PC keyboard of any make. "
                                         "Print Screen and Pause send several codes and are not entered. Function keys give nothing; the extended keys give the codes of the keypad key with the same scan code "
                                         "(DELETE and LEFT $88, HOME and UP and PAGE UP $82, END $81 clears the screen, DOWN $8D, RIGHT $A0, INSERT $90, PAGE DOWN $83).",
                                   evidence="MANUAL", layout_evidence="DIAGRAM",
                                   layout_notes="Generic ANSI layout of 104 keys without Print Screen and Pause, drawn by the project from the usual geometry (user decision 2026-12-28): a scheme, "
                                                "not a scale drawing and not read on a source; the keypad Enter and + are one unit tall here.")))
            for kk, (key, mod, code, hw, note, inst, ismod, isspec) in enumerate(PS2_KEY_ROWS, start=1):
                lx, ly, lw = PS2_LAYOUT[(key, inst)]
                w(row("key_code", dict(id=ID * 10 + 730000 + kk, layer_id=lid, machine_id=REPLICA1, keyboard_id=K_PS2, key=key, modifier=mod, code=code,
                                       hw_code=hw, layout_x=lx, layout_y=ly, layout_width=lw, is_keycap=1 if (mod is None and code is not None) else 0, key_instance=inst, is_modifier=ismod,
                                       is_special=isspec, evidence="MANUAL", decoded_by="HARDWARE", notes=note, operation="ADD")))
            for kk, (key, mod, code, note, inst, ismod, isspec) in enumerate(REPLICA1_KEY_ROWS, start=1):
                w(row("key_code", dict(id=ID * 10 + 710000 + kk, layer_id=lid, machine_id=REPLICA1, keyboard_id=K_APPLE2, key=key, modifier=mod, code=code,
                                       is_keycap=1 if (mod is None and code is not None) else 0, key_instance=inst, is_modifier=ismod,
                                       evidence="MANUAL",
                                       is_special=isspec, decoded_by="HARDWARE", layout_x=(APPLE2_SHIFT_LAYOUT[inst] if inst else APPLE2_LAYOUT.get(key, (None, None)))[0],
                                       layout_y=(APPLE2_SHIFT_LAYOUT[inst] if inst else APPLE2_LAYOUT.get(key, (None, None)))[1],
                                       layout_width=(APPLE2_SHIFT_LAYOUT[inst][2] if inst else (APPLE2_LAYOUT[key][2] if len(APPLE2_LAYOUT.get(key, ())) > 2 else None)),
                                       notes=note, operation="ADD")))
            # Editing tables (docs/schema/editing.md): no editor, the line is retyped whole.
            cid = ID * 10 + 800000 + 1
            w(row("editor_config", dict(id=cid, layer_id=lid, code="LINE_ENTRY", name="Line entry", editor_class="NONE",
                                        edit_entry_id=None, is_default=1, position=1,
                                        notes="No editor: a line is corrected while it is typed and changed afterwards by typing it again.",
                                        operation="ADD", evidence="INFERRED")))
            def key_id(code):
                return ID * 10 + 700000 + next(i for i, r in enumerate(KEY_ROWS, start=1) if r[2] == code)
            def erow(rid, part, op, evidence, source, page=None, key=None, entry=None, text=None, notes=None):
                note_refs("editor_row", ID * 10 + 810000 + rid, notes, text)
                if source:
                    FS_PENDING.append(("editor_row", ID * 10 + 810000 + rid, source, page, None))
                w(f"INSERT INTO editor_row (id, config_id, part, operation_id, position, key_code_id, entry_id, key_text, notes, "
                  f"evidence) SELECT {ID * 10 + 810000 + rid}, {cid}, {q(part)}, id, {rid}, "
                  f"{key if key else 'NULL'}, {entry if entry else 'NULL'}, {q(text)}, {q(clean_text(notes))}, {q(evidence)} "
                  f"FROM editor_operation WHERE code = {q(op)};")
            erow(1, "ENTRY", "DELETE_CHAR", "INFERRED", SRC_DISASM, key=key_id(0xDF),
                 notes="The key [[RUBOUT]] gives $FF and does not delete (listings [3]; to verify on a keyboard with the key).")
            erow(2, "ENTRY", "CANCEL_LINE", "INFERRED", SRC_DISASM, key=key_id(0x9B))
            erow(3, "ENTRY", "END_LINE", "INFERRED", SRC_DISASM, key=key_id(0x8D))
            erow(4, "ENTRY", "AUTO_NUMBER", "MANUAL", SRC_MANUAL, page="9", entry=layer_entry_ids["AUTO"])
            erow(5, "EDIT", "DELETE_LINE", "MANUAL", SRC_MANUAL, page="10", entry=layer_entry_ids["DEL"])
            erow(6, "EDIT", "DELETE_LINE", "INFERRED", SRC_ANALYSIS, text="line number alone + [[RETURN]]",
                 notes="To verify: not tested.")
        snapshots[lid] = copy.deepcopy((type_id, vkind_id, pkind_id, feature_id, error_id, error_msg, keyword_id, token_map,
                                        entry_latest))
        w("")

    # hardware module of the monitor ROM (before the firmware that belongs to it)
    for hm in HARDWARE_MODULES:
        w(row("hardware_module", hm))
    for mid, hmid, conn, notes in MACHINE_MODULES:
        w(row("machine_hardware_module", dict(machine_id=mid, hardware_module_id=hmid, connection=conn, notes=notes)))
    # firmware and procedures (machine level)
    for fw in FIRMWARE:
        w(row("firmware", dict(id=fw["id"], machine_id=fw["machine"], hardware_module_id=fw["module"], code=fw["code"], name=fw["name"], kind=fw["kind"],
                               rom_range=fw["rom_range"], parse_mode=fw["parse_mode"], error_effect=fw["error_effect"],
                               prompt=fw["prompt"], input_buffer_size=fw["input_buffer_size"],
                               overflow_effect=fw["overflow_effect"], state_description=fw.get("state_description"), description=fw.get("description"), notes=fw["notes"])))
    for cc in deferred_chars:
        w(row("character_code", cc))
    for fwid, first, last, notes in FW_IGNORED:
        w(row("firmware_ignored_code", dict(firmware_id=fwid, first_code=first, last_code=last, notes=notes)))
    for fwid, code, effect in FW_KEYS:
        w(row("firmware_input_key", dict(firmware_id=fwid, code=code, effect=effect)))
    fw_pkind = {}
    for pid, fwid, code, name, digits, notes in FW_PARAMETER_KINDS:
        fw_pkind[(fwid, code)] = pid
        w(row("parameter_kind", dict(id=pid, firmware_id=fwid, code=code, name=name, nature="LITERAL",
                                     type_class_id=TYPE_CLASS["INTEGER"], radix=16, digits_kept=digits, notes=notes)))
    fw_state = {}
    for k, (fwid, code, name, descr, life, init) in enumerate(FW_STATES, start=1):
        fw_state[(fwid, code)] = ID + k
        w(row("firmware_state", dict(id=ID + k, firmware_id=fwid, code=code, name=name, description=descr,
                                     lifetime=life, initial_kind="NOT_INITIALIZED" if init == "not initialized" else "VALUE",
                                     initial_value=None if init == "not initialized" else init)))
    command_id = {}
    for k, (fw, pos, name, syntax, action, coverage, descr, ev, src, page) in enumerate(FIRMWARE_COMMANDS, start=1):
        command_id[(fw, pos)] = ID + k
        w(row("firmware_command", dict(id=ID + k, firmware_id=fw, position=pos, name=name, syntax=syntax,
                                       description=descr, evidence=ev, source_id=src, page=page)))
        if action:
            w(f"INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes, evidence) "
              f"SELECT {ID + k}, id, {q(coverage)}, NULL, 'INFERRED' FROM action WHERE code = {q(action)};")
    for cmd, scode, access, effect in FW_COMMAND_STATES:
        w(row("firmware_command_state", dict(firmware_command_id=command_id[cmd], state_id=fw_state[(cmd[0], scode)],
                                             access=access, effect=effect, evidence="INFERRED", source_id=SRC_WOZ)))
    fw_counter = dict(par=ID + 900, node=ID * 10 + 50000)

    def fw_node(n, cmd, cid, parent, position, par_ids):
        fw_counter["node"] += 1
        nid = fw_counter["node"]
        kind = n["kind"]
        r = dict(id=nid, firmware_command_id=cid, parent_id=parent, position=position, kind=kind, notes=n.get("notes"))
        if kind == "LITERAL":
            r["text"] = n["text"]
        elif kind == "PARAMETER":
            r["parameter_id"] = par_ids[n["name"]]
            r["parameter_kind_id"] = fw_pkind[(cmd[0], n["pkind"])]
        elif kind == "COMMAND":
            r["command_ref_id"] = command_id[n["cmd"]]
        elif kind == "REPEAT":
            r.update(min_occ=n["min_occ"], max_occ=n["max_occ"])
        w(row("syntax_node", r))
        for j, c in enumerate(n["children"], start=1):
            fw_node(c, cmd, cid, nid, j, par_ids)

    for cmd, (params, tree) in FW_TREES.items():
        cid = command_id[cmd]
        par_ids = {}
        for name, pk, descr in params:
            fw_counter["par"] += 1
            par_ids[name] = fw_counter["par"]
            w(row("parameter", dict(id=fw_counter["par"], firmware_command_id=cid, name=name, conversion="NONE",
                                    description=descr, evidence="INFERRED")))
        fw_node(tree, cmd, cid, None, 1, par_ids)
    for k, p in enumerate(PROCEDURES, start=1):
        pid = ID + k
        w(row("procedure", dict(id=pid, code=p["code"], name=p["name"], dialect_id=None, machine_id=p["machine"],
                                detail="STEPS", description=p["description"], verified=0, source_id=p["source"], page=p["page"])))
        for pos, (kind, text, fw, entry, expected) in enumerate(p["steps"], start=1):
            w(row("procedure_step", dict(procedure_id=pid, position=pos, kind=kind, text=text,
                                         firmware_command_id=command_id[fw] if fw else None,
                                         entry_id=first_entry_id[entry] if entry else None, expected_result=expected)))
        for code, coverage, note in p["actions"]:
            fw_id = ID + 1 if code == "SYS_MONITOR" else None   # firmware of kind MONITOR: WozMon (same ROM on both machines)
            w(f"INSERT INTO procedure_action (procedure_id, action_id, coverage, notes, firmware_id, evidence) "
              f"SELECT {pid}, id, {q(coverage)}, {q(clean_text(note))}, {fw_id if fw_id else 'NULL'}, 'INFERRED' FROM action WHERE code = {q(code)};")
    # How a BASIC program reads a key (key_read_method, key_code_read; read_with is deprecated and no longer written): the routine and the
    # addresses are in the firmware and memory descriptions. The Replica 1 has the same PIA ports.
    READ_METHODS = [("PEEK_KBD", "PEEK(-12272)", "INFERRED",
                     "Test PEEK(-12271) > 127 first (a key is waiting), then PEEK(-12272) gives the code with bit 7 set and consumes the key: procedure "
                     "APPLE1_READ_KEY. Tried on our emulator only."),
                    ("INPUT", "INPUT", "MANUAL", "The line typed and ended with RETURN, read by the line editor of the BASIC. [1] p. 11.")]
    for mid, base in ((APPLE1, 730000), (REPLICA1, 735000)):
        for n, (mcode, mtext, mev, mnote) in enumerate(READ_METHODS, start=1):
            w(row("key_read_method", dict(id=ID * 10 + base + n, machine_id=mid, code=mcode, text=mtext, notes=mnote, evidence=mev)))
    for mid, base, krows in ((APPLE1, 700000, KEY_ROWS), (REPLICA1, 710000, REPLICA1_KEY_ROWS)):
        for kk, krow in enumerate(krows, start=1):
            if krow[2] is None:
                continue
            for n in (1, 2):
                w(f"INSERT INTO key_code_read (key_code_id, method_id) VALUES ({ID * 10 + base + kk}, {ID * 10 + (730000 if mid == APPLE1 else 735000) + n});")
    # Source of the rows that carry no text with a reference (the others were collected by row() / the feature and editor_row sites).
    for table_, rid_, sid_, page_, loc_ in sorted(set(FS_PENDING), key=lambda r: (r[0], str(r[1]), r[2], r[3] or "", r[4] or "")):
        w(fs_insert(table_, rid_, sid_, page_, loc_))
    for st_ in DEFER_ERR:
        w(st_)
    for st_ in FS_LATE:
        w(st_)
    S = 300000
    FS_SQL = [
        # the reason of a syntax difference is read in the manual page of the form
        "SELECT 'syntax_difference', d.id, f.source_id, f.page, f.location FROM syntax_difference d "
        "JOIN fact_source f ON f.table_name = 'syntax_form' AND f.row_id = d.form_id",
        # the bitmaps of the Apple-1 glyphs (MANUAL): the datasheet page, with the checksums of the MAME ROM s2513.d2
        f"SELECT 'glyph', id, {S + 12}, NULL, NULL FROM glyph WHERE evidence = 'MANUAL' AND charset_id = {ID + 1}",
        # the display memory of the Apple-1 (shift registers)
        f"SELECT 'machine', id, {S + 30}, NULL, NULL FROM machine WHERE id = {APPLE1}",
        # the bitmaps of the Replica 1 glyphs: the listing of the video firmware (tables line1data..line8data)
        f"SELECT 'glyph', id, {S + 28}, NULL, 'Ln. 96-1259' FROM glyph WHERE evidence = 'MANUAL' AND charset_id = {ID + 2}",
        # the codes written to the display port: the screenshot of the program that prints the 256 codes
        f"SELECT 'screen_code', id, {S + 11}, NULL, NULL FROM screen_code WHERE evidence = 'MANUAL' AND machine_id = {APPLE1}",
        f"SELECT 'screen_code', id, {S + 29}, NULL, NULL FROM screen_code WHERE machine_id = {APPLE1} AND (code = 13 OR code >= 96)",
        # the screen codes of the Replica 1: the video firmware, tables and routine that reads the character
        f"SELECT 'screen_code', id, {S + 28}, NULL, 'Ln. 96-1259; Ln. 2499-2520' FROM screen_code WHERE evidence = 'MANUAL' AND machine_id = {REPLICA1}",
        # keys of the Apple-1 keyboard: the Datanetics page, the code ROM of the encoder and its data sheet
        *[f"SELECT 'key_code', id, {S + n}, NULL, NULL FROM key_code WHERE evidence = 'MANUAL' AND machine_id = {APPLE1}" for n in (9, 10, 23)],
        # keys of the Apple II keyboard on the Replica 1
        *[f"SELECT 'key_code', id, {S + n}, NULL, NULL FROM key_code WHERE evidence = 'MANUAL' AND keyboard_id = {ID * 10 + 720001} "
          for n in (24, 25)],
        f"SELECT 'key_code', id, {S + 26}, '7', 'Tab. 2' FROM key_code WHERE evidence = 'MANUAL' AND keyboard_id = {ID * 10 + 720001}",
        # keys of the PS/2 keyboard: the table and the routine of the keyboard encoder, the names of the scan codes
        f"SELECT 'key_code', id, {S + 28}, NULL, 'Ln. 46-175; Ln. 232-382' FROM key_code WHERE keyboard_id = {ID * 10 + 720002}",
        f"SELECT 'key_code', id, {S + 31}, NULL, NULL FROM key_code WHERE keyboard_id = {ID * 10 + 720002}",
        # parameters and their limits: the place of the form they belong to
        "SELECT 'parameter', p.id, f.source_id, f.page, f.location FROM parameter p JOIN fact_source f "
        "ON f.table_name = 'syntax_form' AND f.row_id = p.form_id WHERE p.evidence = 'MANUAL'",
        "SELECT 'parameter_limit', l.id, f.source_id, f.page, f.location FROM parameter_limit l JOIN parameter p ON p.id = l.parameter_id "
        "JOIN fact_source f ON f.table_name = 'syntax_form' AND f.row_id = p.form_id WHERE l.evidence = 'MANUAL'",
    ]
    for sel in FS_SQL:
        w("INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id, page, location) " + sel + ";")
    for key_, table_, sid_ in ((f"{APPLE1}/{S + 950}", "machine_hardware_module", S + 2), (f"{REPLICA1}/{S + 950}", "machine_hardware_module", S + 17),
                              (f"{APPLE1}/{S + 2}", "machine_dialect", S + 1)):
        w(f"INSERT OR IGNORE INTO fact_source (table_name, row_key, source_id) VALUES ({q(table_)}, {q(key_)}, {sid_});")
    w("INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id) SELECT 'machine', id, " + str(S + 2) + f" FROM machine WHERE id = {APPLE1};")
    w("INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id) SELECT 'machine', id, " + str(S + 16) + f" FROM machine WHERE id = {REPLICA1};")
    # the manual with no page is a placeholder of the layer, not a reading: an entry that has another source (the manual with a page, or the analysis and the
    # disassembly for what the manual does not describe) does not keep it, and the site would show "page missing"
    w("DELETE FROM fact_source WHERE table_name = 'entry' AND row_id BETWEEN %d AND %d AND page IS NULL AND location IS NULL AND source_id = %d "
      "AND EXISTS (SELECT 1 FROM fact_source g WHERE g.table_name = fact_source.table_name AND g.row_id = fact_source.row_id "
      "AND (g.source_id <> fact_source.source_id OR g.page IS NOT NULL));" % (ID + 1, ID + 99999, SRC_MANUAL))
    w("")
    w("COMMIT;")
    w("-- AFTER_LINEAGE")      # the table party is filled by data/lineage.sql, loaded last (build_database.py)
    for lid_, parties in LAYER_PARTIES.items():
        for pcode, role in parties:
            w(f"INSERT INTO layer_party (layer_id, party_id, role, position, notes) "
              f"SELECT {lid_}, id, {q(role)}, 1, NULL FROM party WHERE code = {q(pcode)};")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "apple1.sql")
    with open(target, "w", encoding="utf-8") as f:
        f.write(generate())
    print(f"written {target}")
