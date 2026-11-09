"""Rebuild every section 5 output from clean data, in order:
tiva.py (TiVA country charts) -> sectors.py (sector charts) -> sources.py (sources disagree, Eora, coverage)
-> write_text.py (takeaways.md) -> verify_outputs.py (cross-chart checks).

Run: .venv/bin/python analysis/s5/run_all.py
"""
import pathlib
import runpy
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

for name in ("tiva.py", "sectors.py", "sources.py", "write_text.py", "verify_outputs.py"):
    print(f"--- {name}")
    runpy.run_path(str(HERE / name), run_name="__main__")
