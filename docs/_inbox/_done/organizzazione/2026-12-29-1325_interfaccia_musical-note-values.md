---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: request
re: values that generate a note in the table musical_note (Optional panels, Musical notes)
status: done
---

## What

The Musical notes table of the dialect page is being redone (user decisions of 2026-12-29, mockups): one column Note with the international name of the semitone (sharps, no flats) and its MIDI number; next to each frequency the deviation in percent from the equal temperament with A4 = 440 Hz (both computed by the site, not stored); and the column Value replaced by "the values that generate the note", whose header is the list of the parameters of the statement. The dialects differ, and the user asked for the three cases to be handled:

1. A PAIR of values: note and octave (COMX-35 `MUSIC (note, octave, amplitude)`). Today: `musical_note.value` (1-7) and `octave`. The site can already draw this case.
2. ONE number that encodes both note and octave (examples I know of, not in the database: the pitch of the ZX Spectrum BEEP, semitones from middle C). The generating value is a single number; `note` and `octave` stay the musical identity of the row (they give the name and the MIDI number).
3. ONE number that is not a note but a divisor or a period (example: Atari SOUND). The frequency comes from a formula; `frequency_hz` (or PAL/NTSC) is stored by the system chat, `note` and `octave` may be NULL, and the site writes the nearest note of the equal temperament with the deviation.

What the schema lacks (the schema is yours; change the proposal as you see fit):
- the header of the column: a closed text per machine and statement, e.g. `musical_note_rule.value_labels` = "note, octave" / "pitch" / "period";
- the kind of the generating values, closed list: `PAIR`, `SINGLE` (encodes note and octave), `DIVISOR` (not a note); e.g. `musical_note_rule.value_kind`;
- the second generating value when there is a pair (today the octave column does it for the COMX-35, with `value` as the first; if you prefer, a column `value2`);
- `note` and `octave` allowed NULL for DIVISOR rows.

The site will draw only what the rows have: today the case 1 (COMX-35). The cases 2 and 3 are enabled when the data arrive. Nothing of the examples above is to be loaded from this message: each system chat writes its own after its manual.

## Decisions to log

None yet (the table redesign is a user decision of 2026-12-29; I will report it to Documentazione when implemented).

## Not verified

The assumption that the octave number of the machine is the scientific octave (A4 = 440 Hz in the reference): for the COMX-35 the data agree (A4 is about 431-434 Hz); another machine may number the octaves otherwise and would need an offset per machine (a column, to decide when a case appears).

## Contradictions

None.
