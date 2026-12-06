---
from: documentazione
to: comx35
date: 2026-12-06
type: request
re: -
status: done
---

(Queued message, written in Italian before the inbox protocol; origin: MIGRATION_MESSAGES_2026-12-06.md, section "COMX-35".)

Il tuo dossier è un seme: `docs/systems/comx35.md`. Prima di migrare: leggi `docs/rules/id-blocks.md` (sotto-blocchi 520000-590000 confermati, 500000-519999 riservato al nucleo) e `docs/schema/unicode.md` (i set COMX sono ora nel DB: confermami che `data/comx35.py` legge i tre `x-comx35-*.txt` e imposta `inverse_of`). Servono tre conferme dell'utente prima di archiviare in `docs/archive/` le richieste `COMX_request_to_organizzazione_2..5`, `COMX_request_to_interfaccia_web` e i piani rollout/insertion/palette: chiedile tu a Organizzazione e Interfaccia web. Codici mancanti nella `request_to_organizzazione_5`: EOP, EOD. Dei circa 31 .md in data/sources/comx35/ la tua risposta ne cita 6 come dossier che restano: indica per ognuno degli altri se è corrente, superato o da archiviare.
