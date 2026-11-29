import sys, os, zipfile
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
Z = zipfile.ZipFile(os.path.join(ROOT, "reviews/wave5/scratch/r3_baci/r3_baci_agg.zip"))
bil = pd.read_csv(Z.open("bil.csv"))
bm = wdi("BM.GSR.MRCH.CD").pivot(index="iso3", columns="year", values="value")
pm = bil.groupby(["year", "j"]).v.sum()
CODE = {"SEN": 686, "CIV": 384, "GHA": 288, "MLI": 466}
for iso in CODE:
    for a, b in [(2003, 2023), (2003, 2024), (2002, 2024), (2002, 2023), (2005, 2023), (2004, 2023)]:
        gg = [pm.loc[(y, CODE[iso])] * 1000 / bm.loc[iso, y] * 100 - 100 for y in range(a, b + 1) if not np.isnan(bm.loc[iso].get(y, np.nan)) and (y, CODE[iso]) in pm.index]
        print(iso, a, b, len(gg), round(float(np.median(gg)), 2))
