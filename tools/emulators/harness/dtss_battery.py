"""Numeric battery for DTSS-Win (item 2 of the GE-235 emulator improvements): ten Dartmouth BASIC programs that print
function values, arithmetic results and number formats on a spread of arguments. Written to tools/emulators/_battery/Bnn.bas.
Each program stays far below the limits found on DTSS-Win (64 DATA values, ~75 lines with different constants).
Usage: python harness/dtss_battery.py            (writes the files)"""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_battery')

ARGS = ['.001', '.01', '.1', '.25', '.5', '.75', '1', '1.5', '2', '3', '4', '5', '7', '10', '20', '50', '100', '1000',
        '10000', '100000', '1000000', '3.14159', '6.28318', '1.5708', '.7854', '.099999', '.100001', '999999', '999999.5',
        '123456.5', '12345.67', '1.23457', '1E-5', '1E-10', '1E10', '1E20', '1E30', '1E-20', '.333333', '.666667']
NEG = ['-' + a for a in ARGS[:20]]
POS = ARGS


def prog(title, header, data_lines, body):
    lines = []
    n = 10
    for t in title:
        lines.append('%d REM %s' % (n, t)); n += 10
    for d in data_lines:
        lines.append('%d DATA %s' % (n, ','.join(d))); n += 10
    for b in body:
        lines.append('%d %s' % (n, b)); n += 10
    lines.append('%d END' % n)
    return lines


def chunks(vals, k):
    # at most k values and at most 70 characters per DATA line: the emulator loops on OVERFLOW IN 0 above 75 (B12 probes it)
    out, cur = [], []
    for v in vals:
        if cur and (len(cur) >= k or len(','.join(cur + [v])) > 70):
            out.append(cur); cur = []
        cur.append(v)
    if cur:
        out.append(cur)
    return out


def single(name, fn, vals):
    return prog([name], None, chunks(vals, 10),
                ['FOR I=1 TO %d' % len(vals), 'READ X', 'PRINT X;%s(X)' % fn, 'NEXT I'])


def pairs(name, expr_list, vals):
    flat = []
    for a, b in vals:
        flat += [a, b]
    return prog([name], None, chunks(flat, 10),
                ['FOR I=1 TO %d' % len(vals), 'READ X,Y', 'PRINT X;Y;' + ';'.join(expr_list), 'NEXT I'])


def build():
    P = {}
    sc = ARGS[:30] + NEG[:6]
    P['B01'] = single('SIN', 'SIN', sc)
    P['B02'] = single('COS', 'COS', sc)
    P['B03'] = single('TAN', 'TAN', [a for a in sc if a not in ('1.5708',)])
    P['B04'] = single('ATN', 'ATN', ARGS + NEG[:10])
    P['B05'] = single('EXP', 'EXP', [a for a in ARGS if float(a) < 100] + ['-1', '-5', '-10', '-50', '-100', '-200', '5E1', '88', '90', '100', '150', '200'])
    P['B06'] = single('LOG', 'LOG', ARGS)
    P['B07'] = single('SQR', 'SQR', ARGS)
    P['B08'] = prog(['PRINT FORMAT'], None, chunks(ARGS + NEG[:20], 10), ['FOR I=1 TO %d' % (len(ARGS) + 20), 'READ X', 'PRINT X', 'NEXT I'])
    P['B09'] = prog(['INT ABS'], None, chunks(['2.5', '-2.5', '3.5', '-3.5', '.5', '-.5', '1', '-1', '0', '99999.9', '-99999.9',
                                                 '32767', '-32767', '123456.789', '-123456.789', '.999999', '-.999999', '1E-5', '-1E-5', '2.4999999'], 10),
                    ['FOR I=1 TO 20', 'READ X', 'PRINT X;INT(X);ABS(X)', 'NEXT I'])
    ar = [('1', '3'), ('2', '3'), ('10', '3'), ('100', '7'), ('.1', '.3'), ('1E10', '3'), ('1E-10', '3'), ('123456', '7'), ('.5', '.25'),
          ('1', '1E10'), ('1E20', '1E-20'), ('99999', '.00001'), ('3.14159', '2.71828'), ('1000000', '1000000'), ('7', '0'), ('0', '7'),
          ('-5', '3'), ('5', '-3'), ('-5', '-3'), ('1E38', '1E38')]
    P['B10'] = pairs('ARITH', ['X+Y', 'X-Y', 'X*Y', 'X/Y'], ar)
    pw = [('2', '3'), ('2', '.5'), ('2', '-1'), ('10', '10'), ('10', '-5'), ('.5', '2'), ('-2', '3'), ('-2', '2'), ('-8', '.333333'), ('0', '2'),
          ('0', '0'), ('1', '100'), ('2', '10'), ('2', '100'), ('2', '127'), ('2', '200'), ('10', '38'), ('10', '-38'), ('3', '1.5'), ('100', '.5')]
    P['B11'] = pairs('POWER', ['X^Y'], pw)
    base = '1.5,2.5,3.5,4.5,5.5,6.5,7.5,8.5,9.5,10.5,11.5,12.5,13.5,14.5,15.5,16.5'
    d75 = base + '0' * (75 - len(base))  # last constant padded with zeros: 75 characters
    d76 = d75 + '0'
    for k, d in (('B12', d75), ('B13', d76)):
        P[k] = ['10 REM DATA LINE OF %d CHARACTERS' % len(d), '20 DATA ' + d, '30 FOR I=1 TO 16', '40 READ X', '50 PRINT X', '60 NEXT I', '70 END']
    P['B14'] = prog(['SGN PROBE'], None, chunks(['2.5', '-2.5', '0', '1', '-1', '16', '100', '.01'], 10),
                    ['FOR I=1 TO 8', 'READ X', 'PRINT X;SGN(X);SQR(ABS(X))', 'NEXT I'])
    return P


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for k, v in build().items():
        open(os.path.join(OUT, k + '.bas'), 'w', newline='\n').write('\n'.join(v) + '\n')
        print(k, len(v), 'lines')
