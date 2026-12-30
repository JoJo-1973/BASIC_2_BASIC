-- =====================================================================
--  BASIC 2 BASIC - Encyclopedia of 8-bit BASIC dialects
--  Database schema (SQLite 3.37 or later: STRICT tables, window
--  functions and WITH RECURSIVE)
--
--  Conventions
--  * Every table has a surrogate key "id" and, where useful, a stable,
--    readable "code" (e.g. 'C64', 'PLOT_LINE').
--  * Tables that follow the layers have layer_id + operation
--    (ADD / REPLACE / REMOVE) + redefines_id. The layer with the highest
--    "position" in the dialect wins; REMOVE hides the row.
--  * An optional machine_id = valid on all machines; when set, the row
--    applies to that machine only and overrides the general one.
--  * Booleans are INTEGER 0/1.
--  * All tables are STRICT: SQLite rejects values of the wrong type
--    (e.g. text in an INTEGER column) instead of silently converting them.
--  * "evidence" (tables whose facts can be wrong: parameters, limits,
--    allowed values, returned ranges, character codes, memory layouts):
--    MANUAL = stated by a source but not tested; TESTED = checked on the
--    machine or an emulator; INFERRED = deduced (e.g. proposed by Claude),
--    neither stated nor tested; NULL = not assessed yet. Examples, features
--    and errors use "verified" instead.
--
--  Run with:  python build_database.py   (or: sqlite3 basic2basic.db < schema.sql)
-- =====================================================================

PRAGMA foreign_keys = ON;

-- ---------------------------------------------------------------------
-- 1. MACHINES, DIALECTS, LAYERS
-- ---------------------------------------------------------------------

CREATE TABLE machine (
    id            INTEGER PRIMARY KEY,
    code          TEXT    NOT NULL UNIQUE,        -- 'C64', 'ZX_SPECTRUM_48K'
    name          TEXT    NOT NULL,
    manufacturer  TEXT,
    year          INTEGER,
    cpu           TEXT,
    -- Encoding of the characters the machine's keyboard and display use. ASCII = ASCII (7 bits);
    -- ASCII_BIT7 = ASCII with bit 7 always set on the keyboard (Apple-1: codes $80-$FF, bit 7 ignored
    -- by the display); PROPRIETARY = own encoding, no ASCII compatibility (ZX80, PETSCII, ATASCII...).
    -- NULL = not entered. Only for ASCII and ASCII_BIT7 the site shows the standard control names
    -- (table ascii_control), computed on code & $7F.
    char_encoding TEXT CHECK (char_encoding IN ('ASCII','ASCII_BIT7','PROPRIETARY')),
    -- How the behaviour of the machine can be tested (user decision 2026-12-29, decided with the chat Emulatori; it sets the ceiling of
    -- the evidence on the progress page): REAL_MACHINE, EMULATOR (a reference emulator, Rule T), BOTH, NONE (nothing: the ceiling of
    -- every fact of the machine is MANUAL). NULL = not assessed (a gap).
    test_means    TEXT CHECK (test_means IN ('REAL_MACHINE','EMULATOR','BOTH','NONE')),
    -- Basic facts of the machine for the reader of the site (NULL = not entered).
    -- video_kind: NONE no video; TELEPRINTER a printing terminal (Teletype); TERMINAL_BW a black-and-white screen
    -- (terminal, TV, LCD); TERMINAL_COLOR a colour screen. video_graphics: TEXT_ONLY or GRAPHICS (only when there is a
    -- screen). video_provided: NATIVE (in the machine) or EXPANSION (on an expansion card or a separate terminal).
    -- sound_kind: NONE, NATIVE or EXPANSION. Peripherals: table machine_peripheral.
    video_kind     TEXT CHECK (video_kind IN ('NONE','TELEPRINTER','TERMINAL_BW','TERMINAL_COLOR')),
    video_graphics TEXT CHECK (video_graphics IN ('TEXT_ONLY','GRAPHICS')),
    video_provided TEXT CHECK (video_provided IN ('NATIVE','EXPANSION')),
    sound_kind     TEXT CHECK (sound_kind IN ('NONE','NATIVE','EXPANSION')),
    -- Which keyboard the machine's key rows (key_code) describe, one short sentence for the reader, shown under the
    -- title of the keyboard panel ('Apple II / II plus ASCII keyboard (the only one with a source; the PS/2 keyboard
    -- is not documented)'). NULL = nothing to say. English, plain words.
    keyboard_description TEXT,
    notes         TEXT,
    -- Block of ids of the sources this system's rows cite, only when it is not the block of the system's own ids
    -- (e.g. a system whose rows are in block 0 but whose sources are in block 100000; NULL = the block of the id). Used by
    -- tools/refs.py and build_site.py to read '[N]' in a text.
    source_block  INTEGER CHECK (source_block IS NULL OR source_block >= 0 AND source_block % 100000 = 0),
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    CHECK (video_kind IS NOT NULL AND video_kind <> 'NONE' OR (video_graphics IS NULL AND video_provided IS NULL)),
    CHECK (video_kind IS NULL OR video_kind <> 'TELEPRINTER' OR video_graphics IS NULL OR video_graphics = 'TEXT_ONLY')
) STRICT;

-- Peripherals of a machine (cassette, disk, printer, others), each native or on an expansion card.
CREATE TABLE machine_peripheral (
    id          INTEGER PRIMARY KEY,
    machine_id  INTEGER NOT NULL REFERENCES machine(id) ON DELETE CASCADE,
    kind        TEXT    NOT NULL CHECK (kind IN ('CASSETTE','DISK','PRINTER','OTHER')),
    name        TEXT,                                 -- for OTHER (and to tell two of a kind apart): 'Joystick'
    provided    TEXT    NOT NULL CHECK (provided IN ('NATIVE','EXPANSION')),
    notes       TEXT,                                 -- short, plain words
    -- The module that provides it, when there is one (a card, a unit, an external device). The module must be
    -- installed on the same machine (trigger below).
    hardware_module_id INTEGER REFERENCES hardware_module(id),
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    CHECK (kind <> 'OTHER' OR name IS NOT NULL)
) STRICT;
CREATE UNIQUE INDEX ux_machine_peripheral ON machine_peripheral(machine_id, kind, provided, COALESCE(name, ''));

-- Hardware modules: expansion units, cards, cartridges, ROM replacements and external devices that add
-- something to a machine (a firmware, an effect on the language, a peripheral). A module is identified by what it is,
-- not by the machine: the same module can be used with several machines (machine_hardware_module). How it is
-- connected depends on the machine, so connection, port and slot are there, not here.
-- A module with no layer and no firmware is still a module (hardware id and a note).
CREATE TABLE hardware_module (
    id           INTEGER PRIMARY KEY,
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    code         TEXT    NOT NULL UNIQUE,         -- 'COMX35_EXPANSION_BOX', 'CBM_1541'
    name         TEXT    NOT NULL,
    kind         TEXT    NOT NULL CHECK (kind IN ('EXPANSION_UNIT','CARD','CARTRIDGE','ROM_REPLACEMENT','EXTERNAL_DEVICE','ROM')),
    -- ROM = the ROM of the machine itself that several machines carry unchanged (the monitor of the Apple-1 and the Replica 1):
    -- installed on each machine as BUILT_IN; its firmware has hardware_module_id and no machine_id.
    hardware_id  INTEGER CHECK (hardware_id >= 0),-- id read from the hardware (the byte $C001 of the COMX cards); NULL = none or not known
    description  TEXT,                            -- Markdown: what it is and does, a few lines
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    notes        TEXT                             -- Markdown
) STRICT;

-- The modules that can be used with a machine, and how they are connected there.
--   SLOT      in a slot of another module of the same machine (connects_to_id, mandatory)
--   PORT      in a port of the machine (port: 'user port', 'serial bus'); connects_to_id if the port is on another module
--   BUS       on a shared bus (IEC, IEEE-488)
--   BUILT_IN  part of the machine (the cassette of the COMX): no slot, no connects_to_id
-- The module that hosts it must be in the same table for the same machine (composite foreign key): insert the
-- unit before its cards.
CREATE TABLE machine_hardware_module (
    machine_id          INTEGER NOT NULL REFERENCES machine(id) ON DELETE CASCADE,
    hardware_module_id  INTEGER NOT NULL REFERENCES hardware_module(id) ON DELETE CASCADE,
    connection          TEXT    NOT NULL CHECK (connection IN ('SLOT','PORT','BUS','BUILT_IN')),
    port                TEXT,
    slot                TEXT,
    connects_to_id      INTEGER REFERENCES hardware_module(id),
    notes               TEXT,                     -- differences of this machine (for a module shared by several machines)
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    PRIMARY KEY (machine_id, hardware_module_id),
    FOREIGN KEY (machine_id, connects_to_id) REFERENCES machine_hardware_module(machine_id, hardware_module_id),
    CHECK (connects_to_id IS NULL OR connects_to_id <> hardware_module_id),
    CHECK (connection <> 'SLOT' OR connects_to_id IS NOT NULL),
    CHECK (connection <> 'BUILT_IN' OR (connects_to_id IS NULL AND slot IS NULL AND port IS NULL))
) STRICT;

CREATE TRIGGER tr_peripheral_module_ins BEFORE INSERT ON machine_peripheral
WHEN NEW.hardware_module_id IS NOT NULL AND NOT EXISTS (
        SELECT 1 FROM machine_hardware_module m
        WHERE m.machine_id = NEW.machine_id AND m.hardware_module_id = NEW.hardware_module_id)
BEGIN SELECT RAISE(ABORT, 'machine_peripheral: the module is not installed on this machine (machine_hardware_module)'); END;
CREATE TRIGGER tr_peripheral_module_upd BEFORE UPDATE OF machine_id, hardware_module_id ON machine_peripheral
WHEN NEW.hardware_module_id IS NOT NULL AND NOT EXISTS (
        SELECT 1 FROM machine_hardware_module m
        WHERE m.machine_id = NEW.machine_id AND m.hardware_module_id = NEW.hardware_module_id)
BEGIN SELECT RAISE(ABORT, 'machine_peripheral: the module is not installed on this machine (machine_hardware_module)'); END;

CREATE TABLE dialect (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,          -- 'CBM_BASIC_2.0', 'SIMONS_BASIC'
    name        TEXT    NOT NULL,
    version     TEXT,
    author      TEXT,                                 -- DEPRECATED (user decision 2026-12-27): the parties come from the genealogy node (v_dialect_party); the column goes when v_dialect_party_gap is empty
    year        INTEGER,
    description TEXT,                             -- 1-2 English sentences ending with a full stop: what, machine, year, what distinguishes it (header of the dialect page)
    notes       TEXT,                             -- informative notes (shown as Notes), never work notes
    source_block INTEGER CHECK (source_block IS NULL OR source_block >= 0 AND source_block % 100000 = 0)   -- as machine.source_block
) STRICT;

CREATE TABLE machine_dialect (
    machine_id  INTEGER NOT NULL REFERENCES machine(id) ON DELETE CASCADE,
    dialect_id  INTEGER NOT NULL REFERENCES dialect(id) ON DELETE CASCADE,
    medium      TEXT    NOT NULL DEFAULT 'ROM'
                CHECK (medium IN ('ROM','CARTRIDGE','DISK','TAPE','OTHER')),
    is_default  INTEGER NOT NULL DEFAULT 0 CHECK (is_default IN (0,1)),
    notes       TEXT,
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    PRIMARY KEY (machine_id, dialect_id)
) STRICT;

CREATE TABLE layer (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,          -- 'BASIC_1.0_core', 'Simons_BASIC_layer'
    name        TEXT    NOT NULL,
    kind        TEXT    NOT NULL CHECK (kind IN ('CORE','LAYER')),
    author      TEXT,                                 -- DEPRECATED (user decision 2026-12-27): use layer_party; the column goes when v_layer_party_gap is empty
    year        INTEGER,
    -- The module whose effect on the language this layer is (DOS of a drive, 80-column card...); NULL = not a
    -- module's. A module can have no layer (a printer that adds no statement) and a layer can have no module.
    hardware_module_id INTEGER REFERENCES hardware_module(id),
    -- How the site names a control code of this layer that has no name in the source (user decision 2026-12-27, closed list:
    -- a new convention is a decision, then a new value). ASCII_ABBREVIATION = the standard ASCII abbreviation (EOT, DC1);
    -- CONTROL_LETTER = codes 1-26 shown as CTRL + A..Z (Commodore); NONE = 'unnamed'. NULL = not stated: it behaves as
    -- ASCII_ABBREVIATION on machines with an ASCII encoding, as NONE otherwise. For a dialect the value of the topmost layer of
    -- its stack that states one holds.
    control_name_fallback TEXT CHECK (control_name_fallback IN ('ASCII_ABBREVIATION','CONTROL_LETTER','NONE')),
    notes       TEXT,
    -- What a layer row states (year, kind, note) is a fact about an edition of the BASIC (user decision 2026-12-29).
    -- NULL = not assessed (the panel shows the gap "missing"). Source: fact_source ('layer', id).
    evidence    TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified    INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1))   -- 0 = to be verified; only the user sets 1
) STRICT;

-- A dialect is an ordered stack of layers (position 1 = core). A dialect is a family, not a combination of modules:
-- it lists the layers of every module it can use. presence: REQUIRED = always part of the dialect; OPTIONAL = it
-- holds only if the module (layer.hardware_module_id) is installed. The core is always REQUIRED. A layer
-- that is OPTIONAL should only ADD; if it replaces or removes something (v_dialect_conditional_item) the site shows
-- both behaviours.
CREATE TABLE dialect_layer (
    dialect_id  INTEGER NOT NULL REFERENCES dialect(id) ON DELETE CASCADE,
    layer_id    INTEGER NOT NULL REFERENCES layer(id),
    position    INTEGER NOT NULL CHECK (position >= 1),
    presence    TEXT    NOT NULL DEFAULT 'REQUIRED' CHECK (presence IN ('REQUIRED','OPTIONAL')),
    PRIMARY KEY (dialect_id, layer_id),
    UNIQUE (dialect_id, position)
) STRICT;

CREATE TRIGGER tr_dialect_layer_core_ins BEFORE INSERT ON dialect_layer
WHEN NEW.presence <> 'REQUIRED' AND (SELECT kind FROM layer WHERE id = NEW.layer_id) = 'CORE'
BEGIN SELECT RAISE(ABORT, 'dialect_layer: a CORE layer is always REQUIRED'); END;
CREATE TRIGGER tr_dialect_layer_core_upd BEFORE UPDATE OF presence, layer_id ON dialect_layer
WHEN NEW.presence <> 'REQUIRED' AND (SELECT kind FROM layer WHERE id = NEW.layer_id) = 'CORE'
BEGIN SELECT RAISE(ABORT, 'dialect_layer: a CORE layer is always REQUIRED'); END;

-- Dependencies between layers (an OPTIONAL layer that needs another one, or that makes another obsolete).
--   REQUIRES    layer_id works only if other_layer_id is present (DOS, 80 columns, printer REQUIRE the box)
--   SUPERSEDES  layer_id replaces other_layer_id where they overlap (Superboard: the ROM of the box and the BASIC ROM)
-- A dependency on a version of the other layer goes in notes. The stack stays ordered by dialect_layer.position:
-- the relation documents it and the site uses it to warn. CONFLICTS is not here until a real case comes up.
CREATE TABLE layer_relation (
    layer_id        INTEGER NOT NULL REFERENCES layer(id) ON DELETE CASCADE,
    other_layer_id  INTEGER NOT NULL REFERENCES layer(id) ON DELETE CASCADE,
    kind            TEXT    NOT NULL CHECK (kind IN ('REQUIRES','SUPERSEDES')),
    notes           TEXT,                         -- Markdown
    PRIMARY KEY (layer_id, other_layer_id, kind),
    CHECK (layer_id <> other_layer_id)
) STRICT;

-- Dialect features that are not keywords
-- (significant characters in names, line number range, ...).
-- Features: a fixed catalogue of questions (feature_kind, grouped in
-- feature_section) that every dialect answers; the answers (feature) follow
-- the layers. A dialect with no answer for a kind shows it as missing.
CREATE TABLE feature_section (
    id        INTEGER PRIMARY KEY,
    code      TEXT    NOT NULL UNIQUE,            -- 'TRUTH_VALUES'
    name      TEXT    NOT NULL,
    position  INTEGER NOT NULL
) STRICT;

CREATE TABLE feature_kind (
    id           INTEGER PRIMARY KEY,
    code         TEXT    NOT NULL UNIQUE,         -- 'TRUE_VALUE'
    section_id   INTEGER NOT NULL REFERENCES feature_section(id),
    position     INTEGER NOT NULL,                -- order inside the section
    name         TEXT    NOT NULL,                -- the question, e.g. 'Multiple statements per line'
    answers      TEXT,                            -- typical answers, e.g. 'No / Yes'
    description  TEXT,
    -- FREE = the value of a feature of this kind is free text or a number (TAB_ZONE_WIDTH, LINE_NUMBERS...);
    -- LIST = the value is the code of a row of feature_value of this kind (the same concept is written once, the site
    -- shows its text). The feature rows that break it are listed by v_feature_value_problem. User decision 2026-12-27.
    -- MULTI = like LIST, but several mechanisms can hold together in one layer (TYPE_DECLARATION: initial letter and suffix):
    -- one feature row per code. Rows that break it: v_feature_multi_problem. User decision 2026-12-27.
    value_mode   TEXT    NOT NULL DEFAULT 'FREE' CHECK (value_mode IN ('FREE','LIST','MULTI'))
) STRICT;

-- Closed list of the values of a feature kind with value_mode LIST: code (stored in feature.value) and the short English
-- text the site shows. A new value is added here (owner of the schema, on request of the system chats), never invented in
-- a generator.
CREATE TABLE feature_value (
    id               INTEGER PRIMARY KEY,
    feature_kind_id  INTEGER NOT NULL REFERENCES feature_kind(id) ON DELETE CASCADE,
    code             TEXT    NOT NULL,                -- 'NONZERO', 'COMPARISON_ONLY'
    text             TEXT    NOT NULL,                -- 'Any number: true when not 0'
    notes            TEXT,
    UNIQUE (feature_kind_id, code)
) STRICT;

CREATE TABLE feature (
    id               INTEGER PRIMARY KEY,
    layer_id         INTEGER NOT NULL REFERENCES layer(id),
    feature_kind_id  INTEGER NOT NULL REFERENCES feature_kind(id),
    value            TEXT    NOT NULL,
    -- 0 = not verified (Claude was not sure of the answer), 1 = verified
    evidence         TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the value is known (NULL = not assessed)
    verified         INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),
    operation        TEXT    NOT NULL DEFAULT 'ADD'
                     CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id     INTEGER REFERENCES feature(id),
    notes            TEXT,
    UNIQUE (layer_id, feature_kind_id, value)      -- one row per value; more than one row only for value_mode MULTI
) STRICT;

-- ---------------------------------------------------------------------
-- 2. SOURCES
-- ---------------------------------------------------------------------

CREATE TABLE source (
    id          INTEGER PRIMARY KEY,
    title       TEXT    NOT NULL,
    author      TEXT,
    publisher   TEXT,
    year        INTEGER,
    -- Closed list (user decision 2026-12-27), mandatory since 2026-12-28 (every source states its kind). A new kind is a decision.
    kind        TEXT    NOT NULL CHECK (kind IN ('MANUAL','BOOK','MAGAZINE','WEB','IMAGE','LISTING','OTHER')),
    url         TEXT,
    notes       TEXT
) STRICT;

-- ---------------------------------------------------------------------
-- 3. DATA TYPES
-- ---------------------------------------------------------------------

-- Families shared by all dialects (they do not follow the layers).
CREATE TABLE type_class (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,          -- NUMERIC, INTEGER, REAL, STRING, BOOLEAN, ANY
    description TEXT
) STRICT;

-- The nine standard types shared by every dialect (user specification of 2026-12-14). Nominal widths only: the real width
-- of a dialect's type is data_type.bytes. A 40-bit floating point (Applesoft, Commodore, Spectrum) is SINGLE; BOOLEAN and
-- CHAR exist for completeness (dialects emulate them with INTEGER); LONGLONG has no 8-bit dialect for now.
CREATE TABLE standard_type (
    id             INTEGER PRIMARY KEY,
    code           TEXT    NOT NULL UNIQUE,       -- 'INTEGER', 'SINGLE', 'STRING_DYNAMIC'
    name           TEXT    NOT NULL,
    family         TEXT    NOT NULL CHECK (family IN ('NUMERIC','STRING')),
    bits           INTEGER CHECK (bits > 0),      -- NULL for strings
    mantissa_bits  INTEGER CHECK (mantissa_bits > 0),   -- floating point only
    description    TEXT
) STRICT;

-- Concrete types of a dialect (they follow the layers).
CREATE TABLE data_type (
    id             INTEGER PRIMARY KEY,
    layer_id       INTEGER NOT NULL REFERENCES layer(id),
    code           TEXT    NOT NULL,              -- 'FLOAT5', 'INT16', 'STRING'
    name           TEXT    NOT NULL,
    suffix         TEXT,                          -- '%', '$', '!', '#', NULL
    type_class_id  INTEGER NOT NULL REFERENCES type_class(id),
    minimum        REAL,
    maximum        REAL,
    max_length     INTEGER,                       -- for strings
    precision      TEXT,                          -- '9 digits', ...
    bytes          INTEGER,
    operation      TEXT    NOT NULL DEFAULT 'ADD'
                   CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id   INTEGER REFERENCES data_type(id),
    notes          TEXT,
    -- Formal model (2026-12-14). standard_type_id NULL = no standard type corresponds (to be decided with the user).
    standard_type_id INTEGER REFERENCES standard_type(id),
    -- Signedness as the BASIC dialect uses it (internally the integer types are unsigned): NULL = not assessed; only the
    -- user marks it verified.
    is_signed      INTEGER CHECK (is_signed IN (0,1)),
    signed_evidence TEXT   CHECK (signed_evidence IN ('MANUAL','TESTED','INFERRED')),
    signed_verified INTEGER NOT NULL DEFAULT 0 CHECK (signed_verified IN (0,1)),   -- verified of the sign alone (the type has its own verified); only the user sets 1
    -- Floating point: bits of the mantissa (23 for SINGLE, 52 for DOUBLE), a second width when the program can choose at
    -- initialization (17-bit mantissa), or decimal digits of the mantissa (decimal floating point).
    mantissa_bits  INTEGER CHECK (mantissa_bits > 0),
    mantissa_bits_alt INTEGER CHECK (mantissa_bits_alt > 0),
    mantissa_digits INTEGER CHECK (mantissa_digits > 0),
    -- Exponent of floating-point types: bits of a binary exponent, or decimal digits of a decimal exponent (FX-700P: 2).
    exponent_bits   INTEGER CHECK (exponent_bits > 0),
    exponent_digits INTEGER CHECK (exponent_digits > 0),
    -- Range of the exponent (e.g. -99..99 in the FX-700P, -128..127): the owners enter what the source says.
    exponent_min    INTEGER,
    exponent_max    INTEGER,
    -- Numeric types: 1 = the value is stored in BCD (decimal digits), 0 = binary. NULL = not assessed. Strings: NULL.
    is_bcd         INTEGER CHECK (is_bcd IN (0,1)),
    -- Real (non-integer) types: FIXED = fixed point, FLOATING = floating point. NULL for integers and strings.
    point_kind     TEXT    CHECK (point_kind IN ('FIXED','FLOATING')),
    -- Which variables of the dialect have this type (decided 2026-12-21 after the owners' answers on v_data_type_variable_gap):
    --   SCALAR_AND_INDEXED  scalar variables, and indexed ones when the layer has arrays (default)
    --   SCALAR_ONLY         no arrays of this type (strings of the ZX80 and the Apple I, the exclusive string $ of the FX-700P)
    --   NONE                no variable has this type: a type of values only (Dartmouth LONG: line numbers above 65535)
    -- The view v_data_type_variable_gap lists only what the declaration does not explain; v_data_type_variable_problem
    -- must be empty (a variable kind that the declaration excludes).
    variable_use   TEXT    NOT NULL DEFAULT 'SCALAR_AND_INDEXED' CHECK (variable_use IN ('SCALAR_AND_INDEXED','SCALAR_ONLY','NONE')),
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (layer_id, code)
) STRICT;

-- Variable types of a dialect (they follow the layers). They differ by
-- naming rule, number of dimensions and memory representation
-- (e.g. ZX80: numeric, string, numeric array, loop control variable).
CREATE TABLE variable_kind (
    id             INTEGER PRIMARY KEY,
    layer_id       INTEGER NOT NULL REFERENCES layer(id),
    code           TEXT    NOT NULL,              -- 'NUMERIC', 'STRING', 'NUMERIC_ARRAY'
    name           TEXT    NOT NULL,
    data_type_id   INTEGER NOT NULL REFERENCES data_type(id),   -- type of the value / elements
    dimensions     INTEGER NOT NULL DEFAULT 0 CHECK (dimensions >= 0),  -- 0 = scalar; arrays: the MAXIMUM number of dimensions
    name_rule      TEXT,                          -- naming rule, in words
    name_pattern   TEXT,                          -- optional regular expression for the name
    -- Name length, without the type suffix ($, %...). Some dialects accept names
    -- of any length but only the first characters count (significant_chars);
    -- others count every character but limit the length (max_name_length).
    -- 0 = no limit / all characters count; NULL = not entered.
    max_name_length   INTEGER CHECK (max_name_length >= 0),
    significant_chars INTEGER CHECK (significant_chars >= 0),
    examples       TEXT,                          -- 'A, PIPPO24'
    notes          TEXT,
    operation      TEXT    NOT NULL DEFAULT 'ADD'
                   CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id   INTEGER REFERENCES variable_kind(id),
    -- GENERAL = ordinary variable; LOOP_CONTROL = control variable of the FOR loops; FORMAL_PARAMETER = formal parameter in the
    -- definition of a function or procedure (DEF FN X(A,B)); USER_FUNCTION = the name of a function defined by DEF FN
    -- (FNA); OTHER is NOT VALID (user, 2026-12-19): kept in the CHECK only until the owners have replaced it, list
    -- v_variable_kind_role_problem; OTHER = another specialized kind.
    role           TEXT    NOT NULL DEFAULT 'GENERAL' CHECK (role IN ('GENERAL','LOOP_CONTROL','FORMAL_PARAMETER','USER_FUNCTION','OTHER')),
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (layer_id, code)
) STRICT;

-- How a program changes the type of the variables (DEFINT, DEFSNG, DEFDBL, DEFLNG, DEFSTR ...). Three ways fix the type of a
-- variable, in this order: the suffix of the name (data_type.suffix), a declaration by initial letter (this table), the
-- default of the dialect (feature DEFAULT_NUMERIC_TYPE). The statements stay normal entries; each row says which entry
-- declares which data type, and how. The rows follow the entries (and so the layers): see v_dialect_type_declaration.
-- selection (what the argument of the statement selects):
--   LETTER_RANGE         a list of letters or ranges: DEFINT A-C,X
--   UP_TO_LETTER         a single letter: from A up to it (COMX-35: DEFINT X means A..X)
--   ALL_LETTERS          no argument: every letter
--   ALL_OR_UP_TO_LETTER  both: without argument every letter (and this also turns the variables back to the default), with a
--                        letter A up to it
-- A dialect without declarations has no rows.
CREATE TABLE type_declaration (
    id              INTEGER PRIMARY KEY,
    entry_id        INTEGER NOT NULL UNIQUE REFERENCES entry(id) ON DELETE CASCADE,
    data_type_id    INTEGER NOT NULL REFERENCES data_type(id),      -- the type the statement gives to the variables
    selection       TEXT    NOT NULL CHECK (selection IN ('LETTER_RANGE','UP_TO_LETTER','ALL_LETTERS','ALL_OR_UP_TO_LETTER')),
    reset_by        TEXT,                                           -- what puts the declarations back: 'NEW', 'CLEAR, RUN', ...
    must_end_line   INTEGER NOT NULL DEFAULT 0 CHECK (must_end_line IN (0,1)),   -- nothing may follow it on the line
    notes           TEXT,
    evidence        TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1))   -- 0 = to be verified; only the user sets 1
) STRICT;

-- Variables in memory: the fields of each variable type, in order.
CREATE TABLE variable_layout_field (
    id                INTEGER PRIMARY KEY,
    variable_kind_id  INTEGER NOT NULL REFERENCES variable_kind(id) ON DELETE CASCADE,
    -- a variable type can be stored in more than one way (ZX80 numeric variable:
    -- one-character name or longer name): one layout per way
    layout            INTEGER NOT NULL DEFAULT 1,
    layout_name       TEXT,
    position          INTEGER NOT NULL,
    name              TEXT    NOT NULL,
    offset            INTEGER,                        -- bytes from the start (NULL = variable)
    size              INTEGER,                        -- bytes (NULL = variable)
    byte_order        TEXT    CHECK (byte_order IN ('BIG','LITTLE')),
    description       TEXT,
    evidence          TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (variable_kind_id, layout, position)
) STRICT;

-- What comes before and after the program and the variables area in memory.
-- '' = nothing; NULL = not entered.
CREATE TABLE memory_area (
    id            INTEGER PRIMARY KEY,
    layer_id      INTEGER NOT NULL REFERENCES layer(id),
    area          TEXT    NOT NULL CHECK (area IN ('PROGRAM','VARIABLES')),
    prologue      TEXT,
    epilogue      TEXT,
    notes         TEXT,
    evidence      TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    operation     TEXT    NOT NULL DEFAULT 'ADD'
                  CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id  INTEGER REFERENCES memory_area(id),
    UNIQUE (layer_id, area)
) STRICT;

-- Pointers and boundaries of the memory areas: where the program text starts and ends, where each
-- variables area starts and ends, current-line and edit pointers, stacks. Two cases:
--   - a pointer kept in memory (a system variable): `address` = where it lives, `size` and `byte_order` = how it is
--     read; `points_to` says what it holds (an address, a line number...);
--   - a fixed boundary (no pointer): `fixed_value` = the address itself, `address` NULL.
-- `variable_kind_id` links a pointer to the area of one type of variable (numeric, string, array, function).
CREATE TABLE memory_pointer (
    id               INTEGER PRIMARY KEY,
    layer_id         INTEGER NOT NULL REFERENCES layer(id),
    area             TEXT    NOT NULL CHECK (area IN ('PROGRAM','VARIABLES','OTHER')),
    name             TEXT    NOT NULL,                -- 'VARS', 'E_LINE', 'TXTTAB'
    kind             TEXT    NOT NULL CHECK (kind IN ('START','END','CURRENT','LIMIT','OTHER')),
    address          INTEGER,                         -- where the pointer is stored
    size             INTEGER CHECK (size > 0),        -- bytes (or nibbles on a 4-bit machine: say so in notes)
    byte_order       TEXT    CHECK (byte_order IN ('BIG','LITTLE')),
    fixed_value      INTEGER,                         -- a boundary that is a constant address
    points_to        TEXT,                            -- what it holds / what it marks (Markdown)
    variable_kind_id INTEGER REFERENCES variable_kind(id),
    notes            TEXT,
    evidence         TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    operation        TEXT    NOT NULL DEFAULT 'ADD'
                     CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id     INTEGER REFERENCES memory_pointer(id),
    CHECK (address IS NULL OR fixed_value IS NULL),
    CHECK (address IS NULL OR size IS NOT NULL),
    UNIQUE (layer_id, area, name)
) STRICT;

-- ---------------------------------------------------------------------
-- 4. LEXICAL LEVEL: KEYWORDS, TOKENS, ABBREVIATIONS
-- ---------------------------------------------------------------------

CREATE TABLE keyword (
    id            INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    layer_id      INTEGER NOT NULL REFERENCES layer(id),
    text          TEXT    NOT NULL COLLATE NOCASE,   -- 'PRINT', 'GO TO', 'TO'
    operation     TEXT    NOT NULL DEFAULT 'ADD'
                  CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id  INTEGER REFERENCES keyword(id),
    notes         TEXT,
    UNIQUE (layer_id, text)
) STRICT;

-- Byte sequence in hexadecimal: '99' or 'FE02' (2-byte token).
-- A keyword can have several tokens on the same machine, one per context
-- (Apple I BASIC: "=" has one token for a numeric comparison, one for a string
-- comparison, one in FOR, ...); `context` says where each one is used, in a few
-- words. syntax_node.token_id can say which token a KEYWORD node uses.
-- Detokenizing stays possible: within one layer, a machine (or the general
-- tokens) cannot give the same hex value to two tokens (trigger below).
CREATE TABLE token (
    id          INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    keyword_id  INTEGER NOT NULL REFERENCES keyword(id) ON DELETE CASCADE,
    machine_id  INTEGER REFERENCES machine(id),
    hex_value   TEXT    NOT NULL
                CHECK (length(hex_value) % 2 = 0
                       AND hex_value NOT GLOB '*[^0-9A-F]*'),
    context     TEXT,                             -- 'first item a string'; NULL = the only token
    notes       TEXT
) STRICT;
CREATE UNIQUE INDEX ux_token_context ON token(keyword_id, COALESCE(machine_id, 0), COALESCE(context, ''));
CREATE TRIGGER tr_token_unique_value BEFORE INSERT ON token
WHEN EXISTS (SELECT 1 FROM token t
             JOIN keyword k2 ON k2.id = t.keyword_id
             JOIN keyword k1 ON k1.id = NEW.keyword_id
             WHERE k2.layer_id = k1.layer_id AND t.hex_value = NEW.hex_value
               AND t.machine_id IS NEW.machine_id)
BEGIN
    SELECT RAISE(ABORT, 'token: the same hex value is already used in this layer on this machine');
END;

-- What the user can type in place of a keyword (a keyword has only one token per value, so these are not tokens):
--   ABBREVIATION           a shortened spelling (PR for PRINT), also the key notation of the machines: P{SHIFT}R, P{CBM}R, ...
--   SYMBOL                 one character typed instead of the keyword ('!' for REM, '?' for PRINT)
--   ALTERNATIVE_SPELLING   a second complete spelling, accepted on input and shown in the canonical form
CREATE TABLE abbreviation (
    id          INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    keyword_id  INTEGER NOT NULL REFERENCES keyword(id) ON DELETE CASCADE,
    machine_id  INTEGER REFERENCES machine(id),
    text        TEXT    NOT NULL,
    kind        TEXT    NOT NULL DEFAULT 'ABBREVIATION'
                CHECK (kind IN ('ABBREVIATION','SYMBOL','ALTERNATIVE_SPELLING')),
    notes       TEXT
) STRICT;

-- Markers that the tokenizer writes in the program text and that are not keywords (string delimiters, the marker of a
-- variable or of a number, an address, ...). They share the byte values with the tokens of the keywords: within one
-- layer and machine a value is either a keyword token or an internal token (triggers). Like keywords they follow the
-- layers (operation, redefines_id; view v_dialect_internal_token).
CREATE TABLE internal_token (
    id            INTEGER PRIMARY KEY,
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    layer_id      INTEGER NOT NULL REFERENCES layer(id),
    machine_id    INTEGER REFERENCES machine(id),
    hex_value     TEXT    NOT NULL
                  CHECK (length(hex_value) % 2 = 0 AND hex_value NOT GLOB '*[^0-9A-F]*'),
    name          TEXT    NOT NULL,                   -- 'String delimiter'
    role          TEXT    NOT NULL
                  CHECK (role IN ('STRING_DELIMITER','VARIABLE','NUMBER','ADDRESS','LINE_REFERENCE','MARKER','OTHER')),
    payload       TEXT,                               -- what follows it in the line: '4 hexadecimal digits', 'the name, then $CE'
    notes         TEXT,
    evidence      TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    operation     TEXT    NOT NULL DEFAULT 'ADD' CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id  INTEGER REFERENCES internal_token(id)
) STRICT;
CREATE UNIQUE INDEX ux_internal_token ON internal_token(layer_id, COALESCE(machine_id, 0), hex_value);

CREATE TRIGGER tr_internal_token_not_keyword BEFORE INSERT ON internal_token
WHEN EXISTS (SELECT 1 FROM token t JOIN keyword k ON k.id = t.keyword_id
             WHERE k.layer_id = NEW.layer_id AND t.hex_value = NEW.hex_value AND t.machine_id IS NEW.machine_id)
BEGIN
    SELECT RAISE(ABORT, 'internal_token: the same hex value is a keyword token in this layer on this machine');
