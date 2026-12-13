#!/usr/bin/env python3
"""Kept for compatibility: use  python tools/inbox.py <slug> --close [<file>...]  (closes only messages you have read)."""
import os, sys, subprocess
if len(sys.argv) < 3: print(__doc__); sys.exit(2)
sys.exit(subprocess.call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inbox.py'), sys.argv[1], '--close'] + sys.argv[2:]))
