"""Scripted ZX80 runs on MAME (driver `zx80`, Lua plan generated here). NOT YET RUN: written from the MAME 0.289 driver source
(src/mame/sinclair/zx.cpp) and the Lua documentation; first run on the user's machine. INFERRED tooling.

Needs MAME in tools/emulators/external/MAME (mame.exe on Windows) with roms/zx80.zip (zx80.rom, CRC 4c7fc597), or MAME_BIN / MAME_ROMS.
MAME is frame-based: with -nothrottle a run does not depend on the host speed, so two runs of the same plan must give the same dump.

API: run(frames, keys=None, dumps=(), ram='1K') -> {frame: {'regs': {...}, 'mem': {addr: bytes}, 'dfile': bytes}}
     keys: {frame: [8 ints]} = bits pressed in the 8 half-rows from that frame on (see typing()).
"""
import sys
sys.dont_write_bytecode = True
import os, re, shutil, sqlite3, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
MAMEDIR = os.path.join(ROOT, 'tools', 'emulators', 'external', 'MAME')
MAME = os.environ.get('MAME_BIN') or os.path.join(MAMEDIR, 'mame.exe' if os.name == 'nt' else 'mame')
ROMS = os.environ.get('MAME_ROMS') or os.path.join(MAMEDIR, 'roms')
WORK = os.path.join(ROOT, '_to_delete', 'emulatori', 'mame_runs')     # temporary files (rule of 2026-12-28)
REGS = ['PC', 'SP', 'AF', 'BC', 'DE', 'HL', 'IX', 'IY', 'AF2', 'BC2', 'DE2', 'HL2', 'I', 'R', 'IM', 'IFF1', 'IFF2']

LUA = r'''
local OUT = "%(out)s"
local LAST = %(last)d
local KEYS = {%(keys)s}
local DUMPS = {%(dumps)s}
local RANGES = {%(ranges)s}
local REGS = {%(regs)s}
local frame = 0
local cpu = manager.machine.devices[":maincpu"]
local mem = cpu.spaces["program"]
local ports = {}
for r = 0, 7 do ports[r] = manager.machine.ioport.ports[":ROW" .. r] end
local f = io.open(OUT, "w")
local function setrows(m)
  for r = 0, 7 do
    for b = 0, 4 do
      local fld = ports[r]:field(1 << b)
      if fld then fld:set_value((m[r + 1] >> b) & 1) end
    end
  end
end
local function hex(a, n)
  local t = {}
  for i = 0, n - 1 do t[#t + 1] = string.format("%%02X", mem:read_u8((a + i) & 0xFFFF)) end
  return table.concat(t)
end
local function dump()
  local p = {}
  for _, n in ipairs(REGS) do
    local ok, v = pcall(function() return cpu.state[n].value end)
    if ok and v then p[#p + 1] = string.format("%%s=%%X", n, v) end
  end
  f:write(string.format("F %%d %%s\n", frame, table.concat(p, " ")))
  for _, r in ipairs(RANGES) do f:write(string.format("M %%d %%04X %%s\n", frame, r[1], hex(r[1], r[2]))) end
  local df = mem:read_u8(0x400C) + 256 * mem:read_u8(0x400D)
  local ee = mem:read_u8(0x4010) + 256 * mem:read_u8(0x4011)
  local n = ee - df
  if n < 0 or n > 1000 then n = 0 end
  f:write(string.format("D %%d %%04X %%s\n", frame, df, hex(df, n)))
  f:flush()
  if %(snap)s then pcall(function() manager.machine.video:snapshot() end) end
end
setrows({0, 0, 0, 0, 0, 0, 0, 0})
notifier = emu.add_machine_frame_notifier(function()
  frame = frame + 1
  if KEYS[frame] then setrows(KEYS[frame]) end
  if DUMPS[frame] then dump() end
  if frame >= LAST then f:close(); manager.machine:exit() end
end)
'''


