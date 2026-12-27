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


# Fourteenth round (25/12/2026, request of the user): control codes of the 80-column board in the output dispatch ($C29B: 08 0C 11 02 14 06 0D 0A 86 80 81 82 83).
# CHR$(8) is CNTL-H (home and clear, manual p. 4); 128-131 and 134 are not described by any source read; the cursor variables $41DA (column), $41DB (row), $41DC/D (offset).
# The board RAM row 0 is read with PEEK(@D000+N) after a clear, so the glyph codes and the inverse mask are read at a known place.
_R3 = ["PRINT " + Q + "ROW1" + Q, "PRINT " + Q + "ROW2" + Q, "PRINT " + Q + "ROW3" + Q]
add("80 columns: 32 spaces, PRINT CHR$(8) clears and homes", ["CARD S4"] + _sp32(_R3 + ["PRINT CHR$(8);" + Q + "CCC" + Q]),
    "B. Board on: after three rows of text, PRINT CHR$(8) (CNTL-H of the manual: home and clear). Is the screen cleared and CCC at row 0, column 0?", wait=60)
for _n in (128, 129, 130, 131, 134):
    add("80 columns: 32 spaces, CHR$(%d) in a line" % _n, ["CARD S4"] + _sp32(_R3 + ["PRINT " + Q + "12345" + Q + ";CHR$(%d);" + Q + "X" + Q + ";CHR$(%d);" + Q + "Y" + Q]) if False else
        ["CARD S4"] + _sp32(_R3 + ["PRINT " + Q + "12345" + Q + ";CHR$(%d);" % _n + Q + "X" + Q + ";CHR$(%d);" % _n + Q + "Y" + Q]),
        "B. Board on: where do X and Y go after CHR$(%d) (cursor left, right, up, down, delete, return?). Rows ROW1-ROW3 are above the test line." % _n, wait=60)
add("80 columns: 32 spaces, cursor variables 41DA-41DD", ["CARD S4"] + _sp32(["PRINT CHR$(8);" + Q + "ABC" + Q, "PRINT PEEK(@41DA);" + Q + " " + Q + ";PEEK(@41DB);" + Q + " " + Q + ";PEEK(@41DC);" + Q + " " + Q + ";PEEK(@41DD)"]),
    "B. Board on: the column, row and offset of the cursor after a clear and ABC at the top. Does ABC then PRINT leave column 0 on the following row (the PEEK line is typed on row 2 or later)?", wait=60)
add("80 columns: 32 spaces, POKE the cursor column and row", ["CARD S4"] + _sp32(["PRINT CHR$(8);" + Q + "ABC" + Q, "POKE(@41DA,20)", "POKE(@41DB,10)", "PRINT " + Q + "X" + Q]),
    "B. Board on: after a clear, the column ($41DA) and the row ($41DB) are changed with POKE. Does the X appear at row 10, column 20, or does the cursor offset ($41DC/D) have to be changed too?", wait=60)
add("80 columns: 32 spaces, stored codes of 161, 193, 255 at row 0", ["CARD S4"] + _sp32(["PRINT CHR$(8);CHR$(161);CHR$(193);CHR$(255)", "PRINT PEEK(@D000);" + Q + " " + Q + ";PEEK(@D001);" + Q + " " + Q + ";PEEK(@D002)"]),
    "B. Board on: after a clear the codes 161, 193, 255 are written at row 0. The values read in the board RAM say if the glyph is stored as the code (161 193 255) or as the code minus 128 plus a mask (33 65 127).", wait=60)
add("80 columns: 32 spaces, stored codes of CHR$(2) inverse ABC and normal DEF at row 0", ["CARD S4"] + _sp32(["PRINT CHR$(8);CHR$(2);" + Q + "ABC" + Q + ";CHR$(2);" + Q + "DEF" + Q, "PRINT PEEK(@D000);" + Q + " " + Q + ";PEEK(@D001);" + Q + " " + Q + ";PEEK(@D002);" + Q + " " + Q + ";PEEK(@D003);" + Q + " " + Q + ";PEEK(@D004);" + Q + " " + Q + ";PEEK(@D005)"]),
    "B. Board on: the same as the CHR$(2) case of the round before, read at row 0 after a clear (65 66 67 68 69 70 if the inverse is a glyph of its own, 193 194 195 68 69 70 if the mask is stored).", wait=60)


# C1291 (stored codes of CHR$(2) inverse ABC) failed: the PEEK line was too long for the input line and was cut at `PEEK(@D00`. The same with variables, three short lines.
add("80 columns: 32 spaces, stored codes of CHR$(2) inverse ABC and normal DEF at row 0, short lines", ["CARD S4"] + _sp32(["PRINT CHR$(8);CHR$(2);" + Q + "ABC" + Q + ";CHR$(2);" + Q + "DEF" + Q, "A=PEEK(@D000):B=PEEK(@D001):C=PEEK(@D002)", "D=PEEK(@D003):E=PEEK(@D004):F=PEEK(@D005)", "PRINT A;B;C;D;E;F"]),
    "B. Board on: as the case before, with short lines (the long PEEK line was cut by the input line limit). 65 66 67 68 69 70 if the inverse is a glyph of its own, 193 194 195 68 69 70 if the mask is stored.", wait=60)


