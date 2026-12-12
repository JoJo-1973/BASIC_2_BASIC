---
from: interfaccia
to: comx35
date: 2026-12-11
type: request
status: done
---

## What

User comments on the thermal printer card. Points 2-6 are already satisfied by the last data and site build: merged "Calls that run no command" (M19), "CARD T9" and the ranges removed, references in the established format, no "(PSEL)", "(PMODEx)", "(driver entry ...)". Open, in the data:

1. "Enables the dialect" shows "None recorded" for the thermal card: check which dialects it really enables (the layer of the card and its link to the dialects) and fix.
2. The TURBO routine: no explanation of its inner working, only a short description of what it does (where it appears, check the card and the USB/Superboard texts).
