# Dartmouth: PROGRAM OVER TIME LIMIT. TEST ABORTED (TEACH mode)

Case 11 of the request of the Dartmouth chat (30/11/2026). Outside the normal export: the message belongs to the TEACH
system (command TEST of DTSS-Win, [DTSS-Win_Commands.pdf]), which runs a student program under a time limit. The TEACH
test program exists only for the assignment PIE and examines the program named PIE, so the test program must be called
PIE. A plain RUN of an infinite loop never reaches this message (use STOP to end it). Result = INFERRED/observation:
expected is the text of the object code, everything else (when it triggers, the time, the flow) is TO VERIFY.

File: `PIE` (in this folder): `10 GO TO 10` / `20 END`, upper case, CR LF.

## Steps in DTSS-Win (one session, save it with Print into a log as for the other tests)

Control run (what TEST prints with a correct program; shows the normal messages and the time):

    OLD PIE***
    REN PIE
    TEST

Case 11 (infinite loop under TEST):

    OLD PIE        (the file of this folder; the name is already PIE, no REN needed)
    TEST

Note with a stopwatch how many seconds pass between pressing Enter after TEST and the message (hypothesis from the object
code: 64 seconds). If after about two minutes nothing appears, type STOP and write "no message, stopped by hand". The session log has no TIME line if STOP is used.

## What to give back

The log of the session and the stopwatch time. I read it by hand (the compare of the suite does not read TEST blocks) and report:
exact text of the message, whether it carries `IN nnn` or `nnn`, the time, what comes after it (READY? prompt back?) and what
the control run prints.
