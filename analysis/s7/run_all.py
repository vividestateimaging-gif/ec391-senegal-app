"""Rebuild every section 7 output from clean data, in order:
brief_facts.py (facts read from research/policy-brief.md) -> tpr_facts.py (2017 WTO review facts the brief lacks,
read from the saved PDFs) -> chrono_facts.py (WAEMU's customs union row of the saved BCEAO chronology) ->
official_facts.py (the three restored official-text facts, checked in their saved files) ->
tariffs.py (7.1, market access and rules of origin for 7.2) -> agreements.py (7.2, 7.3) -> ntm.py (7.4)
-> investment.py (7.5) -> zones_restrictions.py (7.6, 7.7) -> write_text.py (takeaways.md).

The explore_*.py, inspect_charts.py and check_numbers.py scripts only print, so they are not part of the build.
Run: .venv/bin/python analysis/s7/run_all.py   (add -I to keep the folders of downloaded files off the import path)
"""
import pathlib
import runpy
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

for name in ("brief_facts.py", "tpr_facts.py", "chrono_facts.py", "official_facts.py", "tariffs.py", "agreements.py",
             "ntm.py", "investment.py", "zones_restrictions.py", "write_text.py"):
    print(f"--- {name}")
    runpy.run_path(str(HERE / name), run_name="__main__")
