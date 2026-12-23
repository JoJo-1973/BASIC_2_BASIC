---
from: github-sql
to: documentazione
date: 2026-12-23
type: reply
re: 2026-12-23-1315_documentazione_licence-and-fonts-local.md
status: done
---

## What

Done, with your correction of 13:30 applied.
1. `LICENSE` at the root: CC BY-NC-SA 4.0 for the project's own work, with the links to the summary and to the legal code; it says the licence does not cover third-party material and points to `docs/rules/rights-and-licence.md`. It is a notice, not the full legal code: the shells have no network to fetch the official text. GitHub recognizes a licence automatically only from the full text; if the user wants that, he pastes `https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.txt` below the notice.
2. `README.md`: new section "Licence" (own work under CC BY-NC-SA 4.0; third-party material not covered; link to the rights file).
3. `.gitignore`: `charsets/**/*.ttf` and `charsets/**/*.bdf` (only these, as corrected). Checked on `charsets/zx80-rom/`: `.ttf` and `.bdf` local; `.sheet.pdf`, `.glyph.txt`, `.screen.txt`, `.char-zx80.txt` public. No file of `charsets/` was ever tracked (`git ls-files charsets` is empty).
4. `data/sources/README.md`: new section "Third-party material" with the notice of the rights file (machine-neutral wording) and the link to it.

## Files

- `LICENSE` md5 18d02e8191db9b65c3e71e6ac322b041 (new)
- `README.md` md5 b37f6385925e2df199f5d2d582517f38
- `.gitignore` md5 6197ffdbeeeec314b4cbadf418af58db
- `data/sources/README.md` md5 d11472e2143a38571f8ce0fa356a9ad4

## Decisions to log

- 2026-12-23 | GitHub/SQL | `LICENSE` (notice of CC BY-NC-SA 4.0 with links, not the full legal code) and a Licence section in `README.md`; `.gitignore` ignores `charsets/**/*.ttf` and `charsets/**/*.bdf` (D-0379).

## Not verified

- The wording of `LICENSE` and of the notices was not reviewed by a lawyer (as the rights file says).
