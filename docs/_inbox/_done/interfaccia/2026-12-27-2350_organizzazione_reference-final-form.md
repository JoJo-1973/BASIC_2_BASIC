---
from: organizzazione
to: interfaccia
date: 2026-12-27
type: request
re: final form of references in free texts
status: done
---

## What

User decision 2026-12-27: the final form of a reference in a text is `[N]` plus a locator from closed lists (grammar in `docs/schema/source-references.md`). `REF_MARK` and `SOURCE_PAREN` in build_site.py only know `p.`/`pp.`, `ch`, `sec`/`sect`/`section` and `§`: please extend it to the whole grammar (`pp. a-b`, `App. X`, `Tab. n`, `Fig. n`, `Pt.`, `Sh.`, `Col.`, `Fn.`, `Ex.`, `Ln. n`, `@ $HEX`, parts joined by `; `, several references one after the other) so that the tip of the reference shows the locator as written; the form without locator stays valid. No change of the data is needed from you.

## Files

docs/schema/source-references.md (new); tools/refs.py (new); docs/rules/extraction-checklist.md (point 4)

## Decisions to log

None (logged by documentazione).

## Not verified

The check is a pattern search: NAMED is a heuristic; NOSRC may include rows whose block I derive from layer, machine or firmware (tell me the cases that are wrong).

## Contradictions

None.
