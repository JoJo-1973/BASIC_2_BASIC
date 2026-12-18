---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: request
re: formalization of Data types, Variable types, Parameter types (user specification of 2026-12-14, 20:31)
status: done
---

## What

The user wants Data types, Variable types and Parameter types formalized together in the database, so that every dialect table and every syntax form refers to the same rules. Where a case is not covered by the specification below, nobody invents: the chat asks the user. The specification is the user's own text (Italian), kept complete in the last section. This message lists what the current schema (docs/schema/parameter-types-and-returns.md, schema.sql: type_class, data_type, variable_kind, parameter_kind, parameter_kind_base_mark, parameter_limit) does not yet say.

Requests for Organizzazione (the design is yours; what the user asks is the content):

1. Shared standard types. Data types today are free codes per layer (INT16, FLOAT32, STRING...) grouped in 6 families (type_class). The user lists nine standard types shared by all dialects: BOOLEAN, CHAR (8 bit), INTEGER (16 bit), LONG (32 bit), LONGLONG (64 bit), SINGLE (floating point, 23-bit mantissa, 32 bit), DOUBLE (floating point, 52-bit mantissa, 64 bit), STRING of fixed length (declared with DIM), STRING of dynamic length (no declaration). BOOLEAN and CHAR are listed for completeness: they exist even when no dialect has them in pure form (they are emulated by INTEGER: 0 = FALSE, 1 or -1 = TRUE depending on the dialect: the features TRUE_VALUE / FALSE_VALUE already say it). Every data_type of a dialect should point to its standard type (or say it has none: see open points).
2. Properties to record per data type: width in bits, mantissa bits for the floating-point types, and whether the type is signed. Note 2 of the user: internally the types CHAR, INTEGER, LONG, LONGLONG are represented unsigned, but the BASIC dialect generally uses them signed: TO VERIFY, so the field starts as not assessed (evidence NULL) and only the user sets it as verified. Note 3: some dialects let the program choose at initialization a 17-bit mantissa for SINGLE: the model must allow a second mantissa width for one data type.
3. Strings: fixed length (usually declared with DIM) and dynamic length (usually no declaration), for the type and for the literals.
4. Conversions: casting is generally implicit; there are specialized functions for direct conversions (STR$, VAL, VAL$, INT, FIX, CDBL...). Say how the database knows that a function is a conversion and between which standard types (from the parameter type and the returned type of the form, or a flag). If a flag or a table is needed, propose it.
5. Variable types: for each data type of the dialect there is a variable that holds it, scalar or indexed; the type is told by a suffix added to the name and before the indices; some dialects have specialized types (e.g. the control variable of the FOR loops); the rules on the names allowed and on the significant characters can differ for each data type and for scalar / indexed in the same dialect. Today variable_kind has name rule, maximum length and significant characters per kind: please confirm that it covers this and add a check (tools/) that every data type of a dialect has its scalar variable kind and, when the dialect has arrays, its indexed one.
6. Parameter types. Parameters can be: literals, expressions, names of variables, specialized. Literals: one per type; the same suffix of the corresponding variable can disambiguate the type of a literal; some dialects write literals in a base other than 10 (ZX Spectrum "BIN"+char, GW-BASIC "&O"+long: parameter_kind_base_mark already exists, check it covers them); string literals can be of fixed or variable length; almost every dialect has one statement that accepts ONLY string literals: INPUT (its prompt). Both specific and generic literals must exist in the database: today parameter_kind has only a type class (generic): it needs the specific data type (or standard type) for the specific literal and the specific expression.
7. Rule for choosing the type of a parameter (to put in docs/schema/parameter-types-and-returns.md and to check): start from Numeric / String expression; if the command does not accept expressions then Numeric / String literal (generic); if it does not accept generic literals then the literal of the specific type. Dialects with statements that accept literals of ONE specific type only are very rare; if an instruction accepts only numeric literals of any type, the type is "Numeric Literal". Please write a check that lists the parameters using a specific type, so that their owners confirm each one.
8. Names as parameters: when the statement needs the name of a variable and not its value (CHANGE...TO of Dartmouth, SAVE...DATA of Sinclair) the parameter type is "String variable", "Numeric array", "Single array", "Control loop variable" and so on, according to the restrictions and the syntax (nature VARIABLE / ARRAY_NAME with its variable kind: confirm).
9. Specialized parameter types: line number (unsigned integer between two limits: today a LITERAL of class INTEGER or NUMERIC plus parameter_limit: say if it stays so or becomes a nature of its own), condition (expression that returns a boolean value, assignable to a variable or not), statement (used after THEN), others dialect-dependent (to ask the user).
10. All chats must follow the rules when they fill the dialect tables and the syntax of each instruction: please send the rule to Documentazione for docs/rules and tell the chats.

