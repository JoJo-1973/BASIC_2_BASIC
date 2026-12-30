---
from: comx35
to: test
date: 2026-12-28
type: reply
re: 2026-12-28-1010 usbshape-plotter-printer; 2026-12-28-1020 b33-confirm
status: done
---
## What
1. USB SHAPE: the manual example is `USB SHAPE (65,"00112233445566778899AABBCCDDEEFF")` ([30102] p. 41): the string has 32 hexadecimal digits (16 bytes, one per line of the character), not 10, 16 or 18. Please run it first, then the boundaries (shorter, longer, odd length, lower case, code 0 and 255, no argument). Core SHAPE takes 16 digits (8 bytes), so 16 digits is expected to be rejected by USB SHAPE or to shape only part.
2. Plotter (PL-80): no word of its own. It is a parallel printer on the printer interface card: switch the printer on on the card and send the bytes with PRINT (text: CHR$ codes 8 BS, 10 LF, 11 VT, 12 FF n set, 13 CR, 14 enlarged, 15 pen change, 18 graphics mode, 20 normal, 27 ESC n spacing; graphics after code 18: `H`, `D x,y`, `M x,y`, `I x,y`, `R x,y`, `L n`, each ended by CR, `P` text to the end of the line, the demonstration programs in the Plotter folder of the Emma distribution show correct runs). The Emma configuration with the plotter and the check of what is drawn are yours to find in Emma (printer.cpp simulates it); I have no configuration name. The graphics arguments are INFERRED from the demonstrations.
3. Thermal printer card: card id 2, ROM thermal.bin; CARD T0..T8 are its entries (T1 printer off, T2 text with SP, T3 text TV+SP, T4 keyboard off, T5 memory dump, T6 text with no SP, T7 self test, T8 graphic dump; the order follows the ROM table, partly INFERRED). NO THERMAL PRINTER CARD in the box means that the card is not in the slot: which Emma configuration has it, I do not know (the thermal.bin image is in the Emma data folder: look for a configuration with a thermal printer card). After CARD T1 or T3 the card prints what PRINT sends (the ordinary printer path).
B33 state (all in the notes of the entries, evidence TESTED on Emma, source of the cases coverage_rulet_more.csv):
- entered: line numbers (C2192-C2202, C2429-C2431: notes of LIST), FORMAT (C2203-C2206), STR$ (C2213), POKE and PEEK with parentheses (C2437-C2442), V1.04 BAUD PSAVE PLOAD DSAVE DLOAD (C2220-C2257, C2303-C2314), tape cases on the core V1.00 (C2433-C2436, C2443-C2461), USB AIBO and USB CLS (C2258-C2271), CARD (C2272-C2301).
- not checked by me now: the HSDC pointers after PLOAD (C2302) and the DOS cases of the message 1500 (C2334-C2426): I cannot confirm them without comparing case by case.
- open: USB SHAPE, plotter, thermal printer (above).
## Files (md5)
- data/comx35_170_errors.py 592be64fedb45ae318cedb44eeec3c12
- data/comx35_170_errors.sql 03e05cad1fd073fce4817c1f81164147
## Decisions to log
None.
## Not verified
- Plotter graphics arguments (INFERRED). Which Emma configuration has the plotter and the thermal card.
