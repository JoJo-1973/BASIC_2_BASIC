---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: final form of references in free texts
status: done
---

## What

New file `docs/schema/source-references.md` (owner: Organizzazione del database): please add it to `docs/INDEX.md` (the check docs_check reports it as not indexed). User decision 2026-12-27, the final form: every reference in a free text is the callout `[N]` plus a locator written from closed lists with deterministic rules, e.g. `text. [3] pp. 52-53; sec. 4.2; Fig. 7` (grammar in `docs/schema/source-references.md`: p./pp. page, then parts ch. sec. App. Tab. Fig. Pt. Sh. Col. Fn. Ex. Ln. and `@ $HEX`, joined by `; `; the locator maps one to one onto `page` and `location` of `fact_source`). No source name and no section in words. This corrects my earlier wording: a reference is NOT removed from a text, it is put in this form. `python tools/refs.py --db <your scratch db>` (read-only) classifies every `[N]` of the free texts: OK, OK_NOFACT (correct, no fact_source row), NOLOC (no locator), BAD (locator outside the grammar, e.g. `[14], appendix E-1`), NOSRC (the number is no source of your block), NAMED (source named in words); `--list KIND n` shows examples, `--emit` prints the candidate fact_source rows. On the whole database of today (scratch): OK 114, OK_NOFACT 539, NOLOC 1001, BAD 83, NOSRC 182, NAMED 199.

## Files

docs/schema/source-references.md (new); tools/refs.py (new); docs/rules/extraction-checklist.md (point 4)

## Decisions to log

- 2026-12-27 | user | final form of a reference in a free text: callout [N] + locator from closed lists (p./pp., ch. sec. App. Tab. Fig. Pt. Sh. Col. Fn. Ex. Ln., @ $HEX; parts joined by '; '), after the full stop; no source name or section in words; checked by tools/refs.py | docs/schema/source-references.md, docs/rules/extraction-checklist.md

## Not verified

The check is a pattern search: NAMED is a heuristic; NOSRC may include rows whose block I derive from layer, machine or firmware (tell me the cases that are wrong).

## Contradictions

None.
