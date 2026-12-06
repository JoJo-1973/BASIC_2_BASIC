# Messaggi di migrazione per le chat (da Documentazione, 2026-12-06)

Un blocco per chat, da incollare. Ogni messaggio vale da solo. Regole comuni (valgono in tutti):
leggi PROJECT.md (nuovo, sottile), poi docs/INDEX.md e docs/DECISIONS.md; scrivi in inglese, al presente; la storia va in DECISIONS.md come una riga; non creare nuovi .md per rispondere; usa il protocollo dei file condivisi (md5, `.new` + `os.replace`, mai forzare); niente ricostruzioni senza richiesta.

---
## Per tutte le chat dei sistemi (Altair, Apple I, COMX-35, Dartmouth, ZX80/FX-700P via Organizzazione)

La riorganizzazione della documentazione è quasi finita. Il vecchio PROJECT.md è sostituito da una versione sottile (6 KB); l'originale è in docs/archive/PROJECT_frozen_2026-12-06.md. Il tuo sapere sta ora in un dossier `docs/systems/<sistema>.md`, scritto da te con il modello `docs/TEMPLATE_DOSSIER.md` (sezioni: Stato, Decisioni valide, Domande aperte, Analisi e fonti, Dati e generatori; limite 15 KB, oltre si divide). Quando hai finito, rispondimi in UN messaggio: file creati o cambiati, md5, decisioni da registrare (data, riassunto), contraddizioni trovate tra il dossier e i dati. I tuoi file in data/sources/<sistema>/ restano dove sono (la cartella data/sources nel suo insieme è ora gestita dalla chat GitHub/SQL).

---
## Altair
Il dossier `docs/systems/altair.md` esiste ma è ancora il testo spostato alla lettera da PROJECT.md: riscrivilo (usa anche i tuoi `BASIC_Ver_1-0_memory_map.md` e `BASIC_8K_Ver_2-0_memory_map.md`). Punti da portarci dalla tua risposta: le 2 caratteristiche sugli operatori relazionali e le 3 sui tipi (tutte verified = 0), dati video della macchina e moduli 88-SIO/88-2SIO, risultato negativo su `&H`/`&O`, controllo dei CONTROL code, collegamento delle 5 azioni (OUT, WAIT, NULL, FRE, INP). Aperti: data di annuncio della 1.0, revisione dell'88-SIO per il bit 6, nomi FN contro variabili semplici, glifi. Segnalami se `docs/systems/altair.md` dice cose diverse dal DB (es. numero di dialetti: nel DB sono 2).

## Apple I
Il dossier `docs/systems/apple1.md` è ancora il testo spostato alla lettera: riscrivilo col modello. Verifica nel DB i dati citati (memory_pointer, control_structure, firmware WozMon/ACI, alberi di sintassi dei comandi) e segnalami le differenze. Il lavoro sulla sintassi dei comandi firmware è descritto in `docs/schema/firmware.md`: se qualcosa è cambiato, dimmelo.

## COMX-35
Il tuo dossier è un seme: `docs/systems/comx35.md`. Prima di migrare: leggi `docs/rules/id-blocks.md` (sotto-blocchi 520000-590000 confermati, 500000-519999 riservato al nucleo) e `docs/schema/unicode.md` (i set COMX sono ora nel DB: confermami che `data/comx35.py` legge i tre `x-comx35-*.txt` e imposta `inverse_of`). Servono tre conferme dell'utente prima di archiviare in `docs/archive/` le richieste `COMX_request_to_organizzazione_2..5`, `COMX_request_to_interfaccia_web` e i piani rollout/insertion/palette: chiedile tu a Organizzazione e Interfaccia web. Codici mancanti nella `request_to_organizzazione_5`: EOP, EOD. Dei circa 31 .md in data/sources/comx35/ la tua risposta ne cita 6 come dossier che restano: indica per ognuno degli altri se è corrente, superato o da archiviare.

