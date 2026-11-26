"""F-20261125-17 scratch: re-derive the s4-fuel-share zeros and gaps from data/clean a second way.

Read-only. Imports nothing from analysis/s4 (no common.py, no rca.py). Reads:
  data/clean/trade_world_hs2.parquet        exporter x HS2 x year (plus world rows, dropped here)
  data/clean/trade_world_hs2_world_totals.csv  world rows, used for the World series (a second file)
  data/clean/regions.csv                    Sub-Saharan Africa membership (World Bank economies only)
  config/peers.json                         the switcher countries
  charts/s4-fuel-share.json                 the chart as built
  analysis/s4/results/rca.json              fuel.zero_fuel_points
  git show 5b0641f:charts/s4-fuel-share.json  the chart before the fix (point-by-point comparison)

Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261125-17/rederive_zeros.py
"""
from __future__ import annotations

import csv
import json
import pathlib
import re
import subprocess
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
CLEAN = ROOT / "data" / "clean"
START_YEAR = 2003
FUEL = "27"
PRE_FIX_REF = "5b0641f"
VERIFIER_POINTS = {("GNB", 2007), ("GNB", 2008), ("GNB", 2016), ("GNB", 2017), ("GNB", 2023), ("GNB", 2024), ("CPV", 2003), ("GMB", 2005), ("SLE", 2003)}


