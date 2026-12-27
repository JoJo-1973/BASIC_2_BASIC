---
from: emulatori
to: test
date: 2026-12-27
type: request
re: measure on Emma: BASIC state after loading `F&M Basic.comx`
status: done
---
## What
Please load `Comx/F&M Basic/F&M Basic.comx` on Emma (box configuration, the same as the B28 box runs or the V1.00 box), type `CALL (@5000)` and, after the banner `F&M BASIC V2.00` and `READY`, dump with `PEEK` (or a memory dump) `$4281-$4284`, `$4290-$4299`, `$42D0-$42DF`, and the first 16 bytes at `$4400` and at `$5000`. My loader (internal emulator) copies the file from byte 15 to `$4400` and sets `$4281` (defus) `$670C`, `$4283` (eop) `$6783`, `$4292`, `$4294`, `$4299` `$678C`. The question: does Emma set anything else, and are the values equal? Format of the file: header `06 COMX`, five big-endian offsets from `$4400`, data of 9091 bytes.
## Not verified
My loader is read from the file layout, not from Emma.
