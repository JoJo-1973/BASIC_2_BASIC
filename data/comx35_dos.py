"""BASIC 2 BASIC - COMX-35 DOS layer (layer COMX35_DOS_layer; the dialect is the family of the expansion box, see comx35_zmodules.py).

Generates data/comx35_dos.sql:   python data/comx35_dos.py
Needs data/comx35.sql loaded first (build_database.py reads data/*.sql in name order: comx35.sql < comx35_dos.sql).

ID block: the COMX-35 block (500000-599999), sub-block 550000+ (comx35.py uses 500000-510000 and ID*10 for nodes).
What the layer holds (user decision 2026-12-04 "passiamo al dos"):
  - the statement DOS redefined (REPLACE of the core entry): one form per sub-command and file type;
  - the 38 DOS errors 100-137 (manual DOS 1.3, appendix B, checked on the page images);
  - new parameter kinds (file name, drive, hexadecimal address, work number, arrays of a text file);
  - the 12 file actions are no longer written here: they are in base.sql (group "Tape and disk", ids 230-241);
  - the procedures run through DOS URUN (INIT, LOCK/UNLOCK, COPY, MERGE, HELP);
  - open questions.
Sources: DOS Technical Manual V1.3 (MANUAL), the DOS ROM fdc.bin (command table at $D200, INFERRED) and the disk
images of Emma 02 (directory and block map, INFERRED from the images). Nothing was run on a real COMX-35 with a
disk controller: examples written here start with verified = 0.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import comx35 as c                                    # helpers and ids of the core layer (import writes nothing)
from comx35 import S, C, O, R, L, P, K, E, F, EE, X, q, row

D = c.ID + 50000
L_DOS = D + 1
import comx35_expbox as ebx
DIALECT_DOS = ebx.DIALECT_EXP  # the DOS procedures belong to the family dialect of the expansion box
SRC_FDC, SRC_IMAGES, SRC_FDDNL = D + 2, D + 3, D + 4
SRC_DOS = c.SRC_DOS

SOURCES = [
    (SRC_FDC, "COMX-35 DOS controller ROM fdc.bin", "COMX World Operations", "Emma 02 project (data/Comx)", None,
     "OTHER", None, "8 KB at $C000-$DFFF, md5 6e1118a26b94749729ef2a2fda6b4008. Sub-command table at file offset "
                    "$1200 (CPU address $D200); entry points called through the handler."),
    (SRC_IMAGES, "COMX-35 DOS disk images", "COMX World Operations, F&M", "Emma 02 project (data/Comx/Disks)", None,
     "OTHER", None, "Raw images of 128-byte sectors: dos.1.4+f&m.disk.tools.img, games.img, assembler.img (70 or "
                    "140 blocks of 1,024 bytes). Used to check the directory and block-map layout."),
    (SRC_FDDNL, "Gebruiksaanwijzing diskinterfacekaart voor de COMX-35 en de COMX PC-1", "COMX (Dutch importer)", None, 1984,
     "MANUAL", None, "User manual in Dutch, 23 pages (local copy data/sources/comx35/COMX35_FDD_controller_manual-NL.pdf). "
                     "Page numbers below are the printed ones. Texts read by OCR and checked on the page images for the "
                     "error list (p. 21), the CAT description (p. 6-7) and the SAVE text (p. 7)."),
]

LAYER = dict(id=L_DOS, code="COMX35_DOS_layer", name="COMX-35 DOS 1.3", kind="LAYER", author="COMX World Operations",
             year=1984,
             notes="The disk operating system of the COMX-35 (ROM card `fdc.bin` on the disk controller). It adds the "
                   "sub-commands of the statement `DOS` (CAT, SAVE, LOAD, RUN, URUN, DEL, REN, NEW and the twelve "
                   "text-file commands). The words are **not tokens of the BASIC ROM**: the base ROM only has the "
                   "token `DOS` ($AC); the DOS ROM matches the words as text in its own table (INFERRED from the "
                   "ROM). Manual: DOS Technical Manual V1.3 (20 March 1985); the disk images of the DOS 1.4 "
                   "system disk were used for the disk layout. The 80-column board has its own front end "
                   "(DOSCAT, DOSSAVE, DOSDEL, CARD): later layer.")
# --- actions: the 12 DOS actions live in data/base.sql (group 9 'Tape and disk', ids 230-241) -----
_DOS_ACTIONS = ["FILE_CREATE", "FILE_OPEN", "FILE_CLOSE", "FILE_WRITE", "FILE_READ", "FILE_APPEND",
                "FILE_SET_READ_POINTER", "FILE_SET_WRITE_POINTER", "FILE_GET_READ_POINTER",
                "FILE_GET_WRITE_POINTER"]
ACT = {code: 230 + k for k, code in enumerate(_DOS_ACTIONS)}

# --- parameter kinds of the layer --------------------------------------------------------------
PK = {}
PARAMETER_KINDS = [  # code, name, nature, type class, variable kind, notes
    ("FILE_NAME", "File name", "LITERAL", "STRING", None,
     "A string typed between quotation marks (error 128 if a quotation mark is missing); at most 18 characters "
     "are kept in the directory (the manual says 18 in one place and 19 in another: see the open questions)."),
    ("DRIVE_NUMBER", "Drive number", "LITERAL", "INTEGER", None, "1 or 2; written after a slash, at the end of the command."),
    ("HEX_ADDRESS", "Hexadecimal address", "LITERAL", "INTEGER", None,
     "Written with the prefix `@` and four hexadecimal digits (`@4400`); address of the first or last byte."),
    ("DOS_STR_ARRAY", "String array", "ARRAY_ELEMENT", None, "STRING_ARRAY",
     "`A$(x)` or `A$(x,y)`: the name of the array and the number of elements to transfer."),
    ("DOS_NUM_ARRAY", "Numeric array", "ARRAY_ELEMENT", None, "FLOAT_ARRAY",
     "`C(x)` or `C(x,y)`: the name of the array and the number of elements to transfer (4 bytes each)."),
]
for _k, _p in enumerate(PARAMETER_KINDS):
    PK[_p[0]] = D + 800 + _k + 1
PK["NUM_EXPR"] = c.PARAMETER_KIND_ID["NUM_EXPR"]
PK["NUM_VAR"] = c.PARAMETER_KIND_ID["NUM_VAR"]

# --- errors 100-137 (appendix B, manual page 50-52; numbers checked on the page images) ----------
DOS_ERRORS = [
    (100, "TEXT FILE RECORD LENGTH IS NOT FIXED"), (101, "RECORD NUMBER EXCEEDS FILE SIZE"),
    (102, "DISK READ ERROR"), (103, "READ OR WRITE POINTER EXCEEDS FILE SIZE"),
    (104, "SECTOR READ OR WRITE ERROR"), (105, "SEEK ERROR"), (106, "DISKETTE WRITE PROTECTED"),
    (107, "FILE LOCKED"), (110, "SLASH MISSING"), (111, "END OF COMMAND NOT FOUND"),
    (112, "WORK ID. NUMBER ERROR"), (113, "RECORD LENGTH MISSING"), (114, "MORE THAN 8 ARRAYS ALREADY EXIST"),
    (115, "STRING OR ARRAY VARIABLE ERROR"), (116, "NOT INTEGER OR TOO LARGE INTEGER EXIST"),
    (117, "NOT A FIXED RECORD LENGTH FILE TYPE"), (118, "STRING EXCEEDS RECORD LENGTH"),
    (120, "ADDRESS SYNTAX ERROR"), (121, "DRIVE NUMBER ARGUMENT OR SYNTAX WRONG"),
    (122, "NOT ENOUGH DISK MEMORY"), (123, "PARENTHESIS MISSING"), (124, "INPUT FILE NAME ERROR"),
    (125, "COMMA MISSING"), (126, "COMMAND DOES NOT EXIST"), (127, "SYNTAX ERROR ON 'SAVE' COMMAND"),
    (128, "QUOTATION MARK MISSING"), (129, "FILE NAME ALREADY OPENED OR EXISTS IN DIRECTORY"),
    (130, "FILE NOT FOUND IN DIRECTORY"), (131, "NO SUCH KIND OF PROTECTION"),
    (132, "MORE THAN 5 FILES ALREADY OPENED"), (133, "FILE NAME NOT YET OPENED"),
    (134, "MORE THAN 51 DIRECTORY ENTRIES"), (135, "FILE WRITE PROTECTED"), (136, "DISK OR FILE NON-COPYABLE"),
    (137, "NO SUCH HANDLER COMMAND CODE"),
]
# numbers 108, 109 and 119 are not in the list of the manual (the list skips them)
ERROR_ROWS = []
for _n, _t in DOS_ERRORS:
    _d = "Manual text: %s." % _t.capitalize()
    if _n == 132:
        _d += (" Both manuals say five (Dutch manual p. 21: `meer dan vijf bestanden geopend`) although the work numbers are "
               "1-6 (chapter 5): not checked.")
    if _n == 134:
        _d += (" The DOS manual says 51 here and 52 in chapter 4 (13 sectors of 4 entries); the Dutch manual says 51 in the "
               "error list and tells the user never to put more than 50 programs on a disk (p. 5).")
    if _n == 133:
        _d = ("**The two manuals disagree.** DOS manual: `FILE NAME NOT YET OPENED`. Dutch manual (p. 21, checked on the "
              "page image): `Deze bestandsnaam is al open` (this file name is already open). Not tested.")
    if _n == 107:
        _d += " Dutch manual: the file you try to delete is protected with LOCK."
    if _n == 105:
        _d += " Dutch manual: dirty heads, a bad disk or a disk that was not initialised can cause it."
    if _n == 106:
        _d += " Dutch manual: a sticker covers the write-protect notch."
    if _n == 120:
        _d += " Dutch manual: for example when saving a machine-code-only program."
    if _n == 136:
        _d += " Dutch manual: you try to copy a protected disk or program."
    ERROR_ROWS.append(dict(id=D + 600 + _n, layer_id=L_DOS, code="D%d" % _n, number=_n, message="ERR CODE %d" % _n,
                           operation="ADD", redefines_id=None, description=_d))
ERR_CODES = {e["code"] for e in ERROR_ROWS}

# --- the statement DOS ----------------------------------------------------------------------------
DRV = O(S(L("/"), P("drive", "DRIVE_NUMBER")))
FN = lambda n="file_name": P(n, "FILE_NAME")
WN = S(L("*"), P("work", "NUM_EXPR"))
ARRAYS = R(C(P("string_array", "DOS_STR_ARRAY"), P("numeric_array", "DOS_NUM_ARRAY")), sep=",", min=1, max=8)

PAR = dict(
    drive=dict(descr="1 or 2; default 1 (the drive that holds the system disk at boot)."),
    file_name=dict(descr="Name of the file between quotation marks."),
    work=dict(descr="Work number of the text file, 1 to 6 (the manual's text says six files can be open)."),
    sadr=dict(descr="Starting address of the program or block (hexadecimal, `@hhhh`)."),
    eadr=dict(descr="Ending address of the program or block (hexadecimal, `@hhhh`)."),
    old_name=dict(descr="Name the file has now."), new_name=dict(descr="New name of the file."),
    record_length=dict(descr="Fixed record length in bytes of a random-access text file."),
    pointer=dict(descr="Byte offset of a record: the first record is at 0, the next at the record length."),
    variable=dict(descr="Numeric variable that receives the pointer (any name)."),
)
ARR_DESCR = dict(string_array=dict(descr="A string array element: the array and its size."),
                 numeric_array=dict(descr="A numeric array element: the array and its size."))

D_ENT = None  # filled below


def fm(tree, orig, title, actions, descr=None, page=None, par=None, ev="MANUAL"):
    p = dict(PAR)
    p.update(ARR_DESCR)
    if par:
        p.update(par)
    return F(tree, par=p, actions=actions, orig=orig, title=title, descr=descr, ev=ev, page=page)


ERRS_COMMON = [("D125", "A comma is missing after the sub-command or between the arguments."),
               ("D126", "The word after DOS is not one of the sub-commands."),
               ("D128", "A closing quotation mark of a file name is missing."),
               ("D121", "The drive number is not 1 or 2, or the slash is followed by something else.")]

FORMS = [
    fm(S(K("DOS"), L("CAT"), DRV), "DOS CAT [/DR]", "CAT: list the disk",
       [("DOS_DIRECTORY", "FULL", None)],
       "Shows the disk name and creation date, the free blocks, the density and sides and then each file: entry number, "
       "name, type (BAS, ASM, A&B, FTH, BIN, TEX), size in kilobytes (rounded up) and protection (`W` write, `D` delete, "
       "`D,W` both).\n\n"
       "Dutch manual (p. 6-7): `DOS CAT /1` and `/2` choose the drive; after 16 entries the list waits and the space bar "
       "shows the next ones. The line after the free blocks says `DBL SIDES` (two-sided drive), `DBL TRK DSTY` (80-track "
       "drive) or nothing (one side, 40 tracks). Sizes are in blocks of 1 KB. `D` means the file cannot be deleted but "
       "can be changed; `W` that it cannot be changed (the DOS manual says write protection is meant for text files).",
       "p. 18; NL p. 6-7"),
    fm(S(K("DOS"), L("SAVE"), L(","), FN(), DRV), 'DOS SAVE,<"F.N."> [/DR]', "SAVE a BASIC program",
       [("DISK_PROG_SAVE", "FULL", "Saves to disk: the program in memory, type BAS.")],
       "Creates the file on the disk, or asks `OVERWRITE FILE(Y/N) ?` when it exists (ROM text). Dutch manual (p. 7): "
       "like PSAVE but with a name of at most 18 characters, spaces allowed; the file always takes a whole number of "
       "1 KB blocks, at least one. Only for programs written entirely in BASIC.", "p. 19-20; NL p. 7"),
    fm(S(K("DOS"), L("SAVE"), L(","), FN(), L(","), P("sadr", "HEX_ADDRESS"), L(","), P("eadr", "HEX_ADDRESS"), DRV),
       'DOS SAVE,<"F.N.">,@SADR,@EADR [/DR]', "SAVE an assembler program",
       [("DISK_MEMORY_SAVE", "FULL", "Type ASM: the bytes from the starting to the ending address.")],
       None, "p. 20"),
    fm(S(K("DOS"), L("SAVE"), L(","), FN(), L(","), L("F"), DRV), 'DOS SAVE,<"F.N.">,F [/DR]', "SAVE a Forth program",
       [("DISK_MEMORY_SAVE", "FULL", "Type FTH.")], None, "p. 20"),
    fm(S(K("DOS"), L("SAVE"), L(","), FN(), L(","), P("sadr", "HEX_ADDRESS"), DRV), 'DOS SAVE,<"F.N.">,@SADR [/DR]',
       "SAVE an assembler and BASIC program",
       [("DISK_PROG_SAVE", "PARTIAL", "The BASIC part."), ("DISK_MEMORY_SAVE", "PARTIAL", "The assembler part.")],
       "Type A&B (`B&A` in the Dutch manual's catalogue). The starting address of the assembler part must be lower than the "
       "start of the BASIC program ($4400); the Dutch manual suggests `@4400`, the first user address, for a program "
       "loaded from tape (p. 8). Such a program is loaded again with LOAD.", "p. 20; NL p. 8"),
    fm(S(K("DOS"), L("SAVE"), L(","), FN(), L(","), P("sadr", "HEX_ADDRESS"), L(","), P("eadr", "HEX_ADDRESS"), L(","), L("B"), DRV),
       'DOS SAVE,<"F.N.">,@SADR,@EADR,B [/DR]', "SAVE a binary file",
       [("DISK_MEMORY_SAVE", "FULL", "Type BIN.")], None, "p. 20"),
    fm(S(K("DOS"), L("LOAD"), L(","), FN(), DRV), 'DOS LOAD,<"F.N."> [/DR]', "LOAD a program",
       [("DISK_PROG_LOAD", "FULL", "From disk.")], "Not for text files: the manual says it causes a SYSTEM CRASH.", "p. 21"),
    fm(S(K("DOS"), K("RUN"), L(","), FN(), DRV), 'DOS RUN,<"F.N."> [/DR]', "RUN a BASIC program",
       [("DISK_PROG_LOAD", "FULL", "From disk."), ("PROG_RUN", "FULL", "Runs the BASIC part only.")],
       "`RUN` here is the BASIC token $83 (the DOS ROM table keeps the token, not the letters).", "p. 21"),
    fm(S(K("DOS"), L("URUN"), L(","), FN(), DRV), 'DOS URUN,<"F.N."> [/DR]', "URUN an assembler program",
       [("DISK_MEMORY_LOAD", "FULL", "From disk."), ("MEM_CALL", "FULL", "Runs the loaded assembler program.")],
       "Used to start the utilities BOOT, INIT, DEMO, LOCK, UNLOCK, COPY, HELP and MERGE.", "p. 23"),
    fm(S(K("DOS"), L("DEL"), L(","), FN(), DRV), 'DOS DEL,<"F.N."> [/DR]', "DEL a file",
       [("DOS_DELETE", "FULL", None)], "Refused if the file is delete protected (`D` in the catalogue; error 107).", "p. 21"),
    fm(S(K("DOS"), L("REN"), L(","), P("old_name", "FILE_NAME"), L(","), P("new_name", "FILE_NAME"), DRV),
       'DOS REN,<"OLD F.N."> ,<"NEW F.N."> [/DR]', "REN: rename a file",
       [("DOS_RENAME", "FULL", "Any kind of file; the contents are not touched.")], None, "p. 24"),
    fm(S(K("DOS"), K("NEW")), "DOS NEW", "NEW: reinitialise the DOS",
       [("DOS_RESET", "FULL", None)],
       "Needed before opening a file after a reset, and after an error message from RUN, SAVE or LOAD. "
       "`NEW` is the BASIC token $82.\n\nDutch manual (p. 6): give it every time you start working with the disk, "
       "after every DOS error (code above 100) and after a reset. It prints `COMX DOS V1.2` and `COPYRIGHT BY COMX - 1984` "
       "(the number can be 1.3; the DOS 1.4 disk prints V1.4). The second time the banner may not appear. If you forget it "
       "the DOS runs it by itself, so the banner can appear in the middle of a program.", "p. 24; NL p. 6"),
    fm(S(K("DOS"), L("CREATE"), L(","), WN, L(","), FN(), O(S(L(","), L("/R("), P("record_length", "NUM_EXPR"), L(")"))), DRV),
       'DOS CREATE,*WN,"F.N." [,/R(N)] [/DR]', "CREATE a text file",
       [("FILE_CREATE", "FULL", "Also opens the file (CREATE does the work of OPEN)."), ],
       "`,/R(x)` makes a random-access file with records of x bytes; without it the file is sequential. The record "
       "length is given only here, not when the file is opened again.", "p. 24-25"),
    fm(S(K("DOS"), L("OPEN"), L(","), WN, L(","), FN(), DRV), 'DOS OPEN,*WN,"F.N." [/DR]', "OPEN a text file",
       [("FILE_OPEN", "FULL", "Reserves a buffer; reading and writing start at the beginning of the file.")],
       "The file must exist (use CREATE for a new one).", "p. 26"),
    fm(S(K("DOS"), L("CLOSE"), O(S(L(","), WN))), "DOS CLOSE [,*WN]", "CLOSE a text file",
       [("FILE_CLOSE", "FULL", "Releases the buffer; all pointers go back to zero.")],
       "A file written with WRITE must be closed or data may be lost.", "p. 25"),
    fm(S(K("DOS"), L("WRITE"), L(","), WN, L(","), ARRAYS), 'DOS WRITE,*WN,A$(X),B$(X,Y),C(X),...', "WRITE arrays",
       [("FILE_WRITE", "FULL", "All the first array, then all the second, and so on.")],
       "At most 8 arrays in one command. Fields end with `$0D` in a sequential file; in a random-access file each "
       "record has the fixed length (longer strings are cut). Numbers take 4 bytes. Writing an empty array may "
       "damage the file or the disk. Appendix A prints the form as `DOS WRITE,[*WN] [,/R(N)] ARRAYS`. Dutch manual (p. 12): "
       "in a file with a fixed record length only one array can be written at a time.", "p. 26-27; NL p. 12"),
    fm(S(K("DOS"), L("WRALT"), L(","), WN, L(","), ARRAYS), "DOS WRALT,*WN,A$(X),B$(Y),...", "WRALT: write alternately",
       [("FILE_WRITE", "FULL", "First element of each array, then the second of each, and so on.")],
       "Only the size of the first array counts: if later arrays are shorter the file may be damaged.", "p. 28"),
    fm(S(K("DOS"), K("READ"), L(","), WN, L(","), ARRAYS), "DOS READ,*WN,A$(X),B$(X+Y),...", "READ arrays",
       [("FILE_READ", "FULL", "Dimensions the arrays by itself (no DIM needed).")],
       "`READ` is the BASIC token $9C. Use READ only for files written with WRITE. The array name and the work number need "
       "not be the same as when the file was written; the number in brackets is how many elements are read (Dutch "
       "manual p. 12: asking for more than were written, then printing them, gives BASIC error 54).", "p. 31; NL p. 12"),
    fm(S(K("DOS"), L("RDALT"), L(","), WN, L(","), ARRAYS), "DOS RDALT,*WN,A$(10),B$(10),...", "RDALT: read alternately",
       [("FILE_READ", "FULL", "Pairs with WRALT; do not mix with WRITE and READ.")], None, "p. 32"),
    fm(S(K("DOS"), L("APPF"), L(","), WN, L(","), FN(), DRV), 'DOS APPF,*WN,"F.N." [/DR]', "APPF: append to a text file",
       [("FILE_APPEND", "FULL", "Opens the file and sets the read and write pointers to its end.")],
       "The manual's summary prints the word as APPE.", "p. 33"),
    fm(S(K("DOS"), L("PUTRD"), L(","), O(S(WN, L(","))), P("pointer", "NUM_EXPR")), "DOS PUTRD,*WN,P", "PUTRD: set the read pointer",
       [("FILE_SET_READ_POINTER", "FULL", "Random-access text files only.")],
       "A constant or a variable can be used. The work number is optional in the manual's PUTWR format and given "
       "in the PUTRD one: see the open questions.", "p. 32"),
    fm(S(K("DOS"), L("GETRD"), L(","), O(S(WN, L(","))), P("variable", "NUM_VAR")), "DOS GETRD,*WN,P", "GETRD: get the read pointer",
       [("FILE_GET_READ_POINTER", "FULL", None)], "The value goes to a numeric variable: PRINT it afterwards.", "p. 32"),
    fm(S(K("DOS"), L("PUTWR"), L(","), O(S(WN, L(","))), P("pointer", "NUM_EXPR")), "DOS PUTWR,P", "PUTWR: set the write pointer",
       [("FILE_SET_WRITE_POINTER", "FULL", "Random-access text files only.")],
       "The first record is at 0 and each next record starts one record length further (the manual's example: "
       "records of 9 bytes, the third record at 2*9 = 18).", "p. 28"),
    fm(S(K("DOS"), L("GETWR"), L(","), O(S(WN, L(","))), P("variable", "NUM_VAR")), "DOS GETWR,*WN,P", "GETWR: get the write pointer",
       [("FILE_GET_WRITE_POINTER", "FULL", "After seven records of 8 bytes the pointer is 56.")], None, "p. 30"),
]

ENTRY_ERRORS = {  # form index (1-based) -> codes
    1: ["D102", "D104", "D105"],
    2: ["D127", "D129", "D122", "D134", "D106"],
    3: ["D127", "D120", "D129", "D122", "D134", "D106"],
    4: ["D127", "D129", "D122", "D134", "D106"],
    5: ["D127", "D120", "D129", "D122", "D134", "D106"],
    6: ["D127", "D120", "D129", "D122", "D134", "D106"],
    7: ["D130", "D124", "D102"], 8: ["D130", "D124", "D102"], 9: ["D130", "D124", "D102"],
    10: ["D130", "D107"], 11: ["D130", "D129"], 12: [],
    13: ["D112", "D113", "D123", "D129", "D132", "D134", "D122"],
    14: ["D112", "D130", "D132"], 15: ["D112", "D133"],
    16: ["D112", "D133", "D114", "D115", "D118", "D100", "D122"], 17: ["D112", "D133", "D114", "D115", "D118", "D122"],
    18: ["D112", "D133", "D114", "D115", "D101", "D103"], 19: ["D112", "D133", "D114", "D115", "D101", "D103"],
    20: ["D112", "D130", "D132"],
    21: ["D100", "D101", "D116", "D117", "D133"], 22: ["D100", "D133", "D115"],
    23: ["D100", "D101", "D116", "D117", "D133"], 24: ["D100", "D133", "D115"],
}
EXAMPLES = [  # form index, title, code, expected, manual page
    (1, "Catalogue of drive 2", "DOS CAT /2", "The catalogue of the disk in the second drive.", "p. 6", SRC_FDDNL),
    (2, "Save a test program in drive 1", '10 PRINT"DIT IS EEN TEST"\nDOS SAVE,"TEST"/1\nDOS CAT', "TEST appears in the catalogue as BAS, 1 block.", "p. 7", SRC_FDDNL),
    (5, "Save a program with a machine-code part", 'DOS SAVE,"EET EEN WURM",@4400', "Listed as B&A in the catalogue.", "p. 8", SRC_FDDNL),
    (11, "Rename a game", 'DOS REN,"SPEL","EET EEN WURM"', None, "p. 9", SRC_FDDNL),
    (1, "Catalogue of the master disk", "DOS CAT", "DISK NAME : MASTER, free blocks, then the list of the files.", "p. 18"),
    (2, "Save a BASIC program", 'DOS SAVE,"NEW PROGRAM"', "The program is stored under the name NEW PROGRAM.", "p. 20"),
    (3, "Save an assembler program", 'DOS SAVE,"GAME",@4400,@6000', None, "p. 20"),
    (4, "Save a Forth program", 'DOS SAVE,"SCREEN 1",F', None, "p. 20"),
    (5, "Save assembler and BASIC", 'DOS SAVE,"SOURCE",@5000', None, "p. 20"),
    (6, "Save a binary file", 'DOS SAVE,"FILE.OBJ",@5000,@9000,B', None, "p. 20"),
    (7, "Load a program", 'DOS LOAD,"DEMO"', None, "p. 21"),
    (8, "Run a program", 'DOS RUN,"COMX"', None, "p. 21"),
    (9, "Start the format utility", 'DOS URUN,"INIT"', "INSERT FORMAT DISK THEN PRESS ANY KEY", "p. 23"),
    (10, "Delete a file", 'DOS DEL,"COPY"', None, "p. 21"),
    (11, "Rename a file", 'DOS REN,"DEMO","DEMONSTRATION"', None, "p. 24"),
    (12, "Reinitialise", "DOS NEW", None, "p. 24"),
    (13, "Two text files", 'DOS CREATE,*1,"COMX"\nDOS CREATE,*2,"COMX 35",/R(3)/2',
     "A sequential file on drive 1 and a random-access file with records of 3 bytes on drive 2.", "p. 24"),
    (14, "Open the two files", 'DOS OPEN,*1,"COMX"\nDOS OPEN,*2,"COMX 35"/2', None, "p. 26"),
    (15, "Close the two files", "DOS CLOSE,*1\nDOS CLOSE,*2", None, "p. 25"),
    (16, "Write five names, ages and jobs",
     '10 REM ** DEMO PROGRAM **\n15 DIM B(5)\n20 FOR I=1 TO 5\n30 INPUT "NAME ";A$(I)\n40 INPUT "AGE ";B(I)\n'
     '50 INPUT "JOB ";C$(I)\n60 NEXT I\n70 DOS CREATE,*1,"DEMO"\n80 DOS WRITE,*1,A$(5),B(5),C$(5)\n90 DOS CLOSE,*1',
     "The file DEMO holds the five names, then the five ages, then the five jobs.", "p. 26-27"),
    (17, "Write alternately", 'DOS WRALT,*1,A$(5),B(5),C$(5)', "Name 1, age 1, job 1, name 2, ...", "p. 28"),
    (18, "Read ten names",
     '10 REM DEMO PROGRAM\n20 DOS OPEN,*1,"DEMO"\n30 DOS READ,*1,Y$(10)\n40 DOS CLOSE,*1\n50 FOR H=1 TO 10\n60 PRINT Y$(H)\n70 NEXT H\n80 END',
     "The ten names in the file.", "p. 31"),
    (19, "Read alternately", '10 DOS OPEN,*1,"DEMO"\n20 DOS RDALT,*1,A$(5),B(5),C$(5)\n30 DOS CLOSE,*1', None, "p. 32"),
    (20, "Append five names", 'DOS APPF,*1,"DEMO"\nDOS WRITE,*1,Y$(5)\nDOS CLOSE,*1', None, "p. 33"),
    (21, "Read only the sixth record", '30 P=54\n40 DOS PUTRD,*1,P\n50 DOS READ,*1,T$(1)', "EDWARD (with the names of the example)", "p. 32"),
    (23, "Update the third record", '30 P=2*9\n40 DOS PUTWR,P\n50 S$(1)="CONNORS"\n60 DOS WRITE,*1,S$(1)',
     "THOMAS becomes CONNORS in the file with records of 9 bytes.", "p. 30"),
]

# --- procedures (run with DOS URUN) -------------------------------------------------------------
PROCEDURES = [
    ("COMX35_DOS_FORMAT_DISK", "Format a new disk (INIT)",
     "Formats a disk and writes the volume table, the block map, the directory and a copy of BOOT. The disk is checked "
     "afterwards: `O.K.` for a good track, `BAD` for non-zero bytes, `R,W` or `SEEK` errors for damaged tracks "
     "(the block is marked unusable and the free count drops by one).",
     [("BASIC", 'DOS URUN,"INIT" [/DR]', "INSERT FORMAT DISK THEN PRESS ANY KEY"),
      ("TEXT", "Put the new disk in a drive and press a key; answer ARE YOU SURE ? with Y.", None),
      ("TEXT", "Answer DRIVER NO. (1 OR 2), DOUBLE TRACK DENSITY (Y/N) and, for single density, SINGLE(1) OR DOUBLE(2) SIDE; confirm again with Y.", None),
      ("TEXT", "Type the disk name (8 characters at most) and the date (DD-MM-YY).", "The verify pass prints a result for each track.")]),
    ("COMX35_DOS_LOCK_FILE", "Protect or unprotect a file (LOCK, UNLOCK)",
     "Sets or clears the software protection of a file: delete protection (D), write protection (W) or both. Write "
     "protection is meant for text files. The hardware protection is the write-protect notch of the disk.",
     [("BASIC", 'DOS URUN,"LOCK" (or "UNLOCK")', "FILENAME ?"),
      ("TEXT", "Type the file name and RETURN, then the option number (delete, write or both); no RETURN is needed.", None),
      ("TEXT", "Type the drive number (1 or 2), again without RETURN.", None)]),
    ("COMX35_DOS_COPY_FILE", "Copy a file (COPY)",
     "Copies any file to a name that does not exist yet. With one drive the copy stays on the same disk.",
     [("BASIC", 'DOS URUN,"COPY"', None),
      ("TEXT", "Type the source file name (RETURN) and its drive number.", None),
      ("TEXT", "Type the new file name (RETURN) and its drive number.", None)]),
    ("COMX35_DOS_MERGE_FILES", "Join text files (MERGE)",
     "Appends text files one after the other into a new destination file. It works in steps of 20 KB, so a long file is "
     "read and written several times. Empty files cannot be merged (`FILE SIZE EQUAL TO ZERO`).",
     [("BASIC", 'DOS URUN,"MERGE"', "DESTINATION FILENAME ?"),
      ("TEXT", "Type the destination name (it must not exist) and its drive number.", None),
      ("TEXT", "For each source file type its name and drive; READING ... and WRITING ... are shown.", None),
      ("KEYS", "CNTL S when FILENAME ? appears to finish.", "READY")]),
    ("COMX35_DOS_COPY_MASTER", "Make a working copy of the master disk",
     "Dutch manual p. 3-4: format a blank disk and copy each utility with LOAD and SAVE (the master disk is only for "
     "making copies). Reset with RT and the space bar and start again with `DOS NEW` after each program.",
     [("BASIC", 'DOS NEW', "COMX DOS V1.2 / COPYRIGHT BY COMX - 1984"),
      ("BASIC", 'DOS URUN,"INIT"', "Format the blank disk (answers as in the format procedure)."),
      ("TEXT", "For each program put the master in, `DOS LOAD,\"name\"`, then put the new disk in and save it with the "
               "addresses: INIT `@B000,@B600`; LOCK, UNLOCK and COPY `@B000,@B300`; HELP `@AF00,@B500`; MERGE `@A000,@B200`; "
               "DEMO (BASIC) with no address.", None),
      ("KEYS", "RT and the space bar to reset, then `DOS NEW`.", None)]),
    ("COMX35_DOS_ERROR_LOOKUP", "Look up an error code (HELP)",
     "Prints the meaning of a DOS error code.",
     [("BASIC", 'DOS URUN,"HELP" [/DR]', "INPUT ERROR CODE :"),
      ("TEXT", "Type the code (for example 123 gives PARENTHESIS MISSING); RETURN alone ends with ERROR NOT FOUND.", None)]),
]

OPEN_QUESTIONS = [  # text, resolved, notes
    ("Appendix A prints WRITE and READ with an optional work number and an optional `/R(N)`, while chapter 5 always gives "
     "`*wn` and no record length; the same appendix lines for PUTWR/GETWR/PUTRD/GETRD were damaged in the scan. Which "
     "forms does the DOS ROM accept? (read the parser at $D3xx-$D6xx).", 0,
     "Partly traced in `fdc.bin` (INFERRED, 2026-12-06): the command words are not stored as text in the ROM; the parser works on the tokenised line: it skips the `$D1` that precedes each letter, "
     "reads a quoted name between `$CF` and `$CE`, tests the commas (`$C2`) and ends on `$0D`. The ROM starts 15 classes of command with the identifiers `$A1 $B1 $C1 $D1 $A2 $B2 $C2 $A4 $A6 $A7 $B7 $C7 $D7 $A8 $B8` "
     "(table at `$D04B`, jump table of 11 words at `$D275`). Which of them accept the optional work number and `/R(N)` of appendix A depends on the routines at `$B600/$B700`, which are not in the 8 KB dump: not decided."),
    ("How is `DOS CAT` stored in the BASIC line?", 1,
     "Solved by running the BASIC tokeniser (`tools/1802/comx35_tokenise.py`, ROM `$1E37`): the words that are not BASIC tokens are stored letter by letter as variable names: "
     "`DOS CAT` = `AC D1 43 D1 41 D1 54 0D`; `DOS SAVE,\"AB\"` = `AC D1 53 D1 41 D1 56 D1 45 C2 CF 41 42 CE 0D`; RUN, READ and NEW are the tokens `$83`, `$9C`, `$82` "
     "(`DOS RUN,\"X\"` = `AC 83 C2 CF 58 CE 0D`). The DOS ROM skips the `$D1` before each letter (`$D2C9`). The tokeniser run stops at the first digit (known limit), so the numbers after `*` were not checked."),
    ("Number of directory entries: 52 (chapter 4, 13 sectors of 4), 51 (error 134 in both manuals) or 50 (Dutch manual p. 5: never more)?", 1,
     "Solved in the ROM (`fdc.bin`, read 2026-12-05, INFERRED): the routine at `$D858` compares the entry count in `$BF09` with `$34` = 52 (`SMI 34; BDF D890`) and, when it is 52 or more, "
     "raises error 134 (`CALL $1076` followed by `$86` at `$D890`). So the disk holds **52 entries** (13 sectors of four, as the structure says); the 51 of the error text and the 50 of the Dutch manual are not what the code enforces."),
    ("Number of text files open at once: 5 (error 132 in both manuals) or 6 (work numbers 1-6)?", 1,
     "Solved in the ROM (INFERRED): the routine at `$D56B` compares the count of open files in `$BE5B` with 6 (`SMI 06; LBDF D79A`) and raises error 132 (`$D79D`, inline code `$84`) only when six are already open, "
     "so **six files** can be open; work numbers are checked at `$D2A3` (`SMI 07`: 7 or more gives error 112). The \"5\" of the error text is not what the code enforces. "
     "The file name field is 19 bytes ending in `$FF`: 18 characters at most (checked on the directory images)."),
    ("The manual's example on p. 47 shows `DOS READ,*1,@4400,@0011` tokenised with `$D0` hexadecimal constants: READ "
     "seems to accept addresses (a raw read into memory?), which chapter 5 does not describe.", 0,
     "Partly traced in the ROM (INFERRED, 2026-12-06): the ROM has an address parser (`$D612`): it requires the token `$D0` followed by exactly four hexadecimal digits (ASCII 0-9, A-F; checked as `>= $30`, `< $47`, "
     "not between `$3A` and `$40`) and otherwise raises error 120 (`ADDRESS SYNTAX ERROR`, `$D646`). So `@4400` is a valid address constant for the DOS. The routine is not called by an explicit address in the dump "
     "(reached through a table or by the handler), so which commands call it, READ among them, remains unproven; the manual's example is the only evidence that READ takes addresses."),
    ("The handler is documented with codes 128-143 and routine numbers 1-28 (CKFN, SCHDIR, PHYRW, FILLFD, PHYBLK, "
     "SRHFRBLK, RWSETR); the manual says DOS 1.3 uses only 0-36 and 128-133 (one page contradicts the other).", 1,
     "Answered from the calls in the ROM (`fdc.bin`, INFERRED, 2026-12-06): the code reaches the handler with `CALL $B700` followed by an inline routine number (134 calls). The numbers used are "
     "**0-33 and 36** (34 and 35 never), which agrees with the manual's \"0-36\"; the documented \"1-28\" is not the range in use. The codes 128-133 are **error codes**: the ROM raises 100-136 (except 102, 108, 109, 119) "
     "with `CALL $1076` plus the code, among them 128-136; no 137-143 appears as a call. The handler itself (`$B600/$B700`, table at `$B72C`) is RAM that is not in the 8 KB ROM nor in the BOOT block of the disk images, "
     "so the meaning of each routine number is not decided here."),
    ("Error 133: `FILE NAME NOT YET OPENED` (DOS manual) or `Deze bestandsnaam is al open`, already open (Dutch manual p. 21)?", 1,
     "Solved in the ROM (INFERRED): the DOS ROM raises its errors with `CALL $1076` followed by the code byte (not with `LDI`; 133 = `$85` at `$D2BA`). At `$D2AF-$D2BD` the routine fetches the descriptor of the work number "
     "and, when the command needs an **open** file (bit 0 of RF.0 set) and the descriptor is empty, raises 133: the DOS manual is right (not yet opened). The case \"already open\" is error 129 "
     "(`$D543`, `FILE NAME ALREADY OPENED OR EXISTS IN DIRECTORY`), which is what the Dutch text describes."),
    ("Free-block count of the VTOC (byte $11) did not match the block map on two-sided images.", 1,
     "Solved: the block map of side 0 is `$14-$59` (blocks 0-69) and the one of side 1 is in sector 1 (blocks 70-139); the directory map starts at `$5C`, not `$58`. With that layout the byte `$11` equals the number of free blocks (zero entries among blocks 2-139) on all eight images, and 82 of 84 file sizes agree with the chains."),
    ("Layout of a two-sided image: the order of the sides in the file.", 1,
     "Solved: the image is the 140 blocks in order (1,024 bytes each): side 0 = blocks 0-69, side 1 = blocks 70-139. The chain of a file crosses from block 69 to block 70 and the data (tokenised BASIC lines) continues."),
    ("The manual says double track density formats 79 tracks in one place and 70 in another.", 1,
     "Solved earlier on the page image: 70 (the 79 was an OCR error)."),
]

DISK_NOTES = """\
**Disk format (DOS 1.3/1.4; manual chapters 3-4 and appendices C-F, checked on three disk images).**

