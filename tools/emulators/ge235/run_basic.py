#!/usr/bin/env python3
"""Run BASIC programs on the real Dartmouth BASIC compiler object (GE-235, Feb 1965 compiler) with a minimal executive.

Usage:  python run_basic.py prog.bas [prog2.bas ...]       (batch; one output block per program)
        python run_basic.py --expect prog.bas prog.out     (compare with an expected output file)

Executive simulated (INFERRED from BA-1/2/3 and the manuals; not the real 235 executive):
  * start: source program at 0o6000, three 6-bit characters per word, lines ended by CR (code 31), text ended by EOM (45);
    word `length` (0o4003) = number of 64-word blocks; entry 0o20001.
  * `bru top` (0o17777): A = 0 terminal output and end; A = 1 intermediate output (print exo[0:exon], exon=0, return through X1);
    A = 2 real-time input (INPUT): not supported.
  * `sxg 4; spb 8192,1` : disk i/o.  A = 5: plist (word after the SPB) = [op, buffer, record(+sign), status]; the number of
    64-word units is the low octal digit of op; records are 128 words; status 1 = done.  A = 2 (no plist): ignored.
  * the AAU trap is not emulated (DTSS-Win seems not to emulate it either: 1/0 prints 1).
Lowercase letters are deleted like blanks (what DTSS-Win does, observed).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'gecos'))   # dis235, ge235_table stay with the disassembler
import emu235 as E
import numfmt as N
from dis235 import CHARS

CODE = {c: k for k, c in CHARS.items() if c not in ('?', '·')}
CODE.update({'"': 28, "'": 10, '?': 29, '↑': 47, '^': 47, '[': 61, ']': 62, '(': 12, ')': 60, ' ': 48, '\t': 48})
CR, EOM, FILL, BLANK = 31, 45, 63, 48
TOP = 0o17777
SRC_MAX_BLOCKS = 75                        # source area 0o6000..0o17331 = 4825 words: 75 blocks of 64
OUT = {v: k for k, v in CHARS.items()}


def encode(text, eom=True):
    codes = []
    for ln in text.replace('\r', '').split('\n'):
        if ln == '' and not codes:
            continue
        for ch in ln:
            if ch.islower():
                continue                       # deleted like a blank
            codes.append(CODE.get(ch, BLANK))
        while len(codes) % 3 != 2:
            codes.append(BLANK)        # CR must be the 3rd char of a word (list6 does not advance X3)
        codes.append(CR)
    pad = EOM if eom else 0                    # DTSS-Win: no end-of-text mark, the rest of the block stays zero ('0' digits)
    if eom:
        codes.append(EOM)
    while len(codes) % 3 or (len(codes) // 3) % 64:
        codes.append(pad)
    return codes


def decode(words):
    out = []
    for w in words:
        for s in (12, 6, 0):
            c = (w >> s) & 63
            if c == FILL or c == EOM and False:
                continue
            if c == CR:
                out.append('\n')
            elif c == 45 or c == 58:
                continue
            elif c == BLANK:
                out.append(' ')
            elif c == 10:
                out.append("'")      # TESTED on DTSS-Win (T630, T652..T654): code 10 prints as an apostrophe, not '~'
            else:
                out.append(CHARS.get(c, '?'))
    return ''.join(out)


class Basic:
    def __init__(self, getline=None, echo=None, trap=False, timeout=20.0, maxsteps=30000000, outmax=100000, log=None, compiler=None, symbols=None, echo_input=False, dtss_win=False):
        self.dtss_win = dtss_win
        self.compiler, self.symbols = compiler, symbols
        self.echo_input = echo_input or dtss_win
        self.xp = {'restart': 0o20001, 'blank': True} if dtss_win else {}   # experiments on the simulated executive: ret, status, perform, restart, reload, clear
        # --dtss-win: the disk call A=5 (first at the 65th DATA value) restarts the compiler at 0o20001 (HYPOTHESIS that reproduces
        # DTSS-Win: only NO END INSTRUCTION, the other messages and the source are lost)
        self.outmax = outmax
        self.trap, self.timeout, self.maxsteps = trap, timeout, maxsteps
        self.getline = getline          # callable returning one input line (str) or None
        self.echo = echo                # callable(text) to show "?" immediately (interactive)
        self.m, self.sym = N.new(compiler, symbols)
        self.m.trap_enabled = trap
        # `dloc` (BA-3 1050) is `dec 0` in the object: the executive/loader must set it to the DATA buffer `d` (0o7200),
        # otherwise the DATA buffers of more than 64 values overwrite low memory (INFERRED)
        self.m.wr(self.sym['dloc'], self.sym['d'])
        self.truncated = False
        if dtss_win:                               # the relocation of the source (src 0o6000, dst higher, overlapping) is done
            self.m.mov_overlap_safe = {0o6000}     # as a memory move, so that long sources are not corrupted by it
        self.disk = {}
        self.out = []
        self.log = []

    def load_source(self, text):
        m = self.m
        if self.dtss_win and getattr(self, 'noend_fill', False):  # EXPERIMENT (off, did not reproduce DTSS-Win, set noend_fill=True): no END, after the last line the compiler keeps
            lines = [l for l in text.replace('\r', '').split('\n') if l.strip()]   # reading that line without its first char, ten times
            if lines and not any(l.split()[1:2] == ['END'] or l.replace(' ', '').upper()[len(l.split()[0]):].startswith('END') for l in lines if l.split()):
                text = '\n'.join(lines + [lines[-1][1:]] * 10)
        codes = encode(text)
        words = [(codes[i] << 12) | (codes[i + 1] << 6) | codes[i + 2] for i in range(0, len(codes), 3)]
        for i, w in enumerate(words):
            m.wr(0o6000 + i, w)
        m.wr(0o4003, len(words) // 64)
        m.wr(0o4002, 0)
        m.wr(0o4001, 0)                         # exon

    # ---- executive services
    def flush(self, final=False):
        m, s = self.m, self.sym
        n = m.rd(s['exon'])
        if final and n == 0 or final and not any(45 in ((m.rd(s['exo'] + i) >> k) & 63 for k in (12, 6, 0)) for i in range(n)):
            n = 0                               # terminal exit: the buffer length is given by the EOM code
            while n < 860 and not any(((m.rd(s['exo'] + n) >> k) & 63) == 45 for k in (12, 6, 0)):
                n += 1
            n += 1
        self.out.append(decode(m.rd(s['exo'] + i) for i in range(n)))
        m.wr(s['exon'], 0)

    def disk_op(self, plist):
        m = self.m
        op, buf, rec = m.rd(plist), m.rd(plist + 1), m.rd(plist + 2) & 0o377777
        nwords = (op & 7) * 64
        if (op >> 15) == 0o37:                  # write
            for i in range(nwords):
                self.disk[rec * 64 + i] = m.rd(buf + i)
        else:                                   # read
            for i in range(nwords):
                m.wr(buf + i, self.disk.get(rec * 64 + i, 0))
        m.wr(plist + 3, 1)

    def run(self, text, maxsteps=None):
        maxsteps = maxsteps or self.maxsteps
        import time as _t
        self.timed_out = False
        self.m.deadline = _t.time() + self.timeout
        m, s = self.m, self.sym
        if self.dtss_win and len(encode(text)) // 3 // 64 > SRC_MAX_BLOCKS:
            # source longer than the compiler's source area (4800 words): DTSS-Win answers PROGRAM TOO LONG (observed on T114;
            # the real threshold is unknown, 4800 is the size of the area)
            self.log.append('source of %d words > %d: PROGRAM TOO LONG' % (len(encode(text)) // 3, SRC_MAX_BLOCKS * 64))
            return '\nPROGRAM TOO LONG    \n  \n  \nTIME   0 SECS.\n'
        self.load_source(text)
        orig_step = m.step

        def step():
            P = m.P
            w = m.rd(P)
            if w == 0o0720000 and m.group == 4:        # spb 8192,1 after sxg 4: executive
                code = m.A
                if code == 5:
                    plist = m.rd(P + 1)
                    if self.xp.get('perform', True):
                        self.disk_op(plist)
                    m.wr(plist + 3, self.xp.get('status', 1))
                    if self.xp.get('clear'):           # experiment: zero a memory range at the restart
                        for a in range(*self.xp['clear']):
                            m.wr(a, 0)
                    if self.xp.get('blank'):           # experiment: the restarted compiler finds an empty source (just the end-of-text mark)
                        cd = encode('')
                        for i in range(0, len(cd), 3):
                            m.wr(0o6000 + i // 3, (cd[i] << 12) | (cd[i + 1] << 6) | cd[i + 2])
                    if self.xp.get('reload'):          # experiment: fresh object image, source gone, `length` kept
                        ln = m.rd(0o4003)
                        m.mem = N.new(self.compiler, self.symbols)[0].mem
                        m.wr(self.sym['dloc'], self.sym['d']); m.wr(0o4003, ln)
                        m.group = 0
                    m.P = self.xp['restart'] if 'restart' in self.xp else P + self.xp.get('ret', 2)
                else:
                    m.P = P + 1
                return
            orig_step()
        m.step = step
        m.group = 0
        m.wr(1, 0); m.wr(2, 0); m.wr(3, 0)
        steps = 0
        pc = 0o20001
        while True:
            try:
                m.run(pc, stops=(TOP,), maxsteps=maxsteps)
            except E.Stop:
                code = m.A
                if code == 1:                           # intermediate output
                    self.flush()
                    if sum(len(x) for x in self.out) > self.outmax:
                        self.log.append('TIMEOUT: output limit (%d characters)' % self.outmax)
                        self.timed_out = True
                        break
                    pc = (m.xr(1) + 1) & 0o77777
                    continue
                if code == 2:                           # real-time input (INPUT): one line into exo, 3 chars/word, CR=31
                    self.flush()
                    if self.dtss_win and self.out and self.out[-1].rstrip(' \n').endswith('RETYPE IT.') and self.out[-1].endswith('\n'):
                        self.out[-1] = self.out[-1][:-1]      # TESTED (T998, T1002): the prompt follows the message on the same line
                    elif self.dtss_win and self.out and self.out[-1].endswith('\n') and self.out[-1].strip():
                        self.out[-1] = self.out[-1].rstrip(' \n') + '  '   # TESTED (G4, T1112): after a PRINT label the prompt stays on its line, two spaces before the ?
                    self.out.append('? ')
                    if self.echo:
                        self.echo(''.join(self.out)); self.out = []
                    line = self.getline() if self.getline else None
                    if line is None:
                        self.log.append('INPUT: no more input lines')
                        break
                    codes = [CODE.get(c.upper(), BLANK) for c in line.rstrip('\r\n') if not c.islower()]
                    codes.append(CR)
                    while len(codes) % 3:
                        codes.append(FILL)
                    if self.echo_input:
                        self.out.append(line.rstrip('\r\n') + '\n')
                    for i in range(0, len(codes), 3):
                        m.wr(s['exo'] + i // 3, (codes[i] << 12) | (codes[i + 1] << 6) | codes[i + 2])
                    m.wr(s['exon'], 0)
                    pc = (m.xr(1) + 1) & 0o77777
                    continue
                self.flush(final=True)
                break
            except E.Halt as h:
                self.log.append('TIMEOUT: %s' % h)
                self.timed_out = True
                break
            break
        self.log.append('steps %d' % m.steps)
        return ''.join(self.out)


def run_text(text, getline=None, echo=None, **kw):
    b = Basic(getline, echo, **kw)
    return b.run(text), b.log


HELP = {
    'NEW': 'NEW [name]      start a new program (asks for the name if missing)',
    'OLD': 'OLD [name]      load name.bas from the current directory',
    'LIST': 'LIST            list the program',
    'RUN': 'RUN             compile with the real compiler and run; CTRL-C stops the run',
    'SAVE': 'SAVE            write the program to name.bas',
    'SCRATCH': 'SCRATCH         erase the program, keep the name',
    'RENAME': 'RENAME name     change the program name',
    'LOG': 'LOG [file|OFF]  start or stop the session log (default session_DATE_TIME.log)',
    'HELP': 'HELP [command]  this text',
    'BYE': 'BYE            leave (also GOODBYE, EXIT, CTRL-C at the prompt, end of input)',
}
EXTRA = ('A line starting with a number is a program line (a number alone deletes the line). Lowercase letters in the\n'
         'program are deleted like blanks by the compiler (DTSS-Win behaviour). Options: --trap, --timeout, --maxsteps, --log.')


def interactive(opts=None, inp=sys.stdin, out=sys.stdout):
    try:
        _interactive(opts, inp, out)
    except KeyboardInterrupt:                   # CTRL-C at the prompt leaves the program
        out.write('\n')


def _interactive(opts=None, inp=sys.stdin, out=sys.stdout):
    opts = opts or {}
    """DTSS-like prompt: NEW/OLD/LIST/RUN/SAVE/SCRATCH/RENAME/BYE; numbered lines are stored (empty text deletes).
    Programs are kept in memory and saved as <name>.bas in the current directory (OLD reads them back)."""
    import datetime, re
    prog, name = {}, 'NONAME'
    logf = [None]
    def logopen(fn):
        logf[0] = open(fn, 'a', encoding='utf-8')
        logf[0].write('--- log %s ---\n' % datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    def w(s):
        out.write(s); out.flush()
        if logf[0]:
            logf[0].write(s); logf[0].flush()
    if opts.get('log'):
        logopen(opts['log'])
    def head():
        d = datetime.datetime.now()
        return '\n\n%-8s%s   %s\n\n' % (name, d.strftime('%H:%M'), '%s %2d, %d' % (d.strftime('%b').upper(), d.day, d.year))
    def text():
        return ''.join('%s\n' % prog[k] for k in sorted(prog))
    w('READY\n')
    def logged(src):                     # the input lines are logged too (a terminal echoes them, a pipe does not)
        for raw in src:
            if logf[0]:
                logf[0].write(raw.rstrip('\r\n') + '\n'); logf[0].flush()
            yield raw
    inp = logged(inp)
    for raw in inp:
        ln = raw.rstrip('\r\n')
        m = re.match(r'\s*(\d+)\s*(.*)$', ln)
        if m:
            n, rest = int(m.group(1)), m.group(2)
            if rest.strip():
                prog[n] = '%d %s' % (n, rest)
            else:
                prog.pop(n, None)
            continue
        parts = ln.split()
        if not parts:
            continue
        cmd, arg = parts[0].upper(), ' '.join(parts[1:])
        if cmd == 'NEW':
            name = (arg or input_name(inp, out, 'NEW PROGRAM NAME--')).upper() ; prog = {}
            w('\nREADY\n')
        elif cmd == 'OLD':
            nm = (arg or input_name(inp, out, 'OLD PROGRAM NAME--')).upper()
            fn = nm.lower() + '.bas'
            if os.path.exists(fn):
                name, prog = nm, {}
                for l in open(fn).read().splitlines():
                    mm = re.match(r'\s*(\d+)', l)
                    if mm:
                        prog[int(mm.group(1))] = l.strip()
                w('\nREADY\n')
            else:
                w('\nNO SUCH PROGRAM\n')
        elif cmd == 'LIST':
            w(head() + text() + '\n')
        elif cmd == 'RUN':
            w(head())
            b = Basic(getline=lambda: next(inp, None), echo=w, **opts)
            try:
                res = b.run(text())
                w(res.lstrip('\n') if res.startswith('\n\n') else res)
            except KeyboardInterrupt:           # CTRL-C: stop the program, back to the prompt
                w(''.join(b.out) + '\nSTOP.\n')
            w('\nREADY\n')
        elif cmd == 'LOG':                    # LOG file | LOG OFF | LOG (default name)
            if arg.upper() == 'OFF':
                if logf[0]: logf[0].close(); logf[0] = None
            else:
                logopen(arg or datetime.datetime.now().strftime('session_%Y%m%d_%H%M%S.log'))
            w('\nREADY\n')
        elif cmd == 'HELP':
            k = arg.upper().split()[0] if arg else ''
            k = {'GOODBYE': 'BYE', 'EXIT': 'BYE'}.get(k, k)
            if k in HELP:
                w('\n' + HELP[k] + '\n')
            else:
                w('\n' + '\n'.join(HELP[c] for c in HELP) + '\n' + EXTRA + '\n')
            w('\nREADY\n')
        elif cmd == 'SAVE':
            open(name.lower() + '.bas', 'w').write(text()); w('\nREADY\n')
        elif cmd == 'SCRATCH':
            prog = {}; w('\nREADY\n')
        elif cmd == 'RENAME':
            name = arg.upper() or name; w('\nREADY\n')
        elif cmd in ('BYE', 'GOODBYE', 'EXIT'):
            break
        else:
            w('\nILLEGAL COMMAND\n')


def input_name(inp, out, prompt):
    out.write(prompt); out.flush()
    return (next(inp, '').strip() or 'NONAME')


def main(argv):
    opts = dict(trap=False, timeout=20.0, maxsteps=30000000)
    files, expect, inter, dirs, outdir, rec = [], False, False, [], None, False
    it = iter(argv)
    for a in it:
        if a == '--trap': opts['trap'] = True
        elif a == '--timeout': opts['timeout'] = float(next(it))
        elif a == '--maxsteps': opts['maxsteps'] = int(next(it))
        elif a == '--outmax': opts['outmax'] = int(next(it))
        elif a == '--dtss-win': opts['dtss_win'] = True
        elif a == '--log': opts['log'] = next(it)
        elif a in ('--compiler', '--tru'): opts['compiler'] = next(it)
        elif a == '--symbols': opts['symbols'] = next(it)
        elif a == '--dir': dirs.append(next(it))
        elif a == '--outdir': outdir = next(it)
        elif a in ('-r', '--recursive'): rec = True
        elif a in ('-i', '--interactive'): inter = True
        elif a == '--expect': expect = True
        else: files.append(a)
    for k in ('compiler', 'symbols'):
        if opts.get(k) and not os.path.exists(opts[k]):
            sys.exit('file not found (--%s): %s' % (k, opts[k]))
    if inter:
        interactive({k: v for k, v in opts.items()}); return 0
    if dirs:                                     # every .bas of the folder(s); with --expect the expected file is name.exp
        import glob
        found = []
        for d in dirs:
            found += sorted(glob.glob(os.path.join(d, '**' if rec else '', '*.bas'), recursive=rec))
        pairs = []
        for f in found:
            e = f[:-4] + '.exp'
            pairs.append((f, e if expect and os.path.exists(e) else None))
    elif expect:                                 # --expect prog.bas expected.txt [prog2.bas expected2.txt ...]
        pairs = list(zip(files[0::2], files[1::2]))
    else:
        pairs = [(f, None) for f in files]
    if outdir:
        os.makedirs(outdir, exist_ok=True)
    summary = []
    norm = lambda t: '\n'.join(l.rstrip() for l in t.replace('\r', '').strip('\n').split('\n'))
    for prog, exp in pairs:
        base = prog[:-4] if prog.endswith('.bas') else prog
        inl = iter(open(base + '.in').read().splitlines()) if os.path.exists(base + '.in') else iter(())
        b = Basic(getline=lambda: next(inl, None), **opts)
        out = b.run(open(prog).read())
        status = 'TIMEOUT' if b.timed_out else 'ok'
        if outdir:
            with open(os.path.join(outdir, os.path.basename(base) + '.out'), 'w', encoding='utf-8') as fo:
                fo.write(out)
        if exp:
            same = norm(out) == norm(open(exp).read())
            status = status if b.timed_out else ('OK' if same else 'DIFF')
            print('%s %s' % (status, prog))
            if status == 'DIFF':
                print(out)
        else:
            print('=== %s [%s]' % (prog, status))
            print(out)
            print('--- %s' % ' | '.join(b.log))
        summary.append((prog, status))
    if len(summary) > 1:
        from collections import Counter
        print('SUMMARY', dict(Counter(s for _, s in summary)), [p for p, s in summary if s in ('TIMEOUT', 'DIFF')])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
