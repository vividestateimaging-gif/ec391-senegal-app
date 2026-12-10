"""F-20261210-1 scratch: re-derive the s4-rca-shift-hs4 counts from data/clean with no code shared with analysis/s4.

Reads data/clean/trade_world_hs4.parquet only. Rebuilds Senegal's HS 4 RCA and export shares for 2013, 2023 and 2024,
selects the table's rows by the rule the chart note states (RCA above 1 in one of the three years and at least 1% of
exports in one of them), then counts:
  (a) the rows whose 2023 RCA is at least 1.25 times the 2013 RCA (rose by a quarter or more),
  (b) the rows whose 2023 RCA is at most 0.8 times the 2013 RCA (fell by a fifth or more),
  (c) the rest (stable),
  (d) the five direction labels, with crossings of the 1 line taking precedence as in the chart.
It also prints every row's ratio so a value near a threshold is visible, and compares the row set with the chart file.

Run: .venv/bin/python reviews/fix/scratch/F-20261210-1/recount.py
"""
import json
import pathlib
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
CLEAN = ROOT / "data" / "clean"
CHART = ROOT / "charts" / "s4-rca-shift-hs4.json"
YEARS = (2013, 2023, 2024)
FROM, TO = 2013, 2023
FLOOR_PCT = 1.0
UP, DOWN = 1.25, 0.8

h4 = pd.read_parquet(CLEAN / "trade_world_hs4.parquet")
h4["hs4"] = h4["hs4"].astype(str).str.zfill(4)
world = h4[h4["is_world_total"]].groupby(["year", "hs4"])["export_value_kusd"].sum()
sen = h4[(~h4["is_world_total"]) & (h4["exporter_iso3"] == "SEN")].groupby(["year", "hs4"])["export_value_kusd"].sum()

rca, share = {}, {}
for y in YEARS:
    w = world.loc[y]
    x = sen.loc[y]
    w_share = w / float(w.sum())
    x_share = x / float(x.sum())
    rca[y] = (x_share / w_share.reindex(x_share.index)).fillna(0.0)
    share[y] = 100 * x_share
    assert rca[y].notna().all(), f"{y}: a heading Senegal exports has no world row"

cands = sorted(set().union(*(set(rca[y].index[rca[y] > 1]) for y in YEARS)))
rows = [k for k in cands if max(float(share[y].get(k, 0.0)) for y in YEARS) >= FLOOR_PCT]


def label(a, b):
    if a < 1 <= b:
        return "New advantage"
    if a >= 1 > b:
        return "Advantage lost"
    if b >= UP * a:
        return "Rising"
    if b <= DOWN * a:
        return "Falling"
    return "Stable"


rose, fell, stable, labels = [], [], [], {}
print(f"{'hs4':>5} {'rca2013':>10} {'rca2023':>10} {'ratio':>9}  label")
for k in sorted(rows, key=lambda k: -float(rca[TO].get(k, 0.0))):
    a, b = float(rca[FROM].get(k, 0.0)), float(rca[TO].get(k, 0.0))
    up, down = b >= UP * a, b <= DOWN * a
    assert not (up and down), f"HS {k}: both rose and fell (RCA {a} to {b})"
    (rose if up else fell if down else stable).append(k)
    labels[k] = label(a, b)
    ratio = b / a if a > 0 else float("inf")
    near = "  <-- near a threshold" if a > 0 and (abs(ratio - UP) < 0.02 or abs(ratio - DOWN) < 0.02) else ""
    print(f"{k:>5} {a:10.4f} {b:10.4f} {ratio:9.3f}  {labels[k]}{near}")

n = len(rows)
print()
print(f"rows in the table: {n}")
print(f"rose by a quarter or more (2023 RCA >= {UP} x 2013 RCA): {len(rose)} {rose}")
print(f"fell by a fifth or more (2023 RCA <= {DOWN} x 2013 RCA): {len(fell)} {fell}")
print(f"stable: {len(stable)} {stable}")
assert len(rose) + len(fell) + len(stable) == n
counts = {d: sum(1 for v in labels.values() if v == d) for d in ("Rising", "New advantage", "Falling", "Advantage lost", "Stable")}
print("label counts:", counts)
new = [k for k, v in labels.items() if v == "New advantage"]
lost = [k for k, v in labels.items() if v == "Advantage lost"]
print("new advantages that also rose by a quarter or more:", [k for k in new if k in rose], "of", new)
print("lost advantages that also fell by a fifth or more:", [k for k in lost if k in fell], "of", lost)
print("Rising + New advantage =", counts["Rising"] + counts["New advantage"], "| Falling + Advantage lost =", counts["Falling"] + counts["Advantage lost"])
print("zero 2013 RCA among rows:", [k for k in rows if float(rca[FROM].get(k, 0.0)) == 0.0])

# Compare with the chart file (row set and direction column)
c = json.loads(CHART.read_text(encoding="utf-8"))
cols = c["data"]["columns"]
j_dir = next(i for i, col in enumerate(cols) if col.startswith("Direction"))
chart_rows = {r[0].split()[1]: r[j_dir] for r in c["data"]["rows"]}
print()
print("chart rows == re-derived rows:", set(chart_rows) == set(rows), "| chart has", len(chart_rows), "rows")
print("chart direction column == re-derived labels:", all(chart_rows[k] == labels[k] for k in rows))
print("chart takeaway:", c["takeaway"])
sys.exit(0)
