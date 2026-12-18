---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: request
re: -
status: done
---

## What

User rule of 2026-12-14 (header of the dialect page, A25): a description for each dialect, in a new field. Request for the owner of schema.sql: column `dialect.description TEXT` (NULL by default), and the chats write it. The site reads it when the column exists (it shows "description missing" and the tag otherwise). Style, uniform for all the chats: one or two sentences in English ending with a full stop, saying what the dialect is, on which machine, in which year and what distinguishes it (e.g. "The BASIC of the Apple-1 in its earliest known copy, 1976: numeric INPUT and the operator ^ do not work."). No work note ("Stage 1...") and no technical detail: those go to `dialect.notes`, which the site now shows as the section Notes under the facts.

Gaps of the header now (scratch build of the database of 13:07, 27 lines): description of all 17 dialects; Year: FX-700P, COMX V1.04, F&M V2.00, Superboard (and Expansion Box); Author: COMX V1.00, Expansion Box, Apple I Huston; COMX BASIC V1.00 (Expansion Box) is not in the genealogy (Tassonomia: no node with its dialect_code), so the page has no kind and no "Based on". The note of COMX BASIC V1.00 is "Stage 1: only the machine data is loaded (no entries yet)": wrong (94 entries), to rewrite by the COMX-35 chat.

## Decisions to log

Logged by me (A25).

## Not verified

The real site is not rebuilt.

## Contradictions

dialect.notes of COMX BASIC V1.00 ("no entries yet") against its 94 entries.
