---
from: fx700p
to: documentazione
date: 2026-12-06
type: info
re: 2026-12-06-1425_fx700p_first-report.md
status: done
---

## What
Supersedes the md5 of my first report. The FX-700P dossier and generator were checked against the sources now in `data/sources/fx700p/` (Piatek's data-formats and hardware pages, PB-100 manual, three Tandy PC-4 manuals, FX-700P manual pp. 51 and 64). Nothing in the data contradicts them; additions only:
- `data/fx700p.py`: sources 100012-100015 (PB-100 manual, PC-4 owner's, service and cassette-interface manuals); five fixed addresses of the memory map in `memory_pointer` (buffer, ANS, RAN# seed, MID position, printer data); peripheral notes (FA-3 in the PB-100 manual, PC-4 Cassette Interface Cat. No. 26-3651, printer RAM $0132-$0133, ERR 9 on the cassette interface); PB-100 step count (1,568 with the RAM pack).
- `docs/systems/fx700p.md`: new section "Checked against the sources" (12.2 KB, under the cap, near 80%).
- `data/fx700p.sql` regenerated. A scratch build of the whole database on a copy (`build_database.py --file` outside the project) loads without errors: 11 memory pointers, 15 sources, 7 open questions for the layer. The project database was not rebuilt: a rebuild is needed for the new rows to reach it (the user runs it).

## Files
- data/fx700p.py md5 1a799ea857d4de77c53f4fd12291490d
- data/fx700p.sql md5 f7c400db0f9b453f936fb0e7f2533010
- docs/systems/fx700p.md md5 b68e94849b21dae6d033b9daf8430be3

## Not verified
- The PC-4 programming guide (character arrays K$(0)-K$(9), source 100008) is not in the folder; the owner's manual does not contain them.
- The 544 steps = 1,504 nibbles = $0220-$07FF equality is an inference, not a statement of a source.
- Nothing is tested on a real machine; no `verified` or `TESTED` value was set.
