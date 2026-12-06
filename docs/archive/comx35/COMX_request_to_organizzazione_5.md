# Richiesta per Organizzazione: azioni mancanti per il COMX BASIC V1.00
2026-12-04, chat "COMX-35 (e derivati)". Regola PROJECT.md (2026-11-29): ogni forma ha almeno un'azione; se nessuna del catalogo va bene, la chat del dialetto propone il codice. 17 forme del COMX sono oggi senza azione (nessun codice inventato, nessun collegamento forzato). Per ogni azione: codice proposto, nome, gruppo, descrizione, sintassi coperta, voci.

| Codice | Nome | Gruppo | Descrizione | Sintassi | Voce COMX |
|---|---|---|---|---|---|
| `VAR_TYPE_DECLARE` | Declare the numeric type of variables | VARIABLES | Sets which variable names are integer or floating point (DEFINT, DEFSNG...) | `DEFINT [var]` | DEFINT |
| `PROG_EDIT` | Edit a program line | PROGRAM | Brings an existing line back for correction | `EDIT expr` | EDIT |
| `PROG_RENUMBER` | Renumber the program | PROGRAM | Renumbers the lines and the references to them | `RENUMBER [N]` | RENUMBER |
| `PROG_TRACE` | Trace the execution | PROGRAM | Prints each line number as it executes | `TRACE expr` | TRACE |
| `MEM_PROGRAM_END` | Address of the end of the program | MEMORY | Gives or prints the first free address after the program | `EOP` | EOP |
| `MEM_DATA_END` | Address of the end of the data | MEMORY | Gives or prints the end of the variables and strings area | `EOD` | EOD |
| `TIME_WAIT` | Wait for a given time | nuovo gruppo TIME | Pauses the program for a number of time units | `WAIT (expr)` | WAIT |
| `TIME_SET_TIMER` | Set an alarm timer | TIME | Starts a countdown | `TIME (expr)` | TIME |
| `TIME_ON_TIMEOUT` | Subroutine called when the timer ends | TIME | Names the line called when the countdown ends (today TIMOUT is linked to FLOW_GOSUB, PARTIAL) | `TIMOUT (expr)` | TIMOUT |
| `SOUND_NOTE` | Play a musical note | nuovo gruppo SOUND | Starts a note given by name/number, octave and amplitude | `MUSIC (X, Y, Z)` | MUSIC |
| `SOUND_TONE` | Play a tone | SOUND | Starts a tone given by frequency step, octave and amplitude | `TONE (X, Y, Z)` | TONE |
| `SOUND_NOISE` | Play noise | SOUND | Starts noise with a range and an amplitude | `NOISE (Y, Z)` | NOISE |
| `SOUND_VOLUME` | Set the volume | SOUND | Sets the volume of the sound statements that follow | `VOLUME (X)` | VOLUME |
| `SCREEN_COLOR` | Choose the color of the characters | SCREEN | Selects the color used for what is printed afterwards | `COLOR (X)` | COLOR |
| `SCREEN_BACKGROUND` | Choose the background color | SCREEN | Selects the screen background | `SCREEN (X)` | SCREEN |
| `SCREEN_COLOR_MODE` | Choose the color mode | SCREEN | Switches a whole-screen color effect on or off (COMX CTONE: one hue, luminance steps) | `CTONE (X)` | CTONE |
| `SCREEN_DEFINE_CHAR` | Redefine a character | SCREEN | Replaces the dot pattern of a character | `SHAPE (code, "hex")` | SHAPE |
| `OP_XOR` | Exclusive disjunction | LOGIC | Exclusive OR of two values (`OP_AND`, `OP_OR` exist; group LOGIC) | `a XOR b` | XOR |

Notes
- XOR was linked to `OP_OR` as a stand-in: removed, because it would be a false equivalent; the form waits for `OP_XOR`.
- If your catalogue already has a more generic code for some of these (a sound group, `PROG_*`), tell me the id and I link it instead.
- `SCREEN_COLOR` and `SCREEN_BACKGROUND` are the statements for which the COMX palettes will get `palette_selector` rows (entry, value, palette, index): ask for the id of the actions when you reply.
- Done at the same time (no request needed): `DATA`/`READ`/`RESTORE` linked to `DATA_DEFINE`/`DATA_READ`/`DATA_RESTORE`; `TOUT`, `DOS`, `POUT` to `SYS_NO_EFFECT` (undocumented / error 62 without the card).
