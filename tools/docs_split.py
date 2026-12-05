#!/usr/bin/env python3
"""docs_split.py - phase 2: mechanical copy of the paragraphs of PROJECT.md into docs/.

* PROJECT.md is only READ (it stays frozen until phase 4).
* Paragraphs are copied verbatim (same text), grouped by topic, in document order.
* The set of paragraphs is verified: the multiset of md5 of all paragraphs written to docs/
  must equal the multiset of PROJECT.md. Any mismatch aborts before writing anything.
* A file that already exists and was not produced by this script is never overwritten.

Run from the project root:  python tools/docs_split.py          (dry run: verify only)
                            python tools/docs_split.py --write  (write the files)
"""
import collections, csv, hashlib, importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE) if os.path.basename(HERE) == 'tools' else os.getcwd()
spec = importlib.util.spec_from_file_location('docs_inventory', os.path.join(HERE, 'docs_inventory.py'))
inv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(inv)

MARK = '<!-- moved verbatim from PROJECT.md'
GEN = 'generated_by: docs_split.py'

# (regex on the whole heading chain, target file); the first match wins: specific rules first.
RULES = [
    (r'Dartmouth chat:', 'systems/dartmouth-verification.md'),
    (r'Punched-card|Card codes \(site\)', 'systems/dartmouth-punched-cards.md'),
    (r'Dartmouth BASIC \(editions', 'systems/dartmouth.md'),
    (r'Apple I', 'systems/apple1.md'),
    (r'> Altair', 'systems/altair.md'),
    (r'> ZX80', 'systems/zx80.md'),
    (r'> Casio FX-700P', 'systems/fx700p.md'),
    (r'COMX-35 palettes in the machine page|Machine page: firmware of expansion|Work order: Actions|'
     r'Actions page and Machines page: implemented|Machine page: standard form', 'site/machine-page.md'),
    (r'Generator status', 'site/generator-status.md'),
    (r'Redesign of the interface|Style rules and checks|Favicon|Themes of the site|Colour in character sets|'
     r'Character sets with a base|Base marks, constants', 'site/design-rules.md'),
    (r'Unicode coverage|Private code points', 'schema/glyphs-unicode-colours.md'),
    (r'Standard ASCII control names|SYS_NO_EFFECT|Loops and subroutines in memory', 'schema/control-structures-misc.md'),
    (r'Firmware section \(site\)|Firmware and procedures|Firmware access modes', 'schema/firmware.md'),
    (r'Machine page: basic facts', 'schema/machine-page.md'),
    (r'Hardware modules', 'schema/hardware-modules.md'),
    (r'Character sets and glyphs', 'schema/glyphs-unicode-colours.md'),
    (r'Sources of the lineage|> Lineage', 'schema/lineage.md'),
    (r'Open questions', 'OPEN_QUESTIONS.md'),
    (r'Typical queries', 'schema/typical-queries.md'),
    (r'Checklist: what to extract', 'rules/extraction-checklist.md'),
    (r'> 1\. Layers', 'schema/levels-and-dialects.md'),
    (r'> 2\. Lexicon', 'schema/lexicon-and-syntax.md'),
    (r'> [345]\. ', 'schema/syntax-forms-types-tree.md'),
    (r'> 6\. Tables', 'schema/fixed-tables.md'),
    (r'> Data and dialects', 'rules/data-and-dialects.md'),
    (r'> Files$', 'rules/files.md'),
    (r'> (Repository|Project language|Schema rules|Web interface|Goals)', 'rules/project-rules.md'),
]

TITLES = {
    'rules/project-intro.md': 'Project introduction (preamble of PROJECT.md)',
    'rules/project-rules.md': 'Project rules: repository, language, schema rules, web interface, goals',
    'rules/files.md': 'Files: shared-file protocol and file conventions',
    'rules/data-and-dialects.md': 'Data and dialects (mixed: to split into rules, id blocks, per-system notes)',
    'rules/extraction-checklist.md': 'Checklist: what to extract when a dump or disassembly is known',
    'schema/levels-and-dialects.md': 'Layers: dialects as stacks of layers',
    'schema/lexicon-and-syntax.md': 'Lexicon and syntax',
    'schema/syntax-forms-types-tree.md': 'Syntax forms and actions, types and parameters, syntax tree',
    'schema/fixed-tables.md': 'Tables that always exist',
    'schema/machine-page.md': 'Machine page: basic facts, colours, palettes, musical notes',
    'schema/hardware-modules.md': 'Hardware modules, dependencies and dialects as families',
    'schema/firmware.md': 'Firmware, procedures and firmware access',
    'schema/glyphs-unicode-colours.md': 'Character sets, glyphs, Unicode and colours',
    'schema/lineage.md': 'Lineage and sources of the lineage facts',
    'schema/control-structures-misc.md': 'Control structures, SYS_NO_EFFECT, ASCII control names',
    'schema/typical-queries.md': 'Typical queries',
    'systems/zx80.md': 'ZX80', 'systems/fx700p.md': 'Casio FX-700P', 'systems/apple1.md': 'Apple I BASIC',
    'systems/altair.md': 'Altair BASIC',
    'systems/dartmouth.md': 'Dartmouth BASIC (editions 1-4, Card BASIC)',
    'systems/dartmouth-verification.md': 'Dartmouth: compiler reply, test chat T001-T267, verified = 1',
    'systems/dartmouth-punched-cards.md': 'Dartmouth: punched-card codes',
    'site/generator-status.md': 'Site generator status',
    'site/design-rules.md': 'Site design: redesign, style rules, colour in character sets, favicon, themes',
    'site/machine-page.md': 'Site: machine page, actions page, firmware of expansion cards',
    'OPEN_QUESTIONS.md': 'Open questions (to verify which are still open)',
}


