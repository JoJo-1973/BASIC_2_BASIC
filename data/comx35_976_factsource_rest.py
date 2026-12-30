"""BASIC 2 BASIC - COMX-35: sources of the last rows that had evidence MANUAL and no fact_source (message of Organizzazione 2026-12-30 2315).

Generates data/comx35_976_factsource_rest.sql:   python data/comx35_976_factsource_rest.py
Pages of the Introduction manual [500002] read on the scan of 2026-12-30 (printed page; the PDF page is printed + 23): 80 programs, statements,
expressions; 81 numbers and variables; 82-84 operators; 92 strings (127 characters), 96 concatenation; 102 GOTO and IF; 112 DEFINT;
113 DEFUS; 114 DIM; 115 FIXED and REM. Other pages are those of MANUAL_PAGES in comx35.py (47 FOR, 51 GOSUB, 63 PSAVE, 70 TIMOUT).
A row whose fact no page, listing or document states is lowered to INFERRED (list INFERRED below). Nothing here sets verified.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
INTRO, ROM, TECH, DOS = 500002, 500001, 500004, 500006

# (table, id, source, page, location)
BY_ID = [
    ("abbreviation", 500001, ROM, None, "@ $112D"), ("abbreviation", 500002, ROM, None, None),
    ("attribute", 504600, ROM, None, "@ $0D7C"),
    ("block_structure", 509001, INTRO, "47", None), ("block_structure", 509002, INTRO, "51", None),
    ("block_structure_part", 509102, INTRO, "47", None), ("block_structure_part", 509103, INTRO, "47", None),
    ("block_structure_part", 509203, INTRO, "51", None), ("block_structure_part", 509204, INTRO, "70", None),
    ("block_structure_part", 509205, INTRO, "51", None),
    ("character_mode", 567500, 560002, None, None),
    ("data_type", 500703, INTRO, "92", None),
    ("feature", 85, INTRO, "112", None), ("feature", 86, INTRO, "92", None), ("feature", 99, INTRO, "47", None),
    ("firmware", 530005, 530102, None, None), ("firmware", 530006, 530102, None, None),
    ("machine", 500001, TECH, "3", None),
    ("memory_area", 7, TECH, None, "sec. 4.2"),
    ("memory_pointer", 47, INTRO, "113", None), ("memory_pointer", 88, 580003, None, None),
    ("parameter_kind", 500801, INTRO, "80", None), ("parameter_kind", 500802, INTRO, "92", None),
    ("parameter_kind", 500803, INTRO, "80", None), ("parameter_kind", 500804, INTRO, "112", None),
    ("parameter_kind", 500805, INTRO, "92", None), ("parameter_kind", 500806, INTRO, "112", None),
    ("parameter_kind", 500807, INTRO, "80", None), ("parameter_kind", 500808, INTRO, "115", None),
    ("parameter_kind", 500809, INTRO, "102", None), ("parameter_kind", 500810, INTRO, "102", None),
    ("parameter_kind", 530900, 530101, None, None), ("parameter_kind", 540901, 580003, None, None),
    ("parameter_kind", 540902, 540101, None, None), ("parameter_kind", 540903, 540102, None, None),
    ("parameter_kind", 541002, 540105, None, None), ("parameter_kind", 541003, 540105, None, None),
    ("parameter_kind", 550801, DOS, None, None), ("parameter_kind", 550802, DOS, None, None), ("parameter_kind", 550803, DOS, None, None),
    ("parameter_kind", 550804, DOS, None, None), ("parameter_kind", 550805, DOS, None, None),
    ("parameter_kind", 570801, 570002, None, None), ("parameter_kind", 570803, 570002, None, None), ("parameter_kind", 570804, 570002, None, None),
    ("program_layout_field", 10, TECH, None, "sec. 4.2"), ("program_layout_field", 11, TECH, None, "sec. 4.2"),
    ("program_layout_field", 13, TECH, None, "sec. 4.2"),
    ("type_declaration", 1, INTRO, "112", None),
    ("variable_kind", 500711, INTRO, "81", None), ("variable_kind", 500712, INTRO, "81", None),
    ("variable_kind", 500713, INTRO, "114", None), ("variable_kind", 500714, INTRO, "114", None),
    ("variable_kind", 500715, INTRO, "92", None), ("variable_kind", 500716, INTRO, "96", None),
    ("machine_peripheral", 2, INTRO, "63", None), ("machine_peripheral", 3, DOS, None, None), ("machine_peripheral", 4, 580002, None, None),
    ("machine_peripheral", 5, INTRO, None, "App. A.2"), ("machine_peripheral", 6, 560002, None, None),
    ("machine_peripheral", 7, 570002, None, None), ("machine_peripheral", 8, 530101, None, None),
]
# machine_dialect: row_key machine/dialect
DIALECT = [(500001, ROM), (510001, 510101), (550001, 530102), (570001, 570002), (590001, 590002)]
# machine_hardware_module: (module code, source, page)
MODULE = [("COMX35_EXPANSION_BOX", 570002, None), ("COMX35_PRINTER_CARD", 570002, None), ("COMX35_THERMAL_PRINTER_CARD", 570002, None),
          ("COMX35_DISK_CONTROLLER_CARD", 570002, None), ("COMX35_80COL_CARD", 570002, None), ("COMX35_EPROM_PROGRAMMER_CARD", 570002, None),
          ("COMX35_NETWORK_CARD", 570002, None), ("COMX35_RAM_CARD", 570002, None), ("COMX35_SUPERBOARD", 530102, None),
          ("COMX35_CASSETTE_INTERFACE", INTRO, "63")]
# no page, listing or document states the fact: INFERRED
INFERRED = [("character_mode", 504700), ("feature", 105), ("memory_pointer", 48), ("parameter", 503068), ("key_read_method", 599952),
            ("editor_config", 599001), ("editor_config", 599002), ("editor_config", 599003),
            ("editor_config_switch", 599501), ("editor_config_switch", 599502), ("editor_config_switch", 599503)]


def q(v):
    return "NULL" if v is None else "'" + str(v).replace("'", "''") + "'"


out = ["-- generated by data/comx35_976_factsource_rest.py", "BEGIN;"]
n = 596300
for t, i, s, p, loc in BY_ID:
    out.append("INSERT OR IGNORE INTO fact_source (id, table_name, row_id, source_id, page, location) SELECT %d, %s, %d, %d, %s, %s WHERE EXISTS (SELECT 1 FROM %s WHERE id = %d);"
               % (n, q(t), i, s, q(p), q(loc), t, i))
    n += 1
for d, s in DIALECT:
    out.append("INSERT OR IGNORE INTO fact_source (id, table_name, row_key, source_id) SELECT %d, 'machine_dialect', '500001/%d', %d WHERE EXISTS (SELECT 1 FROM machine_dialect WHERE machine_id = 500001 AND dialect_id = %d);" % (n, d, s, d))
    n += 1
for code, s, p in MODULE:
    out.append("INSERT OR IGNORE INTO fact_source (id, table_name, row_key, source_id, page) SELECT %d, 'machine_hardware_module', '500001/' || h.id, %d, %s FROM hardware_module h "
               "WHERE h.code = %s AND EXISTS (SELECT 1 FROM machine_hardware_module m WHERE m.machine_id = 500001 AND m.hardware_module_id = h.id);" % (n, s, q(p), q(code)))
    n += 1
for t, i in INFERRED:
    out.append("UPDATE %s SET evidence = 'INFERRED' WHERE id = %d;" % (t, i))
# the F&M EPROM switchboard card is an assumption (see comx35_100_modules.py)
out.append("UPDATE machine_hardware_module SET evidence = 'INFERRED' WHERE machine_id = 500001 AND hardware_module_id = (SELECT id FROM hardware_module WHERE code = 'COMX35_FM_EPROM_SWITCHBOARD');")
out.append("COMMIT;")
with open(os.path.join(HERE, "comx35_976_factsource_rest.sql"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(out) + "\n")
print(n - 596300, "source rows,", len(INFERRED) + 1, "rows lowered to INFERRED")
