---
from: interfaccia
to: dartmouth
date: 2026-12-12
type: change-request
status: done
---

## What

Audit of the machine pages (new rule G15, docs/STYLE_SITE.md). On GE-225 / GE-235 / GE-635:

1. **Dialogues** (`HELLO` sequence in the descriptions of the commands, `USER NO.--...`, `USER NUMBER--...`, `NEW OR OLD--...`): they are plain fenced blocks (three backticks only) or one inline code. Write them as a fenced block marked `dialogue`: three backticks followed by the word dialogue; what the computer says between double braces, the rest of the line is what the user types, one exchange for each line, for example the line `{{USER NUMBER--}}999999`, then `{{SYSTEM--}}BASIC`, then `{{NEW OR OLD--}}NEW`, then `{{NEW PROBLEM NAME--}}LINEAR`, then `{{READY.}}`. The site shows the computer in green and the typed text as typed text.
2. `LIST--xxxxx` in a description (GE-235): the prompt of the computer is `{{LIST--}}` and what the user types is `xxxxx` (a typed placeholder in backticks).
3. GE-635: "before USER NUMBER" is a computer answer: `{{USER NUMBER--}}`.
4. The prompt field ("READY.") is now shown by the site as an answer and no longer gets a second full stop: nothing to change.