# Positioning the cursor of the 80-column board: C1289 showed that POKE of $41DA (column) and $41DB (row) alone does not move it; $41DC/D is the offset (high byte at $41DC: 406 = 1*256+150 in C1288).
# Row 20, column 30 = offset 1630 = 6*256+94. The program runs after RUN, so the offset is not changed by echoing a typed line.
add("80 columns: 32 spaces, POKE the cursor offset only (row 20, column 30)", ["CARD S4"] + _sp32(["PRINT CHR$(8);" + Q + "ABC" + Q, "NEW", "10 POKE(@41DC,6)", "20 POKE(@41DD,94)", "30 PRINT " + Q + "XY" + Q + ";", "40 PRINT " + Q + "Z" + Q, "RUN"]),
    "B. Board on: after a clear, a program changes only the offset $41DC/D to 1630 (row 20, column 30) and prints XY, then Z on the next line. Does XY appear at row 20, column 30?", wait=70)
add("80 columns: 32 spaces, POKE column, row and offset (row 20, column 30)", ["CARD S4"] + _sp32(["PRINT CHR$(8);" + Q + "ABC" + Q, "NEW", "10 POKE(@41DA,30)", "20 POKE(@41DB,20)", "30 POKE(@41DC,6)", "40 POKE(@41DD,94)", "50 PRINT " + Q + "XY" + Q + ";", "60 PRINT " + Q + "Z" + Q, "RUN"]),
    "B. Board on: as the case before, with the column ($41DA = 30) and the row ($41DB = 20) also set. Where do XY and Z appear, and does Z start at column 0 of row 21?", wait=70)


# POKE into the board RAM with the valid syntax (the earlier cases C1240-C1243 used `POKE @...`, which is a syntax error): `POKE(@D320,65)` is row 10, column 0 of the 80-column screen.
add("80 columns: 32 spaces, POKE(@D320,65) into the board RAM", ["CARD S4"] + _sp32(["POKE(@D320,65)", "PRINT PEEK(@D320)"]),
    "B. Board on, valid POKE syntax: does an A (65) appear at row 10, column 0 of the 80-column window, and does PEEK(@D320) give 65? The board prints READY and the prompt afterwards (no stop).", wait=60)


# Output codes 17 and 20 of the 80-column board (internal emulator, INFERRED): CHR$(17) leaves the ROM in a loop at $039A waiting for $41A3 <> 0 (a key?), no "CD" printed; CHR$(20) fills the screen with C.
add("80 columns: 32 spaces, PRINT AB CHR$(17) CD, then one more typed line", ["CARD S4"] + _sp32(["PRINT CHR$(8);" + Q + "AB" + Q + ";CHR$(17);" + Q + "CD" + Q, "Q", "PRINT " + Q + "OK" + Q]),
    "B. Board on: after AB the code 17 is printed; the next typed line (Q) arrives while the ROM may be waiting for a key. Does CD appear, does the machine stop, and is the Q echoed or eaten? Does the last line (PRINT OK) run?", wait=60)
add("80 columns: 32 spaces, PRINT AB CHR$(20) CD", ["CARD S4"] + _sp32(["PRINT CHR$(8);" + Q + "AB" + Q + ";CHR$(20);" + Q + "CD" + Q, "PRINT " + Q + "OK" + Q]),
    "B. Board on: what the code 20 does after AB (the internal emulator fills the screen with C). Does CD appear, is anything cleared or scrolled, does PRINT OK run?", wait=60)


# Emma (2026-12-26): CHR$(17) returns the output to the 40 columns (C1297), CHR$(20) starts the board diagnostic (C1298). Switching the board on again after CHR$(17):
add("80 columns: 32 spaces, CHR$(17) then CARD S4 again, then PRINT CD", ["CARD S4"] + _sp32(["PRINT CHR$(8);" + Q + "AB" + Q + ";CHR$(17)", "PRINT " + Q + "ON40" + Q, "CARD S4", "PRINT CHR$(8);" + Q + "CD" + Q]),
    "B. Board on: CHR$(17) returns the output to the 40 columns (ON40 appears there). After a new CARD S4, does the next print (CD after a clear) go to the 80-column window again, and is AB lost?", wait=60)