END;

CREATE TRIGGER tr_token_not_internal BEFORE INSERT ON token
WHEN EXISTS (SELECT 1 FROM internal_token i JOIN keyword k ON k.id = NEW.keyword_id
             WHERE i.layer_id = k.layer_id AND i.hex_value = NEW.hex_value AND i.machine_id IS NEW.machine_id)
BEGIN
    SELECT RAISE(ABORT, 'token: the same hex value is an internal token in this layer on this machine');
END;

-- ---------------------------------------------------------------------
-- 5. AUXILIARY TABLES (colors, errors, character sets, ...)
-- ---------------------------------------------------------------------

-- Catalogue of the tables that always exist for every dialect (DIALECT
-- scope: on the layers) or machine (MACHINE scope), even when not defined
-- for a particular combination (see table_status).
CREATE TABLE table_kind (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,          -- 'COLORS', 'ERRORS', 'GLYPHS', ...
    name        TEXT    NOT NULL,
    scope       TEXT    NOT NULL CHECK (scope IN ('DIALECT','MACHINE')),
    position    INTEGER NOT NULL DEFAULT 1,       -- display order
    description TEXT,
    -- 1 = optional table: a dialect or machine without rows is not a gap (the generic check of the tables skips it, the
    -- site shows it only when it exists). User decision 2026-12-17: DEVICE_CODES; the Color, Musical notes tables of the
    -- approved mockup too.
    is_optional INTEGER NOT NULL DEFAULT 0 CHECK (is_optional IN (0,1))
) STRICT;

-- State of each table for a layer (DIALECT scope) or a machine (MACHINE scope):
--  NOT_APPLICABLE  the table does not exist there (e.g. ZX80: no colors)
--  TO_DO           not entered yet
--  PARTIAL / COMPLETE
-- notes: remarks valid for the whole table (e.g. the C64 frequency formula).
CREATE TABLE table_status (
    id             INTEGER PRIMARY KEY,
    table_kind_id  INTEGER NOT NULL REFERENCES table_kind(id),
    layer_id       INTEGER REFERENCES layer(id),
    machine_id     INTEGER REFERENCES machine(id),
    status         TEXT    NOT NULL CHECK (status IN ('NOT_APPLICABLE','TO_DO','PARTIAL','COMPLETE')),
    notes          TEXT,
    CHECK ((layer_id IS NULL) <> (machine_id IS NULL))
) STRICT;
CREATE UNIQUE INDEX ux_table_status_layer   ON table_status(table_kind_id, layer_id)   WHERE layer_id IS NOT NULL;
CREATE UNIQUE INDEX ux_table_status_machine ON table_status(table_kind_id, machine_id) WHERE machine_id IS NOT NULL;

-- Errors and warnings printed by the system. Two owners, exactly one: a dialect layer (layer_id: the errors of the
-- language and those a layer adds with a statement of its own; DIALECT scope, follows the layers) or a firmware
-- (firmware_id: the messages of a monitor, an executive, a card routine reached with CALL, a program without a BASIC
-- statement; D-0321, D-0324). The rule: a message sits where the ROM prints it. Firmware errors are not found by
-- v_dialect_error, entry_error or error_rule (they join on layer_id); the site shows them in the firmware section.
--  severity   ERROR = stops the program; WARNING = printed by the system, the program goes on (D-0318). BREAK is an
--             ordinary ERROR (user, 2026-12-21).
--  behaviour  only WARNING, mandatory there: ONCE (printed once: EXTRA IGNORED), REPEATS (repeated until the cause is
--             solved, the program goes on: REDO FROM START), ESCALATES (if the cause is not solved it ends in an
--             error: the COMX printer card; escalates_to_error_id names that error, same owner).
--  trappable  three values (user, 2026-12-21, D-0318): 1 = the program can trap the error; 0 = the dialect (firmware)
--             HAS a trapping mechanism and the error escapes it (REDO FROM START, INVALID PARAMETER of USB AIBO X:
--             examples, not a closed list); NULL = not applicable (it has no mechanism: "No statement traps errors."
--             in the notes of the table ERRORS). BREAK follows the dialect. Default 1 is kept for the old rows: the
--             owners of dialects without a mechanism write NULL; a WARNING has NULL (nothing to trap).
CREATE TABLE error (
    id            INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    layer_id      INTEGER REFERENCES layer(id),
    firmware_id   INTEGER REFERENCES firmware(id) ON DELETE CASCADE,
    code          TEXT    NOT NULL,               -- stable key: 'ILLEGAL_QUANTITY'
    number        INTEGER,                        -- error number, if any
    message       TEXT    NOT NULL,               -- text shown: 'ILLEGAL QUANTITY'
    operation     TEXT    NOT NULL DEFAULT 'ADD'
                  CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id  INTEGER REFERENCES error(id),
    description   TEXT,
    severity      TEXT    NOT NULL DEFAULT 'ERROR' CHECK (severity IN ('ERROR','WARNING')),
    behaviour     TEXT    CHECK (behaviour IN ('ONCE','REPEATS','ESCALATES')),
    escalates_to_error_id INTEGER REFERENCES error(id),
    trappable     INTEGER DEFAULT 1 CHECK (trappable IS NULL OR trappable IN (0,1)),
    UNIQUE (layer_id, code),
    UNIQUE (firmware_id, code),
    UNIQUE (id, firmware_id),                     -- so that firmware_error_command can check the same firmware
    CHECK ((layer_id IS NULL) <> (firmware_id IS NULL)),
    CHECK (firmware_id IS NULL OR (operation = 'ADD' AND redefines_id IS NULL)),
    CHECK ((severity = 'WARNING') = (behaviour IS NOT NULL)),
    CHECK ((behaviour = 'ESCALATES') = (escalates_to_error_id IS NOT NULL))
) STRICT;

-- The commands of a firmware that raise a firmware error ("Raised by" in the firmware section of the machine page).
-- Error and command have the same firmware (composite foreign keys). The accesses that end in the error point to it
-- with firmware_access.error_id.
CREATE TABLE firmware_error_command (
    error_id             INTEGER NOT NULL,
    firmware_id          INTEGER NOT NULL,
    firmware_command_id  INTEGER NOT NULL,
    notes                TEXT,                    -- Markdown: when the command gives it (only what the error row does not say)
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    PRIMARY KEY (error_id, firmware_command_id),
    FOREIGN KEY (error_id, firmware_id) REFERENCES error(id, firmware_id) ON DELETE CASCADE,
    FOREIGN KEY (firmware_command_id, firmware_id) REFERENCES firmware_command(id, firmware_id) ON DELETE CASCADE
) STRICT;

-- Character codes (DIALECT scope, they follow the layers): what each code
-- means for the BASIC (ASCII, PETSCII, ATASCII, the ZX80 set, ...). An
-- extension can give a meaning to control codes (Simons' BASIC, Super
-- Expander); mode distinguishes codes that change with the video mode
-- (C128: 40/80 columns; NULL = all modes).
--  PRINTABLE  prints the screen code screen_code
--  CONTROL    performs action (clear screen, color, cursor, ...)
--  TOKEN      prints the keyword whose token has this code
--  UNUSED     no meaning; screen_code = what is printed, if anything (ZX80: '?')
-- Closed list of the modes of a dialect or of a system in which a character code behaves differently. kind: STATE =
-- entered by printing a code (Commodore quote and insert, the character after ESC, the parameter bytes of a control
-- code); DISPLAY = selected by the user or by the video setting (40 / 80 columns of the C128 and of the COMX-35).
CREATE TABLE character_mode (
    id            INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    layer_id      INTEGER REFERENCES layer(id),
    firmware_id   INTEGER REFERENCES firmware(id),
    code          TEXT    NOT NULL,                   -- 'NORMAL', 'QUOTE', 'INSERT', 'COLUMNS_40', 'COLUMNS_80'
    name          TEXT    NOT NULL,
    kind          TEXT    NOT NULL CHECK (kind IN ('STATE','DISPLAY')),
    description   TEXT,
    CHECK ((layer_id IS NULL) <> (firmware_id IS NULL))
) STRICT;
CREATE UNIQUE INDEX ux_character_mode_layer ON character_mode(layer_id, code) WHERE layer_id IS NOT NULL;
CREATE UNIQUE INDEX ux_character_mode_fw    ON character_mode(firmware_id, code) WHERE firmware_id IS NOT NULL;

CREATE TABLE character_code (
    id            INTEGER PRIMARY KEY,
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    -- WHO gives the code its meaning (user decision 2026-12-20): the BASIC (a dialect: layer_id) or the system, i.e.
    -- Kernal, monitor, terminal hardware (a firmware: firmware_id). Exactly one of the two.
    layer_id      INTEGER REFERENCES layer(id),
    firmware_id   INTEGER REFERENCES firmware(id),
    code          INTEGER NOT NULL CHECK (code >= 0),
    -- State in which the row holds (quote, insert, 40/80 columns...): a row of character_mode; NULL = always.
    -- `mode` is the OLD free text, deprecated: it must stay NULL (comx35 still writes mode=None; removed afterwards).
    mode          TEXT CHECK (mode IS NULL),
    mode_id       INTEGER REFERENCES character_mode(id),
    -- Base role: PRINTABLE (prints a glyph), CONTROL (does something: action), UNUSED (no representation: what
    -- printing it does is unused_behaviour). TOKEN is the OLD value (deprecated: PRINTABLE + is_token = 1;
    -- view v_character_code_legacy lists the rows to migrate).
    kind          TEXT    NOT NULL CHECK (kind IN ('PRINTABLE','CONTROL','TOKEN','UNUSED')),
    -- Additional role: the code stands for a keyword of the language and printing it prints the keyword.
    is_token      INTEGER NOT NULL DEFAULT 0 CHECK (is_token IN (0,1)),
    keyword_id    INTEGER REFERENCES keyword(id),     -- the keyword of a token
    -- UNUSED only: DEFAULT_GLYPH = the machine prints a default glyph (screen_code says which), NOTHING = prints
    -- nothing, not even a blank, OTHER = see notes.
    unused_behaviour TEXT CHECK (unused_behaviour IN ('DEFAULT_GLYPH','NOTHING','OTHER')),
    screen_code   INTEGER,                            -- code written in the screen map (table screen_code)
    -- Intrinsic attributes: table code_attribute (closed list attribute_kind).
    action        TEXT,                               -- for CONTROL
    -- Names of a control code (user decision 2026-12-27, rule A53 of the site). `name` = the SHORT designation as the source
    -- writes it (PETSCII: WHT, CRSR DOWN, RVS ON, HOME, DEL, RETURN, CLR), one spelling per machine; when the source has no
    -- official short one, its long name (then full_name is NULL). `full_name` = the long name that goes with a short one
    -- ('Clear screen' for CLR); the site shows it in the popup. A code with no name in the source stays NULL: the site names
    -- it by layer.control_name_fallback. Never an invented label.
    name          TEXT,
    full_name     TEXT,
    notes         TEXT,
    evidence      TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    operation     TEXT    NOT NULL DEFAULT 'ADD'
                  CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id  INTEGER REFERENCES character_code(id),
    CHECK ((layer_id IS NULL) <> (firmware_id IS NULL)),
    CHECK (kind <> 'PRINTABLE' OR is_token = 1 OR screen_code IS NOT NULL),
    CHECK (kind IN ('CONTROL','PRINTABLE') OR action IS NULL),   -- a printable code can also have an effect (Altair BASIC: @ cancels the line)
    CHECK (kind = 'UNUSED' OR unused_behaviour IS NULL),
    CHECK (is_token = 1 OR keyword_id IS NULL),
    CHECK (unused_behaviour IS NOT 'DEFAULT_GLYPH' OR screen_code IS NOT NULL)
) STRICT;
-- Standard names of the ASCII control codes (vocabulary in data/base.sql): 0-31 and 127. Not a table of
-- a dialect: a dialect's meaning of a code stays in character_code. Used by machines whose
-- char_encoding is ASCII or ASCII_BIT7, on code & $7F.
CREATE TABLE ascii_control (
    code          INTEGER PRIMARY KEY CHECK (code BETWEEN 0 AND 31 OR code = 127),
    abbreviation  TEXT    NOT NULL UNIQUE,            -- 'NUL', 'BEL', 'ESC', 'DEL'
    name          TEXT    NOT NULL,                   -- 'Null', 'Bell', 'Escape', 'Delete'
    aliases       TEXT,                               -- other names in general use: 'XON', 'TAB', 'RETURN' (no machine names)
    notes         TEXT
) STRICT;

CREATE UNIQUE INDEX ux_character_code_all  ON character_code(layer_id, code) WHERE mode_id IS NULL AND layer_id IS NOT NULL;
CREATE UNIQUE INDEX ux_character_code_mode ON character_code(layer_id, code, mode_id) WHERE mode_id IS NOT NULL AND layer_id IS NOT NULL;
CREATE UNIQUE INDEX ux_character_code_fw_all  ON character_code(firmware_id, code) WHERE mode_id IS NULL AND firmware_id IS NOT NULL;
CREATE UNIQUE INDEX ux_character_code_fw_mode ON character_code(firmware_id, code, mode_id) WHERE mode_id IS NOT NULL AND firmware_id IS NOT NULL;

-- Keyboards of a machine (user decision 2026-12-28): a machine can have several (Replica 1: the Apple II keyboard and a PS/2
-- keyboard; later localised keyboards). Same pattern as `charset`: a keyboard with base_keyboard_id is a VARIANT for the same
-- layout (localised keycaps, language/country) and holds ONLY the keys that differ; the others are inherited (v_effective_key).
-- A different layout (Apple II / PS/2, ISO / ANSI) is a keyboard of its own, with no base. A key row with keyboard_id NULL
-- belongs to the only keyboard of the machine (no row here needed for a machine with one keyboard).
CREATE TABLE keyboard (
    id               INTEGER PRIMARY KEY,
    machine_id       INTEGER NOT NULL REFERENCES machine(id) ON DELETE CASCADE,
    code             TEXT    NOT NULL CHECK (code GLOB '[A-Z]*' AND code NOT GLOB '*[^A-Z0-9_]*'),   -- 'APPLE2', 'PS2'
    name             TEXT    NOT NULL,                  -- 'Apple II keyboard', 'PS/2 keyboard'
    base_keyboard_id INTEGER REFERENCES keyboard(id),   -- same layout it inherits from
    variant_kind     TEXT    CHECK (variant_kind IN ('NATIONAL','REVISION')),
    -- Localisation of the keycaps (as charset): ISO 639-1 language and ISO 3166-1 country; NULL = none stated.
    language         TEXT    CHECK (language IS NULL OR (length(language) = 2 AND language NOT GLOB '*[^a-z]*')),
    country          TEXT    CHECK (country IS NULL OR (length(country) = 2 AND country NOT GLOB '*[^A-Z]*')),
    -- The character set whose characters the keys give or whose legends are printed (a localised keyboard goes with the
    -- localised set); NULL = not tied to one.
    charset_id       INTEGER REFERENCES charset(id),
    -- Meaning of key_code.hw_code of this keyboard: MATRIX (hw_x/hw_y, no hw_code), PORT_CODE (a value read from a port or
    -- register), PS2_SET2 (scan code of the PS/2 set 2; the E0 prefix is written as the high byte: $E075 = Up). NULL = not stated.
    hw_encoding      TEXT    CHECK (hw_encoding IN ('MATRIX','PORT_CODE','PS2_SET2')),
    -- Format in which the documentation of the machine writes the hardware codes of this keyboard (the C64 key number in
    -- decimal, PS/2 scan codes in hexadecimal); the site writes them so. NULL = not stated (the site writes hexadecimal).
    hw_code_format   TEXT    CHECK (hw_code_format IN ('HEX','DEC')),
    -- Meaning of hw_x and hw_y when the documentation names the lines otherwise than column and row (the X and Y lines of the
    -- MM5740 encoder of the Apple-1); NULL = X is the column and Y the row of the key matrix.
    hw_xy_notes      TEXT,
    is_default       INTEGER NOT NULL DEFAULT 0 CHECK (is_default IN (0,1)),   -- the one the site shows first
    description      TEXT,                              -- one short sentence under the title of its panel
    notes            TEXT,
    evidence         TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified         INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    -- Where the scheme of THIS keyboard (layout_x, layout_y) comes from, as key_position_evidence does for the only keyboard of a
    -- machine (a keyboard of this table uses these columns, not that table).
    layout_evidence  TEXT    CHECK (layout_evidence IN ('MATRIX','PHOTO','DIAGRAM')),
    layout_notes     TEXT,
    UNIQUE (machine_id, code),
    CHECK (base_keyboard_id IS NULL OR base_keyboard_id <> id),
    CHECK (base_keyboard_id IS NOT NULL OR variant_kind IS NULL)
) STRICT;

-- What the keyboard hardware gives when no key is pressed (user decision 2026-12-29; the site shows it under the drawing of the
-- keyboard): one row per keyboard, with its own evidence and verified. VALUE = a defined value is read (C64: $40 left by the
-- KERNAL scan in $CB; ZX80: $1F, the five column lines high); SILENT = nothing is sent or signalled (Apple-1 strobe not asserted;
-- PS/2: no code while no key is down). No row = not documented, no note is drawn. Source: fact_source ('keyboard_no_key', id).
CREATE TABLE keyboard_no_key (
    id          INTEGER PRIMARY KEY,
    keyboard_id INTEGER NOT NULL UNIQUE REFERENCES keyboard(id) ON DELETE CASCADE,
    kind        TEXT    NOT NULL CHECK (kind IN ('VALUE','SILENT')),
    value       INTEGER CHECK (value >= 0),           -- only for VALUE
    notes       TEXT,                                 -- how it is signalled or read, English, plain words
    evidence    TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified    INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    CHECK ((kind = 'VALUE') = (value IS NOT NULL))
) STRICT;

-- Keyboard codes (DIALECT scope): the code the BASIC gives for a key, also
-- for keys without a character code (PgUp, NumLock with INKEY in GW-BASIC or
-- BBC BASIC), and the keyword a key enters (ZX80 K mode).
CREATE TABLE key_code (
    id            INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    layer_id      INTEGER NOT NULL REFERENCES layer(id),
    machine_id    INTEGER REFERENCES machine(id),     -- NULL = all machines
    keyboard_id   INTEGER REFERENCES keyboard(id),    -- NULL = the only keyboard of the machine; else it must be a keyboard of the machine (v_key_keyboard_problem)
    key           TEXT    NOT NULL,                   -- key label: 'A', 'PgUp', 'NEWLINE'
    -- Keyboard plane of the row; NULL = unmodified. The legends of the modifier keys as PRINTED on the keys (CNTL on the COMX-35,
    -- CTRL elsewhere), joined by ' + ' (the site makes one grid per distinct value); each part is the `key` of a modifier key
    -- of the same machine (v_key_modifier_problem). 'Plane', not 'layer' (that is the database level).
    modifier      TEXT,
    code          INTEGER,                            -- SOFTWARE code: the character code returned (ASCII, PETSCII...)
    -- DEPRECATED (user decision 2026-12-27): how a BASIC program reads this key is now the table key_code_read (several ways per
    -- key, from the closed list key_read_method of the machine). This text stays until the owners have migrated their rows
    -- (v_key_read_gap); then the column is removed.
    read_with     TEXT,
    keyword_id    INTEGER REFERENCES keyword(id),     -- keyword entered by the key
    -- HARDWARE encoding (NULL where unknown). Either a single value (C64: PEEK(197)),
    -- or the position in the key matrix (Apple-1: X/Y of the MM5740 encoder), not both.
    hw_code       INTEGER CHECK (hw_code >= 0),
    hw_x          INTEGER CHECK (hw_x >= 0),
    hw_y          INTEGER CHECK (hw_y >= 0),
    -- Place of the key in the keyboard SCHEME (what the site draws), apart from the matrix: x to the right, y downwards, in units
    -- of one ordinary key, in steps of a quarter of a unit (staggered rows: 0.25, 0.5, 0.75 ...; the Apple-1 pads give quarters). layout_width = width of the key in the same
    -- unit (space bar 6, SHIFT 2.5), NULL = 1. Both coordinates or none. A scheme, not a scale drawing; the evidence is in
    -- key_position_evidence. Two physical keys on the same matrix point (left and right SHIFT) have the same hw_x/hw_y and
    -- different layout_x/layout_y.
    layout_x      REAL CHECK (layout_x >= 0 AND layout_x * 4 = CAST(layout_x * 4 AS INTEGER)),
    layout_y      REAL CHECK (layout_y >= 0 AND layout_y * 4 = CAST(layout_y * 4 AS INTEGER)),
    layout_width  REAL CHECK (layout_width > 0 AND layout_width * 4 = CAST(layout_width * 4 AS INTEGER)),
    -- Which of several physical keys with the same label this row is: 'LEFT' / 'RIGHT' (the two SHIFT), or a short word that says
    -- what the key is when the label is the same ('EXPONENT' for the E key of the FX-700P, 'MODIFIER' for its S and F keys);
    -- NULL = the only key with that label. The planes of the other keys still use the label printed on the cap ('SHIFT').
    -- Each physical key has its own rows.
    key_instance  TEXT    CHECK (key_instance IS NULL OR (length(key_instance) > 0 AND key_instance = upper(key_instance))),
    -- 1 = the legend of this row is the one printed on the keycap (letters, digits, some symbols): the main plane of the
    -- keyboard grid. At most one plane per key and machine should have it; none = the site uses the first plane.
    is_keycap     INTEGER NOT NULL DEFAULT 0 CHECK (is_keycap IN (0,1)),
    -- 1 = modifier key (SHIFT, CTRL, ALT...): one row of its own, modifier NULL;
    -- it has hw_* only if the hardware sees it.
    is_modifier   INTEGER NOT NULL DEFAULT 0 CHECK (is_modifier IN (0,1)),
    -- 1 = key with no character code that is not a modifier either (RESET, BREAK, RESTORE, CAPS LOCK seen by the hardware).
    is_special    INTEGER NOT NULL DEFAULT 0 CHECK (is_special IN (0,1)),
    -- State of the machine that changes the plane besides the modifiers (ZX Spectrum K, L, C, E, G modes; SHIFT LOCK): NULL = none.
    plane_state   TEXT,                               -- code of a row of key_plane_state of the same machine (user decision 2026-12-27)
    -- Who applies the law key -> code: the key decoder hardware or a ROM routine (key scan); NULL = not known.
    decoded_by    TEXT    CHECK (decoded_by IN ('HARDWARE','ROM')),
    notes         TEXT,
    operation     TEXT    NOT NULL DEFAULT 'ADD'
                  CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id  INTEGER REFERENCES key_code(id),
    CHECK (is_special = 0 OR (is_modifier = 0 AND code IS NULL)),
    CHECK ((hw_x IS NULL) = (hw_y IS NULL)),
    CHECK (hw_code IS NULL OR hw_x IS NULL),
    CHECK ((layout_x IS NULL) = (layout_y IS NULL)),
    CHECK (layout_width IS NULL OR layout_x IS NOT NULL)
) STRICT;

-- Closed list of the states of a machine that change the plane of its keys besides the modifiers (ZX80 K and L modes, FX-700P
-- function and shift-in modes, COMX keyword mode): code (stored in key_code.plane_state, upper case with underscores) and the
-- text the site shows. One list per machine, written by the owner of the machine. v_key_plane_state_problem must be empty.
CREATE TABLE key_plane_state (
    id          INTEGER PRIMARY KEY,
    machine_id  INTEGER NOT NULL REFERENCES machine(id) ON DELETE CASCADE,
    code        TEXT    NOT NULL CHECK (code GLOB '[A-Z]*' AND code NOT GLOB '*[^A-Z0-9_]*'),   -- 'K_MODE'
    text        TEXT    NOT NULL,                                                                  -- 'K mode'
    notes       TEXT,
    UNIQUE (machine_id, code)
) STRICT;

-- The ways a BASIC program of a machine has to read a key (user decision 2026-12-27): one closed list per machine, written by
-- its owner: code (upper case, digits, underscore) and the text the site shows ('INPUT', 'KEY', 'PEEK(-12272)'). Only what a
-- BASIC program can use: the internals of the machine (ROM routine, address, port) go to the firmware and memory tables.
CREATE TABLE key_read_method (
    id          INTEGER PRIMARY KEY,
    machine_id  INTEGER NOT NULL REFERENCES machine(id) ON DELETE CASCADE,
    code        TEXT    NOT NULL CHECK (code GLOB '[A-Z]*' AND code NOT GLOB '*[^A-Z0-9_]*'),   -- 'INPUT', 'KEY', 'PEEK_KBD'
    text        TEXT    NOT NULL,                                                                  -- 'INPUT', 'KEY', 'PEEK(-12272)'
    notes       TEXT,
    evidence    TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the way is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (machine_id, code)
) STRICT;

-- The ways to read one key: a key can have several (COMX-35: KEY and INPUT; Apple I: PEEK(-12272) and INPUT). The method must
-- belong to the machine of the key (v_key_read_problem); a key with no machine (NULL = all machines) takes any method.
CREATE TABLE key_code_read (
    key_code_id  INTEGER NOT NULL REFERENCES key_code(id) ON DELETE CASCADE,
    method_id    INTEGER NOT NULL REFERENCES key_read_method(id) ON DELETE CASCADE,
    notes        TEXT,
    PRIMARY KEY (key_code_id, method_id)
) STRICT;

