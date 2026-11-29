"""Aggregate the raw BACI HS02 V202601 zip (downloaded to reviews/wave5/scratch/r3_baci/, SHA-256 checked against
data/MANIFEST.csv) into the tables the checker needs. Output: one git-ignored zip of CSVs in the same folder.
Run with: .venv/bin/python -I reviews/wave5/scratch/r3_baci_agg.py"""
import zipfile, io, time, sys
import pandas as pd
import numpy as np

BASE = "/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r3_baci/"
ZIN = BASE + "BACI_HS02_V202601.zip"
ZOUT = BASE + "r3_baci_agg.zip"
SEN, PEERS = 686, {384, 288, 466, 686}

z = zipfile.ZipFile(ZIN)
w2_parts, w4t_parts, w6t_parts, bil_parts, sen_parts, p4_parts, cnt = [], [], [], [], [], [], []
t0 = time.time()
for year in range(2002, 2025):
    name = f"BACI_HS02_Y{year}_V202601.csv"
    with z.open(name) as fh:
        d = pd.read_csv(fh, dtype={"t": "int16", "i": "int32", "j": "int32", "k": "int32", "v": "float64"},
                        usecols=["t", "i", "j", "k", "v", "q"], na_values=["NA", "", "           NA"],
                        converters=None)
    d["q"] = pd.to_numeric(d["q"], errors="coerce")
    d["hs2"] = (d.k // 10000).astype("int16")
    d["hs4"] = (d.k // 100).astype("int32")
    cnt.append({"year": year, "rows": len(d), "v_sum": d.v.sum()})
    g = d.groupby(["i", "hs2"], sort=False).agg(v=("v", "sum"), n=("v", "size")).reset_index()
    g["year"] = year
    w2_parts.append(g)
    g = d.groupby("hs4", sort=False).agg(v=("v", "sum"), n=("v", "size")).reset_index(); g["year"] = year
    w4t_parts.append(g)
    g = d.groupby("k", sort=False).agg(v=("v", "sum"), q=("q", "sum"), n=("v", "size")).reset_index(); g["year"] = year
    w6t_parts.append(g)
    g = d.groupby(["i", "j"], sort=False).agg(v=("v", "sum"), n=("v", "size")).reset_index(); g["year"] = year
    bil_parts.append(g)
    s = d[(d.i == SEN) | (d.j == SEN)].copy()
    s["year"] = year
    sen_parts.append(s[["year", "i", "j", "k", "v", "q"]])
    p = d[d.i.isin(PEERS)].groupby(["i", "hs4"], sort=False).agg(v=("v", "sum")).reset_index(); p["year"] = year
    p4_parts.append(p)
    print(year, len(d), round(time.time() - t0, 1), "s", flush=True)
    del d

with zipfile.ZipFile(ZOUT, "w", compression=zipfile.ZIP_DEFLATED) as zo:
    for nm, parts in [("w2.csv", w2_parts), ("w4tot.csv", w4t_parts), ("w6tot.csv", w6t_parts), ("bil.csv", bil_parts),
                      ("sen_rows.csv", sen_parts), ("peer_hs4.csv", p4_parts), ("counts.csv", None)]:
        df = pd.DataFrame(cnt) if parts is None else pd.concat(parts, ignore_index=True)
        zo.writestr(nm, df.to_csv(index=False))
        print("wrote", nm, len(df), flush=True)
    zo.writestr("country_codes.csv", z.read("country_codes_V202601.csv"))
    zo.writestr("product_codes.csv", z.read("product_codes_HS02_V202601.csv"))
print("total rows", sum(c["rows"] for c in cnt), "done in", round(time.time() - t0, 1), "s")
