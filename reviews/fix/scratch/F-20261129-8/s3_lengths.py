"""F-20261129-8: length of every s6 chart note and takeaway, flagging notes over 1,500 and takeaways over 600
characters, plus the legend entries each line chart would show (one per series without a legend switch-off).

Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261129-8/s3_lengths.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
for p in sorted(ROOT.glob("charts/s6-*.json")):
    c = json.loads(p.read_text(encoding="utf-8"))
    n, t = len(c.get("note", "")), len(c.get("takeaway", ""))
    flag = (" NOTE>1500" if n > 1500 else "") + (" TAKEAWAY>600" if t > 600 else "")
    ser = c.get("data", {}).get("series", [])
    pre = sum(1 for s in ser if s.get("preliminary"))
    keys = sorted({k for s in ser for k in s})
    print(f"{p.stem:28s} note {n:5d} takeaway {t:4d} series {len(ser):3d} prelim {pre:3d} "
          f"keys {keys}{flag}")