-- Where the scheme of a keyboard (layout_x, layout_y, layout_width) comes from: one row per keyboard (machine). MATRIX = derived
-- from the hardware key matrix, PHOTO / DIAGRAM = read on a photograph or a drawing of the keyboard (approximate, a scheme).
CREATE TABLE key_position_evidence (
    machine_id  INTEGER PRIMARY KEY REFERENCES machine(id) ON DELETE CASCADE,
    evidence    TEXT    NOT NULL CHECK (evidence IN ('MATRIX','PHOTO','DIAGRAM')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    notes       TEXT
) STRICT;


-- Punched-card codes (DIALECT scope, follows the layers): the code of a character on a punched card, for dialects
-- whose programs are read from cards (Dartmouth Card BASIC on the GE-235). Like key_code for the keyboard:
-- `punches` is the hardware side (rows punched in one column, written with the manual's notation: '12-1', '5-8',
-- '0'), `value` is the number the card reader gives to the program, `char_code` the software code (character_code)
-- of the same character. NULL where the source does not state it.
CREATE TABLE card_code (
    id            INTEGER PRIMARY KEY,
    layer_id      INTEGER NOT NULL REFERENCES layer(id),
    machine_id    INTEGER REFERENCES machine(id),     -- the machine with that card reader; NULL = all machines
    character     TEXT    NOT NULL,                   -- the character: 'A', ';', '(' (name in `name` if not printable)
    name          TEXT,
    punches       TEXT,                               -- '5-8', '12-1'
    value         INTEGER CHECK (value >= 0),         -- value read by the card reader
    char_code     INTEGER CHECK (char_code >= 0),
    -- BCD memory code of the character (GE-235: two octal digits as the manual prints them, '00' to '76'); NULL = not stated.
    -- Text, not a number: the notation is octal and a digit string cannot be read as decimal by mistake.
    bcd_code      TEXT    CHECK (bcd_code IS NULL OR (length(bcd_code) = 2 AND bcd_code NOT GLOB '*[^0-7]*')),
    notes         TEXT,
    evidence      TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified      INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    operation     TEXT    NOT NULL DEFAULT 'ADD'
                  CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id  INTEGER REFERENCES card_code(id)
) STRICT;
CREATE UNIQUE INDEX ux_card_code ON card_code(layer_id, COALESCE(machine_id, 0), character, COALESCE(punches, ''));

-- Card codes of each dialect: key (machine, character, punches); the last layer wins, REMOVE deletes.
CREATE VIEW v_dialect_card_code AS
WITH candidates AS (
    SELECT dl.dialect_id, c.id AS card_code_id, c.layer_id, c.machine_id, c.character, c.punches, c.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, COALESCE(c.machine_id, 0), c.character, COALESCE(c.punches, '')
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN card_code c ON c.layer_id = dl.layer_id
)
SELECT dialect_id, card_code_id, layer_id, machine_id, character, punches FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';
-- Musical notes (DIALECT scope): the value written in the sound statement
-- for each note (e.g. ZX Spectrum BEEP: semitones from middle C). When the
-- statement wants a frequency (C64) the formula goes in table_status.notes.
CREATE TABLE musical_note (
    id            INTEGER PRIMARY KEY,
    layer_id      INTEGER NOT NULL REFERENCES layer(id),
    machine_id    INTEGER REFERENCES machine(id),     -- NULL = all machines
    note          TEXT,                       -- 'C', 'C#', 'D', ...; NULL only for a DIVISOR rule (value is a divisor or a period, not a note)
    octave        INTEGER,                            -- always entered when the note has a frequency (CHECK)
    value         REAL,                               -- value used by the statement
    -- frequency_hz: one frequency for every video standard. When the machine plays different frequencies on PAL and
    -- NTSC (the chip clock follows the video clock) frequency_hz stays NULL and frequency_pal_hz and
    -- frequency_ntsc_hz are both entered.
    frequency_hz  REAL,
    frequency_pal_hz  REAL,
    frequency_ntsc_hz REAL,
    notes         TEXT,
    operation     TEXT    NOT NULL DEFAULT 'ADD'
                  CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id  INTEGER REFERENCES musical_note(id),
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    CHECK (note NOT GLOB '?b*'),                      -- sharps only (C#): the flats (Db) are derived by the site
    CHECK ((frequency_pal_hz IS NULL) = (frequency_ntsc_hz IS NULL)),
    CHECK (frequency_hz IS NULL OR frequency_pal_hz IS NULL),
    CHECK (octave IS NOT NULL OR note IS NULL OR (frequency_hz IS NULL AND frequency_pal_hz IS NULL)),
    CHECK (note IS NOT NULL OR octave IS NULL),
    CHECK (note IS NOT NULL OR value IS NOT NULL)      -- a row without note is identified by its generating value
) STRICT;

-- Relation between the value of the sound statement and the frequency, for the reader (Markdown: formula and
-- constants, shown before the table of notes). One per layer and machine (machine_id NULL = every machine).
CREATE TABLE musical_note_rule (
    id          INTEGER PRIMARY KEY,
    layer_id    INTEGER NOT NULL REFERENCES layer(id),
    machine_id  INTEGER REFERENCES machine(id),
    formula     TEXT    NOT NULL,
    -- What the generating value(s) of the statement are (user decision 2026-12-29, Musical notes table):
    -- PAIR = note and octave (COMX-35 MUSIC: musical_note.value = the note number, octave = the octave);
    -- SINGLE = one number that encodes note and octave (ZX Spectrum BEEP: semitones from middle C; note and octave are the identity of the row);
    -- DIVISOR = one number that is a divisor or a period, not a note (Atari SOUND; note and octave may be NULL, the frequency is stored).
    value_kind  TEXT    NOT NULL DEFAULT 'PAIR' CHECK (value_kind IN ('PAIR','SINGLE','DIVISOR')),
    value_labels TEXT,        -- header of the column "values that generate the note", e.g. 'note, octave' / 'pitch' / 'period'; NULL = the site's default for the kind
    notes       TEXT,
    -- Machine-readable form of the relation (user decision 2026-12-29), so that tables of notes can be produced with the
    -- highest accuracy by tools/music_table.py. `formula` stays the text for the reader.
    -- clock_hz: the frequency that feeds the sound generator (not always the CPU clock); when it differs between PAL and
    -- NTSC, clock_hz stays NULL and clock_pal_hz and clock_ntsc_hz are both entered.
    clock_hz       REAL,
    clock_pal_hz   REAL,
    clock_ntsc_hz  REAL,
    -- freq_expression: the sound frequency in Hz as an arithmetic expression of `clock` (the clock above) and `v` (the
    -- generating value, an integer in the range below), optionally of `o` (octave, range below) and of tab(i) (the i-th number of
    -- musical_note_divisor of the rule); only numbers, clock, v, o, + - * / ** ( ) and floor(), ceil(), round(), tab().
    freq_expression TEXT,
    value_min      INTEGER,    -- admissible values of v (inclusive)
    value_max      INTEGER,
    -- Second variable `o` of freq_expression = the octave of the row (COMX-35: octave 1..8); both NULL when the expression has no `o`.
    octave_min     INTEGER,
    octave_max     INTEGER,
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the relation is known (NULL = not assessed); source: fact_source ('musical_note_rule', id)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    CHECK ((clock_pal_hz IS NULL) = (clock_ntsc_hz IS NULL)),
    CHECK (clock_hz IS NULL OR clock_pal_hz IS NULL),
    CHECK (freq_expression IS NULL OR clock_hz IS NOT NULL OR clock_pal_hz IS NOT NULL),
    CHECK ((value_min IS NULL) = (value_max IS NULL)),
    CHECK (value_min IS NULL OR value_min <= value_max),
    CHECK ((octave_min IS NULL) = (octave_max IS NULL)),
    CHECK (octave_min IS NULL OR octave_min <= octave_max),
    CHECK (freq_expression IS NULL OR value_min IS NOT NULL)
) STRICT;
CREATE UNIQUE INDEX ux_musical_note_rule ON musical_note_rule(layer_id, COALESCE(machine_id, 0));

-- Program in memory (DIALECT scope): the fields of a program line, in order
-- (line number, length or link, text, terminator, ...).
CREATE TABLE program_layout_field (
    id            INTEGER PRIMARY KEY,
    layer_id      INTEGER NOT NULL REFERENCES layer(id),
    position      INTEGER NOT NULL,
    name          TEXT    NOT NULL,
    offset        INTEGER,                            -- bytes from the start of the line (NULL = variable)
    size          INTEGER,                            -- bytes (NULL = variable)
    byte_order    TEXT    CHECK (byte_order IN ('BIG','LITTLE')),
    description   TEXT,
    evidence      TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    operation     TEXT    NOT NULL DEFAULT 'ADD'
                  CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id  INTEGER REFERENCES program_layout_field(id),
    UNIQUE (layer_id, position)
) STRICT;

-- MACHINE scope.
CREATE TABLE color (
    id          INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    machine_id  INTEGER NOT NULL REFERENCES machine(id) ON DELETE CASCADE,
    code        INTEGER NOT NULL,
    name        TEXT    NOT NULL,
    rgb         TEXT,                             -- '#RRGGBB'
    -- where the RGB comes from: MEASURED on the machine or its video output, DATASHEET (given by the maker),
    -- DERIVED (computed with a rule, e.g. 0/255 for each bit of the hardware code: not a measure),
    -- REFERENCE (taken from an emulator or from another published table). Required when rgb is set.
    rgb_source  TEXT    CHECK (rgb_source IN ('MEASURED','DATASHEET','DERIVED','REFERENCE')),
    -- NULL = main group (the hardware colors); otherwise the name of a derived group shown apart in the color table of
    -- the machine (COMX-35: 'CTONE tones').
    group_name  TEXT,
    notes       TEXT,
    UNIQUE (machine_id, code),
    CHECK (rgb IS NULL OR rgb_source IS NOT NULL)
) STRICT;

-- Colours too many to list (4096 or more: the site does not list more than 4095): not one row of `color` per colour
-- but the rule between the hardware code and the RGB (MACHINE scope). pattern: the bits of the code in order, one
-- letter per bit ('RRRRGGGGBBBB', 'GGGRRRBBB'); the number of bits of each channel is in red_bits, green_bits and
-- blue_bits. rule: the same in words, for the reader (Markdown), with the conversion to 8-bit RGB when there is one.
CREATE TABLE color_space (
    id          INTEGER PRIMARY KEY,
    machine_id  INTEGER NOT NULL REFERENCES machine(id) ON DELETE CASCADE,
    code        TEXT    NOT NULL,                     -- 'AMIGA_OCS_12BIT'
    name        TEXT    NOT NULL,
    colors      INTEGER NOT NULL CHECK (colors > 0),  -- number of colours
    red_bits    INTEGER CHECK (red_bits >= 0),
    green_bits  INTEGER CHECK (green_bits >= 0),
    blue_bits   INTEGER CHECK (blue_bits >= 0),
    pattern     TEXT    CHECK (pattern NOT GLOB '*[^RGBYCIX]*'),   -- R G B; other letters for other components (luminance...)
    rule        TEXT    NOT NULL,
    evidence    TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    notes       TEXT,
    UNIQUE (machine_id, code)
) STRICT;

-- Character sets of a machine (a machine can have more than one,
-- e.g. upper case/graphics and lower/upper case on the C64).
-- National variants: a set with base_charset_id holds ONLY the glyphs that
-- differ from its base set; the others are inherited (v_effective_glyph).
-- E.g. C128: 'C128_UPPER_GFX' (base) <- 'C128_UPPER_GFX_DE' (language 'de').
CREATE TABLE charset (
    id               INTEGER PRIMARY KEY,
    -- Owner, exactly one: a machine, or a hardware module that is one device on every machine that hosts it (Teletype ASR-33: user
    -- decision 2026-12-23, the sets are shown on every machine with the module: v_machine_charset).
    machine_id       INTEGER REFERENCES machine(id) ON DELETE CASCADE,
    hardware_module_id INTEGER REFERENCES hardware_module(id) ON DELETE CASCADE,
    code             TEXT    NOT NULL,            -- 'ZX80_ROM'
    name             TEXT    NOT NULL,
    base_charset_id  INTEGER REFERENCES charset(id),   -- set it inherits from
    -- NATIONAL: a variant for a language; REVISION: another revision of the ROM that differs by a few glyphs
    -- (language NULL; a chain of revisions is allowed: V1.04 based on V1.01 based on V1.00); ATTRIBUTE: the same shapes drawn
    -- another way when an attribute or control code of the machine says so (teletext separated against contiguous mosaics,
    -- selected by codes 25/26: `selection` says how), language NULL; the site draws both versions of a glyph side by side.
    -- NULL = a set of its own.
    variant_kind     TEXT    CHECK (variant_kind IN ('NATIONAL','REVISION','ATTRIBUTE')),
    -- Localisation: ISO 639-1 language (two lowercase letters: 'it', 'de', 'fr', 'es') and, if the set depends on the
    -- country the machine was sold in, ISO 3166-1 alpha-2 country (two capitals: 'GB', 'US', 'DE'); NULL = none.
    language         TEXT    CHECK (language IS NULL OR (length(language) = 2 AND language NOT GLOB '*[^a-z]*')),
    country          TEXT    CHECK (country IS NULL OR (length(country) = 2 AND country NOT GLOB '*[^A-Z]*')),
    -- The set active at power-up (1) and how another one is selected when the machine has several that exclude each
    -- other (key combination, register, video mode, a control code in video memory, a ROM swap).
    is_default       INTEGER NOT NULL DEFAULT 0 CHECK (is_default IN (0,1)),
    selection        TEXT,
    width            INTEGER NOT NULL DEFAULT 8 CHECK (width > 0),    -- pixels
    height           INTEGER NOT NULL DEFAULT 8 CHECK (height > 0),
    description      TEXT,
    -- How a glyph carries its color:
    --   none      the set has no color of its own (monochrome machines)
    --   row_bits  the color index is in the bits color_bits of every row byte; the dots are in dot_bits
    --             (COMX-35: color_bits '7-6', dot_bits '5-0'); the bitmap keeps the raw row bytes
    --   glyph     a fixed color for each glyph (glyph.color_id), e.g. the semigraphic blocks of the CoCo and Dragon
    --   cell      the color is in a separate attribute memory (Spectrum, C64): described by the table attribute
    -- default_palette_id: the palette that gives the index its meaning when the program has chosen nothing.
    color_mode       TEXT    NOT NULL DEFAULT 'none' CHECK (color_mode IN ('none','row_bits','glyph','cell')),
    dot_bits         TEXT,                        -- bits of the row byte that hold the dots: '5-0' (NULL = all)
    color_bits       TEXT,                        -- bits of the row byte that hold the color index: '7-6'
    default_palette_id INTEGER REFERENCES palette(id),
    UNIQUE (machine_id, code),
    UNIQUE (hardware_module_id, code),
    CHECK ((machine_id IS NULL) <> (hardware_module_id IS NULL)),
    CHECK (base_charset_id IS NULL OR base_charset_id <> id),
    CHECK (base_charset_id IS NOT NULL OR variant_kind IS NULL),
    CHECK (color_mode <> 'row_bits' OR (color_bits IS NOT NULL AND dot_bits IS NOT NULL)),
    CHECK (color_mode = 'row_bits' OR (color_bits IS NULL AND dot_bits IS NULL)),
    CHECK (color_mode <> 'none' OR default_palette_id IS NULL)
) STRICT;

-- The dialects a character set belongs to, when it is tied to some of them (COMX-35: each ROM version has its own set; the
-- sets of the 80-column board belong to the board, any dialect). No row = the set is shown on every dialect of the machine.
-- The dialect must be hosted by the machine of the set (v_charset_dialect_problem).
CREATE TABLE charset_dialect (
    charset_id  INTEGER NOT NULL REFERENCES charset(id) ON DELETE CASCADE,
    dialect_id  INTEGER NOT NULL REFERENCES dialect(id),
    PRIMARY KEY (charset_id, dialect_id)
) STRICT;

-- Must be empty: a character set tied to a dialect that no machine showing the set hosts.
CREATE VIEW v_charset_dialect_problem AS
SELECT cd.charset_id, cd.dialect_id
FROM charset_dialect cd
JOIN charset c ON c.id = cd.charset_id
WHERE NOT EXISTS (SELECT 1 FROM v_machine_charset ms JOIN machine_dialect md ON md.machine_id = ms.machine_id
                  WHERE ms.charset_id = c.id AND md.dialect_id = cd.dialect_id);

-- Glyphs of a character set: one bitmap per glyph number (position in the
-- character set). bitmap: one row per group of bytes, in hexadecimal, bit 7 =
-- leftmost pixel; length = height * ceil(width/8) * 2 (checked by the triggers).
CREATE TABLE glyph (
    id          INTEGER PRIMARY KEY,
    charset_id  INTEGER NOT NULL REFERENCES charset(id) ON DELETE CASCADE,
    code        INTEGER NOT NULL CHECK (code >= 0),     -- glyph number
    bitmap      TEXT    NOT NULL CHECK (bitmap NOT GLOB '*[^0-9A-F]*'),
    -- ROM = bitmap read from the character ROM; GENERATED = drawn by the video chip from a rule (SAA5050 and MC6847
    -- semigraphics): the bitmap is rendered by the project and `generator` says the rule. Only glyphs present at power-up
    -- count (not RAM glyphs, UDG).
    -- RECONSTRUCTED = the original is not a bitmap held by the machine (a type cylinder, a print head): the project draws
    -- it from a documented source (Dartmouth: the TrueType font "TeleType ASR 33 UK", rasterised by the generator).
    source      TEXT    NOT NULL DEFAULT 'ROM' CHECK (source IN ('ROM','GENERATED','RECONSTRUCTED')),
    -- GENERATED: the rule that draws the glyph; RECONSTRUCTED: the source of the reconstruction.
    generator   TEXT,
    inverse_of  INTEGER,                                -- glyph number of the same shape in normal video (a SEPARATE tile in the ROM; an inverse the hardware makes is screen_code.inverse)
    color_id    INTEGER REFERENCES color(id),           -- fixed color of the glyph (only in a set with color_mode 'glyph')
    unicode     TEXT,                                   -- Unicode equivalent of the shape, if any
    unicode_name TEXT,                                  -- official Unicode name of that code point
    unicode_evidence TEXT CHECK (unicode_evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the match glyph / code point is known (verified: only the user)
    unicode_verified INTEGER NOT NULL DEFAULT 0 CHECK (unicode_verified IN (0,1)),   -- verified of the Unicode match alone (the glyph has its own verified); only the user sets 1
    no_unicode  INTEGER NOT NULL DEFAULT 0 CHECK (no_unicode IN (0, 1)),
                                                        -- 1 = reviewed: no standard Unicode code point has the shape of this glyph
    unicode_pua TEXT,                                   -- project private-use code point for such a glyph (U+F0000-U+FFFFD), one character
    pua_name    TEXT,                                   -- our own name for it (no official name exists)
    name        TEXT,
    notes       TEXT,
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (charset_id, code),
    CHECK (source <> 'ROM' OR generator IS NULL),
    CHECK (no_unicode = 0 OR (unicode IS NULL AND unicode_name IS NULL)),
    CHECK (unicode IS NULL OR unicode_name IS NOT NULL),
    CHECK ((unicode_pua IS NULL) = (pua_name IS NULL)),
    CHECK (unicode_pua IS NULL OR (no_unicode = 1 AND unicode IS NULL AND unicode_name IS NULL
                                   AND length(unicode_pua) = 1 AND unicode(unicode_pua) BETWEEN 983040 AND 1048573))
) STRICT;

-- Unicode coverage of the character sets (rule in PROJECT.md, "Unicode for every glyph").
-- A glyph is accounted for when it has a Unicode code point (unicode), or has been
-- reviewed and has no equivalent (no_unicode = 1; with_pua counts those that have a project private-use code point,
-- a subset of no_equivalent), or is a copy of another glyph in
-- inverse video (inverse_of). Since 2026-12-23 an inverse glyph is classified like any other: either unicode (the complement is a
-- character that exists; the inverse of a blank is U+2588) or unicode_pua with pua_name 'B2B INVERSE <name of the original>', never
-- both; until classified it is to do.
CREATE VIEW v_glyph_unicode_todo AS
SELECT g.charset_id, c.name AS charset_name, g.code, g.bitmap, g.name
FROM glyph g JOIN charset c ON c.id = g.charset_id
WHERE g.unicode IS NULL AND g.no_unicode = 0;

CREATE VIEW v_glyph_unicode_coverage AS
SELECT c.id AS charset_id, c.name AS charset_name,
       COUNT(g.id)                                                           AS glyphs,
       COALESCE(SUM(g.unicode IS NOT NULL), 0)                               AS with_unicode,
       COALESCE(SUM(g.no_unicode = 1), 0)                                    AS no_equivalent,
       COALESCE(SUM(g.unicode_pua IS NOT NULL), 0)                           AS with_pua,
       COALESCE(SUM(g.inverse_of IS NOT NULL AND g.unicode IS NULL AND g.no_unicode = 0), 0) AS inverse_copy,   -- inverse glyphs not classified yet (a subset of to_do)
       COALESCE(SUM(g.unicode IS NULL AND g.no_unicode = 0), 0)                               AS to_do
FROM charset c LEFT JOIN glyph g ON g.charset_id = c.id
GROUP BY c.id;

CREATE TRIGGER tr_glyph_bitmap_ins BEFORE INSERT ON glyph
WHEN length(NEW.bitmap) <>
     (SELECT height * ((width + 7) / 8) * 2 FROM charset WHERE id = NEW.charset_id)
BEGIN
    SELECT RAISE(ABORT, 'glyph: bitmap length does not match the character set');
END;

CREATE TRIGGER tr_glyph_bitmap_upd BEFORE UPDATE OF bitmap, charset_id ON glyph
WHEN length(NEW.bitmap) <>
     (SELECT height * ((width + 7) / 8) * 2 FROM charset WHERE id = NEW.charset_id)
BEGIN
    SELECT RAISE(ABORT, 'glyph: bitmap length does not match the character set');
END;

-- The color of a glyph must belong to the machine of its set, and only a 'glyph' set has one.
CREATE TRIGGER tr_glyph_color_ins BEFORE INSERT ON glyph
WHEN NEW.color_id IS NOT NULL AND NOT EXISTS (
    SELECT 1 FROM charset s JOIN color c ON c.machine_id = s.machine_id
    WHERE s.id = NEW.charset_id AND s.color_mode = 'glyph' AND c.id = NEW.color_id)
BEGIN
    SELECT RAISE(ABORT, 'glyph: color_id needs a character set with color_mode glyph and a color of the same machine');
END;

CREATE TRIGGER tr_glyph_color_upd BEFORE UPDATE OF color_id, charset_id ON glyph
WHEN NEW.color_id IS NOT NULL AND NOT EXISTS (
    SELECT 1 FROM charset s JOIN color c ON c.machine_id = s.machine_id
    WHERE s.id = NEW.charset_id AND s.color_mode = 'glyph' AND c.id = NEW.color_id)
BEGIN
    SELECT RAISE(ABORT, 'glyph: color_id needs a character set with color_mode glyph and a color of the same machine');
END;

-- Screen codes (MACHINE scope): the values in video memory and the glyph
-- each one shows. Codes missing from the table are not used.
CREATE TABLE screen_code (
    id          INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    -- Owner, exactly one: a machine, or a hardware module (the screen codes of the ASR-33 print head: v_machine_screen_code).
    machine_id  INTEGER REFERENCES machine(id) ON DELETE CASCADE,
    hardware_module_id INTEGER REFERENCES hardware_module(id) ON DELETE CASCADE,
    code        INTEGER NOT NULL CHECK (code >= 0),
    -- The mode (kind DISPLAY: 40/80 columns) in which the screen code means this; NULL = in every mode.
    mode_id     INTEGER REFERENCES character_mode(id),
    glyph_code  INTEGER,                                -- glyph number in the active character set; NULL = no glyph (hw_interpreted)
    -- DEPRECATED: inverse is the row INVERSE of code_attribute. It must stay 0 (comx35 still writes inverse=0).
    inverse     INTEGER NOT NULL DEFAULT 0 CHECK (inverse = 0),
    -- 1 = the video hardware interprets the code instead of drawing it (ZX80/ZX81 NEWLINE ends a line of the display
    -- file; SAA5050 control codes 0-31): hw_effect says what it does in words; the attributes it sets are in
    -- code_attribute (scope FOLLOWING) and the character set it selects in selects_charset_id.
    hw_interpreted INTEGER NOT NULL DEFAULT 0 CHECK (hw_interpreted IN (0,1)),
    hw_effect   TEXT,
    -- Name of the screen code when it is not enough to show the printed character (user rule 2026-12-24, D-0398): a hardware-interpreted
    -- code (NEWLINE, CR) or a code with no glyph of its own; the owner decides it, nothing is invented. NULL = the printed character.
    name        TEXT,
    selects_charset_id INTEGER REFERENCES charset(id),  -- the set the glyphs that follow in the row are taken from (SAA5050 graphics)
    -- When several character codes print this screen code (Commodore), the one the popup of the glyph shows first. It is NOT
    -- the lowest code. NULL = not chosen. Must be a character code of the machine whose screen_code is this one
    -- (v_screen_code_problem).
    primary_character_code INTEGER CHECK (primary_character_code >= 0),
    notes       TEXT,
    CHECK ((machine_id IS NULL) <> (hardware_module_id IS NULL)),
    CHECK (glyph_code IS NOT NULL OR hw_interpreted = 1),
    CHECK (hw_interpreted = 1 OR (hw_effect IS NULL AND selects_charset_id IS NULL))
) STRICT;
CREATE UNIQUE INDEX ux_screen_code_all  ON screen_code(machine_id, code) WHERE mode_id IS NULL;
CREATE UNIQUE INDEX ux_screen_code_mode ON screen_code(machine_id, code, mode_id) WHERE mode_id IS NOT NULL;
CREATE UNIQUE INDEX ux_screen_code_module_all  ON screen_code(hardware_module_id, code) WHERE hardware_module_id IS NOT NULL AND mode_id IS NULL;
CREATE UNIQUE INDEX ux_screen_code_module_mode ON screen_code(hardware_module_id, code, mode_id) WHERE hardware_module_id IS NOT NULL AND mode_id IS NOT NULL;

-- The character sets and the screen codes a machine shows: its own and those of the hardware modules it hosts.
CREATE VIEW v_machine_charset AS
SELECT machine_id, id AS charset_id, 'MACHINE' AS source, NULL AS hardware_module_id FROM charset WHERE machine_id IS NOT NULL
UNION ALL
SELECT mm.machine_id, c.id, 'MODULE', c.hardware_module_id
FROM charset c JOIN machine_hardware_module mm ON mm.hardware_module_id = c.hardware_module_id;

CREATE VIEW v_machine_screen_code AS
SELECT machine_id, id AS screen_code_id, 'MACHINE' AS source, code, mode_id FROM screen_code WHERE machine_id IS NOT NULL
UNION ALL
SELECT mm.machine_id, sc.id, 'MODULE', sc.code, sc.mode_id
FROM screen_code sc JOIN machine_hardware_module mm ON mm.hardware_module_id = sc.hardware_module_id;

-- Color attributes (MACHINE scope), next to the color codes (table color):
-- e.g. INK, PAPER, BRIGHT, FLASH on the ZX Spectrum.
CREATE TABLE attribute (
    id           INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    machine_id   INTEGER NOT NULL REFERENCES machine(id) ON DELETE CASCADE,
    position     INTEGER NOT NULL DEFAULT 1,
    name         TEXT    NOT NULL,                      -- 'INK', 'FLASH'
    bits         TEXT,                                  -- bits of the attribute byte: '0-2', '7'
    -- CELL: a bit of the attribute of each cell (Spectrum INK, BRIGHT). GLOBAL: one bit for the whole screen
    -- (a control register of the video chip, COMX-35 CFC): location says where it lives and how it is written.
    scope        TEXT    NOT NULL DEFAULT 'CELL' CHECK (scope IN ('CELL','GLOBAL')),
    location     TEXT,
    description  TEXT,
    notes        TEXT
) STRICT;

-- Palettes (MACHINE scope): what each color index means. The hardware colors (table color) are fixed; what an index
-- (0-3 in the row bits of the COMX-35 font, a color code of a statement, ...) stands for depends on the statement
-- that sets it (entry_id, e.g. COLOR) and on who writes the character (context). One palette per combination.
-- Palettes belong to one machine, as colors do: two machines with the same video chip each have their own rows.
CREATE TABLE palette (
    id          INTEGER PRIMARY KEY,
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    machine_id  INTEGER NOT NULL REFERENCES machine(id) ON DELETE CASCADE,
    code        TEXT    NOT NULL,                 -- 'COLOR_0_OUTPUT'
    name        TEXT    NOT NULL,
    selector    TEXT,                             -- what selects it, in words: 'COLOR(0)', 'COLOR(1) with CTONE'
    -- Where the site shows it: MACHINE = fixed by the firmware or the hardware (CGA, MC6847...), on the page of the
    -- machine; DIALECT = set by the dialect (the statement of a layer), on the page of the dialects that have the layer.
    scope       TEXT    NOT NULL DEFAULT 'MACHINE' CHECK (scope IN ('MACHINE','DIALECT')),
    layer_id    INTEGER REFERENCES layer(id),     -- the layer of a DIALECT palette
    -- Variant of another palette with an attribute switched on (BRIGHT, CTONE, luminance): the site shows it as extra
    -- columns of the row of the base palette, not as a palette of its own. Both or neither; the base is not itself
    -- a variant; palette and attribute of the same machine (triggers).
    base_palette_id INTEGER REFERENCES palette(id),
    attribute_id    INTEGER REFERENCES attribute(id),
    -- NULL = the palette does not depend on the background; otherwise the background color it is for (COMX-35 CTONE:
    -- one palette per background and context). Not a variant: base_palette_id and attribute_id stay NULL.
    -- The color belongs to the same machine (triggers).
    background_color_id INTEGER REFERENCES color(id),
    context     TEXT    CHECK (context IN ('OUTPUT','KEYBOARD_ECHO')),   -- who writes the character (NULL = any)
    entry_id    INTEGER REFERENCES entry(id),     -- the entry (statement) that selects it, if one does
    evidence    TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    notes       TEXT,
    UNIQUE (machine_id, code),
    CHECK ((scope = 'DIALECT') = (layer_id IS NOT NULL)),
    CHECK ((base_palette_id IS NULL) = (attribute_id IS NULL))
) STRICT;

CREATE TRIGGER tr_palette_background_ins BEFORE INSERT ON palette
WHEN NEW.background_color_id IS NOT NULL
 AND NOT EXISTS (SELECT 1 FROM color c WHERE c.id = NEW.background_color_id AND c.machine_id = NEW.machine_id)
BEGIN
    SELECT RAISE(ABORT, 'palette: the background color belongs to another machine');
END;

CREATE TRIGGER tr_palette_background_upd BEFORE UPDATE OF machine_id, background_color_id ON palette
WHEN NEW.background_color_id IS NOT NULL
 AND NOT EXISTS (SELECT 1 FROM color c WHERE c.id = NEW.background_color_id AND c.machine_id = NEW.machine_id)
BEGIN
    SELECT RAISE(ABORT, 'palette: the background color belongs to another machine');
END;

CREATE TRIGGER tr_palette_variant_ins BEFORE INSERT ON palette
WHEN NEW.base_palette_id IS NOT NULL AND (
     NOT EXISTS (SELECT 1 FROM palette b WHERE b.id = NEW.base_palette_id AND b.machine_id = NEW.machine_id AND b.base_palette_id IS NULL)
  OR NOT EXISTS (SELECT 1 FROM attribute a WHERE a.id = NEW.attribute_id AND a.machine_id = NEW.machine_id))
BEGIN
    SELECT RAISE(ABORT, 'palette: the base palette (not a variant itself) and the attribute must belong to the same machine');
END;

CREATE TRIGGER tr_palette_variant_upd BEFORE UPDATE OF machine_id, base_palette_id, attribute_id ON palette
WHEN NEW.base_palette_id IS NOT NULL AND (
     NEW.base_palette_id = NEW.id
  OR NOT EXISTS (SELECT 1 FROM palette b WHERE b.id = NEW.base_palette_id AND b.machine_id = NEW.machine_id AND b.base_palette_id IS NULL)
  OR NOT EXISTS (SELECT 1 FROM attribute a WHERE a.id = NEW.attribute_id AND a.machine_id = NEW.machine_id))
BEGIN
    SELECT RAISE(ABORT, 'palette: the base palette (not a variant itself) and the attribute must belong to the same machine');
END;

CREATE TABLE palette_entry (
    palette_id  INTEGER NOT NULL REFERENCES palette(id) ON DELETE CASCADE,
    idx         INTEGER NOT NULL CHECK (idx >= 0),    -- the color index
    color_id    INTEGER NOT NULL REFERENCES color(id),
    role        TEXT,                             -- 'background', 'foreground', ... when the index has a fixed role
    attribute_effect TEXT,                        -- what the attributes (BRIGHT, CTONE, ...) do to this index, in words
    notes       TEXT,
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    PRIMARY KEY (palette_id, idx)
) STRICT;

CREATE TRIGGER tr_palette_entry_color_ins BEFORE INSERT ON palette_entry
WHEN NOT EXISTS (SELECT 1 FROM palette p JOIN color c ON c.machine_id = p.machine_id
                 WHERE p.id = NEW.palette_id AND c.id = NEW.color_id)
BEGIN
    SELECT RAISE(ABORT, 'palette_entry: the color belongs to another machine');
END;

CREATE TRIGGER tr_palette_entry_color_upd BEFORE UPDATE OF palette_id, color_id ON palette_entry
WHEN NOT EXISTS (SELECT 1 FROM palette p JOIN color c ON c.machine_id = p.machine_id
                 WHERE p.id = NEW.palette_id AND c.id = NEW.color_id)
BEGIN
    SELECT RAISE(ABORT, 'palette_entry: the color belongs to another machine');
END;

-- Which palette and which index a value of a statement selects: COLOR (10) is index 1 of palette P2 in output and index 2 of
-- palette P3 from the keyboard, ... One row per (entry, value, palette). The index must exist in the palette.
CREATE TABLE palette_selector (
    entry_id     INTEGER NOT NULL REFERENCES entry(id),
    value        INTEGER NOT NULL,                      -- the value written in the statement
    palette_id   INTEGER NOT NULL REFERENCES palette(id) ON DELETE CASCADE,
    color_index  INTEGER NOT NULL,
    notes        TEXT,
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    PRIMARY KEY (entry_id, value, palette_id),
    FOREIGN KEY (palette_id, color_index) REFERENCES palette_entry(palette_id, idx)
) STRICT;

-- ---------------------------------------------------------------------
-- 6. SYNTACTIC LEVEL: ENTRIES AND FORMS
-- ---------------------------------------------------------------------

CREATE TABLE category (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,          -- STATEMENT, FUNCTION, OPERATOR, ... (no COMMAND: see entry.usage_mode)
    name        TEXT    NOT NULL
) STRICT;

-- Operator classes (shared vocabulary, does not follow the layers). The
-- class belongs to the form: the same symbol can be arithmetic and string
-- (+), or bitwise, logical or conditional (AND) depending on the dialect.
CREATE TABLE operator_class (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,          -- ARITHMETIC, BITWISE, CONDITIONAL, INDIRECTION, FUNCTION_CALL, ...
    name        TEXT    NOT NULL,
    position    INTEGER NOT NULL DEFAULT 1,       -- display order
    description TEXT
) STRICT;

CREATE TABLE entry (
    id                INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    layer_id          INTEGER NOT NULL REFERENCES layer(id),
    name              TEXT    NOT NULL COLLATE NOCASE,  -- 'ON...GOTO', 'MID$'
    category_id       INTEGER NOT NULL REFERENCES category(id),
    operation         TEXT    NOT NULL DEFAULT 'ADD'
                      CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id      INTEGER REFERENCES entry(id),
    description       TEXT,
    difference_notes  TEXT,                       -- what changes from redefines_id
    notes             TEXT,
    -- Where the entry can be used: DIRECT (typed without a line number only),
    -- PROGRAM (only in a program line), BOTH; NULL = not known. To be judged
    -- dialect by dialect: the category (COMMAND / STATEMENT) is the manual's
    -- classification and does not say it.
    usage_mode        TEXT    CHECK (usage_mode IN ('DIRECT','PROGRAM','BOTH')),
    -- 0 = the interpreter recognises the keyword (it has a token) but the entry
    -- does nothing useful (accepted with no effect, error, crash...); the effect
    -- goes in description/notes. Differences between versions pass through the
    -- layers: each layer's entry has its own value.  1 = implemented (default).
    implemented       INTEGER NOT NULL DEFAULT 1 CHECK (implemented IN (0,1)),
    -- 1 = the statement cannot cause errors (checked on the source): the site writes "This statement cannot cause
    -- errors." 0 = errors not recorded or recorded in entry_error. An entry with no_errors = 1 must have no
    -- entry_error row (view v_entry_no_errors_problem).
    no_errors         INTEGER NOT NULL DEFAULT 0 CHECK (no_errors IN (0,1)),
    -- 1 = the entry is only a container of other entries (DOS: each command has its own entry): it has no form of its
    -- own; the page lists the entries whose parent_id is this one. See v_container_problem.
    container         INTEGER NOT NULL DEFAULT 0 CHECK (container IN (0,1)),
    -- The container entry this entry belongs to (a command of DOS has parent_id = the entry DOS). NULL = none.
    parent_id         INTEGER REFERENCES entry(id),
    UNIQUE (layer_id, name, category_id),
    CHECK (operation = 'ADD' OR redefines_id IS NOT NULL)
) STRICT;

-- Each form has its own syntax tree (syntax_node with form_id and
-- parent_id NULL = root). What changes the ACTION is a form of its own;
-- what only changes the way of writing is a choice inside the tree.
CREATE TABLE syntax_form (
    id                    INTEGER PRIMARY KEY,
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    entry_id              INTEGER NOT NULL REFERENCES entry(id) ON DELETE CASCADE,
    position              INTEGER NOT NULL DEFAULT 1,
    title                 TEXT,                   -- 'Arc', 'Filled box'
    description           TEXT,
    original_syntax       TEXT,                   -- as written in the manual
    -- returned value (functions, operators, system variables)
    -- 0 = the function produces an effect (output, cursor movement: TAB, SPC) and returns no value: the site writes
    -- "Returns: no value"; return_type_id and return_min/max must then be empty (view v_returns_value_problem).
    returns_value         INTEGER NOT NULL DEFAULT 1 CHECK (returns_value IN (0,1)),
    return_type_id        INTEGER REFERENCES data_type(id),
    return_min            REAL,
    return_max            REAL,
    return_min_inclusive  INTEGER NOT NULL DEFAULT 1 CHECK (return_min_inclusive IN (0,1)),
    return_max_inclusive  INTEGER NOT NULL DEFAULT 1 CHECK (return_max_inclusive IN (0,1)),
    -- operators: precedence in the dialect (higher number = evaluated first,
    -- as in the manuals; e.g. ZX80: ** 10 ... OR 2). It belongs to the form
    -- because the same symbol can have different precedences (unary - 9,
    -- binary - 6).
    precedence            INTEGER CHECK (precedence IS NULL OR precedence >= 1),
    -- LEFT / RIGHT at equal precedence; NONE = not applicable (unary operators, NOT, the parentheses): a NULL means
    -- "not recorded", NONE is a statement
    associativity         TEXT    CHECK (associativity IN ('LEFT','RIGHT','NONE')),
    operator_class_id     INTEGER REFERENCES operator_class(id),
    evidence              TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    UNIQUE (entry_id, position)
) STRICT;

-- Why the syntax of the manual (syntax_form.original_syntax) differs from the one rebuilt from the tree (user decision 2026-12-28):
-- one row per form that has an explanation, with its own evidence and verified. The comparison itself is made by the site; this
-- table holds what is known about the difference and how it is known (a reading of the manual: MANUAL; a run on the reference
-- machine: TESTED; a deduction: INFERRED). Source of the row: fact_source ('syntax_difference', id) or `[N] locator` in the text.
CREATE TABLE syntax_difference (
    id          INTEGER PRIMARY KEY,
    form_id     INTEGER NOT NULL UNIQUE REFERENCES syntax_form(id) ON DELETE CASCADE,
    -- MANUAL_ERROR: the manual is wrong (the machine does otherwise); MANUAL_OMISSION: the manual leaves out something the
    -- machine accepts; NOTATION: same syntax written in another notation; VERSION: the manual describes another version of
    -- the dialect or ROM; EXAMPLE: the manual prints a worked example or a typical statement where the rebuilt syntax names the
    -- parts (the manual column is not a syntax); OTHER: say it in the description (a case that needs OTHER often means the list
    -- should grow: tell Organizzazione del database).
    kind        TEXT    NOT NULL CHECK (kind IN ('MANUAL_ERROR','MANUAL_OMISSION','NOTATION','VERSION','EXAMPLE','OTHER')),
    description TEXT    NOT NULL,               -- English, plain words: what differs and what the machine does (a test case id if tested)
    evidence    TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified    INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1))   -- 0 = to be verified; only the user sets 1
) STRICT;

-- Table of numbers read by the function tab(i) of freq_expression (COMX-35: the divisors of the seven notes in the ROM table),
-- position 1-based. Each number has its own evidence and source ('musical_note_divisor', id: ROM address in the location).
CREATE TABLE musical_note_divisor (
    id          INTEGER PRIMARY KEY,
    rule_id     INTEGER NOT NULL REFERENCES musical_note_rule(id) ON DELETE CASCADE,
    position    INTEGER NOT NULL CHECK (position >= 1),
    divisor     REAL    NOT NULL,
    evidence    TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified    INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),
    UNIQUE (rule_id, position)
) STRICT;

-- Macro languages (DIALECT scope; user decision 2026-12-29): statements whose string parameter holds a program in a small
-- language of its own (DRAW and PLAY of the Dragon / Tandy Color BASIC). kind GRAPHICS or MUSIC. The syntax of the whole string
-- is a syntax_node tree owned by macro_language_id (typically REPEAT of MACRO_COMMAND nodes; an optional separator is a
-- SEQUENCE of the command and an OPTIONAL LITERAL ';'); the syntax of each command is a tree owned by macro_command_id
-- (single letters in alternatives: a CHOICE of LITERAL nodes). Ranges of the parameters go in the text of the effect.
-- The statements that take the string: macro_language_entry; the parameter points to its language (parameter.macro_language_id).
CREATE TABLE macro_language (
    id            INTEGER PRIMARY KEY,
    layer_id      INTEGER NOT NULL REFERENCES layer(id),
    code          TEXT    NOT NULL,               -- 'DRAW', 'PLAY'
    name          TEXT    NOT NULL,
    kind          TEXT    NOT NULL CHECK (kind IN ('GRAPHICS','MUSIC')),
    description   TEXT,                           -- Markdown: what the string means, case, separators
    example       TEXT,                           -- one line, e.g. DRAW "BM10,10;R20D20L20U20"
    operation     TEXT    NOT NULL DEFAULT 'ADD' CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id  INTEGER REFERENCES macro_language(id),
    evidence      TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified      INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (layer_id, code)
) STRICT;

-- The statements (entries) that take a string in this language.
CREATE TABLE macro_language_entry (
    macro_language_id INTEGER NOT NULL REFERENCES macro_language(id) ON DELETE CASCADE,
    entry_id          INTEGER NOT NULL REFERENCES entry(id),
    PRIMARY KEY (macro_language_id, entry_id)
) STRICT, WITHOUT ROWID;

CREATE TABLE macro_command (
    id                INTEGER PRIMARY KEY,
    macro_language_id INTEGER NOT NULL REFERENCES macro_language(id) ON DELETE CASCADE,
    position          INTEGER NOT NULL CHECK (position >= 1),
    code              TEXT    NOT NULL,           -- the letters as written: 'R', 'M', 'BM'
    name              TEXT    NOT NULL,
    description       TEXT,                       -- the effect, with the ranges ("n from 0 to 3")
    musical_note_rule_id INTEGER REFERENCES musical_note_rule(id),   -- MUSIC: the command names a note of the Musical notes of the layer (optional)
    evidence          TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified          INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),
    UNIQUE (macro_language_id, position)
) STRICT;

-- Macro languages of a dialect, rebuilt from its layers.
CREATE VIEW v_dialect_macro_language AS
WITH candidates AS (
    SELECT dl.dialect_id, m.id AS macro_language_id, m.layer_id, m.code, m.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, m.code ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN macro_language m ON m.layer_id = dl.layer_id
)
SELECT dialect_id, macro_language_id, layer_id, code
FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

-- Nature of each table of facts, for the ceiling of the evidence (user decision 2026-12-29; Rule T, D-0449: tests are for
-- behaviour, static facts of a dump stay MANUAL). One row for each table that has `evidence`; v_fact_table_gap must be empty.
-- BEHAVIOUR: what the machine does (a test can reach TESTED); STATIC: a fact written in a dump or a datasheet (ceiling MANUAL);
-- DOCUMENT: a fact no test can reach (years, producers, sources, layout of a document). Ceiling of a fact: TESTED when the
-- nature is BEHAVIOUR and the machine has test_means other than NONE, MANUAL otherwise. `area` = group shown on the progress page.
CREATE TABLE fact_table (
    table_name TEXT PRIMARY KEY,
    area       TEXT NOT NULL,
    nature     TEXT NOT NULL CHECK (nature IN ('BEHAVIOUR','STATIC','DOCUMENT')),
    -- How a row of the table reaches a dialect, a machine or a firmware (the progress page counts every fact once):
    -- LAYER (layer_id, then the dialects that stack the layer), ENTRY, FORM, MACHINE, FIRMWARE, CHARSET (through the charset, which
    -- has machine_id), OTHER. For a table with its own layer_id / machine_id / firmware_id / entry_id / form_id parent_table and
    -- parent_column are NULL; otherwise they name the foreign key to follow (column of this table, except where `notes` says the
    -- link goes the other way). When a table has several direct columns, `reaches` names the main one.
    reaches    TEXT NOT NULL CHECK (reaches IN ('LAYER','ENTRY','FORM','MACHINE','FIRMWARE','CHARSET','OTHER')),
    parent_table  TEXT,
    parent_column TEXT,
    notes      TEXT,
    CHECK ((parent_table IS NULL) = (parent_column IS NULL))
) STRICT, WITHOUT ROWID;

-- Tables with an `evidence` column that have no row in fact_table, and rows of fact_table naming no such table. Must be empty.
CREATE VIEW v_fact_table_gap AS
SELECT m.name AS table_name, 'has evidence, no fact_table row' AS problem
FROM sqlite_master m, pragma_table_info(m.name) p
WHERE m.type = 'table' AND p.name = 'evidence' AND m.name NOT IN (SELECT table_name FROM fact_table)
UNION ALL
SELECT f.table_name, 'parent_table of fact_table names no table'
FROM fact_table f
WHERE f.parent_table IS NOT NULL AND NOT EXISTS (SELECT 1 FROM sqlite_master m WHERE m.type = 'table' AND m.name = f.parent_table)
UNION ALL
SELECT f.table_name, 'fact_table row names no table with evidence'
FROM fact_table f
WHERE NOT EXISTS (SELECT 1 FROM sqlite_master m, pragma_table_info(m.name) p WHERE m.type = 'table' AND m.name = f.table_name AND p.name = 'evidence');

