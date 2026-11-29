"""One-off generator: appends the structured sources (C9) for the remaining VERIFIED nodes and edges
of the lineage, from the free-text source_note / notes already in the CSVs.

Rules (decided with the user, 29/11/2026):
- Only what the note states is recorded. UNVERIFIED rows get no source rows.
- A cited source supports EXISTENCE and, when the node has a year, YEAR, unless the note says
  the year is not stated / to be verified (flag 'y': no YEAR row).
- AUTHOR / PRODUCER rows only where the note names them with a source (flags 'a:' / 'p:').
- Notes that cite no external source ("tree", "web search") point to two placeholder sources
  that say so, so that the weak rows can be found: S_TREE_ONLY and S_WEB_SEARCH_ONLY.
"""
import csv, os, re, sys

SRC = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else SRC


def rd(n, enc="utf-8-sig"):
    return list(csv.DictReader(open(os.path.join(SRC, n), encoding=enc, newline=""), delimiter=";"))


sources = rd("sources.csv")
by_url = {r["url"]: r["code"] for r in sources if r["url"]}
codes = {r["code"] for r in sources}
new_sources = []          # rows to append to sources.csv


def add_source(code, title, kind, url="", publisher="", notes="", year=""):
    if code in codes:
        return code
    codes.add(code)
    new_sources.append([code, title, "", publisher, year, kind, url, notes, ""])
    return code


def wp(title):
    url = "https://en.wikipedia.org/wiki/" + title.replace(" ", "_")
    if url in by_url:
        return by_url[url]
    code = "S_WP_" + re.sub(r"[^A-Z0-9]+", "_", title.upper()).strip("_")
    by_url[url] = code
    return add_source(code, title + " (Wikipedia)", "WEB", url, "Wikipedia")


