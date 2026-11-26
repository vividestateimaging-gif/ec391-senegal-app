"""F-20261126-4 scratch: what does the UN Comtrade HS 2002 (H2) reference file hold, and is it in the manifest?

Run: .venv/bin/python reviews/fix/scratch/F-20261126-4_inspect_h2_reference.py
Read-only.
"""
import collections
import json
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]
p = ROOT / "data" / "raw" / "comtrade" / "T1.2_comtrade_reference_H2.json"
ref = json.load(open(p, encoding="utf-8"))
print("top-level keys:", list(ref.keys()) if isinstance(ref, dict) else type(ref))
res = ref["results"]
print("n results:", len(res), "| record keys:", list(res[0].keys()))
print("first record:", res[0])
print("id lengths:", collections.Counter(len(str(r["id"])) for r in res))
want = ["2710", "2709", "7108", "2809", "1202", "0303", "2523", "2510", "2614", "2104", "1006", "8703", "1001", "3004",
        "8905", "1901", "1701", "8704", "2711", "6704", "1604", "2501", "3105", "2615", "7204", "0302", "0306", "0307",
        "1508", "1605"]
d = {str(r["id"]): r for r in res}
for w in want:
    r = d.get(w)
    print(w, "|", r["text"] if r else "MISSING", "| parent:", r.get("parent") if r else None)
# how long are the HS4 texts in general?
h4 = [r for r in res if len(str(r["id"])) == 4 and str(r["id"]).isdigit()]
lens = pd.Series([len(r["text"].split(" - ", 1)[-1]) for r in h4])
print("HS4 headings:", len(h4), "| text length quantiles:", lens.quantile([0.5, 0.9, 0.99, 1.0]).to_dict())
print("with a semicolon:", sum(";" in r["text"] for r in h4), "| ending with a period:", sum(r["text"].rstrip().endswith(".") for r in h4))
m = pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str, keep_default_na=False)
print(m[m["file"].str.contains("comtrade_reference")][["file", "source", "url", "retrieved", "rows", "notes", "task"]].to_string())
f = pd.read_csv(ROOT / "data" / "clean" / "trade_sen_fuels_hs27.csv", dtype={"hs_code": str})
print(f[["source", "hs_code", "hs_name"]].drop_duplicates().to_string())
