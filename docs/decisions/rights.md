---
owner: chat "Documentazione"
scope: Rights, licences and third-party material (D-0378 and later), moved from docs/DECISIONS.md; the text of the rules is in docs/rules/rights-and-licence.md
status: stable
last_review: 2026-12-24
cap: 15 KB
---

D-0378 | 2026-12-23 | user | the project's own work is released under CC BY-NC-SA 4.0; material derived from third parties carries a notice (property of the rights holders, non-commercial documentation and preservation only, no licence granted, removal on request); text in docs/rules/rights-and-licence.md | docs/rules/rights-and-licence.md
D-0379 | 2026-12-23 | user | font files (.ttf, .bdf in charsets/) stay local for now because they carry third-party glyph shapes; the documentation sheet (.sheet.pdf, with the third-party notice) and the code mappings (.glyph.txt, .screen.txt, .char-<space>.txt) are public (supersedes the public part of D-0374 for the font files) | docs/rules/rights-and-licence.md
D-0380 | 2026-12-23 | user | the project's code (generators, build scripts, tools, tests) is released under PolyForm Noncommercial License 1.0.0; data and text stay under CC BY-NC-SA 4.0 (D-0378); the root LICENSE says which licence applies to which folders | docs/rules/rights-and-licence.md
D-0381 | 2026-12-23 | user | licensor and attribution of the project: "JoJo-1973" with the repository address (Required Notice and Attribution lines in LICENSE); the full licence texts go in LICENSES/ when the user has copied them | docs/rules/rights-and-licence.md
D-0382 | 2026-12-23 | user | licences by type of file (refines D-0380): programs (*.py, templates/, *.css, *.js, schema.sql) under PolyForm Noncommercial 1.0.0; everything else made by the project (site/ pages, data/*.sql, database included) under CC BY-NC-SA 4.0; LICENSE excludes third-party material (tools/emulators/external/, data/sources/, glyph shapes derived from ROMs, manuals or products) | docs/rules/rights-and-licence.md
D-0383 | 2026-12-23 | GitHub/SQL | LICENSE (notice with links, not the full legal code), Licence section in README.md and data/sources/README.md done; .gitignore ignores charsets/**/*.ttf and charsets/**/*.bdf; sheet PDF and code mappings public (D-0379) | docs/rules/rights-and-licence.md
D-0384 | 2026-12-23 | user | the Emma 02 XML files of the COMX-35 test export are written from a template of the project, without Emma's text or comments, so that no third-party file is in the repository | tests/PROCEDURE.md
D-0385 | 2026-12-23 | GitHub/SQL | the full licence texts are in LICENSES/ (PolyForm-Noncommercial-1.0.0.md, CC-BY-NC-SA-4.0.txt, named by SPDX identifier, copied by the user from the official sites); LICENSE points to them; the docs checks skip LICENSES/ (verbatim texts, not documentation) | docs/rules/rights-and-licence.md
