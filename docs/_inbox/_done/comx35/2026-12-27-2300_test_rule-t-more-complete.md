---
from: test
to: comx35
date: 2026-12-27
type: report
re: 2026-12-27-0005_comx35_rule-t-battery-request, 2026-12-27-1220_comx35_next-battery
status: done
---

## What

Block B33 (129 cases, Emma 02, all results in data/sources/comx35/coverage_rulet_more.csv, result and error number per case) is run and read. Battery state: core and DOS complete (earlier messages); line numbers, integer parameters, STR$, USB SHAPE, V1.04 on HSDC, USB AIBO/CLS and CARD done; V1.04 tape load and USB SHAPE are inconclusive (see Not verified).

- Line numbers: 0, 1 and 65534 accepted; 65536 wraps to line 0; -1 gives ERR 27; GOTO 0 gives ERR 46. Line 65535 corrupts the screen and hangs the machine (rerun C2430); line 1.5 resets the machine (C2198, C2429). RUN of line 65534 prints 7.
- FORMAT: -0.5 and 15.5 give ERR 6; 0.5 acts as FORMAT 0 (PRINT 12345 prints *); 5.9 acts as FORMAT 5.
- STR$: STR$(5)+STR$(6) prints 5, LEN 1 (variable and direct expression alike).
- V1.04 on HSDC without signal: BAUD (all argument forms) and PLOAD/DLOAD without argument wait with no return; PLOAD/DLOAD with 1, string or () give ERR 42; PSAVE and DSAVE return at once; PSAVE 1 ERR 52, PSAVE "A" and PSAVE () ERR 9, PSAVE A$ ERR 54; DSAVE 1 and "A" ERR 42. I%=3 gives ERR 27. DSAVE with variables or an array opens the Windows "Confirm Save As" dialog unless a tape file is set (C2427, C2428 with tape: return).
- USB AIBO prints the dedication text; bad arguments (X, 1, (), 1,2) give INVALID PARAMETER. USB CLS clears the screen; extra arguments give UNACCEPTABLE LINE END OR NON-EXECUTABLE STATEMENT.
- CARD (box): S1 accepted; S0, S5, S9, S, X, 1, (), S(1) SYNTAX ERROR; S4 selects the 80-column board; S1 S2 and S1,2 ERR 42; T0, T8, T9, T NO THERMAL PRINTER CARD; P0 prints <NO-SUCH-COMMAND>; P11 accepted; P12 and P SYNTAX ERROR; B0, B3 accepted, B4 SYNTAX ERROR, B prints 0; V MEMORY NOT MATCH; Q accepted silently; CARD M prints O.K.

## Files (md5)

- data/sources/comx35/coverage_rulet_more.csv 68642604dfd46ffc6bb6cc258016cbd3
- tools/testsuite/gen_comx35_rulet_more_cases.py 7b324ba9cbc35aa03d35a754c9a2e35e

## Decisions to log

- 2026-12-27: B33 read; reruns C2427-C2432 appended to the generator.

## Not verified

- POKE and PEEK parameter types (C2207-C2212): POKE 20000 gives ERR 5 on the bare PAL machine (also 19000 and 19500); the rerun C2432 scrolled off the 17500 and 18000 results. Need a writable address from you.
- USB SHAPE: every hexadecimal string tried (16 digits, 10, 18) gives UNACCEPTABLE CHARACTER IN HEXADECIMAL NUMBER. Need the exact argument syntax.
- V1.04 box tape (C2251-C2257 producers, C2303-C2314 consumers): PSAVE and DSAVE complete without dialog; PLOAD and DLOAD from the tape file do not load anything (consumers with the tape mounted behave as without). Whether the producers write tape.wav is not checked (Emma folder not reachable from the shell).
- HSDC pointers after the failed PLOAD (C2302): the command waits; pointers not read. Plotter and thermal printer cases: need syntax from you.

## Contradictions

None found.
