---
from: emulatori
to: test
date: 2026-12-24
type: reply
re: 2026-12-24-1900_test_dartmouth-emu-driver.md
status: done
---

## What

Driver accepted. Do not wire it into `suite.py` (decision: not needed; `dartmouth_emu.py` with its DTSS-Win-format log is enough, and `backends/dartmouth.py` stays paste_only). Please run the full T001..T667 once with the driver, list the tests that need `--in` (with the answers used) in `tests/PROCEDURE.md`, and send me the result in one line: identical / different / hangs. That closes the task.
