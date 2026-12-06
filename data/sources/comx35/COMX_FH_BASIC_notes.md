# F&M BASIC V2.00 per COMX-35 (FMBasicManual.pdf, 4 pagine, olandese)
Letto per intero il 2026-12-04 sulle immagini delle pagine (scansione senza testo). Tutto sotto è MANUAL salvo dove indicato.

## Che cos'è
Un BASIC esteso che si carica da nastro e si avvia con `CALL(@5000)`; sullo schermo compare "F&M BASIC V2.00". Dopo RT/barra spaziatrice si riavvia con `CALL(@5000)`, e il programma BASIC già in memoria torna. Il manuale cita anche il programma TURBO (V1.00, V2.00, V3.00), il "TOS" (comandi `TOS PSAVE`, `TOS PLOAD`, `TOS DSAVE`, `TOS DLOAD`, `TOS NEW`) e la scheda F&M JOY-CARD. Il manuale dice che i programmi scritti con il BASIC COMX si caricano con BLOAD (compatibilità verso l'alto); un programma salvato con BSAVE contiene solo la parte BASIC, non F&M BASIC.

## Tabella dei token (LIJST 2, valori decimali)
Le parole del BASIC COMX V1.00 mantengono lo stesso valore (128 REM = $80, 129 CLS, ... 240 KEY = $F0): la tabella è quella del COMX, con parole nuove nei posti liberi. Parole nuove e valori: 1 TEXT, 2 AUTO, 3 POINT, 5 QUIT, 7 TOS, 8 MON, 9 CARD, 10 PTEST, 11 P-OFF, 12 P-ON, 13 PLIST, 14 CLIST, 15 PT-ON, 16 PC-ON, 17 SET, 19 TYP, 20 DUMP, 21 CHAR, 23 ALPHA, 25 JOY1, 26 JOY2, 27 J-ON, 28 F-ON, 29 F-OFF, 30 BLOAD, 31 BSAVE, 32 P-SCR, 33 CDUMP, 34 DEL; 64-67 DOS CAT/SAVE/LOAD/RUN; 68-72 TOS PSAVE/PLOAD/DSAVE/DLOAD/NEW. Il valore 172 è DOS, 173 manca (POUT del COMX V1.00 al posto del quale c'è CARD con valore 9: INFERRED). Nella lista mancano POUT (173) e TOUT (180) del COMX V1.00, presenti nella ROM; FORMAT (179) c'è. Alcune righe della lista sono poco leggibili. Da confrontare con la tabella ROM $1100-$132F per vedere cosa cambia davvero (oltre a POUT e TOUT, che mancano, le altre parole del COMX sono tutte presenti: INFERRED dal confronto visivo).

## Parole nuove descritte
| Parola | Forma | Effetto |
|---|---|---|
| AUTO | `AUTO`, `AUTO X`, `AUTO X,Y` | numerazione automatica delle righe; senza numeri parte da 10 con passo 10; X = prima riga, Y = passo; ESC ferma |
| EDIT | `EDIT X` | cambia il comando COMX: mostra la riga X e mette il cursore sulla prima cifra, la riga si corregge con joystick e tasti CTRL; CR la rimette in memoria |
| POINT | `POINT (X,Y)` | funzione: codice ASCII del carattere alla posizione X,Y |
| QUIT | `QUIT` | esce da F&M BASIC |
| ALPHA | `ALPHA X$` / `ALPHA X$/Y$,Z$` | mette X$ in ordine alfabetico e riordina insieme anche Y$ e Z$ |
| BSAVE / BLOAD | `BSAVE`, `BLOAD` | come PSAVE/PLOAD ma solo la parte BASIC |
| DEL | `DEL X` / `DEL X,Y` | cancella le righe da X a Y; solo X = da X in poi; errore 83/84 |
| TEXT | `TEXT (X)` | rende uguali i colori di ingresso e uscita (X = 1..8: normale, verde, blu, azzurro, rosso, giallo, rosa, bianco) |
| CHAR | `CHAR (X)` | X = 1 normale, 2 minuscole con SHIFT, 3 maiuscole con SHIFT; accetta maiuscole e minuscole nei comandi |
| LIST | (cambiato) | si ferma e riparte con la barra spaziatrice |
| SET | `SET (X)` | porta il puntatore DATA al dato numero X |
| TYP | `TYP` | funzione: tipo del prossimo DATA, 1 numero, 2 stringa, 3 nessun dato |
| F-OFF / F-ON | | disattiva/attiva i tasti funzione sotto CTRL |
| MON, CARD | | richiama il monitor; CARD (sostituisce POUT) |
| Stampante | P-ON, P-OFF, PT-ON, PC-ON, PTEST, PLIST X,Y, DUMP X,Y, CLIST, CDUMP, P-SCR(X) | per chi ha la stampante (PC-ON, CLIST, P-SCR, CDUMP solo termica) |
| Joystick | J-ON, JOY1, JOY2 | valori 1 (su) 2 (giù) 4 (sinistra) 8 (destra) più diagonali 5, 6, 9, 10; pulsante 16, somma con la direzione |

## Editor e tasti
Cursore a trattino che si sposta con il joystick, cambia colore sopra una lettera. CTRL: C ignora la riga, D cancella un carattere, I inserisce, R ripete l'ultimo comando senza numero di riga, T pulisce lo schermo, W cancella dal cursore. Gli altri CTRL A..Z sono tasti funzione (LIJST 1: A AUTO, B RENUMBER, E EDIT, F FORMAT, G GOTO, H INPUT, J J-ON, K KEY, L LIST, M MUSIC, N NOISE, O CPOS, P PRINT, Q QUIT, S SCREEN, U RUN, V VOLUME, X BLOAD, Y COLOR, Z BSAVE) e si cambiano con POKE (@44A1,n) ecc. (A = @44A1, B = @44A2...).

## Messaggi di errore nuovi
73 un argomento per TEXT; 74 due per POINT; 75 due per DUMP; 76 uno per CHAR; 77 uso errato di ALPHA; 78 numero di riga dimenticato nei comandi di edit; 79 TOS non presente; 80 il comando TOS non esiste; 81 un argomento per P-SCR; 82 poca memoria per P-SCR; 83 uno o due argomenti per DEL; 84 il primo argomento di DEL deve essere minore dell'ultimo.

## Conseguenze per il database
- Va modellato come **dialetto nuovo derivato** (layer `FH_BASIC_V200` sopra COMX35_V100, con propria tabella di token e propri errori 73-84), non come semplice layer di macchina: è software caricato in RAM che sostituisce parti dell'interprete.
- Il manuale dice che CHAR e il suo valore 21 esistono: il COMX V1.00 non aveva CHAR (dubbio sul `$D1` della lista Superboard): qui compare davvero come parola con valore 21 ($15), non come $D1.
- Non si sa a che macchina/ROM corrisponde V2.00 e se esiste un file immagine: da chiedere all'utente. Dubbi: valori in LIJST 2 poco leggibili in alcune righe (173, 187-191, 198-211); per fonte migliore servirebbe il file del programma.
- Da proporre a Tassonomia: nodo per F&M BASIC V2.00 (figlio di COMX BASIC V1.00, produttore F&M, fonte: questo manuale).
