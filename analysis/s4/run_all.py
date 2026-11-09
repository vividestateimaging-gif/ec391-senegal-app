"""Rebuild every section 4 output from clean data, in order:
rca.py (RCA charts) -> endowments.py (endowment charts) -> write_text.py (takeaways and page text).

Run: .venv/bin/python analysis/s4/run_all.py
"""
import runpy
import sys
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

for name in ("rca.py", "endowments.py", "write_text.py"):
    print(f"--- {name}")
    runpy.run_path(str(HERE / name), run_name="__main__")
