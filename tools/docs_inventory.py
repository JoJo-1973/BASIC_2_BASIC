#!/usr/bin/env python3
"""docs_inventory.py - phase 0 of the documentation reorganization.

Read-only on the project: it never modifies PROJECT.md or any data file.
It writes two CSV files (UTF-8 with BOM, ';' separator, for Excel) and a
short summary into docs/_inventory/:

  paragraphs_PROJECT_md.csv   every paragraph of PROJECT.md with a proposed destination
  md_files.csv                every .md file of the project with a proposed destination

Run from the project root:   python tools/docs_inventory.py
The destinations are PROPOSALS (column 'confidence'): the user reviews them.
"""
import csv, hashlib, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')) \
    if os.path.basename(os.path.dirname(os.path.abspath(__file__))) == 'tools' else os.getcwd()
OUT = os.path.join(ROOT, 'docs', '_inventory')
SKIP_DIRS = {'.git', '_done', '__pycache__', 'site', '_preview', '_inventory', 'node_modules'}

SYSTEMS = {
    'dartmouth': r'dartmouth|card basic|punched|card codes|ge-?235|dtss',
    'apple1': r'apple i\b|apple 1|apple-1|pom1',
    'altair': r'altair',
    'zx80': r'zx ?80',
    'fx700p': r'fx-?700p|casio',
    'comx35': r'comx|superboard|pl-?80',
}


def md5(b):
    return hashlib.md5(b).hexdigest()


def atomic_write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.new'
    with open(tmp, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f, delimiter=';', quoting=csv.QUOTE_MINIMAL)
        w.writerow(header)
        w.writerows(rows)
    os.replace(tmp, path)


# ---------------------------------------------------------------- PROJECT.md
# (regex on the heading chain, destination, confidence); first match wins.
HEAD_RULES = [
    (r'COMX-35 palettes in the machine page', 'site', 'alta'),
    (r'Machine page: (firmware of expansion|standard form)', 'site', 'alta'),
    (r'Work order: Actions page|Actions page and Machines page: implemented', 'site', 'alta'),
    (r'Redesign of the interface|Generator status|Style rules|Favicon|Themes of the site', 'site', 'alta'),
    (r'Colour in character sets|Character sets with a base|Base marks, constants', 'site', 'media'),
    (r'Standard ASCII control names|Firmware section \(site\)|Control structures and memory pointers \(site\)|Card codes \(site\)|SYS_NO_EFFECT \(site\)', 'schema', 'media'),
    (r'Unicode coverage|Private code points', 'schema', 'alta'),
    (r'Dartmouth|Punched-card|Card codes', 'system:dartmouth', 'alta'),
    (r'Apple I', 'system:apple1', 'alta'),
    (r'Altair', 'system:altair', 'alta'),
    (r'\bZX80\b', 'system:zx80', 'alta'),
    (r'Casio FX-700P', 'system:fx700p', 'alta'),
    (r'Machine page: basic facts', 'schema', 'alta'),
    (r'Hardware modules', 'schema', 'alta'),
    (r'Character sets and glyphs', 'schema', 'alta'),
    (r'Lineage|Sources of the lineage', 'schema', 'alta'),
    (r'Firmware access modes', 'schema', 'alta'),
    (r'Firmware and procedures', 'schema', 'alta'),
    (r'Loops and subroutines in memory', 'schema', 'media'),
    (r'^\d\. |Tables that always exist|Layers|Lexicon|Syntax|Types and parameters', 'schema', 'alta'),
    (r'Checklist: what to extract', 'schema_or_rules', 'da_rivedere'),
    (r'Data and dialects', 'rules_MIXED_split', 'da_rivedere'),
    (r'Repository|Project language|Schema rules|Web interface|^Files|Goals', 'rules', 'alta'),
    (r'Typical queries', 'schema_or_rules', 'da_rivedere'),
    (r'Open questions', 'registry_verify_open', 'da_rivedere'),
]

DATE_RE = re.compile(r'\b(20\d\d-\d\d-\d\d|\d\d/\d\d/20\d\d|\d\d/\d\d/\d\d)\b')
CHRONICLE_RE = re.compile(r'\b(done|implemented|to build|registered|reply from|fix after|work order)\b', re.I)


def split_paragraphs(lines):
    """Yield (start, end, kind, heading_chain, text). Lines are 1-based.
    Blocks are separated by blank lines; fenced code and headings stay whole."""
    chain = {}
    i, n = 0, len(lines)
    cur = []   # list of (lineno, text)
    cur_start = None
    in_fence = False
    out = []

    def flush(chain_snapshot):
        nonlocal cur, cur_start
        if cur:
            text = '\n'.join(t for _, t in cur)
            first = cur[0][1]
            if first.startswith('#'):
                kind = 'heading'
            elif first.lstrip().startswith(('|',)):
                kind = 'table'
            elif first.lstrip().startswith(('- ', '* ', '1.')):
                kind = 'list'
            elif first.startswith('>'):
                kind = 'quote'
            elif first.startswith('```'):
                kind = 'code'
            else:
                kind = 'paragraph'
            out.append((cur[0][0], cur[-1][0], kind, dict(chain_snapshot), text))
        cur, cur_start = [], None

    for idx, line in enumerate(lines, 1):
        if line.startswith('```'):
            in_fence = not in_fence
        m = re.match(r'^(#{1,6}) (.*)$', line) if not in_fence else None
        if m:
            flush(chain)
            level = len(m.group(1))
            for k in [k for k in chain if k >= level]:
                del chain[k]
            chain[level] = m.group(2).strip()
            cur.append((idx, line))
            flush(chain)
            continue
        if not in_fence and line.strip() == '':
            flush(chain)
            continue
        cur.append((idx, line))
    flush(chain)
    return out


