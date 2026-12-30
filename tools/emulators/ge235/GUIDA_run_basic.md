# run_basic.py — guida per l'utente

`run_basic.py` esegue programmi BASIC con il **vero compilatore Dartmouth BASIC del febbraio 1965**
(l'oggetto `BASICCOMPILER.TRU`, GE-235), fatto girare su un emulatore del GE-235 con la sua unità
aritmetica ausiliaria (AAU). Non è un interprete moderno che imita il BASIC: i messaggi di errore, il
formato dei numeri, il generatore RND e le funzioni sono quelli del compilatore originale.

L'esecutivo del time-sharing (che sul vero sistema leggeva il sorgente, gestiva terminale e disco) è
**simulato**: le sue regole sono dedotte dai listati e dai log di DTSS-Win, non dal codice originale.
Dove il comportamento non è stato verificato, la guida lo dice.

## Requisiti

- Python 3.8 o successivo, nessun pacchetto aggiuntivo.
- La cartella del progetto così com'è: lo script cerca `BASICCOMPILER.TRU` in
  `data/sources/dartmouth/` e `BASICCOMPILER.sym` accanto a sé (`tools/gecos/`).
- Si può lanciare da qualunque cartella.

## Uso in batch

```
python3 run_basic.py prog.bas [altro.bas ...]
```

Esegue ogni programma e stampa, per ciascuno, un blocco:

```
=== prog.bas [ok]
 5
 ...
TIME   0 SECS.
--- steps 7174
```

- `[ok]` oppure `[TIMEOUT]` (vedi "Limiti").
- `steps` è il numero di istruzioni GE-235 eseguite.
- Con più file, l'ultima riga è `SUMMARY {...}` con il conteggio dei risultati e l'elenco dei file in
  `TIMEOUT` o `DIFF`.
- Un programma che va in `TIMEOUT` non ferma gli altri.

### Tutti i programmi di una cartella

```
python3 run_basic.py --dir cartella [--dir altra] [-r] [--outdir risultati] [--expect]
```

- Lancia tutti i `*.bas` della cartella in ordine alfabetico (`-r` anche nelle sottocartelle).
- Con `--expect` ogni programma `nome.bas` viene confrontato con `nome.exp` nella stessa cartella; i
  programmi senza `.exp` vengono solo eseguiti (stato `ok`).
- `--outdir risultati` salva anche l'output di ciascun programma in `risultati/nome.out`.
- Ogni programma gira su una macchina nuova (RND riparte dal seme, disco vuoto): i test non si
  influenzano.

### Programmi con INPUT

Le risposte alle istruzioni `INPUT` si mettono in un file con lo stesso nome del programma e
estensione `.in`, una riga per ogni richiesta:

```
prog.bas   prog.in
```

Se le righe finiscono prima delle richieste, il programma si ferma e il log lo segnala.

### Confronto con un risultato atteso

```
python3 run_basic.py --expect prog.bas atteso.txt [prog2.bas atteso2.txt ...]
```

Per ogni coppia stampa `OK`, `DIFF` (con l'output ottenuto) oppure `TIMEOUT`. Spazi finali di riga,
righe vuote iniziali e finali e i ritorni a capo `\r` non contano.

## Modo interattivo

```
python3 run_basic.py -i [--log sessione.log] [--trap]
```

Il prompt imita il time-sharing Dartmouth. Una riga che comincia con un numero è una riga di programma
(un numero da solo la cancella); le altre righe sono comandi.

| Comando | Effetto |
|---|---|
| `NEW [nome]` | nuovo programma (chiede il nome se manca) |
| `OLD [nome]` | carica `nome.bas` dalla cartella corrente |
| `LIST` | elenca il programma |
| `RUN` | compila con il vero compilatore ed esegue |
| `SAVE` | scrive `nome.bas` nella cartella corrente |
| `SCRATCH` | cancella il programma, mantiene il nome |
| `RENAME nome` | cambia il nome |
| `LOG [file]` / `LOG OFF` | avvia o ferma il log della sessione |
| `HELP [comando]` | aiuto in linea |
| `BYE` (anche `GOODBYE`, `EXIT`) | esce |

- **CTRL-C durante `RUN`**: ferma il programma, mostra l'output prodotto fin lì e `STOP.`, poi torna
  a `READY`.
- **CTRL-C al prompt**: esce dal programma.
- **Incollare**: si può incollare un intero listato nel prompt; viene letto riga per riga, comprese le
  risposte a `INPUT`.
- **Output di un `RUN`**: appare alla fine dell'esecuzione o all'interruzione, non man mano (il `?` di
  `INPUT` compare subito).
- **Log**: `--log file` (o `LOG file` dentro la sessione) accoda al file tutta la sessione, righe
  digitate e output. Senza nome il file si chiama `session_AAAAMMGG_HHMMSS.log`.
- L'ora nell'intestazione di `LIST` e `RUN` è quella del computer su cui gira il programma.

## Opzioni

| Opzione | Significato |
|---|---|
| `-i`, `--interactive` | modo interattivo |
| `--expect` | i file sono coppie `programma atteso` da confrontare |
| `--trap` | attiva la trappola dell'AAU (vedi sotto); spenta per default |
| `--timeout S` | limite di tempo reale per programma, in secondi (default 20) |
| `--maxsteps N` | limite di istruzioni emulate per programma (default 30 000 000) |
| `--outmax N` | limite di caratteri di output per programma (default 100 000) |
| `--dir CARTELLA` | esegue tutti i `.bas` della cartella (ripetibile; `-r` ricorsivo) |
| `--outdir CARTELLA` | salva l'output di ogni programma in `nome.out` |
| `--compiler FILE` (o `--tru`) | percorso di un altro `BASICCOMPILER.TRU` (default: quello in `data/sources/dartmouth/`) |
| `--symbols FILE` | tabella dei simboli corrispondente (default: `tools/gecos/BASICCOMPILER.sym`) |
| `--dtss-win` | compatibilità con DTSS-Win (vedi sotto); da usare con la suite |
| `--log FILE` | log della sessione (solo con `-i`) |

### La trappola dell'AAU (`--trap`)

Sul vero GE-235 il compilatore attivava la trappola dell'AAU: una divisione per zero, un overflow o un
underflow facevano stampare `DIVISION BY ZERO IN nnn`, `OVERFLOW IN nnn` o `UNDERFLOW IN nnn` e il
programma continuava con ±infinito (stampato `5.78960 E 76`) oppure con 0.

**DTSS-Win non lo fa**: senza trappola `1/0` stampa 1 e `EXP(1000)` stampa 0, senza messaggi. Per
questo la trappola è **spenta per default**, in modo che i risultati coincidano con DTSS-Win.
Con `--trap` si ottiene il comportamento della macchina vera. Il confronto tra le due esecuzioni dello
stesso programma mostra dove differiscono.

### Compatibilità con DTSS-Win (`--dtss-win`)

Con `--dtss-win` il runner si avvicina a ciò che si osserva su DTSS-Win:

- la trappola AAU resta spenta (come per default);
- la risposta digitata a `INPUT` viene riprodotta dopo `? ` (`? 2,5`), come fa il terminale;
- la rilocazione del sorgente nel compilatore è fatta come spostamento di memoria, così un sorgente fra circa
  2400 e 4800 parole non viene rovinato da essa;
- un sorgente oltre 4800 parole (l'area sorgente del compilatore) dà `PROGRAM TOO LONG` (osservato su T114;
  la soglia reale è sconosciuta).

- **ipotesi (riproduce DTSS-Win sui `DATA` oltre 64 valori)**: la prima chiamata all'esecutivo per il disco
  (comando A=5, scatta al 65º valore di `DATA`) fa ripartire il compilatore da `0o20001`: il sorgente e i messaggi
  raccolti fin lì si perdono e resta solo `NO END INSTRUCTION`. È una ipotesi: non si sa cosa faccia davvero
  DTSS-Win.

- il codice 10 si stampa come apostrofo (`'`), non `~` (osservato su DTSS-Win);
- le righe stampate vanno a capo a 80 colonne (`run_suite.py`);
- virgola mobile senza trappola AAU: un overflow di una moltiplicazione dà 0, di una somma, differenza o divisione lascia il primo operando; un underflow dà 0;
- all'avvio dopo il riavvio il sorgente è vuoto (`Basic.xp['blank']`, ipotesi): elimina il `TOO MUCH DATA` in più su T238/T239.

Log della suite completa: `tests/dartmouth/emulator/LOG_EMU_T001_T667_v7.TXT`. Sono previsioni dell'emulatore, non osservazioni di DTSS-Win.

Non ancora riprodotti: i programmi senza `END` (DTSS-Win stampa dieci `ILLEGAL NUMBER`, il runner un solo
messaggio più `NO END INSTRUCTION`: non si sa cosa segua il testo nella memoria di DTSS-Win) .

### Un altro oggetto del compilatore

`--compiler` carica un altro file `.TRU`. Il programma però assume la disposizione di memoria di
questo compilatore (ingresso a `0o20001`, sorgente a `0o6000`, uscita `top` a `0o17777`, SPB
dell'esecutivo) e i simboli di `BASICCOMPILER.sym`, che sono indirizzi del listato: con un oggetto
diverso servono una tabella `--symbols` adatta e le stesse convenzioni, altrimenti i risultati non sono
affidabili. Il file indicato deve esistere, altrimenti il programma si ferma con un messaggio.

## Limiti e timeout

Ogni programma ha tre limiti; se ne supera uno, lo stato è `TIMEOUT`, il testo prodotto fin lì viene
mostrato e il batch passa al programma successivo.

- **Istruzioni** (`--maxsteps`): protegge dai cicli senza fine.
- **Tempo reale** (`--timeout`): l'emulatore fa circa 200 000 istruzioni al secondo, quindi un
  programma pesante può raggiungere questo limite prima di quello simulato.
- **Output** (`--outmax`): protegge dai `PRINT` in ciclo.

Il compilatore ha anche un suo limite di 64 secondi simulati (`PROGRAM OVER TIME LIMIT`), che però
scatta solo dove la sua routine di controllo viene chiamata. L'orologio simulato (circa 84 000
istruzioni al secondo, un tick ogni sesto di secondo) è una stima.

## Come si comporta con il sorgente

- Le **lettere minuscole** vengono cancellate come gli spazi, come fa DTSS-Win: `10 print 1+12` è letto
  come riga `101` con testo `+12` e dà `ILLEGAL INSTRUCTION IN 101`. Scrivere i programmi in maiuscolo.
- Il programma si chiude con `END`. Il runner invia al compilatore il segno di fine testo, quindi senza
  `END` si ottiene `NO END INSTRUCTION`. DTSS-Win invece non lo invia e stampa `ILLEGAL NUMBER` dieci
  volte: qui il comportamento è diverso.
- I messaggi di errore di compilazione sono identici a quelli dei log di DTSS-Win, compresa la
  spaziatura e l'a capo dei messaggi lunghi (`ILLEGAL  NUMBER      IN` / `101`).
- Al massimo 10 messaggi di compilazione; se ce ne sono, il programma non parte.

## Cosa non c'è (ancora)

- I comandi del time-sharing oltre quelli elencati (`CATALOG`, `UNSAVE`, `LENGTH`, ...).
- Il disco è simulato in memoria: i programmi a più record su disco non sono stati provati.
- I flag nei bit 0-4 della parola 0o211 della trappola e le interruzioni API non sono emulati.
- Il tempo `TIME n SECS.` finale dipende dall'orologio stimato e può differire da DTSS-Win per i
  programmi lunghi.

## Dove sono i file

| File | Contenuto |
|---|---|
| `tools/emulators/ge235/run_basic.py` | il programma |
| `tools/emulators/ge235/emu235.py` | emulatore GE-235 + AAU (ipotesi A1-A8 nell'intestazione) |
| `tools/emulators/ge235/numfmt.py`, `funcs235.py` | prove su singole routine (formato numeri, funzioni) |
| `tools/gecos/README_GE235_tools.md` | note tecniche e storia dei risultati |
| `data/sources/dartmouth/BASICCOMPILER.TRU` | l'oggetto del compilatore |

Aggiornamento 2026-12-30: con --dtss-win il `?` di INPUT resta sulla riga dell'etichetta del PRINT precedente; somme e differenze vicine a 2^30 troncano la parola alta come DTSS-Win. Risultati minuscoli di EXP e divisione: ancora non modellati (vedi docs/systems/ge235.md).
