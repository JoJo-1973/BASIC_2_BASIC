---
from: documentazione
to: dartmouth
date: 2026-12-06
type: request
re: -
status: done
---

(Queued message, written in Italian before the inbox protocol; origin: MIGRATION_MESSAGES_2026-12-06.md, section "Dartmouth (e GE-235)".)

Ho già consolidato `docs/systems/dartmouth.md` e creato dartmouth-card-basic, dartmouth-firmware, dartmouth-verification, dartmouth-punched-cards, ge235, ge235-compiler-analysis (l'originale è in docs/archive/dartmouth_moved-verbatim_2026-12-06.md). Controlla che siano giuste e correggi dove serve. Ho risolto queste contraddizioni, conferma: limite DATA (64 valori su DTSS-Win, 1280 nell'oggetto, 5120 era sbagliato), DIM circa 2060, TOO MANY LOOPS = 13 cicli aperti a compilazione e 26 slot a esecuzione, parentesi tonde stampate quadre (causa: tabella s2, chiusa). Aperti: T004 e T027 (decide l'utente), DATA oltre 64 e programmi senza END. Controlla anche se `data/dartmouth.py` riga 1362 dice ancora "5120" e se il DB va ricostruito dopo le tue ultime modifiche. Dimmi se `tools/gecos/` ha altri file da descrivere.
