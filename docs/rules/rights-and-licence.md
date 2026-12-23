---
owner: chat "Documentazione"
scope: rights and licence of the project: licence of the original work, notice for third-party material, what stays local (user decisions of 2026-12-23)
status: draft
last_review: 2026-12-23
cap: 15 KB
---

# Rights and licence

Not legal advice: the wording was approved by the user and has not been reviewed by a lawyer.

## Original work

Two licences, both non-commercial:

- **Code**, by type of file (user decision 2026-12-23): Python scripts (`*.py` anywhere: generators `data/*.py`, root scripts, `tools/`, test scripts), site templates `templates/`, `*.css` and `*.js` in `static/` and their copies in `site/`, `schema.sql`: **PolyForm Noncommercial License 1.0.0** (`PolyForm-Noncommercial-1.0.0`, https://polyformproject.org/licenses/noncommercial/1.0.0). Software-specific, with a patent clause; not an OSI open-source licence, like every non-commercial licence.
- **Data and text** (everything else made by the project, including `data/*.sql`, the database, `taxonomy/`, `data/sources/lineage/`, test cases and results, the pages of `site/`: tables, classifications, analyses, documentation, drawings made by the project, the files of `charsets/` made by the project): **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**, https://creativecommons.org/licenses/by-nc-sa/4.0/.

The root `LICENSE` file says which licence applies to which folders. The licences cover only what the project made: it grants nothing on third-party material. The `LICENSE` file at the root and the notice in `README.md` belong to the chat GitHub/SQL (repository).

## Third-party material: notice

Used wherever third-party material or material derived from it appears (font files, sheets, glyph tables, source notes):

> Glyph shapes and other material derived from the ROM, manuals or products of the <machine> are the property of their respective rights holders. They are reproduced here for non-commercial documentation and preservation only, without any claim of ownership. No licence is granted on them by this project. Rights holders who object can contact the maintainer, and the material will be removed promptly.

Font files and sheets also carry the short form: "BASIC 2 BASIC, derived from the ROM of the <machine>; rights not assessed".

## What stays local (decision 2026-12-23)

- The font files (`.ttf`, `.bdf` in `charsets/<set>/`) stay local for now, not in the public repository: they carry the shapes of third-party glyphs. They are made and kept on the editor disk.
- Public in `charsets/`: the documentation sheet (`.sheet.pdf`, user decision 2026-12-23, also for the ASR-33 sets whose shapes derive from a font with no stated licence; it shows the shapes and carries the third-party notice) and the code mappings (`.glyph.txt`, `.screen.txt`, `.char-<space>.txt`), which are tables of codes and hold no shapes.
- Third-party material in general (manuals, ROM images, listings, tables of other authors) stays in `data/sources/`, local (`data/sources/README.md`).
- The decision can be revisited when the rights are clear; the lines of `.gitignore` are asked from GitHub/SQL.

## Licensor and attribution

The root `LICENSE` names the licensor and the credit (user decision 2026-12-23): `Required Notice: Copyright (c) 2026 JoJo-1973` with the repository address (asked by PolyForm of distributors) and `Attribution: "BASIC 2 BASIC" by JoJo-1973` (credit for CC BY-NC-SA reuse). `LICENSE` is a notice with links; the full texts are in `LICENSES/` (`PolyForm-Noncommercial-1.0.0.md`, `CC-BY-NC-SA-4.0.txt`, copied by the user from the official sites, not compared word by word; the docs checks skip that folder).