def classify(chain_text):
    for rx, dest, conf in HEAD_RULES:
        if re.search(rx, chain_text):
            return dest, conf
    return 'da_rivedere', 'da_rivedere'


def systems_cited(text):
    found = []
    for name, rx in SYSTEMS.items():
        c = len(re.findall(rx, text, re.I))
        if c:
            found.append('%s:%d' % (name, c))
    return ' '.join(found)


def inventory_project(path):
    raw = open(path, 'rb').read()
    text = raw.decode('utf-8')
    lines = text.split('\n')
    paras = split_paragraphs(lines)
    rows = []
    covered = 0
    for pid, (s, e, kind, chain, ptext) in enumerate(paras, 1):
        chain_text = ' > '.join(chain[k] for k in sorted(chain))
        # the section heading that decides the destination: the deepest one first
        dest, conf = 'da_rivedere', 'da_rivedere'
        for k in sorted(chain, reverse=True):
            d, c = classify(chain[k])
            if d != 'da_rivedere':
                dest, conf = d, c
                break
        if dest == 'da_rivedere':
            if len(chain) <= 1:   # only the H1 title: preamble of the file
                dest, conf = 'rules_PROJECT_thin', 'media'   # preamble before the first heading
            else:
                d, c = classify(chain_text)
                dest, conf = d, c
        # prose that mentions a different system than the destination: flag it
        cited = systems_cited(ptext)
        b = len(ptext.encode('utf-8'))
        covered += b
        flags = []
        if DATE_RE.search(ptext) or DATE_RE.search(chain_text):
            flags.append('data')
        if CHRONICLE_RE.search(ptext) or CHRONICLE_RE.search(chain_text):
            flags.append('cronaca')
        if dest.startswith('system:') is False and dest in ('schema', 'rules', 'site') and cited:
            others = [x.split(':')[0] for x in cited.split()]
            if len(others) >= 1 and conf == 'alta' and any(int(x.split(':')[1]) >= 3 for x in cited.split()):
                flags.append('cita_sistemi')
        preview = re.sub(r'\s+', ' ', ptext)[:110]
        rows.append([pid, s, e, b, kind, chain_text, dest, conf, cited, ' '.join(flags),
                     md5(ptext.encode('utf-8')), preview])
    header = ['id', 'riga_da', 'riga_a', 'byte', 'tipo', 'intestazioni', 'destinazione_proposta',
              'confidenza', 'sistemi_citati', 'segnalazioni', 'md5_paragrafo', 'anteprima']
    return header, rows, raw, paras


# ----------------------------------------------------------------- .md files
FILE_RULES = [
    (r'^PROJECT\.md$', 'Documentazione', 'PROJECT.md -> thin + docs/', 'riorganizzare', 'in corso'),
    (r'^README\.md$', 'Documentazione', 'rules (README del repository)', 'resta, indicizzare', 'attivo'),
    (r'^docs/STYLE_SITE\.md$', 'Interfaccia web', 'docs/site/', 'migra in docs/site/', 'attivo'),
    (r'^data/sources/comx35/COMX_request_to_', 'comx35', 'systems/comx35 (decisioni da assorbire)',
     'archive dopo assorbimento (con conferma utente)', 'da_assorbire'),
    (r'^data/sources/comx35/COMX_(rollout_plan|database_insertion_plan|palette_schema_proposal)',
     'comx35', 'systems/comx35 (piani eseguiti nella sostanza)', 'archivio con conferma utente', 'eseguito'),
    (r'^data/sources/comx35/COMX_BASIC_V1\.00_syntax_draft', 'comx35', 'systems/comx35 (bozza)', 'verificare, poi decidere', 'bozza'),
    (r'^data/sources/comx35/COMX_(rom_images_inventory|new_manuals_inventory|web_sources_notes)',
     'comx35', 'systems/comx35 (inventari)', 'resta, da aggiornare', 'da_aggiornare'),
    (r'^data/sources/comx35/', 'comx35', 'systems/comx35 (analisi, link)', 'resta, linkare dal dossier', 'attivo'),
    (r'^data/sources/altair/', 'altair', 'systems/altair (analisi, link)', 'resta, linkare dal dossier', 'attivo'),
    (r'^data/sources/dartmouth/', 'dartmouth', 'systems/dartmouth (analisi, link)', 'resta, linkare dal dossier', 'attivo'),
    (r'^data/sources/lineage/', 'Tassonomia', 'schema/lineage (link)', 'resta, linkare', 'attivo'),
    (r'^taxonomy/', 'Tassonomia', 'fuori ambito (proprietario: Tassonomia)', 'resta, indicizzare', 'attivo'),
    (r'^tests/PROCEDURE\.md$', 'da_decidere', 'rules + systems (misto)', 'integrare in fase 0/3', 'da_verificare'),
    (r'^tests/dartmouth/', 'dartmouth', 'systems/dartmouth (decisioni sparse)', 'integrare in fase 0/3', 'da_verificare'),
    (r'^tests/apple1/', 'apple1', 'systems/apple1', 'resta, linkare dal dossier', 'attivo'),
    (r'^tests/fx700p/', 'fx700p', 'systems/fx700p', 'resta, linkare dal dossier', 'attivo'),
    (r'^tests/zx80/', 'zx80', 'systems/zx80', 'resta, linkare dal dossier', 'attivo'),
    (r'^tools/', 'strumenti', 'rules (README degli strumenti)', 'resta, indicizzare', 'attivo'),
    (r'^docs/', 'Documentazione', 'docs/', 'resta', 'attivo'),
]


