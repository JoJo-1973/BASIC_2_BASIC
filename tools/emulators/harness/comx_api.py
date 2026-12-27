"""Text API of the internal COMX-35 emulator (owner: Emulatori). INFERRED: everything here is read from our emulator.

    m = boot(board=False, config='box') # booted machine: config in CONFIGS (box, bare_pal, bare_ntsc, hsdc_pal, hsdc_ntsc);
                                        # board=True selects the 80-column card of the box
    type_line(m, 'print "A"\\n')         # typed as Emma does: a key is fed when the CPU waits for one
    type_line(m, 'print "{$13}"')       # `{$hh}` = a raw key code, as the raw_keys of tests/comx35/tests.json
    screen40(m) / screen80(m)           # lines of text and the codes with bit 7 set, apart
    printed_text(m)                     # characters sent to the console output routine (40: $0258, 80: $C24A)
    s = snapshot(m); m = restore(s)     # a deep copy: one boot, many cases
    run_keyfile(m, 'C119.key.txt')      # a whole key file: console text, screen, stop reason per line ('key-wait', 'halted', 'timeout')
"""
import os, sys, copy, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from machines.comx35 import COMX35
from devices.comx35_keys import keys_for

_BOOT = {}
CONFIGS = {'box': 'comx35_fdc_80col.json',            # expansion box with FDC, printer, RAM card and the 80-column card
           'box_v104': 'comx35_box_v104.json',          # box + V1.04 ROM image (B15/B19 of tests/comx35); the box overlay of 1000-17FF is V1.03's: INFERRED
           'bare_pal': 'comx35_bare_pal.json',         # BASIC V1.03, no box
           'bare_ntsc': 'comx35_bare_ntsc.json',       # frame length INFERRED, not fitted
           'hsdc_pal': 'comx35_hsdc_pal.json',         # High Speed Direct Connect, BASIC V1.04
           'hsdc_ntsc': 'comx35_hsdc_ntsc.json',
           'superboard': 'comx35_superboard.json'}     # Superboard ROMs (USB firmware development), first approximation       # frame length INFERRED, not fitted


def _boot_fresh(board, config):
    m = COMX35(CONFIGS[config])
    board = board and config == 'box'
    m.feed([0x41, 0x80, 0x00] + (keys_for('card s4\n') + [0x00] if board else []))
    m.run_until(lambda mm: mm.frames > (800 if board else 120) and not mm.key_queue, 40_000_000)
    m.run_until(lambda mm: mm.frames > (803 if board else 130), 4_000_000)
    return m


def boot(board=False, cache=True, config='box'):
    """A machine after the boot (4-10 s the first time; later calls copy the cached boot). `config` is a key of CONFIGS;
    `board=True` (only with 'box') selects the 80-column card (`CARD S4`)."""
    key = (board and config == 'box', config)
    if cache and key in _BOOT:
        return restore(_BOOT[key])
    m = _boot_fresh(board, config)
    if cache:
        _BOOT[key] = snapshot(m)
    return m


def snapshot(m):
    return copy.deepcopy(m)


def restore(s):
    return copy.deepcopy(s)


def codes_for(text):
    """Key codes for a text with `{$hh}` raw codes and \\n; a code with SHIFT or CNTL is given as its raw value."""
    out = []
    for part in re.split(r'(\{\$[0-9A-Fa-f]{2}\})', text):
        if re.fullmatch(r'\{\$[0-9A-Fa-f]{2}\}', part):
            out.append(int(part[2:4], 16))
        elif part:
            out += keys_for(part)
    return out


def wait_idle(m, max_frames=600, quiet=3):
    """Run until the keys are consumed and the CPU has been in a key wait at `quiet` frame boundaries in a row.
    (The wait loop is two instructions long and the interrupt runs once a frame, so the wait is sampled once per frame:
    an older version tested every step and never saw `quiet` frames, so every line cost `max_frames` frames.)"""
    f_end = m.frames + max_frames
    m.stop_reason = 'running'
    st = {'frame': m.frames, 'n': 0}

    def in_wait(mm):
        pc = mm.cpu.pc
        return pc in mm.key_input or (pc - 1) in mm.key_input

    def pred(mm):
        if mm.frames >= f_end:
            mm.stop_reason = 'timeout'
            return True
        if mm.cpu.halted and not mm.cpu.IE:      # stopped in IDL with the interrupt off: nothing will ever happen
            mm.stop_reason = 'halted'
            return True
        if mm.frames != st['frame']:
            st['frame'] = mm.frames
            st['n'] = st['n'] + 1 if (not mm.key_queue and not mm.kbd.pending and in_wait(mm)) else 0
            if st['n'] >= quiet:
                mm.stop_reason = 'key-wait'
                return True
        return False
    m.run_until(pred, 400_000_000)
    return m


def printer_text(m, since=0):
    """Bytes written to the printer card (OUT n of the card selected in its slot) since entry `since`, as the file that Emma saves:
    text with CR as line end and control codes as `<hh>`."""
    out = []
    for f, c in m.printer[since:]:
        out.append(chr(c) if 32 <= c < 127 or c == 13 else '<%02X>' % c)
    return ''.join(out)


