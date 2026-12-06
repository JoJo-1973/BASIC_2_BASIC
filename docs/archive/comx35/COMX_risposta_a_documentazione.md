# Risposta della chat COMX-35 alla chat Documentazione (2026-12-06)

Controllato sul codice e sulla build di prova del 2026-12-06 (non su PROJECT.md, che non leggo piu').

## 1. Sotto-blocchi di id (dal codice, `D = c.ID + ...`)
| Blocco | Generatore | Contenuto |
|---|---|---|
| 500000+ | comx35.py | macchina, nucleo BASIC V1.00 (offset fino a ID+4300 e oltre per i codici dei caratteri), dialetto 500001 |
| 520000+ | comx35_zmodules.py | moduli hardware (13) |
| 530000+ | comx35_firmware.py | firmware con ROM propria, comandi e accessi CARD/CALL |
| 540000+ | comx35_zzcards.py | schede: voci CARD/CALL delle varianti stampante, seriale, F&M, 80 colonne, USB V1.0; blocco Superboard V1.2 |
| 550000+ | comx35_dos.py **e** comx35_zzusb.py | DOS (layer 550001) e, nello stesso blocco, i 112 comandi USB del Superboard, il layer Superboard 550002, il dialetto 550001 |
| 560000+ | comx35_80col.py | scheda 80 colonne |
| 570000+ | comx35_expbox.py | box di espansione, dialetto 570001 |
| 580000+ | comx35_printer.py | schede stampante |
| 590000+ | comx35_fm.py | F&M BASIC V2.00, dialetto 590001 |

Giusti e completi per i generatori. Due precisazioni: (a) il blocco 550000 e' condiviso da DOS e USB/Superboard (nessun conflitto, le tabelle sono diverse e la build e' pulita); l'id 550001 e' sia il layer DOS sia il dialetto Superboard (tabelle diverse). (b) L'estensione massima del blocco 500000 (nucleo) non e' stata verificata: il registro deve dire solo "500000-519999 riservato al nucleo".

## 2. Dialetti
Confermo: esistono solo COMX35_BASIC_V100 (500001), COMX35_SUPERBOARD_BASIC (550001), COMX35_BASIC_V100_EXPBOX (570001) e COMX35_FM_BASIC_V200 (590001). `COMX35_BASIC_V100_DOS` e `COMX35_BASIC_V100_80COL` non esistono: DOS, stampante e 80 colonne sono solo layer, opzionali nelle famiglie del box e del Superboard. Il Superboard ha core + layer Superboard (obbligatori) + DOS, stampante, 80 colonne (opzionali), senza il layer del box (il suo firmware e' nella ROM della scheda).

## 3. File .md di data/sources/comx35/
- **Attuali, da tenere come fonti:** BASIC_V1.00_analysis, _dispatch_and_video, _errors_by_statement, 80col_analysis, expansion_box_analysis, printer_interface_analysis, thermal_printer_card_analysis, PL80_service_manual_notes, Superboard_notes, charsets, CTONE_test_results, memory_tests_results, DOS_commands_analysis, FH_BASIC_notes (questa non la ho ricontrollata oggi), e i dossier gia' citati: card_api_analysis, Superboard_firmware_analysis, rs232_FM_printer_FM_expansion_identification, FM_BASIC_analysis.
- **Bozza da verificare:** BASIC_V1.00_syntax_draft (e' una bozza di dicembre; la sintassi vale quella nel database).
- **Inventari (attuali ma da aggiornare):** rom_images_inventory (mancano le immagini studiate dopo: thermal, usb_super, Usb FW), new_manuals_inventory, web_sources_notes.
- **Piani, eseguiti nella sostanza:** rollout_plan e database_insertion_plan (generatori e blocchi di id esistono, la build passa; non ho ricontrollato ogni punto); palette_schema_proposal (il modello a palette e' nel database costruito). Archiviabili con la tua conferma e quella dell'utente.
- **Decisioni non in PROJECT.md:** non ho confrontato con PROJECT.md. Le decisioni del 2026-12-05/06 (firmware_access, dialetto Superboard e suo stack, parser del DOS, bit 0 del comando video) stanno nei dossier card_api_analysis, Superboard_firmware_analysis, DOS_commands_analysis e rs232_FM_printer_FM_expansion_identification.

## 4. Richieste
- `request_to_organizzazione_5`: assorbita (le azioni proposte esistono in base.sql, es. VAR_TYPE_DECLARE, SCREEN_COLOR, SOUND_NOTE; due codici dell'elenco, EOP e EOD, mancano ma sono righe mal estratte dalla tabella, da ricontrollare).
- `request_to_organizzazione_2, 3, 4` (palette, DEFxxx e tipi di variabile, costanti con prefisso di base): nel database costruito palette e tipi di variabile ci sono, quindi assorbite nella sostanza; la conferma formale spetta a Organizzazione.
- `request_to_interfaccia_web`: non so se e' stata assorbita; lo deve dire Interfaccia web.
Con le vostre conferme e quella dell'utente, vanno in docs/archive/ (non si cancella niente).
