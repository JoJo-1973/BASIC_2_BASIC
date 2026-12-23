"""Appends the block B26-screen to tests/comx35/tests.json (requests of Organizzazione and comx35, 20/12/2026). Ids XG, replaced at every run.

A. PAL / NTSC (Organizzazione): `PRINT PEEK(@41CA)` (the manual: PAL and NTSC are told apart by PEEK(@41CA)) and `PEEK(@41C3)` (the OUT 5 command word)
   on every Emma 02 configuration that has both: the box (80-column card, PAL), the bare COMX-35 (V1.00 ROM, no card) in PAL and in NTSC, the High Speed
   Direct Connect machine (V1.04) in PAL and in NTSC. Each case also prints the lines `HHHH` and `QQQQ`: the rows of the glyphs on the screenshot say 8 or 9.
B. Video memory (comx35): probes of the addresses `PEEK(@F800)` and others after printing ABC at the top left; the address is NOT stated in any source read
   by Test, so the cases only look for where the cell of the first character can be read. If one answers, the next block POKEs every screen code.
C. Character codes in 40 columns: 16 cases of 16 codes, a program of 16 lines `PRINT "<n>[";CHR$(<n>);"]"` and RUN: what each code does and which glyph it gives.
   Codes 128-134, 10, 13 are already tested; they are in the groups anyway. 80 columns: the way to switch the board on is needed from comx35.

  python tools/testsuite/gen_comx35_screen_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_screen_cases.py --dry
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
Q = '"'
T = "MC6845|1870|COMX|VIS"
CASES = []


def add(title, keys, why, wait=20, **extra):
    CASES.append((title, keys, why, wait, extra))


STD = ["PRINT PEEK(@41CA)", "PRINT PEEK(@41C3)", "PRINT " + Q + "HHHH" + Q, "PRINT " + Q + "QQQQ" + Q]
add("standard: box (PAL, 80-column card)", STD, "A. PEEK(@41CA), PEEK(@41C3) and the glyph rows on the box machine.")
for base, name in (("bare_pal", "bare COMX-35, PAL"), ("bare_ntsc", "bare COMX-35, NTSC"), ("hsdc", "High Speed Direct Connect (V1.04), PAL"), ("hsdc_ntsc", "High Speed Direct Connect (V1.04), NTSC")):
    add("standard: " + name, STD, "A. The same on the machine " + name + ".", base=base, shot_title=T)
for a in ("F800", "F000", "E800", "8000"):
    add("video memory: PEEK(@%s)" % a, ["CLS", "PRINT " + Q + "ABC" + Q, "PRINT PEEK(@%s);PEEK(@%s+1);PEEK(@%s+2)" % (a, a, a), "PRINT PEEK(@%s+40);PEEK(@%s+41)" % (a, a)],
        "B. Does the memory at %s hold the screen codes of ABC (65 66 67 if it is the page memory)? No source states the address." % a)
for g in range(16):
    lo = 16 * g
    add("character codes %d-%d (40 columns)" % (lo, lo + 15), ["NEW"] + ["%d PRINT %s%d[%s;CHR$(%d);%s]%s" % (10 * (i + 1), Q, lo + i, Q, lo + i, Q, Q) for i in range(16)] + ["RUN"],
        "C. What each code does when printed, and the glyph it gives, one per row.", wait=70)

# appended after the answer of comx35 (20/12/2026): page memory F800-FFFF, character RAM F400-F7FF; 80 columns with CALL (@C011), CNTL-Q back
add("video memory: character RAM PEEK(@F400)", ["CLS", "PRINT PEEK(@F400);PEEK(@F401);PEEK(@F402);PEEK(@F403)", "PRINT PEEK(@F408);PEEK(@F409);PEEK(@F40A);PEEK(@F40B)", "PRINT PEEK(@F800);PEEK(@F801);PEEK(@F802)"],
    "B. The first bytes of the character RAM (glyph rows of code 0 and 1) and the first cells of the page memory, read with PEEK.")
add("screen codes 0-255 POKEd in row 10 and read back", ["NEW", "10 CLS", "20 FOR N=0 TO 255", "30 POKE @F800+N+400,N", "40 NEXT", "50 S=0", "60 FOR N=0 TO 255", "70 IF PEEK(@F800+N+400)<>N THEN S=S+1", "80 NEXT", "90 PRINT S", "100 GOTO 100", "RUN"],
    "B. Every screen code 0-255 written with POKE from the cell 400 of the page memory (row 10 if the row has 40 cells); S counts the cells that do not read back the value. The screenshot shows the glyph of every code.", wait=90)
add("80 columns: start the board", ["CALL (@C011)", "PRINT " + Q + "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789" + Q, "PRINT PEEK(@F800)"], "The board starts with CALL (@C011): does the screen become 80 columns (the line of 70 characters fits in one row)?")
for g in range(16):
    lo = 16 * g
    add("character codes %d-%d (80 columns)" % (lo, lo + 15), ["CALL (@C011)", "NEW"] + ["%d PRINT %s%d[%s;CHR$(%d);%s]%s" % (10 * (i + 1), Q, lo + i, Q, lo + i, Q, Q) for i in range(16)] + ["RUN"],
        "C. The same 16 codes after CALL (@C011).", wait=75)

# 80-column video RAM: Emma 02 site, page 80 Column: 2K at @D000-@D7FF, memory mapped; CRTC at @D800/@D801 (found by Test on 20/12/2026, web)
add("80 columns: PEEK of the video RAM @D000", ["CALL (@C011)", "PRINT " + Q + "ABC" + Q, "PRINT PEEK(@D000);PEEK(@D001);PEEK(@D002)", "PRINT PEEK(@D050);PEEK(@D051);PEEK(@D052)", "PRINT PEEK(@41D8);PEEK(@41D9)"],
    "B. After CALL (@C011): do the first cells of @D000-@D7FF hold the codes of ABC (65 66 67)? The second row starts at +80 (@D050). $41D8/9 is the home address of the board (analysis of the ROM).")
add("80 columns: screen codes 0-255 POKEd and read back", ["CALL (@C011)", "NEW", "10 CLS", "20 FOR N=0 TO 255", "30 POKE @D000+N+800,N", "40 NEXT", "50 S=0", "60 FOR N=0 TO 255", "70 IF PEEK(@D000+N+800)<>N THEN S=S+1", "80 NEXT", "90 PRINT S", "100 GOTO 100", "RUN"],
    "B. As in 40 columns, from the cell 800 of the video RAM of the board (row 10 of 80 cells).", wait=100)

# Second round (20/12/2026, user): a shot cannot tell a code printed as a space from one printed in the colour of the screen; the page memory is read instead.
# Each program prints CHR$(n) at row 5, column 0 (cell 200 of the page memory, if the cells go by rows of 40) after CPOS(0,0)/CLS, then reads the cells 199, 200 and 201
# with PEEK and lists "n  cell200  cell201  cell199" after a CLS. 255 is the value of an empty cell (C855), 32 a space.
for _g in range(16):
    _a = _g * 16
    add("page memory after printing the codes %d-%d" % (_a, _a + 15),
        ["NEW", "10 DIM A(16),B(16),C(16)", "20 FOR N=0 TO 15", "30 CPOS(0,0)", "40 CLS", "50 CPOS(5,0)", "60 PRINT CHR$(%d+N);" % _a, "70 A(N+1)=PEEK(@F800+200)",
         "80 B(N+1)=PEEK(@F800+201)", "90 C(N+1)=PEEK(@F800+199)", "100 NEXT", "110 CPOS(0,0)", "120 CLS", "130 FOR N=1 TO 16", '140 PRINT %d+N-1;" ";A(N);" ";B(N);" ";C(N)' % _a,
         "150 NEXT", "160 GOTO 160", "RUN"],
        "B. Lines `n cell200 cell201 cell199`: the code stored in the cell where CHR$(n) was printed (and its neighbours): a space (32) against a character drawn in the background colour.", wait=80)
add("POKE of the page memory: single values", ["POKE @F800+400,65", "PRINT PEEK(@F800+400)", "POKE @F800+400,0", "PRINT PEEK(@F800+400)", "POKE @F800+401,255", "PRINT PEEK(@F800+401)"],
    "B. C856 gave ERR CODE 5 at the first POKE of the loop: which values and addresses does POKE accept in the page memory.")
add("POKE: decimal address and a variable address", ["POKE 63888,65", "PRINT PEEK(63888)", "A=@F800+400", "PRINT A", "POKE A,66", "PRINT PEEK(A)", "POKE @F800+N+400,N", "PRINT N"],
    "B. The address of C856 as a decimal number, as a variable, and with an unset N (ERR 5 of C856: the expression or the range).")
add("80 columns: read the board RAM and come back (CNTL-Q)", ["CALL (@C011)", "PRINT " + Q + "ABC" + Q, "A=PEEK(@D000)", "B=PEEK(@D001)", "C=PEEK(@D002)", "D=PEEK(@D050)", "\x11", "PRINT A;" + Q + " " + Q + ";B;" + Q + " " + Q + ";C;" + Q + " " + Q + ";D"],
    "B. EXPERIMENT: the board RAM is read with PEEK while the board is on, then CNTL-Q (raw $11, the manual says the return from the 80-column mode) gives back the 40-column screen where the values are printed.", wait=40)

# Third round (20/12/2026): the board is started by `CARD S4` (the box stores the slot in $BF44 and calls $C010 of the card; the 80-column card of the XML is in slot 4:
# `<rom slot="3">` of fdc-print-32k-80col.xml). `CALL (@C011)` of the manual did not show anything on the MC6845 window (user, 20/12): the slot was not selected.
# `CARD Q` clears $BF44 and gives back the 40-column screen (COMX_card_api_analysis.md).
add("80 columns: CARD S4, text and PEEK of the page memory", ["CARD S4", "PRINT " + Q + "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789" + Q, "PRINT PEEK(@F800)"],
    "B. The board started like the box does (CARD S4): the shot of the MC6845 window shows the 70 characters on one line (80 columns)?", wait=30)
add("80 columns: CALL (@C010)", ["CALL (@C010)", "PRINT " + Q + "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789" + Q],
    "B. The start-up address of every card ($C010; the user's suggestion); CALL (@C011) of the manual left the window empty. The slot is not selected by this CALL.", wait=30)
add("80 columns: CARD S4, board RAM with PEEK, CARD Q", ["CARD S4", "PRINT " + Q + "ABC" + Q, "A=PEEK(@D000)", "B=PEEK(@D001)", "C=PEEK(@D002)", "D=PEEK(@D050)", "CARD Q", "PRINT A;" + Q + " " + Q + ";B;" + Q + " " + Q + ";C;" + Q + " " + Q + ";D"],
    "B. After CARD S4 and ABC: the video RAM @D000-@D7FF read with PEEK (65 66 67 if the cells go by 80); CARD Q gives back the 40-column screen where the values are printed.", wait=40)
add("80 columns: CARD S4, the page memory after printing the codes 0-15", ["CARD S4", "NEW", "10 DIM A(16),B(16)", "20 FOR N=0 TO 15", "30 CPOS(0,0)", "40 CLS", "50 CPOS(5,0)", "60 PRINT CHR$(N);",
    "70 A(N+1)=PEEK(@D000+400)", "80 B(N+1)=PEEK(@D000+401)", "90 NEXT", "100 CARD Q", "110 CPOS(0,0)", "120 CLS", "130 FOR N=1 TO 16", '140 PRINT N-1;" ";A(N);" ";B(N)', "150 NEXT", "160 GOTO 160", "RUN"],
    "B. The codes 0-15 printed on the board at row 5 column 0 (cell 400 of 80-cell rows) and read from @D000+400; CARD Q gives back the 40-column screen for the table.", wait=80)

add("80 columns: CARD S3, text", ["CARD S3", "PRINT " + Q + "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789" + Q],
    "B. Control of the slot number: the XML lists the 80-column ROM as `rom slot=3` (0-based?); CARD S3 in case the board is in the card slot 3.", wait=30)


# Fourth round (20/12/2026, user): the 16 programs "page memory after printing the codes a-a+15" write every code in the same cell. These programs write the 32 codes
# of a block in 32 different cells of row 5 (CPOS(5,N), cell 200+N of the page memory, rows of 40) and read each cell at once, so no later print can overwrite a cell
# that is not read yet; the table is printed after the loop.
for _g in range(8):
    _a = _g * 32
    add("page memory in one row: codes %d-%d" % (_a, _a + 31),
        ["NEW", "10 DIM A(32)", "20 CPOS(0,0)", "30 CLS", "40 FOR N=0 TO 31", "50 CPOS(5,N)", "60 PRINT CHR$(%d+N);" % _a, "70 A(N+1)=PEEK(@F800+200+N)", "80 NEXT",
         "90 CPOS(0,0)", "100 CLS", "110 FOR N=1 TO 32", '120 PRINT %d+N-1;":";A(N);" ";' % _a, "130 NEXT", "140 GOTO 140", "RUN"],
        "B. Each code is printed at row 5, column N (cell 200+N of the page memory, if it goes by rows of 40) and the cell is read at once with PEEK; the table code:value is printed after the loop (255 = empty cell, 32 = space).",
        wait=60)

# Fifth round (20/12/2026, user): CARD S4 works, the board is on and does not hang, but the first characters typed after it are lost (as after CALL (@C010): `:T "ABC` instead of PRINT).
# Empty lines after the start absorb the lost characters. After CARD Q the same may happen.
_PAD = ["", "", ""]
_T70 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
add("80 columns: CARD S4, empty lines, 70 characters, CARD Q", ["CARD S4"] + _PAD + ["PRINT " + Q + _T70 + Q, "CARD Q"] + _PAD + ["PRINT 7"],
    "B. Three empty lines after CARD S4 and after CARD Q should absorb the lost characters. The shot is the 40-column window, only the end (after CARD Q) is visible.", wait=40)
add("80 columns: CARD S4, empty lines, board RAM with PEEK, CARD Q", ["CARD S4"] + _PAD + ["PRINT " + Q + "ABC" + Q, "A=PEEK(@D000)", "B=PEEK(@D001)", "C=PEEK(@D002)", "D=PEEK(@D050)", "CARD Q"] + _PAD +
    ["PRINT A;" + Q + " " + Q + ";B;" + Q + " " + Q + ";C;" + Q + " " + Q + ";D"],
    "B. After CARD S4 and ABC the video RAM @D000-@D7FF is read with PEEK (65 66 67 if the cells go by 80), CARD Q, then the values are printed in the 40-column window.", wait=40)
add("80 columns: CARD S4, empty lines, count the lost characters", ["CARD S4"] + _PAD + ["PRINT " + Q + "1234567890" + Q, "A=PEEK(@D000)", "B=PEEK(@D001)", "C=PEEK(@D002)", "D=PEEK(@D00A)", "E=PEEK(@D050)", "CARD Q"] + _PAD +
    ["PRINT A;" + Q + " " + Q + ";B;" + Q + " " + Q + ";C;" + Q + " " + Q + ";D;" + Q + " " + Q + ";E"],
    "B. Same with the text 1234567890 (49 50 51 ... 48): which cells hold it, and does the cell 80 start the second row?", wait=40)
add("80 columns: CARD S4, empty lines, the codes 32-63 in one row, PEEK", ["CARD S4"] + _PAD + ["NEW", "10 DIM A(32)", "20 CPOS(0,0)", "30 CLS", "40 FOR N=0 TO 31", "50 CPOS(5,N)", "60 PRINT CHR$(32+N);", "70 A(N+1)=PEEK(@D000+400+N)", "80 NEXT",
    "90 CARD Q", "100 CPOS(0,0)", "110 CLS", "120 FOR N=1 TO 32", '130 PRINT 31+N;":";A(N);" ";', "140 NEXT", "150 GOTO 150", "RUN"],
    "B. On the board (80 columns) the codes 32-63 are printed at row 5, columns 0-31 (cell 400+N of the video RAM, rows of 80) and read at once from @D000; CARD Q gives back the 40-column screen for the table.", wait=80)
add("80 columns: CARD S4, empty lines, POKE and PEEK of the board RAM", ["CARD S4"] + _PAD + ["POKE @D000+800,65", "POKE @D000+801,66", "A=PEEK(@D000+800)", "B=PEEK(@D000+801)", "CARD Q"] + _PAD +
    ["PRINT A;" + Q + " " + Q + ";B"],
    "B. POKE of two cells of the board RAM (row 10) and read back: 65 66 if the RAM is plain memory.", wait=40)
add("80 columns: CARD S4, empty lines, CARD Q, the text of the 40 columns", ["CARD S4"] + _PAD + ["CARD Q"] + _PAD + ["PRINT " + Q + "BACK TO 40 COLUMNS" + Q, "PRINT PEEK(@BF44)"],
    "B. The way back: after CARD Q the 40-column window works again and $BF44 is 0 (cleared by CARD Q)?", wait=40)

# Sixth round (20/12/2026): the photo of the MC6845 window (results\\Cnnn.mc6845.png) shows the 80 columns: `:PT "ABC...` for PRINT "ABC..." (R, I, N lost, not only the first characters).
# Keys are fed by Emma at the addresses of <key_input> (0xc10c for the 80-column card, 0xc26e); the typed text is echoed, so the echo tells which keys arrive. No result is read from the 40-column window here.
_REM = "REM 0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
add("80 columns: which keys are lost, CARD S4 and 3 empty lines", ["CARD S4"] + _PAD + [_REM] * 4,
    "B. Four typed lines after CARD S4 and three empty lines; the photo of the MC6845 window (results\\Cnnn.mc6845.png) shows which characters arrive (the echo).", wait=25)
add("80 columns: which keys are lost, CARD S4 and 12 empty lines", ["CARD S4"] + [""] * 12 + [_REM] * 4,
    "B. As the case before with 12 empty lines: do the losses depend on the time after CARD S4?", wait=25)
add("80 columns: which keys are lost, CALL (@C010) and 3 empty lines", ["CALL (@C010)"] + _PAD + [_REM] * 4,
    "B. As the first case, the board started with CALL (@C010).", wait=25)
add("80 columns: which keys are lost, a line of A", ["CARD S4"] + _PAD + ["A" * 60, "B" * 60, "C" * 60],
    "B. Three lines of 60 equal characters: how many of each arrive (the losses by position)?", wait=25)
add("80 columns: which keys are lost, one key per line", ["CARD S4"] + _PAD + ["P", "R", "I", "N", "T", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
    "B. One character per line (each followed by CR): does every key arrive when the keys are spaced by a CR?", wait=25)

# Seventh round (20/12/2026, user, debugger): in the wait for a key of the 80-column board R3 (P=3) runs through C0BB, C0BC, C0BD, C0BE and C24E (sometimes other addresses). C0BB holds 00 (IDL) in 80column.1.1.bin:
# the board idles until an interrupt and the keys are read at other addresses than the ones of <key_input>. EXPERIMENT: those addresses are added to the list where Emma feeds a key.
for _x, _t in (("0xc0bb", "C0BB"), ("0xc0bb, 0xc0bc, 0xc0bd, 0xc0be", "C0BB-C0BE"), ("0xc0bb, 0xc0bc, 0xc0bd, 0xc0be, 0xc24e", "C0BB-C0BE and C24E")):
    add("80 columns: keys fed also at %s, REM lines" % _t, ["CARD S4"] + _PAD + [_REM] * 4,
        "B. As the case with 4 REM lines after CARD S4, with the key addresses %s added to <key_input>: the photo of the MC6845 window shows the echo." % _x, wait=25, key_input_extra=_x)
add("80 columns: keys fed also at C0BB-C0BE and C24E, one key per line", ["CARD S4"] + _PAD + ["P", "R", "I", "N", "T", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
    "B. One character per line, with the addresses C0BB-C0BE and C24E added to <key_input>.", wait=25, key_input_extra="0xc0bb, 0xc0bc, 0xc0bd, 0xc0be, 0xc24e")

# Eighth round (20/12/2026): the extra key addresses C0BB-C0BE/C24E changed nothing (C1170-C1173 = C1154/C1158). Maybe the keys arrive slowly (frame by frame) and 25 s is too short: same texts, 150 s.
add("80 columns: which keys are lost, 4 REM lines, wait 150 s", ["CARD S4"] + _PAD + [_REM] * 4,
    "B. As the case with 4 REM lines after CARD S4 and three empty lines, but the photo of the MC6845 window is taken after 150 s: do more keys arrive with time?", wait=150)
add("80 columns: which keys are lost, one key per line, wait 150 s", ["CARD S4"] + _PAD + ["P", "R", "I", "N", "T", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
    "B. One character per line, photo after 150 s.", wait=150)


# Ninth round (21/12/2026): trace3.log (typed by hand, no key lost: 15 INP 3 reads, each stored in $41A3 and printed). The loss shows only with the key file. For a trace of a key-file session
# the debugger must be open before CARD S4: 300 empty lines first (Emma feeds them one after another), then the usual test.
add("80 columns: key file with 300 empty lines before CARD S4 (for the debugger)", [""] * 300 + ["CARD S4"] + _PAD + [_REM] * 4,
    "B. For a trace with the debugger: the 300 empty lines give time to open the debugger (breakpoint 04D9, log) before CARD S4 and the REM lines; photo of the MC6845 window after 600 s.", wait=600)


# Tenth round (21/12/2026): trace4.log (debugger, key file): after the board is on, 9 keys '0'..'8' reach INP 3, each is stored in $41A3 (empty) and printed: nothing is lost from the port to the screen.
# The keys lost (REM and the empty lines) never reached the port: in the photo the lines start `:0123...` and `:EM 0123...`: the first keys after a CR are lost. Hypothesis: Emma presents a key at every interrupt even
# if the program is busy (CR = long job) and the routine drops a key when $41A3 is full. Leading spaces in front of each line as sacrificial keys: how many make the line safe?
for _k in (0, 4, 8, 16, 32):
    add("80 columns: lines with %d leading spaces" % _k, ["CARD S4"] + [""] * 8 + [" " * _k + "PRINT %d" % _n for _n in range(1, 7)],
        "B. Six lines `PRINT n` with %d leading spaces each after CARD S4 and eight empty lines: which lines are printed whole (the photo of the MC6845 window)?" % _k, wait=60)

# Seventh round (21/12/2026): C1206-C1210 show that 16 leading spaces on every line keep the line whole (the characters are lost just after a CR, the spaces absorb the loss).
# The cases C1148-C1153 are repeated with 16 spaces before every line typed after CARD S4 and after CARD Q.
_S = " " * 16
def _sp(lines):
    return [_S + l for l in lines]
add("80 columns: 16 spaces, 70 characters, CARD Q", ["CARD S4"] + _sp(["PRINT " + Q + _T70 + Q, "CARD Q", "PRINT 7"]),
    "B. As the first CARD S4 case of the round before, with 16 leading spaces on every line: the 70 characters are printed whole on one line of the 80-column window (photo of the MC6845 window)?", wait=40)
add("80 columns: 16 spaces, board RAM with PEEK, CARD Q", ["CARD S4"] + _sp(["PRINT " + Q + "ABC" + Q, "A=PEEK(@D000)", "B=PEEK(@D001)", "C=PEEK(@D002)", "D=PEEK(@D050)", "CARD Q",
    "PRINT A;" + Q + " " + Q + ";B;" + Q + " " + Q + ";C;" + Q + " " + Q + ";D"]),
    "B. After CARD S4 and ABC the video RAM @D000-@D7FF read with PEEK, 16 leading spaces on every line; the values are printed after CARD Q.", wait=40)
add("80 columns: 16 spaces, count the cells of 1234567890", ["CARD S4"] + _sp(["PRINT " + Q + "1234567890" + Q, "A=PEEK(@D000)", "B=PEEK(@D001)", "C=PEEK(@D002)", "D=PEEK(@D00A)", "E=PEEK(@D050)", "CARD Q",
    "PRINT A;" + Q + " " + Q + ";B;" + Q + " " + Q + ";C;" + Q + " " + Q + ";D;" + Q + " " + Q + ";E"]),
    "B. Same text 1234567890 (49 50 51 ... 48), 16 leading spaces on every line: which cells of the board RAM hold it?", wait=40)
add("80 columns: 16 spaces, the codes 32-63 in one row, PEEK", ["CARD S4"] + _sp(["NEW", "10 DIM A(32)", "20 CPOS(0,0)", "30 CLS", "40 FOR N=0 TO 31", "50 CPOS(5,N)", "60 PRINT CHR$(32+N);", "70 A(N+1)=PEEK(@D000+400+N)", "80 NEXT",
    "90 CARD Q", "100 CPOS(0,0)", "110 CLS", "120 FOR N=1 TO 32", '130 PRINT 31+N;":";A(N);" ";', "140 NEXT", "150 GOTO 150", "RUN"]),
    "B. As the case with the codes 32-63 in row 5 on the board, 16 leading spaces on every typed line; the codes are read at once from @D000 and printed after CARD Q.", wait=80)
add("80 columns: 16 spaces, POKE and PEEK of the board RAM", ["CARD S4"] + _sp(["POKE @D000+800,65", "POKE @D000+801,66", "A=PEEK(@D000+800)", "B=PEEK(@D000+801)", "CARD Q", "PRINT A;" + Q + " " + Q + ";B"]),
    "B. POKE of two cells of the board RAM (row 10) and read back with 16 leading spaces on every line: 65 66 if the RAM is plain memory.", wait=40)
add("80 columns: 16 spaces, CARD Q, the text of the 40 columns", ["CARD S4"] + _sp(["CARD Q", "PRINT " + Q + "BACK TO 40 COLUMNS" + Q, "PRINT PEEK(@BF44)"]),
    "B. The way back with 16 leading spaces on every line: after CARD Q the 40-column window works again and $BF44 is 0?", wait=40)


# Seventh round (20/12/2026, user, debugger): in the wait for a key of the 80-column board R3 (P=3) runs through C0BB, C0BC, C0BD, C0BE and C24E (sometimes other addresses). C0BB holds 00 (IDL) in 80column.1.1.bin:
# the board idles until an interrupt and the keys are read at other addresses than the ones of <key_input>. EXPERIMENT: those addresses are added to the list where Emma feeds a key.
for _x, _t in (("0xc0bb", "C0BB"), ("0xc0bb, 0xc0bc, 0xc0bd, 0xc0be", "C0BB-C0BE"), ("0xc0bb, 0xc0bc, 0xc0bd, 0xc0be, 0xc24e", "C0BB-C0BE and C24E")):
    add("80 columns: keys fed also at %s, REM lines" % _t, ["CARD S4"] + _PAD + [_REM] * 4,
        "B. As the case with 4 REM lines after CARD S4, with the key addresses %s added to <key_input>: the photo of the MC6845 window shows the echo." % _x, wait=150, key_input_extra=_x)
add("80 columns: keys fed also at C0BB-C0BE and C24E, one key per line", ["CARD S4"] + _PAD + ["P", "R", "I", "N", "T", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
    "B. One character per line, with the addresses C0BB-C0BE and C24E added to <key_input>.", wait=150, key_input_extra="0xc0bb, 0xc0bc, 0xc0bd, 0xc0be, 0xc24e")

# Eighth round (20/12/2026): the extra key addresses C0BB-C0BE/C24E changed nothing (C1170-C1173 = C1154/C1158). Maybe the keys arrive slowly (frame by frame) and 25 s is too short: same texts, 150 s.
add("80 columns: which keys are lost, 4 REM lines, wait 150 s", ["CARD S4"] + _PAD + [_REM] * 4,
    "B. As the case with 4 REM lines after CARD S4 and three empty lines, but the photo of the MC6845 window is taken after 150 s: do more keys arrive with time?", wait=150)
add("80 columns: which keys are lost, one key per line, wait 150 s", ["CARD S4"] + _PAD + ["P", "R", "I", "N", "T", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
    "B. One character per line, photo after 150 s.", wait=150)


# Ninth round (21/12/2026): trace3.log (typed by hand, no key lost: 15 INP 3 reads, each stored in $41A3 and printed). The loss shows only with the key file. For a trace of a key-file session
# the debugger must be open before CARD S4: 300 empty lines first (Emma feeds them one after another), then the usual test.
add("80 columns: key file with 300 empty lines before CARD S4 (for the debugger)", [""] * 300 + ["CARD S4"] + _PAD + [_REM] * 4,
    "B. For a trace with the debugger: the 300 empty lines give time to open the debugger (breakpoint 04D9, log) before CARD S4 and the REM lines; photo of the MC6845 window after 600 s.", wait=150)


# Tenth round (21/12/2026): trace4.log (debugger, key file): after the board is on, 9 keys '0'..'8' reach INP 3, each is stored in $41A3 (empty) and printed: nothing is lost from the port to the screen.
# The keys lost (REM and the empty lines) never reached the port: in the photo the lines start `:0123...` and `:EM 0123...`: the first keys after a CR are lost. Hypothesis: Emma presents a key at every interrupt even
# if the program is busy (CR = long job) and the routine drops a key when $41A3 is full. Leading spaces in front of each line as sacrificial keys: how many make the line safe?
for _k in (0, 4, 8, 16, 32):
    add("80 columns: lines with %d leading spaces" % _k, ["CARD S4"] + [""] * 8 + [" " * _k + "PRINT %d" % _n for _n in range(1, 7)],
        "B. Six lines `PRINT n` with %d leading spaces each after CARD S4 and eight empty lines: which lines are printed whole (the photo of the MC6845 window)?" % _k, wait=150)

# Eighth round (21/12/2026): C1215 lost characters even with 32 spaces; the same six cases with 32 spaces and a longer wait (the first part of the round before is not repeated). Seventh round (21/12/2026): C1206-C1210 show that 32 leading spaces on every line keep the line whole (the characters are lost just after a CR, the spaces absorb the loss).
# The cases C1148-C1153 are repeated with 32 spaces before every line typed after CARD S4 and after CARD Q.
_S32 = " " * 32
def _sp32(lines):
    return [_S32 + l for l in lines]
add("80 columns: 32 spaces, 70 characters, CARD Q", ["CARD S4"] + _sp32(["PRINT " + Q + _T70 + Q, "CARD Q", "PRINT 7"]),
    "B. As the first CARD S4 case of the round before, with 32 leading spaces on every line: the 70 characters are printed whole on one line of the 80-column window (photo of the MC6845 window)?", wait=150)
add("80 columns: 32 spaces, board RAM with PEEK, CARD Q", ["CARD S4"] + _sp32(["PRINT " + Q + "ABC" + Q, "A=PEEK(@D000)", "B=PEEK(@D001)", "C=PEEK(@D002)", "D=PEEK(@D050)", "CARD Q",
    "PRINT A;" + Q + " " + Q + ";B;" + Q + " " + Q + ";C;" + Q + " " + Q + ";D"]),
    "B. After CARD S4 and ABC the video RAM @D000-@D7FF read with PEEK, 32 leading spaces on every line; the values are printed after CARD Q.", wait=150)
add("80 columns: 32 spaces, count the cells of 1234567890", ["CARD S4"] + _sp32(["PRINT " + Q + "1234567890" + Q, "A=PEEK(@D000)", "B=PEEK(@D001)", "C=PEEK(@D002)", "D=PEEK(@D00A)", "E=PEEK(@D050)", "CARD Q",
    "PRINT A;" + Q + " " + Q + ";B;" + Q + " " + Q + ";C;" + Q + " " + Q + ";D;" + Q + " " + Q + ";E"]),
    "B. Same text 1234567890 (49 50 51 ... 48), 32 leading spaces on every line: which cells of the board RAM hold it?", wait=150)
add("80 columns: 32 spaces, the codes 32-63 in one row, PEEK", ["CARD S4"] + _sp32(["NEW", "10 DIM A(32)", "20 CPOS(0,0)", "30 CLS", "40 FOR N=0 TO 31", "50 CPOS(5,N)", "60 PRINT CHR$(32+N);", "70 A(N+1)=PEEK(@D000+400+N)", "80 NEXT",
    "90 CARD Q", "100 CPOS(0,0)", "110 CLS", "120 FOR N=1 TO 32", '130 PRINT 31+N;":";A(N);" ";', "140 NEXT", "150 GOTO 150", "RUN"]),
    "B. As the case with the codes 32-63 in row 5 on the board, 32 leading spaces on every typed line; the codes are read at once from @D000 and printed after CARD Q.", wait=150)
add("80 columns: 32 spaces, POKE and PEEK of the board RAM", ["CARD S4"] + _sp32(["POKE @D000+800,65", "POKE @D000+801,66", "A=PEEK(@D000+800)", "B=PEEK(@D000+801)", "CARD Q", "PRINT A;" + Q + " " + Q + ";B"]),
    "B. POKE of two cells of the board RAM (row 10) and read back with 32 leading spaces on every line: 65 66 if the RAM is plain memory.", wait=150)
add("80 columns: 32 spaces, CARD Q, the text of the 40 columns", ["CARD S4"] + _sp32(["CARD Q", "PRINT " + Q + "BACK TO 40 COLUMNS" + Q, "PRINT PEEK(@BF44)"]),
    "B. The way back with 32 leading spaces on every line: after CARD Q the 40-column window works again and $BF44 is 0?", wait=150)


# Ninth round (21/12/2026): C1235 (POKE @D000+800,65 after CARD S4) stops after the echo of the line: no READY, the next lines do not appear (60 s and 150 s). Hang or lost keys?
add("80 columns: 32 spaces, PRINT before and after a POKE", ["CARD S4"] + _sp32(["PRINT 1", "POKE @D000+800,65", "PRINT 2", "PRINT 3"]),
    "B. PRINT 1, then the POKE of the cell 800 of the board RAM, then PRINT 2 and PRINT 3: do the later lines still appear (a hang after the POKE, or lost keys)?", wait=60)
add("80 columns: 32 spaces, POKE of the cell 1200", ["CARD S4"] + _sp32(["PRINT 1", "POKE @D000+1200,65", "PRINT 2", "PRINT PEEK(@D000+1200)"]),
    "B. As the case before with the cell 1200 (row 15): the READY comes back? PEEK of the cell after the POKE.", wait=60)
add("80 columns: 32 spaces, POKE of the value read", ["CARD S4"] + _sp32(["PRINT 1", "A=PEEK(@D000+800)", "POKE @D000+800,A", "PRINT 2", "PRINT A"]),
    "B. The cell 800 is read and written back with the same value: does the POKE alone stop the board?", wait=60)

# Tenth round (21/12/2026): is the board hung for good after a POKE (C1240-C1242)? CARD Q at the end: the 40-column window shows whether the keys still arrive and whether BASIC answers.
add("80 columns: 32 spaces, POKE, then CARD Q and PRINT 7", ["CARD S4"] + _sp32(["PRINT 1", "POKE @D000+800,65", "", "", "", "CARD Q", "PRINT 7"]),
    "B. After the POKE three empty lines, then CARD Q and PRINT 7 (all with 32 spaces): the 40-column shot (F5) shows whether BASIC still reads keys after the POKE.", wait=60)
add("40 columns: POKE @D000+800 without the board", ["POKE @D000+800,65", "PRINT PEEK(@D000+800)", "PRINT 7"],
    "B. Without CARD S4 the same POKE of the address $D320 in the 40-column mode: READY and the value read back?", wait=30)

# Eleventh round (21/12/2026): does the board stop at every error message (suspected cause of the stop after POKE)?
add("80 columns: 32 spaces, error 1/0", ["CARD S4"] + _sp32(["PRINT 1", "PRINT 1/0", "PRINT 2", "PRINT 3"]),
    "B. An error that is not a POKE (division by zero) with the board on: is the error message printed and do PRINT 2 and PRINT 3 follow?", wait=60)
add("80 columns: 32 spaces, GOTO to a missing line", ["CARD S4"] + _sp32(["PRINT 1", "GOTO 999", "PRINT 2", "PRINT 3"]),
    "B. A second kind of error (line not found) with the board on.", wait=60)
add("80 columns: 32 spaces, syntax error", ["CARD S4"] + _sp32(["PRINT 1", "PRINT +*", "PRINT 2", "PRINT 3"]),
    "B. A syntax error with the board on.", wait=60)

# Twelfth round (21/12/2026, request of Emulatori F2 point 4): CPOS on the 80-column board moves only the 40-column cursor (INFERRED by the internal emulator); with the control in 40 columns.
add("80 columns: 32 spaces, CPOS(5,10) then PRINT X", ["CARD S4"] + _sp32(["NEW", "10 CPOS(5,10)", '20 PRINT "X"', "RUN"]),
    "B. Expected by the internal emulator: the X appears on the row after RUN at column 0 (the board keeps its own cursor), not at row 5 column 10.", wait=60)
add("40 columns: CPOS(5,10) then PRINT X (control)", ["NEW", "10 CPOS(5,10)", '20 PRINT "X"', "RUN"],
    "B. Control without the board: the X appears at row 5, column 10 of the 40-column screen?", wait=30)


# Thirteenth round (23/12/2026, request of Unicode): the inverse glyphs 0x80-0xFF of the 80-column board; ROM v1.1 (default) and v1.0 (slot3_rom); CNTL-B and CHR$(2) as the inverse mask
def _gl(lo, hi):
    return ["NEW", "10 CLS", "20 FOR N=%d TO %d:PRINT CHR$(N);:NEXT" % (lo, hi), "30 PRINT", "40 FOR N=0 TO %d:PRINT PEEK(@D000+N);%s %s;:NEXT" % (hi - lo, Q, Q), "RUN"]
def _gl7():
    return ["NEW", "10 CLS", "20 FOR N=128 TO 134:PRINT CHR$(N);%s|%s;:NEXT" % (Q, Q), "30 PRINT", "40 FOR N=0 TO 13:PRINT PEEK(@D000+N);%s %s;:NEXT" % (Q, Q), "RUN"]
_W = "B. Board on. The glyph row is read on the screen (photo) and the codes stored in the board RAM with PEEK: is the glyph the inverse of the code - 128? "
add("80 columns v1.1: 32 spaces, codes 128-134 each followed by |", ["CARD S4"] + _sp32(_gl7()), _W + "Codes 128-134 are output control codes of the board.", wait=90)
add("80 columns v1.1: 32 spaces, codes 135-191 in one row, PEEK", ["CARD S4"] + _sp32(_gl(135, 191)), _W + "Codes 135-191.", wait=90)
add("80 columns v1.1: 32 spaces, codes 192-255 in one row, PEEK", ["CARD S4"] + _sp32(_gl(192, 255)), _W + "Codes 192-255.", wait=90)
add("80 columns v1.0: 32 spaces, codes 135-191 in one row, PEEK", ["CARD S4"] + _sp32(_gl(135, 191)), _W + "ROM 80column.1.0.bin of the board.", wait=90, slot3_rom="80column.1.0.bin")
add("80 columns v1.0: 32 spaces, codes 192-255 in one row, PEEK", ["CARD S4"] + _sp32(_gl(192, 255)), _W + "ROM 80column.1.0.bin of the board; the glyphs 0xDC, 0xDF, 0xE3, 0xE5, 0xE7 have stray pixels in the v1.0 bitmaps.", wait=90, slot3_rom="80column.1.0.bin")
add("80 columns: 32 spaces, CNTL-B then PRINT ABC, CNTL-B, PRINT ABC", ["CARD S4"] + _sp32(["\x02", "PRINT " + Q + "ABC" + Q, "\x02", "PRINT " + Q + "ABC" + Q]),
    "B. Board on: CNTL-B (raw $02) is the inverse key of the manual. Are the typed line and the PRINT output inverse after the first CNTL-B, normal after the second?", wait=60)
add("80 columns: 32 spaces, PRINT CHR$(2) as inverse", ["CARD S4"] + _sp32(["PRINT CHR$(2);" + Q + "ABC" + Q + ";CHR$(2);" + Q + "DEF" + Q, "PRINT " + Q + "GHI" + Q]),
    "B. Board on: code 2 is in the output dispatch of the board (C29B). Does PRINT CHR$(2) toggle the inverse mask for the following characters?", wait=60)
add("80 columns: 32 spaces, CHR$(2) inverse and the stored codes", ["CARD S4"] + _sp32(["NEW", "10 CLS", "20 PRINT CHR$(2);" + Q + "ABC" + Q + ";CHR$(2);" + Q + "DEF" + Q, "30 PRINT", "40 FOR N=0 TO 5:PRINT PEEK(@D000+N);" + Q + " " + Q + ";:NEXT", "RUN"]),
    "B. Board on: the codes stored in the RAM of the board for inverse ABC and normal DEF (65 66 67 68 69 70 if the inverse is a glyph of its own, 193 194 195 ... if the mask is stored).", wait=60)


def main():
    cases = []
    for i, (t, k, w, wait, ex) in enumerate(CASES):
        c = {"id": "XG%d %s" % (i + 1, t), "machines": ["box"], "block": "B26-screen", "title": t, "description": w + " [observation: screenshot; no printer]",
             "raw_keys": k, "no_printer": True, "wait_s": wait, "screen_only": True, "covers": []}
        c.update(ex)
        cases.append(c)
    print("%d cases" % len(cases))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XG")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))


if __name__ == "__main__":
    sys.exit(main())
