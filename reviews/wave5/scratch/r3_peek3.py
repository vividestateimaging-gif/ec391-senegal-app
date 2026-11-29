import os, re
import pandas as pd
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
d = pd.read_csv(os.path.join(ROOT, "data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv"))
print(d.shape)
print(sorted(set(re.sub(r"\d{4}$", "", c) for c in d.columns)))
print(list(d.iloc[:, 0])[:5], "...", [n for n in d.iloc[:, 0] if any(k in str(n) for k in ("Senegal", "Ivoire", "Ghana", "Mali", "Congo", "Taiwan", "Sudan", "Rest"))])
f = pd.read_csv(os.path.join(ROOT, "data/raw/unctad_eora_gvc/share_of_FVA_by_sector.csv"), nrows=5)
print(f.columns.tolist()[:20]); print(f.head(3).to_string())
t = pd.read_csv(os.path.join(ROOT, "data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv"))
print(t.columns.tolist()); print(t.MEASURE.unique(), t.ACTIVITY.unique()[:5], t.COUNTERPART_AREA.unique()[:5], t.UNIT_MULT.unique() if "UNIT_MULT" in t else None)
print(t.REF_AREA.nunique(), sorted(t.REF_AREA.unique())[:100])
s = pd.read_csv(os.path.join(ROOT, "data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv"))
print(s.MEASURE.unique(), s.UNIT_MEASURE.unique(), s.REF_AREA.nunique())
li = pd.read_csv(os.path.join(ROOT, "data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv"), usecols=["MEASURE", "REF_AREA", "ACTIVITY", "Economic activity", "COUNTERPART_AREA", "UNIT_MULT"])
print(li.MEASURE.unique(), li.REF_AREA.unique(), li.COUNTERPART_AREA.unique(), li.UNIT_MULT.unique())
acts = li[["ACTIVITY", "Economic activity"]].drop_duplicates()
print(len(acts)); print(acts.to_string()[:6000])