-- Must be empty: a column `evidence` (or `<x>_evidence`) with no `verified` (`<x>_verified`) beside it, or a `verified` with no
-- `evidence`. layout_evidence of keyboard is the kind of source of the drawing, not a reliability: it has no verified.
-- The build stops when this view or v_fact_table_gap has rows.
CREATE VIEW v_evidence_verified_gap AS
SELECT m.name AS table_name, p.name AS column_name, 'evidence without verified' AS problem
FROM sqlite_master m, pragma_table_info(m.name) p
WHERE m.type = 'table' AND (p.name = 'evidence' OR p.name GLOB '*_evidence') AND p.name <> 'layout_evidence'
  AND NOT EXISTS (SELECT 1 FROM pragma_table_info(m.name) q WHERE q.name = replace(p.name, 'evidence', 'verified'))
UNION ALL
SELECT m.name, p.name, 'verified without evidence'
FROM sqlite_master m, pragma_table_info(m.name) p
WHERE m.type = 'table' AND (p.name = 'verified' OR p.name GLOB '*_verified')
  AND NOT EXISTS (SELECT 1 FROM pragma_table_info(m.name) q WHERE q.name = replace(p.name, 'verified', 'evidence'));

-- What the reference means of a machine cannot show (user decision 2026-12-29, after the limits of POM1 reported by Apple I): a
-- ceiling lower than TESTED for the facts of a table or of an area (fact_table.area) of a machine whose test_means is EMULATOR
-- (or REAL_MACHINE). Ceiling of a fact = the lowest of the ceiling of its table nature, machine.test_means and the rows below.
-- Exactly one of table_name, area and entry_id (entry_id: the limit concerns one statement or function and the facts that hang on
-- it: its forms, parameters, errors, examples; user decision 2026-12-29). Example (to be entered by the owner, not loaded here): the RAM content at power-on.
-- Source: fact_source ('test_limit', id); the owner of the machine writes the rows (id block of its system).
CREATE TABLE test_limit (
    id          INTEGER PRIMARY KEY,
    machine_id  INTEGER NOT NULL REFERENCES machine(id),
    table_name  TEXT    REFERENCES fact_table(table_name),
    area        TEXT,                                   -- a value of fact_table.area (v_test_limit_problem checks it)
    entry_id    INTEGER REFERENCES entry(id),           -- one statement or function
    ceiling     TEXT    NOT NULL CHECK (ceiling IN ('MANUAL','INFERRED')),
    reason      TEXT    NOT NULL,                       -- English, plain words: what the means cannot show [N] locator
    evidence    TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the limit is known
    verified    INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    CHECK ((table_name IS NOT NULL) + (area IS NOT NULL) + (entry_id IS NOT NULL) = 1)
) STRICT;
CREATE UNIQUE INDEX ux_test_limit ON test_limit(machine_id, COALESCE(table_name, ''), COALESCE(area, ''), COALESCE(entry_id, 0));

-- Must be empty: a test_limit whose area is not an area of fact_table, or on a machine with test_means NONE or not assessed.
CREATE VIEW v_test_limit_problem AS
SELECT t.id, 'area is not an area of fact_table' AS problem FROM test_limit t
WHERE t.area IS NOT NULL AND NOT EXISTS (SELECT 1 FROM fact_table f WHERE f.area = t.area)
UNION ALL
SELECT t.id, 'machine has no means of test (test_means NONE or NULL)' FROM test_limit t
JOIN machine m ON m.id = t.machine_id WHERE m.test_means IS NULL OR m.test_means = 'NONE';

-- Must be empty: a musical_note row with no note (a divisor or period row) in a layer whose rule is not DIVISOR.
CREATE VIEW v_musical_note_problem AS
SELECT n.id, 'no note but the rule of the layer is not DIVISOR' AS problem
FROM musical_note n
WHERE n.note IS NULL
  AND NOT EXISTS (SELECT 1 FROM musical_note_rule r WHERE r.layer_id = n.layer_id AND r.value_kind = 'DIVISOR');

-- Reusable sub-grammars (e.g. the coordinate pair of BASIC 7.0).
CREATE TABLE construct (
    id            INTEGER PRIMARY KEY,
    layer_id      INTEGER NOT NULL REFERENCES layer(id),
    code          TEXT    NOT NULL,               -- 'COORDINATE'
    name          TEXT    NOT NULL,
    description   TEXT,
    operation     TEXT    NOT NULL DEFAULT 'ADD'
                  CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id  INTEGER REFERENCES construct(id),
    evidence      TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified      INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (layer_id, code)
) STRICT;

-- Loops and subroutines in memory (DIALECT scope, follows the layers): how a dialect keeps the state of
-- its control structures while the program runs (FOR/NEXT, GOSUB/RETURN, WHILE, DO, ...).
-- control_structure_kind is the vocabulary (data/base.sql); control_structure is the answer of a dialect,
-- one row per kind the dialect has; the dialect that does not have a kind has no row.
CREATE TABLE control_structure_kind (
    id           INTEGER PRIMARY KEY,
    code         TEXT    NOT NULL UNIQUE,             -- 'FOR', 'GOSUB'
    name         TEXT    NOT NULL,
    description  TEXT,
    position     INTEGER NOT NULL
) STRICT;

CREATE TABLE control_structure (
    id             INTEGER PRIMARY KEY,
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    layer_id       INTEGER NOT NULL REFERENCES layer(id),
    kind_id        INTEGER NOT NULL REFERENCES control_structure_kind(id),
    -- where the state is kept. MACHINE_STACK = the CPU stack shared with the interpreter; BASIC_STACK = a stack
    -- of its own (a separate area); FIXED_TABLE = a table of a fixed number of entries; VARIABLES_AREA = in the
    -- variables (ZX80 FOR: the loop variable holds limit and line); PROGRAM_AREA = in the program text;
    -- NONE = no run-time state is kept (nothing to store); NULL = not known (e.g. a compiler whose internals are not
    -- documented).
    storage        TEXT    CHECK (storage IN ('MACHINE_STACK','BASIC_STACK','FIXED_TABLE','VARIABLES_AREA','PROGRAM_AREA','NONE')),
    location       TEXT,                              -- address or description of where (Markdown)
    frame_size     INTEGER CHECK (frame_size > 0),    -- bytes of one entry; NULL = variable or not known
    -- nesting: FIXED (max_depth levels), MEMORY (only memory limits it), UNLIMITED (no limit at all), NULL = not known
    depth_limit    TEXT    CHECK (depth_limit IN ('FIXED','MEMORY','UNLIMITED')),
    max_depth      INTEGER CHECK (max_depth > 0),
    overflow_error TEXT,                              -- error.code given when the structure cannot be opened (full, no memory)
    underflow_error TEXT,                             -- error.code when it is closed with nothing open (NEXT without FOR)
    variable_kind_id INTEGER REFERENCES variable_kind(id),   -- the frame is a variable: its fields are in variable_layout_field
    description    TEXT,                              -- Markdown
    evidence       TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    operation      TEXT    NOT NULL DEFAULT 'ADD'
                   CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id   INTEGER REFERENCES control_structure(id),
    CHECK ((depth_limit = 'FIXED') = (max_depth IS NOT NULL)),
    UNIQUE (layer_id, kind_id)
) STRICT;

-- The fields of one entry (frame), in order, as for variables and program lines.
CREATE TABLE control_structure_field (
    id                   INTEGER PRIMARY KEY,
    control_structure_id INTEGER NOT NULL REFERENCES control_structure(id) ON DELETE CASCADE,
    position             INTEGER NOT NULL,
    name                 TEXT    NOT NULL,
    offset               INTEGER,                     -- bytes from the start of the entry (NULL = variable)
    size                 INTEGER,                     -- bytes (NULL = variable)
    byte_order           TEXT    CHECK (byte_order IN ('BIG','LITTLE')),
    description          TEXT,
    evidence             TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (control_structure_id, position)
) STRICT;

-- Block structures (DIALECT scope, follows the layers): keywords written on several lines or in several statements
-- that open and close a block or a choice (FOR...NEXT, GOSUB...RETURN, IF...ELSE...ENDIF, SELECT CASE...END SELECT).
-- Not the same as control_structure, which says where the running program keeps the open structure.
-- A part is an entry (the keyword starts a statement: NEXT, ENDIF, CASE); words inside a statement (TO, STEP, THEN)
-- are nodes of the syntax tree and are not parts. Entries in the same position are alternatives (FOR...TO and
-- FOR...TO...STEP open the same structure; LOOP, LOOP WHILE and LOOP UNTIL close DO). A part can name the form of
-- the entry that belongs to the structure (the block form of IF, the GOSUB form of ON).
CREATE TABLE block_structure (
    id           INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    layer_id     INTEGER NOT NULL REFERENCES layer(id),
    code         TEXT    NOT NULL,                   -- 'FOR_NEXT', 'GOSUB_RETURN', 'IF_BLOCK', 'SELECT_CASE'
    name         TEXT    NOT NULL,                   -- 'FOR...NEXT loop'
    kind_id      INTEGER REFERENCES control_structure_kind(id),   -- how it is kept in memory, when it is
    description  TEXT,                               -- Markdown
    operation    TEXT    NOT NULL DEFAULT 'ADD'
                 CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id INTEGER REFERENCES block_structure(id),
    CHECK (operation = 'ADD' OR redefines_id IS NOT NULL),
    UNIQUE (layer_id, code)
) STRICT;

CREATE TABLE block_structure_part (
    id           INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    structure_id INTEGER NOT NULL REFERENCES block_structure(id) ON DELETE CASCADE,
    position     INTEGER NOT NULL CHECK (position >= 1),
    role         TEXT    NOT NULL CHECK (role IN ('OPEN','MIDDLE','CLOSE')),
    entry_id     INTEGER NOT NULL REFERENCES entry(id),
    form_id      INTEGER REFERENCES syntax_form(id),  -- only this form of the entry belongs to the structure
    optional     INTEGER NOT NULL DEFAULT 0 CHECK (optional IN (0,1)),    -- may be missing (ELSE)
    repeatable   INTEGER NOT NULL DEFAULT 0 CHECK (repeatable IN (0,1)),  -- may appear more than once (ELSEIF, CASE)
    notes        TEXT,
    CHECK ((position = 1) = (role = 'OPEN')),
    CHECK (role <> 'OPEN' OR (optional = 0 AND repeatable = 0)),
    UNIQUE (structure_id, position, entry_id, form_id)
) STRICT;
CREATE INDEX idx_block_structure_part_entry ON block_structure_part(entry_id);

-- ---------------------------------------------------------------------
-- 7. PARAMETERS (meaning: limits, conversion, error)
-- ---------------------------------------------------------------------
-- Three different notions of "type":
--  * data_type      the values (ZX80: integer [-32768, 32767], string)
--  * variable_kind  the variables (ZX80: numeric, string, numeric array, loop control)
--  * parameter_kind what is written for a parameter (numeric expression,
--                   string literal, numeric variable name, ...); it is set on
--                   each PARAMETER node of the syntax tree, so the same
--                   parameter can accept several kinds (choices in the tree).
-- The limits of the data type come from data_type; parameter_limit holds
-- the stricter limits imposed by the statement.

-- Parameter types of a dialect (they follow the layers): what can be
-- written where a parameter is expected.
--  LITERAL        literal of the type class (e.g. numeric literal, string literal)
--  EXPRESSION     expression of the type class
--  VARIABLE       name of a variable of variable_kind (NULL = any variable)
--  ARRAY_NAME     name of an array of variable_kind (e.g. DIM A(10): A)
--  ARRAY_ELEMENT  array element, name with subscripts (e.g. B(3))
--  FREE_TEXT      any text kept literally, not parsed: the text of a comment (REM, the remark of Dartmouth), or the
--                 text of a command of a firmware
--  FUNCTION_NAME  name of a user function or procedure being defined or called (DEF FN, DEF FUNC, DEF PROC)
--  PROGRAM_AREA   name of a program area (Casio FX-700P: P0-P9)
--  STATEMENT      a whole statement (e.g. after THEN)
--  CONDITION      expression reduced to a truth value (e.g. after IF): usually
--                 relational, its terms can also be strings (A$="Y"); the value
--                 is read with the dialect's truth test (features TRUE_VALUE,
--                 FALSE_VALUE, TRUTH_TEST) or is a native boolean
CREATE TABLE parameter_kind (
    id                INTEGER PRIMARY KEY,
    -- Owner: a layer (kinds of a dialect) or a firmware (kinds used only by the commands of a firmware,
    -- e.g. the Apple-1 monitor's 'address'); exactly one of the two. Firmware kinds do not follow the layers.
    layer_id          INTEGER REFERENCES layer(id),
    firmware_id       INTEGER REFERENCES firmware(id) ON DELETE CASCADE,
    code              TEXT    NOT NULL,           -- 'NUM_EXPR', 'STR_LITERAL', 'LOOP_VAR'
    name              TEXT    NOT NULL,
    nature            TEXT    NOT NULL CHECK (nature IN
                      ('LITERAL','EXPRESSION','CONDITION','VARIABLE','ARRAY_NAME',
                       'ARRAY_ELEMENT','FREE_TEXT','STATEMENT','FUNCTION_NAME','PROGRAM_AREA')),
    type_class_id     INTEGER REFERENCES type_class(id),      -- LITERAL, EXPRESSION, CONDITION
    variable_kind_id  INTEGER REFERENCES variable_kind(id),   -- VARIABLE, ARRAY_NAME, ARRAY_ELEMENT
    -- Numbers typed in digits (a literal). radix = 2, 8, 10 or 16: the base of the number typed WITHOUT a mark
    -- (NULL = no unmarked form, or not a number typed in digits). A mark that gives the base ('$', '%',
    -- '0x', '&H', a suffix 'H'...) is a row of parameter_kind_base_mark: a mark is optional when the kind also has
    -- a radix (the unmarked form is accepted), required when radix is NULL. digits_kept = N: only the last N
    -- digits typed count, the earlier ones are dropped without an error (Apple-1 monitor: address 4, byte 2);
    -- NULL = all digits count.
    -- Specific literal / expression of ONE data type (suffix = data_type.suffix). NULL = generic: the type class only
    -- ("Numeric literal", "String expression"). Only for the natures LITERAL, EXPRESSION, CONDITION.
    data_type_id      INTEGER REFERENCES data_type(id),
    -- Line number (nature LITERAL or EXPRESSION: a literal in Commodore BASIC, an expression in a computed GOTO) with its
    -- two limits (the range of the program lines of the dialect); the limits of a single statement are in parameter_limit.
    is_line_number    INTEGER NOT NULL DEFAULT 0 CHECK (is_line_number IN (0,1)),
    minimum           INTEGER,
    maximum           INTEGER,
    -- Condition: what the relation gives: BOOLEAN (usable only in the test), INTEGER (a value that can be stored), NUMERIC
    -- (any numeric type, zero is false). NULL = not assessed.
    condition_value   TEXT    CHECK (condition_value IN ('BOOLEAN','INTEGER','NUMERIC')),
    radix             INTEGER CHECK (radix IN (2,8,10,16)),
    digits_kept       INTEGER CHECK (digits_kept > 0),
    notes             TEXT,
    operation         TEXT    NOT NULL DEFAULT 'ADD'
                      CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id      INTEGER REFERENCES parameter_kind(id),
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (layer_id, code),
    UNIQUE (firmware_id, code),
    CHECK ((layer_id IS NULL) <> (firmware_id IS NULL)),
    CHECK (nature NOT IN ('LITERAL','EXPRESSION','CONDITION') OR type_class_id IS NOT NULL),
    CHECK (nature IN ('LITERAL','EXPRESSION','CONDITION') OR type_class_id IS NULL),
    CHECK (nature IN ('VARIABLE','ARRAY_NAME','ARRAY_ELEMENT') OR variable_kind_id IS NULL),
    CHECK (is_line_number = 0 OR nature IN ('LITERAL','EXPRESSION')),
    CHECK (is_line_number = 1 OR (minimum IS NULL AND maximum IS NULL)),
    CHECK (condition_value IS NULL OR nature = 'CONDITION')
) STRICT;

-- Marks that give the base of a number typed in digits: '$' (hexadecimal), '%' (binary), '0x', '&H'... as a
-- prefix, or 'H' as a suffix. One kind can have several (a monitor that takes $FF, 0xFF and 255); the number
-- typed without a mark is in parameter_kind.radix. Digits after the mark are read in the base of the mark.
CREATE TABLE parameter_kind_base_mark (
    parameter_kind_id  INTEGER NOT NULL REFERENCES parameter_kind(id) ON DELETE CASCADE,
    mark               TEXT    NOT NULL CHECK (mark <> ''),
    side               TEXT    NOT NULL DEFAULT 'PREFIX' CHECK (side IN ('PREFIX','SUFFIX')),
    radix              INTEGER NOT NULL CHECK (radix IN (2,8,10,16)),
    case_sensitive     INTEGER NOT NULL DEFAULT 0 CHECK (case_sensitive IN (0,1)),   -- 0x and 0X alike
    -- A mark can also be on a kind of nature EXPRESSION: it then says that the numeric constants written in that kind of
    -- expression can have this prefix (COMX-35: #hh, @hhhh, \bbbbbbbb\); the kind keeps radix 10 for the unmarked form.
    end_mark           TEXT    CHECK (end_mark <> ''),   -- closing mark, after the digits ('\' of \10011010\); PREFIX only
    min_digits         INTEGER CHECK (min_digits > 0),   -- NULL = not limited
    max_digits         INTEGER CHECK (max_digits > 0),
    value_bits         INTEGER CHECK (value_bits > 0),   -- width of the value: 8, 16...; NULL = no limit of its own
    internal_token_id  INTEGER REFERENCES internal_token(id),   -- what the tokenizer writes in the line for this form
    error_code         TEXT,                             -- error for an invalid digit (error.code)
    evidence           TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    notes              TEXT,
    PRIMARY KEY (parameter_kind_id, mark, side),
    CHECK (end_mark IS NULL OR side = 'PREFIX'),
    CHECK (min_digits IS NULL OR max_digits IS NULL OR min_digits <= max_digits)
) STRICT;

CREATE TABLE parameter (
    id                 INTEGER PRIMARY KEY,
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    form_id            INTEGER REFERENCES syntax_form(id) ON DELETE CASCADE,
    construct_id       INTEGER REFERENCES construct(id) ON DELETE CASCADE,
    firmware_command_id INTEGER REFERENCES firmware_command(id) ON DELETE CASCADE,   -- a command of a firmware (monitor)
    macro_command_id   INTEGER REFERENCES macro_command(id) ON DELETE CASCADE,   -- a command of a macro language (the n of DRAW's R n)
    macro_language_id  INTEGER REFERENCES macro_language(id),   -- the parameter is a string that holds a program in this macro language (DRAW, PLAY)
    name               TEXT    NOT NULL,          -- as shown in the syntax
    construct_type_id  INTEGER REFERENCES construct(id),    -- the parameter is a construct
    conversion         TEXT    NOT NULL DEFAULT 'NONE'
                       CHECK (conversion IN ('NONE','TRUNCATE','ROUND')),
    table_kind_id      INTEGER REFERENCES table_kind(id),   -- e.g. COLORS
    error_code         TEXT,                      -- error when out of range (error.code)
    -- line numbers: what happens when the line does not exist
    --   NEXT_LINE  the next existing line is used (ZX80 GO TO, RUN, ...)
    --   ERROR      an error is reported
    missing_line       TEXT    CHECK (missing_line IN ('NEXT_LINE','ERROR')),
    -- 1 = the parameter is a line number (set automatically when missing_line is given). Whether it is written as a
    -- literal or as an expression is told by the parameter kind of its node.
    is_line_number     INTEGER NOT NULL DEFAULT 0 CHECK (is_line_number IN (0,1)),
    description        TEXT,
    evidence           TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    -- exactly one owner: a syntax form, a construct, a firmware command or a macro command
    CHECK ((form_id IS NOT NULL) + (construct_id IS NOT NULL) + (firmware_command_id IS NOT NULL) + (macro_command_id IS NOT NULL) = 1)
) STRICT;

CREATE TABLE parameter_limit (
    id             INTEGER PRIMARY KEY,
    parameter_id   INTEGER NOT NULL REFERENCES parameter(id) ON DELETE CASCADE,
    machine_id     INTEGER REFERENCES machine(id),
    minimum        REAL,
    maximum        REAL,
    min_inclusive  INTEGER NOT NULL DEFAULT 1 CHECK (min_inclusive IN (0,1)),
    max_inclusive  INTEGER NOT NULL DEFAULT 1 CHECK (max_inclusive IN (0,1)),
    notes          TEXT,                           -- limits that depend on the context
    evidence       TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1))   -- 0 = to be verified; only the user sets 1
) STRICT;

-- Discrete, non-contiguous values (e.g. SCREEN 0,1,2).
CREATE TABLE allowed_value (
    id            INTEGER PRIMARY KEY,
    parameter_id  INTEGER NOT NULL REFERENCES parameter(id) ON DELETE CASCADE,
    machine_id    INTEGER REFERENCES machine(id),
    value         TEXT    NOT NULL,
    meaning       TEXT,
    evidence      TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1))   -- 0 = to be verified; only the user sets 1
) STRICT;

-- ---------------------------------------------------------------------
-- 8. SYNTAX TREE (form: how it is written)
-- ---------------------------------------------------------------------
--  SEQUENCE   children one after the other
--  CHOICE     exactly one of the children                  < a | b >
--  OPTIONAL   optional content (one child)                 [ ... ]
--  REPEAT     one child repeated min..max times, with "separator"   ...
--  LIST       all children optional; the separator appears only between
--             present items (separator column, or a first node of the
--             child with only_if_preceded = 1, e.g. <ON | ,>)
--  LITERAL    literal text: , ; ( ) + - D U ...
--  KEYWORD    reference to keyword
--  PARAMETER  reference to parameter, written as parameter_kind (NULL only
--             when the parameter is a construct)
--  CONSTRUCT  inserts the tree of a construct
-- ---------------------------------------------------------------------

CREATE TABLE syntax_node (
    id                INTEGER PRIMARY KEY,
    form_id           INTEGER REFERENCES syntax_form(id) ON DELETE CASCADE,
    construct_id      INTEGER REFERENCES construct(id) ON DELETE CASCADE,
    firmware_command_id INTEGER REFERENCES firmware_command(id) ON DELETE CASCADE,   -- tree of a firmware command
    macro_language_id INTEGER REFERENCES macro_language(id) ON DELETE CASCADE,   -- tree of the whole string of a macro language (a REPEAT of commands)
    macro_command_id  INTEGER REFERENCES macro_command(id) ON DELETE CASCADE,    -- tree of one command of a macro language
    parent_id         INTEGER REFERENCES syntax_node(id) ON DELETE CASCADE,
    position          INTEGER NOT NULL DEFAULT 1,
    kind              TEXT    NOT NULL CHECK (kind IN
                      ('SEQUENCE','CHOICE','OPTIONAL','REPEAT','LIST',
                       'LITERAL','KEYWORD','PARAMETER','CONSTRUCT','COMMAND','MACRO_COMMAND')),
    text              TEXT,
    keyword_id        INTEGER REFERENCES keyword(id),
    parameter_id      INTEGER REFERENCES parameter(id),
    construct_ref_id  INTEGER REFERENCES construct(id),
    command_ref_id    INTEGER REFERENCES firmware_command(id),   -- COMMAND nodes: a command of the same firmware (a line = REPEAT of commands)
    macro_command_ref_id INTEGER REFERENCES macro_command(id),   -- MACRO_COMMAND nodes: 'a command of this language' in the tree of the whole string
    parameter_kind_id INTEGER REFERENCES parameter_kind(id),
    token_id          INTEGER REFERENCES token(id),   -- KEYWORD nodes: the token used here (optional)
    attached          INTEGER NOT NULL DEFAULT 0 CHECK (attached IN (0,1)),
    only_if_preceded  INTEGER NOT NULL DEFAULT 0 CHECK (only_if_preceded IN (0,1)),
    separator         TEXT,
    min_occ           INTEGER,
    max_occ           INTEGER,                    -- NULL = unlimited
    meaning           TEXT,                       -- e.g. '+' = relative position
    notes             TEXT,
    CHECK ((form_id IS NOT NULL) + (construct_id IS NOT NULL) + (firmware_command_id IS NOT NULL) + (macro_language_id IS NOT NULL) + (macro_command_id IS NOT NULL) = 1),
    CHECK (kind <> 'MACRO_COMMAND' OR (macro_command_ref_id IS NOT NULL AND macro_language_id IS NOT NULL)),
    CHECK (kind = 'MACRO_COMMAND'  OR macro_command_ref_id IS NULL),
    CHECK (kind <> 'COMMAND'   OR command_ref_id   IS NOT NULL),
    CHECK (kind <> 'COMMAND'   OR firmware_command_id IS NOT NULL),
    CHECK (kind = 'COMMAND'    OR command_ref_id   IS NULL),
    CHECK (kind <> 'LITERAL'   OR text             IS NOT NULL),
    CHECK (kind <> 'KEYWORD'   OR keyword_id       IS NOT NULL),
    CHECK (kind <> 'PARAMETER' OR parameter_id     IS NOT NULL),
    CHECK (kind <> 'CONSTRUCT' OR construct_ref_id IS NOT NULL),
    CHECK (kind = 'PARAMETER' OR parameter_kind_id IS NULL),
    CHECK (kind = 'KEYWORD' OR token_id IS NULL),
    UNIQUE (parent_id, position)
) STRICT;
-- The token of a KEYWORD node must belong to the node's keyword.
-- The command of a COMMAND node must belong to the same firmware as the tree it is in.
CREATE TRIGGER tr_node_command BEFORE INSERT ON syntax_node
WHEN NEW.command_ref_id IS NOT NULL
 AND (SELECT firmware_id FROM firmware_command WHERE id = NEW.command_ref_id)
     IS NOT (SELECT firmware_id FROM firmware_command WHERE id = NEW.firmware_command_id)
BEGIN
    SELECT RAISE(ABORT, 'syntax_node: command_ref_id belongs to another firmware');
END;
CREATE TRIGGER tr_node_token BEFORE INSERT ON syntax_node
WHEN NEW.token_id IS NOT NULL
 AND (SELECT keyword_id FROM token WHERE id = NEW.token_id) IS NOT NEW.keyword_id
BEGIN
    SELECT RAISE(ABORT, 'syntax_node: token_id belongs to another keyword');
END;
CREATE UNIQUE INDEX ux_root_form      ON syntax_node(form_id)      WHERE parent_id IS NULL AND form_id IS NOT NULL;
CREATE UNIQUE INDEX ux_root_construct ON syntax_node(construct_id) WHERE parent_id IS NULL AND construct_id IS NOT NULL;
CREATE UNIQUE INDEX ux_root_macro_language ON syntax_node(macro_language_id) WHERE parent_id IS NULL AND macro_language_id IS NOT NULL;
CREATE UNIQUE INDEX ux_root_macro_command ON syntax_node(macro_command_id) WHERE parent_id IS NULL AND macro_command_id IS NOT NULL;
CREATE UNIQUE INDEX ux_root_firmware_command ON syntax_node(firmware_command_id) WHERE parent_id IS NULL AND firmware_command_id IS NOT NULL;
CREATE INDEX ix_node_parent ON syntax_node(parent_id);

-- ---------------------------------------------------------------------
-- 9. ACTIONS (equivalences between dialects)
-- ---------------------------------------------------------------------

CREATE TABLE action_group (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,          -- 'GRAPHICS', 'FLOW', 'SOUND'
    name        TEXT    NOT NULL
) STRICT;

CREATE TABLE action (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,          -- 'PLOT_LINE'
    name        TEXT    NOT NULL,
    group_id    INTEGER REFERENCES action_group(id),
    description TEXT,
    -- Family of an operation done on different media: TAPE_PROG_SAVE, DISK_PROG_SAVE and LINK_PROG_SAVE have the family
    -- 'PROG_SAVE'. Two actions of the same family are the same operation on different devices: the views of the
    -- translator give an exact equivalence for the same action and a near one (v_equivalence_near) for the same family.
    family      TEXT CHECK (family IS NULL OR (family GLOB '[A-Z]*' AND family NOT GLOB '*[^A-Z0-9_]*')),   -- upper case, digits, underscore (user decision 2026-12-27)
    -- Not NULL = the action is being replaced: the text says by which. The links of the generators move to the new
    -- codes; view v_deprecated_action_use lists what still points here. The row is deleted when nothing does.
    deprecated  TEXT
) STRICT;

-- Tables of the dialect that an entry uses, found automatically (view
-- v_entry_table_kind) from:
--   PARAMETER: a parameter that points to a table kind (parameter.table_kind_id),
--              e.g. a color, a musical note, the code of a redefined character;
--   ACTION:    an action of the form, through action_table_kind (shared rules
--              in data/base.sql), e.g. STR_CHR -> character codes;
--   OPERATOR:  a form with an operator precedence -> operator precedence;
--   MANUAL:    form_table_kind, for the cases the rules cannot see
--              (e.g. GW-BASIC INKEY$ also returns keyboard codes).
CREATE TABLE action_table_kind (
    action_id      INTEGER NOT NULL REFERENCES action(id),
    table_kind_id  INTEGER NOT NULL REFERENCES table_kind(id),
    PRIMARY KEY (action_id, table_kind_id)
) STRICT;

CREATE TABLE form_table_kind (
    form_id        INTEGER NOT NULL REFERENCES syntax_form(id) ON DELETE CASCADE,
    table_kind_id  INTEGER NOT NULL REFERENCES table_kind(id),
    notes          TEXT,
    PRIMARY KEY (form_id, table_kind_id)
) STRICT;

CREATE TABLE form_action (
    form_id     INTEGER NOT NULL REFERENCES syntax_form(id) ON DELETE CASCADE,
    action_id   INTEGER NOT NULL REFERENCES action(id),
    coverage    TEXT    NOT NULL DEFAULT 'FULL' CHECK (coverage IN ('FULL','PARTIAL')),
    notes       TEXT,                             -- e.g. 'relative coordinates'
    -- Only for the action SYS_MONITOR: the firmware (kind MONITOR) that the statement starts; the site links to its
    -- section of the machine page. NULL = not recorded (gap). See v_monitor_link_problem / v_monitor_link_gap.
    firmware_id INTEGER REFERENCES firmware(id),
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    PRIMARY KEY (form_id, action_id)
) STRICT;

-- A form shared by several layers (inherited unchanged) can need a different note in each: the behaviour of
-- the token is not the same in every version. form_action.notes is the note for every layer; a row here
-- replaces it for one layer and, as for the other tables that follow the layers, the last layer of the
-- dialect wins (view v_dialect_form_action_note). Shown by the site; the fallback is form_action.notes.
CREATE TABLE form_action_note (
    form_id     INTEGER NOT NULL,
    action_id   INTEGER NOT NULL,
    layer_id    INTEGER NOT NULL REFERENCES layer(id),
    notes       TEXT    NOT NULL,
    PRIMARY KEY (form_id, action_id, layer_id),
    FOREIGN KEY (form_id, action_id) REFERENCES form_action(form_id, action_id) ON DELETE CASCADE
) STRICT;

-- ---------------------------------------------------------------------
-- 10. MANUAL CONTENTS
-- ---------------------------------------------------------------------

-- Usage examples: ideally one or more for every entry.
CREATE TABLE example (
    id               INTEGER PRIMARY KEY,
    entry_id         INTEGER NOT NULL REFERENCES entry(id) ON DELETE CASCADE,
    form_id          INTEGER REFERENCES syntax_form(id),   -- form shown, if relevant
    machine_id       INTEGER REFERENCES machine(id),       -- machine, if relevant
    position         INTEGER NOT NULL DEFAULT 1,
    title            TEXT,
    description      TEXT,
    code             TEXT    NOT NULL,                     -- example code (one or more lines)
    expected_result  TEXT,                                 -- what appears on screen, or what happens
    -- 0 = to be verified (e.g. on an emulator); every example written by
    -- Claude starts at 0 and only the editor sets it to 1
    -- how the expected_result is known: MANUAL (printed in a source), TESTED (run on the machine or an emulator),
    -- INFERRED (deduced); NULL = not assessed
    evidence         TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified         INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1))
) STRICT;

-- Related entries (SEE_ALSO). The keywords that open and close a block are in block_structure / block_structure_part.
CREATE TABLE reference (
    entry_id          INTEGER NOT NULL REFERENCES entry(id) ON DELETE CASCADE,
    related_entry_id  INTEGER NOT NULL REFERENCES entry(id) ON DELETE CASCADE,
    kind              TEXT    NOT NULL DEFAULT 'SEE_ALSO'
                      CHECK (kind IN ('SEE_ALSO')),
    PRIMARY KEY (entry_id, related_entry_id, kind)
) STRICT;

-- Where a fact comes from: the ONE place for the source of a row (user decision 2026-12-27: free texts carry no source name or
-- section). One row = one source of one row; several sources per row allowed. The row is named by `table_name` plus
-- `row_id` (the `id` of the row) or, for the tables whose key is composite or is not `id`, by `row_key` = the key columns
-- in primary-key order joined by '/' (form_action: '<form_id>/<action_id>'; key_position_evidence: '<machine_id>').
-- There is no foreign key on the row: v_fact_source_problem catches a dangling pointer. Page and location follow the rule of
-- v_page_location_problem. Every table with an `evidence` column can have rows here (the closed list below). A MANUAL row
-- needs at least one: v_fact_source_gap is the work list. Not used: the lineage tables (their own *_source tables).
-- The tables have no source columns of their own (removed 2026-12-28, after the copy of the old values; D-0470): the source of a row is here.
CREATE TABLE fact_source (
    id          INTEGER PRIMARY KEY,
    table_name  TEXT    NOT NULL CHECK (table_name IN (
    'abbreviation','allowed_value','attribute','block_structure',
    'block_structure_part','card_code','character_code','character_mode',
    'charset_display','code_attribute','color','color_space',
    'construct','control_structure','control_structure_field','data_type','device_code',
    'editor_config','editor_config_switch','editor_row','entry',
    'entry_error','error','error_rule','example',
    'feature','firmware','firmware_access','firmware_command',
    'firmware_language_command','firmware_rom_area','firmware_state','form_conversion',
    'function_call_precedence','glyph','hardware_module','internal_token',
    'key_code','keyboard','keyboard_no_key','key_read_method','layer','keyword','machine',
    'machine_market','machine_peripheral','memory_area','memory_pointer',
    'macro_command','macro_language','musical_note','musical_note_divisor','musical_note_rule','palette','parameter','parameter_kind',
    'parameter_limit','procedure','program_layout_field','screen_code',
    'syntax_difference','syntax_form','test_limit','token','type_declaration','variable_kind',
    'variable_layout_field','firmware_command_action','firmware_command_state','firmware_error_command',
    'firmware_ignored_code','firmware_input_key','form_action','key_position_evidence',
    'machine_dialect','machine_hardware_module','palette_entry','palette_selector',
    'parameter_kind_base_mark','procedure_action','procedure_step'
    )),
    row_id      INTEGER,
    row_key     TEXT,
    source_id   INTEGER NOT NULL REFERENCES source(id),
    page        TEXT,
    location    TEXT,   -- ch. 6, sec. 3.2, App. B, Tab. 2, Fig. 12, @ $E9AA (canonical abbreviations, see v_page_location_problem)
    notes       TEXT,
    CHECK ((row_id IS NULL) <> (row_key IS NULL)),
    CHECK ((table_name IN ('firmware_command_action','firmware_command_state','firmware_error_command','firmware_ignored_code','firmware_input_key','form_action','key_position_evidence','machine_dialect','machine_hardware_module','palette_entry','palette_selector','parameter_kind_base_mark','procedure_action','procedure_step')) = (row_key IS NOT NULL))
) STRICT;
CREATE UNIQUE INDEX ux_fact_source ON fact_source(table_name, COALESCE(row_id, row_key), source_id, COALESCE(page, ''), COALESCE(location, ''));

