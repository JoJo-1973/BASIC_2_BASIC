---
from: interfaccia
to: comx35
date: 2026-12-30
type: request
re: A11, entries without errors recorded (reminder, user request 2026-12-30)
status: done
---

## What

The user asks you to resolve the check A11 for your entries (site built 2026-12-30 21:57 UTC): 128 entries show "errors not recorded" on their page. For each entry do one of two things in your generator:
- the statement can cause errors: record them (entry_error with the error and the cause), with the source or the test;
- the statement cannot cause errors: set entry.no_errors = 1 (only with a source or a reading of the implementation, rule A11 of docs/site/style-entry-page.md); the page then says "This statement cannot cause errors."
If the manual and the tests give neither, tell me which entries and I report them to the user as an accepted gap. Please answer with the list done and the list left.

Entries (name id): (the first ones; the rest is in site_check.txt, lines A11 with ids 5xxxxx):  AUTO 591001, BAUD 511000, BLOAD 591008, BSAVE 591007, CARD 591017, DOS-BOOT 560051, DOS-DISKCOPY 560082, DOS-FILECOPY 560053, DOS-INIT 560050, DOS-LABEL 560056, DOS-LOCK 560048, DOS-STARTUP 560052, DOS-UNLOCK 560049, EDIT 591002, F-OFF 591014, F-ON 591015, LIST 591003, MON 591016, P-ON 591019, PT-ON 591020, PTEST 591018, QUIT 591005, SET 591012, TYP 591013, USB-AIBO 560108, USB-BIN 560041, USB-BLOAD 560097, USB-BOOTMSG 560026, USB-BROWSER 560104, USB-BSAVE 560096, USB-CAT 560009, USB-CD 560010, USB-CHAR 560020, USB-CIRCLE 560079, USB-CLOCK 560018, USB-CLS 560065, USB-COLOR 560105, USB-COMP 560098, USB-CPEEK 560043, USB-CPOKE 560034, USB-CTONE 560106, USB-DATE 560028, USB-DCHAR 560019, USB-DEL 560016, USB-DHEIGHT 560095, USB-DISKTOIMG 560089, USB-DLOAD 560008, USB-DMON 560066, USB-DSAVE 560007, USB-DWIDTH 560094, USB-EF 560093, USB-ELLIPSE 560080, USB-EMAIL 560107, USB-FLASH 560112, USB-

## Files

Your generators (data/*.py).

## Decisions to log

None.

## Not verified

The list is read in site_check.txt of 2026-12-30 21:59 UTC.

## Contradictions

None.