CAT = {
    "TREE": ("S_TREE_ONLY", "BASIC 2 BASIC genealogical tree (taxonomy/Albero_BASIC_definitivo.md): no external source recorded", "OTHER", "", "", "Placeholder: the source note of the row cites only the tree. Needs an external source."),
    "WEB": ("S_WEB_SEARCH_ONLY", "Web search (no specific page recorded)", "OTHER", "", "", "Placeholder: the source note of the row says only 'web search'. Needs a specific source."),
    "WPX": ("S_WP_UNSPECIFIED", "Wikipedia (page not named in the source note)", "WEB", "", "Wikipedia", "Placeholder: the source note says only 'Wikipedia'."),
    "DDJ7601": ("S_DDJ_1976_01", "Dr. Dobb's Journal, January 1976 (secondary source)", "MAGAZINE", "", "", ""),
    "DDJ8502": ("S_DDJ_1985_02", "Dr. Dobb's Journal, February 1985", "MAGAZINE", "", "", ""),
    "SWTPC1": ("S_SWTPC_NEWSLETTER_1", "SWTPC newsletter no. 1, June 1976 (source code of Micro BASIC 1.3, deramp.com)", "OTHER", "", "", ""),
    "RETROTECH": ("S_RETROTECHNOLOGY", "retrotechnology.com (Herb Johnson)", "WEB", "", "", ""),
    "INMC": ("S_INMC_NEWS", "INMC News (Nascom)", "MAGAZINE", "", "", ""),
    "CHMEXIDY": ("S_CHM_EXIDY_1981", "Computer History Museum, Exidy 1981", "WEB", "", "Computer History Museum", ""),
    "EPSONPDF": ("S_EPSON_GLOBAL_PDF", "Epson Global PDF \"Microsoft's extended BASIC\"", "WEB", "", "Epson", ""),
    "HX20": ("S_EPSON_HX20_MANUAL", "Epson HX-20 manual", "MANUAL", "", "Epson", ""),
    "OLDCOMP": ("S_OLD_COMPUTERS", "old-computers.com", "WEB", "", "", ""),
    "AIM65": ("S_ROCKWELL_AIM65_MANUAL_1979", "Rockwell AIM-65 manual, March 1979 (\"8K BASIC by Microsoft\")", "MANUAL", "", "Rockwell", ""),
    "MSBASIC": ("S_MIST64_MSBASIC", "mist64/msbasic (GitHub repository)", "WEB", "https://github.com/mist64/msbasic", "", ""),
    "B65": ("S_BASIC65_MANUAL", "BASIC 65 Reference manual", "MANUAL", "", "", ""),
    "MCM37": ("S_MCMICROCOMPUTER_37", "MCmicrocomputer no. 37, January 1985, pp. 74-79 (T. Pantuso)", "MAGAZINE", "", "", ""),
    "RETROMAG11": ("S_RETROMAGAZINE_11", "RetroMagazine no. 11", "MAGAZINE", "", "", ""),
    "PLUS4WORLD": ("S_PLUS4WORLD", "plus4world (encyclopedia, forum and hardware pages)", "WEB", "", "", ""),
    "CC8404": ("S_CREATIVE_COMPUTING_1984_04", "Creative Computing, April 1984", "MAGAZINE", "", "", ""),
    "FUNET": ("S_FUNET_ROMS", "funet ROM files (spk3cc4, basic.318006-01)", "WEB", "", "", ""),
    "PAGETABLE": ("S_PAGETABLE_V364", "pagetable (V364 cancelled)", "WEB", "", "", ""),
    "MEGA65DIG": ("S_MEGA65_DIGEST_2025_04", "Dan's MEGA65 Digest, April 2025", "WEB", "", "", ""),
    "JSK": ("S_JAMESSKINGDOM", "jamesskingdom (VIC-1212; secondary)", "WEB", "", "", ""),
    "CBMMAN": ("S_COMMODORE_MANUAL", "Commodore manual (files.commodore.software)", "MANUAL", "", "Commodore", ""),
    "C64W_SG64": ("S_C64WIKI_SCREEN_GRAPHICS_64", "Screen Graphics 64 (C64-Wiki)", "WEB", "", "C64-Wiki", ""),
    "C64W_TSB": ("S_C64WIKI_TSB", "TSB (C64-Wiki)", "WEB", "", "C64-Wiki", ""),
    "C64W_ULTRA": ("S_C64WIKI_ULTRABASIC_64", "UltraBASIC 64 (C64-Wiki)", "WEB", "", "C64-Wiki", ""),
    "COMPUTE43": ("S_COMPUTE_43_1983_12", "COMPUTE! no. 43, December 1983, p. 198 (atarimagazines.com)", "MAGAZINE", "", "", ""),
    "COMPUTE42": ("S_COMPUTE_42_1983_11", "COMPUTE! no. 42, November 1983", "MAGAZINE", "", "", ""),
    "COMPUTE40": ("S_COMPUTE_40_1983_09", "COMPUTE! no. 40, September 1983 (review, atarimagazines.com)", "MAGAZINE", "", "", ""),
    "GAZETTE8504": ("S_COMPUTES_GAZETTE_1985_04", "COMPUTE!'s Gazette, April 1985 (atarimagazines.com)", "MAGAZINE", "", "", ""),
    "GAZETTE92": ("S_BEST_OF_GAZETTE_UTILITIES_1992", "Disk \"Best of Gazette Utilities 1992\" (COMPUTE!'s Gazette ads, 1993)", "OTHER", "", "", ""),
    "CCH": ("S_CENTRE_COMPUTING_HISTORY", "Centre for Computing History", "WEB", "", "", ""),
    "SPECTRUMCOMP": ("S_SPECTRUMCOMPUTING", "spectrumcomputing.co.uk", "WEB", "", "", ""),
    "LASERMAN": ("S_LASER_COMPILER_MANUAL", None, None, None, None, None),
    "ITCH": ("S_ITCHIO_WEDGE80", "Wedge80 (itch.io)", "WEB", "", "", ""),
    "LINUXFMT": ("S_LINUX_FORMAT", "Linux Format (Oric Atmos 1983)", "MAGAZINE", "", "", ""),
    "EMMA02": ("S_EMMA02", "emma02 (Quest Super BASIC and related pages)", "WEB", "", "", ""),
    "PCW1980": ("S_PCW_1980_EISENBACH", "Personal Computer World 1980 (Sue Eisenbach, via electrickery.nl)", "MAGAZINE", "", "", ""),
    "RETRONAUTS": ("S_RETRONAUTS", "Retronauts (Hu-BASIC)", "WEB", "", "", ""),
    "MZ700MAN": ("S_SHARP_MZ700_MANUAL", "Sharp MZ-700 manual", "MANUAL", "", "Sharp", ""),
    "PIXIV": ("S_PIXIV", "pixiv (S-BASIC / Hu-BASIC)", "WEB", "", "", ""),
    "ATARIARCH": ("S_ATARIARCHIVE", "atariarchive", "WEB", "", "", ""),
    "ATARIPROTOS": ("S_ATARIPROTOS", "atariprotos", "WEB", "", "", ""),
    "GHBATARI": ("S_GITHUB_BATARIBASIC", "bAtariBasic (GitHub)", "WEB", "", "", ""),
    "SLASHDOT05": ("S_SLASHDOT_2005", "Slashdot, 2005", "WEB", "", "", ""),
    "ALTIRRA": ("S_ALTIRRA_MANUAL", "Altirra BASIC Reference Manual", "MANUAL", "", "", ""),
    "FASTBASIC": ("S_GITHUB_FASTBASIC", "github.com/dmsc/fastbasic", "WEB", "https://github.com/dmsc/fastbasic", "", ""),
    "EHBPAGE": ("S_EHBASIC_DAVISON_PAGE", "Lee Davison's EhBASIC page (hansotten.nl archive)", "WEB", "", "", ""),
    "HPMUSEUM": ("S_HPMUSEUM_NET", "hpmuseum.net", "WEB", "", "", ""),
    "HDOS": ("S_HDOS_MANUALS", "HDOS manuals", "MANUAL", "", "", ""),
    "NSTAR77": ("S_NORTH_STAR_MANUAL_1977", "North Star BASIC manual, 1977", "MANUAL", "", "North Star Computers", ""),
    "CALLAPPLE": ("S_CALLAPPLE", "callapple.org", "WEB", "", "", ""),
    "REGISTER": ("S_THE_REGISTER", "The Register (Dragon)", "WEB", "", "", ""),
    "HAPPY8512": ("S_HAPPY_COMPUTER_1985_12", "Happy Computer, December 1985", "MAGAZINE", "", "", ""),
    "DERAMP680": ("S_DERAMP_README_GRT_1978", "readme on deramp.com (GRT 1978 distribution; amateur source)", "OTHER", "", "", ""),
    "CRASH25": ("S_CRASH_25_COMPUTING_HISTORY", None, None, None, None, None),
    "SQ_NANO": ("S_RETROMAGAZINE_11", None, None, None, None, None),
    "ALT_DISASM": ("S_ALTAIR_1_0_DISASSEMBLY", "Altair BASIC 1.0 - 8080 disassembly (BASIC_Ver_1-0.lst)", "LISTING", "", "", "Existing source 400001."),
}

