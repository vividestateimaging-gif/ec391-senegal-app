import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import read_xlsx_any
for t in ["wir26_tab14.xlsx", "wir26_tab05.xlsx"]:
    x = read_xlsx_any("data/raw/unctad_wir/" + t)
    for k, v in x.items():
        print("==", t, k, v.shape)
        for i in range(0, 12):
            print("  ", i, [str(c)[:22] for c in list(v.iloc[i])[:28]])
        for i in range(len(v)):
            if any(str(c).strip() in ("Senegal", "Sub-Saharan Africa", "Western Africa", "Africa") for c in list(v.iloc[i])[:3]):
                print("  ROW", i, [str(c)[:12] for c in list(v.iloc[i])[:28]])
