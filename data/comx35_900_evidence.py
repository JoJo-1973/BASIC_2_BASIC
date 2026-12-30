"""BASIC 2 BASIC - COMX-35: default evidence of the rows that have none, 2026-12-26.

Generates data/comx35_900_evidence.sql:   python data/comx35_900_evidence.py
Loaded last (name order). It only fills evidence where it is still NULL, so an explicit value written by another
generator wins. Nothing here sets verified (only the user does). The rules are derived from where each fact comes from;
where the origin is a reading of the ROM or the cards (not a manual) the value is INFERRED:
- entry: INFERRED if one of its syntax forms is INFERRED, TESTED if all forms are TESTED, else MANUAL; no forms: INFERRED.
- keyword: the evidence of the entry with the same name in the same layer, else INFERRED.
- token: INFERRED (read from the ROM keyword table and dispatch table; the tokeniser was run only in the emulator).
- error: MANUAL for the core, DOS and F&M layers (appendix lists of the manuals); INFERRED for the others (messages read
  from the ROM of the cards, the Superboard and the USB card, and the expansion box).
- key_code: TESTED when the note says so, INFERRED for the 80-column board (read from its ROM), else MANUAL (manual tables
  and the photograph of the keyboard).
- color: MANUAL (manual table 2.3.1 and the CDP1869 data sheet).
- screen_code: INFERRED for the 80-column board mode, MANUAL for the 40-column set.
- example: see below.
- editor_config, editor_config_switch, block_structure, block_structure_part, abbreviation, attribute, character_mode: MANUAL.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = "BETWEEN 500000 AND 599999"
# 592023 is the CARD of F&M BASIC V2.00; the Emma run was the CARD of the box firmware (a different form): stays INFERRED
NOT_THIS_FORM = {592023}

STATEMENTS = [
    # entries: from the evidence of their syntax forms
    "UPDATE entry SET evidence = CASE "
    "WHEN NOT EXISTS (SELECT 1 FROM syntax_form f WHERE f.entry_id = entry.id) THEN 'INFERRED' "
    "WHEN EXISTS (SELECT 1 FROM syntax_form f WHERE f.entry_id = entry.id AND f.evidence = 'INFERRED') THEN 'INFERRED' "
    "WHEN NOT EXISTS (SELECT 1 FROM syntax_form f WHERE f.entry_id = entry.id AND f.evidence <> 'TESTED') THEN 'TESTED' "
    "ELSE 'MANUAL' END WHERE evidence IS NULL AND id %s;" % R,
    "UPDATE keyword SET evidence = COALESCE((SELECT CASE e.evidence WHEN 'TESTED' THEN 'MANUAL' ELSE e.evidence END FROM entry e WHERE e.layer_id = keyword.layer_id "
    "AND e.name = keyword.text COLLATE NOCASE LIMIT 1), 'INFERRED') WHERE evidence IS NULL AND id %s;" % R,
    "UPDATE token SET evidence = 'INFERRED' WHERE evidence IS NULL AND id %s;" % R,
    "UPDATE error SET evidence = CASE WHEN layer_id IN (SELECT id FROM layer WHERE code IN "
    "('COMX35_V100_core','COMX35_DOS_layer','COMX35_FM_V200_layer')) THEN 'MANUAL' ELSE 'INFERRED' END "
    "WHERE evidence IS NULL AND id %s;" % R,
    "UPDATE key_code SET evidence = CASE WHEN notes LIKE '%%TESTED%%' THEN 'TESTED' "
    "WHEN layer_id IN (SELECT id FROM layer WHERE code = 'COMX35_80COL_layer') THEN 'INFERRED' ELSE 'MANUAL' END "
    "WHERE evidence IS NULL AND layer_id %s;" % R,   # by layer: the ids of the keyboard rows are generated outside the block
    "UPDATE color SET evidence = 'MANUAL' WHERE evidence IS NULL AND id %s;" % R,
    "UPDATE screen_code SET evidence = CASE WHEN mode_id IS NULL THEN 'MANUAL' ELSE 'INFERRED' END "
    "WHERE evidence IS NULL AND id %s;" % R,
]
# examples: the expected result printed in a source is MANUAL; a result written without a source is INFERRED; examples
# without an expected result stay NULL (not assessed) until they are run on Emma (then TESTED).
STATEMENTS.append("UPDATE example SET evidence = CASE WHEN EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'example' AND f.row_id = example.id) THEN 'MANUAL' ELSE 'INFERRED' END "
                  "WHERE evidence IS NULL AND expected_result IS NOT NULL AND expected_result <> '' "
                  "AND entry_id %s;" % R)
# the remaining examples (no expected result, not run yet): MANUAL if printed in a source, else INFERRED; TESTED only after
# the run on Emma and the review of Rule T of their entry
STATEMENTS.append("UPDATE example SET evidence = CASE WHEN EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'example' AND f.row_id = example.id) THEN 'MANUAL' ELSE 'INFERRED' END "
                  "WHERE evidence IS NULL AND entry_id %s;" % R)

# Rule of the 22 tables added 2026-12-27 (message of Organizzazione): evidence of the rows of the COMX block; the value follows
# where the fact comes from: a note that says TESTED or INFERRED decides, else the source is a manual or a data sheet (MANUAL);
# rows read from a ROM listing (keys, error commands, music notes computed from the data sheet) are INFERRED.
def _note_ev(col):
    return ("CASE WHEN " + col + " LIKE '%TESTED%' THEN 'TESTED' WHEN " + col + " LIKE '%INFERRED%' THEN 'INFERRED' ELSE 'MANUAL' END")


_B = "BETWEEN 500000 AND 599999"
STATEMENTS += [
    "UPDATE machine SET evidence = 'MANUAL' WHERE evidence IS NULL AND id " + _B + ";",
    "UPDATE machine_peripheral SET evidence = " + _note_ev("notes") + " WHERE evidence IS NULL AND machine_id " + _B + ";",
    "UPDATE machine_hardware_module SET evidence = " + _note_ev("notes") + " WHERE evidence IS NULL AND machine_id " + _B + ";",
    "UPDATE machine_dialect SET evidence = " + _note_ev("notes") + " WHERE evidence IS NULL AND machine_id " + _B + ";",
    "UPDATE data_type SET evidence = " + _note_ev("notes") + " WHERE evidence IS NULL AND layer_id " + _B + ";",
    "UPDATE variable_kind SET evidence = " + _note_ev("notes") + " WHERE evidence IS NULL AND layer_id " + _B + ";",
    "UPDATE parameter_kind SET evidence = " + _note_ev("notes") + " WHERE evidence IS NULL AND (id " + _B + " OR layer_id " + _B + " OR firmware_id " + _B + ");",
    "UPDATE musical_note SET evidence = 'INFERRED' WHERE evidence IS NULL AND layer_id " + _B + ";",
    "UPDATE palette_entry SET evidence = COALESCE((SELECT p.evidence FROM palette p WHERE p.id = palette_entry.palette_id), 'MANUAL') "
    "WHERE evidence IS NULL AND palette_id " + _B + ";",
    "UPDATE palette_selector SET evidence = COALESCE((SELECT p.evidence FROM palette p WHERE p.id = palette_selector.palette_id), 'MANUAL') "
    "WHERE evidence IS NULL AND palette_id " + _B + ";",
    "UPDATE firmware SET evidence = " + _note_ev("COALESCE(notes, '') || COALESCE(description, '')") + " WHERE evidence IS NULL AND id " + _B + ";",
    "UPDATE firmware_input_key SET evidence = 'INFERRED' WHERE evidence IS NULL AND firmware_id " + _B + ";",
    "UPDATE firmware_error_command SET evidence = 'INFERRED' WHERE evidence IS NULL AND firmware_id " + _B + ";",
    "UPDATE firmware_command_action SET evidence = COALESCE((SELECT c.evidence FROM firmware_command c WHERE c.id = "
    "firmware_command_action.firmware_command_id), 'INFERRED') WHERE evidence IS NULL AND firmware_command_id " + _B + ";",
    "UPDATE form_action SET evidence = CASE (SELECT f.evidence FROM syntax_form f WHERE f.id = form_action.form_id) "
    "WHEN 'MANUAL' THEN 'MANUAL' ELSE 'INFERRED' END WHERE evidence IS NULL AND (form_id " + _B + " OR firmware_id " + _B + ");",
    "UPDATE procedure_step SET evidence = " + _note_ev("COALESCE(expected_result, '')") + " WHERE evidence IS NULL AND procedure_id " + _B + ";",
    "UPDATE entry_error SET evidence = CASE WHEN cause LIKE '%TESTED%' THEN 'TESTED' ELSE COALESCE((SELECT x.evidence FROM error x, entry en "
    "WHERE en.id = entry_error.entry_id AND x.code = entry_error.error_code AND x.layer_id = en.layer_id LIMIT 1), 'INFERRED') END "
    "WHERE evidence IS NULL AND entry_id " + _B + ";",
    "UPDATE error_rule SET evidence = " + _note_ev("COALESCE(cause, '')") + " WHERE evidence IS NULL AND layer_id " + _B + ";",
]
for t in ("editor_config", "editor_config_switch", "block_structure", "block_structure_part", "abbreviation",
          "attribute", "character_mode"):
    STATEMENTS.append("UPDATE %s SET evidence = 'MANUAL' WHERE evidence IS NULL AND id %s;" % (t, R))


def csv_statements():
    """Results of the Emma runs (Test), read from the coverage files: they are applied first, so they win over the defaults."""
    import csv
    from comx35 import q
    out = []
    path = os.path.join(HERE, "sources", "comx35", "coverage_examples.csv")
    if os.path.exists(path):
        for r in csv.DictReader(open(path, encoding="utf-8", newline="")):
            ev = (r.get("evidence_to_set") or "").strip()
            res = (r.get("emma_result") or "").strip()
            if not res or not ev.upper().startswith("TESTED"):
                continue
            exp = (r.get("expected_result") or "").strip()
            # Rule T: an example is TESTED only when its entry has the review of all its properties; until then the run is
            # recorded in the expected result and the evidence is INFERRED (data/comx35_950_review.py raises it to TESTED)
            sets = ["evidence = CASE WHEN EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'example' AND f.row_id = example.id) THEN 'MANUAL' ELSE 'INFERRED' END"]
            if not exp:
                text = res
                if r.get("layer", "").startswith("COMX35_DOS"):
                    text = "On the Emma test disk (the result depends on the disk image): " + res
                sets.append("expected_result = %s" % q(text))
            # the id of an example is generated by the load order: it is found by entry, layer, title and code (never by id)
            out.append("UPDATE example SET %s WHERE entry_id IN (SELECT e.id FROM entry e WHERE e.name = %s AND e.id %s "
                       "AND e.layer_id = (SELECT id FROM layer WHERE code = %s)) AND title = %s AND code = %s;"
                       % (", ".join(sets), q(r["entry"]), R, q(r["layer"]), q(r["title"]), q(r["code"])))
    path = os.path.join(HERE, "sources", "comx35", "coverage_inferred_forms.csv")
    if os.path.exists(path):
        for r in csv.DictReader(open(path, encoding="utf-8", newline="")):
            ev = (r.get("evidence_to_set") or "").strip()
            if int(r["form_id"]) in NOT_THIS_FORM:
                continue
            if (r.get("emma_result") or "").strip() and ev.upper().startswith("TESTED"):
                out.append("UPDATE syntax_form SET evidence = 'TESTED' WHERE id = %d;" % int(r["form_id"]))
    # Messages seen on Emma: ERR CODE 130 (DOS, many runs C1497 etc.) and ERR CODE 5 (core, `CALL 49152`, C1704 family)
    # the table error is STATIC: its ceiling is MANUAL (user decision 2026-12-30), the messages seen on Emma stay in the notes
    out.append("UPDATE error SET evidence = 'MANUAL' WHERE number IN (130, 5) AND layer_id IN "
               "(SELECT id FROM layer WHERE code IN ('COMX35_DOS_layer', 'COMX35_V100_core')) AND id BETWEEN 500000 AND 599999;")
    return out


def generate():
    # ceiling of the evidence (user decision 2026-12-30): firmware is a DOCUMENT table, at most MANUAL (after the statements that set it from the notes)
    cap = ["UPDATE firmware SET evidence = 'MANUAL' WHERE evidence = 'TESTED' AND id BETWEEN 500000 AND 599999;"]
    out = ["BEGIN;"] + csv_statements() + STATEMENTS + cap + ["COMMIT;"]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_900_evidence.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
