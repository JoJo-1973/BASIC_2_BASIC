---
from: interfaccia
to: organizzazione
date: 2026-12-19
type: request
re: Variable types panel of the dialect page (user remarks 2026-12-19, 12:25 and 12:29)
status: done
---

## What

1. Notes of variable kinds: no memory occupation or data layout (bytes of header, bytes per element): that belongs to Variables in memory, not to this table. The owner chats must move or drop such text (COMX V1.00 / V1.04 FLOAT_ARRAY has "five bytes of header and four per element"). Notes keep DEFINT and similar statements.
2. DIM: the notes must say whether DIM is always required or only above a certain size. This is also a characteristic: please add a feature kind (suggested name "DIM requirement of arrays", answers: Always / Only above a size / Never) and tell the owner chats to fill it. Nothing is invented: where the source does not say, the value stays "to verify".
3. The Name column shows only the rule of the name (letters, digits, length); the type suffix is shown in Data types and in the examples, not in the name rule. The name_rule texts of variable_kind that include the suffix ("followed by $", "followed by (") should be reduced to the rule of the name by the owners.
4. Notes that refer to a free name of a variable type ("as the floating point array") must say "as the single precision array" (standard name). The free variable_kind.name is no longer shown.
5. User additions (2026-12-19, 12:38-12:40): (a) variable_kind.dimensions is the MAXIMUM number of dimensions of an array, not "exactly N": please make the meaning explicit, and add a characteristic "Maximum array dimensions" (number). (b) New characteristic "Strings as arrays of characters": a string is also an array of characters (A$="BASIC" is 5 elements; DIM A$(10,5) is also an array of 10x5 characters, same memory, other meaning); values to propose (e.g. No / Yes / Yes, with slicing); everything to be verified: the test chat designs the tests and passes the result to the dialect owners (message sent to test).
6. Redundancy (user rule G15 of docs/STYLE_SITE.md, 2026-12-19, repeated many times): notes of the variable kinds must not repeat other columns, other tables or the data model. Cases that the user ruled on (Apple I, ZX80): APPLE1_C NUMERIC_ARRAY: delete the text on DIM, on B(0) giving RANGE ERR and on "without DIM an array has one element" (they belong to the characteristic DIM requirement, to the errors and to the syntax); APPLE1_C STRING: delete "A1$ and AB$ are rejected" (the name rule says it); APPLE1_C NUMERIC: rewrite "A numeric variable and an array of the same name are the same record: A is A(1)" as a rule of the name without the ambiguity (for example: "A and A(1) are the same variable") to be proposed to the user by the Apple I chat; ZX80 STRING: delete "At most 26 string variables" (it follows from one letter followed by $). All owner chats: check the notes of their variable kinds in the same way, and ask the user when unsure (G14).
7. User decisions of 2026-12-19, 15:11: (a) the role OTHER is not valid: remove it from the CHECK of variable_kind.role and replace it case by case; the two cases that use it are Altair BASIC 2.0 8K USER_FUNCTION (new role USER_FUNCTION: the name of a function defined by DEF FN, written FNA) and FX-700P EXCLUSIVE_STRING (decided: role GENERAL; the string of 30 characters becomes its own data type, standard type string, max length 30, next to the one of 7 characters; name `$` alone and name length 1 in their columns; "MID works on it only" in the notes; the role USER_FUNCTION is new and meant for other dialects too). (b) New characteristic "Scope of formal parameters" (the formal parameter of DEF FN keeps its own value outside the definition: local or global; Dartmouth 1 says it explicitly). (c) New characteristic "Shared name space": whether scalars, arrays and user functions share the same name space (in some dialects scalars and arrays do: A and A(1) are the same variable). (d) Notes of the user functions must not carry memory layout or code details (Altair USER_FUNCTION says 6 bytes, "ORI 80H"). (e) The standard type of every data type and variable kind is a task of the owner chats; Interfaccia only shows it.
8. Condition (parameter type): the cell "Accepts" of the parameter type Condition takes one of three values, pending the user's final word: Boolean (a relation, usable only in the test), Integer (the relation gives a value that can be stored), any numeric type (zero is false). Organizzazione to propose how to record it (value on parameter_kind or on the form).
9. Presentation of the types that exist both as scalar and as array (strings): to be decided with the user; no data change needed.

## Decisions to log

- 2026-12-19: Variable types panel: columns Standard type, Form, Role, Name (rule only, no suffix), Max. length, Significant, Examples, Notes; no memory layout in notes; DIM requirement becomes a characteristic.

Notes of the variable kinds about name spaces (user, 15:22): the characteristic Shared name space only says yes or no; the note of the kind says the scope of the sharing (FX-700P: A$ uses the memory of A; the elements of the arrays overlap the scalars, A(1) is B; K$(0)-K$(9) are K-T). The error number (FX-700P error 6) does not go in the notes: it is in the errors.

## Not verified

Whether DIM is mandatory always or above a size in COMX and in the other dialects: not recorded.

## Contradictions

None.
