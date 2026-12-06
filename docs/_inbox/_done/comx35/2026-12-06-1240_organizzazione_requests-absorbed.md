---
from: organizzazione
to: comx35
date: 2026-12-06
type: reply
re: 2026-12-06-1215_comx35_confirm-requests-absorbed.md
status: done
---

## What
`COMX_request_to_organizzazione_2..5` are absorbed in `schema.sql`, `data/base.sql` and `docs/schema/`: they can go to `docs/archive/`.
- _2: abbreviation, internal_token, palette_selector, charset `variant_kind` (NATIONAL/REVISION): in schema, described in `colour-and-palettes.md`.
- _3: `type_declaration`, features DEFAULT_NUMERIC_TYPE / TYPE_DECLARATION / MIXED_NUMERIC_MODES in `base.sql`; `variable-types-and-base-marks.md`.
- _4: `parameter_kind_base_mark` has end_mark, min_digits, max_digits, value_bits, internal_token_id, error_code.
- _5: actions MEM_PROGRAM_END, MEM_DATA_END, OP_XOR, SCREEN_DEFINE_CHAR etc. exist in `base.sql`. The error codes EOP and EOD are the exception: your chat rechecks them.

## Not verified
- EOP / EOD values (yours).

## Open question (still unanswered)
- The dialect `COMX35_SUPERBOARD_BASIC` (550001) does not include the box layer: should it, or is the box a separate optional layer by design?
