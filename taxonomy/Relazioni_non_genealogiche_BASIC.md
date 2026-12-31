# Relazioni non genealogiche tra dialetti BASIC

Spostate fuori da `Albero_BASIC_definitivo.md` il 27/11/2026: l'albero contiene solo relazioni di ascendenza/discendenza. Qui restano, con il loro stato, perché potranno servire al database come relazioni di altro tipo. Stato: ✔ dichiarato da una fonte letta · ? dubbio o fonte indiretta.

## 1. Conformità a standard
- TI BASIC ↔ Minimal BASIC (ECMA-55/ANSI X3.60) ✔
- Sinclair 4K BASIC ↔ Minimal BASIC (conformità incompleta) ✔
- True BASIC ↔ Full BASIC (ANSI X3.113) ✔
- Decimal BASIC, Bas (interprete Unix) ↔ standard ANSI/ISO · (non verificati)

## 2. Influenze di sintassi o progetto
- Dartmouth BASIC → HP Time-Shared BASIC ✔ (da riesaminare: se una fonte lo dà come «basato su», diventa discendenza)
- HP Time-Shared BASIC → stringhe/sottostringhe in Apple Integer BASIC e Atari BASIC; Wikipedia: sottostringhe usate poi anche in Atari e Sinclair BASIC ✔
- HP BASIC → Apple Integer BASIC ✔ ?
- Data General Business Basic → Atari BASIC (infobox «Influenced»; SMI: «based on the concepts and syntax») ✔
- DEC BASIC-PLUS → Microsoft BASIC (Wikipedia BASIC-PLUS: «patterned very closely on BASIC-PLUS»; la voce non cita l'Altair BASIC né codice ereditato; decisione dell'utente 27/11/2026: solo forte influenza, non discendenza) ✔
- Microsoft BASIC → DAI BASIC (forte influenza Microsoft, scritto da DAI) ✔
- Microsoft BASIC → Sord BASIC-F ?
- Dartmouth BASIC → Heathkit Benton Harbor BASIC («ispirato a Dartmouth») ✔
- North Star BASIC → Megabasic e S.A.I.L.B.O.A.T. (infobox Wikipedia «Influenced»; non dichiarati come derivati) ✔?
- HP 9830 → Tektronix 4050 (guida di conversione, influenza non dimostrata) ?
- TI Extended BASIC ↔ Tomy BASIC: somiglianza di token, sintassi e uso della memoria (la derivazione è un'ipotesi, nell'albero con «?») ✔?