# D. Hardware seen in the B19 comparison (26/12/2026): the internal emulator differs from Emma on the DOS command (floppy-controller card), on reads of unmapped memory and on COLOR.
add("DOS alone, box (floppy controller)", ["DOS", "PRINT 1"], "D. C539 (V1.04 box): Emma prints the COMX DOS banner and ERR CODE 126. The same on the V1.00 box, and does PRINT 1 run afterwards?", wait=30)
add("DOS with an argument, box", ["DOS A", "PRINT 1"], "D. DOS followed by a name: banner, error code, and is the machine usable afterwards?", wait=30)
add("DOS in a program, box", ["NEW", "10 DOS", "20 PRINT " + Q + "AFTER" + Q, "RUN"], "D. DOS inside a program: banner, error code, does line 20 run?", wait=40)
for a in ("65535", "-1", "@FFFF", "@E000", "@C000", "@8000"):
    add("unmapped read PEEK(%s), box" % a, ["PRINT PEEK(%s)" % a, "PRINT PEEK(%s)" % (a if a[0] != "@" else a + "+0")], "D. Value read at an address with (probably) nothing mapped: C742 gave 255 for 65535 and -1 on Emma (V1.04, box); 0 on the internal emulator.", wait=25)
add("unmapped read PEEK(65535), bare COMX-35 PAL", ["PRINT PEEK(65535)", "PRINT PEEK(-1)", "PRINT PEEK(@FFFF)"], "D. The same read on the bare machine (no box, no cards).", base="bare_pal", shot_title=T)
add("unmapped read PEEK(65535), High Speed Direct Connect", ["PRINT PEEK(65535)", "PRINT PEEK(-1)", "PRINT PEEK(@FFFF)"], "D. The same read on the High Speed Direct Connect machine (V1.04).", base="hsdc", shot_title=T)
add("COLOR 0 to 15 in a program, box", ["NEW", "10 FOR I=0 TO 15", "20 COLOR(I)", "30 PRINT " + Q + "COL" + Q + ";I", "40 NEXT I", "RUN"], "D. C471: after COLOR on Emma the text turns red and no READY is visible. Which colours, and where does READY go?", wait=40)
add("COLOR out of range, box", ["COLOR(16)", "PRINT 1", "COLOR(-1)", "PRINT 2"], "D. COLOR with an argument out of range: error code, and the colour afterwards.", wait=25)
add("COLOR back to a visible colour, box", ["COLOR(1)", "PRINT " + Q + "ONE" + Q, "COLOR(7)", "PRINT " + Q + "SEVEN" + Q, "COLOR(12)", "PRINT " + Q + "TWELVE" + Q, "PRINT 1+1"], "D. COLOR then PRINT: is READY visible in every colour?", wait=30)


# E. Requests of comx35 (2026-12-26, messages 2030 and 2045), bare COMX-35 PAL (V1.03, no box): the `@` literal and PEEK, the 12 colours, CTONE with SCREEN.
BP = {"base": "bare_pal", "shot_title": T}
add("hex literal: PRINT @FFFF, @7FFF, #FF (bare)", ["PRINT @FFFF", "PRINT @7FFF", "PRINT #FF", "PRINT @FFFE"], "E. comx35: if PRINT @FFFF shows 32 or a negative number the literal is the cause of PEEK(@FFFF)=32; if 65535 or -1, PEEK is.", wait=25, **BP)
add("PEEK with hex literals near the top (bare)", ["PRINT PEEK(@FFFE)", "PRINT PEEK(@FFF0)", "PRINT PEEK(@7FFF)", "PRINT PEEK(-32768)", "PRINT PEEK(65534)"], "E. comx35: PEEK(@FFFE), @FFF0, @7FFF, -32768 and the decimal 65534.", wait=30, **BP)
add("PEEK hex against decimal (bare)", ["PRINT PEEK(@41CA)", "PRINT PEEK(16842)", "PRINT PEEK(@F800)", "PRINT PEEK(63488)", "PRINT PEEK(@8000)", "PRINT PEEK(32768)"], "E. comx35: the same address as hex literal and as decimal (@41CA = 16842, @F800 = 63488, @8000 = 32768).", wait=30, **BP)
add("COLOR 1 to 6, each followed by a print (bare)", sum([["COLOR(%d)" % i, "PRINT " + Q + "X%d" % i + Q] for i in range(1, 7)], []) + ["COLOR(1)", "PRINT " + Q + "Y" + Q], "E. comx35: four colours in each of three groups (n 1-4, 5-8, 9-12); does a line printed before change when COLOR(1) is set again?", wait=40, **BP)
add("COLOR 7 to 12, each followed by a print (bare)", sum([["COLOR(%d)" % i, "PRINT " + Q + "X%d" % i + Q] for i in range(7, 13)], []) + ["COLOR(1)", "PRINT " + Q + "Y" + Q], "E. comx35: the second half of the colours.", wait=40, **BP)
add("CTONE(1) then SCREEN(1) to SCREEN(8) (bare)", ["CTONE(1)"] + sum([["SCREEN(%d)" % i, "PRINT " + Q + "S%d" % i + Q] for i in range(1, 9)], []) + ["CTONE(0)", "PRINT " + Q + "OFF" + Q], "E. comx35: with CTONE on, which SCREEN values make the echo of the typed line invisible?", wait=45, **BP)


