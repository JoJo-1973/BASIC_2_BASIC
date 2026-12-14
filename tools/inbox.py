#!/usr/bin/env python3
"""The only tool you need for the messages between chats (docs/_inbox/<slug>/*.md).
  python tools/inbox.py                 overview: open messages of every chat + structure problems
  python tools/inbox.py <slug>          reads your open messages IN FULL, checks them, notes that you have seen them
  python tools/inbox.py <slug> --close  closes (status: done, moved to _done/<slug>/) exactly the messages you have seen
                                        and that have not changed since; messages that arrived later stay open
  python tools/inbox.py <slug> --close <file> [<file>...]   the same, only for the files named
Closing never touches a message you have not read with the second command. Slugs: docs/rules/chat-messages.md."""
import os, re, sys, json, hashlib, glob, datetime, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOX = os.path.join(ROOT, 'docs', '_inbox')
SEEN = os.path.join(BOX, '_seen')
def read(p): return open(p, encoding='utf-8', errors='replace').read()
def md5(p): return hashlib.md5(open(p, 'rb').read()).hexdigest()
def head(path):
    t = read(path); d = {}
    if t.startswith('---'):
        for l in t[3:t.find('\n---', 3)].split('\n'):
            m = re.match(r'(\w+): (.*)', l)
            if m: d[m.group(1)] = m.group(2).strip()
    return d
def slugs():
    return sorted(d for d in os.listdir(BOX) if os.path.isdir(os.path.join(BOX, d)) and not d.startswith('_'))
def open_files(s):
    out = []
    for f in sorted(os.listdir(os.path.join(BOX, s))):
        if f.endswith('.md') and head(os.path.join(BOX, s, f)).get('status', 'open') == 'open': out.append(f)
    return out
def late(h):
    try: return (datetime.date.today() - datetime.date.fromisoformat(h.get('date', ''))).days > 14
    except ValueError: return False
def structure(only=None, quiet=False):
    bad = 0
    for dp, dn, fn in os.walk(BOX):
        rel = os.path.relpath(dp, BOX).replace('\\', '/')
        if rel == '.' or rel.startswith('_seen'): continue
        parts = rel.split('/'); done = parts[0] == '_done'
        if done and len(parts) < 2: continue
        slug = parts[1] if done else parts[0]
        if only and slug != only: continue
        for f in sorted(fn):
            if not f.endswith('.md'): continue
            h = head(os.path.join(dp, f)); p = rel + '/' + f; msg = None
            if not h: msg = 'NO FRONT MATTER'
            elif h.get('to') != slug: msg = 'FOLDER/TO MISMATCH to=' + str(h.get('to'))
            elif h.get('status') not in ('open', 'done'): msg = 'ODD STATUS ' + str(h.get('status'))
            elif done and h['status'] == 'open': msg = 'OPEN IN _done'
            elif not done and h['status'] == 'done': msg = 'DONE NOT MOVED'
            if msg: print('PROBLEM', msg, p); bad += 1
    return bad
def decision_numbers():
    nums = set()
    files = [os.path.join(ROOT, 'docs', 'DECISIONS.md')] + glob.glob(os.path.join(ROOT, 'docs', 'decisions', '*.md')) + glob.glob(os.path.join(ROOT, 'docs', 'archive', 'DECISIONS_superseded_*.md'))
    for f in files:
        if os.path.isfile(f): nums |= set(re.findall(r'^D-(\d{4}) \|', read(f), re.M))
    return nums
def has_decisions(p):
    m = re.search(r'^## Decisions to log\s*\n(.*?)(?=^## |\Z)', read(p), re.M | re.S)
    if not m: return False
    b = m.group(1).strip().lower()
    return bool(b) and not b.startswith('none') and b not in ('-', 'n/a')
def seen_load(s):
    try: return json.load(open(os.path.join(SEEN, s + '.json')))
    except (OSError, ValueError): return {}
def seen_save(s, d):
    os.makedirs(SEEN, exist_ok=True); p = os.path.join(SEEN, s + '.json')
    open(p + '.new', 'w').write(json.dumps(d, indent=1, sort_keys=True)); os.replace(p + '.new', p)
