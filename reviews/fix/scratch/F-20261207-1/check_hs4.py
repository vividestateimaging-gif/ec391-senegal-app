"""Does trade_world_hs4.parquet hold Ghana's and Senegal's HS 2709 exports by year? Read-only.
Run: .venv/bin/python reviews/fix/scratch/F-20261207-1/check_hs4.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
CLEAN = ROOT / "data" / "clean"
pd.set_option("display.width", 250)
p = pd.read_parquet(CLEAN / "trade_world_hs4.parquet")
print("columns:", list(p.columns), "rows:", len(p))
print(p.head(3).to_string())
iso_col = [c for c in p.columns if "iso3" in c][0]
hs_col = [c for c in p.columns if c.startswith("hs")][0]
val_col = [c for c in p.columns if "value" in c][0]
t = p[p[iso_col].isin(["GHA", "SEN"])]
if "is_world_total" in t.columns:
    t = t[~t["is_world_total"]]
tot = t.groupby([iso_col, "year"])[val_col].sum()
cr = t[t[hs_col].astype(str).str.zfill(4) == "2709"].groupby([iso_col, "year"])[val_col].sum()
gas = t[t[hs_col].astype(str).str.zfill(4) == "2711"].groupby([iso_col, "year"])[val_col].sum()
out = pd.DataFrame({"total_musd": tot / 1e3, "crude_musd": cr / 1e3, "crude_pct": cr / tot * 100, "crude_gas_pct": (cr.add(gas, fill_value=0)) / tot * 100})
print(out.round(2).to_string())
h2 = pd.read_parquet(CLEAN / "trade_world_hs2.parquet")
g = h2[(h2["exporter_iso3"] == "GHA") & (h2["year"].isin([2010, 2011]))].sort_values(["year", "export_value_kusd"], ascending=[True, False]).groupby("year").head(5)
print(g.to_string())
