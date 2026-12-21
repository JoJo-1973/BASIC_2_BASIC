"""COMX-35 keyboard matrix (CDP1871 on the COMX-35 board), read from the last page of
data/sources/comx35/COMX35_Technical_Manual.pdf (keyboard circuit, drawing 7-001, with the table of key codes).

Matrix: columns D1..D8 (encoder inputs), rows S1..S8. Every key of D3..D6 has a printed SHIFT code (hex, top left of the
cell) and a CONTROL code (hex, right of the key). NORMAL code: letters and the '?' key = SHIFT code + $20 (lower case;
checked on the Emma traces: c=63 a=61 r=72 d=64 s=73 4=34, CR=80); the keys + - * / SPACE of D6 print $7B-$7F and their
NORMAL code is that minus $20 ($5F for SPACE, checked on the traces; $5B-$5E INFERRED). Columns D1 and D2 (digits and punctuation)
have only NORMAL and SHIFT (no CNTL) and print no hex: NORMAL codes follow the position ($30 + (D-1)*8 + S-1) and the SHIFT
codes are $20 + (D-1)*8 + S-1 ($20-$27 for D1, $28-$2F for D2). The raw code of SHIFT+0 is therefore $20 (legend 'DOT SP');
the ROM input conversion (table at $057D) turns $20-$2F into the characters @ ! " # $ % & ' [ ] : ; < = > \ (run on the
emulator, 2026-12-21), so BASIC receives the character $40 = 64 for SHIFT+0, which is the 'synonym of 40' of the legend.
Legends of D2 (user; normal / shift): 8 / [, 9 / ], . / :, , / ;, < / (, = / ^, > / ), \\ / _. The ROM conversion agrees with them only
with the last four keys at normal $2C-$2F and SHIFT $3C-$3F (INFERRED: the codes themselves are not printed in the drawing).
The pair of the '?' key (SHIFT $40, CNTL $00) is from the electrical drawing; the BASIC manual gives it no SHIFT/CNTL
function; its NORMAL code ($60) is INFERRED. The right-hand keys (CR, ESC,
arrows, DEL) are D7: codes from manual A.2 / the data (CR 80, DEL 8D, arrows 88-8B).
Values read from a scanned drawing: every code is INFERRED until checked on a machine.
"""

# D3..D6: rows S1..S8 -> (key legend, shift code, control code)
_D = {
    3: [('?', 0x40, 0x00), ('A', 0x41, 0x01), ('B', 0x42, 0x02), ('C', 0x43, 0x03), ('D', 0x44, 0x04), ('E', 0x45, 0x05),
        ('F', 0x46, 0x06), ('G', 0x47, 0x07)],
    4: [('H', 0x48, 0x08), ('I', 0x49, 0x09), ('J', 0x4A, 0x0A), ('K', 0x4B, 0x0B), ('L', 0x4C, 0x0C), ('M', 0x4D, 0x0D),
        ('N', 0x4E, 0x0E), ('O', 0x4F, 0x0F)],
    5: [('P', 0x50, 0x10), ('Q', 0x51, 0x11), ('R', 0x52, 0x12), ('S', 0x53, 0x13), ('T', 0x54, 0x14), ('U', 0x55, 0x15),
        ('V', 0x56, 0x16), ('W', 0x57, 0x17)],
    6: [('X', 0x58, 0x18), ('Y', 0x59, 0x19), ('Z', 0x5A, 0x1A), ('+', 0x7B, 0x1B), ('-', 0x7C, 0x1C), ('*', 0x7D, 0x1D),
        ('/', 0x7E, 0x1E), ('SPACE', 0x7F, 0x1F)],
}
_D1 = [('0', 0x20), ('1', 0x21), ('2', 0x22), ('3', 0x23), ('4', 0x24), ('5', 0x25), ('6', 0x26), ('7', 0x27)]
_D2 = [('8', 0x28), ('9', 0x29), ('.', 0x2A), (',', 0x2B), ('<', 0x2C), ('=', 0x2D), ('>', 0x2E), ('\\', 0x2F)]
_SPECIAL = {'CR': 0x80, 'DEL': 0x8D, 'UP': 0x88, 'RIGHT': 0x89, 'DOWN': 0x8A, 'LEFT': 0x8B}

# D2: the ROM conversion (run on the emulator, harness/f2_keyconv.py) shows the legends only if the last four keys have the
# codes reversed: normal $2C-$2F ('< = > \\'), SHIFT $3C-$3F ('( ^ ) _'); the first four: normal $38-$3B, SHIFT $28-$2B.
_D2_LAST = {'<': (0x2C, 0x3C), '=': (0x2D, 0x3D), '>': (0x2E, 0x3E), '\\': (0x2F, 0x3F)}

KEYS = {}      # name -> dict(pos=(D, S), normal, shift, control)
for i, (k, sh) in enumerate(_D1):
    KEYS[k] = dict(pos=(1, i + 1), normal=0x30 + i, shift=sh, control=None)
for i, (k, sh) in enumerate(_D2):
    KEYS[k] = dict(pos=(2, i + 1), normal=0x38 + i, shift=sh, control=None)
for k, (n_, s_) in _D2_LAST.items():
    KEYS[k]['normal'], KEYS[k]['shift'] = n_, s_
for d, col in _D.items():
    for i, (k, sh, ct) in enumerate(col):
        KEYS[k] = dict(pos=(d, i + 1), normal=sh - 0x20 if sh >= 0x7B else sh + 0x20, shift=sh, control=ct)
for k, c in _SPECIAL.items():
    KEYS[k] = dict(pos=(7, None), normal=c, shift=c, control=c)


def code(key, shift=False, control=False):
    """Key code the encoder gives for a key (name as in KEYS; letters in any case)."""
    k = KEYS[key.upper() if len(key) == 1 else key.upper()]
    c = k['control'] if control else k['shift'] if shift else k['normal']
    if c is None:
        raise KeyError('code of %s%s not printed in the drawing' % ('SHIFT+' if shift else 'CNTL+' if control else '', key))
    return c


# characters typed with SHIFT: symbol -> key legend (user's lists of D1 and D2, 2021-12-21)
SHIFTED = {'@': '0', '!': '1', '"': '2', '#': '3', '$': '4', '%': '5', '&': '6', "'": '7', '[': '8', ']': '9', ':': '.',
           ';': ',', '(': '<', '^': '=', ')': '>', '_': '\\'}


def keys_for(text):
    """Key codes for a text typed in normal mode (letters lower case); CR for '\\n', SPACE for ' '."""
    out = []
    for ch in text:
        if ch == '\n':
            out.append(_SPECIAL['CR'])
        elif ch == ' ':
            out.append(code('SPACE'))
        elif ch in SHIFTED:
            out.append(code(SHIFTED[ch], shift=True))
        else:
            out.append(code(ch))
    return out
