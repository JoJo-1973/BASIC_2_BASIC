#!/usr/bin/env python3
"""Run the programs of a paste-export folder (files Tnnn, no extension) on the emulator and write blocks in the DTSS-Win log
format.  Usage: run_suite.py SRC_DIR [SRC_DIR2 ...] --blocks DIR [--from T001 --to T236] [--in T092=7 ...] [--timeout S]
One block file per test goes to DIR/Tnnn.blk; `--assemble OUT` joins them in name order into one log file."""
import sys, os, glob, datetime, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'gecos'))   # dis235, ge235_table stay with the disassembler
import run_basic as R


def header(name):
    d = datetime.datetime.now()
    return '%-8s%s   %s %2d, %d' % (name, d.strftime('%H:%M'), d.strftime('%b').upper(), d.day, d.year)


SRC_MAX_BLOCKS = 75                                 # source area of the compiler: 0o6000 .. 0o17331 = 4825 words (75 blocks of 64)


DROPPED = set('@%#{}~!_|`&')               # TESTED on DTSS-Win (T1483..T1543, seqM): these characters are dropped everywhere, also in REM and in a label


def drop_chars(text):
    """DTSS-Win drops the characters of DROPPED everywhere and the question mark outside quotes; [ ] \\ ' ^ ? stay inside a label"""
    out = []
    for line in text.split('\n'):
        q = False; r = []
        for c in line:
            if c == '"': q = not q
            if c in DROPPED or (c == '?' and not q): continue
            r.append(c)
        out.append(''.join(r))
    return '\n'.join(out)


def block(name, text, answers, runs=1, **opts):
    out = ['OLD %s\n' % name]
    if opts.get('dtss_win') and text.count('\n') > 300:      # TESTED on DTSS-Win: a source of more than 300 lines is not saved (T198: 301 lines; T197: 242 lines is saved)
        out.append('\nPROGRAM NOT SAVED--%s\n' % name)
    if opts.get('dtss_win'):
        text = drop_chars(text)
    words = len(R.encode(text)) // 3
    if words // 64 > SRC_MAX_BLOCKS and not opts.get('dtss_win'):
        return ('OLD %s\nRUN\n[NOT RUN: source of %d words does not fit the compiler source area (4800 words max, 3 chars per word, lines word-aligned)]\n\n'
                % (name, words)), None
    for _ in range(runs):
        it = iter(answers)
        b = R.Basic(getline=(lambda: next(it, None)), **opts)
        res = b.run(text)
        if opts.get('dtss_win'):    # typed answers the program did not read: DTSS-Win echoes them after the run, and answers WHAT? to those that are not a line number (TESTED: T995, T1007, T1010)
            for a in it:
                res = res.rstrip('\n') + '\n' + a + '\n' + ('' if a[:1].isdigit() else 'WHAT?\n')
        if opts.get('dtss_win'):     # DTSS-Win wraps a printed line at 80 columns (TESTED: T632..T634)
            res = '\n'.join(l[i:i + 80] for l in res.split('\n') for i in range(0, max(len(l), 1), 80))
        out.append('RUN\n\n\n%s\n\n' % header(name))
        if b.timed_out:
            res = res.rstrip('\n') + '\n' if res.strip() else ''
            out.append(res + '[TIMEOUT]\n\n')
        else:
            out.append(res.rstrip('\n') + '\n\n' if not res.endswith('\n\n') else res)
    return ''.join(out), b


def main(argv):
    srcs, blocks, assemble, lo, hi, ans, opts = [], None, None, None, None, {}, dict(trap=False, timeout=20.0, maxsteps=30000000, outmax=100000)
    it = iter(argv)
    for a in it:
        if a == '--blocks': blocks = next(it)
        elif a == '--assemble': assemble = next(it)
        elif a == '--from': lo = next(it)
        elif a == '--to': hi = next(it)
        elif a == '--in':
            k, v = next(it).split('=', 1); ans[k] = v.split('|')
        elif a == '--timeout': opts['timeout'] = float(next(it))
        elif a == '--maxsteps': opts['maxsteps'] = int(next(it))
        elif a == '--outmax': opts['outmax'] = int(next(it))
        elif a == '--dtss-win': opts['dtss_win'] = True
        else: srcs.append(a)
    os.makedirs(blocks, exist_ok=True)
    if assemble:
        names = sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(blocks, '[TB]*.blk')))
        with open(assemble + '.new', 'w', encoding='utf-8', newline='') as fo:
            for n in names:
                fo.write(open(os.path.join(blocks, n + '.blk'), encoding='utf-8', newline='').read())
        os.replace(assemble + '.new', assemble)
        print('assembled', len(names), 'blocks ->', assemble); return
    files = sorted((f for d in srcs for f in glob.glob(os.path.join(d, '[TB]*'))), key=os.path.basename)
    for f in files:
        n = os.path.basename(f)
        if (lo and n < lo) or (hi and n > hi): continue
        text = open(f, encoding='utf-8', errors='replace', newline='').read()
        t0 = time.time()
        try:
            blk, b = block(n, text, ans.get(n, []), runs=2 if n == 'T139' else 1, **opts)
            st = 'TIMEOUT' if '[TIMEOUT]' in blk else 'ok'
        except Exception as e:                       # emulator failure: report, do not stop the others
            blk, st = 'OLD %s\nRUN\n[NOT RUN: emulator error %s]\n\n' % (n, type(e).__name__), 'NOT RUN'
        open(os.path.join(blocks, n + '.blk'), 'w', encoding='utf-8', newline='').write(blk)
        print(n, st, '%.1fs' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
