"""F-20261126-4 scratch: what labels does common.short_heading_name give the headings in the two product tables?

Run: .venv/bin/python reviews/fix/scratch/F-20261126-4_test_labels.py
Read-only (imports analysis/s3/common.py).
"""
import pathlib
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "analysis" / "s3"))
import common as c  # noqa: E402

names = c.hs_names()
full = dict(zip(names.loc[names["level"] == "4", "code"], names.loc[names["level"] == "4", "name"]))
cepii = dict(zip(names["code"], names["name_cepii_baci"]))
h = c.sen_hs6()
latest = int(h["year"].max())
h = h[h["year"] == latest]
for flow, codes in [("export", ["2710", "2709", "7108", "2809", "1202", "0303", "2523", "2510", "2614", "2104", "0307", "1604", "6704", "3105", "2615", "1508"]),
                    ("import", ["2710", "2709", "1006", "8703", "1001", "3004", "8905", "1901", "1701", "8704", "2501", "7204", "0306", "1605", "0302"])]:
    print("=====", flow, latest)
    d = h[h["flow"] == flow]
    for h4 in codes:
        g = d[d["hs4"] == h4].groupby("hs6")["value_kusd"].sum().sort_values(ascending=False)
        lead = g.index[0] if len(g) else None
        label = c.short_heading_name(full[h4], cepii.get(lead, "") if lead else None)
        print(f"{h4} | {label} | ({len(label)} chars) | lead {lead}: {cepii.get(lead, '')[:60] if lead else ''}")
# every heading in the file gets a non-empty label without an error
bad = [k for k, v in full.items() if not c.short_heading_name(v)]
print("headings:", len(full), "empty labels:", len(bad))
lens = pd.Series([len(c.short_heading_name(v)) for v in full.values()])
print("label length quantiles:", lens.quantile([0.5, 0.9, 0.99, 1.0]).to_dict())