Interfaccia side (after the data exist): the panels Data types, Variable types and Parameter types of the dialect page will be redesigned on mockups with the user; nothing to do now.

## Decisions to log
- 2026-12-14: user specification of the formal model of data types, variable types and parameter types (request to Organizzazione; Interfaccia logs it as D-0240).

## Answers of the user (2026-12-14, 20:40)
1. Floating-point formats of 40 bit (Applesoft, Commodore, ZX Spectrum, 5 bytes) are equivalent to SINGLE.
2. BCD is an internal representation: a BCD number is equivalent to the integer type able to hold it (no separate standard type). Decimal floating-point values are not covered by this answer: ask the user when a case appears.
3. Implicit casts: the feature MIXED_NUMERIC_MODES ("Operations between different numeric types": Automatic conversion / Error / Not applicable) already exists. Generalize it if Organizzazione thinks it is needed (user: "se ritieni che sia il caso di generalizzarla procedi"); otherwise keep it.
4. Line number: in some dialects it is a literal (Commodore BASIC), in others an expression (computed GOTO). So it is not a nature of its own by dialect: the parameter is "line number literal" or numeric expression according to the form; Organizzazione to propose how to record it (e.g. a specialized type with a flag literal / expression).
5. LongLong: the user asks whether QuickBASIC or a contemporary dialect has it. Interfaccia's answer, not verified on a source: QuickBASIC has LONG (32 bit) and no 64-bit integer; 64-bit integers appear later (QB64, FreeBASIC, Visual Basic .NET). So LONGLONG probably stays empty for the 8-bit dialects of the project. Kept for completeness as the user wants; to verify on a source if a dialect is claimed to have it.

## Not verified
Whether the current schema already covers points 5, 6 (bases) and 8. Signedness (note 2) is "to verify". The statement on LONGLONG above. Still open for the user: other specialized parameter types (point 9) and decimal floating-point values.

## Contradictions
None found. Existing data keep their free codes until the owner chats map them.

## Specification of the user (verbatim, Italian)

Voglio prima formalizzare le tabelle Data Types, Variable Types, Parameter Types. Procedero a formalizzarle insieme perché sono strettamente connesse.

DATA TYPES
Nel BASIC esistono fondamentalmente due tipi di dati: numerico e stringa (tralasciamo per ora le versioni più moderne che implementanto struct ed altro)
Il casting generalmente è sempre implicito, ma esistono funzioni specializzate per conversioni dirette (STR$, VAL, VAL$, INT, FIX, CDBL, ecc. ecc.)
* Tipi numerici (uso un mix di termini presi dal BASIC e dal C, correggimi se sbaglio)
  1. Booleano: in forma pura non è quasi mai presente, solitamente è emulato dal tipo Intero (vedi Nota 1) e comunque può essere castato implicitamente a Intero. Incluso per completezza.
  2. Char: anche questo non è quasi mai presente in forma pura, solitamente è emulato dal tipo Intero. Dimensione 8 bit, incluso per completezza.
  3. Intero: è presente nella totalità dei dialetti BASIC. Dimensione 16 bit.
  4. Long: solo nei dialetti BASIC più avanzati. Dimensione 32 bit.
  5. LongLong: solo nei dialetti più avanzati. Dimensione 64 bit.
  6. Single Precision: Formato a virgola mobile con 23 bit di mantissa. Tutti i dialetti che implementano l'aritmetica a virgola mobile ce l'hanno. Dimensione 32 bit (vedi Nota 3)
  7. Double Precision: Formato a virgola mobile con 52 bit di mantissa. Solo per i dialetti BASIC più avanzati. Dimensione 64 bit.
  Nota 1: l'emulazione consiste in 0 = FALSE, 1 o -1 = TRUE (dipende dal dialetto)
  Nota 2: internamente i tipi 2-5 sono rappresentati senza segno, ma nel dialetto BASIC sono generalmente usati con segno. Verificare.
  Nota 3: alcuni dialetti permettono di scegliere in fase di inizializzazione una mantissa a 17 bit