# F. Redesign of the colour and PEEK cases of E (user, 26/12/2026): COLOR, CTONE and SCREEN re-assign the colour codes at once, so a screenshot shows only the last
#    setting: one case per setting, with CPOS(0,0):CLS first on one line (CLS clears from the cursor; a CR between the two moves the cursor down) and a few short lines, so that nothing scrolls off the screen (C1316 lost the first rows).
add("PEEK hex against decimal, below F000 (bare)", ["CPOS(0,0):CLS", "PRINT PEEK(@41CA);" + Q + " " + Q + ";PEEK(16842)", "PRINT PEEK(@8000);" + Q + " " + Q + ";PEEK(32768)", "PRINT PEEK(@BFFF);" + Q + " " + Q + ";PEEK(49151)", "PRINT PEEK(@E000);" + Q + " " + Q + ";PEEK(57344)", "PRINT PEEK(@EFFF);" + Q + " " + Q + ";PEEK(61439)"], "F. Four values per line: hex then decimal of the same address.", wait=30, **BP)
add("PEEK hex against decimal, F000 and above (bare)", ["CPOS(0,0):CLS", "PRINT PEEK(@F000);" + Q + " " + Q + ";PEEK(61440)", "PRINT PEEK(@F3FF);" + Q + " " + Q + ";PEEK(62463)", "PRINT PEEK(@F400);" + Q + " " + Q + ";PEEK(62464)", "PRINT PEEK(@F7FF);" + Q + " " + Q + ";PEEK(63487)", "PRINT PEEK(@FFFF);" + Q + " " + Q + ";PEEK(65535)"], "F. C1315/C1316: @F800 and above give 32 as hex and 255 as decimal; where does it start?", wait=30, **BP)
for n in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16):
    add("COLOR(%d), one setting (bare)" % n, ["CPOS(0,0):CLS", "COLOR(%d)" % n, "PRINT " + Q + "COLOR %d" % n + Q, "PRINT " + Q + "ABCDEFGHIJ" + Q], "F. The colour of the text printed after COLOR(%d); the screenshot shows only this setting." % n, wait=25, **BP)
add("COLOR out of range (16, -1), one screen (bare)", ["CPOS(0,0):CLS", "COLOR(16)", "PRINT " + Q + "AFTER 16" + Q, "COLOR(-1)", "PRINT " + Q + "AFTER -1" + Q], "F. Error code (if any) and colour after an argument out of range; replaces C1312.", wait=25, **BP)
# SCREEN(1..8) and CTONE with SCREEN are not repeated: the 20 static screenshots of 4/12/2026 (data/sources/comx35/ctone_*.png) cover them.


# G. Request of comx35 (2026-12-26, message 2140, point 2): CNTL+T (raw $14, the manual's diagnostic key) from the keyboard on the 80-column board, then CNTL+Q (raw $11) while it runs.
add("80 columns: 32 spaces, CNTL+T, then 30 empty lines and CNTL+Q, then PRINT OK", ["CARD S4"] + _sp32(["\x14"] + [""] * 30 + ["\x11", "PRINT " + Q + "OK" + Q]),
    "G. CNTL+T (raw $14) typed on the board: does the diagnostic start (as CHR$(20) did in C1298)? 30 empty lines later CNTL+Q (raw $11): does the diagnostic stop, which window is on screen, does PRINT OK run? No RESET.", wait=90)
add("80 columns: 32 spaces, CNTL+T alone", ["CARD S4"] + _sp32(["\x14"]),
    "G. CNTL+T (raw $14) typed on the board and nothing after it: what is on the 80-column window and on the 40-column screen after the wait?", wait=60)
add("80 columns: 32 spaces, CNTL+T, then 200 empty lines and CNTL+Q, then PRINT OK", ["CARD S4"] + _sp32(["\x14"] + [""] * 200 + ["\x11", "PRINT " + Q + "OK" + Q]),
    "G. The same with a long delay before CNTL+Q: does the diagnostic end by itself (a stop key is not needed), and is CNTL+Q then taken as the return to 40 columns?", wait=150)


# H. Requests of emulatori (1830, points 2, 3, 5) and comx35 (2140, point 4), 26/12/2026. No debugger: the memory is dumped with PEEK in direct mode.
# H1 - PEEK at more addresses and the state test for the 32 of C1315/C1316 (bare COMX-35 PAL).
add("PEEK more addresses, hex and decimal, after a clear (bare)", ["CPOS(0,0):CLS", "PRINT PEEK(@FFFD);" + Q + " " + Q + ";PEEK(65533)", "PRINT PEEK(@FF00);" + Q + " " + Q + ";PEEK(65280)", "PRINT PEEK(@0000);" + Q + " " + Q + ";PEEK(0)", "PRINT PEEK(@0001);" + Q + " " + Q + ";PEEK(1)", "PRINT PEEK(@4000);" + Q + " " + Q + ";PEEK(16384)", "PRINT @FFFF"],
    "H. emulatori point 2: PEEK(@FFFD), @FF00, @0000, @0001, @4000 with the decimal form, and PRINT @FFFF.", wait=30, **BP)