## 3. Compatibilità
- BBC BASIC ↔ Microsoft BASIC (compatibilità voluta per la BBC) ✔
- Colour Genie BASIC ↔ TRS-80 Level II («compatibile») ✔
- VTech Laser 128 BASIC ↔ Applesoft ✔
- Pravetz 8D ↔ Oric Atmos (hardware e software compatibili) ✔
- VicTree (VIC-20/C64) ↔ BASIC 4.0 (ne supporta i comandi, ma non tokenizzati come sul vero BASIC 4.0) ✔
- Commander X16 BASIC ↔ Commodore BASIC V2 (compatibilità 100%) ✔
- Compucolor BASIC 8001 «clone di Microsoft BASIC» (derivazione non dimostrata, nell'albero con «?») ✔
- EhBASIC ↔ Microsoft 6502: forum PAL6502 (Hans Otten) dice «disassemblato ed esteso», la pagina di Davison non lo dichiara; se confermato diventa discendenza (nodo nell'albero con riserva 8) ?
- SuperCharger Disk Extended BASIC ↔ SuperCharger vwBASIC (si dichiara compatibile) ?
- VTech Laser 500/700 definiti «cloni MSX» da Wikipedia (non confermato) ?
- Casio PB-1000 / PB-2000C ↔ Casio FX-850P / FX-880P / VX-4: stessa famiglia «JIS Standard BASIC by Casio» (casioutil), direzione di derivazione ignota ?
- Casio FX-700P / PB-100 ↔ Casio FX-730P: i programmi della famiglia PB-100 si possono in genere usare sull'FX-730P (manuale FX-730P, sez. 4-8, solo da un riassunto): compatibilità di programmi, non discendenza dichiarata ?
- Dartmouth BASIC 6ª edizione → ICL 2903 NSP BASIC; Minimal BASIC (ANSI) → ICL 2903 NSP BASIC: influenze dichiarate nella prefazione del manuale utente (1978) e in una sintesi ICL, conformità non dichiarata ?
- Cloni dello ZX80 (riserva 27, non sono nodi): MicroAce (CompShop, 1980; ROM copia di quella dello ZX80 con i bit scambiati, licenza dopo la causa Sinclair) ✔ Wikipedia · NE-Z80 (Nova Eletrônica, Brasile, 1981), TK80 e TK82 (Microdigital, Brasile, 1981): «4K Sinclair BASIC», compatibili con lo ZX80 per Wikipedia; ROM identica allo ZX80 non controllata ?

## 4. Stesso hardware o OEM
- Video Genie I/II ↔ TRS-80 (cloni hardware) ✔
- VTech Laser/VZ 200 ↔ TRS-80 ✔
- VTech Laser 128 ↔ Apple II (clone hardware) ✔
- Dragon 32/64 ↔ TRS-80 Color Computer ?
- Olivetti Prodest PC 1 (x86, NEC V40) · Prodest PC 128 = Thomson MO6 · Prodest PC 128 S = Acorn Master Compact ✔?
- Tangerine: MicroTAN BASIC (1980) ↔ Oric-1 (stesso produttore; parentela del BASIC non documentata) ✔?
- COMIX-35 ↔ COMX-35 (clone open source con SRAM; nessun BASIC proprio: nessun nodo) ✔
- Scheda 80 colonne del COMX-35 (ROM v1.0 e v1.1, stesso codice, cambia il generatore di caratteri) ↔ COMX BASIC V1.00 e COMX DOS: stesso hardware e compatibilità; sostituisce ingresso e uscita dei caratteri con due hook (80x24, minuscole, inverso) e ha un modo di digitazione di parole chiave (CNTL-F) non descritto dal manuale; non aggiunge istruzioni, quindi nessun nodo; anno non verificato ✔
- Superboard (COMX-35) contiene F&M BASIC V2.00 invariato (errori 146 e 160 nel manuale: non è un nuovo dialetto di F&M), il supporto COMX DOS e la ROM della scatola di espansione (CARD al posto di POUT) ✔
- Scatola di espansione del COMX-35 (ROM $E800–$EFFF, CARD Sn/Tm/Pm/Bm; nessun nodo) ↔ Superboard: stesso hardware di famiglia (scheda in slot 4, id 33) ✔
- F&M BASIC V3.10 e V3.20 (EPROM della scatola di espansione del COMX-35, nessun nodo) ↔ banco della scatola del Superboard (sb.e000.bin, banner «F&M SCREEN EDITOR V2.00»): 672 byte identici agli stessi indirizzi, l'editor di schermo; inferito da confronto di byte e disassemblaggio, provato su Emma 02 solo con la 3.20 ✔
- F&M BASIC V2.00 mantiene i valori dei token di COMX BASIC (128–240) (già espresso dall'arco di discendenza) ✔
- Elf2K, Pico/Elf, SBC1802, Membership Card: Rc/BASIC, RCA BASIC3 V1.1 e un Tiny BASIC sulle stesse schede (relazione registrata tra Rc/BASIC e RCA BASIC3) ✔
- BASICODE è già nel perimetro come standard (famiglia 16); il file Basicode v8.comx non aggiunge nodi né relazioni finché non è analizzato ?
- Card BASIC ↔ Telebasic rev. 1, compilatore Dartmouth di febbraio 1965 (stessa macchina GE-235 e stessa tabella di traduzione dei caratteri s2; il compilatore delle schede non è stato letto) ?
- Fuori perimetro: DTSS-Win (simulatore di Kurtz, 2003–2007) e l'Executive del D-30 (firmware imitato dalla shell di DTSS-Win) non sono dialetti BASIC: restano fuori dall'albero e da queste relazioni; stanno nel database come firmware e fonti.

## 5. Affinità di genere
- Apple Business BASIC ↔ categoria «Business BASIC»: Wikipedia lo include nel gruppo, ma non lo deriva da Basic/Four o Data General (condivide con l'Applesoft solo convenzioni di editing) ✔
- AlphaBasic, BASIS BBx, Rexon, ProvideX, Thoroughbred ↔ categoria Business BASIC ✔

## 6. Omonimie (nessun legame)
- Enhanced 6800 Tiny BASIC (Robert Hudson) ↔ Hudson Soft ✔
- Laser BASIC (Oasis Software, Spectrum/CPC/C64) ↔ computer VTech Laser ✔
- Game BASIC (estensione C64 in petcat) ↔ Game BASIC di Wozniak (bozza su carta) ✔
- Drago BASIC v2.2 (estensione C64) ↔ Dragon BASIC (Dragon 32) ✔
- Megabasic (discendente di North Star) ↔ YS MegaBasic (Spectrum) ✔