def target_for(chain):
    text = ' > '.join(chain[k] for k in sorted(chain))
    if len(chain) <= 1:
        return 'rules/project-intro.md'
    for rx, tgt in RULES:
        if re.search(rx, text):
            return tgt
    raise SystemExit('NO RULE for chain: ' + text)


def md5s(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def main(write):
    src = os.path.join(ROOT, 'PROJECT.md')
    raw = open(src, 'rb').read()
    paras = inv.split_paragraphs(raw.decode('utf-8').split('\n'))
    groups = collections.OrderedDict()
    for pid, (s, e, kind, chain, text) in enumerate(paras, 1):
        groups.setdefault(target_for(chain), []).append((pid, s, e, text))
    # verification BEFORE writing: what we would write == what is in PROJECT.md
    want = collections.Counter(md5s(p[4]) for p in paras)
    got = collections.Counter(md5s(t) for g in groups.values() for (_, _, _, t) in g)
    assert want == got, 'paragraph multiset differs'
    assert sum(len(g) for g in groups.values()) == len(paras)

    outputs = {}
    for tgt, items in groups.items():
        title = TITLES[tgt]
        ids = ','.join(str(i[0]) for i in items)
        body = '\n\n'.join(i[3] for i in items)
        head = ('---\nowner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)\n'
                'scope: %s; text moved verbatim from PROJECT.md, not yet consolidated\n'
                'status: draft\nlast_review: 2026-12-06\ncap: 15 KB\n%s\n---\n\n# %s\n\n'
                % (title, GEN, title))
        note = '%s (md5 %s), paragraph ids %s; phase 3 consolidates -->\n\n' % (MARK, md5s_bytes(raw), ids)
        outputs[tgt] = head + note + body + '\n'

    rows = []
    for tgt, items in groups.items():
        for (pid, s, e, t) in items:
            rows.append([pid, s, e, len(t.encode('utf-8')), tgt])
    print('%-42s %5s %8s' % ('file', 'par.', 'bytes'))
    for tgt, txt in sorted(outputs.items()):
        n = len(groups[tgt])
        b = len(txt.encode('utf-8'))
        print('%-42s %5d %8d%s' % (tgt, n, b, '  OVER CAP' if b > 15 * 1024 else ''))
    print('paragraphs: %d, multiset identical: yes' % len(paras))
    if not write:
        return
    for tgt, txt in outputs.items():
        path = os.path.join(ROOT, 'docs', tgt)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if os.path.exists(path) and GEN not in open(path, encoding='utf-8').read(400):
            raise SystemExit('refusing to overwrite a file not made by this script: ' + path)
        open(path + '.new', 'w', encoding='utf-8', newline='\n').write(txt)
        os.replace(path + '.new', path)
    inv.atomic_write_csv(os.path.join(ROOT, 'docs', '_inventory', 'split_map.csv'),
                         ['paragraph_id', 'line_from', 'line_to', 'bytes', 'target'], rows)
    # independent re-read from disk
    back = collections.Counter()
    for tgt in outputs:
        t = open(os.path.join(ROOT, 'docs', tgt), encoding='utf-8').read()
        i = t.index(MARK)
        body = t[t.index('\n\n', i) + 2:]
        for p in inv.split_paragraphs(body.split('\n')):
            back[md5s(p[4])] += 1
    assert back == want, 'verification after writing FAILED'
    print('verified after writing: identical to PROJECT.md (%d paragraphs)' % sum(back.values()))


def md5s_bytes(b):
    return hashlib.md5(b).hexdigest()


if __name__ == '__main__':
    main('--write' in sys.argv)
