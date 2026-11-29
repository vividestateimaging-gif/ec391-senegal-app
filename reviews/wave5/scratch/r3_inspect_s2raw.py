import pandas as pd, os, json
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
x = pd.ExcelFile(os.path.join(ROOT, "data/raw/wgi/wgidataset_with_sourcedata-2026.xlsx"))
print("WGI sheets:", x.sheet_names[:20])
for sh in x.sheet_names[:2]:
    d = x.parse(sh, nrows=8, header=None)
    print(sh); print(d.to_string()[:2500])
c = pd.ExcelFile(os.path.join(ROOT, "data/raw/ti_cpi/CPI2025_Results.xlsx"))
print("CPI sheets:", c.sheet_names)
for sh in c.sheet_names[:3]:
    d = c.parse(sh, nrows=6, header=None)
    print(sh); print(d.to_string()[:2500])
j = json.load(open(os.path.join(ROOT, "data/raw/doing_business/IC.BUS.EASE.XQ.json")))
print(type(j), len(j))
print(str(j)[:800])
j = json.load(open(os.path.join(ROOT, "data/raw/wdi_archive/SI.POV.DDAY_v202504_all.json")))
print(type(j), (list(j.keys()) if isinstance(j, dict) else len(j)))
print(str(j)[:1200])
j = json.load(open(os.path.join(ROOT, "data/raw/lpi/LP.LPI.OVRL.XQ_source66.json")))
print(str(j)[:800])