# existing database sources (ids from the database; written with existing_source_id)
EXISTING = {
    "ALT_DISASM": (400001, "Altair BASIC 1.0 - 8080 disassembly (BASIC_Ver_1-0.lst)"),
    "ALT_TAPE": (400002, "Altair BASIC 1.0 paper tape image and readme (deramp.com)"),
    "ALT_MAP": (400003, "Altair BASIC 1.0 - memory layout (BASIC_Ver_1-0_memory_map.md)"),
}
for k, (i, t) in EXISTING.items():
    c = "S_" + {"ALT_DISASM": "ALTAIR_1_0_DISASSEMBLY", "ALT_TAPE": "ALTAIR_1_0_TAPE_README", "ALT_MAP": "ALTAIR_1_0_MEMORY_MAP"}[k]
    if c not in codes:
        codes.add(c)
        new_sources.append([c, t, "", "", "", "", "", "", str(i)])
    CAT[k] = (c, None, None, None, None, None)


def ref(key):
    """'w:Title' -> Wikipedia source; otherwise the catalog key."""
    if key.startswith("w:"):
        return wp(key[2:])
    code, title, kind, url, pub, notes = CAT[key]
    if title is not None:
        add_source(code, title, kind, url, pub, notes)
    return code


# ---- per node: list of "ref" or "ref|flag|flag" (flags: y = no YEAR row; a:text; p:text; n:text)
NS = {
 # family 5 Tiny BASIC
 "TINY_BASIC_DESIGN_NOTE": ["w:Tiny BASIC"],
 "TINY_BASIC_EXTENDED_TBX": ["DDJ7601"],
 "DENVER_TINY_BASIC": ["WEB"], "MINOL": ["w:Tiny BASIC"], "LLL_BASIC": ["WEB"],
 "PALO_ALTO_TINY_BASIC": ["w:Tiny BASIC"],
 "6502_TINY_BASIC_2023": ["TREE"],
 "LEVEL_I_BASIC_TRS_80": ["w:Tiny BASIC", "w:TRS-80 Level I BASIC"],
 "GALAKSIJA_BASIC": ["w:Galaksija"],
 "BALLY_BASIC_ASTRO_BASIC": ["w:Astrocade"],
 "NIBL": ["w:Tiny BASIC"], "6800_TINY_BASIC": ["w:Tiny BASIC"],
 "MICRO_BASIC_1_3": ["w:SWTPC", "SWTPC1"],
 "TBI68K": ["DDJ8502"],
 "ARDUINO_BASIC": ["TREE"], "TINYBASIC_PLUS": ["TREE"],
 "1802_TINY_BASIC": ["RETROTECH"],
 "RCA_VIP_VP700_TINY_BASIC": ["w:COSMAC VIP", "RETROTECH"],
 "TMSI_TINY_BASIC": ["WEB"], "XYBASIC": ["w:Tiny BASIC"],
 # family 6a
 "ALTAIR_BASIC": ["w:Altair BASIC"],
 "MBASIC_BASIC_80": ["w:Microsoft BASIC"], "TRS_80_LEVEL_II_BASIC": ["w:Microsoft BASIC"],
 "NASCOM_ROM_BASIC": ["INMC", "w:Nascom"],
 "EXIDY_SORCERER_STANDARD_BASIC": ["CHMEXIDY"],
 "AQUARIUS_BASIC_EXTENDED_MICROSOFT_BASIC": ["w:Mattel Aquarius"],
 "USB_BASIC_MX_BASIC_AQUARIUS": ["w:Mattel Aquarius"],
 "SPECTRAVIDEO_EXTENDED_BASIC_SV_BASIC": ["w:Spectravideo"],
 "MSX_BASIC_1_0_4_1": ["w:MSX BASIC"],
 "N_BASIC_PC_8001": ["w:NEC PC-8001"], "N80_N80SR_BASIC": ["w:NEC PC-8001"],
 "N82_BASIC_PC_8201": ["w:TRS-80 Model 100"],
 "EPSON_BASIC_HX_20": ["EPSONPDF", "HX20", "w:Epson HX-20"],
 "CANON_X_07_BASIC": ["w:Canon X-07"],
 "KYOTRONIC_KC_85_TRS_80_MODEL_100_BASIC": ["w:TRS-80 Model 100"],
 "OLIVETTI_M10_BASIC": ["w:TRS-80 Model 100"],
 "OLIVETTI_M20_BASIC_PCOS": ["w:Olivetti M20"],
 "VTECH_LASER_100_110_BASIC": ["OLDCOMP", "w:VTech Laser 200"],
 "VTECH_LASER_200_210_310_VZ200_VZ300_BASIC": ["w:VTech Laser 200", "OLDCOMP"],
 "COMPUCOLOR_BASIC": ["WPX"], "PHILIPS_P2000_BASIC": ["w:Philips P2000"],
 "ALTAIR_BASIC_1_0": ["ALT_DISASM", "ALT_TAPE|n:Year from the amateur readme (announced April 1975)", "ALT_MAP"],
 # family 6b
 "AMIGABASIC": ["w:AmigaBASIC"], "BASIC_86": ["w:Microsoft BASIC"], "GW_BASIC": ["w:Microsoft BASIC"],
 "IBM_CASSETTE_DISK_BASIC_BASICA_CARTRIDGE_BASIC": ["w:BASICA"],
 "QBASIC": ["w:Microsoft BASIC"], "QUICKBASIC": ["w:Microsoft BASIC"],
 # family 6c
 "6502_BASIC_KIM_1_TARGET": ["w:Microsoft BASIC", "w:Applesoft BASIC"],
 "AIM_65_SYM_1_BASIC": ["AIM65", "MSBASIC"],
 "APPLESOFT_I_II_ROM": ["w:Applesoft BASIC"], "ATARI_MICROSOFT_BASIC_I_II": ["w:Microsoft BASIC"],
 "BASIC_65_MEGA65": ["B65|a:Paul Gardner-Stephen"],
 "BASIC_8_0_C128": ["w:BASIC 8"],
 "BASOTTER_C64_PLUS_1520_PLOTTER": ["MCM37", "RETROMAG11|y|a:Giorgio Chiozzi, according to RetroMagazine no. 11 (letter from Alessandro on Dump Club 64); MCmicrocomputer does not name him"],
 "COMMODORE_364_V364_BASIC_3_5_WITH_SPEECH_COMMANDS_PROTOTYPE": ["PLUS4WORLD", "CC8404", "FUNET|y", "PAGETABLE|y"],
 "COMMODORE_BASIC_10_0_C65": ["MEGA65DIG"],
 "COMMODORE_BASIC_1_0": ["w:Commodore BASIC"], "COMMODORE_BASIC_2_0": ["w:Commodore BASIC"],
 "COMMODORE_BASIC_2_1": ["w:Commodore BASIC"], "COMMODORE_BASIC_2_2_C64GS": ["w:Commodore BASIC"],
 "COMMODORE_BASIC_3_5": ["w:Commodore BASIC"], "COMMODORE_BASIC_3_6": ["w:Commodore BASIC"],
 "COMMODORE_BASIC_4_0": ["w:Commodore BASIC"], "COMMODORE_BASIC_4_PLUS": ["w:Commodore BASIC"],
 "COMMODORE_BASIC_7_0": ["w:Commodore BASIC"],
 "GRAPHICS_BASIC_C64": ["w:Graphics BASIC|a:Gilbert and McFarlane|p:HesWare (sold it in 1984 under licence)"],
 "INTELLIVISION_KEYBOARD_COMPONENT_BASIC": ["w:Intellivision"],
 "LASER_BASIC_OCEAN_C64": ["CCH", "SPECTRUMCOMP|y", "LASERMAN|y"],
 "METABASIC_128": ["GAZETTE92"], "METABASIC_64": ["GAZETTE8504"],
 "MICROTAN_BASIC": ["w:Microtan 65", "MSBASIC"],
 "ORIC_ATMOS_BASIC_V1_1": ["w:Oric-1|n:Atmos 1984", "LINUXFMT|n:1983 (discrepancy with Wikipedia)"],
 "OSI_BASIC": ["w:Ohio Scientific"], "PRAVETZ_8D_BASIC": ["w:Oric-1"],
 "PROGRAMMER_S_AID_VIC_20": ["JSK", "CBMMAN"],
 "SCREEN_GRAPHICS_64": ["C64W_SG64"],
 "SIMONS_BASIC_EXTENSION_SIMONS_BASIC_2": ["w:Simons' BASIC"],
 "SIMONS_BASIC": ["w:Simons' BASIC|a:David Simons"],
 "SUPERBASIC_64_COMPUTE": ["COMPUTE43|a:Martin C. Kees"],
 "SUPER_EXPANDER_64": ["w:Super Expander 64|n:1983", "C64W_SUPEXP|n:1984 (discrepancy with Wikipedia)"],
 "SUPER_EXPANDER_VIC_20": ["w:Super Expander"],
 "S_A_M_SOFTWARE_AUTOMATIC_MOUTH_FOR_C64": ["w:Software Automatic Mouth|a:author and developer named by the page", "COMPUTE42", "PLUS4WORLD|y"],
 "TUNED_SIMONS_BASIC_TSB": ["C64W_TSB"],
 "ULTRABASIC_64": ["C64W_ULTRA"],
 "VICTREE_SKYLES": ["COMPUTE40"],
 "WATERLOO_STRUCTURED_BASIC_VIC_20_C64": ["CBMMAN|p:Waterloo Computing Systems Limited (copyright banner)"],
 "WEDGE80": ["ITCH"],
 # family 6d
 "ALTAIR_680_BASIC": ["DERAMP680"], "BASIC_68": ["w:Microsoft BASIC"], "BASIC_69": ["w:Microsoft BASIC"],
 "COLOR_BASIC_EXTENDED_DISK_SUPER_EXTENDED": ["WPX"],
 "DRAGON_BASIC": ["WPX", "REGISTER"], "FUJITSU_F_BASIC_V1_V3": ["w:FM-7"],
 "MICROCOLOR_BASIC_MC_10_ALICE": ["w:Tandy Color Computer"],
 "SWTPC_8K_BASIC": ["DERAMP680"], "THOMSON_BASIC_1_0_128_512": ["w:Microsoft BASIC 1.0"],
 # family 7
 "APPLE_BUSINESS_BASIC": ["WPX"], "GAME_BASIC_DRAFT": ["w:Integer BASIC"],
 "GS_BASIC": ["CALLAPPLE"], "INTEGER_BASIC": ["w:Integer BASIC"], "MACBASIC": ["WPX"],
 # family 8
 "ATARI_BASIC_REV_A_B_C": ["w:Atari BASIC"], "BASIC_A_PLUS": ["w:BASIC XL"], "BASIC_XE": ["w:BASIC XL"],
 "BASIC_XL": ["w:BASIC XL"], "CROMEMCO_16K_EXTENDED_32K_STRUCTURED_BASIC": ["w:BASIC interpreter"],
 "TURBO_BASIC_XL": ["w:Turbo-BASIC XL", "HAPPY8512"],
 # family 9
 "TI_BASIC_TI_99_4_99_4A": ["w:TI BASIC", "w:Microsoft BASIC|y"],
 # family 2
 "BASIC_11_PDP_11": ["w:BASIC-11"],
 "BASIC_PLUS_2": ["w:BASIC-PLUS|y"],
 "BASIC_PLUS": ["w:BASIC-PLUS"],
 "DEC_BASIC_COMPAQ_BASIC_HP_BASIC_FOR_OPENVMS": ["w:VAX BASIC"],
 "GE_TIME_SHARING_BASIC_MARK_I": ["w:Dartmouth Time-Sharing System"],
 "SMC_THOROUGHBRED_BASIC_RM_BASIC": ["WEB"],
 "TSS_8_BASIC_PDP_8": ["w:BASIC-PLUS"],
 "VAX_BASIC": ["w:BASIC-PLUS", "w:VAX BASIC"],
 "WANG_BASIC_2200": ["w:Wang BASIC"], "WANG_BASIC_2": ["w:Wang BASIC"],
 # family 3
 "BT_BASIC": ["w:Rocky Mountain BASIC"],
 "HP_2647_BASIC": ["w:HP 9800 series", "w:HP 2640"],
 "HP_75C_D_BASIC": ["w:HP-75", "HPMUSEUM"],
 "HP_9830A_BASIC": ["w:Rocky Mountain BASIC"],
 "HP_SERIES_80_TECHNICAL_BASIC": ["w:HP 9800 series", "w:HP Series 80"],
 "HP_TIME_SHARED_BASIC": ["w:HP Time-Shared BASIC"],
 "ROCKY_MOUNTAIN_BASIC_HP_BASIC": ["w:Rocky Mountain BASIC"],
 # family 4
 "BAS_UNIX_INTERPRETER": ["WEB"],
 "FULL_BASIC_ECMA_116_ANSI_X3_113_ISO_10279": ["w:Minimal BASIC"],
 "MINIMAL_BASIC_ECMA_55_ANSI_X3_60_ISO_6373": ["w:Minimal BASIC"],
 # family 11, 11b
 "ATOM_BASIC": ["w:BBC BASIC"], "BBC_BASIC_FOR_WINDOWS_SDL": ["w:BBC BASIC"],
 "BBC_BASIC_I_VI": ["w:BBC BASIC"], "BBC_BASIC_Z80": ["w:BBC BASIC"],
 "LOCOMOTIVE_BASIC_2": ["w:Locomotive BASIC"],
 "LOCOMOTIVE_BASIC_AMSTRAD_BASIC_1_0_1_1": ["w:Locomotive BASIC"],
 "MALLARD_BASIC": ["w:Mallard BASIC"],
 # family 12
 "B32_BUSINESS_BASIC": ["TREE"],
 "BASIC_FOUR_BASIC": ["w:Business BASIC"],
 "DATA_GENERAL_BUSINESS_BASIC": ["w:Data General Business Basic|y"],
 "DATA_GENERAL_NOVA_BASIC": ["w:Data General Extended BASIC"],
 "OPEN_BASIC": ["TREE"], "POINT_4_IRIS_BASIC": ["w:Business BASIC"],
 # family 13
 "BASIC_E": ["w:CBASIC"], "BENTON_HARBOR_BASIC": ["w:Benton Harbor BASIC"],
 "CB80_CB86": ["w:CBASIC"], "CBASIC_CBASIC_2": ["w:CBASIC"],
 "EXTENDED_BENTON_HARBOR_BASIC": ["w:Benton Harbor BASIC", "HDOS"],
 "NORTH_STAR_BASIC": ["w:North Star BASIC", "NSTAR77"],
 "SCELBAL": ["w:SCELBAL"], "S_BASIC_TOPAZ": ["w:S-BASIC"], "TARBELL_BASIC": ["WEB"],
 # family 14
 "FAMILY_BASIC_NS_HUBASIC": ["w:Family BASIC"],
 "HU_BASIC": ["RETRONAUTS", "w:Family BASIC"],
 "SHARP_S_BASIC_MZ_700": ["MZ700MAN", "PIXIV"],
 "SHARP_X1_BASIC_HU_BASIC": ["TREE"],
 # family 16
 "ALPHABASIC": ["WEB"], "BASICODE_1_3C": ["w:BASICODE"],
 "BASIC_PROGRAMMING_ATARI_2600_CARTRIDGE": ["WPX", "ATARIARCH", "ATARIPROTOS"],
 "BASIS_BBX": ["TREE"], "COMX_BASIC": ["EMMA02"],
 "DAI_BASIC": ["PCW1980", "w:DAI Personal Computer"],
 "NANOCOMPUTER_BAS_Z_SGS_ATES_NBZ80": ["RETROMAG11|p:SGS-ATES (production of the NanoComputer from 1979)"],
 "PECOM_BASIC": ["EMMA02", "w:Pecom 64"], "QUEST_SUPER_BASIC": ["EMMA02|a:Ron Cenker"],
 "TELMAC_SBASIC": ["EMMA02"],
 # family 17
 "ALTIRRA_BASIC": ["ALTIRRA"],
 "BATARI_BASIC_COMPILER_FOR_ATARI_2600": ["WPX", "GHBATARI", "SLASHDOT05"],
 "BEEHBASIC": ["TREE"], "EHBASIC_2_22_PATCHED_DORMANN": ["TREE"], "EHBASIC_DURANGO_X": ["TREE"],
 "EHBASIC_FOR_APPLE_1_OSI_1P_CC65": ["TREE"], "EHBASIC_FOR_KIM_1": ["TREE"],
 "EHBASIC_FOR_REPLICA_I": ["TREE"], "EHBASIC_FOR_RP6502": ["TREE"], "EHBASIC_FOR_SYMON": ["TREE"],
 "EHBASIC_FOR_VM65": ["TREE"], "EHBASIC_PATCHED_WITH_BUILD_SYSTEM_LGB": ["TREE"],
 "EHBASIC": ["EHBPAGE|y"], "FASTBASIC": ["FASTBASIC"],
}
CAT["C64W_SUPEXP"] = ("S_C64WIKI_SUPER_EXPANDER_64", "Super Expander 64 (C64-Wiki)", "WEB", "", "C64-Wiki", "")

