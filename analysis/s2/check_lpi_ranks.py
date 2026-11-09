"""Where do our LPI ranks (from the score) differ from the official LPI ranks? Prints only.

Run: .venv/bin/python analysis/s2/check_lpi_ranks.py
"""
import pandas as pd

import common as c

pd.set_option("display.width", 200)
lpi = c.load("gov_lpi.csv")
for k, y in [("CUST", 2018), ("OVRL", 2018), ("OVRL", 2023), ("CUST", 2012)]:
    sc = c.wide(lpi, f"LP.LPI.{k}.XQ")[y].dropna()
    off = c.wide(lpi, f"LP.LPI.{k}.RK")[y].dropna()
    ours = c.rank_frame(sc)["global"]
    d = pd.DataFrame({"score": sc, "official": off, "ours": ours})
    bad = d[d["official"] != d["ours"]].sort_values("score", ascending=False)
    print(f"== {k} {y}: {len(bad)} differences of {len(d)}")
    print(bad.to_string())
    # neighbours of each differing economy by score, to see whether it is a tie or a rounding issue
    for iso in bad.index[:6]:
        s = d.loc[iso, "score"]
        near = d[(d["score"] - s).abs() < 0.002].sort_values("score", ascending=False)
        print("  near", iso, near.to_dict("index"))
    if "SEN" in d.index:
        print("  SEN", d.loc["SEN"].to_dict())
