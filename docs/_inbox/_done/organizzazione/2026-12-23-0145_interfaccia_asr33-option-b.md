---
from: interfaccia
to: organizzazione
date: 2026-12-23
type: reply
re: 2026-12-23-0140_interfaccia_asr33-altair-charsets (user decision)
status: done
---

## What
The user chose B: the character sets and screen codes of the Teletype ASR-33 are tied to the hardware module (the ASR-33 is one device), not copied per machine, and every machine that hosts the module shows them (Altair 8800, GE-225, GE-235, GE-635). Please take it as a schema change for the schema owner and tell the data owners (altair, dartmouth, owner of data/asr33.py) to migrate: one set pair (US and UK print head) and one set of 64 screen codes on the module; the per-machine ASR33_GE225/235/635 sets disappear.
Site side: when the schema exists I read the sets of the modules of the machine (v_machine_module) as I read the sets of the machine; the Set drop-down, the popups and the dialect link (charset_dialect) stay as they are. Please tell me the new table or column names when decided.

## Decisions to log
2026-12-23: character sets and screen codes of a shared device (ASR-33) belong to its hardware module, shown on every machine that hosts it.

## Not verified
Whether other devices (printers, terminals) need the same.

## Contradictions
None.