def inventory_md_files():
    rows = []
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = sorted(d for d in dns if d not in SKIP_DIRS or (d == 'site' and dp != ROOT))
        if os.path.relpath(dp, ROOT).replace('\\', '/') == '.': dns[:] = [d for d in dns if d not in ('LICENSES', '.claude', '_to_delete')]   # verbatim licence texts (GitHub/SQL): not documentation
        if os.path.relpath(dp, ROOT).replace('\\', '/') == 'tools/emulators': dns[:] = [d for d in dns if d != 'external']   # third-party emulators: not ours, not in the repository
        if os.path.basename(dp) == '_inbox': dns[:] = []   # messages between chats are not indexed (docs/rules/chat-messages.md)
        for fn in sorted(fns):
            if not fn.lower().endswith('.md'):
                continue
            full = os.path.join(dp, fn)
            rel = os.path.relpath(full, ROOT).replace(os.sep, '/')
            raw = open(full, 'rb').read()
            txt = raw.decode('utf-8', errors='replace')
            title = ''
            for l in txt.split('\n'):
                if l.startswith('#'):
                    title = l.lstrip('# ').strip()
                    break
            n_dec = len(re.findall(r'decision|decided|decisione|decis[oa]', txt, re.I))
            n_open = len(re.findall(r'open question|to do\b|todo|da verificare|pending|TBD', txt, re.I))
            owner, dest, action, status = 'da_decidere', 'da_rivedere', 'da_rivedere', 'da_verificare'
            for rx, o, d, a, s in FILE_RULES:
                if re.search(rx, rel):
                    owner, dest, action, status = o, d, a, s
                    break
            rows.append([rel, len(raw), txt.count('\n') + 1, title[:80], owner, dest, action, status,
                         n_dec, n_open, md5(raw)])
    header = ['percorso', 'byte', 'righe', 'titolo', 'proprietario_proposto', 'destinazione_proposta',
              'azione_proposta', 'stato', 'n_decisioni', 'n_aperti', 'md5']
    return header, rows


def main():
    pj = os.path.join(ROOT, 'PROJECT.md')
    header, rows, raw, paras = inventory_project(pj)
    # integrity check: the paragraphs, re-joined, must account for every non-blank line
    nonblank = sum(1 for l in raw.decode('utf-8').split('\n') if l.strip())
    covered = sum(len([l for l in p[4].split('\n') if l.strip()]) for p in paras)
    assert nonblank == covered, 'paragraph split lost lines: %d vs %d' % (nonblank, covered)
    atomic_write_csv(os.path.join(OUT, 'paragraphs_PROJECT_md.csv'), header, rows)
    h2, r2 = inventory_md_files()
    atomic_write_csv(os.path.join(OUT, 'md_files.csv'), h2, r2)

    # summary
    by = {}
    for r in rows:
        k = r[6]
        by.setdefault(k, [0, 0, 0])
        by[k][0] += 1
        by[k][1] += r[3]
        if r[7] == 'da_rivedere':
            by[k][2] += 1
    lines = ['PROJECT.md md5 %s, %d bytes, %d paragraphs' % (md5(raw), len(raw), len(rows)), '']
    lines.append('%-26s %6s %9s %10s' % ('destinazione', 'par.', 'byte', 'da_rivedere'))
    for k, (n, b, d) in sorted(by.items(), key=lambda x: -x[1][1]):
        lines.append('%-26s %6d %9d %10d' % (k, n, b, d))
    lines += ['', '.md files: %d (%d bytes)' % (len(r2), sum(r[1] for r in r2))]
    summ = '\n'.join(lines) + '\n'
    tmp = os.path.join(OUT, 'SUMMARY.txt.new')
    open(tmp, 'w', encoding='utf-8').write(summ)
    os.replace(tmp, os.path.join(OUT, 'SUMMARY.txt'))
    sys.stdout.write(summ)


if __name__ == '__main__':
    main()
