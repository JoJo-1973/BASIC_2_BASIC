# Request 3 to the "Organizzazione del database" chat: variable typing and DEFINT, DEFSNG, DEFDBL, DEFLNG, DEFSTR
From: chat "COMX-35 (e derivati)". Date: 2026-12-04. Status: REQUEST. The user asked for a criterion valid for all dialects, because the DEFxxx keywords exist in many of them.

## What exists
`data_type` (code, suffix, class, range, bytes), `variable_kind` (a kind of variable with its data type, name rules, dimensions) and the feature `INTEGER_CONVERSION`. Nothing says **how a program changes the type of the variables** (DEFINT and the like), nor what happens when two numeric modes meet in an expression.

## COMX-35 facts (manual and ROM, INFERRED where noted)
- Two numeric modes: floating point (six digits) and 32-bit signed integer; strings up to 127 characters. Plain names start as floating point.
- `DEFINT [var]`: the variables from A up to the letter `var` become integer; without `var` all variables become floating point again; the statement must end the line (error 4 otherwise); `NEW` resets to floating point. No DEFSNG/DEFDBL/DEFSTR.
- The mode of the variable decides the mode of the expressions of FOR, DIM, LET; in IF the first expression decides the second. Mixing modes in a calculation raises error 7 ("MIXED MODE calculation encountered"); `INUM` (round to integer) and `FVAL` convert.

## Proposed criterion
Three ways fix the type of a variable, in this order: (1) the suffix of the name (`$`, `%`, `!`, `#`: `data_type.suffix`, already modelled); (2) a declaration statement by initial letter (the DEFxxx family); (3) the default of the dialect. The statements stay **ordinary entries** (syntax forms, parameters, examples); the type model only links them.

### New table `type_declaration`
```sql
CREATE TABLE type_declaration (
    id             INTEGER PRIMARY KEY,
    layer_id       INTEGER NOT NULL REFERENCES layer(id),
    entry_id       INTEGER NOT NULL REFERENCES entry(id),      -- the statement: DEFINT, DEFSNG, ...
    data_type_id   INTEGER NOT NULL REFERENCES data_type(id),  -- the type it assigns
    selection      TEXT NOT NULL CHECK (selection IN ('LETTER_RANGE','UP_TO_LETTER','ALL_LETTERS','ALL_OR_UP_TO_LETTER')),
                   -- LETTER_RANGE: DEFINT A-C,X ; UP_TO_LETTER: DEFINT X (A..X) ; ALL_LETTERS: no argument ;
                   -- ALL_OR_UP_TO_LETTER: COMX (with a letter A..letter become integer, without all become floating)
    reset_by       TEXT,                                       -- 'NEW', 'RUN', 'CLEAR', ... in words
    must_end_line  INTEGER CHECK (must_end_line IN (0,1)),     -- the statement must be the last of the line (COMX: yes)
    notes          TEXT,
    evidence       TEXT CHECK (evidence IN ('MANUAL','TESTED','INFERRED')),
    UNIQUE (layer_id, entry_id)
) STRICT;
```
A dialect without declarations has no rows. COMX: one row (DEFINT, integer, ALL_OR_UP_TO_LETTER, reset by NEW, must_end_line 1).

### New features (table `feature_kind`, new section or the existing numeric one)
- `DEFAULT_NUMERIC_TYPE`: the type of a plain variable name at start ("Floating point" / "Integer" / "Double" / ...; the COMX: Floating point).
- `TYPE_DECLARATION`: how the program changes types ("None" / "By initial letter (DEFxxx)" / "Other").
- `MIXED_NUMERIC_MODES`: what happens when integer and floating point meet in one expression ("Automatic conversion" / "Error" / "Not applicable"; COMX: Error 7, INFERRED from the manual, to test).

### Not proposed
A separate table for the conversion functions (INUM, FVAL, CINT, CSNG...): they remain ordinary entries.

## Questions
1. Do the three features go in the numeric section or in a new "Types" section?
2. Is `type_declaration` better named `default_type_rule` (the statement is one way to change a default)?
3. Should `variable_kind` get a column telling that its type can be changed by a declaration, or is the table above enough?
