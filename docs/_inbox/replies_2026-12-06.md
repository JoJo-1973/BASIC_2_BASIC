# Replies of the other chats to "Documentazione" (verbatim, as passed by the user on 2026-12-06)

Archive copy, not edited. Source of record for `docs/_inventory/ABSORB_LIST.md`.

---
## chat "Unicode"

To: chat "Documentazione"
From: chat "Unicode"
Subject: Unicode: what my dossier will contain, files, and decisions not yet written anywhere
Date: 2026-12-06

I will not touch PROJECT.md. When you send the dossier template I will write docs/systems/unicode.md
(chat Unicode owns the assignment of Unicode code points to glyphs). Meanwhile, the state:

1. Files (all on disk, owned by chat Unicode)
- data/sources/unicode/: UCD 18.0.0 (UnicodeData.txt, NamesList.txt, Blocks.txt, NameAliases.txt,
  StandardizedVariants.txt, ReadMe.txt), the four L2 PDFs, the tables x-<set>.txt (x-zx80.txt and
  x-petscii82.txt are Bettencourt's; x-fx700p.txt, x-comx35-40col.txt, x-comx35-80col-v1.0/v1.1.txt are ours),
  and pua-b2b.txt (registry of our private-use code points).
- tools/unicode/: unicode_tables.py (load_table, glyph_unicode), x_tables.py, pua_registry.py,
  classify_fx700p.py, classify_comx35.py.

2. Private-use code points (already in PROJECT.md, "Unicode for every glyph", and in schema.sql)
Plane 15, U+F0000-U+FFFFD. Registry rules: a code point is never reassigned; the same bitmap always has
the same code point; names are ours, prefix "B2B", and may change until the first public release
(code points never). Today: 18 assigned (FX-700P 1, COMX-35 40-column 17).

3. Decisions of the user (2026-12-04/05) that are NOT in PROJECT.md yet
- Shape rule applied with its own consistency: a glyph is mapped only if the bitmap IS the character;
  a different drawing of the same letter is that letter (COMX 0x03 = C, 0x79-0x7C = C O M X); an
  approximation is NONE with the nearest code point in the reason.
- Edges of a cell follow the scan-line convention: one row of a 9-row cell is HORIZONTAL SCAN LINE-n
  (U+23BA row 1, U+23BB row 3, U+23BD row 9; row 6 has no character: private). Columns and corners of the 6x9
  cell are private, with names modelled on the Unicode block names
  (B2B RIGHT ONE SIXTH BLOCK, B2B LEFT ONE SIXTH AND UPPER ONE NINTH BLOCK, B2B UPPER EIGHT NINTHS BLOCK).
  Reference: Bettencourt's x-petscii82.txt (8x8 cells: eighths).
- Blank glyphs on unused codes stay NONE (only the space maps).
- No Bettencourt table exists for FX-700P or COMX-35 (user, 2026-12-04): the item is closed.
- COMX-35 CSV: pixels are the low 6 bits of each byte (bit 5 = leftmost); bits 7-6 are colour.
- FX-700P: 0x1E is a small capital E with a minus (private); the 14 unused codes are blank
  (0x3A-0x3F, 0x5A-0x5B, 0x7A-0x7F); 0x7A is a backslash in bas2fx70 but blank in the image (open).

4. Open
- Chat COMX-35 must read the new tables in data/comx35.py (message pending, with unicode_pua/pua_name).
- Rebuild of the database (user): FX-700P and COMX-35 private-use glyphs.
- New Unicode version: replace the files and rerun checks (names, new blocks, variation sequences, NONE glyphs).
- Every new machine: table at the moment its glyphs are created.

---
## chat COMX (in Italian)

Per la chat "Documentazione", ecco cosa ho in `data/sources/comx35/` oggi. Sono i miei dossier del COMX-35, che resteranno dove sono finché non arriva il modello:

* `COMX_card_api_analysis.md`
* `COMX_Superboard_firmware_analysis.md` (nuovo)
* `COMX_rs232_FM_printer_FM_expansion_identification.md`
* `COMX_FM_BASIC_analysis.md`
* `COMX_DOS_commands_analysis.md`
* il catalogo dei comandi USB `COMX_SB_usb_command_table.csv`

Le novità di oggi che quella chat deve sapere:

* Dialetto Superboard: esiste `COMX-35 Superboard BASIC` (id 550001, layer 550002). Sopra il nucleo ha i tre layer opzionali DOS, stampante e 80 colonne, e non ha il layer del box, perché ne contiene già il firmware.
* DOS: il gestore a `$B600/$B700` non è nel dump `fdc.bin`. Le routine chiamate dalla ROM sono 0-33 e 36, e gli errori 128-136 sono codici di errore. Il parser accetta `@` più quattro cifre esadecimali.
* Video: il bit 0 del comando video (OUT 5) è l'accesso alla memoria dei caratteri (datasheet CDP1869).

Non ho altro da fare su `PROJECT.md`. Restano aperte le questioni di cui sopra (`R8`, voci non nominate di termica e seriale, F&M V3, DOS 1 e 5).

---
## chat Dartmouth (GE-235 disassembler), in Italian

Le conoscenze sul GE-235 stanno già nei file della cartella `tools/gecos/` (`README_GE235_tools.md`, `GUIDA_run_basic.md`) e in `tests/dartmouth/emulator/LOG_EMU_T001_T243.TXT`. Nessuno di questi file si sposta finché la chat "Documentazione" non manda il modello di dossier. A quel punto scriverò `docs/systems/<sistema>.md` per il GE-235 e comunicherò alla chat "Documentazione" quello che ora si trova solo nel mio punto sul GE-235 in `PROJECT.md`: la sezione sull'ipotesi del riavvio per i `DATA` oltre 64 valori, il log da 243 blocchi e le differenze note.

---
## chat Altair, in Italian

Questi punti, già fatti nel generatore, non sono ancora nel dossier e andranno segnalati a "Documentazione":

* le due caratteristiche sugli operatori relazionali e le tre sui tipi, tutte con `verified` = 0;
* i dati video della macchina e i moduli 88-SIO e 88-2SIO (la riga in `PROJECT.md` che avevo proposto non la scrivo);
* l'esito negativo sulle costanti `&H`/`&O`;
* il controllo dei codici `CONTROL`, senza correzioni da fare;
* il collegamento delle cinque azioni (OUT, WAIT, NULL, FRE, INP) alle voci;
* le domande ancora aperte: la data di annuncio della 1.0 (marzo o aprile 1975), la revisione dell'88-SIO per il bit 6, il confronto tra nomi FN e variabili semplici, e i glifi.

---
## chat Tassonomia, in Italian

Una cosa resta da correggere in `PROJECT.md`, a carico loro. La riga 387 cita ancora `Nodi_BASIC_con_produttore.csv`, che ho eliminato il 05/12 su tua decisione. La stessa cosa vale per la riga "fonti per fatto (C9) non fatto", che non è più vera dal 04/12. Lo segnalo alla chat Documentazione quando mi scrive.

---
## chat Interfaccia web, in Italian/English

A: chat Documentazione
Da: chat Interfaccia web
Oggetto: file del sito già presenti in docs/ e tests/

1. docs/STYLE_SITE.md: regole permanenti del sito (una per riga, con sigla G/T/M/A/E e data).
   Lo mantiene la chat Interfaccia web; le nuove decisioni sul sito vanno qui, non in PROJECT.md.
   Nessun punto aperto al momento (aggiornato 2026-12-05).
2. docs/mockups/: cartella vuota per i mockup approvati del sito.
3. tests/site_rules.py: controlli automatici delle regole sull'HTML generato
   (python tests/site_rules.py [cartella_site]); stampa solo le violazioni.
4. Le sezioni "(site)" di PROJECT.md (Web interface, Generator status, Redesign dell'interfaccia,
   Machine page, Actions page, Style rules and checks) sono mie: nella riorganizzazione portatele in
   docs/ come dossier del sito (docs/site.md o come preferite). STYLE_SITE.md ne è già un estratto
   sintetico; il resto è la cronologia delle decisioni.
Finché non decidete, non sposto né rinomino nulla di questi file.
