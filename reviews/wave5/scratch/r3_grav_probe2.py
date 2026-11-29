import sys, os, zipfile, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
M = meta(); M["lat"] = pd.to_numeric(M.lat, errors="coerce")
COORD = set(M[M.lat.notna() & ~M.is_agg].iso3)
Z = zipfile.ZipFile(os.path.join(ROOT, "reviews/wave5/scratch/r3_baci/r3_baci_agg.zip"))
codes = pd.read_csv(Z.open("country_codes.csv"), keep_default_na=False, dtype={"country_code": int}); C2I = dict(zip(codes.country_code, codes.country_iso3))
bil = pd.read_csv(Z.open("bil.csv")); bil = bil[bil.year >= 2003]
ex = bil[bil.i == 686].assign(p=lambda d: d.j.map(C2I)); im = bil[bil.j == 686].assign(p=lambda d: d.i.map(C2I))
for label, df in [("exports", ex), ("imports", im), ("trade", pd.concat([ex, im]))]:
    g = df.groupby("p").v.sum(); noc = g[~g.index.isin(COORD) & (g > 0)]
    print(label, "partners lacking coords with flows:", len(noc), "share %:", round(noc.sum() / g.sum() * 100, 4), sorted(noc.index))
# importers each year lacking coordinates, distinct
imp = bil.groupby(["year", "j"]).v.sum().reset_index(); imp["p"] = imp.j.map(C2I)
print("distinct BACI importers 2003-2024 lacking coords:", sorted(set(imp.p) - COORD - {"SEN"}))
