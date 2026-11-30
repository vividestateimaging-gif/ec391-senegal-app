"""F-20261129-10: read-only check of the oil and gas start dates that content/home.md gives.

Prints, from data/clean:
  1. data/clean/s9_case_timeline.csv rows about first oil, the first GTA well and LNG (date, source, quote, check).
  2. data/clean/t16_timeline_events.csv rows E09 to E13 that mention oil, gas or LNG (date, sources, quotes).
  3. data/clean/ansd_bmsce_monthly.csv: for every export series whose name mentions crude, gas, LNG or GNL,
     the first month with a value above 0 (latest vintage per month), its value and unit, and the next months.
Writes nothing. Run from the repo root:
  .venv/bin/python reviews/fix/scratch/F-20261129-10/oil_gas_dates.py
"""
from __future__ import annotations

import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
CLEAN = ROOT / "data" / "clean"
KEY = r"oil|gas|lng|gnl|sangomar|gta|tortue|petrol|crude|hydrocarb"

pd.set_option("display.width", 250)
pd.set_option("display.max_colwidth", 140)

print("== 1. s9_case_timeline.csv")
t = pd.read_csv(CLEAN / "s9_case_timeline.csv", dtype=str)
m = t["event"].str.contains(KEY, case=False, na=False) | t["event_id"].str.contains(KEY, case=False, na=False)
for r in t[m].itertuples():
    print(f"- {r.event_id} | {r.date} | {r.event} | {r.source_name} | p.{r.pdf_page} | quote: {r.quote} | {r.check}")

print("\n== 2. t16_timeline_events.csv (rows mentioning oil, gas or LNG)")
e = pd.read_csv(CLEAN / "t16_timeline_events.csv", dtype=str)
m = e["label"].str.contains(KEY, case=False, na=False) | e["description"].str.contains(KEY, case=False, na=False)
for r in e[m].itertuples():
    print(f"- {r.event_id} | {r.date} ({r.date_precision}) | {r.label}")
    print(f"    description: {r.description}")
    print(f"    sources: {r.source_names}")
    print(f"    quotes: {r.evidence_quotes}")
    print(f"    checked by script: {r.evidence_checked_by_script}")

print("\n== 3. ansd_bmsce_monthly.csv, export series about oil and gas")
a = pd.read_csv(CLEAN / "ansd_bmsce_monthly.csv", dtype={"period": str})
ser = a[(a["flow"] == "export")]
names = ser[["series", "series_name_en"]].drop_duplicates()
names = names[names["series"].str.contains(KEY, case=False, na=False)
              | names["series_name_en"].str.contains(KEY, case=False, na=False)]
print(names.to_string(index=False))
for s in names["series"].unique():
    d = ser[ser["series"] == s]
    for meas in sorted(d["measure"].unique()):
        dm = d[d["measure"] == meas].sort_values("period")
        # one row per month: the clean file already holds the latest vintage per month and measure
        dup = dm["period"].duplicated().sum()
        pos = dm[dm["value"] > 0]
        print(f"\n-- {s} / {meas}: {len(dm)} rows, {dup} duplicate months, months {dm['period'].min()} to {dm['period'].max()}")
        if pos.empty:
            print("   never above 0")
            continue
        first = pos.iloc[0]
        print(f"   first month above 0: {first['period']}, value {first['value']} {first['unit']} "
              f"(std {first['value_std']} {first['unit_std']}), bulletin {first['bulletin']}, page {first['pdf_page']}, "
              f"{first['table']}, row label '{first['row_label_fr']}'")
        before = dm[dm["period"] < first["period"]].tail(3)
        print("   three months before:", list(zip(before["period"], before["value"])))
        print("   first six months from then:", list(zip(pos["period"].head(6), pos["value"].head(6))))
