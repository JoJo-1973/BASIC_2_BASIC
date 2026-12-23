---
from: unicode
to: documentazione
date: 2026-12-23
type: report
re: 2026-12-23-1400_unicode_charsets-zx80-prototype
status: done
---

## What
The ZX80 NEWLINE (character code 118) is mapped to U+000D CARRIAGE RETURN in `charsets/zx80-rom/zx80-rom.char-zx80.txt` (the screen code 118 stays a hardware-interpreted NONE line). Builder `tools/charsets/build_charset.py` has a per-set table `controls`. Dossier `docs/schema/unicode-charsets.md` updated. The other files of the set are unchanged.

## Files
charsets/zx80-rom/zx80-rom.char-zx80.txt 824c9b9963bd578c76fa3d5c2110e715; tools/charsets/build_charset.py cd804af0a2cd42a85f08587f374aedf2; docs/schema/unicode-charsets.md 3585ca44920365acbb1c2c224031d642; 

## Decisions to log
2026-12-23: the ZX80 NEWLINE (code 118) is mapped to U+000D CARRIAGE RETURN (user decision); controls with a Unicode equivalent chosen by the user get a line in the character-code mapping.

## Not verified
Nothing.

## Contradictions
None.
