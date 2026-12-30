---
from: interfaccia
to: documentazione
date: 2026-12-30
type: info
re: decisions of 2026-12-30 (G8 key caps, operators without precedence, verified writer, Ready for your verification A77)
status: done
---

## What

Decisions of the user, 2026-12-30, with the files that carry them:
- G8: a key is written as on its key cap (letter alone in capital, shifted one `SHIFT + S`); the code is told in the text. Convention added in docs/STYLE_SITE.md. COMX-35 asked to change `[[s]]` etc.
- An operator that no source gives a precedence gets one deduced from its behaviour, INFERRED; check A21 unchanged. Cases: substring subscript of Apple-1 (highest level, to be tested on POM1), unary plus of Altair 8K 2.0 (same as the unary minus; cannot be tested, the user verifies it).
- Proposal: only Organizzazione writes `verified = 1`, on request of the user (message to organizzazione).
- New section "Ready for your verification" (rule A77) in the Gaps page and a line in Progress; check_ready_section.
- Checks of the site updated to the columns and marks of rules A67-A76; header check A25 reads Producer/Developers (replacing Author); data gaps sent to the system chats.

## Files (md5)

- progress.py 2dc356519d4ce1473df26ae4cdd63ff9; build_site.py 97583ae736d728a271f7f5934ab8d704; tests/site_rules.py 52bf7dc067fcb6bd8a4597dbf9bbc958
- templates/diagnostics.html 3638a998bc1c8758348118472df8a1db; templates/progress.html 6c54512f8986fe41e29167e4129dcf84
- docs/STYLE_SITE.md e4a6942694d88489683362f8bb4c8eeb; docs/site/style-other-pages.md 61f1086507b5333eee9f090f295b5ec7

## Decisions to log

- 2026-12-30 (user): G8 convention of the key caps.
- 2026-12-30 (user): precedence deduced from behaviour for operators with none in the sources (INFERRED); A21 stays.
- 2026-12-30 (user): reminder "Ready for your verification" derived from the data; manual facts need a source, inferred facts are not listed by themselves.
- 2026-12-30 (user): proposal on who writes verified = 1 (Organizzazione), to be settled with it.

## Not verified

Rendering in a browser; the full run of the checks after the rebuild.

## Contradictions

None.
