# Albero genealogico del BASIC — versione definitiva (famiglie)

Perimetro: tutti i dialetti dei 14 file, non solo gli 8 bit. Tronco: Dartmouth BASIC fino alla 4ª edizione.

## Come leggere
Livelli: **D** dialetto · **v** versione/revisione ROM · **x** estensione, compilatore o strumento · **S** standard · **M** macchina (solo come nota).
Legami: `→` discendenza (codice ereditato, porting, riscrittura dello stesso codice, adattamento su licenza, successione di versioni); `←` lo stesso legame letto dal discendente. **L'albero contiene solo relazioni di ascendenza/discendenza.** Influenze di sintassi o progetto, conformità a standard, compatibilità, stesso hardware/OEM, omonimie e affinità di genere sono nel file separato `Relazioni_non_genealogiche_BASIC.md`.
Produttori e sviluppatori: vedi la tabella `Nodi_BASIC_con_produttore.csv` (colonne Produttore/Sviluppatore, con stato di verifica per riga). Questa revisione (27/11/2026) riallinea l'albero a quella tabella.
Stato: **✔** verificato sul web (fonti secondarie: Wikipedia, pagetable.com, repository ufficiali, cpcwiki, AtariAge; nessun manuale primario) · **·** presente nei file di Gemini, non verificato · **?** dubbio aperto.
Criterio di inclusione (deciso dall'utente il 28/11/2026): entrano solo le versioni che testimoniano una reale evoluzione del dialetto BASIC. Restano fuori le varianti «homemade» di pochi byte scritte solo per adattare l'interprete a implementazioni moderne dell'hardware.

## Esclusi per tua decisione
TI-BASIC delle calcolatrici (TI-81 … TI-84 Plus CE, Axe Parser, TI-89/92/Voyage 200, TI-Nspire) · COMAL · antenati di Dartmouth (DARSIMCO, DOPE, FORTRAN II, ALGOL 58/60, SCALP) · calcolatrici HP a notazione RPN (nessuna relazione col BASIC).
Tutto il resto dei file è collocato sotto; i nodi con riserva sono in fondo.

---
## 0. TRONCO — Dartmouth BASIC
- 1ª ed. (mag. 1964) ✔ → 2ª ed. (ott. 1964) ✔ → **Telebasic rev. 1** (compilatore di febbraio 1965, nome dall'intestazione del listato; v, da listato e oggetto del compilatore GE-235 di DTSS-Win; ha INPUT, GOSUB annidati e base negativa, non ha RESTORE, MAT, SGN; collocazione dedotta, riserva 21) → 3ª ed. (1966) ✔ → 4ª ed. (gen. 1968) ✔ *(già nel database)*; Card BASIC ✔ x (autori Kemeny e Kurtz, 1 ottobre 1964, dal database)

## 1. Famiglia Dartmouth (prosecuzione)
- 5ª ed. (1970) ✔ → 6ª ed. (1971) ✔ → 7ª ed. (1979; una nota precedente della tabella diceva 1980: anno da verificare) ✔
- SBASIC (Garland, 1975–76, precompilatore sulla 6ª) ✔ x → standard ANSI (famiglia 4)
- True BASIC (da 7ª ed.; Kemeny e Kurtz, 1983–85) ✔ D

## 2. Famiglia time-sharing e minicomputer
- GE Time-Sharing BASIC / Mark I (1965+; sistema sviluppato a Dartmouth, venduto da GE dal 1965 su GE-265) ✔ ← Dartmouth (famiglia 0) · Honeywell DTSS/GCOS BASIC → DPS 6 BASIC · · Burroughs MCP BASIC · · Wang 700 → Wang BASIC 2200 (1973) → Wang BASIC-2 (1976) · · Thoroughbred BASIC (Scientific Management Corporation → Concept Omega → Thoroughbred Software International; Thoroughbred/OS 1983) ✔ / RM/BASIC ·
- **DEC**: PDP-8 TSS/8 BASIC (BASIC-8, 1968; «molto vicino al Dartmouth BASIC originale») ✔ → **BASIC-PLUS** (EGH Inc.: Tim Hart, Tom Evans, Tom Griffiths, per DEC; consegnato nel gennaio 1971, con RSTS-11 nel 1971; basato su BASIC-8 di TSS/8, con aggiunte da JOSS e in parte da FOCAL) ✔ → **BASIC-PLUS-2** (riscrittura di EGH come compilatore, RSTS/E e RSX-11; 1976 ·) ✔ → **VAX BASIC** (port di BASIC-PLUS-2 su VAX-11; 1979 ·) ✔ → DEC BASIC/Compaq BASIC/HP BASIC/VSI BASIC for OpenVMS ✔ ; Wikipedia: «Microsoft BASIC was patterned very closely on BASIC-PLUS» — non cita l'Altair BASIC e non parla di codice ereditato: decisione dell'utente: solo forte influenza, nel file delle relazioni non genealogiche
- **BASIC-11** (DEC, set. 1976, PDP-11: RSX-11, RT-11, TSX) ✔ — la pagina non cita Microsoft; la dicitura "Microsoft BASIC-11" dei file 05/14 non è sostenuta e sparisce dal ramo Microsoft.

## 3. Famiglia HP
- **HP Time-Shared BASIC** (HP 2000, 1968; Mike Green; versioni 2000A–F) ✔
- Desktop HP: HP 9830A (1972, primo computer da tavolo HP con BASIC) ✔ → 9835/9845 → **Rocky Mountain BASIC / HP BASIC** (BASIC/WS, BASIC/UX) ✔ (pagina storica sul 9845: già il primo BASIC HP per la serie 2100 conteneva molte estensioni poi tipiche di RMB; Wikipedia: i 9835/9845 eseguivano RMB) ; **HP Series 80** («Technical BASIC», HP-85/87, divisione Corvallis, HP-85 gennaio 1980; autori non nominati) ✔: Wikipedia lo dice nato dalla serie 9800; BASIC del 9830 «abbastanza vicino» a quello dell'HP-85 e molto diverso dall'RMB del serie 9000 (testimonianza di forum) ? — parentela 9830 → RMB e 9830 → Series 80 con grado diverso ; BT-Basic (HP/Agilent/Keysight) ·
- **HP portatili con BASIC** (non sono calcolatrici RPN, quindi fuori dall'esclusione): **HP-75C/D** (Personal Computer Division, 1982–1986, CPU Capricorn come l'HP-85, 16 KB di RAM utente; BASIC con editor, file su schede magnetiche e HP-IL; nome e autori del BASIC non dichiarati) ✔ — parentela con **HP Series 80**: «versione ridotta dell'HP-85, dialetto simile alla serie 80» solo da un post di forum hpmuseum ?; Wikipedia non dichiara derivazioni · ; **HP-71B** (1984–1989, CPU Saturn, BASIC con aritmetica IEEE 854; il forum lo dice successore di fatto del 75 sul piano commerciale, nessuna derivazione del BASIC dichiarata) ✔ nodo indipendente · 
- HP Tiny BASIC (terminali 2640/2645, 1976, indipendente) · (non ritrovato nelle fonti di questo giro; CSV: da verificare) → famiglia 5
- HP 2647 BASIC (2647A, 1978): "essenzialmente Microsoft BASIC con comandi di plotting del 9830"; uno dei primi grandi contratti Microsoft con un produttore di primo piano ✔ → famiglia 6a

## 4. Famiglia ANSI / ECMA
- Minimal BASIC: ECMA-55 (14 dic. 1977) → ANSI X3.60-1978 → ISO 6373:1984 S
- Full BASIC: ECMA-116 (giu. 1986) → ANSI X3.113-1987 (+1989A) → ISO/IEC 10279:1991 (+1993A) S

## 5. Famiglia Tiny BASIC
Design Note (D. Allison, 1975) S
- **8080**: Tiny BASIC Extended/TBX · Denver Tiny BASIC · MINOL (Eric T. Mueller) · LLL BASIC · (tutti 1976) ✔
- **Palo Alto Tiny BASIC/PATB** (Li-Chen Wang, 1976) ✔ →
  - **Level I BASIC** (TRS-80, 1977; Leininger, French, Lien) ✔ → **Galaksija BASIC** (1983, V. Antonić): in parte basato sul codice del Level I, che l'autore credeva Microsoft ✔ *(l'infobox di Wikipedia dice "Microsoft BASIC", il testo no: seguo il testo; sposto da Microsoft a qui)*
  - Cromemco 3K Control BASIC · (esiste, ROM della Model SCC; derivazione da PATB non ritrovata: declassato) · Sharp PC-1211 BASIC (marzo 1980) · (idem: derivazione da Tiny BASIC non ritrovata; CSV: sviluppatore non indicato) (PC-1250/1251, PC-1500 ·) · **Bally BASIC / Astro BASIC** (Jamie Fenton, Astrocade; PATB ampliato) ✔: un solo dialetto, due versioni — Bally BASIC (1978) e Astro BASIC (seconda cartuccia, con interfaccia cassetta a 2000 baud, comandi musicali in più, senza il comando `$` per la virgola mobile; tre ROM leggermente diverse) ✔ v ; estensioni RAM (Blue Ram BASIC ecc., sempre di Fenton) x · Tiny Basic su micro:bit ✔
- **SC/MP**: NIBL (1976; Alexander e Leininger) ✔ → 6502 Tiny BASIC (2023) ✔
- **6800**: 6800 Tiny BASIC (Pittman, 1976) ✔ → Enhanced 6800 TB (Robert Hudson, 1980) ✔ · MICRO BASIC 1.3 (Robert H. Uiterwyk, SWTPC, giugno 1976; BCD, 4K poi 8K) ✔
- **68000**: TBI68K (Brandly, 1985) ✔ → Arduino BASIC ✔ → TinyBasic Plus ✔ · Half-Byte Tiny Basic · (CSV: da verificare)
- **1802**: 1802 Tiny BASIC (Pittman, 1976) → RCA VIP/VP-700 TB (scheda a 39 $, Wikipedia COSMAC VIP; 1977–78) ✔ ; *ordine 6800/1802 contestato*: retrotechnology.com dice che Pittman scrisse il Tiny BASIC «first for the RCA COSMAC 1802, then other processors», la pagina Wikipedia su Pittman parla della versione 6800 senza citare l'1802 ? → TMSI TB (monitor IDIOT/4) ✔ → varianti Elf/Membership Card · (ramo 1802 "Super BASIC": famiglia 16)
- Altro: XYBASIC (1977; Stephen A. Ness) ✔ · Return of Tiny BASIC (2006) ✔
- SCELBAL (1976, 8008/8080; Mark Arnold, manuale con Nat Wadsworth, SCELBI): non Tiny BASIC ✔ → famiglia 13

## 6. Famiglia Microsoft
Radice: **Altair BASIC** 4K/8K/Extended/Disk (1975, 8080) ✔ → **BASIC-80** ✔

### 6a. Ramo 8080/Z80 e CP/M
- BASIC-80 / **MBASIC** (v4.51, 5.0, 5.21, 5.29) ✔ · Extended BASIC-80 · BASCOM (compilatore) x · MBASIC per Apple II (SoftCard) ✔ · MBASIC per Sharp ·
- NCR Basic Plus 6 (1977) ✔ · HP 2647 BASIC (Microsoft per HP, 1978) ✔ · **Philips P2000** (marzo 1980): una delle cartucce conteneva Microsoft BASIC ✔ *(spostato qui dalla famiglia 13)*
- **TRS-80 Level II** (1978, sviluppato da Microsoft, ~12 KB ROM) ✔ → Model III BASIC (1980) · Model 4 BASIC (1983) · (Level I non è MS ✔)
  - **Colour Genie BASIC** (EACA EG2000, 1982): Level II BASIC con grafica e suono EACA: derivazione dal Level II non dimostrata (le fonti dicono solo «compatibile») ? ; Genie DOS / NEWDOS-80 derivati = sistemi a disco, x (non dialetti)
- **Compucolor BASIC 8001** (Intecolor 8001 → Compucolor 8001 dic. 1976 → Compucolor II; Intelligent Systems Corp. / Compucolor Corp.): «clone di Microsoft BASIC per 8080» (Wikipedia): derivazione dal codice Microsoft non dimostrata ?; una testimonianza riportata da oldcomputers.net cita codice sorgente Microsoft ottenuto «per essere in regola» (frase parziale) ? — **spostato qui dalla famiglia 16**
- Nascom ROM BASIC (1978–79) · · Exidy Sorcerer Standard BASIC (1978) ·
- **Aquarius**: BASIC in ROM = Microsoft BASIC ridotto; Extended Microsoft BASIC su cartuccia ✔ · **USB BASIC / MX BASIC** = ROM moderne dell'espansione Micro Expander/MX (Abbott 2016; MX BASIC 2.0 ago. 2023) ✔ → sono **x**, non dialetti d'epoca
- **MSX**: Spectravideo Extended BASIC/SV BASIC (1983; SV-318/328: «versione di Microsoft Extended BASIC», Wikipedia) ✔ → **MSX BASIC** = versione estesa di MBASIC 4.5 ✔: 1.0 (1983) · 2.0 (1985) · 2.1 (1986) · 3.0 (1988) · 4.0 (1990) · 4.1 (1991) · ; x: Disk-BASIC, Kanji-BASIC, MSX-Audio/Music · MSX-BASIC kun ? (nessun riscontro)
- **NEC**: N-BASIC (PC-8001, 1979) = variante di Microsoft Disk BASIC 4.51, sviluppata a Seattle per NEC ✔ → N80-BASIC (mkII) → N80SR (mkIISR) ✔ ; N60/N66 (PC-6001/6601) · e N88 (PC-8801/9801) come "NEC/Microsoft" ✔ ; N82-BASIC (PC-8201) ·
- Epson BASIC (HX-20/HC-20, luglio 1982; Hitachi 6301, famiglia 6800): «Microsoft's extended BASIC» (sito Epson) / «extended version of Microsoft BASIC» (manuale) ✔ → sviluppatore Microsoft; il nucleo (BASIC-68/69?) non è dichiarato ? ; PX-8/PX-4 ·
- **Canon X-07** (1983, NSC800): Microsoft BASIC ✔ *(nuovo nodo)* ; Portatili 80C85: Kyotronic KC-85, NEC PC-8201, TRS-80 Model 100 ✔, Olivetti M10, Tandy 200
- **Olivetti M20 BASIC** (Z8001, sistema operativo PCOS; Microsoft BASIC 5.2) ✔ (fonte secondaria; manuale Olivetti «M20 – Linguaggio BASIC» disponibile su archive.org per la verifica primaria) · Olivetti M10 = BASIC Microsoft esteso ✔ · Zilog System 8000 BASIC ·
- **BASIC-Z8000** (Microsoft, 1980: «BASIC Interpreter for Z8000» nella cronologia ufficiale Microsoft) ✔ ; Olivetti M20 BASIC ne sarebbe l'implementazione ? (inferenza, non dimostrata) ; «Microsoft BASIC-8000»: nome non trovato, forse = BASIC di Xenix per 16 bit (annunciato nel 1980 per 8086, Z8000, 68000, PDP-11) ?
- **VTech Laser/VZ**: Laser 100/110: Microsoft BASIC leggermente modificato per evitare problemi di licenza ✔ (le fonti divergono: ROM del TRS-80 Model I per Wikipedia, ROM del CoCo per old-computers.com) ? ; Laser 200/210/310 = VZ200/VZ300 (Dick Smith, nov. 1983–89): Level II BASIC modificato, 16 KB di ROM, comandi aggiuntivi riscritti da VTech ✔ ; Laser 500/700/750 e Laser 50: origine non documentata → famiglia 16 ; Laser 128: vedi 6c ; Microsoft BASIC-8000 (Xenix/CP/M-8000) ? ; BASIC-Z8000 (1980) ?

### 6b. Ramo MS-DOS / 16 bit
- BASIC-86 (1979) ✔ → IBM Cassette/Disk BASIC/**BASICA**/Cartridge BASIC (1981) ✔ → **GW-BASIC** (1983) ✔ → QuickBASIC (1985) · → BASIC Compiler 6.0/PDS 7.x · → QBasic (1991) ·
- Microsoft BASIC per Macintosh (1984) ✔ · AmigaBASIC (1985) ✔
- MacBASIC (Apple, Donn Denman e altri, 1985): cancellato per l'accordo di licenza con Microsoft ✔ → vedi famiglia 7

### 6c. Ramo 6502
- **6502 BASIC** (porting del BASIC-80 8K, estate 1976, Microsoft; Marc McDonald e Ric Weiland secondo l'articolo Applesoft: la terna «Gates, Weiland, Davidoff» dei file non è confermata) ✔: la stessa sorgente (`m6502.asm`, v1.1) genera i target **KIM-1** (REALIO=1), **OSI**, **Commodore PET**, **Apple II** ✔ → KIM-1 BASIC (nastro, 9 cifre, 1977) ✔ è **un target**, non un figlio: stesso livello di OSI BASIC ✔
  - OSI BASIC 1.0 (Model 500, 1977; 6 cifre) ✔ · Superboard II · Challenger 1P · MicroTAN BASIC (Microtan 65, TANEX; 10K Microsoft Extended BASIC, 1980) ✔ · **Oric** (vedi sotto) · AIM-65 BASIC (Rockwell, 1978: «8K BASIC by Microsoft», manuale marzo 1979) ✔ / SYM-1 BASIC (Synertek, 1978; base Microsoft solo da repository msbasic) ✔?
- **Applesoft** I (1977) / II (1978) / ROM (II Plus, 1979) / IIe (1983) / IIc-Enhanced IIe (1984–85) / IIGS (1986) ✔ (Apple adattò il nucleo MS 6502: Marc McDonald e Ric Weiland per Microsoft, Wigginton per Apple ✔)
- **Commodore** ✔: 1.0 (PET 1977) → 2.0 (PET) → 4.0 (PET/CBM 1980) → 4+ (CBM-II 1982) · ; 2.0 (VIC-20/C64) → 2.1 (VIC-20) · → v **2.2** (C64GS, 1990 ✔: ROM unica BASIC+KERNAL 390852-01; è una revisione di V2, «1982» nei file è la data della ROM V2 originale 901226-01 ✔; la sigla «2.2» compare nella documentazione del C65 ?) ; 3.5 (C16/Plus 4, 1983) → **C364 / V364 «Voice 364»** (prototipo di punta della serie 264, presentato nel 1984 e cancellato; Commodore ✔): ROM di sintesi vocale da 16 KB (`spk3cc4.bin`, banco 3 LOW, accanto alla ROM BASIC `318006-01`) con il chip Toshiba T6721A, quasi identico al Magic Voice del C64, più tastierino numerico ✔ ; comandi BASIC aggiunti **SAY** (anche per numero di parola), **RATE**, **VOC** (indirizzo dei dati vocali) e la variabile riservata **RDY** (stato del parlato) ✔ ; le parole extra in fondo alla ROM vocale includono nomi di funzione del BASIC 3.5 ✔ ; la ROM BASIC del 364 è identica a quella del Plus/4? non verificato ? → 3.6 (Commodore LCD, prototipo) → 7.0 (C128, 1985) ✔ ; 7.80 ? ; 10.0 (C65, prototipo; KERNAL e BASIC 10 di Fred Bowen) ✔ → BASIC 65 (MEGA65; versione migliorata di BASIC 10, MEGA Museum e comunità) ✔ · ; x: Super Expander (VIC-1211; Commodore, 1981) ✔, **S.A.M. — Software Automatic Mouth** (Mark Barton, Don't Ask Software; sintesi vocale software, 1982 su Apple II/Atari, versione C64 annunciata nel novembre 1983 da COMPUTE! n. 42; aggiunge comandi BASIC SAY, PITCH, SPEED, LIGHT secondo la scheda della conversione per Plus/4; Wikipedia lo classifica come programma di sintesi vocale) ✔ x *(promosso: prima escluso per errore)*, **Basotter** (Commodore, tool su disco per C64 e plotter 1520; recensione su MCmicrocomputer n. 37, gennaio 1985; prezzo 75.000 lire; versioni con parole chiave inglesi o italiane, commutabili con ITALIANO/ENGLISH): estensione del BASIC V2 con IF…THEN…ELSE strutturato, CGOTO/CGOSUB (calcolati), lettura di joystick e paddle, conversioni decimale/esadecimale, CPOKE a 16 bit, comandi disco e comandi del plotter (PENNA, LINEA, ARCO, SECTOR…); autore Giorgio Chiozzi (RetroMagazine n. 11, lettera sul Dump Club 64: «programma per espandere i comandi del BASIC C64 e gestire il plotter 1520») ✔ x, Programmer's Aid (VIC-1212, non 1213: correzione; Commodore, 1982), Simons' BASIC (+Extension), Super Expander 64, BASOTTER ·, BASIC 8.0 (Walrusoft; estensione di BASIC 7.0 per la grafica a 80 colonne del C128) ✔ ; **BASIC 7.80** (Robert Willie «Hydrophilic», non Commodore): BASIC 7.0 «per 80 colonne/VDC», non aggiunge comandi ma estende i parametri di quelli esistenti (es. GRAPHIC 6,1 = 640×200 sul VDC) · (fonte: forum C128, moderatore; sito dell'autore non consultato) x ; VDC-BASIC (The8BitTheory, v2c; estensione «Basic v7» per registri e RAM del VDC) ✔ x — legame con 7.80 non dimostrato ; BASIC 8.0.1 / 8.0.2 (varianti di BASIC 8.0) · ; Control80 (Jon Mattson) ✔ x ; Wedge80 (2026) ✔ x ; BASIC 9.1 (C128, «misterioso», origine ignota) ? ; S.A.M. · ; SuperBASIC 64 (COMPUTE!, dic. 1983, M. C. Kees; 37 comandi con tecnica wedge, da digitare con MLX) ✔ x — nessun legame col SuperBASIC del QL
  - **MAX BASIC** (cartuccia MAX Machine/Ultimax/VC-10, 1982) = BASIC V2 completo ✔; **Mini BASIC I** = V2 ridotto ✔ → entrambi **x/v** di Commodore BASIC 2.0
  - catena 4.0 → 3.5 non confermata; 7.0 riprende i comandi strutturati della 3.5 ✔
  - **Estensioni del BASIC V2 (C64/VIC-20)** (x di Commodore BASIC 2.0; l'elenco dei nomi viene dal manuale di petcat, VICE cap. 16 ✔):
    - **Simons' BASIC** (David Simons, Commodore, 1983, 114 parole chiave ✔) → **Simons' BASIC Extension** (Simons, 1983; richiede la cartuccia) ✔ ; Simons' BASIC → **Tuned Simons' BASIC (TSB)** (Arndt Dettke, 1986, «estensione di Simons' BASIC», C64-Wiki; il «Arnd Menge» del file Gemini è errato) ✔
    - Super Expander (VIC-20, 1981 ✔) · **Super Expander 64** (cartuccia Commodore C64, 1983; C64-Wiki 1984; non è discendente del VIC-20 secondo Wikipedia) ✔ · VIC-20 Programmer's Aid (1982) ✔
    - **SuperBASIC 64** (Martin C. Kees, COMPUTE! n. 43, dicembre 1983, 37 comandi, ROM copiata in RAM) ✔ · **Graphics BASIC** (Ron Gilbert e Tom McFarlane 1983, HesWare 1984) ✔ · **UltraBASIC-64** e **Screen Graphics 64** (Roy Wainwright, Abacus Software; UltraBASIC-64 non è di COMPUTE!) ✔ · **Waterloo Structured BASIC** (cartuccia VIC-20/C64, Waterloo Computing Systems 1983; aggiunta al BASIC esistente) ✔ · **Laser BASIC** (Ocean, 1986; versione C64 su cassetta) ✔ · Final Cartridge III (1987) · **VicTree** (Skyles Electric Works, cartuccia VIC-20/C64, 1983, 42 comandi tra cui quelli del BASIC 4.0) ✔ · **MetaBASIC 64** (Kevin Mykytyn, COMPUTE!'s Gazette, aprile 1985, 32 comandi di debug) ✔ e **MetaBASIC 128** (stessa serie; anno e autore ·) ✔
    - Estensioni presenti solo in petcat (nome e piattaforma ✔, autore/anno ·): AtBASIC, Kipper BASIC, Blarg, BASIC on Bails, Basex, Warsaw BASIC, WS BASIC, Drago BASIC v2.2, Eve BASIC, Expanded BASIC (C64 e VIC-20), Game BASIC (omonimo di Wozniak), BASIC Lightning, Magic BASIC, Pegasus BASIC v4.0, REU-BASIC, Speech BASIC v2.7, Super BASIC, Supergrafik 64, Super Expander Chip, The Tool 64, Xbasic, Easy BASIC, Mighty BASIC e Turtle BASIC (VIC-20, «di Craig Bruce»), estensioni 4.0 (C64/VIC-20), 5.0 (VIC-20) e 7.1 (C128)
    - Dal file Gemini senza verifica (non inseriti): rubrica «Power BASIC», Action Replay, Exbasic Level II ·
- **Laser 128** (VTech, clone Apple II, 1986): BASIC concesso in licenza da Microsoft ✔ → 6c (la compatibilità con l'Applesoft non è discendenza)
- **Atari Microsoft BASIC** I (1981, disco, 32 KB RAM) ✔ / II (1982, cartuccia 16 KB + 11 KB di estensione su disco) ✔
- Intellivision Keyboard Component BASIC (cartuccia «Microsoft BASIC», Wikipedia; test market 1980, uscita fine 1981) ✔ — ricompilabile dalla sorgente MS 6502 (msbasic)
- **Ramo Oric** (Tangerine → Oric Products International): Oric-1 BASIC v1.0 (Oric Extended BASIC; «Tangerine/Microsoft Extended Basic v1.0» per Wikipedia; Oric-1 presentato nel 1982, UK 1° sett. 1982) ✔ ← Microsoft 6502 (derivazione dichiarata solo da una rivista dell'epoca e dall'uovo di Pasqua «MICROSOFT!», Wikipedia non la afferma) ✔? → **Atmos BASIC v1.1** (Oric Atmos, 1984; correzioni e modifiche che rompono alcuni giochi; esistono più revisioni 1.1) ✔
  - Macchine derivate: **Pravetz 8D** (Bulgaria, 1985–91; ROM patchata per alfabeto latino e cirillico) ✔ · **Nova 64** (macchina jugoslava basata sull'Atmos; BASIC non descritto) ✔? · **Telestrat** (Eureka, fine 1986; «Hyper-BASIC», messaggi in francese; derivazione dal BASIC Atmos non dichiarata) ? · **Stratos/IQ164** (annunciato feb. 1985; BASIC non nominato) ? · Orix BASIC ch376 (moderno, basato sulla ROM 1.1; famiglia 17) x
  - Autore del BASIC: non nominato da nessuna fonte letta (Paul Kaufman è citato solo per il software della macchina) ·
- Tektronix 4050: → famiglia 16 (non Microsoft)

### 6d. Ramo 6800 e 6809
- BASIC-68 ✔: Altair 680 (1976; Ric Weiland) ✔ · SWTPC 8K (1977/78; l'edizione GRT 1978 è l'Altair 680 BASIC «implemented on the SWTP 6800» da Mark Chamberlin, Microsoft; fonte amatoriale) ✔? · Microcolor BASIC (MC-10/Alice, 1983) · — *Hitachi Basic Master e Canon CX-1 tolti da qui: nessuna fonte li lega a Microsoft; vedi famiglia 16*
- BASIC-69 ✔ → **Color BASIC** (CoCo, 1980) ✔ → Extended Color BASIC (1981) → Disk Extended (1982) → Super Extended (CoCo 3, 1986) ; Dragon BASIC (1982): derivazione da BASIC-69 non verificata ·
- Fujitsu F-BASIC V1–V3 (FM-8/FM-7) ·
- **Thomson BASIC 1.0** (1982; implementazione di Microsoft BASIC-69) ✔ (fonte singola) → MO5 (ROM ridotta 12 KB) ✔ → BASIC 128 (TO9/MO6) → BASIC 512 (TO8/TO9+, 1986) ✔

## 7. Famiglia Wozniak / Apple (non Microsoft)
- Game BASIC (Wozniak, 1975): solo una bozza su carta, mai implementata (conferma del committente) → **Apple I BASIC** (D, 1976, Apple, Steve Wozniak; noto semplicemente come «Apple I BASIC») ✔ — versioni dall'analisi della chat «Apple I» (27/11/2026; confronto byte per byte dei file, esito diretto; i comportamenti ricavati con un emulatore non indipendente restano INFERITI finché non controllati su POM1, MAME o Replica 1; dettagli in `PROJECT.md` (sezione «Apple I BASIC») e nella tabella dei token del database, `token` e vista `v_machine_token`):
  - **A, B** (1976) v ·: esistenza solo dalla testimonianza di W. Sander (apple1notes.com; Applefritter 22/05/2017): A senza INPUT, B con INPUT; nessuna copia nota
  - → **C** (1976, anno dedotto: precede il manuale di ottobre 1976) v ✔: copia esistente (disassemblato «01_a1_basic_c_incomplete»: «incomplete» solo perché manca PEEK/POKE, il disassemblato è completo); la copia differisce di 314 byte dall'immagine Pagetable (D + patch di Nelson) e di 263 byte da D; rispetto a D usa INP(…) al posto di PEEK, OUT v TO a al posto di POKE a,v, SIGN al posto di SGN; l'INPUT numerico è accettato ma blocca il programma; messaggi «NO END ERR» e «>256 ERR» in C, «END ERR» e «>255 ERR» da D in poi (LDY #$31 contro LDY #$34 a $E89E; INFERITO con emulatore non indipendente)
  - → **D** (entro ottobre 1976) v ✔: la versione del «Preliminary Apple BASIC Users Manual» (ottobre 1976), che la descrive senza la patch di Nelson (non coincide né con C, né con Huston, che ha ^ funzionante, né con la patch di Nelson: il manuale dice che HIMEM= e LOMEM= distruggono il programma); coincide con i disassemblati di Eric Smith e W. Gayler e con la «Basic D» di Sander
    - → **Huston** (fine 1977 / inizio 1978) v ✔: copia dai fratelli Huston, dipendenti Apple; è D più 69 byte: nuovo codice a $EEA6 per il token $20 (^), che rende funzionante l'operatore (in tutte le altre versioni è accettato ma blocca il programma), e sovrascrive parte dei gestori inutilizzati ($EE3F-$EE5D e $EEA7-$EECA: la virgola di PLOT, COLOR=, HLIN, la funzione COLOR); il programma di checksum a $0300-$035F non è nel file; chi abbia scritto la modifica non è dichiarato ?
    - → **Patch di Larry Nelson** (≈1980) **x** ✔ (byte) / attribuzione ?: variante di un privato, non di Apple (C. Howell, Applefritter 21/05/2017, deduzione dalle lettere di Nelson 1980-81); è D più 68 byte, HIMEM= e LOMEM= non cancellano più il programma; la patch sovrascrive, oltre alle tre zone sotto indicate, i gestori inutilizzati di OFF, VTAB, HLIN, VLIN e delle funzioni HIMEM, LOMEM e COLOR; diffusa su cassetta da Nelson → Breidenbach → M. Steil (pagetable.com/?p=32, 14/07/2008), che ne ricavò il «first confirmed perfect dump» di 4096 byte e la presentò come l'originale: il dump è esatto per il contenuto della cassetta di Nelson, ma la pagina non nomina né la versione (C o D) né una patch di Nelson: «D + 68 byte» è il nostro confronto con D e l'attribuzione a Nelson resta la deduzione di Howell. Livello **x** (modifica di terzi), non v, che resta per le versioni del produttore
  - *Correzione*: la versione «Pagetable» non è una C ma D + patch di Nelson (stesse tre zone $EE53-$EE62, $EEA6-$EEC7, $EF86-$EFB2 indicate da Howell). Nota di macchina, non di dialetto: Replica 1 di Vince Briel ed emulatore POM1 usano la stessa immagine con l'indirizzo del display spostato da $D0F2 a $D012 (2 byte: $E3D6, $E3DB); adattamento hardware, fuori dalla tassonomia per il criterio di inclusione (28/11/2026), come a1basic.s. Identità delle immagini (nota di fonte, non di dialetto): le immagini Briel (03), Pom1 (06) e a1basic.s (Jeff Tranter) sono identiche tra loro (0 byte di differenza) e coincidono con Pagetable a parte i 2 byte del display; a1basic.s cita Eric Smith nell'intestazione ma contiene la patch di Nelson e il display a $D012: non è la D di Smith
  - Apple I BASIC (D) → **Integer BASIC** (Apple II, 1977, Wozniak; il nome «Integer BASIC» diventa ufficiale solo con l'Apple II) ✔ → Integer BASIC su disco/RAM · ; Monitor, Mini-Assembler, SWEET16 x
- **Apple Business BASIC** (Apple III, 1981; Donn Denman, Apple Computer) ✔ → Apple III+ (1983) → **GS-BASIC** (Apple IIGS, port di Business BASIC; Pohlman/Arkley) ✔ — radice indipendente: nessuna fonte lo deriva dall'Applesoft (condivide solo convenzioni di editing) né dai Business BASIC dei minicomputer
- MacBASIC (1985; Denman, Hsiung, Kenyon, Stearns) ✔: cancellato per accordo con Microsoft ✔
- Applesoft: vedi 6c

## 8. Famiglia Shepardson / Atari (non Microsoft)
- **Atari BASIC** (SMI, 1979; Kathleen O'Brien e Paul Laughton) ← Cromemco 16K Structured BASIC ✔; Rev. A (1979), B (1982–83), C (1983) ✔ v
  - → BASIC A+ (OSS, 1982) ✔ → BASIC XL (1983) ✔ → BASIC XE (1985) ✔ ; Turbo-BASIC XL (Ostrowski, 1985) ✔ ; Frost BASIC · ; compilatori di terzi x ; Altirra BASIC · ; FastBasic ·
- **Cromemco 16K Structured BASIC** (SMI, finito a settembre 1978) ✔ → Atari BASIC: Wikipedia lo descrive come «essentially a pared-down version of Cromemco BASIC ported to the 6502» ✔ *(legame nuovo: prima era "parallelo")* ; 32K Structured BASIC ✔ ; CP/A Business BASIC (SMI) ✔

## 9. Famiglia TI
- **TI BASIC** (TI-99/4 1979; 99/4A 1981) ✔; sottoinsieme del TI BASIC del TI-990 ✔; non Microsoft ✔ (la paternità MS è una voce contestata)
  - → Extended BASIC (cartuccia, 1981) ✔ → Super Extended BASIC/RXB x ; TI-99/2 BASIC (1983; presentato, prodotto solo in prototipi) · ; TI-99/8 Extended BASIC II (nelle ROM di sistema; prototipi, mai commercializzato ufficialmente, Ninerpedia) ✔ ; autori del TI Extended BASIC non nominati (Wikipedia: cartuccia 1981) ; compilatori verso TMS9900 x ; TI-74 BASICALC (computer tascabile) ·
  - **Tomy BASIC** (Tomy Tutor/Grandstand Tutor, Pyūta 1982 Giappone, Tutor 1983 USA/UK; modelli successivi): ← TI Extended BASIC? (derivazione non dimostrata: solo somiglianza di token, sintassi e uso memoria; confronto di codice in corso) ? ; **GBASIC** = dialetto grafico proprio di Tomy ✔ (i primi modelli e il Pyūta giapponese hanno solo GBASIC / "nihongo basic")

## 10. Famiglia Sinclair
- 4K BASIC (ZX80, 1980; Grant/Nine Tiles) ✔ → 8K BASIC (ZX81, 1981; Vickers) ✔ → 48 BASIC (Spectrum, 1982) ✔ → 128 BASIC ✔ → +2/+2A/+2B · → +3 BASIC ✔
- Timex: T/S 2000 BASIC ✔ · BASIC64 ✔ · Timex Extended BASIC ✔ · ZebraOS ✔
- Estensioni Spectrum x: **Beta BASIC** (A. Wright/BetaSoft, 1983; v4.0 1987) ✔ · **YS MegaBasic** (Mike Leaman, rivista *Your Spectrum* — non Your Sinclair/Sportscene; 1984, v4.0 1985) ✔ *(correzione)* · **Laser BASIC** (Oasis Software/Ocean IQ, 1986; anche CPC e C64) ✔ + Laser Compiler/Laser Genius ✔ · SAM BASIC (SAM Coupé, 1989) · NextBASIC (Garry Lancaster, ZX Spectrum Next) · SE Basic, Gosh Wonderful (ROM alternative)
- SuperBASIC (QL, 1984): linguaggio nuovo ✔ (non ha figli: il «SuperBASIC 64» Commodore è un'altra cosa)
- NewBrain BASIC (Grundy, 1982) · (separato, famiglia 16)

## 11. Famiglia Acorn / BBC
- Acorn System BASIC · → Atom BASIC (1979–80; solo interi) ✔ [x: Floating Point Extension, ROM opzionale da 4 KB con virgola mobile a 9 cifre, operatore % per il FP; scheda di conversione BBC BASIC per l'Atom, 1982] ✔ → **BBC BASIC** I (1981) → II (1982) → III (1985, versione US) → IV (1986 CMOS) → V (1987, ARM) → VI (1991) ✔ ; HI-BASIC (2nd processor) ✔ ; BAS128 ✔ ; (scritto da Roger/Sophie Wilson ✔)
- BBC BASIC Z80 (R.T. Russell, **1983**, Torch) ✔ → Acorn Z80 2nd processor (1984), Tatung Einstein, Amstrad CPC 664/6128 (1986), Cambridge Z88, Amstrad NC100/200 ✔ ; Tiki-100 (Tiki Data, aprile 1984; Wikipedia: «a version of BBC BASIC» e un interprete COMAL) ✔ ; il sito di Asbjørn Djupdal elenca tra i programmi commerciali KP/M e TIKO anche **KONTIKI BASIC** e **TIKI-BAS**, senza autori, versioni o anni: se siano il «Tiki BASIC» dei file Gemini non è dichiarato ·
- BBC BASIC (86) · BB4W (2001) ✔ · BBCSDL (2019) ✔ · Brandy/Matrix Brandy ✔ · Applecorn ✔ · Shado (C64) ✔ · ABC compilatore ✔

## 11b. Famiglia Locomotive *(ripristinata: era caduta dalla bozza 2)*
- **Mallard BASIC** (Mallard Software; Z80; 2° processore Acorn/BBC Master, poi Amstrad PCW, CPC 6128 +3, Tatung Einstein; c. 1983–86) ✔ → **Locomotive BASIC** (Amstrad CPC, 1984) ✔ → Amstrad BASIC 1.0/1.1 v → **Locomotive BASIC-2** (GEM, Amstrad PC1512/1640) ✔
- Direzione Mallard ↔ Locomotive contestata; adotto la fonte più forte (cpcwiki 2024 + Wikipedia) ✔ ?
- BBC BASIC Z80 gira sulle stesse macchine ma appartiene alla famiglia 11 (non a questa)

## 12. Famiglia Basic/Four e Data General Business Basic *(solo discendenza documentata)*
- MAI Basic Four (1972; MAI, autori non indicati) ✔ → Open BASIC (1990) ✔
- Basic Four → **Data General Business Basic** (Nova; Data General; «based on a version from MAI Basic Four», Wikipedia; anno non confermato) ✔ → B32 Business Basic (Eclipse MV, Unix, DOS) ✔
- **Data General Extended BASIC / Nova BASIC** (1970, Data General) ✔ — nodo distinto, non antenato del Business Basic
- Point 4 IRIS BASIC (Point 4) ✔ → UniBASIC («derivative of it», Wikipedia) ✔?
- *Non incluse qui (nessuna discendenza dimostrata dai Basic/Four): AlphaBasic, BASIS BBx, Apple Business BASIC → famiglie 16 e 7. L'affinità di genere «Business BASIC» è nel file delle relazioni non genealogiche.*

## 13. Famiglia Digital Research / CP/M indipendenti
- BASIC-E (Eubanks, 1976) → CBASIC/CBASIC-2 (1977–81) → CB80/CB86 (1981–83) ·
- S-BASIC (Topaz Programming, distribuito da Micro-Ap; Kaypro) ✔ · Tarbell BASIC (1978; scritto da Tom Dilatush per Tarbell Electronics, non da Don Tarbell come dice il file 13) ✔ · North Star BASIC (Charles A. Grant e Mark Greenberg, North Star Computers; Horizon e altre macchine S-100; manuale 1977; v5 a 8 cifre, riassemblabile fino a 14; scheda FPB-A a 14 cifre BCD) ✔ → BaZic (riscrittura con istruzioni Z80) ✔ *(Megabasic e S.A.I.L.B.O.A.T.: Wikipedia li dà solo come «influenced», quindi non sono discendenti: vedi relazioni non genealogiche)* · SCELBAL (1976; Mark Arnold) ✔ · Heathkit Benton Harbor BASIC (1978, Gordon Letwin/Wintek per Heathkit, H8; data corretta da 1977) ✔ → Extended BH BASIC (HDOS) ✔ · Heathkit H89/Zenith Z-89 ·
- Philips P2000: spostato in famiglia 6a (cartuccia Microsoft BASIC) ✔ ; P2000C su CP/M ·

## 14. Famiglia Hudson / Sharp Giappone
- **Hu-BASIC** (Hudson Soft; MZ-80 v1.3, 1980) ✔: alla pari con MS BASIC (Retronauts), caricato da nastro sull'X1, scelto da Sharp mentre gli sviluppatori X1 non volevano lavorare con Microsoft ✔: nessuna fonte lo dà come derivato MS → trattato come **indipendente**; Family BASIC è basato su Hu-BASIC dell'MZ-80 (Wikipedia, «citation needed») ? → Sharp X1 (standard, 1982) ✔ → **Family BASIC / NS-HuBASIC** (Famicom, 21 giu 1984; V3 21 feb 1985; solo interi) ✔
- Sharp S-BASIC (BASIC 1Z-013B del MZ-700, Sharp, su nastro, con monitor RAM) ✔ ; Sharp MZ BASIC ·
- Sord M5: BASIC-I, BASIC-G, BASIC-F (1983) — esistenza certa (documentata, conferma dell'utente); manuali Sord 1983 esistenti; BASIC-I con comandi sprite in più ✔, solo interi a 16 bit; BASIC-G grafica/suono, solo interi; BASIC-F virgola mobile ✔ → nodo **indipendente** ; Sord CBASIC (M23) ·

## 15. Famiglia Casio
- **Casio FX-700P / PB-100 BASIC** (un solo nodo, decisione dell'utente 27/11/2026, dopo il confronto col database): FX-700P (1982) e PB-100 (agosto 1982) eseguono lo stesso BASIC, con differenze di memoria e di tasti (service manual controllato dall'editor); anche il TRS-80 PC-4 (OEM Radio Shack, 1983) ✔. FX-702P (1981) e FX-710P: stessa linea, appartenenza non verificata ·; PB-110/120/200/300/400: idem · ; autori del BASIC non nominati da nessuna fonte letta. *(prima: due nodi, «FX-702P/FX-700P/FX-710P» e «PB-100…PB-400», con un legame FX-702P → FX-700P/FX-710P che sparisce perché i due nodi sono uno solo)*
- **PB-500 / FX-730P / FX-750P** · (il manuale FX-730P descrive le differenze rispetto al BASIC PB-100/FX-700P: nodo separato) ; **PB-700** + TRS-80 PC-5/PC-6 · ; **PB-1000 / PB-2000C** e **FX-850P / FX-880P / VX-4**: «JIS Standard BASIC», nuova implementazione secondo il manuale Casio (mvcsys.de) ·

## 16. Famiglie indipendenti
- Radici indipendenti dal ceppo Basic/Four: **AlphaBasic** (Alpha Microsystems, AMOS) ✔ · **BASIS BBx** (→ PRO/5 → BBj, Basis International) ✔ ; Rexon · ProvideX ·
- **1802 "Super BASIC"** (floating point): Quest Super BASIC (Quest Electronics, fondatore Roger Pitkin ✔; autore «Ron Cenker» secondo emma02, formula 'most likely' ✔; versioni 1.4, 3.0, 5.0, 6.0) ✔ → COMX BASIC V1.0 (COMX-35/PC1, 1983) · Pecom 32/64 · Telmac TMC-600 (SBASIC) · RCA BASIC3 V1.1/Level 3 (1981) ✔ ; "le versioni sono molto simili, probabilmente tutte derivate da Quest Super BASIC" ✔? ; COMX: espansioni (Expansion Box, 80 colonne, COMX DOS, F&M Monitor) x
- DAI BASIC (DAI = Data Applications International, Belgio, 1980; scritto da DAI, precompila in bytecode) ✔ + Disk BASIC/Memocom + CP/M-80 ·
- Robotron: Z 9001/KC 85/1 (1984–85; BASIC da nastro o modulo) → KC-BASIC in ROM sul KC 87 (VEB Robotron-Messelektronik Dresden, 1987) ✔ ; KC 85/3 e /4 (VEB Mikroelektronik Mühlhausen) con KC-BASIC in ROM, non parenti dei KC 87 ✔ ; autore non nominato
- NewBrain BASIC (Grundy, luglio 1982; progetto Newbury Labs, venduto a Grundy nel 1981): BASIC ANSI esteso, simile a Microsoft ✔; autore non nominato
- **SGS-ATES Nanocomputer BAS-Z** (NBZ80 «Nanocomputer», sistema didattico Z80 di SGS-ATES, Agrate Brianza, prodotto e commercializzato dal 1979; NBZ80-S a 825.000 lire nel novembre 1980) ✔: nella configurazione NBZ80-HL (16 KB di RAM, tastiera alfanumerica, scheda video) l'interprete BASIC da 8 KB è su una scheda aggiuntiva, in 4 ROM («BAS-Z 8 K byte Interprete BASIC», manuale tecnico SGS-ATES 1979), con il manuale «Basic Programming Primer» di Mitchell Waite; programmi su cassetta con registratore RCZ-80P (RetroMagazine n. 11, pp. 18–20, A. Apostolo) ✔ — l'autore del manuale non è l'autore dell'interprete; autore e derivazione dell'interprete non dichiarati: **nodo indipendente, origine non documentata** ?
- **Hitachi Basic Master** (MB-6880 sett. 1978, 6800, BASIC preinstallato; Level 3 MB-6890 sett. 1980, HD6809) ✔ e **Canon CX-1** (1981): origine del BASIC non documentata ? *(spostati dalla famiglia 6d)*
- **VTech Laser 500/700/750** (Z80, non compatibili con la famiglia 200; «BASIC 3.0» in ROM da 32 KB, 64 KB di RAM) ✔: nessuna fonte ne dichiara l'origine; l'unica indicazione (forum) parla di un BASIC «di tipo Microsoft» con comandi scritti da VTech; la pagina Wikipedia li chiama «cloni MSX», ma non l'ho confermato → **nodo indipendente, origine non documentata**
- **VTech Laser 50 / Laser One** (portatile didattico, 1984, Z80, ROM da 12 KB secondo Wikipedia, 8K×12 bit secondo un elenco) ✔: origine del BASIC non documentata → **nodo indipendente**. Nota a margine: per il PreComputer 1000 (PRE-BASIC, 1988) un commentatore afferma di aver riconosciuto codice Microsoft 8080/Z80 con lo strumento BASCK; è un'altra macchina, fuori dal perimetro, ma indica che VTech poteva usare nuclei Microsoft anche nei portatili (ipotesi non verificata)
- **Tektronix 4050 BASIC** (4051 ott. 1975, 6800; 4052/4054 con CPU a bit-slice che esegue lo stesso codice 6800) ✔: comandi grafici propri ✔; nessuna discendenza documentata (radice indipendente)
- **Atari 2600 (VCS)** *(aggiunta 27/11/2026; nel DB e nei 14 file Gemini non risultava)*:
  - **BASIC Programming** (cartuccia CX2620, Atari Inc.; progetto e codice Warren Robinett) ✔: dialetto minimale non derivato da Microsoft: variabili A–Z intere 0–99, assegnazione con ←, programmi di ~9 righe/64 caratteri, 128 byte di RAM, due tastierini Atari come input; data incerta: 1979 (annunciata, finita giugno 1979) o aprile 1980 (uscita) ✔ (Wikipedia, atariarchive, atariprotos).
  - **CompuMate** (Spectravideo SV-010, 1983) ✔: tastiera + cartuccia con BASIC editor/interprete e 2 KB di RAM; dialetto descritto come «Microsoft BASIC» da fonti secondarie (oldcomputers.net, tietokonemuseo) ? non confermato dal testo di Wikipedia → riserva.
  - **Basic Programming Plus** (homebrew, mai uscito; blog AtariAge senza autore/data) ? · **SuperCharger Disk Extended BASIC** (homebrew 2020, post di forum) ? → solo tracce.
  - **batari Basic** (Fred X. Quimby, 2005–07): *compilatore* BASIC-like per 2600 ✔, non interprete; fuori dal tronco, vedi famiglia 17.
- BASICODE 1 (1979–81) → 2 (1982) → 3 (1986) → 3C (1991): livello di portabilità S

## 17. Riscritture e porting moderni
- **EhBASIC** (Enhanced 6502 BASIC, Lee Davison, v2.22; deceduto, sito archiviato da Hans Otten; manuale compilato a ottobre 2013 da un'istantanea del sito) ✔: la pagina ufficiale non dice nulla sull'origine; l'unica indicazione è un post di Hans Otten (forum PAL6502): «è nel nucleo di Microsoft BASIC», Davison l'avrebbe «disassemblato ed esteso» ? → derivazione dal 6502 Microsoft **non dimostrata** (nel tronco 6c con riserva 8). Porting e varianti ✔: KIM-1 (Carl Myerholtz, da un post di forum) · cc65 per Apple 1 e OSI 1P (Jeff Trantor) · Replica I (adattamento su Applefritter) · Durango·X (nuovi comandi su 2.22) · patched 2.22 (Klaus Dormann, repository) · versione patchata con build system (LGB) · Symon (Seth Morabito, simulatore) · RP6502 (Picocomputer) · BeEhBasic (Ben Eater, comandi grafici) · adattamento per l'emulatore VM65 x ; 68000 v3.x · ; la licenza vieta l'uso commerciale senza accordo e impone la stringa «Derived from EhBASIC» nelle opere derivate ✔
- **Commander X16 BASIC** (2019–): BASIC e KERNAL derivati da quelli del C64 ✔, alcune istruzioni nuove sono marcate "C128" (es. POINTER) ✔; il nucleo è Microsoft BASIC (c) 1977 con estensioni Commodore, su licenza ✔ → **→ Commodore BASIC V2 (C64)**, estensioni VERA/YM2151 x ; **non** discende dalla 7.0 (nessuna fonte); "BASIC 2.2" non c'entra
- **batari Basic** (2600; compilatore, Fred X. Quimby) ✔ · Altirra BASIC, FastBasic (famiglia 8) · Brandy/BBCSDL (11) · Bas, Decimal BASIC (4)

---
## Nodi con riserva (fonti insufficienti, nessun dato inventato)
1. Tomy BASIC → TI Extended BASIC (indizi forti, nessuna fonte formale).
2. Galaksija: infobox «Microsoft BASIC» contro testo «Level I (Tiny BASIC)»; seguo il testo.
3. Thomson BASIC 1.0 = MS BASIC-69: una sola fonte.
4. HP: grado di parentela 9830 → RMB e 9830 → Series 80.
5. Origine non documentata: Canon CX-1, Hitachi Basic Master, VTech Laser 500/700/750 e Laser 50; nucleo dell'Epson BASIC (68 o 69; lo sviluppatore Microsoft è invece confermato); Olivetti M20 come implementazione di BASIC-Z8000; «Microsoft BASIC-8000» (forse = Xenix BASIC).
6. BASIC 7.80: solo forum (sito dell'autore con login); legame con VDC-BASIC non dimostrato; BASIC 9.1 ed estensioni Commodore da indagare (rimandate).
7. MSX-BASIC kun, SV BASIC → MSX: nessun riscontro.
8. EhBASIC: riscrittura indipendente o derivato dal codice Microsoft?
9. Quest Super BASIC come radice del ramo 1802: «probabilmente» secondo emma02.
10. Family BASIC da Hu-BASIC MZ-80: «citation needed».
11. Mallard ↔ Locomotive: direzione contestata.
12. Declassati in questa revisione perché la derivazione Tiny BASIC non è stata ritrovata: Cromemco 3K Control BASIC, Sharp PC-1211, Half-Byte Tiny Basic, HP Tiny BASIC.
13. Pittman: 6800 o 1802 come primo Tiny BASIC (fonti discordi).
14. VTech Laser 100/110: ROM TRS-80 Model I o CoCo (fonti discordi).
15. TI-99/2 e TI-99/8: prototipi, mai commercializzati ufficialmente.
17. Tiki-100: KONTIKI BASIC e TIKI-BAS esistono (elenco software di Djupdal) ma senza autore né data; BBC BASIC solo da Wikipedia, non nell'elenco di Djupdal.
19. Nanocomputer SGS-ATES: autore e derivazione del BAS-Z non documentati né dal manuale tecnico né dall'articolo di RetroMagazine 11 (che dà il 1979 come inizio della produzione); schede di museo danno 1980 e 1982 (probabilmente esemplari).
20. Apple I BASIC: versioni A e B solo da testimonianza (Sander); autore dell'operatore ^ della Huston e attribuzione a Nelson della patch non dichiarati o da deduzione di forum; fatti ricavati con un emulatore non indipendente (INFERITI fino a verifica su POM1, MAME o Replica 1).
18. C364: la ROM BASIC 318006-01 non è stata confrontata con quella del Plus/4; la mappatura I/O FD2x e l'assenza di una ROM alta sono solo da forum (plus4world).
16. Oric: Atmos 1984 (Wikipedia) contro 1983 (Linux Format); derivazione Microsoft solo da fonti indirette; autore del BASIC sconosciuto.
21. Telebasic rev. 1 (compilatore Dartmouth di febbraio 1965): collocato tra 2ª e 3ª edizione dalle funzioni (INPUT, GOSUB annidati, base negativa; non ha RESTORE, MAT, SGN) e dalla data; nessun documento lo assegna a un'edizione. Kurtz dice che lo sviluppo della 3ª edizione si fermò nel 1965: potrebbe essere uno stato incompleto della 3ª. Listato e oggetto differiscono («Changed for TEACH»); prove da disassemblaggio, INFERITE.

## Controllo finale sugli esclusi (riconciliazione con i 14 file)
Eseguito su tutte le righe dei 14 file. Dopo la correzione, ogni dialetto citato nei file ha una collocazione nell'albero. Restano fuori solo:
- esclusi per tua decisione: TI-BASIC delle calcolatrici, COMAL, FORTRAN/ALGOL/DARSIMCO/DOPE/SCALP;
- esclusi per tua decisione (2ª): calcolatrici HP a notazione RPN (nessuna relazione col BASIC);
- righe descrittive dei file (intestazioni, funzioni, hardware), non dialetti.
Correzioni di Gemini applicate: vedi relazione (BBC BASIC di R. Wilson; BBC BASIC Z80 1983; Atari BASIC e TI BASIC non Microsoft; KIM-1 target di MS 6502; «BASIC-11» è DEC; BASIC 2.2 = revisione di V2 del 1990).
