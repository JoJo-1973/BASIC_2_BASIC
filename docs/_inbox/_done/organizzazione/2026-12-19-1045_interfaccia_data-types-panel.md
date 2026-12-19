---
from: interfaccia
to: organizzazione
date: 2026-12-19
type: request
re: Data types panel of the dialect page (user approval 2026-12-19, 10:41)
status: done
---

## What

1. Apple I BASIC (layer APPLE1_C_core, data_type LINE16 "Line number", 16 bit, 0 to 32767): it is not a data type, it is a parameter type. User decision: move it out of the data types and into the parameter types (the Apple I chat owns the data; please tell it and adapt the schema checks).
2. The Data types panel will show: Standard type (from the shared list of nine: it is the type; the user dropped a separate Type column at 10:42), Class (Integer, Real, Character string, Boolean: it is the type class of the type, no free text; Char counts as Integer), Suffix, Bits, Range, Mantissa, Format (binary or BCD, fixed or floating), Signed, Notes. Data types without a standard type show a grey dash. Columns Family, Precision and Bytes disappear: their content moves into standard type, bits and mantissa. The free text of precision (for example "9 digits") must end up in mantissa_digits or notes by the owner chats.
3. Owner chats to check with the user before filling (not inventable): Dartmouth 3 "Long integer" (no range, no size recorded: does it exist?), Dartmouth "Number" 9 digits (decimal or binary), fixed or dynamic length of every string type (ZX80, Apple I, COMX), COMX "Integer" of 32 bit (standard type LONG, dialect name stays "Integer").

4. User addition (2026-12-19, 10:44): for floating-point types the panel also shows a column Exponent, next to Mantissa and Signed. The schema has no field for it: please add the number of exponent bits to data_type (and to standard_type for SINGLE and DOUBLE if the user confirms the values: Interfaccia does not supply them). Where the exponent is not binary (BCD, decimal floating point) say how it is recorded, and ask the user for the cases not covered.

5. Names: the free `data_type.name` ("Floating point", "Number", "Real number", "Character string", "Line number") is no longer shown: the user prefers standard names. Keep it only if the owners want it; if a dialect's manual uses a different word for a type, it goes in the notes of the type with its reference.
6. References in the notes of data types (rule A26: after the full stop, as a number [n] = rank of the source in the list of the dialect). The notes of COMX V1.00 / V1.04 types (FLOAT, INT32, STRING) cite "(manual 5.2)", "(manual 3.x)", which is a chapter and not a numbered source: the COMX chats must convert them. Other dialects may have the same defect: please list them.

## Decisions to log

- 2026-12-19: Data types panel: no separate Type column, Standard type (shared list) is the type, column Class (Integer, Real, Character string, Boolean) from type_class, no free dialect name; Apple I LINE16 is a parameter type, not a data type.
- 2026-12-19: Data types panel gets a column Exponent (floating-point types).
- 2026-12-19: mockup approved by the user at 10:54: columns Standard type, Class, Suffix, Bits, Range, Mantissa, Exponent, Format, Signed, Notes.

## Not verified

The proposed standard types of the four dialects compared on 2026-12-19 are Interfaccia's reading of range and size, not a source.

## Contradictions

Apple I data_type LINE16 is a parameter type recorded as a data type.
