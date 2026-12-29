---
owner: chat "Organizzazione del database"
scope: how a reference to a source is written in a free text (the callout [N] plus a locator from closed lists), how it maps onto fact_source, and the check tools/refs.py
status: draft
last_review: 2026-12-27
cap: 15 KB
---

# References to sources in free texts

User decision 2026-12-27: the final form of every reference in a free text (`notes`, `description`, `cause`, `action`, `difference_notes`, `expected_result`, `question`, `effect`, `hw_effect`...) is a **callout `[N]` plus a locator** written from closed lists with deterministic rules. Nothing else: no source name, no section in words ("Manual A.2", "the manual gives", "appendix E-1"). Rule A26 of the site (`docs/STYLE_SITE.md`): the reference follows the full stop of the sentence it supports, `text. [3] p. 52; sec. 4.2`.

## Grammar

```
REFERENCE := "[" N "]" [ " " LOCATOR ]
LOCATOR   := PART ( "; " PART )*
PART      := "p. " PAGE | "pp. " PAGE "-" PAGE | LABELPART | "@ $" HEX [ "-$" HEX ]
LABELPART := ABBR " " LABEL [ "-" LABEL ]
ABBR      := ch. | sec. | App. | Tab. | Fig. | Pt. | Sh. | Col. | Fn. | Ex. | Ln.        (the closed list of v_page_location_problem)
PAGE      := digits | roman numerals | letter "-" digits        (as printed, no "p." and no words inside)
LABEL     := letters and digits with dots (4.2, A.2, B)
```

- `N` is the number of the source in the block of ids of the system (source id = block + N, as `build_site.py` resolves it; the block comes from the layer, machine or firmware of the row, else from its id).
- Several sources: one reference after the other, separated by a space, each with its own locator (`[1] p. 5 [2] sec. 3`); parts of one locator are separated by `; `.
- The locator maps one to one onto the columns of `fact_source`: the `p.`/`pp.` part is `page` (without the prefix), the other parts joined by `; ` are `location`. Example: `[3] pp. 52-53; sec. 4.2; Fig. 7` = source `block+3`, page `52-53`, location `sec. 4.2; Fig. 7`.
- A reference with no locator (`[3]`) is accepted only for a source that has no pages or divisions (a web page, a short note); otherwise it is a gap (`NOLOC` in the check).

## From the text to `fact_source` (build)

User decision 2026-12-27: owners write only the text. At the end of `build_database.py` (last step, normal mode only) `refs.derive_fact_source` reads every correct `[N] LOCATOR` of the free texts of the rows of the tables that `fact_source` lists (tables with an `id`) and inserts one `fact_source` row (`INSERT OR IGNORE`): source = block + N, `page` and `location` from the locator. A reference with no locator, or whose source does not exist, creates nothing (it shows as NOLOC or NOSRC in the check). A fact with no sentence to carry a reference (a key position, a glyph) still needs its own `fact_source` row written by the generator. Scratch build 2026-12-27: 632 references, 571 new rows.

## Check and conversion

`python tools/refs.py [--db file]` (read-only) scans the free-text columns of every table that has an `id` and classifies each `[N]`: OK (grammar ok and a `fact_source` row exists for that row and source), OK_NOFACT (grammar ok, no row), NOLOC (no locator), BAD (a locator outside the grammar, e.g. `[14], appendix E-1`), NOSRC (`[N]` is no source of the block: wrong number or wrong block), NAMED (a source named in words: a heuristic). `--list KIND [n]` shows examples, `--emit` prints the candidate `fact_source` rows (table, row id, source id, reference) of the correct references. Old forms are normalised with `tools/page_split.py`. The goal: BAD, NOSRC and NAMED empty, NOLOC only for sources without a place.

Ownership: each chat corrects the texts of its own rows in its generator; this file and `tools/refs.py` are kept by "Organizzazione del database". `fact_source` stays the structured record (`docs/schema/fixed-tables.md`); the reference in the text is what the reader of the site sees.
