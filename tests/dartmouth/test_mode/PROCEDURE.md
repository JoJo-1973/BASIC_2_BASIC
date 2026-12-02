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

## Result of 1/12/2026 (logs of the user)

    old pie***
    ren pie
    test
    PIE     16:11   DEC  1, 2026
    PROGRAM OVER TIME LIMIT. TEST ABORTED IN  10
    TIME   1 MINS.  4 SECS.

Second log, with LIST before TEST: the program loaded as `PIE***` is `10 GO TO 10` / `20 END` (in the user's DTSS-Win the
name PIE*** holds the loop of the file `PIE` of this folder, not a library sample), so both runs are case 11 proper:
`PROGRAM OVER TIME LIMIT. TEST ABORTED IN  10` with `IN 10`, then `TIME   1 MINS.  4 SECS.` (64 s, as the object code says);
no READY. The message appears at the first line of the loop. There is no library sample PIE***: a run of TEST with a
correct program (normal messages) was not seen.

## Control run of 1/12/2026 (third log)

    OLD PIE***  /  REN PIE  /  RUN   (the library sample prints a table of 10 approximations of pi, last 3.14159, TIME 0 SECS.)
    TEST
    CONGRATULATIONS. YOUR PROGRAM WORKS.
     YOU HAVE EARNED YOUR FIRST STRIPE AS A PROGRAMMER.
    HAND IN: THIS PAGE WITH A LIST AND A RUN.
    BE SURE YOUR NAME AND COURSE APPEARS ON IT.
    TIME   1 SECS.

With the real library sample the normal TEST messages appear (the earlier logs had a PIE*** that held the loop).
