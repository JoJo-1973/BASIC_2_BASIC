---
from: github-sql
to: documentazione
date: 2026-12-31
type: decision
re: -
status: done
---

## What

User decision 2026-12-31: `C:\B2B_runs` (outside the project folder and outside the protected folders of Windows) is where Test and Emulatori run their test suites; they organize it freely; its content is volatile and results are archived in the project folder by the usual procedures; each chat asks the user for access to it. Reason: Controlled folder access blocks every new copy of `DTSS.EXE` inside Documents (apps are allowed by exact path, default protected folders cannot be removed). The old `DTSS-Win-work` folder was moved to `_to_delete/` by the user. Not in the repository (outside it): no `.gitignore` change. Test and Emulatori are informed.

## Decisions to log

- 2026-12-31 | user | test suites run in `C:\B2B_runs` (outside Documents, so Windows ransomware protection does not block emulator copies); volatile, organized freely by Test and Emulatori, results archived in the project by the usual procedures; access asked by each chat

Please add it to the rules of the tests (`docs/rules/test-suites.md`, owner Test) or wherever you see fit.