# ---- edges: (parent, child) -> list of refs; everything else -> TREE
ES_DEFAULT = ["TREE"]
ES = {
 ("DARTMOUTH_BASIC_1ST_EDITION", "GE_TIME_SHARING_BASIC_MARK_I"): ["w:Dartmouth Time-Sharing System"],
 ("WANG_BASIC_2200", "WANG_BASIC_2"): ["w:Wang BASIC"],
 ("TSS_8_BASIC_PDP_8", "BASIC_PLUS"): ["w:BASIC-PLUS"],
 ("BASIC_PLUS", "BASIC_PLUS_2"): ["w:BASIC-PLUS"],
 ("BASIC_PLUS_2", "VAX_BASIC"): ["w:VAX BASIC"],
 ("VAX_BASIC", "DEC_BASIC_COMPAQ_BASIC_HP_BASIC_FOR_OPENVMS"): ["w:VAX BASIC"],
 ("ROCKY_MOUNTAIN_BASIC_HP_BASIC", "BT_BASIC"): ["w:Rocky Mountain BASIC"],
 ("MBASIC_BASIC_80", "HP_2647_BASIC"): ["w:HP 9800 series"],
 ("PALO_ALTO_TINY_BASIC", "LEVEL_I_BASIC_TRS_80"): ["w:Tiny BASIC", "w:TRS-80 Level I BASIC"],
 ("LEVEL_I_BASIC_TRS_80", "GALAKSIJA_BASIC"): ["w:Galaksija"],
 ("PALO_ALTO_TINY_BASIC", "BALLY_BASIC_ASTRO_BASIC"): ["w:Astrocade"],
 ("1802_TINY_BASIC", "RCA_VIP_VP700_TINY_BASIC"): ["w:COSMAC VIP", "RETROTECH"],
 ("ALTAIR_BASIC", "MBASIC_BASIC_80"): ["w:Altair BASIC"],
 ("MBASIC_BASIC_80", "TRS_80_LEVEL_II_BASIC"): ["w:Microsoft BASIC"],
 ("MBASIC_BASIC_80", "NASCOM_ROM_BASIC"): ["w:Nascom", "INMC"],
 ("MBASIC_BASIC_80", "AQUARIUS_BASIC_EXTENDED_MICROSOFT_BASIC"): ["w:Mattel Aquarius"],
 ("AQUARIUS_BASIC_EXTENDED_MICROSOFT_BASIC", "USB_BASIC_MX_BASIC_AQUARIUS"): ["w:Mattel Aquarius"],
 ("MBASIC_BASIC_80", "SPECTRAVIDEO_EXTENDED_BASIC_SV_BASIC"): ["w:Spectravideo"],
 ("MBASIC_BASIC_80", "MSX_BASIC_1_0_4_1"): ["w:MSX BASIC"],
 ("MBASIC_BASIC_80", "N_BASIC_PC_8001"): ["w:NEC PC-8001"],
 ("N_BASIC_PC_8001", "N80_N80SR_BASIC"): ["w:NEC PC-8001"],
 ("MBASIC_BASIC_80", "N82_BASIC_PC_8201"): ["w:TRS-80 Model 100"],
 ("MBASIC_BASIC_80", "KYOTRONIC_KC_85_TRS_80_MODEL_100_BASIC"): ["w:TRS-80 Model 100"],
 ("MBASIC_BASIC_80", "OLIVETTI_M10_BASIC"): ["w:TRS-80 Model 100"],
 ("MBASIC_BASIC_80", "CANON_X_07_BASIC"): ["w:Canon X-07"],
 ("MBASIC_BASIC_80", "OLIVETTI_M20_BASIC_PCOS"): ["w:Olivetti M20"],
 ("TRS_80_LEVEL_II_BASIC", "VTECH_LASER_200_210_310_VZ200_VZ300_BASIC"): ["w:VTech Laser 200"],
 ("MBASIC_BASIC_80", "PHILIPS_P2000_BASIC"): ["w:Philips P2000"],
 ("BASIC_86", "IBM_CASSETTE_DISK_BASIC_BASICA_CARTRIDGE_BASIC"): ["w:BASICA"],
 ("IBM_CASSETTE_DISK_BASIC_BASICA_CARTRIDGE_BASIC", "GW_BASIC"): ["w:Microsoft BASIC"],
 ("MBASIC_BASIC_80", "6502_BASIC_KIM_1_TARGET"): ["MSBASIC", "w:Microsoft BASIC"],
 ("6502_BASIC_KIM_1_TARGET", "OSI_BASIC"): ["w:Ohio Scientific"],
 ("6502_BASIC_KIM_1_TARGET", "MICROTAN_BASIC"): ["w:Microtan 65", "MSBASIC"],
 ("6502_BASIC_KIM_1_TARGET", "AIM_65_SYM_1_BASIC"): ["AIM65", "MSBASIC"],
 ("6502_BASIC_KIM_1_TARGET", "APPLESOFT_I_II_ROM"): ["w:Applesoft BASIC"],
 ("6502_BASIC_KIM_1_TARGET", "COMMODORE_BASIC_1_0"): ["w:Commodore BASIC"],
 ("6502_BASIC_KIM_1_TARGET", "ATARI_MICROSOFT_BASIC_I_II"): ["w:Microsoft BASIC"],
 ("6502_BASIC_KIM_1_TARGET", "INTELLIVISION_KEYBOARD_COMPONENT_BASIC"): ["MSBASIC"],
 ("COMMODORE_BASIC_1_0", "COMMODORE_BASIC_2_0"): ["w:Commodore BASIC"],
 ("COMMODORE_BASIC_2_0", "COMMODORE_BASIC_4_0"): ["w:Commodore BASIC"],
 ("COMMODORE_BASIC_2_0", "COMMODORE_BASIC_2_2_C64GS"): ["w:Commodore BASIC"],
 ("COMMODORE_BASIC_3_5", "COMMODORE_364_V364_BASIC_3_5_WITH_SPEECH_COMMANDS_PROTOTYPE"): ["PLUS4WORLD"],
 ("COMMODORE_BASIC_7_0", "BASIC_8_0_C128"): ["w:BASIC 8"],
 ("COMMODORE_BASIC_10_0_C65", "BASIC_65_MEGA65"): ["B65"],
 ("COMMODORE_BASIC_2_0", "SUPER_EXPANDER_VIC_20"): ["w:Super Expander"],
 ("COMMODORE_BASIC_2_0", "PROGRAMMER_S_AID_VIC_20"): ["JSK", "CBMMAN"],
 ("COMMODORE_BASIC_2_0", "SIMONS_BASIC"): ["w:Simons' BASIC"],
 ("COMMODORE_BASIC_2_0", "SUPER_EXPANDER_64"): ["w:Super Expander 64"],
 ("COMMODORE_BASIC_2_0", "SUPERBASIC_64_COMPUTE"): ["COMPUTE43"],
 ("COMMODORE_BASIC_2_0", "GRAPHICS_BASIC_C64"): ["w:Graphics BASIC"],
 ("COMMODORE_BASIC_2_0", "ULTRABASIC_64"): ["C64W_ULTRA"],
 ("COMMODORE_BASIC_2_0", "SCREEN_GRAPHICS_64"): ["C64W_SG64"],
 ("COMMODORE_BASIC_2_0", "WATERLOO_STRUCTURED_BASIC_VIC_20_C64"): ["CBMMAN"],
 ("COMMODORE_BASIC_2_0", "LASER_BASIC_OCEAN_C64"): ["CCH"],
 ("COMMODORE_BASIC_2_0", "METABASIC_64"): ["GAZETTE8504"],
 ("COMMODORE_BASIC_2_0", "VICTREE_SKYLES"): ["COMPUTE40"],
 ("COMMODORE_BASIC_2_0", "S_A_M_SOFTWARE_AUTOMATIC_MOUTH_FOR_C64"): ["COMPUTE42"],
 ("COMMODORE_BASIC_2_0", "BASOTTER_C64_PLUS_1520_PLOTTER"): ["MCM37"],
 ("SIMONS_BASIC", "SIMONS_BASIC_EXTENSION_SIMONS_BASIC_2"): ["w:Simons' BASIC"],
 ("SIMONS_BASIC", "TUNED_SIMONS_BASIC_TSB"): ["C64W_TSB"],
 ("ORIC_ATMOS_BASIC_V1_1", "PRAVETZ_8D_BASIC"): ["w:Oric-1"],
 ("BASIC_68", "ALTAIR_680_BASIC"): ["DERAMP680"],
 ("BASIC_69", "COLOR_BASIC_EXTENDED_DISK_SUPER_EXTENDED"): ["WPX"],
 ("GAME_BASIC_DRAFT", "APPLE_I_BASIC"): ["w:Integer BASIC"],
 ("APPLE_I_BASIC_D", "INTEGER_BASIC"): ["w:Integer BASIC"],
 ("APPLE_BUSINESS_BASIC", "GS_BASIC"): ["CALLAPPLE"],
 ("CROMEMCO_16K_EXTENDED_32K_STRUCTURED_BASIC", "ATARI_BASIC_REV_A_B_C"): ["w:Atari BASIC"],
 ("ATARI_BASIC_REV_A_B_C", "BASIC_A_PLUS"): ["w:BASIC XL"],
 ("BASIC_A_PLUS", "BASIC_XL"): ["w:BASIC XL"],
 ("BASIC_XL", "BASIC_XE"): ["w:BASIC XL"],
 ("ATARI_BASIC_REV_A_B_C", "TURBO_BASIC_XL"): ["w:Turbo-BASIC XL"],
 ("ATOM_BASIC", "BBC_BASIC_I_VI"): ["w:BBC BASIC"],
 ("LOCOMOTIVE_BASIC_AMSTRAD_BASIC_1_0_1_1", "LOCOMOTIVE_BASIC_2"): ["w:Locomotive BASIC"],
 ("BASIC_FOUR_BASIC", "DATA_GENERAL_BUSINESS_BASIC"): ["w:Data General Business Basic"],
 ("BASIC_E", "CBASIC_CBASIC_2"): ["w:CBASIC"],
 ("CBASIC_CBASIC_2", "CB80_CB86"): ["w:CBASIC"],
 ("BENTON_HARBOR_BASIC", "EXTENDED_BENTON_HARBOR_BASIC"): ["w:Benton Harbor BASIC", "HDOS"],
 ("ATOM_BASIC", "ATOM_BASIC_FLOATING_POINT_EXTENSION"): ["TREE"],
}

