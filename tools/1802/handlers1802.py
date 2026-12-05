#!/usr/bin/env python3
"""Control-flow walk of COMX BASIC handlers (CDP1802, SCRT calling convention).

For every keyword of the token table it follows the code reachable from the
handler address (jump table at $1500, token-$80) through branches, and reports
the error codes raised (CALL $1076 + one inline byte), the subroutines called
(SEP R4 = D4 hh ll) and the I/O ports used. Static, INFERRED results:
inline data after CALLs with arguments can be misread as code, so every row
is a lead to check, not a fact.

Usage: handlers1802.py ROM OUT.csv
"""
import sys, csv, collections

ERR_CALL = 0x1076
IMM = {0xF8, 0xF9, 0xFA, 0xFB, 0xFC, 0xFD, 0xFF, 0x7C, 0x7D, 0x7F}


def tokens(rom):
    i = 0x1100; rows = []
    while i < 0x1330:
        attr = rom[i]; i += 1; name = b''
        while True:
            b = rom[i]; i += 1; name += bytes([b & 0x7f])
            if b & 0x80: break
        rows.append((rom[i], name.decode())); i += 1
    return rows


def walk(rom, start, limit=600):
    seen, todo = set(), [start]
    calls = collections.Counter(); errs = set(); ports = set(); n = 0
    while todo and n < limit:
        pc = todo.pop()
        while pc not in seen and 0 <= pc < len(rom) and n < limit:
            seen.add(pc); n += 1
            op = rom[pc]; hi = op >> 4
            if op == 0xD4:                         # SCRT CALL
                tgt = (rom[pc + 1] << 8) | rom[pc + 2]
                if tgt == ERR_CALL:
                    errs.add(rom[pc + 3]); break   # error routine does not return
                calls[tgt] += 1; pc += 3; continue
            if op == 0xD5: break                   # SCRT RETURN
            if 0x61 <= op <= 0x67: ports.add(('OUT', op & 7))
            if 0x69 <= op <= 0x6f: ports.add(('INP', op & 7))
            if hi == 3:                            # short branch
                off = rom[pc + 1]; tgt = (pc & 0xFF00) | off if False else (((pc + 1) & 0xFF00) | off)
                if op != 0x38: todo.append(tgt)
                if op == 0x30: break
                pc += 2; continue
            if op in (0xC0, 0xC1, 0xC2, 0xC3, 0xC9, 0xCA, 0xCB):   # long branch
                tgt = (rom[pc + 1] << 8) | rom[pc + 2]
                todo.append(tgt)
                if op == 0xC0: break
                pc += 3; continue
            if op in (0xC5, 0xC6, 0xC7, 0xCC, 0xCD, 0xCE, 0xCF):   # conditional long skip
                todo.append(pc + 3); pc += 1; continue
            if op == 0xC8: pc += 3; continue                       # LSKP
            if hi == 0xD or op in (0x70, 0x71): break              # SEP Rn / RET / DIS: leaves
            pc += 2 if op in IMM else 1
    return calls, errs, ports


def main():
    rom = open(sys.argv[1], 'rb').read()
    # system parameters $41C0-$41E0 are copied from ROM $0057-$0077 at reset; they hold
    # RAM stubs (e.g. MUSIC/TONE/NOISE = CALL routine; RETURN): put them in the image
    mem = bytearray(65536)
    mem[:len(rom)] = rom
    mem[0x41C0:0x41E1] = rom[0x57:0x78]
    rom = bytes(mem)
    with open(sys.argv[2], 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['token', 'keyword', 'handler', 'errors_direct_dec', 'errors_local_helpers_dec', 'top_calls', 'ports'])
        for tok, name in sorted(tokens(rom)):
            a = 0x1500 + 2 * (tok - 0x80)
            h = (rom[a] << 8) | rom[a + 1]
            calls, errs, ports = walk(rom, h)
            if 0x41C0 <= h < 0x41E1 and calls:       # RAM stub: analyse the routine it calls
                h = next(iter(calls)); calls, errs, ports = walk(rom, h)
            via = set()
            for t in calls:                       # local helpers: callee within 0x200 bytes of the handler
                if abs(t - h) <= 0x200:
                    via |= walk(rom, t)[1]
            via -= errs
            w.writerow(['%02X' % tok, name, '%04X' % h,
                        ' '.join(str(e) for e in sorted(errs)),
                        ' '.join(str(e) for e in sorted(via)),
                        ' '.join('%04X:%d' % (t, c) for t, c in calls.most_common(6)),
                        ' '.join('%s%d' % p for p in sorted(ports))])


if __name__ == '__main__':
    main()
