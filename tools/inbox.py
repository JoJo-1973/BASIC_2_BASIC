#!/usr/bin/env python3
"""Lists the open messages between chats (docs/_inbox/<slug>/*.md). Read-only.
Usage: python tools/inbox.py            open messages of every chat
       python tools/inbox.py <slug>     open messages for one chat (slug: see docs/rules/chat-messages.md)"""
import os, re, sys, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOX = os.path.join(ROOT, 'docs', '_inbox')
def head(path):
    t = open(path, encoding='utf-8', errors='replace').read()
    d = {}
    if t.startswith('---'):
        for l in t[3:t.find('\n---', 3)].split('\n'):
            m = re.match(r'(\w+): (.*)', l)
            if m: d[m.group(1)] = m.group(2).strip()
    return d
slugs = sorted(d for d in os.listdir(BOX) if os.path.isdir(os.path.join(BOX, d)) and not d.startswith('_')) if os.path.isdir(BOX) else []
want = sys.argv[1:] or slugs
if sys.argv[1:] and sys.argv[1] not in slugs: print('no inbox folder for "%s" (known: %s)' % (sys.argv[1], ', '.join(slugs))); sys.exit(2)
today = datetime.date.today(); n = 0
for s in want:
    rows = []
    for f in sorted(os.listdir(os.path.join(BOX, s))):
        if not f.endswith('.md'): continue
        h = head(os.path.join(BOX, s, f))
        if h.get('status', 'open') != 'open': continue
        late = ''
        try:
            if (today - datetime.date.fromisoformat(h.get('date', ''))).days > 14: late = ' LATE'
        except ValueError: pass
        rows.append('  %s  from %-14s %-8s %s%s' % (h.get('date', '?'), h.get('from', '?'), h.get('type', '?'), f, late))
    if rows:
        print('%s: %d open' % (s, len(rows))); print('\n'.join(rows)); n += len(rows)
print('%d open messages' % n if n else 'no open messages')
