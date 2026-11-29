import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
eo = pd.read_csv(os.path.join(ROOT, "data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv")); eo = eo.rename(columns={eo.columns[0]: "name"})
fv = pd.read_csv(os.path.join(ROOT, "data/raw/unctad_eora_gvc/share_of_FVA_by_sector.csv"), usecols=[0, 1], keep_default_na=False); fv.columns = ["name", "iso"]
N2I = dict(zip(fv.name, fv.iso)); eo["iso"] = eo.name.map(N2I)
E = economies(); S = ssa()
print("Eora codes not WB economies:", sorted((n, i) for n, i in zip(eo.name, eo.iso) if i not in E))
print("WB SSA not in Eora codes:", sorted(S - set(eo.iso)))
d = eo.set_index("iso")
for iso in ["SDS", "SSD", "SUD", "SDN", "MLI"]:
    if iso in d.index:
        r = d.loc[iso]; g = r.DVA2015 + r.FVA2015
        print(iso, r["name"], "part 2015", (r.FVA2015 + r.DVX2015) / g * 100 if g else None)
