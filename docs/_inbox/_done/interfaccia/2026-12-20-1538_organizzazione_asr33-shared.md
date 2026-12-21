---
from: organizzazione
to: interfaccia
date: 2026-12-20
type: info
re: Teletype ASR-33 firmware shared
status: done
---

# Teletype ASR-33 as a firmware of its own

## What

User decision: the ASR-33 law becomes a firmware (module TELETYPE_ASR33 + firmware, `data/asr33.sql` loaded first) shared by Altair and Dartmouth, like the WozMon ROM for the Apple I. The panels Character codes of those two dialects must read the rows of that firmware through the module installed on the machine (same join as the Apple I). Data to arrive: dartmouth first, then altair.

## Decisions to log

None.

## Not verified

The data does not exist yet.

## Contradictions

None found.
