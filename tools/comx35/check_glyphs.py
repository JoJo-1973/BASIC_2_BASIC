"""Glyph check for the COMX-35 40-column charset (organizzazione rule glyph.evidence, 2026-12-27).

Mode `emulator` (this script): boot the internal emulator, read the character RAM that the BASIC fills at power-up
(`m.cram`, 16 bytes per slot, 9 rows used) and compare it row by row with the bitmaps of the table `glyph`
(`basic2basic.db`, read only) of the 40-column charset. It checks code-to-glyph mapping and dot order of the emulator
against the database. The emulator loads the glyphs from the same ROM image, so this does NOT prove the ROM dump
(INFERRED at best, never TESTED). The check that can give TESTED is the same comparison on cells cut from an Emma or
real-machine screenshot (a BASIC program prints every code); the cell cutting is not written yet.

Usage: python tools/comx35/check_glyphs.py [config] [charset_id]     (defaults: box 500301)
"""
import os, sqlite3, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'emulators'))
import harness.comx_api as H

cfg = sys.argv[1] if len(sys.argv) > 1 else 'box'
cs = int(sys.argv[2]) if len(sys.argv) > 2 else 500301
db = sqlite3.connect('file:%s?mode=ro' % os.path.join(ROOT, 'basic2basic.db'), uri=True)
glyphs = {c: bytes.fromhex(b) for c, b in db.execute('select code, bitmap from glyph where charset_id=?', (cs,))}
m = H.boot(config=cfg)
cram = bytes(m.cram)
slots = {}
for k in range(len(cram) // 16):
    slots.setdefault(cram[k * 16:k * 16 + 9], []).append(k)
found = {c: slots[b] for c, b in glyphs.items() if b in slots}
print('config %s charset %d: %d of %d database glyphs are present in the emulator character RAM' % (cfg, cs, len(found), len(glyphs)))
lin = sorted((c, s[0]) for c, s in found.items() if len(s) == 1)
if lin:
    print('codes with a unique slot: %d, code - slot = %s' % (len(lin), sorted({c - s for c, s in lin})))
print('codes not in character RAM at power-up (no emulator evidence):', [c for c in glyphs if c not in found][:8], '...' if len(glyphs) - len(found) > 8 else '')