nodes = rd("lineage_node.csv")
have_n = {r["node_code"] for r in rd("lineage_node_source.csv", "utf-8")}
todo = [r for r in nodes if r["status"] == "VERIFIED" and r["code"] not in have_n]
missing = [r["code"] for r in todo if r["code"] not in NS]
extra = [c for c in NS if c not in {r["code"] for r in todo}]
if missing or extra:
    print("MISSING", missing)
    print("EXTRA", extra)
    sys.exit(1)

node_rows = []
flags_report = []
for r in todo:
    has_year = bool(r["year_from"] or r["year_text"])
    for spec in NS[r["code"]]:
        parts = spec.split("|")
        code = ref(parts[0])
        fl = parts[1:]
        note = next((f[2:] for f in fl if f.startswith("n:")), "")
        node_rows.append([r["code"], code, "EXISTENCE", "", ""])
        if has_year and "y" not in fl:
            node_rows.append([r["code"], code, "YEAR", "", note])
        elif has_year and "y" in fl:
            flags_report.append(f"{r['code']}: no YEAR row from {code}")
        for f in fl:
            if f.startswith("a:"):
                node_rows.append([r["code"], code, "AUTHOR", "", f[2:]])
            elif f.startswith("p:"):
                node_rows.append([r["code"], code, "PRODUCER", "", f[2:]])
    if has_year and not any("y" not in s.split("|")[1:] for s in NS[r["code"]]):
        flags_report.append(f"{r['code']}: node has a year but NO YEAR row at all")

