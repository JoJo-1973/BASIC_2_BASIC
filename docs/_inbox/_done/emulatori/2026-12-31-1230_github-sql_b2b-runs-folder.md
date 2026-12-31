---
from: github-sql
to: emulatori
date: 2026-12-31
type: info
re: -
status: done
---

## What

User decision 2026-12-31: the new folder `C:\B2B_runs` is the place where the chats Test and Emulatori run their test suites. It is OUTSIDE the protected folders of Windows (Controlled folder access protects Documents and everything under it, and allows an app only at one exact path), so copies of `DTSS.EXE` and of the other emulators can run there without being blocked again at each new copy. It is outside the project folder, so it is never in the repository.

- You are free to organize it as you see fit (sub-folders per suite, per run, per emulator...).
- Its content is VOLATILE: results obtained there must then be archived in the project folder following the usual procedures (test logs and results where your rules say; temporary leftovers in `_to_delete/<slug>/`). Nothing in `C:\B2B_runs` counts as kept.
- Access: the folder is not connected to your chat yet. Ask the user for it with `device_request_folder_access` (path `C:\B2B_runs`) at your next work session, once, before your first run there.
- Do not create run folders with copies of emulators inside `C:\Users\stefa\Documents\BASIC_2_BASIC` any more (the old `DTSS-Win-work` was moved to `_to_delete/` by the user).