add("PEEK @F800 and 63488 without and with a clear (bare)", ["PRINT PEEK(@F800);" + Q + " " + Q + ";PEEK(63488)", "CPOS(0,0):CLS", "PRINT PEEK(@F800);" + Q + " " + Q + ";PEEK(63488)"],
    "H. C1316 gave 32 (hex) and 255 (decimal) with the screen not cleared; C1321 gave 255 255 after CPOS(0,0) and CLS. The same pair here, first on the fresh screen, then after the clear: is the 32 a matter of the screen state?", wait=30, **BP)
# H2 - serial stream of the HSDC machine (V1.04): the bytes go to serial.bin of each case (the user copies them, see PROCEDURE).
HS = {"base": "hsdc", "shot_title": T}
add("HSDC PSAVE of 10 PRINT 2", ["10 PRINT 2", "PSAVE"], "H. emulatori point 3: the PSAVE of 10 PRINT 1 started with 0E; does the first byte depend on the program?", wait=40, **HS)
add("HSDC PSAVE of a three-line program", ["10 PRINT 1", "20 PRINT 2", "30 PRINT 3", "PSAVE"], "H. PSAVE of a longer program: length and first byte.", wait=40, **HS)
add("HSDC DSAVE of A=6", ["A=6", "DSAVE"], "H. emulatori point 3: the DSAVE of A=5 started with 09; does the first byte depend on the value?", wait=40, **HS)
add("HSDC PSAVE of 10 PRINT 1 again", ["10 PRINT 1", "PSAVE"], "H. The same program as C1091 in a new run: is the whole stream (first byte 0E) the same?", wait=40, **HS)
add("HSDC DSAVE of A=5 again", ["A=5", "DSAVE"], "H. The same variable as C1092 in a new run: is the stream (first byte 09) the same?", wait=40, **HS)
add("HSDC PSAVE with a name", ["10 PRINT 1", "PSAVE " + Q + "X" + Q], "H. emulatori point 3: does PSAVE take a name; error code or stream?", wait=40, **HS)
# H3 - the pointers $4290-$42D0 and $4400-$4440 after PLOAD / DLOAD (the file of C1091 = XR164, of C1092 = XR165): dumped with PEEK after the load.
_D = ["CPOS(0,0):CLS", "FOR I=0 TO 63:PRINT PEEK(@4290+I);" + Q + " " + Q + ";:NEXT", "PRINT", "FOR I=0 TO 63:PRINT PEEK(@4400+I);" + Q + " " + Q + ";:NEXT"]
add("HSDC memory $4290 and $4400 at start", list(_D), "H. emulatori point 5 / comx35 point 4: the dump before any load (64 bytes from $4290, then 64 from $4400).", wait=40, **HS)
add("HSDC PLOAD of the PSAVE file, then dump", ["PLOAD"] + _D, "H. PLOAD of the file of C1091 (ERR CODE 57 on Emma): the pointers after the failed load.", wait=60, serial_from="XR164 serial PSAVE of a program", **HS)
add("HSDC PLOAD, NEW, LIST, then dump", ["PLOAD", "NEW", "LIST"] + _D, "H. comx35 point 4: after the failed PLOAD, NEW and LIST (LIST printed 0 and ERR CODE 24 in C1093): the pointers.", wait=60, serial_from="XR164 serial PSAVE of a program", **HS)
add("HSDC DLOAD of the DSAVE file, then dump", ["DLOAD"] + _D, "H. DLOAD of the file of C1092: the pointers after the load.", wait=60, serial_from="XR165 serial DSAVE of a variable", **HS)
add("HSDC DLOAD, NEW, LIST, then dump", ["DLOAD", "NEW", "LIST"] + _D, "H. comx35 point 4: DLOAD, NEW, LIST and the pointers.", wait=60, serial_from="XR165 serial DSAVE of a variable", **HS)


# I. COMX BASIC rule of comx35 (2235): the argument of COLOR is not range-checked; the predicted values 14, 15, 17 are run (one case each, one setting each).
for n in (14, 15, 17):
    add("COLOR(%d), one setting (bare)" % n, ["CPOS(0,0):CLS", "COLOR(%d)" % n, "PRINT " + Q + "COLOR %d" % n + Q, "PRINT " + Q + "ABCDEFGHIJ" + Q], "I. comx35 predicts the pair of COLOR(%d) = %s." % (n, {14: "COLOR(10)", 15: "COLOR(11)", 17: "COLOR(9)"}[n]), wait=25, **BP)

