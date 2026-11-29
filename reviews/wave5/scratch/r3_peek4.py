import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import read_xlsx_any
x = read_xlsx_any("data/raw/oecd_tiva/TiVA_2025_structure_coverage.xlsx")
for k, v in x.items():
    print("SHEET", k, v.shape)
    for i in range(min(len(v), 70)):
        row = [str(c)[:50] for c in list(v.iloc[i]) if c is not None]
        if row:
            print("  ", i, row[:8])
