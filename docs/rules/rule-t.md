---
owner: chat "Documentazione"
scope: Rule T, the standing rule for marking a fact TESTED: scope of a run, review of all the properties of the entry, mandatory battery, report; the check in the database (entry_review, v_entry_review_gap)
status: draft
last_review: 2026-12-26
cap: 15 KB
---

# Rule T: a result on the machine never closes only the row it was run for

User decision 2026-12-26 (D-0428, wording proposed by the chat COMX-35, principle and extension approved by the user): passing a fact to TESTED requires the review of all the properties of its entry. It is a DEFAULT CHECK for every dialect of every machine, past, present and future (not a COMX-only task). The values MANUAL, TESTED and INFERRED say where a fact comes from, not how reliable it is (D-0423); results of an internal emulator stay INFERRED (D-0327..D-0331).

1. **Scope.** A row becomes TESTED only for what the run exercised, on the same dialect, version and configuration (layer, ROM, cards) as the row. A run on another version or configuration is recorded as INFERRED for the row (example: the CARD of the box firmware says nothing about the CARD of F&M V2.00).
2. **Review of the whole entry.** When any row of an entry (form, parameter, error, example, limit, return type) is set to TESTED, the owner reviews the other properties of the same entry against the result and records, for each, CONFIRMED, CORRECTED or NOT_COVERED. A contradicted property is corrected in the same change (CORRECTED); a property not covered keeps its previous evidence. The eight properties:
   1. syntax (required and optional parts, punctuation, parentheses, order);
   2. parameter types (variable or expression, string literal or variable, number kind);
   3. limits and what happens outside them;
   4. return type and range;
   5. errors raised and when;
   6. effect;
   7. state dependence (direct mode or in a program);
   8. differences between versions.
3. **Mandatory battery.** For every statement, function and operator of every dialect the test plan includes: the call without arguments; with each optional part left out; one argument too many; the lowest, the highest and one value outside each limit; a number where a string is expected and the reverse; a string literal where a variable is required; typed directly and run in a program; with and without the parentheses or commas of the form. The result of each is entered in the entry (syntax, limits, errors) before the owner marks the entry as reviewed. The battery is the standard test plan of every system, run on the machine or on the accepted emulator; Test and Emulatori are the tools, the results go to the owner of the entry as INFERRED or TESTED by the evidence rules.
4. **Report.** The owner reports in the progress message the entries not yet reviewed under this rule.

## The check in the database (Organizzazione, D-0429)

- Table `entry_review`: one row per entry and property (the eight above), with the value CONFIRMED, CORRECTED or NOT_COVERED, the date and the source of the review.
- View `v_entry_review_gap`: the entries that have a TESTED fact and fewer than eight review rows. Empty = the rule is satisfied. It works for every system with no per-system code (columns and CHECKs are in `schema.sql`).
- Past: every row already TESTED is re-reviewed under this rule; present and future: every new TESTED row passes it.

## Scope: tests are for behaviour, not for static facts (D-0449)

A static fact of a dump (token value, keyword string, error text, table, address, code, bitmap) is MANUAL when the original dump's md5 is in the source, a re-runnable script in `tools/<cpu>/` compares it with the database and `fact_source` gives the addresses in `location` (rules: `docs/rules/extraction-checklist.md`, point 3 of Coverage and reliability). No test is designed for a static fact. Behaviour (effects, limits, error conditions, state dependence) and whatever needs the code to be interpreted stays INFERRED until a manual states it or a test shows it (TESTED): tests are reserved for what static analysis cannot settle with certainty. A disagreement between dump and manual is a contradiction reported to the user. The glyph rule below is the same principle.

## Tables without entry_review and glyphs (D-0440, D-0441)

- For the tables that have `evidence` but no entry review (errors, limits, data and variable kinds, procedure steps, firmware, musical notes, palettes, machine and modules...), a row is TESTED only when the test covered that very row.
- `glyph.evidence` says where the bitmap comes from: MANUAL only for a ROM dump with its md5 in the source of the charset; a bitmap read from an image (datasheet, web page) or RECONSTRUCTED is INFERRED (D-0447); TESTED only for a whole charset, after a pixel-by-pixel comparison of the screenshot cells (a BASIC program prints every code on the emulator or the machine) with the stored bitmaps. User exceptions of 2026-12-28 (D-0472, D-0473): the Apple-1 bitmaps are MANUAL on the MAME checksums of s2513.d2 (CRC32 a7e567fc, SHA1 b18aae0a2d4f92f5a7e22640719bbc4652f3f4ee, read from mame.exe, not from a dump file) and the re-runnable script `tools/6502/glyph_mame_check.py`; the Replica 1 bitmaps are MANUAL from the listing of its video firmware (a listing of data equals a dump). The check proves code-to-glyph mapping, dot order and inversion, not the ROM dump; a glyph that differs is a correction, not TESTED.

## DTSS-Win and the Dartmouth layers (D-0550, replaces D-0544)

For ALL the Dartmouth layers (1st to 5th edition), a row raised from DTSS-Win (compiler of February 1965, matching no documented edition) is TESTED only when the manual of that edition states the fact and DTSS-Win agrees; otherwise it is MANUAL or INFERRED with the difference in the notes. The review of Rule T follows this.

## First finds (COMX-35, 2026-12-26)

FORMAT needs its argument (error 9); CALL requires the parentheses; the comparison of strings needs a string variable on the left (error 9) and has no ordering operators (error 47); COLOR accepts values outside 1-12 and maps them; CARD V2.00 had been tested with the wrong form.
