"""F-20261129-10: read-only. For each home number whose sentence gives no year, print what its cited chart says.

For every chart listed below it prints title, subtitle, units, takeaway and note, then every place in the chart
file (series names, table rows, notes) where the given number appears, so the year can be read next to it.
Writes nothing. Run from the repo root:
  .venv/bin/python reviews/fix/scratch/F-20261129-10/year_evidence.py
"""
from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
CHARTS = ROOT / "charts"

# (label, chart id, numbers to locate as written on home)
CASES = [
    ("intro population", "s1-facts-table", ["18.9"]),
    ("area", "s1-facts-table", ["196,710", "196710"]),
    ("GDP per person PPP", "s2-gdp-per-capita-ppp", ["5,463", "5463"]),
    ("poverty 3.00 SSA and ranks", "s2-poverty-300", ["46.2", "114", "151", "44"]),
    ("poverty 2.15 ranks", "s2-poverty-215", ["102", "140", "36.7"]),
    ("Gini median and ranks", "s2-gini", ["38.4", "90", "151"]),
    ("tariff ranks", "s7-tariff-ranks", ["95", "132", "36"]),
    ("6 of 48 WGI radar", "s2-wgi-radar", ["Government Effectiveness", "Control of Corruption"]),
    ("6 of 48 CPI", "s2-cpi-ranks", ["6 of 48", "65 of 182"]),
    ("LPI line", "s2-lpi-ranks", ["141", "28 of 39"]),
    ("capital per worker ranks", "s4-capital-per-worker", ["145", "173", "21 of 45"]),
    ("refinery foreign content", "s5-sectors-foreign-content", ["68.2"]),
    ("refinery forwardness", "s5-forwardness-sectors", ["Coke", "refined"]),
    ("gravity residual exceptions", "gravity-partner-residuals", ["Australia", "Switzerland"]),
]


def find(obj, needle, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from find(v, needle, f"{path}.{k}")
    elif isinstance(obj, list):
        if obj and all(not isinstance(x, (dict, list)) for x in obj):
            joined = " | ".join(str(x) for x in obj)
            if needle in joined:
                yield path, joined
            return
        for i, v in enumerate(obj):
            yield from find(v, needle, f"{path}[{i}]")
    else:
        s = str(obj)
        if needle in s:
            yield path, s


def main() -> None:
    for label, cid, needles in CASES:
        d = json.loads((CHARTS / f"{cid}.json").read_text(encoding="utf-8"))
        print(f"\n######## {label}: {cid}")
        for k in ("title", "subtitle", "units", "x_label", "y_label"):
            if d.get(k):
                print(f"  {k}: {d[k]}")
        print(f"  takeaway: {d.get('takeaway', '')}")
        print(f"  note: {d.get('note', '')[:900]}")
        cols = d.get("data", {}).get("columns")
        if cols:
            print(f"  columns: {cols}")
        for n in needles:
            hits = list(find(d.get("data", {}), n))
            print(f"  -- '{n}' in data: {len(hits)} hits")
            for p, s in hits[:4]:
                print(f"     {p}: {s[:400]}")


if __name__ == "__main__":
    main()