* Tipi stringa
  1. A lunghezza fissa: solitamente si dichiarano con DIM.
  2. A lunghezza dinamica: solitamente non necessitano di dichiarazione.

VARIABLE TYPES
* Per ognuno dei tipi summenzionati esiste una variabile che li può contenere.
* La variabile può essere di tipo scalare o indicizzato.
* Il tipo è caratterizzato da un suffisso che si aggiunge al nome della variabile e prima degli indici.
* In alcuni dialetti esistono tipi specializzati (ad esempio per le variabili di controllo dei cicli FOR)
* Esistono regole riguardanti i nomi permessi per le variabili ed il numero di caratteri significativi nel nome, e nello stesso dialetto possono differire a seconda di
  1. tipo
  2. scalare / indicizzato

PARAMETER TYPES
* Le istruzioni del BASIC accettano parametri
* I parametri possono essere: 1. Letterali 2. Espressioni 3. Nomi di variabili 4. Specializzati
* I parametri letterali sono di uno per ciascun tipo
* Al letterale può essere attaccato lo stesso suffisso della variabile corrispondente per disambiguarne il tipo.
* I dialetti che contengono istruzioni che accettano letterali di un SOLO E SPECIFICO tipo sono rarissimi
* In genere se un'istruzione accetta solo letterali numerici, li accetta di qualunque tipo. Noi diremo che accetta parametri di tipo "Numeric Literal"
* In certi dialetti è possibile esprimere certi letterali in una base diversa da 10. Esempi: Nello ZX Spectrum "BIN"+char, nel GW_BASIC "&O"+long, ecc. ecc.
* Analoga trattazione si può fare per i letterali stringa. Esistono letterali stringa a lunghezza fissa e letterali stringa a lunghezza variabile
* Importante eccezione: quasi tutti i dialetti hanno un'istruzione che accetta SOLO letterali stringa: INPUT (per il suo prompt)
* Anche qui, se non importa la distinzione si parlerà unicamente di "String Literal"
* Per completezza il database supporterà sia i letterali "specifici" che quelli "generici".
* Le espressioni sono una qualunque combinazione di letterali, variabili (con indice o senza), funzioni ed operatori che restituiscono un risultato del tipo richiesto
* Si parlerà di "Numeric expression" o "String expression"
* Quando si dovrà definire il tipo di un parametro si comincerà col definirlo: 1. Numeric / String expression. Se il comando non accetta espressioni allora 2. Numeric / String literal. Se il comando non accetta letterali generici allora 3. il letterale del tipo specifico.
* Alcune istruzioni richiedono di fornire non il valore di una variabile, ma il suo nome. Ad esempio CHANGE...TO del Dartmouth BASIC o SAVE...DATA del Sinclair BASIC.
* In quel caso il tipo del parametro sarà "String variable", "Numeric array", "Single array", "Control loop variable" e così via, a seconda delle restrizioni e della sintassi
* Esistono tipi di parametri specializzati: 1. Numero di linea (intero senza segno compreso tra due limiti) 2. Condizione (espressione che restituisce un valore booleano, assegnabile ad una variabile o meno) 3. Statement: usata dopo THEN 4. Altre ancor più rare e specializzate dipendenti dal dialetto.

Voglio che questo schema sia formalizzato nel database e che tutte le istruzioni facciano riferimento a queste regole quando dovranno riempire le tabelle dei dialetti e quelle della sintassi di ciascuna istruzione.
Se si dovesse incappare iun un caso non discusso qui, non inventare e chiedi.