# J. Superboard V1.2 (Emma preset superboard.xml, base "superboard"): the reset screen waits for the command A (BASIC); the first CR of the key file is ignored there.
SB = {"base": "superboard", "shot_title": T}
add("Superboard: reset screen only", [], "J. The screen after power-up, before any command (which editor, which messages).", wait=20, **SB)
add("Superboard: A, PRINT 1", ["A", "PRINT 1"], "J. The command A starts BASIC: banner, prompt, and the first PRINT.", wait=40, **SB)
add("Superboard: USB VER", ["A", "USB VER"], "J. Version of the firmware (the manual says build 200).", wait=40, **SB)
add("Superboard: USB CLS after two prints", ["A", "PRINT 1", "PRINT 2", "USB CLS", "PRINT 3"], "J. comx35 open point: does USB CLS clear the screen (from the cursor or all)?", wait=40, **SB)
add("Superboard: USB AIBO", ["A", "USB AIBO", "PRINT 1"], "J. comx35 open point: effect of USB AIBO and the answer afterwards.", wait=40, **SB)
add("Superboard: USB HELP", ["A", "USB HELP"], "J. The help text of the firmware (bank 2).", wait=40, **SB)
add("Superboard: USB PLOAD of a missing file", ["A", "USB PLOAD," + Q + "NOSUCH" + Q, "PRINT 1"], "J. organizzazione: the error of the firmware when the PC link has no such file: message, and does the program (PRINT 1) go on?", wait=60, **SB)
add("Superboard: USB PLOAD into a string variable", ["A", "A$=USB PLOAD," + Q + "NOSUCH" + Q, "PRINT 1", "PRINT A$"], "J. organizzazione: the string variable in front of a USB command traps the message (user said so, manual V1.2 p. 95): is the message in A$ and does the program go on?", wait=60, **SB)
add("Superboard: USB command with a wrong argument count", ["A", "USB RTCFT", "PRINT 1"], "J. organizzazione: an argument error on a command that returns no string: message, and does PRINT 1 run?", wait=40, **SB)

# K. F&M machine (Emma preset fdc-print-32k-eprom.xml, base "fm_eprom": box ROM F&M 3.20, F&M EPROM board, F&M printer card); box_rom swaps the box ROM for 3.10.
FM = {"base": "fm_eprom", "shot_title": T}
add("F&M box ROM 3.20: start screen", [], "K. comx35 open point: the banner of the F&M box ROM 3.20 (F&M BASIC V3.xx? prompt OK?).", wait=20, **FM)
add("F&M box ROM 3.20: PRINT 1, CARD M, FOO", ["PRINT 1", "CARD M", "FOO", "PRINT 2"], "K. comx35: PRINT 1; CARD M gives ERROR; an unknown word gives ERR CODE 21; does PRINT 2 run afterwards?", wait=40, **FM)
add("F&M box ROM 3.20: CALL (@C000)", ["CALL (@C000)"], "K. comx35: the EPROM switchboard program is started by CALL (@C000) (inferred): which program starts?", wait=40, **FM)
add("F&M box ROM 3.10: start screen", [], "K. The same start screen with the box ROM 3.10 (15 bytes differ from 3.20).", wait=20, box_rom="f&m.expansion.3.1.bin", **FM)
add("F&M box ROM 3.10: PRINT 1, CARD M, FOO", ["PRINT 1", "CARD M", "FOO", "PRINT 2"], "K. The same test with the box ROM 3.10.", wait=40, box_rom="f&m.expansion.3.1.bin", **FM)


# L. Repeats after the runs of C1357-C1386 (26/12/2026). The direct-mode FOR of C1365-C1369 gave ERR CODE 11: the pointers are read with PRINT PEEK lines now.
# The Superboard preset starts in BASIC (banner, F&M SCREEN EDITOR V2.00): no command A (the A of C1374-C1381 was a syntax error); the cases below do not send it.
add("PEEK @F800 and 63488 on a fresh screen (bare)", ["PRINT PEEK(@F800);" + Q + " " + Q + ";PEEK(63488)"], "L. C1358 cleared the screen before the second line and lost the first result. Here only the first line, on the fresh screen (C1316 gave 32 and 255).", wait=25, **BP)
_P = ["PRINT PEEK(@4281),PEEK(@4282),PEEK(@4283),PEEK(@4284)", "PRINT PEEK(@4290),PEEK(@4291),PEEK(@4292),PEEK(@4293)", "PRINT PEEK(@4294),PEEK(@4295),PEEK(@4298),PEEK(@4299)", "PRINT PEEK(@429A),PEEK(@429B),PEEK(@429C),PEEK(@429D)"]
add("HSDC pointers $4281-$429D at start", ["CPOS(0,0):CLS"] + _P, "L. emulatori point 5 / comx35 point 4: the BASIC pointers (DEFUS $4281, EOP $4283, string $4292, array $4294, $4298/$4299, $429D) before any load.", wait=40, **HS)
add("HSDC PLOAD of the PSAVE file, then pointers", ["PLOAD", "CPOS(0,0):CLS"] + _P, "L. PLOAD of the file of C1091 (ERR CODE 57): the pointers after the failed load.", wait=60, serial_from="XR164 serial PSAVE of a program", **HS)
add("HSDC PLOAD, NEW, LIST, then pointers", ["PLOAD", "NEW", "LIST", "CPOS(0,0):CLS"] + _P, "L. comx35 point 4: after the failed PLOAD, NEW and LIST.", wait=60, serial_from="XR164 serial PSAVE of a program", **HS)
add("HSDC DLOAD of the DSAVE file, then pointers", ["DLOAD", "CPOS(0,0):CLS"] + _P, "L. DLOAD of the file of C1092: the pointers after the load.", wait=60, serial_from="XR165 serial DSAVE of a variable", **HS)
add("HSDC DLOAD, NEW, LIST, then pointers", ["DLOAD", "NEW", "LIST", "CPOS(0,0):CLS"] + _P, "L. comx35 point 4: DLOAD, NEW, LIST and the pointers.", wait=60, serial_from="XR165 serial DSAVE of a variable", **HS)
add("Superboard: USB error in a program, no string variable", ["NEW", "10 USB PLOAD," + Q + "NOSUCH" + Q, "20 PRINT 1", "RUN"], "L. organizzazione: without a string variable the error of the firmware stops the program (user): is PRINT 1 (line 20) reached?", wait=60, **SB)
add("Superboard: USB error in a program, string variable", ["NEW", "10 A$=USB PLOAD," + Q + "NOSUCH" + Q, "20 PRINT 1", "30 PRINT A$", "RUN"], "L. organizzazione: with the string variable the message goes in A$ and the program goes on (C1380 showed it in direct mode).", wait=60, **SB)
add("Superboard: USB RTCFT error in a program", ["NEW", "10 USB RTCFT", "20 PRINT 1", "RUN"], "L. organizzazione: PARENTHESES MISSING IN ARGUMENT (C1381) inside a program: does it stop?", wait=40, **SB)