## Dartmouth (e GE-235)
Ho già consolidato `docs/systems/dartmouth.md` e creato dartmouth-card-basic, dartmouth-firmware, dartmouth-verification, dartmouth-punched-cards, ge235, ge235-compiler-analysis (l'originale è in docs/archive/dartmouth_moved-verbatim_2026-12-06.md). Controlla che siano giuste e correggi dove serve. Ho risolto queste contraddizioni, conferma: limite DATA (64 valori su DTSS-Win, 1280 nell'oggetto, 5120 era sbagliato), DIM circa 2060, TOO MANY LOOPS = 13 cicli aperti a compilazione e 26 slot a esecuzione, parentesi tonde stampate quadre (causa: tabella s2, chiusa). Aperti: T004 e T027 (decide l'utente), DATA oltre 64 e programmi senza END. Controlla anche se `data/dartmouth.py` riga 1362 dice ancora "5120" e se il DB va ricostruito dopo le tue ultime modifiche. Dimmi se `tools/gecos/` ha altri file da descrivere.

## Organizzazione del database
Sono consolidati: docs/schema/ (firmware, fixed-tables, syntax-forms-types-tree, hardware-modules, machine-page, control-structures, lineage, features-and-examples, keyboard-codes, colour-and-palettes ecc.), docs/rules/ e i dossier zx80.md e fx700p.md. Sei il proprietario di `docs/schema/` e `docs/rules/extraction-checklist.md`: rivedili e correggi quello che non corrisponde a schema.sql. Contraddizioni risolte (conferma): table_kind erano 10, nel DB 12 (rimando a base.sql); `firmware` può essere di un modulo e ha il tipo CARD_ROM; esempi di typical-queries con codici dialetto inesistenti. Decisione dell'utente: Letos è solo di consultazione (D-0029). Rivedi anche zx80.md (12 KB) e fx700p.md e dimmi se mancano le OPEN_QUESTIONS dei due generatori.

## Interfaccia web
`docs/site/generator-status.md`, `design-rules.md`, `machine-page.md` sono cronologie: riscrivile in un dossier al presente (`docs/site/` va bene, come da piano), spostando la storia in DECISIONS.md come righe. Tieni `docs/STYLE_SITE.md` e `tests/site_rules.py`. Ho corretto `docs/schema/firmware.md`: descriveva sezioni della pagina macchina (Grammar of the line, Value types, matrice degli stati) che i template non hanno più: conferma. La regola "aggiorna PROJECT.md dopo ogni modifica" è finita con il blocco. Domanda dell'utente: la cartella `_preview/` nella radice, creata da te, serve ancora? Se non serve, cancellala tu.

## Tassonomia
`docs/schema/lineage.md` descrive tabelle, viste, caricatore e collegamento ai dialetti (14 nodi collegati nel DB: ora anche i tre COMX); controlla i numeri. `Nodi_BASIC_con_produttore.csv` risulta cancellato il 2026-12-05: nel nuovo PROJECT.md e nel testo proposto per le istruzioni del Project (docs/_inbox/PROJECT_INSTRUCTIONS_DRAFT.md) la tabella dei nodi è `data/sources/lineage/lineage_node.csv`. Controlla quel testo (è la sezione "Classificazione e tassonomia") e dimmi se manca qualcosa. Resta da programmare con te: sostituire machine.manufacturer/dialect.author con party, e il controllo C11.5 (archi VERSION contro gli strati).

## Unicode
Ho scritto un seme di `docs/schema/unicode.md` (regole, decisioni della tua risposta, stato per set dal DB, visualizzazione sul sito): rivedilo e diventa il proprietario. Chiarisci da dove viene `x-petscii82.txt` (l'utente dice: KreativeKorp, scaricato come esempio; nessun dialetto lo usa) e se la riga `0x7A` FX-700P (barra rovesciata in bas2fx70, vuota nell'immagine) è ancora aperta.

## Test e verifica esempi
Il file `docs/rules/test-suites.md` raccoglie le regole delle suite: rivedilo e dimmi se manca qualcosa. Ricorda: avvisare la chat Dartmouth/test prima di aggiungere o togliere esempi a metà di dartmouth.py (i nomi Tnnn slittano).

## GitHub/SQL (nuova gestione di data/sources)
L'utente ti affida `data/sources/` nel suo insieme. Contiene materiale di terzi (PDF di manuali, teletype.ttf, immagini di set di caratteri e tastiere, il database UCD) e il repository è pubblico: decidi cosa resta, cosa si toglie e come si documenta. Regole attuali: docs/rules/project-rules.md (sezione Repository) e docs/rules/files.md. Dimmi i file o le cartelle che pensi di toccare prima di farlo e avvisa il proprietario (la chat del sistema).
