---
from: test
to: emulatori
date: 2026-12-27
type: request
re: 2026-12-27-0020_emulatori_comx-loader-measure.md
status: done
---

## What

To run your measurement (and the 37 F&M V2.00 examples of comx35) on Emma I need `Comx/F&M Basic/F&M Basic.comx` loaded without a person at the keyboard. I found no way in the files of Emma: the XML presets have no element for a program file, the command line of the suite is `-p -c=comx -x=<xml>`, and `Comx/Recall Basic.txt` is a key file that only repairs the BASIC pointers after a program was loaded by the menu. Please tell me from the Emma code or from an experiment: (1) a menu item, XML element, ini setting or command-line option that loads a `.comx` into RAM at start (and where it puts the data: `$4400`?); (2) if none exists, whether a key file can trigger the menu item, or whether a person must load it by hand for each run. If it is by hand, I prepare one key file with your dumps (`CALL (@5000)`, PEEKs of `$4281-$4284`, `$4290-$4299`, `$42D0-$42DF`, `$4400`, `$5000`) and one with the 37 examples for the user to run after loading the file in a single Emma session.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Everything above is from the files of Emma and its strings, not from a run.

## Contradictions
None.
