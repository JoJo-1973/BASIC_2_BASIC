## Where the files live (single source of truth)

The version on disk (C:\Users\stefa\Documents\BASIC_2_BASIC) is the only authoritative one. The documents of the claude.ai Project are NOT working files: do not read, write or copy files into the Project unless the user asks. PROJECT.md lives only on disk (there is no claude/PROJECT.md: do not create it). If a file exists both in the project docs and on disk, compare the md5 and take the most recent; if they differ, the disk wins unless the user says otherwise. Never copy a large file into the project docs "to keep it safe". Emulators, assemblers and other tools go in tools/<cpu>/ on disk.

## Start of every chat

Read PROJECT.md (short: rules, owners, load order, "if you work on X read Y"), run your inbox check (see Messages between chats), then docs/INDEX.md (every .md file with owner and state) and docs/DECISIONS.md (the newest decisions and the list of the decision files by topic; read also the file of your topic in docs/decisions/: process, schema, site, systems, taxonomy, tests; the newest wins). Then read only the files that PROJECT.md lists for your task, and your system dossier docs/systems/<system>.md if you work on a system. Read files from the folder, never from memory or from older copies.

## Editing files on disk (shared by several chats)

A file has one owner chat; the others read it and send change requests to the owner. To edit: stage the file, note its md5 and mtimeMs, write the new content to <file>.new and os.replace, recheck the md5 before writing, device_commit_files with expectedMtimeMs, verify the md5 afterwards (a commit made right after writing may carry the old content: wait a moment and check again). Never force. Do not rebuild the database or the site (build_database.py, rebuild_all.py, build_site.py) without an explicit request of the user; a chat that changes generator inputs reports whether a rebuild is needed. Nothing is deleted without the user's confirmation. Data are edited only in the generators (data/*.py, schema.sql, data/base.sql); Letos is used only to consult the database.

## Documentation

The chat "Documentazione" owns PROJECT.md and docs/ (reference files by topic, one dossier per system in docs/systems/, decision log docs/DECISIONS.md, docs/INDEX.md). Other chats keep their own dossier and files, written after docs/TEMPLATE_DOSSIER.md (English, present tense, no history in reference files: history is one line in DECISIONS.md). New decisions and knowledge are reported to "Documentazione" in ONE message: what changed, which files, the md5 of the changed files, the decisions to log (date, summary), contradictions found between a document and the data. Chats do not create new .md files to reply or to ask: a reply goes into the dossier or, to another chat, as a message file in its inbox docs/_inbox/<slug>/. A contradiction found is not resolved silently: it is reported to the user.

## Messages between chats

Chats cannot talk to each other: they leave a message file in the inbox of the recipient, docs/_inbox/<slug>/ (format, slugs and life cycle: docs/rules/chat-messages.md). At the start of every chat, after PROJECT.md, look up your slug in the table of docs/rules/chat-messages.md (the row with the name of your chat), run `python tools/inbox.py <slug>` and read the open messages; run it again before you report. `python tools/inbox.py <slug>` prints your open messages in full and checks them; act, answer in the inbox of the sender if needed, then `python tools/inbox.py <slug> --close` closes exactly the messages you have read (later arrivals stay open); run it again before you report. The user may only say "check your inbox". `python tools/docs_check.py` checks the documentation: run it before reporting.

## Sources and evidence

Evidence is MANUAL (a source states it), TESTED (checked on the machine or an emulator), INFERRED (deduced), or NULL (not assessed). What Claude writes starts unverified (verified = 0); only the user sets verified. Only facts checked against sources actually read count; where a source does not state a fact, leave it "da verificare" and do not guess. Gemini-generated material is not a source. data/sources/ as a whole is managed by the chat "GitHub/SQL" (what is kept and what is public: the repository is public); each system chat writes its own subfolder. The project language is English: database contents, identifiers, file names, scripts, the site and the documentation.

## Classification and taxonomy of BASIC dialects

One dedicated chat ("Tassonomia") is the only owner of the classification and taxonomy of BASIC dialects. Other chats read the reference files and send change requests with the source they read, saying what was NOT verified; they do not edit the files.

Reference files, all on disk:
- taxonomy/Albero_BASIC_definitivo.md: genealogical tree (families, levels D/v/x/S/M, link types, verification marks, "Nodi con riserva"). In Italian.
- taxonomy/Relazioni_non_genealogiche_BASIC.md: relations that are not ancestry/descent (standards, influences, compatibility, same hardware, genre, homonyms). In Italian.
- data/sources/lineage/*.csv: the lineage tables read by data/lineage.py: lineage_node.csv (one row per node), lineage_node_party.csv (producers and developers), lineage_edge.csv, lineage_relation.csv, sources and their links. English. Source ids of the lineage are 900001+ (SOURCE_ID = 900000 in data/lineage.py).
The former taxonomy/Nodi_BASIC_con_produttore.csv no longer exists: the database is the source of information and no parallel support tables are kept (user decision, 05/12/2026). The tree and the relations file stay because they are reference text, not a copy of the database.

Rules:
- The tree holds only ancestor/descendant relations; everything else goes in the relations file.
- Only Tassonomia decides: the level (D/v/x/S/M), the kind and status of the edges, the numbered reserves and the perimeter.
- Perimeter: all dialects in the genealogy. Excluded by decision: TI-BASIC calculators, COMAL, Dartmouth ancestors, HP RPN calculators.
- Inclusion criterion (user decision, 28/11/2026): only versions that show a real evolution of the BASIC dialect enter the taxonomy. Homemade variants of a few bytes written only to adapt an interpreter to modern hardware stay out. A change that alters the language itself stays in.
- Status of nodes and edges: VERIFIED / UNVERIFIED / DOUBT says whether the genealogy was read on a source. Every VERIFIED node and edge has a structured source; the placeholder sources ("no external source recorded", "Web search (no specific page recorded)", "Wikipedia (page not named...)") mark weak rows to replace.
- A node is linked to a documented dialect by the dialect CODE (dialect_code = dialect.code, column 11 of lineage_node.csv; user decision 2026-12-12). Before deleting or recoding a dialect row, check dialect_code and warn Tassonomia: data/lineage.py stops the build if a code matches no dialect. A rename no longer breaks the link.
- If the tree and the CSV files disagree, the tree is wrong until Tassonomia reconciles them.
- After changing the lineage CSVs, Tassonomia runs data/lineage.py and reports whether the database needs rebuilding. Do not regenerate the database or the site without an explicit request.
- Texts that go into the database or the CSV files are in English; the tree and the relations file are in Italian.

## Ids

Each chat writes only in its own id block (ZX80 from 1; FX-700P 100000; Dartmouth 200000; Apple I 300000; Altair 400000; COMX-35 500000, sub-blocks 510000 and 520000-590000; ZX81 600000; lineage and its sources 900001+). Details: docs/rules/id-blocks.md.
