# Proposta per Organizzazione: costanti numeriche con prefisso di base (COMX BASIC)
2026-12-04, chat "COMX-35 (e derivati)". Proposta, nessuna modifica fatta allo schema.

## 1. Il caso COMX (fonti: manuale ver2 sez. 5.2-5.3, ROM V1.00 tokenizzatore $1E30-$1EDC)
Dentro qualunque espressione numerica si possono scrivere costanti non decimali:

| Forma | Esempio | Base | Ampiezza | Cosa registra la ROM (INFERRED dal disassemblato) |
|---|---|---|---|---|
| `#hh` | `#F8` | 16 | 8 bit | token interno $E2 + 2 cifre copiate come digitate |
| `@hhhh` | `@1F3` | 16 | 16 bit | token interno $D0 + 4 cifre copiate come digitate |
| `\bbbbbbbb\` | `\10011010\` | 2 | 8 bit | $E6, il testo fino alla seconda `\`, poi il marcatore $B8 |

Usi: `LET B=#F8: C=@1F3`, `IF A<>\10011010\ THEN GOTO 100`, `POKE (@1F23, #FF)`. Una cifra non binaria tra le `\` solleva l'errore 38 (UNACCEPTABLE character in BINARY number). Le costanti senza prefisso sono decimali (intere se senza punto o E).

## 2. Cosa copre già lo schema
`parameter_kind.radix` + `parameter_kind_base_mark` (prefisso o suffisso, radice, maiuscole/minuscole) + `digits_kept`, pensati per gli indirizzi del monitor Apple-1. Non coprono, per il COMX:
1. **Segno di chiusura**: `\...\` ha un marcatore prima e uno dopo; `side` ammette solo PREFIX o SUFFIX.
2. **Ampiezza del valore e numero di cifre**: `#` dà 8 bit, `@` 16 bit; `digits_kept` descrive un'altra cosa (cifre scartate in testa).
3. **Costanti dentro un'espressione**: i marcatori non appartengono a un parametro "numero in cifre" ma a ogni NUM_EXPR del dialetto.
4. **Collegamento al token interno** che il tokenizzatore scrive nella riga (tabella `internal_token`, già richiesta nella richiesta 2).

## 3. Proposta
Estendere `parameter_kind_base_mark`, senza nuove tabelle:
- `end_mark TEXT` (NULL se non c'è): il marcatore di chiusura.
- `min_digits`, `max_digits INTEGER` (NULL = non limitato).
- `value_bits INTEGER` (8, 16...): l'ampiezza del valore; NULL = nessun limite proprio.
- `internal_token_id INTEGER REFERENCES internal_token(id)`: il token che il tokenizzatore scrive al posto del testo.
- `error_code TEXT`: errore per cifra non valida (COMX: E38 solo per il binario).
- Vincolo: la riga può stare anche su un parameter_kind di natura EXPRESSION; significa "le costanti di questa espressione possono avere questi prefissi". Lasciare `radix` = 10 sul tipo (forma senza prefisso).

Righe del COMX con questa proposta (kind `NUM_EXPR`): (`#`, PREFIX, 16, 8 bit, token $E2), (`@`, PREFIX, 16, 16 bit, token $D0), (`\`, PREFIX, 2, 8 bit, end_mark `\`, token $E6, errore E38).

## 4. Domande
1. Vi basta estendere `parameter_kind_base_mark` o preferite una tabella a parte (`numeric_constant_form`)?
2. `min_digits`/`max_digits` per `#` e `@` sono da provare sulla macchina (una cifra sola? più di due? lettere minuscole?): con `verified` per riga, come nelle altre tabelle?
3. Il sito: una sezione "Costanti in altre basi" nella pagina del dialetto, accanto ai tipi di dati. Va avvisata la chat Interfaccia web?
4. Altri dialetti già inseriti che ne hanno bisogno (Altair `&H`/`&O`? Apple-1 BASIC no): se sì, i loro marcatori vanno in questa struttura.

## 5. Decisioni già prese dall'utente
Nessuna ancora su questo punto: "è una novità, preparare una proposta per formalizzarle" (04/12/2026).
