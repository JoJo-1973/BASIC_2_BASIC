"""Test-suite runner for Apple I BASIC (own emulator) and exporter/comparator for POM1.

Suite format (text, several programs per file; see tests/apple1/README.md):

    # comment
    @test FOR1 C D H N [reinit] [crash]   # description (free text)
    10 FOR I=1 TO 3            <- typed lines (direct commands or program lines), one per line
    20 PRINT I
    30 NEXT I
    40 END
    RUN
    > 1                        <- expected output lines ("> " prefix); blank lines and prompt/echo lines are ignored
    > 2
    > 3

Dialects: C, D, H (Huston), N (Nelson's patch). Flags: `reinit` = the test changes HIMEM/LOMEM (it must
be the last in its batch and BASIC must be re-entered afterwards: it is exported in a separate file);
`crash` = on our emulator the interpreter crashes (expected line `> <crash>`): not exported to POM1.

Commands:
    python3 runsuite.py run    SUITE [-d C D H N] [-t ID ...]      run on the emulator, compare with the expectations
    python3 runsuite.py show   SUITE -d D -t ID                    print what the emulator gives (to write expectations)
    python3 runsuite.py export SUITE -d D [-n 12] [-o DIR]         text to paste into POM1 (batches of n tests)
    python3 runsuite.py compare SUITE -d D TRANSCRIPT...           compare what POM1 printed with the expectations

All facts obtained with `run` are INFERRED (own emulator); a clean `compare` on POM1 is what makes them TESTED.
"""
import argparse, copy, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from apple1 import Apple1                      # noqa: E402
from emu6502 import IllegalOpcode              # noqa: E402
import apple1_images                           # noqa: E402

DIALECTS = ['C', 'D', 'H', 'N']
NAMES = {'C': 'Apple I BASIC C', 'D': 'Apple I BASIC D', 'H': 'Apple I BASIC Huston', 'N': "Apple I BASIC, Nelson's patch"}
MAX_STEPS = 600000
CRASH = '<crash>'


class Test:
    def __init__(self, tid, dialects, flags, descr, lineno):
        self.id, self.dialects, self.flags, self.descr, self.lineno = tid, dialects, flags, descr, lineno
        self.typed, self.expected = [], []


def parse(path):
    tests, cur = [], None
    for n, raw in enumerate(open(path, encoding='utf-8'), 1):
        line = raw.rstrip('\n').rstrip('\r')
        if line.startswith('@test'):
            head, _, descr = line.partition('#')
            parts = head.split()[1:]
            tid = parts[0]
            assert re.fullmatch(r'[A-Z0-9]+', tid), f'{path}:{n}: the id must be A-Z0-9 only: {tid}'
            dials = [p for p in parts[1:] if p in DIALECTS]
            flags = [p for p in parts[1:] if p not in DIALECTS]
            assert dials and set(flags) <= {'reinit', 'crash'}, f'{path}:{n}: bad header'
            cur = Test(tid, dials, flags, descr.strip(), n)
            assert tid not in [t.id for t in tests], f'{path}:{n}: duplicate id {tid}'
            tests.append(cur)
        elif cur is None or line.startswith('#') or not line.strip():
            continue
        elif line.startswith('> ') or line == '>':
            cur.expected.append(line[2:])
        else:
            assert len(line) <= 120, f'{path}:{n}: line too long for the input buffer'
            cur.typed.append(line)
    return tests


def normalise(text):
    """Lines of output: no prompt/echo lines (they start with >), no monitor prompt, no blank lines."""
    out = []
    for l in re.split(r'[\r\n]+', text):
        l = l.rstrip()
        if not l or l.startswith('>') or l.startswith('\\') or l == '@':
            continue
        out.append(l)
    return out


# ------------------------------------------------------------------ emulator
_boot = {}


def boot(d):
    if d not in _boot:
        c = Apple1(open(apple1_images.ensure(d), 'rb').read(), dsp=0xD0F2)
        c.run(); c.screen()
        _boot[d] = c
    return copy.deepcopy(_boot[d])


def run_on_emulator(test, d):
    c = boot(d)
    out = '>'          # the prompt printed at start-up (not in the snapshot's output)
    try:
        for line in test.typed:
            c.keys = [ord(ch) for ch in line] + [13]
            while True:
                r = c.run(c.steps + MAX_STEPS)
                if r != 'stop:E003':
                    return normalise(out + c.screen()) + [CRASH if r == 'brk' else '<%s>' % r]
                if not c.keys:
                    break
                c.step()
            out += c.screen()
    except IllegalOpcode:
        return normalise(out + c.screen()) + [CRASH]
    return normalise(out)