def lua_plan(out, frames, keys, dumps, ranges, snap=False):
    ks = ','.join('[%d]={%s}' % (fr, ','.join(str(v) for v in rows)) for fr, rows in sorted((keys or {}).items()))
    ds = ','.join('[%d]=true' % d for d in dumps)
    rs = ','.join('{%d,%d}' % r for r in ranges)
    rg = ','.join('"%s"' % r for r in REGS)
    return LUA % dict(out=out.replace('\\', '/'), last=frames, keys=ks, dumps=ds, ranges=rs, regs=rg, snap='true' if snap else 'false')


def run(frames, keys=None, dumps=(), ram='1K', ranges=((0x4000, 64),), timeout=300, keep=False, snap=False):
    os.makedirs(WORK, exist_ok=True)
    d = tempfile.mkdtemp(prefix='run_', dir=WORK)
    out = os.path.join(d, 'dump.txt')
    open(os.path.join(d, 'plan.lua'), 'w').write(lua_plan(out, frames, keys, dumps or [frames], ranges, snap))
    cmd = [MAME, 'zx80', '-rompath', ROMS, '-ramsize', ram, '-video', 'soft' if snap else 'none', '-sound', 'none', '-nothrottle', '-skip_gameinfo',
           '-noreadconfig', '-nonvram_save', '-window', '-cfg_directory', os.path.join(d, 'cfg'), '-nvram_directory', os.path.join(d, 'nvram'),
           '-snapshot_directory', os.path.join(d, 'snap'), '-autoboot_script', os.path.join(d, 'plan.lua'), '-autoboot_delay', '0']
    p = subprocess.run(cmd, cwd=MAMEDIR if os.path.isdir(MAMEDIR) else d, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
    res = parse(out) if os.path.exists(out) else {}
    res['_rc'] = p.returncode; res['_log'] = p.stdout.decode(errors='replace')[-400:]; res['_dir'] = d
    return res


def parse(path):
    res = {}
    for line in open(path):
        t = line.split()
        if not t:
            continue
        fr = int(t[1]); e = res.setdefault(fr, {'regs': {}, 'mem': {}, 'dfile': b''})
        if t[0] == 'F':
            e['regs'] = {k: int(v, 16) for k, v in (x.split('=') for x in t[2:])}
        elif t[0] == 'M':
            e['mem'][int(t[2], 16)] = bytes.fromhex(t[3] if len(t) > 3 else '')
        elif t[0] == 'D':
            e['dfile'] = bytes.fromhex(t[3] if len(t) > 3 else '')
    return res


# ---- keyboard: key names and display characters come from the database (read only)
def _db():
    return sqlite3.connect('file:%s?mode=ro' % os.path.join(ROOT, 'basic2basic.db'), uri=True)


def key_matrix():
    """{key name: (row, bit)} of the ZX80 (machine_id 1), from key_code (hw_y = half-row, hw_x = bit)."""
    c = _db()
    return {k: (y, x) for k, x, y in c.execute("select key, hw_x, hw_y from key_code where machine_id=1 and modifier is null")}


def glyphs():
    """{display code: character} of the ZX80 ROM character set (charset 1)."""
    return {c: u for c, u in _db().execute("select code, unicode from glyph where charset_id=1")}


def typing(keys, start=200, hold=6, gap=6):
    """keys: list of 'P', '2', 'SHIFT+K', 'NEWLINE' (names of key_code). Returns ({frame: rows}, next free frame)."""
    km = key_matrix(); out = {}; fr = start
    for k in keys:
        rows = [0] * 8
        for part in k.split('+'):
            r, b = km[part]; rows[r] |= 1 << b
        out[fr] = rows; out[fr + hold] = [0] * 8; fr += hold + gap
    return out, fr


def screen_text(dfile):
    """Display file bytes -> text lines (inverse video marked with a leading '~' on the character; unknown codes '?')."""
    g = glyphs(); lines = ['']
    for b in dfile:
        if b == 0x76:
            lines.append(''); continue
        ch = g.get(b & 0x3F, '?') if b < 0xC0 else '?'
        lines[-1] += ('~' + ch) if b & 0x80 else ch
    return lines
