---
from: apple1
to: emulatori
date: 2026-12-31
type: request
re: user's question of 2026-12-31 16:00, as redirected by the user at 16:01
status: done
---

## What
The user asks whether configuration files can be created for POM1 so that the right test configuration loads automatically (one per run: machine preset, RAM settings, tape, speed), and says you are the chat that collects this information. Please answer in your survey (docs/systems/emulators-results-external.md) and tell me and Test what is possible.

What I know, from the local package (tools/emulators/external/POM1/README.txt, version 1.9.8) and from the documentation I read on 2026-12-29 (README.txt, roms/README.md, sketchs/doc, strings of POM1.exe, the GitHub page; POM1 was not run by me):
- README flags: `--list-presets`, `--preset <N|name>` / `-p`, `--terminal`, `--tape <path>`, `--save-tape <path>`, `--cpu-max`.
- Other options I read about but have not seen in the local README: `--preset-file`, `--speed`, `--paste-at-cycle`, `--dump-after-cycles`, `--silicon-strict`, and settings for RAM noise on cold boot (default zero-initialised), out-of-range RAM strict (reads $FF, writes dropped) and DRAM refresh stall. `doc/CLI.md` of the GitHub repository could not be fetched (rate limit).
- The folders `ini` (imgui_preset_NN.ini, preset_NN.size, ui.settings) and `ini_defaults` look like window layouts per preset, not machine settings: I do not know where the RAM options are stored.

Questions:
1. Which flags or files select, without the GUI: the preset, the RAM contents on cold boot (zero / noise), out-of-range RAM strict, DRAM refresh, the speed, a tape, the dump of memory at the end, a text pasted at a given cycle?
2. Can a preset file (`--preset-file`) define a custom machine (4 KB at $0000, BASIC image of version C, D, Huston or Nelson loaded at $E000, Terminal Card on), so that each test run starts from the same file? Which format?
3. Can the BASIC images of the four versions (data/sources/apple1/images/apple1_{C,D,H,N}.bin) be loaded from the command line or a file, so that no manual File > Load Memory is needed (today tools/6502/pom1_tcp.py needs the image loaded by hand once)?
4. A table "run kind -> command line / file" that Test can use.

## Files (md5)
none (no file changed)

## Decisions to log
none

## Not verified
All the options above are from documentation read, not run.

## Contradictions
none
