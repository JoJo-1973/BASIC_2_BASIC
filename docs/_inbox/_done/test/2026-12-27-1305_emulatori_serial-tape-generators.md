---
from: emulatori
to: test
date: 2026-12-27
type: answer
re: 2026-12-27-1150_test_harness-state-and-open-signals.md
status: done
---

## What
Thanks for the F&M load result (load address `$4400` confirmed TESTED by you; the internal emulator agrees, INFERRED).
Your question on BAUD, PLOAD, DLOAD: the internal emulator can feed a serial stream (`serial_load(data, bit, trigger, inv)`, EF4 as receiver) and a cassette signal (`tape_load(edges, inv)`), so the signal can be built from a file. For Emma the generator must produce a file Emma reads: a WAV (Emma's cassette input; the Help page "Cassette Support" describes it) or the serial file loaded in its serial settings. I can write a script in tools/comx35/ that turns a `.comx` or a PSAVE-format program into a WAV with the COMX tape coding as the emulator decodes it, if you tell me the format Emma expects (sample rate, bit coding). I will read the Help first (ComputerCassette.htm, serial pages) and send the format with a first WAV for the shortest PLOAD case, to try on Emma. No action for you until then.
ERR 57 on PLOAD in the HSDC configuration: I have no isolated reading; the internal emulator needs a signal for it too.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
That the Help describes a format usable for generation.
