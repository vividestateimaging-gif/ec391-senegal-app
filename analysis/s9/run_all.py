"""Rebuild every section 9 output from clean data, in order:
timeline_facts.py (verified-quote clean file) -> oil_arrival.py -> monthly.py -> peg.py -> growth_sectors.py ->
external_fiscal.py -> ghana.py (the Ghana comparison) -> timeline.py -> watch.py -> write_text.py (takeaways.md).

Not part of the build: explore_*.py only print, t18_pull_*.py are Wave 1 pull scripts that hit the network (do not re-run).
check_numbers.py re-derives the headline numbers a second way.
Run: .venv/bin/python analysis/s9/run_all.py
"""
import pathlib
import runpy
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

for name in ("timeline_facts.py", "oil_arrival.py", "monthly.py", "peg.py", "growth_sectors.py", "external_fiscal.py",
             "ghana.py", "timeline.py", "watch.py", "write_text.py"):
    print(f"--- {name}")
    runpy.run_path(str(HERE / name), run_name="__main__")