def run_keyfile(m, source, max_frames=600, skip_card_p=False):
    """Runs a key file (path, or text) as the key files of tests/comx35/paste: CR LF lines, a leading empty line, raw codes as
    control characters (< 0x20 become `{$hh}`), `CARD P*` lines skipped (the printer card is not emulated: listed in `skipped`).
    Returns {'console': text printed through the console routine, 'screen': 24 rows (40 or 80 columns), 'reasons': [stop reason
    after every line], 'stop': last reason, 'skipped': [lines]}. Stop reasons: 'key-wait' (normal end of a line), 'halted' (IDL with
    the interrupt off: the hang after an error with the board), 'timeout' (`max_frames` per line: a hang or a slow case).
    The tape wait (TOUT/TIN) is not modelled: it shows as 'key-wait'. INFERRED."""
    if os.path.exists(source) if len(source) < 400 else False:
        text = open(source, 'rb').read().decode('latin-1')
    else:
        text = source
    lines = text.split('\r\n') if '\r\n' in text else text.split('\n')
    if lines and lines[-1] == '':
        lines = lines[:-1]
    start, pstart = len(m.printed), len(m.printer)
    reasons, skipped = [], []
    for l in lines:
        if skip_card_p and re.match(r'\s*CARD\s+P', l, re.I):
            skipped.append(l)
            continue
        l = ''.join('{$%02X}' % ord(c) if ord(c) < 32 else c for c in l)
        type_line(m, l + '\n', max_frames)
        reasons.append(m.stop_reason)
    board = getattr(m, 'slot', None) == 3
    rows, _ = screen80(m) if board else screen40(m)
    return {'console': printed_text(m, start), 'printer': printer_text(m, pstart), 'screen': [r.rstrip() for r in rows], 'reasons': reasons,
            'stop': reasons[-1] if reasons else None, 'skipped': skipped}


def is_halted(m):
    """True when the CPU stopped in IDL with the interrupt disabled (the hang after an error with the board on)."""
    return bool(m.cpu.halted and not m.cpu.IE)


def type_line(m, text, max_frames=600):
    m.feed(codes_for(text))
    return wait_idle(m, max_frames)


def _text(codes, width):
    rows = []
    for r in range(0, len(codes), width):
        row = codes[r:r + width]
        rows.append(''.join(chr(c & 0x7F) if 32 <= (c & 0x7F) < 127 else '.' for c in row))
    return rows


def screen40(m):
    """24 rows of 40 columns from the page memory shadow ($F800); `hi` lists (row, col) of cells with bit 7 set."""
    raw = bytes(m.pmem[:960])
    hi = [(i // 40, i % 40) for i, c in enumerate(raw) if c & 0x80]
    return _text(raw, 40), hi


def glyph_colours(m, code):
    """Colour indexes (0-3 = CCB1 CCB0, bits 7-6 of each glyph row) of the glyph `code` in the character RAM that the COLOR routine ($0CA7-$0CF3) fills,
    one per row (INFERRED: the ROM copies glyph k to $F400 + 16 * (code - $21); the mapping index -> colour is not modelled)."""
    k = (code & 0x7F) - 0x21
    if k < 0:
        return []
    return [(m.cram[k * 16 + r] >> 6) & 3 for r in range(8)]


COLOUR_NAMES = ['black', 'green', 'blue', 'cyan', 'red', 'yellow', 'magenta', 'white']      # hardware code = red * 4 + blue * 2 + green


def cell_colour(m, i):
    """Colour name of the glyph in page memory cell `i` (0..959), or None when the glyph colours are not loaded (no COLOR yet). INFERRED rules of the project
    palettes (data/comx35.py, Table 3 of the datasheet): index = bits 7-6 of the first glyph row in the character RAM; PCB = bit 7 of the page byte
    (1 = keyboard echo); COLB = bits 7-6 of the last display OUT 3; COLB 00: (R,B,G) = (CCB0, CCB1, PCB); 01: (CCB0, PCB, CCB1); 1x: (PCB, CCB0, CCB1)."""
    c = m.pmem[i]
    k = (c & 0x7F) - 0x21
    if k < 0 or not any(m.cram[k * 16:k * 16 + 8]):
        return None
    idx = m.cram[k * 16] >> 6
    ccb0, ccb1, pcb = idx & 1, idx >> 1, c >> 7
    colb = (m.out3 >> 6) & 3
    r, b, g = (ccb0, ccb1, pcb) if colb == 0 else (ccb0, pcb, ccb1) if colb == 1 else (pcb, ccb0, ccb1)
    return COLOUR_NAMES[r * 4 + b * 2 + g]


def screen40_visible(m):
    """Like screen40 but a cell whose colour equals the background (OUT 3 bits 2-0) is shown as a space (Emma: C877, C1322, C1335)."""
    raw = bytearray(m.pmem[:960])
    bg = COLOUR_NAMES[m.out3 & 7]
    for i in range(960):
        if cell_colour(m, i) == bg:
            raw[i] = 0x20
    return _text(bytes(raw), 40), [(i // 40, i % 40) for i, c in enumerate(m.pmem[:960]) if c & 0x80]


def screen80(m):
    """24 rows of 80 columns of the board video RAM ($D000), `hi` = cells with bit 7 (inverse)."""
    if m.slot == 3:
        raw = bytes(m.bus.mem[0xD000:0xD000 + 1920])
    else:
        sr = getattr(m, 'slot_ram', {}).get(3, {})
        raw = bytes(sr.get(0xD000 + i, 0) for i in range(1920))
    hi = [(i // 80, i % 80) for i, c in enumerate(raw) if c & 0x80]
    return _text(raw, 80), hi


def printed_text(m, since=0, width=None):
    """Characters sent to the console output routine since entry `since`: text with control codes as `<hh>`."""
    out = []
    for f, w, c in m.printed[since:]:
        if width and w != width:
            continue
        out.append(chr(c) if 32 <= c < 127 else '<%02X>' % c)
    return ''.join(out)


if __name__ == '__main__':
    import time
    t = time.time()
    m = boot(False)
    n = len(m.printed)
    type_line(m, 'print "AB"\n')
    for r in screen40(m)[0]:
        if r.strip():
            print(r.rstrip())
    print('printed:', printed_text(m, n))
    print('%.1f s' % (time.time() - t))
