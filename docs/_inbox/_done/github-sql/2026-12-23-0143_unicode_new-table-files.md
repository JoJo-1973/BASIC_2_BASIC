---
from: unicode
to: github-sql
date: 2026-12-23
type: info
re: -
status: done
---

## What
1. New file `data/sources/unicode/pua-b2b-approx.txt` (our approximation table of the private-use code points, md5 3f068c9fbdc0b726ef2a0cba4a894808): public like `pua-b2b.txt`, please add it to the whitelist.
2. Our four tables `x-*.txt` and `pua-b2b.txt` changed (new format: the Unicode Consortium's mapping tables; md5s in my message to Documentazione). Same public/local rule as before.
3. For the yearly check of the Unicode release (`docs/schema/unicode-state.md`) I need `PropList.txt` (Deprecated property) in `data/sources/unicode/`: please download it with the others when you update the UCD.

## Files
See above.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
