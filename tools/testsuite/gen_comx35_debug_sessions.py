"""Writes the files for the hand-run Emma debugger sessions of the COMX-35 (tests/comx35/debugger/).
Run from the repository root: python3 tools/testsuite/gen_comx35_debug_sessions.py
Reads the XML of case C1246 (box, 80-column board) and writes one XML + one key file per session.
Nothing here touches the database, the site or the suite results."""
import os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SRC = os.path.join(ROOT, "tests", "comx35", "paste", "box", "B26-screen", "b2b_C1246.xml")
OUT = os.path.join(ROOT, "tests", "comx35", "debugger")
SP = " " * 32          # leading spaces absorb the keys lost right after a CR on the board (tests C1231-C1236)
SESSIONS = {
    "D01": ["CARD S4", SP + "GOTO 999"],
    "D02": ["CARD S4", SP + "POKE(@D320,65)"],
    "D03": ["CARD S4", SP + "0"],
    "D04": ["GOTO 999"],
    "D07": [],   # 29/12/2026: PC and the last 256 instructions while DOS CAT waits for the key after the 16th entry (key_input address for the suite); base: the XML of case C3079 (box with the disks)
    "D08": [],   # 29/12/2026: the same for the menu of USB MON; base: the XML of case C3121 (Superboard preset)
    "D09": [],   # 29/12/2026: the same for the menu of USB DMON; base: the XML of case C3121
    "D06": ["CARD P1"],   # 29/12/2026: R8 at CALL (@C040) (open question R8 of comx35-open.md; breakpoint 2C06 = GHI R8 of the CALL handler): the keys are typed by hand (-Hand)
    "D05": ["DOS"],   # 26/12/2026: the ports during DOS on the box (request of Emulatori 2026-12-26-1100): from the key to ERR CODE 126
    # K01/K02 (25/12/2026): not debugger sessions; the key file types a KEY loop, then the user presses keys by hand (no -Hand). K01 core 40 columns, K02 with the 80-column board.
    "K01": ["NEW", "10 K=KEY:IF K=0 THEN GOTO 10", "20 PRINT K", "30 GOTO 10", "RUN"],
    "K02": ["CARD S4"] + [SP + l for l in ["NEW", "10 K=KEY:IF K=0 THEN GOTO 10", "20 PRINT K", "30 GOTO 10", "RUN"]],
}
xml = open(SRC, encoding="utf-8").read()
BOX = os.path.join(ROOT, "tests", "comx35", "paste", "box", "B37-redo")
OTHER = {"D07": ("b2b_C3079.xml", "C3079"), "D08": ("b2b_C3121.xml", "C3121"), "D09": ("b2b_C3121.xml", "C3121")}   # sessions with another base XML (file of the exported block, id to replace)
os.makedirs(OUT, exist_ok=True)
for sid, lines in SESSIONS.items():
    x = xml.replace("C1246", sid)
    if sid in OTHER:
        x = open(os.path.join(BOX, OTHER[sid][0]), encoding="utf-8", newline="").read().replace(OTHER[sid][1], sid)
    open(os.path.join(OUT, f"b2b_{sid}.xml"), "w", encoding="utf-8", newline="").write(x)
    # hand variant: no <keyfile> block, the keys are typed by the user in the Emma window (Emma cannot be paused before the first key is fed)
    open(os.path.join(OUT, f"b2b_{sid}_hand.xml"), "w", encoding="utf-8", newline="").write(re.sub(r"\s*<keyfile>.*?</keyfile>", "", x, flags=re.S))
    open(os.path.join(OUT, f"{sid}.key.txt"), "w", encoding="ascii", newline="").write("\r\n" + "".join(l + "\r\n" for l in lines))
