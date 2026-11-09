"""Rebuild every section 2 output from clean data, in order:
macro.py (GDP) -> poverty.py (poverty, Gini) -> governance.py (WGI, CPI) -> business.py (B-READY, Doing Business)
-> lpi.py (LPI) -> summary.py (index rank table, reads the facts above) -> write_text.py (takeaways.md).

The explore_*.py, check_*.py and inspect_charts.py scripts only print, so they are not part of the build.
Run: .venv/bin/python analysis/s2/run_all.py
"""
import pathlib
import runpy
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

for name in ("macro.py", "poverty.py", "governance.py", "business.py", "lpi.py", "summary.py", "write_text.py"):
    print(f"--- {name}")
    runpy.run_path(str(HERE / name), run_name="__main__")
