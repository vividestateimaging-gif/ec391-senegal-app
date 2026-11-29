"""Aggregate the raw WITS GVC trade zip (downloaded to reviews/wave5/scratch/r3_wits_gvc/, SHA-256 equals the manifest).
Run with: .venv/bin/python -I reviews/wave5/scratch/r3_wits_agg.py
Outputs (same folder): r3_wits_agg.zip with cy.csv (source x exporter x year), sect.csv (SEN/CIV by sector), self.csv, counts.csv"""
import zipfile, time
import pandas as pd

BASE = "/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r3_wits_gvc/"
Z = zipfile.ZipFile(BASE + "gvc_trade.zip")
cols = ["exp", "imp", "sect", "t", "source", "gtrade", "gvc", "gvcbp", "gvcfp", "gvcmix"]
num = ["gtrade", "gvc", "gvcbp", "gvcfp", "gvcmix"]
cy, sect, selfr = [], [], []
nrows = 0
t0 = time.time()
with Z.open("gvc_trade.csv") as fh:
    for ch in pd.read_csv(fh, usecols=cols, chunksize=3_000_000, dtype={"exp": "category", "imp": "category", "source": "category", "sect": "int16", "t": "int16"}):
        nrows += len(ch)
        ch["exp"] = ch["exp"].astype(str); ch["imp"] = ch["imp"].astype(str); ch["source"] = ch["source"].astype(str)
        s = ch[ch.exp == ch.imp]
        if len(s):
            selfr.append(s.groupby(["source", "exp", "t"])[num].sum().reset_index())
        cy.append(ch.groupby(["source", "exp", "t"])[num].sum().reset_index())
        f = ch[ch.exp.isin(["SEN", "CIV"])]
        if len(f):
            sect.append(f.groupby(["source", "exp", "sect", "t"])[num].sum().reset_index())
        print(nrows, round(time.time() - t0), "s", flush=True)
cy = pd.concat(cy).groupby(["source", "exp", "t"])[num].sum().reset_index()
sect = pd.concat(sect).groupby(["source", "exp", "sect", "t"])[num].sum().reset_index()
selfr = pd.concat(selfr).groupby(["source", "exp", "t"])[num].sum().reset_index() if selfr else pd.DataFrame(columns=["source", "exp", "t"] + num)
w = pd.read_csv(Z.open("gvc_trade_WORLD.csv"))
with zipfile.ZipFile(BASE + "r3_wits_agg.zip", "w", compression=zipfile.ZIP_DEFLATED) as zo:
    zo.writestr("cy.csv", cy.to_csv(index=False))
    zo.writestr("sect.csv", sect.to_csv(index=False))
    zo.writestr("self.csv", selfr.to_csv(index=False))
    zo.writestr("world.csv", w.to_csv(index=False))
    zo.writestr("counts.csv", pd.DataFrame([{"rows": nrows}]).to_csv(index=False))
print("rows", nrows, "done", round(time.time() - t0), "s")
