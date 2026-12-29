"""Probes of ZEsarUX (ZRCP) for the ZX80, 2026-12-27 (INFERRED). Usage: ZESARUX_BIN=<zesarux> python zesarux_probe.py
Prints: ROM md5, stack pointer with 1 KB and 16 KB, exit code, breakpoint stop, reproducibility of three boots (it is NOT reproducible)."""
import sys
sys.dont_write_bytecode = True   # no __pycache__ in the project folder
import hashlib
from zx80_keys import *
z = Z(['--zx8081mem', '1']); rom = bytes.fromhex(z.cmd('read-memory 0 4096').strip())
print('rom md5', hashlib.md5(rom).hexdigest(), 'version', z.cmd('get-version').strip())
z.cmd('enter-cpu-step'); z.cmd('run 1000000'); print('1K', z.cmd('get-registers')[:30])
z.cmd('set-breakpoint 1 PC=0038'); z.cmd('enable-breakpoints'); print(z.cmd('run 100000').strip().split('\n')[-1][:80])
print('exit rc', z.close())
z = Z(['--zx8081mem', '16']); z.cmd('enter-cpu-step'); z.cmd('run 1000000'); print('16K', z.cmd('get-registers')[:30]); z.close()
for i in range(3):
    z = Z(['--zx8081mem', '1']); z.cmd('enter-cpu-step'); z.cmd('run 1000000'); print('boot', i, z.cmd('get-registers')[:30]); z.close()
