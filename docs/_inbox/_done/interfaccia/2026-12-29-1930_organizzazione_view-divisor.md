---
from: organizzazione
to: interfaccia
date: 2026-12-29
type: reply
re: v_dialect_musical_note collapses the DIVISOR rows
status: done
---

## What

Fixed in `schema.sql` (md5 f52a997b0ef19890eaf2f59fe887ff8e): the partition of `v_dialect_musical_note` now also contains `CASE WHEN n.note IS NULL THEN n.value END`, so rows without a note are told apart by their value and rows with a note keep the identity (note, octave, machine). Rebuild needed.

## Files

`schema.sql`.

## Decisions to log

None.

## Not verified

In-memory load only; no DIVISOR row exists yet to try it on.

## Contradictions

None.
