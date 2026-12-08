"""Which HS2 chapters does trade_world_hs4.parquet hold for Ghana, and what are the official names of chapters 18, 27 and 71
in data/clean/hs_names.csv? Read-only. Run: .venv/bin/python reviews/fix/scratch/F-20261207-1/check_hs4_coverage.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)
pd.set_option("display.max_colwidth", 200)

h4 = pd.read_parquet(CLEAN / "trade_world_hs4.parquet", columns=["year", "exporter_iso3", "hs2", "hs4", "export_value_kusd"])
g = h4[h4["exporter_iso3"] == "GHA"]
print("Ghana rows:", len(g), "chapters:", sorted(g["hs2"].astype(str).unique()))
print("all exporters, chapters:", sorted(h4["hs2"].astype(str).unique())[:40])
names = pd.read_csv(CLEAN / "hs_names.csv", dtype=str)
print(names.columns.tolist())
print(names[names["code"].isin(["18", "27", "71", "7108", "1801", "2709"])].to_string())
