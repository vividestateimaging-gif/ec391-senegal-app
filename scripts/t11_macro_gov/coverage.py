#!/usr/bin/env python3
"""T1.1: coverage check for SEN, CIV, GHA, MLI (and the SSF aggregate) in every clean file.

Run:  python3 -I scripts/t11_macro_gov/coverage.py
Writes reviews/wave1/T1.1-coverage.csv. For each indicator:
  reference years = years (from 2003, the project window) in which at least 10 economies report it,
  so survey-based or edition-based series (poverty, LPI, B-READY) are judged against their own rhythm.
  missing = reference years where the country has no value.
"""
import glob
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
CLEAN = os.path.join(REPO, "data", "clean")
OUT = os.path.join(REPO, "reviews", "wave1", "T1.1-coverage.csv")
WHO = ["SEN", "CIV", "GHA", "MLI", "SSF"]
WINDOW_START = 2003


def ranges(years):
    years = sorted(years)
    if not years:
        return ""
    out, start, prev = [], years[0], years[0]
    for y in years[1:]:
        if y == prev + 1:
            prev = y
            continue
        out.append(f"{start}" if start == prev else f"{start}-{prev}")
        start = prev = y
    out.append(f"{start}" if start == prev else f"{start}-{prev}")
    return " ".join(out)


def main():
    rows = []
    files = sorted(glob.glob(os.path.join(CLEAN, "macro_*.csv")) + glob.glob(os.path.join(CLEAN, "gov_*.csv")))
    for f in files:
        df = pd.read_csv(f, usecols=["iso3", "year", "indicator_code", "indicator_name", "value"])
        for code, g in df.groupby("indicator_code"):
            counts = g.groupby("year").iso3.nunique()
            ref = [int(y) for y, n in counts.items() if n >= 10 and y >= WINDOW_START]
            if not ref:  # single-year or sparse series: use every year it appears
                ref = sorted(int(y) for y in counts.index if y >= WINDOW_START)
            latest = int(counts[counts >= 10].index.max()) if (counts >= 10).any() else int(counts.index.max())
            rec = {"file": os.path.basename(f), "indicator_code": code,
                   "indicator_name": g.indicator_name.iloc[0], "global_first": int(counts.index.min()),
                   "global_latest": latest, "n_reporting_latest": int(counts.get(latest, 0))}
            for c in WHO:
                yrs = sorted(int(y) for y in g.loc[g.iso3 == c, "year"].unique())
                if c == "SSF" and not os.path.basename(f).startswith(("macro_gdp", "macro_poverty", "macro_trade",
                                                                      "macro_fdi", "macro_resources", "macro_social",
                                                                      "macro_prices", "macro_longrun")):
                    rec[f"{c}_latest"] = "n/a"
                    rec[f"{c}_missing_since_2003"] = "n/a (not an aggregate in this source)"
                    continue
                rec[f"{c}_latest"] = yrs[-1] if yrs else "none"
                rec[f"{c}_n_since_2003"] = sum(1 for y in yrs if y >= WINDOW_START)
                rec[f"{c}_missing_since_2003"] = ranges([y for y in ref if y not in yrs])
            rows.append(rec)
    out = pd.DataFrame(rows)
    out.to_csv(OUT, index=False)
    print(f"wrote {os.path.relpath(OUT, REPO)}: {len(out)} indicator rows")
    pd.set_option("display.width", 250)
    pd.set_option("display.max_rows", 400)
    pd.set_option("display.max_colwidth", 40)
    cols = ["file", "indicator_code", "global_latest", "n_reporting_latest"] + \
           [c for w in WHO for c in (f"{w}_latest", f"{w}_missing_since_2003")]
    print(out[cols].to_string(index=False))


if __name__ == "__main__":
    main()
