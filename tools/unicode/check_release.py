"""Check the glyphs of the database against the Unicode Character Database in data/sources/unicode/.

Read-only. Usage: python tools/unicode/check_release.py [--db basic2basic.db] [--previous DIR_WITH_OLD_UnicodeData.txt]

1. every glyph.unicode is assigned and glyph.unicode_name is its official name (or a NameAliases alias);
1b. no glyph.unicode is a Deprecated character (PropList.txt);
2. every glyph.unicode_pua is in plane 15 and its pua_name is in the registry pua-b2b.txt;
3. with --previous: characters added since the old release, and names changed (these decide which glyphs with
   no_unicode = 1 to look at again); the list of those glyphs is printed for a manual shape comparison.
Exit code 1 when a check of 1 or 2 fails.
"""
import argparse, os, sqlite3, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', 'data', 'sources', 'unicode')
sys.path.insert(0, HERE)
import pua_registry


def read_names(path):
    d = {}
    for l in open(path, encoding='utf-8'):
        f = l.split(';')
        if len(f) > 2:
            d[int(f[0], 16)] = f[1]
    return d


def read_aliases(path):
    d = {}
    for l in open(path, encoding='utf-8'):
        if l[:1] != '#' and ';' in l:
            f = l.strip().split(';')
            d.setdefault(int(f[0], 16), set()).add(f[1])
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', default=os.path.join(SRC, '..', '..', '..', 'basic2basic.db'))
    ap.add_argument('--previous')
    a = ap.parse_args()
    names = read_names(os.path.join(SRC, 'UnicodeData.txt'))
    alias = read_aliases(os.path.join(SRC, 'NameAliases.txt'))
    reg = pua_registry.names()
    c = sqlite3.connect('file:%s?mode=ro' % a.db, uri=True)
    bad = []
    for gid, u, un in c.execute('SELECT id, unicode, unicode_name FROM glyph WHERE unicode IS NOT NULL'):
        for ch in u:
            cp = ord(ch)
            if cp not in names:
                bad.append((gid, 'U+%04X' % cp, 'not assigned'))
        if len(u) == 1 and names.get(ord(u)) != un and un not in alias.get(ord(u), ()):
            bad.append((gid, 'U+%04X' % ord(u), 'name %r, official %r' % (un, names.get(ord(u)))))
    dep = set()
    for l in open(os.path.join(SRC, 'PropList.txt'), encoding='utf-8'):
        f = l.split('#')[0].split(';')
        if len(f) == 2 and f[1].strip() == 'Deprecated':
            r = f[0].strip().split('..')
            dep.update(range(int(r[0], 16), int(r[-1], 16) + 1))
    for gid, u in c.execute('SELECT id, unicode FROM glyph WHERE unicode IS NOT NULL'):
        for ch in u:
            if ord(ch) in dep:
                bad.append((gid, 'U+%04X' % ord(ch), 'deprecated (PropList.txt)'))
    for gid, p, pn in c.execute('SELECT id, unicode_pua, pua_name FROM glyph WHERE unicode_pua IS NOT NULL'):
        if not (len(p) == 1 and 0xF0000 <= ord(p) <= 0xFFFFD) or reg.get(ord(p)) != pn:
            bad.append((gid, 'U+%05X' % ord(p), 'private name %r not in the registry' % pn))
    n = c.execute('SELECT count(*) FROM glyph WHERE unicode IS NOT NULL').fetchone()[0]
    print('glyphs with a Unicode: %d, problems: %d' % (n, len(bad)))
    for b in bad:
        print('  glyph', *b)
    if a.previous:
        old = read_names(os.path.join(a.previous, 'UnicodeData.txt'))
        new = sorted(set(names) - set(old))
        chg = sorted(cp for cp in old if cp in names and old[cp] != names[cp])
        print('new characters since the previous release: %d; names changed: %d' % (len(new), len(chg)))
        for cp in chg:
            print('  U+%04X %s -> %s' % (cp, old[cp], names[cp]))
        for cp in new:
            print('  new U+%04X %s' % (cp, names[cp]))
        todo = c.execute('SELECT count(*) FROM glyph WHERE no_unicode = 1').fetchone()[0]
        print('glyphs with no_unicode = 1 to compare by shape with the new characters: %d' % todo)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