# M. The 21 syntax forms with evidence INFERRED (data/sources/comx35/coverage_inferred_forms.csv; texts from comx35 2026-12-26 2125). Short output after a full clear.
CL = "CPOS(0,0):CLS"
add("forms: comparison operators on numbers", [CL, "PRINT 1=1;2=1", "PRINT 1<>1;1<>2", "PRINT 2>1;1>2", "PRINT 1<2;2<1", "PRINT 2>=2;1>=2", "PRINT 1<=1;2<=1"], "M. forms 502080-502087: result values of = <> > < >= <= (true/false codes).", wait=25, **BP)
add("forms: comparison operators on strings", [CL, "PRINT " + Q + "A" + Q + "=" + Q + "A" + Q + ";" + Q + "A" + Q + "=" + Q + "B" + Q, "PRINT " + Q + "A" + Q + "<>" + Q + "B" + Q, "PRINT " + Q + "B" + Q + ">" + Q + "A" + Q + ";" + Q + "A" + Q + ">" + Q + "B" + Q, "PRINT " + Q + "A" + Q + "<" + Q + "B" + Q + ";" + Q + "B" + Q + "<" + Q + "A" + Q, "PRINT " + Q + "B" + Q + ">=" + Q + "B" + Q + ";" + Q + "A" + Q + ">=" + Q + "B" + Q, "PRINT " + Q + "A" + Q + "<=" + Q + "A" + Q + ";" + Q + "B" + Q + "<=" + Q + "A" + Q], "M. forms 502080-502087 on strings.", wait=25, **BP)
add("forms: STR$", [CL, "PRINT STR$(12)", "PRINT STR$(-3.5)", "A$=STR$(7):PRINT A$;" + Q + "|" + Q, "PRINT LEN(STR$(100))"], "M. form 502064 STR$ (expr): text produced, sign and leading space.", wait=25, **BP)
add("forms: MEM at start (bare)", [CL, "PRINT MEM"], "M. form 502066 MEM: value after power-on on the bare machine.", wait=20, **BP)
add("forms: MEM after DIM (bare)", [CL, "PRINT MEM", "DIM A(100)", "PRINT MEM"], "M. form 502066 MEM: value before and after DIM A(100).", wait=20, **BP)
add("forms: MEM at start (box)", [CL, "PRINT MEM"], "M. form 502066 MEM: value on the box machine (80-column card).", wait=20)
add("forms: FORMAT without argument", [CL, "PRINT 1/3", "FORMAT", "PRINT 1/3"], "M. form 502018 FORMAT [N]: FORMAT alone.", wait=20, **BP)
add("forms: FORMAT 3", [CL, "FORMAT 3", "PRINT 1/3", "PRINT 22/7"], "M. form 502018 FORMAT N with N=3.", wait=20, **BP)
add("forms: FORMAT 0", [CL, "FORMAT 0", "PRINT 1/3"], "M. form 502018 FORMAT N with N=0.", wait=20, **BP)
add("forms: USR(@C000)", [CL, "PRINT USR(@C000)"], "M. form 502058 USR (expr): call of $C000 (expansion area); does it return?", wait=25, **BP)
add("forms: CALL (@C000)", [CL, "CALL (@C000)", "PRINT 1"], "M. form 502089 CALL: manual form CALL (@addr).", wait=25, **BP)
add("forms: CALL (@C000,1,2)", [CL, "CALL (@C000,1,2)", "PRINT 1"], "M. form 502089 CALL: manual form with arguments.", wait=25, **BP)
add("forms: CALL 49152", [CL, "CALL 49152", "PRINT 1"], "M. form 502089 CALL expr (database form, no parentheses).", wait=25, **BP)
add("forms: TOUT (bare)", [CL, "TOUT", "PRINT 1"], "M. form 502096 TOUT alone on the bare machine.", wait=25, **BP)
add("forms: POUT (bare, no printer)", [CL, "POUT", "PRINT 1"], "M. form 502098 POUT without a printer card.", wait=25, **BP)
add("forms: POUT (box, parallel printer)", [CL, "POUT", "PRINT 1"], "M. form 502098 POUT on the box machine.", wait=25)
add("forms: CARD S4 (box)", [CL, "CARD S4"], "M. form 592023 CARD Sn on the box firmware.", wait=25)
add("forms: CARD P1 (box)", [CL, "CARD P1"], "M. form 592023 CARD Pm on the box firmware.", wait=25)
add("forms: CARD (box, no argument)", [CL, "CARD"], "M. form 592023 CARD alone.", wait=25)
add("forms: HSDC BAUD (no signal)", [CL, "BAUD"], "M. form 512000 BAUD alone, no serial signal.", wait=40, **HS)
add("forms: HSDC PLOAD (no signal)", [CL, "PLOAD"], "M. form 512002 PLOAD alone, no serial signal.", wait=40, **HS)
add("forms: HSDC DLOAD (no signal)", [CL, "DLOAD"], "M. form 512004 DLOAD alone, no serial signal.", wait=40, **HS)
add("forms: Superboard FORMAT/MEM", [CL, "PRINT MEM", "FORMAT 3", "PRINT 1/3"], "M. forms 502066 and 502018 on the Superboard core V1.02.", wait=30, **SB)


