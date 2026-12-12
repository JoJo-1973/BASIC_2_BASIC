"""BASIC 2 BASIC - COMX-35 expansion box layer (layer COMX35_EXPBOX_layer, dialect COMX35_BASIC_V100_EXPBOX).

Generates data/comx35_expbox.sql:   python data/comx35_expbox.py
Needs data/comx35.sql loaded first (build_database.py reads data/*.sql in name order).

ID block: the COMX-35 block, sub-block 570000+.
What the layer holds (user decision 2026-12-05, "parto dall'expansion box"):
  - the keyword CARD (REPLACE of POUT, same token $AD) and the statement CARD (REPLACE of the core entry POUT) with
    seven forms: CARD Sn, Tm, Pm, Bm, Q, M, V;
  - the messages of the box, the firmware parameters ($BF41-$BF4A), the routine entry points ($E817-$ED54);
  - open questions.
Sources: the Expansion Box Manual (11 pages of A4 = 15 printed pages, read on the page images) and the ROM
expansion.bin (4 KB: file offsets $000-$7FF are a copy of the BASIC ROM $1000-$17FF with 8 bytes changed, offsets
$800-$FFF are the firmware at $E800-$EFFF). Tokenising was run in the 1802 emulator with the box ROM laid over the BASIC
ROM. Nothing was run on a real box: examples written here start with verified = 0.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
from comx35 import S, L, P, K, O, q, row

D = c.ID + 70000
L_EXP = D + 1
DIALECT_EXP = D + 1
assert DIALECT_EXP == c.ID + 70001  # the dialect row is written by comx35.py
SRC_MAN, SRC_ROM = D + 2, D + 3
KW_CARD = D + 10

SOURCES = [
    (SRC_MAN, "COMX Expansion Box Manual", "COMX World Operations", "COMX World Operations", None, "MANUAL", None,
     "10 sheets of two printed pages each (local copy data/sources/comx35/expansionboxmanual.pdf): introduction, user "
     "guide (CARD options), hardware reference (circuit, slot pin-out), software reference (routines, parameters), "
     "specifications. Printed page numbers are used below. OCR checked on the page images (routine addresses, "
     "CARD T and CARD P tables, parameters)."),
    (SRC_ROM, "COMX-35 expansion box firmware expansion.bin", "COMX World Operations", "Emma 02 project (data/Comx)", None,
     "OTHER", None, "4,096 bytes, md5 6bf6b4f4bcb51e4691f133eef15e68b1. File offsets $000-$7FF = BASIC ROM $1000-$17FF with 8 "
                    "bytes changed ($1227-$122A `POUT` -> `CARD`, $1558-$155B handlers of `DOS` and `CARD` -> $E817); offsets "
                    "$800-$FFF = firmware at $E800-$EFFF (the manual says it is $5A6 bytes long)."),
]
LAYER = dict(id=L_EXP, code="COMX35_EXPBOX_layer", name="COMX-35 expansion box", kind="LAYER", author="COMX World Operations",
             year=None,
             notes="The expansion box holds four interface-card slots and a 4 KB EPROM. The EPROM answers at `$E800-$EFFF` (the "
                   "firmware) and at `$1600-$17FF`, where it replaces a part of the BASIC ROM (the BASIC ROM is switched off "
                   "through the slot pin EXTROM). The firmware changes two things in the language: the word `POUT` (token `$AD`) "
                   "becomes `CARD`, and the handlers of `DOS` (`$AC`) and `CARD` (`$AD`) both point to `$E817`, so `DOS` finds "
                   "the disk controller card in any slot. The box also hooks the keyboard and screen routines when the "
                   "80-column card is selected. Year of the box: not stated in the manual.")
PK = {}
PARAMETER_KINDS = [  # code, name, nature, type class, notes
    ("SLOT_NUMBER", "Slot number", "LITERAL", "INTEGER", "One digit 1-4 written right after `S`: the slot of the box."),
    ("THERMAL_FUNCTION", "Thermal printer function", "LITERAL", "INTEGER", "One digit 0-8 written right after `T` (manual 2.2)."),
    ("PRINTER_FUNCTION", "Standard printer function", "LITERAL", "INTEGER",
     "A number 0-10 written right after `P`; the manual says the range is 1 to 11 but lists 0-6, 8 and 10 (no 7 or 9)."),
    ("BANK_NUMBER", "RAM card bank", "LITERAL", "INTEGER", "One digit 0-3 written right after `B`."),
]
for _k, _p in enumerate(PARAMETER_KINDS):
    PK[_p[0]] = D + 800 + _k + 1

MESSAGES = [  # code, text, cause
    ("EXP_EMPTY_SLOT", "EMPTY SLOT", "`CARD Sn` with no card in slot n; a high-pitched sound follows (routine ECHO). In the manual's test with all cards out it is the expected answer."),
    ("EXP_NO_DOS_CARD", "NO DOS CARD", "`DOS` and no disk controller card in the four slots (text in the ROM at `$E898`)."),
    ("EXP_NO_THERMAL_PRINTER_CARD", "NO THERMAL PRINTER CARD", "`CARD Tm` and no thermal printer card (text at `$E986`)."),
    ("EXP_NO_PRINTER_CARD", "NO PRINTER CARD", "`CARD Pm` and no standard printer card (text at `$EA51`)."),
    ("EXP_NO_RAM_CARD", "NO RAM CARD", "`CARD Bm` and no RAM card (text at `$EAD8`)."),
    ("EXP_SYNTAX_ERROR", "SYNTAX ERROR", "The letter after `CARD` is not one of S, T, P, B, M, V, Q (the handler jumps to `$EC9D`; the text is at `$EC9E`)."),
]
ERR_ID = {m[0]: D + 600 + k for k, m in enumerate(MESSAGES, start=1)}

BOXL = "[the expansion box](machine:COMX35#module-COMX35_EXPANSION_BOX)"
CARD_FORMS = [  # tree, orig, title, descr, page, actions
    (S(K("CARD"), L("S"), P("slot", "SLOT_NUMBER")), "CARD Sn", "Select a slot",
     "Selects the interface card in slot n as the current card. n is the number of the slot, 1 to 4. How the slots and the cards work: " + BOXL + ".", "p. 4",
     [("SYS_CARD_SELECT", "FULL", None)]),
    (S(K("CARD"), L("T"), P("function", "THERMAL_FUNCTION")), "CARD Tm", "Run a function of the thermal printer card",
     "Searches the thermal printer card in the slots, makes it the current card and runs one of its functions. m is the number of the function, 0 to 8; another number, or none, is a syntax error. "
     "What each function does and the other ways to run it: [the thermal printer card](machine:COMX35#fw-COMX35_THERMAL_PRINTER_CARD).",
     "p. 4", [("HW_PRINTER_MODE", "PARTIAL", "Selects and drives the thermal printer card.")]),
    (S(K("CARD"), L("P"), P("function", "PRINTER_FUNCTION")), "CARD Pm", "Run a function of the standard printer card",
     "Searches the standard printer card and runs one of its functions. m is the number of the function, 0 to 11; another number, or none, is a syntax error. "
     "What each function does and the other ways to run it: [the printer interface card](machine:COMX35#fw-COMX35_PARALLEL_PRINTER_CARD).",
     "p. 5", [("HW_PRINTER_MODE", "PARTIAL", "Selects and drives the standard printer card.")]),
    (S(K("CARD"), L("B"), P("bank", "BANK_NUMBER")), "CARD Bm", "Select a bank of the RAM card",
     "Searches the RAM card and selects bank m, 0 to 3. The box routine WHO tells the current bank. About the card: [the RAM card](machine:COMX35#fw-COMX35_RAM_CARD_FIRMWARE).",
     "p. 5", [("MEM_BANK_SELECT", "FULL", None)]),
    (S(K("CARD"), L("Q")), "CARD Q", "Quit the 80-column display",
     "Gives up the 80-column display: the 80-column display has priority over the 40-column one until this is done. See " + BOXL + ".", "p. 6", [("SCREEN_80COL_QUIT", "FULL", None)]),
    (S(K("CARD"), L("M")), "CARD M", "Move a block of memory",
     "Moves a block of memory. The source address, the target address and the length (two bytes each, high byte first) are poked beforehand into the parameter area of the box. "
     "The locations and how to use them: " + BOXL + ".", "p. 5", [("MEM_MOVE", "FULL", None)]),
    (S(K("CARD"), L("V")), "CARD V", "Compare two blocks of memory",
     "Compares two blocks of memory; the addresses and the length are given as for `CARD M`. The computer says whether the blocks match. See " + BOXL + ".", "p. 6", [("MEM_COMPARE", "FULL", None)]),
]
FORM_ERRORS = {1: ["EXP_EMPTY_SLOT", "EXP_SYNTAX_ERROR"], 2: ["EXP_NO_THERMAL_PRINTER_CARD"], 3: ["EXP_NO_PRINTER_CARD"],
               4: ["EXP_NO_RAM_CARD"], 5: [], 6: [], 7: []}
EXAMPLES = [  # form, title, code, expected, page
    (1, "Select slot 1 and test the card", "CARD S1", "The card in slot 1 is the current card; its self test can then be run (manual 2.1.2).", "p. 2"),
    (1, "Test the box with all cards out", "CARD S1", "EMPTY SLOT and a high-pitched sound (manual 2.1.2, step 5).", "p. 3"),
    (6, "Move 256 bytes from $4400 to $5000",
     "POKE 48965,68\nPOKE 48966,0\nPOKE 48967,80\nPOKE 48968,0\nPOKE 48969,1\nPOKE 48970,0\nCARD M",
     "The 256 bytes at $4400 are copied to $5000. Written from the manual's description (high byte first at $BF45-$BF4A); not in the manual.", "p. 5"),
]

POINTERS = [  # name, address, size, notes
    ("CARD_ID", 0xBF41, 1, "Id of the current interface card: 1 standard printer, 2 thermal printer, 3 DOS, 4 80-column card, 5 EPROM programmer; the RAM card has none."),
    ("CARD_CURRENT", 0xBF42, 1, "Slot allocation byte of the current card: slot 1 `%00000010`, slot 2 `%00000100`, slot 3 `%00001000`, slot 4 `%00010000`; bit 0 is zero, bits 5 and 6 select the RAM card bank. The value is sent with `OUT 1`."),
    ("CARD_DOSID", 0xBF43, 1, "Slot allocation byte of the DOS card."),
    ("CARD_ID80", 0xBF44, 1, "Slot allocation byte of the 80-column card."),
    ("CARD_SOURCE", 0xBF45, 2, "Source address for CARD M and CARD V (high byte first)."),
    ("CARD_TARGET", 0xBF47, 2, "Target address for CARD M and CARD V (high byte first)."),
    ("CARD_LENGTH", 0xBF49, 2, "Length of the block for CARD M and CARD V (high byte first)."),
]
TABLES = [
    ("COMX35_EXPBOX_CARD_FUNCTIONS", "CARD T and CARD P functions (call addresses of the cards)",
     "Manual 2.2, p. 4-5 (page image read). The CALL is the equivalent assembly call; before it the card must be enabled with `OUT 1` "
     "(from BASIC any CARD Tm or CARD Pm does it). The manual says m of CARD P is 1 to 11 but lists no 7 and no 9.",
     ("Statement", "Function", "Equivalent call"),
     [("CARD T0", "mode preselection", "CALL (@C040)"), ("CARD T1", "switch off the thermal printer with 8 line feeds", "CALL (@C050)"),
      ("CARD T2", "enter the thermal printer text mode", "CALL (@C060)"), ("CARD T3", "switch on the printer and the TV display", "CALL (@C080)"),
      ("CARD T4", "disable keyboard input", "CALL (@C0A0)"), ("CARD T5", "memory dump (hex and ASCII)", "CALL (@C0C0)"),
      ("CARD T6", "switch the printer to no line space", "CALL (@C0D0)"), ("CARD T7", "self test", "CALL (@C0E0)"),
      ("CARD T8", "create screen image", "CALL (@C0F0)"),
      ("CARD P0", "selection routine", "CALL (@C040)"), ("CARD P1", "switch off the printer", "CALL (@C050)"),
      ("CARD P2", "switch on the printer with control characters suppressed", "CALL (@C060)"), ("CARD P3", "switch on the printer", "CALL (@C070)"),
      ("CARD P4", "switch on the printer and TV display mode with control characters suppressed", "CALL (@C080)"),
      ("CARD P5", "switch on the printer and TV display mode", "CALL (@C090)"), ("CARD P6", "disable keyboard input to the printer", "CALL (@C0A0)"),
      ("CARD P7", "serial interface settings (RS-232C card only; DUMMY in the parallel card ROM)", "CALL (@C0B0)"),
      ("CARD P8", "memory dump", "CALL (@C0C0)"), ("CARD P9", "not used (DUMMY)", "CALL (@C0D0)"), ("CARD P10", "self test", "CALL (@C0E0)"),
      ("CARD P11", "not used (DUMMY)", "CALL (@C0F0)")]),
    ("COMX35_EXPBOX_ROUTINES", "Firmware routines of the expansion box",
     "Manual 4.1, p. 12-13 (addresses read on the page image). The ROM confirms the dispatch of `$E817`: after the token (`$AC` goes to DOCARD) it tests the "
     "letter after `$D1`: S to `$EB57`, T to `$E8FB`, P to `$E9AA`, B to `$EA6D`, M to `$ECB8`, V to `$ED1E`, Q to `$EB0A`, anything else to the "
     "syntax error. The manual gives `$EA5D` for BANK and the branch goes to `$EA6D` (not checked which is the entry).",
     ("Name", "Address", "Purpose"),
     [("CARD", "$E817", "Entry of the statement handler (CARD and DOS)"), ("DOCARD", "$E86D", "DOS statement: calls SEARCH for the DOS card, then jumps to the DOS ROM (`$D003`)"),
      ("CHANGE", "$E8AF", "Changes the input and output hooks when another card is selected during 80-column display"),
      ("THERMAL", "$E8FB", "CARD Tm handler"), ("PRINTER", "$E9AA", "CARD Pm handler"), ("BANK", "$EA5D", "CARD Bm handler"),
      ("WHO", "$EAD0", "Tells the current bank of the RAM card"), ("QUIT", "$EB0A", "Quit the 80-column display"),
      ("SEARCH", "$EB19", "Searches the card whose id is stored where RC points; callable from assembly"), ("SELECT", "$EB57", "CARD Sn handler"),
      ("ECHO", "$EBF5", "Sound effect for an error message; callable from assembly"),
      ("INPUT", "$EC3E", "New input hook: switches between the current card and the 80-column card"),
      ("OUTPUT", "$EC6D", "New output hook: switches between the current card and the 80-column card"),
      ("MOVE", "$ECB8", "Memory move (CARD M); parameters in `$BF45-$BF4A`"), ("MOVEC", "$ECED", "Memory move with the source in R8, the target in RA and the length in `$BF49-$BF4A`"),
      ("VERF", "$ED1E", "Memory compare (CARD V); parameters in `$BF45-$BF4A`"), ("VERFC", "$ED54", "Memory compare with R8, RA and the length")]),
    ("COMX35_EXPBOX_ROM_LAYOUT", "Layout of expansion.bin",
     "The EPROM (2732) is chip-selected at `$E800-$EFFF` and at `$1600-$17FF` (manual 3.1). INFERRED from comparing the file with the BASIC ROM `comx35.bin`.",
     ("File offsets", "CPU address", "Contents"),
     [("$000-$7FF", "$1000-$17FF", "Copy of the BASIC ROM with 8 bytes changed: `$1227-$122A` `POUT` becomes `CARD` (`$AD`), `$1558-$155B` handlers of `DOS` and `CARD` both become `$E817`"),
      ("$800-$FFF", "$E800-$EFFF", "Box firmware (code up to about `$EDA5`, then `$FF`)")]),
]
OPEN_QUESTIONS = [
    "Does the box ROM change anything else of the BASIC at `$1600-$17FF`? The comparison with the core ROM shows only the 8 changed bytes, so the lower half is a plain copy; the manual says the range overwrites the BASIC ROM only while a program runs in it.",
    "BANK: the manual says `$EA5D`, the dispatch of `$E817` jumps to `$EA6D`. Which one is the entry of the handler?",
    "The slot pin-out and hardware description (manual 3.2, p. 8-11) were OCR'd but not entered (the OCR of the pin table is scrambled): to be read on the page images if the hardware is wanted.",
    "How do the keys CNTL-Q and CNTL-T of the 80-column card reach the output routine while CARD hooks are installed (the box's own INPUT and OUTPUT at `$EC3E` and `$EC6D`)?",
    ("CARD P: the manual says m is 1 to 11, but the table has P0-P6, P8 and P10. Are P7, P9 and P11 used?", 1,
     "Solved with the printer interface manual and the card ROM printer.bin (layer COMX35_PRINTER_layer): `CARD Pm` is `CALL (@C040, m-1)`, "
     "the routine at `$C040 + 16 x m`. P7 (`$C0B0`) is the serial settings program of the RS-232C card, P9 (`$C0D0`) and P11 (`$C0F0`) are DUMMY "
     "entries in the parallel card ROM; the range is 1 to 11 because the dispatcher accepts n = 0 to 10."),
]


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 expansion box layer",
           "--  GENERATED FILE from data/comx35_expbox.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    w(row("layer", LAYER))
    w(row("dialect_layer", dict(dialect_id=DIALECT_EXP, layer_id=L_EXP, position=2)))
    w(row("keyword", dict(id=KW_CARD, layer_id=L_EXP, text="CARD", operation="REPLACE", redefines_id=c.KEYWORD_ID["POUT"],
                          notes="Replaces POUT in the token table (`$1227`); same token `$AD`.")))
    w(row("token", dict(id=KW_CARD, keyword_id=KW_CARD, machine_id=None, hex_value="AD", context=None,
                        notes="Token table of the box ROM at `$1226` (offset `$226` of the file).")))
    for code, name, nature, cls, notes in PARAMETER_KINDS:
        w(row("parameter_kind", dict(id=PK[code], layer_id=L_EXP, code=code, name=name, nature=nature,
                                     type_class_id=c.TYPE_CLASS[cls], variable_kind_id=None, notes=notes, radix=10,
                                     operation="ADD", redefines_id=None)))
    for code, text, cause in MESSAGES:
        w(row("error", dict(id=ERR_ID[code], layer_id=L_EXP, code=code, number=None, message=text, operation="ADD",
                            redefines_id=None, description=cause)))
    core_pout = c.ID + 1001 + [x["name"] for x in c.ENTRIES].index("POUT")
    eid = D + 1000
    w(row("entry", dict(id=eid, layer_id=L_EXP, name="CARD", category_id=c.CATEGORY["STATEMENT"], operation="REPLACE",
                        redefines_id=core_pout,
                        description="Selects and drives the interface cards of the expansion box. The letter after `CARD` chooses the "
                                    "function: S select a slot, T thermal printer card, P standard printer card, B RAM card bank, Q quit "
                                    "the 80-column display, M move memory, V compare memory.",
                        difference_notes="`CARD` has the token `$AD` of `POUT`: without the box the statement is `POUT` and raises error 62.",
                        notes="Tokenised (run in the 1802 emulator with the box ROM over the BASIC ROM; the run stops at the first digit): "
                              "`CARD S1` = `AD D1 53 31`, `CARD T5` = `AD D1 54 35`, `CARD Q` = `AD D1 51 0D`: the letter is stored as a variable "
                              "name (`$D1` + letter) and the digit follows. The handler at `$E817` also serves `DOS` (`$AC`): with the box "
                              "the disk card is searched in all four slots (`NO DOS CARD` if there is none) and then the DOS ROM runs.",
                        usage_mode="BOTH", implemented=1)))
    w(row("entry_source", dict(entry_id=eid, source_id=SRC_MAN, page="ch. 2.2, ch. 4")))
    w(row("entry_source", dict(entry_id=eid, source_id=SRC_ROM, page="$E817")))
    counter = dict(form=D + 2000, par=D + 3000, node=(D + 100000) * 10)

    def node(n, form_id, parent, position, par_ids):
        counter["node"] += 1
        nid = counter["node"]
        kind = n["kind"]
        r = dict(id=nid, form_id=form_id, parent_id=parent, position=position, kind=kind,
                 attached=1 if n.get("att") else 0, meaning=n.get("meaning"))
        if kind == "LITERAL":
            r["text"] = n["text"]
        elif kind == "KEYWORD":
            r["keyword_id"] = KW_CARD
            r["token_id"] = KW_CARD
        elif kind == "PARAMETER":
            r["parameter_id"] = par_ids[n["name"]]
            r["parameter_kind_id"] = PK[n["pkind"]]
        w(row("syntax_node", r))
        for k, ch in enumerate(n["children"], start=1):
            node(ch, form_id, nid, k, par_ids)

    def names(n, acc):
        if n["kind"] == "PARAMETER" and n["name"] not in acc:
            acc.append(n["name"])
        for ch in n["children"]:
            names(ch, acc)
        return acc

    form_ids = {}
    for k, (tree, orig, title, descr, page, actions) in enumerate(CARD_FORMS, start=1):
        counter["form"] += 1
        fid = counter["form"]
        form_ids[k] = fid
        w(row("syntax_form", dict(id=fid, entry_id=eid, position=k, title=title, description=descr, original_syntax=orig,
                                  source_id=SRC_MAN, page=page, return_type_id=None, return_min=None, return_max=None,
                                  precedence=None, associativity=None, operator_class_id=None, evidence="MANUAL")))
        par_ids = {}
        for name in names(tree, []):
            counter["par"] += 1
            par_ids[name] = counter["par"]
            w(row("parameter", dict(id=counter["par"], form_id=fid, name=name, conversion="NONE", error_code=None,
                                    missing_line=None, description="Digit written right after the letter (see the parameter kind).",
                                    evidence="MANUAL")))
        node(tree, fid, None, 1, par_ids)
        for code, coverage, note in actions:
            w("INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT %d, id, %s, %s FROM action WHERE code = %s;"
              % (fid, q(coverage), q(note), q(code)))
    pos = 0
    for k, codes in FORM_ERRORS.items():
        for code in codes:
            pos += 1
            w(row("entry_error", dict(entry_id=eid, form_id=form_ids[k], parameter_id=None, error_code=code, operation="ADD",
                                      cause=dict((m[0], m[2]) for m in MESSAGES)[code], verified=0, position=pos)))
    for pos, (fk, title, code, expected, page) in enumerate(EXAMPLES, start=1):
        w(row("example", dict(entry_id=eid, form_id=form_ids[fk], machine_id=None, position=pos, title=title, description=None,
                              code=code, expected_result=expected, verified=0, source_id=SRC_MAN, page=page)))
    for k, item in enumerate(OPEN_QUESTIONS, start=1):
        text, res, nt = item if isinstance(item, tuple) else (item, 0, None)
        w(row("open_question", dict(layer_id=L_EXP, machine_id=None, position=k, question=text, resolved=res, notes=nt)))
    for nm, addr, size, nt in POINTERS:
        w(row("memory_pointer", dict(layer_id=L_EXP, area="OTHER", name=nm, kind="OTHER", address=addr, size=size,
                                     byte_order="BIG" if size > 1 else None, fixed_value=None, points_to=nt,
                                     variable_kind_id=None, notes=None, evidence="MANUAL", operation="ADD",
                                     redefines_id=None)))
    for k, (code, title, descr, cols, rows_) in enumerate(TABLES, start=1):
        tid = D + 5000 + k
        w(row("custom_table", dict(id=tid, code=code, title=title, description=descr, layer_id=L_EXP, machine_id=None, position=k)))
        for cpos, h in enumerate(cols, start=1):
            w(row("custom_column", dict(table_id=tid, position=cpos, header=h)))
        for rpos, cells in enumerate(rows_, start=1):
            rid = tid * 100 + rpos
            w(row("custom_row", dict(id=rid, table_id=tid, position=rpos)))
            for cpos, v in enumerate(cells, start=1):
                w(row("custom_cell", dict(row_id=rid, column_position=cpos, value=v)))
    ts = [("ERRORS", "COMPLETE", "Six messages found in the ROM (the manual names EMPTY SLOT and the three card-not-found messages); none has a number."),
          ("FIRMWARE_COMMANDS", "NOT_APPLICABLE", "No monitor.")]
    for code, status, note in ts:
        w("INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, %d, %s, %s FROM table_kind WHERE code = %s;"
          % (L_EXP, q(status), q(note), q(code)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_expbox.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
