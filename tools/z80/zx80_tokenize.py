"""zx80_tokenize.py - BASIC text -> the bytes of a ZX80 program line (the codes the ZX80 editor stores).

The ZX80 stores a typed keyword as ONE token code and a symbol as a token code too (see the
KEYWORDS of data/zx80.py in the BASIC 2 BASIC project). Functions (ABS, CHR$, CODE, PEEK, RND, STR$,
TL$, USR) are typed letter by letter and stored as letters. Numbers are stored as their digits.
Spaces outside quotes are not stored (the ZX80 editor does not put them in).

    tokenize('10 PRINT "HI"')  ->  (10, body bytes without the line number and the NEWLINE)
    tokenize("RUN")            ->  (None, b"\\xf7")

Everything here is INFERRED from the ROM listing and the project data until checked on a real ZX80.
"""
import re

# keyword -> code (statements and operators written as words)
WORDS = {
    "THEN": 0xD5, "TO": 0xD6, "NOT": 0xDB, "AND": 0xE0, "OR": 0xE1, "LIST": 0xE6, "RETURN": 0xE7, "CLS": 0xE8,
    "DIM": 0xE9, "SAVE": 0xEA, "FOR": 0xEB, "POKE": 0xED, "INPUT": 0xEE, "RANDOMISE": 0xEF, "LET": 0xF0,
    "NEXT": 0xF3, "PRINT": 0xF4, "NEW": 0xF6, "RUN": 0xF7, "STOP": 0xF8, "CONTINUE": 0xF9, "IF": 0xFA,
    "LOAD": 0xFC, "CLEAR": 0xFD,
}
GO_TO, GO_SUB, REM = 0xEC, 0xFB, 0xFE
# symbols outside quotes -> code used in the program
SYMBOLS = {";": 0xD7, ",": 0xD8, ")": 0xD9, "(": 0xDA, "-": 0xDC, "+": 0xDD, "*": 0xDE, "/": 0xDF,
           "=": 0xE3, ">": 0xE4, "<": 0xE5}
POWER = 0xE2
QUOTE = 0x01      # a typed quote is stored as $01 (checked on an emulator, see the notes of the project)

# character codes (ZX80 character set): inside quotes and in names
CHARS = {" ": 0, "£": 12, "$": 13, ":": 14, "?": 15, ".": 27}
CHARS.update({str(i): 28 + i for i in range(10)})
CHARS.update({chr(65 + i): 38 + i for i in range(26)})
# symbols inside quotes (character codes, not token codes)
QUOTED_SYMBOLS = {"(": 16, ")": 17, "-": 18, "+": 19, "*": 20, "/": 21, "=": 22, ">": 23, "<": 24, ";": 25, ",": 26}
# the same codes seen from the screen, for reading the display file
SCREEN = {v: k for k, v in CHARS.items()}
SCREEN.update({1: '"'})
SCREEN.update({v: k for k, v in QUOTED_SYMBOLS.items()})


class TokenizeError(Exception):
    pass


def _char(ch, where):
    if ch.isalpha():
        ch = ch.upper()
    if ch in CHARS:
        return CHARS[ch]
    if ch in QUOTED_SYMBOLS:
        return QUOTED_SYMBOLS[ch]
    raise TokenizeError("character %r not in the ZX80 character set (%s)" % (ch, where))


def tokenize(text):
    text = text.strip()
    m = re.match(r"(\d+)\s*(.*)$", text, re.S)
    number, body = (int(m.group(1)), m.group(2)) if m else (None, text)
    out = bytearray()
    i = 0
    n = len(body)
    while i < n:
        ch = body[i]
        if ch == '"':
            j = body.find('"', i + 1)
            if j < 0:
                raise TokenizeError("unclosed string")
            out.append(QUOTE)
            for c in body[i + 1:j]:
                out.append(_char(c, "in a string"))
            out.append(QUOTE)
            i = j + 1
        elif ch == " ":
            i += 1
        elif body.startswith("**", i):
            out.append(POWER)
            i += 2
        elif ch in SYMBOLS:
            out.append(SYMBOLS[ch])
            i += 1
        elif ch.isalnum() or ch == "$":
            mg = re.match(r"GO\s*(TO|SUB)\b", body[i:], re.I)
            if mg:
                out.append(GO_TO if mg.group(1).upper() == "TO" else GO_SUB)
                i += mg.end()
                continue
            word = re.match(r"[A-Za-z0-9$]+", body[i:]).group(0).upper()
            if word in WORDS:
                out.append(WORDS[word])
                i += len(word)
            elif word == "REM":
                out.append(REM)
                i += 3
                for c in body[i:]:
                    out.append(_char(c, "in a REM"))
                break
            else:
                for c in word:
                    out.append(_char(c, "in a name"))
                i += len(word)
        elif ch in CHARS:
            out.append(CHARS[ch])
            i += 1
        else:
            raise TokenizeError("unexpected %r" % ch)
    return number, bytes(out)


if __name__ == "__main__":
    import sys
    for line in sys.argv[1:]:
        num, body = tokenize(line)
        print(num, body.hex(" "))
