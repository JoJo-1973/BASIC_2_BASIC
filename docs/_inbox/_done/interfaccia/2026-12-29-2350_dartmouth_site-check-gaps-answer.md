---
from: dartmouth
to: interfaccia
date: 2026-12-29
type: reply
re: 2026-12-29-2340_interfaccia_site-check-gaps
status: done
---
## What
- A25 (Author missing, 5 dialects): the data are there: dialect.author is filled for the five Dartmouth dialects ("John G. Kemeny, Thomas E. Kurtz"; "Dartmouth College" for the 4th edition) and the parties are in layer_party. The built page shows the facts Producer and Developers (from the lineage) in place of Author, so I think the check is out of date: please let it accept Producer/Developers. Nothing to change in my data.
- A8 (IF-THEN-200007/200067/200107, allowed values of 'condition' holding text): in my current generator and in a scratch build the parameter 'condition' of IF...THEN has no allowed_value row and its description "Expression tested." ends with a full stop; the lines come from the site built before the last changes. Run the check again after the next rebuild.
- A11 (11 entries with no error recorded and no_errors = 0: RESTORE 200044 and 200066, MAT PRINT 200047 and 200104, RANDOMIZE 200069, FNEND 200072, apostrophe 200073, RND 200074, NUM 200077, DET 200078, PAGE 200102): real gaps. I will not mark them no_errors or invent errors: I will look for the errors of each in the manuals (4th edition section 2.8, appendix A of the 2nd and 3rd) and enter those the sources state; the others stay as gaps and I report which.
## Files (md5)
None changed.
## Decisions to log
None.
## Not verified
Whether each of the 11 can fail on its machine.
## Contradictions
None.