def selected(tests, dialect, ids=None):
    return [t for t in tests if dialect in t.dialects and (not ids or t.id in ids)]


def cmd_run(a):
    bad = 0
    for d in a.d:
        ts = selected(parse(a.suite), d, a.t)
        ok = 0
        for t in ts:
            got = run_on_emulator(t, d)
            exp = t.expected
            if got == exp:
                ok += 1
            else:
                bad += 1
                print(f'FAIL {d} {t.id} ({t.descr})\n  expected: {exp}\n  got:      {got}')
        print(f'{d}: {ok}/{len(ts)} as expected')
    sys.exit(1 if bad else 0)


def cmd_show(a):
    for t in selected(parse(a.suite), a.d[0], a.t):
        print(f'@test {t.id} {" ".join(t.dialects)} {" ".join(t.flags)}  # {t.descr}')
        for l in t.typed:
            print(l)
        for l in run_on_emulator(t, a.d[0]):
            print('> ' + l)
        print()


# ------------------------------------------------------------------ POM1
def exportable(tests, d):
    return [t for t in selected(tests, d) if 'crash' not in t.flags]


def cmd_export(a):
    d = a.d if isinstance(a.d, str) else a.d[0]
    tests = exportable(parse(a.suite), d)
    normal = [t for t in tests if 'reinit' not in t.flags]
    reinit = [t for t in tests if 'reinit' in t.flags]
    os.makedirs(a.o, exist_ok=True)
    files = []

    def write(name, ts):
        lines = []
        for t in ts:
            lines += ['SCR', 'CLR', f'PRINT "== {t.id}"'] + t.typed
        p = os.path.join(a.o, name)
        open(p, 'w', newline='\n').write('\n'.join(lines) + '\n')
        files.append((p, [t.id for t in ts]))

    for k in range(0, len(normal), a.n):
        write(f'apple1_{d}_batch{k // a.n + 1:02d}.txt', normal[k:k + a.n])
    for t in reinit:
        write(f'apple1_{d}_reinit_{t.id}.txt', [t])
    for p, ids in files:
        print(p, '->', ' '.join(ids))
    print(f'\nLoad {NAMES[d]} in POM1, enter BASIC (E000R), paste one file at a time, copy the whole screen text '
          f'into a transcript file, then:\n  python3 runsuite.py compare {a.suite} -d {d} TRANSCRIPT...')


def cmd_compare(a):
    d = a.d if isinstance(a.d, str) else a.d[0]
    tests = {t.id: t for t in exportable(parse(a.suite), d)}
    seen, bad = set(), 0
    for path in a.transcripts:
        blocks, cur = {}, None
        for l in re.split(r'[\r\n]+', open(path, encoding='utf-8', errors='replace').read()):
            m = re.match(r'^\s*== ([A-Z0-9]+)\s*$', l)
            if m:
                cur = m.group(1); blocks[cur] = []
            elif cur is not None:
                blocks[cur].append(l)
        for tid, lines in blocks.items():
            t = tests.get(tid)
            if not t:
                print(f'?    {tid}: not in the suite for {d}'); continue
            seen.add(tid)
            got = normalise('\n'.join(lines))
            if got == t.expected:
                print(f'PASS {tid}')
            else:
                bad += 1
                print(f'FAIL {tid} ({t.descr})\n  expected: {t.expected}\n  got:      {got}')
    missing = [i for i in tests if i not in seen]
    print(f'\n{len(seen) - bad} passed, {bad} failed, {len(missing)} not in the transcripts' + (f': {" ".join(missing)}' if missing else ''))
    sys.exit(1 if bad else 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    for name, fn in (('run', cmd_run), ('show', cmd_show), ('export', cmd_export), ('compare', cmd_compare)):
        p = sub.add_parser(name); p.set_defaults(fn=fn)
        p.add_argument('suite')
        if name in ('run', 'show'):
            p.add_argument('-d', nargs='+', default=DIALECTS if name == 'run' else None, required=name == 'show', choices=DIALECTS)
        else:
            p.add_argument('-d', required=True, choices=DIALECTS)
        if name in ('run', 'show'):
            p.add_argument('-t', nargs='+')
        if name == 'export':
            p.add_argument('-n', type=int, default=12); p.add_argument('-o', default='pom1_export')
        if name == 'compare':
            p.add_argument('transcripts', nargs='+')
    a = ap.parse_args(); a.fn(a)


if __name__ == '__main__':
    main()
