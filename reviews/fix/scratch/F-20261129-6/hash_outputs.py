"""F-20261129-6 helper: sha256 of every gravity and s5 output, plus chart note and takeaway lengths.

Usage: .venv/bin/python reviews/fix/scratch/F-20261129-6/hash_outputs.py <label>
Writes reviews/fix/scratch/F-20261129-6/<label>.sha256 (one "hash  path" line per file) and prints
the note and takeaway length of every gravity-* and s5-* chart, flagging notes of 1,500+ characters
and takeaways of 600+ characters (Gate 3, G3.18). Read-only apart from the hash file.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
OUT = pathlib.Path(__file__).resolve().parent
label = sys.argv[1] if len(sys.argv) > 1 else "run"

files = sorted(ROOT.glob("charts/gravity-*.json")) + sorted(ROOT.glob("charts/s5-*.json"))
files += [ROOT / "analysis/gravity/results.json", ROOT / "analysis/gravity/results.md",
          ROOT / "analysis/gravity/gravity_panel.csv", ROOT / "analysis/s5/takeaways.md"]
files += sorted((ROOT / "analysis/s5/results").glob("*.json"))

lines = []
for f in files:
    if f.exists():
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        lines.append(f"{h}  {f.relative_to(ROOT)}")
(OUT / f"{label}.sha256").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"wrote {OUT / (label + '.sha256')} ({len(lines)} files)")

print("\nnote and takeaway lengths (characters):")
for f in sorted(ROOT.glob("charts/gravity-*.json")) + sorted(ROOT.glob("charts/s5-*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    n, t = len(d.get("note", "")), len(d.get("takeaway", ""))
    flag = ("  <-- note 1500+" if n >= 1500 else "") + ("  <-- takeaway 600+" if t >= 600 else "")
    print(f"{d['id']:45s} note {n:5d}  takeaway {t:4d}{flag}")
