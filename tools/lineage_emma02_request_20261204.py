"""One-off: applies the request of the chat 'COMX-35 (e derivati)' of 04/12/2026 to the lineage CSVs.
Writes only data/sources/lineage/*.csv (append and targeted edits). Run once."""
import csv, os, sys

L = sys.argv[1]
DAY = "2026-12-04"
CH = 'chat "COMX-35 (e derivati)", 2026-12-04'


def load(n):
    with open(os.path.join(L, n), encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f, delimiter=";")
        return r.fieldnames, list(r)


def save(n, fn, rows):
    with open(os.path.join(L, n), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fn, delimiter=";", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


nf, nodes = load("lineage_node.csv")
ef, edges = load("lineage_edge.csv")
pf, parties = load("party.csv")
npf, nparty = load("lineage_node_party.csv")
nsf, nsrc = load("lineage_node_source.csv")
esf, esrc = load("lineage_edge_source.csv")
sf, srcs = load("sources.csv")
rf, rels = load("lineage_relation.csv")
rsf, reserves = load("lineage_reserve.csv")
rnf, rnodes = load("lineage_reserve_node.csv")
byc = {r["code"]: r for r in nodes}


def node(code, fam, name, level, year, year_text, source_note, notes, status="VERIFIED", name_it=""):
    assert code not in byc, code
    r = dict(code=code, family_code=fam, name=name, name_it=name_it or name, level=level,
             year_from=year, year_to=year, year_text=year_text, status=status,
             verified_on=DAY if status == "VERIFIED" else "", dialect_name="", source_note=source_note, notes=notes)
    nodes.append(r)
    byc[code] = r


def edge(p, c, kind, status, notes=""):
    assert p in byc and c in byc, (p, c)
    edges.append(dict(parent_code=p, child_code=c, kind=kind, status=status, notes=notes))


def party(code, name, kind):
    if not any(r["code"] == code for r in parties):
        parties.append(dict(code=code, name=name, kind=kind))


def np(node_code, party_code, role, pos=1, notes=""):
    nparty.append(dict(node_code=node_code, party_code=party_code, role=role, position=str(pos), notes=notes))


def ns(node_code, source, fact, page="", notes=""):
    nsrc.append(dict(node_code=node_code, source_code=source, fact=fact, page=page, notes=notes))


def es(p, c, source, page="", notes=""):
    esrc.append(dict(parent_code=p, child_code=c, source_code=source, page=page, notes=notes))


def source(code, title, kind, url="", publisher="", notes=""):
    assert not any(r["code"] == code for r in srcs), code
    srcs.append(dict(code=code, title=title, author="", publisher=publisher, year="", kind=kind, url=url,
                     notes=notes, existing_source_id=""))


# ---------------- sources
ROM = "S_EMMA02_ROM_BANNERS"
source(ROM, "Emma 02 distribution folder: ROM files, configuration XML and sources (banners and strings read by the chat \"COMX-35 (e derivati)\", 2026-12-04)", "OTHER")
source("S_BASIC3_V11_MANUAL", "BASIC3 V1.1 user manual (Lee Hart, Chuck Yakym)", "MANUAL",
       "https://sunrise-ev.com/MembershipCard/BASIC3v11user.pdf", "", "Read only as a search extract, not as a whole document.")
source("S_NETRONICS_TB_MANUAL", "Netronics Tiny BASIC manual, Rev. A, 1978 (NTBManual.txt)", "MANUAL", "", "Netronics")
source("S_HUG_BASICTEXT", "BasicText.pdf: HUG-BASIC-1K (scan of 2023, header by Hugh Anderson, February 1980)", "OTHER")
source("S_TB_COMPILER_SOURCE", "bascom.asm: Tiny BASIC Compiler (source in the Emma 02 folder, 2005)", "OTHER")

# ---------------- parties
party("O_NETRONICS", "Netronics", "ORGANIZATION")
party("O_F_M", "F&M", "ORGANIZATION")
party("P_HUGH_ANDERSON", "Hugh Anderson", "PERSON")
party("P_MIKE_RILEY", "Mike Riley", "PERSON")

# ---------------- new nodes, family 16 (independent)
node("RCA_VP_701_FLOATING_POINT_BASIC_2_2", "16", "RCA VP-701 Floating Point BASIC 2.2", "DIALECT", "", "",
     'ROM banners "05BASIC-REL V2.2 / VP-701 BASIC / VER 2.2" read in Vip/fpb.bin, VipII/fpb.rom and vipii_2020.bin of the Emma 02 folder (' + CH + '); runs on COSMAC VIP / VIP II with a bootloader at 0-FF; emma02 calls it FPB and gives 32K as the maximum RAM. Year and author not known. No link declared with VP-700 Tiny BASIC or with Super BASIC.',
     "Developer note: author not known; producer RCA taken from the product name VP-701 (no copyright line read). The colour version fpb_color.bin (author unknown) and fpb_color_skip_loader.bin are not entered: probably adaptations, to be judged with the inclusion criterion once a comparison shows what they change.")
node("F_M_BASIC_V2_00_COMX_35", "16", "F&M BASIC V2.00 (COMX-35)", "DIALECT", "", "",
     'Banner "F&M BASIC V2.00 - COPYRIGHT F&M" read in the 8 KB ROM (Switchboard EPROM) and in the tape/disk version (.comx) of the Emma 02 folder (' + CH + '); messages in Dutch. Authors according to emma02: the author of the site and his brother, names not declared. Year not known; whether it extends or replaces COMX BASIC is not verified (reserve 22).',
     "Developer note: authors not named by the source. Level (new dialect or extension of COMX BASIC) to be decided after verifying the relation; no edge until then.")
node("HUG_BASIC_1K", "16", "HUG-BASIC-1K", "DIALECT", "1980", "February 1980",
     'Header of BasicText.pdf (scan of 2023): Hugh Anderson, February 1980; 1 KB interpreter, 26 integer variables 0-255 (16-bit calculations), hexadecimal keyboard input; machine HUG1802; the same ROM (BASIC1.bin) is in the ETI-660 and HEC1802 folders of the Emma 02 distribution (' + CH + '). No derivation declared: independent node. Not the same BASIC as RCA BASIC1: the file name BASIC1 is a homonym.',
     "")
node("NETRONICS_BASIC_LEVEL_III", "16", "Netronics BASIC Level III", "DIALECT", "1979", "",
     'Banner "NETRONICS BASIC LEV III A1 - COPYRIGHT 1979" in the ROM "ELF II BASIC III ROM.bin" of the Emma 02 folder (' + CH + '); card FULL BASIC Math/ROM. Relation with RCA BASIC3 (1981) not known: not linked without a source.',
     "Developer note: not stated by the source")
node("RC_BASIC", "16", "Rc/BASIC (L1, L2)", "DIALECT", "", "",
     'Banner "RC/Basic L2" in the Elf2K v1.12 and Pico/Elf v1.12 ROMs; files RcBasic L1/L2 .hex in the Emma 02 folder (' + CH + '); one source with #define for four builds (L1/L2 x ROM/Elf-OS) and one manual (site Mike-Riley-ElfEmulation, read only as a search extract). Years and relation with Tiny BASIC not known. Whether L1 and L2 are distinct versions is to be decided with the manual.',
     "Developer note: Mike Riley, from the name of the site that hosts the sources and the manual; no banner names the author.")
# family 5
node("NETRONICS_TINY_BASIC", "5", "Netronics Tiny BASIC (Elf II)", "DIALECT", "1978", "",
     'Netronics Tiny BASIC manual, Rev. A, copyright 1978 (NTBManual.txt in the Emma 02 folder; ' + CH + '): 4 KB, for ASCII keyboard and 1861 video or RS-232/20 mA, Elf II. The source in the folder is a re-creation by Richard Peters (2004) with thanks to Tom Pittman: not a node of its own. Placement under 1802 Tiny BASIC (Pittman) is plausible but no source declares it: no edge (reserve 23).',
     "Developer note: not stated by the source")
node("TINY_BASIC_COMPILER_RILEY", "5", "Tiny BASIC Compiler (Mike Riley)", "DIALECT", "2005", "",
     'Source bascom.asm (2005) in the Emma 02 folder (' + CH + '): compiles Tiny BASIC to an IL code run by a runtime (ILRUN); ROM versions and BascomM3.rom (Membership Card). TBshipIL.hex and tictacIL.hex are compiled programs, not dialects. Link with the IL of the Tiny BASIC Design Note not declared by the source: no edge (reserve 23).',
     "")
# COMX / Pecom / Telmac versions
node("COMX_BASIC_V1_04_HSDC", "16", "COMX BASIC V1.04 (with High Speed Direct Connect V1.00)", "VERSION", "", "",
     'ROM "1.04 + HIGH SPEED DIRECT CONNECT V1.00" in NTSC and PAL variants (banners "NTSC/PAL BASIC V1" and "HIGH SPEED DIRECT CONNECT V1.00") in the Emma 02 folder; 950 bytes differ from V1.03; the copies comx.* and comix.* of the 1.04 differ by 2 bytes (' + CH + ').',
     "Developer note: not stated by the source")
node("PECOM_32_BASIC", "16", "Pecom 32 BASIC", "VERSION", "", "",
     'ROM of 16 KB with banner "PECOM 32" in the Emma 02 folder (' + CH + '). Year not declared. Particularity according to emma02 only: a CALL routine switches between Cyrillic and Latin alphabets.',
     "Developer note: not stated by the source")
node("PECOM_64_BASIC_FIRST_ROM", "16", "Pecom 64 BASIC (first ROM, banner without number)", "VERSION", "", "",
     'ROM of 32 KB with banner "PECOM 64" and no version number in the Emma 02 folder (' + CH + '). Year not declared.',
     "Developer note: not stated by the source")
node("PECOM_64_BASIC_4_0", "16", "Pecom 64 BASIC 4.0", "VERSION", "", "",
     'ROM with banner "PECOM 64 VER. 4.0" in the Emma 02 folder (' + CH + '); 950 bytes differ from the first Pecom 64 ROM. Year not declared.',
     "Developer note: not stated by the source")
node("TELMAC_SBASIC_EXPANSION_ROM_1", "16", "Telmac SBASIC Expansion ROM 1 (version 151182)", "EXTENSION", "", "version 151182",
     '4 KB ROM in the Emma 02 folder (' + CH + '); according to emma02 it adds A/D, BITINP, MAP, TAPE and other commands.',
     "Developer note: not stated by the source")
node("TELMAC_SBASIC_EXPANSION_ROM_2", "16", "Telmac SBASIC Expansion ROM 2 (version 190482)", "EXTENSION", "", "version 190482",
     'emma02 only: disk commands (D%...); the ROM is not in the Emma 02 folder, so nothing was read (' + CH + ').',
     "Developer note: not stated by the source", status="UNVERIFIED")

edge("COMX_BASIC", "COMX_BASIC_V1_04_HSDC", "VERSION", "VERIFIED", "Version numbers of the banners; 950 bytes of difference from V1.03.")
edge("PECOM_BASIC", "PECOM_32_BASIC", "VERSION", "VERIFIED", "ROM banners.")
edge("PECOM_BASIC", "PECOM_64_BASIC_FIRST_ROM", "VERSION", "VERIFIED", "ROM banners.")
edge("PECOM_64_BASIC_FIRST_ROM", "PECOM_64_BASIC_4_0", "VERSION", "VERIFIED", "Version numbers of the banners; 950 bytes of difference.")
edge("TELMAC_SBASIC", "TELMAC_SBASIC_EXPANSION_ROM_1", "DESCENT", "VERIFIED", "Expansion of SBASIC (emma02).")
edge("TELMAC_SBASIC", "TELMAC_SBASIC_EXPANSION_ROM_2", "DESCENT", "UNVERIFIED", "Expansion of SBASIC (emma02); the ROM was not read.")

# ---------------- updates of existing nodes
q = byc["QUEST_SUPER_BASIC"]
q["source_note"] = q["source_note"] + ' Author Ron Cenker read in the ROM banners ("SUPER BASIC REL Q3.0 BY RON CENKER QUEST" for 3.0; "REL Q 5.0 / 6.0 BY RON CENKER, C 1980 QUEST ELECTRONICS" for 5.0 and 6.0; Emma 02 folder, ' + CH + '). Only the link with COMX/Pecom/Telmac stays "probable" (emma02).'
q["notes"] = ("ROMs in the Emma 02 folder: 1.4, 1.45, 1.46, 1.47 (12288 bytes, no banner, string \"BASIC IS INTACT !!!\"), 3.0, 5.0 (plus a serial variant and a monitor-mini + Super BASIC 5.0 combination), 6.0. "
              "Bytes different from 1.4: 38 (1.45), 53 (1.46), 129 (1.47). emma02 lists only 1.4, 3.0, 5.0 and 6.0; origin of 1.45-1.47 unknown, not entered as versions (reserve 24).")
c = byc["COMX_BASIC"]
c["source_note"] = c["source_note"] + ' ROM banners "COPYRIGHT 1983 BY COMX WORLD OPERATIONS LTD", BASIC V1.00, V1.01, V1.02, V1.03 read in the 16 KB COMX-35 ROMs of the Emma 02 folder (' + CH + '); the four ROMs differ by 2-5 bytes (version string included) and are not entered as separate versions.'
c["notes"] = (c["notes"] + " " if c["notes"] else "") + "The files comx35.1.2/1.3 of the folder are modified for COMIX (one LDA R0 in the interrupt routine): hardware variant of a few bytes, outside the inclusion criterion; the original 1.2/1.3 ROMs are not in the folder. COMIX-35 has no BASIC of its own (see the relations file)."
p = byc["PECOM_BASIC"]
p["notes"] = (p["notes"] + " " if p["notes"] else "") + "Versions (ROM banners): Pecom 32, Pecom 64 first ROM, Pecom 64 4.0."
t = byc["TELMAC_SBASIC"]
t["source_note"] = t["source_note"] + ' ROM of the TMC-600 (16 KB): "User expandable SBASIC v 24.3 - Copyright TELERCAS Oy" read in the Emma 02 folder (' + CH + ').'
b = byc["RCA_BASIC3"]
b["status"] = "VERIFIED"
b["verified_on"] = DAY
b["year_to"] = b["year_to"] or b["year_from"]
b["source_note"] = ('Banner "BASIC3 V0.0 - (C) RCA 1981" in the MCDS ROM (20 KB of software); banners "RCA Basic Level 3 v1.1" / "1802 BASIC3 V1.1" in the ROMs of the Membership Card and SBC1802 boards (Emma 02 folder, ' + CH + '); the version for the Elf in Emma 02 has BIOSIO calls by Richard Peters (adaptation, not entered). '
                    'Developer: user manual by Lee Hart and Chuck Yakym (sunrise-ev.com/MembershipCard/BASIC3v11user.pdf, read only as a search extract) says BASIC3 was written for the RCA 1802 by Ron Cenker in 1981. '
                    'The link Quest Super BASIC -> BASIC3 is declared by no source read. V0.0 and V1.1 are not entered as separate versions: no difference between them has been measured. '
                    'To investigate: file rca.basic4.v1.1.install.hex (a "BASIC4"?) and the MicroDOS files (basic1.img, BASIC1.INT/.CMP/.LIB, basic3.img, basic3_run_time.asm, RuntimeBasic-1802.bin).')
b["notes"] = "Developer note: Ron Cenker according to the BASIC3 V1.1 user manual (extract); RCA was the producer."
tb = byc["1802_TINY_BASIC"]
tb["notes"] = tb["notes"] + (" " if tb["notes"] else "") + ('Mapped here (by banner and monitor, not by a byte comparison): "Cosmac Tiny BASIC" of the kit CDP18S020 (manual MPM-203, date from the URL: September 1976, emma02; ROM and listing in the Emma 02 folder), same banner "COSMAC TINY BASIC" in the monitor+UT4 ROM of the Cosmicos. '
    'Not entered: "TINY BASIC" in the Studio 2020 ROM V0.02, "B Tiny Basic" in the Membership Card monitor ROMs, tiny.basic.interpreter.v2 and tinybasic_vdu.bin (VDU/ASCII version, author unknown). ' + CH + '.')

# parties
for r in nparty:
    if r["node_code"] == "QUEST_SUPER_BASIC" and r["party_code"] == "P_RON_CENKER":
        r["notes"] = "From the banners of the ROMs 3.0, 5.0 and 6.0"
nparty[:] = [r for r in nparty if not (r["node_code"] == "RCA_BASIC3" and r["role"] == "DEVELOPER" and r["party_code"] == "O_RCA")]
np("RCA_BASIC3", "P_RON_CENKER", "DEVELOPER", 1, "From the BASIC3 V1.1 user manual (search extract)")
np("RCA_VP_701_FLOATING_POINT_BASIC_2_2", "O_RCA", "PRODUCER", 1, "From the product name VP-701")
np("F_M_BASIC_V2_00_COMX_35", "O_F_M", "PRODUCER", 1)
np("HUG_BASIC_1K", "P_HUGH_ANDERSON", "DEVELOPER", 1)
np("NETRONICS_BASIC_LEVEL_III", "O_NETRONICS", "PRODUCER", 1)
np("RC_BASIC", "P_MIKE_RILEY", "DEVELOPER", 1, "From the name of the hosting site")
np("NETRONICS_TINY_BASIC", "O_NETRONICS", "PRODUCER", 1)
np("TINY_BASIC_COMPILER_RILEY", "P_MIKE_RILEY", "DEVELOPER", 1)

# ---------------- C9 rows for the new/changed VERIFIED rows
ns("QUEST_SUPER_BASIC", ROM, "EXISTENCE", "", "ROMs 1.4, 3.0, 5.0, 6.0 and the 1.45-1.47 files")
ns("QUEST_SUPER_BASIC", ROM, "AUTHOR", "", "Banners of the ROMs 3.0, 5.0, 6.0")
ns("COMX_BASIC", ROM, "EXISTENCE", "", "Banners V1.00-V1.03")
ns("COMX_BASIC", ROM, "YEAR", "", "Banner: copyright 1983")
ns("COMX_BASIC", ROM, "PRODUCER", "", "Banner: COMX World Operations Ltd")
ns("PECOM_BASIC", ROM, "EXISTENCE", "", "Banners PECOM 32, PECOM 64, PECOM 64 VER. 4.0")
ns("TELMAC_SBASIC", ROM, "EXISTENCE", "", "Banner v 24.3")
ns("TELMAC_SBASIC", ROM, "PRODUCER", "", "Banner: Copyright TELERCAS Oy")
ns("RCA_BASIC3", ROM, "EXISTENCE", "", "Banners V0.0 and V1.1")
ns("RCA_BASIC3", ROM, "YEAR", "", "Banner of V0.0: (C) RCA 1981")
ns("RCA_BASIC3", ROM, "PRODUCER", "", "Banner of V0.0: (C) RCA 1981")
ns("RCA_BASIC3", "S_BASIC3_V11_MANUAL", "AUTHOR", "", "Ron Cenker, 1981; read only as a search extract")
ns("1802_TINY_BASIC", ROM, "EXISTENCE", "", 'Banner "COSMAC TINY BASIC" in the Cosmicos monitor+UT4 ROM')
ns("RCA_VP_701_FLOATING_POINT_BASIC_2_2", ROM, "EXISTENCE")
ns("RCA_VP_701_FLOATING_POINT_BASIC_2_2", ROM, "PRODUCER", "", "From the product name VP-701; no copyright line read")
ns("F_M_BASIC_V2_00_COMX_35", ROM, "EXISTENCE")
ns("F_M_BASIC_V2_00_COMX_35", ROM, "PRODUCER", "", "Banner: COPYRIGHT F&M")
for f in ("EXISTENCE", "YEAR", "AUTHOR"):
    ns("HUG_BASIC_1K", "S_HUG_BASICTEXT", f)
ns("NETRONICS_BASIC_LEVEL_III", ROM, "EXISTENCE")
ns("NETRONICS_BASIC_LEVEL_III", ROM, "YEAR", "", "Banner: copyright 1979")
ns("NETRONICS_BASIC_LEVEL_III", ROM, "PRODUCER", "", "Banner: NETRONICS")
ns("RC_BASIC", ROM, "EXISTENCE")
ns("RC_BASIC", ROM, "AUTHOR", "", "From the name of the hosting site (Mike-Riley-ElfEmulation); no banner names the author")
for f in ("EXISTENCE", "YEAR", "PRODUCER"):
    ns("NETRONICS_TINY_BASIC", "S_NETRONICS_TB_MANUAL", f)
for f in ("EXISTENCE", "YEAR", "AUTHOR"):
    ns("TINY_BASIC_COMPILER_RILEY", "S_TB_COMPILER_SOURCE", f)
for code in ("COMX_BASIC_V1_04_HSDC", "PECOM_32_BASIC", "PECOM_64_BASIC_FIRST_ROM", "PECOM_64_BASIC_4_0"):
    ns(code, ROM, "EXISTENCE")
ns("TELMAC_SBASIC_EXPANSION_ROM_1", ROM, "EXISTENCE", "", "The 4 KB ROM file")
ns("TELMAC_SBASIC_EXPANSION_ROM_1", "S_EMMA02", "EXISTENCE", "", "Description and version")
es("COMX_BASIC", "COMX_BASIC_V1_04_HSDC", ROM)
es("PECOM_BASIC", "PECOM_32_BASIC", ROM)
es("PECOM_BASIC", "PECOM_64_BASIC_FIRST_ROM", ROM)
es("PECOM_64_BASIC_FIRST_ROM", "PECOM_64_BASIC_4_0", ROM)
es("TELMAC_SBASIC", "TELMAC_SBASIC_EXPANSION_ROM_1", "S_EMMA02")

# edge note of Quest -> RCA BASIC3
for r in edges:
    if r["parent_code"] == "QUEST_SUPER_BASIC" and r["child_code"] == "RCA_BASIC3":
        r["notes"] = 'Reserve 9: same author (Ron Cenker) according to the Super BASIC banners and the BASIC3 manual extract; derivation declared by no source read.'

# ---------------- relation
rels.append(dict(node_a_code="RC_BASIC", node_b_code="RCA_BASIC3", kind="SAME_HARDWARE", status="VERIFIED",
                 notes="Both are present on the Elf2K, Pico/Elf, SBC1802 and Membership Card boards (ROM banners read in the Emma 02 folder; a Tiny BASIC is on the same boards, no new node)."))

# ---------------- reserves
for r in reserves:
    if r["number"] == "9":
        r["text"] = ('Quest Super BASIC as root of the 1802 branch: "probably", according to emma02. Update 04/12/2026: the author Ron Cenker is read in the banners of the ROMs 3.0, 5.0 and 6.0, '
                     'and a manual extract gives him as the author of RCA BASIC3 too; the derivation of COMX, Pecom, Telmac (emma02, "most likely") and of BASIC3 (no source) is still not declared.')
reserves.append(dict(number="22", text="F&M BASIC V2.00 for the COMX-35: level (new dialect or extension) and relation with COMX BASIC not verified; no edge until the ROM is compared with COMX BASIC.", resolved="0", **({"notes": ""} if "notes" in rsf else {})))
reserves.append(dict(number="23", text="Netronics Tiny BASIC (Elf II, 1978) and Tiny BASIC Compiler (Mike Riley, 2005): placement under Pittman's 1802 Tiny BASIC and under the Tiny BASIC Design Note is plausible but declared by no source; no edge.", resolved="0", **({"notes": ""} if "notes" in rsf else {})))
reserves.append(dict(number="24", text="ROM variants not entered because no comparison shows a change of the language: Quest Super BASIC 1.45-1.47 (38/53/129 bytes from 1.4, origin unknown), COMX V1.01-V1.03 (2-5 bytes), RCA BASIC3 V0.0 and V1.1, fpb_color of the VP-701 FPB, tinybasic_vdu. Also to check: the 950 bytes between COMX 1.03 and 1.04 and between the first Pecom 64 ROM and 4.0 (same bytes?).", resolved="0", **({"notes": ""} if "notes" in rsf else {})))
for n, codes in (("22", ["F_M_BASIC_V2_00_COMX_35", "COMX_BASIC"]),
                 ("23", ["NETRONICS_TINY_BASIC", "TINY_BASIC_COMPILER_RILEY", "1802_TINY_BASIC", "TINY_BASIC_DESIGN_NOTE"]),
                 ("24", ["QUEST_SUPER_BASIC", "COMX_BASIC", "PECOM_BASIC", "RCA_BASIC3", "RCA_VP_701_FLOATING_POINT_BASIC_2_2", "1802_TINY_BASIC"])):
    for c in codes:
        rnodes.append(dict(reserve_number=n, node_code=c))

for n, fn, rows in (("lineage_node.csv", nf, nodes), ("lineage_edge.csv", ef, edges), ("party.csv", pf, parties),
                    ("lineage_node_party.csv", npf, nparty), ("lineage_node_source.csv", nsf, nsrc),
                    ("lineage_edge_source.csv", esf, esrc), ("sources.csv", sf, srcs), ("lineage_relation.csv", rf, rels),
                    ("lineage_reserve.csv", rsf, reserves), ("lineage_reserve_node.csv", rnf, rnodes)):
    save(n, fn, rows)
print("ok")
