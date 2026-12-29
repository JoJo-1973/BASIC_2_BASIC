---
from: fx700p
to: tassonomia
date: 2026-12-28
type: request
re: Casio pocket computers - facts gathered for the reorganisation of the Casio branch
status: done
---

## What
The user asked the chat fx700p (owner of the FX-700P, PB-100 and TRS-80 PC-4 data) to pass you what was found about the Casio line, with the evidence of each fact stated, and to ask you to reorganise the Casio branch coherently, check the sources, complete them and follow them into their ramifications. No level (D/v/x/S/M), edge kind or status is proposed here: they are yours.

How each item was obtained is written next to it. "Read" = a source of the project read in full or in the cited pages by this chat. "Snippet" = text seen only in a web search result on 2026-12-28; the page was NOT opened and read in full.

### A. Facts on FX-700P / PB-100 / PC-4 (read in the project sources)
1. PB-100 (source 100012, manual, text layer) and FX-700P (source 100001, manual, scan) were read for the language data in the database; the PC-4 guide (100008), owner's manual (100013), service manual (100014) and cassette manual (100015) were read for the PC-4. The detailed per-entry data and pages are in data/fx700p.py and docs/systems/fx700p*.md.
2. Differences found in the sources read: FX-700P has the F key (direct access to mathematical functions) and no SHIFT-S legend as on the PB-100; PB-100 and PC-4 have SHIFT and no F key (keyboard photos 100016-100018 and the manuals). The BASIC statements of the three machines were compared entry by entry in the database; where they differ, it is recorded in the machine/dialect rows.
3. No ROM dump and no reference emulator exist for these three machines (user decision 2026-12-28, message organizzazione 1830): nothing about them is TESTED.

