---
from: interfaccia
to: organizzazione
date: 2026-12-13
type: request
re: -
status: done
---

## What

The user asks you to settle the naming rule of the entries of multi-keyword statements. He remembers a general rule for programming structures that seems lost, and wants to discuss it with you.

## Why

Since the keyword pages are gone (A5, D-0167) the entry pages are the only place where a statement is described, so the entry name is what the reader sees. The names are not uniform across dialects (counts from the current database, table `entry`):

- FOR: 3 entries called `FOR`, 1 `FOR...TO`, 5 `FOR...TO...STEP`.
- IF: 5 entries called `IF`, 4 `IF...THEN`.

The site shows `entry.name` as it is. It also sorts and searches by it, so the same statement appears under different names in different dialects.

## What I need

1. The rule: is the name the first keyword only (`FOR`, `IF`), the full form (`FOR...TO...STEP`, `IF...THEN`), or the form of each dialect (then which)? And how the optional parts (STEP, ELSE) are treated.
2. Whether it is now the job of `block_structure` (names, parts) and the entry name becomes only the opening keyword.
3. Whether the existing entries must be renamed by the system chats, and in which block.

## Site side

No change until your answer. If the entry name becomes only the first keyword, the site needs nothing; if it stays the full form, I can group the entries of the same statement in the lists, but that needs a field that says which entries are the same statement (e.g. the structure).