# N. The comparison operators work only inside IF (C1704/C1705: in PRINT the first operand is printed, then ERR CODE 30). Each case: IF true, IF false, END.
for _op, _t, _f in (("=", "1=1", "1=2"), ("<>", "1<>2", "1<>1"), (">", "2>1", "1>2"), ("<", "1<2", "2<1"), (">=", "2>=2", "1>=2"), ("<=", "1<=1", "2<=1")):
    add("forms: IF with %s on numbers" % _op, ["NEW", "10 IF %s THEN PRINT %sTRUE%s" % (_t, Q, Q), "20 IF %s THEN PRINT %sFALSE%s" % (_f, Q, Q), "30 PRINT %sEND%s" % (Q, Q), "CPOS(0,0):CLS", "RUN"], "N. forms 502080-502087 on numbers: %s must print TRUE and %s must not print FALSE." % (_t, _f), wait=25, **BP)
for _op, _t, _f in (("=", '"A"="A"', '"A"="B"'), ("<>", '"A"<>"B"', '"A"<>"A"'), (">", '"B">"A"', '"A">"B"'), ("<", '"A"<"B"', '"B"<"A"'), (">=", '"B">="B"', '"A">="B"'), ("<=", '"A"<="A"', '"B"<="A"')):
    add("forms: IF with %s on strings" % _op, ["NEW", "10 IF %s THEN PRINT %sTRUE%s" % (_t, Q, Q), "20 IF %s THEN PRINT %sFALSE%s" % (_f, Q, Q), "30 PRINT %sEND%s" % (Q, Q), "CPOS(0,0):CLS", "RUN"], "N. forms 502080-502087 on strings: %s must print TRUE and %s must not print FALSE." % (_t, _f), wait=25, **BP)


# O. IF with strings: a literal against a literal gave ERR CODE 9 AT LINE 10 (C1733-C1738). The same with string variables (A$="A", B$="B"), then literal against variable.
for _op, _t, _f in (("=", "A$=A$", "A$=B$"), ("<>", "A$<>B$", "A$<>A$"), (">", "B$>A$", "A$>B$"), ("<", "A$<B$", "B$<A$"), (">=", "B$>=B$", "A$>=B$"), ("<=", "A$<=A$", "B$<=A$")):
    add("forms: IF with %s on string variables" % _op, ["NEW", "10 A$=%sA%s:B$=%sB%s" % (Q, Q, Q, Q), "20 IF %s THEN PRINT %sTRUE%s" % (_t, Q, Q), "30 IF %s THEN PRINT %sFALSE%s" % (_f, Q, Q), "40 PRINT %sEND%s" % (Q, Q), "CPOS(0,0):CLS", "RUN"], "O. forms 502080-502087 on string variables: %s must print TRUE and %s must not print FALSE." % (_t, _f), wait=25, **BP)
add("forms: IF string variable against a literal", ["NEW", "10 A$=%sA%s" % (Q, Q), "20 IF A$=%sA%s THEN PRINT %sTRUE%s" % (Q, Q, Q, Q), "30 IF %sA%s=A$ THEN PRINT %sTRUE2%s" % (Q, Q, Q, Q), "40 PRINT %sEND%s" % (Q, Q), "CPOS(0,0):CLS", "RUN"], "O. a variable against a literal and a literal against a variable.", wait=25, **BP)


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
