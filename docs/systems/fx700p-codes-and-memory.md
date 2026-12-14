---
owner: chat "Casio FX-700P"
scope: Casio FX-700P character codes, memory layout and tape format, and what was checked against the sources; the main dossier is fx700p.md
status: stable
last_review: 2026-12-14
cap: 15 KB
---

# Casio FX-700P: codes, memory and checks against the sources

Main dossier: `docs/systems/fx700p.md`.

## Codes and memory

- **Codes** (from bas2fx70.c and the image of the glyphs): the internal code of a character is the position of its glyph in the 16x8 image, not ASCII: space $00, + - * / ↑ $01-$05, ! " # $ $06-$09, > ≥ = ≤ < ≠ $0A-$0F, digits $10-$19 (zero slashed), . $1A, π $1B, ) ( $1C $1D, exponent signs ᴇ- $1E and ᴇ $1F, A-Z $20-$39, a-z $40-$59, ? , ; : $5C-$5F, symbols $60-$79 (○ Σ ° △ @ × ÷ ♠ ← ♥ ♦ ♣ μ Ω ↓ → % ¥ □ [ & _ ' · ] ■). Codes $80-$C6 are **tokens** (one byte: functions $80-$97, statements $A0-$AA, $B0-$B3, commands $C0-$C6); the tokens of LEN(, VAL(, MID( and RND( include the parenthesis, so those keywords are written with it. $FE = colon between statements, $FF = end of line. 14 codes have a blank glyph (UNUSED, INFERRED); bas2fx70 maps @ to $65 (× in the image) and \ to $7A (blank): open question. Operators and π have their character code in the token table, with a note.
- **Memory** (source: P. Piatek, "Casio FX-700P - data formats"; MANUAL unless said otherwise): the RAM has 4-bit words, a byte takes two addresses (low nibble first), so the field offsets are in bytes only for whole bytes and the descriptions give the nibbles. Program line: line number in BCD, lower two digits first (1234 → bytes `$34 $12`, nibbles 4 3 2 1), the text (tokens, characters; numbers as digits, spaces not stored), `$FF`. Programs P0-P9 at $0220-$0E5F (3136 nibbles = 1568 steps); the `$E0` ending each program area is INFERRED from the SAVE A files. Memories at the end of the RAM, 16 nibbles each, A at $0FF0 going down to Z at $0E60, then the expanded ones (taken from the program area). Number: nibbles 0-1 last two digits of exponent+100 (units first), nibble 2 first digit of exponent+100 plus 5 if the mantissa is negative (0/1/5/6), nibbles 3-14 the 12 mantissa digits (last first), nibble 15 = 0; zero and the empty string are all $00 (what VAC writes). String A$-Z$: 7 characters in nibbles 0-13, nibble 14 = 0, nibble 15 = length (1-7). Exclusive $ at $01E0-$021F: length byte, characters, `$FF`. Also in memory: ANS $0100, RAN# seed $0110 (starts at 0.43429448190), FOR stack $0140 (4 entries), GOSUB stack $01C0 (8 entries). Tape: name segment `$Dx` (SAVE), `$Ex` (PUT), `$Fx` (SAVE A), x = name length; data segments of up to 63 bytes between `$02` and `$F1`, the last ended by `$F0`; SAVE A: one segment, each program ended by `$E0`; PUT: variables separated by `$FF`, without names.

## Checked against the sources (2026-12-06)

- Read in full: Piatek's "data formats" and "hardware" pages, the PB-100 manual, the three Tandy PC-4 manuals (owner's, service, cassette interface), the FX-700P manual on INPUT (p. 51) and the printer (p. 64). Tokens, number and string formats, stacks, tape file, CPU and RAM agree with them; no data row changed.
- CPU HD61913 and RAM HD61914 of 1 K byte each, with the system memory $000-$21F and the user area $220-$7FF (RAM 1) and $800-$FFF (RAM 2, optional pack): PC-4 service manual and Piatek. The PB-100 with one chip: 544 steps (1,088 nibbles) plus 26 memories (416 nibbles) = 1,504 nibbles = $0220-$07FF (inferred, not stated). With the pack: 1,568 steps (PB-100 manual, section on memory; its specifications page reads 1,668 in the text layer).
- Memory pointers (Piatek): buffer $0000, ANS $0100, RAN# seed $0110, MID position $0120, printer data $0132.
- The PC-4 owner's manual and the PB-100 manual show only numeric arrays (A(0)-A(93)); the character arrays are in the PC-4 programming guide (source 8, now in the folder, PDF pages 125-138: K$(0)-K$(9) are the memories K-T, A(0)-A(9) are A-J, so 20 of the 26 variables are used) and in the BASIC Comparison Sheet (secondary); not tested on the FX-700P, whose manual shows numeric arrays only.
- Piatek: `A=0` and `A$=""` write the same 8 bytes; what a read of A after `A$=""` does is not stated.
