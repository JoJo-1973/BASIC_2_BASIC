#!/usr/bin/env python3
"""Checks on the documentation. Read-only. Prints only violations; exit code 1 if there are any.
  1. every .md file of the project is listed in docs/INDEX.md (docs/INDEX.md is made by tools/docs_index.py)
  2. every .md under docs/ (not archive, _inventory, _inbox) has the front matter fields owner, scope, status, last_review, cap
  3. no such file is over its cap (default 15 KB)
  4. relative Markdown links and `backticked` paths that start with a project folder point to an existing file or folder
  5. docs/DECISIONS.md: lines D-NNNN | date | chat | summary | link, numbers consecutive, dates valid
  6. PROJECT.md is at most 15 KB
Usage: python tools/docs_check.py        (from anywhere; checks the project that contains this script)"""
import os, re, sys, datetime, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {'.git', '__pycache__', 'node_modules', '_preview'}
LOOSE = ('docs/archive/', 'docs/_inventory/', 'docs/_inbox/')
bad = []
warn = []
import time
def err(path, msg): bad.append('%s: %s' % (path, msg))

def all_md():
    out = []
    for dp, dn, fn in os.walk(ROOT):
        rel = os.path.relpath(dp, ROOT).replace('\\', '/')
        dn[:] = [d for d in dn if d not in SKIP_DIRS and not (d == 'site' and rel == '.') and not (rel == '.' and d in ('LICENSES', '.claude', '_to_delete')) and not (rel == 'tools/emulators' and d == 'external')]   # third-party emulators: not ours, not in the repository
        for f in fn:
            if f.lower().endswith('.md'):
                out.append(os.path.normpath(os.path.join(rel, f)).replace('\\', '/'))
    return sorted(out)

files = all_md()
index = ''.join(open(os.path.join(ROOT, n), encoding='utf-8').read() for n in ['docs/INDEX.md', 'docs/INDEX_sources.md', 'docs/INDEX_archive.md', 'docs/INDEX_systems.md', 'docs/INDEX_decisions.md'] if os.path.exists(os.path.join(ROOT, n)))
listed = set(re.findall(r'^\| ([^|]+?) \|', index, re.M))
for p in files:
    if p not in listed and not p.startswith(('docs/_inventory/', 'docs/_inbox/')): err(p, 'not in docs/INDEX.md (run tools/docs_inventory.py and tools/docs_index.py)')

def front(t):
    if not t.startswith('---'): return None
    end = t.find('\n---', 3)
    d = {}
    for l in t[3:end].split('\n'):
        m = re.match(r'(\w+): (.*)', l)
        if m: d[m.group(1)] = m.group(2).strip()
    return d

GENERATED = {'static/search_index.js'}   # written by build_site.py into the site folder
PATHRE = re.compile(r'^(docs|tools|tests|data|taxonomy|templates|static)/[A-Za-z0-9_.\-/]+$')
def exists(rel):
    return os.path.exists(os.path.join(ROOT, rel.rstrip('/')))

for p in files:
    if p.startswith('docs/_inbox/'): continue   # messages are working files and move while the chats work
    full = os.path.join(ROOT, p)
    try: t = open(full, encoding='utf-8', errors='replace').read()
    except FileNotFoundError: continue
    if p.startswith('docs/') and not p.startswith(LOOSE) and p != 'docs/TEMPLATE_DOSSIER.md':
        fm = front(t)
        if fm is None: err(p, 'no front matter')
        else:
            for k in ('owner', 'scope', 'status', 'last_review', 'cap'):
                if k not in fm: err(p, 'front matter lacks %s' % k)
            m = re.match(r'(\d+)\s*KB', fm.get('cap', ''))
            cap = int(m.group(1)) * 1024 if m else 15 * 1024
            size = len(t.encode('utf-8'))
            if cap * 0.8 < size <= cap: warn.append('%s: %d%% of its cap (%d of %d bytes): plan the split' % (p, size * 100 // cap, size, cap))
            try:
                if (datetime.date.today() - datetime.date.fromisoformat(fm.get('last_review', ''))).days > 120: warn.append('%s: last_review older than 120 days' % p)
            except ValueError: err(p, 'last_review is not a date YYYY-MM-DD')
            if len(t.encode('utf-8')) > cap: err(p, 'over its cap (%d bytes > %d)' % (len(t.encode('utf-8')), cap))
            if 'generated_by: docs_split.py' in t[:600] or 'moved verbatim from PROJECT.md' in t[:1500]:
                err(p, 'still moved verbatim (phase 3 not done)')
    if p.startswith('docs/archive/') or p.startswith('docs/_inventory/'): continue
    if not (p.startswith('docs/') or '/' not in p): continue   # the other folders belong to their chats
    for m in re.finditer(r'\]\(([^)#\s]+)(?:#[^)]*)?\)', t):
        l = m.group(1)
        if re.match(r'[a-z]+:', l) or l.startswith('mailto'): continue
        target = os.path.normpath(os.path.join(os.path.dirname(p), l)).replace('\\', '/')
        if not exists(target): err(p, 'broken link %s' % l)
    for m in re.finditer(r'`([^`\n]+)`', t):
        s = m.group(1).strip()
        if PATHRE.match(s) and not any(c in s for c in '*<>{}') and '...' not in s and s not in GENERATED:
            if p.startswith('docs/_inbox/'): continue
            if not exists(s): err(p, 'path does not exist: %s' % s)

# decisions: docs/DECISIONS.md, docs/decisions/*.md and the superseded archive hold every D-NNNN once; together they are consecutive
seen = {}
dfiles = ['docs/DECISIONS.md'] + sorted(glob.glob(os.path.join(ROOT, 'docs/decisions/*.md'))) + sorted(glob.glob(os.path.join(ROOT, 'docs/archive/DECISIONS_superseded_*.md')))
for df in dfiles:
    path = df if os.path.isabs(df) else os.path.join(ROOT, df)
    rel = os.path.relpath(path, ROOT).replace('\\', '/')
    last = 0
    for l in open(path, encoding='utf-8').read().split('\n'):
        if not l.startswith('D-'): continue
        m = re.match(r'D-(\d{4}) \| (\d{4}-\d{2}-\d{2}) \| ([^|]+) \| (.+) \| (\S.*)$', l)
        if not m: err(rel, 'bad decision line: %s' % l[:60]); continue
        k = int(m.group(1))
        if k in seen: err(rel, 'D-%04d is also in %s' % (k, seen[k]))
        seen[k] = rel
        if k < last: err(rel, 'D-%04d after D-%04d (not ascending)' % (k, last))
        last = k
        try: datetime.date.fromisoformat(m.group(2))
        except ValueError: err(rel, 'bad date in D-%04d' % k)
for k in range(1, max(seen) + 1 if seen else 1):
    if k not in seen: err('docs/decisions', 'D-%04d is in no file' % k)

if os.path.getsize(os.path.join(ROOT, 'PROJECT.md')) > 15 * 1024: err('PROJECT.md', 'over 15 KB')

for b in bad: print(b)
for w in warn: print('WARNING ' + w)
print('%d violations, %d warnings, %d .md files checked' % (len(bad), len(warn), len(files)), file=sys.stderr)
sys.exit(1 if bad else 0)
