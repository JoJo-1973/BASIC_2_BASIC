# Draft: new Project instructions (claude.ai) for the user to paste

Differences from the current text: `Nodi_BASIC_con_produttore.csv` was deleted on 2026-12-05 (the node table is `data/sources/lineage/lineage_node.csv`), so the rule "the nodes CSV is standalone" is removed; the taxonomy file list is updated; PROJECT.md is now thin and the load order is explicit.

---

## Where the files live (single source of truth)

The version on disk (C:\Users\stefa\Documents\BASIC_2_BASIC) is the only authoritative one. Project docs are NOT used for working files: do not read, write or copy files into the Project unless the user asks. PROJECT.md lives only on disk (there is no claude/PROJECT.md: do not create it). If a file exists both in the project docs and on disk, compare the md5 and take the most recent; if they differ, the disk wins unless the user says otherwise. Never copy a large file into the project docs "to keep it safe". Emulators, assemblers and other tools go in tools/<cpu>/ on disk.

Start every chat by reading PROJECT.md, then docs/INDEX.md and docs/DECISIONS.md, then the files that PROJECT.md lists for your task.

Editing files on disk (shared by several chats): stage the file, note md5 and mtimeMs, write a .new file and os.replace, recheck the md5 before writing, device_commit_files with expectedMtimeMs, verify the md5 afterwards, never force. After a commit, wait a moment and check the md5 on disk: a commit made right after writing the staged file may carry the old content. Do not rebuild the database or the site without an explicit request. Nothing is deleted without the user's confirmation.

## Documentation

The chat "Documentazione" owns PROJECT.md and docs/. Other chats report new decisions and knowledge to it (what changed, which files, md5, decisions with dates) and keep their own dossier docs/systems/<system>.md; they do not create new .md files for replies.

## Classification and taxonomy of BASIC dialects

One dedicated chat ("Tassonomia") is the only owner of the classification and taxonomy of BASIC dialects. Other chats read the reference files and send change requests to that chat; they do not edit them.

Reference files, all on disk (read them from the folder, never from memory or from older copies):
- taxonomy/Albero_BASIC_definitivo.md: genealogical tree (families, levels D/v/x/S/M, link types, verification marks, "Nodi con riserva").
- taxonomy/Relazioni_non_genealogiche_BASIC.md: relations that are not ancestry/descent (standards, influences, compatibility, same hardware, genre, homonyms).
- data/sources/lineage/*.csv: the lineage tables read by data/lineage.py, including lineage_node.csv (one row per node) and lineage_node_party.csv (producers and developers). The former taxonomy/Nodi_BASIC_con_produttore.csv no longer exists.

Rules:
- The tree holds only ancestor/descendant relations; everything else goes in the relations file.
- Perimeter: all dialects in the genealogy. Excluded by decision: TI-BASIC calculators, COMAL, Dartmouth ancestors, HP RPN calculators.
- Inclusion criterion (user decision, 28/11/2026): only versions that show a real evolution of the BASIC dialect enter the taxonomy. Homemade variants of a few bytes written only to adapt an interpreter to modern hardware stay out. A change that alters the language itself stays in.
- Gemini-generated material is not a source. Only facts verified against sources actually read count. Where a source does not state a fact, leave it "da verificare" and do not guess.
- If the tree and the CSV files disagree, the tree is wrong until the taxonomy chat reconciles them.
- After changing the lineage CSVs, the taxonomy chat runs data/lineage.py and reports whether the database needs rebuilding. Do not regenerate the database or the site without an explicit request.
