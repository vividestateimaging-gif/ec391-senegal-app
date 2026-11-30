"""Rebuild every section 4 output from clean data, in order:
rca.py (RCA charts at the chapter level) -> rca_hs4.py (the top five and the decade shift at the HS 4 heading level, which
reads rca.py's results for the wigs heading) -> endowments.py (endowment charts) -> labour_test.py (the Heckscher-Ohlin
labour test, which cross-checks its labour ratio against endowments.py's results) -> write_text.py (takeaways and a
reference page draft in analysis/s4/page_draft.md). The site page content/s4.md is hand-edited and not touched.

Run: .venv/bin/python analysis/s4/run_all.py
"""
import runpy
import sys
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

for name in ("rca.py", "rca_hs4.py", "endowments.py", "labour_test.py", "write_text.py"):
    print(f"--- {name}")
    runpy.run_path(str(HERE / name), run_name="__main__")
