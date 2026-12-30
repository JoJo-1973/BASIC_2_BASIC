#!/usr/bin/env python3
"""Read-only: tables of notes from the machine-readable relation of musical_note_rule.

For every rule with freq_expression, clock and value range, computes the frequency of every admissible value v and,
for each note of the equal temperament (A4 = 440 Hz, sharps only), the value whose frequency is nearest in cents.
With --check also compares the rows of musical_note of that layer (value, frequency) with the computation.

  python tools/music_table.py [--db basic2basic.db] [--rule ID] [--lo 1 --hi 8] [--check]
(--lo/--hi: octave range printed, scientific octave numbering, default 1..8).
"""
import ast, argparse, math, sqlite3, operator

NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
       ast.Pow: operator.pow, ast.USub: operator.neg, ast.UAdd: operator.pos}
FUNCS = {'floor': math.floor, 'ceil': math.ceil, 'round': round}


def compile_expr(text):
    tree = ast.parse(text, mode='eval')
    def ev(n, env):
        if isinstance(n, ast.Expression): return ev(n.body, env)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return n.value
        if isinstance(n, ast.Name) and n.id in ('clock', 'v', 'o'): return env[n.id]
        if isinstance(n, ast.BinOp) and type(n.op) in OPS: return OPS[type(n.op)](ev(n.left, env), ev(n.right, env))
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS: return OPS[type(n.op)](ev(n.operand, env))
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'tab'
                and len(n.args) == 1 and not n.keywords): return env['tab'](int(ev(n.args[0], env)))
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in FUNCS
                and len(n.args) == 1 and not n.keywords): return FUNCS[n.func.id](ev(n.args[0], env))
        raise ValueError('not allowed in freq_expression: ' + ast.dump(n))
    ev(tree, {'clock': 1.0, 'v': 1, 'o': 1, 'tab': lambda i: 1.0})          # validates the syntax and the names
    return lambda clock, v, o=None, tab=None: ev(tree, {'clock': clock, 'v': v, 'o': o, 'tab': tab})


def semitone_freq(m):                         # m = MIDI number
    return 440.0 * 2 ** ((m - 69) / 12)


def cents(f, g):
    return 1200 * math.log2(f / g)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', default='basic2basic.db'); ap.add_argument('--rule', type=int)
    ap.add_argument('--lo', type=int, default=1); ap.add_argument('--hi', type=int, default=8)
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    c = sqlite3.connect('file:%s?mode=ro' % a.db, uri=True)
    rows = c.execute("SELECT id, layer_id, machine_id, clock_hz, clock_pal_hz, clock_ntsc_hz, freq_expression, value_min, value_max, octave_min, octave_max "
                     "FROM musical_note_rule WHERE freq_expression IS NOT NULL" + (" AND id=%d" % a.rule if a.rule else "")).fetchall()
    if not rows: print('no rule with freq_expression'); return
    for rid, layer, mach, ck, ckp, ckn, expr, vmin, vmax, omin, omax in rows:
        f = compile_expr(expr)
        divs = dict(c.execute("SELECT position, divisor FROM musical_note_divisor WHERE rule_id=?", (rid,)).fetchall())
        tab = lambda i, d=divs: d[i]
        uses_o = any(isinstance(n, ast.Name) and n.id == 'o' for n in ast.walk(ast.parse(expr, mode='eval')))
        if uses_o and omin is None:
            print('rule %d: the expression uses o but octave_min/octave_max are empty' % rid); continue
        octs = range(omin, omax + 1) if uses_o else [None]
        for label, clock in ((('', ck),) if ck else (('PAL', ckp), ('NTSC', ckn))):
            freqs = {}                       # (v, o) -> Hz
            for o in octs:
                for v in range(vmin, vmax + 1):
                    try:
                        h = f(clock, v, o, tab)
                    except (ZeroDivisionError, KeyError):
                        continue
                    if h > 0: freqs[(v, o)] = h
            print('rule %d layer %d %s  %s  v=%d..%d  %d usable values' % (rid, layer, label, expr, vmin, vmax, len(freqs)))
            for m in range(12 * (a.lo + 1), 12 * (a.hi + 1) + 12):
                t = semitone_freq(m)
                v = min(freqs, key=lambda k: abs(cents(freqs[k], t)))
                print('  %-3s%d  target %9.3f Hz  v=%-6d%s  %10.3f Hz  %+7.2f cents' % (NAMES[m % 12], m // 12 - 1, t, v[0], '' if v[1] is None else ' o=%d' % v[1], freqs[v], cents(freqs[v], t)))
            if a.check:
                col = {'': 'frequency_hz', 'PAL': 'frequency_pal_hz', 'NTSC': 'frequency_ntsc_hz'}[label]
                bad = 0
                for nid, v, o, h in c.execute("SELECT id, value, octave, %s FROM musical_note WHERE layer_id=? AND value IS NOT NULL AND %s IS NOT NULL" % (col, col), (layer,)):
                    calc = freqs.get((int(v), o if uses_o else None))
                    if calc is None or abs(calc - h) > 0.0051:      # stored values are rounded to 2 decimals
                        bad += 1; print('  CHECK row %d: value %s stores %s Hz, computed %s' % (nid, v, h, calc))
                print('  check: %d rows differ' % bad)


if __name__ == '__main__':
    main()
