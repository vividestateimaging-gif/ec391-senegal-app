"""Hash every section 9 output (charts, facts, takeaways, the timeline clean file) so two runs of analysis/s9/run_all.py can
be compared byte for byte. Read-only on the outputs. Writes the listing to the path given as the first argument.
Run: .venv/bin/python reviews/fix/scratch/F-20261207-1/hash_outputs.py reviews/fix/scratch/F-20261207-1/run1.txt
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
paths = (sorted((ROOT / "charts").glob("s9-*.json")) + sorted((ROOT / "analysis" / "s9" / "facts").glob("*.json"))
         + [ROOT / "analysis" / "s9" / "takeaways.md", ROOT / "data" / "clean" / "s9_case_timeline.csv"])
out = ROOT / sys.argv[1]
lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT)}" for p in paths]
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(len(lines), "files hashed ->", out.relative_to(ROOT))
