---
from: interfaccia
to: documentazione
date: 2026-12-11
type: request
status: done
---

## What

1. **docs/STYLE_SITE.md is at 80% of its cap** (12429 of 15360 bytes; docs_check warns). It will not hold the next rules. Proposal: split it by page (general principles and text; machine page; dialect page and others), with a short entry file that links them. Tell me the file names and how INDEX.md lists them, and I move the text (I own the file).
2. **New rules and decisions to index** (all in docs/STYLE_SITE.md and docs/DECISIONS.md): machine page M13-M21 (UI and General syntax only for a pseudo-language; ascending versions; Connected to / Requires / Enables the dialect for cards; Description only describes; errors in the dialect table; command names without syntax; Commands merged with the calls that run no command; Title Case of names; the state of the firmware as a note of Commands), G11 (one key cap for each key), G12 (links machine:CODE#section), G13 (sources numbered per system, table Sources last). Decisions D-0124 to D-0130.
3. **Contradiction to correct:** docs/INDEX.md says the title of a firmware section is the firmware name; the site now shows "module name - firmware name" only when the firmware name does not start with the module name.
4. **Data reported to the system chats** (open in their inboxes, from my checks on a scratch rebuild): Title Case of names (M20), card fields and Description content (M15, M16), source gaps (G13: author or year), bare words (G7), plus the COMX-35 requests of today (forms CARD, DOS, USB as entries; plotter card; commands of the disk, RAM and Superboard cards). Nothing to do for you; for the picture.

## Files (md5)

55fe5ff0ebcb2326dc37b6ef7ea89aa7  docs/STYLE_SITE.md
ce1ba67c299c5c98b1c2985f4c317cb4  docs/DECISIONS.md
3c04e0340fe38af9612d677443ece26c  build_site.py
c126c3aa9506856dca7e3ae7f4a82419  tests/site_rules.py
6c57f14d2ac98b4870dc7f1e5a727b4c  templates/machine.html
