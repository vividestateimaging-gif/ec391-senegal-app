"""T5.1 r4: show Eora country names that do not map exactly to WB names."""
import sys
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
import pandas as pd
E = pd.read_csv("data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv").rename(columns={"Unnamed: 0": "name"})
meta = L.meta()
n2i = {v: k for k, v in meta["name"].items()}
miss = [n for n in E.name if n not in n2i]
print(len(E), "names;", len(miss), "not exact:")
print(miss)
has15 = E[(E["VA_exp2015"].fillna(0) > 0)]
print("rows with 2015 exports:", len(has15))
