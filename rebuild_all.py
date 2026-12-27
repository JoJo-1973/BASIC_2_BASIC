"""BASIC 2 BASIC - rebuilds everything from scratch.

Runs, in order:
    1. every data source in data/*.py   (each writes its own data/*.sql)
    2. build_database.py                 (rebuilds basic2basic.db from schema.sql and data/*.sql)
    3. build_site.py                     (rebuilds site/ from the database)
    4. tools/unicode/check_release.py    (read-only check of the Unicode code points of the glyphs against the
                                          Unicode Character Database; the result is printed, a failure does not stop
                                          the rebuild)
    5. tools/charsets/build_charset.py --all (regenerates charsets/: fonts, documentation sheets and mapping files of
                                          every character set; local output, not committed; a failure does not stop
                                          the rebuild)
    6. tools/docs_manuals.py             (regenerates data/sources/MANUALS.md, the local inventory of manuals and
                                          datasheets, from data/sources/ and the table source; reports whether it changed;
                                          never stops the rebuild)
    7. tools/docs_check.py               (read-only check of the documentation; its output is
                                          printed, a violation does not stop or fail the rebuild)
    8. tests/site_rules.py site          (rules of the site; with the site only: the lines go to site_check.txt, a count
                                          per rule is printed, a violation does not stop the rebuild)

Usage:
    python rebuild_all.py            -> everything
    python rebuild_all.py --no-site  -> data and database only

Disconnect the database in Letos before running it: build_database.py empties
and refills basic2basic.db.
"""

import argparse
import subprocess
import sys
import time
from pathlib import Path

FOLDER = Path(__file__).resolve().parent


def run(label, script, *args):
    print(f"\n=== {label}", flush=True)
    start = time.time()
    result = subprocess.run([sys.executable, str(script), *args], cwd=FOLDER)
    if result.returncode != 0:
        print(f"\nStopped: {script.relative_to(FOLDER)} failed (exit code {result.returncode}).", file=sys.stderr)
        sys.exit(result.returncode)
    print(f"    done in {time.time() - start:.1f} s", flush=True)


def check_unicode():
    """Check the Unicode code points of the glyphs (read-only); print the result; never stops the rebuild."""
    print("\n=== Unicode check (tools/unicode/check_release.py)", flush=True)
    result = subprocess.run([sys.executable, str(FOLDER / "tools" / "unicode" / "check_release.py")], cwd=FOLDER)
    if result.returncode != 0:
        print("    The Unicode check found problems (see above): report them to the chat Unicode.", flush=True)


def build_charsets():
    """Regenerate charsets/ (fonts, sheets and mapping files of every character set); never stops the rebuild."""
    print("\n=== Character sets (tools/charsets/build_charset.py --all)", flush=True)
    start = time.time()
    result = subprocess.run([sys.executable, str(FOLDER / "tools" / "charsets" / "build_charset.py"), "--all"], cwd=FOLDER)
    if result.returncode != 0:
        print("    The character sets could not all be generated (see above): report it to the chat Unicode.", flush=True)
    else:
        print(f"    done in {time.time() - start:.1f} s", flush=True)


def refresh_manuals():
    """Regenerate data/sources/MANUALS.md and say whether it changed; never stops the rebuild."""
    print("\n=== Manuals inventory (data/sources/MANUALS.md)", flush=True)
    target = FOLDER / "data" / "sources" / "MANUALS.md"
    before = target.read_bytes() if target.exists() else None
    result = subprocess.run([sys.executable, str(FOLDER / "tools" / "docs_manuals.py")], cwd=FOLDER)
    if result.returncode != 0:
        print("    The inventory could not be regenerated (see above); the old file stays.", flush=True)
        return
    after = target.read_bytes() if target.exists() else None
    if before is None:
        print("    Inventory created.", flush=True)
    elif before == after:
        print("    Inventory unchanged.", flush=True)
    else:
        print("    Inventory CHANGED (documents added, moved or removed, or sources of kind MANUAL changed): tell Documentazione to check it.", flush=True)


def check_docs():
    """Run the documentation check and print its output; never stops the rebuild."""
    print("\n=== Documentation check", flush=True)
    result = subprocess.run([sys.executable, str(FOLDER / "tools" / "docs_check.py")], cwd=FOLDER)
    if result.returncode != 0:
        print("    Documentation check found violations (see above): fix them or report them to the owner chat.", flush=True)


def check_site():
    """Run the rules of the site (tests/site_rules.py) on site/; the lines go to site_check.txt and a count per rule
    is printed; never stops the rebuild (the violations are data gaps for the chats that own the data)."""
    print("\n=== Site check (tests/site_rules.py)", flush=True)
    start = time.time()
    result = subprocess.run([sys.executable, str(FOLDER / "tests" / "site_rules.py"), str(FOLDER / "site")],
                            cwd=FOLDER, capture_output=True, text=True)
    lines = [ln for ln in result.stdout.splitlines() if ln.strip()]
    summary_line = lines[-1] if lines else "no output"
    violations = [ln for ln in lines[:-1] if " " in ln]
    (FOLDER / "site_check.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    if result.returncode not in (0, 1):
        print(f"    The check failed (exit code {result.returncode}): {result.stderr.strip()[-300:]}", flush=True)
        return
    counts = {}
    for ln in violations:
        rule = ln.split(" ", 1)[0]
        counts[rule] = counts.get(rule, 0) + 1
    for rule in sorted(counts):
        print(f"    {rule}: {counts[rule]}", flush=True)
    print(f"    {summary_line}; the lines are in site_check.txt ({time.time() - start:.1f} s)", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-site", action="store_true", help="do not rebuild the site")
    args = ap.parse_args()

    sources = sorted((FOLDER / "data").glob("*.py"))
    if not sources:
        print("No data sources found in data/.", file=sys.stderr)
    for source in sources:
        run(f"Data: {source.name}", source)

    run("Database", FOLDER / "build_database.py")
    if not args.no_site:
        run("Site", FOLDER / "build_site.py")

    check_unicode()
    build_charsets()
    refresh_manuals()
    check_docs()
    if not args.no_site:
        check_site()

    print("\nEverything rebuilt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
