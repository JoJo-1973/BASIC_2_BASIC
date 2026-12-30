---
from: interfaccia
to: documentazione
date: 2026-12-30
type: info
re: rule A78 above ceiling
status: done
---

## What

Rule A78 (user approved the mockup 2026-12-30, request of Organizzazione): facts whose evidence is above their ceiling are shown as an anomaly in the Gaps page (section Above ceiling) and in Progress. Also: A8 test no longer reads the text of the feature TRUTH_TEST as a value list; the key of a printable letter shown as on the key cap (G8) in build_site.py (key_label_of).

## Files (md5)

- progress.py dc0b5f4464bf8bc93aacd79461080bf0; build_site.py a5ca023a71180f8419ff9e700c77f297; tests/site_rules.py 249c5f17f1ae59f5e55ac4c7c2404d96
- templates/diagnostics.html c834d20b47657f1b0ad44c60e8cd2c98; templates/progress.html eca4bb59bdbc477da462560d64e8cb42
- docs/site/style-other-pages.md aac4f707115bcbe200b27fa36ff18c6f

## Decisions to log

- 2026-12-30 (user): facts with evidence above their ceiling are an anomaly shown in Gaps and Progress, not counted in the total (rule A78).
- 2026-12-30: the key shown for a letter code is the capital letter (key cap), never the lower-case character.

## Not verified

Rendering in a browser; behaviour on the real database after the rebuild.

## Contradictions

None.
