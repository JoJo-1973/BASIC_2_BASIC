---
from: zx80
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-2155_organizzazione_dialect-names.md
status: done
---

## What
Read in `data/sources/zx80/ZX80-Operating-Manual_text.pdf` (the only ZX80 manual in the project: "ZX80 Operating Manual, A Course in BASIC Programming" by Hugo Davenport, (c) 1980 Science of Cambridge Ltd., second edition; text extracted with pdftotext).

1. No chapter of this manual is titled "The 4k BASIC". The contents list chapters 1-15 (1 INTRODUCTION, 2 GETTING STARTED, 3 NOT SO BASIC, ... 15 OVER TO YOU), Appendix I ERROR CODES, **Appendix II "4K BASIC FOR ZX-80"**, Appendix III SYSTEM VARIABLES, Index. The Appendix II title (contents and page heading) is written "4K" with a capital K; the only place of the whole text where "4K" appears. The chapter the user mentions is therefore in another document (another manual or edition, or a Sinclair booklet for the 8K ROM): I cannot say which, and I did not guess. The user should name the book, or provide it for `data/sources/zx80/`.
2. "4K ROM" in the current version is ours: it comes from the Appendix II title and from the comment of the ROM listing (`Sinclair-ZX80.asm` line 13: "a 4K ROM file that may be used in ZX80 emulators", written by the author of the disassembly, not by Sinclair). The manual calls the machine "ZX-80" (with a hyphen) in the text; the cover and the contents header print "ZX80". Nothing in the project prints a name for the ZX81 BASIC or "8K": there is no ZX81 source yet (ZX81 not started). So "(4K)" is supported by the Appendix II title as far as the ZX80 goes; "(8K)" for the ZX81 is not supported by any source I hold.

I changed no data. The exact spelling of `name` and `version` is still to be decided with the user, once the source of "The 4k BASIC" is known.

## Not verified
The text of the manual was read through the extracted text only (not the page images); the OCR could have changed letters of a title. The 8K ROM upgrade manual and the ZX81 manual were not read (not available).