-- ---------------------------------------------------------------------
-- 11. LINEAGE (genealogy of all BASIC dialects, documented or not)
-- ---------------------------------------------------------------------
-- A separate level from "dialect": a dialect is documented (layers, entries,
-- machines); a lineage node is any BASIC of the genealogy, documented or not.
-- lineage_node.dialect_id links the two when the encyclopedia covers it.
-- The data comes from the taxonomy exports (data/sources/lineage/*.csv,
-- generator data/lineage.py). Status of a fact read on a source:
--   VERIFIED (read on a source, date in verified_on), UNVERIFIED, DOUBT
--   (stated by a source but disputed or only probable).
-- This axis is not "evidence" nor "verified": those say whether a syntax
-- fact was tested; this one says whether the genealogy was read on a source.

-- Families of the tree (6a..6d under 6).
CREATE TABLE lineage_family (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,          -- '0', '6c', '11b'
    name        TEXT    NOT NULL,
    parent_id   INTEGER REFERENCES lineage_family(id),
    position    INTEGER NOT NULL,
    notes       TEXT
) STRICT;

-- Nodes. level: DIALECT, VERSION (of a dialect), EXTENSION (or tool built on
-- a dialect), STANDARD (a specification, never linked to a dialect).
-- Years: year_from/year_to for plain years; any other wording in year_text.
CREATE TABLE lineage_node (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,
    name        TEXT    NOT NULL,
    name_it     TEXT,                             -- Italian name, when it differs
    level       TEXT    NOT NULL CHECK (level IN ('DIALECT','VERSION','EXTENSION','STANDARD')),
    family_id   INTEGER NOT NULL REFERENCES lineage_family(id),
    year_from   INTEGER,
    year_to     INTEGER,
    year_text   TEXT,
    status      TEXT    NOT NULL DEFAULT 'UNVERIFIED'
                CHECK (status IN ('VERIFIED','UNVERIFIED','DOUBT')),
    verified_on TEXT,                             -- ISO date
    dialect_id  INTEGER UNIQUE REFERENCES dialect(id),
    name_basis  TEXT    CHECK (name_basis IN ('MANUAL','BANNER','COMMON_USE','ASSIGNED')),
                                                  -- what the node name rests on: title page or text of a manual, start-up banner, use in the literature or community, a name we chose
    source_note TEXT,                             -- free text: sources of the row
    notes       TEXT,
    CHECK (dialect_id IS NULL OR level <> 'STANDARD'),
    CHECK (verified_on IS NULL OR status = 'VERIFIED'),
    CHECK (year_to IS NULL OR year_from IS NULL OR year_to >= year_from)
) STRICT;
CREATE INDEX idx_lineage_node_family ON lineage_node(family_id);

-- Descent only (parent -> child). A node can have several parents.
-- kind: DESCENT (not specified), VERSION (next version), INHERITED_CODE,
-- PORT, REWRITE (same code rewritten), LICENSED (adapted under licence).
-- Everything that is not descent goes to lineage_relation.
CREATE TABLE lineage_edge (
    parent_id   INTEGER NOT NULL REFERENCES lineage_node(id) ON DELETE CASCADE,
    child_id    INTEGER NOT NULL REFERENCES lineage_node(id) ON DELETE CASCADE,
    kind        TEXT    NOT NULL DEFAULT 'DESCENT'
                CHECK (kind IN ('DESCENT','VERSION','INHERITED_CODE','PORT','REWRITE','LICENSED')),
    status      TEXT    NOT NULL DEFAULT 'UNVERIFIED'
                CHECK (status IN ('VERIFIED','UNVERIFIED','DOUBT')),
    notes       TEXT,
    PRIMARY KEY (parent_id, child_id),
    CHECK (parent_id <> child_id)
) STRICT;
CREATE INDEX idx_lineage_edge_child ON lineage_edge(child_id);

-- No cycles: the new child must not already be an ancestor of the new parent.
CREATE TRIGGER tr_lineage_edge_no_cycle BEFORE INSERT ON lineage_edge
WHEN EXISTS (
    WITH RECURSIVE up (id) AS (
        SELECT NEW.parent_id
        UNION
        SELECT e.parent_id FROM lineage_edge e JOIN up ON e.child_id = up.id
    )
    SELECT 1 FROM up WHERE id = NEW.child_id)
BEGIN
    SELECT RAISE(ABORT, 'lineage_edge: this edge would close a cycle');
END;
CREATE TRIGGER tr_lineage_edge_no_cycle_upd BEFORE UPDATE OF parent_id, child_id ON lineage_edge
WHEN EXISTS (
    WITH RECURSIVE up (id) AS (
        SELECT NEW.parent_id
        UNION
        SELECT e.parent_id FROM lineage_edge e JOIN up ON e.child_id = up.id
        WHERE NOT (e.parent_id = OLD.parent_id AND e.child_id = OLD.child_id)
    )
    SELECT 1 FROM up WHERE id = NEW.child_id)
BEGIN
    SELECT RAISE(ABORT, 'lineage_edge: this edge would close a cycle');
END;

-- Relations that are not descent. Directed: INFLUENCE (a influenced b),
-- CONFORMS_TO (dialect a follows standard b). Symmetric, stored once:
-- COMPATIBLE, SAME_HARDWARE, HOMONYM.
CREATE TABLE lineage_relation (
    id          INTEGER PRIMARY KEY,
    node_a_id   INTEGER NOT NULL REFERENCES lineage_node(id) ON DELETE CASCADE,
    node_b_id   INTEGER NOT NULL REFERENCES lineage_node(id) ON DELETE CASCADE,
    kind        TEXT    NOT NULL
                CHECK (kind IN ('INFLUENCE','CONFORMS_TO','COMPATIBLE','SAME_HARDWARE','HOMONYM')),
    status      TEXT    NOT NULL DEFAULT 'UNVERIFIED'
                CHECK (status IN ('VERIFIED','UNVERIFIED','DOUBT')),
    notes       TEXT,
    UNIQUE (node_a_id, node_b_id, kind),
    CHECK (node_a_id <> node_b_id)
) STRICT;
CREATE TRIGGER tr_lineage_relation_symmetric BEFORE INSERT ON lineage_relation
WHEN NEW.kind IN ('COMPATIBLE','SAME_HARDWARE','HOMONYM')
 AND EXISTS (SELECT 1 FROM lineage_relation r
             WHERE r.kind = NEW.kind AND r.node_a_id = NEW.node_b_id AND r.node_b_id = NEW.node_a_id)
BEGIN
    SELECT RAISE(ABORT, 'lineage_relation: this symmetric relation is already stored the other way round');
END;
CREATE TRIGGER tr_lineage_relation_standard BEFORE INSERT ON lineage_relation
WHEN NEW.kind = 'CONFORMS_TO'
 AND (SELECT level FROM lineage_node WHERE id = NEW.node_b_id) <> 'STANDARD'
BEGIN
    SELECT RAISE(ABORT, 'lineage_relation: CONFORMS_TO must point to a STANDARD node');
END;

-- Groups of unrelated nodes that share a genre (e.g. Business BASIC).
-- Membership says nothing about descent.
CREATE TABLE lineage_group (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,
    name        TEXT    NOT NULL,
    description TEXT
) STRICT;

CREATE TABLE lineage_group_member (
    group_id    INTEGER NOT NULL REFERENCES lineage_group(id) ON DELETE CASCADE,
    node_id     INTEGER NOT NULL REFERENCES lineage_node(id) ON DELETE CASCADE,
    status      TEXT    NOT NULL DEFAULT 'UNVERIFIED'
                CHECK (status IN ('VERIFIED','UNVERIFIED','DOUBT')),
    notes       TEXT,
    PRIMARY KEY (group_id, node_id)
) STRICT;

-- Producers and developers: one row per person or organization, with the
-- canonical name. Renamed companies stay separate parties; a chain of owners
-- is several PRODUCER rows ordered by position.
-- (machine.manufacturer and dialect.author stay as display text.)
CREATE TABLE party (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,          -- P_... person, O_... organization
    name        TEXT    NOT NULL,
    kind        TEXT    NOT NULL CHECK (kind IN ('PERSON','ORGANIZATION')),
    notes       TEXT
) STRICT;

CREATE TABLE lineage_node_party (
    node_id     INTEGER NOT NULL REFERENCES lineage_node(id) ON DELETE CASCADE,
    party_id    INTEGER NOT NULL REFERENCES party(id),
    role        TEXT    NOT NULL CHECK (role IN ('PRODUCER','DEVELOPER')),
    position    INTEGER NOT NULL DEFAULT 1 CHECK (position >= 1),
    notes       TEXT,
    PRIMARY KEY (node_id, party_id, role)
) STRICT;
CREATE INDEX idx_lineage_node_party_party ON lineage_node_party(party_id);

-- Producers and developers of a layer (user decision 2026-12-27: the free-text author of dialects and layers is replaced by
-- the parties of the genealogy). Same roles and party table as lineage_node_party; the parties of a DIALECT are those of its
-- genealogy node (v_dialect_party). A party that is missing is added to the party table by the chat Tassonomia.
CREATE TABLE layer_party (
    layer_id    INTEGER NOT NULL REFERENCES layer(id) ON DELETE CASCADE,
    party_id    INTEGER NOT NULL REFERENCES party(id),
    role        TEXT    NOT NULL CHECK (role IN ('PRODUCER','DEVELOPER')),
    position    INTEGER NOT NULL DEFAULT 1 CHECK (position >= 1),
    notes       TEXT,
    PRIMARY KEY (layer_id, party_id, role)
) STRICT;
CREATE INDEX idx_layer_party_party ON layer_party(party_id);

-- Producers and developers of a dialect, read from its node of the genealogy (lineage_node.dialect_id).
CREATE VIEW v_dialect_party AS
SELECT n.dialect_id, x.party_id, p.name AS party_name, p.kind AS party_kind, x.role, x.position
FROM lineage_node n JOIN lineage_node_party x ON x.node_id = n.id JOIN party p ON p.id = x.party_id
WHERE n.dialect_id IS NOT NULL;

-- Work list of the migration: dialects whose node has no party at all, producer or developer (or no node; user/Tassonomia 2026-12-27: a producer alone is enough when no source names a developer), layers with an author text and no layer_party.
CREATE VIEW v_dialect_party_gap AS
SELECT d.id AS dialect_id, d.code, d.author AS old_author
FROM dialect d
WHERE NOT EXISTS (SELECT 1 FROM v_dialect_party v WHERE v.dialect_id = d.id);

CREATE VIEW v_layer_party_gap AS
SELECT l.id AS layer_id, l.code, l.author AS old_author
FROM layer l
WHERE l.author IS NOT NULL AND NOT EXISTS (SELECT 1 FROM layer_party lp WHERE lp.layer_id = l.id);

-- Reserves of the tree: open doubts on the derivation of one or more nodes,
-- numbered as in the tree. (open_question accepts only a layer or a machine.)
CREATE TABLE lineage_reserve (
    id          INTEGER PRIMARY KEY,
    number      INTEGER NOT NULL UNIQUE,
    text        TEXT    NOT NULL,
    resolved    INTEGER NOT NULL DEFAULT 0 CHECK (resolved IN (0,1)),
    notes       TEXT
) STRICT;

CREATE TABLE lineage_reserve_node (
    reserve_id  INTEGER NOT NULL REFERENCES lineage_reserve(id) ON DELETE CASCADE,
    node_id     INTEGER NOT NULL REFERENCES lineage_node(id) ON DELETE CASCADE,
    PRIMARY KEY (reserve_id, node_id)
) STRICT;

-- Every ancestor of every node, through descent edges.
-- depth = shortest number of edges; status = the best path: VERIFIED if one
-- path has only verified edges, else UNVERIFIED if one path has no doubtful
-- edge, else DOUBT. Descendants of X: WHERE ancestor_id = X.
-- Sources of the facts of the lineage, one row per fact and source (C9). `source` is the shared table of sources;
-- the free text lineage_node.source_note stays until the migration is complete. A node or an edge without rows
-- has no structured source (never an invented one): see the views v_lineage_node_no_source and v_lineage_edge_no_source.
CREATE TABLE lineage_node_source (
    id         INTEGER PRIMARY KEY,
    node_id    INTEGER NOT NULL REFERENCES lineage_node(id) ON DELETE CASCADE,
    source_id  INTEGER NOT NULL REFERENCES source(id),
    fact       TEXT    NOT NULL CHECK (fact IN ('EXISTENCE','YEAR','AUTHOR','PRODUCER','OTHER')),
    page       TEXT,
    location TEXT,   -- place in the source that is not a page: ch. 6, sec. 3.2, App. B, Tab. 2, Fig. 12, @ $E9AA (canonical abbreviations, see v_page_location_problem)
    notes      TEXT,
    CHECK (fact <> 'OTHER' OR notes IS NOT NULL)      -- OTHER must say which fact
) STRICT;
CREATE UNIQUE INDEX ux_lineage_node_source ON lineage_node_source(node_id, source_id, fact, COALESCE(page, ''));

-- The source of an ancestry: the edge as a whole (its `kind` says which relation).
CREATE TABLE lineage_edge_source (
    id         INTEGER PRIMARY KEY,
    parent_id  INTEGER NOT NULL,
    child_id   INTEGER NOT NULL,
    source_id  INTEGER NOT NULL REFERENCES source(id),
    page       TEXT,
    location TEXT,   -- place in the source that is not a page: ch. 6, sec. 3.2, App. B, Tab. 2, Fig. 12, @ $E9AA (canonical abbreviations, see v_page_location_problem)
    notes      TEXT,
    FOREIGN KEY (parent_id, child_id) REFERENCES lineage_edge(parent_id, child_id) ON DELETE CASCADE
) STRICT;
CREATE UNIQUE INDEX ux_lineage_edge_source ON lineage_edge_source(parent_id, child_id, source_id, COALESCE(page, ''));

-- Migration progress: VERIFIED nodes and edges that still have no structured source.
CREATE VIEW v_lineage_node_no_source AS
SELECT n.id, n.code, n.name, n.level, n.source_note
FROM lineage_node n
WHERE n.status = 'VERIFIED' AND NOT EXISTS (SELECT 1 FROM lineage_node_source s WHERE s.node_id = n.id);

CREATE VIEW v_lineage_edge_no_source AS
SELECT e.parent_id, e.child_id, p.code AS parent_code, c.code AS child_code, e.kind
FROM lineage_edge e
JOIN lineage_node p ON p.id = e.parent_id
JOIN lineage_node c ON c.id = e.child_id
WHERE e.status = 'VERIFIED' AND NOT EXISTS (
    SELECT 1 FROM lineage_edge_source s WHERE s.parent_id = e.parent_id AND s.child_id = e.child_id);

-- Rows whose source is a placeholder (not a real source): the tree itself, a web search with no page, a
-- Wikipedia article not named. Recognised by the title written by the taxonomy chat; to be replaced when a real
-- source is found.
CREATE VIEW v_lineage_weak_source AS
SELECT 'NODE' AS target, n.code AS code, NULL AS child_code, s.id AS source_id, s.title AS source_title,
       ns.fact AS fact, ns.page AS page
FROM lineage_node_source ns
JOIN source s ON s.id = ns.source_id
JOIN lineage_node n ON n.id = ns.node_id
WHERE s.title LIKE '%no external source recorded' OR s.title LIKE 'Web search (no specific page recorded)'
   OR s.title LIKE 'Wikipedia (page not named%'
UNION ALL
SELECT 'EDGE', p.code, c.code, s.id, s.title, NULL, es.page
FROM lineage_edge_source es
JOIN source s ON s.id = es.source_id
JOIN lineage_node p ON p.id = es.parent_id
JOIN lineage_node c ON c.id = es.child_id
WHERE s.title LIKE '%no external source recorded' OR s.title LIKE 'Web search (no specific page recorded)'
   OR s.title LIKE 'Wikipedia (page not named%';

CREATE VIEW v_lineage_ancestor AS
WITH RECURSIVE path (node_id, ancestor_id, depth, rank) AS (
    SELECT child_id, parent_id, 1,
           CASE status WHEN 'VERIFIED' THEN 0 WHEN 'UNVERIFIED' THEN 1 ELSE 2 END
    FROM lineage_edge
    UNION ALL
    SELECT p.node_id, e.parent_id, p.depth + 1,
           MAX(p.rank, CASE e.status WHEN 'VERIFIED' THEN 0 WHEN 'UNVERIFIED' THEN 1 ELSE 2 END)
    FROM path p JOIN lineage_edge e ON e.child_id = p.ancestor_id
)
SELECT node_id, ancestor_id, MIN(depth) AS depth,
       CASE MIN(rank) WHEN 0 THEN 'VERIFIED' WHEN 1 THEN 'UNVERIFIED' ELSE 'DOUBT' END AS status
FROM path
GROUP BY node_id, ancestor_id;

-- Nodes of each party, with their role (trees by producer: start here and
-- follow v_lineage_ancestor).
CREATE VIEW v_lineage_by_party AS
SELECT p.id AS party_id, p.code AS party_code, p.name AS party_name, np.role, np.position,
       n.id AS node_id, n.code AS node_code, n.name AS node_name, n.level, f.code AS family_code
FROM lineage_node_party np
JOIN party p          ON p.id = np.party_id
JOIN lineage_node n   ON n.id = np.node_id
JOIN lineage_family f ON f.id = n.family_id;

-- The lineage around each documented dialect: its own node (relation SELF),
-- its ancestors (ANCESTOR) and its descendants (DESCENDANT).
CREATE VIEW v_dialect_lineage AS
SELECT n.dialect_id, 'SELF' AS relation, n.id AS node_id, 0 AS depth, n.status
FROM lineage_node n WHERE n.dialect_id IS NOT NULL
UNION ALL
SELECT n.dialect_id, 'ANCESTOR', a.ancestor_id, a.depth, a.status
FROM lineage_node n JOIN v_lineage_ancestor a ON a.node_id = n.id
WHERE n.dialect_id IS NOT NULL
UNION ALL
SELECT n.dialect_id, 'DESCENDANT', a.node_id, a.depth, a.status
FROM lineage_node n JOIN v_lineage_ancestor a ON a.ancestor_id = n.id
WHERE n.dialect_id IS NOT NULL;

-- Nodes not yet covered by the encyclopedia (a work plan), by family.
CREATE VIEW v_lineage_unlinked AS
SELECT f.position AS family_position, f.code AS family_code, n.id AS node_id, n.code, n.name,
       n.level, n.year_from, n.status
FROM lineage_node n JOIN lineage_family f ON f.id = n.family_id
WHERE n.dialect_id IS NULL AND n.level <> 'STANDARD';

-- Data to review (warnings, not errors): a parent later than its child.
-- Legitimate cases exist (e.g. a port that precedes the official version).
CREATE VIEW v_lineage_year_warning AS
SELECT e.parent_id, p.code AS parent_code, p.year_from AS parent_year,
       e.child_id, c.code AS child_code, c.year_from AS child_year, e.kind, e.status
FROM lineage_edge e
JOIN lineage_node p ON p.id = e.parent_id
JOIN lineage_node c ON c.id = e.child_id
WHERE p.year_from IS NOT NULL AND c.year_from IS NOT NULL AND p.year_from > c.year_from;

-- ---------------------------------------------------------------------
-- 12. FIRMWARE AND PROCEDURES
-- ---------------------------------------------------------------------

-- The firmware of a machine that is not BASIC but is used with it: the
-- monitor of the Apple I, a cassette loader, an operating system. The
-- commands of a firmware are not dialect entries (no layers, no syntax
-- tree): they have their own table.
CREATE TABLE firmware (
    id          INTEGER PRIMARY KEY,
    -- Of a machine, of a module (the DOS of a drive, the ROM of a card), or of a module on a machine (both).
    -- At least one is required (CHECK below). With only the module, the firmware is that of every machine using it.
    machine_id  INTEGER REFERENCES machine(id) ON DELETE CASCADE,
    hardware_module_id INTEGER REFERENCES hardware_module(id) ON DELETE CASCADE,
    code        TEXT    NOT NULL UNIQUE,          -- 'APPLE1_WOZ_MONITOR'
    name        TEXT    NOT NULL,
    kind        TEXT    NOT NULL DEFAULT 'MONITOR'
                CHECK (kind IN ('MONITOR','LOADER','OPERATING_SYSTEM','CARD_ROM','OTHER')),
    -- Where the firmware is mapped: '$FF00-$FFFF'; NULL = not known. With several blocks, one per comma, each with its
    -- content in brackets: '$C000-$CFFF (Monitor), $D000-$D3FF (Print driver)'. The site builds from it the table
    -- ROM range | Content of the firmware Description (no content in brackets = the row shows the firmware name).
    rom_range   TEXT,
    -- When the firmware executes what is typed: IMMEDIATE = each command as soon as it is recognized, without
    -- checking the rest of the line (the Apple-1 monitor: a line with an error at the end has already executed the
    -- commands before it, so a whole line is never "valid" or "invalid"); WHOLE_LINE = the line is analyzed
    -- completely before anything is executed; NULL = not known. For IMMEDIATE the syntax of the line is a REPEAT
    -- of COMMAND nodes (see the syntax tree of firmware_command).
    parse_mode  TEXT    CHECK (parse_mode IN ('IMMEDIATE','WHOLE_LINE')),
    -- What the firmware does on any error or character it does not accept (Markdown): e.g. stops the
    -- execution and prints a backslash and CR. Valid for every command unless a command says otherwise.
    error_effect TEXT,
    -- Line editing (not syntax, but part of how the firmware is used). prompt: what it prints when it waits for a
    -- line ('\\' + CR, '*' + CR); input_buffer_size: characters of a line (NULL = not known);
    -- overflow_effect: what happens beyond it (Markdown). The keys that edit the line are in firmware_input_key.
    prompt           TEXT,
    input_buffer_size INTEGER CHECK (input_buffer_size > 0),
    overflow_effect  TEXT,
    description TEXT,                             -- what the firmware is and does, a few lines (Markdown); notes are for the details
    -- What the state kept between commands is for (Markdown, one paragraph): the site shows it above the table of the state
    -- (firmware_state, firmware_command_state). NULL = none written; a firmware with state needs it (site rule M6/M12).
    state_description TEXT,
    notes       TEXT,                             -- Markdown
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    CHECK (machine_id IS NOT NULL OR hardware_module_id IS NOT NULL)
) STRICT;

-- When a firmware has both, the module must be installed on that machine.
CREATE TRIGGER tr_firmware_module_ins BEFORE INSERT ON firmware
WHEN NEW.machine_id IS NOT NULL AND NEW.hardware_module_id IS NOT NULL AND NOT EXISTS (
        SELECT 1 FROM machine_hardware_module m
        WHERE m.machine_id = NEW.machine_id AND m.hardware_module_id = NEW.hardware_module_id)
BEGIN SELECT RAISE(ABORT, 'firmware: the module is not installed on this machine (machine_hardware_module)'); END;
CREATE TRIGGER tr_firmware_module_upd BEFORE UPDATE OF machine_id, hardware_module_id ON firmware
WHEN NEW.machine_id IS NOT NULL AND NEW.hardware_module_id IS NOT NULL AND NOT EXISTS (
        SELECT 1 FROM machine_hardware_module m
        WHERE m.machine_id = NEW.machine_id AND m.hardware_module_id = NEW.hardware_module_id)
BEGIN SELECT RAISE(ABORT, 'firmware: the module is not installed on this machine (machine_hardware_module)'); END;

-- Codes the firmware ignores when it reads a line, wherever they come (Apple-1 monitor: every code below '.',
-- that is $20-$2D at 7 bits; the Apple Cassette Interface monitor: only the space). Codes are written at 7 bits; the
-- name is found as for ascii_control (code & $7F). The syntax tree then contains no separator.
CREATE TABLE firmware_ignored_code (
    firmware_id  INTEGER NOT NULL REFERENCES firmware(id) ON DELETE CASCADE,
    first_code   INTEGER NOT NULL CHECK (first_code BETWEEN 0 AND 127),
    last_code    INTEGER NOT NULL CHECK (last_code BETWEEN 0 AND 127),
    notes        TEXT,
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    PRIMARY KEY (firmware_id, first_code),
    CHECK (last_code >= first_code)
) STRICT;

-- Keys that edit the line being typed: delete the last character, cancel the line, execute it...
-- code = the real value of the key (with bit 7 if the keyboard sets it); the name, if the machine's
-- char_encoding is ASCII or ASCII_BIT7, comes from code & $7F.
CREATE TABLE firmware_input_key (
    firmware_id  INTEGER NOT NULL REFERENCES firmware(id) ON DELETE CASCADE,
    code         INTEGER NOT NULL CHECK (code >= 0),
    effect       TEXT    NOT NULL,                -- Markdown
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    PRIMARY KEY (firmware_id, code)
) STRICT;

-- State kept by a firmware between one command and the next (Apple-1 monitor: the default address and the
-- active location). It is not syntax: it is what the commands read and change.
CREATE TABLE firmware_state (
    id           INTEGER PRIMARY KEY,
    firmware_id  INTEGER NOT NULL REFERENCES firmware(id) ON DELETE CASCADE,
    code         TEXT    NOT NULL,                -- 'DEFAULT_ADDRESS'
    name         TEXT    NOT NULL,
    description  TEXT,                            -- Markdown: where it is kept
    -- PERSISTENT = lives between lines and is not reset by an error; LINE = only within the line being
    -- typed (e.g. the monitor's mode, which starts from normal on every line); NULL = not known.
    lifetime       TEXT    CHECK (lifetime IN ('PERSISTENT','LINE')),
    -- How the value at start (after reset) is known (user decision 2026-12-27): VALUE = stated, written in initial_value;
    -- NOT_INITIALIZED = the machine does not set it (random or left from before); NOT_STATED = no source says (da verificare).
    -- initial_value only for VALUE. v_firmware_state_problem lists the rows that break it (kind NULL while not migrated).
    initial_kind   TEXT    CHECK (initial_kind IN ('VALUE','NOT_INITIALIZED','NOT_STATED')),
    initial_value  TEXT,                          -- the value, only when initial_kind = VALUE
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (firmware_id, code)
) STRICT;

-- One command of a firmware, in the order of the manual. "syntax" is the text
-- as the user types it (e.g. '<start>.<end>W'), with <> for required
-- parts and [] for optional ones, as in the entries: the original, like
-- syntax_form.original_syntax. The grammar is a tree of syntax_node (and parameter,
-- parameter_kind) with firmware_command_id, as for forms and constructs. The actions it carries
-- out (it can be more than one) are in firmware_command_action.
CREATE TABLE firmware_command (
    id           INTEGER PRIMARY KEY,
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    firmware_id  INTEGER NOT NULL REFERENCES firmware(id) ON DELETE CASCADE,
    position     INTEGER NOT NULL,
    name         TEXT    NOT NULL,                -- 'Examine', 'Store', 'Run', 'Write to tape'
    syntax       TEXT    NOT NULL,
    description  TEXT,                            -- Markdown
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    -- The BASIC entry (statement) this command is the implementation of, when there is one (COMX-35: the 24 commands of the
    -- disk card for the 20 'DOS xxx' entries; the 112 'USB xxx' entries of the Superboard). Several commands can lead to
    -- the same entry; NULL = no entry (monitor commands). The site links the command to the entry.
    entry_id     INTEGER REFERENCES entry(id) ON DELETE SET NULL,
    UNIQUE (firmware_id, position),
    UNIQUE (id, firmware_id)                      -- so that firmware_access can check that command and access have the same firmware
) STRICT;

-- The ways to reach the routines of a firmware (one row = one way to call). The command (firmware_command) is one per
-- routine; how it is called is here: the COMX cards are reached by CARD Pm, CALL (@C050) or CALL (@C040,n), and
-- several ways can lead to the same routine (an alias: v_firmware_alias). Codes with no routine and calls that end in an
-- error are accesses too, with no command.
--   via      CARD         statement with the card number (CARD P3): parameter = m
--            CALL         call by address (CALL (@C070)): no parameter
--            CALL_SELECT  call of the selector with a number (CALL (@C040,2)): parameter = n
--            (other machines: add the value when a real case comes up)
--   outcome  RUNS          it runs the routine of firmware_command_id (mandatory)
--            ERROR         it ends in an error or a message (message); may name the command that raises it
--            NOT_ASSIGNED  the code is valid but the firmware has no routine for it (a DUMMY entry): no command
--            UNDEFINED     the behaviour is not known: no command
-- parameter, parameter_last: one value, or a range of values that behave the same (both ends, parameter_last > parameter);
-- for "n of 11 or more" with no known upper end, write the first value and the rule in notes.
CREATE TABLE firmware_access (
    id                   INTEGER PRIMARY KEY,
    firmware_id          INTEGER NOT NULL REFERENCES firmware(id) ON DELETE CASCADE,
    firmware_command_id  INTEGER,                 -- NULL when the access does not run a command
    via                  TEXT    NOT NULL CHECK (via IN ('CARD','CALL','CALL_SELECT')),
    syntax               TEXT    NOT NULL,        -- as the user types it: 'CARD P3', 'CALL (@C070)', 'CALL (@C040,2)'
    parameter            INTEGER,                 -- m or n; NULL if there is none
    parameter_last       INTEGER,                 -- last value of a range of codes (NULL = just parameter)
    outcome              TEXT    NOT NULL CHECK (outcome IN ('RUNS','ERROR','NOT_ASSIGNED','UNDEFINED')),
    message              TEXT,                    -- text printed or error ('<NO-SUCH-COMMAND>', 'WRONG SELECT CODE')
    error_id             INTEGER REFERENCES error(id), -- the firmware error this access ends in (same firmware: v_firmware_error_problem)
    notes                TEXT,                    -- Markdown
    evidence             TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (firmware_id, syntax),
    FOREIGN KEY (firmware_command_id, firmware_id) REFERENCES firmware_command(id, firmware_id) ON DELETE CASCADE,
    CHECK (outcome <> 'RUNS' OR firmware_command_id IS NOT NULL),
    CHECK (outcome NOT IN ('NOT_ASSIGNED','UNDEFINED') OR firmware_command_id IS NULL),
    CHECK (message IS NULL OR outcome <> 'RUNS'),
    CHECK (via = 'CALL' OR parameter IS NOT NULL),
    CHECK (parameter_last IS NULL OR (parameter IS NOT NULL AND parameter_last > parameter))
) STRICT;

-- How a command uses the state of its firmware: what it reads, what it sets (and the effect in words).
CREATE TABLE firmware_command_state (
    firmware_command_id INTEGER NOT NULL REFERENCES firmware_command(id) ON DELETE CASCADE,
    state_id            INTEGER NOT NULL REFERENCES firmware_state(id) ON DELETE CASCADE,
    access              TEXT    NOT NULL CHECK (access IN ('READS','WRITES','READS_WRITES')),
    effect              TEXT,                     -- Markdown: e.g. 'becomes the address of the last location examined'
    evidence            TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- effects read in a listing and stated by the user differ
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    PRIMARY KEY (firmware_command_id, state_id)
) STRICT;

-- The actions a firmware command carries out (as form_action does for syntax
-- forms and procedure_action for procedures).
CREATE TABLE firmware_command_action (
    firmware_command_id  INTEGER NOT NULL REFERENCES firmware_command(id) ON DELETE CASCADE,
    action_id            INTEGER NOT NULL REFERENCES action(id),
    coverage             TEXT    NOT NULL DEFAULT 'FULL' CHECK (coverage IN ('FULL','PARTIAL')),
    notes                TEXT,
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    PRIMARY KEY (firmware_command_id, action_id)
) STRICT;
CREATE INDEX idx_firmware_command_action_action ON firmware_command_action(action_id);
CREATE INDEX idx_firmware_command_entry ON firmware_command(entry_id) WHERE entry_id IS NOT NULL;

-- The commands of a pseudo-language that a firmware reads from its input (COMX-35 plotter card PL-80: Text and Graphics
-- commands read from the printer output). They are not entry points (no CARD/CALL, no firmware_access, no actions): the
-- entry points are firmware_command. One row per command; group_name splits the list (NULL = no groups); position is
-- the order shown (unique per firmware). syntax is the text as typed; description is Markdown.
CREATE TABLE firmware_language_command (
    id           INTEGER PRIMARY KEY,
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    firmware_id  INTEGER NOT NULL REFERENCES firmware(id) ON DELETE CASCADE,
    group_name   TEXT,                            -- 'Text', 'Graphics'
    position     INTEGER NOT NULL,
    name         TEXT    NOT NULL,                -- what it does, not the syntax (STYLE_SITE M18)
    syntax       TEXT    NOT NULL,
    description  TEXT,                            -- Markdown
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    UNIQUE (firmware_id, position)
) STRICT;

-- A procedure: an operation that is not one statement (save a program with
-- the monitor, load a tape, expand the memory...) and that an emulator or a
-- reader can repeat. detail:
--   STEPS         the steps are written (procedure_step): at most 4, see the trigger
--   MENTION_ONLY  too long to document: only the name and a description
-- It belongs to a dialect, a machine, or both (e.g. a dialect on one machine).
CREATE TABLE procedure (
    id           INTEGER PRIMARY KEY,
    code         TEXT    NOT NULL UNIQUE,         -- 'APPLE1_SAVE_PROGRAM'
    name         TEXT    NOT NULL,
    dialect_id   INTEGER REFERENCES dialect(id) ON DELETE CASCADE,
    machine_id   INTEGER REFERENCES machine(id) ON DELETE CASCADE,
    detail       TEXT    NOT NULL DEFAULT 'STEPS' CHECK (detail IN ('STEPS','MENTION_ONLY')),
    description  TEXT,                            -- Markdown
    -- 0 = to be verified (as for examples: what Claude writes starts at 0)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the procedure is known (user decision 2026-12-27; NULL = not assessed); MANUAL needs a fact_source row
    CHECK (dialect_id IS NOT NULL OR machine_id IS NOT NULL)
) STRICT;

-- A step: a BASIC line, a firmware command, a key press, or free text.
CREATE TABLE procedure_step (
    procedure_id         INTEGER NOT NULL REFERENCES procedure(id) ON DELETE CASCADE,
    position             INTEGER NOT NULL CHECK (position >= 1),
    kind                 TEXT    NOT NULL DEFAULT 'TEXT'
                         CHECK (kind IN ('BASIC','FIRMWARE','KEYS','TEXT')),
    text                 TEXT    NOT NULL,        -- what to type or do
    firmware_command_id  INTEGER REFERENCES firmware_command(id),  -- kind FIRMWARE
    entry_id             INTEGER REFERENCES entry(id),             -- kind BASIC
    expected_result      TEXT,
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    PRIMARY KEY (procedure_id, position)
) STRICT;

CREATE TRIGGER tr_procedure_step_limit BEFORE INSERT ON procedure_step
WHEN (SELECT detail FROM procedure WHERE id = NEW.procedure_id) <> 'STEPS'
  OR NEW.position > 4
BEGIN
    SELECT RAISE(ABORT, 'procedure_step: only procedures with detail STEPS have steps, at most 4 (position 1-4)');
END;

-- The actions a procedure carries out (as form_action does for syntax forms):
-- an action done by a procedure is no longer "without equivalent".
CREATE TABLE procedure_action (
    procedure_id  INTEGER NOT NULL REFERENCES procedure(id) ON DELETE CASCADE,
    action_id     INTEGER NOT NULL REFERENCES action(id),
    coverage      TEXT    NOT NULL DEFAULT 'FULL' CHECK (coverage IN ('FULL','PARTIAL')),
    notes         TEXT,
    -- Only for the action SYS_MONITOR: the firmware (kind MONITOR) that the procedure starts (see form_action).
    firmware_id   INTEGER REFERENCES firmware(id),
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    PRIMARY KEY (procedure_id, action_id)
) STRICT;
CREATE INDEX idx_procedure_action_action ON procedure_action(action_id);

-- Procedures that apply to a dialect. machine_id NULL = on every machine that
-- hosts the dialect; set = on that machine only. A procedure with both a
-- dialect and a machine is valid only on that machine; one with a machine
-- only applies to every dialect the machine hosts.
CREATE VIEW v_dialect_procedure AS
SELECT p.dialect_id AS dialect_id, p.id AS procedure_id, p.machine_id AS machine_id
FROM procedure p WHERE p.dialect_id IS NOT NULL
UNION ALL
SELECT md.dialect_id, p.id, p.machine_id FROM procedure p
JOIN machine_dialect md ON md.machine_id = p.machine_id
WHERE p.dialect_id IS NULL;

-- =====================================================================
-- VIEWS: dialects rebuilt from their layers
-- =====================================================================

CREATE VIEW v_dialect_entry AS
WITH candidates AS (
    SELECT dl.dialect_id, e.id AS entry_id, e.layer_id, dl.position AS layer_position, dl.presence,
           e.name, e.category_id, e.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, e.name, e.category_id
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN entry e ON e.layer_id = dl.layer_id
)
SELECT dialect_id, entry_id, layer_id, layer_position, presence, name, category_id
FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

-- Items of OPTIONAL layers that are not a plain addition: they replace or remove something, or they take the
-- place of an item that a lower layer of the same dialect has. They hold only if the module is installed, so the
-- dialect has two behaviours for them. Entries (by name and category) and character codes (by code and mode).
CREATE VIEW v_dialect_conditional_item AS
SELECT dl.dialect_id, 'ENTRY' AS item_kind, e.id AS item_id, e.layer_id, l.hardware_module_id, e.name AS item_name, e.operation
FROM dialect_layer dl
JOIN layer l ON l.id = dl.layer_id
JOIN entry e ON e.layer_id = dl.layer_id
WHERE dl.presence = 'OPTIONAL'
  AND (e.operation <> 'ADD'
       OR EXISTS (SELECT 1 FROM dialect_layer d2 JOIN entry e2 ON e2.layer_id = d2.layer_id
                  WHERE d2.dialect_id = dl.dialect_id AND d2.position < dl.position
                    AND e2.name = e.name AND e2.category_id = e.category_id))
UNION ALL
SELECT dl.dialect_id, 'CHARACTER_CODE', c.id, c.layer_id, l.hardware_module_id,
       printf('%d', c.code) || COALESCE('/' || c.mode, ''), c.operation
FROM dialect_layer dl
JOIN layer l ON l.id = dl.layer_id
JOIN character_code c ON c.layer_id = dl.layer_id
WHERE dl.presence = 'OPTIONAL'
  AND (c.operation <> 'ADD'
       OR EXISTS (SELECT 1 FROM dialect_layer d2 JOIN character_code c2 ON c2.layer_id = d2.layer_id
                  WHERE d2.dialect_id = dl.dialect_id AND d2.position < dl.position
                    AND c2.code = c.code AND COALESCE(c2.mode,'') = COALESCE(c.mode,'')));

-- Machine page: the modules of a machine with how they are connected, the module that hosts them, their layers and
-- firmware. One row per module-layer-firmware combination (NULL when there is none).
CREATE VIEW v_machine_module AS
SELECT mm.machine_id, hm.id AS hardware_module_id, hm.code AS module_code, hm.name AS module_name, hm.kind AS module_kind,
       hm.hardware_id, mm.connection, mm.port, mm.slot, mm.connects_to_id, host.name AS connects_to_name,
       l.id AS layer_id, l.code AS layer_code, f.id AS firmware_id, f.code AS firmware_code, f.kind AS firmware_kind
FROM machine_hardware_module mm
JOIN hardware_module hm ON hm.id = mm.hardware_module_id
LEFT JOIN hardware_module host ON host.id = mm.connects_to_id
LEFT JOIN layer l ON l.hardware_module_id = hm.id
LEFT JOIN firmware f ON f.hardware_module_id = hm.id AND (f.machine_id IS NULL OR f.machine_id = mm.machine_id);

-- Aliases of a firmware: commands reached by more than one way that runs them (CARD P1 and CALL (@C060) and CALL (@C040,1)).
-- ways = how many different `via` among them.
CREATE VIEW v_firmware_alias AS
SELECT fc.firmware_id, fc.id AS firmware_command_id, fc.name AS command_name,
       COUNT(*) AS accesses, COUNT(DISTINCT a.via) AS ways, group_concat(a.syntax, ' | ') AS syntaxes
FROM firmware_access a
JOIN firmware_command fc ON fc.id = a.firmware_command_id
WHERE a.outcome = 'RUNS'
GROUP BY fc.id
HAVING COUNT(*) > 1;

-- The declarations of a dialect (the entries it has, last layer wins), with the data type they give.
CREATE VIEW v_dialect_type_declaration AS
SELECT de.dialect_id, td.id AS type_declaration_id, de.entry_id, de.name AS entry_name, td.data_type_id,
       dt.code AS data_type_code, dt.name AS data_type_name, dt.suffix, td.selection, td.reset_by, td.must_end_line,
       td.evidence, td.notes
FROM type_declaration td
JOIN v_dialect_entry de ON de.entry_id = td.entry_id
JOIN data_type dt       ON dt.id = td.data_type_id;

-- Internal tokens of a dialect rebuilt from its layers (the last layer that has the value wins).
CREATE VIEW v_dialect_internal_token AS
WITH candidates AS (
    SELECT dl.dialect_id, i.id AS internal_token_id, i.layer_id, i.machine_id, i.hex_value, i.name, i.role,
           i.payload, i.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, COALESCE(i.machine_id, 0), i.hex_value
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN internal_token i ON i.layer_id = dl.layer_id
)
SELECT dialect_id, internal_token_id, layer_id, machine_id, hex_value, name, role, payload
FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

-- What a value of a statement stands for: statement, value, palette (and context), index and color.
CREATE VIEW v_palette_selector AS
SELECT e.id AS entry_id, e.name AS entry_name, ps.value, p.id AS palette_id, p.code AS palette_code, p.context,
       ps.color_index, c.id AS color_id, c.code AS color_code, c.name AS color_name, c.rgb, c.rgb_source, pe.role
FROM palette_selector ps
JOIN entry e          ON e.id = ps.entry_id
JOIN palette p        ON p.id = ps.palette_id
JOIN palette_entry pe ON pe.palette_id = ps.palette_id AND pe.idx = ps.color_index
JOIN color c          ON c.id = pe.color_id;

-- The note of a form's action in each dialect: the row of form_action_note of the last layer of the dialect that has one
-- (no row: the dialect uses form_action.notes).
CREATE VIEW v_dialect_form_action_note AS
WITH candidates AS (
    SELECT dl.dialect_id, n.form_id, n.action_id, n.layer_id, n.notes,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, n.form_id, n.action_id
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN form_action_note n ON n.layer_id = dl.layer_id
)
SELECT dialect_id, form_id, action_id, layer_id, notes FROM candidates WHERE rn = 1;

CREATE VIEW v_dialect_keyword AS
WITH candidates AS (
    SELECT dl.dialect_id, k.id AS keyword_id, k.layer_id, k.text, k.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, k.text
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN keyword k ON k.layer_id = dl.layer_id
)
SELECT dialect_id, keyword_id, layer_id, text
FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

CREATE VIEW v_dialect_data_type AS
WITH candidates AS (
    SELECT dl.dialect_id, t.id AS data_type_id, t.layer_id, t.code, t.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, t.code
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN data_type t ON t.layer_id = dl.layer_id
)
SELECT dialect_id, data_type_id, layer_id, code
FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

CREATE VIEW v_dialect_error AS
WITH candidates AS (
    SELECT dl.dialect_id, e.id AS error_id, e.layer_id, e.code, e.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, e.code
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN error e ON e.layer_id = dl.layer_id
)
SELECT dialect_id, error_id, layer_id, code
FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

CREATE VIEW v_dialect_construct AS
WITH candidates AS (
    SELECT dl.dialect_id, c.id AS construct_id, c.layer_id, c.code, c.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, c.code
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN construct c ON c.layer_id = dl.layer_id
)
SELECT dialect_id, construct_id, layer_id, code
FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

CREATE VIEW v_dialect_feature AS
WITH candidates AS (
    SELECT dl.dialect_id, f.id AS feature_id, f.layer_id, f.feature_kind_id, f.value,
           f.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, f.feature_kind_id
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN feature f ON f.layer_id = dl.layer_id
)
SELECT dialect_id, feature_id, layer_id, feature_kind_id, value
FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

-- Every dialect x every feature kind, with the answer if there is one
-- (feature_id NULL = not entered yet).
CREATE VIEW v_dialect_feature_all AS
SELECT d.id AS dialect_id, s.position AS section_position, s.name AS section,
       k.id AS feature_kind_id, k.position, k.code, k.name,
       f.id AS feature_id, f.value, f.verified, f.notes, f.layer_id
FROM dialect d
CROSS JOIN feature_kind k
JOIN feature_section s ON s.id = k.section_id
LEFT JOIN v_dialect_feature x ON x.dialect_id = d.id AND x.feature_kind_id = k.id
LEFT JOIN feature f ON f.id = x.feature_id;

CREATE VIEW v_dialect_variable_kind AS
WITH candidates AS (
    SELECT dl.dialect_id, v.id AS variable_kind_id, v.layer_id, v.code, v.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, v.code
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN variable_kind v ON v.layer_id = dl.layer_id
)
SELECT dialect_id, variable_kind_id, layer_id, code
FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

CREATE VIEW v_dialect_parameter_kind AS
WITH candidates AS (
    SELECT dl.dialect_id, p.id AS parameter_kind_id, p.layer_id, p.code, p.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, p.code
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN parameter_kind p ON p.layer_id = dl.layer_id
)
SELECT dialect_id, parameter_kind_id, layer_id, code
FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

-- Effective tokens on each machine that hosts the dialect: the machine's own
-- tokens of a keyword if it has any, otherwise the general ones. One row per
-- token (a keyword can have several, with their context); a keyword without
-- tokens has one row with hex_value NULL.
CREATE VIEW v_machine_token AS
SELECT md.machine_id, k.dialect_id, k.keyword_id, k.text,
       t.id AS token_id, t.hex_value, t.context
FROM machine_dialect md
JOIN v_dialect_keyword k ON k.dialect_id = md.dialect_id
LEFT JOIN token t
       ON t.keyword_id = k.keyword_id
      AND (t.machine_id = md.machine_id
           OR (t.machine_id IS NULL
               AND NOT EXISTS (SELECT 1 FROM token t2
                               WHERE t2.keyword_id = k.keyword_id AND t2.machine_id = md.machine_id)));

-- Effective glyphs of every character set, national variants included:
-- for each glyph number, the glyph of the nearest set in the chain
-- set -> base -> ...; source_charset_id tells which set it comes from.
CREATE VIEW v_effective_glyph AS
WITH RECURSIVE chain (charset_id, ancestor_id, distance) AS (
    SELECT id, id, 0 FROM charset
    UNION ALL
    SELECT c.charset_id, s.base_charset_id, c.distance + 1
    FROM chain c
    JOIN charset s ON s.id = c.ancestor_id
    WHERE s.base_charset_id IS NOT NULL AND c.distance < 16
),
candidates AS (
    SELECT c.charset_id, g.charset_id AS source_charset_id, g.code, g.bitmap,
           g.inverse_of, g.color_id, g.unicode, g.unicode_name, g.name, g.notes,
           g.no_unicode, g.unicode_pua, g.pua_name,
           ROW_NUMBER() OVER (PARTITION BY c.charset_id, g.code ORDER BY c.distance) AS rn
    FROM chain c
    JOIN glyph g ON g.charset_id = c.ancestor_id
)
SELECT charset_id, source_charset_id, code, bitmap, inverse_of, color_id, unicode, unicode_name, name, notes,
       no_unicode, unicode_pua, pua_name
FROM candidates WHERE rn = 1;

-- Character codes of a dialect rebuilt from its layers.
CREATE VIEW v_dialect_character_code AS
WITH candidates AS (
    SELECT dl.dialect_id, c.id AS character_code_id, c.layer_id, c.code, c.mode, c.mode_id, c.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, c.code, c.mode, c.mode_id
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN character_code c ON c.layer_id = dl.layer_id
)
SELECT dialect_id, character_code_id, layer_id, code, mode, mode_id
FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

-- Character codes of a machine: those of each dialect it hosts (v_dialect_character_code, rebuilt from the layers) and those of
-- the firmware of the machine and of its hardware modules (Teletype ASR-33, WozMon, ...). source DIALECT or FIRMWARE.
CREATE VIEW v_machine_character_code AS
SELECT md.machine_id, 'DIALECT' AS source, md.dialect_id, NULL AS firmware_id,
       dc.character_code_id, dc.layer_id, dc.code, dc.mode_id
FROM machine_dialect md
JOIN v_dialect_character_code dc ON dc.dialect_id = md.dialect_id
UNION ALL
SELECT fm.machine_id, 'FIRMWARE', NULL, fm.firmware_id, c.id, NULL, c.code, c.mode_id
FROM (SELECT f.machine_id, f.id AS firmware_id FROM firmware f WHERE f.machine_id IS NOT NULL
      UNION
      SELECT m.machine_id, m.firmware_id FROM v_machine_module m WHERE m.firmware_id IS NOT NULL) fm
JOIN character_code c ON c.firmware_id = fm.firmware_id AND c.operation <> 'REMOVE';

-- Keyboard codes, musical notes and program line layout of a dialect,
-- rebuilt from its layers.
CREATE VIEW v_dialect_key_code AS
WITH candidates AS (
    SELECT dl.dialect_id, k.id AS key_code_id, k.layer_id, k.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, k.key, k.key_instance, k.modifier, k.plane_state, k.machine_id, k.keyboard_id
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN key_code k ON k.layer_id = dl.layer_id
)
SELECT dialect_id, key_code_id, layer_id FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

CREATE VIEW v_dialect_musical_note AS
WITH candidates AS (
    SELECT dl.dialect_id, n.id AS musical_note_id, n.layer_id, n.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, n.note, n.octave, n.machine_id, CASE WHEN n.note IS NULL THEN n.value END
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN musical_note n ON n.layer_id = dl.layer_id
)
SELECT dialect_id, musical_note_id, layer_id FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

-- Frequency rule of each dialect, per machine (machine_id NULL = every machine): the last layer wins.
CREATE VIEW v_dialect_musical_note_rule AS
WITH candidates AS (
    SELECT dl.dialect_id, r.id AS musical_note_rule_id, r.layer_id, r.machine_id,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, COALESCE(r.machine_id, 0) ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN musical_note_rule r ON r.layer_id = dl.layer_id
)
SELECT dialect_id, musical_note_rule_id, layer_id, machine_id FROM candidates WHERE rn = 1;

-- Palettes that are variants of another one with an attribute switched on (shown as extra columns of the base row).
CREATE VIEW v_palette_variant AS
SELECT p.id AS palette_id, p.machine_id, p.code, p.name, p.base_palette_id, b.code AS base_code,
       p.attribute_id, a.name AS attribute_name
FROM palette p
JOIN palette b   ON b.id = p.base_palette_id
JOIN attribute a ON a.id = p.attribute_id;

CREATE VIEW v_dialect_program_layout AS
WITH candidates AS (
    SELECT dl.dialect_id, p.id AS field_id, p.layer_id, p.position, p.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, p.position
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN program_layout_field p ON p.layer_id = dl.layer_id
)
SELECT dialect_id, field_id, layer_id, position FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

CREATE VIEW v_dialect_memory_area AS
WITH candidates AS (
    SELECT dl.dialect_id, m.id AS memory_area_id, m.layer_id, m.area, m.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, m.area
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN memory_area m ON m.layer_id = dl.layer_id
)
SELECT dialect_id, memory_area_id, layer_id, area FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

-- Pointers of the memory areas in each dialect: key (area, name); the last layer wins, REMOVE deletes.
CREATE VIEW v_dialect_memory_pointer AS
WITH candidates AS (
    SELECT dl.dialect_id, m.id AS memory_pointer_id, m.layer_id, m.area, m.name, m.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, m.area, m.name
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN memory_pointer m ON m.layer_id = dl.layer_id
)
SELECT dialect_id, memory_pointer_id, layer_id, area, name FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

-- Loops and subroutines in memory in each dialect: key (kind_id); the last layer wins, REMOVE deletes.
CREATE VIEW v_dialect_control_structure AS
WITH candidates AS (
    SELECT dl.dialect_id, c.id AS control_structure_id, c.layer_id, c.kind_id, c.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, c.kind_id
                              ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN control_structure c ON c.layer_id = dl.layer_id
)
SELECT dialect_id, control_structure_id, layer_id, kind_id FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

-- Block structures in each dialect: key (code); the last layer wins, REMOVE deletes.
CREATE VIEW v_dialect_block_structure AS
WITH candidates AS (
    SELECT dl.dialect_id, b.id AS block_structure_id, b.layer_id, b.code, b.operation,
           ROW_NUMBER() OVER (PARTITION BY dl.dialect_id, b.code ORDER BY dl.position DESC) AS rn
    FROM dialect_layer dl
    JOIN block_structure b ON b.layer_id = dl.layer_id
)
SELECT dialect_id, block_structure_id, layer_id, code FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

-- The structure and the role of an entry (for the entry page and the keywords table): one row per part.
CREATE VIEW v_entry_block_structure AS
SELECT p.entry_id, p.form_id, b.id AS block_structure_id, b.layer_id, b.code AS structure_code, b.name AS structure_name,
       p.position, p.role, p.optional, p.repeatable
FROM block_structure_part p JOIN block_structure b ON b.id = p.structure_id;

-- Problems of the block structures (empty when all is well).
CREATE VIEW v_block_structure_problem AS
SELECT b.id AS block_structure_id, b.code, 'no CLOSE part' AS problem
FROM block_structure b WHERE b.operation <> 'REMOVE'
  AND NOT EXISTS (SELECT 1 FROM block_structure_part p WHERE p.structure_id = b.id AND p.role = 'CLOSE')
UNION ALL
SELECT b.id, b.code, 'last position is not CLOSE'
FROM block_structure b WHERE b.operation <> 'REMOVE'
  AND EXISTS (SELECT 1 FROM block_structure_part p WHERE p.structure_id = b.id AND p.role = 'CLOSE')
  AND (SELECT role FROM block_structure_part p WHERE p.structure_id = b.id ORDER BY position DESC LIMIT 1) <> 'CLOSE'
UNION ALL
SELECT b.id, b.code, 'one position with different roles'
FROM block_structure b WHERE EXISTS (SELECT 1 FROM block_structure_part p WHERE p.structure_id = b.id
  GROUP BY p.position HAVING COUNT(DISTINCT p.role) > 1)
UNION ALL
SELECT b.id, b.code, 'form does not belong to the entry of the part'
FROM block_structure b JOIN block_structure_part p ON p.structure_id = b.id
JOIN syntax_form f ON f.id = p.form_id WHERE f.entry_id <> p.entry_id;

-- What each character code shows on each machine that hosts the dialect,
-- in each of its character sets: character code -> screen code -> glyph.
CREATE VIEW v_character AS
SELECT md.machine_id, md.dialect_id, s.id AS charset_id, s.code AS charset_code, s.language,
       c.code, c.mode, c.kind, c.screen_code, c.action, c.name AS code_name, c.notes AS code_notes,
       sc.glyph_code, sc.inverse,
       g.bitmap, g.unicode, g.unicode_name, g.name, g.inverse_of, g.color_id, g.source_charset_id,
       g.no_unicode, g.unicode_pua, g.pua_name,
       CASE WHEN c.kind = 'TOKEN' THEN
            (SELECT t.text FROM v_machine_token t
              WHERE t.machine_id = md.machine_id AND t.dialect_id = md.dialect_id
                AND t.hex_value = printf('%02X', c.code))
       END AS token_text
FROM machine_dialect md
JOIN v_dialect_character_code dc ON dc.dialect_id = md.dialect_id
JOIN character_code c            ON c.id = dc.character_code_id
JOIN v_machine_charset ms        ON ms.machine_id = md.machine_id
JOIN charset s                   ON s.id = ms.charset_id
LEFT JOIN v_machine_screen_code msc ON msc.machine_id = md.machine_id AND msc.code = c.screen_code
LEFT JOIN screen_code sc         ON sc.id = msc.screen_code_id
LEFT JOIN v_effective_glyph g    ON g.charset_id = s.id AND g.code = sc.glyph_code;

-- Notes derived from the dialect features (view v_entry_feature_note): each
-- rule says which entries show a feature and where:
--   selector LINE_PARAMETER    parameters with a line number (missing_line set)
--            PARAMETER_NATURE  parameters whose type has that nature (e.g. CONDITION)
--            ACTION            forms with that action (e.g. FLOW_FOR)
--            OPERATOR_CLASS    forms with that operator class (e.g. RELATIONAL)
--   target   ALLOWED (allowed values of the parameter), RETURN (returned value
--            of the form), NOTE (notes of the entry).
CREATE TABLE feature_note_rule (
    id               INTEGER PRIMARY KEY,
    feature_kind_id  INTEGER NOT NULL REFERENCES feature_kind(id),
    selector         TEXT    NOT NULL CHECK (selector IN ('LINE_PARAMETER','PARAMETER_NATURE','ACTION','OPERATOR_CLASS')),
    selector_value   TEXT,
    target           TEXT    NOT NULL CHECK (target IN ('ALLOWED','RETURN','NOTE')),
    CHECK ((selector = 'LINE_PARAMETER') = (selector_value IS NULL)),
    CHECK (target <> 'ALLOWED' OR selector IN ('LINE_PARAMETER','PARAMETER_NATURE'))
) STRICT;

-- Tables used by each entry (see action_table_kind); detail = what caused it.
CREATE VIEW v_entry_table_kind AS
SELECT f.entry_id, p.table_kind_id, 'PARAMETER' AS rule, p.name AS detail
FROM parameter p JOIN syntax_form f ON f.id = p.form_id
WHERE p.table_kind_id IS NOT NULL
UNION
SELECT f.entry_id, atk.table_kind_id, 'ACTION', a.code
FROM syntax_form f
JOIN form_action fa       ON fa.form_id = f.id
JOIN action a             ON a.id = fa.action_id
JOIN action_table_kind atk ON atk.action_id = fa.action_id
UNION
SELECT f.entry_id, k.id, 'OPERATOR', NULL
FROM syntax_form f JOIN table_kind k ON k.code = 'OPERATOR_PRECEDENCE'
WHERE f.precedence IS NOT NULL
UNION
SELECT f.entry_id, ftk.table_kind_id, 'MANUAL', ftk.notes
FROM form_table_kind ftk JOIN syntax_form f ON f.id = ftk.form_id;

-- Feature notes of each entry in each dialect (see feature_note_rule).
-- parameter_id is set for ALLOWED, form_id for ALLOWED and RETURN.
CREATE VIEW v_entry_feature_note AS
WITH hits AS (
    SELECT r.id AS rule_id, f.entry_id, f.id AS form_id, p.id AS parameter_id
    FROM feature_note_rule r
    JOIN parameter p ON r.selector = 'LINE_PARAMETER' AND p.missing_line IS NOT NULL
    JOIN syntax_form f ON f.id = p.form_id
    UNION
    SELECT r.id, f.entry_id, f.id, p.id
    FROM feature_note_rule r
    JOIN parameter_kind pk ON r.selector = 'PARAMETER_NATURE' AND pk.nature = r.selector_value
    JOIN syntax_node n ON n.parameter_kind_id = pk.id
    JOIN parameter p ON p.id = n.parameter_id
    JOIN syntax_form f ON f.id = p.form_id
    UNION
    SELECT r.id, f.entry_id, f.id, NULL
    FROM feature_note_rule r
    JOIN action a ON r.selector = 'ACTION' AND a.code = r.selector_value
    JOIN form_action fa ON fa.action_id = a.id
    JOIN syntax_form f ON f.id = fa.form_id
    UNION
    SELECT r.id, f.entry_id, f.id, NULL
    FROM feature_note_rule r
    JOIN operator_class oc ON r.selector = 'OPERATOR_CLASS' AND oc.code = r.selector_value
    JOIN syntax_form f ON f.operator_class_id = oc.id
)
SELECT DISTINCT de.dialect_id, h.entry_id,
       CASE WHEN r.target = 'NOTE' THEN NULL ELSE h.form_id END AS form_id,
       CASE WHEN r.target = 'ALLOWED' THEN h.parameter_id END AS parameter_id,
       r.target, fa.feature_kind_id, fa.code, fa.name, fa.value, fa.verified,
       fa.section_position, fa.position
FROM hits h
JOIN feature_note_rule r ON r.id = h.rule_id
JOIN v_dialect_entry de ON de.entry_id = h.entry_id
JOIN v_dialect_feature_all fa ON fa.dialect_id = de.dialect_id AND fa.feature_kind_id = r.feature_kind_id
WHERE fa.feature_id IS NOT NULL;

-- Things still to do or check for a layer or a machine that are not tied to
-- one row (e.g. "compare original_syntax with the printed manual").
-- DIALECT scope through layer_id, or MACHINE scope through machine_id.
CREATE TABLE open_question (
    id          INTEGER PRIMARY KEY,
    layer_id    INTEGER REFERENCES layer(id),
    machine_id  INTEGER REFERENCES machine(id),
    position    INTEGER NOT NULL DEFAULT 1,
    question    TEXT    NOT NULL,                 -- Markdown
    resolved    INTEGER NOT NULL DEFAULT 0 CHECK (resolved IN (0,1)),
    notes       TEXT,
    CHECK ((layer_id IS NULL) <> (machine_id IS NULL))
) STRICT;

-- Errors each entry can give (view v_entry_error). The error is named by its
-- code (error.code) and found in each dialect with v_dialect_error. Sources:
--   MANUAL          entry_error, written for the entry (form and parameter optional)
--   PARAMETER       parameter.error_code (value not allowed)
--   PARAMETER_KIND  error_rule: parameters of that kind (e.g. NUM_EXPR -> OVERFLOW)
--   ACTION          error_rule: forms with that action
--   OPERATOR_CLASS  error_rule: forms with that operator class (e.g. ARITHMETIC)
-- entry_error with operation REMOVE takes away an error that the other sources
-- would give (e.g. ZX80 LIST n: an error while computing n is not reported);
-- form_id / parameter_id NULL = in every form / for every parameter.
CREATE TABLE entry_error (
    id            INTEGER PRIMARY KEY,
    entry_id      INTEGER NOT NULL REFERENCES entry(id) ON DELETE CASCADE,
    form_id       INTEGER REFERENCES syntax_form(id) ON DELETE CASCADE,
    parameter_id  INTEGER REFERENCES parameter(id) ON DELETE CASCADE,
    error_code    TEXT    NOT NULL,
    operation     TEXT    NOT NULL DEFAULT 'ADD' CHECK (operation IN ('ADD','REMOVE')),
    cause         TEXT,                           -- when it happens (Markdown)
    verified      INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),
    position      INTEGER NOT NULL DEFAULT 1,
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED'))   -- how the fact is known (NULL = not assessed)
) STRICT;

-- DIALECT scope: a rule applies in the dialects that contain its layer.
CREATE TABLE error_rule (
    id              INTEGER PRIMARY KEY,
    layer_id        INTEGER NOT NULL REFERENCES layer(id),
    selector        TEXT    NOT NULL CHECK (selector IN ('PARAMETER_KIND','ACTION','OPERATOR_CLASS')),
    selector_value  TEXT    NOT NULL,             -- parameter_kind.code, action.code, operator_class.code
    error_code      TEXT    NOT NULL,
    cause           TEXT,
    verified        INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),
    evidence TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    UNIQUE (layer_id, selector, selector_value, error_code)
) STRICT;

-- Errors of each entry in each dialect (see entry_error and error_rule).
-- detail = what caused it (parameter kind, action, operator class, parameter name).
CREATE VIEW v_entry_error AS
WITH hits AS (
    SELECT ee.entry_id, ee.form_id, ee.parameter_id, ee.error_code AS code, 'MANUAL' AS rule,
           NULL AS detail, ee.cause, ee.verified, NULL AS rule_layer_id, ee.position, ee.evidence
    FROM entry_error ee WHERE ee.operation = 'ADD'
    UNION ALL
    SELECT f.entry_id, f.id, p.id, p.error_code, 'PARAMETER', p.name, NULL,
           CASE WHEN p.evidence = 'TESTED' THEN 1 ELSE 0 END, NULL, 100, p.evidence
    FROM parameter p JOIN syntax_form f ON f.id = p.form_id
    WHERE p.error_code IS NOT NULL
    UNION ALL
    SELECT f.entry_id, f.id, p.id, r.error_code, 'PARAMETER_KIND', pk.code, r.cause, r.verified, r.layer_id, 200, r.evidence
    FROM error_rule r
    JOIN parameter_kind pk ON r.selector = 'PARAMETER_KIND' AND pk.code = r.selector_value
    JOIN syntax_node n ON n.parameter_kind_id = pk.id
    JOIN parameter p ON p.id = n.parameter_id
    JOIN syntax_form f ON f.id = p.form_id
    UNION ALL
    SELECT f.entry_id, f.id, NULL, r.error_code, 'ACTION', a.code, r.cause, r.verified, r.layer_id, 200, r.evidence
    FROM error_rule r
    JOIN action a ON r.selector = 'ACTION' AND a.code = r.selector_value
    JOIN form_action fa ON fa.action_id = a.id
    JOIN syntax_form f ON f.id = fa.form_id
    UNION ALL
    SELECT f.entry_id, f.id, NULL, r.error_code, 'OPERATOR_CLASS', oc.code, r.cause, r.verified, r.layer_id, 200, r.evidence
    FROM error_rule r
    JOIN operator_class oc ON r.selector = 'OPERATOR_CLASS' AND oc.code = r.selector_value
    JOIN syntax_form f ON f.operator_class_id = oc.id
)
SELECT DISTINCT de.dialect_id, h.entry_id, h.form_id, h.parameter_id, x.error_id,
       e.number, e.code, e.message, h.rule, h.detail, h.cause, h.verified, h.position, h.evidence
FROM hits h
JOIN v_dialect_entry de ON de.entry_id = h.entry_id
JOIN v_dialect_error x  ON x.dialect_id = de.dialect_id AND x.code = h.code
JOIN error e            ON e.id = x.error_id
WHERE (h.rule_layer_id IS NULL
       OR EXISTS (SELECT 1 FROM dialect_layer dl
                  WHERE dl.dialect_id = de.dialect_id AND dl.layer_id = h.rule_layer_id))
  AND (h.rule = 'MANUAL'
       OR NOT EXISTS (SELECT 1 FROM entry_error rm
                      WHERE rm.operation = 'REMOVE' AND rm.entry_id = h.entry_id
                        AND rm.error_code = h.code
                        AND (rm.form_id IS NULL OR rm.form_id = h.form_id)
                        AND (rm.parameter_id IS NULL OR rm.parameter_id = h.parameter_id)));

-- Operator precedence of each dialect, highest first.
CREATE VIEW v_operator_precedence AS
SELECT de.dialect_id, de.entry_id, f.id AS form_id, de.name, f.title,
       f.precedence, f.associativity, f.operator_class_id
FROM v_dialect_entry de
JOIN syntax_form f ON f.entry_id = de.entry_id
WHERE f.precedence IS NOT NULL;

-- =====================================================================
-- VIEWS: the translator
-- =====================================================================

-- Pairs of forms of different dialects that share an action.
CREATE VIEW v_equivalence AS
SELECT fr.dialect_id AS from_dialect_id, fr.entry_id AS from_entry_id, fa.id AS from_form_id,
       t.dialect_id  AS to_dialect_id,   t.entry_id  AS to_entry_id,   fb.id AS to_form_id,
       xa.action_id,
       xa.coverage AS from_coverage, xb.coverage AS to_coverage
FROM v_dialect_entry fr
JOIN syntax_form fa  ON fa.entry_id = fr.entry_id
JOIN form_action xa  ON xa.form_id = fa.id
JOIN form_action xb  ON xb.action_id = xa.action_id
JOIN syntax_form fb  ON fb.id = xb.form_id
JOIN v_dialect_entry t ON t.entry_id = fb.entry_id
WHERE t.dialect_id <> fr.dialect_id
  AND xa.action_id <> (SELECT id FROM action WHERE code = 'SYS_NO_EFFECT');  -- a token with no effect is equivalent to nothing

-- Near equivalence: forms of different dialects whose actions are the same operation (same family) on a different
-- medium (SAVE on tape of one dialect, SAVE on disk of another). Exact equivalences are in v_equivalence; a pair that
-- is exact for another action of the same two forms is still listed here: the user of the view decides.
CREATE VIEW v_equivalence_near AS
SELECT fr.dialect_id AS from_dialect_id, fr.entry_id AS from_entry_id, fa.id AS from_form_id,
       t.dialect_id  AS to_dialect_id,   t.entry_id  AS to_entry_id,   fb.id AS to_form_id,
       aa.family,
       xa.action_id AS from_action_id, xb.action_id AS to_action_id,
       xa.coverage AS from_coverage, xb.coverage AS to_coverage
FROM v_dialect_entry fr
JOIN syntax_form fa  ON fa.entry_id = fr.entry_id
JOIN form_action xa  ON xa.form_id = fa.id
JOIN action aa       ON aa.id = xa.action_id AND aa.family IS NOT NULL
JOIN action ab       ON ab.family = aa.family AND ab.id <> aa.id
JOIN form_action xb  ON xb.action_id = ab.id
JOIN syntax_form fb  ON fb.id = xb.form_id
JOIN v_dialect_entry t ON t.entry_id = fb.entry_id
WHERE t.dialect_id <> fr.dialect_id;

-- What still uses a deprecated action: kind FORM (owner = form id), FIRMWARE_COMMAND (command id) or PROCEDURE (id).
CREATE VIEW v_deprecated_action_use AS
SELECT a.id AS action_id, a.code, a.deprecated, 'FORM' AS kind, x.form_id AS owner_id
FROM action a JOIN form_action x ON x.action_id = a.id WHERE a.deprecated IS NOT NULL
UNION ALL
SELECT a.id, a.code, a.deprecated, 'FIRMWARE_COMMAND', x.firmware_command_id
FROM action a JOIN firmware_command_action x ON x.action_id = a.id WHERE a.deprecated IS NOT NULL
UNION ALL
SELECT a.id, a.code, a.deprecated, 'PROCEDURE', x.procedure_id
FROM action a JOIN procedure_action x ON x.action_id = a.id WHERE a.deprecated IS NOT NULL;

-- Actions of a form that have no equivalent in the target dialect.
CREATE VIEW v_uncovered_action AS
SELECT fr.dialect_id AS from_dialect_id, fr.entry_id AS from_entry_id, fa.id AS from_form_id,
       d.id AS to_dialect_id, xa.action_id
FROM v_dialect_entry fr
JOIN syntax_form fa ON fa.entry_id = fr.entry_id
JOIN form_action xa ON xa.form_id = fa.id
JOIN dialect d      ON d.id <> fr.dialect_id
WHERE xa.action_id <> (SELECT id FROM action WHERE code = 'SYS_NO_EFFECT')
  AND NOT EXISTS (
    SELECT 1
    FROM form_action xb
    JOIN syntax_form fb    ON fb.id = xb.form_id
    JOIN v_dialect_entry t ON t.entry_id = fb.entry_id AND t.dialect_id = d.id
    WHERE xb.action_id = xa.action_id
);

-- ---------------------------------------------------------------------
-- Equivalences that include procedures and firmware commands.
-- v_equivalence and v_uncovered_action above are unchanged (entries only);
-- these views count every way a dialect can do an action.
-- ---------------------------------------------------------------------

-- Everything that carries out an action in a dialect:
--  ENTRY     a syntax form of an entry (form_action)
--  PROCEDURE a procedure of the dialect or of a machine that hosts it (procedure_action)
--  FIRMWARE  a command of the firmware of a machine that hosts it (firmware_command_action)
-- machine_id: NULL = on every machine that hosts the dialect (always for ENTRY);
-- set = on that machine only (firmware commands, and procedures tied to a machine).
-- Only the columns of its own kind are filled: procedure_id / verified for
-- PROCEDURE, firmware_command_id / evidence for FIRMWARE, entry_id / form_id
-- for ENTRY. notes comes from form_action, procedure_action or
-- firmware_command_action. PARTIAL counts as covered for every kind. SYS_NO_EFFECT (a token with
-- no effect) is not here: it is not a way of doing anything, so it never creates an equivalence.
-- LAST column link_evidence (2026-12-27): the `evidence` of the row that links the action to the form, the procedure or the
-- firmware command (form_action, procedure_action, firmware_command_action). `verified` and `evidence` stay as they were
-- (the flag of the procedure, the evidence of the command).
CREATE VIEW v_action_cover AS
SELECT de.dialect_id, NULL AS machine_id, xa.action_id, 'ENTRY' AS kind, de.entry_id, fa.id AS form_id,
       NULL AS procedure_id, NULL AS firmware_command_id, xa.coverage, xa.notes,
       NULL AS verified, NULL AS evidence, xa.evidence AS link_evidence
FROM v_dialect_entry de
JOIN syntax_form fa ON fa.entry_id = de.entry_id
JOIN form_action xa ON xa.form_id = fa.id
WHERE xa.action_id <> (SELECT id FROM action WHERE code = 'SYS_NO_EFFECT')
UNION ALL
SELECT vp.dialect_id, vp.machine_id, pa.action_id, 'PROCEDURE', NULL, NULL, pa.procedure_id, NULL,
       pa.coverage, pa.notes, p.verified, NULL, pa.evidence
FROM v_dialect_procedure vp
JOIN procedure p ON p.id = vp.procedure_id
JOIN procedure_action pa ON pa.procedure_id = vp.procedure_id
WHERE pa.action_id <> (SELECT id FROM action WHERE code = 'SYS_NO_EFFECT')
UNION ALL
SELECT md.dialect_id, fm.machine_id, fa.action_id, 'FIRMWARE', NULL, NULL, NULL, fc.id,
       fa.coverage, fa.notes, NULL, fc.evidence, fa.evidence
FROM firmware_command_action fa
JOIN firmware_command fc ON fc.id = fa.firmware_command_id
JOIN (SELECT id AS firmware_id, machine_id FROM firmware WHERE machine_id IS NOT NULL
      UNION
      SELECT f.id, mm.machine_id FROM firmware f
      JOIN machine_hardware_module mm ON mm.hardware_module_id = f.hardware_module_id
      WHERE f.machine_id IS NULL) fm ON fm.firmware_id = fc.firmware_id
JOIN machine_dialect md ON md.machine_id = fm.machine_id
WHERE fa.action_id <> (SELECT id FROM action WHERE code = 'SYS_NO_EFFECT');

-- Like v_equivalence, but only the pairs where at least one side is a
-- procedure or a firmware command (entry-to-entry pairs stay in v_equivalence).
-- The machine columns are NULL when the side applies to every machine of the dialect.
CREATE VIEW v_equivalence_procedure AS
SELECT a.dialect_id AS from_dialect_id, a.machine_id AS from_machine_id, a.kind AS from_kind,
       a.entry_id AS from_entry_id, a.form_id AS from_form_id,
       a.procedure_id AS from_procedure_id, a.firmware_command_id AS from_firmware_command_id,
       b.dialect_id AS to_dialect_id, b.machine_id AS to_machine_id, b.kind AS to_kind,
       b.entry_id AS to_entry_id, b.form_id AS to_form_id,
       b.procedure_id AS to_procedure_id, b.firmware_command_id AS to_firmware_command_id,
       a.action_id, a.coverage AS from_coverage, b.coverage AS to_coverage
FROM v_action_cover a
JOIN v_action_cover b ON b.action_id = a.action_id AND b.dialect_id <> a.dialect_id
WHERE NOT (a.kind = 'ENTRY' AND b.kind = 'ENTRY')
  AND a.action_id <> (SELECT id FROM action WHERE code = 'SYS_NO_EFFECT');

-- Actions with no equivalent in the target dialect, counting entries,
-- procedures and firmware commands alike (on any machine of the target
-- dialect). Same shape as v_uncovered_action plus from_kind, from_machine_id
-- and the source columns of the other kinds.
CREATE VIEW v_uncovered_action_all AS
SELECT a.dialect_id AS from_dialect_id, a.machine_id AS from_machine_id, a.kind AS from_kind,
       a.entry_id AS from_entry_id, a.form_id AS from_form_id,
       a.procedure_id AS from_procedure_id, a.firmware_command_id AS from_firmware_command_id,
       d.id AS to_dialect_id, a.action_id
FROM v_action_cover a
JOIN dialect d ON d.id <> a.dialect_id
WHERE a.action_id <> (SELECT id FROM action WHERE code = 'SYS_NO_EFFECT')
  AND NOT EXISTS (
    SELECT 1 FROM v_action_cover b WHERE b.dialect_id = d.id AND b.action_id = a.action_id
);


-- Hand-curated sets of related actions ("trigonometric functions", "graphic primitives"): the entry page lists the
-- others of its set in the same dialect. At most 10 actions per set; an action may be in several sets.
CREATE TABLE action_collection (
    id          INTEGER PRIMARY KEY,
    code        TEXT NOT NULL UNIQUE,            -- 'TRIGONOMETRIC'
    name        TEXT NOT NULL,                   -- 'Trigonometric functions'
    description TEXT
) STRICT;

CREATE TABLE action_collection_member (
    collection_id INTEGER NOT NULL REFERENCES action_collection(id) ON DELETE CASCADE,
    action_id     INTEGER NOT NULL REFERENCES action(id),
    position      INTEGER NOT NULL,
    PRIMARY KEY (collection_id, action_id),
    UNIQUE (collection_id, position)
) STRICT;

-- Must be empty: sets with more than 10 actions or with fewer than 2.
CREATE VIEW v_action_collection_problem AS
SELECT c.code, COUNT(m.action_id) AS actions FROM action_collection c
LEFT JOIN action_collection_member m ON m.collection_id = c.id
GROUP BY c.id HAVING COUNT(m.action_id) > 10 OR COUNT(m.action_id) < 2;

-- Must be empty: an entry marked "cannot cause errors" that has recorded errors.
CREATE VIEW v_entry_no_errors_problem AS
SELECT e.id AS entry_id, e.name FROM entry e
WHERE e.no_errors = 1 AND EXISTS (SELECT 1 FROM entry_error x WHERE x.entry_id = e.id);

-- Must be empty: a form that returns no value but has a returned type or range.
CREATE VIEW v_returns_value_problem AS
SELECT f.id AS form_id, e.name FROM syntax_form f JOIN entry e ON e.id = f.entry_id
WHERE f.returns_value = 0 AND (f.return_type_id IS NOT NULL OR f.return_min IS NOT NULL OR f.return_max IS NOT NULL);

-- Must be empty: firmware_id on an action other than SYS_MONITOR, or a firmware that is not a monitor.
CREATE VIEW v_monitor_link_problem AS
SELECT 'FORM' AS owner, fa.form_id AS id, a.code AS action_code, fa.firmware_id
FROM form_action fa JOIN action a ON a.id = fa.action_id LEFT JOIN firmware f ON f.id = fa.firmware_id
WHERE fa.firmware_id IS NOT NULL AND (a.code <> 'SYS_MONITOR' OR f.kind <> 'MONITOR')
UNION ALL
SELECT 'PROCEDURE', pa.procedure_id, a.code, pa.firmware_id
FROM procedure_action pa JOIN action a ON a.id = pa.action_id LEFT JOIN firmware f ON f.id = pa.firmware_id
WHERE pa.firmware_id IS NOT NULL AND (a.code <> 'SYS_MONITOR' OR f.kind <> 'MONITOR');

-- Data gap: SYS_MONITOR with no firmware recorded.
CREATE VIEW v_monitor_link_gap AS
SELECT 'FORM' AS owner, fa.form_id AS id FROM form_action fa JOIN action a ON a.id = fa.action_id
WHERE a.code = 'SYS_MONITOR' AND fa.firmware_id IS NULL
UNION ALL
SELECT 'PROCEDURE', pa.procedure_id FROM procedure_action pa JOIN action a ON a.id = pa.action_id
WHERE a.code = 'SYS_MONITOR' AND pa.firmware_id IS NULL;

-- Must be empty: a container with forms, or a parent_id that is not a container.
CREATE VIEW v_container_problem AS
SELECT e.id AS entry_id, e.name, 'container with forms' AS problem FROM entry e
WHERE e.container = 1 AND EXISTS (SELECT 1 FROM syntax_form f WHERE f.entry_id = e.id)
UNION ALL
SELECT e.id, e.name, 'parent is not a container' FROM entry e JOIN entry p ON p.id = e.parent_id WHERE p.container = 0;

-- A line number is also a parameter with missing_line.
CREATE TRIGGER trg_parameter_line_number AFTER INSERT ON parameter
WHEN NEW.missing_line IS NOT NULL AND NEW.is_line_number = 0
BEGIN UPDATE parameter SET is_line_number = 1 WHERE id = NEW.id; END;

-- Conversion functions (STR$, VAL, INT, FIX, CDBL...): which standard types they convert and how. A function is a
-- conversion only if it has a row here.
CREATE TABLE form_conversion (
    id                    INTEGER PRIMARY KEY,
    form_id               INTEGER NOT NULL REFERENCES syntax_form(id) ON DELETE CASCADE,
    from_standard_type_id INTEGER NOT NULL REFERENCES standard_type(id),
    to_standard_type_id   INTEGER NOT NULL REFERENCES standard_type(id),
    mode                  TEXT    NOT NULL CHECK (mode IN ('TRUNCATE','FLOOR','ROUND','PARSE','FORMAT','CODE')),
    notes                 TEXT,
    evidence              TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (form_id, from_standard_type_id, to_standard_type_id)
) STRICT;

-- ---- Checks of the formal model of types (docs/schema/parameter-types-and-returns.md) ----

-- Lists for the owners (not errors): data types with no standard type.
CREATE VIEW v_data_type_standard_gap AS
SELECT d.id AS data_type_id, l.code AS layer, d.code FROM data_type d JOIN layer l ON l.id = d.layer_id
WHERE d.standard_type_id IS NULL AND d.operation <> 'REMOVE';

-- Lists: numeric types without the BCD flag, real types without fixed/floating point.
CREATE VIEW v_data_type_numeric_gap AS
SELECT d.id AS data_type_id, l.code AS layer, d.code,
       CASE WHEN d.is_bcd IS NULL THEN 'is_bcd' ELSE 'point_kind' END AS missing
FROM data_type d JOIN layer l ON l.id = d.layer_id JOIN type_class t ON t.id = d.type_class_id
WHERE d.operation <> 'REMOVE' AND t.code IN ('NUMERIC','INTEGER','REAL','BOOLEAN')
  AND (d.is_bcd IS NULL OR (t.code = 'REAL' AND d.point_kind IS NULL));

-- Must be empty: flags on the wrong kind of type.
CREATE VIEW v_data_type_flag_problem AS
SELECT d.id AS data_type_id, d.code, 'is_bcd, point_kind or mantissa on a string' AS problem
FROM data_type d JOIN type_class t ON t.id = d.type_class_id
WHERE t.code = 'STRING' AND (d.is_bcd IS NOT NULL OR d.point_kind IS NOT NULL OR d.mantissa_bits IS NOT NULL OR d.mantissa_digits IS NOT NULL)
UNION ALL
SELECT d.id, d.code, 'point_kind or mantissa on an integer type'
FROM data_type d JOIN type_class t ON t.id = d.type_class_id
WHERE t.code = 'INTEGER' AND (d.point_kind IS NOT NULL OR d.mantissa_bits IS NOT NULL OR d.mantissa_digits IS NOT NULL)
UNION ALL
SELECT d.id, d.code, 'standard type of another family'
FROM data_type d JOIN type_class t ON t.id = d.type_class_id JOIN standard_type s ON s.id = d.standard_type_id
WHERE (t.code = 'STRING') <> (s.family = 'STRING')
UNION ALL
SELECT d.id, d.code, 'mantissa_bits_alt without mantissa_bits'
FROM data_type d WHERE d.mantissa_bits_alt IS NOT NULL AND d.mantissa_bits IS NULL;

-- Lists: data types with no scalar variable kind of their layer; with arrays in the layer but no indexed kind.
CREATE VIEW v_data_type_variable_gap AS
SELECT d.id AS data_type_id, l.code AS layer, d.code, 'no scalar variable kind' AS gap
FROM data_type d JOIN layer l ON l.id = d.layer_id
WHERE d.operation <> 'REMOVE' AND d.variable_use <> 'NONE'
  AND NOT EXISTS (SELECT 1 FROM variable_kind v WHERE v.data_type_id = d.id AND v.dimensions = 0)
UNION ALL
SELECT d.id, l.code, d.code, 'layer has arrays but no indexed kind of this type'
FROM data_type d JOIN layer l ON l.id = d.layer_id
WHERE d.operation <> 'REMOVE' AND d.variable_use = 'SCALAR_AND_INDEXED'
  AND EXISTS (SELECT 1 FROM variable_kind v WHERE v.layer_id = d.layer_id AND v.dimensions > 0)
  AND NOT EXISTS (SELECT 1 FROM variable_kind v WHERE v.data_type_id = d.id AND v.dimensions > 0);

-- Must be empty: a variable kind of a type that variable_use excludes.
CREATE VIEW v_data_type_variable_problem AS
SELECT d.id AS data_type_id, l.code AS layer, d.code, 'variable kind of a type with variable_use NONE' AS problem
FROM data_type d JOIN layer l ON l.id = d.layer_id
WHERE d.variable_use = 'NONE' AND EXISTS (SELECT 1 FROM variable_kind v WHERE v.data_type_id = d.id)
UNION ALL
SELECT d.id, l.code, d.code, 'indexed variable kind of a type with variable_use SCALAR_ONLY'
FROM data_type d JOIN layer l ON l.id = d.layer_id
WHERE d.variable_use = 'SCALAR_ONLY' AND EXISTS (SELECT 1 FROM variable_kind v WHERE v.data_type_id = d.id AND v.dimensions > 0);

-- Lists: parameter kinds that use a specific type (data_type_id) or a specific class (INTEGER, REAL): the owners confirm each.
CREATE VIEW v_parameter_specific_type_list AS
SELECT pk.id AS parameter_kind_id, pk.layer_id, pk.code, pk.nature, t.code AS type_class, d.code AS data_type
FROM parameter_kind pk LEFT JOIN type_class t ON t.id = pk.type_class_id LEFT JOIN data_type d ON d.id = pk.data_type_id
WHERE pk.nature IN ('LITERAL','EXPRESSION','CONDITION') AND (pk.data_type_id IS NOT NULL OR t.code IN ('INTEGER','REAL'));

-- Must be empty: a specific type on a nature that has none, or of another class than the kind's.
CREATE VIEW v_parameter_kind_type_problem AS
SELECT pk.id AS parameter_kind_id, pk.code, 'data_type_id on a nature without type' AS problem
FROM parameter_kind pk WHERE pk.data_type_id IS NOT NULL AND pk.nature NOT IN ('LITERAL','EXPRESSION','CONDITION')
UNION ALL
SELECT pk.id, pk.code, 'type class differs from the one of the data type'
FROM parameter_kind pk JOIN data_type d ON d.id = pk.data_type_id JOIN type_class t1 ON t1.id = pk.type_class_id JOIN type_class t2 ON t2.id = d.type_class_id
WHERE t1.code NOT IN ('ANY','NUMERIC') AND t1.code <> t2.code
UNION ALL
SELECT pk.id, pk.code, 'class NUMERIC with a string data type'
FROM parameter_kind pk JOIN data_type d ON d.id = pk.data_type_id JOIN type_class t1 ON t1.id = pk.type_class_id JOIN type_class t2 ON t2.id = d.type_class_id
WHERE t1.code = 'NUMERIC' AND t2.code = 'STRING';

-- Lists: line-number parameters without missing_line (what happens when the line does not exist).
CREATE VIEW v_line_number_gap AS
SELECT p.id AS parameter_id, p.name, p.form_id FROM parameter p WHERE p.is_line_number = 1 AND p.missing_line IS NULL;

-- Must be empty: a conversion from a type to itself.
CREATE VIEW v_form_conversion_problem AS
SELECT c.id AS form_conversion_id, c.form_id FROM form_conversion c
WHERE c.from_standard_type_id = c.to_standard_type_id AND c.mode NOT IN ('TRUNCATE','FLOOR','ROUND');

-- Lists: variable kinds that look like a loop control variable but have role GENERAL.
CREATE VIEW v_variable_kind_role_gap AS
SELECT v.id AS variable_kind_id, v.layer_id, v.code FROM variable_kind v WHERE v.role = 'GENERAL' AND v.code LIKE '%LOOP%';

-- Device codes (table kind DEVICE_CODES, scope DIALECT, follows the layers like the other dialect tables): the names or
-- codes with which the statements of the dialect address the peripheral devices (printer, tape, disk, joystick, screen...).
-- One row per device and code as the dialect writes it ('#1', 'LPT:', 'CAS:', 'device 4', drive 1...). The kind of
-- parameter that takes them is a parameter_kind (device number, device name).
CREATE TABLE device_code (
    id           INTEGER PRIMARY KEY,
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    layer_id     INTEGER NOT NULL REFERENCES layer(id),
    device       TEXT    NOT NULL,                 -- the device in plain words: 'Printer', 'Cassette tape', 'Disk drive 1'
    code         TEXT    NOT NULL,                 -- name or number as written: '4', 'LPT:', '#2'
    description  TEXT,                             -- Markdown: what the code selects, restrictions, statements that use it
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    operation    TEXT    NOT NULL DEFAULT 'ADD' CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id INTEGER REFERENCES device_code(id),
    UNIQUE (layer_id, device, code)
) STRICT;

-- Must be empty: the role OTHER is not valid (user, 2026-12-19): replace it case by case (USER_FUNCTION, GENERAL...).
CREATE VIEW v_variable_kind_role_problem AS
SELECT v.id AS variable_kind_id, v.layer_id, v.code FROM variable_kind v WHERE v.role = 'OTHER';

-- ---------------------------------------------------------------------
-- EDITING (table kind EDITING, mandatory, dialect scope; user decisions 2026-12-18/19, D-0284, D-0285)
-- Two tables per configuration of the dialect: "Line entry" (the new line typed at the prompt) and "Line editing" (the
-- modification of an existing line). A configuration is a state of the dialect with its own editor (COMX "Line editor" and
-- "F&M screen editor"). Documentation: docs/schema/editing.md.
-- ---------------------------------------------------------------------

-- Closed list of the operations, with standard names (data/base.sql). context: which table can hold the operation.
CREATE TABLE editor_operation (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,          -- 'DELETE_CHAR'
    name        TEXT    NOT NULL,                 -- 'Delete the character'
    context     TEXT    NOT NULL CHECK (context IN ('ENTRY','EDIT','BOTH')),
    position    INTEGER NOT NULL,
    description TEXT
) STRICT;

-- A configuration of the editor of a dialect. It follows the layers (operation ADD / REPLACE / REMOVE).
CREATE TABLE editor_config (
    id             INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    layer_id       INTEGER NOT NULL REFERENCES layer(id),
    code           TEXT    NOT NULL,              -- 'LINE_EDITOR', 'FM_SCREEN_EDITOR'
    name           TEXT    NOT NULL,              -- title of the pair of tables: 'Line editor'
    -- class of the editor for the modification of an existing line:
    --   NONE              the line is retyped whole (or deleted by its number)
    --   RECALL            a command or a key brings the line back and it is corrected with cursor keys
    --   EDIT_ENVIRONMENT  an EDIT environment with a set of commands (or only cursor movement and deletion)
    --   FULL_SCREEN       a full-screen editor
    editor_class   TEXT    NOT NULL CHECK (editor_class IN ('NONE','RECALL','EDIT_ENVIRONMENT','FULL_SCREEN')),
    edit_entry_id  INTEGER REFERENCES entry(id),  -- the entry EDIT when the editor is entered by a BASIC command
    is_default     INTEGER NOT NULL DEFAULT 0 CHECK (is_default IN (0,1)),   -- the configuration at power-up
    position       INTEGER NOT NULL DEFAULT 1,
    notes          TEXT,
    operation      TEXT    NOT NULL DEFAULT 'ADD' CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id   INTEGER REFERENCES editor_config(id),
    CHECK (editor_class <> 'NONE' OR edit_entry_id IS NULL),
    UNIQUE (layer_id, code)
) STRICT;

-- How one configuration passes to another: the command, the entry or the procedure that selects the configuration
-- (USB SCREEN, USB LINE). from_config_id NULL = from any configuration. The command's own description is not repeated.
CREATE TABLE editor_config_switch (
    id                  INTEGER PRIMARY KEY,
    evidence     TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),   -- how the fact is known (NULL = not assessed)
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    config_id           INTEGER NOT NULL REFERENCES editor_config(id) ON DELETE CASCADE,   -- the configuration selected
    from_config_id      INTEGER REFERENCES editor_config(id),
    entry_id            INTEGER REFERENCES entry(id),
    firmware_command_id INTEGER REFERENCES firmware_command(id),
    procedure_id        INTEGER REFERENCES procedure(id),
    notes               TEXT,
    CHECK ((entry_id IS NOT NULL) + (firmware_command_id IS NOT NULL) + (procedure_id IS NOT NULL) = 1)
) STRICT;

-- A row of one of the two tables of a configuration. part: ENTRY = "Line entry", EDIT = "Line editing".
CREATE TABLE editor_row (
    id                  INTEGER PRIMARY KEY,
    verified     INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    config_id           INTEGER NOT NULL REFERENCES editor_config(id) ON DELETE CASCADE,
    part                TEXT    NOT NULL CHECK (part IN ('ENTRY','EDIT')),
    operation_id        INTEGER NOT NULL REFERENCES editor_operation(id),
    position            INTEGER NOT NULL DEFAULT 1,
    -- what performs the operation: a key of the keyboard table, a BASIC entry (a command), a firmware command, a text
    -- (keys not in the keyboard table, 'line number alone + RETURN', 'none') or a software code. At least one.
    key_code_id         INTEGER REFERENCES key_code(id),
    entry_id            INTEGER REFERENCES entry(id),
    firmware_command_id INTEGER REFERENCES firmware_command(id),
    key_text            TEXT,
    code                INTEGER,
    notes               TEXT,                     -- not the description of the command or the key (G15); 'to verify' if the source does not say
    evidence            TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    CHECK (key_code_id IS NOT NULL OR entry_id IS NOT NULL OR firmware_command_id IS NOT NULL OR key_text IS NOT NULL OR code IS NOT NULL)
) STRICT;

-- Must be empty: an operation in the wrong table, a class NONE with an EDIT environment link, a row of a removed config.
CREATE VIEW v_editor_row_problem AS
SELECT r.id AS editor_row_id, c.code AS config, o.code AS operation, 'operation not allowed in this table' AS problem
FROM editor_row r JOIN editor_config c ON c.id = r.config_id JOIN editor_operation o ON o.id = r.operation_id
WHERE o.context <> 'BOTH' AND o.context <> r.part
UNION ALL
SELECT r.id, c.code, o.code, 'row of a configuration that is removed'
FROM editor_row r JOIN editor_config c ON c.id = r.config_id JOIN editor_operation o ON o.id = r.operation_id
WHERE c.operation = 'REMOVE';

-- Lists for the owners: configurations whose class needs the entry EDIT but have none, layers with configurations and
-- no default, configurations with no row at all.
CREATE VIEW v_editor_config_gap AS
SELECT c.id AS editor_config_id, c.code, 'class EDIT_ENVIRONMENT without the entry EDIT' AS gap
FROM editor_config c WHERE c.editor_class = 'EDIT_ENVIRONMENT' AND c.edit_entry_id IS NULL AND c.operation <> 'REMOVE'
UNION ALL
SELECT c.id, c.code, 'no row in the tables'
FROM editor_config c WHERE c.operation <> 'REMOVE' AND NOT EXISTS (SELECT 1 FROM editor_row r WHERE r.config_id = c.id)
UNION ALL
-- a dialect is a stack of layers: the default configuration can be in any layer of the stack (inheritance)
SELECT MIN(c.id), 'dialect ' || d.code, 'dialect with editor configurations and none of its layers has a default'
FROM dialect d JOIN dialect_layer dl ON dl.dialect_id = d.id
JOIN editor_config c ON c.layer_id = dl.layer_id AND c.operation <> 'REMOVE'
GROUP BY d.id
HAVING NOT EXISTS (SELECT 1 FROM dialect_layer dl2 JOIN editor_config c2 ON c2.layer_id = dl2.layer_id
                   WHERE dl2.dialect_id = d.id AND c2.is_default = 1 AND c2.operation <> 'REMOVE');

-- ---------------------------------------------------------------------
-- Precedence of the CALLS OF FUNCTIONS (D-0292): a call is not an operator but it is a row of the table of precedence
-- (operator class FUNCTION_CALL). One row per kind of call and layer; the owners fill it from the manuals. Without a row
-- the site writes "not recorded". Documentation: docs/schema/operators-keywords-notation.md.
-- ---------------------------------------------------------------------
CREATE TABLE function_call_precedence (
    id            INTEGER PRIMARY KEY,
    layer_id      INTEGER NOT NULL REFERENCES layer(id),
    kind          TEXT    NOT NULL CHECK (kind IN ('INTRINSIC','USER_DEFINED')),   -- SIN, ASC...  /  FN...
    precedence    INTEGER CHECK (precedence IS NULL OR precedence >= 1),   -- same scale as syntax_form.precedence
    associativity TEXT    CHECK (associativity IN ('LEFT','RIGHT','NONE')),
    evidence      TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    notes         TEXT,
    operation     TEXT    NOT NULL DEFAULT 'ADD' CHECK (operation IN ('ADD','REPLACE','REMOVE')),
    redefines_id  INTEGER REFERENCES function_call_precedence(id),
    UNIQUE (layer_id, kind)
) STRICT;

-- ---------------------------------------------------------------------
-- Model of the characters (user decisions 2026-12-20; docs/schema/character-model.md).
-- ---------------------------------------------------------------------

-- The release of the Unicode repertoire that glyph.unicode / unicode_name were checked against. One row per release
-- loaded; the newest is the one in force. The chat "Unicode" keeps it up to date.
CREATE TABLE unicode_release (
    version     TEXT PRIMARY KEY,                       -- '17.0'
    released    TEXT,                                   -- YYYY-MM-DD
    checked_on  TEXT                                    -- YYYY-MM-DD: the day the glyphs were last checked against it
) STRICT;

-- Rows of character_code still written with the old value TOKEN: migrate to PRINTABLE + is_token = 1.
CREATE VIEW v_character_code_legacy AS
SELECT id AS character_code_id, layer_id, firmware_id, code, name FROM character_code WHERE kind = 'TOKEN';

-- Must be empty: a PRINTABLE code whose screen_code is not in the table of its machine is checked by the owners; a
-- screen code that is hardware-interpreted and has a glyph, or a UNUSED code that says DEFAULT_GLYPH with no screen code.
CREATE VIEW v_screen_code_problem AS
SELECT id AS screen_code_id, machine_id, code, 'hw_interpreted with a glyph' AS problem
FROM screen_code WHERE hw_interpreted = 1 AND glyph_code IS NOT NULL
UNION ALL
SELECT NULL, machine_id, code, 'screen code defined by the machine and by one of its modules'
FROM v_machine_screen_code GROUP BY machine_id, code, mode_id HAVING COUNT(DISTINCT source) > 1
UNION ALL
SELECT sc.id, sc.machine_id, sc.code, 'primary_character_code does not print this screen code'
FROM screen_code sc
WHERE sc.primary_character_code IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM character_code c WHERE c.code = sc.primary_character_code AND c.screen_code = sc.code
                  AND c.operation <> 'REMOVE');

-- The keys to press to get a character code, derived from the keyboard law (no stored sequences): one row per key
-- (and plane) that gives the code. Combined with the modifier(s) of the plane it is the typing sequence.
CREATE VIEW v_typing_sequence AS
SELECT k.layer_id, k.machine_id, k.code AS character_code, k.key, k.modifier, k.plane_state, k.keyword_id
FROM key_code k WHERE k.code IS NOT NULL AND k.operation <> 'REMOVE';

-- Closed list of the intrinsic attributes of a code (user decision 2026-12-20). value_type says what the value is:
-- BOOLEAN (value 0/1), COLOR (color_id), PALETTE (palette_id). A new attribute is added by this chat on request.
CREATE TABLE attribute_kind (
    id          INTEGER PRIMARY KEY,
    code        TEXT    NOT NULL UNIQUE,              -- 'INVERSE'
    name        TEXT    NOT NULL,
    value_type  TEXT    NOT NULL CHECK (value_type IN ('BOOLEAN','COLOR','PALETTE')),
    description TEXT
) STRICT;

-- An intrinsic attribute of a screen code or of a character code. scope CELL = the attribute of the cell that holds the
-- code (Apple II blocks INVERSE, FLASH, NORMAL); FOLLOWING = a hardware control code that sets the attribute for the
-- following cells of the row (SAA5050: colour, flash, double height) - screen codes only.
CREATE TABLE code_attribute (
    id                INTEGER PRIMARY KEY,
    screen_code_id    INTEGER REFERENCES screen_code(id) ON DELETE CASCADE,
    character_code_id INTEGER REFERENCES character_code(id) ON DELETE CASCADE,
    attribute_kind_id INTEGER NOT NULL REFERENCES attribute_kind(id),
    scope             TEXT    NOT NULL DEFAULT 'CELL' CHECK (scope IN ('CELL','FOLLOWING')),
    value             INTEGER CHECK (value IN (0,1)),          -- BOOLEAN
    color_id          INTEGER REFERENCES color(id),            -- COLOR
    palette_id        INTEGER REFERENCES palette(id),          -- PALETTE
    notes             TEXT,
    evidence          TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    CHECK ((screen_code_id IS NULL) <> (character_code_id IS NULL)),
    CHECK (scope = 'CELL' OR character_code_id IS NULL),
    CHECK ((value IS NOT NULL) + (color_id IS NOT NULL) + (palette_id IS NOT NULL) = 1)
) STRICT;

-- The market of a machine: the video standard it was sold with in a country (ISO 3166-1 alpha-2). PAL or NTSC is a
-- property of the market (user decision 2026-12-20), not of the software or of a control code.
CREATE TABLE machine_market (
    id             INTEGER PRIMARY KEY,
    machine_id     INTEGER NOT NULL REFERENCES machine(id) ON DELETE CASCADE,
    country        TEXT    NOT NULL CHECK (length(country) = 2 AND country NOT GLOB '*[^A-Z]*'),
    video_standard TEXT    NOT NULL CHECK (video_standard IN ('PAL','NTSC')),
    notes          TEXT,
    evidence       TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (machine_id, country)
) STRICT;

-- How many rows of the glyph the video hardware shows, by video standard (COMX-35: PAL and NTSC show a different
-- number of rows of the same set). The colour index of each row, when the ROM fixes it, is in the glyph (charset
-- color_mode row_bits); the palette that gives it a colour is chosen by software.
CREATE TABLE charset_display (
    id             INTEGER PRIMARY KEY,
    charset_id     INTEGER NOT NULL REFERENCES charset(id) ON DELETE CASCADE,
    video_standard TEXT    NOT NULL CHECK (video_standard IN ('PAL','NTSC')),
    rows_displayed INTEGER NOT NULL CHECK (rows_displayed > 0),
    notes          TEXT,
    evidence       TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (charset_id, video_standard)
) STRICT;

-- ---------------------------------------------------------------------
-- Areas of the ROM image of a firmware (user decision 2026-12-14, custom tables removal): where each part of the file
-- sits in the CPU address space and what it holds. The machine page builds its ROM table from here. Replaces the custom
-- table COMX35_EXPBOX_ROM_LAYOUT. The chip-select note of the ROM goes in firmware.notes.
-- ---------------------------------------------------------------------
CREATE TABLE firmware_rom_area (
    id            INTEGER PRIMARY KEY,
    firmware_id   INTEGER NOT NULL REFERENCES firmware(id) ON DELETE CASCADE,
    position      INTEGER NOT NULL DEFAULT 1,
    file_offsets  TEXT,                               -- offsets in the ROM image file: '$000-$7FF'
    cpu_address   TEXT    NOT NULL,                   -- range in the CPU address space: '$1000-$17FF'
    contents      TEXT    NOT NULL,                   -- what the area holds
    notes         TEXT,
    evidence      TEXT    CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    verified INTEGER NOT NULL DEFAULT 0 CHECK (verified IN (0,1)),   -- 0 = to be verified; only the user sets 1
    UNIQUE (firmware_id, position)
) STRICT;

-- Rule T (user decision 2026-12-26): a TESTED fact of an entry needs the review of ALL the properties of the entry, with a
-- battery of cases that is mandatory. One row per entry and property records the review: CONFIRMED (the battery
-- confirms what the data say), CORRECTED (the data were changed after the battery), NOT_COVERED (no case covers that
-- property: the entry stays incomplete for that property). source_id = the log or suite of the battery.
-- Valid for every dialect of every machine, present and future: the gap view needs no per-system code.
CREATE TABLE entry_review (
    id          INTEGER PRIMARY KEY,
    entry_id    INTEGER NOT NULL REFERENCES entry(id) ON DELETE CASCADE,
    property    TEXT    NOT NULL CHECK (property IN ('SYNTAX','LIMITS','PARAMETER_TYPES','VARIABLE_TYPES','RETURN_TYPE',
                                                     'ERRORS','EFFECT','VERSION_DIFFERENCES')),
    outcome     TEXT    NOT NULL CHECK (outcome IN ('CONFIRMED','CORRECTED','NOT_COVERED')),
    reviewed_on TEXT    NOT NULL CHECK (reviewed_on GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'),
    source_id   INTEGER REFERENCES source(id),
    notes       TEXT,
    UNIQUE (entry_id, property)
) STRICT;

-- Entries that have at least one TESTED fact (the entry, a form, a parameter, a limit or an example) and not all the 8
-- properties reviewed (Rule T). Empty when the rule is satisfied. missing = how many of the 8 properties have no row.
CREATE VIEW v_entry_review_gap AS
WITH tested AS (
    SELECT id AS entry_id FROM entry WHERE evidence = 'TESTED'
    UNION SELECT entry_id FROM syntax_form WHERE evidence = 'TESTED'
    UNION SELECT f.entry_id FROM parameter p JOIN syntax_form f ON f.id = p.form_id WHERE p.evidence = 'TESTED'
    UNION SELECT f.entry_id FROM parameter_limit pl JOIN parameter p ON p.id = pl.parameter_id
                              JOIN syntax_form f ON f.id = p.form_id WHERE pl.evidence = 'TESTED'
    UNION SELECT entry_id FROM example WHERE evidence = 'TESTED'
)
SELECT e.id AS entry_id, e.layer_id, e.name,
       8 - (SELECT COUNT(*) FROM entry_review r WHERE r.entry_id = e.id) AS missing,
       (SELECT COUNT(*) FROM entry_review r WHERE r.entry_id = e.id AND r.outcome = 'NOT_COVERED') AS not_covered
FROM entry e JOIN tested t ON t.entry_id = e.id
WHERE (SELECT COUNT(*) FROM entry_review r WHERE r.entry_id = e.id) < 8;

-- Features of a kind with value_mode LIST or MULTI whose value is not a code of that kind (REMOVE rows excepted). Must be empty.
CREATE VIEW v_feature_value_problem AS
SELECT f.id AS feature_id, f.layer_id, k.code AS kind, f.value
FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id
WHERE k.value_mode IN ('LIST','MULTI') AND f.operation <> 'REMOVE'
  AND NOT EXISTS (SELECT 1 FROM feature_value v WHERE v.feature_kind_id = k.id AND v.code = f.value);

-- One layer, one kind: a kind that is not MULTI has one feature row per layer; in a MULTI kind NONE and NOT_STATED cannot be
-- given together with another code. Must be empty.
CREATE VIEW v_feature_multi_problem AS
SELECT f.layer_id, k.code AS kind, COUNT(*) AS n, group_concat(f.value, ', ') AS vals
FROM feature f JOIN feature_kind k ON k.id = f.feature_kind_id
WHERE f.operation <> 'REMOVE'
GROUP BY f.layer_id, f.feature_kind_id
HAVING (k.value_mode <> 'MULTI' AND COUNT(*) > 1)
    OR (k.value_mode = 'MULTI' AND COUNT(*) > 1 AND SUM(f.value IN ('NONE','NOT_STATED')) > 0);

-- key_code.modifier is written as the legends of the modifier keys, joined by ' + ' (user decision 2026-12-27: the text stays as
-- printed on the key, CNTL on the COMX-35, CTRL elsewhere). Every part must be the `key` of a modifier key (is_modifier = 1)
-- of the same machine. Must be empty.
CREATE VIEW v_key_modifier_problem AS
WITH RECURSIVE parts(key_code_id, machine_id, part, rest) AS (
    SELECT id, machine_id, '', modifier || ' + ' FROM key_code WHERE modifier IS NOT NULL AND operation <> 'REMOVE'
    UNION ALL
    SELECT key_code_id, machine_id, substr(rest, 1, instr(rest, ' + ') - 1), substr(rest, instr(rest, ' + ') + 3)
    FROM parts WHERE rest <> ''
)
SELECT p.key_code_id, p.machine_id, p.part AS modifier_part
FROM parts p
WHERE p.part <> ''
  AND NOT EXISTS (SELECT 1 FROM key_code m WHERE m.machine_id IS p.machine_id AND m.is_modifier = 1 AND m.key = p.part);

-- key_code rows whose plane_state is not a code of the list of their machine. Must be empty.
CREATE VIEW v_key_plane_state_problem AS
SELECT k.id AS key_code_id, k.machine_id, k.plane_state
FROM key_code k
WHERE k.plane_state IS NOT NULL AND k.operation <> 'REMOVE'
  AND NOT EXISTS (SELECT 1 FROM key_plane_state p WHERE p.machine_id = k.machine_id AND p.code = k.plane_state);

-- key_code_read rows whose method belongs to another machine than the key. Must be empty.
CREATE VIEW v_key_read_problem AS
SELECT r.key_code_id, k.machine_id AS key_machine_id, m.machine_id AS method_machine_id, m.code AS method
FROM key_code_read r JOIN key_code k ON k.id = r.key_code_id JOIN key_read_method m ON m.id = r.method_id
WHERE k.machine_id IS NOT NULL AND m.machine_id <> k.machine_id;

-- Work list of the migration: key rows with a `read_with` text and no key_code_read row. Empty once the owners have migrated.
CREATE VIEW v_key_read_gap AS
SELECT k.id AS key_code_id, k.machine_id, k.key, k.read_with
FROM key_code k
WHERE k.read_with IS NOT NULL AND k.operation <> 'REMOVE'
  AND NOT EXISTS (SELECT 1 FROM key_code_read r WHERE r.key_code_id = k.id);

-- Must be empty: a key row with no keyboard on a machine that has keyboard rows (then every key row of the machine names its
-- keyboard), a key row whose keyboard belongs to another machine, a keyboard whose base is of another machine, a base chain
-- that does not end, or a keyboard whose charset is of another machine.
CREATE VIEW v_key_keyboard_problem AS
SELECT 'key_code' AS table_name, k.id AS row_id, 'keyboard of another machine' AS problem
FROM key_code k JOIN keyboard b ON b.id = k.keyboard_id WHERE k.machine_id IS NOT b.machine_id
UNION ALL
SELECT 'key_code', k.id, 'keyboard_id NULL on a machine that has keyboards'
FROM key_code k WHERE k.keyboard_id IS NULL AND k.machine_id IS NOT NULL AND EXISTS (SELECT 1 FROM keyboard b WHERE b.machine_id = k.machine_id)
UNION ALL
SELECT 'keyboard', b.id, 'base keyboard of another machine'
FROM keyboard b JOIN keyboard p ON p.id = b.base_keyboard_id WHERE p.machine_id <> b.machine_id
UNION ALL
SELECT 'keyboard', b.id, 'charset of another machine'
FROM keyboard b JOIN charset c ON c.id = b.charset_id WHERE c.machine_id IS NOT NULL AND c.machine_id <> b.machine_id;

-- The keys of a keyboard with the inheritance resolved (as v_effective_glyph for glyphs): the keys of the base keyboard
-- (also over several levels) that the variant does not redefine, plus its own. A key is identified by (key, key_instance,
-- modifier, plane_state, layer_id); a row of the variant with the same identity replaces the inherited one, and operation
-- REMOVE hides it. A key row with keyboard_id NULL belongs to the machine's only keyboard and is not listed here.
CREATE VIEW v_effective_key AS
WITH RECURSIVE chain (keyboard_id, ancestor_id, distance) AS (
    SELECT id, id, 0 FROM keyboard
    UNION ALL
    SELECT c.keyboard_id, s.base_keyboard_id, c.distance + 1
    FROM chain c JOIN keyboard s ON s.id = c.ancestor_id
    WHERE s.base_keyboard_id IS NOT NULL AND c.distance < 16
),
candidates AS (
    SELECT c.keyboard_id, k.id AS key_code_id, k.keyboard_id AS source_keyboard_id, k.operation,
           ROW_NUMBER() OVER (PARTITION BY c.keyboard_id, k.layer_id, k.key, COALESCE(k.key_instance, ''),
                                           COALESCE(k.modifier, ''), COALESCE(k.plane_state, '')
                              ORDER BY c.distance) AS rn
    FROM chain c JOIN key_code k ON k.keyboard_id = c.ancestor_id
)
SELECT keyboard_id, key_code_id, source_keyboard_id FROM candidates WHERE rn = 1 AND operation <> 'REMOVE';

-- firmware_state rows whose initial_kind is missing or does not agree with initial_value. Must be empty.
CREATE VIEW v_firmware_state_problem AS
SELECT id AS firmware_state_id, firmware_id, initial_kind, initial_value
FROM firmware_state
WHERE initial_kind IS NULL
   OR (initial_kind = 'VALUE') <> (initial_value IS NOT NULL);

-- Rule of the place in a source (user decision 2026-12-27): `page` = the page number as printed, in any form (52, 52-53, A-3,
-- 7.2, xii) but without the prefix "p." and without words; `location` = everything else, one or more parts separated by "; ",
-- each part starting with a canonical abbreviation: ch. (chapter), sec. (section), App. (appendix), Tab. (table), Fig. (figure),
-- Pt. (part), Sh. (sheet), Col. (column), Fn. (footnote), Ex. (example), Ln. (listing line), or @ (address in ROM or memory).
-- Rows that break it; must be empty.
CREATE VIEW v_page_location_problem AS
WITH RECURSIVE src AS (SELECT 'fact_source' AS tbl, rowid AS row_id, page, location FROM fact_source UNION ALL SELECT 'lineage_edge_source' AS tbl, rowid AS row_id, page, location FROM lineage_edge_source UNION ALL SELECT 'lineage_node_source' AS tbl, rowid AS row_id, page, location FROM lineage_node_source ),
parts(tbl, row_id, part, rest) AS (
    SELECT tbl, row_id, '', location || '; ' FROM src WHERE location IS NOT NULL
    UNION ALL
    SELECT tbl, row_id, substr(rest, 1, instr(rest, '; ') - 1), substr(rest, instr(rest, '; ') + 2) FROM parts WHERE rest <> ''
)
SELECT tbl, row_id, 'page' AS column_name, page AS value FROM src
WHERE page IS NOT NULL AND (lower(page) GLOB 'p.*' OR lower(page) GLOB 'pp.*' OR lower(page) GLOB 'sec*' OR lower(page) GLOB 'ch.*'
      OR lower(page) GLOB 'tab*' OR lower(page) GLOB 'fig*' OR lower(page) GLOB 'app*' OR page GLOB '*;*' OR page GLOB '*$*'
      OR page GLOB '*(*' OR length(page) > 20)
UNION ALL
SELECT tbl, row_id, 'location', part FROM parts
WHERE part <> '' AND part NOT GLOB 'ch. ?*' AND part NOT GLOB 'sec. ?*' AND part NOT GLOB 'App. ?*' AND part NOT GLOB 'Tab. ?*'
  AND part NOT GLOB 'Fig. ?*' AND part NOT GLOB 'Pt. ?*' AND part NOT GLOB 'Sh. ?*' AND part NOT GLOB 'Col. ?*'
  AND part NOT GLOB 'Fn. ?*' AND part NOT GLOB 'Ex. ?*' AND part NOT GLOB 'Ln. ?*' AND part NOT GLOB '@ ?*';

-- fact_source rows that point at no row of their table. Must be empty.
CREATE VIEW v_fact_source_problem AS
SELECT f.id, f.table_name, f.row_id, f.row_key
FROM fact_source f
WHERE (f.table_name = 'test_limit' AND NOT EXISTS (SELECT 1 FROM test_limit t WHERE t.id = f.row_id)) OR (f.table_name = 'macro_command' AND NOT EXISTS (SELECT 1 FROM macro_command t WHERE t.id = f.row_id)) OR (f.table_name = 'macro_language' AND NOT EXISTS (SELECT 1 FROM macro_language t WHERE t.id = f.row_id)) OR (f.table_name = 'musical_note_divisor' AND NOT EXISTS (SELECT 1 FROM musical_note_divisor t WHERE t.id = f.row_id)) OR (f.table_name = 'layer' AND NOT EXISTS (SELECT 1 FROM layer t WHERE t.id = f.row_id)) OR (f.table_name = 'musical_note_rule' AND NOT EXISTS (SELECT 1 FROM musical_note_rule t WHERE t.id = f.row_id)) OR (f.table_name = 'construct' AND NOT EXISTS (SELECT 1 FROM construct t WHERE t.id = f.row_id)) OR (f.table_name = 'keyboard_no_key' AND NOT EXISTS (SELECT 1 FROM keyboard_no_key t WHERE t.id = f.row_id)) OR (f.table_name = 'syntax_difference' AND NOT EXISTS (SELECT 1 FROM syntax_difference t WHERE t.id = f.row_id)) OR (f.table_name = 'keyboard' AND NOT EXISTS (SELECT 1 FROM keyboard t WHERE t.id = f.row_id)) OR (f.table_name = 'abbreviation' AND NOT EXISTS (SELECT 1 FROM abbreviation t WHERE t.id = f.row_id)) OR (f.table_name = 'allowed_value' AND NOT EXISTS (SELECT 1 FROM allowed_value t WHERE t.id = f.row_id)) OR (f.table_name = 'attribute' AND NOT EXISTS (SELECT 1 FROM attribute t WHERE t.id = f.row_id)) OR (f.table_name = 'block_structure' AND NOT EXISTS (SELECT 1 FROM block_structure t WHERE t.id = f.row_id)) OR (f.table_name = 'block_structure_part' AND NOT EXISTS (SELECT 1 FROM block_structure_part t WHERE t.id = f.row_id)) OR (f.table_name = 'card_code' AND NOT EXISTS (SELECT 1 FROM card_code t WHERE t.id = f.row_id)) OR (f.table_name = 'character_code' AND NOT EXISTS (SELECT 1 FROM character_code t WHERE t.id = f.row_id)) OR (f.table_name = 'character_mode' AND NOT EXISTS (SELECT 1 FROM character_mode t WHERE t.id = f.row_id)) OR (f.table_name = 'charset_display' AND NOT EXISTS (SELECT 1 FROM charset_display t WHERE t.id = f.row_id)) OR (f.table_name = 'code_attribute' AND NOT EXISTS (SELECT 1 FROM code_attribute t WHERE t.id = f.row_id)) OR (f.table_name = 'color' AND NOT EXISTS (SELECT 1 FROM color t WHERE t.id = f.row_id)) OR (f.table_name = 'color_space' AND NOT EXISTS (SELECT 1 FROM color_space t WHERE t.id = f.row_id)) OR (f.table_name = 'control_structure' AND NOT EXISTS (SELECT 1 FROM control_structure t WHERE t.id = f.row_id)) OR (f.table_name = 'control_structure_field' AND NOT EXISTS (SELECT 1 FROM control_structure_field t WHERE t.id = f.row_id)) OR (f.table_name = 'data_type' AND NOT EXISTS (SELECT 1 FROM data_type t WHERE t.id = f.row_id)) OR (f.table_name = 'device_code' AND NOT EXISTS (SELECT 1 FROM device_code t WHERE t.id = f.row_id)) OR (f.table_name = 'editor_config' AND NOT EXISTS (SELECT 1 FROM editor_config t WHERE t.id = f.row_id)) OR (f.table_name = 'editor_config_switch' AND NOT EXISTS (SELECT 1 FROM editor_config_switch t WHERE t.id = f.row_id)) OR (f.table_name = 'editor_row' AND NOT EXISTS (SELECT 1 FROM editor_row t WHERE t.id = f.row_id)) OR (f.table_name = 'entry' AND NOT EXISTS (SELECT 1 FROM entry t WHERE t.id = f.row_id)) OR (f.table_name = 'entry_error' AND NOT EXISTS (SELECT 1 FROM entry_error t WHERE t.id = f.row_id)) OR (f.table_name = 'error' AND NOT EXISTS (SELECT 1 FROM error t WHERE t.id = f.row_id)) OR (f.table_name = 'error_rule' AND NOT EXISTS (SELECT 1 FROM error_rule t WHERE t.id = f.row_id)) OR (f.table_name = 'example' AND NOT EXISTS (SELECT 1 FROM example t WHERE t.id = f.row_id)) OR (f.table_name = 'feature' AND NOT EXISTS (SELECT 1 FROM feature t WHERE t.id = f.row_id)) OR (f.table_name = 'firmware' AND NOT EXISTS (SELECT 1 FROM firmware t WHERE t.id = f.row_id)) OR (f.table_name = 'firmware_access' AND NOT EXISTS (SELECT 1 FROM firmware_access t WHERE t.id = f.row_id)) OR (f.table_name = 'firmware_command' AND NOT EXISTS (SELECT 1 FROM firmware_command t WHERE t.id = f.row_id)) OR (f.table_name = 'firmware_language_command' AND NOT EXISTS (SELECT 1 FROM firmware_language_command t WHERE t.id = f.row_id)) OR (f.table_name = 'firmware_rom_area' AND NOT EXISTS (SELECT 1 FROM firmware_rom_area t WHERE t.id = f.row_id)) OR (f.table_name = 'firmware_state' AND NOT EXISTS (SELECT 1 FROM firmware_state t WHERE t.id = f.row_id)) OR (f.table_name = 'form_conversion' AND NOT EXISTS (SELECT 1 FROM form_conversion t WHERE t.id = f.row_id)) OR (f.table_name = 'function_call_precedence' AND NOT EXISTS (SELECT 1 FROM function_call_precedence t WHERE t.id = f.row_id)) OR (f.table_name = 'glyph' AND NOT EXISTS (SELECT 1 FROM glyph t WHERE t.id = f.row_id)) OR (f.table_name = 'hardware_module' AND NOT EXISTS (SELECT 1 FROM hardware_module t WHERE t.id = f.row_id)) OR (f.table_name = 'internal_token' AND NOT EXISTS (SELECT 1 FROM internal_token t WHERE t.id = f.row_id)) OR (f.table_name = 'key_code' AND NOT EXISTS (SELECT 1 FROM key_code t WHERE t.id = f.row_id)) OR (f.table_name = 'key_read_method' AND NOT EXISTS (SELECT 1 FROM key_read_method t WHERE t.id = f.row_id)) OR (f.table_name = 'keyword' AND NOT EXISTS (SELECT 1 FROM keyword t WHERE t.id = f.row_id)) OR (f.table_name = 'machine' AND NOT EXISTS (SELECT 1 FROM machine t WHERE t.id = f.row_id)) OR (f.table_name = 'machine_market' AND NOT EXISTS (SELECT 1 FROM machine_market t WHERE t.id = f.row_id)) OR (f.table_name = 'machine_peripheral' AND NOT EXISTS (SELECT 1 FROM machine_peripheral t WHERE t.id = f.row_id)) OR (f.table_name = 'memory_area' AND NOT EXISTS (SELECT 1 FROM memory_area t WHERE t.id = f.row_id)) OR (f.table_name = 'memory_pointer' AND NOT EXISTS (SELECT 1 FROM memory_pointer t WHERE t.id = f.row_id)) OR (f.table_name = 'musical_note' AND NOT EXISTS (SELECT 1 FROM musical_note t WHERE t.id = f.row_id)) OR (f.table_name = 'palette' AND NOT EXISTS (SELECT 1 FROM palette t WHERE t.id = f.row_id)) OR (f.table_name = 'parameter' AND NOT EXISTS (SELECT 1 FROM parameter t WHERE t.id = f.row_id)) OR (f.table_name = 'parameter_kind' AND NOT EXISTS (SELECT 1 FROM parameter_kind t WHERE t.id = f.row_id)) OR (f.table_name = 'parameter_limit' AND NOT EXISTS (SELECT 1 FROM parameter_limit t WHERE t.id = f.row_id)) OR (f.table_name = 'procedure' AND NOT EXISTS (SELECT 1 FROM procedure t WHERE t.id = f.row_id)) OR (f.table_name = 'program_layout_field' AND NOT EXISTS (SELECT 1 FROM program_layout_field t WHERE t.id = f.row_id)) OR (f.table_name = 'screen_code' AND NOT EXISTS (SELECT 1 FROM screen_code t WHERE t.id = f.row_id)) OR (f.table_name = 'syntax_form' AND NOT EXISTS (SELECT 1 FROM syntax_form t WHERE t.id = f.row_id)) OR (f.table_name = 'token' AND NOT EXISTS (SELECT 1 FROM token t WHERE t.id = f.row_id)) OR (f.table_name = 'type_declaration' AND NOT EXISTS (SELECT 1 FROM type_declaration t WHERE t.id = f.row_id)) OR (f.table_name = 'variable_kind' AND NOT EXISTS (SELECT 1 FROM variable_kind t WHERE t.id = f.row_id)) OR (f.table_name = 'variable_layout_field' AND NOT EXISTS (SELECT 1 FROM variable_layout_field t WHERE t.id = f.row_id)) OR (f.table_name = 'firmware_command_action' AND NOT EXISTS (SELECT 1 FROM firmware_command_action t WHERE t.firmware_command_id || '/' || t.action_id = f.row_key)) OR (f.table_name = 'firmware_command_state' AND NOT EXISTS (SELECT 1 FROM firmware_command_state t WHERE t.firmware_command_id || '/' || t.state_id = f.row_key)) OR (f.table_name = 'firmware_error_command' AND NOT EXISTS (SELECT 1 FROM firmware_error_command t WHERE t.error_id || '/' || t.firmware_command_id = f.row_key)) OR (f.table_name = 'firmware_ignored_code' AND NOT EXISTS (SELECT 1 FROM firmware_ignored_code t WHERE t.firmware_id || '/' || t.first_code = f.row_key)) OR (f.table_name = 'firmware_input_key' AND NOT EXISTS (SELECT 1 FROM firmware_input_key t WHERE t.firmware_id || '/' || t.code = f.row_key)) OR (f.table_name = 'form_action' AND NOT EXISTS (SELECT 1 FROM form_action t WHERE t.form_id || '/' || t.action_id = f.row_key)) OR (f.table_name = 'key_position_evidence' AND NOT EXISTS (SELECT 1 FROM key_position_evidence t WHERE CAST(t.machine_id AS TEXT) = f.row_key)) OR (f.table_name = 'machine_dialect' AND NOT EXISTS (SELECT 1 FROM machine_dialect t WHERE t.machine_id || '/' || t.dialect_id = f.row_key)) OR (f.table_name = 'machine_hardware_module' AND NOT EXISTS (SELECT 1 FROM machine_hardware_module t WHERE t.machine_id || '/' || t.hardware_module_id = f.row_key)) OR (f.table_name = 'palette_entry' AND NOT EXISTS (SELECT 1 FROM palette_entry t WHERE t.palette_id || '/' || t.idx = f.row_key)) OR (f.table_name = 'palette_selector' AND NOT EXISTS (SELECT 1 FROM palette_selector t WHERE t.entry_id || '/' || t.value || '/' || t.palette_id = f.row_key)) OR (f.table_name = 'parameter_kind_base_mark' AND NOT EXISTS (SELECT 1 FROM parameter_kind_base_mark t WHERE t.parameter_kind_id || '/' || t.mark || '/' || t.side = f.row_key)) OR (f.table_name = 'procedure_action' AND NOT EXISTS (SELECT 1 FROM procedure_action t WHERE t.procedure_id || '/' || t.action_id = f.row_key)) OR (f.table_name = 'procedure_step' AND NOT EXISTS (SELECT 1 FROM procedure_step t WHERE t.procedure_id || '/' || t.position = f.row_key));

-- Work list: rows with evidence MANUAL ("a source states it") and no fact_source row. A link row with a composite key (form_action,
-- procedure_step, palette_entry...) is covered by its own row OR by a row of its parent (form -> syntax_form, command -> firmware_command,
-- procedure, palette, firmware, machine, parameter_kind). Empty = every MANUAL fact says where it comes from.
CREATE VIEW v_fact_source_gap AS
SELECT 'procedure' AS table_name, t.id AS row_id, NULL AS row_key FROM procedure t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'procedure' AND f.row_id = t.id)
UNION ALL
SELECT 'test_limit' AS table_name, t.id AS row_id, NULL AS row_key FROM test_limit t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'test_limit' AND f.row_id = t.id)
UNION ALL
SELECT 'macro_command' AS table_name, t.id AS row_id, NULL AS row_key FROM macro_command t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'macro_command' AND f.row_id = t.id)
UNION ALL
SELECT 'macro_language' AS table_name, t.id AS row_id, NULL AS row_key FROM macro_language t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'macro_language' AND f.row_id = t.id)
UNION ALL
SELECT 'musical_note_divisor' AS table_name, t.id AS row_id, NULL AS row_key FROM musical_note_divisor t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'musical_note_divisor' AND f.row_id = t.id)
UNION ALL
SELECT 'layer' AS table_name, t.id AS row_id, NULL AS row_key FROM layer t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'layer' AND f.row_id = t.id)
UNION ALL
SELECT 'musical_note_rule' AS table_name, t.id AS row_id, NULL AS row_key FROM musical_note_rule t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'musical_note_rule' AND f.row_id = t.id)
UNION ALL
SELECT 'construct' AS table_name, t.id AS row_id, NULL AS row_key FROM construct t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'construct' AND f.row_id = t.id)
UNION ALL
SELECT 'keyboard_no_key' AS table_name, t.id AS row_id, NULL AS row_key FROM keyboard_no_key t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'keyboard_no_key' AND f.row_id = t.id)
UNION ALL
SELECT 'syntax_difference' AS table_name, t.id AS row_id, NULL AS row_key FROM syntax_difference t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'syntax_difference' AND f.row_id = t.id)
UNION ALL
SELECT 'keyboard' AS table_name, t.id AS row_id, NULL AS row_key FROM keyboard t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'keyboard' AND f.row_id = t.id)
UNION ALL
SELECT 'abbreviation' AS table_name, t.id AS row_id, NULL AS row_key FROM abbreviation t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'abbreviation' AND f.row_id = t.id)
UNION ALL
SELECT 'allowed_value' AS table_name, t.id AS row_id, NULL AS row_key FROM allowed_value t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'allowed_value' AND f.row_id = t.id)
UNION ALL
SELECT 'attribute' AS table_name, t.id AS row_id, NULL AS row_key FROM attribute t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'attribute' AND f.row_id = t.id)
UNION ALL
SELECT 'block_structure' AS table_name, t.id AS row_id, NULL AS row_key FROM block_structure t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'block_structure' AND f.row_id = t.id)
UNION ALL
SELECT 'block_structure_part' AS table_name, t.id AS row_id, NULL AS row_key FROM block_structure_part t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'block_structure_part' AND f.row_id = t.id)
UNION ALL
SELECT 'card_code' AS table_name, t.id AS row_id, NULL AS row_key FROM card_code t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'card_code' AND f.row_id = t.id)
UNION ALL
SELECT 'character_code' AS table_name, t.id AS row_id, NULL AS row_key FROM character_code t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'character_code' AND f.row_id = t.id)
UNION ALL
SELECT 'character_mode' AS table_name, t.id AS row_id, NULL AS row_key FROM character_mode t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'character_mode' AND f.row_id = t.id)
UNION ALL
SELECT 'charset_display' AS table_name, t.id AS row_id, NULL AS row_key FROM charset_display t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'charset_display' AND f.row_id = t.id)
UNION ALL
SELECT 'code_attribute' AS table_name, t.id AS row_id, NULL AS row_key FROM code_attribute t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'code_attribute' AND f.row_id = t.id)
UNION ALL
SELECT 'color' AS table_name, t.id AS row_id, NULL AS row_key FROM color t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'color' AND f.row_id = t.id)
UNION ALL
SELECT 'color_space' AS table_name, t.id AS row_id, NULL AS row_key FROM color_space t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'color_space' AND f.row_id = t.id)
UNION ALL
SELECT 'control_structure' AS table_name, t.id AS row_id, NULL AS row_key FROM control_structure t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'control_structure' AND f.row_id = t.id)
UNION ALL
SELECT 'control_structure_field' AS table_name, t.id AS row_id, NULL AS row_key FROM control_structure_field t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'control_structure_field' AND f.row_id = t.id)
UNION ALL
SELECT 'data_type' AS table_name, t.id AS row_id, NULL AS row_key FROM data_type t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'data_type' AND f.row_id = t.id)
UNION ALL
SELECT 'device_code' AS table_name, t.id AS row_id, NULL AS row_key FROM device_code t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'device_code' AND f.row_id = t.id)
UNION ALL
SELECT 'editor_config' AS table_name, t.id AS row_id, NULL AS row_key FROM editor_config t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'editor_config' AND f.row_id = t.id)
UNION ALL
SELECT 'editor_config_switch' AS table_name, t.id AS row_id, NULL AS row_key FROM editor_config_switch t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'editor_config_switch' AND f.row_id = t.id)
UNION ALL
SELECT 'editor_row' AS table_name, t.id AS row_id, NULL AS row_key FROM editor_row t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'editor_row' AND f.row_id = t.id)
UNION ALL
SELECT 'entry' AS table_name, t.id AS row_id, NULL AS row_key FROM entry t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'entry' AND f.row_id = t.id)
UNION ALL
SELECT 'entry_error' AS table_name, t.id AS row_id, NULL AS row_key FROM entry_error t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'entry_error' AND f.row_id = t.id)
UNION ALL
SELECT 'error' AS table_name, t.id AS row_id, NULL AS row_key FROM error t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'error' AND f.row_id = t.id)
UNION ALL
SELECT 'error_rule' AS table_name, t.id AS row_id, NULL AS row_key FROM error_rule t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'error_rule' AND f.row_id = t.id)
UNION ALL
SELECT 'example' AS table_name, t.id AS row_id, NULL AS row_key FROM example t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'example' AND f.row_id = t.id)
UNION ALL
SELECT 'feature' AS table_name, t.id AS row_id, NULL AS row_key FROM feature t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'feature' AND f.row_id = t.id)
UNION ALL
SELECT 'firmware' AS table_name, t.id AS row_id, NULL AS row_key FROM firmware t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'firmware' AND f.row_id = t.id)
UNION ALL
SELECT 'firmware_access' AS table_name, t.id AS row_id, NULL AS row_key FROM firmware_access t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'firmware_access' AND f.row_id = t.id)
UNION ALL
SELECT 'firmware_command' AS table_name, t.id AS row_id, NULL AS row_key FROM firmware_command t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'firmware_command' AND f.row_id = t.id)
UNION ALL
SELECT 'firmware_language_command' AS table_name, t.id AS row_id, NULL AS row_key FROM firmware_language_command t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'firmware_language_command' AND f.row_id = t.id)
UNION ALL
SELECT 'firmware_rom_area' AS table_name, t.id AS row_id, NULL AS row_key FROM firmware_rom_area t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'firmware_rom_area' AND f.row_id = t.id)
UNION ALL
SELECT 'firmware_state' AS table_name, t.id AS row_id, NULL AS row_key FROM firmware_state t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'firmware_state' AND f.row_id = t.id)
UNION ALL
SELECT 'form_conversion' AS table_name, t.id AS row_id, NULL AS row_key FROM form_conversion t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'form_conversion' AND f.row_id = t.id)
UNION ALL
SELECT 'function_call_precedence' AS table_name, t.id AS row_id, NULL AS row_key FROM function_call_precedence t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'function_call_precedence' AND f.row_id = t.id)
UNION ALL
SELECT 'glyph' AS table_name, t.id AS row_id, NULL AS row_key FROM glyph t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'glyph' AND f.row_id = t.id)
UNION ALL
SELECT 'hardware_module' AS table_name, t.id AS row_id, NULL AS row_key FROM hardware_module t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'hardware_module' AND f.row_id = t.id)
UNION ALL
SELECT 'internal_token' AS table_name, t.id AS row_id, NULL AS row_key FROM internal_token t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'internal_token' AND f.row_id = t.id)
UNION ALL
SELECT 'key_code' AS table_name, t.id AS row_id, NULL AS row_key FROM key_code t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'key_code' AND f.row_id = t.id)
UNION ALL
SELECT 'key_read_method' AS table_name, t.id AS row_id, NULL AS row_key FROM key_read_method t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'key_read_method' AND f.row_id = t.id)
UNION ALL
SELECT 'keyword' AS table_name, t.id AS row_id, NULL AS row_key FROM keyword t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'keyword' AND f.row_id = t.id)
UNION ALL
SELECT 'machine' AS table_name, t.id AS row_id, NULL AS row_key FROM machine t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'machine' AND f.row_id = t.id)
UNION ALL
SELECT 'machine_market' AS table_name, t.id AS row_id, NULL AS row_key FROM machine_market t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'machine_market' AND f.row_id = t.id)
UNION ALL
SELECT 'machine_peripheral' AS table_name, t.id AS row_id, NULL AS row_key FROM machine_peripheral t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'machine_peripheral' AND f.row_id = t.id)
UNION ALL
SELECT 'memory_area' AS table_name, t.id AS row_id, NULL AS row_key FROM memory_area t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'memory_area' AND f.row_id = t.id)
UNION ALL
SELECT 'memory_pointer' AS table_name, t.id AS row_id, NULL AS row_key FROM memory_pointer t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'memory_pointer' AND f.row_id = t.id)
UNION ALL
SELECT 'musical_note' AS table_name, t.id AS row_id, NULL AS row_key FROM musical_note t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'musical_note' AND f.row_id = t.id)
UNION ALL
SELECT 'palette' AS table_name, t.id AS row_id, NULL AS row_key FROM palette t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'palette' AND f.row_id = t.id)
UNION ALL
SELECT 'parameter' AS table_name, t.id AS row_id, NULL AS row_key FROM parameter t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'parameter' AND f.row_id = t.id)
UNION ALL
SELECT 'parameter_kind' AS table_name, t.id AS row_id, NULL AS row_key FROM parameter_kind t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'parameter_kind' AND f.row_id = t.id)
UNION ALL
SELECT 'parameter_limit' AS table_name, t.id AS row_id, NULL AS row_key FROM parameter_limit t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'parameter_limit' AND f.row_id = t.id)
UNION ALL
SELECT 'program_layout_field' AS table_name, t.id AS row_id, NULL AS row_key FROM program_layout_field t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'program_layout_field' AND f.row_id = t.id)
UNION ALL
SELECT 'screen_code' AS table_name, t.id AS row_id, NULL AS row_key FROM screen_code t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'screen_code' AND f.row_id = t.id)
UNION ALL
SELECT 'syntax_form' AS table_name, t.id AS row_id, NULL AS row_key FROM syntax_form t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'syntax_form' AND f.row_id = t.id)
UNION ALL
SELECT 'token' AS table_name, t.id AS row_id, NULL AS row_key FROM token t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'token' AND f.row_id = t.id)
UNION ALL
SELECT 'type_declaration' AS table_name, t.id AS row_id, NULL AS row_key FROM type_declaration t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'type_declaration' AND f.row_id = t.id)
UNION ALL
SELECT 'variable_kind' AS table_name, t.id AS row_id, NULL AS row_key FROM variable_kind t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'variable_kind' AND f.row_id = t.id)
UNION ALL
SELECT 'variable_layout_field' AS table_name, t.id AS row_id, NULL AS row_key FROM variable_layout_field t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'variable_layout_field' AND f.row_id = t.id)
UNION ALL
SELECT 'firmware_command_action', NULL, t.firmware_command_id || '/' || t.action_id FROM firmware_command_action t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'firmware_command_action' AND f.row_key = t.firmware_command_id || '/' || t.action_id) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'firmware_command' AND p.row_id = t.firmware_command_id)
UNION ALL
SELECT 'firmware_command_state', NULL, t.firmware_command_id || '/' || t.state_id FROM firmware_command_state t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'firmware_command_state' AND f.row_key = t.firmware_command_id || '/' || t.state_id) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'firmware_command' AND p.row_id = t.firmware_command_id)
UNION ALL
SELECT 'firmware_error_command', NULL, t.error_id || '/' || t.firmware_command_id FROM firmware_error_command t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'firmware_error_command' AND f.row_key = t.error_id || '/' || t.firmware_command_id) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'firmware_command' AND p.row_id = t.firmware_command_id)
UNION ALL
SELECT 'firmware_ignored_code', NULL, t.firmware_id || '/' || t.first_code FROM firmware_ignored_code t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'firmware_ignored_code' AND f.row_key = t.firmware_id || '/' || t.first_code) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'firmware' AND p.row_id = t.firmware_id)
UNION ALL
SELECT 'firmware_input_key', NULL, t.firmware_id || '/' || t.code FROM firmware_input_key t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'firmware_input_key' AND f.row_key = t.firmware_id || '/' || t.code) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'firmware' AND p.row_id = t.firmware_id)
UNION ALL
SELECT 'form_action', NULL, t.form_id || '/' || t.action_id FROM form_action t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'form_action' AND f.row_key = t.form_id || '/' || t.action_id) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'syntax_form' AND p.row_id = t.form_id)
UNION ALL
SELECT 'key_position_evidence', NULL, CAST(t.machine_id AS TEXT) FROM key_position_evidence t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'key_position_evidence' AND f.row_key = CAST(t.machine_id AS TEXT))
UNION ALL
SELECT 'machine_dialect', NULL, t.machine_id || '/' || t.dialect_id FROM machine_dialect t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'machine_dialect' AND f.row_key = t.machine_id || '/' || t.dialect_id) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'machine' AND p.row_id = t.machine_id)
UNION ALL
SELECT 'machine_hardware_module', NULL, t.machine_id || '/' || t.hardware_module_id FROM machine_hardware_module t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'machine_hardware_module' AND f.row_key = t.machine_id || '/' || t.hardware_module_id) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'machine' AND p.row_id = t.machine_id)
UNION ALL
SELECT 'palette_entry', NULL, t.palette_id || '/' || t.idx FROM palette_entry t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'palette_entry' AND f.row_key = t.palette_id || '/' || t.idx) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'palette' AND p.row_id = t.palette_id)
UNION ALL
SELECT 'palette_selector', NULL, t.entry_id || '/' || t.value || '/' || t.palette_id FROM palette_selector t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'palette_selector' AND f.row_key = t.entry_id || '/' || t.value || '/' || t.palette_id) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'palette' AND p.row_id = t.palette_id)
UNION ALL
SELECT 'parameter_kind_base_mark', NULL, t.parameter_kind_id || '/' || t.mark || '/' || t.side FROM parameter_kind_base_mark t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'parameter_kind_base_mark' AND f.row_key = t.parameter_kind_id || '/' || t.mark || '/' || t.side) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'parameter_kind' AND p.row_id = t.parameter_kind_id)
UNION ALL
SELECT 'procedure_action', NULL, t.procedure_id || '/' || t.action_id FROM procedure_action t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'procedure_action' AND f.row_key = t.procedure_id || '/' || t.action_id) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'procedure' AND p.row_id = t.procedure_id)
UNION ALL
SELECT 'procedure_step', NULL, t.procedure_id || '/' || t.position FROM procedure_step t WHERE t.evidence = 'MANUAL' AND NOT EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'procedure_step' AND f.row_key = t.procedure_id || '/' || t.position) AND NOT EXISTS (SELECT 1 FROM fact_source p WHERE p.table_name = 'procedure' AND p.row_id = t.procedure_id);

-- Must be empty: errors and warnings whose links do not fit (D-0318, D-0321).
--  ACCESS_ERROR_OTHER_FIRMWARE  firmware_access.error_id is not an error of the same firmware
--  ESCALATES_OTHER_OWNER        the error a warning escalates to has another owner (layer or firmware), or is itself a WARNING
--  WARNING_TRAPPABLE            a WARNING with trappable not NULL (nothing to trap)
CREATE VIEW v_error_problem AS
SELECT 'ACCESS_ERROR_OTHER_FIRMWARE' AS problem, a.id AS row_id, a.firmware_id AS owner_id, a.syntax AS detail
FROM firmware_access a
JOIN error e ON e.id = a.error_id
WHERE e.firmware_id IS NOT a.firmware_id
UNION ALL
SELECT 'ESCALATES_OTHER_OWNER', e.id, COALESCE(e.layer_id, e.firmware_id), e.code
FROM error e
JOIN error t ON t.id = e.escalates_to_error_id
WHERE t.layer_id IS NOT e.layer_id OR t.firmware_id IS NOT e.firmware_id OR t.severity <> 'ERROR'
UNION ALL
SELECT 'WARNING_TRAPPABLE', e.id, COALESCE(e.layer_id, e.firmware_id), e.code
FROM error e
WHERE e.severity = 'WARNING' AND e.trappable IS NOT NULL;
