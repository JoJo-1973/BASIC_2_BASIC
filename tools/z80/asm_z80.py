"""asm_z80.py - a mini Z80 assembler (documented instruction set), reusable for any Z80 machine.

Written during the ZX80 ROM analysis (28/11/2026). Pure Python 3, no dependencies.

    mem, symbols = assemble_text(source)            # mem = {address: byte}
    mem, symbols = assemble(path)

Syntax: one instruction per line, ``label:`` or ``label EQU expr``, ``;`` comments, upper or lower case.
Directives: ORG / .ORG, EQU, DEFB / DB / .BYTE, DEFW / DW / .WORD, DEFS / DS, END; lines starting with ``#`` are ignored
(the Wearmouth ZX80 listing begins with TASM ``#define`` lines).
Numbers: decimal, ``$1F`` / ``0x1F`` / ``1Fh``, ``%1010``, ``'A'``; ``$`` alone is the current address.
Expressions: + - * / % << >> & | ^ ~ and parentheses, with labels (two passes).
Limits: no macros, no local labels, no IXH/IXL operands, no floating point. Errors raise ``AsmError`` with the line.
"""
import re

REG8 = {"B": 0, "C": 1, "D": 2, "E": 3, "H": 4, "L": 5, "A": 7}
RP = {"BC": 0, "DE": 1, "HL": 2, "SP": 3}
RP2 = {"BC": 0, "DE": 1, "HL": 2, "AF": 3}
CC = {"NZ": 0, "Z": 1, "NC": 2, "C": 3, "PO": 4, "PE": 5, "P": 6, "M": 7}
ALU = {"ADD": 0, "ADC": 1, "SUB": 2, "SBC": 3, "AND": 4, "XOR": 5, "OR": 6, "CP": 7}
ROT = {"RLC": 0, "RRC": 1, "RL": 2, "RR": 3, "SLA": 4, "SRA": 5, "SLL": 6, "SRL": 7}
SIMPLE = {"NOP": [0x00], "HALT": [0x76], "DI": [0xF3], "EI": [0xFB], "CPL": [0x2F], "SCF": [0x37], "CCF": [0x3F],
          "DAA": [0x27], "RLCA": [0x07], "RRCA": [0x0F], "RLA": [0x17], "RRA": [0x1F], "EXX": [0xD9],
          "NEG": [0xED, 0x44], "RETN": [0xED, 0x45], "RETI": [0xED, 0x4D], "RLD": [0xED, 0x6F], "RRD": [0xED, 0x67],
          "LDI": [0xED, 0xA0], "CPI": [0xED, 0xA1], "INI": [0xED, 0xA2], "OUTI": [0xED, 0xA3],
          "LDD": [0xED, 0xA8], "CPD": [0xED, 0xA9], "IND": [0xED, 0xAA], "OUTD": [0xED, 0xAB],
          "LDIR": [0xED, 0xB0], "CPIR": [0xED, 0xB1], "INIR": [0xED, 0xB2], "OTIR": [0xED, 0xB3],
          "LDDR": [0xED, 0xB8], "CPDR": [0xED, 0xB9], "INDR": [0xED, 0xBA], "OTDR": [0xED, 0xBB]}


class AsmError(Exception):
    pass


def _skip_literal(s, i):
    """If s[i] starts a character literal 'x', return the index after it, else i (AF' is not a literal)."""
    if s[i] == "'" and i + 2 < len(s) + 0 and s[i + 2:i + 3] == "'":
        return i + 3
    return i


def split_operands(s):
    out, depth, cur, i = [], 0, "", 0
    while i < len(s):
        k = _skip_literal(s, i)
        if k != i:
            cur += s[i:k]; i = k; continue
        ch = s[i]
        if ch == "(": depth += 1
        elif ch == ")": depth -= 1
        elif ch == "," and depth == 0:
            out.append(cur.strip()); cur = ""; i += 1; continue
        cur += ch
        i += 1
    if cur.strip():
        out.append(cur.strip())
    return out


def strip_comment(line):
    i = 0
    while i < len(line):
        k = _skip_literal(line, i)
        if k != i:
            i = k; continue
        if line[i] == ";":
            return line[:i]
        i += 1
    return line


