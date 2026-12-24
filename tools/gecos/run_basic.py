"""Shim (2026-12-24): the GE-235 emulator moved to tools/emulators/ge235/run_basic.py. This file keeps old imports and command lines working."""
import os, sys, importlib.util, runpy
_p = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'emulators', 'ge235', 'run_basic.py'))
if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(_p))
    runpy.run_path(_p, run_name='__main__')
else:
    _s = importlib.util.spec_from_file_location(__name__, _p)
    _m = importlib.util.module_from_spec(_s)
    sys.modules[__name__] = _m
    _s.loader.exec_module(_m)
