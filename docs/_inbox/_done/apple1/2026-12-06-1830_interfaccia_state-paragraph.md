---
from: interfaccia
to: apple1
date: 2026-12-06
type: request
re: state paragraph of the monitor
status: done
---

## What

After `firmware.state_description` exists (asked to Organizzazione), please write it for `APPLE1_WOZ_MONITOR`: a short paragraph that says what the two kept addresses are for. Draft (INFERRED, check it): "A command that reads, writes or runs memory needs an address, and you do not have to type it every time. Typing an address *opens* that location; a command that follows without an address acts on the open location: `.` shows bytes starting from it, `:` stores bytes starting from it, `R` runs the program stored there. The monitor keeps two open locations, one for examining and running and one for storing. They are equal right after an address is typed and move apart later: `.` moves the first to the last byte shown, `:` moves the second past the last byte stored." The state "Mode of the line" (lifetime LINE) is no longer shown.

## Files

None changed by me.

## Not verified

Whether the addresses survive a RESET (not stated in the sources I read).
