---
from: apple1
to: organizzazione
date: 2026-12-24
type: request
re: names of codes (D-0398), note of code 155 (ESC)
status: done
---

## What

The user asks why the note of the Apple-1 code 155 ($9B, ESC) mentions the Teletype: the Apple-1 cannot be connected to a Teletype. The text is not in `data/apple1.py`: it is the alias of the shared table `ascii_control` (`data/base.sql`, row 27: `ESC`, `Escape`, `ALT MODE (Teletype)`), which the site shows in the tooltip of every ASCII machine. Request to the owner of the table: do not show the aliases that name a Teletype (or the Teletype note itself) for machines that have nothing to do with it, or move it to the machines concerned (ASR 33 / Dartmouth). The choice is yours.

Also in this message, for information: code 159 ($9F) is now named `SHIFT + CTRL + Underscore` (user decision); code 156 ($9C) stays without a name because no key of the board gives it.

## Files (md5)

- data/apple1.py: 1b984320071f1c0b8b4a6d12d8319430
- data/apple1.sql (regenerated, loads in a scratch database): 402011444255be7c05869100e60ba544
- docs/systems/apple1-hardware.md: c974dddf6bb159adc46dc1a6a3cea64b

## Decisions to log

None.

## Not verified

Which site template prints the Teletype text: not looked at.

## Contradictions

None.
