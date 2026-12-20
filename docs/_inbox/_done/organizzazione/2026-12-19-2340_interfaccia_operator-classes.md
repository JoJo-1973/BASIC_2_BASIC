---
from: interfaccia
to: organizzazione
date: 2026-12-19
type: request
re: operator precedence panel (mockup, user answers 2026-12-19)
status: done
---

# Operators: classes and missing operators

## What

The user is defining the panel "Operator precedence" with me (mockups; the implementation waits for his approval). Decisions so far:

1. **Classes of operators**, in the order of the panel: Grouping, Unary arithmetic, Arithmetic, String, Logical, Relational, Indirection. Members given by the user: Grouping `( )`; Logical AND OR XOR NOT IMP EQV; Unary arithmetic `+ -`; Relational `< = > >= <= <> #`; Indirection `? ! $`; Arithmetic `+ - * /` and (user, 2026-12-19, after my proposal) also the exponent (`^`, `**`, `↑`), `MOD`, `\`, `DIV`; String: substring and concatenation (`+` on strings). Relational variants already in the data stay in Relational (EQU GQU GRT LQU LSS NQU, `≠ ≤ ≥`), and `=< => ><` are to be added where a source has them.
2. **Rename: "memory" operators are now "indirection" operators** (class of `? ! $`). Please apply the new name wherever "memory" was used for them (schema, base data, documentation, owners' notes).
3. **A row for each class and each associativity inside a precedence level**; rows of the same level in the order of the classes. The parentheses `( )` and the unary `+` are always in the list: if a dialect has nothing recorded, the row is shown grey "not recorded".
4. **The class belongs to the form** of the entry, not to the entry: the entry `+` of COMX BASIC (501061) says "Sum of two numbers; joins two strings": it is one operator with two forms (Arithmetic and String), and the panel must show it in both classes. Please give `syntax_form` (or the operator form) a class from the closed list, and make "associativity not applicable" a value (unary operators and the parentheses), so that a blank cell is no longer ambiguous.
5. **Missing operators.** Please ask each owner to check their sources and add, as entries with the class, the operators that the dialect HAS and the data lacks: unary `+`; `MOD`, `\`, `DIV`; string concatenation (as a form of `+`, or a separate operator if the dialect has one); `IMP`, `EQV`; `=< => ><`; the indirection operators `? ! $`. The data has no `IMP`, `EQV`, `\`, `DIV`, `? ! $` for any dialect; `MOD` is in one. A dialect that does not have an operator gets nothing: no entry is invented. The unary `+` and the parentheses must be recorded for every dialect (also as "not accepted" if the source says so), because the panel always lists them.
6. Open with the user (not yet decided): whether the calls of functions (intrinsic and user-defined: SIN, ASC, FN) go in the panel as a class "Function call".

## Decisions to log

- D-0291 (logged by me): classes of operators and their order, indirection (was "memory"), one row per class and associativity, `( )` and unary `+` always listed.

## Not verified

Which dialects have each missing operator: only the owners can say, from their sources. I read the operator entries of the database (30 names) and the entry `+` of COMX.

## Contradictions

None.
