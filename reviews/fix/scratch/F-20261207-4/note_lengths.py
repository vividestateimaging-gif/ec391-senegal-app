"""Print the note and takeaway length of every section 3 chart (Gate 3 G3.18 asked for notes under 1,500
characters and takeaways under 600).

Usage: .venv/bin/python reviews/fix/scratch/F-20261207-4/note_lengths.py
Standard library only.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]

over = 0
for f in sorted((ROOT / "charts").glob("s3-*.json")):
    data = json.loads(f.read_text(encoding="utf-8"))
    n, t = len(data.get("note", "")), len(data.get("takeaway", ""))
    flag = ""
    if n > 1500 or t > 600:
        flag = "  OVER"
        over += 1
    print("%-36s note %5d  takeaway %4d%s" % (f.stem, n, t, flag))
print("charts over a limit:", over)
