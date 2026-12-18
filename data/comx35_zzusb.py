"""BASIC 2 BASIC - COMX-35 Superboard V1.2: the USB statements, one firmware command each (comx35_zzusb.sql).

Generates data/comx35_zzusb.sql:   python data/comx35_zzusb.py
Loads after comx35_zzcards.sql (alphabetical order), which holds the CARD entries of the same firmware (COMX35_SUPERBOARD_FW).
ID block: the COMX-35 block, sub-block 550000+.

Input: data/sources/comx35/COMX_SB_usb_command_table.csv, the command table of bank 0 of the card ROM (`sb.c000-0.bin`, `$C013-$C3F5`, 112 records)
read with the format of the manual (appendix B, SB ROM Bank 0): text (a byte above `$80` is a token of the BASIC), type code, start address, optional
slot code (bank = slot code / 32), optional second type with its address and slot code. The text of each statement (syntax, description, parameters, actions) is in comx35_zzusb_text.py, written from the manual.
The commands are statements that the `USB` token (`$F816`) dispatches: they are not reached with CARD or CALL, so there are no firmware_access rows.
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
import comx35_firmware as fwm
from comx35 import q, row, S, O, L, P, K
import comx35_zzusb_text as txt
from comx35_zzusb_text import STR_PARAMS

D = c.ID + 50000
FW_SB = fwm.FW_SB
SRC_SB = fwm.SRC_SB
SRC_ROM = D + 101
DIALECT_SB, L_SB = D + 1, D + 2
CSV = os.path.join(HERE, "sources", "comx35", "COMX_SB_usb_command_table.csv")

SOURCES = [
    (SRC_ROM, "Superboard V1.2 firmware, bank 0 of the card ROM (sb.c000-0.bin)", "Ed Keefe, Marcel van Tongeren", "Emma 02 project (data/Comx/Usb FW)", None, "OTHER", None,
     "8,192 bytes at `$C000-$DFFF`, md5 d72008f17dd5a4f484366193f8a58f6e; header `00 21 10` and `SBV1.2 - MAIN`, `LBR $C915` at `$C010`; the `USB` command table is `$C013-$C3F5` "
     "(112 records, read by tools in data/sources/comx35/COMX_SB_usb_command_table.csv). Not run."),
]


def flags(t):
    f = []
    if t & 1 == 0:
        f.append("a value is always returned (b0 = 0)")
    if t & 2:
        f.append("it can return a string or an integer (b1)")
    if t & 4:
        f.append("it leaves the USB routine and goes back to BASIC (b2)")
    if t & 8:
        f.append("DOS command (b3)")
    if t & 16:
        f.append("it switches the printer off (b4)")
    return "; ".join(f) if f else "no flag set"


def where(addr, slot, bank):
    s = "routine at `$%s`" % addr
    if bank != "":
        s += " in bank %s (slot code `$%s`)" % (bank, slot)
    else:
        s += " in the same bank"
    return s


def generate():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 Superboard V1.2: the USB statements (firmware commands)",
           "--  GENERATED FILE from data/comx35_zzusb.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    # The dialect (name fixed with the taxonomy chat, 2026-12-06): the core BASIC plus the Superboard layer. The layer holds the
    # USB statements (firmware commands of COMX35_SUPERBOARD_FW); its keyword entries are not written yet.
    w(row("layer", dict(id=L_SB, code="COMX35_SUPERBOARD_layer", name="COMX-35 Superboard V1.2", kind="LAYER", author="Ed Keefe, Marcel van Tongeren", year=2016,
                        hardware_module_id=None,
                        notes="SB BASIC ROM (COMX BASIC V1.01-V1.03 family with about 1,900 bytes changed, FW build 200) and the `USB` firmware of the Superboard card "
                              "(slot 4): see the firmware COMX35_SUPERBOARD_FW and COMX_Superboard_firmware_analysis.md. The `USB` and `DOS` statements that the card adds are the entries of this layer.")))
    w("UPDATE layer SET hardware_module_id = (SELECT id FROM hardware_module WHERE code = 'COMX35_SUPERBOARD') WHERE id = %d;" % L_SB)
    w(row("dialect", dict(id=DIALECT_SB, code="COMX35_SUPERBOARD_BASIC", name="COMX BASIC", version="V1.02 (Super Board V1.2, Build 200)", author="Ed Keefe, Marcel van Tongeren",
                          year=2016,
                          description="The COMX-35 BASIC as patched and extended for the Superboard card, 2016: it adds the USB words for a PC link, a clock and text error messages.",
                          notes="The COMX-35 BASIC with the patches and additions of the Superboard card (USB statements, text errors, expressions as arguments). "
                                           "Derives from the COMX BASIC V1.01-V1.03 family (closest comx35.1.1.bin)." )))
    w(row("dialect_layer", dict(dialect_id=DIALECT_SB, layer_id=c.L_CORE, position=1, presence="REQUIRED")))
    w(row("dialect_layer", dict(dialect_id=DIALECT_SB, layer_id=L_SB, position=2, presence="REQUIRED")))
    # DOS, printer and 80 columns REQUIRE the box layer (the `CARD` statements are box firmware); on the Superboard that firmware is part of the
    # card ROM (taxonomy/Relazioni_non_genealogiche_BASIC.md: Superboard contains the box ROM), so the box layer is not stacked: the requirement is met by the Superboard layer.
    import comx35_dos as dos
    import comx35_printer as pr
    import comx35_80col as col
    import comx35_firmware as fwm
    for pos, lid in enumerate([dos.L_DOS, pr.L_PR, col.L80, fwm.L_THERMAL], start=3):
        w(row("dialect_layer", dict(dialect_id=DIALECT_SB, layer_id=lid, position=pos, presence="OPTIONAL")))
    w(row("machine_dialect", dict(machine_id=c.COMX35, dialect_id=DIALECT_SB, medium="OTHER", is_default=0, notes=None)))
    node = (D + 300000) * 10
    ids = dict(entry=D + 10000, form=D + 12000, par=D + 14000, node=(D + 400000) * 10)
    PKN, PKS = c.PARAMETER_KIND_ID["NUM_EXPR"], c.PARAMETER_KIND_ID["STR_EXPR"]

    def parse(syntax):
        toks = re.findall(r"\[|\]|\(|\)|,|/|\+|[A-Za-z_][A-Za-z0-9_]*", syntax)
        pos = 0

        def seq(closing):
            nonlocal pos
            out = []
            while pos < len(toks):
                t = toks[pos]
                pos += 1
                if t == "]":
                    break
                if t == "[":
                    out.append(O(S(*seq(True))))
                elif t in "(),/+":
                    out.append(L(t))
                elif t == "Bx":
                    out.append(L("B"))
                    out.append(P("bank", "NUM_EXPR", att=1))
                elif t == "DOS":
                    out.append(K("DOS"))
                elif t[0].islower():
                    out.append(P(t, "STR_EXPR" if t in STR_PARAMS else "NUM_EXPR"))
                else:
                    out.append(L(t))
            return out
        return S(*seq(False))

    def names(n, acc):
        if n["kind"] == "PARAMETER" and n["name"] not in acc:
            acc.append(n["name"])
        for ch in n["children"]:
            names(ch, acc)
        return acc

    def write_node(n, form_id, parent, position, par_ids):
        ids["node"] += 1
        nid = ids["node"]
        r = dict(id=nid, form_id=form_id, parent_id=parent, position=position, kind=n["kind"], attached=1 if n.get("att") else 0, meaning=n.get("meaning"))
        if n["kind"] == "LITERAL":
            r["text"] = n["text"]
        elif n["kind"] == "KEYWORD":
            r["keyword_id"] = c.KEYWORD_ID[n["text"]]
            r["token_id"] = c.KEYWORD_ID[n["text"]]
        elif n["kind"] == "PARAMETER":
            r["parameter_id"] = par_ids[n["name"]]
            r["parameter_kind_id"] = PKS if n["pkind"] == "STR_EXPR" else PKN
        w(row("syntax_node", r))
        for k, ch in enumerate(n["children"], start=1):
            write_node(ch, form_id, nid, k, par_ids)

    OPT_RET = {"PLOAD", "DLOAD", "BLOAD", "DEL", "CD", "NVPUT", "NVGET", "URL", "URLGET", "HSWEB"}
    for r in rows:
        pos = 4 + int(r["pos"])
        cid = D + 1000 + int(r["pos"])
        name = r["name"]
        it = txt.ITEMS[name]
        manual = bool(it["page"]) and it["ev"] == "MANUAL"
        # --- the entry of the Superboard layer
        ids["entry"] += 1
        eid = ids["entry"]
        w(row("entry", dict(id=eid, layer_id=L_SB, name=it["entry"], category_id=c.CATEGORY["STATEMENT"], operation="ADD", redefines_id=None,
                            description=it["descr"], difference_notes=None, notes=it["notes"], usage_mode="BOTH", implemented=1)))
        if manual:
            w(row("entry_source", dict(entry_id=eid, source_id=SRC_SB, page=it["page"])))
        w(row("entry_source", dict(entry_id=eid, source_id=SRC_ROM, page="table $%s" % r["table_addr"])))
        for fk, (syn, title, ret) in enumerate(it["forms"], start=1):
            ids["form"] += 1
            fid = ids["form"]
            tree = parse(syn)
            orig = ({"STR": "[STR =] " if name in OPT_RET else "STR = ", "INT": "INT = "}.get(ret, "")) + syn
            w(row("syntax_form", dict(id=fid, entry_id=eid, position=fk, title=title, description=({"STR": "Returns a string.", "INT": "Returns an integer."}.get(ret)),
                                      original_syntax=orig, source_id=SRC_SB if manual else SRC_ROM, page=it["page"], return_type_id=None, return_min=None,
                                      return_max=None, precedence=None, associativity=None, operator_class_id=None, evidence=it["ev"])))
            par_ids = {}
            for pn in names(tree, []):
                ids["par"] += 1
                par_ids[pn] = ids["par"]
                d = it["par"].get(pn, txt.PD.get(pn))
                w(row("parameter", dict(id=ids["par"], form_id=fid, name=pn, conversion="NONE", error_code=None, missing_line=None, description=d, evidence=it["ev"])))
            write_node(tree, fid, None, 1, par_ids)
            for acode, cov, anote in it["actions"]:
                if len(it["forms"]) > 1 and (anote or "").startswith("The form") and fk != len(it["forms"]):
                    continue
                w("INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT %d, id, %s, %s FROM action WHERE code = %s;" % (fid, q(cov), q(anote), q(acode)))
        # --- the firmware command
        syntax = it["forms"][0][0]
        d = it["descr"] + ("\n\nOther forms: " + "; ".join("`%s`" % f[0] for f in it["forms"][1:]) + "." if len(it["forms"]) > 1 else "")
        d += "\n\nEntry %d of the command table (`$%s` in bank 0 of the card ROM): %s; type `$%s` (%s)." % (int(r["pos"]), r["table_addr"], where(r["addr1"], r["slot1"], r["bank1"]), r["type1"], flags(int(r["type1"], 16)))
        if r["type2"]:
            d += " Second form: %s; type `$%s` (%s)." % (where(r["addr2"], r["slot2"], r["bank2"]), r["type2"], flags(int(r["type2"], 16)))
        w(row("firmware_command", dict(id=cid, firmware_id=FW_SB, position=pos, name=it["cmd"], syntax=syntax, description=d,
                                       evidence=it["ev"], source_id=SRC_SB if manual else SRC_ROM,
                                       page=it["page"] if manual else "table $%s" % r["table_addr"], entry_id=eid)))
        for acode, cov, anote in it["actions"]:
            w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, %s, %s FROM action WHERE code = %s;" % (cid, q(cov), q(anote), q(acode)))
        node += 1
        root = node
        w(row("syntax_node", dict(id=root, firmware_command_id=cid, parent_id=None, position=1, kind="SEQUENCE")))
        for j, t in enumerate(syntax.replace("[", " ").replace("]", " ").replace("(", " ").replace(")", " ").replace(",", " ").split()[:2], start=1):
            node += 1
            w(row("syntax_node", dict(id=node, firmware_command_id=cid, parent_id=root, position=j, kind="LITERAL", text=t, attached=0)))
    # Superboard V2.0: commands whose action the manual states plainly
    for cid_, act, cov, note_ in ((551044, "TAPE_PROG_SAVE", "FULL", None), (551045, "TAPE_PROG_LOAD", "FULL", None), (551046, "TAPE_DATA_SAVE", "FULL", None),
                                  (551047, "TAPE_DATA_LOAD", "FULL", None),
                                  (551040, "STR_FROM_NUM", "PARTIAL", "The number comes back as hexadecimal text."),
                                  (551041, "STR_FROM_NUM", "PARTIAL", "The number comes back as binary text."),
                                  (551051, "DOS_RESET", "PARTIAL", "It boots the DOS again from the ROM."),
                                  (551068, "HW_PRINTER_MODE", "FULL", None), (551070, "HW_PRINTER_MODE", "FULL", None),
                                  (551073, "HW_PRINTER_MODE", "FULL", None), (551074, "HW_PRINTER_MODE", "PARTIAL", "Sets the serial printer.")):
        w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, '%s', %s FROM action WHERE code = '%s';" % (cid_, cov, q(note_) if note_ else "NULL", act))
    # Superboard V2.0: actions of the commands (codes of the storage and device actions of 2026-12-12)
    for cid_, acts_ in {551001: ['NVRAM_BACKUP'], 551002: ['NVRAM_BACKUP'], 551004: ['NVRAM_RESTORE'], 551005: ['NVRAM_RESTORE'], 551010: ['DOS_CHDIR'], 551014: ['DOS_MKDIR'], 551015: ['DOS_RMDIR'], 551017: ['PROG_RECALL'], 551018: ['TIME_CLOCK_SHOW'], 551019: ['SYS_SETTINGS_SET'], 551024: ['SYS_SETTINGS_SET'], 551025: ['SYS_SETTINGS_SET'], 551026: ['SYS_SETTINGS_SET'], 551027: ['SYS_SETTINGS_RESET'], 551031: ['TIME_TIME_GET', 'TIME_TIME_SET'], 551028: ['TIME_DATE_GET', 'TIME_DATE_SET'], 551029: ['TIME_TIME_SET'], 551030: ['TIME_TIME_SET'], 551012: ['TIME_DATE_SET', 'TIME_TIME_SET'], 551035: ['SYS_HELP'], 551038: ['SYS_HISTORY'], 551039: ['SYS_SETTINGS_SHOW'], 551048: ['DOS_PROTECT'], 551049: ['DOS_UNPROTECT'], 551050: ['DOS_FORMAT'], 551052: ['DOS_FORMAT'], 551053: ['DOS_COPY_FILE'], 551082: ['DOS_COPY_DISK'], 551056: ['DOS_LABEL'], 551055: ['SYS_RUN_PROGRAM'], 551086: ['SYS_RUN_PROGRAM'], 551087: ['SYS_RUN_PROGRAM'], 551057: ['NVRAM_PUT'], 551058: ['NVRAM_GET'], 551059: ['NVRAM_GET'], 551060: ['NVRAM_GET'], 551061: ['NVRAM_SET_START'], 551062: ['NVRAM_CLEAR'], 551063: ['NVRAM_DELETE'], 551064: ['NVRAM_LIST'], 551077: ['MEM_DUMP'], 551078: ['PLOT_POINT'], 551083: ['DISK_PROG_SAVE'], 551084: ['DISK_PROG_LOAD'], 551094: ['SYS_SETTINGS_SET'], 551095: ['SYS_SETTINGS_SET'], 551096: ['LINK_MEMORY_SAVE'], 551097: ['LINK_MEMORY_LOAD'], 551098: ['DOS_COMPARE_FILES'], 551100: ['NET_ONLINE'], 551101: ['NET_URL_GET'], 551102: ['NET_URL_SHOW'], 551103: ['NET_URL_GET'], 551104: ['NET_BROWSER'], 551107: ['NET_EMAIL'], 551108: ['SYS_EASTER_EGG'], 551110: ['SCREEN_REM_LIGHT'], 551111: ['SCREEN_REM_HIDE'], 551112: ['SCREEN_FLASH_MODE'], 551092: ['IO_Q_SET', 'IO_Q_GET'], 551093: ['IO_EF_READ']}.items():
        for act_ in acts_:
            cov_ = 'PARTIAL' if cid_ in {551012, 551052, 551025, 551092, 551028, 551031, 551096, 551097, 551103} else 'FULL'
            w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, '%s', %s FROM action WHERE code = '%s';" % (cid_, cov_, q({551031: 'Without an argument it reads the time, with one it sets it.', 551028: 'Without an argument it reads the date, with one it sets it.', 551012: 'The date and the time come from the PC.', 551092: 'With a value it sets the line, without it reads it.', 551103: 'It only sets the address that `USB URLGET` fetches.', 551025: '`USB GO40` and `USB GO80` switch the 80-column card.', 551052: 'With an F&M boot sector.', 551096: 'RAM banks to a file of the PC.', 551097: 'A file of the PC into RAM banks.'}.get(cid_)) if {551031: 'Without an argument it reads the time, with one it sets it.', 551028: 'Without an argument it reads the date, with one it sets it.', 551012: 'The date and the time come from the PC.', 551092: 'With a value it sets the line, without it reads it.', 551103: 'It only sets the address that `USB URLGET` fetches.', 551025: '`USB GO40` and `USB GO80` switch the 80-column card.', 551052: 'With an F&M boot sector.', 551096: 'RAM banks to a file of the PC.', 551097: 'A file of the PC into RAM banks.'}.get(cid_) else 'NULL', act_))
    # actions of the firmware commands that had none (every command has at least one)
    for cid_, act_, cov_, note_ in [(531005, 'HW_PRINTER_MODE', 'FULL', None), (531008, 'HW_PRINTER_TEST', 'FULL', None), (531013, 'SYS_HELP', 'PARTIAL', 'It prints the list of the entries of the card.'), (541007, 'HW_PRINTER_MODE', 'FULL', None), (542007, 'HW_PRINTER_MODE', 'FULL', None), (543007, 'HW_PRINTER_MODE', 'FULL', None), (541008, 'SYS_NO_EFFECT', 'FULL', 'The entry only prints the message of an unused slot.'), (541010, 'SYS_NO_EFFECT', 'FULL', 'The entry only prints the message of an unused slot.'), (541012, 'SYS_NO_EFFECT', 'FULL', 'The entry only prints the message of an unused slot.'), (542009, 'SYS_NO_EFFECT', 'FULL', 'The entry only prints the message of an unused slot.'), (542010, 'SYS_NO_EFFECT', 'FULL', 'The entry only prints the message of an unused slot.'), (542012, 'SYS_NO_EFFECT', 'FULL', 'The entry only prints the message of an unused slot.'), (541011, 'HW_PRINTER_TEST', 'FULL', None), (542011, 'HW_PRINTER_TEST', 'FULL', None), (543011, 'HW_PRINTER_TEST', 'FULL', None), (542008, 'HW_PRINTER_MODE', 'FULL', 'It asks and sets the serial line parameters.'), (543008, 'HW_PRINTER_MODE', 'PARTIAL', 'Menu of the printer modes.'), (543010, 'HW_PRINTER_MODE', 'FULL', None), (543012, 'PROG_RECALL', 'FULL', None), (543015, 'TAPE_PROG_SAVE', 'FULL', None), (543016, 'TAPE_PROG_LOAD', 'FULL', None), (543017, 'TAPE_DATA_SAVE', 'FULL', None), (543018, 'TAPE_DATA_LOAD', 'FULL', None), (548001, 'SYS_RUN_PROGRAM', 'FULL', None), (548101, 'SYS_RUN_PROGRAM', 'FULL', None), (546106, 'DOS_CHDIR', 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.'), (546112, 'DOS_MKDIR', 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.'), (546113, 'DOS_RMDIR', 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.'), (546116, 'PROG_RECALL', 'PARTIAL', 'Inferred from the routine in the box ROM and from the V1.2 word.'), (546117, 'TIME_CLOCK_SHOW', 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.'), (546118, 'TIME_CLOCK_SHOW', 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.'), (546119, 'IO_JOYSTICK', 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.'), (546120, 'IO_JOYSTICK', 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.'), (546121, 'PLOT_LINE', 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.'), (546122, 'SCREEN_BACKGROUND', 'PARTIAL', 'Inferred from the name of the word and the V1.2 firmware: da verificare.'), (546115, 'SYS_CARD_START', 'PARTIAL', 'The table entry jumps to the start-up routine of the card.'), (546107, 'LINK_MEMORY_SAVE', 'PARTIAL', 'A fixed block of 5,760 bytes, with no file name.'), (546108, 'LINK_MEMORY_LOAD', 'PARTIAL', 'A fixed block of 5,760 bytes, with no file name.'), (546109, 'MEM_BANK_SELECT', 'PARTIAL', 'An EPROM of the box; with no parameter it only shows the current one.'), (546110, 'MEM_BANK_SELECT', 'FULL', 'RAM bank 0 to 7; with no number it only shows the current one.')]:
        w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, '%s', %s FROM action WHERE code = '%s';" % (cid_, cov_, q(note_) if note_ else 'NULL', act_))
    # the last commands without action
    for cid_, act_ in [(531001, 'SYS_FUNCTION_SELECT'), (541001, 'SYS_FUNCTION_SELECT'), (542001, 'SYS_FUNCTION_SELECT'), (543001, 'SYS_FUNCTION_SELECT'), (545004, 'SYS_CARD_START'), (544001, 'SYS_CARD_START'), (546001, 'SYS_CARD_START'), (551013, 'SYS_VERSION_SHOW'), (546111, 'SYS_VERSION_SHOW'), (547002, 'MEM_BANK_GET'), (551081, 'SCREEN_GRAPHIC_MODE'), (551090, 'SCREEN_VIDEO_SWITCH'), (551088, 'DOS_IMAGE_WRITE'), (551089, 'DOS_IMAGE_READ'), (551091, 'DOS_IMAGE_CHECK'), (551099, 'NET_HIGHSCORE_SYNC'), (551011, 'HW_CLOCK_SET_BIT')]:
        w("INSERT INTO firmware_command_action (firmware_command_id, action_id, coverage, notes) SELECT %d, id, 'FULL', NULL FROM action WHERE code = '%s';" % (cid_, act_))
    # every syntax form of the layer gets the actions of its firmware command (the forms of DATE, TIME and Q split by read and set)
    w("INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT f.id, fca.action_id, fca.coverage, fca.notes FROM syntax_form f "
      "JOIN entry e ON e.id = f.entry_id JOIN firmware_command fc ON fc.entry_id = e.id JOIN firmware_command_action fca ON fca.firmware_command_id = fc.id "
      "JOIN action a ON a.id = fca.action_id WHERE e.layer_id = %d AND NOT EXISTS (SELECT 1 FROM form_action x WHERE x.form_id = f.id) "
      "AND NOT (e.name = 'USB DATE' AND ((f.title = 'Read the date' AND a.code = 'TIME_DATE_SET') OR (f.title = 'Set the date' AND a.code = 'TIME_DATE_GET'))) "
      "AND NOT (e.name = 'USB TIME' AND ((f.title = 'Read the time' AND a.code = 'TIME_TIME_SET') OR (f.title = 'Set the time' AND a.code = 'TIME_TIME_GET'))) "
      "AND NOT (e.name = 'USB Q' AND ((f.title = 'Read the Q line' AND a.code = 'IO_Q_SET') OR (f.title = 'Set the Q line' AND a.code = 'IO_Q_GET')));" % L_SB)
    w("UPDATE form_action SET coverage = 'FULL', notes = NULL WHERE form_id IN (SELECT f.id FROM syntax_form f JOIN entry e ON e.id = f.entry_id "
      "WHERE e.layer_id = %d AND ((e.name = 'USB DATE' AND f.title IN ('Read the date', 'Set the date')) OR (e.name = 'USB TIME' AND f.title IN ('Read the time', 'Set the time')) "
      "OR (e.name = 'USB Q' AND f.title IN ('Read the Q line', 'Set the Q line')))) AND notes LIKE '%%reads%%';" % L_SB)
    # USB is only a container of the USB commands (rule of 2026-12-14): it replaces TOUT and each command has its own entry
    core_tout = c.ID + 1001 + [x["name"] for x in c.ENTRIES].index("TOUT")
    w(row("entry", dict(id=D + 0, layer_id=L_SB, name="USB", category_id=c.CATEGORY["STATEMENT"], operation="REPLACE", redefines_id=core_tout,
                        description="Gives a command to the Superboard. The word after `USB` selects the command, and each command has an entry of its own, "
                                    "for example `USB MON`, `USB DMON`, `USB CLOCK` or `USB SCREEN`.",
                        difference_notes="The Superboard BASIC has the word `USB` where the COMX BASIC has `TOUT`.",
                        notes="This entry only groups the commands of the Superboard: it has no syntax of its own, and each command has its own entry.",
                        usage_mode="BOTH", implemented=1)))
    w(row("entry_source", dict(entry_id=D + 0, source_id=SRC_ROM, page="token of the word USB in the Superboard ROM")))
    w(f"UPDATE entry SET container = 1 WHERE id = {D + 0};")
    w(f"UPDATE entry SET parent_id = {D + 0} WHERE layer_id = {L_SB} AND name LIKE 'USB %';")
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_zzusb.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path, len(text), "bytes")