def close(s, names):
    seen = seen_load(s); inbox = open_files(s); rc = 0
    pick = names or [f for f in inbox if f in seen]
    for n in pick:
        n = os.path.basename(n); p = os.path.join(BOX, s, n)
        if n not in inbox: print('NOT CLOSED %s: not an open message of %s' % (n, s)); rc = 1; continue
        if seen.get(n) != md5(p): print('NOT CLOSED %s: not read yet (or changed since): run "python tools/inbox.py %s" first' % (n, s)); rc = 1; continue
        if has_decisions(p): print('  reminder: %s has decisions to log: check that they are in the decision files' % n)
        t = read(p); e = t.find('\n---', 3)
        t = t[:e].replace('status: open', 'status: done', 1) + t[e:]
        d = os.path.join(BOX, '_done', s); os.makedirs(d, exist_ok=True)
        open(p + '.new', 'w', encoding='utf-8', newline='').write(t); os.replace(p + '.new', p); os.replace(p, os.path.join(d, n))
        seen.pop(n, None); print('closed', n)
    seen_save(s, seen)
    left = open_files(s)
    print('%d message(s) still open for %s%s' % (len(left), s, (': ' + ', '.join(left)) if left else ''))
    return rc
def show(s):
    files = open_files(s); seen = seen_load(s); nums = decision_numbers()
    if not files: print('%s: no open messages' % s)
    for f in files:
        p = os.path.join(BOX, s, f); h = head(p)
        print('=' * 78); print('%s%s' % (f, '   *** LATE (open > 14 days) ***' if late(h) else '')); print('=' * 78); print(read(p).rstrip())
        for n in sorted(set(re.findall(r'D-(\d{4})', read(p)))):
            if n not in nums: print('  [check] %s cites D-%s, which is not in the decision files' % (f, n))
        seen[f] = md5(p)
    seen_save(s, seen)
    dec = [f for f in files if has_decisions(os.path.join(BOX, s, f))]
    if dec: print('*** DECISIONS TO LOG in %d message(s): %s\n*** Log them in docs/DECISIONS.md and check with grep BEFORE you close the messages.' % (len(dec), ', '.join(dec)))
    bad = structure(s)
    dc = os.path.join(ROOT, 'tools', 'docs_check.py')
    if os.path.isfile(dc):
        r = subprocess.run([sys.executable, dc], capture_output=True, text=True, cwd=ROOT)
        print('docs_check: ' + ([l for l in (r.stdout + '\n' + r.stderr).split('\n') if l.strip()] or ['?'])[-1])
    print('-' * 78)
    if files:
        print('Read %d message(s). Act on them, then close them with:  python tools/inbox.py %s --close' % (len(files), s))
        print('(only the messages shown above are closed; mail arriving later stays open. Run the tool again before you report.)')
    print('structure problems for %s: %d' % (s, bad))
def overview():
    n = 0
    for s in slugs():
        rows = []
        for f in open_files(s):
            h = head(os.path.join(BOX, s, f))
            rows.append('  %s  from %-14s %-8s %s%s' % (h.get('date', '?'), h.get('from', '?'), h.get('type', '?'), f, ' LATE' if late(h) else ''))
        if rows: print('%s: %d open' % (s, len(rows))); print('\n'.join(rows)); n += len(rows)
    print('%d open messages' % n if n else 'no open messages')
    bad = structure(); print('structure problems: %d' % bad)
a = sys.argv[1:]
if not os.path.isdir(BOX): print('no docs/_inbox'); sys.exit(2)
if not a: overview()
elif a[0] == '--check': sys.exit(1 if structure(a[1] if len(a) > 1 else None) else 0)
elif a[0] not in slugs(): print('no inbox folder for "%s" (known: %s)' % (a[0], ', '.join(slugs()))); sys.exit(2)
elif len(a) > 1 and a[1] == '--close': sys.exit(close(a[0], a[2:]))
else: show(a[0])