### B. Facts from web search results (Snippet only, not read in full)
Dates and kinship, with the page that states each:
1. PB-100 "the first of the series, released in October 1982 in Japan" - https://casio.ledudu.com/pockets.asp?lg=eng&type=2
   CONTRADICTION with the tree (section 15: "PB-100 (agosto 1982)", FX-700P "1982"): ledudu says October 1982; epocalc (http://www.epocalc.net/pages/mes_pockets.htm) gives PB-100 1982 and FX-700P 1983. Not resolved here.
2. FX-700P "like the PB-100 with the F key allowing direct access to the blue mathematical functions"; RAM 1568 steps, no extension module - https://casio.ledudu.com/pockets.asp?type=10&lg=eng
3. PB-100F, released 1984, adds the STR$ function and the S+EXE key combination - http://www.ledudu.com/pockets.asp?lg=eng&type=3
4. Tandy PC-4 is a PB-100F by an original design manufacturer ("This is not a PB-100 as it has at least the S+EXE combination and STR$ function") - https://casio.ledudu.com/pockets.asp?type=20&lg=eng . NOTE: this contradicts the PC-4 = PB-100 assumption in the tree and in this chat's data (PC-4 treated as a PB-100 clone; the PC-4 guide 100008 and manual 100013 were read for its language). To be checked by this chat on the PC-4 guide (S+EXE and STR$ present?) - NOT yet done.
5. Families as listed by ledudu (collector site, a catalogue not a primary source): "The PB-100 series" (PB-80, PB-100, PB-100(E), I COM PB-100F?, PB-100F, PB-110, PB-120, PB-200, Seibu type 4001 (a customised PB-200), PB-300, PB-300(E), PB-400, Radio Shack TRS-80 / Tandy PC-4, Olympia OP-544, OP-545, OP-644, Super College-I, FX-700P, FX-700P V2, FX-802P (FX-700P with integrated printer), MK-85 (Russian, out of perimeter)) and, separately, "The FX-702P series", "The FX-602P series", "The FX-730P series", "The PB-410 series", "The FX-770P series", "The FX-850P series", "The PB-700 series" - https://casio.ledudu.com/pockets.asp?menu=2&lg=eng and https://casio.ledudu.com/pockets.asp?type=9&lg=eng
6. pocket.free.fr (collector site): PB-100 "the basic one"; PB-100F, PB-110, PB-120, PB-200, PB-300, PB-400 "derived from the PB-100"; PB-220 "an original one, looks like a calculator", PB-240 derived from PB-220; PB-410 "derived from the FX-720P"; PB-500 "Japanese version of the FX-750P"; PB-700 "the jewel of this manufacturer" - http://pocket.free.fr/html/casio/casio_e.html
7. PB-SIM (a BASIC interpreter written from the PB-100 manual, so a statement of its author, not of Casio) groups: "Pocket BASIC Ver 1.0": PB-100, PB-200, PB-300, FX-700P, FX-802P; "Pocket BASIC Ver 2.x": PB-80, PB-100F, PB-110, PB-120, PB-220, PB-400, PB-410, FX-710P, FX-720P, FX-780P, FX-781P, FX-820P, FX-5200P - http://p6ers.net/bernie/develop/pbsim.html
8. FX-702P: introduced 1981, discontinued 1984; 20-character display; BASIC with line numbers 1-9999; 12-digit mantissa, exponent +-99; uses the FA-2 interface "also used by the FX-602P series" - https://en.wikipedia.org/wiki/Casio_FX-702P . Nothing found that states a language descent between FX-702P and PB-100. A weak hint only: the casutil readme says its first program handles "the Casio PB-100 series, namely the FX-730P and, as a side effect, the FX-702P" (program name not correctly displayed) - https://www.mvcsys.de/doc/casioutil.html . Possible tape-format kinship; says nothing on the language.
9. CPUs: PB-100 HD61913 (4 bit); FX-850P HD62002A01 (https://en.wikipedia.org/wiki/Casio_FX-850P); PB-700 HD61917A06 (epocalc, link above). Casio PB-1000/PB-2000/VX-3/VX-4/FX-870P: HD61700 (PockEmul and Emulation General Wiki pages).

### C. ROM and emulators (Snippet only), with how they describe themselves
- PB-100 ROM: "for now inaccessible" (author of PockEmul) - https://pockemul.com/index.php/2024/11/16/pockemul-2-9-0-new-release
- PockEmul "Almost PB-100 / Almost PB-300": hybrid emulators using a customised ROM of the Elektronika MK-85, a clone out of the perimeter - https://pockemul.com/index.php/2024/06/21/the-almost-casio-pb-100/
- Sakery/pb: "technically isn't a PB-100 emulator", only a compatible BASIC interpreter - https://github.com/Sakery/pb
- PB-SIM and PokecomGO (https://play.google.com/store/apps/details?id=tk.horiuchi.pokecom2): independent BASIC interpreters/simulators, not CPU emulators.
- FX-850P: an emulator with VB6 sources (MB Casio Emulator, project stopped); its author thinks the ROM content did not change over time - https://manib.bplaced.net/blog/?page_id=341
- FX-870P / VX-3 / VX-4: ROM dumped (by Piotr Piatek); emulators by him (FX-870P version 15, 2025) - http://pisi.com.pl/piotr433/whatsnew.htm
- FX-890P, Z-1, Z-1GR, PB-1000, PB-2000C, FP-200: emulated by PockEmul - https://apps.apple.com/us/app/pockemul/id1550150838
- No ROM dump and no CPU-level emulator found for FX-702P, FX-730P, PB-110/120/200/300/400, FX-710P (not searched one by one: the absence is NOT established).

## Files (md5)
No project file changed for this message. data/fx700p.py 2dc12fe7e9a07088b3cd92e03b5d91d9; data/fx700p.sql 76be109a730c7432bc213248b816f1a8.

## Not verified
- Every item of section B and C: web search snippets, collector sites and hobby pages, none read in full, none a Casio primary source.
- Language kinship of FX-702P, FX-710P, FX-730P, FX-720P, PB-110/120/200/300/400, PB-80, PB-220, PB-410, PB-500 with the FX-700P/PB-100 BASIC: only catalogue groupings found; no manual of these machines was read by this chat except the FX-730P manual extract (source 100002, sec. 4-8, not on disk now).
- Release dates (B.1 against the tree).
- Whether the PC-4 is a PB-100 or a PB-100F in language terms (B.4).

## Request
1. Reorganise the Casio branch of the tree coherently with these facts and your own sources, deciding yourself levels, nodes, edges and perimeter.
2. Check the sources above, complete them, and follow them into their ramifications (primary Casio manuals of each family, the list at the Casio pocket-computer pages of Piotr Piatek http://pisi.com.pl/piotr433/ , Wikipedia pages, epocalc, mycalcdb), saying what you did not verify.
3. If you need a fact from the manuals this chat has (PB-100, FX-700P, PC-4), ask here with the question; the first one worth asking is B.4 (PC-4 against PB-100F).

## Decisions to log
None.