class Assembler:
    def __init__(self):
        self.symbols = {}
        self.mem = {}
        self.pc = 0

    # ---- expressions ------------------------------------------------------------
    def value(self, text, final):
        text = text.strip()

        def num(m):
            t = m.group(0)
            if t.startswith("'"): return str(ord(t[1]))
            if t.startswith("$") and len(t) > 1: return str(int(t[1:], 16))
            if t.lower().startswith("0x"): return str(int(t, 16))
            if t.startswith("%"): return str(int(t[1:], 2))
            if re.fullmatch(r"[0-9][0-9A-Fa-f]*[hH]", t): return str(int(t[:-1], 16))
            if t == "$": return str(self.pc)
            return t
        expr = re.sub(r"'.'|\$[0-9A-Fa-f]+|0[xX][0-9A-Fa-f]+|%[01]+|[0-9][0-9A-Fa-f]*[hH]\b|\$", num, text)

        def sym(m):
            name = m.group(0)
            if name.upper() in self.symbols: return str(self.symbols[name.upper()])
            if final: raise AsmError("undefined symbol " + name)
            return "0"
        expr = re.sub(r"\b[A-Za-z_][A-Za-z_0-9]*\b", sym, expr)
        try:
            return int(eval(expr.replace("/", "//"), {"__builtins__": {}}, {}))
        except Exception as e:
            raise AsmError("bad expression %r (%s)" % (text, e))

    # ---- operand classification -------------------------------------------------
    def index_operand(self, op, final):
        m = re.fullmatch(r"\(\s*(IX|IY)\s*([+-].*)?\)", op.strip(), re.I)
        if not m:
            return None
        d = self.value(m.group(2), final) if m.group(2) else 0
        if final and not -128 <= d <= 127:
            raise AsmError("index displacement out of range")
        return (0xDD if m.group(1).upper() == "IX" else 0xFD), d & 255

    def is_mem(self, op):
        return op.startswith("(") and op.endswith(")") and not re.fullmatch(r"\(\s*(HL|BC|DE|SP|C|IX|IY)\b.*\)", op, re.I)

    # ---- encoder ----------------------------------------------------------------
    def encode(self, mn, ops, final):
        U = [o.upper().replace(" ", "") for o in ops]
        n = len(ops)
        v = lambda t: self.value(t, final)
        w16 = lambda x: [x & 255, (x >> 8) & 255]

        def b8(t):
            x = v(t)
            if final and not -128 <= x <= 255:
                raise AsmError("byte out of range: " + t)
            return x & 255

        def r8(i):               # 8-bit operand code or None; (HL) = 6
            if U[i] in REG8: return REG8[U[i]]
            if U[i] == "(HL)": return 6
            return None

        if mn in SIMPLE and n == 0:
            return SIMPLE[mn]
        if mn == "LD" and n == 2:
            return self.encode_ld(ops, U, final)
        if mn in ALU:
            if mn in ("ADD", "ADC", "SBC") and n == 2 and U[0] in ("HL", "IX", "IY"):
                rp = {"BC": 0, "DE": 1, "SP": 3, "HL": 2, "IX": 2, "IY": 2}[U[1]]
                if U[0] == "HL":
                    return [0x09 | rp << 4] if mn == "ADD" else [0xED, (0x4A if mn == "ADC" else 0x42) | rp << 4]
                if mn != "ADD" or U[1] in ("HL",) or (U[1] in ("IX", "IY") and U[1] != U[0]):
                    raise AsmError("bad index add")
                return [0xDD if U[0] == "IX" else 0xFD, 0x09 | rp << 4]
            if n == 2 and U[0] == "A":
                ops, U = ops[1:], U[1:]
            elif n != 1:
                raise AsmError("bad operands")
            op = ALU[mn]
            if U[0] in REG8 or U[0] == "(HL)":
                return [0x80 | op << 3 | (REG8.get(U[0], 6))]
            ix = self.index_operand(ops[0], final)
            if ix:
                return [ix[0], 0x86 | op << 3, ix[1]]
            return [0xC6 | op << 3, b8(ops[0])]
        if mn in ("INC", "DEC") and n == 1:
            dec = 1 if mn == "DEC" else 0
            if U[0] in REG8 or U[0] == "(HL)":
                return [0x04 | REG8.get(U[0], 6) << 3 | dec]
            if U[0] in RP:
                return [0x03 | RP[U[0]] << 4 | dec << 3]
            if U[0] in ("IX", "IY"):
                return [0xDD if U[0] == "IX" else 0xFD, 0x23 | dec << 3]
            ix = self.index_operand(ops[0], final)
            if ix:
                return [ix[0], 0x34 | dec, ix[1]]
        if mn == "JP":
            if n == 1 and U[0] in ("(HL)", "(IX)", "(IY)"):
                return [0xE9] if U[0] == "(HL)" else [0xDD if U[0] == "(IX)" else 0xFD, 0xE9]
            if n == 1:
                return [0xC3] + w16(v(ops[0]))
            if n == 2 and U[0] in CC:
                return [0xC2 | CC[U[0]] << 3] + w16(v(ops[1]))
        if mn == "CALL":
            if n == 1:
                return [0xCD] + w16(v(ops[0]))
            if n == 2 and U[0] in CC:
                return [0xC4 | CC[U[0]] << 3] + w16(v(ops[1]))
        if mn == "RET":
            if n == 0: return [0xC9]
            if n == 1 and U[0] in CC: return [0xC0 | CC[U[0]] << 3]
        if mn in ("JR", "DJNZ"):
            if mn == "DJNZ": base, tgt = 0x10, ops[0]
            elif n == 1: base, tgt = 0x18, ops[0]
            else:
                if U[0] not in ("NZ", "Z", "NC", "C"): raise AsmError("bad condition for JR")
                base, tgt = 0x20 | CC[U[0]] << 3, ops[1]
            off = v(tgt) - (self.pc + 2)
            if final and not -128 <= off <= 127:
                raise AsmError("relative jump out of range (%d)" % off)
            return [base, off & 255]
        if mn == "RST" and n == 1:
            return [0xC7 | (v(ops[0]) & 0x38)]
        if mn in ("PUSH", "POP") and n == 1:
            base = 0xC5 if mn == "PUSH" else 0xC1
            if U[0] in RP2: return [base | RP2[U[0]] << 4]
            if U[0] in ("IX", "IY"): return [0xDD if U[0] == "IX" else 0xFD, base | 0x20]
        if mn == "EX" and n == 2:
            if U == ["DE", "HL"]: return [0xEB]
            if U == ["AF", "AF'"]: return [0x08]
            if U == ["(SP)", "HL"]: return [0xE3]
            if U[0] == "(SP)" and U[1] in ("IX", "IY"): return [0xDD if U[1] == "IX" else 0xFD, 0xE3]
        if mn in ROT and n >= 1:
            ix = self.index_operand(ops[0], final)
            if ix:
                return [ix[0], 0xCB, ix[1], ROT[mn] << 3 | 6]
            return [0xCB, ROT[mn] << 3 | r8(0)]
        if mn in ("BIT", "SET", "RES") and n == 2:
            base = {"BIT": 0x40, "RES": 0x80, "SET": 0xC0}[mn]
            bit = v(ops[0]) & 7
            ix = self.index_operand(ops[1], final)
            if ix:
                return [ix[0], 0xCB, ix[1], base | bit << 3 | 6]
            return [0xCB, base | bit << 3 | r8(1)]
        if mn == "IN" and n == 2:
            if U[0] == "A" and self.is_mem(ops[1]):
                return [0xDB, b8(ops[1][1:-1])]
            if U[1] == "(C)" and U[0] in REG8: return [0xED, 0x40 | REG8[U[0]] << 3]
            if U == ["F", "(C)"] or U == ["0", "(C)"]: return [0xED, 0x70]
        if mn == "OUT" and n == 2:
            if U[1] == "A" and self.is_mem(ops[0]):
                return [0xD3, b8(ops[0][1:-1])]
            if U[0] == "(C)" and U[1] in REG8: return [0xED, 0x41 | REG8[U[1]] << 3]
            if U == ["(C)", "0"]: return [0xED, 0x71]
        if mn == "IM" and n == 1:
            return [0xED, {0: 0x46, 1: 0x56, 2: 0x5E}[v(ops[0])]]
        raise AsmError("cannot assemble: %s %s" % (mn, ", ".join(ops)))

    def encode_ld(self, ops, U, final):
        v = lambda t: self.value(t, final)
        w16 = lambda x: [x & 255, (x >> 8) & 255]
        dst, src = U
        d_r = REG8.get(dst, 6 if dst == "(HL)" else None)
        s_r = REG8.get(src, 6 if src == "(HL)" else None)
        if d_r is not None and s_r is not None:
            if d_r == 6 and s_r == 6: raise AsmError("LD (HL),(HL)")
            return [0x40 | d_r << 3 | s_r]
        dix, six = self.index_operand(ops[0], final), self.index_operand(ops[1], final)
        if dix and s_r is not None and s_r != 6:
            return [dix[0], 0x70 | s_r, dix[1]]
        if six and d_r is not None and d_r != 6:
            return [six[0], 0x46 | d_r << 3, six[1]]
        if dix:
            return [dix[0], 0x36, dix[1], v(ops[1]) & 255]
        if d_r is not None and src not in RP and not self.is_mem(ops[1]) and src not in ("I", "R", "(BC)", "(DE)"):
            return [0x06 | d_r << 3, v(ops[1]) & 255]
        if dst == "A":
            if src == "(BC)": return [0x0A]
            if src == "(DE)": return [0x1A]
            if src == "I": return [0xED, 0x57]
            if src == "R": return [0xED, 0x5F]
            if self.is_mem(ops[1]): return [0x3A] + w16(v(ops[1][1:-1]))
        if src == "A":
            if dst == "(BC)": return [0x02]
            if dst == "(DE)": return [0x12]
            if dst == "I": return [0xED, 0x47]
            if dst == "R": return [0xED, 0x4F]
            if self.is_mem(ops[0]): return [0x32] + w16(v(ops[0][1:-1]))
        if dst in RP and not self.is_mem(ops[1]) and not (dst == "SP" and src in ("HL", "IX", "IY")):
            return [0x01 | RP[dst] << 4] + w16(v(ops[1]))
        if dst == "SP" and src in ("HL", "IX", "IY"):
            return [0xF9] if src == "HL" else [0xDD if src == "IX" else 0xFD, 0xF9]
        if dst in ("IX", "IY") and not self.is_mem(ops[1]):
            return [0xDD if dst == "IX" else 0xFD, 0x21] + w16(v(ops[1]))
        if dst in ("IX", "IY") and self.is_mem(ops[1]):
            return [0xDD if dst == "IX" else 0xFD, 0x2A] + w16(v(ops[1][1:-1]))
        if src in ("IX", "IY") and self.is_mem(ops[0]):
            return [0xDD if src == "IX" else 0xFD, 0x22] + w16(v(ops[0][1:-1]))
        if dst == "HL" and self.is_mem(ops[1]): return [0x2A] + w16(v(ops[1][1:-1]))
        if src == "HL" and self.is_mem(ops[0]): return [0x22] + w16(v(ops[0][1:-1]))
        if dst in RP and self.is_mem(ops[1]): return [0xED, 0x4B | RP[dst] << 4] + w16(v(ops[1][1:-1]))
        if src in RP and self.is_mem(ops[0]): return [0xED, 0x43 | RP[src] << 4] + w16(v(ops[0][1:-1]))
        raise AsmError("cannot assemble: LD %s" % ", ".join(ops))

    # ---- driver -----------------------------------------------------------------
    def run_pass(self, lines, final):
        self.pc = 0
        self.mem = {}
        for no, raw in lines:
            line = strip_comment(raw).strip()
            if not line or line.startswith("#"):
                continue
            try:
                self.line(line, final)
            except AsmError as e:
                raise AsmError("line %d: %s: %s" % (no, raw.strip(), e))

    def emit(self, data):
        for b in data:
            self.mem[self.pc & 0xFFFF] = b & 255
            self.pc += 1

    def line(self, line, final):
        m = re.match(r"^([A-Za-z_][A-Za-z_0-9]*)\s*:\s*(.*)$", line)
        if m:
            self.symbols[m.group(1).upper()] = self.pc
            line = m.group(2).strip()
            if not line:
                return
        m = re.match(r"^([A-Za-z_][A-Za-z_0-9]*)\s+EQU\s+(.*)$", line, re.I)
        if m:
            self.symbols[m.group(1).upper()] = self.value(m.group(2), final)
            return
        parts = line.split(None, 1)
        mn = parts[0].upper().lstrip(".")
        ops = split_operands(parts[1]) if len(parts) > 1 else []
        if mn == "ORG":
            self.pc = self.value(ops[0], final)
        elif mn in ("DEFB", "DB", "BYTE"):
            data = []
            for o in ops:
                if o.startswith('"'):
                    data += list(o.strip('"').encode("latin-1"))
                else:
                    data.append(self.value(o, final) & 255)
            self.emit(data)
        elif mn in ("DEFW", "DW", "WORD"):
            for o in ops:
                x = self.value(o, final)
                self.emit([x & 255, (x >> 8) & 255])
        elif mn in ("DEFS", "DS"):
            self.emit([self.value(ops[1], final) & 255 if len(ops) > 1 else 0] * self.value(ops[0], final))
        elif mn == "END":
            return
        else:
            self.emit(self.encode(mn, ops, final))


def assemble_text(text):
    lines = list(enumerate(text.split("\n"), start=1))
    a = Assembler()
    a.run_pass(lines, final=False)
    a.run_pass(lines, final=True)
    return a.mem, a.symbols


def assemble(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return assemble_text(f.read())


def to_bytes(mem, start=None, end=None):
    """Flat bytes from start to end (default: the whole range used)."""
    start = min(mem) if start is None else start
    end = max(mem) if end is None else end
    return bytes(mem.get(a, 0) for a in range(start, end + 1))
