"""Rebuild every section 1 output from clean data, in order:
income.py (row 1.2 charts) -> human.py (row 1.3 charts) -> profile.py (row 1.1 facts table)
-> write_text.py (analysis/s1/takeaways.md, rendered from analysis/s1/facts/*.json).

Run: .venv/bin/python analysis/s1/run_all.py
Then: python3 scripts/validate_charts.py
check_inputs.py and show_charts.py are read-only helpers and are not part of the rebuild.
"""
import pathlib
import runpy
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

for name in ("income.py", "human.py", "profile.py", "write_text.py"):
    print(f"--- {name}")
    runpy.run_path(str(HERE / name), run_name="__main__")