| Item | Value |
|---|---|
| Sector | 128 bytes, 16 sectors per track (numbered 0-15) |
| Tracks | 35 (48 tpi) or 70 (96 tpi) per side; one or two sides |
| Capacity | about 138 KB per side-pair of tracks; 140 blocks of 1,024 bytes on a 35-track two-sided disk |
| Block | 8 sectors (two blocks per track) |
| Track 0 | sector 0 volume table (VTOC), sector 1 block-map extension, sectors 2-14 directory (4 entries each), sector 15 handler |
| VTOC | bytes 0-7 disk name; 8-15 date (text); $10 entries used; $11 free blocks; $12 density (0 single); $13 sides (1 = two); $14-$59 block map of side 0 (blocks 0-69: entry n = next block of the chain, $FF = last block, 0 = free; blocks 0 and 1 are track 0), $5A-$5B unused; sector 1 bytes 0-69 block map of side 1 (blocks 70-139, only on two-sided disks); $5C-$68 directory map (one byte per directory sector 2-14, bit mask of the used entries: $0F = four entries). The free-block count `$11` equals the number of zero entries among blocks 2-139 on all eight images checked |
| Blocks and sides | A two-sided image is the 140 blocks in order: bytes 0-71,679 are side 0 (blocks 0-69), the rest side 1 (blocks 70-139); a chain goes from block 69 to block 70 and the data continues without a break (tokenised BASIC line numbers checked on `f&m-heijmans.sw.img`) |
| Boot entry | Entry 1 is `BOOT` with size 1 and the same first block as the next entry: it points at the boot program |
| Size field | Exact number of bytes in the chain (the last block is partly used): 82 of the 84 directory entries of the eight images agree with the length of their chain (the other two are in `assembler.img`) |
| Directory entry (32 bytes) | 0 entry number; 1-19 name ending in $FF; $14 attribute (bit 0 write protected, bit 1 delete protected); $15 type ($01 BAS, $02 ASM, $04 TEX, $08 BIN, $10 A&B, $20 FTH); $16 record length (0 for a sequential file); $17 first block; $18-$1A size in bytes (big-endian); $1B-$1C starting address (big-endian; default $4400) |
"""

EXTRA = [
    ("disk_format", DISK_NOTES),
]


POINTERS = [  # name, address, notes
    ("DOS_HANDLER2", 0xB700, "Handler 2: the routines of numbers 1-28 are called with parameters in registers (chapter 7, method 1)."),
    ("DOS_HANDLER", 0xB72C, "Handler: the commands 128-143 are called with the tokens after the command code (method 3), "
                            "or a routine with its parameters in the handler block (method 2, a call at `$B720`/`$B72C` as printed)."),
    ("DOS_DRIVER", 0xC002, "DRIVER subroutine in the DOS ROM: fills in the communication block and reads or writes one sector (appendix D)."),
    ("DOS_FILE_DESCRIPTORS", 0xBC00, "File descriptors, 42 bytes each (up to six), see the table *DOS file descriptor*."),
    ("DOS_HANDLER_BLOCK", 0xBE00, "Handler block: registers 7-F, D accumulator and a 30-byte area for the file name and tokens."),
    ("DOS_SYSTEM_PARAMETER_1", 0xBE50, "See the table *DOS system parameter 1*."),
    ("DOS_DIRECTORY_BUFFER", 0xBE80, "Buffer into which SCHDIR loads a directory sector (routine 10)."),
    ("DOS_SYSTEM_PARAMETER_2", 0xBF00, "See the table *DOS system parameter 2*."),
    ("DOS_DRIVER_BLOCK", 0xBF30, "Communication block of the DRIVER, 13 bytes, see the table *DOS driver communication block*."),
]
# (code, title, description, columns, rows) - offsets are hexadecimal, as in the manual
TABLES = [
    ("COMX35_DOS_FILE_DESCRIPTOR", "DOS file descriptor ($BC00, 42 bytes)",
     "Manual 3.3 (page image checked). One descriptor per open file. Drive information: bit 4 always set; `$14` drive 0, `$18` drive 1, "
     "`$10` side 1, `$30` side 2. File buffer status: bit 0 sector in buffer, bit 1 sector modified.",
     ("Offset", "Size", "Contents"),
     [("0", "1", "User return file number"), ("1", "1", "Drive information"), ("2", "1", "Directory entry number"),
      ("3-15", "19", "File name"), ("16", "1", "File attribute"), ("17", "1", "File type"), ("18", "1", "Record length"),
      ("19", "1", "First block number"), ("1A-1C", "3", "Current read logical byte address"),
      ("1D-1F", "3", "Current write logical byte address"), ("20-21", "2", "Current read physical block and sector"),
      ("22-23", "2", "Current write physical block and sector"), ("24-26", "3", "File size"),
      ("27-28", "2", "File buffer location"), ("29", "1", "Starting address (high byte only)")]),
    ("COMX35_DOS_SYSTEM_PARAMETER_1", "DOS system parameter 1 ($BE50)", "Manual 3.4 (page image checked).",
     ("Offset", "Size", "Contents"),
     [("0-9", "10", "System registers save location"), ("A", "1", "Current descriptor number"),
      ("B", "1", "Number of descriptors created (maximum 6)"), ("C", "1", "End of file"),
      ("D-F", "3", "Step rate found (`$ABCDEF`)"), ("10", "1", "Language that called the DOS: 0 BASIC, 1 assembler"),
      ("11", "1", "Read status: 0 read, 1 read alternate, 2 read record"),
      ("12", "1", "First dimension value (one-dimensional)"), ("13", "1", "Second dimension value (two-dimensional)"),
      ("14", "1", "First dimension value (for user peek)"), ("15", "1", "Second dimension value (for user peek)"),
      ("16", "1", "File buffer status"), ("17", "1", "Current drive number used"), ("18", "1", "Boot flag"),
      ("19-1B", "3", "External DOS flag: `$ABCDEF` means external RAM is used"), ("1C-1D", "2", "External DOS entry point"),
      ("1E", "1", "Stack location saved"), ("1F", "1", "Number of external jump table entries"),
      ("20", "1", "Status after read or write of a sector")]),
    ("COMX35_DOS_SYSTEM_PARAMETER_2", "DOS system parameter 2 ($BF00)",
     "Manual 3.5 (page image checked). Boot test (bytes 4-6 and D-F): `$789ABC` the disk has been initialised but not booted; `$123456` booted and initialised.",
     ("Offset", "Size", "Contents"),
     [("0", "1", "Directory entries used, drive 1"), ("1", "1", "Blocks occupied, drive 1"),
      ("2", "1", "Single or double track density, drive 1"), ("3", "1", "Single or double side, drive 1"),
      ("4-6", "3", "Boot test, drive 1"), ("7", "1", "Driver on or off after use (default on)"),
      ("8", "1", "Logical error number"), ("9", "1", "Directory entries used, drive 2"),
      ("A", "1", "Blocks occupied, drive 2"), ("B", "1", "Single or double track density, drive 2"),
      ("C", "1", "Single or double side, drive 2"), ("D-F", "3", "Boot test, drive 2"),
      ("10-20", "17", "String name and array number pointed to by the file descriptor pointer")]),
    ("COMX35_DOS_DRIVER_BLOCK", "DOS driver communication block ($BF30-$BF3C)",
     "Appendix D (page image checked). The DRIVER at `$C002` reads these bytes. Drive and side: `$14` drive 1 side 1, `$34` drive 1 side 2, "
     "`$18` drive 2 side 1, `$38` drive 2 side 2. Command: 0 restore (head to track 0), 1 seek, 2 read sector, 3 write sector. "
     "Density: 0 single, `$FF` double. Stepping rate: 0 = 30 ms, 1 = 20 ms, 2 = 12 ms, 3 = 6 ms.",
     ("Address", "Size", "Contents"),
     [("$BF30", "1", "Command code"), ("$BF31", "1", "Drive number and side number"), ("$BF32", "1", "Track number 0-34"),
      ("$BF33", "1", "Sector number 0-15"), ("$BF34", "1", "Single or double track density"),
      ("$BF35", "1", "High byte of buffer location"), ("$BF36", "1", "Low byte of buffer location"),
      ("$BF37", "1", "Stepping rate"), ("$BF38", "1", "Previous drive"), ("$BF39", "1", "Current drive track number"),
      ("$BF3A", "1", "Previous drive track number"), ("$BF3B", "1", "Read or write status"), ("$BF3C", "1", "Seek status")]),
    ("COMX35_DOS_HANDLER_BLOCK", "DOS handler block ($BE00)", "Manual 7.3, p. 46. Printed address of the last register is `BE01`: a misprint for `BE11`.",
     ("Address", "Size", "Contents"),
     [("$BE00", "2", "HD.BLK7: register 7"), ("$BE02", "2", "HD.BLK8: register 8"), ("$BE04", "2", "HD.BLK9: register 9"),
      ("$BE06", "2", "HD.BLKA: register A"), ("$BE08", "2", "HD.BLKB: register B"), ("$BE0A", "2", "HD.BLKC: register C"),
      ("$BE0C", "2", "HD.BLKD: register D"), ("$BE0E", "2", "HD.BLKE: register E"), ("$BE10", "1", "HD.BLKAD: D accumulator"),
      ("$BE11", "2", "HD.BLKF: register F"), ("$BE13", "30", "HD.FN: file name and tokens")]),
    ("COMX35_DOS_HANDLER_ROUTINES", "DOS handler routines",
     "Manual 7.2, p. 44-46 (page images checked). Codes 1-28 are routines (parameters in registers, handler 2 at `$B700`, or in the handler block); "
     "128-143 run the DOS commands with the same effect as typing them (handler at `$B72C`). Any other code gives error 137.",
     ("Code", "Name", "Purpose"),
     [("1", "CKFN", "Check that the file name (RB points to it, from the opening to the closing quotation-mark token) is in the directory, else error 130"),
      ("2", "CKFN+3", "Look for the file: D=0 on return if found, D=1 if not"),
      ("3", "CKFN-3", "The file name must not be in the directory, else error"),
      ("5", "FD.ADD", "R8 gets the address of the file descriptor (file open or created)"),
      ("10", "SCHDIR", "Load directory sector RF.0 into `$BE80`; R9 points to the attribute of that entry"),
      ("18", "PHYRW", "Read (D bit 7 = 0) or write (1) the sector given in RC.0 (sector) and RC.1 (track) from/to the buffer RE; D holds drive and side"),
      ("23", "FILLFD", "Move RF.0 bytes from R8 to R7"),
      ("24", "PHYBLK", "Compute block and sector from the read (D=0) or write (D=3) pointer; error 103 if the pointer is past the end of the file"),
      ("25", "SRHFRBLK", "Search a free block, mark it in the block map, update the free count and the file descriptor"),
      ("28", "RWSETR", "Read (D=0) or write (D=3) the designated sector to or from the buffer"),
      ("128-143", "SAVE, LOAD, RUN, DEL, OPEN, CREATE, APPF, URUN, CLOSE, GETRD, PUTRD, GETWR, PUTWR, READ, WRITE, NEW",
       "In this order, one code each: 128 SAVE ... 143 NEW (OPEN is 132, as in the manual's example)")]),
]


def sub_of(f):
    return re.match(r"DOS ([A-Z]+)", f["orig"]).group(1)


SUB_DESCR = {
    "CAT": "Lists the files of a disk: the disk name, the free blocks and, for each file, its number, name, type, size and protection.",
    "SAVE": "Writes the program in memory or a block of memory to a file of the disk; the form decides the type of the file (BASIC, assembler, Forth, assembler and BASIC, binary).",
    "LOAD": "Loads a program file of the disk into memory without running it.",
    "RUN": "Loads a BASIC program file of the disk and runs it.",
    "URUN": "Loads an assembler program file of the disk and runs it; the utilities of the DOS disk (formatting, protection, copy, merge, help) are started this way.",
    "DEL": "Deletes a file of the disk.",
    "REN": "Gives a new name to a file of the disk.",
    "NEW": "Reinitialises the DOS: needed after a reset and after an error.",
    "CREATE": "Creates a text file, sequential or with fixed-length records, and opens it under a work number.",
    "OPEN": "Opens an existing text file under a work number.",
    "CLOSE": "Closes one text file, or all of them when no work number is given.",
    "WRITE": "Writes whole arrays to an open text file.",
    "WRALT": "Writes arrays to an open text file one element of each array at a time.",
    "READ": "Reads whole arrays from an open text file.",
    "RDALT": "Reads arrays from an open text file one element of each array at a time.",
    "APPF": "Opens a text file and sets its pointers to the end, so that new data is added after the old.",
    "PUTRD": "Sets the read pointer of a random-access text file.",
    "GETRD": "Gives the value of the read pointer of a text file.",
    "PUTWR": "Sets the write pointer of a random-access text file.",
    "GETWR": "Gives the value of the write pointer of a text file.",
}


def generate():
    out = ["-- " + "=" * 69, "--  BASIC 2 BASIC - COMX-35 DOS layer",
           "--  GENERATED FILE from data/comx35_dos.py: edit that file and regenerate.", "-- " + "=" * 69, "",
           "PRAGMA foreign_keys = ON;", "BEGIN;", ""]
    w = out.append
    for s in SOURCES:
        w(row("source", dict(zip(("id", "title", "author", "publisher", "year", "kind", "url", "notes"), s))))
    w(row("layer", LAYER))
    for code, name, nature, cls, vkind, notes in PARAMETER_KINDS:
        w(row("parameter_kind", dict(id=PK[code], layer_id=L_DOS, code=code, name=name, nature=nature,
                                     type_class_id=c.TYPE_CLASS[cls] if cls else None,
                                     variable_kind_id=c.VARIABLE_KIND_ID[vkind] if vkind else None, notes=notes,
                                     radix=10 if code == "DRIVE_NUMBER" else None,
                                     operation="ADD", redefines_id=None)))
    w(row("parameter_kind_base_mark", dict(parameter_kind_id=PK["HEX_ADDRESS"], mark="@", side="PREFIX", radix=16,
                                           case_sensitive=0, end_mark=None, min_digits=1, max_digits=4, value_bits=16,
                                           internal_token_id=None, error_code="D120", evidence="MANUAL",
                                           notes="Every address in the manual's examples is written `@hhhh`.")))
    for e in ERROR_ROWS:
        w(row("error", e))
    # entry DOS: REPLACE of the core entry
    core_dos = c.ID + 1001 + [x["name"] for x in c.ENTRIES].index("DOS")
    eid = D + 1000
    w(row("entry", dict(id=eid, layer_id=L_DOS, name="DOS", category_id=c.CATEGORY["STATEMENT"], operation="REPLACE",
                        redefines_id=core_dos,
                        description="Gives a command to the disk operating system. The word after `DOS` selects the command, and each "
                                    "command has an entry of its own: `DOS CAT`, `DOS SAVE`, `DOS LOAD`, `DOS RUN`, `DOS URUN`, `DOS DEL`, `DOS REN`, `DOS NEW` "
                                    "for the disk, and `DOS CREATE`, `DOS OPEN`, `DOS CLOSE`, `DOS WRITE`, `DOS READ`, `DOS WRALT`, `DOS RDALT`, `DOS APPF`, "
                                    "`DOS PUTRD`, `DOS GETRD`, `DOS PUTWR`, `DOS GETWR` for the text files.",
                        difference_notes="The core entry only knows the token `DOS` (error 62 without the ROM card); "
                                         "with the DOS card the statement takes a sub-command and its arguments.",
                        notes="Sub-command table of the ROM (file offset $1200, CPU address $D200; INFERRED): "
                              "`CAT` $A0, `SAVE` $A1, `LOAD` $B1, `RUN` $C1, `DEL` $D1, `OPEN` $A2, `CREATE` $B2, `APPF` $C2, "
                              "`URUN` $A4, `REN` $A5, `CLOSE` $A6, `GETRD` $A7, `PUTRD` $B7, `GETWR` $C7, `PUTWR` $D7, "
                              "`READ` $A8, `WRITE` $B8, `RDALT` $C8, `WRALT` $D8, `NEW` $AA. RUN, READ and NEW are matched "
                              "as the BASIC tokens $83, $9C and $82; the others as ASCII text. These codes belong to the "
                              "ROM's parser and are **not** the handler's command codes (chapter 7: 128 SAVE, 129 LOAD, 130 RUN, "
                              "131 DEL, 132 OPEN, 133 CREATE, 134 APPF, 135 URUN, 136 CLOSE, 137 GETRD, 138 PUTRD, 139 GETWR, "
                              "140 PUTWR, 141 READ, 142 WRITE, 143 NEW; see the table *DOS handler routines*). A machine-code "
                              "program can run a command by calling the handler at `$B72C` with the tokens of the "
                              "arguments after the code: `$CA` for `*`, `$C2` for `,`, `$CB` for `/`, `$D2` + 4 bytes for a "
                              "number, `$D0` + ASCII digits for a hexadecimal `@` constant, `$CF`...`$CE` for a string, "
                              "`$0D` at the end (examples on manual p. 47).\n\n"
                              "Text-file commands also work typed directly, unlike other DOSs (manual p. 14).\n\n" + DISK_NOTES,
                        usage_mode="BOTH", implemented=1)))
    w(row("entry_source", dict(entry_id=eid, source_id=SRC_DOS, page="ch. 5, appendix A")))
    w(row("entry_source", dict(entry_id=eid, source_id=SRC_FDC, page="$D200")))
    w(row("entry_source", dict(entry_id=eid, source_id=SRC_FDDNL, page="p. 6-14, 21")))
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
            r["keyword_id"] = c.KEYWORD_ID[n["text"]]
            r["token_id"] = c.KEYWORD_ID[n["text"]]
        elif kind == "PARAMETER":
            r["parameter_id"] = par_ids[n["name"]]
            r["parameter_kind_id"] = PK[n["pkind"]]
        elif kind == "REPEAT":
            r.update(separator=n["separator"], min_occ=n["min_occ"], max_occ=n["max_occ"])
        w(row("syntax_node", r))
        for k, ch in enumerate(n["children"], start=1):
            node(ch, form_id, nid, k, par_ids)

    def names(n, acc):
        if n["kind"] == "PARAMETER" and n["name"] not in acc:
            acc.append(n["name"])
        for ch in n["children"]:
            names(ch, acc)
        return acc

    sub_entry, entry_of = {}, {}
    for k, f in enumerate(FORMS, start=1):
        sub = sub_of(f)
        if sub not in sub_entry:
            sub_entry[sub] = D + 1000 + len(sub_entry) + 1
            w(row("entry", dict(id=sub_entry[sub], layer_id=L_DOS, name="DOS " + sub, category_id=c.CATEGORY["STATEMENT"],
                                operation="ADD", redefines_id=None, description=SUB_DESCR[sub], difference_notes=None,
                                notes=None, usage_mode="BOTH", implemented=1)))
            w(row("entry_source", dict(entry_id=sub_entry[sub], source_id=SRC_DOS, page=f["page"].split(";")[0])))
            w(row("entry_source", dict(entry_id=sub_entry[sub], source_id=SRC_FDC, page="$D200")))
        entry_of[k] = sub_entry[sub]
    form_pos = {}
    form_ids = {}
    for k, f in enumerate(FORMS, start=1):
        counter["form"] += 1
        fid = counter["form"]
        form_ids[k] = fid
        form_pos[entry_of[k]] = form_pos.get(entry_of[k], 0) + 1
        w(row("syntax_form", dict(id=fid, entry_id=entry_of[k], position=form_pos[entry_of[k]], title=f["title"], description=f["descr"],
                                  original_syntax=f["orig"], source_id=SRC_DOS, page=f["page"], return_type_id=None,
                                  return_min=None, return_max=None, precedence=None, associativity=None,
                                  operator_class_id=None, evidence=f["ev"])))
        par_ids = {}
        for name in names(f["tree"], []):
            d = f["par"].get(name, {})
            counter["par"] += 1
            par_ids[name] = counter["par"]
            w(row("parameter", dict(id=counter["par"], form_id=fid, name=name, conversion="NONE", error_code=None,
                                    missing_line=None, description=d.get("descr"), evidence="MANUAL")))
        node(f["tree"], fid, None, 1, par_ids)
        for code, coverage, note in f["actions"]:
            if code in ACT:
                w("INSERT INTO form_action (form_id, action_id, coverage, notes) VALUES (%d, %d, %s, %s);"
                  % (fid, ACT[code], q(coverage), q(note)))
            else:
                w("INSERT INTO form_action (form_id, action_id, coverage, notes) SELECT %d, id, %s, %s FROM action WHERE code = %s;"
                  % (fid, q(coverage), q(note), q(code)))
    pos = 0
    for k, codes in ENTRY_ERRORS.items():
        for code in codes + [x[0] for x in ERRS_COMMON]:
            assert code in ERR_CODES, code
            pos += 1
            cause = dict(DOS_ERRORS).get(int(code[1:]))
            common = dict(ERRS_COMMON).get(code)
            w(row("entry_error", dict(entry_id=entry_of[k], form_id=form_ids[k], parameter_id=None, error_code=code,
                                      operation="ADD", cause=common or "Manual message: %s. Which commands raise it is read "
                                                                          "from the meaning of the message (not tested)." % cause.lower(),
                                      verified=0, position=pos)))
    seen_e = set()
    for k in sorted(entry_of):
        if entry_of[k] in seen_e:
            continue
        seen_e.add(entry_of[k])
        pos += 1
        w(row("entry_error", dict(entry_id=entry_of[k], form_id=form_ids[k], parameter_id=None, error_code="E62", operation="ADD",
                                  cause="The DOS ROM card is not present.", verified=0, position=pos)))
    for pos, ex in enumerate(EXAMPLES, start=1):
        fk, title, code, expected, page = ex[:5]
        w(row("example", dict(entry_id=entry_of[fk], form_id=form_ids[fk], machine_id=None, position=pos, title=title,
                              description=None, code=code, expected_result=expected, verified=0,
                              source_id=ex[5] if len(ex) > 5 else SRC_DOS, page=page)))
    def step_entry(text):
        m = re.match(r"DOS (\w+)", text)
        return sub_entry.get(m.group(1)) if m else None
    # procedures
    for pn, (pcode, pname, pdescr, steps) in enumerate(PROCEDURES, start=1):
        pid = D + 4000 + pn
        w(row("procedure", dict(id=pid, code=pcode, name=pname, dialect_id=DIALECT_DOS, machine_id=None, detail="STEPS",
                                description=pdescr, verified=0, source_id=SRC_DOS, page="ch. 6")))
        for k, (kind, text, result) in enumerate(steps, start=1):
            assert k <= 4
            w(row("procedure_step", dict(procedure_id=pid, position=k, kind=kind, text=text, firmware_command_id=None,
                                         entry_id=step_entry(text) if kind == "BASIC" else None, expected_result=result)))
    w("INSERT INTO procedure_action (procedure_id, action_id, coverage, notes) SELECT %d, id, 'FULL', NULL FROM action WHERE code = 'DOS_DIRECTORY' AND 0;" % (D + 4001))
    # open questions
    for k, (text, res, nt) in enumerate(OPEN_QUESTIONS, start=1):
        w(row("open_question", dict(layer_id=L_DOS, machine_id=None, position=k, question=text, resolved=res, notes=nt)))
    for k, (nm, addr, nt) in enumerate(POINTERS, start=1):
        w(row("memory_pointer", dict(layer_id=L_DOS, area="OTHER", name=nm, kind="OTHER", address=None, size=None,
                                     byte_order=None, fixed_value=addr, points_to=nt, variable_kind_id=None, notes=None,
                                     evidence="MANUAL", operation="ADD", redefines_id=None)))
    for k, (code, title, descr, cols, rows_) in enumerate(TABLES, start=1):
        tid = D + 5000 + k
        w(row("custom_table", dict(id=tid, code=code, title=title, description=descr, layer_id=L_DOS, machine_id=None, position=k)))
        for cpos, h in enumerate(cols, start=1):
            w(row("custom_column", dict(table_id=tid, position=cpos, header=h)))
        for rpos, cells in enumerate(rows_, start=1):
            rid = tid * 100 + rpos
            w(row("custom_row", dict(id=rid, table_id=tid, position=rpos)))
            for cpos, v in enumerate(cells, start=1):
                w(row("custom_cell", dict(row_id=rid, column_position=cpos, value=v)))
    # table status of the layer
    ts = [("ERRORS", "COMPLETE", "Errors 100-137 of appendix B, same list in the Dutch manual (108, 109 and 119 are not in either).")]
    for code, status, note in ts:
        w("INSERT INTO table_status (table_kind_id, layer_id, status, notes) SELECT id, %d, %s, %s FROM table_kind WHERE code = %s;"
          % (L_DOS, q(status), q(note), q(code)))
    w("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_dos.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