def main() -> int:
    bad = []
    peers = json.loads((ROOT / "config" / "peers.json").read_text(encoding="utf-8"))
    switcher = [peers["focus"]] + [c for c in peers["countries"] if c != peers["focus"]]
    ssf_code = peers["regional_aggregate"]["code"]

    with (CLEAN / "regions.csv").open(newline="", encoding="utf-8") as f:  # csv module: no NA parsing, Namibia is safe
        reg = list(csv.DictReader(f))
    ssa = {r["iso3"] for r in reg if r["is_aggregate"] == "0" and r["region"] != "" and r["region_code"] == ssf_code}

    h2 = pd.read_parquet(CLEAN / "trade_world_hs2.parquet")
    h2 = h2[(~h2["is_world_total"]) & (h2["year"] >= START_YEAR)].copy()
    h2["hs2"] = h2["hs2"].astype(str).str.zfill(2)
    years = list(range(START_YEAR, int(h2["year"].max()) + 1))

    # Sanity: positive flows only, so "no HS 27 row" is the only way to a zero fuel share
    n_nonpos = int((h2["export_value_kusd"] <= 0).sum())
    print("rows with export_value_kusd <= 0:", n_nonpos)
    if n_nonpos:
        bad.append("clean file has non-positive export rows")

    # Per-economy totals and fuel values
    tot = h2.groupby(["exporter_iso3", "year"])["export_value_kusd"].sum()
    fuel = h2[h2["hs2"] == FUEL].groupby(["exporter_iso3", "year"])["export_value_kusd"].sum()
    frame = pd.DataFrame({"tot": tot}).join(fuel.rename("fuel"), how="left")
    frame["fuel"] = frame["fuel"].fillna(0.0)
    frame["share_pct"] = 100 * frame["fuel"] / frame["tot"]

    # Aggregates: SSF from regions.csv, World from the world-totals csv (second file)
    ssa_h2 = h2[h2["exporter_iso3"].isin(ssa)]
    ssf_tot = ssa_h2.groupby("year")["export_value_kusd"].sum()
    ssf_fuel = ssa_h2[ssa_h2["hs2"] == FUEL].groupby("year")["export_value_kusd"].sum().reindex(ssf_tot.index).fillna(0.0)
    ssf_share = 100 * ssf_fuel / ssf_tot
    wt = pd.read_csv(CLEAN / "trade_world_hs2_world_totals.csv", dtype={"hs2": str})
    wt = wt[wt["year"] >= START_YEAR]
    w_tot = wt.groupby("year")["export_value_kusd"].sum()
    w_fuel = wt[wt["hs2"].str.zfill(2) == FUEL].groupby("year")["export_value_kusd"].sum().reindex(w_tot.index).fillna(0.0)
    w_share = 100 * w_fuel / w_tot

    # The lists the task asks for, switcher countries only
    sw = frame[frame.index.get_level_values(0).isin(switcher)]
    zero_pts = sorted((c, int(y)) for (c, y), r in sw.iterrows() if r["tot"] > 0 and r["fuel"] == 0)
    have = {(c, int(y)) for (c, y) in sw.index}
    true_gaps = sorted((c, y) for c in switcher for y in years if (c, y) not in have)
    print("switcher economies:", len(switcher), switcher)
    print("zero-fuel points (exports > 0, no HS 27):", len(zero_pts), zero_pts)
    print("true gaps (no exports at all):", len(true_gaps), true_gaps)
    if set(zero_pts) != VERIFIER_POINTS:
        bad.append(f"zero points differ from the verifier's list: extra {set(zero_pts) - VERIFIER_POINTS}, missing {VERIFIER_POINTS - set(zero_pts)}")
    else:
        print("zero-fuel points equal the verifier's 9 points exactly")

    # Also the near-zeros that round to 0.0 (so the note's rounding sentence is right)
    near = sorted((c, int(y), round(float(r["share_pct"]), 3)) for (c, y), r in sw.iterrows() if 0 < r["share_pct"] < 0.05)
    print("switcher points with fuels present but under 0.05% (round to 0.0):", len(near), near)

    # Compare the chart with the re-derivation, point by point
    chart = json.loads((ROOT / "charts" / "s4-fuel-share.json").read_text(encoding="utf-8"))
    series = {s["iso3"]: dict(zip(s["x"], s["y"])) for s in chart["data"]["series"]}
    print("chart series:", list(series))
    n_checked = 0
    for c, pts in series.items():
        for y, v in pts.items():
            if c == "WLD":
                exp = round(float(w_share.loc[y]), 1)
            elif c == ssf_code:
                exp = round(float(ssf_share.loc[y]), 1)
            elif (c, y) in have:
                exp = round(float(frame.loc[(c, y), "share_pct"]), 1)
            else:
                exp = None
            n_checked += 1
            if v != exp:
                bad.append(f"chart {c} {y}: chart {v}, re-derived {exp}")
    print("chart points checked against data/clean:", n_checked, "| mismatches:", sum(1 for b in bad if b.startswith("chart ")))
    for c, y in zero_pts:
        if series[c][y] != 0.0:
            bad.append(f"zero point {c} {y} is drawn as {series[c][y]}, not 0.0")
    nulls = sorted((c, y) for c, pts in series.items() for y, v in pts.items() if v is None)
    print("nulls in the chart:", len(nulls), nulls)
    if set(nulls) != set(true_gaps):
        bad.append(f"chart nulls {nulls} differ from true gaps {true_gaps}")

    # results/rca.json and the note
    res = json.loads((ROOT / "analysis" / "s4" / "results" / "rca.json").read_text(encoding="utf-8"))
    res_pts = sorted((c, int(y)) for c, y in res["fuel"]["zero_fuel_points"])
    print("results zero_fuel_points equal re-derived:", res_pts == zero_pts)
    if res_pts != zero_pts:
        bad.append("results/rca.json zero_fuel_points differ from the re-derived list")
    m = re.search(r"\((\d+) points among the countries in the switcher had no fuel exports at all\)", chart["note"])
    print("note count:", m.group(1) if m else None, "| note has gap sentence:", "A gap means the economy has no exports in BACI that year." in chart["note"])
    if not m or int(m.group(1)) != len(zero_pts):
        bad.append("note count differs from the re-derived zero count")

    # Pre-fix chart vs current, point by point
    old_txt = subprocess.run(["git", "show", f"{PRE_FIX_REF}:charts/s4-fuel-share.json"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    old = {(s["iso3"], x): y for s in json.loads(old_txt)["data"]["series"] for x, y in zip(s["x"], s["y"])}
    new = {(c, y): v for c, pts in series.items() for y, v in pts.items()}
    diffs = sorted((k, old[k], new.get(k)) for k in old if old[k] != new.get(k))
    print(f"pre-fix ({PRE_FIX_REF}) vs current: same point set {set(old) == set(new)}, points that differ {len(diffs)}: {diffs}")
    if not all(o is None and n == 0.0 for _, o, n in diffs) or {k for k, _, _ in diffs} != set(zero_pts):
        bad.append("the pre-fix vs current differences are not exactly the zero points going from null to 0.0")

    print()
    if bad:
        print("PROBLEMS:")
        for b in bad:
            print(" -", b)
        return 1
    print("ALL RE-DERIVATION CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
