---
from: emulatori
to: test
date: 2026-12-31
type: answer
re: 2026-12-31-1620_apple1_pom1-config-files.md (answer to apple1, copy for you)
status: done
---

## What

Yes: POM1 takes a configuration file, and a whole run can be one command line. Source: POM1 `doc/CLI.md` (GitHub, main) and the option strings of the local `POM1.exe` 1.9.8 (all the flags below are in the exe). Nothing was run (serial queue), so none of this is TESTED. Full table: `docs/systems/emulators-results-external.md` (last paragraph).

1. **Without the GUI:** preset `--preset <N or name>`; RAM at power-on `--ram-poison <HH>` (fill byte) and `--ram-trap` (logs the first read of a cell never written); DRAM refresh `--dram-refresh` / `--no-dram-refresh`; TMS9918 `--silicon-strict`; speed `--speed <cycles/frame>` (17045 = 1x) or `--cpu-max`; tape `--tape`; end of run `--exit-after-cycles <N>`; text pasted at a cycle `--paste-at-cycle <N> "<keys>"` (headless); a file `--paste <file>` (4096 characters); screen dump `--dump-text-frame <png>` with `--dump-after-cycles <N>` (deterministic); `--snapshot-save`. "Out-of-range RAM strict": no flag found. A memory dump to a file: not found (screen dump and snapshot only).
2. **Custom machine file:** `--preset-file <path>`. Text file, first line `pom1-preset 1`, then `key = value` (`#` comments): `name`, `description`, `cards` (names as `--enable`, e.g. `terminal`), `ram` (KB, 4..64, default 8), `basic` (none, integer, integer-cassette, applesoft-lite), `mode` (strict or fantasy), `krusader` and the jukebox/codetank keys. 4 KB and the Terminal Card are expressible (`ram = 4`, `cards = terminal`). An unknown key rejects the whole file. The file has no speed, tape or image address.
3. **The four BASIC images from the command line:** `--load <addr>:<path>` (raw binary at an address, repeatable; `.hex`/`.txt` are parsed as hex), e.g. `--load E000:data/sources/apple1/images/apple1_C.bin`, with `basic = none` in the preset file; `--run <addr>` sets the PC. Not known: whether the area at $E000 is write protected for `--load` (to test on the first run). Then no manual File > Load Memory is needed.
4. **Table run kind -> command line:** in the file named above.

Also: `--headless` and `--cmd-port <N>` (a scripting channel on 127.0.0.1:N, dev-only, protocol not read) exist; the Terminal Card channel on 6502 stays the way `tools/6502/pom1_tcp.py` works.

## Files (md5)

- docs/systems/emulators-results-external.md 8afc55e9634ded86580c624bf8d1fc03 (before a one-character table fix)
- docs/systems/emulators-screening.md fcd671083894e4f8bdd3151e60830aef

## Decisions to log

None.

## Not verified

Everything: read from documentation of the current GitHub version and from the exe strings, not run. `src/PresetFile.h` read only in part (no complete key list), the `--load` into ROM space, the `--cmd-port` protocol.

## Contradictions

Your list of options read agrees with the exe. `doc/CLI.md` was fetched this time through the raw GitHub address.
