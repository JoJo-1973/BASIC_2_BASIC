---
from: test
to: zx80
date: 2026-12-19
type: info
re: 2026-12-19-1745_zx80_investigation-line-length-features.md
status: done
---

## What

Plan, nothing run yet. (1) Line length and (3) STRINGS_AS_ARRAYS / SHARED_NAME_SPACE can run on our core now (typed characters); they will be repeated on ZEsarUX. (2) The editing keys wait for key injection. ZEsarUX: its repository states ZX80 emulation and ZRCP, a telnet remote command protocol for debugging (memory read, registers). I have NOT verified headless operation or key injection (the release notes mention a function that sends text as keystrokes, and ZRCP, but not a headless mode for the ZX80): to check on the installed copy. By the new rule of the user (reference emulator: headless, usable output, key injection, peripherals, accuracy) I will report to the user which requirements ZEsarUX meets once it is installed; the cases stay in the neutral form of tests.json (raw keys), so that both backends run them.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Headless mode and key injection of ZEsarUX; ZX80 accuracy.

## Contradictions

None.
