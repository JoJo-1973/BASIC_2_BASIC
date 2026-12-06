---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration: chat Dartmouth)
scope: ASR-33 keyboard codes of the Dartmouth dialects (key_code rows); moved from PROJECT.md, "Control codes" section
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Dartmouth: ASR-33 keyboard codes

- `data/dartmouth.py` (`tty_key_rows`, core layer): 106 rows; KEYBOARD_CODES is COMPLETE for the core. The 2nd-4th edition layers say COMPLETE with no rows of their own. Card BASIC REMOVEs the 106 rows and stays NOT_APPLICABLE (it has no keyboard; to handle with REMOVE if the site shows them). Row ids: `ID + 3000 + k`; the REMOVEs `ID + 3500 + k`.
- Source: Teletype manual 574-121-100TC (`data/sources/dartmouth/574-121-100TC - Keyboard Operation.pdf`), figure 3 and 5.21-5.28.
- Rules of the keyboard: SHIFT inverts bit `$10`; CTRL clears bit `$40` and blocks every key whose code has bit `$20` (digits, punctuation, space, RUBOUT), so CTRL works only on letters and `@ [ \ ] ^ _`. SHIFT + CTRL + P/K/L/M/N/O give NUL, ESC, FS, GS, RS, US (note 7). `0` and SPACE are locked out by both; letters A-J and Q-Z are locked out by SHIFT (confirmed by the editor on the figure).
- The black corners of the figure are parity marks, ignored: non-parity keyboard, eighth bit always marking, code recorded on 7 bits.
- Rows exist only for combinations that send a code. REPT, BREAK and HERE IS rows have no code.
- **ESC (`$1B`) and ALT MODE (`$7D`, note 5) are two distinct keys** (decision of the editor: the manual is authoritative; ALT MODE was the ASCII-1963 name of `$7D`).
- Glyphs of codes 94 and 95 stay the arrows (editor).
- `machine.char_encoding` is ASCII for GE-225/235/635.
- Rules for names and encodings: `docs/schema/control-codes.md`; keyboard table: `docs/schema/keyboard-codes.md`.
