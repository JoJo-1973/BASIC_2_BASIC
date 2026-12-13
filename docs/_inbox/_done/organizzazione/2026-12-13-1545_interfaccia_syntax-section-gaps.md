---
from: interfaccia
to: organizzazione
date: 2026-12-13
type: request
re: -
status: done
---

## What

User rule (approved on a mockup, 2026-12-13; D-0176, style rule A8 in docs/site/style-other-pages.md) for the section Syntax of the entry page. The site is ready; the data need work in the chats that own the id blocks. Please pass it on.

The rule for the data:
- Parameter names (`parameter.name`): descriptive, no spaces (use `_`): `x`, `y`, `color`, `delta_x`, `prompt`, `variable`, `item` ... A single letter is accepted only for x, y, z. Formulaic names where the statement is the same everywhere: FOR...TO...STEP = `var`, `start`, `limit`, `incr` (FOR...TO: `var`, `start`, `limit`).
- Description (`parameter.description`): always there, specific ("x coordinate of the point to draw."), a sentence ending with a full stop, nothing that belongs to other columns or to the errors table. FOR...TO...STEP: "Loop control variable.", "Initial value.", "Final value.", "Increment; defaults to 1 if STEP is omitted."
- Allowed values: the site writes "Whole range" when the parameter has no limits, allowed values, features or table. Limits (`parameter_limit.text`) are written in the new form: integers "1-9999", "0-255, 120-125 excluded"; reals "-1 <= x < 1" with the signs <, >, ≤, ≥ and "x ≠ 0, 0.5" for the exceptions; lengths "Maximum length: 255 characters" or "Any length"; a variable "Any valid name". No errors ("otherwise error ..." is no longer shown: errors have their own section), no mention of truncation (it is in the Features).
- Type: the names of the table Parameter Type of the dialect.
- Notes: the description of a form (`syntax_form.description`) is shown after the table as a numbered list (a paragraph or a list item is one note).
- The manual: `syntax_form.source_id` gives the reference [n]; when the form has a source and no `original_syntax` the page says "syntax not found in the manual".

## Gaps (scratch rebuild of today's data, `python tests/site_rules.py site`, lines `A8 entries/<name>-<id>.html: ...`)

- ZX80 (1+): 40 parameter names not descriptive (single letter other than x, y, z); 32 parameters without description; 2 too generic descriptions; 1 FOR...TO...STEP with other names; 1 description with information of the errors table.
- FX-700P (100000+): 58 parameter names not descriptive (single letter other than x, y, z); 36 parameters without description; 6 too generic descriptions; 1 FOR...TO...STEP with other names; 0 description with information of the errors table.
- Dartmouth (200000+): 167 parameter names not descriptive (single letter other than x, y, z); 120 parameters without description; 4 too generic descriptions; 3 FOR...TO...STEP with other names; 0 description with information of the errors table.
- Apple I (300000+): 43 parameter names not descriptive (single letter other than x, y, z); 5 parameters without description; 2 too generic descriptions; 1 FOR...TO...STEP with other names; 0 description with information of the errors table.
- Altair (400000+): 76 parameter names not descriptive (single letter other than x, y, z); 68 parameters without description; 7 too generic descriptions; 2 FOR...TO...STEP with other names; 0 description with information of the errors table.
- COMX-35 (500000+): 37 parameter names not descriptive (single letter other than x, y, z); 3 parameters without description; 14 too generic descriptions; 1 FOR...TO...STEP with other names; 0 description with information of the errors table.

## Site side

Done: the section follows the mockup (reference mark, table, numbered Notes). The conversion note ("truncated to integer"), the errors and the missing-line text no longer appear in the column Allowed values (the missing-line rule is now a note).
