"""BASIC 2 BASIC - COMX BASIC V1.04 (High Speed Direct Connect) for the COMX-35 (layer COMX35_V104_layer, dialect COMX35_BASIC_V104).

Generates data/comx35_v104.sql:   python data/comx35_v104.py
Needs data/comx35.sql loaded first (build_database.py reads data/*.sql in name order).
ID block: the COMX-35 block, sub-block 510000+ (the end of the core block; asked to Organizzazione to register it).

What the layer holds (request of Tassonomia / the user, 2026-12-13): the ROMs comx.1.04_hsdc.1.00_pal/ntsc.bin and comix.1.04_hsdc.1.00_pal/ntsc.bin
(16 KB each) against the V1.03 ROM comx35.1.3.bin. Evidence: the banner and the behaviour of BAUD on the Emma 02 (TESTED); everything else is read from the
code by byte comparison and disassembly (INFERRED). BAUD was NOT run with a real serial signal. Examples written here start with verified = 0.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
from comx35 import S, K, q, row

D = c.ID + 10000
DIALECT_V104 = D + 1
L_V104 = D + 2
SRC_ROM, SRC_EMMA = D + 101, D + 102
KW_BAUD = D + 10

SOURCES = [
    (SRC_ROM, "COMX BASIC V1.04 ROMs (comx.1.04_hsdc.1.00_pal/ntsc.bin, comix.1.04_hsdc.1.00_pal/ntsc.bin)", "COMX World Operations",
     "Emma 02 project (data/Comx)", None, "OTHER", None,
     "16,384 bytes each at `$0000`. md5: comx PAL 125dde2b9cb99f490d3f65f3f95432bc, comx NTSC 26dc2114b4e8310eaa37fe906be9b3f2, comix PAL "
     "363c2a9e5c90a5d155bbaf1baa0221f5, comix NTSC 6fb5dd326df651ce0c56f958803fc4e7 (comix and comx differ by 2 bytes, PAL and NTSC by 18). Compared "
     "with comx35.1.3.bin (07d70fdf88caac196ac53d392f02e7d0): about 950 bytes differ in 22 zones. Read by byte comparison and disassembly, nothing else."),
    (SRC_EMMA, "Emma 02 run of the V1.04 ROM (configuration pal_high_speed_direct_connect.xml)", "Claude (COMX-35 chat)",
     "Emma 02 project (data/Xml/Comx)", 2026, "OTHER", None,
     "2026-12-12: the configuration loads comix.1.04_hsdc.1.00_pal.bin and a VT100 terminal on the Q output and the EF4 input (9600 baud). The start-up "
     "screen shows the COMX logo, `PAL BASIC V1.04` and `HIGH SPEED DIRECT CONNECT V1.00`, then `READY`. `BAUD` typed with no signal on the input "
     "does not return to `READY` (still waiting after 10 s). No serial signal was sent."),
]
LAYER = dict(id=L_V104, code="COMX35_V104_layer", name="COMX BASIC V1.04 (High Speed Direct Connect)", kind="LAYER",
             author="COMX World Operations", year=None,
             notes="The V1.04 ROMs print `PAL BASIC V1.04` (or `NTSC`) and `HIGH SPEED DIRECT CONNECT V1.00`. Against V1.03 they replace the word "
                   "`TOUT` (token `$B4`) with `BAUD` and change the handlers of `PSAVE`, `PLOAD`, `DSAVE`, `DLOAD` and `EDIT`. The new code of "
                   "`PSAVE`, `PLOAD`, `DSAVE` and `DLOAD` sends and receives the bytes on the serial line (Q output, EF4 input) with a software "
                   "transmitter and receiver whose timing comes from two bytes in RAM set by `BAUD` (INFERRED from the code; the Emma 02 "
                   "configuration of these ROMs has a VT100 terminal and no cassette). Whether the cassette still works is not known.")
DIALECT = dict(id=DIALECT_V104, code="COMX35_BASIC_V104", name="COMX BASIC", version="V1.04 (High Speed Direct Connect)",
               author="COMX World Operations", year=None,
               description="A later ROM version of the COMX BASIC for the COMX-35, with High Speed Direct Connect: it saves and loads programs through a serial link, for example to a PC.",
               notes="Year not stated in the sources. The COMX BASIC core plus the layer of the V1.04 ROMs: the serial direct connection (`BAUD`, serial PSAVE/PLOAD/DSAVE/DLOAD). "
                     "A version of the family V1.00-V1.03 that changes the language.")

POINTERS = [  # name, address, size, notes
    ("SERIAL_TIME_A", 0xBFF9, 1, "First timing constant of the serial line: stored by `BAUD`, read by the receive routines of `PLOAD` and `DLOAD` (INFERRED)."),
    ("SERIAL_TIME_B", 0xBFFA, 1, "Second timing constant of the serial line: stored by `BAUD`; its value plus 2 is the delay count of the transmit routine "
                                 "at `$0F72` that `PSAVE` and `DSAVE` call for every byte, and the receive routines read it too (INFERRED)."),
]
OPEN_QUESTIONS = [
    "`BAUD`: what exactly it measures (the length of the first pulse on EF4 or of a character), whether it accepts an argument, and the values it leaves in `$BFF9` and `$BFFA`. Needs a run with a serial signal on the Emma 02 terminal.",
    "`PSAVE`, `PLOAD`, `DSAVE`, `DLOAD`: the transfer format (the transmit routines send a type byte, `01` for a program and `05` for data, then the length and the bytes); the receive handlers read blocks with a type byte too. Not decoded in full; whether the cassette still works.",
    "`EDIT` (token `$B2`): the handler at `$10D7` is changed (42 bytes); what changed is not understood.",
    "The other zones of the 950 differing bytes (about `$40-$56`, `$7B-$8C`, `$741`, `$75B`, `$101C`, `$124F`, `$152E`, `$1541`, `$1564`, `$17B7`, `$17C4`, `$1AD7`, `$2AEE`, `$2D7B`, `$34E6`, `$3D0B`): banner, hooks and the timing routines are read only in part.",
    "PAL against NTSC and comix against comx: 18 and 2 bytes differ; which ones is not listed here.",
]
SIMPLE = {  # word -> (action, descr, notes)
    "PSAVE": ("LINK_PROG_SAVE", "Sends the program on the serial line (Q output).", "It sends a block of type 01, then the program (INFERRED from the code)."),
    "PLOAD": ("LINK_PROG_LOAD", "Loads a program from the serial line (EF4 input).", "It reads the bytes at the speed that `BAUD` sets (INFERRED from the code)."),
    "DSAVE": ("LINK_DATA_SAVE", "Sends the data (numbers, strings and arrays) on the serial line.", "It sends a block of type 05, then the length and the data (INFERRED from the code)."),
    "DLOAD": ("LINK_DATA_LOAD", "Loads data from the serial line, as `DLOAD` of the cassette does.", "Counterpart of `DSAVE`, reading the bytes from the serial line (INFERRED from the code)."),
}


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX BASIC V1.04 (HSDC) layer",
           "--  GENERATED FILE from data/comx35_v104.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    w(row("layer", LAYER))
    w(row("dialect", DIALECT))
    w(row("dialect_layer", dict(dialect_id=DIALECT_V104, layer_id=c.L_CORE, position=1)))
    w(row("dialect_layer", dict(dialect_id=DIALECT_V104, layer_id=L_V104, position=2)))
    w(row("machine_dialect", dict(machine_id=c.COMX35, dialect_id=DIALECT_V104, medium="ROM", is_default=0)))
    w(row("keyword", dict(id=KW_BAUD, layer_id=L_V104, text="BAUD", operation="REPLACE", redefines_id=c.KEYWORD_ID["TOUT"],
                          notes="Replaces TOUT in the word table of the V1.04 ROM (`$124E`, same length); same token `$B4`.")))
    w(row("token", dict(id=KW_BAUD, keyword_id=KW_BAUD, machine_id=None, hex_value="B4", context=None,
                        notes="Handler slot `$1568`: the V1.04 ROM points it to `$16C0`.")))
    names = [e["name"] for e in c.ENTRIES]
    eid_n = [D + 1000]
    form_n = [D + 2000]
    node_n = [(D + 150000) * 10]

    def entry(name, kw_id, descr, notes, action, act_note, diff, examples=()):
        eid = eid_n[0]; eid_n[0] += 1
        w(row("entry", dict(id=eid, layer_id=L_V104, name=name, category_id=c.CATEGORY["STATEMENT"], operation="REPLACE",
                            redefines_id=c.ID + 1001 + names.index("TOUT" if name == "BAUD" else name), description=descr,
                            difference_notes=diff, notes=notes, usage_mode="BOTH", implemented=1)))
        w(row("entry_source", dict(entry_id=eid, source_id=SRC_ROM, page=None)))
        fid = form_n[0]; form_n[0] += 1
        w(row("syntax_form", dict(id=fid, entry_id=eid, position=1, title=name, description=descr, original_syntax=name, source_id=SRC_ROM,
                                  page=None, return_type_id=None, return_min=None, return_max=None, precedence=None, associativity=None,
                                  operator_class_id=None, evidence="INFERRED")))
        node_n[0] += 1
        w(row("syntax_node", dict(id=node_n[0], form_id=fid, parent_id=None, position=1, kind="SEQUENCE", attached=0, meaning=None)))
        parent = node_n[0]
        node_n[0] += 1
        w(row("syntax_node", dict(id=node_n[0], form_id=fid, parent_id=parent, position=1, kind="KEYWORD", attached=0, meaning=None,
                                  keyword_id=kw_id, token_id=kw_id)))
        w("INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT %d, id, 'FULL', %s FROM action WHERE code = %s;"
          % (fid, q(act_note), q(action)))
        for k, (title, code, expected) in enumerate(examples, start=1):
            w(row("example", dict(entry_id=eid, form_id=fid, machine_id=None, position=k, title=title, description=title.rstrip(".") + ".", code=code,
                                  expected_result=expected, verified=0, source_id=SRC_EMMA, page=None)))

    entry("BAUD", KW_BAUD,
          "Sets the timing of the serial line of the direct connection: it waits for a signal on the serial input, measures it and stores the "
          "timing constants that the serial transmitter and receiver use. Typed without arguments.",
          "Replaces `TOUT` (same token). It waits for a signal on the serial input, measures it and stores the two timing constants (INFERRED from the code). TESTED on the Emma 02 "
          "(`pal_high_speed_direct_connect.xml`, 9600 baud terminal): with nothing sent on the line the statement does not return to `READY`. "
          "Not run with a real signal.",
          "SYS_SETTINGS_SET", "Sets the serial timing constants from the measured input signal (INFERRED).",
          "Replaces `TOUT`: same token, the word now sets the timing of the serial line.",
          examples=[("Wait for the speed signal", "BAUD", "No signal on the line: the statement waits and `READY` does not return (TESTED on the Emma 02).")])
    for word, (act, descr, notes) in SIMPLE.items():
        entry(word, c.KEYWORD_ID[word], descr, notes, act, "Serial transfer in place of the cassette in the V1.04 ROM (INFERRED).",
          "Same syntax as in V1.00; the bytes go on the serial line instead of the cassette (INFERRED).")
    for nm, addr, size, nt in POINTERS:
        w(row("memory_pointer", dict(layer_id=L_V104, area="OTHER", name=nm, kind="OTHER", address=addr, size=size,
                                     byte_order=None, fixed_value=None, points_to=nt, variable_kind_id=None, notes=None,
                                     evidence="INFERRED", operation="ADD", redefines_id=None)))
    for k, text in enumerate(OPEN_QUESTIONS, start=1):
        w(row("open_question", dict(layer_id=L_V104, machine_id=None, position=k, question=text, resolved=0, notes=None)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_v104.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
