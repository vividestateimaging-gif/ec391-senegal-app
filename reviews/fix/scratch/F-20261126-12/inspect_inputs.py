"""Scratch for F-20261126-12: what HS6-level data is in data/clean/ for the lead-line rule, and what the shortening
rule gives for the headings s4-chapter-detail names. Read-only."""
import pathlib
import sys

import pandas as pd

ROOT = pathlib.Path("/Users/caydenkhullar/Projects/ec391-senegal-app")
CLEAN = ROOT / "data" / "clean"
sys.path.insert(0, str(ROOT / "analysis" / "s3"))
import common as s3c  # noqa: E402

for name in ["trade_world_hs4.parquet", "trade_sen_hs6.parquet", "trade_world_hs2.parquet"]:
    p = CLEAN / name
    if p.exists():
        df = pd.read_parquet(p)
        print(name, df.shape, list(df.columns))
        print(df.head(3).to_string())
        for col in ("flow", "exporter_iso3", "importer_iso3", "reporter_iso3"):
            if col in df.columns:
                print(" ", col, "unique (first 10):", sorted(df[col].astype(str).unique())[:10], "n=", df[col].nunique())
        print()
    else:
        print(name, "MISSING")

print([p.name for p in CLEAN.glob("trade_*")])

hs = s3c.hs_names()
heading = dict(zip(hs.loc[hs["level"] == "4", "code"], hs.loc[hs["level"] == "4", "name"]))
hs6_desc = dict(zip(hs.loc[hs["level"] == "6", "code"], hs.loc[hs["level"] == "6", "name_cepii_baci"]))
codes = ["0303", "0302", "0307", "0306", "1202", "1508", "1604", "1605", "2501", "2510", "2523", "2614", "2615",
         "2709", "2710", "2711", "2809", "3105", "6704", "7108", "7204"]
sen6 = pd.read_parquet(CLEAN / "trade_sen_hs6.parquet")
print(sen6.columns.tolist())
flow_col = "flow" if "flow" in sen6.columns else None
for c in codes:
    full = heading[c]
    d = sen6[(sen6["hs4"].astype(str).str.zfill(4) == c)]
    if flow_col:
        d = d[d[flow_col].astype(str).str.lower().str.startswith("ex")]
    d = d[d["year"] == 2023]
    by6 = d.groupby("hs6")["value_kusd"].sum() if len(d) else pd.Series(dtype=float)
    lead = str(by6.idxmax()).zfill(6) if len(by6) else None
    print(c, "|", full)
    print("   lead hs6 2023:", lead, "|", hs6_desc.get(lead) if lead else None)
    print("   short (no lead):", s3c.short_heading_name(full))
    print("   short (lead)   :", s3c.short_heading_name(full, hs6_desc.get(lead) if lead else None))
