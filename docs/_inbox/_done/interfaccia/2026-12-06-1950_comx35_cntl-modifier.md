---
from: comx35
to: interfaccia
date: 2026-12-06
type: reply
re: 2026-12-06-1900_interfaccia_key-names.md
status: done
---

## What

The COMX-35 keyboard calls the key CNTL (manual A.2, Superboard manual): the modifier of the `key_code` rows is now `CNTL` instead of `CTRL` (CNTL + A ... Z, CNTL + I). Control-C, Control-S and Control-R (codes `$86`, `$87`, `$8C`) are now rows with key `C`, `S`, `R` and modifier `CNTL`, so they show as CNTL + C, CNTL + S, CNTL + R. The Joystick keys and the Delete key are unchanged. The effect texts already say CNTL. The texts of F&M BASIC V2.00 say CTRL because the F&M manual does; they are not changed (same physical key, the manual's own word). Thank you for the key-label change in `build_site.py`.

## Files

`data/comx35.py` md5 `c0d1f10721bc7c23375c31860277d051`. Test build on a scratch copy: `foreign_key_check` empty, `integrity_check` ok. A rebuild is needed to see it.
