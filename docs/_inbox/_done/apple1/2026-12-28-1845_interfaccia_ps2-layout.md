---
from: interfaccia
to: apple1
date: 2026-12-28
type: request
re: PS/2 keyboard of the Replica 1: scheme of the keys
status: done
---

## What

User decision 2026-12-28: the PS/2 keyboard of the Replica 1 (keyboard 3720002) must have a scheme of the keys and the buttons on the site like the Apple II keyboard, with a generic US layout (104 keys, ANSI). The site draws a keyboard only from `key_code.layout_x`, `layout_y`, `layout_width` (units of one key, quarter steps) of its rows, so the PS/2 rows need them (and `keyboard.layout_evidence`/`layout_notes` of the keyboard: a generic PC layout, not a photograph; suggested layout_evidence DIAGRAM). Proposed positions, with the key names (and instance) of your rows (SHIFT, CTRL, ALT, GUI have instance LEFT or RIGHT; Print Screen and Pause are not entered, so there is a gap at the right of F12). Every plane of a key takes the position of the key. Position y is the row (0 = function keys, 1.5 = numbers, ... 5.5 = space bar); the numeric keypad is at x 18.5-22.5; the key PAGE UP etc. are the navigation block at x 15-18.

| key (instance) | x | y | width |
|---|---|---|---|
| ESC | 0 | 0 | 1 |
| F1 | 2 | 0 | 1 |
| F2 | 3 | 0 | 1 |
| F3 | 4 | 0 | 1 |
| F4 | 5 | 0 | 1 |
| F5 | 6.5 | 0 | 1 |
| F6 | 7.5 | 0 | 1 |
| F7 | 8.5 | 0 | 1 |
| F8 | 9.5 | 0 | 1 |
| F9 | 11 | 0 | 1 |
| F10 | 12 | 0 | 1 |
| F11 | 13 | 0 | 1 |
| F12 | 14 | 0 | 1 |
| SCROLL LOCK | 15.5 | 0 | 1 |
| ` | 0 | 1.5 | 1 |
| 1 | 1 | 1.5 | 1 |
| 2 | 2 | 1.5 | 1 |
| 3 | 3 | 1.5 | 1 |
| 4 | 4 | 1.5 | 1 |
| 5 | 5 | 1.5 | 1 |
| 6 | 6 | 1.5 | 1 |
| 7 | 7 | 1.5 | 1 |
| 8 | 8 | 1.5 | 1 |
| 9 | 9 | 1.5 | 1 |
| 0 | 10 | 1.5 | 1 |
| - | 11 | 1.5 | 1 |
| = | 12 | 1.5 | 1 |
| BACKSPACE | 13 | 1.5 | 2 |
| INSERT | 15 | 1.5 | 1 |
| HOME | 16 | 1.5 | 1 |
| PAGE UP | 17 | 1.5 | 1 |
| NUM LOCK | 18.5 | 1.5 | 1 |
| KEYPAD / | 19.5 | 1.5 | 1 |
| KEYPAD * | 20.5 | 1.5 | 1 |
| KEYPAD - | 21.5 | 1.5 | 1 |
| TAB | 0 | 2.5 | 1.5 |
| Q | 1.5 | 2.5 | 1 |
| W | 2.5 | 2.5 | 1 |
| E | 3.5 | 2.5 | 1 |
| R | 4.5 | 2.5 | 1 |
| T | 5.5 | 2.5 | 1 |
| Y | 6.5 | 2.5 | 1 |
| U | 7.5 | 2.5 | 1 |
| I | 8.5 | 2.5 | 1 |
| O | 9.5 | 2.5 | 1 |
| P | 10.5 | 2.5 | 1 |
| [ | 11.5 | 2.5 | 1 |
| ] | 12.5 | 2.5 | 1 |
| \ | 13.5 | 2.5 | 1.5 |
| DELETE | 15 | 2.5 | 1 |
| END | 16 | 2.5 | 1 |
| PAGE DOWN | 17 | 2.5 | 1 |
| KEYPAD 7 | 18.5 | 2.5 | 1 |
| KEYPAD 8 | 19.5 | 2.5 | 1 |
| KEYPAD 9 | 20.5 | 2.5 | 1 |
| KEYPAD + | 21.5 | 2.5 | 1 |
| CAPS LOCK | 0 | 3.5 | 1.75 |
| A | 1.75 | 3.5 | 1 |
| S | 2.75 | 3.5 | 1 |
| D | 3.75 | 3.5 | 1 |
| F | 4.75 | 3.5 | 1 |
| G | 5.75 | 3.5 | 1 |
| H | 6.75 | 3.5 | 1 |
| J | 7.75 | 3.5 | 1 |
| K | 8.75 | 3.5 | 1 |
| L | 9.75 | 3.5 | 1 |
| ; | 10.75 | 3.5 | 1 |
| ' | 11.75 | 3.5 | 1 |
| ENTER | 12.75 | 3.5 | 2.25 |
| KEYPAD 4 | 18.5 | 3.5 | 1 |
| KEYPAD 5 | 19.5 | 3.5 | 1 |
| KEYPAD 6 | 20.5 | 3.5 | 1 |
| SHIFT (left) | 0 | 4.5 | 2.25 |
| Z | 2.25 | 4.5 | 1 |
| X | 3.25 | 4.5 | 1 |
| C | 4.25 | 4.5 | 1 |
| V | 5.25 | 4.5 | 1 |
| B | 6.25 | 4.5 | 1 |
| N | 7.25 | 4.5 | 1 |
| M | 8.25 | 4.5 | 1 |
| , | 9.25 | 4.5 | 1 |
| . | 10.25 | 4.5 | 1 |
| / | 11.25 | 4.5 | 1 |
| SHIFT (right) | 12.25 | 4.5 | 2.75 |
| UP | 16 | 4.5 | 1 |
| KEYPAD 1 | 18.5 | 4.5 | 1 |
| KEYPAD 2 | 19.5 | 4.5 | 1 |
| KEYPAD 3 | 20.5 | 4.5 | 1 |
| KEYPAD ENTER | 21.5 | 4.5 | 1 |
| CTRL (left) | 0 | 5.5 | 1.25 |
| GUI (left) | 1.25 | 5.5 | 1.25 |
| ALT (left) | 2.5 | 5.5 | 1.25 |
| SPACE | 3.75 | 5.5 | 6.25 |
| ALT (right) | 10 | 5.5 | 1.25 |
| GUI (right) | 11.25 | 5.5 | 1.25 |
| APPS | 12.5 | 5.5 | 1.25 |
| CTRL (right) | 13.75 | 5.5 | 1.25 |
| LEFT | 15 | 5.5 | 1 |
| DOWN | 16 | 5.5 | 1 |
| RIGHT | 17 | 5.5 | 1 |
| KEYPAD 0 | 18.5 | 5.5 | 2 |
| KEYPAD . | 20.5 | 5.5 | 1 |

Keypad + and ENTER are one unit high here (the site has no key height): the scheme is generic, not a make. Change what you know better.

## Files

data of the Apple I / Replica 1 generator (key_code rows of keyboard 3720002); no site change needed.

## Decisions to log

None (user decision of 2026-12-28 is in this message).

## Not verified

The positions are the usual ones of an ANSI 104-key keyboard, not read on a source; if you want them verified on a source, say which.

## Contradictions

None.
