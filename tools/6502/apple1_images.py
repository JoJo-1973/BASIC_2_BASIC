"""Builds the four Apple I BASIC images (4096 bytes at $E000) from the listings in data/sources/apple1/.

    python3 apple1_images.py            -> data/sources/apple1/images/apple1_C.bin, _D.bin, _H.bin, _N.bin (local, not published)

The listings are the source of truth; the images are derived files and can be rebuilt at any time.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', 'data', 'sources', 'apple1')
LISTINGS = {            # dialect -> listing
    'C': '01_a1_basic_c_incomplete.asm',
    'D': '04_a1_basic_d.asm',
    'H': '05_a1_basic_d_huston.asm',
    'N': '02_a1_basic_c_pagetable.asm',      # Pagetable image = D + Nelson's patch (display port $D0F2)
}
LINE = re.compile(r'^([0-9A-F]{4}) {2,}((?:[0-9A-F]{2}(?: |$))+)')


def build(dialect):
    mem = {}
    with open(os.path.join(SRC, LISTINGS[dialect]), encoding='latin-1') as f:
        for line in f:
            m = LINE.match(line)
            if not m:
                continue
            addr = int(m.group(1), 16)
            for k, b in enumerate(m.group(2).split()):
                mem[addr + k] = int(b, 16)
    assert min(mem) == 0xE000 and max(mem) == 0xEFFF, (dialect, hex(min(mem)), hex(max(mem)))
    return bytes(mem.get(a, 0) for a in range(0xE000, 0xF000))


def image_path(dialect):
    return os.path.join(SRC, 'images', f'apple1_{dialect}.bin')


def ensure(dialect):
    p = image_path(dialect)
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'wb').write(build(dialect))
    return p


if __name__ == '__main__':
    os.makedirs(os.path.join(SRC, 'images'), exist_ok=True)
    for d in LISTINGS:
        data = build(d)
        open(image_path(d), 'wb').write(data)
        print(d, len(data), 'bytes ->', image_path(d))
