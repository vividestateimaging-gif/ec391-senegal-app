"""Rebuild every section 6 output from clean data, in order:
inflows.py (6.1) -> instruments.py (debt vs equity) -> sources.py (6.2, reads instruments facts) -> sectors.py (6.3, 6.5,
reads instruments and sources facts) -> greenfield.py (6.4) -> outward.py (6.6, 6.7) -> ranks.py (rank table and rule,
reads the facts above) -> write_text.py (takeaways.md).

Not part of the build: explore_*.py, find_fc_definition.py, show_*.py and grep_*.py only print. verify_exclusions.py and
verify_citations.py re-read raw PDFs (run them with `-I`). check_numbers.py re-derives the headline numbers a second way.
Run: .venv/bin/python analysis/s6/run_all.py
"""
import pathlib
import runpy
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

for name in ("inflows.py", "instruments.py", "sources.py", "sectors.py", "greenfield.py", "outward.py", "ranks.py",
             "write_text.py"):
    print(f"--- {name}")
    runpy.run_path(str(HERE / name), run_name="__main__")
