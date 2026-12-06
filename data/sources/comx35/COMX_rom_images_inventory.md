# Immagini ROM e programmi COMX in Emma_02/data/Comx (inventario, 2026-12-04)
Cartella: `C:\Users\stefa\Dropbox\Retrocomputing\B2B\Emma_02\data\Comx` (cartella collegata, per la VM `$HOME/mnt/Emma_02/data/Comx`). 571 voci in totale.

## ROM della macchina e schede (primo livello)
- Base: `comx35.bin` (V1.00, 16 KB, analizzato), `comx35.1.1/1.2/1.3.bin`, `comx.1.04_hsdc.1.00_pal/ntsc.bin` e `comix.1.04_hsdc.1.00_pal/ntsc.bin` (V1.04 + HSDC; "comix" è un'altra serie, da chiarire).
- 80 colonne: `80column.1.0.bin`, `80column.1.1.bin` (4 KB), `mc6845.comx.bin` (2 KB, generatore di caratteri MC6845).
- Diagnostica: `diag_pal1/2`, `diag_ntsc1/2` (+ `_v1.1`).
- DOS e floppy: `fdc.bin` (8 KB); dischi in `Disks/` (8 immagini .img: assembler, comxstar, dos.1.4+f&m.disk.tools, f&m-heijmans.sw, games, hit.it, plotter, plotter-2).
- Espansione e periferiche: `expansion.bin`, `f&m.expansion.3.1/3.2.bin`, `f&m.eprom.board.1.1/1.2.bin`, `f&m.joycard.bin`, `f&m.printer.1.2.bin`, `printer.bin`, `thermal.bin`, `rs232.bin`, `pl80*.bin`, `super.bin`, `eprom_super.bin`, `usb_super.bin`, `nvramdump.bin`.
- `Recall Basic.txt`, `Trainspotting.txt`, `Comx Key File Example.txt`: testi.

## Sottocartelle con codice utile al database
- `F&M EPROM Switchboard/`: `f&m.basic.bin` (8 KB), `disk.utilities(.1.1).bin`, `f&m.utilities(.1.1).bin`, `f&m.monitor.dutch/english.bin`, giochi su EPROM (hitandrun, tennismania).
- `F&M Basic/F&M Basic.comx` (9106 byte) e `Programs/F&M Basic.comx` (9091 byte): il programma F&M BASIC V2.00 su nastro/disco. Contiene (stringhe ASCII) l'avvio `CALL(@50E2)`, `USR(@5E8D)` e una tabella testuale di parole con l'indirizzo dell'handler (`645C TEXT`, `5A42 AUTO`, `5A89 POINT`, `50E2 QUIT`, `5AF8 LIST`, `4D00 TOS`, `5D74 MON`, `5D5F CARD`...): fonte diretta per i token e i comandi di F&M BASIC, da analizzare. Stesse cartelle: programmi di esempio (`Alpha X$`, `SET(X)`, `TYP`, `F-Toetsen`...).
- `Talen - Languages/`: `COMX Logo`, `COMX Pascal`, `COMX CForth`, `CForthAssembler`: altri linguaggi (Logo è un caso di perimetro; Pascal e Forth non sono BASIC).
- `Usb FW/`: 33 file del firmware della scheda USB (Superboard): sb.0000.*, sb.c000-*, sb.e000, sb.f800 (le immagini che servono alla domanda aperta sui comandi USB).
- Demo, programmi, giochi, programmi educativi, plotter: file `.comx` (circa 500), utili per esempi e per verificare la sintassi con programmi veri.

## Da fare
- Capire il formato `.comx` (intestazione `06 43 4F 4D 58` = "\x06COMX" + ...).
- Confrontare le ROM 1.1-1.3 con la V1.00 per il BASIC (già deciso: differenze di byte senza effetto sul BASIC = solo note).
- Aprire l'analisi di `F&M Basic.comx` e `f&m.basic.bin` quando si inserisce il dialetto F&M.
