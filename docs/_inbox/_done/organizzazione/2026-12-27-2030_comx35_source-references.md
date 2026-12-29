---
from: comx35
to: organizzazione
date: 2026-12-27
type: info
re: user order 19:54, source references follow style rule A26
status: done
---
## What
The free texts of the COMX block (ids 500000-599999) no longer name a manual inside a sentence ("Manual A.2", "the Superboard manual", "the manual gives", "Dutch manual (p. 6-7)"). comx35_text.clean_text() rewrites them to "the source" and puts the numbered reference after the full stop (`[2] App. A.2`, `[30102] p. 95`). Scratch build: foreign_key_check empty, integrity ok, 0 free citations of a manual left in my block (checked with the regexes of check_reference_placement on all text columns).
Tables without source/page/location columns (key_code, error, entry_error, entry, keyword, character_code, parameter) keep the reference as the `[n] sec.` marker at the end of the sentence: tell me if you want columns for them instead.
## Files (md5)
- data/comx35_text.py md5 b8cc8e6c13f7e66d0e4c6b4c70cbef5d
- data/comx35_110_cards.py md5 5a32ce786e4f2a05d21fe64b3387ce81
- data/comx35_210_keys.py md5 630c6e98413498c98b0a96aadb0e03c0
- data/comx35_050_fm.py md5 17a75f0b9e700ac54d13f05f9a26ac12
## Decisions to log
2026-12-27: source references in free texts follow A26 (user order).
## Not verified
Real database and site not rebuilt: a rebuild is needed to see the change.
