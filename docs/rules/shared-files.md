---
owner: chat "Documentazione"
scope: where the files live and the protocol for files shared by several chats (md5, staging, commit, no forcing, no rebuild); not the list of files
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Shared files: where they live and how they are edited

Sources: the Project instructions (claude.ai), the "Where the files live" decision of the editor (2026-11-28, from PROJECT.md) and the brief of the chat "Organizzazione del database" (2026-12-06). The protocol is not written anywhere else in PROJECT.md.

## Where the files live

- The version on disk (`C:\Users\stefa\Documents\BASIC_2_BASIC`) is the only authoritative one.
- The documents of the claude.ai Project are **not** working files: do not read, write or copy files into the Project unless the user asks.
- `PROJECT.md` lives only on disk. There is no `claude/PROJECT.md`: do not create it.
- A file that exists both in the Project docs and on disk: compare the md5 and take the most recent; if they differ, the disk wins unless the user says otherwise.
- Never copy a large file into the Project docs "to keep it safe".
- A file too large to rewrite from a chat, or that would be rewritten on disk anyway: (1) update the disk copy first, comparing its md5 with the last Project version plus the pending changes; (2) propose to the user to delete the doc from the Project (nothing is deleted without the user's confirmation; the Project docs are not working files); (3) from then on use only the disk copy. Never keep two copies.
- Assemblers and other tools go in `tools/<cpu>/` on disk. The shared emulator framework is `tools/emulators/` (chat Emulatori); third-party emulators are installed by the user in `tools/emulators/external/` and never enter the repository.

## Editing a file on disk

A file can be edited by several chats, so:

1. Stage the file; note its md5 and `mtimeMs`.
2. Prepare the new content next to it (scripts write `<file>.new`, then `os.replace`).
3. Recheck the md5 on disk immediately before writing.
4. Commit with `expectedMtimeMs` (`device_commit_files`).
5. Verify the md5 afterwards. A commit made right after writing the staged file may carry the old content: wait a moment and check again.
6. **Never force.** If the file changed, merge against the new content or ask the user.

## No rebuild without a request

- Do not rebuild the database (`build_database.py`, `rebuild_all.py`) or the site (`build_site.py`) without an explicit request of the user.
- A chat that changes inputs of the generators (for example the lineage CSV files) reports whether the database needs rebuilding; it does not rebuild it.

## Git in the device shell (D-0450)

The device shell cannot delete files, so a git command that writes in `.git/` can leave a stale `.git/index.lock` that blocks GitHub Desktop (it happened on 2026-12-25). In the device shell use only commands that do not write there: `git ls-files`, `git log`, `git show`, `git cat-file`, `git check-ignore --no-index`, `git --no-optional-locks status` and `git --no-optional-locks diff`. Never `git add`, `commit`, `stash`, `checkout`, `reset`, `pull`, `fetch`, `gc`, nor plain `git status` (it may refresh the index). Commits are made only by the user with GitHub Desktop. A chat that finds a stale `.git/*.lock` tells the user and the chat GitHub/SQL; it does not retry or delete it.

## Ownership

- A file has one owner chat; the others read it and send change requests to the owner.
- The owners of files and folders are listed in `docs/INDEX.md`.
