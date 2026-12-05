"""BASIC 2 BASIC - COMX-35 Superboard V1.2: the USB statements, one firmware command each (comx35_zzusb.sql).

Generates data/comx35_zzusb.sql:   python data/comx35_zzusb.py
Loads after comx35_zzcards.sql (alphabetical order), which holds the CARD entries of the same firmware (COMX35_SUPERBOARD_FW).
ID block: the COMX-35 block, sub-block 550000+.

Input: data/sources/comx35/COMX_SB_usb_command_table.csv, the command table of bank 0 of the card ROM (`sb.c000-0.bin`, `$C013-$C3F5`, 112 records)
read with the format of the manual (appendix B, SB ROM Bank 0): text (a byte above `$80` is a token of the BASIC), type code, start address, optional
slot code (bank = slot code / 32), optional second type with its address and slot code. The syntax and the page are those of the manual
where a heading `USB name ...` exists (91 of 112); the rest has `USB name` and only the first page where the manual mentions the command.
The commands are statements that the `USB` token (`$F816`) dispatches: they are not reached with CARD or CALL, so there are no firmware_access rows.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c
import comx35_firmware as fwm
from comx35 import q, row

D = c.ID + 50000
FW_SB = fwm.FW_SB
SRC_SB = fwm.SRC_SB
SRC_ROM = D + 101
DIALECT_SB, L_SB = D + 1, D + 2
CSV = os.path.join(HERE, "sources", "comx35", "COMX_SB_usb_command_table.csv")

SOURCES = [
    (SRC_ROM, "Superboard V1.2 firmware, bank 0 of the card ROM (sb.c000-0.bin)", "Ed Keefe, Marcel van Tongeren", "Emma 02 project (data/Comx/Usb FW)", None, "OTHER", None,
     "8,192 bytes at `$C000-$DFFF`, md5 d72008f17dd5a4f484366193f8a58f6e; header `00 21 10` and `SBV1.2 - MAIN`, `LBR $C915` at `$C010`; the USB command table is `$C013-$C3F5` "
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
                        notes="SB BASIC ROM (COMX BASIC V1.01-V1.03 family with about 1,900 bytes changed, FW build 200) and the USB firmware of the Superboard card "
                              "(slot 4): see the firmware COMX35_SUPERBOARD_FW and COMX_Superboard_firmware_analysis.md. Entries of the language are not written yet.")))
    w("UPDATE layer SET hardware_module_id = (SELECT id FROM hardware_module WHERE code = 'COMX35_SUPERBOARD') WHERE id = %d;" % L_SB)
    w(row("dialect", dict(id=DIALECT_SB, code="COMX35_SUPERBOARD_BASIC", name="COMX-35 Superboard BASIC", version="SB BASIC ROM, FW build 200", author="Ed Keefe, Marcel van Tongeren",
                          year=2016, notes="The COMX-35 BASIC with the patches and additions of the Superboard card (USB statements, text errors, expressions as arguments). "
                                           "Derives from the COMX BASIC V1.01-V1.03 family (closest comx35.1.1.bin)." )))
    w(row("dialect_layer", dict(dialect_id=DIALECT_SB, layer_id=c.L_CORE, position=1, presence="REQUIRED")))
    w(row("dialect_layer", dict(dialect_id=DIALECT_SB, layer_id=L_SB, position=2, presence="REQUIRED")))
    # DOS, printer and 80 columns REQUIRE the box layer (the `CARD` statements are box firmware); on the Superboard that firmware is part of the
    # card ROM (taxonomy/Relazioni_non_genealogiche_BASIC.md: Superboard contains the box ROM), so the box layer is not stacked: the requirement is met by the Superboard layer.
    import comx35_dos as dos
    import comx35_printer as pr
    import comx35_80col as col
    for pos, lid in enumerate([dos.L_DOS, pr.L_PR, col.L80], start=3):
        w(row("dialect_layer", dict(dialect_id=DIALECT_SB, layer_id=lid, position=pos, presence="OPTIONAL")))
    w(row("machine_dialect", dict(machine_id=c.COMX35, dialect_id=DIALECT_SB, medium="OTHER", is_default=0, notes=None)))
    node = (D + 300000) * 10
    for r in rows:
        pos = 4 + int(r["pos"])
        cid = D + 1000 + int(r["pos"])
        name = r["name"]
        syntax = r["manual_syntax"] or "USB " + name
        manual = bool(r["manual_syntax"])
        t1 = int(r["type1"], 16)
        d = ("Statement of the Superboard V1.2 firmware, keyword `%s` after `USB`. Entry %d of the command table (`$%s` in bank 0 of the card ROM): %s; type `$%s` (%s)."
             % (name, int(r["pos"]), r["table_addr"], where(r["addr1"], r["slot1"], r["bank1"]), r["type1"], flags(t1)))
        if r["type2"]:
            t2 = int(r["type2"], 16)
            d += " Second form (for example the form that returns a value): %s; type `$%s` (%s)." % (where(r["addr2"], r["slot2"], r["bank2"]), r["type2"], flags(t2))
        if r["other_syntaxes"]:
            d += " Other forms in the manual: " + r["other_syntaxes"] + "."
        if not manual:
            d += " The manual has no heading with the syntax of this command" + (" (first mention on page %s)." % r["manual_page"] if r["manual_page"] else ".")
        w(row("firmware_command", dict(id=cid, firmware_id=FW_SB, position=pos, name="USB " + name, syntax=syntax, description=d,
                                       evidence="MANUAL" if manual else "INFERRED", source_id=SRC_SB if manual else SRC_ROM,
                                       page=("p. %s" % r["manual_page"]) if r["manual_page"] else "table $%s" % r["table_addr"])))
        node += 1
        root = node
        w(row("syntax_node", dict(id=root, firmware_command_id=cid, parent_id=None, position=1, kind="SEQUENCE")))
        for j, t in enumerate(["USB", name], start=1):
            node += 1
            w(row("syntax_node", dict(id=node, firmware_command_id=cid, parent_id=root, position=j, kind="LITERAL", text=t, attached=0)))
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