have_e = {(r["parent_code"], r["child_code"]) for r in rd("lineage_edge_source.csv", "utf-8")}
edge_rows = []
tree_edges = 0
for r in rd("lineage_edge.csv"):
    k = (r["parent_code"], r["child_code"])
    if r["status"] != "VERIFIED" or k in have_e:
        continue
    refs = ES.get(k, ES_DEFAULT)
    if refs == ES_DEFAULT:
        tree_edges += 1
    for x in refs:
        edge_rows.append([k[0], k[1], ref(x), "", ""])

with open(os.path.join(OUT, "sources.csv"), "a", encoding="utf-8", newline="") as f:
    csv.writer(f, delimiter=";", lineterminator="\n").writerows(new_sources)
with open(os.path.join(OUT, "lineage_node_source.csv"), "a", encoding="utf-8", newline="") as f:
    csv.writer(f, delimiter=";", lineterminator="\n").writerows(node_rows)
with open(os.path.join(OUT, "lineage_edge_source.csv"), "a", encoding="utf-8", newline="") as f:
    csv.writer(f, delimiter=";", lineterminator="\n").writerows(edge_rows)
print("new sources", len(new_sources), "node rows", len(node_rows), "edge rows", len(edge_rows), "edges tree-only", tree_edges)
print("\n".join(flags_report))
