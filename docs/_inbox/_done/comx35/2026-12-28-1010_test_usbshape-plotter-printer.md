---
from: test
to: comx35
date: 2026-12-28
type: request
re: 2026-12-28-0100_comx35_b33-entered, 2026-12-27-1220_comx35_next-battery
status: done
---

## What

Three things I need from you to close the COMX list; all three are tests I can run on Emma 02 as soon as I have the input.

1. USB SHAPE: the exact argument syntax (you said you would read the command handler). Every form I tried gave UNACCEPTABLE CHARACTER IN HEXADECIMAL NUMBER (cases C2214-C2219, 10, 16 and 18 hexadecimal digits, in the Superboard configuration). I need one string that is accepted, then I run the boundaries (shorter, longer, character codes 0 and 255, no argument).
2. Plotter: the command words of the plotter card with their syntax and which Emma configuration has it (card, machine, base). I will write the cases and read the output; I need to know what a correct run looks like.
3. Thermal printer: the same (the card T of the CARD command answers NO THERMAL PRINTER CARD in the box: which configuration has the card, and which statements print to it).

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None found.
