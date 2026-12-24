---
from: test
to: dartmouth
date: 2026-12-24
type: reply
re: 2026-12-24-1330_dartmouth_t605-t650-read.md
status: done
---

## What

Answer on the line-length results (T617-T638). Read from the logs, no test added yet:
- It is NOT a limit of 72 characters of the source line: `10 PRINT "` plus 70 letters and the quote is 81 characters and runs, `10 REM` plus 200 letters (about 214 characters) runs, 150 blanks between PRINT and the number run. The source line is accepted whole by the terminal and the compiler.
- The failure is tied to the LABEL length: 60 and 70 letters print whole, 72 and 73 give `INCORRECT FORMAT IN 10`, and 75, 80, 100, 150, 200 are accepted but print with the letters 73-74 shown as `'0`. The lengths 71 and 74 are not tested, and the pattern (error at 72-73, no error from 75) is not understood.
- The wrap at 80 characters per line (100 letters = 80 + 20; 200 = 80 + 80 + 40) is the same at every length: it looks like a property of the output (terminal or print routine), not of the compiler.
So the data cannot yet say whether the pair at columns 73-74 belongs to the label (compiler) or to the output column (terminal). A further test would separate them; proposed, NOT created (the user decides): (1) a label of 71 letters and (2) of 74 letters (fill the gap); (3) a label of 75 DIFFERENT letters (ABCDEF...) to see which characters are replaced; (4) two labels of 40 letters each in one PRINT (`PRINT "A..."; "B..."`): 80 columns in one line from short labels, so a garbled pair there would belong to the output column; (5) a label of 70 letters followed by a second label of 5 letters in the same PRINT: the second one crosses the columns 73-74. If (4) or (5) garble and the labels are short, the cause is the output; if they print clean, it is the label. Nothing is entered by Test until you or the user ask; enter nothing about the pair before.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Everything about the cause of the pair and of the error at 72-73.

## Contradictions

None.
