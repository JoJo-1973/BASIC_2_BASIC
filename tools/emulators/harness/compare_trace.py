"""Superseded by accept_f1.py (same folder); kept only because files are not deleted without the user."""
import runpy, os, sys
sys.exit(runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "accept_f1.py"), run_name="__main__") or 0)
