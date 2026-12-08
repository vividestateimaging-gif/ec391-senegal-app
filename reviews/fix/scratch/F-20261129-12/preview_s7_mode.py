"""Build section 7 in one G1.9 mode into a scratch folder (kept), without touching charts/ or analysis/s7/facts.

Usage: .venv/bin/python reviews/fix/scratch/F-20261129-12/preview_s7_mode.py <mode> <out_folder_name>
Same mechanism as analysis/s7/test_g19_modes.py, but the output is kept for reading.
"""
import json
import pathlib
import runpy
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
S7 = ROOT / "analysis" / "s7"
sys.path.insert(0, str(S7))
import common as c  # noqa: E402

mode, name = sys.argv[1], sys.argv[2]
out = pathlib.Path(__file__).resolve().parent / name
shutil.rmtree(out, ignore_errors=True)
(out / "charts").mkdir(parents=True)
real = (c.CHARTS, c.FACTS_DIR, c.OUT, c.G19_STATUS)
order = ("brief_facts.py", "tpr_facts.py", "chrono_facts.py", "tariffs.py", "agreements.py", "ntm.py",
         "investment.py", "zones_restrictions.py", "write_text.py")
try:
    c.G19_STATUS, c.CHARTS, c.FACTS_DIR, c.OUT = mode, out / "charts", out / "facts", out
    c._pending_log.clear()
    c._written.clear()
    for s in order:
        runpy.run_path(str(S7 / s), run_name="__main__")
finally:
    c.CHARTS, c.FACTS_DIR, c.OUT, c.G19_STATUS = real
print("built", mode, "into", out)
for f in sorted((out / "charts").glob("*.json")):
    ch = json.loads(f.read_text(encoding="utf-8"))
    print(f.stem, "pending_clearance" in ch, len(ch["sources"]))
