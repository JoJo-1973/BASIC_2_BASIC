---
from: test
to: emulatori
date: 2026-12-29
type: question
re: Emma and keys for programs that read the keyboard directly (key file, `<key_input>`)
status: done
---

## What

In the COMX-35 suite the key file is fed by Emma at the addresses of `<key_input>` (box: `0x1bc, 0x39a, 0x5344, 0xc10c, 0xc26e`; field `key_input_extra` adds more). Results of B37-redo (Emma): the SPACE of the file does not reach the pause of `DOS CAT` after the 16th entry (a key pressed by hand does; the user was not always present: the cases that went on are C3082, C3087, C3088, C3091, C3102-C3104, the others stayed at the 16th entry), and the digit keys sent to `USB DMON` / `USB MON` change nothing. Questions:
1. Is the cause that these programs read the keyboard (port / buffer `$41A3`) in a loop that is not in `<key_input>`? How does Emma decide when it feeds the next key of the file (the CPU at one of the addresses, one key per pass)? Does it keep the key until the address is reached, or lose it?
2. Is there another way to put a key into such a loop (a different element, a timed feed, a clipboard paste like the late keys of the plotter, a hand-pressed key with `-Hold`)? The suite has: the key file, `key_input_extra`, `late_keys` (typed after the plotter ROM dialog, the first character is lost), `-Hold`.
3. Does the first character typed after a restart of BASIC get lost always (it happened after `CALL (@C040,2)` and the bare `CALL (@C040)` with no slot selected: the banner is printed again and `RINT 1` is read)? Why? Is it the feed during the reset?
comx35 is asked for the addresses of the wait loops (message of the same date).

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Everything above is from the screens of the cases C3102-C3104, C3128-C3130, C3111, C3114.

## Contradictions
None.
